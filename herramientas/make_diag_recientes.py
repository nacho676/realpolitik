"""Pruebas de lo mas nuevo dentro del diagnostico de siempre (regla "Modo diagnostico: Activado"). Todo es automatico, no hay nada que tocar.

- Inicio de 2000, dias 2 a 14: fuerza la cadena rusa y los ultimatums historicos (primero como decide la IA, despues aceptandolos todos) y mira los cambios de gobierno.
- Inicio de 2020: no fuerza nada, para no cambiar la historia. Mira tacticas, OTSC y organizaciones a los pocos dias, si Rusia llega lista a la guerra en su fecha
  (mdr_dq_russia) y como termino cada ultimatum 20 dias despues de mandarse. Sirve tambien en una partida guardada.
Lineas "MDR DIAG OK / FALLA Recientes", "... Rusia" y "... Ultimatums"; en 2000, al final, "MDR DIAG RECIENTES FIN". Las resume revisar_logs.pl.
Escribe common/scripted_effects/mdr_diag_recientes.txt y common/on_actions/mdr_diag_recientes_on_actions.txt (no editar a mano).
    python herramientas/make_diag_recientes.py      (despues de make_ultimatos_historicos.py, make_2020_after.py o make_orgs.py)
"""
import re
from datetime import date, timedelta
from mdr_gen import HIST, ROOT, Mod

m = Mod("mdr_dq", "make_diag_recientes.py")
DAY = "global.mdr_diag_days"
ok = lambda s, k="Recientes": f'add_to_variable = {{ global.mdr_dq_ok = 1 }} log = "MDR DIAG OK {k}: {s} [GetDateText]"'
bad = lambda s, k="Recientes": f'add_to_variable = {{ global.mdr_dq_bad = 1 }} log = "MDR DIAG FALLA {k}: {s} [GetDateText]"'
def test(cond, what, k="Recientes"): return f"if = {{ limit = {{ {cond} }} {ok(what, k)} }} else = {{ {bad(what, k)} }}\n"
def info(s): return f'log = "MDR DIAG INFO Recientes: {s} [GetDateText]"\n'
def need(tags, body): return f"if = {{ limit = {{ {' '.join(f'country_exists = {t}' for t in tags)} }}\n{body} }} else = {{ {info('no existe ' + ' o '.join(tags) + ', prueba salteada')} }}\n"
flag = lambda f: f"has_global_flag = {f}"

# The rows of the historical ultimatums, from the file they generate: nothing to keep in step by hand.
src = (ROOT / "common/scripted_effects/mdr_hul.txt").read_text(encoding="utf-8")
ev = (ROOT / "events/mdr_hul_events.txt").read_text(encoding="utf-8")
ROWS = re.findall(r"limit = \{ NOT = \{ has_global_flag = mdr_hul_s_(\w+) \}.*?\n\t+(\w{3}) = \{ country_event = \{ id = mdr_hul\.(\d+) hours = 1 \} \}", src, re.S)
assert len(ROWS) >= 9, ROWS
out = {}
def yes_body(i): return re.search(rf"(?ms)^mdr_hul_{i}_yes = \{{(.*?)^\}}", src)[1]
target, gov = {}, {}
for i, s, n in ROWS:
    a = re.search(rf"id = mdr_hul\.{n}\n.*?(\w{{3}}) = \{{ country_event = \{{ id = mdr_hul\.{int(n) + 1} ", ev, re.S); target[i] = a[1]
    g = re.search(r"rul_party_temp = (\d+)", yes_body(i)); who = re.search(r'name = "([^"]+)"', yes_body(i))
    if g: gov[i] = (g[1], who[1])
assert len(gov) == 5, gov
history_yes = {i for i, s, n in ROWS if re.search(rf"id = mdr_hul\.{int(n) + 1}\n.*?ai_chance = \{{ base = (\d+) \}}", ev, re.S)[1] != "0"}

# ---- what must already be there: both starts, eight days after the first look (also in a save from before this test existed)
seen = ("set_temp_variable = { mdr_dq_n = 0 } every_country = { limit = { exists = yes NOT = { has_country_flag = mdr_tactics_done } } add_to_temp_variable = { mdr_dq_n = 1 } }\n"
    + test("check_variable = { mdr_dq_n < 1 }", "tacticas preferidas: todos los paises las tienen desbloqueadas (faltan [?mdr_dq_n|0])")
    + f"if = {{ limit = {{ mdr_start_2020 = yes check_variable = {{ {DAY} < 40 }} }} " + test("check_variable = { global.month > 7 }", "mes interno del inicio de 2020: agosto o despues ([?global.month|0])") + "}\n"
    + need(["SOV", "BLR"], "if = { limit = { date < 2022.2.24 SOV = { is_ai = yes } BLR = { is_ai = yes } } SOV = { " + test("is_in_faction_with = BLR", "Rusia y Bielorrusia en la OTSC") + "} }\n")
    + f"if = {{ limit = {{ mdr_start_2020 = yes check_variable = {{ {DAY} < 40 }} }} mdr_orgs_2020_check = yes " + test("NOT = { check_variable = { global.mdr_org_bad > 0 } }", "organizaciones regionales en 2020 ([?global.mdr_org_bad|0] fallas)") + "}\n")
out[2] = "set_variable = { global.mdr_dq_ok = 0 } set_variable = { global.mdr_dq_bad = 0 }\n"
# ---- days 5 to 8: the road to the war of Ukraine, event by event, with the choices of the AI
UA = ["SOV", "UKR", "USA"]
CLEAN = " ".join(f"clr_global_flag = mdr_aft_{k}_{x}" for k in ("ok", "no") for x in ("ukr_dr", "ukr_w", "ukr_dem", "ukr2")) + " "
WG = "if = { limit = { has_wargoal_against = UKR } remove_wargoal = { type = take_state_focus target = UKR } } "
out[5] = need(UA, CLEAN + "SOV = { country_event = { id = mdr_aft.76 hours = 1 } }\n")
out[6] = need(UA, "if = { limit = { SOV = { is_ai = yes } USA = { is_ai = yes } UKR = { is_ai = yes } }\n"
    + test(flag("mdr_aft_ok_ukr_dr") + " NOT = { " + flag("mdr_aft_no_ukr2") + " }", "Rusia publica sus exigencias y Estados Unidos no firma") + "}\n"
    + "SOV = { country_event = { id = mdr_aft.78 hours = 1 } }\n")
out[7] = need(UA, "if = { limit = { SOV = { is_ai = yes } }\n" + test("SOV = { has_wargoal_against = UKR } " + flag("mdr_aft_ok_ukr_w"), "la negativa le da a Rusia la justificacion de guerra")
    + "}\n" + need(["BLR"], "BLR = { " + test("OR = { gives_military_access_to = SOV is_in_faction_with = SOV }", "Bielorrusia deja pasar al ejercito ruso") + "}\n") + "UKR = { country_event = { id = mdr_aft.79 hours = 1 } }\n")
out[8] = need(UA, "if = { limit = { UKR = { is_ai = yes } }\n" + test(flag("mdr_aft_ok_ukr_dem"), "Ucrania rechaza las exigencias finales") + "}\n"
    # The other road, straight away: Ukraine signs.
    + "SOV = { mdr_aft_ukr_deal = yes }\n" + test("UKR = { has_idea = mdr_aft_ukr_neutral } NOT = { SOV = { has_wargoal_against = UKR } } " + flag("mdr_aft_no_ukr2"), "si Ucrania firma, queda neutral y Rusia pierde la justificacion")
    + "UKR = { NATO_join = yes }\n" + test("UKR = { NOT = { has_idea = NATO_member } NOT = { can_join_NATO = yes } }", "Ucrania neutral no puede entrar en la OTAN")
    + "UKR = { remove_ideas = mdr_aft_ukr_neutral clr_country_flag = mdr_aft_ukr_signed } SOV = { " + WG + "} " + CLEAN + "\n")
# ---- days 5 to 13: historical ultimatums. First what history did (AI against AI), then everybody gives in.
out[5] += "".join(need([s, target[i]], f"{s} = {{ country_event = {{ id = mdr_hul.{n} hours = 2 }} }}\n") for i, s, n in ROWS)
out[7] += need(["CUB", "USA"], "if = { limit = { CUB = { is_ai = yes } USA = { is_ai = yes } }\n" + test("CUB = { has_idea = mdr_hul_oil }", "Cuba no cede y empieza el bloqueo petrolero") + "}\n")
for i, s, n in ROWS:
    if i in gov and i not in history_yes:
        t = target[i]; p, w = gov[i]
        out[7] += need([s, t], f"if = {{ limit = {{ {t} = {{ is_ai = yes }} {s} = {{ is_ai = yes }} }}\n" + test(f'{t} = {{ NOT = {{ has_country_leader = {{ name = "{w}" ruling_only = yes }} }} }}', f"{t} no cede si decide la IA ({i})") + "}\n")
    elif i in gov:
        t = target[i]; p, w = gov[i]
        out[7] += need([s, t], f"if = {{ limit = {{ {t} = {{ is_ai = yes }} {s} = {{ is_ai = yes }} }}\n" + test(f'{t} = {{ check_variable = {{ ruling_party = {p} }} has_country_leader = {{ name = "{w}" ruling_only = yes }} }}', f"{t} cede como en la historia ({i})") + "}\n")
out[9] = "".join(need([s, target[i]], f"{target[i]} = {{ mdr_hul_{i}_yes = yes }}\n") for i, s, n in ROWS)
def governs(when): return "".join(need([target[i]], f"{target[i]} = {{\n" + test(f'check_variable = {{ ruling_party = {p} }} has_country_leader = {{ name = "{w}" ruling_only = yes }}',
    f"{target[i]} {when} ([This.GetLeader], partido [?ruling_party|0])") + "}\n") for i, (p, w) in gov.items())
out[11] = governs("cambio de partido y de lider") + need(["CUB"], test("CUB = { NOT = { has_idea = mdr_hul_oil } }", "Cuba firma y termina el bloqueo petrolero"))
# A vote the next day: the table of real winners must not bring the old party back.
out[11] += "".join(need([t], f"{t} = {{ " + test("has_country_flag = mdr_hul_new_gov", f"{t} queda fuera de la tabla de ganadores reales") + "}\n") for t in ("IRQ", "VEN", "CUB"))
# ---- day 12: the 24 decisions of the countries with a tree of our own (make_country_decisions.py), forced: spirit, or money that moves
cds = (ROOT / "common/scripted_effects/mdr_country_decisions.txt").read_text(encoding="utf-8")
FX = re.findall(r"(?ms)^mdr_cd_fx_(\w+) = \{(.*?)^\}", cds); assert len(FX) == 25, len(FX)
CT = dict(re.findall(r"mdr_cd_(\w+)_category = \{ .*?original_tag = (\w+)", re.sub(r"\s+", " ", (ROOT / "common/decisions/categories/mdr_country_categories.txt").read_text(encoding="utf-8"))))
out[12] = ""
for i, b in FX:
    t = CT[i[:3]]; spirits = re.findall(r"idea = (mdr_cds_\w+)", b)
    look = " ".join(f"has_idea = {x}" for x in spirits) or "NOT = { check_variable = { treasury = mdr_dq_t } }"
    out[12] += need([t], f"{t} = {{ set_temp_variable = {{ mdr_dq_t = treasury }} mdr_cd_fx_{i} = yes " + ("" if i == "saf_grey_end" else test(look, f"decision {i} de {t}: se aplica")) + "}\n")
out[14] = governs("sigue con el gobierno nuevo a los cinco dias") + """log = "MDR DIAG RECIENTES FIN: [?global.mdr_dq_bad|0] fallas, [?global.mdr_dq_ok|0] bien [GetDateText]"
"""

# ---- 2020 with the normal diagnosis: nothing forced, only looked at on its date
BORDER = "653 656 667 669 1172 1174 704"
steps = [150, 130, 110, 90, 70, 50, 30, 10]
count = "set_variable = { global.mdr_dq_div = 0 } " + " ".join(f"{'if' if k == 0 else 'else_if'} = {{ limit = {{ num_divisions_in_states = {{ count > {c} states = {{ {BORDER} }} }} }} set_variable = {{ global.mdr_dq_div = {c} }} }}" for k, c in enumerate(steps))
R = lambda cond, what: test(cond, what, "Rusia")
def on(key, day, end, body): return f"if = {{ limit = {{ NOT = {{ {flag('mdr_dq_r_' + key)} }} date > {day} date < {end} }} set_global_flag = mdr_dq_r_{key}\n{body} }}\n"
LOGN = 'log = "MDR DIAG INFO Rusia: mas de [?global.mdr_dq_div|0] divisiones de [?num_divisions|0] en la frontera con Ucrania [GetDateText]"\n'
OURS = lambda *s: " ".join(f"{x} = {{ is_controlled_by = UKR }}" for x in s)
WHERE = ("set_temp_variable = { mdr_dq_n = 0 } every_state = { limit = { is_owned_by = UKR is_controlled_by = SOV } add_to_temp_variable = { mdr_dq_n = 1 } } UKR = { set_variable = { global.mdr_dq_div = num_divisions } "
         'log = "MDR DIAG INFO Rusia: controla [?mdr_dq_n|0] regiones de Ucrania, que tiene [?num_divisions|0] divisiones [GetDateText]" }\n')
russia = (on("0", "2021.11.3", "2021.12.10", f"SOV = {{ {count} {LOGN} }}")
    + on("1", "2021.12.21", "2022.1.20", R(flag("mdr_aft_ok_ukr_dr"), "publico sus exigencias en diciembre") + f"SOV = {{ {count} {LOGN} }}")
    + on("2", "2022.1.30", "2022.2.18", R("SOV = { has_wargoal_against = UKR }", "tiene la justificacion de guerra en enero") + f"SOV = {{ {count} {LOGN} }}")
    + on("3", "2022.2.19", "2022.2.23", f"SOV = {{ {count} {LOGN} }}" + R("check_variable = { global.mdr_dq_div > 69 }", "junto el ejercito en la frontera (mas de [?global.mdr_dq_div|0])")
         + need(["BLR"], R("SOV = { is_in_faction_with = BLR }", "la OTSC sigue viva con Bielorrusia")) + need(["RAJ"], R("RAJ = { is_faction_leader = no }", "los BRICS no son una faccion")))
    + on("4", "2022.2.26", "2022.3.20", R("SOV = { has_war_with = UKR }", "empezo la guerra en su fecha") + R("NOT = { SOV = { has_war_with = USA } }", "la OTAN no entro")
         + R("UKR = { SOV = { has_country_flag = mdr_aft_rail@PREV } }", "el freno de la guerra se puede leer"))
    + on("5", "2022.3.14", "2022.3.28", WHERE + R("UKR = { controls_province = 525 } " + OURS("695", "333", "1087", "699"), "a las tres semanas Kiev, Odesa, Dnipro y Vinnytsia son ucranianas") + R("UKR = { num_divisions > 47 }", "Ucrania conserva mas de 47 divisiones ([?global.mdr_dq_div|0])"))
    + on("6", "2022.4.11", "2022.4.30", WHERE + R(OURS("695", "333", "1087", "699", "1089"), "el centro y Odesa siguen ucranianos") + R("SOV = { has_war_with = UKR }", "la guerra sigue"))
    + on("7", "2022.7.10", "2022.8.10", WHERE + R(OURS("698", "697", "1088", "1249"), "Ucrania recupero el norte peleando") + R("1076 = { is_controlled_by = SOV } 1085 = { is_controlled_by = SOV }", "Lugansk y Jerson son rusos") + R(OURS("698", "695", "1087", "1089"), "no volvio a cruzar la linea"))
    + on("8", "2022.12.10", "2023.1.20", WHERE + R(OURS("698", "695", "696", "1086"), "Jarkov, Mykolaiv, Kiev y Odesa son ucranianas") + R("SOV = { has_war_with = UKR }", "la guerra sigue a fin de ano")))
eff = "# Automatic quick test of the newest systems: 14 days, nothing to press.\nmdr_dq_daily = {\n" + "".join(f"if = {{ limit = {{ check_variable = {{ {DAY} = {d} }} }}\n{b} }}\n" for d, b in sorted(out.items())) + "}\n"
# How each ultimatum of the 2020 start ended, twenty days later. Only between AI: a player chooses.
late = ""
for i, s_, n in ROWS:
    y = re.search(rf"has_global_flag = mdr_hul_s_{i} \}} date > (\d+)\.(\d+)\.(\d+)", src); d = date(*map(int, y.groups())); t = target[i]
    if d < date(2020, 8, 17): continue
    a, b = d + timedelta(days=20), d + timedelta(days=43); f = lambda x: f"{x.year}.{x.month}.{x.day}"
    cond = {"cub": f"{t} = {{ has_idea = mdr_hul_oil }}"}.get(i) or (f'{t} = {{ NOT = {{ has_country_leader = {{ name = "{gov[i][1]}" ruling_only = yes }} }} }}' if i in gov else f"NOT = {{ {flag('mdr_hul_ok_' + i)} }}")
    late += on("u_" + i, f(a), f(b), need([s_, t], f"if = {{ limit = {{ {s_} = {{ is_ai = yes }} {t} = {{ is_ai = yes }} }}\n" + test(flag("mdr_hul_s_" + i) + " " + cond, f"{s_} a {t} ({i}): se mando y termino como en la historia", "Ultimatums") + "}\n"))
eff += f"""
# Both starts, once: things that must simply be there.
mdr_dq_seen = {{
    if = {{ limit = {{ NOT = {{ {flag('mdr_dq_first')} }} }} set_global_flag = mdr_dq_first }}
    else_if = {{ limit = {{ has_global_flag = {{ flag = mdr_dq_first days > 8 }} NOT = {{ {flag('mdr_dq_second')} }} }} set_global_flag = mdr_dq_second
    {seen} }}
}}
# 17 August 2020: how the historical ultimatums ended.
mdr_dq_late = {{ if = {{ limit = {{ {HIST} }}
{late} }} }}
"""
eff += f"\n# 17 August 2020 with the normal diagnosis: only looks. AI Russia, AI Ukraine, historical events.\nmdr_dq_russia = {{ if = {{ limit = {{ {HIST} country_exists = SOV country_exists = UKR SOV = {{ is_ai = yes }} UKR = {{ is_ai = yes }} USA = {{ is_ai = yes }} NOT = {{ {flag('mdr_aft_no_ukr2')} }} }}\n{russia} }} }}"
m.write("common/scripted_effects/mdr_diag_recientes.txt", eff)
m.write("common/on_actions/mdr_diag_recientes_on_actions.txt", f"""on_actions = {{ on_daily_USA = {{ effect = {{ if = {{ limit = {{ mdr_diag_on = yes }}
    if = {{ limit = {{ NOT = {{ mdr_start_2020 = yes }} check_variable = {{ {DAY} < 15 }} }} mdr_dq_daily = yes }}
    if = {{ limit = {{ NOT = {{ {flag('mdr_dq_second')} }} }} mdr_dq_seen = yes }}
    if = {{ limit = {{ mdr_start_2020 = yes date > 2021.11.3 date < 2023.1.21 }} mdr_dq_russia = yes }}
    if = {{ limit = {{ mdr_start_2020 = yes date > 2023.8.1 date < 2027.2.1 }} mdr_dq_late = yes }}
}} }} }} }}""")
print(len(ROWS), "ultimatums,", eff.count("MDR DIAG OK"), "controles; ceden en la historia:", " ".join(sorted(history_yes)))
