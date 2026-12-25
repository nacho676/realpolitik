"""Russia's power struggle (Realpolitik): security services, Army and oligarchs. Millennium Dawn's Russian tree is not touched.

Writes: common/decisions/mdr_kremlin_decisions.txt, common/scripted_effects/mdr_kremlin.txt, common/dynamic_modifiers/mdr_kremlin_modifiers.txt,
common/ideas/mdr_kremlin_ideas.txt, common/scripted_localisation/mdr_kremlin_loc.txt, events/mdr_kremlin_events.txt and the texts.
Loyalty of each faction (mdr_kr_l_sil, _arm, _oli: 0 to 100) and weight (mdr_kr_w_*, together 100). Favouring one adds loyalty and weight
to it and takes them from the others. Low loyalty brings leaks, purges and flight; low loyalty with a lot of weight, a coup attempt.
Moves are also passed on to Millennium Dawn's internal factions (oligarchs, the military, intelligence community) when Russia has them.
Run from the mod folder:  python herramientas/make_kremlin.py
"""
from mdr_gen import HIST, O, Mod, influence, money, story

m = Mod("mdr_kr", "make_kremlin.py")
FAC = {"sil": ("servicios de seguridad", "security services", "change_intelligence_community_opinion"),
       "arm": ("Ejército", "Army", "change_the_military_opinion"),
       "oli": ("oligarcas", "oligarchs", "change_oligarchs_opinion")}


def mv(**k):
    """Loyalty and weight moves: mv(sil=(11, 5), oli=(-6, -3))."""
    out = ""
    for f, (l, w) in k.items():
        out += f"set_temp_variable = {{ mdr_kr_dl = {l} }} set_temp_variable = {{ mdr_kr_dw = {w} }} mdr_kr_move_{f} = yes "
    return out


def tip(**k):
    es, en = [], []
    for f, (l, w) in k.items():
        c = "G" if l > 0 else "R"
        es.append(f"{FAC[f][0].capitalize()}: lealtad §{c}{l:+d}§!, peso {w:+d}")
        en.append(f"{FAC[f][1].capitalize()}: loyalty §{c}{l:+d}§!, weight {w:+d}")
    return "\\n".join(es), "\\n".join(en)


N_TIP = [0]


def M(**k):
    """Visible line with the moves plus the hidden effect."""
    N_TIP[0] += 1
    key = f"mdr_kr_tip_{N_TIP[0]}"
    m.loc(key, *tip(**k))
    return f"custom_effect_tooltip = {key} hidden_effect = {{ {mv(**k)} mdr_kr_refresh = yes }}"


# ================================================================ effects
moves = ""
for f, (_e, _n, md) in FAC.items():
    others = [g for g in FAC if g != f]
    moves += f"""
    mdr_kr_move_{f} = {{
        add_to_variable = {{ mdr_kr_l_{f} = mdr_kr_dl }}
        clamp_variable = {{ var = mdr_kr_l_{f} min = 1 max = 99 }}
        add_to_variable = {{ mdr_kr_w_{f} = mdr_kr_dw }}
        clamp_variable = {{ var = mdr_kr_w_{f} min = 7 max = 79 }}
        set_temp_variable = {{ temp_opinion = mdr_kr_dl }}
        divide_temp_variable = {{ temp_opinion = 3 }}
        {md} = yes
    }}"""
eff = f"""
# Russia scope.
mdr_kr_start = {{
    if = {{ limit = {{ NOT = {{ has_country_flag = mdr_kr_on }} }}
        set_country_flag = mdr_kr_on
        set_variable = {{ mdr_kr_l_sil = 63 }} set_variable = {{ mdr_kr_w_sil = 29 }}
        set_variable = {{ mdr_kr_l_arm = 41 }} set_variable = {{ mdr_kr_w_arm = 27 }}
        set_variable = {{ mdr_kr_l_oli = 47 }} set_variable = {{ mdr_kr_w_oli = 44 }}
        add_dynamic_modifier = {{ modifier = mdr_kremlin_modifier }}
        mdr_kr_refresh = yes
    }}
}}
{moves}

# Weights always add up to 100; loyal and heavy factions give, resentful and heavy ones take away.
mdr_kr_refresh = {{
    set_temp_variable = {{ mdr_kr_t = mdr_kr_w_sil }} add_to_temp_variable = {{ mdr_kr_t = mdr_kr_w_arm }} add_to_temp_variable = {{ mdr_kr_t = mdr_kr_w_oli }}
    {" ".join(f"multiply_variable = {{ mdr_kr_w_{f} = 100 }} divide_variable = {{ mdr_kr_w_{f} = mdr_kr_t }}" for f in FAC)}
    {" ".join(f"set_temp_variable = {{ mdr_kr_e_{f} = mdr_kr_l_{f} }} subtract_from_temp_variable = {{ mdr_kr_e_{f} = 47 }} multiply_temp_variable = {{ mdr_kr_e_{f} = mdr_kr_w_{f} }} divide_temp_variable = {{ mdr_kr_e_{f} = 100 }}" for f in FAC)}
    set_variable = {{ mdr_kr_m_drift = mdr_kr_e_sil }} multiply_variable = {{ mdr_kr_m_drift = 0.009 }}
    set_variable = {{ mdr_kr_m_stab = mdr_kr_e_sil }} multiply_variable = {{ mdr_kr_m_stab = 0.0023 }}
    set_variable = {{ mdr_kr_m_org = mdr_kr_e_arm }} multiply_variable = {{ mdr_kr_m_org = 0.0043 }}
    set_variable = {{ mdr_kr_m_ws = mdr_kr_e_arm }} multiply_variable = {{ mdr_kr_m_ws = 0.0031 }}
    set_variable = {{ mdr_kr_m_tax = mdr_kr_e_oli }} multiply_variable = {{ mdr_kr_m_tax = 0.0033 }}
    set_variable = {{ mdr_kr_m_prod = mdr_kr_e_oli }} multiply_variable = {{ mdr_kr_m_prod = 0.0004 }}
    force_update_dynamic_modifier = yes
}}

# Loyalty of the strongest resentful faction decides the trouble of the month.
mdr_kr_monthly = {{
    mdr_kr_start = yes
    # Loyalty wears off when a faction weighs little; the Army wears off with a long war and comes back with money and peace.
    {" ".join(f"if = {{ limit = {{ check_variable = {{ mdr_kr_w_{f} < 23 }} }} subtract_from_variable = {{ mdr_kr_l_{f} = 0.61 }} }} else_if = {{ limit = {{ check_variable = {{ mdr_kr_l_{f} < 43 }} }} add_to_variable = {{ mdr_kr_l_{f} = 0.17 }} }}" for f in FAC)}
    if = {{ limit = {{ has_war = yes check_variable = {{ mdr_wex > 7 }} }} subtract_from_variable = {{ mdr_kr_l_arm = 0.47 }} }}
    if = {{ limit = {{ mdr_is_under_western_sanctions = yes }} subtract_from_variable = {{ mdr_kr_l_oli = 0.33 }} }}
    if = {{ limit = {{ has_country_flag = mdr_kr_pmc has_war = yes }} add_to_variable = {{ mdr_kr_pmc_n = 1 }} }}
    {" ".join(f"clamp_variable = {{ var = mdr_kr_l_{f} min = 1 max = 99 }}" for f in FAC)}
    mdr_kr_refresh = yes
    if = {{ limit = {{ NOT = {{ has_country_flag = mdr_kr_trouble_cd }} }}
        if = {{ limit = {{ OR = {{ {" ".join(f"AND = {{ check_variable = {{ mdr_kr_l_{f} < 13 }} check_variable = {{ mdr_kr_w_{f} > 36 }} }}" for f in FAC)} }} NOT = {{ has_country_flag = mdr_kr_coup_cd }} }}
            random = {{ chance = 23 set_country_flag = {{ flag = mdr_kr_coup_cd days = 1460 value = 1 }} set_country_flag = {{ flag = mdr_kr_trouble_cd days = 300 value = 1 }} country_event = {{ id = mdr_kr.24 }} }}
        }}
        else_if = {{ limit = {{ check_variable = {{ mdr_kr_l_oli < 27 }} }} random = {{ chance = 19 set_country_flag = {{ flag = mdr_kr_trouble_cd days = 240 value = 1 }} country_event = {{ id = mdr_kr.20 }} }} }}
        else_if = {{ limit = {{ check_variable = {{ mdr_kr_l_arm < 27 }} }} random = {{ chance = 19 set_country_flag = {{ flag = mdr_kr_trouble_cd days = 240 value = 1 }} country_event = {{ id = mdr_kr.21 }} }} }}
        else_if = {{ limit = {{ check_variable = {{ mdr_kr_l_sil < 27 }} }} random = {{ chance = 19 set_country_flag = {{ flag = mdr_kr_trouble_cd days = 240 value = 1 }} country_event = {{ id = mdr_kr.22 }} }} }}
    }}
    {story("mdr_kr_s_lunch", "2000.7.20", "2001.2.1", "", "country_event = { id = mdr_kr.1 }", 7)}
    {story("mdr_kr_s_yukos", "2003.10.20", "2004.6.1", "NOT = { has_country_flag = SOV_khodorkovsky_acquitted } check_variable = { mdr_kr_w_oli > 17 }", "country_event = { id = mdr_kr.2 }", 29)}
    {story("mdr_kr_s_tea", "2006.11.20", "2007.4.1", "country_exists = ENG check_variable = { mdr_kr_w_sil > 27 }", "country_event = { id = mdr_kr.5 }", 47)}
    {story("mdr_kr_s_hooks", "2007.10.5", "2008.3.1", "check_variable = { mdr_kr_w_sil > 31 }", "country_event = { id = mdr_kr.6 }", 47)}
    {story("mdr_kr_s_furniture", "2012.10.25", "2013.3.1", "", "country_event = { id = mdr_kr.7 }", 47)}
    if = {{ limit = {{ has_global_flag = mdr_kr_yukos_jailed NOT = {{ has_global_flag = mdr_kr_s_hague }} date > 2014.7.28 }} set_global_flag = mdr_kr_s_hague country_event = {{ id = mdr_kr.4 }} }}
    # The company's march needs a private army that has fought for at least 14 months. Historical: June 2023, if the war of 2022 is on.
    if = {{ limit = {{ has_country_flag = mdr_kr_pmc has_war = yes NOT = {{ has_country_flag = mdr_kr_marched }} NOT = {{ has_country_flag = wagner_rebellion }} }}
        if = {{ limit = {{ {HIST} date > 2023.5.1 check_variable = {{ mdr_kr_pmc_n > 9 }} }} set_country_flag = mdr_kr_marched country_event = {{ id = mdr_kr.9 }} }}
        else_if = {{ limit = {{ NOT = {{ {HIST} }} check_variable = {{ mdr_kr_pmc_n > 14 }} check_variable = {{ mdr_kr_l_arm < 57 }} }} random = {{ chance = 13 set_country_flag = mdr_kr_marched country_event = {{ id = mdr_kr.9 }} }} }}
    }}
}}

# A failed or beaten coup. The other two factions decide: input mdr_kr_help (0 to 200) is the loyalty they add up to.
mdr_kr_coup_roll = {{
    set_temp_variable = {{ mdr_kr_help = mdr_kr_l_sil }} add_to_temp_variable = {{ mdr_kr_help = mdr_kr_l_arm }} add_to_temp_variable = {{ mdr_kr_help = mdr_kr_l_oli }}
    set_temp_variable_to_random = {{ var = mdr_kr_dice min = 23 max = 117 }}
    if = {{ limit = {{ check_variable = {{ mdr_kr_help > mdr_kr_dice }} }} country_event = {{ id = mdr_kr.25 days = 2 }} }}
    else = {{ country_event = {{ id = mdr_kr.26 days = 2 }} }}
}}
# The most resentful faction loses its weight.
mdr_kr_punish = {{
    if = {{ limit = {{ check_variable = {{ mdr_kr_l_sil < mdr_kr_l_arm }} check_variable = {{ mdr_kr_l_sil < mdr_kr_l_oli }} }} {mv(sil=(17, -19), arm=(5, 7))} }}
    else_if = {{ limit = {{ check_variable = {{ mdr_kr_l_arm < mdr_kr_l_oli }} }} {mv(arm=(17, -17), sil=(5, 9))} }}
    else = {{ {mv(oli=(17, -21), sil=(5, 9))} }}
    mdr_kr_refresh = yes
}}
mdr_kr_surrender = {{
    if = {{ limit = {{ check_variable = {{ mdr_kr_l_sil < mdr_kr_l_arm }} check_variable = {{ mdr_kr_l_sil < mdr_kr_l_oli }} }} {mv(sil=(43, 17), oli=(-13, -9))} }}
    else_if = {{ limit = {{ check_variable = {{ mdr_kr_l_arm < mdr_kr_l_oli }} }} {mv(arm=(43, 19), oli=(-13, -9))} }}
    else = {{ {mv(oli=(43, 17), sil=(-13, -9))} }}
    mdr_kr_refresh = yes
}}
"""
m.write("common/scripted_effects/mdr_kremlin.txt", eff)
m.write("common/dynamic_modifiers/mdr_kremlin_modifiers.txt", """mdr_kremlin_modifier = { icon = GFX_idea_oligarchs drift_defence_factor = mdr_kr_m_drift stability_factor = mdr_kr_m_stab
    army_org_factor = mdr_kr_m_org war_support_factor = mdr_kr_m_ws tax_gain_multiplier_modifier = mdr_kr_m_tax productivity_growth_modifier = mdr_kr_m_prod }""")
m.loc("mdr_kremlin_modifier", "El equilibrio del Kremlin", "The Balance of the Kremlin")

# ================================================================ decisions
DEC = []


def dec(k, icon, cost, cd, es, en, des, den, body, ai, vis="", avail="", moves=None):
    m.used.add(icon)
    m.loc("mdr_kr_" + k, es, en)
    m.loc("mdr_kr_" + k + "_desc", des, den)
    v = f"visible = {{ {vis} }}" if vis else ""
    a = f"available = {{ {avail} }}" if avail else ""
    DEC.append(f"mdr_kr_{k} = {{ icon = {icon} allowed = {{ original_tag = SOV }} cost = {cost} fire_only_once = no fixed_random_seed = no days_re_enable = {cd} {v} {a} "
               f'complete_effect = {{ log = "[GetDateText]: [Root.GetName]: Decision mdr_kr_{k}" {M(**moves) if moves else ""} {body} }} ai_will_do = {{ {ai} }} }}')


low = lambda f, n: f"check_variable = {{ mdr_kr_l_{f} < {n} }}"
wt = lambda f, n: f"check_variable = {{ mdr_kr_w_{f} > {n} }}"
OK = "NOT = { has_country_flag = mdr_kr_march_now }"
dec("fav_sil", "GFX_decision_sov_fsb_button", 35, 180, "Más luces en la Lubianka", "More Lights On at the Lubyanka",
    "Presupuesto, viviendas y tres gobernaciones para hombres de los servicios. De noche no se apaga ninguna ventana.",
    "Budget, housing and three governorships for men of the services. At night not one window goes dark.",
    money(-0.6) + " add_timed_idea = { idea = mdr_kr_eyes days = 360 }", f"base = 4 modifier = {{ factor = 4 {low('sil', 43)} }} modifier = {{ factor = 0.2 {wt('sil', 47)} }} modifier = {{ factor = 2 {HIST} date > 2004.1.1 {wt('oli', 27)} }}",
    avail=OK, moves=dict(sil=(11, 5), arm=(-3, -2), oli=(-5, -3)))
dec("fav_arm", "GFX_decision_russian_guns", 35, 180, "Pagar los sueldos atrasados", "Pay the Overdue Wages",
    "Llegan los meses que se debían, y con ellos los generales que venían a reclamarlos. Se quedan a cenar.",
    "The missing months arrive, and with them the generals who came to demand them. They stay for dinner.",
    money(-1.7) + " army_experience = 7", f"base = 4 modifier = {{ factor = 4 {low('arm', 37)} }} modifier = {{ factor = 2 has_war = yes }} modifier = {{ factor = 0.2 {wt('arm', 47)} }} modifier = {{ factor = 0 check_variable = {{ treasury < 3 }} }}",
    avail=OK + " check_variable = { treasury > 1.7 }", moves=dict(arm=(13, 5), sil=(-3, -2), oli=(-3, -3)))
dec("fav_oli", "GFX_decision_russian_money", 35, 180, "Una licitación con ganador", "A Tender with a Winner",
    "Pliego de cuatrocientas páginas, plazo de dos días y un solo sobre. El ganador agradece en Montecarlo.",
    "Four hundred pages of terms, two days to bid and a single envelope. The winner gives thanks in Monte Carlo.",
    money(1.3) + " hidden_effect = { random = { chance = 23 increase_corruption = yes } }", f"base = 2 modifier = {{ factor = 4 {low('oli', 27)} }} modifier = {{ factor = 0.1 {wt('oli', 43)} }}",
    avail=OK, moves=dict(oli=(13, 5), sil=(-5, -3), arm=(-3, -2)))
dec("cut_sil", "GFX_decision_sov_rosguard_button", 60, 365, "Rotar a los generales del servicio", "Rotate the Generals of the Service",
    "Siete jefes a retiro y dos agencias que ahora se espían entre ellas. Es más barato que confiar.",
    "Seven chiefs retired and two agencies that now spy on each other. It is cheaper than trust.",
    "add_stability = -0.013 add_political_power = 5", f"base = 1 modifier = {{ factor = 0 NOT = {{ {wt('sil', 53)} }} }} modifier = {{ factor = 9 {low('sil', 23)} {wt('sil', 53)} }}",
    avail=OK + " " + wt("sil", 23), moves=dict(sil=(-9, -11), arm=(5, 5), oli=(4, 3)))
dec("cut_arm", "GFX_decision_army_reform", 60, 365, "Auditar a los generales", "Audit the Generals",
    "Aparecen dachas, un yate en dique seco y once mil soldados que solo existen en la planilla de sueldos.",
    "The audit finds dachas, a yacht in dry dock and eleven thousand soldiers who exist only on the payroll.",
    money(1.1) + " hidden_effect = { random = { chance = 37 decrease_corruption = yes } }", f"base = 1 modifier = {{ factor = 0 OR = {{ has_war = yes NOT = {{ {wt('arm', 31)} }} }} }} modifier = {{ factor = 7 {HIST} date > 2008.10.1 date < 2012.10.1 }}",
    avail=OK + " " + wt("arm", 23), moves=dict(arm=(-11, -9), sil=(4, 5), oli=(3, 3)))
dec("cut_oli", "GFX_decision_sberbank_button", 60, 365, "Cobrar impuestos atrasados", "Collect Back Taxes",
    "La policía fiscal llega con pasamontañas y calculadora. El monto adeudado siempre coincide con el valor de la empresa.",
    "The tax police arrive with balaclavas and a calculator. The amount owed always matches the value of the company.",
    money(3.1) + " add_political_power = 7", f"base = 1 modifier = {{ factor = 0 NOT = {{ {wt('oli', 27)} }} }} modifier = {{ factor = 9 {HIST} date > 2003.10.1 date < 2007.1.1 }} modifier = {{ factor = 0 {low('oli', 19)} }}",
    avail=OK + " " + wt("oli", 17), moves=dict(oli=(-15, -9), sil=(5, 5), arm=(3, 2)))
dec("table", "GFX_decision_sovfed_voice_button", 95, 540, "Los tres en la misma mesa", "All Three at the Same Table",
    "Mesa larga, agua mineral y ningún teléfono. Cada uno cree que se lleva la mejor parte: es la única manera de que funcione.",
    "A long table, mineral water and no telephones. Each believes he got the best share: it is the only way it works.",
    "add_stability = 0.017", f"base = 3 modifier = {{ factor = 5 OR = {{ {low('sil', 27)} {low('arm', 27)} {low('oli', 23)} }} }} modifier = {{ factor = 0 has_political_power < 130 }}",
    avail=OK, moves=dict(sil=(7, 0), arm=(7, 0), oli=(7, 0)))
dec("pmc", "GFX_decision_sov_volunteer_storm_corps_button", 45, 60, "Un contrato para la compañía", "A Contract for the Company",
    "Un empresario gastronómico ofrece soldados que no figuran en ningún lado. Pelean bien, cobran en minerales y no hay funerales oficiales.",
    "A catering businessman offers soldiers who appear on no list. They fight well, are paid in minerals and need no official funerals.",
    "set_country_flag = mdr_kr_pmc set_variable = { mdr_kr_pmc_n = 0 } add_ideas = mdr_kr_company", f"base = 5 modifier = {{ factor = 9 {HIST} }} modifier = {{ factor = 0 has_war = no NOT = {{ {HIST} }} }}",
    vis="NOT = { has_country_flag = mdr_kr_pmc } NOT = { has_country_flag = mdr_kr_marched } date > 2014.5.1", avail=OK, moves=dict(sil=(5, 2), arm=(-9, -2)))
dec("pmc_end", "GFX_decision_sov_soldiers", 70, 60, "Que firmen con el Ministerio", "Make Them Sign with the Ministry",
    "Todo combatiente tendrá contrato con Defensa. El dueño de la compañía contesta con un audio de once minutos.",
    "Every fighter will have a contract with the Defence Ministry. The owner of the company replies with an eleven-minute voice message.",
    "remove_ideas = mdr_kr_company clr_country_flag = mdr_kr_pmc add_manpower = 17000 random_list = { 60 = { } 40 = { if = { limit = { has_war = yes check_variable = { mdr_kr_pmc_n > 9 } } set_country_flag = mdr_kr_marched country_event = { id = mdr_kr.9 days = 9 } } } }",
    f"base = 1 modifier = {{ factor = 0 {HIST} }} modifier = {{ factor = 0 NOT = {{ {low('arm', 29)} }} }}", vis="has_country_flag = mdr_kr_pmc", avail=OK, moves=dict(arm=(11, 5), sil=(-3, 0)))
dec("amnesty", "GFX_decision_sov_ruble_button", 40, 1460, "Que vuelva el dinero de Chipre", "Bring the Money Back from Cyprus",
    "Amnistía de capitales: el que traiga sus millones no tendrá que explicar cómo se fueron.",
    "A capital amnesty: whoever brings the millions home need not explain how they left.",
    money(3.7) + " hidden_effect = { random = { chance = 31 increase_corruption = yes } }", f"base = 3 modifier = {{ factor = 4 check_variable = {{ treasury < 5 }} }} modifier = {{ factor = 3 {HIST} date > 2015.6.1 date < 2016.7.1 }}",
    avail=OK, moves=dict(oli=(9, 3), sil=(-4, 0)))
m.write("common/decisions/mdr_kremlin_decisions.txt", "mdr_kremlin_category = { " + " ".join(DEC) + " }")

# ================================================================ texts of the category
loc = ""
for f in FAC:
    loc += (f"defined_text = {{ name = MdrKr{f.capitalize()} text = {{ trigger = {{ check_variable = {{ mdr_kr_l_{f} > 66 }} }} localization_key = MDR_KR_ST_4 }} text = {{ trigger = {{ check_variable = {{ mdr_kr_l_{f} > 42 }} }} localization_key = MDR_KR_ST_3 }} "
            f"text = {{ trigger = {{ check_variable = {{ mdr_kr_l_{f} > 22 }} }} localization_key = MDR_KR_ST_2 }} text = {{ localization_key = MDR_KR_ST_1 }} }}\n")
m.write("common/scripted_localisation/mdr_kremlin_loc.txt", loc)
for k, es, en in [("MDR_KR_ST_4", "§Gleales§!", "§Gloyal§!"), ("MDR_KR_ST_3", "§Yconformes§!", "§Ycontent§!"), ("MDR_KR_ST_2", "§Oresentidos§!", "§Oresentful§!"), ("MDR_KR_ST_1", "§Rconspirando§!", "§Rplotting§!"),
                  ("mdr_kremlin_category", "La pulseada del Kremlin", "The Kremlin Arm-Wrestle"),
                  ("mdr_kremlin_category_desc", "En el Kremlin nadie pide permiso en voz alta. Tres grupos empujan la misma puerta.\\n\\nServicios de seguridad: lealtad §Y[?mdr_kr_l_sil|0]§! ([MdrKrSil]), peso §Y[?mdr_kr_w_sil|0]%§!\\nEjército: lealtad §Y[?mdr_kr_l_arm|0]§! ([MdrKrArm]), peso §Y[?mdr_kr_w_arm|0]%§!\\nOligarcas: lealtad §Y[?mdr_kr_l_oli|0]§! ([MdrKrOli]), peso §Y[?mdr_kr_w_oli|0]%§!\\n\\nLa lealtad de un grupo con peso ayuda; su rencor, también pesa. Por debajo de 27 hay fugas y purgas. Por debajo de 13, con más de 36% de peso, alguien mueve tropas de noche.",
                   "In the Kremlin nobody asks for permission out loud. Three groups are pushing the same door.\\n\\nSecurity services: loyalty §Y[?mdr_kr_l_sil|0]§! ([MdrKrSil]), weight §Y[?mdr_kr_w_sil|0]%§!\\nArmy: loyalty §Y[?mdr_kr_l_arm|0]§! ([MdrKrArm]), weight §Y[?mdr_kr_w_arm|0]%§!\\nOligarchs: loyalty §Y[?mdr_kr_l_oli|0]§! ([MdrKrOli]), weight §Y[?mdr_kr_w_oli|0]%§!\\n\\nThe loyalty of a heavy group helps; its resentment weighs as well. Below 27 there are leaks and purges. Below 13, with more than 36% of the weight, someone moves troops at night.")]:
    m.loc(k, es, en)

# ================================================================ ideas
m.idea("mdr_kr_eyes", "generic_oppression", {"drift_defence_factor": 0.11, "police_cost_multiplier_modifier": 0.05}, "Ventanas encendidas", "Lit Windows", "Los servicios trabajan horas extra. Nadie pregunta en qué.", "The services are working overtime. Nobody asks on what.")
m.idea("mdr_kr_company", "ukr_hur_idea", {"army_attack_factor": 0.04, "experience_gain_army": 0.07, "conscription_factor": 0.03, "political_power_factor": -0.03}, "La compañía privada", "The Private Company", "Un ejército con dueño. Mientras gane, nadie mira el contrato.", "An army with an owner. As long as it wins, nobody reads the contract.")
m.idea("mdr_kr_yukos_shadow", "generic_economic_crisis_aus", {"receiving_investment_cost_modifier": 0.09, "tax_gain_multiplier_modifier": 0.05}, "La sombra de Yukos", "The Shadow of Yukos", "El Estado cobra más. Los inversores leen el contrato dos veces y firman en otro lado.", "The state collects more. Investors read the contract twice and sign elsewhere.")
m.idea("mdr_kr_open_market", "generic_partnership", {"receiving_investment_cost_modifier": -0.07, "productivity_growth_modifier": 0.004, "political_power_factor": -0.03}, "Los dueños del petróleo", "The Owners of the Oil", "El petróleo sigue en manos privadas, y las manos privadas siguen opinando.", "The oil stays in private hands, and the private hands keep having opinions.")
m.idea("mdr_kr_purge", "army_problems", {"army_org_factor": -0.05, "planning_speed": -0.11, "stability_factor": -0.01}, "Generales en el pasillo", "Generals in the Corridor", "Los que mandaban esperan sentados; los que mandan ahora piden los mapas.", "Those who commanded sit waiting; those who command now are asking for the maps.")

# ================================================================ events
B = "GFX_putin_scandal"
m.ev(1, ("El almuerzo de julio", "The July Lunch"),
     ("Veintiún empresarios en una mesa redonda del Kremlin. Tienen el petróleo, el níquel, dos canales de televisión y la costumbre de elegir ministros. El Estado tiene los archivos.",
      "Twenty-one businessmen at a round table in the Kremlin. They own the oil, the nickel, two television channels and the habit of choosing ministers. The state owns the files."),
     [O(("El trato: su fortuna a cambio de su silencio", "The deal: your fortune for your silence"), M(oli=(7, -5), sil=(5, 3)) + " add_political_power = 37 set_country_flag = mdr_kr_pact", "base = 90"),
      O(("Que sigan gobernando conmigo", "Let them go on governing with me"), M(oli=(17, 7), sil=(-9, -4), arm=(-5, -3)) + " " + money(2.3), f"base = 10 modifier = {{ factor = 0 {HIST} }}"),
      O(("Se acabó: las empresas vuelven al Estado", "It is over: the companies return to the state"), M(oli=(-29, -13), sil=(9, 7), arm=(7, 6)) + " " + money(4.1) + " add_stability = -0.041 add_timed_idea = { idea = mdr_kr_yukos_shadow days = 1460 }", f"base = 7 modifier = {{ factor = 0 {HIST} }}")],
     pic=B, comment="Real: the meeting of 28 July 2000 with twenty-one big businessmen.")
m.ev(2, ("El avión de Novosibirsk", "The Plane at Novosibirsk"),
     [("has_country_flag = mdr_kr_pact", "El dueño de Yukos cargó combustible en Siberia y se encontró con hombres armados en la pista. Pagaba a tres partidos, hablaba con petroleras de Texas y discutía en público con el presidente. El trato del almuerzo decía otra cosa.",
       "The owner of Yukos landed to refuel in Siberia and found armed men on the runway. He was funding three parties, talking to Texan oil companies and arguing with the president in public. The deal made at lunch said otherwise."),
      ("NOT = { has_country_flag = mdr_kr_pact }", "El dueño de Yukos cargó combustible en Siberia y se encontró con hombres armados en la pista. Pagaba a tres partidos y hablaba con petroleras de Texas. Nadie le había dicho que estaba prohibido; ahora todos saben que lo estaba.",
       "The owner of Yukos landed to refuel in Siberia and found armed men on the runway. He was funding three parties and talking to Texan oil companies. Nobody had told him it was forbidden; now everybody knows it was.")],
     [O(("Al banquillo, con jaula y cámaras", "To the dock, with a cage and cameras"), M(oli=(-19, -13), sil=(11, 9)) + " " + money(4.7) + " add_timed_idea = { idea = mdr_kr_yukos_shadow days = 1825 } set_global_flag = mdr_kr_yukos_jailed country_event = { id = mdr_kr.3 days = 420 }", "base = 95"),
      O(("Que venda y se vaya", "Let him sell and leave"), M(oli=(-7, -7), sil=(3, 5)) + " " + money(2.9) + " add_political_power = 13", f"base = 10 modifier = {{ factor = 0 {HIST} }}"),
      O(("Soltarlo: el error fue del fiscal", "Release him: the prosecutor made a mistake"), M(oli=(19, 9), sil=(-19, -9)) + " add_ideas = mdr_kr_open_market add_stability = -0.013", f"base = 5 modifier = {{ factor = 0 {HIST} }}")],
     pic="GFX_putin_scandal", comment="Real: 25 October 2003.")
m.ev(3, ("El comprador de Tver", "The Buyer from Tver"),
     ("La mejor filial de Yukos se remata en diez minutos. La gana una firma con trece días de vida, domiciliada en un edificio de Tver donde funciona un bar. Cuatro días después, el bar se la vende a la petrolera estatal.",
      "The best subsidiary of Yukos goes under the hammer in ten minutes. The winner is a company thirteen days old, registered in a building in Tver that houses a bar. Four days later the bar sells it to the state oil company."),
     [O(("Un negocio redondo", "A perfect piece of business"), money(3.3) + " " + M(sil=(7, 5), oli=(-5, -3)), "base = 80"),
      O(("Rematarla otra vez, con testigos", "Hold the auction again, with witnesses"), money(1.7) + " " + M(sil=(-9, -3), oli=(9, 3)) + " add_political_power = -17 hidden_effect = { decrease_corruption = yes }", f"base = 10 modifier = {{ factor = 0 {HIST} }}"),
      O(("¿Qué bar?", "What bar?"), "add_stability = 0.007 hidden_effect = { set_country_flag = mdr_scandal_hidden country_event = { id = mdr_scandal.2 days = 240 } }", "base = 10")],
     pic="GFX_sov_gazprom_cap", comment="Real oddity: the auction of Yuganskneftegaz, December 2004.")
m.ev(4, ("Cincuenta mil millones en La Haya", "Fifty Billion at The Hague"),
     ("Once años después, un tribunal arbitral pone precio a Yukos: cincuenta mil millones para los antiguos accionistas. En París y en Bruselas los alguaciles ya buscan cuentas para embargar, embajada por embajada.",
      "Eleven years later an arbitration tribunal puts a price on Yukos: fifty billion for the former shareholders. In Paris and Brussels the bailiffs are already looking for accounts to freeze, embassy by embassy."),
     [O(("No pagamos ni reconocemos", "We neither pay nor recognize it"), "add_war_support = 0.013 add_political_power = 11 " + M(sil=(5, 0), oli=(-7, 0)), "base = 95"),
      O(("Negociar una quita", "Negotiate a discount"), money(-7.3) + " " + M(oli=(11, 3), sil=(-9, 0)) + " remove_ideas = mdr_kr_yukos_shadow", f"base = 5 modifier = {{ factor = 0 {HIST} }}")],
     pic="GFX_const_court_arm", comment="The bill for Yukos, July 2014.")
m.ev(5, ("Una tetera en Mayfair", "A Teapot in Mayfair"),
     ("Un exagente refugiado en Londres murió de una enfermedad que los médicos tardaron tres semanas en nombrar: polonio. Scotland Yard sigue un rastro radiactivo de hoteles, un estadio y dos asientos de avión, y dice que lleva a Moscú. Los servicios aseguran que se enteraron por la televisión.",
      "A former agent who had taken refuge in London has died of something doctors needed three weeks to name: polonium. Scotland Yard is following a radioactive trail of hotels, a stadium and two aeroplane seats, and says it leads to Moscow. The services insist they heard it on television."),
     [O(("Nadie va a ser extraditado", "Nobody will be extradited"), M(sil=(9, 4)) + " add_political_power = 7 if = { limit = { country_exists = ENG } ENG = { add_opinion_modifier = { target = ROOT modifier = mdr_kr_tea } } }", "base = 90"),
      O(("Abrir una investigación propia", "Open our own inquiry"), M(sil=(-17, -5), oli=(5, 2)) + " add_political_power = -29 if = { limit = { country_exists = ENG } ENG = { add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } } }", f"base = 5 modifier = {{ factor = 0 {HIST} }}")],
     pic="GFX_corruption_event_1_SOV", comment="London, November 2006.")
m.loc("mdr_kr_tea", "El caso del polonio", "The polonium case")
m.ev(6, ("La guerra de los ganchos", "The War of the Hooks"),
     ("Una agencia arrestó a tres generales de la otra en un aeropuerto. El jefe de los arrestados publicó una carta en un diario: si los guerreros se vuelven comerciantes, el gancho del que cuelga el país se rompe. Es la primera vez que los servicios se pelean por escrito.",
      "One agency has arrested three generals from the other at an airport. Their chief has published a letter in a newspaper: if warriors become traders, the hook the country hangs from will snap. It is the first time the services have fought in writing."),
     [O(("Ascender a los dos jefes, lejos", "Promote both chiefs, far away"), M(sil=(-5, -7)) + " add_political_power = 17", "base = 80"),
      O(("Dejar que se vigilen", "Let them watch each other"), M(sil=(-11, 0), arm=(3, 3)) + " add_timed_idea = { idea = mdr_kr_eyes days = 540 }", "base = 20"),
      O(("Darles la razón a los guerreros", "Side with the warriors"), M(sil=(9, 7), oli=(-9, -5)) + " hidden_effect = { decrease_corruption = yes }", "base = 15")], pic="GFX_corruption_event_1_SOV", comment="Real: the feud between two agencies, October 2007.")
m.ev(7, ("Trece habitaciones y un ministro", "Thirteen Rooms and a Minister"),
     ("La policía allanó el departamento de una funcionaria de Defensa: cuadros, anillos y el ministro en pantuflas. El hombre que había reformado el Ejército a hachazos se queda sin amigos en uniforme.",
      "The police searched the flat of a Defence official and found paintings, rings and the minister in slippers. The man who reformed the Army with an axe has no friends left in uniform."),
     [O(("Echarlo y poner a uno que quieran", "Sack him and appoint someone they like"), M(arm=(17, 7), sil=(-3, 0)) + " add_political_power = -11", "base = 90"),
      O(("Defender la reforma, no las pantuflas", "Defend the reform, not the slippers"), M(arm=(-13, -5), sil=(3, 3)) + " army_experience = 17 hidden_effect = { decrease_corruption = yes }", f"base = 10 modifier = {{ factor = 0 {HIST} }}")], pic="GFX_corruption_event_1_SOV", comment="Real: the Oboronservis case, late 2012.")
m.ev(9, ("La columna de la M4", "The Column on the M4"),
     ("El dueño de la compañía dice que el Ejército bombardeó a sus hombres. Tomó un cuartel en el sur sin disparar, pidió café y mandó una columna de blindados hacia la capital. Ya derribó seis helicópteros. En los peajes les levantan la barrera.",
      "The owner of the company says the Army shelled his men. He has taken a headquarters in the south without a shot, asked for coffee and sent an armoured column towards the capital. It has already shot down six helicopters. At the toll booths they are raising the barrier."),
     [O(("Que un vecino negocie: Bielorrusia", "Let a neighbour negotiate: Belarus"), M(sil=(5, 5), arm=(-9, -3)) + " add_stability = -0.043 add_political_power = -43 remove_ideas = mdr_kr_company clr_country_flag = mdr_kr_pmc clr_country_flag = mdr_kr_march_now if = { limit = { country_exists = BLR } BLR = { add_political_power = 23 } } country_event = { id = mdr_kr.11 days = 61 }", "base = 95"),
      O(("Bombardear la autopista", "Bomb the motorway"), M(arm=(7, 7), sil=(-5, 0)) + " remove_ideas = mdr_kr_company clr_country_flag = mdr_kr_pmc clr_country_flag = mdr_kr_march_now add_manpower = -6100 random_list = { 60 = { add_stability = -0.05 } 40 = { add_stability = -0.11 add_war_support = -0.07 country_event = { id = mdr_kr.24 days = 3 } } }", f"base = 10 modifier = {{ factor = 0 {HIST} }}",
        tt=("Puede terminar en una hora o extenderse a los cuarteles.", "It may be over in an hour or spread to the barracks.")),
      O(("Darle la cabeza del ministro", "Give him the minister's head"), M(arm=(-23, -9), sil=(-9, 0)) + " clr_country_flag = mdr_kr_march_now add_stability = -0.027 add_political_power = -97 add_timed_idea = { idea = mdr_kr_purge days = 420 } country_event = { id = mdr_kr.12 days = 210 }", f"base = 5 modifier = {{ factor = 0 {HIST} }}")],
     pic="GFX_prigozhin_wagner_prikol", imm="hidden_effect = { set_country_flag = mdr_kr_march_now news_event = { id = mdr_kr.10 hours = 6 } }", comment="Real: 23 and 24 June 2023.")
m.ev(10, ("Tanques hacia Moscú", "Tanks towards Moscow"),
     ("Una empresa militar privada se rebeló y marcha sobre la capital rusa. Las cancillerías del mundo pasan la noche mirando el mapa de una autopista.",
      "A private military company has mutinied and is marching on the Russian capital. The world's foreign ministries spend the night staring at the map of a motorway."),
     [O(("Que nadie toque ningún botón", "Nobody touch any buttons"), "", "base = 100")], pic="GFX_news_putin", news=True)
m.ev(11, ("Dos meses exactos", "Two Months to the Day"),
     ("Un avión privado cayó entre Moscú y San Petersburgo con el dueño de la compañía a bordo. Hay ramos de flores frente a una oficina vacía y un perro que no se quiere ir. Los servicios entregan un informe de una página.",
      "A private jet has crashed between Moscow and Saint Petersburg with the owner of the company on board. There are flowers outside an empty office and a dog that refuses to leave. The services submit a one-page report."),
     [O(("Archivar el informe", "File the report"), M(sil=(7, 5), oli=(-9, -3), arm=(5, 0)) + " add_political_power = 29 add_stability = 0.013", "base = 90"),
      O(("Pedir la segunda página", "Ask for the second page"), M(sil=(-13, -3), arm=(3, 0)) + " add_political_power = -19 add_stability = 0.023", f"base = 10 modifier = {{ factor = 0 {HIST} }}")], pic="GFX_prigozhin_wagner_prikol", comment="Real: 23 August 2023.")
m.ev(12, ("El cocinero elige el menú", "The Cook Chooses the Menu"),
     ("Entregar al ministro calmó la autopista por siete meses. Ahora la compañía pide el presupuesto de otro ministerio, un asiento en el Consejo de Seguridad y que le devuelvan las llamadas.",
      "Handing over the minister kept the motorway quiet for seven months. Now the company wants another ministry's budget, a seat on the Security Council and its calls returned."),
     [O(("Sentarlo a la mesa", "Give him a seat at the table"), M(arm=(-17, -5), oli=(9, 9)) + " add_political_power = -47", "base = 40"),
      O(("Esta vez la barrera está baja", "This time the barrier is down"), M(sil=(9, 7), arm=(11, 5)) + " remove_ideas = mdr_kr_company clr_country_flag = mdr_kr_pmc add_stability = -0.031", "base = 60")], pic="GFX_prigozhin_wagner_prikol")
m.ev(20, ("Se fue por la terminal VIP", "He Left through the VIP Terminal"),
     ("Un magnate del aluminio aterrizó en Londres con dos abogados, una caja de documentos y cuatro mil millones que ayer estaban en Siberia. Concede entrevistas.",
      "An aluminium magnate has landed in London with two lawyers, a box of documents and four billion that were in Siberia yesterday. He is giving interviews."),
     [O(("Embargarle hasta los caballos", "Seize everything, horses included"), money(-1.3) + " " + M(oli=(-5, -5), sil=(5, 3)), "base = 50"),
      O(("Ofrecerle volver sin preguntas", "Invite him back, no questions asked"), money(-0.7) + " add_political_power = -17 " + M(oli=(13, 0), sil=(-5, 0)), "base = 30"),
      O(("Mandarle a alguien a conversar", "Send someone to talk to him"), M(sil=(5, 3), oli=(-3, 0)) + " if = { limit = { country_exists = ENG } random_list = { 60 = { add_political_power = 13 } 40 = { ENG = { add_opinion_modifier = { target = ROOT modifier = mdr_kr_tea } } } } }", "base = 20",
        tt=("Puede salir bien o terminar en la tapa de los diarios ingleses.", "It may go well or end up on the front pages of the English papers."))], pic=B)
m.ev(21, ("Carta de doscientos coroneles", "A Letter from Two Hundred Colonels"),
     ("Está escrita a máquina, para que nadie pueda decir que la vio en una pantalla. Piden sueldos, repuestos y que los que dan órdenes conozcan el barro. La firma el que organiza los desfiles.",
      "It is typewritten, so nobody can claim to have seen it on a screen. They want wages, spare parts and commanders who know what mud is. One of the signatures belongs to the man who organizes the parades."),
     [O(("Recibirlos y pagar", "Receive them and pay"), money(-2.1) + " " + M(arm=(17, 3), sil=(-3, 0)), "base = 45 modifier = { factor = 0.2 check_variable = { treasury < 2 } }"),
      O(("Doscientos retiros anticipados", "Two hundred early retirements"), "add_timed_idea = { idea = mdr_kr_purge days = 540 } " + M(arm=(5, -11), sil=(7, 5)), "base = 45")], pic="GFX_russian_march")
m.ev(22, ("Alguien habló", "Somebody Talked"),
     ("Un archivista de los servicios copió expedientes a mano durante doce años y los guardó en latas de leche. Las latas ya están en otro país.",
      "An archivist in the services copied files by hand for twelve years and hid them in milk churns. The churns are already in another country."),
     [O(("Revisar todas las lecherías", "Search every dairy"), "add_political_power = -23 " + M(sil=(-3, -5), arm=(3, 2)), "base = 50"),
      O(("Subirles el sueldo a los archivistas", "Give the archivists a rise"), money(-0.7) + " add_political_power = -11 " + M(sil=(15, 2)), "base = 50")], pic="GFX_corruption_event_1_SOV")
m.ev(24, ("El Lago de los Cisnes", "Swan Lake"),
     ("Todos los canales pasan ballet. La última vez que ocurrió había tanques en la avenida Kutúzov y un país con otro nombre. El teléfono interno da tono, pero del otro lado contesta una voz que nadie conoce.",
      "Every channel is showing ballet. The last time that happened there were tanks on Kutuzov Avenue and the country had a different name. The internal phone gives a tone, but the voice that answers is one nobody knows."),
     [O(("Subirse a un tanque y hablar", "Climb onto a tank and speak"), "add_political_power = -50 hidden_effect = { mdr_kr_coup_roll = yes }", "base = 70", tt=("Decide la lealtad que sumen los tres grupos: cuanta más, mejor.", "The loyalty the three groups add up to decides: the more, the better.")),
      O(("Darles lo que piden", "Give them what they want"), "add_political_power = -120 add_stability = -0.031 hidden_effect = { mdr_kr_surrender = yes }", "base = 30", tt=("El grupo rebelde gana mucho peso y lealtad. Los demás toman nota de que funciona.", "The rebel group gains a lot of weight and loyalty. The others note that it works."))], pic="GFX_russia_protests",
     comment="Coup attempt: a heavy faction with almost no loyalty left.")
m.ev(25, ("Volvió el noticiero", "The News Is Back"),
     ("A las seis y diez se cortó el segundo acto. Tres generales esperan en una sala sin ventanas y un cuarto jura que solo pasaba por ahí.",
      "At ten past six the second act was cut short. Three generals are waiting in a room with no windows, and a fourth swears he was just passing by."),
     [O(("Que no quede uno en su puesto", "Not one of them keeps his post"), "add_stability = -0.027 add_political_power = 57 add_timed_idea = { idea = mdr_kr_purge days = 540 } hidden_effect = { mdr_kr_punish = yes }", "base = 70"),
      O(("Un juicio con prensa y abogados", "A trial with press and lawyers"), "add_stability = 0.013 add_political_power = 11 hidden_effect = { mdr_kr_punish = yes }", "base = 30")], pic="GFX_russian_march")
m.ev(26, ("El presidente está descansando", "The President Is Resting"),
     ("Un comunicado dice que el jefe del Estado descansa en el sur por razones de salud. Firma un comité de ocho. El país amanece igual que ayer y distinto para siempre.",
      "A communiqué says the head of state is resting in the south for health reasons. It is signed by a committee of eight. The country wakes up the same as yesterday, and different for good."),
     [O(("Aceptar el nuevo reparto", "Accept the new arrangement"), "add_stability = -0.13 add_political_power = -150 hidden_effect = { set_temp_variable = { mdr_sc_pop = -0.11 } mdr_scandal_party_hit = yes mdr_kr_surrender = yes }", "base = 100", tt=("El partido de gobierno pierde 11 puntos y el grupo rebelde se queda con las llaves.", "The ruling party loses 11 points and the rebel group keeps the keys."))], pic="GFX_russia_protests")
m.write("common/opinion_modifiers/mdr_kremlin_opinion.txt", "opinion_modifiers = { mdr_kr_tea = { value = -31 decay = 0.11 } }")
m.write_events("mdr_kremlin_events")
m.write_ideas("mdr_kremlin_ideas")
m.write_loc("mdr_kremlin")
m.check_sprites(["GFX_idea_oligarchs"])
print(len(DEC), "decisions,", len(m.events), "events")
