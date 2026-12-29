"""The dot-com bubble (Realpolitik), 2000 start only: the euphoria, the 3G licence sales, the crash and what each country does with the wreckage,
with results years later. Millennium Dawn already tells the burst itself for the United States (USA_econ_event.8), Germany (Germany_Mech.32,
so Germany only sells licences here) and Hong Kong (hongkong.12, left out).

Writes: common/dynamic_modifiers/mdr_dotcom_modifiers.txt, common/ideas/mdr_dotcom_ideas.txt, common/on_actions/mdr_dotcom_on_actions.txt,
events/mdr_dotcom_events.txt and the texts.
Run from the mod folder:  python herramientas/make_dotcom.py          (then anotar_eventos.py and make_diag_opciones.py)

With the historical rule a listed AI does what that government did (the tables below); with the dynamic one it chooses by its situation and
the crash comes at a random date.
"""
from mdr_gen import DYN, HIST, O, Mod

# tag: (exposure 0-3, the fever: fund/cool/leave, the crash: rescue/fail/reorient). Exposure of the United States is low because MD already hits it.
TECH = {
    "USA": (1, "cool", "fail"), "KOR": (3, "fund", "reorient"), "TAI": (3, "leave", "reorient"), "JAP": (2, "leave", "reorient"),
    "SIN": (2, "fund", "reorient"), "ISR": (3, "leave", "reorient"), "FIN": (3, "fund", "reorient"), "SWE": (3, "leave", "fail"),
    "CAN": (3, "leave", "fail"), "ENG": (2, "leave", "fail"), "FRA": (2, "fund", "rescue"), "HOL": (2, "leave", "fail"),
    "IRE": (2, "fund", "reorient"), "RAJ": (2, "leave", "reorient"), "ITA": (1, "leave", "fail"), "SPR": (1, "leave", "fail"),
    "MAY": (1, "fund", "rescue"), "PHI": (1, "leave", "fail"), "AST": (1, "leave", "fail"), "NRY": (1, "leave", "fail"),
    "SWI": (1, "leave", "fail"), "BRA": (1, "leave", "fail"), "CHI": (1, "leave", "reorient"),
}
# tag: (how the licences were given in 2000-2001: auction/fee/contest, days after 1 January 2000, what happened to the operators: rescue/share/leave)
LICENCES = {
    "ENG": ("auction", 110, "leave"), "HOL": ("auction", 200, "share"), "GER": ("auction", 215, "share"), "ITA": ("auction", 290, "share"),
    "SWI": ("auction", 340, "share"), "FRA": ("fee", 460, "rescue"), "SPR": ("contest", 75, "leave"), "FIN": ("contest", 90, "leave"),
    "SWE": ("contest", 340, "leave"), "NRY": ("contest", 330, "leave"), "JAP": ("contest", 185, "leave"),
}
OUTSOURCE = ("RAJ", "IRE", "PHI", "ISR")


def money(share):
    return f"set_temp_variable = {{ treasury_change = {{ value = gdp_total multiply = {share} }} }} modify_treasury_effect = yes"


def ai(ev, key, base, extra=""):
    return (f"base = {base} {extra} modifier = {{ factor = 0 has_country_flag = mdr_dot_listed NOT = {{ has_country_flag = mdr_dot_h{ev}_{key} }} }} "
            f"modifier = {{ add = 100 has_country_flag = mdr_dot_h{ev}_{key} }}")


def soften(f):
    return f"multiply_variable = {{ mdr_dot_prod = {f} }} multiply_variable = {{ mdr_dot_stab = {f} }} force_update_dynamic_modifier = yes"


def later(n, d, r=60):
    return f"country_event = {{ id = mdr_dot.{n} days = {d} random_days = {r} }}"


def main():
    m = Mod("mdr_dot", "make_dotcom.py")
    idea = lambda k, days: f"add_timed_idea = {{ idea = mdr_dot_{k} days = {days} }}"
    exp = lambda d: f"add_to_variable = {{ mdr_dot_exp = {d} }} clamp_variable = {{ var = mdr_dot_exp min = 0 max = 4 }}"

    # ---------------------------------------------------------------- the fever
    m.ev(1, ("La fiebre del punto com", "Dot-com Fever"),
         ("Empresas de seis meses, sin ventas y con un sitio web a medio hacer, valen en la bolsa más que un astillero. Todos tienen un primo que se hizo rico. Los ministros reciben a muchachos en zapatillas que hablan de una economía nueva donde ganar plata ya no hace falta.",
          "Six-month-old companies with no sales and a half-built website are worth more on the exchange than a shipyard. Everyone has a cousin who got rich. Ministers receive young people in sneakers who speak of a new economy where making money is no longer necessary."),
         [O(("Subirse: fondos públicos para las nuevas", "Jump in: public funds for start-ups"),
            f"add_political_power = 23 {idea('venture', 1095)} hidden_effect = {{ {money(-0.004)} {exp(1)} }}", ai(1, "fund", 29, "modifier = { factor = 2.1 check_variable = { gdp_per_capita > 19 } }"),
            tt=("Cuesta §R0,4%§! del PIB y da tres años de más investigación. Cuando pinche, va a doler más.", "Costs §R0.4%§! of GDP and gives three years of extra research. When it bursts, it will hurt more.")),
          O(("Enfriarlo antes de que explote", "Cool it before it bursts"),
            f"add_political_power = -43 hidden_effect = {{ {exp(-1)} set_temp_variable = {{ temp_opinion = -7 }} change_wall_street_opinion = yes }}", ai(1, "cool", 19),
            tt=("Cuesta capital político y enoja a los mercados. El golpe de después será menor.", "Costs political capital and angers the markets. The blow later will be smaller.")),
          O(("Que el mercado sepa lo que hace", "The market knows what it is doing"), "add_political_power = 11", ai(1, "leave", 51))],
         pic="GFX_stock_market", comment="Spring 2000")

    # ---------------------------------------------------------------- 3G licences
    sold = lambda share: f"hidden_effect = {{ {money(share)} set_country_flag = mdr_dot_telecom {later(5, 800, 120)} }}"
    m.ev(2, ("Licencias para el teléfono del futuro", "Licences for the Phone of the Future"),
         ("La tercera generación promete video en el bolsillo. Las operadoras juran que pagarían cualquier cosa por el aire, y Hacienda quiere creerles.",
          "The third generation promises video in your pocket. The operators swear they would pay anything for the airwaves, and the Treasury wants to believe them."),
         [O(("Subastarlas al mejor postor", "Auction them to the highest bidder"), sold(0.022), ai(2, "auction", 37),
            tt=("Entra el §G2,2%§! del PIB. Las operadoras quedan endeudadas y en un par de años van a volver.", "§G2.2%§! of GDP comes in. The operators are left in debt and will be back in a couple of years.")),
          O(("Precio fijo y alto", "A high fixed price"), sold(0.009), ai(2, "fee", 17),
            tt=("Entra el §G0,9%§! del PIB. Las operadoras quedan endeudadas.", "§G0.9%§! of GDP comes in. The operators are left in debt.")),
          O(("Concurso: que ganen los que más construyan", "A contest: whoever builds most wins"), f"{idea('networks', 1825)} hidden_effect = {{ {money(0.001)} }}", ai(2, "contest", 33),
            tt=("Casi no entra plata, pero las redes llegan antes: cinco años de más productividad.", "Hardly any money, but the networks come sooner: five years of extra productivity."))],
         pic="GFX_computer", comment="3G licences, 2000-2001")
    m.ev(5, ("La resaca de las operadoras", "The Operators' Hangover"),
         ("Pagaron fortunas por un teléfono con video que todavía no existe. Ahora las operadoras deben más que algunos países, frenan las obras y piden hablar con el ministro.",
          "They paid fortunes for a video phone that does not exist yet. Now the operators owe more than some countries, have stopped their works and ask to see the minister."),
         [O(("Rescatar a la operadora nacional", "Bail out the national operator"), f"add_political_power = -31 hidden_effect = {{ {money(-0.011)} }}", ai(5, "rescue", 23, "modifier = { factor = 2.3 check_variable = { treasury_rate > 0 } }"),
            tt=("Cuesta §R1,1%§! del PIB. Las obras siguen.", "Costs §R1.1%§! of GDP. The works go on.")),
          O(("Dejar que compartan redes y atrasen plazos", "Let them share networks and delay"), "add_political_power = -53", ai(5, "share", 41),
            tt=("Cuesta capital político: habrá que explicar por qué se cambian las reglas.", "Costs political capital: the change of rules will need explaining.")),
          O(("Firmaron, que cumplan", "They signed, let them pay"), idea("telecom_debt", 1095), ai(5, "leave", 29))],
         pic="GFX_stock_market", trigger="has_country_flag = mdr_dot_telecom", comment="Two years after the sale")

    # ---------------------------------------------------------------- the crash
    hit = (f"if = {{ limit = {{ NOT = {{ has_variable = mdr_dot_exp }} }} set_variable = {{ mdr_dot_exp = 1 }} }} "
           "set_variable = { mdr_dot_prod = { value = mdr_dot_exp multiply = -0.027 add = -0.017 } } "
           "set_variable = { mdr_dot_stab = { value = mdr_dot_exp multiply = -0.011 } } "
           "add_dynamic_modifier = { modifier = mdr_dot_slump days = 540 } force_update_dynamic_modifier = yes "
           "set_temp_variable = { treasury_change = { value = gdp_total multiply = -0.003 multiply = mdr_dot_exp } } modify_treasury_effect = yes")
    m.ev(3, ("Los escombros", "The Wreckage"),
         ("Se terminó. Las oficinas con metegol están en alquiler, los ahorros de media clase media se evaporaron y las fábricas de componentes apagan turnos porque los pedidos no llegan. La pregunta es qué se salva y para qué.",
          "It is over. The offices with table football are up for rent, half the middle class has seen its savings evaporate and component plants are dropping shifts because the orders do not come. The question is what to save and what for."),
         [O(("Rescatar a las empresas y los empleos", "Rescue the companies and the jobs"),
            f"add_political_power = -29 add_stability = 0.019 hidden_effect = {{ {money(-0.013)} {soften(0.47)} {later(6, 1100)} }}",
            ai(3, "rescue", 19, "modifier = { factor = 2.3 OR = { has_government = communism has_government = nationalist } } modifier = { factor = 0.3 check_variable = { mdr_debt_level > 1 } }"),
            tt=("Cuesta §R1,3%§! del PIB y queda menos de la mitad del golpe. Algunas de esas empresas no se van a levantar nunca.", "Costs §R1.3%§! of GDP and less than half of the blow is left. Some of those companies will never stand up again.")),
          O(("Que quiebren las que tengan que quebrar", "Let fail whoever must fail"),
            f"add_stability = -0.017 hidden_effect = {{ set_temp_variable = {{ temp_opinion = 5 }} change_international_bankers_opinion = yes {later(7, 1100)} }}",
            ai(3, "fail", 41),
            tt=("Se sufre el golpe entero. En tres años se verá qué quedó en pie.", "The whole blow is taken. In three years we will see what is left standing.")),
          O(("Reorientar: banda ancha, ciencia y servicios", "Redirect: broadband, science and services"),
            f"add_political_power = -47 hidden_effect = {{ {money(-0.009)} {soften(0.73)} {later(8, 1400)} }}",
            ai(3, "reorient", 31, "modifier = { factor = 0.3 check_variable = { mdr_debt_level > 1 } } modifier = { factor = 2.1 check_variable = { gdp_per_capita > 19 } }"),
            tt=("Cuesta §R0,9%§! del PIB y amortigua un poco. La inversión rinde en unos cuatro años.", "Costs §R0.9%§! of GDP and cushions a little. The investment pays off in about four years."))],
         pic="GFX_computer", imm=hit, comment="The response")
    m.ev(6, ("Las empresas que no terminan de morir", "The Companies That Will Not Die"),
         ("Tres años después, las rescatadas siguen abiertas: pagan sueldos, no pagan deudas y los bancos les renuevan los préstamos para no anotar la pérdida.",
          "Three years on, the rescued firms are still open: they pay wages, do not pay debts and the banks roll their loans over so as not to book the loss."),
         [O(("Cortarles el oxígeno", "Cut off their oxygen"), f"add_stability = -0.023 {idea('rebirth', 1095)}", ai(6, "cut", 47, "modifier = { factor = 0.4 has_elections = yes }"),
            tt=("Duele ahora, y libera gente y capital para empresas mejores.", "It hurts now, and frees people and capital for better firms.")),
          O(("Seguir sosteniéndolas", "Keep propping them up"), idea("zombies", 1825), ai(6, "keep", 41))],
         pic="GFX_stock_market", comment="Three years after a rescue")
    m.ev(7, ("Lo que quedó en pie", "What Was Left Standing"),
         ("Quebró casi todo lo que no vendía nada. Lo que sobrevivió vende de verdad, y hay miles de programadores con experiencia, cable enterrado de sobra y oficinas baratas.",
          "Almost everything that sold nothing went under. What survived really sells, and there are thousands of seasoned programmers, plenty of buried cable and cheap offices."),
         [O(("Facilitar que vuelvan a empezar", "Make it easy to start again"), f"add_political_power = -37 {idea('rebirth', 1460)}", "base = 61",
            tt=("Cuatro años de más investigación y productividad.", "Four years of extra research and productivity.")),
          O(("Ya tuvimos bastante de eso", "We have had enough of that"), "add_stability = 0.017", "base = 23")],
         pic="GFX_computer", comment="Three years after letting them fail")
    m.ev(8, ("La cosecha de los cables", "The Harvest of the Cables"),
         ("Cuatro años de obras y becas. La banda ancha llegó a los pueblos, y las empresas que nacen ahora venden cosas que antes no existían.",
          "Four years of works and grants. Broadband reached the villages, and the firms born now sell things that did not exist before."),
         [O(("Salir a exportar tecnología", "Go out and export technology"), idea("hub", 2555), "base = 50",
            tt=("Siete años de más exportaciones y productividad.", "Seven years of extra exports and productivity.")),
          O(("Volcarlo en escuelas y universidades", "Pour it into schools and universities"), idea("schools", 2555), "base = 43 modifier = { factor = 2.1 check_variable = { gdp_per_capita < 13 } }",
            tt=("Siete años de más investigación.", "Seven years of extra research."))],
         pic="GFX_computer", comment="Four years after redirecting")

    # ---------------------------------------------------------------- outsourcing
    m.ev(4, ("Alguien atiende el teléfono del otro lado del mundo", "Someone Answers the Phone Across the World"),
         ("Las empresas ricas tienen que recortar y descubrieron que un programa se escribe igual de bien a diez mil kilómetros, por un quinto del precio.",
          "Rich companies have to cut costs and have found that a program is written just as well ten thousand kilometres away, for a fifth of the price."),
         [O(("Abrirles la puerta: parques tecnológicos y menos impuestos", "Open the door: tech parks and lower taxes"), f"add_political_power = -41 {idea('outsourcing', 2190)} hidden_effect = {{ {money(-0.003)} }}",
            "base = 61 modifier = { add = 100 has_country_flag = mdr_dot_listed }", tt=("Cuesta §R0,3%§! del PIB y da seis años de más productividad.", "Costs §R0.3%§! of GDP and gives six years of extra productivity.")),
          O(("Primero la industria de casa", "Home industry first"), "add_stability = 0.013", "base = 19 modifier = { factor = 0 has_country_flag = mdr_dot_listed }")],
         pic="GFX_computer", comment="Offshoring, 2001")

    # ---------------------------------------------------------------- the burst itself (hidden, on the United States)
    crash = ""
    for tag in TECH:
        out = f" {later(4, 420)}" if tag in OUTSOURCE else ""
        crash += f"if = {{ limit = {{ country_exists = {tag} }} {tag} = {{ {later(3, 290)}{out} }} }} "
    listed = " ".join(f"NOT = {{ original_tag = {t} }}" for t in TECH)
    crash += f"every_country = {{ limit = {{ is_ai = no check_variable = {{ gdp_per_capita > 15 }} {listed} }} {later(3, 290)} }} "
    m.ev(9, hidden=True, imm="set_global_flag = mdr_dot_burst " + crash, comment="The Nasdaq peaks: everybody's bill arrives some months later")
    m.write_events("mdr_dotcom_events")

    # ---------------------------------------------------------------- spirits
    P, R, X = "productivity_growth_modifier", "research_speed_factor", "resource_export_multiplier_modifier"
    for k, pic, mods, es, en, des, den in (
            ("venture", "internet_icon", {R: 0.023}, "Capital para las nuevas", "Venture Money", "El Estado pone plata donde antes no miraba.", "The State puts money where it never looked."),
            ("networks", "internet_icon", {P: 0.03}, "Redes antes que caja", "Networks Before Cash", "Las antenas se levantaron sin deudas encima.", "The masts went up with no debt behind them."),
            ("telecom_debt", "debt", {P: -0.043, "production_speed_buildings_factor": -0.05}, "Operadoras ahogadas", "Drowning Operators", "Pagaron el aire y no les quedó para las antenas.", "They paid for the air and had nothing left for the masts."),
            ("zombies", "recession", {P: -0.067}, "Empresas zombis", "Zombie Companies", "Ni vivas ni muertas, se comen el crédito de las demás.", "Neither alive nor dead, they eat up the credit of the rest."),
            ("rebirth", "economic_road_idea", {R: 0.037, P: 0.043}, "Segunda ola", "Second Wave", "De los escombros salen empresas que esta vez venden algo.", "Out of the rubble come firms that this time sell something."),
            ("hub", "internet_icon", {P: 0.057, X: 0.07}, "Polo tecnológico", "Technology Hub", "Lo que se diseña acá se compra en todas partes.", "What is designed here is bought everywhere."),
            ("schools", "internet_icon", {R: 0.043}, "Aulas conectadas", "Connected Classrooms", "Una generación que aprendió con banda ancha.", "A generation that learned on broadband."),
            ("outsourcing", "economic_road_idea", {P: 0.063}, "La oficina del mundo", "The World's Back Office", "Torres de vidrio que trabajan de noche, con la hora de Nueva York.", "Glass towers that work all night, on New York time.")):
        m.idea("mdr_dot_" + k, pic, mods, es, en, des, den)
    m.write_ideas("mdr_dotcom_ideas")
    m.write("common/dynamic_modifiers/mdr_dotcom_modifiers.txt", f"mdr_dot_slump = {{ icon = GFX_idea_recession {P} = mdr_dot_prod stability_factor = mdr_dot_stab }}")
    m.loc("mdr_dot_slump", "Resaca puntocom", "Dot-com Hangover")
    m.loc("mdr_dot_slump_desc", "La burbuja pinchó. Cuanto más habíamos apostado a la tecnología, más pesa. Dura unos dieciocho meses.",
          "The bubble has burst. The more we had bet on technology, the heavier it weighs. It lasts some eighteen months.")

    # ---------------------------------------------------------------- calendar
    start = ""
    for i, tag in enumerate(dict.fromkeys([*TECH, *LICENCES])):
        flags, evs = [], []
        if tag in TECH:
            e, fever, resp = TECH[tag]
            start_exp = f"set_variable = {{ mdr_dot_exp = {e} }} "
            flags += [f"mdr_dot_h1_{fever}", f"mdr_dot_h3_{resp}", "mdr_dot_h6_keep" if resp == "rescue" else "mdr_dot_h6_cut"]
            evs.append(f"country_event = {{ id = mdr_dot.1 days = {24 + i % 7 * 4} }}")
        else:
            start_exp = ""
        if tag in LICENCES:
            how, day, after = LICENCES[tag]
            flags += [f"mdr_dot_h2_{how}", f"mdr_dot_h5_{after}"]
            evs.append(f"country_event = {{ id = mdr_dot.2 days = {day} }}")
        hist = "set_country_flag = mdr_dot_listed " + " ".join(f"set_country_flag = {f}" for f in flags)
        start += f"if = {{ limit = {{ country_exists = {tag} }} {tag} = {{ {start_exp}if = {{ limit = {{ {HIST} }} {hist} }} {' '.join(evs)} }} }} "
    start += (f"USA = {{ if = {{ limit = {{ {DYN} }} country_event = {{ id = mdr_dot.9 days = 60 random_days = 700 }} }} "
              "else = { country_event = { id = mdr_dot.9 days = 75 } } } ")
    m.write("common/on_actions/mdr_dotcom_on_actions.txt",
            f"on_actions = {{ on_startup = {{ effect = {{ random_country = {{ if = {{ limit = {{ NOT = {{ mdr_start_2020 = yes }} }} {start}}} }} }} }} }}")
    m.write_loc("mdr_dotcom")
    m.check_sprites(["GFX_idea_recession"])
    print("dot-com:", len(m.events), "events,", len(TECH), "tech economies,", len(LICENCES), "licence sales")


if __name__ == "__main__":
    main()
