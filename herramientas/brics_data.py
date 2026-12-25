"""BRICS: tables read by make_orgs.py (format in org_base.py). Millennium Dawn owns the membership (ideas RAJ_BRICS*, BRICS_join...); for the AI it is
never a faction (mdr_ai_bloc_blocked)."""
from mdr_gen import HIST, O, influence
from org_base import money, new_laws, plain_flag, two

K, FILE, CAMEL, PAGE = "mdr_bri", "brics", "MdrBri", 3
NAME, OF, IN = ("BRICS", "BRICS"), ("de los BRICS", "of BRICS"), ("en los BRICS", "in BRICS")
SHORT, TITLE = ("los BRICS", "BRICS"), ("BRICS", "BRICS")
SRC, MEMBER = "global.BRICS_full_members", "has_idea = RAJ_BRICS"
JOIN, LEAVE = "BRICS_join = yes", "if = { limit = { has_idea = RAJ_BRICS } remove_ideas = RAJ_BRICS }"
ICON, EMBLEM = "bricks", "gfx/interface/goals/00_organizations/GFX_brics.dds"
COLORS = ((24, 40, 58), (30, 66, 78), (236, 238, 232), (196, 150, 62))       # header top and bottom, face of the button, line
FLAG = plain_flag(EMBLEM, (246, 247, 244), "BRICS", (32, 52, 74), 22)
ROWS, CRISIS, BREACH, SUSP = 6, False, None, None
BORN = dict(date="2009.6.16", by="check_variable = { global.BRICS_full_members^num > 1 }", tags="BRA SOV RAJ CHI",
    eff="""if = { limit = { NOT = { has_idea = RAJ_BRICS } } add_ideas = RAJ_BRICS }
        if = { limit = { original_tag = RAJ NOT = { has_dynamic_modifier = { modifier = RAJ_brics_leadership } } } BRICS_update_brics_strength = yes add_dynamic_modifier = { modifier = RAJ_brics_leadership } }""",
    title="La primera cumbre|The First Summit",
    text="Un banquero de Nueva York inventó la sigla en 2001 para vender fondos. Ocho años después, en Ekaterimburgo, los cuatro países deciden usarla en serio.\\n\\nNo hay tratado, ni sede, ni ejército: solo una mesa y las ganas de no pedir permiso.|A New York banker made up the acronym in 2001 to sell funds. Eight years later, in Yekaterinburg, the four countries decide to use it in earnest.\\n\\nThere is no treaty, no head office and no army: just a table, and a wish to stop asking for permission.",
    soon="Los BRICS todavía no existen.\\n\\nPor ahora son cuatro letras en un informe de un banco de inversión, que ni siquiera se publicó. La primera cumbre será en Ekaterimburgo, el 16 de junio de 2009, salvo que India los reúna antes.|BRICS does not exist yet.\\n\\nFor now it is four letters in an investment bank report that has not even been published. The first summit will be held in Yekaterinburg on 16 June 2009, unless India brings them together earlier.")
HANDOVER, CHAIR20, COUNT20 = 1, "SOV", 5
CHAIRS = {2009: "SOV", 2010: "BRA", 2011: "CHI", 2012: "RAJ", 2013: "SAF", 2014: "BRA", 2015: "SOV", 2016: "RAJ", 2017: "CHI", 2018: "SAF", 2019: "BRA", 2020: "SOV", 2021: "RAJ",
          2022: "CHI", 2023: "SAF", 2024: "SOV", 2025: "BRA", 2026: "RAJ", 2027: "CHI"}
ROTATION = "BRA SOV RAJ CHI SAF EGY ETH PER UAE IND".split()
RULES = [(0, "consensus")]
INIT = dict(CHI=71, SOV=73, RAJ=54, BRA=57, SAF=63, PER=77, EGY=53, ETH=61, UAE=47, IND=49, SAU=43, ARG=51)
INIT20 = dict(CHI=74, SOV=78, RAJ=46, BRA=43, SAF=66)
TARGET = [("original_tag = RAJ", 51), ("has_government = communism", 66), ("has_government = nationalist", 57), ("has_government = democratic", 44)]
PARTNER = "OR = { has_idea = RAJ_BRICS_associate has_idea = RAJ_BRICS_observer }"
PARTNER_NAME, PARTNER_LIST = "§Ypaís socio§!|§Ypartner country§!", "Países socios (sin voto)|Partner countries (no vote)"
CANDS = "RAJ BRA SOV CHI SAF EGY ETH PER UAE IND SAU ARG KAZ TUR BLR UZB CUB ALG VEN BOL MAY SIA UGA NIG VIE"
JOINS = [("2010.12.24", "SAF", 0), ("2023.8.24", "EGY", 24), ("2023.8.24", "ETH", 24), ("2023.8.24", "PER", 24), ("2023.8.24", "UAE", 24), ("2023.8.24", "ARG", 24), ("2025.1.6", "IND", 24)]
REFUSE = [("ARG", HIST), ("SAU", HIST)]       # Argentina said no in December 2023; Saudi Arabia never answered
_p = "BRICS_join_associate = yes"
GRANTS = [("2025.1.1", t, _p) for t in "BLR BOL KAZ CUB MAY SIA UGA UZB".split()] + [("2025.1.17", "NIG", _p), ("2025.6.13", "VIE", _p)]
DREAM, MONTHLY = 2014, ""

CATS = {
    "INS": ((204, 222, 238), ("Azul", "Blue"), ("Organización y miembros", "Structure and members")),
    "FIN": ((242, 231, 184), ("Amarillo", "Yellow"), ("Moneda y finanzas", "Money and finance")),
    "COM": ((186, 217, 186), ("Verde", "Green"), ("Comercio", "Trade")),
    "ENE": ((206, 192, 214), ("Violeta", "Purple"), ("Energía y clima", "Energy and climate")),
    "TEC": ((240, 212, 176), ("Naranja", "Orange"), ("Ciencia y tecnología", "Science and technology")),
    "GEO": ((238, 190, 184), ("Rojo", "Red"), ("Política mundial", "World politics")),
}
LAWS, L = new_laws()
L(1, "INS", "Cumbre anual|Annual summit", "Cumbre anual de jefes de Estado|Annual Summit of Heads of State",
  "Una vez por año, en casa de uno distinto, con foto de manos entrelazadas incluida.|Once a year, at a different home each time, joined-hands photo included.", h="start", mods={"political_power_factor": 0.011})
L(2, "INS", "Sherpas y plan de acción|Sherpas and action plan", "Sherpas y Plan de Acción de Sanya|Sherpas and the Sanya Action Plan",
  "Los negociadores que cargan los papeles hasta la cumbre ahora tienen agenda propia todo el año.|The negotiators who carry the papers up to the summit now have an agenda of their own all year round.", [1], h="2011.4.14", mods={"political_power_factor": 0.007}, c=1)
L(3, "FIN", "Más votos en el FMI|More IMF votes", "Reclamo común por la reforma del FMI|Joint Push for IMF Reform",
  "Bélgica pesa casi lo mismo que Brasil en Washington. Los cinco lo dicen a la vez, y esta vez se escucha.|Belgium weighs almost as much as Brazil in Washington. The members say so all at once, and this time it is heard.", [1], h="2010.4.15", mods={"foreign_influence_modifier": 0.017}, c=1)
L(4, "FIN", "Crédito en moneda local|Local currency credit", "Acuerdo de crédito en monedas locales|Local Currency Credit Agreement",
  "Los bancos de desarrollo se prestan en rupias, reales y yuanes. El dólar deja de cobrar peaje en cada factura.|The development banks lend to each other in rupees, reais and yuan. The dollar stops charging a toll on every invoice.", [2], h="2012.3.29", mods={"interest_rate_multiplier_modifier": -0.07, "trade_opinion_factor": 0.03})
L(5, "FIN", "Nuevo Banco de Desarrollo|New Development Bank", "Nuevo Banco de Desarrollo|New Development Bank",
  "Cien mil millones de capital, sede en Shanghái y ningún veto para nadie. Habilita la pestaña Banco: aportes, créditos y deudas.|A hundred billion in capital, headquarters in Shanghai and no veto for anyone. Enables the Bank tab: contributions, loans and debts.",
  [4], h="2014.7.15", hard=3, mods={"production_speed_infrastructure_factor": 0.05, "interest_rate_multiplier_modifier": -0.07}, on="add_to_variable = { global.@_bank = 7.3 }", c=2, big=True, md="country_exists = RAJ RAJ = { has_idea = RAJ_BRICS_bank }")
L(6, "FIN", "Fondo de Reservas (CRA)|Reserve pool (CRA)", "Acuerdo de Reservas de Contingencia|Contingent Reserve Arrangement",
  "Otros cien mil millones, para el día en que falten dólares. China pone 41 y puede retirar la mitad; Sudáfrica pone 5 y puede retirar 10.|Another hundred billion, for the day dollars run short. China puts in 41 and may draw half; South Africa puts in 5 and may draw 10.",
  [5], h="2014.7.15", hard=5, mods={"interest_rate_multiplier_modifier": -0.13, "stability_factor": 0.007}, c=1)
L(30, "FIN", "Garantías del banco|Bank guarantees", "Garantías Multilaterales del Nuevo Banco|Multilateral Guarantees of the New Bank",
  "El banco sale de garante para que el dinero privado se anime con puertos y represas.|The bank stands surety so that private money dares to touch ports and dams.", [5], h="2025.7.6", mods={"receiving_investment_cost_modifier": -0.02}, c=1)
L(29, "FIN", "Calificadora propia|Own rating agency", "Agencia calificadora de los BRICS|BRICS Credit Rating Agency",
  "Tres oficinas de Manhattan deciden cuánto paga cada país por endeudarse. ¿Y si hubiera una cuarta, en otra calle?|Three offices in Manhattan decide what each country pays to borrow. What if there were a fourth one, on another street?", [5], lean=(-5, 9), hard=9, tags={"RAJ": 7}, mods={"interest_rate_multiplier_modifier": -0.09})
L(7, "FIN", "Pagos sin SWIFT|Payments without SWIFT", "Iniciativa de pagos transfronterizos|Cross-Border Payments Initiative",
  "Mensajes entre bancos que no pasan por Bélgica ni los lee Washington. Un país expulsado de SWIFT sufre menos.|Bank messages that do not go through Belgium and are not read in Washington. A country thrown out of SWIFT suffers less.",
  [[4], [6]], h="2024.10.23", lean=(-7, 11), hard=7, tags={"SOV": 17, "PER": 17}, mods={"trade_opinion_factor": 0.03, "resource_export_multiplier_modifier": 0.013}, c=1)
L(8, "FIN", "Moneda común|Common currency", "La Unidad: moneda de cuenta común|The Unit: a Common Currency of Account",
  "Cuarenta por ciento oro, sesenta por ciento monedas de los socios, cien por ciento discusión sobre quién manda en el banco central.|Forty per cent gold, sixty per cent members' currencies, a hundred per cent argument about who runs the central bank.",
  [7, 5], [9], lean=(-7, 9), hard=31, tags={"RAJ": -23, "SOV": 11, "BRA": 5}, mods={"interest_rate_multiplier_modifier": -0.23, "foreign_influence_modifier": 0.023}, c=3, big=True, md="country_exists = RAJ RAJ = { has_idea = RAJ_BRICS_cur }",
  on="if = { limit = { country_exists = USA } USA = { for_each_scope_loop = { array = global.@_mem add_opinion_modifier = { target = PREV modifier = mdr_org_insulted } } } }")
L(9, "FIN", "Comercio en yuanes|Trade in yuan", "El yuan como moneda del bloque|The Yuan as the Bloc's Currency",
  "Ya se compra petróleo ruso en yuanes; se trata de admitirlo. Nueva Delhi no piensa admitirlo.|Russian oil is already bought in yuan; it is a matter of admitting it. New Delhi has no intention of admitting it.",
  [7], [8], lean=(-9, 7), hard=23, tags={"CHI": 41, "RAJ": -37, "SOV": 9}, mods={"interest_rate_multiplier_modifier": -0.13, "trade_opinion_factor": 0.05},
  on="if = { limit = { country_exists = CHI } for_each_scope_loop = { array = global.@_mem if = { limit = { NOT = { tag = CHI } } " + influence("CHI", "THIS", 2.7) + " } } }")
L(10, "COM", "Asociación económica|Economic partnership", "Estrategia de Asociación Económica|Strategy for Economic Partnership",
  "Ufá, 2015: treinta páginas de verbos en futuro. Algunos se conjugaron.|Ufa, 2015: thirty pages of verbs in the future tense. Some were conjugated.", [2], h="2015.7.9", mods={"productivity_growth_modifier": 0.002, "trade_opinion_factor": 0.02}, c=1)
L(12, "COM", "Aduana digital|Digital customs", "Facilitación del comercio y ventanilla única|Trade Facilitation and Single Window",
  "Un certificado electrónico en vez de once sellos. El funcionario de los sellos pide que se estudie mejor.|One electronic certificate instead of eleven stamps. The official in charge of the stamps asks for further study.", [10], h="2017.9.4", mods={"tax_gain_multiplier_modifier": 0.007, "corruption_cost_factor": -0.02})
L(11, "COM", "Bolsa de granos|Grain exchange", "Bolsa de Granos de los BRICS|BRICS Grain Exchange",
  "Producen casi la mitad del trigo y el arroz del mundo y miran el precio en Chicago. Rusia propone mirar otra pantalla.|They grow almost half the world's wheat and rice and check the price in Chicago. Russia suggests looking at another screen.",
  [10], h="2024.10.23", lean=(0, 7), hard=5, tags={"SOV": 19}, mods={"resource_export_multiplier_modifier": 0.017}, c=1)
L(14, "COM", "Minerales críticos|Critical minerals", "Bolsa de metales y minerales críticos|Metals and Critical Minerals Exchange",
  "Tierras raras, platino, litio y manganeso en una sola pizarra. Los fabricantes de autos eléctricos toman nota.|Rare earths, platinum, lithium and manganese on a single board. The makers of electric cars take note.",
  [11], lean=(-3, 9), hard=13, tags={"CHI": -9}, mods={"resource_export_multiplier_modifier": 0.029}, c=1)
L(13, "COM", "Libre comercio|Free trade", "Zona de libre comercio de los BRICS|BRICS Free Trade Area",
  "Cinco economías que venden lo mismo a los mismos clientes, más una que fabrica todo. India pregunta quién le va a comprar a India.|Several economies selling the same things to the same customers, plus one that makes everything. India asks who will buy from India.",
  [12], hard=27, tags={"CHI": 31, "RAJ": -27, "BRA": -9}, mods={"productivity_growth_modifier": 0.005, "trade_opinion_factor": 0.07, "production_speed_industrial_complex_factor": -0.03}, c=2, big=True)
L(15, "ENE", "Plataforma energética|Energy platform", "Plataforma de investigación en energía|Energy Research Cooperation Platform",
  "Los que venden gas y los que lo queman comparten estadísticas. Ya es más de lo que hacían antes.|Those who sell gas and those who burn it share statistics. That is already more than they used to do.", [10], h="2018.7.26", mods={"energy_gain_multiplier": 0.013, "research_speed_factor": 0.005})
L(16, "ENE", "Finanzas del clima|Climate finance", "Marco de financiamiento climático|Climate Finance Framework",
  "El que contaminó primero, que pague primero. La frase está en los once idiomas del comunicado.|Whoever polluted first should pay first. The sentence is in every language of the communiqué.", [15, 5], h="2025.7.7", mods={"energy_use_multiplier": -0.013, "foreign_influence_modifier": 0.009}, c=1)
L(21, "TEC", "Universidad en red|Network university", "Universidad en Red y red de universidades|Network University",
  "Un título de posgrado que vale en San Pablo, Tomsk y Pretoria. Los estudiantes descubren el invierno siberiano.|A postgraduate degree valid in São Paulo, Tomsk and Pretoria. Students discover the Siberian winter.", [2], h="2015.11.18", mods={"research_speed_factor": 0.009})
L(17, "TEC", "Satélites compartidos|Shared satellites", "Constelación de satélites de observación|Remote Sensing Satellite Constellation",
  "Seis satélites que ya estaban arriba empiezan a pasarse las fotos: incendios, cosechas, inundaciones.|Six satellites already up there start sharing their pictures: fires, harvests, floods.", [21], h="2021.8.18", mods={"research_speed_factor": 0.007, "stability_factor": 0.005})
L(18, "TEC", "Centro de vacunas|Vaccine centre", "Centro de Investigación y Desarrollo de Vacunas|Vaccine Research and Development Centre",
  "La farmacia del mundo está en Hyderabad; las dosis, durante la pandemia, estaban en otra parte.|The world's pharmacy is in Hyderabad; the doses, during the pandemic, were somewhere else.", [21], h="2022.3.22", mods={"research_speed_factor": 0.007, "social_cost_multiplier_modifier": -0.02}, c=1)
L(19, "TEC", "Cable submarino|Submarine cable", "Cable submarino de los BRICS|BRICS Submarine Cable",
  "De Vladivostok a Fortaleza por el fondo del mar, sin tocar Miami. Anunciado en 2013; el fondo del mar sigue esperando.|From Vladivostok to Fortaleza along the sea floor, without touching Miami. Announced in 2013; the sea floor is still waiting.", [5, 21], hard=7, mods={"research_speed_factor": 0.011, "productivity_growth_modifier": 0.002}, c=1)
L(20, "TEC", "Reglas para la IA|AI rules", "Declaración sobre inteligencia artificial|Statement on Artificial Intelligence",
  "Que las reglas de las máquinas no las escriban solo dos costas de un mismo país.|The rules of the machines should not be written only by two coasts of the same country.", [17], h="2025.7.6", mods={"research_speed_factor": 0.007, "foreign_influence_modifier": 0.007})
L(22, "GEO", "Consejo empresarial|Business council", "Consejo empresarial y centros de estudio|Business Council and Think Tanks",
  "Cinco empresarios por país con derecho a queja ante el presidente. Durban, marzo de 2013.|Five businessmen per country with the right to complain to the president. Durban, March 2013.", [2], h="2013.3.27", mods={"receiving_investment_cost_modifier": -0.017})
L(23, "GEO", "Lucha antiterrorista|Counter-terrorism", "Estrategia antiterrorista|Counter-Terrorism Strategy",
  "Se condena el terrorismo en todas sus formas. La lista de formas ocupó tres meses de negociación entre Nueva Delhi y Pekín.|Terrorism is condemned in all its forms. The list of forms took New Delhi and Beijing three months to negotiate.", [22], h="2020.11.17", mods={"police_cost_multiplier_modifier": -0.03, "drift_defence_factor": 0.03})
L(24, "INS", "Ampliación|Expansion", "La ampliación de Johannesburgo|The Johannesburg Expansion",
  "Seis invitados de una vez. La sigla ya no alcanza, pero nadie se anima a cambiarla. Habilita votar el ingreso de nuevos miembros con fecha real.|Six guests at once. The acronym no longer fits, but nobody dares change it. New members then come up for a vote on their real dates.",
  [10], h="2023.8.24", lean=(-5, 7), hard=9, tags={"RAJ": -7, "BRA": -5, "CHI": 13}, mods={"foreign_influence_modifier": 0.023, "trade_opinion_factor": 0.03}, c=1, big=True)
L(25, "INS", "Países socios|Partner countries", "Categoría de país socio (Kazán)|Partner Country Category (Kazan)",
  "Una sala de espera con alfombra. Trece países sacan número en Kazán.|A waiting room with a carpet. Thirteen countries take a number in Kazan.", [24], h="2024.10.23", mods={"foreign_influence_modifier": 0.017})
L(26, "INS", "Secretaría permanente|Permanent secretariat", "Secretaría permanente|Permanent Secretariat",
  "Un edificio, un organigrama y alguien que atienda el teléfono entre cumbre y cumbre. Hasta ahora el archivo viaja en la valija del que preside.|A building, an organisation chart and someone to answer the phone between summits. So far the archive travels in the chair's suitcase.", [2, 24], hard=13, tags={"RAJ": -7, "SOV": 5}, mods={"political_power_factor": 0.013, "bureaucracy_cost_multiplier_modifier": 0.05}, c=2)
L(27, "GEO", "Asientos en el Consejo|Security Council seats", "Apoyo a nuevos asientos en el Consejo de Seguridad|Support for New Security Council Seats",
  "India, Brasil y Sudáfrica quieren la silla. China y Rusia ya tienen la suya y elogian mucho la paciencia.|India, Brazil and South Africa want the chair. China and Russia already have theirs, and praise patience highly.",
  [22], hard=17, tags={"CHI": -29, "SOV": -9, "RAJ": 41, "BRA": 41, "SAF": 41, "EGY": -13, "ETH": -13}, mods={"foreign_influence_modifier": 0.029, "political_power_factor": 0.009}, c=2, big=True)
L(28, "GEO", "Contra las sanciones|Against sanctions", "Rechazo a las sanciones unilaterales|Rejection of Unilateral Sanctions",
  "Una sanción que no votó la ONU es la opinión de un país con buena letra. Lo firman los que la sufren y los que hacen negocio con ellos.|A sanction the UN did not vote is one country's opinion in fine handwriting. Signed by those who suffer it and by those who trade with them.",
  [24], h="2024.10.23", lean=(-11, 13), hard=7, tags={"SOV": 23, "PER": 29, "CHI": 9}, mods={"trade_opinion_factor": 0.03, "drift_defence_factor": 0.05}, c=1,
  on="if = { limit = { country_exists = USA } USA = { random_scope_in_array = { array = global.@_mem limit = { @_is_president = yes } PREV = { add_opinion_modifier = { target = PREV modifier = mdr_org_insulted } } } } }")

def _o(name, desc, pic, mods, law=0, first="CHI", now=None):
    return dict(name=two(name), desc=two(desc), pic=pic, mods=mods, law=law, first=first, now=now or first)
OFFICES = {
    1: _o("Presidencia|Chairmanship", "Rota el 1 de enero en el orden de la sigla. Quien preside organiza la cumbre y propone normas por 25 de poder político en vez de 75.|Rotates on 1 January in the order of the acronym. The chair hosts the summit and tables decisions for 25 political power instead of 75.", "bricks", {"political_power_factor": 0.03}),
    2: _o("Presidencia del banco|Bank presidency", "Firma los créditos desde el piso 36 de la torre de Shanghái. Nuestros préstamos salen por el doble.|Signs the loans from the 36th floor of the Shanghai tower. Our own loans are twice as large.", "bricks_bank", {"interest_rate_multiplier_modifier": -0.11}, 5, "RAJ", "BRA"),
    3: _o("Fondo de Reservas|Reserve pool", "Decide quién puede pedir dólares prestados un viernes a la noche.|Decides who may borrow dollars on a Friday night.", "international_bankers", {"stability_factor": 0.009}, 6, "CHI", "SAF"),
    4: _o("Consejo empresarial|Business council", "Sienta a los empresarios en la mesa de los presidentes.|Seats the businessmen at the presidents' table.", "generic_trade", {"receiving_investment_cost_modifier": -0.03}, 22, "SAF", "SOV"),
    5: _o("Plataforma energética|Energy platform", "Junta a los que venden petróleo con los que lo compran con descuento.|Brings together those who sell oil and those who buy it at a discount.", "oil_profits", {"energy_gain_multiplier": 0.02}, 15, "SOV", "SOV"),
    6: _o("Centro de vacunas|Vaccine centre", "Laboratorios de cinco países y una sola heladera.|Laboratories of five countries and a single fridge.", "health_care", {"research_speed_factor": 0.011}, 18, "SAF"),
    7: _o("Universidad en red|Network university", "Elige las becas y el lugar del próximo congreso.|Chooses the scholarships and the place of the next congress.", "internet_icon", {"research_speed_factor": 0.009}, 21, "SOV", "CHI"),
}

FUND = dict(law=5, give=1.7, loan=2.7, rate=1.11, boss=2, rich=41, bank20=11.3, who="",
    title="Nuevo Banco de Desarrollo|New Development Bank",
    note="Presta para rutas, puertos y energía sin pedir reformas a cambio. El Fondo de Reservas baja la tasa de todos.|Lends for roads, ports and energy without asking for reforms in return. The reserve pool lowers everybody's rate.",
    off=("La torre de Shanghái es todavía un pozo con grúas.", "The Shanghai tower is still a pit with cranes."),
    toggles=[
        dict(idea="@_local", law=4, pic="currency_brazilian_real", btn="Pagar en monedas locales|Pay in local currencies", btn2="Volver al dólar|Back to the dollar", tt="Cobramos y pagamos en la moneda del vecino: tasa más baja y mejor comercio entre socios, y algo menos de recaudación por el cambio.|We charge and pay in the neighbour's currency: a lower rate and better trade among members, and slightly less revenue from the exchange.",
             name=("Pagos en monedas locales", "Payments in Local Currencies"), desc=("La factura dice rupias y el banco no se desmaya.", "The invoice says rupees and the bank does not faint."), mods={"interest_rate_multiplier_modifier": -0.23, "trade_opinion_factor": 0.04, "tax_gain_multiplier_modifier": -0.007},
             ai="check_variable = { @_c > 52 } NOT = { has_government = democratic }", ai_off="check_variable = { @_c < 41 }"),
        dict(idea="@_unit", law=8, pic="eco_currency_icon", btn="Adoptar la Unidad|Adopt the Unit", btn2="Dejar la Unidad|Drop the Unit", tt="Usamos la moneda de cuenta común: tasa bastante más baja y más influencia afuera, menos poder político propio.|We use the common currency of account: a much lower rate and more influence abroad, less political power of our own.",
             name=("Usamos la Unidad", "We Use the Unit"), desc=("Vale su peso en oro, al menos el cuarenta por ciento.", "Worth its weight in gold, or forty per cent of it at least."), mods={"interest_rate_multiplier_modifier": -0.47, "foreign_influence_modifier": 0.021, "political_power_factor": -0.04},
             ai="check_variable = { @_c > 61 }", ai_off="check_variable = { @_c < 43 }", out="add_stability = -0.031"),
    ])

TABS = [("Cargos|Offices", "Quién ocupa cada cargo del grupo.|Who holds each office of the group."), ("Miembros|Members", "Los miembros, su peso y su compromiso.|The members, their weight and their commitment."),
        ("Acción|Action", "Países socios y acciones conjuntas.|Partner countries and joint action."), ("Cumbre|Summit", "La votación en curso, las normas y los candidatos.|The vote under way, the decisions and the candidates."),
        ("Banco|Bank", "Nuevo Banco de Desarrollo y monedas.|New Development Bank and currencies.")]
ACT_TITLE, DOOR_TITLE = "Acciones conjuntas|Joint action", "Candidatos (clic: proponer)|Candidates (click: propose)"
ACTIONS = [
    dict(id=1, name="Contra las sanciones|Against sanctions", cost=35, cd=540, law=0, sup=True, desc="El comunicado llama ilegales a las sanciones que no votó la ONU. Los miembros sancionados respiran; Washington subraya nuestro nombre.|The communiqué calls sanctions the UN did not vote illegal. Sanctioned members breathe; Washington underlines our name.",
         eff="for_each_scope_loop = { array = global.@_mem if = { limit = { mdr_is_under_western_sanctions = yes } add_stability = 0.021 add_political_power = 17 add_opinion_modifier = { target = PREV modifier = mdr_org_grateful } } } if = { limit = { country_exists = USA } USA = { add_opinion_modifier = { target = PREV modifier = mdr_org_insulted } } }",
         ai=(13, "NOT = { has_government = democratic } any_of_scopes = { array = global.@_mem mdr_is_under_western_sanctions = yes }")),
    dict(id=2, name="Reclamar votos en el FMI|Demand IMF votes", cost=35, cd=720, law=3, sup=True, desc="Los ministros de Finanzas viajan juntos a Washington y no se levantan de la mesa. Más poder político para cada miembro.|The finance ministers travel to Washington together and do not get up from the table. More political power for every member.",
         eff="for_each_scope_loop = { array = global.@_mem add_political_power = 13 set_temp_variable = { @_add = 1.3 } @_c_add = yes }", ai=(9, "always = yes")),
    dict(id=3, name="Foro de negocios|Business forum", cost=27, cd=365, law=22, desc="Contratos por 0,9 mil millones para nosotros y mejor relación con todos. Los canapés van por cuenta de la casa.|Contracts worth 0.9 billion for us and better relations with everyone. The canapés are on the house.",
         eff=money(0.9) + " for_each_scope_loop = { array = global.@_mem if = { limit = { NOT = { tag = PREV } } add_opinion_modifier = { target = PREV modifier = mdr_org_partner } } }", ai=(17, "always = yes")),
    dict(id=4, name="Invitar a los vecinos|Invite the neighbours", cost=31, cd=540, law=0, desc="La cumbre se abre a países que miran desde la vereda. Ganamos 1,7% de influencia en cada país socio.|The summit opens to countries watching from the pavement. We gain 1.7% influence in every partner country.",
         eff="for_each_scope_loop = { array = global.@_par " + influence("PREV", "THIS", 1.7) + " reverse_add_opinion_modifier = { target = PREV modifier = mdr_org_partner } }", trig="check_variable = { global.@_par^num > 0 }", ai=(11, "@_is_president = yes")),
    dict(id=5, name="Auxilio del Fondo de Reservas|Reserve pool rescue", cost=43, cd=900, law=6, desc="Un año de tasas más bajas para nuestro país. Solo con interés mayor a 8% o el tesoro en rojo.|A year of lower rates for our country. Only with interest above 8% or an empty treasury.",
         trig="OR = { check_variable = { interest_rate > 8 } check_variable = { treasury < 0 } }", eff="add_timed_idea = { idea = @_rescue days = 365 }", ai=(23, "always = yes")),
]
IDEAS = [("rescue", "international_bankers", {"interest_rate_multiplier_modifier": -1.3, "stability_factor": 0.013}, "Auxilio del Fondo de Reservas|Reserve Pool Rescue", "Los dólares llegaron el lunes, sin misión de técnicos ni recetas.|The dollars arrived on Monday, with no mission of experts and no prescriptions.")]

PICS = dict(vote="GFX_RAJ_brics_tower", news="GFX_brics_news", chair="GFX_RAJ_brics_tower", susp="GFX_RAJ_brics_tower")
TALK = dict(
    ballot="Aquí no se vota: se pregunta si alguien se opone, y se espera.|Here nobody votes: they ask whether anyone objects, and wait.",
    ok="El comunicado tiene noventa y tres párrafos y nadie encontró uno solo para tachar.|The communiqué has ninety-three paragraphs and nobody found a single one to cross out.",
    fail="Bastó con que uno levantara la mano. El párrafo vuelve al cajón, «para seguir conversando».|It was enough for one to raise a hand. The paragraph goes back in the drawer, “for further discussion”.",
    news="Los BRICS aprobaron §Y[<C>LastName]§!. En Washington preguntan si va en serio. En Pekín y Moscú contestan que siempre va en serio. En Nueva Delhi, que depende.|BRICS has approved §Y[<C>LastName]§!. Washington asks whether they mean it. Beijing and Moscow reply that they always do. New Delhi, that it depends.",
    news_opt="El mundo tiene más de un centro|The world has more than one centre",
    term="Este año la cumbre es en casa. Hay que elegir la ciudad, el menú y sobre todo de qué se va a hablar.|This year the summit is at home. We have to choose the city, the menu and, above all, what is going to be discussed.",
    invite="Los miembros dijeron que sí por consenso. Hay una silla nueva con nuestro nombre y un comunicado que ya nos cuenta adentro.|The members said yes by consensus. There is a new chair with our name on it and a communiqué that already counts us in.")
TERM = [("Negocios y puertos|Business and ports", money(1.3) + " set_temp_variable = { @_add = 2 } @_c_add = yes", 30), ("Un mundo con más voces|A world with more voices", "add_political_power = 37 for_each_scope_loop = { array = global.@_mem set_temp_variable = { @_add = 1.3 } @_c_add = yes }", 30),
        ("Que no moleste a nadie|Nothing that upsets anyone", "add_stability = 0.017 set_temp_variable = { @_add = -2 } @_c_add = yes", 20)]

m2 = lambda a, b="THIS": f"country_exists = {a} {a} = {{ @_member = yes }}"
STORIES = [
    ("doklam", "2017.8.28", "2018.6.1", m2("RAJ") + " " + m2("CHI"), "RAJ = { country_event = { id = @.20 } }", 53),
    ("temer", "2018.7.20", "2019.6.1", m2("SAF"), "SAF = { country_event = { id = @.22 } }", 61),
    ("arrest", "2023.7.10", "2023.8.23", m2("SAF") + " " + m2("SOV") + " SAF = { @_is_president = yes }", "SAF = { country_event = { id = @.24 } }", 71),
    ("name", "2024.2.1", "2025.12.1", "check_variable = { global.@_mem^num > 6 }", "var:global.@_off_1 = { country_event = { id = @.26 } }", 47),
    ("bill", "2024.10.24", "2025.10.1", m2("SOV") + " " + " ".join(["is_in_array = { global.@_laws = 7 }"]), "SOV = { country_event = { id = @.28 } }", 41),
    ("tariff", "2025.7.7", "2026.3.1", "country_exists = USA check_variable = { global.@_mem^num > 4 }", "var:global.@_off_1 = { country_event = { id = @.30 } }", 59),
]
def EVENTS(o, ev, X):
    T = lambda s: o.T(s)
    c = lambda v: T(f"set_temp_variable = {{ @_add = {v} }} @_c_add = yes")
    allc = lambda v: T(f"for_each_scope_loop = {{ array = global.@_mem set_temp_variable = {{ @_add = {v} }} @_c_add = yes }}")
    P = "GFX_brics_news"
    ev(20, X("Dos ejércitos y una cumbre|Two Armies and a Summit"), X("En la meseta de Doklam, soldados indios y chinos se empujan a mano limpia hace setenta días. La cumbre de Xiamen empieza la semana que viene. Alguien tiene que retroceder primero, o fingir que retroceden los dos.|On the Doklam plateau, Indian and Chinese soldiers have been shoving each other bare-handed for seventy days. The Xiamen summit starts next week. Someone has to step back first, or both must pretend to."),
       [O(two("Retirada simultánea|Simultaneous withdrawal"), "if = { limit = { country_exists = CHI } CHI = { add_opinion_modifier = { target = ROOT modifier = mdr_org_grateful } } add_opinion_modifier = { target = CHI modifier = mdr_org_grateful } } add_stability = 0.013 " + allc(1.7), "base = 80"),
        O(two("Vamos a la cumbre sin movernos un metro|We go to the summit without moving an inch"), "add_war_support = 0.027 add_opinion_modifier = { target = CHI modifier = mdr_org_insulted } CHI = { add_opinion_modifier = { target = ROOT modifier = mdr_org_insulted } } " + allc(-2.3), "base = 15")], pic="GFX_CHI_event_china_indian_flag")
    ev(22, X("Una alianza en Johannesburgo|An Alliance in Johannesburg"), X("Diez años del primer apretón de manos y la guerra de aranceles recién empieza. Los ministros quieren una frase dura contra el proteccionismo; el de Economía recuerda a quién le vendemos los autos.|Ten years since the first handshake, and the tariff war has only just begun. The ministers want a harsh sentence against protectionism; the economy minister recalls who buys our cars."),
       [O(two("Defender el comercio abierto|Defend open trade"), "add_political_power = 23 " + allc(1.3), "base = 60"), O(two("Suavizar la frase|Soften the sentence"), "if = { limit = { country_exists = USA } USA = { add_opinion_modifier = { target = ROOT modifier = mdr_org_grateful } } } " + c(-3), "base = 30")], pic="GFX_RAJ_brics_tower")
    ev(24, X("El invitado con orden de arresto|The Guest with an Arrest Warrant"), X("La Corte de La Haya pide detener al presidente ruso, y nosotros firmamos su estatuto. La cumbre es en agosto y el hotel pregunta cuántas habitaciones.|The Court in The Hague wants the Russian president arrested, and we signed its statute. The summit is in August and the hotel is asking how many rooms."),
       [O(two("Que participe por video|Let him join by video"), "add_political_power = 13 add_stability = 0.011", "base = 80"),
        O(two("Que venga: nadie lo va a tocar|Let him come: nobody will touch him"), "SOV = { add_opinion_modifier = { target = ROOT modifier = mdr_org_grateful } } add_stability = -0.027 if = { limit = { country_exists = ENG } ENG = { add_opinion_modifier = { target = ROOT modifier = mdr_org_insulted } } } " + allc(1.7), "base = 10"),
        O(two("Si viene, cumplimos la orden|If he comes, we carry out the order"), "SOV = { add_opinion_modifier = { target = ROOT modifier = mdr_org_insulted } set_temp_variable = { mdr_bri_add = -7 } mdr_bri_c_add = yes } add_political_power = -23", "base = 5")], pic="GFX_CHI_event_china_russian_flag")
    ev(26, X("¿Cómo nos llamamos ahora?|What Do We Call Ourselves Now?"), X("Con los nuevos miembros la sigla quedó corta. Hay propuestas: BRICS+, BRICS Ampliado y una que en inglés suena a marca de galletitas. El diseñador del logo pide una decisión antes del viernes.|With the new members the acronym falls short. There are proposals: BRICS+, Expanded BRICS, and one that sounds like a brand of biscuits. The logo designer needs a decision by Friday."),
       [O(two("BRICS, y punto|BRICS, full stop"), "add_political_power = 11 " + allc(0.7), "base = 80"), O(two("BRICS+|BRICS+"), "add_political_power = 7 " + "for_each_scope_loop = { array = global.mdr_bri_par reverse_add_opinion_modifier = { target = ROOT modifier = mdr_org_partner } }", "base = 20"),
        O(two("La marca de galletitas|The biscuit brand"), "add_stability = 0.007 add_political_power = -5 " + allc(0.3), "base = 3")], pic="GFX_RAJ_brics_tower")
    ev(28, X("El billete de Kazán|The Banknote of Kazan"), X("En la cumbre, alguien le alcanza al presidente un billete de los BRICS con las banderas y un Taj Mahal. Es un recuerdo impreso por un entusiasta. A la hora, medio mundo cree que nació una moneda.|At the summit, someone hands the president a BRICS banknote with the flags and a Taj Mahal. It is a souvenir printed by an enthusiast. Within the hour, half the world believes a currency has been born."),
       [O(two("Aclarar que es un souvenir|Explain it is a souvenir"), "add_stability = 0.007", "base = 40"), O(two("No aclarar nada|Explain nothing"), "add_political_power = 19 if = { limit = { country_exists = USA } USA = { add_opinion_modifier = { target = ROOT modifier = mdr_org_insulted } } } " + allc(0.7), "base = 50")], pic="GFX_RAJ_brics_tower")
    ev(30, X("Diez por ciento más|Ten Per Cent More"), X("Desde Washington llega un mensaje en mayúsculas: todo país que se alinee con las políticas de los BRICS pagará un arancel extra de 10%. Los demás socios miran a quien preside.|A message in capital letters arrives from Washington: any country aligning itself with BRICS policies will pay an extra 10% tariff. The other members look at the chair."),
       [O(two("Responder juntos|Answer together"), "for_each_scope_loop = { array = global.mdr_bri_mem add_timed_idea = { idea = mdr_bri_tariff days = 365 } set_temp_variable = { mdr_bri_add = 3 } mdr_bri_c_add = yes } if = { limit = { country_exists = USA } USA = { add_opinion_modifier = { target = ROOT modifier = mdr_org_insulted } } }", "base = 60"),
        O(two("Negociar cada uno por su lado|Let each one negotiate alone"), "add_timed_idea = { idea = mdr_bri_tariff days = 180 } " + allc(-3.7), "base = 40")], pic="GFX_CHI_event_american_chinese_flag")
IDEAS.append(("tariff", "generic_trade", {"resource_export_multiplier_modifier": -0.04, "drift_defence_factor": 0.05, "war_support_factor": 0.013}, "Arancel por alineación|Alignment Tariff", "Diez por ciento por ir a una reunión.|Ten per cent for attending a meeting."))
