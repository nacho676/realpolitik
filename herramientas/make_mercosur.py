"""MERCOSUR window (Realpolitik): laws, votes, offices, Parlasur, Bank of the South, law map, AI and events.

The law table is herramientas/mercosur_data.py and the events are herramientas/mercosur_eventos.py. From them this script writes:
  common/scripted_effects/mdr_mercosur.txt      vote, laws, offices, bank, AI and monthly pass
  common/scripted_triggers/mdr_mercosur_triggers.txt
  common/dynamic_modifiers/mdr_mercosur_modifiers.txt
  common/ideas/mdr_mercosur_ideas.txt
  common/scripted_localisation/mdr_mercosur_loc.txt
  common/scripted_guis/mdr_mercosur_gui.txt, interface/mdr_mercosur.gui and .gfx
  events/mdr_mercosur_events.txt, localisation/*/mdr_mercosur_l_*.yml
  gfx/interface/mdr/mercosur/*.dds              button, law map and boxes
Millennium Dawn's own MERCOSUR (member array, modifier, invitations, accession) is used as it is, never copied.
Run from the mod folder:  python herramientas/make_mercosur.py
"""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mercosur_eventos
import mercosur_mapa as MAP
from mdr_gen import DYN, HIST, MD, ROOT, Mod, influence, money, story
from mercosur_data import CATS, DECLARATIONS, LAWS, MODS, OFFICES

m = Mod("mdr_mer", "make_mercosur.py")
OUT = ROOT / "gfx/interface/mdr/mercosur"
# The law list opens in the game's browser, as the European Union one does: the pictures must be pushed to this address.
LINK = "https://raw.githubusercontent.com/nacho676/realpolitik/main/docs/leyes_mercosur_{}.png"
MEMBERS = "global.mercosur_member_state"
IDS = sorted(LAWS)
LATAM = "ARG BRA PAR URG BOL CHL COL ECU GUY PRU SUR VEN MEX PAN CUB DOM HAI GUA HON ELS NIC COS".split()
FOUNDERS = ["ARG", "BRA", "PAR", "URG"]
# alphabetical order in Spanish of the possible members, for the rotating presidency
ROTATION = ["ARG", "BOL", "BRA", "CHL", "COL", "ECU", "GUY", "MEX", "PAN", "PAR", "PRU", "SUR", "URG", "VEN"]


def tags(lst):
    return "OR = { " + " ".join(f"original_tag = {t}" for t in lst) + " }"


def inlaw(i):
    return f"is_in_array = {{ global.mdr_mer_laws = {i} }}"


def each_member(body, limit=""):
    inner = f"if = {{ limit = {{ {limit} }} {body} }}" if limit else body
    return f"for_each_scope_loop = {{ array = {MEMBERS} {inner} }}"


def req_text(l, lang):
    names = [[LAWS[r]["short"][lang] for r in g] for g in l["req"]]
    o = " o " if lang == 0 else " or "
    return ", ".join(o.join(g) for g in names)


# ---------------------------------------------------------------- consistency of the table
for l in LAWS.values():
    for g in l["req"]:
        for r in g:
            assert r in LAWS, (l["id"], r)
            assert LAWS[r]["row"] < l["row"] or LAWS[r]["col"] != l["col"], ("a requirement must be above", l["id"], r)
    for x in l["excl"]:
        assert l["id"] in LAWS[x]["excl"], ("exclusion must be mutual", l["id"], x)
    if l["hist"] not in (None, "start"):
        d = tuple(map(int, l["hist"].split(".")))
        for g in l["req"]:
            assert any(LAWS[r]["hist"] == "start" or (LAWS[r]["hist"] and tuple(map(int, LAWS[r]["hist"].split("."))) <= d) for r in g), ("history breaks a requirement", l["id"], g)
    for k in l["mods"]:
        assert k in MODS, k
cells = [(l["col"], l["row"]) for l in LAWS.values()]
assert len(cells) == len(set(cells)), "two laws in one cell"
USED_MODS = [k for k in MODS if any(k in l["mods"] for l in LAWS.values())]


# ================================================================ triggers
def triggers():
    t = f"""
    # Latin American countries: they get the MERCOSUR button instead of the European Union one.
    mdr_mer_latam = {{ {tags(LATAM)} }}
    mdr_mer_member = {{ is_in_array = {{ array = {MEMBERS} value = THIS }} }}
    # Government families by Millennium Dawn's ruling party slot (left: 3-7 and 17-19; right: 0-2, 14-16 and 20-23).
    mdr_mer_left = {{ OR = {{ AND = {{ check_variable = {{ ruling_party > 2 }} check_variable = {{ ruling_party < 8 }} }} AND = {{ check_variable = {{ ruling_party > 16 }} check_variable = {{ ruling_party < 20 }} }} }} }}
    mdr_mer_right = {{ OR = {{ check_variable = {{ ruling_party < 3 }} AND = {{ check_variable = {{ ruling_party > 13 }} check_variable = {{ ruling_party < 17 }} }} check_variable = {{ ruling_party > 19 }} }} }}
    mdr_mer_vote_running = {{ check_variable = {{ global.mdr_mer_vote > 0 }} }}
    mdr_mer_is_president = {{ check_variable = {{ global.mdr_mer_off_1 = THIS.id }} }}
    # May this country table something now? The president pays 25, the others 75.
    mdr_mer_can_table = {{
        mdr_mer_member = yes
        custom_trigger_tooltip = {{ tooltip = mdr_mer_no_vote_tt NOT = {{ mdr_mer_vote_running = yes }} }}
        custom_trigger_tooltip = {{ tooltip = mdr_mer_wait_tt NOT = {{ has_country_flag = mdr_mer_table_cd }} }}
        custom_trigger_tooltip = {{ tooltip = mdr_mer_breach_tt check_variable = {{ mdr_mer_breach < 7 }} }}
        OR = {{ has_political_power > 74.9 AND = {{ mdr_mer_is_president = yes has_political_power > 24.9 }} }}
    }}
    mdr_mer_has_office = {{ OR = {{ {" ".join(f"check_variable = {{ global.mdr_mer_off_{o} = THIS.id }}" for o in OFFICES if o > 1)} }} }}
    # A breach serious enough for the democratic clause.
    mdr_mer_suspendable = {{ mdr_mer_member = yes OR = {{ check_variable = {{ mdr_mer_breach > 4.9 }} has_elections = no }} }}
    """
    for i in IDS:
        l = LAWS[i]
        body = f"NOT = {{ {inlaw(i)} }} "
        for g in l["req"]:
            names = [[LAWS[r]["short"][x] for r in g] for x in (0, 1)]
            cond = " ".join(inlaw(r) for r in g)
            body += f"custom_trigger_tooltip = {{ tooltip = MDR_MER_REQ_{'_'.join(map(str, g))} {cond if len(g) == 1 else 'OR = { ' + cond + ' }'} }} "
            k = "MDR_MER_REQ_" + "_".join(map(str, g))
            if k not in m.es:
                m.loc(k, "Hace falta: §Y" + " o ".join(names[0]) + "§!", "Requires: §Y" + " or ".join(names[1]) + "§!")
        for x in l["excl"]:
            body += f"custom_trigger_tooltip = {{ tooltip = MDR_MER_NOT_{x} NOT = {{ {inlaw(x)} }} }} "
            if f"MDR_MER_NOT_{x}" not in m.es:
                m.loc(f"MDR_MER_NOT_{x}", f"No puede convivir con: §R{LAWS[x]['short'][0]}§!", f"Cannot coexist with: §R{LAWS[x]['short'][1]}§!")
        t += f"mdr_mer_can_{i} = {{ {body} }}\n"
        # A passed law can be repealed when nothing in force depends on it.
        deps = []
        for j in IDS:
            for g in LAWS[j]["req"]:
                if i in g:
                    others = " ".join(f"NOT = {{ {inlaw(r)} }}" for r in g if r != i)
                    deps.append(f"NOT = {{ AND = {{ {inlaw(j)} {others} }} }}")
        dep = f"custom_trigger_tooltip = {{ tooltip = mdr_mer_repeal_dep_tt {' '.join(deps)} }}" if deps else ""
        t += f"mdr_mer_repeal_{i} = {{ {inlaw(i)} {dep} }}\n"
    m.write("common/scripted_triggers/mdr_mercosur_triggers.txt", t)
    m.loc("mdr_mer_no_vote_tt", "No hay otra votación en curso.", "No other vote is under way.")
    m.loc("mdr_mer_wait_tt", "No propusimos nada en los últimos 120 días.", "We have not tabled anything in the last 120 days.")
    m.loc("mdr_mer_breach_tt", "Tenemos menos de 7 incumplimientos.", "We have fewer than 7 breaches.")
    m.loc("mdr_mer_repeal_dep_tt", "Ninguna norma vigente depende de esta.", "No law in force depends on this one.")


# ================================================================ effects
def chain(var, cases):
    """if / else_if on a variable: cases = [(value, body)]."""
    out = ""
    for n, (v, body) in enumerate(cases):
        out += f"{'if' if n == 0 else 'else_if'} = {{ limit = {{ check_variable = {{ {var} = {v} }} }} {body} }}\n"
    return out


def hist_date(l):
    return l["hist"] if l["hist"] not in (None, "start") else None


def effects():
    recalc = " ".join(f"set_variable = {{ global.mdr_mer_m_{k} = 0 }}" for k in USED_MODS)
    for i in IDS:
        if LAWS[i]["mods"]:
            recalc += f" if = {{ limit = {{ {inlaw(i)} }} " + " ".join(f"add_to_variable = {{ global.mdr_mer_m_{k} = {v} }}" for k, v in LAWS[i]["mods"].items()) + " }"
    lean = []
    for i in IDS:
        l = LAWS[i]
        b = f"set_temp_variable = {{ mdr_mer_s = {47 + l['hard']} }} "
        if l["lean"][0]:
            b += f"if = {{ limit = {{ mdr_mer_left = yes }} subtract_from_temp_variable = {{ mdr_mer_s = {l['lean'][0]} }} }} "
        if l["lean"][1]:
            b += f"if = {{ limit = {{ mdr_mer_right = yes }} subtract_from_temp_variable = {{ mdr_mer_s = {l['lean'][1]} }} }} "
        if hist_date(l):
            b += f"if = {{ limit = {{ {HIST} date > {l['hist']} }} set_temp_variable = {{ mdr_mer_s = 0 }} }} "
        if i == 13:
            b += "if = { limit = { has_global_flag = mdr_mer_china_on_table } subtract_from_temp_variable = { mdr_mer_s = 13 } } "
        if i == 19:
            b += "if = { limit = { has_global_flag = mdr_mer_gaucho_found } subtract_from_temp_variable = { mdr_mer_s = 11 } } "
        lean.append((i, b))
    enact = []
    for i in IDS:
        l = LAWS[i]
        b = f"add_to_array = {{ global.mdr_mer_laws = {i} }} {l['on']} "
        if l["integ"]:
            b += each_member(f"set_temp_variable = {{ mdr_mer_add = {l['integ']} }} mdr_mer_integ_add = yes")
        enact.append((i, b))
    repeal = [(200 + i, f"remove_from_array = {{ global.mdr_mer_laws = {i} }} {LAWS[i]['off']}") for i in IDS]
    big = [6, 12, 13, 18, 19, 20, 24, 30, 31, 34]
    hist_laws = sorted((tuple(map(int, l["hist"].split("."))), i) for i, l in LAWS.items() if hist_date(l))
    propose_hist = ""
    for _d, i in hist_laws:
        propose_hist += (f"if = {{ limit = {{ check_variable = {{ mdr_mer_id = 0 }} date > {LAWS[i]['hist']} NOT = {{ has_global_flag = mdr_mer_rej_{i} }} mdr_mer_can_{i} = yes }} "
                         f"set_temp_variable = {{ mdr_mer_id = {i} }} }}\n")
    propose_dyn = " ".join(f"{max(3, 40 - LAWS[i]['hard'])} = {{ modifier = {{ factor = 0 OR = {{ NOT = {{ mdr_mer_can_{i} = yes }} has_global_flag = mdr_mer_rej_{i} }} }} "
                           + (f"modifier = {{ factor = 0 NOT = {{ date > {int(hist_date(LAWS[i]).split('.')[0]) - 3}.1.1 }} }} " if hist_date(LAWS[i]) else "modifier = { factor = 0 NOT = { date > 2009.1.1 } } ")
                           + (f"modifier = {{ factor = 0.2 mdr_mer_right = yes }} " if LAWS[i]["lean"][1] < -8 else "") + (f"modifier = {{ factor = 0.2 mdr_mer_left = yes }} " if LAWS[i]["lean"][0] < -8 else "")
                           + f"set_temp_variable = {{ mdr_mer_id = {i} }} }}" for i in IDS if LAWS[i]["hist"] != "start")
    rot = "\n".join(f"if = {{ limit = {{ check_variable = {{ mdr_mer_found = 0 }} check_variable = {{ global.mdr_mer_rot < {n + 1} }} {t} = {{ mdr_mer_member = yes }} }} "
                    f"set_temp_variable = {{ mdr_mer_found = 1 }} set_variable = {{ global.mdr_mer_rot = {n + 1} }} {t} = {{ mdr_mer_take_presidency = yes }} }}" for n, t in enumerate(ROTATION))
    offices = [o for o in OFFICES if o > 1]
    take = "\n".join(f"mdr_mer_take_{o} = {{ set_variable = {{ global.mdr_mer_off_{o} = THIS.id }} set_variable = {{ global.mdr_mer_offm_{o} = 24 }} add_ideas = mdr_mer_office_{o} }}\n"
                     f"mdr_mer_vacate_{o} = {{ if = {{ limit = {{ check_variable = {{ global.mdr_mer_off_{o} > 0 }} }} var:global.mdr_mer_off_{o} = {{ if = {{ limit = {{ has_idea = mdr_mer_office_{o} }} remove_ideas = mdr_mer_office_{o} }} }} }} set_variable = {{ global.mdr_mer_off_{o} = 0 }} set_variable = {{ global.mdr_mer_offm_{o} = 0 }} }}"
                     for o in offices)
    office_month = ""
    for o in offices:
        need = f"{inlaw(OFFICES[o][5])}"
        first = OFFICES[o][6]
        office_month += f"""if = {{ limit = {{ check_variable = {{ global.mdr_mer_off_{o} > 0 }} }}
            subtract_from_variable = {{ global.mdr_mer_offm_{o} = 1 }}
            if = {{ limit = {{ OR = {{ check_variable = {{ global.mdr_mer_offm_{o} < 1 }} var:global.mdr_mer_off_{o} = {{ NOT = {{ mdr_mer_member = yes }} }} }} }} mdr_mer_vacate_{o} = yes }} }}
        else_if = {{ limit = {{ {need} }}
            subtract_from_variable = {{ global.mdr_mer_offm_{o} = 1 }}
            # Vacant for three months: an AI member takes it. The first holder is the real one when it is an AI.
            if = {{ limit = {{ check_variable = {{ global.mdr_mer_offm_{o} < -2 }} }}
                if = {{ limit = {{ NOT = {{ has_global_flag = mdr_mer_first_{o} }} {first} = {{ is_ai = yes mdr_mer_member = yes NOT = {{ mdr_mer_has_office = yes }} }} }} {first} = {{ mdr_mer_take_{o} = yes }} }}
                else = {{ random_scope_in_array = {{ array = {MEMBERS} limit = {{ is_ai = yes NOT = {{ mdr_mer_has_office = yes }} check_variable = {{ mdr_mer_breach < 5 }} }} mdr_mer_take_{o} = yes }} }}
                set_global_flag = mdr_mer_first_{o} }} }}
        """
    leave_offices = " ".join(f"if = {{ limit = {{ check_variable = {{ global.mdr_mer_off_{o} = THIS.id }} }} mdr_mer_vacate_{o} = yes }}" for o in offices)

    stories = "\n".join([
        story("mdr_mer_s_aftosa", "2001.1.20", "2001.6.1", "country_exists = ARG", "ARG = { country_event = { id = mdr_mer.20 } }"),
        "if = { limit = { has_global_flag = mdr_mer_aftosa_hidden NOT = { has_global_flag = mdr_mer_s_vet } date > 2006.5.1 country_exists = ARG " + inlaw(1) + " } random = { chance = 7 set_global_flag = mdr_mer_s_vet ARG = { country_event = { id = mdr_mer.22 } } } }",
        story("mdr_mer_s_final", "2001.12.10", "2002.1.20", "country_exists = ARG country_exists = BRA", "ARG = { country_event = { id = mdr_mer.30 } }", 9),
        story("mdr_mer_s_mill", "2005.2.10", "2005.12.31", "country_exists = URG country_exists = ARG", "URG = { country_event = { id = mdr_mer.40 } }"),
        "if = { limit = { has_global_flag = mdr_mer_bridge_cut NOT = { has_global_flag = mdr_mer_s_court } date > 2006.9.1 " + inlaw(1) + " country_exists = URG country_exists = ARG } set_global_flag = mdr_mer_s_court ARG = { country_event = { id = mdr_mer.42 } } }",
        "if = { limit = { has_global_flag = mdr_mer_mill_built NOT = { has_global_flag = mdr_mer_s_hague } date > 2010.4.15 country_exists = ARG } set_global_flag = mdr_mer_s_hague ARG = { country_event = { id = mdr_mer.43 } } }",
        story("mdr_mer_s_lugo", "2012.6.10", "2012.10.1", "PAR = { exists = yes mdr_mer_member = yes }", "PAR = { country_event = { id = mdr_mer.50 } }", 67),
        story("mdr_mer_s_turn", "2016.7.10", "2016.12.31", "VEN = { exists = yes mdr_mer_member = yes }", "VEN = { country_event = { id = mdr_mer.60 } }", 41),
        story("mdr_mer_s_china", "2021.8.25", "2022.12.31", f"URG = {{ exists = yes mdr_mer_member = yes }} country_exists = CHI NOT = {{ {inlaw(13)} }}", "URG = { country_event = { id = mdr_mer.70 } country_event = { id = mdr_mer.73 days = 730 random_days = 90 } }", 67),
        story("mdr_mer_s_itaipu", "2008.8.15", "2009.12.31", "PAR = { exists = yes owns_state = 1 }".replace(" owns_state = 1", "") + " country_exists = BRA", "PAR = { country_event = { id = mdr_mer.80 } }"),
        story("mdr_mer_s_itaipu50", "2023.4.26", "2024.6.1", "country_exists = PAR country_exists = BRA", "PAR = { country_event = { id = mdr_mer.82 } }"),
        # Haiti: the earthquake finds the mission there.
        "if = { limit = { has_global_flag = mdr_mer_haiti_on NOT = { has_global_flag = mdr_mer_s_quake } date > 2010.1.12 country_exists = HAI } set_global_flag = mdr_mer_s_quake random_scope_in_array = { array = global.mercosur_member_state limit = { has_country_flag = mdr_mer_haiti_lead } country_event = { id = mdr_mer.91 } } }",
        # Bolivia joined in July 2024, Venezuela through the window in 2012 (mdr_mer.52).
        f"if = {{ limit = {{ {HIST} NOT = {{ has_global_flag = mdr_mer_s_bolivia }} date > 2024.7.7 date < 2025.7.1 BOL = {{ exists = yes is_ai = yes has_elections = yes NOT = {{ mdr_mer_member = yes }} NOT = {{ has_country_flag = mdr_mer_suspended }} }} }} set_global_flag = mdr_mer_s_bolivia BOL = {{ country_event = {{ id = mercosur.92 }} }} }}",
        # Oddities, once each.
        "if = { limit = { NOT = { has_global_flag = mdr_mer_s_mate } date > 2004.1.1 } random = { chance = 1 set_global_flag = mdr_mer_s_mate random_scope_in_array = { array = global.mercosur_member_state limit = { OR = { original_tag = ARG original_tag = URG original_tag = BRA original_tag = PAR } } country_event = { id = mdr_mer.100 } } } }",
        "if = { limit = { NOT = { has_global_flag = mdr_mer_s_gaucho } " + inlaw(15) + " } random = { chance = 2 set_global_flag = mdr_mer_s_gaucho random_scope_in_array = { array = global.mercosur_member_state limit = { OR = { original_tag = ARG original_tag = BRA } } country_event = { id = mdr_mer.101 } } } }",
        "if = { limit = { NOT = { has_global_flag = mdr_mer_s_shed } " + inlaw(27) + " } random = { chance = 1 set_global_flag = mdr_mer_s_shed random_scope_in_array = { array = global.mercosur_member_state country_event = { id = mdr_mer.102 } } } }",
    ])

    # Parlasur declarations: what each one does once it passes (scope: the country that moved it).
    decl = {
        1: "if = { limit = { country_exists = ENG } ENG = { add_opinion_modifier = { target = PREV modifier = mdr_mer_insulted } } } if = { limit = { country_exists = ARG } ARG = { set_country_flag = mdr_mer_malvinas_backed add_political_power = 23 add_war_support = 0.013 add_opinion_modifier = { target = event_target:mdr_mer_mover modifier = mdr_mer_grateful } } }",
        2: "if = { limit = { country_exists = USA } USA = { add_opinion_modifier = { target = PREV modifier = mdr_mer_insulted } } } " + each_member("add_timed_idea = { idea = mdr_mer_no_bases days = 730 } set_temp_variable = { mdr_mer_add = 2 } mdr_mer_integ_add = yes"),
        3: each_member("set_temp_variable = { mdr_mer_add = -1.7 } mdr_mer_breach_add = yes add_stability = -0.013 add_opinion_modifier = { target = event_target:mdr_mer_mover modifier = mdr_mer_insulted }", "check_variable = { mdr_mer_breach > 1.9 } NOT = { tag = event_target:mdr_mer_mover }") + " add_political_power = 11",
        4: each_member("add_timed_idea = { idea = mdr_mer_amazon_pledge days = 1095 }"),
    }
    dec_eff = "\n".join(f"mdr_mer_declare_{n} = {{ save_event_target_as = mdr_mer_mover set_country_flag = {{ flag = mdr_mer_decl_{n} days = 540 value = 1 }} mdr_mer_seats_calc = yes "
                        f"if = {{ limit = {{ check_variable = {{ mdr_mer_decl_score > 49.9 }} }} custom_effect_tooltip = mdr_mer_decl_ok_tt {b} }} else = {{ add_political_power = -9 }} mdr_mer_touch = yes }}" for n, b in decl.items())

    t = f"""
    # ---- window refresh ----
    mdr_mer_touch = {{
        add_to_variable = {{ global.mdr_mer_dirty = 1 }}
        if = {{ limit = {{ check_variable = {{ global.mdr_mer_dirty > 9999 }} }} set_variable = {{ global.mdr_mer_dirty = 1 }} }}
        set_variable = {{ global.mdr_mer_left = global.mdr_mer_vote_end }}
        subtract_from_variable = {{ global.mdr_mer_left = global.num_days }}
        clamp_variable = {{ var = global.mdr_mer_left min = 0 max = 30 }}
    }}

    # ---- world setup, once: laws in force in 2000, starting values and the first president (Argentina, January to June 2000) ----
    mdr_mer_start = {{
        if = {{ limit = {{ NOT = {{ has_global_flag = mdr_mer_started }} }}
            set_global_flag = mdr_mer_started
            {" ".join(f"add_to_array = {{ global.mdr_mer_laws = {i} }}" for i in IDS if LAWS[i]["hist"] == "start")}
            {" ".join(f"set_variable = {{ global.mdr_mer_off_{o} = 0 }}" for o in OFFICES)}
            set_variable = {{ global.mdr_mer_vote = 0 }}
            set_variable = {{ global.mdr_mer_bank = 0 }}
            set_variable = {{ global.mdr_mer_rot = 0 }}
            mdr_mer_recalc = yes
            mdr_mer_sync = yes
            mdr_mer_rotate = yes
        }}
    }}

    # Country scope: first values. Integrationism in 2000 leans on how much each one lives off its neighbours.
    mdr_mer_init_country = {{
        if = {{ limit = {{ NOT = {{ has_country_flag = mdr_mer_known }} }}
            set_country_flag = mdr_mer_known
            set_variable = {{ mdr_mer_integ = 49 }}
            set_variable = {{ mdr_mer_breach = 0 }}
            set_variable = {{ mdr_mer_debt = 0 }}
            if = {{ limit = {{ original_tag = BRA }} set_variable = {{ mdr_mer_integ = 57 }} }}
            else_if = {{ limit = {{ original_tag = ARG }} set_variable = {{ mdr_mer_integ = 54 }} }}
            else_if = {{ limit = {{ original_tag = PAR }} set_variable = {{ mdr_mer_integ = 61 }} }}
            else_if = {{ limit = {{ original_tag = URG }} set_variable = {{ mdr_mer_integ = 63 }} }}
            else_if = {{ limit = {{ original_tag = BOL }} set_variable = {{ mdr_mer_integ = 58 }} }}
            else_if = {{ limit = {{ original_tag = VEN }} set_variable = {{ mdr_mer_integ = 66 }} }}
            else_if = {{ limit = {{ original_tag = CHL }} set_variable = {{ mdr_mer_integ = 37 }} }}
            add_to_array = {{ global.mdr_mer_ever = THIS }}
        }}
    }}

    # Everyone in Millennium Dawn's member array carries our modifier; whoever left loses it, with offices, ballots and currency.
    mdr_mer_sync = {{
        for_each_scope_loop = {{ array = {MEMBERS}
            mdr_mer_init_country = yes
            if = {{ limit = {{ NOT = {{ has_dynamic_modifier = {{ modifier = mdr_mercosur_modifier }} }} }} add_dynamic_modifier = {{ modifier = mdr_mercosur_modifier }} }}
            if = {{ limit = {{ has_country_flag = mdr_mer_suspended }} mdr_mer_unmark_suspended = yes }}
        }}
        for_each_scope_loop = {{ array = global.mdr_mer_ever
            if = {{ limit = {{ has_dynamic_modifier = {{ modifier = mdr_mercosur_modifier }} NOT = {{ mdr_mer_member = yes }} }} mdr_mer_drop_perks = yes }}
        }}
        mdr_mer_shares = yes
    }}

    mdr_mer_drop_perks = {{
        remove_dynamic_modifier = {{ modifier = mdr_mercosur_modifier }}
        {leave_offices}
        if = {{ limit = {{ has_idea = mdr_mer_office_1 }} remove_ideas = mdr_mer_office_1 }}
        if = {{ limit = {{ has_idea = mdr_mer_sucre }} remove_ideas = mdr_mer_sucre }}
        if = {{ limit = {{ has_idea = mdr_mer_currency }} remove_ideas = mdr_mer_currency }}
        if = {{ limit = {{ is_in_array = {{ array = global.mdr_mer_yes value = THIS }} }} remove_from_array = {{ array = global.mdr_mer_yes value = THIS }} }}
        if = {{ limit = {{ is_in_array = {{ array = global.mdr_mer_no value = THIS }} }} remove_from_array = {{ array = global.mdr_mer_no value = THIS }} }}
    }}

    # Population, share of the bloc, weighted integrationism and seats.
    mdr_mer_shares = {{
        set_variable = {{ global.mdr_mer_pop = 0 }}
        set_variable = {{ global.mdr_mer_avg = 0 }}
        for_each_scope_loop = {{ array = {MEMBERS} add_to_variable = {{ global.mdr_mer_pop = THIS.population_total_m }} }}
        if = {{ limit = {{ check_variable = {{ global.mdr_mer_pop > 0 }} }}
            for_each_scope_loop = {{ array = {MEMBERS}
                set_variable = {{ mdr_mer_share = population_total_m }}
                multiply_variable = {{ mdr_mer_share = 100 }}
                divide_variable = {{ mdr_mer_share = global.mdr_mer_pop }}
                set_temp_variable = {{ mdr_mer_w = mdr_mer_share }}
                multiply_temp_variable = {{ mdr_mer_w = mdr_mer_integ }}
                divide_temp_variable = {{ mdr_mer_w = 100 }}
                add_to_variable = {{ global.mdr_mer_avg = mdr_mer_w }}
                # Eighteen seats each until the direct vote; then by population, less than proportionally.
                set_variable = {{ mdr_mer_seats = 18 }}
                if = {{ limit = {{ {inlaw(5)} }}
                    if = {{ limit = {{ check_variable = {{ population_total_m > 90 }} }} set_variable = {{ mdr_mer_seats = 75 }} }}
                    else_if = {{ limit = {{ check_variable = {{ population_total_m > 30 }} }} set_variable = {{ mdr_mer_seats = 43 }} }}
                    else_if = {{ limit = {{ check_variable = {{ population_total_m > 14 }} }} set_variable = {{ mdr_mer_seats = 31 }} }}
                }}
            }}
        }}
        mdr_mer_seats_calc = yes
    }}

    # Benches of Parlasur: integrationists, sovereigntists and liberals. mdr_mer_decl_score is the support of a declaration moved by THIS.
    mdr_mer_seats_calc = {{
        set_variable = {{ global.mdr_mer_seats_all = 0 }}
        set_variable = {{ global.mdr_mer_bl_1 = 0 }}
        set_variable = {{ global.mdr_mer_bl_2 = 0 }}
        for_each_scope_loop = {{ array = {MEMBERS}
            add_to_variable = {{ global.mdr_mer_seats_all = mdr_mer_seats }}
            set_temp_variable = {{ mdr_mer_w = mdr_mer_seats }}
            multiply_temp_variable = {{ mdr_mer_w = mdr_mer_integ }}
            divide_temp_variable = {{ mdr_mer_w = 100 }}
            round_temp_variable = mdr_mer_w
            add_to_variable = {{ global.mdr_mer_bl_1 = mdr_mer_w }}
            set_temp_variable = {{ mdr_mer_r = mdr_mer_seats }}
            subtract_from_temp_variable = {{ mdr_mer_r = mdr_mer_w }}
            if = {{ limit = {{ mdr_mer_right = yes }} multiply_temp_variable = {{ mdr_mer_r = 0.31 }} }}
            else = {{ multiply_temp_variable = {{ mdr_mer_r = 0.73 }} }}
            round_temp_variable = mdr_mer_r
            add_to_variable = {{ global.mdr_mer_bl_2 = mdr_mer_r }}
        }}
        set_variable = {{ global.mdr_mer_bl_3 = global.mdr_mer_seats_all }}
        subtract_from_variable = {{ global.mdr_mer_bl_3 = global.mdr_mer_bl_1 }}
        subtract_from_variable = {{ global.mdr_mer_bl_3 = global.mdr_mer_bl_2 }}
        set_variable = {{ mdr_mer_decl_score = 0 }}
        if = {{ limit = {{ check_variable = {{ global.mdr_mer_seats_all > 0 }} }}
            set_variable = {{ mdr_mer_decl_score = global.mdr_mer_bl_1 }}
            multiply_variable = {{ mdr_mer_decl_score = 100 }}
            divide_variable = {{ mdr_mer_decl_score = global.mdr_mer_seats_all }}
        }}
        if = {{ limit = {{ check_variable = {{ global.mdr_mer_off_4 = THIS.id }} }} add_to_variable = {{ mdr_mer_decl_score = 7 }} }}
        if = {{ limit = {{ mdr_mer_is_president = yes }} add_to_variable = {{ mdr_mer_decl_score = 3 }} }}
    }}

    mdr_mer_integ_add = {{ mdr_mer_init_country = yes add_to_variable = {{ mdr_mer_integ = mdr_mer_add }} clamp_variable = {{ var = mdr_mer_integ min = 3 max = 97 }} }}
    mdr_mer_breach_add = {{ mdr_mer_init_country = yes add_to_variable = {{ mdr_mer_breach = mdr_mer_add }} clamp_variable = {{ var = mdr_mer_breach min = 0 max = 12 }} }}

    # The bloc's laws add up into one modifier, rebuilt from the list in force.
    mdr_mer_recalc = {{ {recalc}
        # What the Council tab offers: first the laws that can be tabled, then the ones in force that can be repealed (200 + law).
        clear_array = global.mdr_mer_offer
        {" ".join(f"if = {{ limit = {{ mdr_mer_can_{i} = yes }} add_to_array = {{ global.mdr_mer_offer = {i} }} }}" for i in IDS)}
        {" ".join(f"if = {{ limit = {{ mdr_mer_repeal_{i} = yes }} add_to_array = {{ global.mdr_mer_offer = {200 + i} }} }}" for i in IDS)}
        for_each_scope_loop = {{ array = {MEMBERS} force_update_dynamic_modifier = yes }}
    }}

    # ---- rotating presidency: January and July, alphabetical ----
    mdr_mer_rotate = {{
        if = {{ limit = {{ check_variable = {{ global.mdr_mer_off_1 > 0 }} }} var:global.mdr_mer_off_1 = {{ if = {{ limit = {{ has_idea = mdr_mer_office_1 }} remove_ideas = mdr_mer_office_1 }} }} }}
        set_variable = {{ global.mdr_mer_off_1 = 0 }}
        set_temp_variable = {{ mdr_mer_found = 0 }}
        {rot}
        # End of the alphabet: start again.
        if = {{ limit = {{ check_variable = {{ mdr_mer_found = 0 }} check_variable = {{ global.mdr_mer_rot > 0 }} }}
            set_variable = {{ global.mdr_mer_rot = 0 }}
            {rot}
        }}
        mdr_mer_touch = yes
    }}
    mdr_mer_take_presidency = {{
        set_variable = {{ global.mdr_mer_off_1 = THIS.id }}
        add_ideas = mdr_mer_office_1
        if = {{ limit = {{ has_global_flag = mdr_mer_first_term }} country_event = {{ id = mdr_mer.5 days = 3 }} }}
        set_global_flag = mdr_mer_first_term
    }}

    # ---- offices ----
    {take}
    # Candidate scope; mdr_mer_odds is shown in the tooltip. Sets the flag mdr_mer_won when the partners agree.
    mdr_mer_odds_calc = {{
        set_variable = {{ mdr_mer_odds = mdr_mer_integ }}
        multiply_variable = {{ mdr_mer_odds = 0.61 }}
        add_to_variable = {{ mdr_mer_odds = 23 }}
        set_temp_variable = {{ mdr_mer_w = mdr_mer_breach }}
        multiply_temp_variable = {{ mdr_mer_w = 7 }}
        subtract_from_variable = {{ mdr_mer_odds = mdr_mer_w }}
        if = {{ limit = {{ mdr_mer_is_president = yes }} add_to_variable = {{ mdr_mer_odds = 9 }} }}
        clamp_variable = {{ var = mdr_mer_odds min = 3 max = 93 }}
    }}
    mdr_mer_run = {{
        add_political_power = -43
        mdr_mer_odds_calc = yes
        clr_country_flag = mdr_mer_won
        set_temp_variable_to_random = {{ var = mdr_mer_dice min = 0 max = 100 }}
        if = {{ limit = {{ check_variable = {{ mdr_mer_dice < mdr_mer_odds }} }} set_country_flag = mdr_mer_won }}
        else = {{ set_country_flag = {{ flag = mdr_mer_run_cd days = 180 value = 1 }} }}
    }}
    mdr_mer_retire = {{ {leave_offices} set_country_flag = {{ flag = mdr_mer_run_cd days = 180 value = 1 }} add_political_power = -11 mdr_mer_touch = yes }}

    # ---- votes ----
    # Proposer scope; input temp variable mdr_mer_id: a law, 200 + law to repeal it, 90 to suspend and 91 to readmit (global.mdr_mer_target).
    mdr_mer_table = {{
        if = {{ limit = {{ mdr_mer_is_president = yes }} add_political_power = -25 }}
        else = {{ add_political_power = -75 }}
        set_country_flag = {{ flag = mdr_mer_table_cd days = 120 value = 1 }}
        mdr_mer_open_vote = yes
    }}
    mdr_mer_open_vote = {{
        set_variable = {{ global.mdr_mer_vote = mdr_mer_id }}
        set_variable = {{ global.mdr_mer_vote_by = THIS.id }}
        set_variable = {{ global.mdr_mer_vote_end = global.num_days }}
        add_to_variable = {{ global.mdr_mer_vote_end = 30 }}
        clear_array = global.mdr_mer_yes
        clear_array = global.mdr_mer_no
        log = "[GetDateText]: [THIS.GetName]: MDR MERCOSUR vote opened, id [?global.mdr_mer_vote]"
        for_each_scope_loop = {{ array = {MEMBERS}
            if = {{ limit = {{ check_variable = {{ global.mdr_mer_vote_by = THIS.id }} }} add_to_array = {{ global.mdr_mer_yes = THIS }} }}
            else_if = {{ limit = {{ check_variable = {{ global.mdr_mer_vote > 89 }} check_variable = {{ global.mdr_mer_vote < 92 }} check_variable = {{ global.mdr_mer_target = THIS.id }} }} }}
            else_if = {{ limit = {{ is_ai = yes }} mdr_mer_ai_vote = yes }}
            else = {{ country_event = {{ id = mdr_mer.1 }} }}
        }}
        country_event = {{ id = mdr_mer.2 days = 30 }}
        mdr_mer_touch = yes
    }}
    mdr_mer_unvote = {{
        if = {{ limit = {{ is_in_array = {{ array = global.mdr_mer_yes value = THIS }} }} remove_from_array = {{ array = global.mdr_mer_yes value = THIS }} }}
        if = {{ limit = {{ is_in_array = {{ array = global.mdr_mer_no value = THIS }} }} remove_from_array = {{ array = global.mdr_mer_no value = THIS }} }}
    }}
    mdr_mer_vote_yes = {{ mdr_mer_unvote = yes if = {{ limit = {{ mdr_mer_vote_running = yes mdr_mer_member = yes }} add_to_array = {{ global.mdr_mer_yes = THIS }} }} mdr_mer_touch = yes }}
    mdr_mer_vote_no = {{ mdr_mer_unvote = yes if = {{ limit = {{ mdr_mer_vote_running = yes mdr_mer_member = yes }} add_to_array = {{ global.mdr_mer_no = THIS }} }} mdr_mer_touch = yes }}

    # AI member scope. mdr_mer_s is the integrationism it needs: 47 plus the resistance of the law, less the lean of its government.
    # With historical events on, a law whose real date has passed always gets the vote.
    mdr_mer_ai_vote = {{
        set_temp_variable = {{ mdr_mer_s = 47 }}
        var:global.mdr_mer_target = {{ save_event_target_as = mdr_mer_ev_target }}
        var:global.mdr_mer_vote_by = {{ save_event_target_as = mdr_mer_ev_by }}
        set_temp_variable = {{ mdr_mer_v = global.mdr_mer_vote }}
        {chain("mdr_mer_v", lean)}
        # Repeal: the more integrationist, the less it wants it.
        if = {{ limit = {{ check_variable = {{ mdr_mer_v > 199 }} }} set_temp_variable = {{ mdr_mer_s = 53 }} }}
        # Suspension: breaches of the accused, and whether it is a friend. Readmission: elections decide.
        if = {{ limit = {{ check_variable = {{ mdr_mer_v = 90 }} }}
            set_temp_variable = {{ mdr_mer_s = 71 }}
            var:global.mdr_mer_target = {{ set_temp_variable = {{ mdr_mer_w = mdr_mer_breach }} }}
            multiply_temp_variable = {{ mdr_mer_w = 6 }}
            subtract_from_temp_variable = {{ mdr_mer_s = mdr_mer_w }}
            if = {{ limit = {{ var:global.mdr_mer_target = {{ has_elections = no }} }} subtract_from_temp_variable = {{ mdr_mer_s = 17 }} }}
            if = {{ limit = {{ var:global.mdr_mer_target = {{ has_country_flag = mdr_mer_by_window }} }} subtract_from_temp_variable = {{ mdr_mer_s = 7 }} }}
            if = {{ limit = {{ has_opinion = {{ target = event_target:mdr_mer_ev_target value > 40 }} }} add_to_temp_variable = {{ mdr_mer_s = 19 }} }}
            if = {{ limit = {{ has_opinion = {{ target = event_target:mdr_mer_ev_target value < -20 }} }} subtract_from_temp_variable = {{ mdr_mer_s = 13 }} }}
        }}
        if = {{ limit = {{ check_variable = {{ mdr_mer_v = 91 }} }}
            set_temp_variable = {{ mdr_mer_s = 31 }}
            if = {{ limit = {{ var:global.mdr_mer_target = {{ has_elections = no }} }} add_to_temp_variable = {{ mdr_mer_s = 47 }} }}
            if = {{ limit = {{ var:global.mdr_mer_target = {{ has_country_flag = mdr_mer_wants_back }} }} subtract_from_temp_variable = {{ mdr_mer_s = 11 }} }}
            if = {{ limit = {{ var:global.mdr_mer_target = {{ has_country_flag = mdr_mer_looks_east }} }} add_to_temp_variable = {{ mdr_mer_s = 13 }} }}
        }}
        # Who asks matters.
        if = {{ limit = {{ has_opinion = {{ target = event_target:mdr_mer_ev_by value > 25 }} }} subtract_from_temp_variable = {{ mdr_mer_s = 7 }} }}
        if = {{ limit = {{ has_opinion = {{ target = event_target:mdr_mer_ev_by value < -25 }} }} add_to_temp_variable = {{ mdr_mer_s = 13 }} }}
        if = {{ limit = {{ has_idea = mdr_alca_member }} add_to_temp_variable = {{ mdr_mer_s = 9 }} }}
        if = {{ limit = {{ check_variable = {{ mdr_mer_v < 200 }} check_variable = {{ mdr_mer_integ > mdr_mer_s }} }} add_to_array = {{ global.mdr_mer_yes = THIS }} }}
        else_if = {{ limit = {{ check_variable = {{ mdr_mer_v > 199 }} check_variable = {{ mdr_mer_integ < mdr_mer_s }} }} add_to_array = {{ global.mdr_mer_yes = THIS }} }}
        else = {{ add_to_array = {{ global.mdr_mer_no = THIS }} }}
    }}

    # Any scope, 30 days after the vote opened (event mdr_mer.2; the monthly pass is the safety net).
    mdr_mer_resolve = {{
        if = {{ limit = {{ mdr_mer_vote_running = yes NOT = {{ check_variable = {{ global.mdr_mer_vote_end > global.num_days }} }} }}
            set_variable = {{ global.mdr_mer_last = global.mdr_mer_vote }}
            set_variable = {{ global.mdr_mer_last_yes = global.mdr_mer_yes^num }}
            set_variable = {{ global.mdr_mer_last_no = global.mdr_mer_no^num }}
            clr_global_flag = mdr_mer_last_passed
            if = {{ limit = {{ {inlaw(6)} }}
                # Majority: two thirds of the partners.
                set_temp_variable = {{ mdr_mer_w = global.mdr_mer_yes^num }}
                multiply_temp_variable = {{ mdr_mer_w = 3 }}
                set_temp_variable = {{ mdr_mer_r = {MEMBERS}^num }}
                multiply_temp_variable = {{ mdr_mer_r = 2 }}
                if = {{ limit = {{ NOT = {{ check_variable = {{ mdr_mer_w < mdr_mer_r }} }} }} set_global_flag = mdr_mer_last_passed }}
            }}
            else_if = {{ limit = {{ check_variable = {{ global.mdr_mer_no^num = 0 }} check_variable = {{ global.mdr_mer_yes^num > 1 }} }} set_global_flag = mdr_mer_last_passed }}
            set_temp_variable = {{ mdr_mer_v = global.mdr_mer_vote }}
            set_variable = {{ global.mdr_mer_vote = 0 }}
            if = {{ limit = {{ has_global_flag = mdr_mer_last_passed }} mdr_mer_enact = yes }}
            else = {{ mdr_mer_reject = yes }}
            log = "[GetDateText]: MDR MERCOSUR vote [?global.mdr_mer_last] closed: yes [?global.mdr_mer_last_yes], no [?global.mdr_mer_last_no]"
            for_each_scope_loop = {{ array = {MEMBERS} if = {{ limit = {{ is_ai = no }} country_event = {{ id = mdr_mer.3 }} }} }}
            clear_array = global.mdr_mer_yes
            clear_array = global.mdr_mer_no
            mdr_mer_touch = yes
        }}
    }}

    # A failed law cannot be tabled again by the AI for two years.
    mdr_mer_reject = {{
        for_each_scope_loop = {{ array = global.mdr_mer_no var:global.mdr_mer_vote_by = {{ add_opinion_modifier = {{ target = PREV modifier = mdr_mer_vetoed }} }} }}
        {chain("mdr_mer_v", [(i, f"set_global_flag = {{ flag = mdr_mer_rej_{i} days = 730 value = 1 }}") for i in IDS if LAWS[i]["hist"] != "start"])}
    }}

    mdr_mer_enact = {{
        {chain("mdr_mer_v", enact)}
        {chain("mdr_mer_v", repeal)}
        if = {{ limit = {{ check_variable = {{ mdr_mer_v = 90 }} }} var:global.mdr_mer_target = {{ mdr_mer_suspend = yes }} }}
        if = {{ limit = {{ check_variable = {{ mdr_mer_v = 91 }} }} var:global.mdr_mer_target = {{ mdr_mer_readmit = yes }} }}
        if = {{ limit = {{ check_variable = {{ mdr_mer_v < 90 }} }}
            for_each_scope_loop = {{ array = global.mdr_mer_yes set_temp_variable = {{ mdr_mer_add = 1 }} mdr_mer_integ_add = yes }}
            for_each_scope_loop = {{ array = global.mdr_mer_no set_temp_variable = {{ mdr_mer_add = -4 }} mdr_mer_integ_add = yes }}
        }}
        if = {{ limit = {{ OR = {{ {" ".join(f"check_variable = {{ mdr_mer_v = {i} }}" for i in big)} }} }} random_scope_in_array = {{ array = {MEMBERS} news_event = {{ id = mdr_mer.4 days = 1 }} }} }}
        mdr_mer_recalc = yes
        mdr_mer_shares = yes
    }}

    # ---- democratic clause ----
    # Accused scope. Millennium Dawn's own effect takes it out of the member array and out of the modifier.
    mdr_mer_suspend = {{
        if = {{ limit = {{ mdr_mer_member = yes }}
            set_country_flag = mdr_mer_suspended
            add_to_array = {{ global.mdr_mer_suspended = THIS }}
            set_variable = {{ global.mdr_mer_last_target = THIS.id }}
            MER_suspend_mercosur_member_effect = yes
            mdr_mer_drop_perks = yes
            add_ideas = mdr_mer_suspended_idea
            country_event = {{ id = mdr_mer.10 }}
            news_event = {{ id = mdr_mer.12 days = 1 }}
            mdr_mer_shares = yes
            mdr_mer_touch = yes
        }}
    }}
    mdr_mer_unmark_suspended = {{
        clr_country_flag = mdr_mer_suspended
        clr_country_flag = mdr_mer_wants_back
        if = {{ limit = {{ is_in_array = {{ array = global.mdr_mer_suspended value = THIS }} }} remove_from_array = {{ array = global.mdr_mer_suspended value = THIS }} }}
        if = {{ limit = {{ has_idea = mdr_mer_suspended_idea }} remove_ideas = mdr_mer_suspended_idea }}
        set_variable = {{ mdr_mer_breach = 1 }}
    }}
    # Millennium Dawn's accession event (mercosur.92) puts it back with the current values of the other members.
    mdr_mer_readmit = {{
        if = {{ limit = {{ has_country_flag = mdr_mer_suspended }}
            mdr_mer_unmark_suspended = yes
            country_event = {{ id = mercosur.92 }}
            country_event = {{ id = mdr_mer.11 days = 1 }}
        }}
    }}
    # Leaving for good. It stays an associate, so Millennium Dawn's petition for full membership is the way back.
    mdr_mer_leave = {{
        add_political_power = -100
        add_stability = -0.031
        for_each_scope_loop = {{ array = {MEMBERS} if = {{ limit = {{ NOT = {{ tag = ROOT }} }} add_opinion_modifier = {{ target = ROOT modifier = mdr_mer_insulted }} set_temp_variable = {{ mdr_mer_add = -3 }} mdr_mer_integ_add = yes }} }}
        MER_suspend_mercosur_member_effect = yes
        mdr_mer_drop_perks = yes
        if = {{ limit = {{ NOT = {{ has_idea = BRA_idea_associate_states }} }} add_ideas = BRA_idea_associate_states }}
        random_other_country = {{ limit = {{ mdr_mer_member = yes }} news_event = {{ id = mdr_mer.6 days = 1 }} }}
        mdr_mer_sync = yes
        mdr_mer_touch = yes
    }}

    # ---- mutual defence (law 30): every partner guarantees the others ----
    mdr_mer_guarantees_on = {{ for_each_scope_loop = {{ array = {MEMBERS} every_other_country = {{ limit = {{ mdr_mer_member = yes NOT = {{ has_war_with = PREV }} }} give_guarantee = PREV }} }} }}
    mdr_mer_guarantees_off = {{ for_each_scope_loop = {{ array = {MEMBERS} every_other_country = {{ limit = {{ mdr_mer_member = yes }} diplomatic_relation = {{ country = PREV relation = guarantee active = no }} }} }} }}

    # ---- campaigns ----
    # Country campaign: mdr_mer_dir is 1 (for) or -1 (against).
    mdr_mer_campaign_home = {{
        add_political_power = -31
        set_temp_variable_to_random = {{ var = mdr_mer_dice min = 3 max = 8 }}
        multiply_temp_variable = {{ mdr_mer_dice = mdr_mer_dir }}
        set_temp_variable = {{ mdr_mer_add = mdr_mer_dice }}
        mdr_mer_integ_add = yes
        set_country_flag = {{ flag = mdr_mer_camp_cd days = 120 value = 1 }}
        mdr_mer_shares = yes
        mdr_mer_touch = yes
    }}
    mdr_mer_campaign_bloc = {{
        if = {{ limit = {{ check_variable = {{ global.mdr_mer_off_7 = THIS.id }} }} add_political_power = -61 }}
        else = {{ add_political_power = -91 }}
        for_each_scope_loop = {{ array = {MEMBERS}
            set_temp_variable_to_random = {{ var = mdr_mer_dice min = 1 max = 5 }}
            multiply_temp_variable = {{ mdr_mer_dice = mdr_mer_dir }}
            set_temp_variable = {{ mdr_mer_add = mdr_mer_dice }}
            mdr_mer_integ_add = yes
            # Each partner likes or dislikes the campaign according to its own mood.
            if = {{ limit = {{ NOT = {{ tag = ROOT }} check_variable = {{ mdr_mer_integ < 41 }} check_variable = {{ mdr_mer_dir > 0 }} }} add_opinion_modifier = {{ target = ROOT modifier = mdr_mer_vetoed }} }}
            if = {{ limit = {{ NOT = {{ tag = ROOT }} check_variable = {{ mdr_mer_integ > 59 }} check_variable = {{ mdr_mer_dir < 0 }} }} add_opinion_modifier = {{ target = ROOT modifier = mdr_mer_vetoed }} }}
        }}
        set_country_flag = {{ flag = mdr_mer_campb_cd days = 270 value = 1 }}
        mdr_mer_shares = yes
        mdr_mer_touch = yes
    }}

    # ---- Parlasur ----
    {dec_eff}

    # ---- Bank of the South ----
    mdr_mer_bank_give = {{ {money(-0.7)} add_to_variable = {{ global.mdr_mer_bank = 0.7 }} add_to_variable = {{ mdr_mer_given = 0.7 }} set_temp_variable = {{ mdr_mer_add = 2 }} mdr_mer_integ_add = yes add_political_power = 5 set_country_flag = {{ flag = mdr_mer_give_cd days = 90 value = 1 }} mdr_mer_touch = yes }}
    mdr_mer_bank_loan = {{
        set_temp_variable = {{ mdr_mer_w = 1.3 }}
        if = {{ limit = {{ check_variable = {{ global.mdr_mer_off_5 = THIS.id }} check_variable = {{ global.mdr_mer_bank > 2.59 }} }} set_temp_variable = {{ mdr_mer_w = 2.6 }} }}
        subtract_from_variable = {{ global.mdr_mer_bank = mdr_mer_w }}
        set_temp_variable = {{ treasury_change = mdr_mer_w }}
        modify_treasury_effect = yes
        multiply_temp_variable = {{ mdr_mer_w = 1.17 }}
        add_to_variable = {{ mdr_mer_debt = mdr_mer_w }}
        mdr_mer_touch = yes
    }}
    mdr_mer_bank_repay = {{
        set_temp_variable = {{ treasury_change = mdr_mer_debt }}
        multiply_temp_variable = {{ treasury_change = -1 }}
        modify_treasury_effect = yes
        add_to_variable = {{ global.mdr_mer_bank = mdr_mer_debt }}
        set_variable = {{ mdr_mer_debt = 0 }}
        set_temp_variable = {{ mdr_mer_add = -1 }}
        mdr_mer_breach_add = yes
        mdr_mer_touch = yes
    }}
    mdr_mer_default = {{
        set_variable = {{ mdr_mer_debt = 0 }}
        set_temp_variable = {{ mdr_mer_add = 3 }}
        mdr_mer_breach_add = yes
        set_country_flag = mdr_mer_defaulted
        for_each_scope_loop = {{ array = {MEMBERS} if = {{ limit = {{ NOT = {{ tag = ROOT }} }} add_opinion_modifier = {{ target = ROOT modifier = mdr_mer_insulted }} }} }}
        mdr_mer_touch = yes
    }}

    # ---- chains of events ----
    # Paraguay, 2012 (events 50-53): the others answer; two votes for suspension are enough, the clause was already there.
    mdr_mer_par_consult = {{ set_variable = {{ global.mdr_mer_par_v = 0 }} for_each_scope_loop = {{ array = {MEMBERS} if = {{ limit = {{ NOT = {{ tag = PAR }} }} country_event = {{ id = mdr_mer.51 days = 2 }} }} }} }}
    mdr_mer_par_yes = {{
        add_to_variable = {{ global.mdr_mer_par_v = 1 }}
        if = {{ limit = {{ check_variable = {{ global.mdr_mer_par_v > 1.9 }} PAR = {{ mdr_mer_member = yes }} }}
            PAR = {{ mdr_mer_suspend = yes set_country_flag = mdr_mer_grudge }}
            if = {{ limit = {{ VEN = {{ exists = yes NOT = {{ mdr_mer_member = yes }} }} }} country_event = {{ id = mdr_mer.52 days = 7 }} }}
        }}
    }}
    mdr_mer_ven_enter = {{
        VEN = {{ country_event = {{ id = mercosur.92 }} set_country_flag = mdr_mer_by_window news_event = {{ id = mdr_mer.53 days = 2 }} }}
        if = {{ limit = {{ country_exists = PAR }} PAR = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_mer_insulted }} add_opinion_modifier = {{ target = VEN modifier = mdr_mer_insulted }} }} }}
    }}
    # Venezuela, 2016 (events 60-62).
    mdr_mer_ven_clash = {{ set_variable = {{ global.mdr_mer_ven_v = 0 }} for_each_scope_loop = {{ array = {MEMBERS} if = {{ limit = {{ NOT = {{ tag = VEN }} }} country_event = {{ id = mdr_mer.61 days = 3 }} }} }} VEN = {{ country_event = {{ id = mdr_mer.62 days = 121 }} }} }}
    mdr_mer_ven_no = {{ add_to_variable = {{ global.mdr_mer_ven_v = 1 }} }}
    mdr_mer_ven_deadline = {{ if = {{ limit = {{ mdr_mer_member = yes check_variable = {{ global.mdr_mer_ven_v > 1.9 }} check_variable = {{ mdr_mer_breach > 1.9 }} }} mdr_mer_suspend = yes }} }}
    mdr_mer_uru_consult = {{ for_each_scope_loop = {{ array = {MEMBERS} if = {{ limit = {{ NOT = {{ tag = URG }} }} country_event = {{ id = mdr_mer.71 days = 4 }} }} }} }}

    # Blue helmets (law 28): the country that leads the mission.
    mdr_mer_haiti_go = {{
        set_global_flag = mdr_mer_haiti_on
        set_country_flag = mdr_mer_haiti_lead
        add_manpower = -2300
        {money(-0.2)}
        add_ideas = mdr_mer_blue_helmets
        if = {{ limit = {{ country_exists = HAI }} HAI = {{ add_stability = 0.071 add_opinion_modifier = {{ target = PREV modifier = mdr_mer_grateful }} }} {influence("THIS", "HAI", 5.3)} }}
        country_event = {{ id = mdr_mer.90 days = 410 random_days = 120 }}
        mdr_mer_touch = yes
    }}
    mdr_mer_haiti_back = {{ clr_global_flag = mdr_mer_haiti_on clr_country_flag = mdr_mer_haiti_lead if = {{ limit = {{ has_idea = mdr_mer_blue_helmets }} remove_ideas = mdr_mer_blue_helmets }} add_manpower = 2100 mdr_mer_touch = yes }}

    # ---- monthly pass of the world: only the member array is walked ----
    mdr_mer_monthly_world = {{
        mdr_mer_start = yes
        if = {{ limit = {{ check_variable = {{ {MEMBERS}^num > 0 }} }}
            mdr_mer_sync = yes
            # Presidency: January and July.
            add_to_variable = {{ global.mdr_mer_term = 1 }}
            if = {{ limit = {{ check_variable = {{ global.mdr_mer_off_1 < 1 }} }} set_variable = {{ global.mdr_mer_term = 6 }} }}
            else_if = {{ limit = {{ var:global.mdr_mer_off_1 = {{ NOT = {{ mdr_mer_member = yes }} }} }} set_variable = {{ global.mdr_mer_term = 6 }} }}
            if = {{ limit = {{ check_variable = {{ global.mdr_mer_term > 5.9 }} }} set_variable = {{ global.mdr_mer_term = 0 }} mdr_mer_rotate = yes }}
            {office_month}
            for_each_scope_loop = {{ array = {MEMBERS} mdr_mer_monthly_member = yes }}
            if = {{ limit = {{ mdr_mer_vote_running = yes }} mdr_mer_resolve = yes }}
            else = {{ mdr_mer_ai_table = yes }}
            {stories}
            mdr_mer_touch = yes
        }}
    }}

    mdr_mer_monthly_member = {{
        # Mood: it drifts towards 50, a little higher for the left and lower for the right.
        set_temp_variable = {{ mdr_mer_add = 50 }}
        if = {{ limit = {{ mdr_mer_left = yes }} set_temp_variable = {{ mdr_mer_add = 61 }} }}
        else_if = {{ limit = {{ mdr_mer_right = yes }} set_temp_variable = {{ mdr_mer_add = 46 }} }}
        if = {{ limit = {{ has_idea = mdr_alca_member }} subtract_from_temp_variable = {{ mdr_mer_add = 13 }} }}
        subtract_from_temp_variable = {{ mdr_mer_add = mdr_mer_integ }}
        multiply_temp_variable = {{ mdr_mer_add = 0.017 }}
        mdr_mer_integ_add = yes
        # Breaches: no elections, a closed economy or a banned opposition add up; good conduct wears them off.
        set_temp_variable = {{ mdr_mer_add = -0.07 }}
        if = {{ limit = {{ has_elections = no }} set_temp_variable = {{ mdr_mer_add = 0.33 }} }}
        else_if = {{ limit = {{ OR = {{ has_country_flag = partyall_banned has_idea = mdr_isolated_economy }} }} set_temp_variable = {{ mdr_mer_add = 0.13 }} }}
        mdr_mer_breach_add = yes
        # Convergence fund, in billions a month: Brazil and Argentina pay, Paraguay and Uruguay receive.
        if = {{ limit = {{ {inlaw(16)} }}
            set_temp_variable = {{ treasury_change = 0.007 }}
            if = {{ limit = {{ original_tag = BRA }} set_temp_variable = {{ treasury_change = -0.041 }} }}
            else_if = {{ limit = {{ original_tag = ARG }} set_temp_variable = {{ treasury_change = -0.016 }} }}
            else_if = {{ limit = {{ original_tag = PAR }} set_temp_variable = {{ treasury_change = 0.029 }} }}
            else_if = {{ limit = {{ original_tag = URG }} set_temp_variable = {{ treasury_change = 0.019 }} }}
            modify_treasury_effect = yes
        }}
        if = {{ limit = {{ has_global_flag = mdr_mer_itaipu_fair original_tag = PAR }} {money(0.021)} }}
        if = {{ limit = {{ has_global_flag = mdr_mer_itaipu_fair original_tag = BRA }} {money(-0.021)} }}
        # Bank instalments: a thirtieth of the debt a month.
        if = {{ limit = {{ check_variable = {{ mdr_mer_debt > 0.01 }} }}
            if = {{ limit = {{ check_variable = {{ treasury < 0 }} NOT = {{ has_country_flag = mdr_mer_late_cd }} }}
                set_country_flag = {{ flag = mdr_mer_late_cd days = 365 value = 1 }}
                country_event = {{ id = mdr_mer.120 }}
            }}
            else = {{
                set_temp_variable = {{ mdr_mer_w = mdr_mer_debt }}
                multiply_temp_variable = {{ mdr_mer_w = 0.033 }}
                if = {{ limit = {{ check_variable = {{ mdr_mer_w < 0.013 }} }} set_temp_variable = {{ mdr_mer_w = mdr_mer_debt }} }}
                subtract_from_variable = {{ mdr_mer_debt = mdr_mer_w }}
                add_to_variable = {{ global.mdr_mer_bank = mdr_mer_w }}
                set_temp_variable = {{ treasury_change = mdr_mer_w }}
                multiply_temp_variable = {{ treasury_change = -1 }}
                modify_treasury_effect = yes
            }}
        }}
        # The currencies fall with the laws behind them; a partner that goes broke drags the others.
        if = {{ limit = {{ has_idea = mdr_mer_sucre NOT = {{ {inlaw(18)} }} }} remove_ideas = mdr_mer_sucre }}
        if = {{ limit = {{ has_idea = mdr_mer_currency NOT = {{ {inlaw(19)} }} }} remove_ideas = mdr_mer_currency }}
        if = {{ limit = {{ has_idea = mdr_mer_currency has_active_mission = bankruptcy_incoming_collapse NOT = {{ has_global_flag = mdr_mer_contagion_cd }} }}
            set_global_flag = {{ flag = mdr_mer_contagion_cd days = 900 value = 1 }}
            for_each_scope_loop = {{ array = {MEMBERS} if = {{ limit = {{ has_idea = mdr_mer_currency NOT = {{ has_active_mission = bankruptcy_incoming_collapse }} }} country_event = {{ id = mdr_mer.121 days = 4 }} }} }}
        }}
        if = {{ limit = {{ is_ai = yes }} mdr_mer_ai_monthly = yes }}
    }}

    # ---- AI ----
    # What a player does from the window, the AI does here once a month, with the same costs.
    mdr_mer_ai_monthly = {{
        # Campaigns: left governments push the bloc, right ones cool it.
        if = {{ limit = {{ has_political_power > 120 NOT = {{ has_country_flag = mdr_mer_camp_cd }} has_war = no }}
            random_list = {{
                90 = {{ }}
                5 = {{ modifier = {{ factor = 0 NOT = {{ mdr_mer_left = yes }} }} modifier = {{ factor = 0 check_variable = {{ mdr_mer_integ > 71 }} }} set_temp_variable = {{ mdr_mer_dir = 1 }} mdr_mer_campaign_home = yes }}
                3 = {{ modifier = {{ factor = 0 NOT = {{ mdr_mer_right = yes }} }} modifier = {{ factor = 0 check_variable = {{ mdr_mer_integ < 37 }} }} set_temp_variable = {{ mdr_mer_dir = -1 }} mdr_mer_campaign_home = yes }}
            }}
        }}
        if = {{ limit = {{ {inlaw(17)} }}
            if = {{ limit = {{ check_variable = {{ treasury > 17 }} check_variable = {{ mdr_mer_integ > 54 }} NOT = {{ has_country_flag = mdr_mer_give_cd }} }} random = {{ chance = 9 mdr_mer_bank_give = yes }} }}
            else_if = {{ limit = {{ check_variable = {{ treasury < 1 }} check_variable = {{ mdr_mer_debt < 0.5 }} check_variable = {{ global.mdr_mer_bank > 1.4 }} }} random = {{ chance = 21 mdr_mer_bank_loan = yes }} }}
            if = {{ limit = {{ check_variable = {{ mdr_mer_debt > 0.01 }} check_variable = {{ treasury > 23 }} }} mdr_mer_bank_repay = yes }}
        }}
        if = {{ limit = {{ {inlaw(18)} NOT = {{ has_idea = mdr_mer_sucre }} mdr_mer_left = yes check_variable = {{ mdr_mer_integ > 57 }} }} random = {{ chance = 11 add_ideas = mdr_mer_sucre }} }}
        if = {{ limit = {{ has_idea = mdr_mer_sucre mdr_mer_right = yes }} random = {{ chance = 13 remove_ideas = mdr_mer_sucre }} }}
        if = {{ limit = {{ {inlaw(19)} NOT = {{ has_idea = mdr_mer_currency }} check_variable = {{ mdr_mer_integ > 61 }} NOT = {{ has_active_mission = bankruptcy_incoming_collapse }} }} random = {{ chance = 9 mdr_mer_adopt_currency = yes }} }}
        # Brazil led the mission to Haiti in June 2004.
        if = {{ limit = {{ {inlaw(28)} original_tag = BRA country_exists = HAI NOT = {{ has_global_flag = mdr_mer_haiti_on }} NOT = {{ has_global_flag = mdr_mer_haiti_done }} date > 2004.5.31 has_war = no has_manpower > 20000 }} set_global_flag = mdr_mer_haiti_done mdr_mer_haiti_go = yes }}
        if = {{ limit = {{ has_country_flag = mdr_mer_haiti_lead date > 2017.10.15 }} mdr_mer_haiti_back = yes }}
        # Argentina takes the Malvinas to the plenary; the left goes after foreign bases and burnings, everybody after human rights.
        if = {{ limit = {{ {inlaw(3)} has_political_power > 90 NOT = {{ has_country_flag = mdr_mer_decl_ai }} }}
            set_country_flag = {{ flag = mdr_mer_decl_ai days = 700 value = 1 }}
            mdr_mer_seats_calc = yes
            if = {{ limit = {{ check_variable = {{ mdr_mer_decl_score > 49.9 }} }}
                random_list = {{
                    60 = {{ }}
                    40 = {{ modifier = {{ factor = 0 NOT = {{ original_tag = ARG }} }} add_political_power = -35 mdr_mer_declare_1 = yes }}
                    7 = {{ modifier = {{ factor = 0 NOT = {{ mdr_mer_left = yes }} }} add_political_power = -35 mdr_mer_declare_2 = yes }}
                    5 = {{ modifier = {{ factor = 0 has_elections = no }} add_political_power = -35 mdr_mer_declare_3 = yes }}
                    5 = {{ add_political_power = -35 mdr_mer_declare_4 = yes }}
                }}
            }}
        }}
    }}
    mdr_mer_adopt_currency = {{ if = {{ limit = {{ has_idea = mdr_mer_sucre }} remove_ideas = mdr_mer_sucre }} add_ideas = mdr_mer_currency add_stability = -0.013 mdr_mer_touch = yes }}

    # What reaches the table when nobody is voting. Historical: the real law in its real date. Dynamic: something possible, about twice a year.
    # The president tables it when it is an AI; otherwise any AI member does.
    mdr_mer_ai_table = {{
        set_temp_variable = {{ mdr_mer_id = 0 }}
        # Suspended partners come back once they vote again: Paraguay waited a year.
        if = {{ limit = {{ check_variable = {{ global.mdr_mer_suspended^num > 0 }} }}
            for_each_scope_loop = {{ array = global.mdr_mer_suspended
                add_to_variable = {{ mdr_mer_out = 1 }}
                if = {{ limit = {{ check_variable = {{ mdr_mer_out > 11.9 }} has_elections = yes OR = {{ NOT = {{ original_tag = VEN }} date > 2028.1.1 }} check_variable = {{ mdr_mer_id = 0 }} }}
                    set_variable = {{ mdr_mer_out = 0 }}
                    set_variable = {{ global.mdr_mer_target = THIS.id }}
                    set_temp_variable = {{ mdr_mer_id = 91 }}
                }}
            }}
        }}
        # Somebody without elections for well over a year.
        if = {{ limit = {{ check_variable = {{ mdr_mer_id = 0 }} NOT = {{ has_global_flag = mdr_mer_susp_cd }} }}
            for_each_scope_loop = {{ array = {MEMBERS}
                if = {{ limit = {{ check_variable = {{ mdr_mer_breach > 6.9 }} check_variable = {{ mdr_mer_id = 0 }} }} set_global_flag = {{ flag = mdr_mer_susp_cd days = 540 value = 1 }} set_variable = {{ global.mdr_mer_target = THIS.id }} set_temp_variable = {{ mdr_mer_id = 90 }} }}
            }}
        }}
        if = {{ limit = {{ {HIST} }} {propose_hist} }}
        else = {{ if = {{ limit = {{ check_variable = {{ mdr_mer_id = 0 }} }} random = {{ chance = 17 random_list = {{ {propose_dyn} }} }} }} }}
        if = {{ limit = {{ check_variable = {{ mdr_mer_id > 0 }} }}
            if = {{ limit = {{ check_variable = {{ global.mdr_mer_off_1 > 0 }} var:global.mdr_mer_off_1 = {{ is_ai = yes NOT = {{ check_variable = {{ global.mdr_mer_target = THIS.id }} }} }} }} var:global.mdr_mer_off_1 = {{ mdr_mer_open_vote = yes }} }}
            else = {{ random_scope_in_array = {{ array = {MEMBERS} limit = {{ is_ai = yes NOT = {{ check_variable = {{ global.mdr_mer_target = THIS.id }} }} }} mdr_mer_open_vote = yes }} }}
        }}
    }}

    # ---- diagnostics (mdr_diag_crisis2_decisions.txt) ----
    mdr_mer_diag_all_laws = {{ {" ".join(f"if = {{ limit = {{ NOT = {{ {inlaw(i)} }} }} add_to_array = {{ global.mdr_mer_laws = {i} }} }}" for i in IDS if i not in (9, 14, 20, 31, 34))} mdr_mer_recalc = yes mdr_mer_shares = yes mdr_mer_touch = yes }}
    """
    m.write("common/scripted_effects/mdr_mercosur.txt", t)
    m.write("common/dynamic_modifiers/mdr_mercosur_modifiers.txt",
            "mdr_mercosur_modifier = { icon = GFX_idea_mercosur_trade " + " ".join(f"{k} = global.mdr_mer_m_{k}" for k in USED_MODS) + " }",
            "# The bloc's laws in force, added up by mdr_mer_recalc (mdr_mercosur.txt).\n")
    m.loc("mdr_mercosur_modifier", "Leyes del MERCOSUR", "MERCOSUR Laws")


# ================================================================ ideas
def ideas():
    for o, (pic, es, en, des, den, _l, _f, mods) in OFFICES.items():
        m.idea(f"mdr_mer_office_{o}", pic, mods, "MERCOSUR: " + es, "MERCOSUR: " + en, des, den)
    m.idea("mdr_mer_sucre", "bricks_bank", {"interest_rate_multiplier_modifier": -0.31, "trade_opinion_factor": 0.05, "foreign_influence_modifier": -0.013},
           "Usamos el SUCRE", "We Use the SUCRE", "Saldamos el comercio con los vecinos sin comprar un solo dólar.", "We settle trade with our neighbours without buying a single dollar.")
    m.idea("mdr_mer_currency", "international_bankers", {"interest_rate_multiplier_modifier": -0.57, "productivity_growth_modifier": 0.009, "political_power_factor": -0.05, "tax_gain_multiplier_modifier": 0.013},
           "La moneda común", "The Common Currency", "Un banco central que no manda nadie y del que todos se quejan. Si un socio quiebra, la corrida cruza la frontera.",
           "A central bank nobody runs and everybody complains about. If a partner goes broke, the bank run crosses the border.")
    m.idea("mdr_mer_contagion", "financial_crisis", {"stability_factor": -0.05, "productivity_growth_modifier": -0.013, "interest_rate_multiplier_modifier": 1.3},
           "Contagio financiero", "Financial Contagion", "La quiebra del vecino llegó antes que el diario.", "The neighbour's bankruptcy arrived before the newspaper.")
    m.idea("mdr_mer_suspended_idea", "generic_oppression", {"foreign_influence_modifier": -0.07, "political_power_factor": -0.05, "trade_opinion_factor": -0.07},
           "Suspendidos del MERCOSUR", "Suspended from MERCOSUR", "Sin voto, sin fondos y con el cartel puesto delante de una silla vacía.", "No vote, no funds, and our sign in front of an empty chair.")
    m.idea("mdr_mer_blue_helmets", "un_member", {"experience_gain_army": 0.09, "political_power_gain": 0.05, "army_org_factor": 0.013},
           "Cascos azules en Haití", "Blue Helmets in Haiti", "La brigada Cruz del Sur patrulla Puerto Príncipe bajo nuestro mando.", "The Southern Cross brigade patrols Port-au-Prince under our command.")
    m.idea("mdr_mer_no_bases", "mercosur_people", {"drift_defence_factor": 0.09, "foreign_influence_modifier": 0.011}, "Sin bases extranjeras", "No Foreign Bases",
           "El Parlasur cerró la puerta a las bases de afuera.", "Parlasur closed the door to outside bases.")
    m.idea("mdr_mer_amazon_pledge", "mercosur_member", {"productivity_growth_modifier": -0.002, "stability_factor": 0.011, "foreign_influence_modifier": 0.017}, "Compromiso por la Amazonia", "Amazon Pledge",
           "Menos humo y más inspectores, al menos en el papel y en los satélites.", "Less smoke and more inspectors, at least on paper and on satellite.")
    m.write_ideas("mdr_mercosur_ideas")


# ================================================================ scripted localisation and texts
def texts():
    def vote_names(name, var):
        o = f"defined_text = {{ name = {name} "
        for i in IDS:
            o += f"text = {{ trigger = {{ check_variable = {{ {var} = {i} }} }} localization_key = MDR_MER_L{i} }} "
            o += f"text = {{ trigger = {{ check_variable = {{ {var} = {200 + i} }} }} localization_key = MDR_MER_REP{i} }} "
        o += f"text = {{ trigger = {{ check_variable = {{ {var} = 90 }} }} localization_key = MDR_MER_V90 }} "
        o += f"text = {{ trigger = {{ check_variable = {{ {var} = 91 }} }} localization_key = MDR_MER_V91 }} "
        return o + "text = { localization_key = MDR_MER_V0 } }"
    off = ""
    for o in OFFICES:
        off += f"defined_text = {{ name = MdrMerOff{o} text = {{ trigger = {{ check_variable = {{ global.mdr_mer_off_{o} > 0 }} }} localization_key = MDR_MER_OFF{o}_HOLDER }} text = {{ localization_key = MDR_MER_OFF_VACANT }} }}\n"
        m.loc(f"MDR_MER_OFF{o}_HOLDER", f"§Y[?global.mdr_mer_off_{o}.GetName]§!", f"§Y[?global.mdr_mer_off_{o}.GetName]§!")
    st = """
    defined_text = { name = MdrMerMood
        text = { trigger = { check_variable = { mdr_mer_integ > 70 } } localization_key = MDR_MER_MOOD_5 }
        text = { trigger = { check_variable = { mdr_mer_integ > 56 } } localization_key = MDR_MER_MOOD_4 }
        text = { trigger = { check_variable = { mdr_mer_integ > 43 } } localization_key = MDR_MER_MOOD_3 }
        text = { trigger = { check_variable = { mdr_mer_integ > 27 } } localization_key = MDR_MER_MOOD_2 }
        text = { localization_key = MDR_MER_MOOD_1 } }
    defined_text = { name = MdrMerRule text = { trigger = { is_in_array = { global.mdr_mer_laws = 6 } } localization_key = MDR_MER_RULE_MAJ } text = { localization_key = MDR_MER_RULE_CON } }
    defined_text = { name = MdrMerMyVote
        text = { trigger = { is_in_array = { array = global.mdr_mer_yes value = THIS } } localization_key = MDR_MER_MY_YES }
        text = { trigger = { is_in_array = { array = global.mdr_mer_no value = THIS } } localization_key = MDR_MER_MY_NO }
        text = { localization_key = MDR_MER_MY_ABS } }
    defined_text = { name = MdrMerMoney
        text = { trigger = { has_idea = mdr_mer_currency } localization_key = MDR_MER_MONEY_SUR }
        text = { trigger = { has_idea = mdr_mer_sucre } localization_key = MDR_MER_MONEY_SUCRE }
        text = { localization_key = MDR_MER_MONEY_OWN } }
    defined_text = { name = MdrMerStatus
        text = { trigger = { mdr_mer_member = yes } localization_key = MDR_MER_ST_MEMBER }
        text = { trigger = { has_country_flag = mdr_mer_suspended } localization_key = MDR_MER_ST_SUSP }
        text = { trigger = { has_idea = BRA_idea_associate_states } localization_key = MDR_MER_ST_ASSOC }
        text = { localization_key = MDR_MER_ST_OUT } }
    """
    m.write("common/scripted_localisation/mdr_mercosur_loc.txt", vote_names("MdrMerVoteName", "global.mdr_mer_vote") + "\n" + vote_names("MdrMerLastName", "global.mdr_mer_last") + "\n" + vote_names("MdrMerRowName", "v").replace("MDR_MER_L", "MDR_MER_N").replace("MDR_MER_REP", "MDR_MER_RN") + "\n" + "defined_text = { name = MdrMerRowTT " + " ".join(f"text = {{ trigger = {{ OR = {{ check_variable = {{ v = {i} }} check_variable = {{ v = {200 + i} }} }} }} localization_key = MDR_MER_T{i} }}" for i in IDS) + " text = { localization_key = MDR_MER_V0 } }\n" + off + st)

    L = m.loc
    for i in IDS:
        l = LAWS[i]
        L(f"MDR_MER_L{i}", *l["title"])
        L(f"MDR_MER_N{i}", *l["short"])
        L(f"MDR_MER_RN{i}", f"§RDerogar:§! {l['short'][0]}", f"§RRepeal:§! {l['short'][1]}")
        L(f"MDR_MER_REP{i}", f"Derogar: {l['title'][0]}", f"Repeal: {l['title'][1]}")
        tt = []
        for x in (0, 1):
            s = f"§Y{l['title'][x]}§!\\n§g{CATS[l['cat']][x]}§!\\n\\n{l['desc'][x]}\\n\\n"
            for k, v in l["mods"].items():
                nm = MODS[k]
                val = f"{v * 100:+.1f}%" if nm[2] else f"{v:+.2f}"
                if x == 0:
                    val = val.replace(".", ",")
                s += f"{nm[x]}: §C{val}§!\\n"
            if l["integ"]:
                s += (f"Integracionismo de todos: §C{l['integ']:+d}§!\\n" if x == 0 else f"Integrationism of every partner: §C{l['integ']:+d}§!\\n")
            if l["req"]:
                s += ("\\nRequiere: §Y" if x == 0 else "\\nRequires: §Y") + req_text(l, x) + "§!"
            if l["excl"]:
                s += ("\\nExcluye: §R" if x == 0 else "\\nExcludes: §R") + ", ".join(LAWS[e]["short"][x] for e in l["excl"]) + "§!"
            likes = l["lean"]
            who = []
            if likes[0] - likes[1] > 7:
                who = ("la izquierda", "the left")
            elif likes[1] - likes[0] > 7:
                who = ("la derecha", "the right")
            if who:
                s += (f"\\nLa mira con simpatía {who[0]}." if x == 0 else f"\\nFavoured by {who[1]}.")
            tt.append(s)
        L(f"MDR_MER_T{i}", *tt)
    for o, (_p, es, en, des, den, law_id, _f, mods) in OFFICES.items():
        L(f"MDR_MER_OFF{o}", es, en)
        need = ("", "") if not law_id else (f"\\n\\nLo crea: §Y{LAWS[law_id]['short'][0]}§!", f"\\n\\nCreated by: §Y{LAWS[law_id]['short'][1]}§!")
        ex = ("", "") if o == 1 else ("\\n\\nCandidatura: 43 de poder político. Probabilidad: §Y[?mdr_mer_odds|0]%§!. El mandato dura 2 años.", "\\n\\nCandidacy: 43 political power. Chance: §Y[?mdr_mer_odds|0]%§!. The term lasts 2 years.")
        L(f"MDR_MER_OFF{o}_TT", f"§Y{es}§!\\n{des}{need[0]}{ex[0]}", f"§Y{en}§!\\n{den}{need[1]}{ex[1]}")
        if o > 1:
            L(f"MDR_MER_OFF{o}_DTT", f"[!mdr_mer_off_{o}_back_click_enabled]", f"[!mdr_mer_off_{o}_back_click_enabled]")
    for n, (es, en, des, den) in DECLARATIONS.items():
        L(f"MDR_MER_DEC{n}", es, en)
        L(f"MDR_MER_DEC{n}_TT", f"§Y{es}§!\\n{des}\\n\\nCuesta 35 de poder político. Necesita la mitad de las bancas: hoy la apoyaría el §Y[?mdr_mer_decl_score|0]%§!. Si pierde, perdemos 9 más.",
          f"§Y{en}§!\\n{den}\\n\\nCosts 35 political power. It needs half the seats: today §Y[?mdr_mer_decl_score|0]%§! would back it. If it fails, we lose 9 more.")
        L(f"MDR_MER_DEC{n}_DTT", f"[!mdr_mer_dec_{n}_click_enabled]", f"[!mdr_mer_dec_{n}_click_enabled]")
    for k, es, en in [
        ("MDR_MER_OPEN_TT", "§YMERCOSUR§! (Mayús + I)", "§YMERCOSUR§! (Shift + I)"),
        ("MDR_MER_OPEN_DTT", "Cargos, leyes, Parlasur, Consejo y Banco del Sur.", "Offices, laws, Parlasur, Council and Bank of the South."),
        ("MDR_MER_TITLE", "MERCOSUR", "MERCOSUR"),
        ("MDR_MER_TAB_1", "Cargos", "Offices"), ("MDR_MER_TAB_2", "Información", "Information"), ("MDR_MER_TAB_3", "Parlasur", "Parlasur"),
        ("MDR_MER_TAB_4", "Consejo", "Council"), ("MDR_MER_TAB_5", "Banco", "Bank"),
        ("MDR_MER_TAB_1_TT", "Quién ocupa cada cargo del bloque.", "Who holds each office of the bloc."),
        ("MDR_MER_TAB_2_TT", "Los socios, su peso, su ánimo y sus incumplimientos.", "The partners, their weight, their mood and their breaches."),
        ("MDR_MER_TAB_3_TT", "Bancas y declaraciones. Se abre con el Parlamento del MERCOSUR.", "Seats and declarations. Opens with the Parliament of MERCOSUR."),
        ("MDR_MER_TAB_4_TT", "La votación en curso, las suspensiones y la fuerza de paz.", "The vote under way, suspensions and the peace force."),
        ("MDR_MER_TAB_5_TT", "Banco del Sur, SUCRE y moneda común. Se abre con el Banco del Sur.", "Bank of the South, SUCRE and common currency. Opens with the Bank of the South."),
        ("MDR_MER_MAP_BTN_TT", "Lista de leyes del MERCOSUR", "MERCOSUR Law List"),
        ("MDR_MER_MAP_BTN_DTT", "Abre el diagrama en el navegador del juego: requisitos, categorías y exclusiones.", "Opens the diagram in the game's browser: requirements, categories and exclusions."),
        ("MDR_MER_OFF_VACANT", "§gVacante§!", "§gVacant§!"),
        ("MDR_MER_RETIRE", "Dejar el cargo", "Leave office"), ("MDR_MER_RETIRE_TT", "Renunciamos al cargo que tenemos (11 de poder político). No podremos postularnos por 180 días.", "We resign the office we hold (11 political power). We cannot run again for 180 days."),
        ("MDR_MER_H_COUNTRY", "País", "Country"), ("MDR_MER_H_POP", "Población", "Population"), ("MDR_MER_H_SHARE", "% bloque", "% of bloc"), ("MDR_MER_H_INTEG", "Integr.", "Integr."), ("MDR_MER_H_BREACH", "Incump.", "Breaches"),
        ("MDR_MER_H_INTEG_TT", "Integracionismo, de 0 a 100: cuánto quiere cada gobierno al bloque. Decide los votos de la IA.", "Integrationism, 0 to 100: how much each government wants the bloc. It decides the AI's votes."),
        ("MDR_MER_H_BREACH_TT", "Incumplimientos, de 0 a 12. Con 5 se puede pedir la suspensión; con 7 un país ya no propone nada. Gobernar sin elecciones, no pagarle al banco y desoír fallos los suben; el buen comportamiento los baja.",
         "Breaches, 0 to 12. At 5 a suspension can be requested; at 7 a country can no longer table anything. Ruling without elections, not paying the bank and ignoring rulings raise them; good conduct lowers them."),
        ("MDR_MER_ROW_POP", "[?THIS.population_total_m|1]M", "[?THIS.population_total_m|1]M"), ("MDR_MER_ROW_SHARE", "[?THIS.mdr_mer_share|1]%", "[?THIS.mdr_mer_share|1]%"),
        ("MDR_MER_ROW_INTEG", "[?THIS.mdr_mer_integ|Y0]", "[?THIS.mdr_mer_integ|Y0]"), ("MDR_MER_ROW_BREACH", "[?THIS.mdr_mer_breach|R1]", "[?THIS.mdr_mer_breach|R1]"),
        ("MDR_MER_SUSP_BTN", "Suspender", "Suspend"),
        ("MDR_MER_SUSP_BTN_TT", "Pedir la suspensión de §Y[THIS.GetName]§! por la cláusula democrática. Hace falta que no tenga elecciones o que sume 5 incumplimientos.", "Request the suspension of §Y[THIS.GetName]§! under the democratic clause. It must have no elections or 5 breaches."),
        ("MDR_MER_VALUES", "Valores del bloque: §Y[?global.mdr_mer_avg|0]§!", "Bloc values: §Y[?global.mdr_mer_avg|0]§!"),
        ("MDR_MER_VALUES_TT", "Integracionismo promedio, pesado por población.", "Average integrationism, weighted by population."),
        ("MDR_MER_OWN", "Nosotros: §Y[?mdr_mer_integ|0]§! ([MdrMerMood])", "Us: §Y[?mdr_mer_integ|0]§! ([MdrMerMood])"),
        ("MDR_MER_MOOD_5", "§Gpatria grande§!", "§Gone homeland§!"), ("MDR_MER_MOOD_4", "§Gintegracionista§!", "§Gintegrationist§!"), ("MDR_MER_MOOD_3", "§Ypragmático§!", "§Ypragmatic§!"), ("MDR_MER_MOOD_2", "§Odesconfiado§!", "§Owary§!"), ("MDR_MER_MOOD_1", "§Rsoberanista§!", "§Rsovereigntist§!"),
        ("MDR_MER_POP", "Población total: §Y[?global.mdr_mer_pop|1]§! M", "Total population: §Y[?global.mdr_mer_pop|1]§! M"),
        ("MDR_MER_STATUS", "Estado: [MdrMerStatus]", "Status: [MdrMerStatus]"), ("MDR_MER_ST_MEMBER", "§Gsocio pleno§!", "§Gfull member§!"), ("MDR_MER_ST_SUSP", "§Rsuspendido§!", "§Rsuspended§!"), ("MDR_MER_ST_ASSOC", "§Yasociado§!", "§Yassociate§!"), ("MDR_MER_ST_OUT", "§gfuera del bloque§!", "§goutside the bloc§!"),
        ("MDR_MER_LAWS_N", "Leyes vigentes: §Y[?global.mdr_mer_laws^num|0]§!", "Laws in force: §Y[?global.mdr_mer_laws^num|0]§!"),
        ("MDR_MER_C_HP", "A favor (país)", "For (country)"), ("MDR_MER_C_HP_TT", "Campaña por la integración en nuestro país: entre 3 y 8 puntos más. Cuesta 31 de poder político; una cada 120 días.", "Campaign for integration at home: 3 to 8 points more. Costs 31 political power; one every 120 days."),
        ("MDR_MER_C_HM", "En contra (país)", "Against (country)"), ("MDR_MER_C_HM_TT", "Campaña soberanista en nuestro país: entre 3 y 8 puntos menos. Cuesta 31 de poder político; una cada 120 días.", "Sovereigntist campaign at home: 3 to 8 points less. Costs 31 political power; one every 120 days."),
        ("MDR_MER_C_BP", "A favor (bloque)", "For (bloc)"), ("MDR_MER_C_BP_TT", "Campaña en todos los países del bloque: entre 1 y 5 puntos más. Cuesta 91 (61 si presidimos la Comisión de Representantes). Los gobiernos desconfiados se molestan.", "Campaign across the bloc: 1 to 5 points more. Costs 91 (61 if we chair the Representatives Committee). Wary governments take offence."),
        ("MDR_MER_C_BM", "En contra (bloque)", "Against (bloc)"), ("MDR_MER_C_BM_TT", "Campaña contra la integración en todo el bloque: entre 1 y 5 puntos menos. Cuesta 91 (61 si presidimos la Comisión de Representantes). Los integracionistas no lo perdonan.", "Campaign against integration across the bloc: 1 to 5 points less. Costs 91 (61 if we chair the Representatives Committee). Integrationists do not forgive it."),
        ("MDR_MER_LEAVE", "Salir del bloque", "Leave the bloc"), ("MDR_MER_LEAVE_TT", "§RAbandonar el MERCOSUR.§! Cuesta 100 de poder político y 3,1% de estabilidad. Perdemos las leyes, los cargos y la moneda del bloque, y quedamos como asociado. El primer clic pregunta; el segundo firma.", "§RLeave MERCOSUR.§! Costs 100 political power and 3.1% stability. We lose the bloc's laws, offices and currency, and stay as an associate. The first click asks; the second signs."),
        ("MDR_MER_LEAVE2", "¿Seguro? Firmar", "Sure? Sign"),
        ("MDR_MER_PARL_T", "Parlamento del MERCOSUR — [?global.mdr_mer_seats_all|0] bancas", "Parliament of MERCOSUR — [?global.mdr_mer_seats_all|0] seats"),
        ("MDR_MER_BL1", "§GIntegracionistas§!: §Y[?global.mdr_mer_bl_1|0]§!", "§GIntegrationists§!: §Y[?global.mdr_mer_bl_1|0]§!"), ("MDR_MER_BL2", "§RSoberanistas§!: §Y[?global.mdr_mer_bl_2|0]§!", "§RSovereigntists§!: §Y[?global.mdr_mer_bl_2|0]§!"), ("MDR_MER_BL3", "§CLiberales§!: §Y[?global.mdr_mer_bl_3|0]§!", "§CLiberals§!: §Y[?global.mdr_mer_bl_3|0]§!"),
        ("MDR_MER_H_SEATS", "Bancas", "Seats"), ("MDR_MER_ROW_SEATS", "[?THIS.mdr_mer_seats|Y0]", "[?THIS.mdr_mer_seats|Y0]"),
        ("MDR_MER_DEC_T", "Declaraciones del plenario", "Plenary declarations"),
        ("MDR_MER_DEC_NOTE", "Apoyo de hoy: §Y[?mdr_mer_decl_score|0]%§! (hace falta 50%). Las bancas integracionistas votan a favor.", "Support today: §Y[?mdr_mer_decl_score|0]%§! (50% needed). Integrationist seats vote in favour."),
        ("MDR_MER_PARL_OFF", "Los diputados regionales todavía no existen. Hace falta aprobar §YParlasur§! en la pestaña Consejo.", "Regional legislators do not exist yet. §YParlasur§! has to be passed in the Council tab."),
        ("mdr_mer_decl_ok_tt", "Si el plenario la aprueba, se aplica en el acto.", "If the plenary approves it, it applies at once."),
        ("MDR_MER_VOTE_T", "En votación", "On the table"), ("MDR_MER_VOTE_NAME", "§Y[MdrMerVoteName]§!", "§Y[MdrMerVoteName]§!"), ("MDR_MER_V0", "Nada en la mesa", "Nothing on the table"),
        ("MDR_MER_V90", "Suspender a [?global.mdr_mer_target.GetName]", "Suspend [?global.mdr_mer_target.GetName]"), ("MDR_MER_V91", "Readmitir a [?global.mdr_mer_target.GetName]", "Readmit [?global.mdr_mer_target.GetName]"),
        ("MDR_MER_VOTE_INFO", "Propone: §Y[?global.mdr_mer_vote_by.GetName]§!. Cierra en §Y[?global.mdr_mer_left|0]§! días. [MdrMerRule]", "Tabled by: §Y[?global.mdr_mer_vote_by.GetName]§!. Closes in §Y[?global.mdr_mer_left|0]§! days. [MdrMerRule]"),
        ("MDR_MER_VOTE_NONE", "Elegí una ley de la lista de abajo para llevarla a votación. [MdrMerRule]", "Pick a law from the list below to put it to the vote. [MdrMerRule]"),
        ("MDR_MER_RULE_CON", "Regla: §Yconsenso§!, un solo «no» la frena.", "Rule: §Yconsensus§!, a single no stops it."), ("MDR_MER_RULE_MAJ", "Regla: §Ymayoría§! de dos tercios.", "Rule: two-thirds §Ymajority§!."),
        ("MDR_MER_YES_T", "§GA favor§! ([?global.mdr_mer_yes^num|0])", "§GIn favour§! ([?global.mdr_mer_yes^num|0])"), ("MDR_MER_NO_T", "§REn contra§! ([?global.mdr_mer_no^num|0])", "§RAgainst§! ([?global.mdr_mer_no^num|0])"),
        ("MDR_MER_MYVOTE", "Nuestro voto: [MdrMerMyVote]", "Our vote: [MdrMerMyVote]"), ("MDR_MER_MY_YES", "§Ga favor§!", "§Gin favour§!"), ("MDR_MER_MY_NO", "§Ren contra§!", "§Ragainst§!"), ("MDR_MER_MY_ABS", "§gabstención§!", "§gabstention§!"),
        ("MDR_MER_B_YES", "A favor", "In favour"), ("MDR_MER_B_NO", "En contra", "Against"), ("MDR_MER_B_ABS", "Abstenerse", "Abstain"),
        ("MDR_MER_FLIP_TT", "Clic: convencer a §Y[THIS.GetName]§! de pasarse a nuestro lado. Cuesta 47 de poder político y 0,3 mil millones en favores. Solo funciona con quien nos tiene opinión de 0 o más; uno por votación.\\n\\n[!mdr_mer_flip_click_enabled]",
         "Click: persuade §Y[THIS.GetName]§! to join our side. Costs 47 political power and 0.3 billion in favours. Only works with those whose opinion of us is 0 or higher; one per vote.\\n\\n[!mdr_mer_flip_click_enabled]"),
        ("mdr_mer_flip_side_tt", "Votó distinto que nosotros y es un gobierno de la IA.", "It voted against us and is run by the AI."), ("mdr_mer_flip_once_tt", "Todavía no convencimos a nadie en esta votación.", "We have not persuaded anyone in this vote yet."),
        ("MDR_MER_SUSPENDED_T", "Suspendidos (clic: proponer su regreso)", "Suspended (click: propose their return)"),
        ("MDR_MER_BACK_TT", "Proponer que §Y[THIS.GetName]§! vuelva a la mesa.", "Propose bringing §Y[THIS.GetName]§! back to the table."),
        ("MDR_MER_HAITI", "Enviar la Cruz del Sur a Haití", "Send the Southern Cross to Haiti"), ("MDR_MER_HAITI_TT", "Encabezamos la misión con 2.300 soldados y 0,2 mil millones. Damos estabilidad a Haití y ganamos influencia, experiencia y poder político mientras dure. Las misiones largas traen sorpresas.\\n\\n[!mdr_mer_haiti_click_enabled]", "We lead the mission with 2,300 soldiers and 0.2 billion. We bring stability to Haiti and gain influence, experience and political power while it lasts. Long missions bring surprises.\\n\\n[!mdr_mer_haiti_click_enabled]"),
        ("MDR_MER_HAITI2", "Traer la misión a casa", "Bring the mission home"), ("MDR_MER_HAITI2_TT", "Termina la misión en Haití y vuelven 2.100 soldados.", "Ends the mission in Haiti; 2,100 soldiers return."),
        ("MDR_MER_BANK_T", "Banco del Sur", "Bank of the South"), ("MDR_MER_BANK_CAP", "Capital disponible: §Y[?global.mdr_mer_bank|2]§! mil millones", "Available capital: §Y[?global.mdr_mer_bank|2]§! billion"),
        ("MDR_MER_BANK_DEBT", "Nuestra deuda con el banco: §R[?mdr_mer_debt|2]§! mil millones", "Our debt with the bank: §R[?mdr_mer_debt|2]§! billion"), ("MDR_MER_BANK_GIVEN", "Lo que aportamos: §G[?mdr_mer_given|2]§! mil millones", "What we have put in: §G[?mdr_mer_given|2]§! billion"),
        ("MDR_MER_BANK_MONEY", "Moneda para el comercio regional: [MdrMerMoney]", "Currency for regional trade: [MdrMerMoney]"), ("MDR_MER_MONEY_OWN", "§gla propia y el dólar§!", "§gour own and the dollar§!"), ("MDR_MER_MONEY_SUCRE", "§YSUCRE§!", "§YSUCRE§!"), ("MDR_MER_MONEY_SUR", "§Gmoneda común§!", "§Gcommon currency§!"),
        ("MDR_MER_BANK_OFF", "La sede de Caracas es un terreno con un cartel. Hace falta aprobar §YBanco del Sur§! en la pestaña Consejo.", "The Caracas head office is an empty lot with a sign. §YBank of the South§! has to be passed in the Council tab."),
        ("MDR_MER_BG", "Aportar 0,7", "Contribute 0.7"), ("MDR_MER_BG_TT", "Ponemos 0,7 mil millones en el banco. +2 de integracionismo y +5 de poder político; una vez cada 90 días.", "We put 0.7 billion into the bank. +2 integrationism and +5 political power; once every 90 days."),
        ("MDR_MER_BL", "Pedir crédito", "Take a loan"), ("MDR_MER_BL_TT", "Recibimos 1,3 mil millones (2,6 si presidimos el banco) y devolvemos 17% más en cuotas mensuales. No se puede con deuda mayor a 2,7 ni si alguna vez no pagamos.", "We receive 1.3 billion (2.6 if we preside over the bank) and pay back 17% more in monthly instalments. Not available with a debt above 2.7 or if we ever defaulted."),
        ("MDR_MER_BR", "Cancelar deuda", "Pay off debt"), ("MDR_MER_BR_TT", "Pagamos todo lo que debemos y bajamos 1 incumplimiento.", "We pay everything we owe and lose 1 breach."),
        ("MDR_MER_BD", "No pagar más", "Stop paying"), ("MDR_MER_BD_TT", "§RBorramos la deuda.§! 3 incumplimientos, vecinos ofendidos y nunca más un crédito.", "§RWe wipe the debt.§! 3 breaches, offended neighbours and never another loan."),
        ("MDR_MER_BS", "Usar el SUCRE", "Use the SUCRE"), ("MDR_MER_BS_TT", "Adoptamos la unidad de cuenta regional: tasa de interés más baja y mejor comercio con los vecinos, menos influencia propia. Exige la ley SUCRE.", "We adopt the regional unit of account: a lower interest rate and better trade with neighbours, less influence of our own. Requires the SUCRE law."),
        ("MDR_MER_BS2", "Dejar el SUCRE", "Drop the SUCRE"),
        ("MDR_MER_BC", "Adoptar el Sur", "Adopt the Sur"), ("MDR_MER_BC_TT", "Entramos a la moneda común: tasa mucho más baja y más productividad, menos poder político propio. Si un socio quiebra, el contagio llega. Exige la ley Moneda común.", "We join the common currency: a much lower rate and more productivity, less political power of our own. If a partner goes broke, the contagion arrives. Requires the Common Currency law."),
        ("MDR_MER_BC2", "Volver a la propia", "Return to our own"), ("MDR_MER_BC2_TT", "Salimos de la moneda común: −4,1% de estabilidad y un año de contagio financiero.", "We leave the common currency: −4.1% stability and a year of financial contagion."),
        ("MDR_MER_BANK_FOCEM", "FOCEM: Brasil y Argentina ponen; Paraguay, Uruguay y los demás reciben cada mes.", "FOCEM: Brazil and Argentina pay in; Paraguay, Uruguay and the others receive every month."),
        ("MDR_MER_LIST_EN", "EN", "EN"), ("MDR_MER_LIST_EN_TT", "Lista de leyes en inglés", "Law list in English"),
        ("MDR_MER_PROP_T", "Proponer (75 de poder político; 25 si presidimos)", "Table a law (75 political power; 25 if we preside)"),
        ("MDR_MER_ROW_TT", "[MdrMerRowTT]", "[MdrMerRowTT]"), ("MDR_MER_ROW_DTT", "[!mdr_mer_prop_btn_click_enabled]", "[!mdr_mer_prop_btn_click_enabled]"),
        ("mdr_mer_partner", "Socios del bloque", "Partners in the bloc"), ("mdr_mer_grateful", "Un buen gesto en el MERCOSUR", "A good gesture in MERCOSUR"), ("mdr_mer_insulted", "Agravio en el MERCOSUR", "Slighted in MERCOSUR"), ("mdr_mer_vetoed", "Voto en contra en el MERCOSUR", "Vote against us in MERCOSUR"),
        ("mdr_mer_office_free_tt", "El cargo está vacante.", "The office is vacant."), ("mdr_mer_office_law_tt", "La ley que lo crea está vigente.", "The law that creates it is in force."), ("mdr_mer_office_one_tt", "No tenemos otro cargo electivo del bloque.", "We hold no other elected office of the bloc."), ("mdr_mer_office_cd_tt", "No perdimos ni dejamos un cargo en los últimos 180 días.", "We have not lost or left an office in the last 180 days."),
    ]:
        L(k, es, en)


# ================================================================ scripted gui
def tb(var):
    return f"mdr_mer_touch = yes set_variable = {{ mdr_mer_tab = {var} }} mdr_mer_odds_calc = yes mdr_mer_seats_calc = yes mdr_mer_touch = yes"


def scripted_gui():
    tabs = " ".join(f"mdr_mer_tab_{n}_click = {{ {tb(n)} }}" for n in range(1, 6))
    sub = lambda n, extra="": f"""context_type = player_context parent_scripted_gui = mdr_mer_gui dirty = global.mdr_mer_dirty
        visible = {{ is_ai = no has_country_flag = mdr_mer_open check_variable = {{ mdr_mer_tab = {n} }} {extra} }} ai_enabled = {{ always = no }}"""
    off_props = " ".join(f'mdr_mer_off_{o}_flag = {{ image = "[?global.mdr_mer_off_{o}.GetFlag]" }}' for o in OFFICES)
    off_vis = " ".join(f"mdr_mer_off_{o}_flag_visible = {{ check_variable = {{ global.mdr_mer_off_{o} > 0 }} }}" for o in OFFICES)
    off_en = " ".join(f"""mdr_mer_off_{o}_back_click_enabled = {{ mdr_mer_member = yes
        custom_trigger_tooltip = {{ tooltip = mdr_mer_office_law_tt {inlaw(OFFICES[o][5])} }}
        custom_trigger_tooltip = {{ tooltip = mdr_mer_office_free_tt NOT = {{ check_variable = {{ global.mdr_mer_off_{o} > 0 }} }} }}
        custom_trigger_tooltip = {{ tooltip = mdr_mer_office_one_tt NOT = {{ mdr_mer_has_office = yes }} }}
        custom_trigger_tooltip = {{ tooltip = mdr_mer_office_cd_tt NOT = {{ has_country_flag = mdr_mer_run_cd }} }}
        has_political_power > 42.9 }}""" for o in OFFICES if o > 1)
    off_click = " ".join(f"""mdr_mer_off_{o}_back_click = {{ mdr_mer_run = yes if = {{ limit = {{ has_country_flag = mdr_mer_won }} mdr_mer_take_{o} = yes }} mdr_mer_touch = yes }}""" for o in OFFICES if o > 1)
    dec_en = " ".join(f"mdr_mer_dec_{n}_click_enabled = {{ mdr_mer_member = yes {inlaw(3)} NOT = {{ has_country_flag = mdr_mer_decl_{n} }} has_political_power > 34.9 }}" for n in DECLARATIONS)
    dec_click = " ".join(f"mdr_mer_dec_{n}_click = {{ add_political_power = -35 mdr_mer_declare_{n} = yes }}" for n in DECLARATIONS)
    g = f"""
    scripted_gui = {{
    # The button sits exactly where the European Union one is, only for Latin American countries (that one is hidden for them).
    mdr_mer_open_gui = {{
        context_type = player_context window_name = mdr_mer_open_window
        visible = {{ is_ai = no mdr_mer_latam = yes }}
        ai_enabled = {{ always = no }}
        triggers = {{ mdr_mer_open_button_click_enabled = {{ is_ai = no }} }}
        effects = {{ mdr_mer_open_button_click = {{
            if = {{ limit = {{ has_country_flag = mdr_mer_open }} clr_country_flag = mdr_mer_open }}
            else = {{ set_country_flag = mdr_mer_open mdr_mer_init_country = yes if = {{ limit = {{ NOT = {{ check_variable = {{ mdr_mer_tab > 0 }} }} }} set_variable = {{ mdr_mer_tab = 1 }} }} mdr_mer_shares = yes mdr_mer_odds_calc = yes }}
            clr_country_flag = mdr_mer_leave_ask
            mdr_mer_touch = yes }} }}
        properties = {{ mdr_mer_open_button = {{ x = global.var_missiles_button_x }} }}
    }}
    mdr_mer_gui = {{
        context_type = player_context window_name = mdr_mer_window dirty = global.mdr_mer_dirty
        visible = {{ is_ai = no has_country_flag = mdr_mer_open }}
        ai_enabled = {{ always = no }}
        triggers = {{ mdr_mer_leave_visible = {{ mdr_mer_member = yes NOT = {{ has_country_flag = mdr_mer_leave_ask }} }}
            mdr_mer_leave2_visible = {{ mdr_mer_member = yes has_country_flag = mdr_mer_leave_ask }}
            mdr_mer_leave_click_enabled = {{ has_political_power > 99.9 has_war = no }} }}
        effects = {{
            {tabs}
            mdr_mer_close_click = {{ clr_country_flag = mdr_mer_open clr_country_flag = mdr_mer_leave_ask }}
            mdr_mer_leave_click = {{ set_country_flag = mdr_mer_leave_ask mdr_mer_touch = yes }}
            mdr_mer_leave2_click = {{ clr_country_flag = mdr_mer_leave_ask mdr_mer_leave = yes }}
        }}
    }}
    mdr_mer_offices_gui = {{ window_name = mdr_mer_tab1 {sub(1)}
        properties = {{ {off_props} }}
        triggers = {{ {off_vis} {off_en} mdr_mer_retire_visible = {{ mdr_mer_has_office = yes }} mdr_mer_retire_click_enabled = {{ mdr_mer_has_office = yes }} }}
        effects = {{ {off_click} mdr_mer_retire_click = {{ mdr_mer_retire = yes }} }}
    }}
    mdr_mer_info_gui = {{ window_name = mdr_mer_tab2 {sub(2)}
        dynamic_lists = {{ mdr_mer_info_list = {{ array = {MEMBERS} entry_container = mdr_mer_info_row change_scope = yes }} }}
        triggers = {{
            mdr_mer_susp_btn_click_enabled = {{ mdr_mer_suspendable = yes NOT = {{ tag = ROOT }} ROOT = {{ mdr_mer_can_table = yes }} }}
            mdr_mer_susp_btn_visible = {{ NOT = {{ tag = ROOT }} mdr_mer_suspendable = yes }}
            mdr_mer_c_hp_click_enabled = {{ has_political_power > 30.9 NOT = {{ has_country_flag = mdr_mer_camp_cd }} }}
            mdr_mer_c_hm_click_enabled = {{ has_political_power > 30.9 NOT = {{ has_country_flag = mdr_mer_camp_cd }} }}
            mdr_mer_c_bp_click_enabled = {{ mdr_mer_member = yes NOT = {{ has_country_flag = mdr_mer_campb_cd }} OR = {{ has_political_power > 90.9 AND = {{ check_variable = {{ global.mdr_mer_off_7 = THIS.id }} has_political_power > 60.9 }} }} }}
            mdr_mer_c_bm_click_enabled = {{ mdr_mer_member = yes NOT = {{ has_country_flag = mdr_mer_campb_cd }} OR = {{ has_political_power > 90.9 AND = {{ check_variable = {{ global.mdr_mer_off_7 = THIS.id }} has_political_power > 60.9 }} }} }}
        }}
        effects = {{
            mdr_mer_susp_btn_click = {{ set_variable = {{ global.mdr_mer_target = THIS.id }} ROOT = {{ set_temp_variable = {{ mdr_mer_id = 90 }} mdr_mer_table = yes {tb(4)} }} }}
            mdr_mer_c_hp_click = {{ set_temp_variable = {{ mdr_mer_dir = 1 }} mdr_mer_campaign_home = yes }}
            mdr_mer_c_hm_click = {{ set_temp_variable = {{ mdr_mer_dir = -1 }} mdr_mer_campaign_home = yes }}
            mdr_mer_c_bp_click = {{ set_temp_variable = {{ mdr_mer_dir = 1 }} mdr_mer_campaign_bloc = yes }}
            mdr_mer_c_bm_click = {{ set_temp_variable = {{ mdr_mer_dir = -1 }} mdr_mer_campaign_bloc = yes }}
        }}
    }}
    mdr_mer_parl_gui = {{ window_name = mdr_mer_tab3 {sub(3)}
        dynamic_lists = {{ mdr_mer_seat_list = {{ array = {MEMBERS} entry_container = mdr_mer_seat_row change_scope = yes }} }}
        triggers = {{ {dec_en} mdr_mer_parl_off_visible = {{ NOT = {{ {inlaw(3)} }} }} }}
        effects = {{ {dec_click} }}
    }}
    mdr_mer_council_gui = {{ window_name = mdr_mer_tab4 {sub(4)}
        dynamic_lists = {{
            mdr_mer_yes_list = {{ array = global.mdr_mer_yes entry_container = mdr_mer_yes_row change_scope = yes }}
            mdr_mer_no_list = {{ array = global.mdr_mer_no entry_container = mdr_mer_no_row change_scope = yes }}
            mdr_mer_susp_list = {{ array = global.mdr_mer_suspended entry_container = mdr_mer_susp_row change_scope = yes }}
            mdr_mer_offer_list = {{ array = global.mdr_mer_offer entry_container = mdr_mer_offer_row }}
        }}
        triggers = {{
            mdr_mer_prop_btn_click_enabled = {{ mdr_mer_can_table = yes }}
            mdr_mer_vote_info_visible = {{ mdr_mer_vote_running = yes }}
            mdr_mer_vote_none_visible = {{ NOT = {{ mdr_mer_vote_running = yes }} }}
            mdr_mer_b_yes_click_enabled = {{ mdr_mer_member = yes mdr_mer_vote_running = yes NOT = {{ is_in_array = {{ array = global.mdr_mer_yes value = THIS }} }} NOT = {{ AND = {{ check_variable = {{ global.mdr_mer_vote = 90 }} check_variable = {{ global.mdr_mer_target = THIS.id }} }} }} }}
            mdr_mer_b_no_click_enabled = {{ mdr_mer_member = yes mdr_mer_vote_running = yes NOT = {{ is_in_array = {{ array = global.mdr_mer_no value = THIS }} }} NOT = {{ AND = {{ check_variable = {{ global.mdr_mer_vote = 90 }} check_variable = {{ global.mdr_mer_target = THIS.id }} }} }} }}
            mdr_mer_b_abs_click_enabled = {{ mdr_mer_vote_running = yes OR = {{ is_in_array = {{ array = global.mdr_mer_no value = THIS }} is_in_array = {{ array = global.mdr_mer_yes value = THIS }} }} }}
            mdr_mer_flip_click_enabled = {{
                custom_trigger_tooltip = {{ tooltip = mdr_mer_flip_side_tt is_ai = yes OR = {{
                    AND = {{ is_in_array = {{ array = global.mdr_mer_yes value = THIS }} is_in_array = {{ array = global.mdr_mer_no value = ROOT }} }}
                    AND = {{ is_in_array = {{ array = global.mdr_mer_no value = THIS }} is_in_array = {{ array = global.mdr_mer_yes value = ROOT }} }} }} }}
                has_opinion = {{ target = ROOT value > -1 }}
                ROOT = {{ custom_trigger_tooltip = {{ tooltip = mdr_mer_flip_once_tt NOT = {{ has_country_flag = mdr_mer_flip_cd }} }} has_political_power > 46.9 check_variable = {{ treasury > 0.3 }} }}
            }}
            mdr_mer_flip2_click_enabled = {{
                custom_trigger_tooltip = {{ tooltip = mdr_mer_flip_side_tt is_ai = yes is_in_array = {{ array = global.mdr_mer_yes value = THIS }} is_in_array = {{ array = global.mdr_mer_no value = ROOT }} }}
                has_opinion = {{ target = ROOT value > -1 }}
                ROOT = {{ custom_trigger_tooltip = {{ tooltip = mdr_mer_flip_once_tt NOT = {{ has_country_flag = mdr_mer_flip_cd }} }} has_political_power > 46.9 check_variable = {{ treasury > 0.3 }} }}
            }}
            mdr_mer_back_click_enabled = {{ ROOT = {{ mdr_mer_can_table = yes }} }}
            mdr_mer_haiti_visible = {{ {inlaw(28)} NOT = {{ has_country_flag = mdr_mer_haiti_lead }} }}
            mdr_mer_haiti_click_enabled = {{ mdr_mer_member = yes {inlaw(28)} country_exists = HAI NOT = {{ has_global_flag = mdr_mer_haiti_on }} has_war = no has_manpower > 2299 check_variable = {{ treasury > 0.2 }} NOT = {{ tag = HAI }} }}
            mdr_mer_haiti2_visible = {{ has_country_flag = mdr_mer_haiti_lead }}
        }}
        effects = {{
            mdr_mer_prop_btn_click = {{ set_temp_variable = {{ mdr_mer_id = v }} mdr_mer_table = yes }}
            mdr_mer_b_yes_click = {{ mdr_mer_vote_yes = yes }}
            mdr_mer_b_no_click = {{ mdr_mer_vote_no = yes }}
            mdr_mer_b_abs_click = {{ mdr_mer_unvote = yes mdr_mer_touch = yes }}
            mdr_mer_flip_click = {{ mdr_mer_flip_do = yes }}
            mdr_mer_flip2_click = {{ mdr_mer_flip_do = yes }}
            mdr_mer_back_click = {{ set_variable = {{ global.mdr_mer_target = THIS.id }} ROOT = {{ set_temp_variable = {{ mdr_mer_id = 91 }} mdr_mer_table = yes }} }}
            mdr_mer_haiti_click = {{ mdr_mer_haiti_go = yes }}
            mdr_mer_haiti2_click = {{ mdr_mer_haiti_back = yes }}
        }}
    }}
    mdr_mer_bank_gui = {{ window_name = mdr_mer_tab5 {sub(5)}
        triggers = {{
            mdr_mer_bank_off_visible = {{ NOT = {{ {inlaw(17)} }} }}
            mdr_mer_bank_focem_visible = {{ {inlaw(16)} }}
            mdr_mer_bg_click_enabled = {{ mdr_mer_member = yes {inlaw(17)} check_variable = {{ treasury > 0.7 }} NOT = {{ has_country_flag = mdr_mer_give_cd }} }}
            mdr_mer_bl_click_enabled = {{ mdr_mer_member = yes {inlaw(17)} check_variable = {{ global.mdr_mer_bank > 1.29 }} check_variable = {{ mdr_mer_debt < 2.7 }} NOT = {{ has_country_flag = mdr_mer_defaulted }} }}
            mdr_mer_br_click_enabled = {{ check_variable = {{ mdr_mer_debt > 0.01 }} check_variable = {{ treasury > mdr_mer_debt }} }}
            mdr_mer_bd_click_enabled = {{ check_variable = {{ mdr_mer_debt > 0.01 }} }}
            mdr_mer_bs_visible = {{ NOT = {{ has_idea = mdr_mer_sucre }} }}
            mdr_mer_bs_click_enabled = {{ mdr_mer_member = yes {inlaw(18)} NOT = {{ has_idea = mdr_mer_currency }} }}
            mdr_mer_bs2_visible = {{ has_idea = mdr_mer_sucre }}
            mdr_mer_bc_visible = {{ NOT = {{ has_idea = mdr_mer_currency }} }}
            mdr_mer_bc_click_enabled = {{ mdr_mer_member = yes NOT = {{ has_country_flag = mdr_arg_dolarizada }} {inlaw(19)} NOT = {{ has_active_mission = bankruptcy_incoming_collapse }} }}
            mdr_mer_bc2_visible = {{ has_idea = mdr_mer_currency }}
        }}
        effects = {{
            mdr_mer_bg_click = {{ mdr_mer_bank_give = yes }}
            mdr_mer_bl_click = {{ mdr_mer_bank_loan = yes }}
            mdr_mer_br_click = {{ mdr_mer_bank_repay = yes }}
            mdr_mer_bd_click = {{ mdr_mer_default = yes }}
            mdr_mer_bs_click = {{ add_ideas = mdr_mer_sucre mdr_mer_touch = yes }}
            mdr_mer_bs2_click = {{ remove_ideas = mdr_mer_sucre mdr_mer_touch = yes }}
            mdr_mer_bc_click = {{ mdr_mer_adopt_currency = yes }}
            mdr_mer_bc2_click = {{ remove_ideas = mdr_mer_currency add_stability = -0.041 add_timed_idea = {{ idea = mdr_mer_contagion days = 365 }} mdr_mer_touch = yes }}
        }}
    }}
    }}
    """
    m.write("common/scripted_guis/mdr_mercosur_gui.txt", g)
    m.write("common/opinion_modifiers/mdr_mercosur_opinion.txt", '''opinion_modifiers = {
        mdr_mer_partner = { value = 17 decay = 0.13 }
        mdr_mer_grateful = { value = 23 decay = 0.17 }
        mdr_mer_insulted = { value = -27 decay = 0.19 }
        mdr_mer_vetoed = { value = -9 decay = 0.27 }
        }''')
    p = ROOT / "common/scripted_effects/mdr_mercosur.txt"
    from mdr_gen import fmt
    p.write_text(p.read_text(encoding="utf-8") + "\n" + fmt(f"""
    # Entry scope of a voter in the Council tab, ROOT the player: it changes sides (a favour paid in cash and political power).
    mdr_mer_flip_do = {{
        if = {{ limit = {{ is_in_array = {{ array = global.mdr_mer_yes value = THIS }} }} mdr_mer_unvote = yes add_to_array = {{ global.mdr_mer_no = THIS }} }}
        else = {{ mdr_mer_unvote = yes add_to_array = {{ global.mdr_mer_yes = THIS }} }}
        {money(0.3)}
        ROOT = {{ add_political_power = -47 {money(-0.3)} set_country_flag = {{ flag = mdr_mer_flip_cd days = 30 value = 1 }} mdr_mer_touch = yes }}
    }}""") + "\n", encoding="utf-8", newline="\n")


# ================================================================ interface
def interface():
    o = []

    def txt(name, x, y, w, key, font="hoi_16mbs", align="left", h=20, tt=None):
        t = f'pdx_tooltip = "{tt}"' if tt else ""
        return f'instantTextBoxType = {{ name = "{name}" position = {{ x = {x} y = {y} }} font = "{font}" text = "{key}" maxWidth = {w} maxHeight = {h} fixedsize = yes format = {align} {t} }}'

    def btn(name, x, y, key, tt=None, sprite="GFX_euro_general_button_small", font="hoi_16mbs", dtt=None, extra=""):
        t = f'pdx_tooltip = "{tt}"' if tt else ""
        d = f'pdx_tooltip_delayed = "{dtt}"' if dtt else ""
        return f'buttonType = {{ name = "{name}" position = {{ x = {x} y = {y} }} quadTextureSprite = "{sprite}" buttonFont = "{font}" buttonText = "{key}" clicksound = click_default {t} {d} {extra} }}'

    def lst(name, grid, x, y, w, h, sw, sh, cols=1):
        return (f'containerWindowType = {{ name = "{name}" position = {{ x = {x} y = {y} }} size = {{ width = {w} height = {h} }} margin = {{ top = 4 bottom = 4 }} verticalScrollbar = "right_vertical_slider" '
                f'background = {{ name = "Background" quadTextureSprite = "GFX_tiled_window_transparent" }} '
                f'gridboxType = {{ name = "{grid}" position = {{ x = 0 y = 0 }} size = {{ width = 100%% height = 100%% }} slotsize = {{ width = {sw} height = {sh} }} format = "UPPER_LEFT" max_slots_horizontal = {cols} }} }}')

    def win(name, body, x=0, y=0, w=659, h=665):
        return f'containerWindowType = {{ name = "{name}" position = {{ x = {x} y = {y} }} size = {{ width = {w} height = {h} }} {body} }}'

    # button, same place and scale as Millennium Dawn's European Union button
    o.append('''containerWindowType = { name = "mdr_mer_open_window" position = { x = 742 y = 38 }
        buttonType = { name = "mdr_mer_open_button" spriteType = "GFX_mdr_mer_button" position = { x = 0 y = 0 } shortcut = "shift+i" pdx_tooltip = "MDR_MER_OPEN_TT" pdx_tooltip_delayed = "MDR_MER_OPEN_DTT" scale = 0.9 } }''')
    main = txt("mdr_mer_title", 180, 35, 295, "MDR_MER_TITLE", "hoi_36header", "center", 40)
    main += btn("mdr_mer_map_btn", 575, 15, "", "MDR_MER_MAP_BTN_TT", "GFX_help_button_custom", dtt="MDR_MER_MAP_BTN_DTT", extra=f'web_link = "{LINK.format("es")}"')
    main += btn("mdr_mer_map_btn_en", 545, 21, "MDR_MER_LIST_EN", "MDR_MER_LIST_EN_TT", "GFX_tiled_window_transparent", extra=f'size = {{ x = 28 y = 22 }} web_link = "{LINK.format("en")}"')
    main += btn("mdr_mer_close", 610, 15, "", "DIPLOMACY_CLOSE", "GFX_closebutton", extra='shortcut = "ESCAPE"')
    for n in range(1, 6):
        main += btn(f"mdr_mer_tab_{n}", 15 + (n - 1) * 125, 105, f"MDR_MER_TAB_{n}", f"MDR_MER_TAB_{n}_TT", font="hoi_18mbs")
    main += btn("mdr_mer_leave", 18, 600, "MDR_MER_LEAVE", "MDR_MER_LEAVE_TT") + btn("mdr_mer_leave2", 18, 600, "MDR_MER_LEAVE2", "MDR_MER_LEAVE_TT")
    main += txt("mdr_mer_foot", 160, 612, 480, "MDR_MER_LAWS_N", align="right")
    o.append(f'''containerWindowType = {{ name = "mdr_mer_window" size = {{ width = 659 height = 665 }} position = {{ x = 215 y = 0 }} clipping = no orientation = center origo = center moveable = yes
        background = {{ name = "Background" quadTextureSprite = "GFX_mdr_mer_background" }} {main} }}''')
    # tab 1: offices, 3 x 3 on the grid of the European Union window
    b = ""
    for o_id in OFFICES:
        c, r = (o_id - 1) % 3, (o_id - 1) // 3
        x, y = 30 + 210 * c, 165 + 118 * r
        d = f"MDR_MER_OFF{o_id}_DTT" if o_id > 1 else None
        b += btn(f"mdr_mer_off_{o_id}_flag", x + 40, y + 13, "", f"MDR_MER_OFF{o_id}_TT", "GFX_shield_medium")
        b += btn(f"mdr_mer_off_{o_id}_back", x, y, "", f"MDR_MER_OFF{o_id}_TT", "GFX_european_union_office_header", dtt=d)
        b += txt(f"mdr_mer_off_{o_id}_name", x - 22, y + 70, 210, f"MDR_MER_OFF{o_id}", align="center")
        b += txt(f"mdr_mer_off_{o_id}_who", x - 22, y + 92, 210, f"[MdrMerOff{o_id}]", align="center")
    b += btn("mdr_mer_retire", 266, 530, "MDR_MER_RETIRE", "MDR_MER_RETIRE_TT")
    o.append(win("mdr_mer_tab1", b))
    # tab 2: information
    b = txt("mdr_mer_h1", 30, 165, 120, "MDR_MER_H_COUNTRY") + txt("mdr_mer_h2", 165, 165, 80, "MDR_MER_H_POP", align="center") + txt("mdr_mer_h3", 240, 165, 70, "MDR_MER_H_SHARE", align="center")
    b += txt("mdr_mer_h4", 305, 165, 60, "MDR_MER_H_INTEG", align="center", tt="MDR_MER_H_INTEG_TT") + txt("mdr_mer_h5", 360, 165, 70, "MDR_MER_H_BREACH", align="center", tt="MDR_MER_H_BREACH_TT")
    b += lst("mdr_mer_info_box", "mdr_mer_info_list", 20, 188, 432, 385, 410, 38)
    x = 466
    for k, (nm, key, tt) in enumerate((("status", "MDR_MER_STATUS", None), ("own", "MDR_MER_OWN", "MDR_MER_H_INTEG_TT"), ("values", "MDR_MER_VALUES", "MDR_MER_VALUES_TT"), ("pop", "MDR_MER_POP", None))):
        b += txt(f"mdr_mer_i_{nm}", x, 168 + 26 * k, 180, key, tt=tt, h=22)
    for k, c in enumerate(("hp", "hm", "bp", "bm")):
        b += btn(f"mdr_mer_c_{c}", x + 25, 290 + 56 * k + (18 if k > 1 else 0), f"MDR_MER_C_{c.upper()}", f"MDR_MER_C_{c.upper()}_TT")
    o.append(win("mdr_mer_tab2", b))
    b = txt("mdr_mer_r_name", 8, 8, 160, "[THIS.GetNameWithFlag]") + txt("mdr_mer_r_pop", 143, 8, 80, "MDR_MER_ROW_POP", align="center") + txt("mdr_mer_r_share", 218, 8, 70, "MDR_MER_ROW_SHARE", align="center")
    b += txt("mdr_mer_r_integ", 283, 8, 60, "MDR_MER_ROW_INTEG", align="center") + txt("mdr_mer_r_breach", 330, 8, 50, "MDR_MER_ROW_BREACH", align="center")
    b += btn("mdr_mer_susp_btn", 382, 5, "", "MDR_MER_SUSP_BTN_TT", "GFX_closebutton_small")
    o.append(win("mdr_mer_info_row", b, w=410, h=38))
    # tab 3: Parlasur
    b = txt("mdr_mer_p_t", 30, 165, 420, "MDR_MER_PARL_T", "hoi_20b", h=24)
    for k in (1, 2, 3):
        b += txt(f"mdr_mer_bl{k}", 30 + 200 * (k - 1), 196, 195, f"MDR_MER_BL{k}")
    b += txt("mdr_mer_p_h1", 30, 228, 140, "MDR_MER_H_COUNTRY") + txt("mdr_mer_p_h2", 175, 228, 70, "MDR_MER_H_SEATS", align="center")
    b += lst("mdr_mer_seat_box", "mdr_mer_seat_list", 20, 250, 250, 320, 230, 28)
    b += txt("mdr_mer_d_t", 300, 228, 330, "MDR_MER_DEC_T", "hoi_20b", h=24) + txt("mdr_mer_d_note", 300, 258, 335, "MDR_MER_DEC_NOTE", h=60)
    for n in DECLARATIONS:
        b += btn(f"mdr_mer_dec_{n}", 345, 318 + 48 * (n - 1), f"MDR_MER_DEC{n}", f"MDR_MER_DEC{n}_TT", "GFX_button_221x34", dtt=f"MDR_MER_DEC{n}_DTT")
    b += txt("mdr_mer_parl_off", 60, 530, 540, "MDR_MER_PARL_OFF", "hoi_18mbs", "center", 44)
    o.append(win("mdr_mer_tab3", b))
    o.append(win("mdr_mer_seat_row", txt("mdr_mer_s_name", 8, 4, 150, "[THIS.GetNameWithFlag]") + txt("mdr_mer_s_seats", 153, 4, 70, "MDR_MER_ROW_SEATS", align="center"), w=230, h=28))
    # tab 4: council
    b = txt("mdr_mer_v_t", 30, 165, 200, "MDR_MER_VOTE_T", "hoi_20b", h=24) + txt("mdr_mer_v_name", 30, 192, 600, "MDR_MER_VOTE_NAME", "hoi_24header", h=28)
    b += txt("mdr_mer_vote_info", 30, 226, 600, "MDR_MER_VOTE_INFO", h=40) + txt("mdr_mer_vote_none", 30, 226, 600, "MDR_MER_VOTE_NONE", h=40)
    b += txt("mdr_mer_y_t", 30, 270, 190, "MDR_MER_YES_T") + txt("mdr_mer_n_t", 240, 270, 190, "MDR_MER_NO_T")
    b += lst("mdr_mer_yes_box", "mdr_mer_yes_list", 20, 292, 200, 112, 180, 38) + lst("mdr_mer_no_box", "mdr_mer_no_list", 230, 292, 200, 112, 180, 38)
    b += txt("mdr_mer_my", 450, 270, 190, "MDR_MER_MYVOTE")
    for k, c in enumerate(("yes", "no", "abs")):
        b += btn(f"mdr_mer_b_{c}", 480, 288 + 42 * k, f"MDR_MER_B_{c.upper()}")
    b += txt("mdr_mer_sus_t", 385, 426, 260, "MDR_MER_SUSPENDED_T") + lst("mdr_mer_susp_box", "mdr_mer_susp_list", 380, 448, 260, 82, 190, 36)
    b += txt("mdr_mer_prop_t", 30, 412, 345, "MDR_MER_PROP_T") + lst("mdr_mer_offer_box", "mdr_mer_offer_list", 20, 434, 345, 142, 320, 36)
    b += btn("mdr_mer_haiti", 400, 540, "MDR_MER_HAITI", "MDR_MER_HAITI_TT", "GFX_button_221x34") + btn("mdr_mer_haiti2", 400, 540, "MDR_MER_HAITI2", "MDR_MER_HAITI2_TT", "GFX_button_221x34")
    o.append(win("mdr_mer_tab4", b))
    for nm, bn, tt in (("yes", "mdr_mer_flip2", "MDR_MER_FLIP_TT"), ("no", "mdr_mer_flip", "MDR_MER_FLIP_TT"), ("susp", "mdr_mer_back", "MDR_MER_BACK_TT")):
        o.append(win(f"mdr_mer_{nm}_row", btn(bn, 4, 2, "[THIS.GetNameWithFlag]", tt, "GFX_button_148x34"), w=180, h=36))
    # The law's name runs over a plain wide button, so long names fit.
    o.append(win("mdr_mer_offer_row", btn("mdr_mer_prop_btn", 4, 2, "", "MDR_MER_ROW_TT", "GFX_mdr_mer_row", dtt="MDR_MER_ROW_DTT") + txt("mdr_mer_prop_name", 14, 9, 290, "[MdrMerRowName]").replace("fixedsize = yes", "fixedsize = yes alwaystransparent = yes"), w=320, h=36))
    # tab 5: bank
    b = txt("mdr_mer_bk_t", 30, 168, 400, "MDR_MER_BANK_T", "hoi_24header", h=28)
    for k, key in enumerate(("CAP", "GIVEN", "DEBT", "MONEY")):
        b += txt(f"mdr_mer_bk_{key.lower()}", 30, 206 + 28 * k, 600, f"MDR_MER_BANK_{key}", "hoi_18mbs", h=22)
    b += txt("mdr_mer_bank_focem", 30, 324, 600, "MDR_MER_BANK_FOCEM", h=24)
    for k, c in enumerate(("bg", "bl", "br", "bd")):
        b += btn(f"mdr_mer_{c}", 40 + 150 * k, 370, f"MDR_MER_{c.upper()}", f"MDR_MER_{c.upper()}_TT")
    b += btn("mdr_mer_bs", 190, 440, "MDR_MER_BS", "MDR_MER_BS_TT") + btn("mdr_mer_bs2", 190, 440, "MDR_MER_BS2", "MDR_MER_BS_TT")
    b += btn("mdr_mer_bc", 340, 440, "MDR_MER_BC", "MDR_MER_BC_TT") + btn("mdr_mer_bc2", 340, 440, "MDR_MER_BC2", "MDR_MER_BC2_TT")
    b += txt("mdr_mer_bank_off", 60, 520, 540, "MDR_MER_BANK_OFF", "hoi_18mbs", "center", 44)
    o.append(win("mdr_mer_tab5", b))
    m.write("interface/mdr_mercosur.gui", "guiTypes = { " + "\n".join(o) + " }")

    sp = [("GFX_mdr_mer_button", "button"), ("GFX_mdr_mer_background", "background"), ("GFX_mdr_mer_row", "row")]
    m.write("interface/mdr_mercosur.gfx", "spriteTypes = { " + " ".join(
        f'spriteType = {{ name = "{n}" texturefile = "gfx/interface/mdr/mercosur/{f}.dds"' + (' effectFile = "gfx/FX/buttonstate.lua"' if "row" in n else "") + (" legacy_lazy_load = no" if n.endswith("button") else "") + " }" for n, f in sp) + " }")


# ================================================================ art
def art():
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    OUT.mkdir(parents=True, exist_ok=True)

    def save(img, name):
        a = np.array(img.convert("RGBA"), dtype=np.uint8)
        h, w = a.shape[:2]
        head = struct.pack("<4s7I", b"DDS ", 124, 0x100F, h, w, w * 4, 0, 1) + b"\0" * 44
        head += struct.pack("<2I4s5I", 32, 0x41, b"\0\0\0\0", 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack("<5I", 0x1000, 0, 0, 0, 0)
        (OUT / f"{name}.dds").write_bytes(head + a[:, :, [2, 1, 0, 3]].tobytes())

    # The bloc's emblem as in Millennium Dawn's event picture: four stars of the Southern Cross over a green horizon.
    STARS = [(0.455, 0.175), (0.36, 0.285), (0.565, 0.245), (0.49, 0.48)]

    def emblem(size, bg, star, arc):
        s = size * 8
        im = Image.new("RGBA", (s, s), bg)
        d = ImageDraw.Draw(im)
        for x, y in STARS:
            # spread the group: the picture is wider than the round button
            cx, cy, r = (0.5 + (x - 0.465) * 1.75) * s, (0.13 + y * 0.92) * s, 0.088 * s
            pts = []
            import math
            for k in range(8):
                a = math.pi / 4 * k - math.pi / 2
                q = r if k % 2 == 0 else r * 0.33
                pts.append((cx + q * math.cos(a), cy + q * math.sin(a)))
            d.polygon(pts, fill=star)
        R = 1.5 * s
        cy = 0.69 * s + R
        d.ellipse([s / 2 - R + 0.12 * s, cy - R, s / 2 + R + 0.12 * s, cy + R], outline=arc, width=int(0.055 * s))
        return im

    eu = Image.open(MD / "gfx/interface/help_gui/EU_help_button_custom.dds").convert("RGBA")
    w, h = eu.size
    A = np.array(eu).astype(float)
    # Inside of the ring: keep Millennium Dawn's frame, shadow and shine, replace only the blue field with its stars.
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = (w - 1) / 2, (h - 1) / 2
    rad = np.hypot(xx - cx, yy - cy)
    blue = (A[:, :, 2] > A[:, :, 0] + 25) & (A[:, :, 3] > 200)
    r_in = rad[blue].max()
    face = emblem(w, (244, 246, 250, 255), (23, 62, 140, 255), (35, 150, 62, 255)).resize((w, h), Image.LANCZOS)
    F_ = np.array(face).astype(float)
    # shading of the original field: brighter on top, darker at the bottom and near the rim
    shade = np.clip(1.06 - 0.20 * (yy / h) - 0.24 * np.clip((rad / r_in - 0.72) / 0.28, 0, 1) ** 2, 0, 1.05)
    F_[:, :, :3] = np.clip(F_[:, :, :3] * shade[:, :, None], 0, 255)
    k = np.clip(r_in + 0.5 - rad, 0, 1)[:, :, None]
    res = A.copy()
    res[:, :, :3] = A[:, :, :3] * (1 - k) + F_[:, :, :3] * k
    save(Image.fromarray(res.astype(np.uint8), "RGBA"), "button")

    # Window: Millennium Dawn's European frame; the header trades the circuit pattern for the southern sky.
    bg = Image.open(MD / "gfx/interface/euro/eu_ui_rework.dds").convert("RGBA")
    sky = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sky)
    rng = np.random.default_rng(7)

    def band(x0, y0, x1, y1, group):
        g = Image.new("RGBA", (x1 - x0, y1 - y0))
        gd = ImageDraw.Draw(g)
        H = y1 - y0
        for y in range(H):
            t = y / H
            gd.line([(0, y), (x1 - x0, y)], fill=(int(10 + 10 * t), int(26 + 26 * t), int(58 + 34 * t), 255))
        for _ in range((x1 - x0) * H // 420):
            px, py, v = rng.integers(0, x1 - x0), rng.integers(0, H), int(rng.integers(70, 190))
            gd.point((px, py), fill=(v, v, min(255, v + 25), 255))
        for gx in group:
            for sx, sy in STARS:
                X, Y, r = gx + (sx - 0.46) * 190, 6 + sy * H * 1.35, 4.2
                gd.polygon([(X, Y - r), (X + r * .28, Y - r * .28), (X + r, Y), (X + r * .28, Y + r * .28), (X, Y + r), (X - r * .28, Y + r * .28), (X - r, Y), (X - r * .28, Y - r * .28)], fill=(226, 236, 255, 255))
        gd.arc([-400, H - 9, x1 - x0 + 400, H + 60], 180, 360, fill=(44, 138, 70, 255), width=2)
        return g
    base = np.array(bg).astype(float)
    for (x0, y0, x1, y1, grp) in ((13, 13, 637, 92, [66, 570]), (13, 582, 637, 634, [])):
        g = np.array(band(x0, y0, x1, y1, grp)).astype(float)
        cut = base[y0:y1, x0:x1].copy()
        # only where the original shows the blue pattern (the title plate stays)
        mask = Image.fromarray(((cut[:, :, 2] >= cut[:, :, 0] - 4) * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5))
        if grp:
            pm = np.array(mask)
            pm[:, :] = 255
            pm[14:70, 126:502] = 0
            mask = Image.fromarray(pm)
        else:
            mask = Image.fromarray(np.full(cut.shape[:2], 255, np.uint8))
        k = (np.array(mask) / 255.0)[:, :, None]
        ed = np.minimum.reduce([np.arange(y1 - y0)[:, None].repeat(x1 - x0, 1), (y1 - y0 - 1 - np.arange(y1 - y0))[:, None].repeat(x1 - x0, 1), np.arange(x1 - x0)[None, :].repeat(y1 - y0, 0), (x1 - x0 - 1 - np.arange(x1 - x0))[None, :].repeat(y1 - y0, 0)])
        g[:, :, :3] *= np.clip(0.35 + ed / 9.0, 0.35, 1)[:, :, None]
        base[y0:y1, x0:x1, :3] = cut[:, :, :3] * (1 - k) + g[:, :, :3] * k
    save(Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGBA"), "background")

    # Row of the law list in the Council tab: Millennium Dawn's own button, widened.
    bt = Image.open(MD / "gfx/interface/euro/euro_general_button_small.dds").convert("RGBA")
    save(bt.resize((312, 32), Image.LANCZOS), "row")
    # The law list itself, for the browser.
    (ROOT / "docs").mkdir(exist_ok=True)
    for k, lg in enumerate(("es", "en")):
        MAP.draw(k, STARS).save(ROOT / f"docs/leyes_mercosur_{lg}.png", optimize=True)


if __name__ == "__main__":
    triggers()
    effects()
    ideas()
    mercosur_eventos.add(m)
    m.ev(73, hidden=True, imm="if = { limit = { has_country_flag = mdr_mer_solo_fta } country_event = { id = mdr_mer.72 } }", comment="Beijing answers only if Uruguay is still negotiating alone.")
    texts()
    scripted_gui()
    interface()
    m.write_events("mdr_mercosur_events")
    m.write_loc("mdr_mercosur")
    art()
    m.check_sprites(["GFX_help_button_custom", "GFX_euro_general_button_small", "GFX_european_union_office_header", "GFX_shield_medium", "GFX_closebutton", "GFX_closebutton_small", "GFX_button_221x34", "GFX_button_148x34", "GFX_tiled_window_transparent", "GFX_mdr_mer_background"])
    print(len(LAWS), "laws,", len(m.events), "events,", len(m.es), "texts; law list with", MAP.CROSSINGS, "crossings")
