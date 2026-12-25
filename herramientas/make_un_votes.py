"""Votaciones de la ONU por las crisis del mod, dentro de la fila de votos de Millennium Dawn.

    python herramientas/make_un_votes.py        (despues: anotar_eventos.py; si cambio MD, antes: actualizar_decisiones.py)

Escribe mdr_un*.txt (no editar a mano): efectos, condiciones, eventos, ideas, opiniones, on_actions, textos y el diagnostico.
Los votos reales estan en un_votos_datos.py. Los tipos nuevos son 41 a 47 en la Asamblea y 31 a 40 y 51 a 54 en el Consejo (MD usa hasta 22 y 8).
La fila, los cierres y las cancelaciones son los de MD: nuestra copia de 01_international_systems_effects.txt (actualizar_decisiones.py)
solo manda estos tipos a nuestra cadena, como MD hace con el ingreso de paises (tipo 5).

El "sujeto" de cada voto (lo que MD guarda en current_*_vote_nation) es la victima o quien presenta el pedido, no el acusado:
MD no deja votar en el Consejo al sujeto, y asi Rusia puede vetar por Ucrania, como paso de verdad.
"""
from mdr_gen import HIST, ROOT, Mod, O, fmt
from un_votos_datos import VOTES

m = Mod("mdr_un", "make_un_votes.py")
GA, SC = (41, 42, 43, 44, 45, 46, 47), (31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 51, 52, 53, 54)
FRIENDLY = (37, 51, 52, 53, 54)          # nobody is accused: accused and victim are the same country
UNANIMOUS = (35, 37, 38, 39, 40, 51, 52, 53, 54)     # 15 to 0 in reality: every seat votes yes, whoever holds it in this game
CH = {  # chamber: Millennium Dawn's names
    "ga": dict(types=GA, arr="general_assembly_vote", flag="current_ongoing_ga_vote", members="UN_general_assembly", mission="UN_GA_voting_mission",
               hold="has_ga_mission", auto="has_auto_ga_vote", proc="process_auto_ga_vote", cd="un_ga_vote_cooldown", fin="general_assembly_vote_finished"),
    "sc": dict(types=SC, arr="security_council_vote", flag="current_ongoing_sc_vote", members="security_council_members", mission="UN_SC_voting_mission",
               hold="has_sc_mission", auto="has_auto_sc_vote", proc="process_auto_sc_vote", cd="un_sc_vote_cooldown", fin="security_council_vote_finished")}
START20 = "mdr_start_2020 = yes"

# ================================================================ dated votes
# No vote months late: every trigger flag has an upper limit too.
# type: accused, victim (None: PAL if it exists, else Hamas), subject, first check, still makes sense when its turn comes
CASES = {
    41: dict(a="KOS", v="SER", s="SER", when=f"NOT = {{ {START20} }} has_global_flag = mdr_kos_icj has_global_flag = {{ flag = mdr_kos_declared days > 232 }} NOT = {{ has_global_flag = {{ flag = mdr_kos_declared days > 400 }} }}",
             ok="country_exists = SER country_exists = KOS KOS = { is_subject = no }"),
    42: dict(a="ISR", v="PAL", s="PAL", when=f"NOT = {{ {START20} }} date > 2012.11.27 date < 2014.1.1",
             ok="country_exists = ISR country_exists = PAL PAL = { NOT = { has_dynamic_modifier = { modifier = united_nations_member } } has_capitulated = no }"),
    43: dict(a="SOV", v="UKR", s="UKR", when=f"NOT = {{ {START20} }} date < 2022.2.1 has_global_flag = {{ flag = mdr_un_crimea days > 6 }} NOT = {{ has_global_flag = {{ flag = mdr_un_crimea days > 200 }} }}",
             ok="country_exists = SOV country_exists = UKR UKR = { is_subject = no NOT = { owns_state = 669 } }"),
    44: dict(a="SOV", v="UKR", s="UKR", when="has_global_flag = { flag = mdr_aft_ok_ukr2 days > 4 } NOT = { has_global_flag = { flag = mdr_aft_ok_ukr2 days > 60 } }",
             ok="country_exists = SOV country_exists = UKR SOV = { has_war_with = UKR }"),
    45: dict(a="SOV", v="UKR", s="UKR", when="has_global_flag = { flag = mdr_aft_ok_ukr3 days > 10 } NOT = { has_global_flag = { flag = mdr_aft_ok_ukr3 days > 75 } }",
             ok="country_exists = SOV country_exists = UKR UKR = { is_subject = no }"),
    46: dict(a="ISR", v=None, s="ISR", when="has_global_flag = { flag = mdr_aft_ok_gaz2 days > 18 } NOT = { has_global_flag = { flag = mdr_aft_ok_gaz2 days > 90 } }",
             ok="country_exists = ISR country_exists = HAM ISR = { has_war_with = HAM }"),
    31: dict(a="SYR", v="FSA", s="SYR", when=f"NOT = {{ {START20} }} date > 2012.2.2 date < 2014.6.1 has_global_flag = {{ flag = GLOBAL_syrian_civil_war_started days > 90 }}",
             ok="country_exists = SYR country_exists = FSA SYR = { has_war_with = FSA }"),
    32: dict(a="SOV", v="UKR", s="UKR", when="has_global_flag = mdr_aft_ok_ukr2 NOT = { has_global_flag = { flag = mdr_aft_ok_ukr2 days > 45 } }",
             ok="country_exists = SOV country_exists = UKR SOV = { has_war_with = UKR }"),
}
# Nuclear programs. Iran only if the program exists in this game and nobody has closed it; North Korea, once out of the Non-Proliferation Treaty.
PER_ON = ("country_exists = USA country_exists = PER PER = { is_subject = no NOT = { has_country_flag = mdr_treaty_10 } NOT = { has_idea = mdr_ult_inspections } NOT = { has_completed_focus = PER_complete_denuclearization } "
          "OR = { has_completed_focus = PER_natanz_nuclear_facility has_idea = natanz_nuclear_facility_idea has_country_flag = PER_nuclear_known is_special_project_completed = sp:sp_nuclear_bomb } }")
NKO_ON = "country_exists = USA country_exists = NKO NKO = { is_special_project_completed = sp:sp_nuclear_bomb NOT = { has_country_flag = mdr_treaty_1 } NOT = { has_idea = mdr_ult_inspections } }"
window = lambda a, b: f"date > {a} date < {b}"
CASES[35] = dict(a="PER", v="USA", s="PER", when=window("2006.12.22", "2007.12.1"), ok=PER_ON)
CASES[36] = dict(a="PER", v="USA", s="PER", when=window("2010.6.8", "2011.6.1"), ok=PER_ON)
CASES[37] = dict(a="PER", v="PER", s="PER", when=f"date > 2015.7.18 date < 2018.5.1 NOT = {{ {START20} }}", ok="country_exists = PER PER = { has_country_flag = mdr_treaty_10 mdr_un_nuclear = yes }")
CASES[38] = dict(a="NKO", v="USA", s="NKO", when=window("2006.10.13", "2007.9.1"), ok=NKO_ON)
CASES[39] = dict(a="NKO", v="USA", s="NKO", when=window("2016.3.1", "2016.12.1"), ok=NKO_ON)
CASES[40] = dict(a="NKO", v="USA", s="NKO", when=window("2017.9.10", "2018.6.1"), ok=NKO_ON)
# Blue helmets: Liberia 2003 (UNMIL), South Sudan 2011 (UNMISS), Mali 2013 (MINUSMA), Central African Republic 2014 (MINUSCA). Haiti belongs to MERCOSUR.
PK = {51: ("LIB", "2003.9.18", "2004.6.1"), 52: ("SSU", "2011.7.7", "2012.6.1"), 53: ("MAL", "2013.4.24", "2013.12.31"), 54: ("CAR", "2014.4.9", "2014.12.31")}
for t, (h, a, b) in PK.items():
    trouble = "" if h == "SSU" else " OR = { has_war = yes has_civil_war = yes has_stability < 0.43 }"
    CASES[t] = dict(a=h, v=h, s=h, when=window(a, b), ok=f"country_exists = {h} {h} = {{ is_subject = no{trouble} }}")
SINCE = {41: "2008.2.1", 43: "2014.2.1"}     # the table of real votes only counts from this date on

# ================================================================ scripted triggers
T = []
cur = lambda c, t: f"check_variable = {{ global.current_{c}_vote_type = {t} }}"
for c, d in CH.items():
    lo, hi = d["types"][0] - 1, d["types"][-1] + 1
    T.append(f"mdr_un_{c}_ours = {{ check_variable = {{ global.current_{c}_vote_type > {lo} }} check_variable = {{ global.current_{c}_vote_type < {hi} }} }}")
    T.append(f"mdr_un_{c}_new = {{ check_variable = {{ {c}_new_vote_type > {lo} }} check_variable = {{ {c}_new_vote_type < {hi} }} }}")
    T.append(f"mdr_un_{c}_waiting = {{ OR = {{ {' '.join(f'is_in_array = {{ global.{c}_vote_type_tracker = {t} }}' for t in d['types'])} }} }}")
    T.append(f"mdr_un_{c}_forced = {{ check_variable = {{ global.mdr_un_force_{c} > 0 }} check_variable = {{ global.mdr_un_force_{c}_t = global.current_{c}_vote_type }} }}")
valid = lambda t: f"AND = {{ TYPE {CASES[t]['ok']} }}"
T.append("# Its turn has come and there is still something to vote on. A country that is gone is dropped by Millennium Dawn itself.")
T.append("mdr_un_ga_valid = { OR = { mdr_un_ga_forced = yes " + " ".join(valid(t).replace("TYPE", cur("ga", t)) for t in GA if t in CASES)
         + f" AND = {{ {cur('ga', 47)} var:global.current_ga_vote_nation = {{ exists = yes has_war_with = var:mdr_un_gacc }} }} }} }}")
T.append("mdr_un_sc_valid = { OR = { mdr_un_sc_forced = yes " + " ".join(valid(t).replace("TYPE", cur("sc", t)) for t in SC if t in CASES)
         + f" AND = {{ {cur('sc', 33)} var:global.current_sc_vote_nation = {{ exists = yes has_war_with = var:mdr_un_acc }} }}"
         + f" AND = {{ {cur('sc', 34)} var:global.current_sc_vote_nation = {{ exists = yes }} }} }} }}")


def table(c, col):
    out = []
    if c == "sc" and col == 0:
        out.append(f"AND = {{ OR = {{ {' '.join(cur(c, t) for t in UNANIMOUS)} }} NOT = {{ check_variable = {{ global.mdr_un_sc_a = THIS.id }} }} }}")
    for t in CH[c]["types"]:
        if t in VOTES:
            tags = VOTES[t][col].split() + (VOTES[t][3].split() if col == 2 else [])
            if tags:
                out.append(f"AND = {{ {cur(c, t)} " + (f"date > {SINCE[t]} " if t in SINCE else "") + f"OR = {{ {' '.join('original_tag = ' + x for x in tags)} }} }}")
    return f"{HIST} OR = {{ {' '.join(out)} }}"


for c in CH:
    A, V = f"check_variable = {{ global.mdr_un_{c}_a = THIS.id }}", f"check_variable = {{ global.mdr_un_{c}_v = THIS.id }}"
    WA, WV = f"has_war_with = var:global.mdr_un_{c}_a", f"has_war_with = var:global.mdr_un_{c}_v"
    F = lambda n: f"check_variable = {{ global.mdr_un_force_{c} = {n} }}"
    spon = " is_in_array = { array = mdr_un_pet value = global.current_sc_vote_nation }" if c == "sc" else ""
    T.append(f"# Scope: a voter. Real votes of this chamber (historical rule); absent countries count as abstaining.")
    for n, col in (("yes", 0), ("no", 1), ("abs", 2)):
        T.append(f"mdr_un_{c}_real_{n} = {{ {table(c, col)} }}")
    T.append(f"""mdr_un_{c}_sure_yes = {{ OR = {{
        AND = {{ mdr_un_{c}_forced = yes OR = {{ {F(1)} AND = {{ {F(3)} NOT = {{ original_tag = SOV }} }} }} }}
        AND = {{ mdr_un_{c}_forced = no OR = {{ {V} {WA}{spon} AND = {{ mdr_un_{c}_real_yes = yes NOT = {{ {A} }} NOT = {{ {WV} }} }} }} }} }} }}""")
    T.append(f"""mdr_un_{c}_sure_no = {{ OR = {{
        AND = {{ mdr_un_{c}_forced = yes OR = {{ {F(2)} AND = {{ {F(3)} original_tag = SOV }} }} }}
        AND = {{ mdr_un_{c}_forced = no NOT = {{ mdr_un_{c}_sure_yes = yes }} OR = {{ {A} {WV} mdr_un_{c}_real_no = yes }} }} }} }}""")
    T.append(f"mdr_un_{c}_sure_abs = {{ mdr_un_{c}_forced = no mdr_un_{c}_real_abs = yes NOT = {{ mdr_un_{c}_sure_yes = yes }} NOT = {{ mdr_un_{c}_sure_no = yes }} }}")
    T.append(f"mdr_un_{c}_owes = {{ any_of = {{ array = influence_array value = v index = i check_variable = {{ v = global.mdr_un_{c}_a }} check_variable = {{ influence_array_val^i > 27 }} }} }}")
    T.append(f"# Whose vote is remembered: players, permanent members, majors and the neighbours. Two hundred opinions for a vote would be waste.\nmdr_un_{c}_counts = {{ exists = yes NOT = {{ {A} }} NOT = {{ {V} }} OR = {{ is_ai = no is_major = yes is_in_array = {{ global.p5_sc_members = THIS }} is_neighbor_of = var:global.mdr_un_{c}_a is_neighbor_of = var:global.mdr_un_{c}_v }} }}")
T.append("mdr_un_ga_friendly = { always = no }")
T.append(f"# Votes that help a country instead of accusing one.\nmdr_un_sc_friendly = {{ OR = {{ {' '.join(cur('sc', t) for t in FRIENDLY)} }} }}")
T.append("# Scope any country: under sanctions of the Security Council, over a war (Millennium Dawn's modifier) or over a nuclear program (ours). Read by mdr_is_under_western_sanctions.")
T.append("mdr_un_nuclear = { OR = { has_idea = mdr_un_nuclear_1 has_idea = mdr_un_nuclear_2 } }")
T.append("mdr_is_under_un_sanctions = { OR = { has_dynamic_modifier = { modifier = united_nations_security_council_sanctions } mdr_un_nuclear = yes } }")
T.append("mdr_un_is_condemned = { OR = { has_idea = mdr_un_condemned has_idea = mdr_un_condemned_2 } }")
T.append("# The AI under this pressure asks for peace sooner (mdr_ai.txt).\nmdr_un_pressed = { has_offensive_war = yes OR = { mdr_un_is_condemned = yes mdr_is_under_un_sanctions = yes } }")
T.append("# Its exports already suffer under other sanctions: the UN's trade cost is not added on top.")
T.append("mdr_un_already_pays = { OR = { has_idea = mdr_swift_cut_idea has_idea = international_sanctions has_idea = Western_Sanctions has_idea = Massive_International_Sanctions has_idea = NKO_international_sanctions_idea has_idea = IRQ_international_sanctions has_idea = CHI_international_sanctions has_idea = SIA_western_sanctions has_idea = mdr_2020_sanctions_oil AND = { has_dynamic_modifier = { modifier = PER_us_sanctions } check_variable = { PER_sanction_oil_export_multiplier_modifier < -0.31 } } has_country_flag = SOV_western_sanctions } }")
m.write("common/scripted_triggers/mdr_un_triggers.txt", "\n".join(T))

# ================================================================ effects
E = []
add = E.append
IMG, COND = "mdr_un_veto_image", "mdr_un_condemned"
retimed = lambda idea, days: f"if = {{ limit = {{ has_idea = {idea} }} remove_ideas = {idea} }} add_timed_idea = {{ idea = {idea} days = {days} }}"
def condemn(days):      # two steps at most, however many condemnations
    return (f"if = {{ limit = {{ mdr_un_is_condemned = yes }} if = {{ limit = {{ has_idea = {COND} }} remove_ideas = {COND} }} {retimed(COND + '_2', days)} }} else = {{ add_timed_idea = {{ idea = {COND} days = {days} }} }}")
def nuclear(level):     # never goes down, never twice
    up = "if = { limit = { has_idea = mdr_un_nuclear_1 } remove_ideas = mdr_un_nuclear_1 } if = { limit = { NOT = { has_idea = mdr_un_nuclear_2 } } add_ideas = mdr_un_nuclear_2 }"
    return up if level == 2 else "if = { limit = { mdr_un_nuclear = no } add_ideas = mdr_un_nuclear_1 }"
sanction = "if = { limit = { NOT = { has_dynamic_modifier = { modifier = united_nations_security_council_sanctions } } } apply_united_nations_sanctions = yes }"

add("# Calendar: once a day, scope the United States (one country, a few flags). Each vote enters the queue once.")
cal = f"""if = {{ limit = {{ NOT = {{ has_global_flag = mdr_un_crimea }} NOT = {{ {START20} }} date < 2022.2.1 country_exists = SOV country_exists = UKR UKR = {{ is_subject = no NOT = {{ owns_state = 669 }} }}
        OR = {{ SOV = {{ owns_state = 669 }} CRM = {{ exists = yes owns_state = 669 is_subject_of = SOV }} }} }} set_global_flag = mdr_un_crimea }}
"""
for t, k in CASES.items():
    c = "ga" if t in GA else "sc"
    free = f"NOT = {{ has_global_flag = sc_action_against{k['s']} }}" if c == "sc" else ""
    cal += f"""if = {{ limit = {{ NOT = {{ has_global_flag = mdr_un_q_{t} }} {k['when']} {k['ok']} {free} }}
        set_global_flag = mdr_un_q_{t} set_temp_variable = {{ mdr_un_t = {t} }} set_temp_variable = {{ mdr_un_s = {k['s']}.id }} mdr_un_open_{c} = yes }}
"""
add(f"mdr_un_calendar = {{ {cal} }}")

for c, d in CH.items():
    flagsub = "var:mdr_un_s = { set_global_flag = sc_action_against@THIS }" if c == "sc" else ""
    add(f"""# Input: temp variables mdr_un_t (type) and mdr_un_s (subject). Queues it first and starts it at once if the chamber is free.
mdr_un_open_{c} = {{
    {flagsub}
    set_temp_variable = {{ {c}_new_vote_type = mdr_un_t }} set_temp_variable = {{ {c}_new_vote_nation = mdr_un_s }}
    if = {{ limit = {{ NOT = {{ has_global_flag = {d['flag']} }} }} clr_global_flag = {d['cd']} }}
    hidden_effect = {{ update_{c}_vote = yes }}
    if = {{ limit = {{ mdr_un_{c}_waiting = yes NOT = {{ has_global_flag = {d['flag']} }} }} un_check_for_next_queued_vote = yes }}
}}""")
    add(f"""# From our copy of Millennium Dawn's queue, instead of its own start event. The flag is the deadline of mdr_un_guard.
mdr_un_{c}_start = {{ set_global_flag = {{ flag = mdr_un_{c}_live days = 9 value = 1 }} var:global.current_{c}_vote_nation = {{ country_event = {{ id = mdr_un.{1 if c == 'ga' else 2} }} }} }}""")
    who = ""
    for i, t in enumerate(t for t in d["types"] if t in CASES):
        k = CASES[t]
        v = f"set_variable = {{ global.mdr_un_{c}_v = {k['v']}.id }}" if k["v"] else f"if = {{ limit = {{ country_exists = PAL }} set_variable = {{ global.mdr_un_{c}_v = PAL.id }} }} else = {{ set_variable = {{ global.mdr_un_{c}_v = HAM.id }} }}"
        who += f"{'else_if' if i else 'if'} = {{ limit = {{ {cur(c, t)} }} set_variable = {{ global.mdr_un_{c}_a = {k['a']}.id }} {v} }}\n"
    if c == "sc":
        who += f"else_if = {{ limit = {{ {cur(c, 33)} }} var:global.current_sc_vote_nation = {{ set_variable = {{ global.mdr_un_sc_a = mdr_un_acc }} }} set_variable = {{ global.mdr_un_sc_v = global.current_sc_vote_nation }} }}\n"
        who += "else = { set_variable = { global.mdr_un_sc_a = global.current_sc_vote_nation } var:global.current_sc_vote_nation = { set_variable = { global.mdr_un_sc_v = mdr_un_spon } } }\n"
    else:
        who += "else = { var:global.current_ga_vote_nation = { set_variable = { global.mdr_un_ga_a = mdr_un_gacc } } set_variable = { global.mdr_un_ga_v = global.current_ga_vote_nation } }\n"
    add(f"""# Accused and victim of the live vote, as variables (mdr_un_{c}_a, _v) and as event targets for the texts.
mdr_un_{c}_who = {{
    {who}
    var:global.mdr_un_{c}_a = {{ save_event_target_as = mdr_un_{c}a }} var:global.mdr_un_{c}_v = {{ save_event_target_as = mdr_un_{c}v }}
}}""")
    elig = "is_eligible_current_sc_voter = yes" if c == "sc" else "exists = yes"
    ev = 4 if c == "sc" else 3
    add(f"""# Scope the subject (hidden start event). Same steps as Millennium Dawn's UN{'SC' if c == 'sc' else ''}.100: one holder of the finishing mission, everyone votes.
mdr_un_{c}_begin = {{
    if = {{ limit = {{ mdr_un_{c}_ours = yes mdr_un_{c}_valid = no }} un_abort_{c}_vote = yes }}
    else_if = {{ limit = {{ mdr_un_{c}_ours = yes }}
        mdr_un_{c}_who = yes
        random_scope_in_array = {{ array = global.{d['members']} limit = {{ {elig} }}
            set_global_flag = {d['flag']} set_country_flag = {d['hold']} activate_mission = {d['mission']} }}
        for_each_loop = {{ array = global.{d['members']} value = v
            var:v = {{ if = {{ limit = {{ {elig} }}
                if = {{ limit = {{ NOT = {{ {d['auto']} = yes }} }} country_event = {{ id = mdr_un.{ev} }} }} else = {{ {d['proc']} = yes }}
                if = {{ limit = {{ NOT = {{ has_country_flag = {d['hold']} }} }} activate_mission = {d['mission']}_result_timer }} }} }} }}
    }}
}}""")
    for n, w in (("yes", "yes"), ("no", "no"), ("abstain", "abstain")):
        veto = " if = { limit = { is_in_array = { global.p5_sc_members = THIS } } set_global_flag = security_council_veto }" if (c, n) == ("sc", "no") else ""
        add(f"mdr_un_{c}_cast_{n} = {{ if = {{ limit = {{ has_global_flag = {d['flag']} mdr_un_{c}_ours = yes }} add_to_array = {{ global.{d['arr']}_{w} = THIS }}{veto} }} international_systems_update = yes }}")
    loop = lambda side, ma, mv: f"for_each_loop = {{ array = global.{d['arr']}_{side} value = v var:v = {{ if = {{ limit = {{ mdr_un_{c}_counts = yes }} if = {{ limit = {{ mdr_un_{c}_friendly = no }} event_target:mdr_un_{c}a = {{ add_opinion_modifier = {{ target = PREV modifier = {ma} }} }} }} event_target:mdr_un_{c}v = {{ add_opinion_modifier = {{ target = PREV modifier = {mv} }} }} }} }} }}\n"
    rel = loop("yes", "mdr_un_against_us", "mdr_un_with_us") + loop("no", "mdr_un_with_us", "mdr_un_against_us")
    tally = f"set_variable = {{ global.mdr_un_{c}_y = global.{d['arr']}_yes^num }} set_variable = {{ global.mdr_un_{c}_n = global.{d['arr']}_no^num }} set_variable = {{ global.mdr_un_{c}_z = global.{d['arr']}_abstain^num }}"
    note = lambda r: f"if = {{ limit = {{ mdr_un_{c}_forced = yes }} set_variable = {{ global.mdr_un_last_{c} = {r} }} }} "
    log = lambda r: f'log = "[GetDateText]: MDR ONU {c} [?global.current_{c}_vote_type|0]: si [?global.mdr_un_{c}_y|0], no [?global.mdr_un_{c}_n|0], abstenciones [?global.mdr_un_{c}_z|0]: {r}" '
    if c == "ga":
        A, V = "event_target:mdr_un_gaa", "event_target:mdr_un_gav"
        VICTIM = f"if = {{ limit = {{ {V} = {{ NOT = {{ is_in_array = {{ global.mdr_un_victims = THIS }} }} }} }} {V} = {{ add_to_array = {{ global.mdr_un_victims = THIS }} }} }}"
        good = {41: f"{V} = {{ add_political_power = 37 }} {A} = {{ add_political_power = -23 }}",
                42: f"{V} = {{ {retimed('mdr_un_observer', 1825)} }}",
                43: f"{A} = {{ {condemn(540)} }}", 44: f"{A} = {{ {condemn(540)} }}", 45: f"{A} = {{ {condemn(540)} }}", 46: f"{A} = {{ {condemn(290)} }}", 47: f"{A} = {{ {condemn(410)} }} {VICTIM}"}
        good[44] += " " + VICTIM
        poor = {41: "clr_global_flag = mdr_kos_icj"}
        chain = lambda d2, k: "".join(f"{'else_if' if i else 'if'} = {{ limit = {{ {cur('ga', t)} }} {d2.get(t, '')} news_event = {{ id = mdr_un.{t}{k} hours = 3 }} }}\n" for i, t in enumerate(GA))
        add(f"""# First step of Millennium Dawn's finisher, with the tallies still there. As in the real Assembly: two thirds of yes plus no, abstentions do not count.
mdr_un_ga_result = {{
    if = {{ limit = {{ mdr_un_ga_ours = yes }}
        mdr_un_ga_who = yes {tally} {rel}
        set_temp_variable = {{ mdr_un_need = global.mdr_un_ga_n }} multiply_temp_variable = {{ mdr_un_need = 2 }}
        if = {{ limit = {{ check_variable = {{ global.mdr_un_ga_y > 0 }} NOT = {{ check_variable = {{ mdr_un_need > global.mdr_un_ga_y }} }} }}
            {log('aprobada')} {note(1)} {chain(good, 0)} }}
        else = {{ {log('rechazada')} {note(2)} {chain(poor, 1)} }}
        # A player that is accused gets the count in its own window.
        {A} = {{ if = {{ limit = {{ is_ai = no check_variable = {{ global.current_ga_vote_type > 42 }} }} set_variable = {{ mdr_un_told = 2 }} if = {{ limit = {{ check_variable = {{ global.mdr_un_ga_y > 0 }} NOT = {{ check_variable = {{ mdr_un_need > global.mdr_un_ga_y }} }} }} set_variable = {{ mdr_un_told = 1 }} }} country_event = {{ id = mdr_un.7 hours = 5 }} }} }}
        clr_global_flag = mdr_un_ga_live
    }}
}}""")
    else:
        A, V = "event_target:mdr_un_sca", "event_target:mdr_un_scv"
        eff = {34: nuclear(1), 35: nuclear(1), 36: nuclear(2), 38: nuclear(1) + " NKO_sanctions_negative = yes", 39: nuclear(2) + " NKO_sanctions_negative = yes", 40: nuclear(2) + " NKO_sanctions_set_max = yes",
               37: "if = { limit = { has_idea = mdr_un_nuclear_1 } remove_ideas = mdr_un_nuclear_1 } if = { limit = { has_idea = mdr_un_nuclear_2 } remove_ideas = mdr_un_nuclear_2 } add_political_power = 43 add_stability = 0.013"}
        for h in PK:
            eff[h] = "if = { limit = { NOT = { has_idea = mdr_un_helmets } } add_timed_idea = { idea = mdr_un_helmets days = 1095 } } if = { limit = { NOT = { is_in_array = { global.mdr_un_missions = THIS } } } add_to_array = { global.mdr_un_missions = THIS } }"
        passed = "".join(f"else_if = {{ limit = {{ {cur('sc', t)} }} {e} }}\n" for t, e in eff.items())
        pnews = "".join(f"{'else_if' if i else 'if'} = {{ limit = {{ {cur('sc', t)} }} news_event = {{ id = mdr_un.{t}0 hours = 3 }} }}\n" for i, t in enumerate(FRIENDLY)) + "else = { news_event = { id = mdr_un.310 hours = 3 } }"
        add(f"""# First step of Millennium Dawn's Council finisher. Its own rule decides: enough yes votes and no veto.
mdr_un_sc_result = {{
    if = {{ limit = {{ mdr_un_sc_ours = yes }}
        mdr_un_sc_who = yes {tally} {rel}
        if = {{ limit = {{ has_passed_sc_vote = yes }}
            {log('aprobada')} {note(1)}
            {A} = {{
                # The war is given 210 days, as before; anything else is sanctioned at once. Never twice.
                if = {{ limit = {{ {cur('sc', 33)} has_offensive_war = yes }}
                    if = {{ limit = {{ NOT = {{ has_active_mission = UNSC_end_all_offensive_wars }} }} set_country_flag = has_end_war_mission activate_mission = UNSC_end_all_offensive_wars }} }}
                {passed}
                else_if = {{ limit = {{ OR = {{ {cur('sc', 31)} {cur('sc', 32)} {cur('sc', 33)} }} }} {sanction} }}
                if = {{ limit = {{ {cur('sc', 31)} }} {condemn(540)} }}
                mdr_un_sanctions_check = yes
            }}
            set_temp_variable = {{ mdr_un_r = 1 }}
            {pnews}
        }}
        else_if = {{ limit = {{ has_global_flag = security_council_veto }}
            {log('vetada')} {note(3)}
            set_temp_variable = {{ mdr_un_first = 1 }}
            for_each_loop = {{ array = global.p5_sc_members value = v
                var:v = {{ if = {{ limit = {{ is_in_array = {{ global.security_council_vote_no = THIS }} }}
                    if = {{ limit = {{ check_variable = {{ mdr_un_first = 1 }} }} save_event_target_as = mdr_un_vetoer set_temp_variable = {{ mdr_un_first = 0 }} }}
                    {retimed(IMG, 190)}
                    {V} = {{ add_opinion_modifier = {{ target = PREV modifier = mdr_un_vetoed_us }} }} }} }} }}
            set_temp_variable = {{ mdr_un_r = 2 }}
            if = {{ limit = {{ mdr_un_sc_friendly = yes }} news_event = {{ id = mdr_un.313 hours = 3 }} }} else = {{ news_event = {{ id = mdr_un.311 hours = 3 }} }}
        }}
        else = {{ {log('sin votos suficientes')} {note(2)} set_temp_variable = {{ mdr_un_r = 3 }} if = {{ limit = {{ mdr_un_sc_friendly = yes }} news_event = {{ id = mdr_un.314 hours = 3 }} }} else = {{ news_event = {{ id = mdr_un.312 hours = 3 }} }} }}
        if = {{ limit = {{ OR = {{ check_variable = {{ global.current_sc_vote_type = 33 }} check_variable = {{ global.current_sc_vote_type = 34 }} }} }} set_temp_variable = {{ mdr_un_s = global.current_sc_vote_nation }} mdr_un_answer = yes }}
        clr_global_flag = mdr_un_sc_live
    }}
}}""")
    ans = f"if = {{ limit = {{ OR = {{ check_variable = {{ global.current_sc_vote_type = 33 }} check_variable = {{ global.current_sc_vote_type = 34 }} }} }} set_temp_variable = {{ mdr_un_s = global.current_sc_vote_nation }} set_temp_variable = {{ mdr_un_r = 4 }} mdr_un_answer = yes }}" if c == "sc" else ""
    add(f"""# First step of Millennium Dawn's abort: the crisis ended before the vote did, or a country is gone.
mdr_un_{c}_aborted = {{ if = {{ limit = {{ mdr_un_{c}_ours = yes }} {tally} {log('cancelada')} {note(4)} {ans} clr_global_flag = mdr_un_{c}_live }} }}""")

add("""# Scope any. Inputs: mdr_un_s (subject), mdr_un_r (1 passed, 2 veto, 3 not enough votes, 4 cancelled). Every power that took the matter to the Council gets its answer.
mdr_un_answer = {
    every_country = { limit = { is_in_array = { array = mdr_un_pet value = mdr_un_s } }
        remove_from_array = { array = mdr_un_pet value = mdr_un_s }
        if = { limit = { check_variable = { mdr_un_r = 1 } } event_target:mdr_un_sca = { add_opinion_modifier = { target = PREV modifier = mdr_ult_hostile } } }
        else_if = { limit = { check_variable = { mdr_un_r < 4 } } add_political_power = -10 }
        set_variable = { mdr_un_reply = mdr_un_r }
        country_event = { id = mdr_un.5 hours = 6 }
    }
}""")
prune = lambda arr, keep: (f"if = {{ limit = {{ check_variable = {{ global.{arr}^num > 0 }} }} set_temp_variable = {{ mdr_un_lost = 0 }} for_each_loop = {{ array = global.{arr} value = v "
    f"if = {{ limit = {{ NOT = {{ var:v = {{ exists = yes {keep} }} }} }} set_temp_variable = {{ mdr_un_lost = v }} }} }} if = {{ limit = {{ check_variable = {{ mdr_un_lost > 0 }} }} remove_from_array = {{ array = global.{arr} value = mdr_un_lost }} }} }}")
CALM = 26
add(f"""# Scope a sanctioned country. The spirits that say why it is sanctioned, and the cost on exports unless other sanctions already charge it.
mdr_un_sanctions_check = {{
    if = {{ limit = {{ has_dynamic_modifier = {{ modifier = united_nations_security_council_sanctions }} NOT = {{ has_idea = mdr_un_war_sanctions }} }} set_variable = {{ mdr_un_calm = {CALM} }} add_ideas = mdr_un_war_sanctions }}
    else_if = {{ limit = {{ has_idea = mdr_un_war_sanctions NOT = {{ has_dynamic_modifier = {{ modifier = united_nations_security_council_sanctions }} }} }}
        remove_ideas = mdr_un_war_sanctions clear_variable = mdr_un_calm if = {{ limit = {{ is_ai = no }} country_event = {{ id = mdr_un.8 hours = 2 }} }} }}
    if = {{ limit = {{ mdr_is_under_un_sanctions = yes mdr_un_already_pays = no NOT = {{ has_idea = mdr_un_trade_cost }} }} add_ideas = mdr_un_trade_cost }}
    else_if = {{ limit = {{ has_idea = mdr_un_trade_cost OR = {{ mdr_is_under_un_sanctions = no mdr_un_already_pays = yes }} }} remove_ideas = mdr_un_trade_cost }}
}}
# Millennium Dawn lifts its sanctions when there is no offensive war and the tension the country caused is 0. In 2020 that tension is renewed for
# years, so {CALM} weeks without an offensive war are enough. Volunteers sent against a resolution and a pending extradition still hold them.
mdr_un_sanctions_week = {{
    if = {{ limit = {{ has_dynamic_modifier = {{ modifier = united_nations_security_council_sanctions }} has_idea = mdr_un_war_sanctions }}
        if = {{ limit = {{ OR = {{ has_offensive_war = yes has_country_flag = has_sent_volunteers_to_restricted_nation has_country_flag = unsc_extradition_demanded }} }} set_variable = {{ mdr_un_calm = {CALM} }} }}
        else = {{ add_to_variable = {{ mdr_un_calm = -1 }} if = {{ limit = {{ check_variable = {{ mdr_un_calm < 1 }} }} remove_dynamic_modifier = {{ modifier = united_nations_security_council_sanctions }} }} }}
    }}
    mdr_un_sanctions_check = yes
}}""")
add("""# Scope an aggressor, 23 days after an offensive war began (hidden event, from mdr_ult_on_war). Once a year each; between two AIs, one every 130 days in
# the whole world. The wars of the calendar are left out (mdr_aft_scripted): Ukraine has its own votes.
mdr_un_condemn_start = {
    if = { limit = { NOT = { has_country_flag = mdr_aft_scripted } var:mdr_un_gvic = { exists = yes } has_war_with = var:mdr_un_gvic
            OR = { is_ai = no var:mdr_un_gvic = { is_ai = no }
                # The automatic tests need the Assembly to themselves until day 147.
                AND = { NOT = { has_global_flag = mdr_un_condemn_cd } NOT = { AND = { mdr_diag_on = yes NOT = { mdr_start_2020 = yes } check_variable = { global.mdr_diag_days < 147 } } } } } }
        # The victim is already the subject of a vote of this kind: a player's war waits its turn.
        if = { limit = { OR = { is_in_array = { array = global.ga_vote_nation_tracker value = mdr_un_gvic } check_variable = { global.current_ga_vote_nation = mdr_un_gvic } } }
            if = { limit = { is_ai = no } country_event = { id = mdr_un.6 days = 23 } } }
        else = {
            if = { limit = { is_ai = yes var:mdr_un_gvic = { is_ai = yes } } set_global_flag = { flag = mdr_un_condemn_cd days = 130 value = 1 } }
            var:mdr_un_gvic = { set_variable = { mdr_un_gacc = PREV.id } }
            set_temp_variable = { mdr_un_t = 47 } set_temp_variable = { mdr_un_s = mdr_un_gvic } mdr_un_open_ga = yes
        }
    }
}
# Ammunition bought abroad under UN sanctions goes through middlemen: part of it never arrives (mdr_ammo_decisions.txt).
mdr_un_ammo_cut = { if = { limit = { mdr_is_under_un_sanctions = yes } multiply_temp_variable = { mdr_ammo_add_k = 0.73 } } }""")
guard = ""
for c, d in CH.items():
    guard += f"""if = {{ limit = {{ mdr_un_{c}_ours = yes NOT = {{ has_global_flag = mdr_un_{c}_live }} }}
        log = "[GetDateText]: MDR ONU {c}: votacion vencida, se cierra sola"
        if = {{ limit = {{ has_global_flag = {d['flag']} }} {d['fin']} = yes }} else = {{ un_abort_{c}_vote = yes }}
        every_country = {{ limit = {{ has_country_flag = {d['hold']} }} clr_country_flag = {d['hold']} remove_mission = {d['mission']} }}
    }}
"""
add(f"""# From Millennium Dawn's weekly look at the queue, before anything else. A vote of ours lasts 5 days; after 9 it is closed with
# Millennium Dawn's own finisher (or its abort, if it never began), and a power whose motion fell out of the queue is told.
mdr_un_guard = {{
    {guard}
    every_country = {{ limit = {{ check_variable = {{ mdr_un_pet^num > 0 }} }}
        set_temp_variable = {{ mdr_un_lost = 0 }}
        for_each_loop = {{ array = mdr_un_pet value = v
            if = {{ limit = {{ NOT = {{ is_in_array = {{ array = global.sc_vote_nation_tracker value = v }} }} NOT = {{ check_variable = {{ global.current_sc_vote_nation = v }} }} }} set_temp_variable = {{ mdr_un_lost = v }} }} }}
        if = {{ limit = {{ check_variable = {{ mdr_un_lost > 0 }} }}
            remove_from_array = {{ array = mdr_un_pet value = mdr_un_lost }} set_variable = {{ mdr_un_reply = 4 }} country_event = {{ id = mdr_un.5 }} }}
    }}
    # Once a week: sanctions, blue helmets and victims of the lists that are over.
    # The queue is also looked at when a vote of ours opens, so a flag keeps this to once a week.
    if = {{ limit = {{ NOT = {{ has_global_flag = mdr_un_week }} }} set_global_flag = {{ flag = mdr_un_week days = 6 value = 1 }}
        every_country = {{ limit = {{ OR = {{ mdr_is_under_un_sanctions = yes has_idea = mdr_un_war_sanctions has_idea = mdr_un_trade_cost }} }} mdr_un_sanctions_week = yes }}
        {prune('mdr_un_victims', 'has_war = yes')}
        {prune('mdr_un_missions', 'has_idea = mdr_un_helmets')}
    }}
}}""")
add("""# Scope the power that asks (ROOT), mdr_ult_agg set. Input: mdr_un_s, the country attacked, or the accused itself over a nuclear program.
mdr_un_petition = {
    set_temp_variable = { mdr_un_ac = mdr_ult_agg }
    set_temp_variable = { mdr_un_case = 0 }
    var:mdr_un_s = {
        if = { limit = { NOT = { has_global_flag = sc_action_against@THIS } } set_temp_variable = { mdr_un_case = 1 } set_variable = { mdr_un_acc = mdr_un_ac } set_variable = { mdr_un_spon = PREV.id } set_country_flag = { flag = mdr_un_motion days = 90 value = 1 } }
        # Another power asked first about the same thing: it is the same vote.
        else_if = { limit = { has_country_flag = mdr_un_motion check_variable = { mdr_un_acc = mdr_un_ac } } set_temp_variable = { mdr_un_case = 2 } }
    }
    if = { limit = { check_variable = { mdr_un_case > 0 } NOT = { is_in_array = { array = mdr_un_pet value = mdr_un_s } } } add_to_array = { mdr_un_pet = mdr_un_s } }
    if = { limit = { check_variable = { mdr_un_case = 1 } }
        set_temp_variable = { mdr_un_t = 33 }
        if = { limit = { check_variable = { mdr_un_s = mdr_un_ac } } set_temp_variable = { mdr_un_t = 34 } }
        mdr_un_open_sc = yes
    }
    # The Council already has another resolution about that country: the political power comes back.
    else_if = { limit = { check_variable = { mdr_un_case = 0 } } add_political_power = 40 set_variable = { mdr_un_reply = 5 } country_event = { id = mdr_un.5 hours = 6 } }
}""")
m.write("common/scripted_effects/mdr_un.txt", "\n".join(E), "# United Nations votes on the crises of the mod. Design: herramientas/make_un_votes.py.\n")

# ================================================================ ideas and opinions
m.idea("mdr_un_condemned", "nko_un_sanctions", {"stability_factor": -0.03, "political_power_factor": -0.04, "trade_opinion_factor": -0.07},
       "Condenados por la Asamblea", "Condemned by the Assembly",
       "La votación no obliga a nada, pero los embajadores cambian de vereda. Mientras dure la guerra es más fácil que nos saquen de SWIFT o nos corten la tecnología, y otros países pueden mandar armas a nuestra víctima.\\n\\n§YCómo salir:§! esperar a que venza. Un segundo voto en contra la agrava.", "The vote binds nobody, but ambassadors cross the street. While the war lasts we are more likely to be cut off from SWIFT or from technology, and other countries may send weapons to our victim.\\n\\n§YWay out:§! wait for it to expire. A second vote against us makes it worse.")
m.idea("mdr_un_condemned_2", "nko_un_sanctions", {"stability_factor": -0.047, "political_power_factor": -0.06, "trade_opinion_factor": -0.11},
       "Condenados otra vez", "Condemned Again",
       "Es la segunda condena de la Asamblea, por lo menos. Las que sigan no suman castigo, pero reinician el plazo.", "This is at least the second condemnation by the Assembly. More of them add no punishment, but they restart the clock.")
m.idea("mdr_un_war_sanctions", "nko_un_sanctions", {"political_power_factor": -0.03, "stability_factor": -0.02},
       "Sancionados por el Consejo de Seguridad", "Sanctioned by the Security Council",
       "El Consejo nos sancionó por la guerra. Las empresas occidentales congelan sus filiales, pueden bloquear nuestras reservas y sacarnos de SWIFT, y nos venden menos munición.\\n\\n§YCómo salir:§! terminar toda guerra ofensiva. Sin ninguna, las sanciones se levantan en [?mdr_un_calm|Y0] semanas, o antes si baja la tensión que causamos.",
       "The Council sanctioned us over the war. Western companies freeze their branches, our reserves can be blocked, we can be cut off from SWIFT, and less ammunition reaches us.\\n\\n§YWay out:§! end every offensive war. Without one, the sanctions are lifted in [?mdr_un_calm|Y0] weeks, or sooner if the tension we caused fades.")
NUKE = ("\\n\\n§YCómo salir:§! abrir las plantas a los inspectores (decisión) o, en el caso de Irán, firmar el acuerdo nuclear y que el Consejo lo respalde.", "\\n\\n§YWay out:§! open the plants to the inspectors (decision) or, for Iran, sign the nuclear deal and have the Council endorse it.")
m.idea("mdr_un_nuclear_1", "nko_un_sanctions", {"political_power_factor": -0.03, "research_speed_factor": -0.02, "trade_opinion_factor": -0.09},
       "Sanciones por el programa nuclear", "Sanctions over the Nuclear Program",
       "Nadie nos puede vender centrífugas, acero especial ni piezas de misiles, y una lista de científicos no puede viajar." + NUKE[0], "Nobody may sell us centrifuges, special steel or missile parts, and a list of scientists may not travel." + NUKE[1])
m.idea("mdr_un_nuclear_2", "nko_un_sanctions", {"political_power_factor": -0.05, "research_speed_factor": -0.04, "trade_opinion_factor": -0.19, "consumer_goods_factor": 0.02},
       "Sanciones duras por el programa nuclear", "Heavy Sanctions over the Nuclear Program",
       "Se revisan nuestros barcos en alta mar, los bancos no tocan nuestras cuentas y nadie nos vende tanques ni aviones." + NUKE[0], "Our ships are searched at sea, banks will not touch our accounts and nobody sells us tanks or aircraft." + NUKE[1])
m.idea("mdr_un_trade_cost", "united_nations_blue", {"resource_export_multiplier_modifier": -0.17, "receiving_investment_cost_modifier": 0.11},
       "Comercio bajo sanciones de la ONU", "Trade under UN Sanctions",
       "Cada carga necesita un permiso y un seguro que casi nadie da. Dura lo que duren las sanciones de la ONU. No se suma si ya pagamos este costo por SWIFT u otras sanciones.", "Every cargo needs a permit and an insurance policy few will write. It lasts as long as the UN sanctions. It is not added if SWIFT or other sanctions already charge us for it.")
m.idea("mdr_un_helmets", "un_intervention2", {"stability_factor": 0.049, "political_power_factor": -0.02, "production_speed_buildings_factor": 0.03},
       "Cascos azules", "Blue Helmets",
       "Patrullan en camionetas blancas, cuidan los caminos y miran más de lo que pueden hacer. Con ellos, el mercado volvió a abrir.", "They patrol in white pickups, guard the roads and see more than they can act on. With them here, the market has opened again.")
m.idea("mdr_un_contributor", "united_nations_blue", {"political_power_factor": 0.03},
       "Tropas en una misión de la ONU", "Troops on a UN Mission",
       "Un batallón nuestro lleva casco azul. La ONU paga una parte y el prestigio, la otra.", "One of our battalions wears the blue helmet. The UN pays part of it, and prestige pays the rest.")
m.idea("mdr_un_veto_image", "un_intervention", {"political_power_factor": -0.03, "trade_opinion_factor": -0.04},
       "La mano levantada", "The Raised Hand",
       "La foto de nuestro embajador votando que no estuvo en todas las tapas.", "The photo of our ambassador voting no was on every front page.")
m.idea("mdr_un_observer", "united_nations_blue", {"stability_factor": 0.02, "political_power_factor": 0.03},
       "Estado observador de la ONU", "UN Observer State",
       "Tenemos silla, cartel y micrófono en la Asamblea. El voto, todavía no.", "We have a chair, a nameplate and a microphone in the Assembly. Not a vote, yet.")
m.write_ideas("mdr_un_ideas")
op = lambda k, v, dec, es, en: (m.loc(k, es, en), f"{k} = {{ value = {v} decay = {dec} }}")[1]
m.write("common/opinion_modifiers/mdr_un_opinion.txt", "opinion_modifiers = { "
        + op("mdr_un_against_us", -11, 0.31, "Votó contra nosotros en la ONU", "Voted against us at the UN")
        + op("mdr_un_with_us", 9, 0.27, "Votó con nosotros en la ONU", "Voted with us at the UN")
        + op("mdr_un_armed_us", 19, 0.23, "Nos mandó armas", "Sent us weapons") + op("mdr_un_sent_helmets", 13, 0.21, "Puso cascos azules", "Sent blue helmets")
        + op("mdr_un_vetoed_us", -17, 0.29, "Vetó nuestra resolución", "Vetoed our resolution") + " }")

# ================================================================ texts of the votes
ACC, VIC = "[mdr_un_{}a.GetNameDef]", "[mdr_un_{}v.GetNameDef]"
VT = {   # type: title, description, short name in Millennium Dawn's UN window (es, en each)
    41: (("La Corte y Kosovo", "The Court and Kosovo"),
         ("Serbia no pide que se anule nada. Pide una pregunta: si la declaración de independencia de Kosovo respetó el derecho internacional. La Corte de La Haya tardaría dos años en contestar, y nadie está obligado a hacerle caso.",
          "Serbia is not asking for anything to be annulled. It is asking for a question: did Kosovo's declaration of independence respect international law? The Court in The Hague would take two years to answer, and nobody would have to obey."),
         ("Pedir la opinión de la §YCorte de La Haya§! sobre Kosovo", "Ask the §YCourt in The Hague§! about Kosovo")),
    42: (("Una silla para Palestina", "A Chair for Palestine"),
         ("Hace 65 años, un 29 de noviembre, esta sala votó partir Palestina en dos. Hoy se vota si uno de esos dos pasa de «entidad» a «Estado observador». No cambia una sola frontera, pero le abre la puerta de los tratados y de los tribunales.",
          "Sixty-five years ago, on a 29th of November, this hall voted to split Palestine in two. Today it votes on whether one of the two goes from 'entity' to 'observer State'. It does not move a single border, but it opens the door to treaties and courts."),
         ("Reconocer a §YPalestina§! como Estado observador", "Recognise §YPalestine§! as an observer State")),
    43: (("Integridad territorial de Ucrania", "Territorial Integrity of Ukraine"),
         ("El texto no nombra a Rusia. Dice que el referendo de Crimea no tiene validez y pide a todos que no reconozcan ningún cambio en el mapa. En los pasillos, los dos bandos cuentan votos de islas que casi nadie ubica.",
          "The text does not name Russia. It says that the Crimean referendum is not valid and asks everyone not to recognise any change on the map. In the corridors, both sides are counting the votes of islands few people could place."),
         ("No reconocer la anexión de §YCrimea§!", "Reject the annexation of §YCrimea§!")),
    44: (("Agresión contra Ucrania", "Aggression against Ukraine"),
         ("La Asamblea se reúne de urgencia, algo que pasó once veces en su historia. El texto deplora la invasión y exige que Rusia retire sus tropas de inmediato. No puede obligarla. Puede contar quién está de qué lado.",
          "The Assembly meets in an emergency session, the eleventh in its history. The text deplores the invasion and demands that Russia withdraw its troops at once. It cannot force it to. It can count who stands where."),
         ("Condenar la invasión de §YUcrania§!", "Condemn the invasion of §YUkraine§!")),
    45: (("Cuatro regiones y un mapa", "Four Regions and a Map"),
         ("Rusia firmó la incorporación de cuatro regiones ucranianas después de referendos con soldados en la puerta. El texto dice que no valen y pide que nadie los reconozca.",
          "Russia has signed the incorporation of four Ukrainian regions after referendums with soldiers at the door. The text says they are void and asks that nobody recognise them."),
         ("Rechazar la anexión rusa de §Ycuatro regiones§!", "Reject the Russian annexation of §Yfour regions§!")),
    46: (("Una tregua en Gaza", "A Truce in Gaza"),
         ("Jordania presenta el texto: una tregua humanitaria inmediata y sostenida, y que entren agua, comida y combustible. Canadá quiso agregar una condena a Hamás por su nombre y no llegó a los dos tercios.",
          "Jordan tables the text: an immediate and sustained humanitarian truce, and water, food and fuel let in. Canada wanted to add a condemnation of Hamas by name and fell short of two thirds."),
         ("Pedir una tregua en §YGaza§!", "Call for a truce in §YGaza§!")),
    31: (("El plan de la Liga Árabe para Siria", "The Arab League Plan for Syria"),
         ("Marruecos presenta el plan: que Assad entregue el poder a su vicepresidente y se forme un gobierno de unidad. La sesión es un sábado. Anoche, la artillería castigó Homs hasta la madrugada.",
          "Morocco tables the plan: Assad hands power to his vice president and a unity government is formed. The session is on a Saturday. Last night, artillery pounded Homs until dawn."),
         ("Plan de paz para §YSiria§!", "Peace plan for §YSyria§!")),
    32: (("Frenar la invasión de Ucrania", "Stop the Invasion of Ukraine"),
         ("El texto exige que Rusia pare y se retire. Este mes, la presidencia del Consejo le toca a Rusia: su embajador da la palabra, cuenta los votos y también vota.",
          "The text demands that Russia stop and withdraw. This month Russia holds the presidency of the Council: its ambassador gives the floor, counts the votes and also casts one."),
         ("Frenar la invasión de §YUcrania§!", "Stop the invasion of §YUkraine§!")),
    33: (("Una guerra en la agenda del Consejo", "A War on the Council's Agenda"),
         (f"{VIC.format('sc')} fue atacado y una potencia trajo el caso a la mesa. Si la resolución pasa, {ACC.format('sc')} tendrá 210 días para cerrar sus guerras o cargará con sanciones de la ONU.",
          f"{VIC.format('sc')} has been attacked and a power has brought the case to the table. If the resolution passes, {ACC.format('sc')} will have 210 days to end its wars or face UN sanctions."),
         ("Exigir el fin de la guerra contra {}", "Demand an end to the war against {}")),
    34: (("Un programa nuclear en la agenda del Consejo", "A Nuclear Program on the Council's Agenda"),
         (f"Los inspectores mostraron fotos de satélite, facturas de centrífugas y un silencio largo. Si la resolución pasa, {ACC.format('sc')} recibe sanciones de la ONU desde hoy.",
          f"The inspectors showed satellite photos, invoices for centrifuges and a long silence. If the resolution passes, {ACC.format('sc')} faces UN sanctions from today."),
         ("Sancionar el programa nuclear de {}", "Sanction the nuclear program of {}")),
    47: (("Una invasión ante la Asamblea", "An Invasion before the Assembly"),
         (f"{ACC.format('ga')} invadió a {VIC.format('ga')} hace unas semanas y los combates siguen. El texto condena la invasión por su nombre y pide que las tropas vuelvan a casa. No manda un solo soldado.",
          f"{ACC.format('ga')} invaded {VIC.format('ga')} some weeks ago and the fighting goes on. The text condemns the invasion by name and asks for the troops to go home. It does not send a single soldier."),
         ("Condenar la invasión de {}", "Condemn the invasion of {}")),
    35: (("Centrífugas en Natanz", "Centrifuges at Natanz"),
         ("Irán tenía hasta el 31 de agosto para dejar de enriquecer uranio y no lo hizo. El texto prohíbe venderle material nuclear y de misiles y congela las cuentas de diez empresas y doce personas. Rusia lo suavizó durante dos meses antes de aceptarlo.",
          "Iran had until 31 August to stop enriching uranium, and it did not. The text bans selling it nuclear and missile material and freezes the accounts of ten companies and twelve people. Russia spent two months softening it before agreeing."),
         ("Sancionar el programa nuclear de {}", "Sanction the nuclear program of {}")),
    36: (("La cuarta ronda contra Irán", "The Fourth Round against Iran"),
         ("Tanques, aviones y barcos quedan prohibidos, y sus cargueros se pueden revisar en alta mar. Tres semanas antes, Brasil y Turquía habían firmado con Teherán un canje de uranio, y sienten que nadie los escuchó.",
          "Tanks, aircraft and ships are banned, and its freighters can be searched at sea. Three weeks earlier, Brazil and Turkey had signed a uranium swap with Tehran, and they feel nobody listened."),
         ("Endurecer las sanciones a {}", "Tighten the sanctions on {}")),
    37: (("El acuerdo de Viena llega al Consejo", "The Vienna Deal Reaches the Council"),
         ("Después de veinte meses de negociación y una última noche sin dormir, el texto levanta las sanciones de la ONU a Irán a cambio de menos centrífugas y más inspectores. Si Teherán hace trampa, pueden volver sin que nadie pueda vetarlas.",
          "After twenty months of talks and one last sleepless night, the text lifts the UN sanctions on Iran in exchange for fewer centrifuges and more inspectors. If Tehran cheats, they can come back and nobody can veto them."),
         ("Respaldar el acuerdo nuclear con {}", "Endorse the nuclear deal with {}")),
    38: (("Un temblor en Punggye-ri", "A Tremor at Punggye-ri"),
         ("Los sismógrafos marcaron 4,2 y no era un terremoto: Corea del Norte probó una bomba. El texto prohíbe venderle armas pesadas, material nuclear y también artículos de lujo. El coñac del líder entra en la lista.",
          "The seismographs read 4.2 and it was not an earthquake: North Korea tested a bomb. The text bans selling it heavy weapons, nuclear material and luxury goods too. The leader's cognac is on the list."),
         ("Sancionar el ensayo nuclear de {}", "Sanction the nuclear test of {}")),
    39: (("Revisar cada carga", "Search Every Cargo"),
         ("Cuarto ensayo nuclear y un satélite que se parece mucho a un misil. Desde ahora habría que revisar toda carga que entre o salga de Corea del Norte y dejar de comprarle carbón, salvo el que sea «para vivir». Nadie sabe cómo se mide eso.",
          "A fourth nuclear test, and a satellite that looks a lot like a missile. From now on, every cargo in or out of North Korea would be searched and its coal no longer bought, except what is 'for livelihood'. Nobody knows how to measure that."),
         ("Endurecer las sanciones a {}", "Tighten the sanctions on {}")),
    40: (("Petróleo con cuentagotas", "Oil by the Drop"),
         ("El sexto ensayo fue el más fuerte de todos y movió una montaña. Washington quería cortar el petróleo del todo; Pekín y Moscú aceptan un tope. También se prohíbe comprar textiles norcoreanos.",
          "The sixth test was the strongest of all and moved a mountain. Washington wanted to cut off oil completely; Beijing and Moscow accept a cap. Buying North Korean textiles is banned as well."),
         ("Limitar el petróleo a {}", "Cap the oil sold to {}")),
    51: (("Cascos azules para Liberia", "Blue Helmets for Liberia"),
         ("Charles Taylor se subió a un avión en agosto, después de catorce años de guerra. Quedan chicos con fusiles en cada cruce de caminos. El texto manda hasta 15.000 soldados para juntar esas armas.",
          "Charles Taylor boarded a plane in August, after fourteen years of war. There are still children with rifles at every crossroads. The text sends up to 15,000 soldiers to collect those weapons."),
         ("Mandar cascos azules a {}", "Send blue helmets to {}")),
    52: (("Cascos azules para un país de un día", "Blue Helmets for a Day-Old Country"),
         ("Sudán del Sur nace mañana. Tiene petróleo, muy pocos kilómetros de asfalto y dos dirigentes que no se hablan. El texto manda hasta 7.000 soldados para que el Estado llegue a existir fuera de la capital.",
          "South Sudan is born tomorrow. It has oil, very few kilometres of paved road and two leaders who are not on speaking terms. The text sends up to 7,000 soldiers so that the state can exist outside the capital."),
         ("Mandar cascos azules a {}", "Send blue helmets to {}")),
    53: (("Cascos azules para Mali", "Blue Helmets for Mali"),
         ("Los franceses recuperaron Gao y Tombuctú en tres semanas y no quieren quedarse. El texto manda 12.600 cascos azules a un desierto donde todavía explotan minas en los caminos.",
          "The French retook Gao and Timbuktu in three weeks and do not want to stay. The text sends 12,600 blue helmets to a desert where mines still go off under the roads."),
         ("Mandar cascos azules a {}", "Send blue helmets to {}")),
    54: (("Cascos azules para Bangui", "Blue Helmets for Bangui"),
         ("En la República Centroafricana se mata por la religión del vecino y casi no quedan musulmanes en la capital. El texto manda 10.000 soldados y 1.800 policías, pero recién en septiembre.",
          "In the Central African Republic people are killed over their neighbour's religion, and hardly any Muslims are left in the capital. The text sends 10,000 soldiers and 1,800 police officers, but only in September."),
         ("Mandar cascos azules a {}", "Send blue helmets to {}")),
}
RULE = {"ga": ("\\n\\nSe aprueba con dos tercios de los votos a favor y en contra. Las abstenciones no cuentan.", "\\n\\nIt passes with two thirds of the votes for and against. Abstentions do not count."),
        "sc": ("\\n\\nHacen falta [?global.un_sc_required_yes|0] votos a favor y ningún veto.", "\\n\\nIt needs [?global.un_sc_required_yes|0] votes in favour and no veto.")}
assert set(VT) == set(GA + SC)
for t, (ti, de, sh) in VT.items():
    c = "ga" if t in GA else "sc"
    m.loc(f"mdr_un_vote_{t}_t", *ti)
    m.loc(f"mdr_un_vote_{t}_d", de[0] + RULE[c][0], de[1] + RULE[c][1])
    live, wait = f"[?global.current_{c}_vote_nation.GetNameWithFlag]", "[?v.GetNameWithFlag]"
    m.loc(f"un_{c}_vote_on_{t}", *(x.format(live) for x in sh))
    m.loc(f"un_{c}_vote_track_{t}", *(("\\n" if c == "sc" else "") + x.format(wait) for x in sh))


def ai(c, w):
    a, v = f"event_target:mdr_un_{c}a", f"event_target:mdr_un_{c}v"
    ofa = lambda s: f"has_opinion = {{ target = {a} value {s} }}"
    ofv = lambda s: f"has_opinion = {{ target = {v} value {s} }}"
    mods = {"yes": (9, [f"add = 40 mdr_un_{c}_friendly = no {ofa('< -20')}", f"add = 25 mdr_un_{c}_friendly = no {ofa('< 0')}", f"add = 61 mdr_un_{c}_friendly = yes", "add = 14 " + (cur("ga", 47) if c == "ga" else cur("sc", 33)), f"add = 30 {ofv('> 20')}", f"add = 150 is_in_faction_with = {v}", f"add = 23 has_government = democratic {v} = {{ has_government = democratic }}",
                        f"factor = 0.1 mdr_un_{c}_friendly = no {ofa('> 40')}", f"factor = 0.02 mdr_un_{c}_friendly = no OR = {{ is_in_faction_with = {a} is_subject_of = {a} }}", f"factor = 0.2 mdr_un_{c}_friendly = no mdr_un_{c}_owes = yes"]),
            "no": (3, [f"add = 60 mdr_un_{c}_friendly = no {ofa('> 20')}", f"add = 100 mdr_un_{c}_friendly = no {ofa('> 40')}", f"add = 300 mdr_un_{c}_friendly = no OR = {{ is_in_faction_with = {a} is_subject_of = {a} }}", f"add = 80 mdr_un_{c}_friendly = no mdr_un_{c}_owes = yes", f"factor = 0.1 is_in_faction_with = {v}"]),
            "abs": (17, [f"add = 21 {ofa('> -20')} {ofa('< 20')}", "add = 11 has_war = yes", f"factor = 0.3 mdr_un_{c}_friendly = yes", f"factor = 0.2 OR = {{ is_in_faction_with = {a} is_in_faction_with = {v} }}"])}
    base, ms = mods[w]
    other = " ".join(f"mdr_un_{c}_sure_{x} = yes" for x in ("yes", "no", "abs") if x != w)
    return f"base = {base} " + " ".join(f"modifier = {{ {x} }}" for x in ms) + f" modifier = {{ factor = 0 OR = {{ {other} }} }} modifier = {{ add = 100000 mdr_un_{c}_sure_{w} = yes }}"


m.ev(1, hidden=True, imm="mdr_un_ga_begin = yes", comment="Start of a General Assembly vote (scope: its subject).")
m.ev(2, hidden=True, imm="mdr_un_sc_begin = yes", comment="Start of a Security Council vote (scope: its subject).")
TT = {"yes": (f"{ACC} lo va a recordar; {VIC} también, para bien.", f"{ACC} will remember it; so will {VIC}, in a good way."),
      "no": (f"{ACC} lo va a agradecer; {VIC} no.", f"{ACC} will be grateful; {VIC} will not.")}
for c, n in (("ga", 3), ("sc", 4)):
    d = CH[c]
    tl = " ".join(f"title = {{ text = mdr_un_vote_{t}_t trigger = {{ {cur(c, t)} }} }} desc = {{ text = mdr_un_vote_{t}_d trigger = {{ {cur(c, t)} }} }}" for t in d["types"])
    for k, x in TT.items():
        m.loc(f"mdr_un_{c}_{k}_tt", *(s.format(c, c) if s.count("{}") == 2 else s for s in x))
    if c == "sc":
        m.loc("mdr_un_friend_yes_tt", f"{VIC.format('sc')} lo va a recordar, para bien.", f"{VIC.format('sc')} will remember it, in a good way.")
        m.loc("mdr_un_friend_no_tt", f"{VIC.format('sc')} lo va a recordar.", f"{VIC.format('sc')} will remember it.")
    tip = lambda k: (f"if = {{ limit = {{ mdr_un_sc_friendly = yes }} custom_effect_tooltip = mdr_un_friend_{k}_tt }} else = {{ custom_effect_tooltip = mdr_un_sc_{k}_tt }}" if c == "sc" else f"custom_effect_tooltip = mdr_un_ga_{k}_tt")
    P5 = "is_in_array = { global.p5_sc_members = THIS }"
    m.loc(f"mdr_un.{n}.a", "Abstenerse.", "Abstain.")
    m.loc(f"mdr_un.{n}.b", "Votar a favor.", "Vote in favour.")
    m.loc(f"mdr_un.{n}.c", "Votar en contra.", "Vote against.")
    nos = [("c", f"trigger = {{ NOT = {{ {P5} }} }}"), ("e", f"trigger = {{ {P5} }}")] if c == "sc" else [("c", "")]
    if c == "sc":
        m.loc(f"mdr_un.{n}.e", "Vetar.", "Veto.")
        m.loc("mdr_un_veto_tt", "La resolución no pasa, aunque todos los demás voten a favor. Nuestra imagen lo paga unos meses.", "The resolution fails even if everyone else votes for it. Our image pays for it for a few months.")
    body = f"country_event = {{ id = mdr_un.{n} is_triggered_only = yes {tl} picture = {'GFX_UN_gen_assembly' if c == 'ga' else 'GFX_UN_emergency_meeting'} timeout_days = 4 "
    m.used |= {"GFX_UN_gen_assembly", "GFX_UN_emergency_meeting"}
    body += f"option = {{ name = mdr_un.{n}.a hidden_effect = {{ mdr_un_{c}_cast_abstain = yes }} ai_chance = {{ {ai(c, 'abs')} }} }} "
    body += f"option = {{ name = mdr_un.{n}.b {tip("yes")} hidden_effect = {{ mdr_un_{c}_cast_yes = yes }} ai_chance = {{ {ai(c, 'yes')} }} }} "
    for k, tr in nos:
        body += f"option = {{ name = mdr_un.{n}.{k} {tr} {tip("no")} {'custom_effect_tooltip = mdr_un_veto_tt' if k == 'e' else ''} hidden_effect = {{ mdr_un_{c}_cast_no = yes }} ai_chance = {{ {ai(c, 'no')} }} }} "
    m.events.append(f"# The vote itself. The accused is mdr_un_{c}a, the victim or sponsor mdr_un_{c}v.\n" + fmt(body + "}"))

REP = [(1, "La resolución que pedimos fue aprobada. El acusado ya sabe quién la llevó a la mesa.", "The resolution we asked for has passed. The accused already knows who brought it to the table."),
       (2, "Un miembro permanente vetó la resolución que pedimos. Queda la condena de siempre, o arreglarnos solos.", "A permanent member vetoed the resolution we asked for. What is left is the usual condemnation, or managing on our own."),
       (3, "Nadie vetó, pero la resolución que pedimos no juntó los votos. Varios embajadores miraron el techo.", "Nobody vetoed, but the resolution we asked for did not gather the votes. Several ambassadors looked at the ceiling."),
       (4, "El caso que llevamos al Consejo se cerró antes de votar: ya no había guerra que frenar o país al que acusar.", "The case we took to the Council was closed before the vote: there was no longer a war to stop or a country to accuse."),
       (5, "El Consejo ya tiene otra resolución pendiente sobre el mismo asunto y no toma la nuestra. Recuperamos el poder político gastado.", "The Council already has another resolution pending on the same matter and will not take ours. We recover the political power we spent.")]
m.ev(5, ("Respuesta del Consejo de Seguridad", "The Security Council Answers"), [(f"check_variable = {{ mdr_un_reply = {n} }}", es, en) for n, es, en in REP],
     [O(("Entendido.", "Understood."), ai="base = 1")], "GFX_UN_emergency_meeting", comment="Every power that took a war or a nuclear program to the Council gets an answer.")

m.ev(6, hidden=True, imm="mdr_un_condemn_start = yes", comment="An offensive war, 23 days later: does the Assembly take it up? (scope: the aggressor)")
CNT = "\\n\\n" + "A favor, [?global.mdr_un_ga_y|0]. En contra, [?global.mdr_un_ga_n|0]. Abstenciones, [?global.mdr_un_ga_z|0]."
CNTE = "\\n\\n" + "In favour, [?global.mdr_un_ga_y|0]. Against, [?global.mdr_un_ga_n|0]. Abstentions, [?global.mdr_un_ga_z|0]."
m.ev(7, ("La Asamblea votó sobre nosotros", "The Assembly Voted on Us"),
     [("check_variable = { mdr_un_told = 1 }", f"La Asamblea nos condenó por lo que hacemos contra {VIC.format('ga')}. Nadie nos obliga a parar, pero desde hoy es más fácil que nos corten SWIFT o la tecnología, y otros países pueden mandarle armas.{CNT}",
       f"The Assembly condemned us for what we are doing to {VIC.format('ga')}. Nobody forces us to stop, but from today we are more likely to lose SWIFT or technology, and other countries may send it weapons.{CNTE}"),
      ("check_variable = { mdr_un_told = 2 }", f"El texto a favor de {VIC.format('ga')} no llegó a los dos tercios. Nuestro embajador salió sonriendo, y rápido.{CNT}",
       f"The text in favour of {VIC.format('ga')} fell short of two thirds. Our ambassador left smiling, and quickly.{CNTE}")],
     [O(("Que voten lo que quieran.", "Let them vote as they please."), ai="base = 1")], "GFX_UN_gen_assembly", comment="Only a player that is accused.")
m.ev(8, ("Se levantan las sanciones", "The Sanctions Are Lifted"), ("El Consejo de Seguridad dio por terminado el régimen de sanciones. El primer barco con seguro internacional ya pidió entrar a puerto.", "The Security Council has ended the sanctions regime. The first ship with international insurance has already asked to enter port."),
     [O(("Volver a vender.", "Back to selling."), ai="base = 1")], "GFX_UN_emergency_meeting", comment="Only a player, when the sanctions over a war end.")

# ---- news
def cnt(c): return ((f"A favor, [?global.mdr_un_{c}_y|0]. En contra, [?global.mdr_un_{c}_n|0]. Abstenciones, [?global.mdr_un_{c}_z|0]. "),
                    (f"In favour, [?global.mdr_un_{c}_y|0]. Against, [?global.mdr_un_{c}_n|0]. Abstentions, [?global.mdr_un_{c}_z|0]. "))
NEWS = {
    410: (("La Haya tendrá que contestar", "The Hague Will Have to Answer"), ("La Asamblea manda la pregunta sobre Kosovo a la Corte. En Belgrado lo festejan como un gol; en Pristina dicen que los jueces no hacen países.", "The Assembly sends the question about Kosovo to the Court. Belgrade celebrates it like a goal; Pristina says judges do not make countries.")),
    411: (("Sin pregunta para La Haya", "No Question for The Hague"), ("La Asamblea no quiso preguntarle a la Corte por Kosovo. El embajador serbio guardó el discurso que tenía preparado.", "The Assembly did not want to ask the Court about Kosovo. The Serbian ambassador put away the speech he had prepared.")),
    420: (("Palestina, Estado observador", "Palestine, Observer State"), ("La sala aplaude de pie y alguien despliega una bandera entre las bancas. En Ramala se baila en la calle. Israel anuncia tres mil viviendas nuevas en los asentamientos.", "The hall gives a standing ovation and someone unfolds a flag between the seats. People dance in the streets of Ramallah. Israel announces three thousand new homes in the settlements.")),
    421: (("Palestina se queda sin silla", "No Chair for Palestine"), ("El pedido palestino no llegó a los dos tercios. Su delegación sigue donde estaba, al fondo y sin cartel de Estado.", "The Palestinian request fell short of two thirds. Its delegation stays where it was, at the back and without the nameplate of a State.")),
    430: (("El mapa de la ONU no cambia", "The UN Map Does Not Change"), ("Para la Asamblea, el referendo de Crimea no vale. Moscú contesta que hubo presiones y amenazas para juntar esos votos.", "For the Assembly, the Crimean referendum is void. Moscow answers that pressure and threats were used to gather those votes.")),
    431: (("Crimea divide a la Asamblea", "Crimea Divides the Assembly"), ("El texto en defensa de Ucrania no juntó los votos. Rusia lo cuenta como una victoria.", "The text in defence of Ukraine did not gather the votes. Russia counts it as a victory.")),
    440: (("La Asamblea condena la invasión", "The Assembly Condemns the Invasion"), ("Cuando aparece el tablero, la sala se levanta y aplaude. El embajador ruso junta sus papeles. A la misma hora siguen cayendo misiles sobre Járkov.", "When the board lights up, the hall stands and applauds. The Russian ambassador gathers his papers. At that same hour, missiles keep falling on Kharkiv.")),
    441: (("La condena no pasa", "The Condemnation Fails"), ("La Asamblea no llegó a los dos tercios para condenar la invasión de Ucrania. En Kiev nadie lo puede creer.", "The Assembly fell short of the two thirds needed to condemn the invasion of Ukraine. In Kyiv nobody can believe it.")),
    450: (("Cuatro anexiones sin valor", "Four Void Annexations"), ("La Asamblea declara nulos los referendos rusos y pide que nadie reconozca el mapa nuevo.", "The Assembly declares the Russian referendums void and asks that nobody recognise the new map.")),
    451: (("El mapa nuevo no se condena", "The New Map Goes Uncondemned"), ("No hubo dos tercios para rechazar la anexión de las cuatro regiones ucranianas.", "There were not two thirds to reject the annexation of the four Ukrainian regions.")),
    460: (("La Asamblea pide una tregua", "The Assembly Calls for a Truce"), ("La Asamblea pide parar los combates en Gaza y dejar entrar ayuda. El embajador israelí dice que es un día que vivirá en la infamia. Esa noche el Ejército amplía la ofensiva.", "The Assembly calls for the fighting in Gaza to stop and for aid to be let in. The Israeli ambassador says it is a day that will go down in infamy. That night the Army expands its offensive.")),
    461: (("Sin acuerdo por Gaza", "No Agreement on Gaza"), ("El pedido de tregua no llegó a los dos tercios. Los camiones siguen parados del lado egipcio.", "The call for a truce fell short of two thirds. The trucks are still waiting on the Egyptian side.")),
    470: (("La ONU condena una invasión", "The UN Condemns an Invasion"), (f"La Asamblea condena a {ACC.format('ga')} por invadir a {VIC.format('ga')} y pide que retire sus tropas.", f"The Assembly condemns {ACC.format('ga')} for invading {VIC.format('ga')} and asks it to withdraw its troops.")),
    471: (("La invasión no se condena", "The Invasion Goes Uncondemned"), (f"La Asamblea no juntó los dos tercios para condenar a {ACC.format('ga')} por invadir a {VIC.format('ga')}.", f"The Assembly did not gather the two thirds needed to condemn {ACC.format('ga')} for invading {VIC.format('ga')}.")),
    370: (("El Consejo respalda el acuerdo nuclear", "The Council Endorses the Nuclear Deal"), (f"Se levantan las sanciones de la ONU a {VIC.format('sc')}. En Teherán tocan bocina toda la noche; en Jerusalén hablan de un error histórico.", f"The UN sanctions on {VIC.format('sc')} are lifted. In Tehran they honk their horns all night; in Jerusalem they call it a historic mistake.")),
    **{n: ((f"Cascos azules en camino", "Blue Helmets on the Way"), (f"El Consejo de Seguridad manda una misión de paz a {VIC.format('sc')}. Faltan soldados, helicópteros y agua: los países que quieran aportar un batallón pueden ofrecerse.", f"The Security Council sends a peace mission to {VIC.format('sc')}. It is short of soldiers, helicopters and water: countries willing to contribute a battalion can come forward.")) for n in (510, 520, 530, 540)},
    313: (("Veto en el Consejo de Seguridad", "Veto in the Security Council"), (f"[mdr_un_vetoer.GetNameDefCap] vetó la resolución a favor de {VIC.format('sc')}.", f"[mdr_un_vetoer.GetNameDefCap] vetoed the resolution in favour of {VIC.format('sc')}.")),
    314: (("El Consejo no junta los votos", "The Council Falls Short"), (f"La resolución a favor de {VIC.format('sc')} no juntó los votos.", f"The resolution in favour of {VIC.format('sc')} did not gather the votes.")),
    310: (("El Consejo de Seguridad aprueba", "The Security Council Approves"), (f"La resolución contra {ACC.format('sc')} salió sin vetos. Esta vez, lo que dice el papel obliga.", f"The resolution against {ACC.format('sc')} passed without a veto. This time, what the paper says is binding.")),
    311: (("Veto en el Consejo de Seguridad", "Veto in the Security Council"), (f"[mdr_un_vetoer.GetNameDefCap] levantó la mano y la resolución contra {ACC.format('sc')} se terminó ahí. No importa cuántos votaron a favor.", f"[mdr_un_vetoer.GetNameDefCap] raised a hand and the resolution against {ACC.format('sc')} ended there. It does not matter how many voted in favour.")),
    312: (("El Consejo no junta los votos", "The Council Falls Short"), (f"Nadie vetó la resolución contra {ACC.format('sc')}. Simplemente faltaron votos.", f"Nobody vetoed the resolution against {ACC.format('sc')}. There were just not enough votes.")),
}
for n, (ti, de) in NEWS.items():
    c = "sc" if n < 400 or n > 500 else "ga"
    x = cnt(c)
    m.ev(n, ti, (de[0] + "\\n\\n" + x[0].strip(), de[1] + "\\n\\n" + x[1].strip()), [O(("Tomamos nota.", "Noted."), ai="base = 1")],
         "GFX_UN_event_global_2" if c == "sc" else "GFX_UN_event_global_1" if n % 10 else "GFX_UN_event_global", news=True)
m.write_events("mdr_un_events")

# ================================================================ decisions
m.write("common/decisions/categories/mdr_un_categories.txt", "mdr_un_category = { icon = GFX_decision_category_generic_foreign_policy priority = 139 }")
m.loc("mdr_un_category", "Naciones Unidas", "United Nations")
m.loc("mdr_un_category_desc", "Lo que podemos hacer después de una votación: aportar tropas a una misión de paz, armar a un país invadido o abrir las plantas a los inspectores.", "What we can do after a vote: contribute troops to a peace mission, arm an invaded country or open our plants to the inspectors.")
D2 = ("mdr_un_send_arms", "Mandar armas a [From.GetNameDef]", "Send Weapons to [From.GetNameDef]", "La Asamblea condenó la invasión. Le mandamos 1.700 fusiles de nuestro depósito.", "The Assembly condemned the invasion. We send it 1,700 rifles from our stockpile.")
D3 = ("mdr_un_send_helmets", "Un batallón para [From.GetNameDef]", "A Battalion for [From.GetNameDef]", "1.130 soldados nuestros se ponen el casco azul por dos años. Ganamos prestigio e influencia, y el país gana algo de calma. Vuelven al terminar.", "1,130 of our soldiers put on the blue helmet for two years. We gain prestige and influence, and the country gains some calm. They come home at the end.")
D4 = ("mdr_un_inspectors", "Abrir las plantas a los inspectores", "Open the Plants to the Inspectors", "En noventa días los inspectores ponen sellos y cámaras, y el Consejo levanta las sanciones por el programa nuclear. Nos obliga por cinco años.", "In ninety days the inspectors fit seals and cameras, and the Council lifts the sanctions over the nuclear program. It binds us for five years.")
m.loc("mdr_un_full_tt", "La misión todavía busca batallones (6 como máximo).", "The mission is still looking for battalions (6 at most).")
m.loc("mdr_un_ammo_tt", "Por las sanciones de la ONU compramos a través de intermediarios: §Rllega un 27% menos§!.", "Because of the UN sanctions we buy through middlemen: §R27% less arrives§!.")
for k, es, en, des, den in (D2, D3, D4):
    m.loc(k, es, en)
    m.loc(k + "_desc", des, den)
GIVERS = "BAN PAK RAJ NEP RWA ETH GAH SEN TOG CHA NIG CHI IND EGY JOR MOR URG GER HOL SWE NRY IRE".split()
m.write("common/decisions/mdr_un_decisions.txt", f"""mdr_un_category = {{
    # Victims of a condemned invasion (global.mdr_un_victims): the list is empty almost always.
    mdr_un_send_arms = {{
        icon = GFX_decision_generic_army_support cost = 25 fire_only_once = no days_re_enable = 60
        target_array = global.mdr_un_victims
        target_root_trigger = {{ check_variable = {{ global.mdr_un_victims^num > 0 }} is_subject = no }}
        target_trigger = {{ FROM = {{ exists = yes has_war = yes }} NOT = {{ tag = FROM }} NOT = {{ has_war_with = FROM }} NOT = {{ has_country_flag = mdr_un_armed@FROM }} }}
        available = {{ has_equipment = {{ infantry_weapons_type > 1699 }} NOT = {{ has_idea = mdr_arm_banned }} }}
        complete_effect = {{
            log = "[GetDateText]: [Root.GetName]: Decision mdr_un_send_arms on [From.GetName]"
            set_country_flag = {{ flag = mdr_un_armed@FROM days = 210 value = 1 }}
            send_equipment = {{ type = infantry_weapons_type amount = 1700 target = FROM }}
            FROM = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_un_armed_us }} }}
        }}
        ai_will_do = {{ base = 0
            modifier = {{ add = 4 has_opinion = {{ target = FROM value > 25 }} }}
            modifier = {{ add = 9 is_in_faction_with = FROM }}
            modifier = {{ add = 2 is_in_array = {{ global.p5_sc_members = THIS }} has_opinion = {{ target = FROM value > 0 }} }}
            modifier = {{ factor = 0 NOT = {{ has_equipment = {{ infantry_weapons_type > 9300 }} }} }}
            modifier = {{ factor = 0 has_war = yes NOT = {{ is_in_faction_with = FROM }} }}
            modifier = {{ factor = 0 FROM = {{ any_enemy_country = {{ is_in_faction_with = ROOT }} }} }}
        }}
    }}
    # Hosts of a peace mission (global.mdr_un_missions).
    mdr_un_send_helmets = {{
        icon = GFX_decision_un_flag cost = 25 fire_only_once = no days_remove = 730
        target_array = global.mdr_un_missions
        target_root_trigger = {{ check_variable = {{ global.mdr_un_missions^num > 0 }} is_subject = no }}
        target_trigger = {{ FROM = {{ exists = yes has_idea = mdr_un_helmets }} NOT = {{ tag = FROM }} NOT = {{ has_war_with = FROM }} }}
        available = {{ has_manpower > 1130 has_war = no NOT = {{ has_idea = mdr_un_contributor }} custom_trigger_tooltip = {{ tooltip = mdr_un_full_tt FROM = {{ NOT = {{ check_variable = {{ mdr_un_battalions > 5 }} }} }} }} }}
        complete_effect = {{
            log = "[GetDateText]: [Root.GetName]: Decision mdr_un_send_helmets on [From.GetName]"
            add_manpower = -1130 add_timed_idea = {{ idea = mdr_un_contributor days = 730 }}
            FROM = {{ add_to_variable = {{ mdr_un_battalions = 1 }} add_stability = 0.007 add_opinion_modifier = {{ target = ROOT modifier = mdr_un_sent_helmets }} }}
            set_temp_variable = {{ percent_change = 2.3 }} set_temp_variable = {{ tag_index = ROOT.id }} set_temp_variable = {{ influence_target = FROM.id }} change_influence_percentage = yes
        }}
        remove_effect = {{ add_manpower = 1100 army_experience = 7 }}
        ai_will_do = {{ base = 1
            modifier = {{ add = 9 OR = {{ {' '.join('original_tag = ' + x for x in GIVERS)} }} }}
            modifier = {{ add = 4 is_neighbor_of = FROM }}
            modifier = {{ factor = 0 NOT = {{ has_manpower > 23000 }} }}
            modifier = {{ factor = 0 has_stability < 0.31 }}
        }}
    }}
    mdr_un_inspectors = {{
        icon = GFX_decision_generic_nuclear cost = 75 fire_only_once = no days_remove = 90
        visible = {{ mdr_un_nuclear = yes }}
        complete_effect = {{ log = "[GetDateText]: [Root.GetName]: Decision mdr_un_inspectors" add_stability = -0.03 add_war_support = -0.04 }}
        remove_effect = {{
            if = {{ limit = {{ has_idea = mdr_un_nuclear_1 }} remove_ideas = mdr_un_nuclear_1 }} if = {{ limit = {{ has_idea = mdr_un_nuclear_2 }} remove_ideas = mdr_un_nuclear_2 }}
            if = {{ limit = {{ has_idea = mdr_ult_inspections }} remove_ideas = mdr_ult_inspections }} add_timed_idea = {{ idea = mdr_ult_inspections days = 1825 }}
            mdr_un_sanctions_check = yes
        }}
        # Iran and North Korea never did it this way: Iran waits for its deal.
        ai_will_do = {{ base = 3
            modifier = {{ factor = 0 OR = {{ original_tag = PER original_tag = NKO }} {HIST} }}
            modifier = {{ factor = 4 OR = {{ has_stability < 0.37 has_government = democratic }} }}
            modifier = {{ factor = 0.2 has_war = yes }}
        }}
    }}
}}""")

# ================================================================ automatic diagnosis (2000 start, diagnostic rule)
DAY = "global.mdr_diag_days"
at = lambda d, b: f"if = {{ limit = {{ check_variable = {{ {DAY} = {d} }} }} {b} }}\n"
span = lambda a, b, cond, x: f"if = {{ limit = {{ check_variable = {{ {DAY} > {a - 1} }} check_variable = {{ {DAY} < {b + 1} }} {cond} }} {x} }}\n"
test = lambda cond, s: f'if = {{ limit = {{ {cond} }} log = "MDR DIAG OK ONU: {s} [GetDateText]" }} else = {{ add_to_variable = {{ global.mdr_un_dg_bad = 1 }} log = "MDR DIAG FALLA ONU: {s} [GetDateText]" }}\n'
go = lambda c, force, t, s, name: (f'if = {{ limit = {{ country_exists = SOV country_exists = UKR country_exists = {s} }} log = "MDR DIAG PRUEBA ONU: {name} [GetDateText]" set_variable = {{ global.mdr_un_force_{c} = {force} }} set_variable = {{ global.mdr_un_force_{c}_t = {t} }} '
    f"set_variable = {{ global.mdr_un_last_{c} = 0 }} set_temp_variable = {{ mdr_un_t = {t} }} set_temp_variable = {{ mdr_un_s = {s}.id }} mdr_un_open_{c} = yes }}")
off = lambda c: f"set_variable = {{ global.mdr_un_force_{c} = 0 }} "
is_ = lambda c, r: f"check_variable = {{ global.mdr_un_last_{c} = {r} }}"
shut = lambda c: f"NOT = {{ mdr_un_{c}_ours = yes }} NOT = {{ mdr_un_{c}_waiting = yes }}"
clean = lambda c: f"OR = {{ has_global_flag = {CH[c]['flag']} NOT = {{ any_country = {{ has_country_flag = {CH[c]['hold']} }} }} }}"
live = lambda t, s: f"has_global_flag = current_ongoing_ga_vote {cur('ga', t)} check_variable = {{ global.current_ga_vote_nation = {s}.id }}"
strip = "every_country = { limit = { has_country_flag = has_ga_mission } clr_country_flag = has_ga_mission remove_mission = UN_GA_voting_mission }"
D = at(12, go("ga", 1, 45, "UKR", "Asamblea, todos a favor"))
D += at(26, test(is_("ga", 1), "la votacion con todos a favor se aprobo") + test(f"SOV = {{ has_idea = {COND} }}", "el condenado tiene su espiritu") + test(shut("ga"), "no quedo nada en la fila de la Asamblea") + test(clean("ga"), "ningun pais quedo con el encargo de la Asamblea") + off("ga"))
D += at(27, go("ga", 2, 46, "ISR", "Asamblea, todos en contra"))
D += at(41, test(is_("ga", 2), "la votacion con todos en contra se rechazo") + test(shut("ga"), "la Asamblea quedo libre despues del rechazo") + off("ga"))
D += at(42, go("sc", 3, 32, "UKR", "Consejo, todos a favor y Rusia veta"))
D += at(56, test(is_("sc", 3), "el veto ruso freno la resolucion") + test("NOT = { SOV = { has_dynamic_modifier = { modifier = united_nations_security_council_sanctions } } }", "el veto no dejo sanciones")
        + test("NOT = { has_global_flag = sc_action_againstUKR } NOT = { has_global_flag = security_council_veto }", "el veto no dejo marcas") + test(shut("sc"), "el Consejo quedo libre") + test(clean("sc"), "ningun pais quedo con el encargo del Consejo") + off("sc"))
D += at(57, go("ga", 1, 44, "NAU", "el pais del voto desaparece a mitad de la votacion"))
D += span(58, 69, f"NOT = {{ has_global_flag = mdr_un_dg_gone }} country_exists = NAU country_exists = AST {live(44, 'NAU')}",
          f"set_global_flag = mdr_un_dg_gone {strip} NAU = {{ set_country_flag = has_ga_mission activate_mission = UN_GA_voting_mission }} AST = {{ annex_country = {{ target = NAU transfer_troops = no }} }}")
D += at(70, test("has_global_flag = mdr_un_dg_gone " + is_("ga", 4), "la votacion se cancelo al desaparecer Nauru, que ademas tenia el encargo") + test(shut("ga"), "la fila siguio viva") + test(clean("ga"), "el encargo no quedo suelto") + off("ga"))
D += at(71, go("ga", 1, 41, "SER", "votacion trabada: se le quita el encargo a quien la cierra"))
D += span(72, 84, f"NOT = {{ has_global_flag = mdr_un_dg_stuck }} {live(41, 'SER')}", f"set_global_flag = mdr_un_dg_stuck {strip}")
D += at(100, test("has_global_flag = mdr_un_dg_stuck " + is_("ga", 1) + " " + shut("ga"), "la votacion trabada se cerro sola") + off("ga"))
# Council, days 57 to 122: blue helmets, a nuclear sanction that our systems must notice, the deal that lifts it, and a real petition.
D += at(57, go("sc", 1, 53, "MAL", "cascos azules para Mali"))
D += at(70, test(is_("sc", 1) + " MAL = { has_idea = mdr_un_helmets }", "la mision de paz se aprobo y Mali la tiene") + test("is_in_array = { global.mdr_un_missions = MAL }", "otros paises pueden aportar tropas") + off("sc"))
D += at(71, go("sc", 1, 35, "PER", "sanciones nucleares a Iran"))
D += at(85, test(is_("sc", 1) + " PER = { mdr_un_nuclear = yes }", "Iran tiene la sancion aprobada") + test("PER = { mdr_is_under_western_sanctions = yes }", "multinacionales, reservas, SWIFT y barcos reconocen la sancion")
        + test("PER = { OR = { has_idea = mdr_un_trade_cost mdr_un_already_pays = yes } }", "el costo de exportar esta puesto una sola vez") + off("sc"))
D += at(86, go("sc", 1, 37, "PER", "el Consejo respalda el acuerdo nuclear"))
D += at(100, test(is_("sc", 1) + " PER = { mdr_is_under_un_sanctions = no NOT = { has_idea = mdr_un_trade_cost } }", "el acuerdo levanto las sanciones y su costo") + off("sc"))
D += at(101, f"if = {{ limit = {{ country_exists = LBA country_exists = TUN }} TUN = {{ set_variable = {{ mdr_un_gacc = LBA.id }} }} }} " + go("ga", 1, 47, "TUN", "condena generica por una invasion"))
D += at(104, 'if = { limit = { country_exists = SYR } log = "MDR DIAG PRUEBA ONU: Estados Unidos lleva un programa nuclear al Consejo [GetDateText]" set_variable = { mdr_ult_agg = SYR.id } set_temp_variable = { mdr_un_s = SYR.id } mdr_un_petition = yes }')
D += at(122, test("check_variable = { mdr_un_pet^num < 1 } check_variable = { mdr_un_reply > 0 }", "la potencia que llevo el caso recibio su respuesta")
        + test(is_("ga", 1) + " LBA = { mdr_un_is_condemned = yes }", "el invasor quedo condenado") + off("ga"))
D += at(123, 'log = "MDR DIAG PRUEBA ONU: vuelven las votaciones comunes de Millennium Dawn [GetDateText]" clr_global_flag = un_ga_vote_cooldown clr_global_flag = un_sc_vote_cooldown '
        "set_temp_variable = { ga_new_vote_type = 12 } set_temp_variable = { ga_new_vote_nation = USA.id } update_ga_vote = yes "
        "if = { limit = { country_exists = SRI NOT = { has_global_flag = sc_action_againstSRI } } SRI = { set_global_flag = sc_action_against@THIS } set_temp_variable = { sc_new_vote_type = 3 } set_temp_variable = { sc_new_vote_nation = SRI.id } update_sc_vote = yes }")
for c, d in CH.items():
    D += span(123, 145, f"has_global_flag = {d['flag']} NOT = {{ mdr_un_{c}_ours = yes }}", f"set_global_flag = mdr_un_dg_md_{c}")
    D += span(124, 146, f"has_global_flag = mdr_un_dg_md_{c} NOT = {{ has_global_flag = {d['flag']} }}", f"set_global_flag = mdr_un_dg_md_{c}_end")
D += at(146, test("has_global_flag = mdr_un_dg_md_ga_end", "una votacion comun de la Asamblea salio y se cerro") + test("has_global_flag = mdr_un_dg_md_sc_end", "una votacion comun del Consejo salio y se cerro")
        + 'if = { limit = { check_variable = { global.mdr_un_dg_bad < 1 } } log = "MDR DIAG ONU FIN: 0 fallas [GetDateText]" } else = { log = "MDR DIAG ONU FIN: [?global.mdr_un_dg_bad|0] fallas [GetDateText]" }')
m.write("common/scripted_effects/mdr_diag_onu.txt", f"mdr_diag_onu_daily = {{ {D} }}", "# Days 12 to 146 of the 2000 start, only with the diagnostic rule: before the trees (day 163) and the wars (day 237). Scope: the United States.\n")
m.write("common/on_actions/mdr_un_on_actions.txt", f"on_actions = {{ on_daily_USA = {{ effect = {{ mdr_un_calendar = yes if = {{ limit = {{ mdr_diag_on = yes NOT = {{ {START20} }} check_variable = {{ {DAY} > 11 }} check_variable = {{ {DAY} < 147 }} }} mdr_diag_onu_daily = yes }} }} }} }}")
m.check_sprites()
m.write_loc("mdr_un")
print(f"{len(CASES)} votaciones con fecha, {len(m.events)} eventos, {len(m.es)} textos")
