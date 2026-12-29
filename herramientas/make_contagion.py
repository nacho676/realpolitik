"""Regional debt contagion (Realpolitik): when a country falls into a debt crisis or stops paying, indebted neighbours and partners suffer
higher rates and capital flight, and choose how to defend. Builds on make_debt.py (mdr_debt_level, mdr_debt_stop_paying, mdr_debt_adjust).

Writes: common/scripted_effects/mdr_contagion.txt, common/dynamic_modifiers/mdr_contagion_modifiers.txt, common/ideas/mdr_contagion_ideas.txt,
common/on_actions/mdr_contagion_on_actions.txt, events/mdr_contagion_events.txt and the texts.
Run from the mod folder:  python herramientas/make_contagion.py          (then anotar_eventos.py and make_diag_opciones.py)

Limits, on purpose: a country hit by contagion cannot spread it (no cascades); at most CAP victims per wave; one country is hit once every
three years; a source spreads once every five; at most one generic wave every six months in the world. Nothing loops over the world unless a
wave really starts. With the historical rule the AI only has the dated waves below (plus the ones a player starts).
"""
from datetime import date

from mdr_gen import HIST, O, Mod

CAP = 4
# (source, date, {victim: what it really did}). Dates are roughly when the run reached the neighbour.
WAVES = [
    ("ARG", "2002.5.1", {"URG": "imf", "BRA": "imf", "PAR": "imf"}),
    ("ICE", "2008.10.25", {"HUN": "imf", "LAT": "imf", "UKR": "imf", "SER": "imf"}),
    ("GRE", "2010.9.1", {"IRE": "imf", "POR": "imf", "SPR": "adjust", "ITA": "adjust"}),
    ("GRE", "2013.3.16", {"CYP": "controls"}),
    ("TUR", "2018.8.15", {"IND": "rates", "RAJ": "reserves", "SAF": "float"}),
    ("SRI", "2022.4.20", {"PAK": "imf", "BAN": "imf", "GAH": "imf", "EGY": "float"}),
]
KINDS = ("reserves", "rates", "controls", "imf", "float", "adjust")


def days(start, d):
    y, m, dd = (int(x) for x in d.split("."))
    return (date(y, m, dd) - start).days


def money(share):
    return f"set_temp_variable = {{ treasury_change = {{ value = gdp_total multiply = {share} }} }} modify_treasury_effect = yes"


def debt(share):
    return f"set_temp_variable = {{ debt_change = {{ value = gdp_total multiply = {share} }} }} modify_debt_effect = yes"


def currency(f):
    return (f"if = {{ limit = {{ NOT = {{ has_idea = euro }} check_variable = {{ currency_strength > 0 }} }} "
            f"multiply_variable = {{ currency_strength = {f} }} clamp_variable = {{ var = currency_strength min = 0.15 max = 2.0 }} }}")


def relief(f):
    """What is left of the pressure after a defence."""
    return (f"multiply_variable = {{ mdr_dcg_rate = {f} }} multiply_variable = {{ mdr_dcg_prod = {f} }} multiply_variable = {{ mdr_dcg_inv = {f} }} "
            "force_update_dynamic_modifier = yes")


def ai(kind, base, extra=""):
    """A listed country does what it did (historical rule); anyone else chooses by its situation."""
    return (f"base = {base} {extra} modifier = {{ factor = 0 has_country_flag = mdr_dcg_listed NOT = {{ has_country_flag = mdr_dcg_h_{kind} }} }} "
            f"modifier = {{ add = 100 has_country_flag = mdr_dcg_h_{kind} }}")


def main():
    m = Mod("mdr_dcg", "make_contagion.py")
    flags = "clr_country_flag = mdr_dcg_listed " + " ".join(f"clr_country_flag = mdr_dcg_h_{k}" for k in KINDS)
    eff = f"""
    # Country scope: who the run can reach. Indebted or already distrusted, not in default, not hit lately.
    mdr_dcg_exposed = {{
        set_temp_variable = {{ mdr_dcg_ok = 0 }}
        if = {{ limit = {{
                check_variable = {{ gdp_total > 0.02 }}
                check_variable = {{ debt > 0.0005 }}
                NOT = {{ has_country_flag = mdr_dcg_hit }}
                NOT = {{ has_country_flag = mdr_dcg_source }}
                NOT = {{ has_active_mission = debt_default_main_mission }}
                NOT = {{ check_variable = {{ mdr_debt_level > 2 }} }}
                OR = {{ check_variable = {{ mdr_debt_level > 0 }} check_variable = {{ mdr_debt_pct > 55 }} check_variable = {{ mdr_debt_conf < 31 }} }}
            }}
            set_temp_variable = {{ mdr_dcg_ok = 1 }}
        }}
    }}

    # Country scope: the blow. Deeper for whoever already owed more than it could (debt level).
    mdr_dcg_hit_country = {{
        set_country_flag = {{ flag = mdr_dcg_hit days = 1095 value = 1 }}
        set_temp_variable = {{ mdr_dcg_lv = mdr_debt_level }}
        clamp_temp_variable = {{ var = mdr_dcg_lv min = 0 max = 3 }}
        set_variable = {{ mdr_dcg_rate = {{ value = mdr_dcg_lv multiply = 0.7 add = 1.7 }} }}
        set_variable = {{ mdr_dcg_prod = {{ value = mdr_dcg_lv multiply = -0.013 add = -0.057 }} }}
        set_variable = {{ mdr_dcg_inv = 0.17 }}
        if = {{ limit = {{ has_dynamic_modifier = {{ modifier = mdr_dcg_pressure }} }} remove_dynamic_modifier = {{ modifier = mdr_dcg_pressure }} }}
        add_dynamic_modifier = {{ modifier = mdr_dcg_pressure days = 540 }}
        {money(-0.013)}
        {currency(0.96)}
        country_event = {{ id = mdr_dcg.1 days = 3 }}
    }}

    # Country scope: the source. Its neighbours and trade partners, up to {CAP}.
    mdr_dcg_spread = {{
        save_event_target_as = mdr_dcg_from
        set_country_flag = {{ flag = mdr_dcg_source days = 1825 value = 1 }}
        set_temp_variable = {{ mdr_dcg_n = 0 }}
        every_neighbor_country = {{
            mdr_dcg_exposed = yes
            if = {{ limit = {{ check_variable = {{ mdr_dcg_ok = 1 }} check_variable = {{ mdr_dcg_n < {CAP} }} }}
                add_to_temp_variable = {{ mdr_dcg_n = 1 }}
                {flags}
                mdr_dcg_hit_country = yes
            }}
        }}
        every_other_country = {{
            limit = {{ check_variable = {{ mdr_dcg_n < {CAP} }} has_country_flag = trade_agreement@PREV NOT = {{ is_neighbor_of = PREV }} }}
            mdr_dcg_exposed = yes
            if = {{ limit = {{ check_variable = {{ mdr_dcg_ok = 1 }} check_variable = {{ mdr_dcg_n < {CAP} }} }}
                add_to_temp_variable = {{ mdr_dcg_n = 1 }}
                {flags}
                mdr_dcg_hit_country = yes
            }}
        }}
        if = {{ limit = {{ mdr_diag_on = yes }} log = "[GetDateText]: MDR CONTAGIO desde [THIS.GetTag]: [?mdr_dcg_n|0] paises" }}
    }}

    # Country scope, once a month: a crisis or a default that was not there before. Crises already open on the first day are only noted.
    mdr_dcg_check = {{
        if = {{ limit = {{ OR = {{ check_variable = {{ mdr_debt_level > 2 }} has_active_mission = debt_default_main_mission }} }}
            if = {{ limit = {{ NOT = {{ has_country_flag = mdr_dcg_seen }} }}
                set_country_flag = mdr_dcg_seen
                if = {{ limit = {{
                        NOT = {{ has_country_flag = mdr_debt_quiet }}
                        NOT = {{ has_country_flag = mdr_dcg_hit }}
                        NOT = {{ has_country_flag = mdr_dcg_source }}
                        NOT = {{ has_global_flag = mdr_dcg_world_cd }}
                        OR = {{ is_ai = no NOT = {{ {HIST} }} }}
                    }}
                    set_global_flag = {{ flag = mdr_dcg_world_cd days = 180 value = 1 }}
                    mdr_dcg_spread = yes
                }}
            }}
        }}
        else_if = {{ limit = {{ has_country_flag = mdr_dcg_seen check_variable = {{ mdr_debt_level < 2 }} }} clr_country_flag = mdr_dcg_seen }}
    }}
    """
    m.write("common/scripted_effects/mdr_contagion.txt", eff)

    # ---------------------------------------------------------------- victims
    wave_events = []
    for i, (src, when, victims) in enumerate(WAVES):
        n = 40 + i
        body = ""
        for tag, kind in victims.items():
            body += (f"if = {{ limit = {{ country_exists = {tag} }} {tag} = {{ if = {{ limit = {{ NOT = {{ has_country_flag = mdr_dcg_hit }} }} "
                     f"{flags} set_country_flag = mdr_dcg_listed set_country_flag = mdr_dcg_h_{kind} mdr_dcg_hit_country = yes }} }} }} ")
        # A player at the source that never got into trouble has nothing to pass on.
        cond = "OR = { is_ai = yes check_variable = { mdr_debt_level > 1 } has_active_mission = debt_default_main_mission }"
        m.ev(n, hidden=True, imm=f"if = {{ limit = {{ {cond} }} save_event_target_as = mdr_dcg_from set_country_flag = {{ flag = mdr_dcg_source days = 1825 value = 1 }} {body}}}",
             comment=f"Historical wave: {src}, {when}")
        wave_events.append((n, src, when))

    half = ("Queda el §G37%§! de la presión.", "§G37%§! of the pressure is left.")
    opts = [
        O(("Vender reservas y aguantar el tipo de cambio", "Sell reserves and hold the currency"),
          f"add_political_power = -23 hidden_effect = {{ {money(-0.023)} {relief(0.37)} country_event = {{ id = mdr_dcg.2 days = 270 }} }}",
          ai("reserves", 31, "modifier = { factor = 2.3 check_variable = { mdr_debt_conf > 47 } }"),
          "set_temp_variable = { mdr_dcg_need = { value = gdp_total multiply = 0.037 } } OR = { has_country_flag = mdr_dcg_h_reserves check_variable = { treasury > mdr_dcg_need } }",
          ("Cuesta §R2,3%§! del PIB del tesoro. " + half[0] + " Si en nueve meses no quedan reservas, viene la devaluación.",
           "Costs §R2.3%§! of GDP from the treasury. " + half[1] + " If in nine months there are no reserves left, the devaluation comes.")),
        O(("Subir la tasa hasta que se queden", "Raise rates until the money stays"),
          f"add_political_power = -31 add_stability = -0.017 add_timed_idea = {{ idea = mdr_dcg_dear_money days = 365 }} hidden_effect = {{ {currency(1.03)} {relief(0.37)} country_event = {{ id = mdr_dcg.3 days = 365 }} }}",
          ai("rates", 23, "modifier = { factor = 0.3 check_variable = { mdr_debt_pct > 90 } }"), "NOT = { has_idea = euro }",
          ("La moneda se afirma y queda el §G37%§! de la presión, pero un año de crédito caro frena la economía y la estabilidad.",
           "The currency firms up and §G37%§! of the pressure is left, but a year of dear credit slows the economy and hurts stability.")),
        O(("Cerrar la puerta: control de capitales", "Shut the door: capital controls"),
          f"add_political_power = -41 add_ideas = mdr_capital_controls_1 hidden_effect = {{ set_country_flag = mdr_capital_controls_active set_variable = {{ mdr_capital_controls_weeks = 0 }} "
          f"set_temp_variable = {{ temp_opinion = -13 }} change_international_bankers_opinion = yes {relief(0.23)} country_event = {{ id = mdr_dcg.4 days = 730 }} }}",
          ai("controls", 7, "modifier = { factor = 4.3 OR = { has_government = communism has_government = nationalist has_government = fascism } } modifier = { factor = 2.3 check_variable = { mdr_debt_conf < 23 } }"),
          "NOT = { has_country_flag = mdr_capital_controls_active }",
          ("Queda el §G23%§! de la presión. Los banqueros se enojan y la inversión se encarece mientras sigan los controles.",
           "§G23%§! of the pressure is left. The bankers are angry and investment costs more while the controls last.")),
        O(("Pedir un préstamo al Fondo Monetario", "Ask the Monetary Fund for a loan"),
          f"add_political_power = -43 hidden_effect = {{ {money(0.031)} {debt(0.031)} set_country_flag = {{ flag = mdr_debt_program days = 910 value = 1 }} "
          f"add_timed_idea = {{ idea = mdr_debt_austerity days = 730 }} set_temp_variable = {{ temp_opinion = -9 }} change_labour_unions_opinion = yes set_temp_variable = {{ mdr_debt_anger = 9 }} mdr_debt_street = yes "
          f"{relief(0.29)} country_event = {{ id = mdr_dcg.5 days = 1095 }} }}",
          ai("imf", 29, "modifier = { factor = 2.3 check_variable = { mdr_debt_level > 1 } } modifier = { factor = 0.1 OR = { has_government = communism has_government = nationalist has_government = fascism } }"),
          "NOT = { has_idea = mdr_swift_cut_idea }",
          ("Entra el §G3,1%§! del PIB como préstamo. Queda el §G29%§! de la presión y suma confianza, a cambio de dos años de ajuste y calle agitada.",
           "§G3.1%§! of GDP comes in as a loan. §G29%§! of the pressure is left and confidence grows, in exchange for two years of austerity and angry streets.")),
        O(("Dejar caer la moneda", "Let the currency fall"),
          f"add_political_power = -17 add_stability = -0.023 add_timed_idea = {{ idea = mdr_dcg_cheap_currency days = 730 }} hidden_effect = {{ {currency(0.81)} set_temp_variable = {{ mdr_debt_anger = 11 }} mdr_debt_street = yes {relief(0.57)} }}",
          ai("float", 17, "modifier = { factor = 2.3 check_variable = { gdp_per_capita < 7 } }"), "NOT = { has_idea = euro }",
          ("La moneda pierde un §R19%§!: protestas e inflación ahora, y dos años de exportaciones más baratas. Queda el §Y57%§! de la presión.",
           "The currency loses §R19%§!: protests and inflation now, and two years of cheaper exports. §Y57%§! of the pressure is left.")),
        O(("Recortar y demostrar que se puede pagar", "Cut and prove we can pay"),
          f"add_political_power = -29 hidden_effect = {{ mdr_debt_adjust = yes {relief(0.67)} }}",
          ai("adjust", 19, "modifier = { factor = 3.1 has_idea = euro }"), "NOT = { has_idea = mdr_debt_austerity }",
          ("Plan de ajuste de dos años. Queda el §Y67%§! de la presión, sin deber un peso más.",
           "Two years of austerity. §Y67%§! of the pressure is left, without owing a cent more.")),
        O(("Esperar a que pase", "Wait for it to pass"), "", "base = 3 modifier = { factor = 0 has_country_flag = mdr_dcg_listed }"),
    ]
    m.ev(1, ("El incendio del vecino", "The Neighbour's Fire"),
         ("Lo que empezó del otro lado de la frontera ya está en nuestras pantallas: los fondos venden todo lo que se parezca a lo que cayó, y nos encuentran parecidos. Los depósitos salen, los bonos se hunden y el Tesoro paga cada semana un poco más caro.\\n\\nLa presión sobre la tasa es de §R[?mdr_dcg_rate|1]§! puntos.",
          "What started across the border is already on our screens: the funds are selling anything that looks like the one that fell, and they think we look alike. Deposits leave, bonds sink and every week the Treasury pays a little more.\\n\\nThe pressure on our rate is §R[?mdr_dcg_rate|1]§! points."),
         opts, pic="GFX_banking_crisis", comment="The defences")

    m.ev(2, hidden=True, imm=f"""if = {{ limit = {{ set_temp_variable = {{ mdr_dcg_need = {{ value = gdp_total multiply = 0.013 }} }} check_variable = {{ treasury < mdr_dcg_need }} }}
            country_event = {{ id = mdr_dcg.20 }} }}
        else = {{ country_event = {{ id = mdr_dcg.21 }} }}""", comment="Did the reserves last?")
    m.ev(20, ("La bóveda está vacía", "The Vault Is Empty"),
         ("El presidente del Banco Central pidió hablar a solas. Quedan reservas para doce días. El viernes, después del cierre, se anuncia lo que hace nueve meses juramos que no iba a pasar.",
          "The central bank governor asked to speak alone. There are reserves for twelve days. On Friday, after the close, we announce what nine months ago we swore would not happen."),
         [O(("Devaluar", "Devalue"), f"add_stability = -0.043 hidden_effect = {{ {currency(0.73)} set_temp_variable = {{ mdr_debt_anger = 13 }} mdr_debt_street = yes add_timed_idea = {{ idea = mdr_dcg_cheap_currency days = 730 }} }}",
            tt=("La moneda pierde un §R27%§!.", "The currency loses §R27%§!."))],
         pic="GFX_banking_crisis", comment="The reserves ran out")
    m.ev(21, ("Aguantamos", "We Held"),
         ("La última subasta salió bien y los mismos que vendían en pánico preguntan si pueden volver. El tipo de cambio es el de antes. Las reservas, no.",
          "The last auction went well and the same people who sold in panic are asking to come back. The exchange rate is what it was. The reserves are not."),
         [O(("Que se sepa", "Let it be known"), "add_political_power = 67 add_stability = 0.023 hidden_effect = { if = { limit = { has_dynamic_modifier = { modifier = mdr_dcg_pressure } } remove_dynamic_modifier = { modifier = mdr_dcg_pressure } } }")],
         pic="GFX_stock_market", comment="The defence worked")
    m.ev(3, ("La plata vuelve", "The Money Comes Back"),
         ("Un año de tasas por las nubes: comercios cerrados, obras paradas y, desde esta semana, fondos que vuelven a entrar. Falta decidir cuánto tardamos en aflojar.",
          "A year of sky-high rates: shops closed, works stopped and, since this week, funds coming back. What is left is how fast to loosen."),
         [O(("Bajar la tasa ya", "Cut rates now"), "add_stability = 0.023 hidden_effect = { " + currency(0.97) + " if = { limit = { has_dynamic_modifier = { modifier = mdr_dcg_pressure } } remove_dynamic_modifier = { modifier = mdr_dcg_pressure } } }", "base = 57",
            tt=("La economía respira; la moneda pierde un §R3%§!.", "The economy breathes; the currency loses §R3%§!.")),
          O(("Sostenerla seis meses más", "Keep it up six more months"), "add_timed_idea = { idea = mdr_dcg_dear_money days = 182 } add_timed_idea = { idea = mdr_dcg_credibility days = 1095 }", "base = 43",
            tt=("Seis meses más de crédito caro y tres años de fama de serios.", "Six more months of dear credit and three years of a serious reputation."))],
         pic="GFX_stock_market", comment="One year after raising rates")
    lift = ("if = { limit = { has_country_flag = mdr_capital_controls_active } clr_country_flag = mdr_capital_controls_active "
            "remove_ideas = mdr_capital_controls_1 remove_ideas = mdr_capital_controls_2 remove_ideas = mdr_capital_controls_3 }")
    m.ev(4, ("Dos años con la puerta cerrada", "Two Years Behind a Closed Door"),
         ("La fuga se frenó el primer día. Desde entonces creció un mercado paralelo, las empresas piden permiso para todo y los inversores nuevos preguntan cómo se sale antes de preguntar cómo se entra.",
          "The flight stopped on the first day. Since then a parallel market has grown, companies need a permit for everything and new investors ask how to get out before asking how to get in."),
         [O(("Abrir la puerta", "Open the door"), f"hidden_effect = {{ {lift} {currency(0.96)} }} add_stability = 0.013 add_timed_idea = {{ idea = mdr_dcg_credibility days = 730 }}",
            "base = 43 modifier = { factor = 2.3 has_elections = yes }", tt=("Se van los controles: la moneda cede un §R4%§! y vuelve la confianza.", "The controls go: the currency gives up §R4%§! and confidence returns.")),
          O(("Que sigan", "Keep them"), "add_political_power = 41", "base = 29 modifier = { factor = 3.1 has_elections = no }")],
         pic="GFX_banking_crisis", trigger="has_country_flag = mdr_capital_controls_active", comment="Two years of controls")
    m.ev(5, ("La última cuota del Fondo", "The Last Instalment to the Fund"),
         ("Tres años de misiones, planillas y ministros que repetían lo que venía escrito de Washington. Hay dos formas de terminar: pagar todo junto y despedirlos, o estirar los plazos y gastar la plata en otra cosa.",
          "Three years of missions, spreadsheets and ministers repeating what came written from Washington. There are two ways to end it: pay it all at once and see them off, or stretch the terms and spend the money elsewhere."),
         [O(("Pagar todo y despedirlos", "Pay it all and see them off"), f"add_political_power = 113 add_stability = 0.031 hidden_effect = {{ {money(-0.031)} {debt(-0.031)} set_temp_variable = {{ temp_opinion = 5 }} change_labour_unions_opinion = yes }}",
            "base = 43 modifier = { factor = 2.7 check_variable = { treasury_rate > 0 } } modifier = { add = 100 " + HIST + " OR = { original_tag = BRA original_tag = URG original_tag = HUN original_tag = LAT original_tag = IRE original_tag = POR } }",
            "set_temp_variable = { mdr_dcg_need = { value = gdp_total multiply = 0.031 } } check_variable = { treasury > mdr_dcg_need }",
            ("Cuesta §R3,1%§! del PIB del tesoro y baja la deuda en lo mismo.", "Costs §R3.1%§! of GDP from the treasury and cuts the debt by as much.")),
          O(("Estirar los plazos", "Stretch the terms"), "add_stability = -0.007", "base = 43")],
         pic="GFX_stock_market", comment="Three years after the loan")
    m.write_events("mdr_contagion_events")

    m.idea("mdr_dcg_dear_money", "recession", {"productivity_growth_modifier": -0.11, "production_speed_buildings_factor": -0.07},
           "Crédito caro", "Dear Money", "Con estas tasas nadie pide un préstamo para construir nada.", "At these rates nobody borrows to build anything.")
    m.idea("mdr_dcg_cheap_currency", "economic_road_idea", {"resource_export_multiplier_modifier": 0.13, "productivity_growth_modifier": 0.03, "consumer_goods_factor": 0.017},
           "Moneda barata", "Cheap Currency", "Lo nuestro se vende afuera como nunca. Lo de afuera no se puede pagar.", "Our goods sell abroad as never before. Foreign goods cannot be afforded.")
    m.idea("mdr_dcg_credibility", "economic_road_idea", {"receiving_investment_cost_modifier": -0.07, "political_power_factor": 0.03},
           "Fama de buen pagador", "A Reputation for Paying", "Cruzamos la tormenta sin trampas. Los que prestan se acuerdan.", "We crossed the storm without tricks. Lenders remember.")
    m.write_ideas("mdr_contagion_ideas")
    m.write("common/dynamic_modifiers/mdr_contagion_modifiers.txt",
            "mdr_dcg_pressure = { icon = GFX_idea_recession interest_rate_multiplier_modifier = mdr_dcg_rate productivity_growth_modifier = mdr_dcg_prod receiving_investment_cost_modifier = mdr_dcg_inv }")
    m.loc("mdr_dcg_pressure", "Contagio de la deuda", "Debt Contagion")
    m.loc("mdr_dcg_pressure_desc",
          "Los fondos huyen de todo lo que se parezca al país que cayó. Tasas, inversión y producción sufren hasta que pase, unos dieciocho meses.",
          "The funds run from anything that looks like the country that fell. Rates, investment and output suffer until it passes, some eighteen months.")

    # ---------------------------------------------------------------- calendar
    sched = ""
    for start, cond in ((date(2000, 1, 1), "NOT = { mdr_start_2020 = yes }"), (date(2020, 8, 17), "mdr_start_2020 = yes")):
        body = "".join(f"if = {{ limit = {{ country_exists = {src} }} {src} = {{ country_event = {{ id = mdr_dcg.{n} days = {days(start, when)} }} }} }} "
                       for n, src, when in wave_events if days(start, when) > 0)
        sched += f"if = {{ limit = {{ {cond} {HIST} }} {body}}} "
    m.write("common/on_actions/mdr_contagion_on_actions.txt",
            f"on_actions = {{ on_startup = {{ effect = {{ random_country = {{ {sched}}} }} }} on_monthly = {{ effect = {{ mdr_dcg_check = yes }} }} }}")
    m.write_loc("mdr_contagion")
    m.check_sprites(["GFX_idea_recession"])
    print("contagion:", len(m.events), "events,", len(WAVES), "historical waves")


if __name__ == "__main__":
    main()
