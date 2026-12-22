# Structure of the Vietnam tree (runs last): forks, joins, shortcuts and dead ends. Helpers: herramientas/arbol_comun.py.
import arbol_comun
arbol_comun.install(globals(), "vnm", "VIE")
R15, R25, R50, N15, N25 = ("mdr_vnm_rel_" + x for x in ("15", "25", "50", "neg_15", "neg_25"))


def after(d, *more): return f"date > {d}" + "".join(" " + m for m in more)
def old(n, days=0): return f"country_event = {{ id = mdr_vnm.{n}" + (f" days = {days}" if days else "") + " }"


# ================================================================ repeated focuses and filler
drop("P21")          # the Ninth Congress, also P1 (its event moves to P24)
drop("A32")          # new countryside, also P14
drop("E37", "E1")    # bauxite, also E52
drop("E53")          # first year in the WTO: now a consequence of E4
drop("E54")          # CPTPP in force: now a consequence of E47
drop("D38")          # 2014 riots: now a consequence of D10
drop("S34")          # Vanguard Bank, also S9
drop("R20")          # the 2005 border treaty, also R7
drop("I36")          # the highlands in 2001, also I18
drop("D19")          # Su-30 and Kilo, also M12 and S19
drop("D26")          # Japanese patrol boats, also S16
drop("S35")          # coast watch, also S15
drop("D14")          # US Navy visits, also S37
drop("D9")           # Hanoi-Kunming, also D37
drop("D20")          # Gazprom and Rosneft, also E25
drop("R11")          # defence cooperation with Cambodia: now Ream
drop("M13")          # patrol aircraft, also S22
drop("M18")          # fortified posts, also M17
drop("M22")          # counter-intelligence, only experience
drop("A35")          # digital farming
drop("I39")          # agent orange victims, also A37
drop("E60")          # listed state banks, also E17
drop("I33")          # state television, also I2
drop("I22")          # Buddhism and Catholicism, also I21
drop("I45")          # the 2019 education act
drop("D33")          # the 2009 white paper, also M2
drop("D35")          # economic diplomacy

# ================================================================ P: politics
N("P24", "P1", "FRA_Internationale_Congress", [POL], [old(10), stab(0.02), party(P_REF, 0.02), pp(13)],
  "Un guardabosques en Ba Dinh", "A Forester in Ba Dinh", "Nong Duc Manh, tay de Bac Kan e ingeniero forestal, es el primer secretario general de una minoría. Le preguntan si es hijo de Ho Chi Minh. Dice que todos lo son.",
  "Nong Duc Manh, a Tay from Bac Kan and a forestry engineer, is the first general secretary from a minority. They ask whether he is Ho Chi Minh's son. He says everyone is.", avail=after("2001.4.15"), ai=60, cost=5)
N("P25", "P1", "SOV_unity_party", [POL, STA], [ws(0.03), party(P_HARD, 0.05), pp(29), stab(-0.02), media_step(1), fire(1, 900)],
  "El general no se levanta", "The General Stays Seated", "Le Kha Phieu usó al espionaje militar para escuchar a sus colegas del Politburó, y los colegas lo saben. Se queda igual: también sabe lo que dijeron.",
  "Le Kha Phieu used military intelligence to listen to his Politburo colleagues, and the colleagues know. He stays all the same: he also knows what they said.", avail=after("2001.4.15"), ai=ALT, mutex=("P24",), cost=5)
R("P2", pre="P24|P25")
N("P26", "P4", "economic_black_market", [POL, COR], [stab(-0.03), corr_down(), party(P_REF, -0.02), pp(-13)],
  "Las apuestas del PMU 18", "The PMU 18 Bets", "El director de obras viales apostó siete millones de dólares al fútbol europeo. La plata era para puentes, del Banco Mundial y de Japón. Perdió con el Arsenal.",
  "The head of the road works unit bet seven million dollars on European football. The money was meant for bridges and came from the World Bank and Japan. He lost it on Arsenal.", avail=after("2006.1.15"), ai=50, cost=5)
N("P27", "P26", "focus_generic_court", [POL, STA], [media_step(1), pp(23), corr_up(), party(P_HARD, 0.02), fire(2, 540)],
  "Dos periodistas en el banquillo", "Two Reporters in the Dock", "Los reporteros que contaron el caso van a juicio en Hanói; el viceministro que estuvo preso recupera su carné del Partido. Uno de los dos no se declara culpable.",
  "The reporters who broke the story stand trial in Hanoi; the deputy minister who had been jailed gets his Party card back. One of the two will not plead guilty.", avail=after("2008.5.12"), ai=50, cost=5)
N("P28", "P26", "free_internet", [POL, COR], [media_step(-1), corr_down(), corr_down(), pp(-23), party(P_REF, -0.02), fire(3, 700)],
  "Que lo sigan contando", "Let Them Keep Writing", "Tuoi Tre y Thanh Nien publican los nombres. A la tercera semana los nombres empiezan a tener cargos más altos.",
  "Tuoi Tre and Thanh Nien print the names. By the third week the names begin to hold higher posts.", avail=after("2008.5.12"), ai=ALT, mutex=("P27",), cost=5)
N("P29", "P2", "generic_mail", [POL], [pp(-7), stab(-0.01), party(P_LIB, 0.02)],
  "Manifiesto 8406", "Manifesto 8406", "El 8 de abril de 2006 ciento dieciocho personas firman por elecciones con más de un partido y ponen su dirección. El nombre es la fecha.",
  "On 8 April 2006 a hundred and eighteen people sign for elections with more than one party and give their addresses. The name is the date.", avail=after("2006.4.8"), ai=40, cost=5)
N("P30", "P29", "secret_police", [POL, STA], [civil("assembly", 4), pp(19), stab(0.02), opin("USA", N15), party(P_LIB, -0.02)],
  "Una mano sobre la boca", "A Hand over the Mouth", "En el juicio de Hue, el cura Nguyen Van Ly quiere hablar y un policía le tapa la boca. La foto da la vuelta al mundo con cinco dedos ajenos en la cara.",
  "At the trial in Hue the priest Nguyen Van Ly tries to speak and a policeman covers his mouth. The photograph goes round the world with five fingers that are not his on the face.", avail=after("2007.3.30"), ai=50, cost=5)
N("P31", "P29", "accept_treaty", [POL], [civil("assembly", 2), party(P_LIB, 0.05), stab(-0.04), opin("USA", R25), fire(4, 400)],
  "Té con los firmantes", "Tea with the Signatories", "Se los recibe en el Frente de la Patria, sin prensa y con galletas de sésamo. Los ciento dieciocho llegan con una lista de otros dos mil.",
  "They are received at the Fatherland Front, without press and with sesame biscuits. The hundred and eighteen arrive with a list of two thousand more.", avail=after("2007.3.30"), ai=ALT, mutex=("P30",))
N("P32", "P9", "Generic_Tear_Paper", [POL, ECO], [pp(-11), corr_down(), fire(5, 150)],
  "No pagar los seiscientos millones", "Not Paying the Six Hundred Million", "El préstamo era de la empresa y no del Estado, dice Hacienda, aunque la carta que tenían los bancos decía otra cosa. El vencimiento cae cinco días antes de Navidad.",
  "The loan was the company's and not the state's, says the Treasury, although the letter the banks were holding said otherwise. It falls due five days before Christmas.", avail=after("2010.12.15"), ai=60, cost=5)
N("P33", "P9", "generic_banks", [POL, ECO], [money(-0.6), corr_up(), pp(17), fire(6, 900)],
  "El Estado paga los barcos", "The State Pays for the Ships", "Hanói cubre la deuda del astillero, incluida la del crucero italiano que nadie sabe para qué se compró.",
  "Hanoi covers the shipyard's debt, including the Italian ferry nobody can say why they bought.", avail=after("2010.12.15", CALM), ai=ALT, mutex=("P32",), cost=5)
R("P10", pre="P8 & P32|P33")
N("P34", "P10", "Generic_Secret_Meeting", [POL], [pp(19), stab(-0.02), party(P_REF, 0.02), corr_up()],
  "El camarada X", "Comrade X", "El pleno de octubre dura quince días y termina sin castigo para «un compañero del Politburó». Al secretario general se le quiebra la voz por televisión. Nadie dice quién es X; lo sabe hasta el que vende el té.",
  "The October plenum lasts fifteen days and ends with no punishment for «a comrade in the Politburo». The general secretary's voice breaks on television. Nobody says who X is; even the tea seller knows.", avail=after("2012.10.15"), ai=60, cost=5)
N("P35", "P10", "Generic_Political_Purge", [POL, COR], [corr_down(), pp(-31), stab(-0.05), party(P_HARD, 0.05), party(P_REF, -0.04), fire(7, 365)],
  "X se queda sin sillón", "X Loses His Chair", "El pleno vota y el camarada X pasa a retiro con pensión completa. Sus tres mil nombramientos siguen en sus oficinas, con la puerta entornada.",
  "The plenum votes and Comrade X retires on a full pension. His three thousand appointees remain in their offices, with the door ajar.", avail=after("2012.10.15"), ai=ALT, mutex=("P34",), cost=5)
R("P22", pre="P11 & P34|P35", eff=[old(11), stab(0.02)])
N("P36", "P34", "american_dream", [POL, ECO], [party(P_REF, 0.09), growth(), opin("USA", R25), opin("CHI", N15), stab(-0.03), pp(37), corr_up()],
  "El primer ministro cambia de sillón", "The Prime Minister Changes Chairs", "Nguyen Tan Dung gana el XII Congreso que en la otra versión perdió. Los empresarios de Saigón descorchan; los cuadros de Nghe An guardan sus carpetas para más adelante.",
  "Nguyen Tan Dung wins the Twelfth Congress that he lost in the other version. Saigon's businessmen open bottles; the cadres of Nghe An put their files away for later.", avail=after("2016.1.20"), ai=ALT, mutex=("P22",))
N("P37", "P36", "BRA_economic_growth", [POL, ECO], [money(0.29), idea("mdr_vnm_fast_lane"), fire(8, 1100)],
  "Todo a la vez", "Everything at Once", "Tres aeropuertos, dos zonas francas y una bolsa abierta a extranjeros, en dieciocho meses y con el mismo banco. El vértigo tiene buena vista.",
  "Three airports, two free zones and a stock exchange open to foreigners, in eighteen months and with the same bank. Vertigo has a fine view.", avail=after("2016.9.1"), ai=ALT)
idea_def("mdr_vnm_fast_lane", "economic_boom", {"productivity_growth_modifier": 0.013, "receiving_investment_cost_modifier": -0.09, "interest_rate_multiplier_modifier": 0.07, "corruption_cost_factor": 0.05},
         "Todo a la vez", "Everything at Once", "Crecer primero y contar después.", "Grow first and count later.")
R("P23", pre="P22|P37")
R("PB4", pre="PB2", avail=after("2017.7.20"), eff=[pp(29), corr_down(), opin("GER", N25), fire(9, 10, "GER")],
  es="Una camioneta en el Tiergarten", en="A Van in the Tiergarten",
  des="Trinh Xuan Thanh, petrolero prófugo, pasea por un parque de Berlín el 23 de julio de 2017. Diez días después aparece en la televisión de Hanói diciendo que volvió solo. Una camioneta checa dice otra cosa.",
  den="Trinh Xuan Thanh, a fugitive oil executive, is walking in a Berlin park on 23 July 2017. Ten days later he is on Hanoi television saying he came back by himself. A Czech van says otherwise.")
N("PB4B", "PB2", "icc_justice_court", [POL, DIP], [pp(-17), opin("GER", R25), opin("FRA", R15), fire(10, 500)],
  "La extradición, por escrito", "Extradition, in Writing", "Se manda a Berlín un expediente de cuatrocientas páginas, traducido y con sellos. Un juez alemán lo devuelve con preguntas sobre la pena de muerte.",
  "A four-hundred-page file goes to Berlin, translated and stamped. A German judge sends it back with questions about the death penalty.", avail=after("2017.7.20"), ai=ALT, mutex=("PB4",))
R("PB6", pre="PB3 & PB4|PB4B", avail=after("2021.1.1", "NOT = { has_completed_focus = mdr_vnm_P36 }"))
N("PB11", "PB6", "generic_healthcare", [POL, COR], [corr_down(), stab(-0.03), pp(-11), party(P_HARD, -0.02), fire(11, 240)],
  "Hisopos a precio de oro", "Swabs at the Price of Gold", "Una empresa, Viet A, vendió los tests al ochenta por ciento más y repartió la diferencia. En los vuelos de rescate, cada asiento de vuelta a casa tenía un sobre adentro.",
  "One company, Viet A, sold the test kits at eighty per cent over and shared out the difference. On the rescue flights every seat home had an envelope in it.", avail=after("2021.12.20"), ai=50, cost=5)
R("PB8", pre="PB7 & PB11")
N("PB8B", "PB7 & PB11", "Generic_Hammer_Star", [POL, MIL], [idea("mdr_vnm_generals_turn"), ws(0.05), party(P_JUNTA, 0.07), pp(23), fire(12, 500)],
  "Le toca al Ejército", "The Army's Turn", "La policía tuvo su turno. El pleno busca a alguien que no tenga carpetas de nadie, y en el Ministerio de Defensa hay varios que aseguran no tenerlas.",
  "The police have had their turn. The plenum looks for someone with no files on anyone, and at the Defence Ministry there are several who swear they have none.", avail=after("2024.7.20"), ai=ALT, mutex=("PB8",))
idea_def("mdr_vnm_generals_turn", "army_dominant", {"army_org_factor": 0.05, "political_power_gain": 0.07, "productivity_growth_modifier": -0.004, "stability_factor": 0.02},
         "El turno del Ejército", "The Army's Turn", "El Comité Central se reúne en uniforme de paseo.", "The Central Committee meets in dress uniform.")
R("PB9", pre="PB8|PB8B", add=[fire(13, 300)], des="De sesenta y tres provincias a treinta y cuatro en un verano. Cien mil funcionarios sobran, y Binh Duong despierta siendo un barrio de Ho Chi Minh.",
  den="From sixty-three provinces to thirty-four in one summer. A hundred thousand officials are surplus, and Binh Duong wakes up as a district of Ho Chi Minh City.")
R("PC7", avail=BADLY)
R("PD1", pre="P10|P31")
R("PD5", add=[fire(14, 200)])
N("PD8", "PD6", "book4", [POL, STA], [stab(-0.04), party(P_LIB, 0.04), party(P_HARD, -0.05), pp(-13), fire(15, 300)],
  "Abrir las cajas de 1955", "Open the Boxes of 1955", "Los expedientes de la reforma agraria están en un depósito de Hanói, por aldea. En cada caja hay una lista de terratenientes y una cuota que alguien tuvo que llenar.",
  "The land reform files are in a Hanoi depot, by village. In every box there is a list of landlords and a quota that somebody had to fill.", ai=ALT)
N("PD9", "PD6", "alliance", [POL, STA], [stab(0.05), pp(23), party(P_REF, 0.03), corr_up()],
  "Amnistía sin preguntas", "Amnesty without Questions", "Nadie va preso por lo que hizo el Partido y nadie pregunta qué hizo. Los jubilados de Ba Dinh votan por la nueva constitución en primera fila.",
  "No one goes to jail for what the Party did and no one asks what it did. The pensioners of Ba Dinh vote for the new constitution in the front row.", ai=ALT, mutex=("PD8",))
R("PD7", pre="PD8|PD9")
R("P20", pre="PA9|PB10|PC8|PD7")

# ================================================================ E: economy
R("E4", add=[old(4, 365)])
R("E9", pre="E7 & E8")
R("E21", pre="E19|E20")   # E17 and E18 exclude each other: asking for both made it unreachable
R("E46", pre="E45 & E11")
R("E47", add=[old(7, 420)])
R("E51", pre="E21 & E49")
R("E52", pre="E1")
N("E64", "E28|E27", "Eu_nuclear_power", [ECO], [pp(-9), idea("mdr_vnm_atomic_plan"), opin("SOV", R15), opin("JAP", R15)],
  "Dos centrales en Ninh Thuan", "Two Plants in Ninh Thuan", "La Asamblea aprueba cuatro reactores en una costa de uvas, sal y pescadores cham. Moscú pone el crédito del primero; Tokio, el del segundo.",
  "The Assembly approves four reactors on a coast of grapes, salt and Cham fishermen. Moscow puts up the loan for the first plant; Tokyo, for the second.", avail=after("2009.11.25"), ai=45)
idea_def("mdr_vnm_atomic_plan", "nuclear_power", {"research_speed_factor": 0.013, "consumer_goods_factor": 0.005}, "Plan atómico", "Atomic Plan",
         "Cuatrocientos estudiantes aprenden ruso para manejar un reactor que todavía es un campo de dunas.", "Four hundred students learn Russian to run a reactor that is still a field of dunes.")
BY["E30"]["mutex"], BY["E31"]["mutex"] = [], []
R("E31", pre="E64", avail=after("2014.12.1", CALM), ai=ALT, add=[money(-1.3), rmidea("mdr_vnm_atomic_plan"), fire(16, 1500)], es="Hormigón en Vinh Truong", en="Concrete at Vinh Truong",
  des="Se vuelca la primera losa en la aldea de Vinh Truong. Las mil familias mudadas reciben casa con agua corriente y sin mar.",
  den="The first slab is poured in the village of Vinh Truong. The thousand families moved out receive a house with running water and no sea.")
N("E65", "E64", "refuse_treaty", [ECO], [rmidea("mdr_vnm_atomic_plan"), money(0.37), pp(-7), opin("SOV", N15), opin("JAP", N15)],
  "Cancelar los reactores", "Cancel the Reactors", "Después de Fukushima el presupuesto se duplicó. La Asamblea vota apagar lo que nunca se encendió, y cuatrocientos ingenieros nucleares buscan trabajo en una central a carbón.",
  "After Fukushima the budget doubled. The Assembly votes to switch off what was never switched on, and four hundred nuclear engineers look for work at a coal plant.", avail=after("2016.11.22"), ai=60, mutex=("E31",))
N("E66", "E65", "nuclear_rector", [ECO, DIP], [idea("mdr_vnm_atomic_plan"), money(-0.43), pp(-11), fire(17, 60)],
  "Ninh Thuan, segundo intento", "Ninh Thuan, Second Attempt", "Ocho años después falta luz para los chips y la Asamblea vuelve a votar lo mismo, al revés. Los que aprendieron ruso ya tienen canas.",
  "Eight years later there is not enough power for the chips and the Assembly votes on the same thing again, the other way. Those who learned Russian are going grey.", avail=after("2024.11.30"), ai=50)
R("E58", eff=[pp(-5)], avail=after("2017.10.1"), ai=40, cost=5, es="Tres zonas y un mapa", en="Three Zones and a Map",
  des="Van Don, Bac Van Phong y Phu Quoc tendrían leyes propias, casino e impuestos bajos. Van Don está a dos horas de la frontera china, y eso lo dice el mapa, no el proyecto.",
  den="Van Don, Bac Van Phong and Phu Quoc would have their own laws, casinos and low taxes. Van Don is two hours from the Chinese border, which the map says and the bill does not.")
N("E68", "E58", "CHI_HKG_focus", [ECO, DIP], [money(0.47), growth(), opin("CHI", R25), stab(-0.07), fire(18, 14)],
  "Noventa y nueve años", "Ninety-Nine Years", "La tierra se alquila por noventa y nueve años. Es el mismo plazo de Hong Kong, y en Vietnam se enseña historia desde los seis años.",
  "The land is let for ninety-nine years. It is the same term as Hong Kong's, and in Vietnam history is taught from the age of six.", avail=after("2018.6.1"), ai=ALT)
N("E69", "E58", "Generic_Bell_Tolls", [ECO, STA], [pp(-17), stab(0.02), opin("CHI", N15), party(P_FRONT, 0.02)],
  "La ley vuelve al cajón", "The Bill Goes Back in the Drawer", "El 10 de junio de 2018 hay marchas de Saigón a Phan Thiet, donde queman la reja del gobierno provincial. La Asamblea aplaza el voto sin decir hasta cuándo.",
  "On 10 June 2018 there are marches from Saigon to Phan Thiet, where they burn the gate of the provincial government. The Assembly postpones the vote without saying until when.", avail=after("2018.6.11"), ai=60, mutex=("E68",))
N("E70", "E12", "american_partnerships", [ECO, DIP], [money(-0.83), opin("USA", R25), pp(13), fire(19, 700)],
  "Una fábrica en Carolina del Norte", "A Factory in North Carolina", "Cuatro mil millones para armar camionetas eléctricas vietnamitas en el condado de Chatham. La primera reseña del auto en Estados Unidos es larga y ninguna frase ayuda.",
  "Four billion to assemble Vietnamese electric SUVs in Chatham County. The car's first American review is long and not one sentence helps.", avail=after("2022.3.29"), ai=45)
N("E71", "E12", "kiira_motors", [ECO], [growth(), money(-0.19), fx("mdr_vnm_clean_air"), idea("mdr_vnm_green_taxis")],
  "Primero los taxis verdes", "Green Taxis First", "Antes de Los Ángeles, Hanói. Los taxis, los colectivos y las motos de reparto pasan a baterías de Hai Phong, y por primera vez se oye la bocina del vendedor de pan.",
  "Before Los Angeles, Hanoi. Taxis, buses and delivery bikes switch to batteries from Hai Phong, and for the first time you can hear the bread seller's horn.", avail=after("2022.3.29"), ai=30, mutex=("E70",))
idea_def("mdr_vnm_green_taxis", "electric_bulb", {"mdr_pollution_factor": -0.07, "productivity_growth_modifier": 0.004, "energy_use_multiplier": 0.02}, "Taxis verdes", "Green Taxis",
         "Setenta millones de motos y una fila de enchufes.", "Seventy million motorbikes and a row of sockets.")
N("E72", "E49", "embargo", [ECO, DIP], [pp(-13), stab(-0.02), idea("mdr_vnm_tariff_wall")],
  "Cuarenta y seis por ciento", "Forty-Six Per Cent", "El 2 de abril de 2025 un cartel en Washington pone a Vietnam cuarenta y seis. Un tercio de las exportaciones del país va para allá, y en Binh Duong ya hay turnos suspendidos.",
  "On 2 April 2025 a board in Washington gives Vietnam forty-six. A third of the country's exports go there, and in Binh Duong shifts are already being cancelled.", avail=after("2025.4.2"), ai=70, cost=5)
idea_def("mdr_vnm_tariff_wall", "generic_trade", {"trade_opinion_factor": -0.13, "consumer_goods_factor": 0.03, "productivity_growth_modifier": -0.007}, "El arancel del 2 de abril", "The 2 April Tariff",
         "Las zapatillas esperan en Cat Lai.", "The trainers are waiting at Cat Lai.")
N("E73", "E72", "accept_treaty", [ECO, DIP], [rmidea("mdr_vnm_tariff_wall"), money(-0.31), opin("USA", R25), opin("CHI", N15), fire(20, 400)],
  "Cero de ida, veinte de vuelta", "Zero One Way, Twenty the Other", "Hanói baja sus aranceles a cero, compra aviones Boeing y aprueba en tres meses un campo de golf en Hung Yen que por ley tarda dos años. El suyo queda en veinte; lo que venga de China, en cuarenta.",
  "Hanoi cuts its tariffs to zero, buys Boeing aircraft and approves in three months a golf course in Hung Yen that by law takes two years. Its own rate ends at twenty; anything out of China, at forty.", avail=after("2025.7.2"), ai=70)
N("E74", "E72", "Trade_with_the_east", [ECO, DIP], [rmidea("mdr_vnm_tariff_wall"), tidea("mdr_vnm_new_buyers", 1095), opin("USA", N25), opin("CHI", R15), opin("GER", R15), pp(-19), fire(21, 500)],
  "Otros noventa y cinco clientes", "Ninety-Five Other Customers", "Se mandan muestras a Róterdam, a Dubái, a São Paulo. Ninguno compra tantas zapatillas; entre todos, casi.",
  "Samples go to Rotterdam, to Dubai, to São Paulo. None of them buys that many trainers; between them, almost.", avail=after("2025.7.2"), ai=ALT, mutex=("E73",))
idea_def("mdr_vnm_new_buyers", "export_economy", {"trade_opinion_factor": 0.07, "productivity_growth_modifier": -0.003, "consumer_goods_factor": 0.01}, "Buscando compradores", "Looking for Buyers",
         "Las muestras viajan en primera; el resto espera.", "The samples fly first class; the rest waits.")
N("E75", "E21", "generic_bank", [ECO, COR], [stab(-0.03), idea("mdr_vnm_scb_run"), pp(-13)],
  "La cola frente al SCB", "The Queue outside SCB", "La dueña de media calle Nguyen Hue usaba un banco como cajón: doce mil quinientos millones de dólares en préstamos a mil empresas suyas. Su chofer movía los billetes en cajas de poliestireno.",
  "The woman who owned half of Nguyen Hue street used a bank as a drawer: twelve and a half billion dollars in loans to a thousand companies of her own. Her driver moved the notes in polystyrene boxes.", avail=after("2022.10.8"), ai=60, cost=5)
idea_def("mdr_vnm_scb_run", "depression", {"productivity_growth_modifier": -0.009, "receiving_investment_cost_modifier": 0.09, "stability_factor": -0.03}, "Corrida en el SCB", "The SCB Run",
         "Cuarenta y dos mil ahorristas tienen un bono y un número de turno.", "Forty-two thousand savers hold a bond and a queue number.")
N("E76", "E75", "focus_generic_stockpile_currency", [ECO], [rmidea("mdr_vnm_scb_run"), money(-1.9), stab(0.03), corr_down(), fire(22, 550)],
  "El Banco del Estado abre la canilla", "The State Bank Opens the Tap", "Veinticuatro mil millones en crédito especial para que nadie se quede sin su plata. La mitad de esa cifra es lo que falta; la otra mitad, lo que cuesta que no se note.",
  "Twenty-four billion in special credit so that nobody loses their money. Half of that is what is missing; the other half is the price of nobody noticing.", avail=after("2022.10.20"), ai=60, mutex=("E77",))
N("E77", "E75", "Focus_Down_in_Flames", [ECO], [rmidea("mdr_vnm_scb_run"), stab(-0.09), pp(-23), corr_down(), corr_down(), fire(23, 45)],
  "Que quiebre", "Let It Fail", "El primer banco vietnamita que cierra las puertas de verdad. Los otros treinta y cuatro mandan a contar la caja esa misma noche.",
  "The first Vietnamese bank that really shuts its doors. The other thirty-four send someone to count the till that very night.", avail=after("2022.10.20"), ai=ALT)
N("E78", "E38", "ENG_hs2", [ECO], [money(-2.9), opin("JAP", R25), growth(), build(CEN, "infrastructure"), fire(24, 2000)],
  "El Shinkansen de 2010", "The Shinkansen of 2010", "Mil quinientos setenta kilómetros de Hanói a Saigón por cincuenta y seis mil millones de dólares, más de la mitad de lo que produce el país en un año. Tokio presta y Tokio construye.",
  "Fifteen hundred and seventy kilometres from Hanoi to Saigon for fifty-six billion dollars, more than half of what the country produces in a year. Tokyo lends and Tokyo builds.", avail=after("2010.6.1", CALM), ai=ALT)
N("E79", "E38", "Focus_Parliament_Constitution", [ECO, POL], [pp(17), stab(0.02), party(P_FRONT, 0.02), opin("JAP", N15)],
  "La Asamblea dice que no", "The Assembly Says No", "El 19 de junio de 2010 la Asamblea Nacional rechaza un proyecto del gobierno. Los diputados miran el tablero dos veces para estar seguros de que se podía.",
  "On 19 June 2010 the National Assembly votes down a government project. The deputies look at the board twice to make sure that was allowed.", avail=after("2010.6.19"), ai=60, mutex=("E78",), cost=5)
R("E41", pre="E39 & E79")
N("E80", "E15", "better_money", [ECO], [money(0.23), pp(-7), stab(-0.01), tidea("mdr_vnm_dong_float", 1460)],
  "Un solo sello para el oro", "One Stamp for Gold", "Desde 2012 solo vale el lingote con la marca SJC y solo el Estado lo acuña. El precio local se despega del mundial y no vuelve.",
  "From 2012 only the bar stamped SJC counts and only the state casts it. The local price comes away from the world's and does not return.", avail=after("2012.4.3"), ai=50)
N("E81", "E15", "Generic_Loadsamoney", [ECO], [stab(0.03), money(-0.11), party(P_REF, 0.02), fire(25, 800)],
  "Un lingote en cada colchón", "A Bar in Every Mattress", "La casa se paga en taels, la dote se paga en taels y el dong sirve para el vuelto. Que siga así.",
  "The house is paid for in taels, the dowry is paid in taels and the dong is for change. Let it stay that way.", avail=after("2012.4.3"), ai=ALT, mutex=("E80",))
R("E57", eff=[growth(), pp(7)], des="Cada enero un ancla corta el cable AAG frente a Vung Tau y todo el país carga las páginas a medias. Con cinco cables más, el ancla tiene que elegir.",
  den="Every January an anchor cuts the AAG cable off Vung Tau and the whole country loads half a page. With five more cables, the anchor has to choose.")

# ================================================================ A: rice, delta and climate
N("A47", "A3", "Farm_national_movement", [ECO, STA], [pp(-7), stab(-0.02)],
  "Se vencen los veinte años", "The Twenty Years Run Out", "Las tierras repartidas en 1993 vencen en 2013. En Tien Lang, un criador de camarones que desecó el mar a mano recibe a la policía con minas caseras y una escopeta de caza.",
  "The land handed out in 1993 expires in 2013. In Tien Lang a shrimp farmer who won his plot from the sea by hand meets the police with home-made mines and a hunting gun.", avail=after("2012.1.5"), ai=50, cost=5)
N("A48", "A47", "Farmers_strike", [ECO, STA], [stab(0.03), party(P_REF, 0.02), corr_up(), food(23)],
  "Cincuenta años más", "Fifty Years More", "La tierra sigue siendo de todo el pueblo y la administra el Estado; el campesino firma por cincuenta. El artículo sobre expropiar para obras «de desarrollo económico» queda como estaba.",
  "Land still belongs to the whole people and the state manages it; the farmer signs for fifty. The article on taking land for «economic development» stays as it was.", avail=after("2013.11.29"), ai=60)
N("A49", "A47", "ARM_privatise_land", [ECO, POL], [growth(), money(0.31), party(P_LIB, 0.05), party(P_HARD, -0.06), stab(-0.03), fire(26, 1500)],
  "Un título de propiedad", "A Title Deed", "Una palabra sale de la Constitución y once millones de familias tienen algo que vender, hipotecar o defender en un juzgado.",
  "One word leaves the Constitution and eleven million families have something to sell, mortgage or defend in court.", avail=after("2013.11.29"), ai=ALT, mutex=("A48",))
N("A50", "A48", "Generic_Barricade", [STA], [stab(-0.03), pp(-11)],
  "Treinta y ocho policías en Dong Tam", "Thirty-Eight Policemen in Dong Tam", "A cuarenta kilómetros de Hanói, los vecinos encierran a treinta y ocho agentes en la casa comunal y les dan de comer. La tierra es del aeropuerto militar, dice un mapa; no, dice otro.",
  "Forty kilometres from Hanoi the villagers lock thirty-eight officers in the communal house and feed them. The land belongs to the military airfield, says one map; no, says another.", avail=after("2017.4.15"), ai=50, cost=5)
N("A51", "A50", "FRA_riot", [STA, MIL], [civil("surveillance", 4), pp(23), stab(-0.05), party(P_HARD, 0.04), fire(27, 240)],
  "Tres mil hombres a las cuatro de la mañana", "Three Thousand Men at Four in the Morning", "La noche del 9 de enero de 2020 cortan la luz y los teléfonos de Dong Tam. Mueren tres policías y Le Dinh Kinh, de ochenta y cuatro años.",
  "On the night of 9 January 2020 Dong Tam's power and telephones are cut. Three policemen die, and so does Le Dinh Kinh, aged eighty-four.", avail=after("2020.1.9"), ai=45)
N("A52", "A50", "accept_treaty", [STA, COR], [corr_down(), stab(0.04), pp(-19), party(P_REF, 0.03), fire(28, 600)],
  "La huella del alcalde", "The Mayor's Fingerprint", "En 2017 el alcalde de Hanói firmó a mano y con el pulgar que no habría juicios. Se decide que un pulgar obliga.",
  "In 2017 the mayor of Hanoi signed by hand and with his thumb that there would be no trials. It is decided that a thumb is binding.", avail=after("2020.1.9"), ai=ALT, mutex=("A51",))
N("A53", "A15", "Dutch_Rijkwaterstaat", [ECO], [pp(-5)],
  "Arena", "Sand", "El Mekong ya no trae arena: la guardan las presas de arriba y la sacan las dragas de abajo. Singapur paga bien, y el hormigón de Saigón también tiene hambre.",
  "The Mekong no longer brings sand: the dams upstream keep it and the dredgers downstream take it. Singapore pays well, and Saigon's concrete is hungry too.", avail=after("2009.6.1"), ai=40, cost=5)
N("A54", "A53", "generic_ship1", [ECO, STA], [money(-0.13), fx("mdr_vnm_clean_air"), stab(0.02), tidea("mdr_vnm_live_with_water", 1460), pp(-11)],
  "Las dragas a tierra", "Dredgers Ashore", "Se confiscan ciento cuarenta barcazas en An Giang. Los contratistas de las autopistas preguntan con qué se hace una autopista.",
  "A hundred and forty barges are seized in An Giang. The motorway contractors ask what a motorway is made of.", ai=25)
N("A55", "A53", "generic_convoy", [ECO], [money(0.29), growth(), corr_up(), opin("SIN", R15), fire(29, 1200)],
  "Playas para Singapur", "Beaches for Singapore", "La isla vecina crece y la costa propia se encoge, con factura y a tantos dólares el metro cúbico.",
  "The neighbouring island grows and our own coast shrinks, with an invoice and at so many dollars the cubic metre.", ai=40, mutex=("A54",))
N("A56", "A1", "generic_hospital", [STA], [stab(-0.02), food(-17), pp(-5)],
  "Los patos de Tien Giang", "The Ducks of Tien Giang", "En enero de 2004 mueren gallinas en el delta y después mueren chicos en el Hospital Nacional de Hanói. La gripe es H5N1 y mata a seis de cada diez.",
  "In January 2004 chickens die in the delta and then children die at Hanoi's National Hospital. The flu is H5N1 and it kills six in ten.", avail=after("2004.1.8"), ai=60, cost=5)
N("A57", "A56", "focus_generic_field_hostpital", [STA], [money(-0.17), food(-23), stab(0.03), idea("mdr_vnm_flu_guard"), opin("USA", R15)],
  "Cuarenta y cuatro millones de aves", "Forty-Four Million Birds", "Se sacrifica una de cada seis y se vacuna al resto, casa por casa, con jeringas y bicicletas. Es la mayor campaña de vacunación de gallinas de la historia y funciona.",
  "One bird in six is culled and the rest are vaccinated, house by house, with syringes and bicycles. It is the largest poultry vaccination campaign in history and it works.", avail=after("2004.2.1"), ai=60)
idea_def("mdr_vnm_flu_guard", "health_care", {"mdr_disaster_resilience": 0.05, "stability_factor": 0.01, "consumer_goods_factor": 0.005}, "Guardia sanitaria", "Health Watch",
         "En cada comuna hay alguien que sabe a quién llamar cuando muere un pato.", "In every commune there is someone who knows whom to call when a duck dies.")
N("A58", "A56", "Generic_Disguise", [STA, ECO], [money(0.07), corr_up(), media_step(1), fire(30, 120)],
  "Que no salga en el diario", "Keep It out of the Papers", "Faltan diez días para el Tet y se comen gallinas en todas las mesas. El ministerio pide discreción.",
  "Tet is ten days away and there is a chicken on every table. The ministry asks for discretion.", avail=after("2004.2.1"), ai=ALT, mutex=("A57",))
R("A9", ai=30)
N("A59", "A9", "mechanized_agriculture", [ECO], [money(-0.09), stab(-0.02), food(13), idea("mdr_vnm_arabica")],
  "Arrancar la robusta", "Pull Up the Robusta", "El café cae a cuarenta centavos la libra y es culpa nuestra: plantamos tanto que fundimos a Guatemala. Ciento cincuenta mil hectáreas pasan a cacao, arábica y sombra.",
  "Coffee falls to forty cents a pound and the fault is ours: we planted so much that we ruined Guatemala. A hundred and fifty thousand hectares go over to cocoa, arabica and shade.", avail=after("2001.10.1"), ai=20)
idea_def("mdr_vnm_arabica", "ETH_coffee_exports", {"productivity_growth_modifier": 0.004, "mdr_food_production_factor": 0.02}, "Café de altura", "Highland Coffee",
         "Menos bolsas y mejor pagadas, desde Cau Dat.", "Fewer sacks and better paid, out of Cau Dat.")
N("A60", "A9", "Generic_Veggies", [ECO], [stab(-0.02), tidea("mdr_vnm_coffee_belt", 1825), fire(31, 1300)],
  "Regar y esperar", "Water and Wait", "El campesino de Dak Lak vende la moto y conserva las plantas. Alguien va a quebrar primero, y calcula que será Brasil.",
  "The farmer in Dak Lak sells the motorbike and keeps the bushes. Somebody will go under first, and he reckons it will be Brazil.", avail=after("2001.10.1"), ai=45, mutex=("A59",))
R("A10", pre="A59|A60")
N("A61", "A26", "Generic_Public_Works", [ECO, DIP], [money(-0.33), opin("LAO", R25), opin("CBD", N15), fire(32, 1500)],
  "Comprar un pedazo de la presa", "Buy a Piece of the Dam", "Vietnam se queja de las presas del Mekong y es socio de la de Luang Prabang. Mejor adentro, dicen en Hanói; el delta no opina, pero se sala.",
  "Vietnam complains about the Mekong dams and is a partner in the one at Luang Prabang. Better inside, they say in Hanoi; the delta has no opinion, but it is turning to salt.", avail=after("2011.4.19"), ai=40)
N("A62", "A26", "BRA_protect_the_amazon", [ECO, DIP], [pp(-17), opin("LAO", N25), opin("CBD", R25), food(29), idea("mdr_vnm_moratorium")],
  "Diez años sin presas", "Ten Years without Dams", "Hanói pide una moratoria y pone sobre la mesa lo que vale: electricidad propia, a precio de amigo, para que Vientián no necesite Xayaburi.",
  "Hanoi asks for a moratorium and puts its price on the table: its own electricity, at friendship rates, so that Vientiane does not need Xayaburi.", avail=after("2011.4.19"), ai=ALT, mutex=("A61",))
idea_def("mdr_vnm_moratorium", "water_conservation", {"mdr_food_production_factor": 0.04, "energy_gain_multiplier": -0.02, "stability_factor": 0.01}, "Moratoria del Mekong", "Mekong Moratorium",
         "El río sube cuando le toca.", "The river rises when it should.")
R("A25", pre="A24 & A20|A54|A55")

# ================================================================ D: diplomacy
R("D10", add=[old(5)])
R("D11", pre="D10")
N("D46", "D10", "icc_justice_court", [DIP], [pp(-23), opin("CHI", N25), opin("PHI", R25), opin("USA", R15), ws(0.02), fire(36, 900)],
  "Demandar en La Haya", "Sue in The Hague", "Los juristas tenían la demanda lista desde hacía años, con la carpeta cerrada. Manila ya presentó la suya, y dos expedientes pesan más que uno.",
  "The lawyers had had the case ready for years, in a closed folder. Manila has already filed its own, and two files weigh more than one.", avail=after("2014.6.1"), ai=ALT, mutex=("D11",))
R("D34", pre="D3|D4|D5")
N("D44", "D5", "alliance", [DIP, MIL], [pp(-37), stab(-0.04), ws(0.05), rmidea("mdr_vnm_four_nos"), fire(33, 5, "USA"), fire(34, 12, "CHI")],
  "Quemar los cuatro noes", "Burn the Four Noes", "Sin alianzas, sin bases, sin un país contra otro, sin la fuerza. Se tachan los dos primeros. En Hanói hay quien cuenta los kilómetros a la frontera: ciento sesenta.",
  "No alliances, no bases, no siding with one against another, no force. The first two are struck out. In Hanoi some people count the kilometres to the border: a hundred and sixty.", avail=after("2014.8.1", "country_exists = USA"), ai=ALT)
N("D48", "D27", "icc_justice_court", [DIP], [pp(11), opin("KOR", N15), stab(0.03), fire(37, 10, "KOR")],
  "Que lo diga Seúl", "Let Seoul Say It", "En Phong Nhi y en Ha My, en 1968, soldados coreanos mataron a doscientos vecinos. Hay una lápida con flores de loto pintadas encima del texto. Se pide que se destape.",
  "At Phong Nhi and Ha My, in 1968, Korean soldiers killed two hundred villagers. There is a gravestone with lotus flowers painted over the text. The request is to uncover it.", avail=after("2004.10.1"), ai=ALT)
N("D49", "D27", "generic_factory", [DIP, ECO], [money(0.23), opin("KOR", R25), stab(-0.02), growth()],
  "Dejar las flores de loto", "Leave the Lotus Flowers", "«Dejar atrás el pasado y mirar al futuro» es la fórmula oficial. El futuro trae nueve mil empresas coreanas y las viudas de Ha My hacen el almuerzo de aniversario solas.",
  "«Leave the past behind and look to the future» is the official formula. The future brings nine thousand Korean companies and the widows of Ha My cook the anniversary lunch on their own.", avail=after("2004.10.1"), ai=50, mutex=("D48",))
N("D50", "D31", "refuse_treaty", [DIP], [pp(13), opin("SER", R25), opin("SOV", R15), opin("USA", N15)],
  "Kosovo, no", "Kosovo, No", "Vietnam lleva seis semanas en el Consejo de Seguridad cuando Pristina se declara independiente. Un país que se reunificó a la fuerza no reconoce separaciones: se empieza por ahí y se termina en el Tíbet.",
  "Vietnam has been six weeks on the Security Council when Pristina declares independence. A country that was reunified by force does not recognise separations: one starts there and ends in Tibet.", avail=after("2008.2.17", "country_exists = SER"), ai=60, cost=5)
N("D51", "D31", "EU_UNSC", [DIP], [pp(-7), opin("USA", R25), opin("SER", N25), opin("SOV", N15), opin("CHI", N15)],
  "Un vecino nuevo en el mapa", "A New Neighbour on the Map", "Hanói reconoce a Kosovo y sorprende a los dos lados de la mesa. El embajador ruso pide que se lo repitan más despacio.",
  "Hanoi recognises Kosovo and surprises both sides of the table. The Russian ambassador asks for it to be repeated more slowly.", avail=after("2008.2.17", "country_exists = SER"), ai=ALT, mutex=("D50",), cost=5)
N("D52", "D21", "Generic_Pawns", [DIP], [pp(17), opin("SOV", R25), opin("UKR", N15), opin("USA", N15)],
  "Abstenerse", "Abstain", "En Kiev estudiaron miles de vietnamitas y hay un mercado entero que habla vietnamita. El 2 de marzo de 2022 la delegación aprieta el botón amarillo.",
  "Thousands of Vietnamese studied in Kyiv and there is a whole market that speaks Vietnamese. On 2 March 2022 the delegation presses the yellow button.", avail=after("2022.3.2", "country_exists = UKR"), ai=65, cost=5)
N("D53", "D21", "focus_generic_league_of_nations", [DIP], [pp(-13), opin("UKR", R50), opin("USA", R25), opin("GER", R15), stab(0.01), fire(39, 7, "SOV")],
  "Un vecino grande invade a uno chico", "A Large Neighbour Invades a Small One", "Dicho así, Vietnam ya votó hace mil años. La delegación aprieta el verde y en Moscú revisan los contratos de repuestos.",
  "Put that way, Vietnam cast its vote a thousand years ago. The delegation presses green and in Moscow they go over the spare parts contracts.", avail=after("2022.3.2", "country_exists = UKR"), ai=ALT, mutex=("D52",), cost=5)
N("D54", "D34", "GFX_brics", [DIP, ECO], [pp(11), opin("SOV", R15), opin("BRA", R15), opin("RAJ", R15), opin("USA", N15), money(0.11)],
  "Socio de los BRICS", "BRICS Partner", "Desde junio de 2025, décimo país socio: silla, micrófono y ningún voto. En la misma semana una delegación negocia aranceles en Washington.",
  "From June 2025, the tenth partner country: a chair, a microphone and no vote. In the same week a delegation is negotiating tariffs in Washington.", avail=after("2025.6.13"), ai=60)
N("D55", "D34", "EU_policies", [DIP, ECO], [pp(-7), opin("USA", R15), opin("GER", R15), opin("JAP", R15), growth()],
  "La silla de la OCDE", "The OECD Chair", "Se pide sitio en el otro club, el de París, que manda cuestionarios. El de la corrupción tiene ciento doce preguntas.",
  "A place is requested in the other club, the one in Paris, which sends questionnaires. The one on corruption has a hundred and twelve questions.", avail=after("2025.6.13"), ai=ALT, mutex=("D54",))

# ================================================================ S: the East Sea
R("S9", pre="S40|S41", add=[old(14)])
R("S10", pre="S7")
N("S38", "S1", "SOV_navy", [MIL, DIP], [money(0.31), opin("SOV", R50), opin("USA", N25), opin("CHI", N15), idea("mdr_vnm_russian_base")],
  "Los rusos no se van", "The Russians Stay", "En mayo de 2002 debían irse de Cam Ranh. Se renueva por veinticinco años y ahora se paga alquiler. El cine de la base vuelve a dar películas los domingos.",
  "They were due to leave Cam Ranh in May 2002. The lease is renewed for twenty-five years and now there is rent. The base cinema shows films on Sundays again.", avail=after("2002.3.1", "country_exists = SOV"), ai=ALT)
idea_def("mdr_vnm_russian_base", "nko_russian_friendship_idea", {"experience_gain_navy_factor": 0.07, "air_defence_factor": 0.05, "trade_opinion_factor": -0.03}, "Base rusa en Cam Ranh", "Russian Base at Cam Ranh",
         "Alquiler en repuestos, y a veces en rublos.", "Rent in spare parts, and sometimes in roubles.")
N("S39", "S1", "american_partnerships", [MIL, DIP], [money(0.43), opin("USA", R50), opin("CHI", N25), opin("SOV", N15), stab(-0.05), idea("mdr_vnm_us_base"), fire(34, 9, "CHI")],
  "Vuelve la Séptima Flota", "The Seventh Fleet Returns", "La pista que construyeron los estadounidenses en 1965 sigue siendo buena. En el muelle, un veterano de cada lado compara fechas.",
  "The runway the Americans built in 1965 is still sound. On the quay a veteran from each side compares dates.", avail=after("2016.5.23", "country_exists = USA", done("D16")), ai=ALT)
idea_def("mdr_vnm_us_base", "cold_war", {"army_defence_factor": 0.05, "air_defence_factor": 0.07, "stability_factor": -0.03, "receiving_investment_cost_modifier": -0.05}, "Flota estadounidense en Cam Ranh", "US Fleet at Cam Ranh",
         "Hay hamburguesas en Nha Trang y satélites chinos encima.", "There are hamburgers in Nha Trang and Chinese satellites overhead.")
mx("S23", "S38", "S39")
R("S23", des="Abierto a todos y alquilado a ninguno: entran rusos, estadounidenses, japoneses e indios, de a uno y con turno. Cada visitante mira quién estuvo antes.",
  den="Open to all and let to none: Russians, Americans, Japanese and Indians come in one at a time, by appointment. Each visitor checks who was there before.")
R("S24", pre="S23|S38|S39")
R("S37", pre="S23|S39")
N("S40", "S8", "refuse_treaty2", [ECO, DIP], [money(-0.37), opin("CHI", R15), stab(-0.02), ws(-0.01)],
  "Repsol levanta el ancla", "Repsol Weighs Anchor", "El pozo del bloque 136-03 ya estaba casi listo. Pekín avisó que atacaría los puestos de las Spratly, y Hanói pidió a la empresa que parara. Mil millones de indemnización, discretos.",
  "The well in block 136-03 was nearly done. Beijing warned that it would attack the Spratly outposts, and Hanoi asked the company to stop. A billion in compensation, quietly.", avail=after("2017.7.15"), ai=60)
N("S41", "S8", "Exxon", [ECO, MIL], [res(SGN, "oil", 5), ws(0.05), pp(-19), fire(42, 8, "CHI")],
  "La broca sigue bajando", "The Drill Keeps Going Down", "Doce guardacostas hacen un círculo alrededor del Deepsea Metro. A los nueve mil pies hay gas; a doscientos metros, cuarenta barcos chinos.",
  "Twelve coastguard ships form a ring around the Deepsea Metro. At nine thousand feet there is gas; at two hundred metres, forty Chinese ships.", avail=after("2017.7.15"), ai=ALT, mutex=("S40",))
N("S42", "S13", "military_mission", [STA, MIL], [ws(0.05), stab(0.02), opin("CHI", N15), fire(43, 300)],
  "Sesenta y cuatro nombres", "Sixty-Four Names", "Murieron el 14 de marzo de 1988 en el arrecife Gac Ma, en círculo y con la bandera, bajo ametralladoras chinas. Entran por fin en el manual de octavo.",
  "They died on 14 March 1988 on Gac Ma reef, in a circle and with the flag, under Chinese machine guns. They enter the eighth-grade textbook at last.", avail=after("2008.3.14"), ai=30)
N("S43", "S13", "Generic_Disguise", [STA, DIP], [opin("CHI", R15), pp(13), ws(-0.03), stab(-0.01)],
  "Un barco extranjero", "A Foreign Vessel", "A los pescadores de Ly Son los embiste siempre «un barco extranjero». El diario tiene la foto, el número del casco y la orden de no poner el país.",
  "The fishermen of Ly Son are always rammed by «a foreign vessel». The newspaper has the photograph, the hull number and an order not to name the country.", avail=after("2008.3.14"), ai=40, mutex=("S42",))

# ================================================================ R: Laos and Cambodia
R("R7", add=[old(13)])
R("R13", pre="R10 & R6")
N("R23", "R7", "coastal_fort", [DIP, MIL], [pp(-9), opin("CBD", N15)],
  "Un muelle demasiado largo en Ream", "A Pier Too Long at Ream", "El muelle nuevo de la base camboyana mide trescientos metros. Ningún barco camboyano pasa de cincuenta. Desde Phu Quoc se ve sin binoculares.",
  "The new pier at the Cambodian base is three hundred metres long. No Cambodian ship exceeds fifty. From Phu Quoc you can see it without binoculars.", avail=after("2019.7.22", "country_exists = CBD"), ai=50, cost=5)
N("R24", "R23", "Generic_Outside_Aid", [DIP], [money(-0.23), opin("CBD", R25), infl("VIE", "CBD", 5.3), stab(0.01)],
  "Pagar más que Pekín, un poco", "Outbid Beijing, a Little", "Un edificio para el Parlamento de Phnom Penh, un hospital, la autopista a Bavet. No alcanza para sacar a los chinos; alcanza para que atiendan el teléfono.",
  "A building for the parliament in Phnom Penh, a hospital, the motorway to Bavet. Not enough to get the Chinese out; enough to have the phone answered.", ai=50)
N("R25", "R23", "Generic_Policeman", [DIP, ECO], [opin("CBD", N25), pp(17), ws(0.02), fire(44, 5, "CBD")],
  "Los barcos pasan por nuestro río", "The Ships Use Our River", "Un tercio del comercio camboyano baja por el Mekong y sale por el delta. La aduana de Vinh Xuong empieza a leer los papeles con mucho cuidado.",
  "A third of Cambodia's trade goes down the Mekong and out through the delta. The customs post at Vinh Xuong begins to read the papers very carefully.", ai=ALT, mutex=("R24",))
N("R26", "R24|R25", "Dutch_Rivers", [DIP, ECO], [pp(-7)],
  "El canal de Funan", "The Funan Canal", "Ciento ochenta kilómetros para que Phnom Penh salga al mar sin pasar por Vietnam. Hun Manet pone la primera piedra el día del cumpleaños de su padre, con fuegos artificiales.",
  "A hundred and eighty kilometres so that Phnom Penh can reach the sea without going through Vietnam. Hun Manet lays the first stone on his father's birthday, with fireworks.", avail=after("2024.8.5", "country_exists = CBD"), ai=50, cost=5)
N("R27", "R26", "generic_mail", [DIP], [pp(9), opin("CBD", R15), fire(46, 700)],
  "Preguntar por escrito", "Ask in Writing", "Tres notas a la Comisión del Mekong sobre caudales, compuertas y pájaros. Se contestan las tres; ninguna dice cuánta agua.",
  "Three notes to the Mekong Commission on flows, gates and birds. All three are answered; none says how much water.", ai=60)
N("R28", "R26", "Dutch_Watermanagement", [DIP, ECO], [money(-0.61), pp(-13), fire(45, 8, "CBD")],
  "El canal lo pagamos nosotros", "We Will Pay for the Canal", "La mitad del costo y todos los hidrólogos, a cambio de que las compuertas las abra una mesa con dos sillas. Pekín había ofrecido la plata sin la mesa.",
  "Half the cost and all the hydrologists, in exchange for the gates being opened by a table with two chairs. Beijing had offered the money without the table.", avail=CALM, ai=ALT, mutex=("R27",))
N("R29", "R9", "generic_office_construct", [ECO, MIL], [money(0.27), opin("BRM", R25), fire(47, 1080)],
  "Mytel, con los generales", "Mytel, with the Generals", "Viettel es del Ejército vietnamita y se asocia con el Ejército birmano: diez millones de clientes en dos años. Una sociedad entre colegas.",
  "Viettel belongs to the Vietnamese army and goes into partnership with the Burmese army: ten million customers in two years. A company of colleagues.", avail=after("2018.2.12", "country_exists = BRM"), ai=50)
N("R30", "R9", "Generic_Corporatism", [ECO], [money(0.09), pp(7), corr_down(), opin("BRM", N15)],
  "Con esos socios, no", "Not with Those Partners", "La licencia de Rangún exige un socio con uniforme. Viettel se va a Burundi y a Perú, donde los socios usan corbata.",
  "The licence in Yangon requires a partner in uniform. Viettel goes to Burundi and Peru, where the partners wear ties.", avail=after("2018.2.12"), ai=ALT, mutex=("R29",))
R("R10", pre="R9")
N("R31", "R6", "Generic_Liberation", [STA, DIP], [stab(0.01), pp(-7), fire(48, 5)],
  "Cuarenta y dos nadadores", "Forty-Two Swimmers", "El 18 de agosto de 2022 cuarenta y dos vietnamitas salen corriendo de un casino de Kandal y se tiran al río Binh Di. Adentro los obligaban a estafar por teléfono. Cuarenta llegan.",
  "On 18 August 2022 forty-two Vietnamese run out of a casino in Kandal and jump into the Binh Di river. Inside they were forced to run telephone scams. Forty make it.", avail=after("2022.8.18"), ai=50, cost=5)

# ================================================================ M: armed forces
R("M21", pre="M9 & M10")
R("M24", pre="M16 & M20")
R("M26", pre="M21 & M23|M25")
N("M31", "M12", "SOV_gazprom_oil", [MIL, DIP], [exp(15), opin("SOV", R25), idea("mdr_vnm_siberian_credit"), fire(49, 40, "USA")],
  "Armas pagadas en Siberia", "Arms Paid for in Siberia", "Una empresa petrolera conjunta en Nenetsia gana dinero en Rusia y lo deja en Rusia, en una cuenta que compra aviones. Ningún banco ve pasar un dólar.",
  "A joint oil company in Nenetsia earns money in Russia and leaves it in Russia, in an account that buys aircraft. No bank sees a dollar go by.", avail=after("2023.1.1", "country_exists = SOV"), ai=45)
idea_def("mdr_vnm_siberian_credit", "sov_invest_ben", {"production_factory_efficiency_gain_factor": 0.05, "air_attack_factor": 0.04, "trade_opinion_factor": -0.02}, "Crédito siberiano", "Siberian Credit",
         "El petróleo de Nenetsia compra repuestos de Sujói.", "Oil from Nenetsia buys Sukhoi parts.")
N("M32", "M12", "F16", [MIL, DIP], [money(-0.79), exp(17), opin("USA", R25), opin("SOV", N25), opin("CHI", N15), idea("mdr_vnm_vipers")],
  "F-16 en Bien Hoa", "F-16s at Bien Hoa", "En la misma pista donde despegaban los Phantom, un instructor de Arizona explica el tablero. El alumno había aprendido en ruso y sus manos también.",
  "On the same runway the Phantoms used, an instructor from Arizona explains the panel. The student had learned in Russian and so had his hands.", avail=after("2023.9.10", "country_exists = USA", done("D16")), ai=ALT, mutex=("M31",))
idea_def("mdr_vnm_vipers", "air_power_projection_spirit", {"air_attack_factor": 0.07, "air_defence_factor": 0.05, "experience_gain_air_factor": 0.07}, "Escuadrón de F-16", "F-16 Squadron",
         "Los manuales están en inglés y los mecánicos, casi.", "The manuals are in English and the mechanics nearly are.")
N("M33", "M8", "Focus_Rifle_Production", [MIL, ECO], [money(-0.19), exp(9), opin("ISR", R25), build(HAN, "arms_factory")],
  "El Galil de Thanh Hoa", "The Galil of Thanh Hoa", "La fábrica Z111 compra una línea israelí completa. El fusil que reemplaza al Kaláshnikov está hecho por gente que también lo copió.",
  "Factory Z111 buys a complete Israeli line. The rifle that replaces the Kalashnikov is made by people who had copied it as well.", avail=after("2014.2.1"), ai=50)
N("M34", "M8", "Generic_Socialist_Machine_Gun", [MIL], [man(7000), exp(5), opin("SOV", R15), money(0.07), idea("mdr_vnm_old_rifle")],
  "El fusil de siempre", "The Same Old Rifle", "Hay catorce millones guardados, engrasados y envueltos en papel. Funcionan bajo el agua, en el barro y con quien nunca tiró.",
  "There are fourteen million in store, greased and wrapped in paper. They work under water, in mud and in the hands of someone who has never fired one.", avail=after("2014.2.1"), ai=25, mutex=("M33",))
idea_def("mdr_vnm_old_rifle", "revolutionary_army", {"army_org_factor": 0.02, "land_reinforce_rate": 0.03, "army_attack_factor": -0.02}, "El fusil de siempre", "The Same Old Rifle",
         "Se desarma con los ojos cerrados, y así se enseña.", "It comes apart with your eyes shut, and that is how it is taught.")
N("M35", "M24", "book2", [STA, DIP], [money(-0.09), stab(0.03), opin("USA", R15), fire(50, 500)],
  "Doscientos mil sin nombre", "Two Hundred Thousand without a Name", "Las madres ya tienen noventa años y hay que tomarles la muestra ahora. Tres laboratorios comparan saliva con huesos de Quang Tri.",
  "The mothers are ninety by now and the sample has to be taken at once. Three laboratories compare saliva with bones from Quang Tri.", avail=after("2013.1.14"), ai=50)

# ================================================================ I: society
R("I18", add=[old(2)])
R("I26", pre="I1")
N("I46", "I7", "generic_hospital2", [STA], [stab(-0.01), money(-0.05), idea("mdr_vnm_flu_guard"), opin("ITA", R15)],
  "El hospital se cierra por dentro", "The Hospital Locks Itself In", "Marzo de 2003: el médico italiano Carlo Urbani reconoce en Hanói una neumonía que nadie conoce. El Hospital Francés cierra la puerta con sus enfermeras adentro. Mueren cinco, y él. Vietnam es el primer país que la frena.",
  "March 2003: in Hanoi the Italian doctor Carlo Urbani recognises a pneumonia nobody knows. The French Hospital shuts its door with its nurses inside. Five die, and so does he. Vietnam is the first country to stop it.", avail=after("2003.3.5"), ai=70, cost=5)
N("I47", "I7", "Generic_Disguise", [STA, ECO], [money(0.06), media_step(1), stab(0.01), fire(51, 40)],
  "Una gripe de extranjeros", "A Foreigners' Flu", "El paciente era un empresario llegado de Hong Kong y los hoteles están llenos. El ministerio aconseja lavarse las manos.",
  "The patient was a businessman in from Hong Kong and the hotels are full. The ministry advises people to wash their hands.", avail=after("2003.3.5"), ai=ALT, mutex=("I46",), cost=5)
R("I8", pre="I46|I47")
N("I48", "I37", "border_patrol_increase", [STA], [stab(0.03), money(-0.29), "mdr_border_tighten = yes", civil("surveillance", 3), fire(52, 520)],
  "Rastrear hasta el quinto contacto", "Trace to the Fifth Contact", "Noventa y siete millones de personas y cero muertos hasta el 31 de julio. Se rastrea al contacto del contacto del contacto, y a Son Loi se le cierran los caminos con diez mil vecinos adentro.",
  "Ninety-seven million people and no deaths until 31 July. They trace the contact of the contact of the contact, and Son Loi has its roads closed with ten thousand villagers inside.", avail=after("2020.2.13"), ai=60)
N("I49", "I37", "Tourism_is_our_oil", [STA, ECO], [money(0.23), growth(), stab(-0.05), man(-9000), party(P_REF, -0.03)],
  "Abrir antes que nadie", "Open before Anyone Else", "Las fábricas de Bac Giang no paran y Da Nang vende sus playas vacías. En abril los hospitales de distrito ponen camas en el patio.",
  "The factories of Bac Giang do not stop and Da Nang sells its empty beaches. In April the district hospitals put beds in the yard.", avail=after("2020.2.13"), ai=ALT, mutex=("I48",))
N("I50", "I48|I49", "Astrazenaca", [STA], [money(-0.13), pp(11), "add_tech_bonus = { name = mdr_vnm_nanocovax bonus = 0.17 uses = 1 category = CAT_genetics }", fire(53, 300)],
  "Nanocovax", "Nanocovax", "Una vacuna propia, probada en trece mil voluntarios de Long An y Hung Yen. Falta un número en la carpeta, siempre el mismo.",
  "A vaccine of our own, tested on thirteen thousand volunteers in Long An and Hung Yen. One number is missing from the file, always the same one.", avail=after("2020.12.17"), ai=30)
N("I51", "I48|I49", "generic_healthcare", [STA, DIP], [money(-0.31), stab(0.03), opin("USA", R15), opin("CHI", R15), opin("SOV", R15), opin("CUB", R15), man(5000)],
  "Vacunas de todas las banderas", "Vaccines from Every Flag", "AstraZeneca, Moderna, Sinopharm, Sputnik y Abdala en la misma heladera. La diplomacia de bambú, en ampollas; en Saigón algunos preguntan de cuál les toca y se van.",
  "AstraZeneca, Moderna, Sinopharm, Sputnik and Abdala in the same fridge. Bamboo diplomacy, in vials; in Saigon some ask which one they are getting and leave.", avail=after("2021.3.8"), ai=55, mutex=("I50",))
N("I52", "I25", "Armenia_Remembering_the_Lost", [STA, DIP], [stab(0.03), party(P_HARD, -0.02), opin("USA", R25), pp(-9), fire(54, 700)],
  "La reja de Bien Hoa", "The Gate at Bien Hoa", "Dieciséis mil soldados del ejército que perdió están en un cementerio cerrado por el Ejército que ganó. Se quita el cerrojo y las familias entran con machetes para la maleza.",
  "Sixteen thousand soldiers of the army that lost lie in a cemetery locked by the army that won. The bolt comes off and the families go in with machetes for the undergrowth.", avail=after("2006.11.27"), ai=45)
N("I53", "I25", "Generic_Communist_Propaganda02", [STA], [party(P_HARD, 0.03), ws(0.02), opin("USA", N15), pp(13)],
  "Una sola memoria", "One Memory Only", "Hubo una guerra, un bando y una victoria. Los otros muertos figuran como «títeres» en el cartel y como tíos en casi todas las casas del sur.",
  "There was one war, one side and one victory. The other dead appear as «puppets» on the sign and as uncles in almost every house in the south.", avail=after("2006.11.27"), ai=30, mutex=("I52",))
N("I54", "I8", "Cambridge_Uni", [STA, DIP], [money(-0.07), opin("USA", R25), "add_tech_bonus = { name = mdr_vnm_fulbright bonus = 0.13 uses = 1 category = CAT_industry }", fire(55, 200)],
  "Fulbright, con Kerrey", "Fulbright, with Kerrey", "La primera universidad privada sin fines de lucro preside su consejo con un exsenador que en 1969, en Thanh Phong, comandó un pelotón que mató a veinte civiles. Él lo contó en 2001.",
  "The first private non-profit university has as chairman a former senator who in 1969, at Thanh Phong, led a squad that killed twenty civilians. He told the story in 2001.", avail=after("2016.5.25"), ai=50)
N("I55", "I8", "BLR_High_quality_education", [STA], [money(-0.17), pp(9), party(P_HARD, 0.02), tidea("mdr_vnm_education_push", 1825)],
  "Universidades de casa", "Home-Grown Universities", "La plata va a Hanói, Hue y Can Tho, con el curso de marxismo-leninismo obligatorio y el laboratorio optativo.",
  "The money goes to Hanoi, Hue and Can Tho, with the Marxism-Leninism course compulsory and the laboratory optional.", avail=after("2016.5.25"), ai=20, mutex=("I54",))
N("I56", "I29", "economic_machina_tools_factory", [STA], [money(0.05), stab(-0.04), corr_up(), fire(56, 20)],
  "Seis mil setecientos árboles", "Six Thousand Seven Hundred Trees", "Hanói tala sus caobas centenarias para plantar otras más derechas. Un funcionario explica que no hace falta consultar al pueblo para cortar un árbol.",
  "Hanoi fells its hundred-year-old mahogany trees to plant straighter ones. An official explains that there is no need to consult the people to cut down a tree.", avail=after("2015.3.17"), ai=ALT)
N("I57", "I29", "BRA_reforest_amazon", [STA], [stab(0.03), pp(-7), corr_down(), fx("mdr_vnm_clean_air")],
  "Cintas en los troncos", "Ribbons on the Trunks", "Cuatro días después, con quinientos ya en el suelo, el alcalde para las motosierras. Sesenta mil personas lo habían pedido en Facebook y varios miles abrazados a una caoba.",
  "Four days later, with five hundred already on the ground, the mayor stops the chainsaws. Sixty thousand people had asked for it on Facebook and several thousand while hugging a mahogany.", avail=after("2015.3.20"), ai=55, mutex=("I56",))
N("I58", "I5|I6", "FRA_cinema", [STA, DIP], [ws(0.03), pp(9), opin("CHI", N15), media_step(1)],
  "Nueve rayas en un dibujo animado", "Nine Dashes in a Cartoon", "Un mapa aparece tres segundos detrás de un yeti. La película sale de los cines, cae una funcionaria del comité de censura y cuatro años después le pasa lo mismo a Barbie.",
  "A map appears for three seconds behind a yeti. The film is pulled from cinemas, an official on the censorship board falls and four years later the same thing happens to Barbie.", avail=after("2019.10.13"), ai=60, cost=5)
N("I59", "I5|I6", "generic_office_construct", [STA], [media_step(-1), party(P_LIB, 0.02), opin("USA", R15), stab(0.01), ws(-0.02)],
  "Que la vean y se rían", "Let Them Watch and Laugh", "Nadie pierde un archipiélago por una película de chicos. En las salas de Hai Phong, cuando aparece el mapa, el público silba por su cuenta.",
  "No one loses an archipelago over a children's film. In the cinemas of Hai Phong, when the map appears, the audience boos of its own accord.", avail=after("2019.10.13"), ai=ALT, mutex=("I58",), cost=5)
R("I35", pre="I12 & I20 & I27")
R("I44", pre="I23|I24")

# ================================================================ meeting points: what comes after a fork, whichever road was taken
R("P18", pre="P34|P35")
R("PB7", pre="PB5|PB6")
R("PC8", pre="PC5|PC6")
R("E13", pre="E3|E4")
R("E16", pre="E80|E81")
R("E36", pre="E34|E35")
R("E55", pre="E30|E31|E66")
R("E62", pre="E76|E77")
R("A21", pre="A18|A19")
R("A36", pre="A57|A58")
R("A46", pre="A61|A62")
R("D28", pre="D48|D49")
R("D32", pre="D50|D51")
R("S14", pre="S42|S43")
R("S15", pre="S42|S43")
R("S21", pre="S19|S20")
R("S22", pre="S19|S20")
R("I38", pre="I52|I53")
R("I41", pre="I56|I57")

R("P6", pre="P7|P29")   # shorter line
