"""Pruebas de la 1.2.8 que las otras pruebas no miran. Solo con la regla "Modo diagnostico: Activado"; no abre ventanas y deshace lo que fuerza.

- Inicio de 2000: Yugoslavia conserva el nombre (dias 10 y 150), nucleo a 1.000 (20), capitales de Europa (22), ultimatum de un jugador (24),
  textos y valores de municion y comida (26) y gobernantes de los arboles (236, despues de los enfoques forzados).
- Inicio de 2020: enfoques del arbol generico ya hechos (dia 5), ahorro de San Marino y Osetia del Sur (dia 60).
Lineas "MDR DIAG OK / FALLA 128 <tema>"; las resume revisar_128.py (lo corre revisar_logs.pl).
Escribe mdr_diag_128.txt (efectos, on_actions y eventos; no editar a mano).
    python herramientas/make_diag_128.py      (despues de regenerar el escenario de 2020 o la capital de Europa)
"""
import re

from mdr_gen import ROOT, fmt

DAY = "global.mdr_diag_days"
ok = lambda area, s: f'log = "MDR DIAG OK 128 {area}: {s} [GetDateText]"'
bad = lambda area, s: f'log = "MDR DIAG FALLA 128 {area}: {s} [GetDateText]"'
test = lambda cond, area, s: f"if = {{ limit = {{ {cond} }} {ok(area, s)} }} else = {{ {bad(area, s)} }}\n"
info = lambda s: f'log = "MDR DIAG INFO 128 {s}"\n'
in_ = lambda t, area, body: f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ {body} }} }} else = {{ {info(area + ': no existe ' + t + ', salteado')} }}\n"
out = []
events = []
def run(tag, area, body):
    """`body` in an event of `tag`, so ROOT is that country."""
    events.append(f"country_event = {{ id = mdr_d128.{len(events) + 2} hidden = yes is_triggered_only = yes immediate = {{\n"
                  f'log = "[GetDateText]: [This.GetName]: mdr_d128.{len(events) + 2} executed"\n' + body + "} }")
    return in_(tag, area, f"country_event = mdr_d128.{len(events) + 1}")

# ---- Yugoslavia keeps its name
out.append("mdr_d128_yug = {\n" + in_("SER", "Yugoslavia", test("has_cosmetic_tag = SER_FRY", "Yugoslavia", "Serbia sigue llamandose Yugoslavia")) + "}")

# ---- core for 1,000: a hidden event on the player, so ROOT is the player
out.append("mdr_d128_core_player = {\n"
    + "set_variable = { mdr_128_pp = political_power } set_temp_variable = { mdr_128_d = { value = 1500 subtract = political_power } } add_political_power = mdr_128_d\n"
    + "random_owned_state = { limit = { is_controlled_by = ROOT is_core_of = ROOT }\n"
    + "mdr_core_cost_calc = yes " + test("check_variable = { mdr_core_cost = 1000 }", "Nucleo", "al jugador hacer nucleo le cuesta 1000 ([?mdr_core_cost|0])")
    + "mdr_core_days_calc = yes " + test("check_variable = { mdr_core_days > 66 } check_variable = { mdr_core_days < 368 }", "Nucleo", "tarda entre 67 y 367 dias ([?mdr_core_days|0])")
    + "mdr_core_start = yes " + test("mdr_core_running = yes", "Nucleo", "queda en la cuenta de Integracion de estados")
    # The test state is already a core: take the countdown back before it refunds by itself.
    + "ROOT = { remove_targeted_decision = { target = PREV decision = mdr_core_integration } remove_from_array = { mdr_core_list = PREV.id } } }\n"
    + test("check_variable = { political_power > 499 } check_variable = { political_power < 501 }", "Nucleo", "se descuentan 1000 de poder politico (quedan [?political_power|0] de 1500)")
    + "set_temp_variable = { mdr_128_d = { value = mdr_128_pp subtract = political_power } } add_political_power = mdr_128_d clear_variable = mdr_128_pp\n}")
out.append("mdr_d128_core = {\n"
    + "every_country = { limit = { is_ai = no } country_event = mdr_d128.1 }\n"
    + in_("BRA", "Nucleo", "random_owned_state = { limit = { is_capital = no } mdr_core_cost_calc = yes "
          + test("check_variable = { mdr_core_cost > 46 } check_variable = { mdr_core_cost < 731 }", "Nucleo", "a la IA le sigue costando segun la poblacion ([?mdr_core_cost|0])") + "}") + "}")

# ---- capital of the United States of Europe: the state of every decision is the right city, and moving there works
src = (ROOT / "common/decisions/mdr_usoe_capital_decisions.txt").read_text(encoding="utf-8")
cities = []
for block in re.split(r"(?m)^\tmdr_usoe_capital_", src)[1:]:
    city = re.match(r"\w+", block)[0]
    cities.append((city, re.search(r"set_capital = \{ state = (\d+)", block)[1], re.search(r"original_tag = (\w{3})", block)[1]))
assert len(cities) >= 14, cities
body = ""
for city, state, tag in cities:
    body += in_(tag, "Capital", test(f"owns_state = {state}", "Capital", f"{city} es de {tag} (estado {state})")
        + f"if = {{ limit = {{ owns_state = {state} }} capital_scope = {{ set_state_flag = mdr_128_cap }}\n"
        + f"set_capital = {{ state = {state} }} " + test(f"{state} = {{ is_capital = yes }}", "Capital", f"la capital se muda a {city}")
        + "random_owned_state = { limit = { has_state_flag = mdr_128_cap } PREV = { set_capital = { state = PREV } } clr_state_flag = mdr_128_cap } }\n")
out.append("mdr_d128_capital = {\n" + body + "}")

# ---- ultimatum of a player: every win hardens the next one, and only a big sender may ask for a government or a smaller army
uld = lambda t: f"set_variable = {{ mdr_uld_to = {t}.id }} set_variable = {{ mdr_uld_i = 0 }} mdr_uld_build = yes "
out.append("mdr_d128_ult = {\n"
    + in_("USA", "Ultimatum", "if = { limit = { country_exists = PRU NOT = { has_country_flag = mdr_uld_pending } NOT = { has_country_flag = mdr_uld_wins } }\n"
          + "set_country_flag = mdr_uld_as_player " + uld("PRU") + "set_variable = { mdr_128_p3 = mdr_uld_p3 }\n"
          + test("check_variable = { mdr_uld_wg_any = 1 }", "Ultimatum", "una potencia puede exigir gobierno y ejercito")
          + "set_country_flag = mdr_uld_wins set_variable = { mdr_uld_wins_n = 2 } " + uld("PRU")
          + test("check_variable = { mdr_uld_c_wins = -26 } NOT = { check_variable = { mdr_uld_p3 > mdr_128_p3 } }", "Ultimatum",
                 "dos aceptados endurecen el siguiente ([?mdr_uld_c_wins|0] puntos, de [?mdr_128_p3|0] a [?mdr_uld_p3|0])")
          + "clr_country_flag = mdr_uld_wins clr_country_flag = mdr_uld_as_player set_variable = { mdr_uld_wins_n = 0 } clear_variable = mdr_128_p3 }")
    + run("URG", "Ultimatum", "if = { limit = { country_exists = ARG NOT = { has_country_flag = mdr_uld_pending } }\n"
          + "set_country_flag = mdr_uld_as_player " + uld("ARG")
          + test("check_variable = { mdr_uld_wg_any = 0 }", "Ultimatum", "un pais chico no puede exigir gobierno ni ejercito a uno mas grande")
          + "clr_country_flag = mdr_uld_as_player }") + "}")

# ---- top bar: ammunition and food. The values are checked here, the text is written to the log and checked by revisar_128.py.
def bar(vars_, display, cases, text, what):
    body = " ".join(f"set_variable = {{ mdr_128_{v} = {v} }}" for v in vars_) + "\n"
    for name, values, cond in cases:
        body += " ".join(f"set_variable = {{ {k} = {v} }}" for k, v in values.items()) + f" {display} = yes\n"
        body += test(cond, "Barra", f"{what} {name}: valores") + info(f"Texto {what} {name}: [This.{text}]")
    body += " ".join(f"set_variable = {{ {v} = mdr_128_{v} }} clear_variable = mdr_128_{v}" for v in vars_) + f" {display} = yes\n"
    return body
A = lambda k, gain, use: dict(mdr_ammo_capacity_k=1000, mdr_ammo_k=k, mdr_ammo_gain_k=gain, mdr_ammo_use_k=use)
ammo = bar("mdr_ammo_capacity_k mdr_ammo_k mdr_ammo_gain_k mdr_ammo_use_k".split(), "mdr_ammo_update_display", [
    ("lleno", A(1000, 1, 1), "check_variable = { mdr_ammo_bar_pct = 100 }"),
    ("vacio", A(0, 0, 10), "check_variable = { mdr_ammo_bar_pct = 0 }"),
    ("subiendo", A(500, 10, 0), "check_variable = { mdr_ammo_eta_days = 50 } check_variable = { mdr_ammo_net_k > 0 }"),
    ("bajando", A(500, 0, 10), "check_variable = { mdr_ammo_eta_days = 50 } check_variable = { mdr_ammo_net_k < 0 }"),
    ("quieto", A(500, 0, 0), "check_variable = { mdr_ammo_eta_days = 0 }"),
], "mdr_ammo_topbar_text", "municion")
F = lambda stock, cap, prod, need, unmet=0: dict(mdr_food_stock=stock, mdr_food_capacity=cap, mdr_food_production=prod, mdr_food_need=need,
                                                  mdr_food_unmet=unmet, mdr_food_unfed=0, mdr_food_stock_last=0)
food = bar("mdr_food_stock mdr_food_capacity mdr_food_production mdr_food_need mdr_food_unmet mdr_food_unfed mdr_food_stock_last".split(), "mdr_food_update_display", [
    ("lleno", F(1000, 1000, 3650, 3650), "check_variable = { mdr_food_bar_pct = 100 }"),
    ("vacio", F(0, 1000, 0, 3650), "check_variable = { mdr_food_days = 0 }"),
    ("subiendo", F(500, 1000, 7300, 3650), "check_variable = { mdr_food_days = 50 } check_variable = { mdr_food_gain_k > 0 }"),
    ("bajando", F(500, 1000, 0, 3650), "check_variable = { mdr_food_days = 50 } check_variable = { mdr_food_gain_k < 0 }"),
    ("hambre", F(0, 1000, 0, 3650, 5), "check_variable = { mdr_food_trend_frame = 3 }"),
], "mdr_food_topbar_text", "comida")
out.append("mdr_d128_bar = {\n" + run("URG", "Barra", ammo + food) + "}")

# ---- rulers of our own trees: the government changes, and the vote does not bring back somebody else
def gov(tag, key, name, slot):
    return (f"mdr_gov_{key} = yes\n"
        + test(f'has_country_leader = {{ name = "{name}" ruling_only = yes }} check_variable = {{ ruling_party = {slot} }}', "Gobernantes", f"{tag}: asume {name}")
        + test(f"has_country_flag = mdr_gov_recent check_variable = {{ mdr_gov_slot = {slot} }}", "Gobernantes", f"{tag}: la eleccion siguiente va a su partido")
        # What Millennium Dawn does after a vote: somebody else in the chair.
        + 'kill_country_leader = yes create_country_leader = { name = "Prueba" picture = "gfx/leaders/ARG/ramon_puerta.dds" ideology = Neutral_Autocracy traits = { neutrality_Neutral_Autocracy } }\n'
        + "mdr_gov_after_vote = yes\n" + test(f'has_country_leader = {{ name = "{name}" ruling_only = yes }}', "Gobernantes", f"{tag}: despues del recuento vuelve {name}"))
gen = (ROOT / "common/scripted_effects/mdr_gov_gen.txt").read_text(encoding="utf-8")
def who(key):
    b = re.search(rf"(?ms)^mdr_gov_do_{key} = \{{(.*?)^\}}", gen)[1]
    return re.search(r'name = "([^"]+)"', b)[1], re.search(r"rul_party_temp = (\d+)", b)[1]
# The AI has date windows for those who did govern (Cristina, Sheinbaum): in 2000 they must stay out, so the change is tested with rulers without one.
def closed(tag, key):
    name = who(key)[0]
    return f"mdr_gov_{key} = yes\n" + test(f'OR = {{ is_ai = no NOT = {{ has_country_leader = {{ name = "{name}" ruling_only = yes }} }} }}', "Gobernantes", f"{tag}: antes de su epoca la IA no pone a {name}")
out.append("mdr_d128_gov = {\n" + run("ARG", "Gobernantes", closed("ARG", "arg_cristina") + gov("ARG", "arg_menem", *who("arg_menem")) + gov("ARG", "arg_carrio", *who("arg_carrio")))
           + run("MEX", "Gobernantes", closed("MEX", "mex_sheinbaum") + gov("MEX", "mex_cardenas", *who("mex_cardenas"))) + "}")

# ---- 2020: what every country of the generic tree had already done
done = {}
for p in sorted((ROOT / "history/countries").glob("*.txt")):
    text = p.read_text(encoding="utf-8-sig", errors="replace")
    i = text.find("\n2020.8.17")
    if i < 0:
        continue
    stack = [p.name.split(" ")[0]]
    for line in text[i:].split("\n"):
        line = line.split("#")[0]
        m = re.search(r"complete_national_focus = (mdr_gen_\w+)", line)
        if m:
            done.setdefault(stack[-1], []).append(m[1])
        t = re.match(r"\s*([A-Z][A-Z0-9]{2}) = \{", line)
        for n, ch in enumerate(re.findall(r"[{}]", line)):
            if ch == "{":
                stack.append(t[1] if t and n == 0 else stack[-1])
            elif len(stack) > 1:
                stack.pop()
assert len(done) > 90, len(done)
body = "set_temp_variable = { mdr_128_n = 0 } set_temp_variable = { mdr_128_c = 0 }\n"
for tag, fs in done.items():
    have = " ".join(f"has_completed_focus = {f}" for f in fs)
    body += (f"if = {{ limit = {{ country_exists = {tag} }} add_to_temp_variable = {{ mdr_128_c = 1 }} if = {{ limit = {{ {tag} = {{ NOT = {{ AND = {{ {have} }} }} }} }} "
             f'add_to_temp_variable = {{ mdr_128_n = 1 }} log = "MDR DIAG DETALLE genericos sin hacer en 2020: {tag}" }} }}\n')
body += test("check_variable = { mdr_128_n < 1 }", "Generico", "[?mdr_128_c|0] paises miran sus enfoques ya hechos, fallan [?mdr_128_n|0]")
out.append("mdr_d128_gen = {\n" + body + "}")

# ---- 2020: San Marino and the other small savers, and South Ossetia
out.append("mdr_d128_2020 = {\n"
    + in_("SMA", "San Marino", "set_temp_variable = { mdr_128_max = { value = gdp_total multiply = 0.75 } } set_temp_variable = { mdr_128_top = { value = mdr_2020_top multiply = 1.05 } } "
          + "if = { limit = { check_variable = { mdr_128_top > mdr_128_max } } set_temp_variable = { mdr_128_max = mdr_128_top } }\n"
          + test("OR = { is_ai = no NOT = { check_variable = { treasury > mdr_128_max } } }", "San Marino", "no junta varias veces su PIB (tesoro [?treasury|2], PIB [?gdp_total|2])"))
    + test("country_exists = SOO", "Osetia", "Osetia del Sur existe")
    + in_("SOV", "Osetia", test("OR = { is_ai = no mdr_ai_blr_sov_blocked = yes }", "Osetia", "la IA rusa tiene cerrada la anexion"))
    + "}")

at = lambda d, body: f"if = {{ limit = {{ check_variable = {{ {DAY} = {d} }} }} {body} }}\n"
daily = ("mdr_diag_128_daily = {\nif = { limit = { NOT = { mdr_start_2020 = yes } }\n"
    + at(10, "mdr_d128_yug = yes") + at(20, "mdr_d128_core = yes") + at(22, "mdr_d128_capital = yes") + at(24, "mdr_d128_ult = yes")
    + at(26, "mdr_d128_bar = yes") + at(150, "mdr_d128_yug = yes") + at(236, "mdr_d128_gov = yes") + "}\n"
    + "else = {\n" + at(5, "mdr_d128_gen = yes") + at(60, "mdr_d128_2020 = yes") + "}\n}")
out.append(daily)

HEAD = "# Generated by herramientas/make_diag_128.py. Do not edit by hand.\n"
def write(rel, text):
    assert text.count("{") == text.count("}"), rel
    (ROOT / rel).write_text(HEAD + text + "\n", encoding="utf-8", newline="\n")

write("common/scripted_effects/mdr_diag_128.txt", "\n\n".join(fmt(b).strip() for b in out))
write("common/on_actions/mdr_diag_128_on_actions.txt", fmt("on_actions = { on_daily_USA = { effect = { if = { limit = { mdr_diag_on = yes } mdr_diag_128_daily = yes } } } }").strip())
core = fmt("""country_event = { id = mdr_d128.1 hidden = yes is_triggered_only = yes immediate = {
    log = "[GetDateText]: [This.GetName]: mdr_d128.1 executed" mdr_d128_core_player = yes } }""")
write("events/mdr_diag_128_events.txt", "add_namespace = mdr_d128\n\n" + "\n\n".join([core.strip()] + [fmt(e).strip() for e in events]))
print("pruebas 1.2.8:", sum(b.count("MDR DIAG OK") for b in out), "comprobaciones;", len(done), "paises genericos")
