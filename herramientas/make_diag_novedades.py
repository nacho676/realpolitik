"""Pruebas automaticas de lo nuevo de la 1.2.7 que las otras pruebas no miran. Solo con la regla "Modo diagnostico".

Escribe common/scripted_effects/mdr_diag_novedades.txt y common/on_actions/mdr_diag_novedades_on_actions.txt (no editar a mano).
- Los dos inicios, dia 2: ventana de bienvenida y caminos de la IA. Dia 4: arsenales nucleares.
- Los dos inicios, dias 35, 100 y 161: presupuestos, Artsaj, superficie y gasto extraordinario de todos los paises (solo mira).
- Inicio de 2000, dias 160 a 162 (despues del boton de ultimatum y antes de los ocho paises con arbol): fuerza cada situacion, mira el resultado
  y la deshace: deuda, precios fijos, salto de PIB, leyes y multinacionales, desarrollo humano y las exigencias de guerra, nuclear, embargo y estrecho.
Lineas "MDR DIAG OK / FALLA Novedades" y al final "MDR DIAG NOVEDADES FIN" en game.log; las resume revisar_logs.pl.
"""
import re

from mdr_gen import ROOT, fmt

DAY = "global.mdr_diag_days"
at = lambda d, body, extra="": f"if = {{ limit = {{ check_variable = {{ {DAY} = {d} }} {extra} }} {body} }}\n"
ok = lambda s: f'log = "MDR DIAG OK Novedades: {s} [GetDateText]"'
bad = lambda s: f'add_to_variable = {{ global.mdr_dn_bad = 1 }} log = "MDR DIAG FALLA Novedades: {s} [GetDateText]"'
test = lambda cond, what, val="": f"if = {{ limit = {{ {cond} }} {ok(what + val)} }} else = {{ {bad(what + val)} }}\n"
in_ = lambda t, body: f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ {body} }} }} else = {{ log = \"MDR DIAG INFO Prueba salteada (no existe {t}): novedades\" }}\n"
gt = lambda v, x: f"check_variable = {{ {v} > {x} }}"
lt = lambda v, x: f"check_variable = {{ {v} < {x} }}"
say = lambda s: f'log = "MDR DIAG PRUEBA Novedades: {s}"\n'
out = []

# ---- day 2: welcome window and AI paths. The flags come from the generated on_actions, so a new path is covered by itself.
src = (ROOT / "common/on_actions/mdr_ai_paths_on_actions.txt").read_text(encoding="utf-8")
flags = {}
for c, p in re.findall(r"set_global_flag = mdr_path_([a-z]+)_(\w+)", src):
    flags.setdefault(c, []).append(p) if p not in flags.get(c, []) else None
assert len(flags) == 8, flags.keys()
body = "every_country = { limit = { is_ai = no } " + test("has_country_flag = mdr_welcome_seen", "salio la ventana de bienvenida") + "}\n"
for c, ps in flags.items():
    rule = f"mdr_rule_path_{c}"
    count = f"set_temp_variable = {{ mdr_dn_n = 0 }} " + " ".join(f"if = {{ limit = {{ has_global_flag = mdr_path_{c}_{p} }} add_to_temp_variable = {{ mdr_dn_n = 1 }} }}" for p in ps)
    body += count + f" if = {{ limit = {{ has_game_rule = {{ rule = {rule} option = historical }} }} " + test(lt("mdr_dn_n", 1), f"camino de la IA {c}: historico, sin marcas") + "}\n"
    body += "else = { " + test(lt("mdr_dn_n", 2), f"camino de la IA {c}: una marca como mucho", " ([?mdr_dn_n|0])") + "}\n"
    for p in ps:
        body += (f"if = {{ limit = {{ has_game_rule = {{ rule = {rule} option = {p} }} NOT = {{ mdr_start_2020 = yes }} }} "
                 + test(f"has_global_flag = mdr_path_{c}_{p}", f"camino de la IA {c}: quedo elegido {p}") + "}\n")
out.append("mdr_dn_first = {\n" + body + "}")

# ---- day 4: nobody lost its arsenal (mdr_nukes.txt, mar_aire_2020.py)
out.append("mdr_dn_nukes = {\n" + "".join(in_(t, test("OR = { has_equipment = { nuclear_missile_equipment > 0 } has_equipment = { nuclear_ballistic_missile_equipment > 0 } }",
    f"arsenal nuclear de {t}")) for t in "USA SOV ENG FRA CHI RAJ PAK ISR".split())
    # What the box of the Politics window says: a sum must show one number (mdr_nukes_loc.txt).
    + "".join(f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ log = \"MDR DIAG INFO Casilla nuclear de {t}: [This.mdr_nuke_number] (ICBM [?num_equipment@nuclear_missile_equipment|0], IRBM [?num_equipment@nuclear_ballistic_missile_equipment|0])\" }} }}\n" for t in "USA SOV CHI PAK".split()) + "}")

# ---- the whole world, only looking
out.append("""mdr_dn_world = {
    set_temp_variable = { mdr_dn_def = 0 } set_temp_variable = { mdr_dn_area = 0 } set_temp_variable = { mdr_dn_add = 0 } set_temp_variable = { mdr_dn_reb = 0 }
    every_country = { limit = { exists = yes check_variable = { gdp_total > 0.01 } }
        set_temp_variable = { mdr_dn_y = { value = treasury_rate add = additional_expenses_rate multiply = 5200 divide = { value = gdp_total clamp = { min = 0.01 max = 1000000 } } } }
        if = { limit = { check_variable = { gdp_total > 14 } has_war = no check_variable = { mdr_dn_y < -23 } }
            add_to_temp_variable = { mdr_dn_def = 1 } log = "MDR DIAG DETALLE pierden mas de 23% del PIB por ano: [This.GetName]" }
        if = { limit = { NOT = { has_variable = mdr_gdp_target } check_variable = { mdr_dn_y < -300 } }
            add_to_temp_variable = { mdr_dn_reb = 1 } log = "MDR DIAG DETALLE sin PIB real y con gasto absurdo: [This.GetName]" }
        if = { limit = { has_variable = mdr_area_states NOT = { check_variable = { mdr_area_states = num_owned_states } } }
            add_to_temp_variable = { mdr_dn_area = 1 } log = "MDR DIAG DETALLE superficie vieja: [This.GetName]" }
        set_temp_variable = { mdr_dn_x = { value = gdp_total multiply = 0.04 } }
        if = { limit = { check_variable = { gdp_total > 14 } check_variable = { additional_expenses_rate > mdr_dn_x } }
            add_to_temp_variable = { mdr_dn_add = 1 } log = "MDR DIAG DETALLE gasto extraordinario absurdo: [This.GetName]" }
    }
""" + test(lt("mdr_dn_def", 9), "pocos paises en paz pierden mas de 23% del PIB por ano", " ([?mdr_dn_def|0])")
    + test(lt("mdr_dn_reb", 1), "ningun rebelde o pais nuevo gasta varias veces su PIB", " ([?mdr_dn_reb|0])")
    + test(lt("mdr_dn_area", 1), "la superficie de cada pais cuenta sus estados de hoy", " ([?mdr_dn_area|0])")
    + test(lt("mdr_dn_add", 1), "nadie muestra un gasto extraordinario absurdo", " ([?mdr_dn_add|0])")
    + "if = { limit = { NOT = { mdr_start_2020 = yes } check_variable = { global.mdr_ree_demand > 0 } } set_temp_variable = { mdr_dn_x = { value = global.mdr_ree_supply divide = global.mdr_ree_demand } } "
    + test("check_variable = { mdr_dn_x > 1.1 } check_variable = { mdr_dn_x < 3.7 }", "tierras raras: el mundo produce algo mas de lo que gasta", " ([?global.mdr_ree_supply|0] contra [?global.mdr_ree_demand|0], precio [?global.mdr_ree_price|2])") + "}\n"
    + "if = { limit = { country_exists = NKR NKR = { check_variable = { gdp_total > 0.01 } } } NKR = { set_temp_variable = { mdr_dn_x = { value = gdp_total multiply = 2.7 } } "
    + test("NOT = { check_variable = { debt > mdr_dn_x } }", "la deuda de Artsaj no se dispara", " ([?debt|2] con PIB [?gdp_total|2])") + "} }\n}")

# ---- debt: Paraguay gets a debt of eight times its GDP, falls to the crisis step by step, and comes back
keep = "debt mdr_debt_level mdr_debt_risk mdr_unrest_hidden".split()
save = lambda vs: " ".join(f"set_variable = {{ mdr_dn_s_{v} = {v} }}" for v in vs) + "\n"
back = lambda vs: " ".join(f"set_variable = {{ {v} = mdr_dn_s_{v} }} clear_variable = mdr_dn_s_{v}" for v in vs) + "\n"
months = lambda n: f"for_loop_effect = {{ start = 0 end = {n} value = mdr_dn_i mdr_debt_monthly = yes ingame_update_setup = yes }}\n"
out.append("mdr_dn_debt = {\n" + say("Paraguay recibe una deuda de ocho veces su PIB") + in_("PAR", save(keep)
    + "set_variable = { debt = { value = gdp_total multiply = 8 } } ingame_update_setup = yes\n" + months(16)
    + test(gt("mdr_debt_level", 2) + " has_dynamic_modifier = { modifier = mdr_debt_crisis }", "con una deuda enorme se llega a la crisis, con su espiritu", " (nivel [?mdr_debt_level|0], riesgo [?mdr_debt_risk|0])")
    + "set_variable = { debt = { value = gdp_total multiply = 0.03 } } ingame_update_setup = yes\n" + months(22)
    + test(lt("mdr_debt_level", 1) + " NOT = { has_dynamic_modifier = { modifier = mdr_debt_crisis } } NOT = { has_dynamic_modifier = { modifier = mdr_debt_risky } }",
           "al pagarla se sale de la crisis y se va el espiritu", " (nivel [?mdr_debt_level|0], riesgo [?mdr_debt_risk|0])")
    + back(keep) + "mdr_debt_apply = yes ingame_update_setup = yes") + "}")

# ---- fixed prices and a jump of GDP in a tiny economy
gd = "gdp_total mdr_gdp_calib mdr_gdp_peak mdr_gdp_states".split()
out.append("mdr_dn_small = {\n" + say("Comoras compra algo carisimo y duplica su PIB en un dia") + in_("COM", save(["treasury"])
    + "set_variable = { treasury = { value = gdp_total multiply = -4 } } mdr_small_price_cap = yes set_temp_variable = { mdr_dn_x = { value = gdp_total multiply = -0.08 } }\n"
    + test("OR = { is_ai = no " + gt("treasury", "mdr_dn_x") + " }", "una compra le cuesta a un pais chico una parte chica del PIB", " ([?treasury|3] con PIB [?gdp_total|2])")
    + back(["treasury"]) + save(gd)
    + "set_variable = { mdr_gdp_peak = gdp_total } set_variable = { mdr_gdp_states = num_controlled_states } set_temp_variable = { mdr_dn_x = { value = gdp_total multiply = 1.09 } }\n"
    + "multiply_variable = { gdp_total = 2 } mdr_gdp_one_building = yes\n"
    + test(lt("gdp_total", "mdr_dn_x"), "un edificio no duplica el PIB de un pais chico", " ([?gdp_total|2])") + back(gd)) + "}")

# ---- laws and multinationals: who can pay, and the exact price (mdr_mnc.txt)
def pay(level, call, law, price, what):
    return (f"set_temp_variable = {{ mdr_strat_target = {level} }} mdr_{law}_set = yes set_variable = {{ mdr_dn_pp = political_power }} {call} = yes subtract_from_variable = {{ mdr_dn_pp = political_power }}\n"
            + test(gt("mdr_dn_pp", price - 0.6) + " " + lt("mdr_dn_pp", price + 0.6), what, " ([?mdr_dn_pp|1])"))
def can(level, pp, trig, law, want, what):
    return (f"set_temp_variable = {{ mdr_strat_target = {level} }} mdr_{law}_set = yes set_temp_variable = {{ mdr_dn_a = {{ value = {pp} subtract = political_power }} }} add_political_power = mdr_dn_a\n"
            + test(f"{trig} = {'yes' if want else 'no'}", what))
laws = lambda law, names: " ".join(f"if = {{ limit = {{ has_idea = mdr_{law}_{n} }} set_variable = {{ mdr_dn_{law} = {i} }} }}" for i, n in enumerate(names, 1)) + "\n"
undo = lambda law: f"set_temp_variable = {{ mdr_strat_target = mdr_dn_{law} }} mdr_{law}_set = yes clear_variable = mdr_dn_{law}\n"
out.append("mdr_dn_laws = {\n" + say("Honduras cambia sus leyes de inversion y de recursos") + in_("HON", "set_variable = { mdr_dn_pp0 = political_power } add_political_power = 400\n"
    + laws("inv", ("open", "approval", "partner", "banned")) + laws("res", ("free", "royalties", "mixed", "state"))
    + pay(1, "mdr_mnc_pay_invite", "inv", 25, "invitar con inversion abierta cuesta 25") + pay(2, "mdr_mnc_pay_invite", "inv", 33, "invitar con aprobacion cuesta 33")
    + pay(3, "mdr_mnc_pay_invite", "inv", 41, "invitar con socio local cuesta 41")
    + pay(1, "mdr_mnc_pay_nat_ext", "res", 50, "expropiar con concesion libre cuesta 50") + pay(2, "mdr_mnc_pay_nat_ext", "res", 39, "expropiar con regalias altas cuesta 39")
    + pay(3, "mdr_mnc_pay_nat_ext", "res", 33, "expropiar con empresa mixta cuesta 33")
    + can(1, 28, "mdr_mnc_can_pay_invite", "inv", 1, "con 28 de poder politico se puede invitar si la inversion es abierta")
    + can(2, 28, "mdr_mnc_can_pay_invite", "inv", 0, "con 28 no alcanza si hace falta aprobacion") + can(3, 37, "mdr_mnc_can_pay_invite", "inv", 0, "con 37 no alcanza si hace falta socio local")
    + can(1, 45, "mdr_mnc_can_pay_nat_ext", "res", 0, "con 45 no se puede expropiar con concesion libre") + can(3, 45, "mdr_mnc_can_pay_nat_ext", "res", 1, "con 45 se puede expropiar con empresa mixta")
    + undo("inv") + undo("res") + "set_temp_variable = { mdr_dn_a = { value = mdr_dn_pp0 subtract = political_power } } add_political_power = mdr_dn_a") + "}")

# ---- human development: worse health lowers the index, better raises it, and the effects have the right sign (mdr_hdi.txt)
hd = "health_law mdr_hdi_lag".split()
out.append("mdr_dn_hdi = {\n" + say("Colombia pasa por la peor y la mejor ley de salud") + in_("COL", save(hd)
    + "set_variable = { health_law = 1 } mdr_hdi_monthly = yes set_variable = { mdr_dn_low = mdr_hdi } set_variable = { health_law = 6 } mdr_hdi_monthly = yes\n"
    + test(gt("mdr_hdi", "mdr_dn_low"), "mejor salud sube el desarrollo humano", " (de [?mdr_dn_low|3] a [?mdr_hdi|3])")
    + "set_variable = { mdr_hdi_lag = 0.08 } mdr_hdi_effects_update = yes\n"
    + test(" ".join((lt("mdr_hdi_fx_corr", 0), gt("mdr_hdi_fx_drift", 0), lt("mdr_hdi_fx_train", 0))), "mejorar abarata la lucha contra la corrupcion, protege de la deriva y acelera el entrenamiento")
    + "set_variable = { mdr_hdi_lag = -0.08 } mdr_hdi_effects_update = yes\n"
    + test(" ".join((gt("mdr_hdi_fx_corr", 0), lt("mdr_hdi_fx_drift", 0), gt("mdr_hdi_fx_train", 0))), "empeorar hace lo contrario")
    + back(hd) + "mdr_hdi_monthly = yes") + "}")

# ---- ultimatum: the four demands that the forced ultimatum over a state does not try. Day 160 sets them up, 161 fulfils, 162 looks and cleans.
events = []
def answer(who, to, k, more=""):   # in an event, so ROOT is the country that gives way, as in the game
    n = len(events) + 1
    events.append(f"country_event = {{ id = mdr_dnov.{n} hidden = yes is_triggered_only = yes immediate = {{ {who} = {{ save_event_target_as = mdr_uld_s }} "
                  f"set_variable = {{ mdr_ult_sender = {who}.id }} set_variable = {{ mdr_uldr_type = {k} }} {more} mdr_uld_fulfil = yes }} }}")
    return f"if = {{ limit = {{ country_exists = {who} country_exists = {to} }} {to} = {{ country_event = {{ id = mdr_dnov.{n} }} }} }}\n"
out.append("mdr_dn_uld_set = {\n" + say("seis exigencias de ultimatum: guerra, nuclear, embargo, estrecho, gobierno y ejercito")
    + "if = { limit = { country_exists = HON country_exists = NIC } HON = { set_country_flag = { flag = mdr_ult_hit days = 40 value = 1 } declare_war_on = { target = NIC type = topple_government } } }\n"
    + 'if = { limit = { has_dlc = "By Blood Alone" country_exists = VEN country_exists = COL } VEN = { send_embargo = COL } }\n'
    + "if = { limit = { country_exists = EGY mdr_straits_on = yes NOT = { has_global_flag = mdr_strait_2_closed } } EGY = { set_temp_variable = { mdr_strait_id = 2 } mdr_strait_close = yes } }\n}")
out.append("mdr_dn_uld_do = {\n"
    + "if = { limit = { country_exists = HON country_exists = NIC } HON = { " + test("has_war_with = NIC", "la guerra de prueba empezo") + "} }\n"
    + answer("USA", "HON", 1, "set_variable = { mdr_uldr_vic = NIC.id }")
    + answer("USA", "VEN", 3)
    + 'if = { limit = { has_dlc = "By Blood Alone" country_exists = VEN country_exists = COL } VEN = { ' + test("is_embargoing = COL", "el embargo de prueba empezo") + "} }\n"
    + 'if = { limit = { has_dlc = "By Blood Alone" } ' + answer("COL", "VEN", 4) + "}\n"
    # A new government in Panama and a smaller army in Ecuador, both undone on the spot or on day 162.
    + in_("PAN", "set_variable = { mdr_dn_party = ruling_party } set_temp_variable = { mdr_dn_g = 0 } if = { limit = { check_variable = { ruling_party = 0 } } set_temp_variable = { mdr_dn_g = 1 } } set_variable = { mdr_uldr_gov = mdr_dn_g }")
    + answer("USA", "PAN", 6)
    + in_("ECU", "set_variable = { mdr_dn_div = num_divisions }") + answer("USA", "ECU", 7)
    + "if = { limit = { country_exists = EGY EGY = { mdr_uld_has_strait = yes } } " + answer("ENG", "EGY", 5, "set_variable = { mdr_uldr_strait = 2 }") + "}\n"
    # The chance shown to the player: the United States looks at Panama without sending anything.
    + in_("USA", "if = { limit = { country_exists = PAN NOT = { has_country_flag = mdr_uld_pending } } set_variable = { mdr_uld_to = PAN.id } set_variable = { mdr_uld_i = 0 } mdr_uld_build = yes "
          + "".join(test(f"NOT = {{ check_variable = {{ mdr_uld_p{i} < 2 }} }} NOT = {{ check_variable = {{ mdr_uld_p{i} > 94 }} }}", f"probabilidad de la exigencia {i} entre 2 y 94", f" ([?mdr_uld_p{i}|0])") for i in range(1, 8)) + "}")
    + "}")
out.append("mdr_dn_uld_look = {\n"
    + "if = { limit = { country_exists = HON country_exists = NIC } HON = { " + test("NOT = { has_war_with = NIC }", "exigencia de paz: la guerra termino")
    + "clr_country_flag = mdr_ult_hit if = { limit = { has_war_with = NIC } white_peace = NIC } } }\n"
    + in_("VEN", test("has_idea = mdr_ult_inspections", "exigencia nuclear: llegaron los inspectores") + "if = { limit = { has_idea = mdr_ult_inspections } remove_ideas = mdr_ult_inspections }\n"
          + 'if = { limit = { has_dlc = "By Blood Alone" country_exists = COL } ' + test("NOT = { is_embargoing = COL }", "exigencia de embargo: se levanto") + "clr_country_flag = mdr_uld_embargo_word }")
    + in_("PAN", test("check_variable = { ruling_party = mdr_uldr_gov } has_idea = mdr_uld_imposed", "exigencia de gobierno: asumio otro partido") + "set_variable = { mdr_uldr_gov = mdr_dn_party } mdr_uld_new_government = yes " + test("check_variable = { ruling_party = mdr_dn_party }", "el gobierno anterior puede volver") + "if = { limit = { has_idea = mdr_uld_imposed } remove_ideas = mdr_uld_imposed }")
    + in_("ECU", test("OR = { check_variable = { mdr_dn_div < 1 } check_variable = { num_divisions < mdr_dn_div } } has_idea = mdr_uld_disarmed", "exigencia de ejercito: se disolvieron divisiones", " (de [?mdr_dn_div|0] a [?num_divisions|0])") + "if = { limit = { has_idea = mdr_uld_disarmed } remove_ideas = mdr_uld_disarmed }")
    + in_("EGY", test("NOT = { has_global_flag = mdr_strait_2_closed }", "exigencia de estrecho: Suez quedo abierto") + "clr_country_flag = mdr_uld_strait_word")
    + "}")

fin = ('if = { limit = { NOT = { check_variable = { global.mdr_dn_bad > 0 } } } log = "MDR DIAG NOVEDADES FIN: 0 fallas [GetDateText]" } '
       'else = { log = "MDR DIAG NOVEDADES FIN: [?global.mdr_dn_bad|0] fallas [GetDateText]" }')
Y2000 = "NOT = { mdr_start_2020 = yes }"
out.append("mdr_diag_novedades_daily = {\n" + at(2, "mdr_dn_first = yes") + at(4, "mdr_dn_nukes = yes") + "".join(at(d, "mdr_dn_world = yes") for d in (35, 100, 161))
    + at(160, "mdr_dn_uld_set = yes", Y2000) + at(161, "mdr_dn_uld_do = yes mdr_dn_debt = yes mdr_dn_small = yes mdr_dn_laws = yes mdr_dn_hdi = yes", Y2000)
    + at(162, "mdr_dn_uld_look = yes " + fin, Y2000) + at(161, fin, "mdr_start_2020 = yes") + "}")

HEAD = "# Generated by herramientas/make_diag_novedades.py. Do not edit by hand.\n"
text = HEAD + "\n\n".join(fmt(b).strip() for b in out) + "\n"
assert text.count("{") == text.count("}")
(ROOT / "common/scripted_effects/mdr_diag_novedades.txt").write_text(text, encoding="utf-8", newline="\n")
(ROOT / "common/on_actions/mdr_diag_novedades_on_actions.txt").write_text(HEAD + fmt("""on_actions = { on_daily_USA = { effect = {
    if = { limit = { mdr_diag_on = yes check_variable = { global.mdr_diag_days < 163 } } mdr_diag_novedades_daily = yes } } } }""").strip() + "\n", encoding="utf-8", newline="\n")
(ROOT / "events/mdr_diag_novedades_events.txt").write_text(HEAD + "add_namespace = mdr_dnov\n\n" + "\n\n".join(fmt(e).strip() for e in events) + "\n", encoding="utf-8", newline="\n")
print("pruebas de novedades:", text.count("MDR DIAG OK"), "comprobaciones")
