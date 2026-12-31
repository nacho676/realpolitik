"""Diagnostico automatico de la IA de guerra (mdr_war_ai.txt, mdr_ai.txt). Solo corre con la regla "Modo diagnostico".

Escribe common/scripted_effects/mdr_diag_ia.txt y common/on_actions/mdr_diag_ia_on_actions.txt (no editar a mano).
- Los dos inicios, dia 20 y cada 30 dias: que toda IA en guerra tenga calculada la fuerza de su bando, y que no quede ayuda vieja en paises en paz.
- Inicio de 2000, dia 146: hace pasar a un pais por conquistador, mira que los vecinos se unan, lo deshace y mira que la union se termine.
- Inicio de 2000, dias 147 a 155: una guerra corta entre tres IA. Mira el primer golpe, que el bando cuente al aliado, le saca estados al atacado,
  mira que el aliado lo ayude, los devuelve, mira que la ayuda se corte, hace la paz y cuenta los estados.
- Lo que no se puede leer por script (que regla de ai_strategy esta usando el motor) lo juzga revisar_logs.pl con la linea mensual "MDR AI guerra".
"""
from mdr_gen import ROOT, fmt

DAY = "global.mdr_diag_days"
# attacker, attacked, ally that joins the attacked side. The first one that can be tested is used.
TRIPLES = [("PRU", "ECU", "COL"), ("BOL", "PAR", "CHL"), ("SIA", "LAO", "VIE"), ("NIG", "BEN", "GAH")]
W0 = 147

at = lambda d, body: f"if = {{ limit = {{ check_variable = {{ {DAY} = {d} }} }} {body} }}\n"
ok = lambda s: f'log = "MDR DIAG OK IA: {s} [GetDateText]"'
bad = lambda s: f'add_to_variable = {{ global.mdr_di_bad = 1 }} log = "MDR DIAG FALLA IA: {s} [GetDateText]"'
warn = lambda s: f'log = "MDR DIAG AVISO IA: {s} [GetDateText]"'
test = lambda cond, good, wrong: f"if = {{ limit = {{ {cond} }} {ok(good)} }} else = {{ {bad(wrong)} }} "
free = "is_ai = yes has_war = no is_subject = no has_civil_war = no has_capitulated = no"
out = []

# ---- both starts: nothing is forced
out.append(f"""mdr_diag_ia_passive = {{
    set_temp_variable = {{ mdr_di_n = 0 }} set_temp_variable = {{ mdr_di_m = 0 }} set_temp_variable = {{ mdr_di_l = 0 }}
    every_country = {{ limit = {{ is_ai = yes has_war = yes }}
        add_to_temp_variable = {{ mdr_di_n = 1 }}
        if = {{ limit = {{ NOT = {{ has_variable = mdr_ai_side_ratio }} }} add_to_temp_variable = {{ mdr_di_m = 1 }} }}
    }}
    # A war can be less than a week old: only a third of them without the number is a failure.
    set_temp_variable = {{ mdr_di_x = mdr_di_m }} multiply_temp_variable = {{ mdr_di_x = 3 }}
    if = {{ limit = {{ NOT = {{ check_variable = {{ mdr_di_x > mdr_di_n }} }} }} {ok("fuerza del bando calculada, faltan [?mdr_di_m|0] de [?mdr_di_n|0] en guerra")} }}
    else = {{ {bad("fuerza del bando sin calcular en [?mdr_di_m|0] de [?mdr_di_n|0] en guerra")} }}
    # Help left over in a country at peace: the monthly pass has to take it away before the next check.
    every_country = {{ limit = {{ OR = {{ has_country_flag = mdr_di_left check_variable = {{ mdr_ai_helped_by^num > 0 }} }} }}
        if = {{ limit = {{ has_war = no check_variable = {{ mdr_ai_helped_by^num > 0 }} }}
            if = {{ limit = {{ has_country_flag = mdr_di_left }} add_to_temp_variable = {{ mdr_di_l = 1 }} log = "MDR DIAG DETALLE IA: [This.GetName] sigue recibiendo ayuda en paz" }}
            else = {{ set_country_flag = mdr_di_left }}
        }}
        else = {{ clr_country_flag = mdr_di_left }}
    }}
    {test("check_variable = { mdr_di_l < 1 }", "no queda ayuda vieja en paises en paz", "[?mdr_di_l|0] paises en paz siguen recibiendo ayuda")}
}}""")

# ---- the coalition: somebody that already holds five foreign states passes for a conqueror for a moment
out.append(f"""mdr_diag_ia_coalition = {{
    set_temp_variable = {{ mdr_di_pick = 0 }}
    every_country = {{
        limit = {{ exists = yes has_variable = mdr_ai_start_states check_variable = {{ num_of_controlled_states > 5 }} NOT = {{ has_country_flag = mdr_ai_coalition_on }} }}
        if = {{ limit = {{ check_variable = {{ mdr_di_pick = 0 }} }}
            set_temp_variable = {{ mdr_di_f = 0 }}
            every_controlled_state = {{ limit = {{ NOT = {{ is_core_of = PREV }} }} add_to_temp_variable = {{ mdr_di_f = 1 }} }}
            if = {{ limit = {{ check_variable = {{ mdr_di_f > 4 }} any_neighbor_country = {{ is_ai = yes NOT = {{ is_in_faction_with = PREV }} NOT = {{ is_subject_of = PREV }} }} }}
                set_temp_variable = {{ mdr_di_pick = 1 }}
                save_event_target_as = mdr_di_big
            }}
        }}
    }}
    if = {{ limit = {{ check_variable = {{ mdr_di_pick = 1 }} }}
        event_target:mdr_di_big = {{ set_variable = {{ mdr_di_start = mdr_ai_start_states }} set_variable = {{ mdr_ai_start_states = 1 }} log = "MDR DIAG PRUEBA IA: coalicion contra [This.GetName] [GetDateText]" }}
        mdr_ai_world_monthly = yes
        event_target:mdr_di_big = {{
            {test("has_country_flag = mdr_ai_coalition_on check_variable = { mdr_ai_contained_by^num > 0 }", "coalicion, se unieron [?mdr_ai_contained_by^num|0] vecinos", "coalicion, no se unio ningun vecino")}
            set_variable = {{ mdr_ai_start_states = mdr_di_start }} clear_variable = mdr_di_start
        }}
        mdr_ai_world_monthly = yes
        event_target:mdr_di_big = {{ {test("NOT = { has_country_flag = mdr_ai_coalition_on } check_variable = { mdr_ai_contained_by^num = 0 }", "coalicion, se deshizo", "coalicion, no se deshizo")} }}
    }}
    else = {{ {warn("coalicion, ningun pais tiene cinco estados ajenos para probarla")} }}
}}""")

# ---- the short war
plan = at(W0 - 1, "mdr_diag_ia_coalition = yes")
first = ""
for a, b, c in TRIPLES:
    can = (f"NOT = {{ has_global_flag = mdr_di_war }} country_exists = {a} country_exists = {b} country_exists = {c} {a} = {{ {free} }} {c} = {{ {free} }} "
           f"{b} = {{ {free} num_of_controlled_states > 2 }} {a} = {{ NOT = {{ is_in_faction_with = {b} }} NOT = {{ is_in_faction_with = {c} }} }}")
    first += (f"if = {{ limit = {{ {can} }} set_temp_variable = {{ mdr_di_x = {b}.num_divisions }} multiply_temp_variable = {{ mdr_di_x = 1.3 }} "
              f"if = {{ limit = {{ check_variable = {{ {a}.num_divisions > mdr_di_x }} check_variable = {{ {b}.num_divisions > 0 }} check_variable = {{ {c}.num_divisions > 0 }} }} "
              f"set_global_flag = mdr_di_war set_global_flag = mdr_di_{a} "
              + "".join(f"{x} = {{ set_variable = {{ mdr_di_st = num_of_controlled_states }} }} " for x in (a, b, c))
              + f"log = \"MDR DIAG PRUEBA IA: {a} ataca a {b}, despues entra {c} [GetDateText]\" {a} = {{ declare_war_on = {{ target = {b} type = puppet_wargoal_focus }} }} }} }}\n")
plan += at(W0, first + f"if = {{ limit = {{ NOT = {{ has_global_flag = mdr_di_war }} }} {warn('guerra corta, ningun trio de paises sirve en esta partida')} }}")


def short_war(A, B, C):
    """Days after the declaration, for one trio (only the chosen one has its flag)."""
    war = lambda d, body: at(d, f"if = {{ limit = {{ has_global_flag = mdr_di_{A} }} {body} }}")
    plan = ""
    plan += war(W0 + 1, f"""{test(f"{A} = {{ has_war_with = {B} }}", "guerra corta empezada", "la guerra corta no empezo")}
    {test(f"{B} = {{ has_country_flag = mdr_ai_attacked }}", "primer golpe, el atacado se defiende", "primer golpe, el atacado no se entero ([?{A}.num_divisions|0] contra [?{B}.num_divisions|0])")}
    {test(f"{A} = {{ has_country_flag = mdr_ai_hit_@{B} }}", "primer golpe, sabe quien lo ataco", "primer golpe, no sabe quien lo ataco")}
    {A} = {{ mdr_ai_side_weekly = yes }}
    {B} = {{ mdr_ai_side_weekly = yes set_variable = {{ mdr_di_r0 = mdr_ai_side_ratio }} }}
    {test(f"check_variable = {{ {A}.mdr_ai_side_ratio > {B}.mdr_ai_side_ratio }}", f"fuerza del bando, el atacante es mas fuerte", "fuerza del bando, el atacante no figura mas fuerte")}
    {C} = {{ add_to_war = {{ targeted_alliance = {B} enemy = {A} hostility_reason = asked_to_join }} }}""")
    # One state a day, never the capital, until the country counts as losing its land.
    TAKE = (f"{B} = {{ if = {{ limit = {{ surrender_progress < 0.08 num_of_controlled_states > 1 has_war_with = {A} }} "
            f"random_owned_controlled_state = {{ limit = {{ is_capital = no }} set_state_controller_to = {A} }} }} }} ")
    plan += war(W0 + 2, f"""{B} = {{ mdr_ai_side_weekly = yes }}
    if = {{ limit = {{ {B} = {{ has_war_together_with = {C} }} }}
        {test(f"check_variable = {{ {B}.mdr_ai_side_ratio > {B}.mdr_di_r0 }}", "fuerza del bando, cuenta al aliado", "fuerza del bando, no cuenta al aliado")}
    }} else = {{ {warn("el aliado no entro en la guerra")} }}
    {TAKE}""")
    for k in (3, 4): plan += war(W0 + k, TAKE)
    plan += war(W0 + 5, f"""if = {{ limit = {{ {B} = {{ surrender_progress > 0.07 has_capitulated = no has_war_together_with = {C} }} {C} = {{ surrender_progress < 0.07 }} }}
        {C} = {{ clear_variable = mdr_ai_equip_fill }}
        {B} = {{ mdr_ai_aid_monthly = yes }}
        {test(f"{B} = {{ has_country_flag = mdr_ai_aided is_in_array = {{ mdr_ai_helped_by = {C} }} }} {C} = {{ has_country_flag = mdr_ai_helping }}", "el aliado ayuda al que pierde", "el aliado no ayuda al que pierde")}
        set_global_flag = mdr_di_aid
    }} else = {{ {warn("ayuda, el atacado no perdio lo suficiente para probarla")} }}""")
    BACK = f"{B} = {{ every_owned_state = {{ limit = {{ OR = {{ is_controlled_by = {A} is_controlled_by = {C} }} }} set_state_controller_to = {B} }} }} "
    plan += war(W0 + 5, BACK) + war(W0 + 6, BACK)
    plan += war(W0 + 7, f"""if = {{ limit = {{ has_global_flag = mdr_di_aid }}
        if = {{ limit = {{ {B} = {{ surrender_progress < 0.03 }} }}
            {B} = {{ mdr_ai_aid_monthly = yes }}
            {test(f"{B} = {{ NOT = {{ has_country_flag = mdr_ai_aided }} check_variable = {{ mdr_ai_helped_by^num = 0 }} }}", "la ayuda se corta al recuperarse", "la ayuda no se corta al recuperarse")}
        }} else = {{ {warn("ayuda, el atacado no se recupero a tiempo para ver si se corta")} }}
    }}
    {A} = {{ every_other_country = {{ limit = {{ has_war_with = PREV }} white_peace = PREV }} }}""")
    plan += war(W0 + 8, f"""{test(f"{A} = {{ has_war = no }} {B} = {{ has_war = no }} {C} = {{ has_war = no }}", "guerra corta terminada en paz", "quedo una guerra de la prueba")}
    """ + "".join(test(f"check_variable = {{ {x}.num_of_controlled_states = {x}.mdr_di_st }}", f"{n} conserva sus estados", f"{n} no quedo con los estados que tenia") for x, n in ((A, "el atacante"), (B, "el atacado"), (C, "el aliado")))
        + f"""{B} = {{ mdr_ai_aid_monthly = yes clr_country_flag = mdr_ai_attacked clear_variable = mdr_di_r0 }}
    {A} = {{ clr_country_flag = mdr_ai_hit_@{B} }}
    """ + " ".join(f"{x} = {{ clear_variable = mdr_di_st clr_country_flag = mdr_ai_helping }}" for x in (A, B, C))
        + " clr_global_flag = mdr_di_aid clr_global_flag = mdr_di_" + A)
    return plan


plan += "".join(short_war(*x) for x in TRIPLES)
plan += at(W0 + 8, 'if = { limit = { check_variable = { global.mdr_di_bad < 1 } } log = "MDR DIAG IA FIN: 0 fallas [GetDateText]" } else = { log = "MDR DIAG IA FIN: [?global.mdr_di_bad|0] fallas [GetDateText]" }')
out.append("mdr_diag_ia_forced = {\n" + plan + "}")

out.append(f"""# Once a day (mdr_diag_ia_on_actions.txt), only with the diagnostic rule.
mdr_diag_ia_daily = {{
    set_temp_variable = {{ mdr_di_d = {DAY} }} modulo_temp_variable = {{ mdr_di_d = 30 }}
    if = {{ limit = {{ check_variable = {{ mdr_di_d = 20 }} }} mdr_diag_ia_passive = yes }}
    if = {{ limit = {{ NOT = {{ mdr_start_2020 = yes }} check_variable = {{ {DAY} > {W0 - 2} }} check_variable = {{ {DAY} < {W0 + 9} }} }} mdr_diag_ia_forced = yes }}
}}""")
HEAD = "# Generated by herramientas/make_diag_ia.py. Do not edit by hand.\n"
t = HEAD + "\n\n".join(fmt(x) for x in out) + "\n"
assert t.count("{") == t.count("}")
(ROOT / "common/scripted_effects/mdr_diag_ia.txt").write_text(t, encoding="utf-8", newline="\n")
o = HEAD + "on_actions = {\n\ton_daily_USA = {\n\t\teffect = {\n\t\t\tif = { limit = { mdr_diag_on = yes } mdr_diag_ia_daily = yes }\n\t\t}\n\t}\n}\n"
(ROOT / "common/on_actions/mdr_diag_ia_on_actions.txt").write_text(o, encoding="utf-8", newline="\n")
print(f"{t.count('MDR DIAG OK IA')} controles, dias 146 a {W0 + 8} en 2000 y cada 30 dias en los dos inicios")
