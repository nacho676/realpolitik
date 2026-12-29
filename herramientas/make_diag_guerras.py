"""Diagnostico automatico de guerras, OTAN, comida, dinero y enfoques pasados. Solo corre con la regla "Modo diagnostico".

Escribe common/scripted_effects/mdr_diag_guerras.txt (no editar a mano). Correr despues de make_2020_after.py y de make_scenario_2020.py.
- Los dos inicios, dia 3: el juego contesta si ocho guerras posibles tocan o no la zona de la OTAN. No provoca nada.
- Los dos inicios, cada 14 dias: hambre en el mundo y tesoros absurdos.
- Los dos inicios, dia 5: PIB del Vaticano y nivel de deuda de los paises testigo; cada 30 dias, paises chicos con mas tesoro que PIB o ahogados, y crisis de deuda.
- Inicio de 2020: cada 30 dias, si alguna guerra con fecha se corto antes o sigue despues; dia 32, que enfoques viejos tendrian que estar pasados y no lo estan.
- Inicio de 2000, dias 238 a 299 (despues de los ocho paises con arbol propio): provoca cada guerra nueva, espera, mira que nadie perdiera un estado,
  la termina y mira que haya paz; corre Ucrania entera por etapas; y declara la guerra al Reino Unido con Argentina y a Polonia con Rusia para contar
  quien entra. Deja el mundo patas arriba: por eso va al final y nunca en 2020.
"""
import glob
import json
import re

from mdr_gen import MD, ROOT, fmt

DAY = "global.mdr_diag_days"
at = lambda d, body: f"if = {{ limit = {{ check_variable = {{ {DAY} = {d} }} }} {body} }}\n"
ok = lambda s: f'log = "MDR DIAG OK Guerras: {s} [GetDateText]"'
bad = lambda s: f'add_to_variable = {{ global.mdr_dg_bad = 1 }} log = "MDR DIAG FALLA Guerras: {s} [GetDateText]"'
test = lambda cond, good, wrong: f"if = {{ limit = {{ {cond} }} {ok(good)} }} else = {{ {bad(wrong)} }} "
WARS = json.loads((ROOT / "herramientas/guerras_2026.json").read_text(encoding="utf-8"))
out = []

# ---- zone of Article 5: only questions
ZONE = [("ARG", "ENG", 0), ("NKO", "USA", 0), ("CHI", "USA", 0), ("PER", "USA", 0), ("SOV", "POL", 1), ("SOV", "TUR", 1), ("PER", "TUR", 1), ("CUB", "USA", 1)]
z = ""
for a, v, want in ZONE:
    yes, noo = f"OTAN, {a} contra {v}: dentro de la zona", f"OTAN, {a} contra {v}: fuera de la zona"
    z += f"if = {{ limit = {{ country_exists = {a} country_exists = {v} }} {v} = {{ save_event_target_as = mdr_art5_victim }} {a} = {{ if = {{ limit = {{ mdr_art5_in_zone = yes }} {ok(yes) if want else bad(yes)} }} else = {{ {bad(noo) if want else ok(noo)} }} }} }}\n"
out.append("mdr_diag_nato_zone = {\n" + z + "}")

# ---- world: hunger and money. In 2020 these really hold more reserves than their GDP in Millennium Dawn's scale, or sold weapons on the market
RICH = ' '.join('original_tag = ' + x for x in 'SWI HKG TIM LBA SOL SEY'.split())
out.append(f"""mdr_diag_world_money = {{
    set_temp_variable = {{ mdr_dg_h = 0 }} set_temp_variable = {{ mdr_dg_t = 0 }}
    every_country = {{ limit = {{ exists = yes check_variable = {{ gdp_total > 0 }} }}
        if = {{ limit = {{ mdr_food_on = yes check_variable = {{ mdr_food_unfed > 20 }} }} add_to_temp_variable = {{ mdr_dg_h = 1 }} }}
        set_temp_variable = {{ mdr_dg_x = gdp_total }} add_to_temp_variable = {{ mdr_dg_x = 7 }}
        if = {{ limit = {{ check_variable = {{ treasury > mdr_dg_x }} NOT = {{ mdr_start_2020 = yes OR = {{ {RICH} }} }} }} add_to_temp_variable = {{ mdr_dg_t = 1 }} log = "MDR DIAG DETALLE tesoro mayor que el PIB: [This.GetName] [?treasury|0] contra [?gdp_total|0]" }}
    }}
    if = {{ limit = {{ check_variable = {{ mdr_dg_h < 12 }} }} log = "MDR DIAG OK Mundo: [?mdr_dg_h|0] paises con mas de 20% de la gente sin comer [GetDateText]" }}
    else = {{ log = "MDR DIAG FALLA Mundo: [?mdr_dg_h|0] paises con mas de 20% de la gente sin comer [GetDateText]" }}
    if = {{ limit = {{ check_variable = {{ mdr_dg_t < 1 }} }} log = "MDR DIAG OK Mundo: ningun tesoro mayor que el PIB [GetDateText]" }}
    else = {{ log = "MDR DIAG AVISO Mundo: [?mdr_dg_t|0] paises con mas tesoro que PIB [GetDateText]" }}
}}""")

# ---- small countries, the Vatican and the public debt (mdr_small_economies.txt, make_debt.py)
WIT = "USA JAP GER ITA GRE ARG BRA ECU TUR LEB VEN EGY IND PAK RAJ CHI SOV".split()
say = lambda name, cond, value, tag="": (f"if = {{ limit = {{ {cond} }} log = \"MDR DIAG OK Deuda: {name} ({value}) [GetDateText]\" }} "
    f"else = {{ log = \"MDR DIAG FALLA Deuda: {name} ({value}) [GetDateText]\" }} ")
rng = lambda v, a, b: f"check_variable = {{ {v} > {a} }} check_variable = {{ {v} < {b} }}"
in_ = lambda t, body: f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ {body} }} }}\n"
out.append("mdr_diag_debt_first = {\n"      # day 5: nothing has happened yet, so the start-up numbers can be judged
    + in_("HLS", say("PIB del Vaticano menor a 0,2 miles de millones", rng("gdp_total", 0.03, 0.2), "[?gdp_total|3], tesoro [?treasury|3], resultado semanal [?treasury_rate|5]"))
    + in_("USA", say("Estados Unidos sano o pesado", rng("mdr_debt_level", -1, 2), "nivel [?mdr_debt_level|0], riesgo [?mdr_debt_risk|0]"))
    + in_("JAP", say("Japon sano o pesado", rng("mdr_debt_level", -1, 2), "nivel [?mdr_debt_level|0], riesgo [?mdr_debt_risk|0]")
        + say("Japon paga una tasa creible", rng("interest_rate", 0.7, 4.7), "[?interest_rate|1] por ciento"))
    + in_("ECU", say("Ecuador riesgoso o en crisis", rng("mdr_debt_level", 1, 4), "nivel [?mdr_debt_level|0], riesgo [?mdr_debt_risk|0]"))
    + in_("LEB", say("Libano riesgoso o en crisis", rng("mdr_debt_level", 1, 4), "nivel [?mdr_debt_level|0], riesgo [?mdr_debt_risk|0]"))
    + in_("ARG", f"if = {{ limit = {{ mdr_start_2020 = yes }} {say('Argentina riesgosa o en crisis', rng('mdr_debt_level', 1, 4), 'nivel [?mdr_debt_level|0], riesgo [?mdr_debt_risk|0]')} }} else = {{ {say('Argentina con deuda pesada', rng('mdr_debt_level', 0, 3), 'nivel [?mdr_debt_level|0], riesgo [?mdr_debt_risk|0]')} }}")
    + "}")
out.append("mdr_diag_debt = {\n"            # every 30 days
    + "set_temp_variable = { mdr_dg_c = 0 } set_temp_variable = { mdr_dg_m = 0 } set_temp_variable = { mdr_dg_b = 0 }\n"
    + "every_country = { limit = { exists = yes check_variable = { gdp_total > 0.02 } }"
      " if = { limit = { check_variable = { mdr_debt_level = 3 } } add_to_temp_variable = { mdr_dg_c = 1 } }"
      " if = { limit = { has_country_flag = mdr_small_economy NOT = { original_tag = EGU } }"
      "  set_temp_variable = { mdr_dg_x = { value = gdp_total multiply = 1.1 add = 0.05 } }"
      "  if = { limit = { check_variable = { treasury > mdr_dg_x } } add_to_temp_variable = { mdr_dg_m = 1 } log = \"MDR DIAG DETALLE pais chico con mas tesoro que PIB: [This.GetName] [?treasury|2] contra [?gdp_total|2], resultado semanal [?treasury_rate|4]\" }"
      "  set_temp_variable = { mdr_dg_x = { value = debt_rate multiply = 1.7 } }"
      "  if = { limit = { check_variable = { mdr_dg_x > display_income } check_variable = { debt > 0.01 } } add_to_temp_variable = { mdr_dg_b = 1 } log = \"MDR DIAG DETALLE pais chico ahogado en deuda: [This.GetName] deuda [?debt|2], PIB [?gdp_total|2], ingresos [?display_income|4]\" } } }\n"
    + 'if = { limit = { check_variable = { mdr_dg_m < 3 } } log = "MDR DIAG OK Deuda: [?mdr_dg_m|0] paises chicos con mas tesoro que PIB [GetDateText]" } else = { log = "MDR DIAG FALLA Deuda: [?mdr_dg_m|0] paises chicos con mas tesoro que PIB [GetDateText]" }\n'
    + 'if = { limit = { check_variable = { mdr_dg_b < 4 } } log = "MDR DIAG OK Deuda: [?mdr_dg_b|0] paises chicos ahogados en deuda [GetDateText]" } else = { log = "MDR DIAG FALLA Deuda: [?mdr_dg_b|0] paises chicos ahogados en deuda [GetDateText]" }\n'
    + 'if = { limit = { check_variable = { mdr_dg_c < 27 } } log = "MDR DIAG OK Deuda: [?mdr_dg_c|0] paises en crisis de deuda [GetDateText]" } else = { log = "MDR DIAG AVISO Deuda: [?mdr_dg_c|0] paises en crisis de deuda [GetDateText]" }\n'
    + "".join(in_(t, f'log = "MDR DIAG INFO Deuda: {t} nivel [?mdr_debt_level|0], riesgo [?mdr_debt_risk|0], confianza [?mdr_debt_conf|0], deuda [?mdr_debt_pct|0], tasa [?interest_rate|1], intereses [?mdr_debt_svc|0] de los ingresos [GetDateText]"') for t in WIT)
    + "}")

# ---- 2020: wars of the calendar that stopped early or never stopped
def shift(d, n):
    import datetime as dt
    x = dt.date(*map(int, d.split("."))) + dt.timedelta(n); return f"{x.year}.{x.month}.{x.day}"
c = ""
for i, a, b, s, e, _ in WARS:
    flag = "" if i.startswith("ini_") else f"has_global_flag = mdr_aft_ok_{i}"
    base = f"country_exists = {a} country_exists = {b} {a} = {{ is_ai = yes }} {b} = {{ is_ai = yes }} {flag}"
    c += f"if = {{ limit = {{ {base} date > {shift(s, 3)} date < {shift(e, -1)} NOT = {{ {a} = {{ has_war_with = {b} }} }} }} log = \"[GetDateText]: MDR 2020 SUC FALLA: la guerra {a}-{b} se corto antes del {e}\" }}\n"
    c += f"if = {{ limit = {{ {base} date > {shift(e, 4)} date < {shift(e, 70)} {a} = {{ has_war_with = {b} }} }} log = \"[GetDateText]: MDR 2020 SUC FALLA: la guerra {a}-{b} sigue despues del {e}\" }}\n"
out.append("mdr_diag_calendar_wars = {\n" + c + "}")

# ---- 2020: old focuses that count as passed. Only those the game can skip: parents done or passed, and a branch that is shown (cadenas_2020.py)
import cadenas_2020
f = ""; must = 0
mark = open(ROOT / "common/bookmarks/mdr_2020.txt", encoding="utf-8-sig").read()
for m in re.finditer(r'"?\b([A-Z][A-Z0-9]{2})\b"?\s*=\s*\{', mark):
    old = set(re.findall(r"[\w.\-]+", mark[m.end():cadenas_2020.close(mark, m.end())])) & cadenas_2020.PAST.get(m[1], set())
    assert not old, f"ficha del menu de {m[1]}: {sorted(old)} ya cuentan como pasados"
for t in sorted(cadenas_2020.PAST):
    ids, far, hid = cadenas_2020.status(t); must += len(ids)
    rest = f", {len(far)} esperan a un padre pendiente y {len(hid)} estan en ramas que pueden no verse"
    f += (f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ set_temp_variable = {{ mdr_dg_f = 0 }} "
          + "".join(f"if = {{ limit = {{ has_completed_focus = {i} }} add_to_temp_variable = {{ mdr_dg_f = 1 }} }} else = {{ log = \"MDR DIAG DETALLE Enfoques: {t} no paso {i}\" }} " for i in ids)
          + (f"if = {{ limit = {{ check_variable = {{ mdr_dg_f > {len(ids) * .87 - .5:.1f} }} }} log = \"MDR DIAG OK Enfoques: {t} paso [?mdr_dg_f|0] de {len(ids)}{rest}\" }} "
             f"else = {{ log = \"MDR DIAG FALLA Enfoques: {t} paso [?mdr_dg_f|0] de {len(ids)}{rest}\" }} " if ids else f"log = \"MDR DIAG INFO Enfoques: {t} no tiene ninguno que se saltee solo{rest}\" ") + "} }\n")
out.append("mdr_diag_past_focuses = {\n" + f + "}")

# ---- 2000 start: forced wars
plan = ""
# The forced options of the eight trees leave half the world at war: the day before the tests, those wars end.
plan += at(237, "".join(f"if = {{ limit = {{ country_exists = {x} }} {x} = {{ every_other_country = {{ limit = {{ has_war_with = PREV }} white_peace = PREV }} }} }} " for x in "ARG CHI TAI NKO SER MON PAK RAJ VIE PHI SAF MEX SOV IRQ".split()) + 'log = "MDR DIAG INFO Guerras: se cierran las guerras que dejaron las pruebas [GetDateText]"')
SLOT = {"ind": 238, "tha1": 238, "heb1": 238, "irn2": 246, "tha2": 246, "afp1": 254, "irn3": 262}
for i, a, b, s, e, allies in WARS:
    if i not in SLOT: continue
    d = SLOT[i]; who = [a, b, *allies]; fl = f"mdr_dg_{i}"
    can = " ".join(f"country_exists = {x}" for x in who) + " " + " ".join(f"{x} = {{ is_ai = yes has_capitulated = no has_civil_war = no is_subject = no }}" for x in who) + f" NOT = {{ {a} = {{ has_war_with = {b} }} }}"
    plan += at(d, f"if = {{ limit = {{ {can} }} set_global_flag = {fl} " + "".join(f"set_variable = {{ {x}.mdr_dg_st = {x}.num_controlled_states }} " for x in who)
               + f"mdr_aft_{i}_on = yes log = \"MDR DIAG PRUEBA Guerras: empieza {a}-{b} ({i}) [GetDateText]\" }} else = {{ log = \"MDR DIAG AVISO Guerras: {a}-{b} ({i}) no se puede probar en esta partida\" }}")
    plan += at(d + 6, f"if = {{ limit = {{ has_global_flag = {fl} }} " + test(f"{a} = {{ has_war_with = {b} }}", f"{a}-{b} sigue a los 6 dias", f"{a}-{b} se corto antes de tiempo") + f"mdr_aft_{i}_off = yes }}")
    plan += at(d + 7, f"if = {{ limit = {{ has_global_flag = {fl} }} " + test(f"NOT = {{ {a} = {{ has_war_with = {b} }} }}", f"{a}-{b} termino en paz", f"{a}-{b} no termino con el alto el fuego")
               + "".join(test(f"country_exists = {x} check_variable = {{ {x}.num_controlled_states = {x}.mdr_dg_st }}", f"{x} conserva sus estados", f"{x} no quedo con los estados que tenia") for x in who if x != "TAL")
               + "".join(f"clr_global_flag = mdr_aft_ok_{k} " for k in (i, i + "_t")) + "}")

U = 270
R = (693, 694, 1030, 1075, 1076, 1085)
plan += at(U, """if = { limit = { country_exists = SOV country_exists = UKR SOV = { is_ai = yes has_war = no is_subject = no has_civil_war = no } UKR = { is_ai = yes has_war = no is_subject = no NOT = { is_in_faction_with = SOV } NOT = { has_idea = NATO_member } } }
    set_global_flag = mdr_dg_ukr SOV = { mdr_aft_ukr_war = yes } log = "MDR DIAG PRUEBA Guerras: Rusia invade Ucrania [GetDateText]" } else = { log = "MDR DIAG AVISO Guerras: Rusia-Ucrania no se puede probar en esta partida" }""")
u = lambda d, body: at(d, f"if = {{ limit = {{ has_global_flag = mdr_dg_ukr }} {body} }}")
plan += u(U + 6, test("SOV = { has_war_with = UKR }", "Ucrania: la guerra sigue", "Ucrania: la guerra se corto sola") + "mdr_aft_ukr_kyiv = yes")
plan += u(U + 7, "mdr_aft_ukr_south = yes")
plan += u(U + 8, "mdr_aft_ukr_kharkiv = yes mdr_aft_ukr_trench = yes")
plan += u(U + 9, "mdr_aft_ukr_donbas = yes")
plan += u(U + 11, test("SOV = { has_war_with = UKR has_idea = mdr_aft_attrition }", "Ucrania: guerra de desgaste", "Ucrania: no llego viva al desgaste")
          # The two republics only change hands if Russia or one of its subjects holds them when it signs: in a 2000 start it may never get there.
          + "".join(f"{r} = {{ if = {{ limit = {{ CONTROLLER = {{ OR = {{ tag = SOV is_subject_of = SOV }} }} }} set_state_flag = mdr_dg_rus }} }} " for r in (693, 1075)) + "mdr_aft_ukr_peace = yes")
plan += u(U + 12, test("NOT = { SOV = { has_war_with = UKR } }", "Ucrania: hay paz", "Ucrania: sigue la guerra despues de la paz") + test("693 = { OR = { is_owned_by = SOV NOT = { has_state_flag = mdr_dg_rus } } } 1075 = { OR = { is_owned_by = SOV NOT = { has_state_flag = mdr_dg_rus } } } NOT = { any_state = { has_state_flag = mdr_aft_ukr_held } }", "Ucrania: cada uno se queda con lo que controla (Donetsk y Lugansk pasan a Rusia si las tenia)", "Ucrania: el reparto del alto el fuego fallo")
          + "693 = { clr_state_flag = mdr_dg_rus } 1075 = { clr_state_flag = mdr_dg_rus } "
          + test("698 = { is_owned_by = UKR is_controlled_by = UKR } 695 = { is_owned_by = UKR is_controlled_by = UKR } 696 = { is_owned_by = UKR is_controlled_by = UKR }", "Ucrania: conserva Kiev, Odesa y Jarkov", "Ucrania: perdio mas de lo previsto") + "".join(f"clr_global_flag = mdr_aft_ok_{k} " for k in "ukr2 ukr_k ukr_l ukr_h ukr_a ukr_d".split()))
# The flag mdr_aft_ok_ukr_p stays: it stops the monthly check that would start the war again.

COUNT = lambda x: f"set_temp_variable = {{ mdr_dg_n = 0 }} for_each_scope_loop = {{ array = global.nato_members if = {{ limit = {{ has_war_with = {x} }} add_to_temp_variable = {{ mdr_dg_n = 1 }} log = \"MDR DIAG DETALLE OTAN contra {x}: [This.GetName]\" }} }} "
# Allies come in on their own hours or days later (Kazakhstan for Russia, then Greenland and the Faroes for Denmark), and a peace with the attacker leaves
# their wars alive. So every war of the attacker's side that was not there the day before the test is closed, three days in a row.
SIDE = lambda x: f"OR = {{ tag = {x} is_in_faction_with = {x} is_subject_of = {x} }}"
SNAP = lambda x: f"every_country = {{ limit = {{ {SIDE(x)} has_war = yes }} every_other_country = {{ limit = {{ has_war_with = PREV }} set_country_flag = mdr_dg_old@PREV }} }} "
CLOSE = lambda x: f"every_country = {{ limit = {{ {SIDE(x)} has_war = yes }} every_other_country = {{ limit = {{ has_war_with = PREV NOT = {{ has_country_flag = mdr_dg_old@PREV }} }} white_peace = PREV }} }} "
LEFT = lambda x: (f"set_temp_variable = {{ mdr_dg_n = 0 }} every_country = {{ limit = {{ {SIDE(x)} has_war = yes }} every_other_country = {{ limit = {{ has_war_with = PREV NOT = {{ has_country_flag = mdr_dg_old@PREV }} }} "
                  f"add_to_temp_variable = {{ mdr_dg_n = 1 }} log = \"MDR DIAG DETALLE guerra que quedo de la prueba de {x}: [PREV.GetName] contra [This.GetName]\" }} }} ")
FORGET = lambda x: f"every_country = {{ limit = {{ {SIDE(x)} }} every_other_country = {{ limit = {{ has_country_flag = mdr_dg_old@PREV }} clr_country_flag = mdr_dg_old@PREV }} }} "
N = 284
for d, a, b, wait, cond, good, wrong in ((N, "ARG", "ENG", 4, "check_variable = { mdr_dg_n < 2 }", "Argentina ataco al Reino Unido y la OTAN no entro", "Argentina ataco al Reino Unido y entraron otros miembros"),
                                         (N + 7, "SOV", "POL", 4, "check_variable = { mdr_dg_n > 9 }", "Rusia ataco Polonia y entro la mayoria de la OTAN", "Rusia ataco Polonia y casi nadie entro")):
    can = f"country_exists = {a} country_exists = {b} {a} = {{ is_ai = yes is_subject = no has_civil_war = no NOT = {{ has_idea = NATO_member }} NOT = {{ has_war_with = {b} }} }} {b} = {{ is_ai = yes has_idea = NATO_member }}"
    plan += at(d, f"if = {{ limit = {{ {can} }} set_global_flag = mdr_dg_{a} {SNAP(a)} {a} = {{ set_country_flag = {{ flag = mdr_ult_hit days = 60 value = 1 }} declare_war_on = {{ target = {b} type = puppet_wargoal_focus }} }} log = \"MDR DIAG PRUEBA Guerras: {a} declara la guerra a {b} [GetDateText]\" }} else = {{ log = \"MDR DIAG AVISO Guerras: {a}-{b} no se puede probar en esta partida\" }}")
    plan += at(d + wait, f"if = {{ limit = {{ has_global_flag = mdr_dg_{a} }} {COUNT(a)} log = \"MDR DIAG INFO OTAN: [?mdr_dg_n|0] miembros en guerra con {a}\" " + test(cond, good, wrong) + CLOSE(a) + "}")
    for k in (1, 2): plan += at(d + wait + k, f"if = {{ limit = {{ has_global_flag = mdr_dg_{a} }} {CLOSE(a)} }}")
    plan += at(d + wait + 3, f"if = {{ limit = {{ has_global_flag = mdr_dg_{a} }} {LEFT(a)} " + test("check_variable = { mdr_dg_n < 1 }", f"no quedo ninguna guerra de la prueba de {a}", f"quedaron guerras de la prueba de {a}") + FORGET(a) + "}")
plan += at(N + 15, 'if = { limit = { check_variable = { global.mdr_dg_bad < 1 } } log = "MDR DIAG GUERRAS FIN: 0 fallas [GetDateText]" } else = { log = "MDR DIAG GUERRAS FIN: [?global.mdr_dg_bad|0] fallas [GetDateText]" }')
out.append("mdr_diag_forced_wars = {\n" + plan + "}")

out.append(f"""# Once a day, scope the player (mdr_on_actions.txt), only with the diagnostic rule.
mdr_diag_wars_daily = {{
    if = {{ limit = {{ check_variable = {{ {DAY} = 3 }} }} mdr_diag_nato_zone = yes }}
    set_temp_variable = {{ mdr_dg_m = {DAY} }} modulo_temp_variable = {{ mdr_dg_m = 14 }}
    if = {{ limit = {{ check_variable = {{ mdr_dg_m = 0 }} }} mdr_diag_world_money = yes }}
    if = {{ limit = {{ check_variable = {{ {DAY} = 5 }} }} mdr_diag_debt_first = yes }}
    set_temp_variable = {{ mdr_dg_m = {DAY} }} modulo_temp_variable = {{ mdr_dg_m = 30 }}
    if = {{ limit = {{ check_variable = {{ mdr_dg_m = 6 }} }} mdr_diag_debt = yes }}
    if = {{ limit = {{ mdr_start_2020 = yes }}
        if = {{ limit = {{ check_variable = {{ {DAY} = 32 }} }} mdr_diag_past_focuses = yes }}
        set_temp_variable = {{ mdr_dg_m = {DAY} }} modulo_temp_variable = {{ mdr_dg_m = 30 }}
        if = {{ limit = {{ check_variable = {{ mdr_dg_m = 5 }} has_game_rule = {{ rule = mdr_rule_world_events option = historical }} }} mdr_diag_calendar_wars = yes }}
    }}
    else_if = {{ limit = {{ check_variable = {{ {DAY} > 236 }} check_variable = {{ {DAY} < 300 }} }} mdr_diag_forced_wars = yes }}
}}""")
t = "# Generated by herramientas/make_diag_guerras.py. Do not edit by hand.\n" + "\n\n".join(fmt(x) for x in out) + "\n"
assert t.count("{") == t.count("}")
(ROOT / "common/scripted_effects/mdr_diag_guerras.txt").write_text(t, encoding="utf-8", newline="\n")
print(f"{len(WARS)} guerras en el calendario, {len(SLOT)} forzadas mas Ucrania y OTAN, {must} enfoques que tienen que estar pasados, {len(t) // 1024} KB")
