# Structure of the Mongolia tree (runs last): forks, joins, shortcuts and dead ends. Helpers: herramientas/arbol_comun.py.
import arbol_comun
arbol_comun.install(globals(), "mon", "MON")

# ================================================================ repeated or filler focuses
drop("E30", "E55")    # underground mine, twice
drop("N38", "N37")    # Sainshand park, also E19
drop("N8", "N7")      # coal railway, also E9
drop("X42", "X27")    # Ulaanbaatar Dialogue, also X3
drop("X40", "X35")
drop("X50")
drop("I7")            # Naadam, also K3
drop("K47", "K13")
drop("K37", "K36")
drop("K31", "K29")
drop("K28")
drop("K15")
drop("E66")           # stable togrog, also E21
drop("S37")           # yurt tourism, also E18 and K36
drop("S49")
drop("M40")
drop("M29")
drop("M24", "M6")
drop("I27", "I26")
drop("N53")
drop("G31")
drop("G38")
drop("G39")
drop("G40")
R("E7B", es="El cobre es de los mongoles", en="The Copper Belongs to the Mongols")
R("X33", eff=[opin("RAJ", "mdr_mon_rel_25"), money(0.05)])

# ================================================================ P: politics
R("P2", ai=60)
N("P30", "P1", "BRA_democracy_triumphant", [POL, STA], [party(P_DP, 0.07), stab(0.05), pp(-23)],
  "Un gabinete con los demócratas", "A Cabinet with the Democrats", "Con 72 bancas de 76 no hace falta invitar a nadie. Se invita igual: en la estepa, al que llega de noche se le abre.",
  "With 72 seats out of 76 nobody needs inviting. They are invited anyway: on the steppe you open the door to whoever arrives at night.", ai=ALT, mutex=("P2",))
R("P3", pre="P2|P30", ai=25)
R("P5", pre="P2|P30", ai=40)
R("P13", pre="P2|P30", ai=25)
N("P32", "P2|P30", "focus_generic_sheep", [POL, STA], [idea("mdr_mon_open_range"), party(P_NAT, 0.03)],
  "La tierra no se vende", "The Land Is Not for Sale", "Quien nunca puso un alambrado no necesita escritura. Los bancos, en cambio, no prestan contra el horizonte.",
  "People who never put up a fence need no title deed. Banks, however, will not lend against the horizon.", avail="date > 2002.6.1", ai=ALT, mutex=("P13",))
idea_def("mdr_mon_open_range", "agrarian_economy_idea", {"stability_factor": 0.04, "receiving_investment_cost_modifier": 0.05, "political_power_gain": 0.03},
         "Pasto de todos", "Everybody's Pasture", "La tierra es común, como en tiempos de los kanes. El crédito también falta, como en tiempos de los kanes.",
         "The land is held in common, as in the days of the khans. Credit is scarce, also as in the days of the khans.")
R("P14", pre="P13|P32")
N("P31", "P3", "CUB_mining", [POL, COR], [corr_up(), money(0.23), pp(29), idea("mdr_mon_licence_rush")],
  "Licencias para los amigos", "Licences for Friends", "Un mapa del país, un lápiz rojo y una lista de apellidos. En dos años queda concesionado casi medio territorio.",
  "A map of the country, a red pencil and a list of surnames. Within two years almost half the territory is under licence.", avail="date > 2005.6.1", ai=6, mutex=("P4",))
idea_def("mdr_mon_licence_rush", "corruption_7", {"tax_gain_multiplier_modifier": 0.03, "corruption_cost_factor": 0.09, "stability_factor": -0.03},
         "Fiebre de licencias", "Licence Rush", "Cada diputado conoce a alguien que sabe dónde hay oro.", "Every MP knows somebody who knows where there is gold.")
R("P4", ai=30)
R("P15", pre="P4|P31", add=[rmidea("mdr_mon_licence_rush")])
N("P46", "P2|P30", "Election", [POL, STA], [stab(-0.03), party(P_DP, 0.07), pp(17)],
  "Repetir la elección de 2004", "Rerun the 2004 Election", "Treinta y seis a treinta y cuatro. En lugar de repartirse los ministerios, se vuelve a preguntar.",
  "Thirty-six to thirty-four. Instead of sharing out the ministries, we ask the voters again.", avail="date > 2004.6.27", ai=ALT, mutex=("P5",))
R("P17", pre="P5|P46")
R("P27", pre="P5")
R("P6", pre="P5|P46", ai=60)
N("P34", "P5|P46", "elections_01", [POL, STA], [stab(0.05), pp(-41), party(P_DP, 0.05), corr_down()],
  "Abrir las urnas delante de todos", "Open the Ballot Boxes in Front of Everyone", "La noche del 29 de junio se vuelve a contar en la plaza, con termos de té salado. Amanece y la sede del partido sigue en pie.",
  "On the night of 29 June the votes are recounted in the square, with flasks of salted tea. Dawn comes and the party headquarters is still standing.",
  avail="date > 2008.6.28 has_stability > 0.5", ai=ALT, mutex=("P6",))
R("P7A", pre="P6|P34", ai=60)
R("P10A", pre="P9A & P14A")
R("P21A", ai=20)
N("P40", "P10A", "Focus_Parliament_Constitution", [POL], [stab(0.03), party(P_DP, 0.03), pp(23)],
  "Un Gran Jural de 126 asientos", "A Great Khural of 126 Seats", "La enmienda de 2023 agrega cincuenta bancas y listas proporcionales. Los carpinteros del Palacio de Gobierno trabajan de noche.",
  "The 2023 amendment adds fifty seats and proportional lists. The carpenters at the Government Palace work nights.", avail="date > 2023.5.31", ai=25)
N("P41", "P10A", "Paternal_Autocrat", [POL], [pp(61), stab(-0.03), idea("mdr_mon_presidential")],
  "Un presidente que mande", "A President Who Rules", "Menos sesiones, más decretos. La puerta por la que entra un buen presidente queda abierta para el siguiente.",
  "Fewer sessions, more decrees. The door a good president walks through stays open for the next one.", avail="date > 2019.11.14", ai=ALT, mutex=("P40",))
idea_def("mdr_mon_presidential", "generic_government", {"political_power_gain": 0.11, "stability_factor": -0.02},
         "República presidencial", "Presidential Republic", "Un solo despacho con la luz prendida.", "One single office with the light on.")
R("P11A", pre="P10A")
N("P35", "P13A", "focus_generic_court", [POL, COR], [fire(1)],
  "El arresto de un expresidente", "The Arrest of a Former President", "Al amanecer del 13 de abril de 2012, cientos de policías rodean la casa de Enkhbayar. Lo sacan descalzo, delante de las cámaras.",
  "At dawn on 13 April 2012 hundreds of police surround Enkhbayar's house. He is taken out barefoot, in front of the cameras.", avail="date > 2012.4.12", ai=30)
N("P44", "P7B", "Generic_Political_Purge", [POL, COR], [corr_down(), pp(-31), party(P_MPP, -0.03), rmidea("mdr_mon_licence_rush")],
  "Purgar al propio partido", "Purge Our Own Party", "La lista de expulsados es más larga que la de candidatos. Los que quedan duermen con la puerta trabada.",
  "The list of the expelled is longer than the list of candidates. Those who remain sleep with the door bolted.", ai=ALT)
mx("P44", "P8B")
R("P10B", pre="P9B|P44")
R("P19B", pre="P18B")
N("P42", "P10C", "MEX_Defend_the_constitution", [POL, STA], [stab(0.09), pp(-47), rmidea("mdr_mon_strongman"), rmidea("mdr_mon_emergency_rule"), party(P_DP, 0.09)],
  "Devolver las llaves", "Hand Back the Keys", "El hombre fuerte convoca elecciones que puede perder. Sus propios guardias le preguntan si se siente bien.",
  "The strongman calls an election he could lose. His own guards ask whether he is feeling well.", avail="has_stability > 0.43", ai=ALT, mutex=("P11C",))
N("P43", "P21C", "Goal_Turkmen_Niyazov", [POL], [idea("mdr_mon_forever"), pp(71), opin("USA", "mdr_mon_rel_neg_25"), opin("JAP", "mdr_mon_rel_neg_25")],
  "Una estatua más alta que la de Gengis", "A Statue Taller than Genghis's", "La pagan los mineros y la mira el desierto. Este camino no sigue: solo dura.",
  "The miners pay for it and the desert looks at it. This road goes nowhere; it merely lasts.", ai=ALT)
idea_def("mdr_mon_forever", "goal_generic_military_dictatorship", {"political_power_factor": 0.19, "stability_factor": -0.05, "receiving_investment_cost_modifier": 0.17, "tax_gain_multiplier_modifier": -0.05},
         "Presidente para siempre", "President for Life", "Nadie se atreve a decirle que el retrato está torcido.", "Nobody dares tell him the portrait is crooked.")
R("P12", pre="P11A|P11B|P11C|P42", ai=50)
N("P37", "P12", "MEX_Political_corruption", [POL, COR], [fire(2)],
  "La lista del fondo para pequeñas empresas", "The Small Business Fund List", "Un crédito blando para talleres y panaderías terminó en empresas de diputados y ministros. La lista aparece en noviembre de 2018.",
  "Soft loans meant for workshops and bakeries ended up with firms belonging to MPs and ministers. The list surfaces in November 2018.", avail="date > 2018.10.31", ai=35)
N("P38", "P37", "coal_mining", [POL, COR, STA], [fire(3)],
  "El carbón que cruzó sin papeles", "The Coal That Crossed without Papers", "Diciembre de 2022, veinticinco grados bajo cero. Miles de jóvenes en la plaza Sükhbaatar preguntan cuántos camiones pasaron.",
  "December 2022, twenty-five below. Thousands of young people in Sükhbaatar Square ask how many lorries went through.", avail="date > 2022.12.3", ai=35)
N("P39", "P38", "USA_Letter_of_Resignation", [POL, STA], [fire(4)],
  "Un bolso en una foto", "A Handbag in a Photo", "Mayo de 2025: una escapada de compromiso, unas carteras de marca y una pregunta sencilla sobre el sueldo de un primer ministro.",
  "May 2025: an engagement getaway, designer bags and one simple question about a prime minister's salary.", avail="date > 2025.5.13", ai=30)
R("P28", pre="P27")
R("P23", pre="P22")
R("P26", pre="P25")

# ================================================================ E: economy
R("E2", ai=30)
R("E5A", ai=30)
R("E29", pre="E6A|E6B")
R("E24", pre="E23")
R("E14", ai=20)
R("E15", ai=30, add=[fire(5, 2070)], des="La ley retira las licencias de los yacimientos estratégicos. A la canadiense Khan Resources le toca Dornod, y a sus abogados, trabajo por seis años.",
  den="The law withdraws the licences of strategic deposits. Canada's Khan Resources loses Dornod, and its lawyers gain six years of work.")
N("E84", "E14", "accept_treaty", [ECO, FOR], [money(0.13), opin("CAN", "mdr_mon_rel_25"), opin("SOV", "mdr_mon_rel_neg_15"), build(E, "mdr_uranium_mine")],
  "Respetar la licencia de Khan Resources", "Honour the Khan Resources Licence", "Los rusos querían la misma mina. Se les muestra un papel firmado y se les sirve otro vodka.",
  "The Russians wanted the same mine. We show them a signed paper and pour them another vodka.", avail="date > 2008.6.1", ai=ALT, mutex=("E15",))
R("E33", pre="E15|E84")
N("E83", "E15|E84", "align_to_france", [ECO, FOR, RSC], [money(0.19), opin("FRA", "mdr_mon_rel_25"), infl("FRA", "MON", 2.3), build(E, "mdr_uranium_mine")],
  "El uranio de Zuuvch-Ovoo", "The Uranium of Zuuvch-Ovoo", "Veinticinco años de sondeos franceses en Dornogovi terminan en una firma, en enero de 2025. Los pastores piden que alguien mida el agua.",
  "Twenty-five years of French drilling in Dornogovi end in a signature in January 2025. The herders ask for somebody to test the water.", avail="date > 2024.10.1", ai=25, mutex=("E33",))
N("E85", "E17", "focus_CHL_focus_on_cattle_and_wool", [ECO], [money(0.17), growth(), idea("mdr_mon_goat_boom"), fire(7, 1340)],
  "Más cabras", "More Goats", "Una cabra da cachemira y se come la raíz. Con veinte millones, la cuenta cierra; el pasto, no.",
  "A goat gives cashmere and eats the root. With twenty million of them the sums add up; the grass does not.", ai=12, mutex=("E43",))
idea_def("mdr_mon_goat_boom", "agriculture", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.002, "stability_factor": -0.01},
         "Fiebre de la cachemira", "Cashmere Fever", "Milán compra todo. El Gobi avanza seis pasos por año.", "Milan buys it all. The Gobi advances six steps a year.")
R("E44", pre="E43|E85")
N("E81", "E4", "focus_generic_merchant_fleet", [ECO, FOR], [money(-0.07), opin("SOV", "mdr_mon_rel_15"), opin("JAP", "mdr_mon_rel_15"), idea("mdr_mon_sea_route")],
  "Vender al mar", "Sell to the Sea", "Cuatro mil kilómetros de vía rusa hasta el Pacífico. Cada tonelada llega cansada, pero la compra quien queremos.",
  "Four thousand kilometres of Russian track to the Pacific. Every tonne arrives tired, but we choose who buys it.", ai=ALT, mutex=("E26",))
idea_def("mdr_mon_sea_route", "generic_train_tracks", {"resource_export_multiplier_modifier": 0.03, "foreign_influence_defense_modifier": 0.05, "tax_gain_multiplier_modifier": -0.01},
         "Salida al Pacífico", "Outlet to the Pacific", "El país sin mar tiene una marina mercante: trescientos barcos que nunca vieron una vaca.", "The landlocked country has a merchant navy: three hundred ships that never saw a cow.")
R("E27", pre="E26|E81")
R("E19", pre="E13 & E10A|E10B")
R("E8", ai=20)
N("E86", "E11", "focus_RAJ_issue_bonds_on_the_stock_market", [ECO, STA], [stab(0.04), idea("mdr_mon_citizen_shares"), money(-0.05)],
  "Mil setenta y dos acciones por persona", "One Thousand and Seventy-Two Shares Each", "Cada mongol recibe un pedazo de Tavan Tolgoi. Hay abuelas que preguntan dónde se guarda y si come.",
  "Every Mongolian gets a piece of Tavan Tolgoi. Some grandmothers ask where to keep it and what it eats.", avail="date > 2011.3.31", ai=25, mutex=("E63",))
idea_def("mdr_mon_citizen_shares", "economic_increase", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.01, "political_power_gain": 0.02},
         "Accionistas de a caballo", "Shareholders on Horseback", "El primer dividendo tardó nueve años. Alcanzó para una oveja.", "The first dividend took nine years. It was enough for a sheep.")
N("E80", "E8", "asian_bank", [ECO, FOR], [money(0.41), infl("CHI", "MON", 6.3), stab(0.02), "add_timed_idea = { idea = mdr_mon_china_dependence days = 1460 }"],
  "El canje de yuanes", "The Yuan Swap Line", "Pekín presta sin mandar una misión. Manda, en cambio, un calendario.", "Beijing lends without sending a mission. It sends a calendar instead.",
  avail=DEBT, ai=6, mutex=("E20",))
R("E20", ai=30)
R("E21", pre="E20|E12|E80")
R("E37", add=[fire(6, 1870)], des="Mil quinientos millones de dólares a tasa de país serio, en noviembre de 2012. Vencen de a poco: el primer pedazo, a cinco años.",
  den="Fifteen hundred million dollars at a serious country's rate, in November 2012. They fall due in pieces: the first one in five years.", ai=25)
N("E82", "E8", "focus_generic_reduce_unneccessary_expenditure", [ECO, EXP], [stab(-0.02), pp(-17), idea("mdr_mon_no_debt")],
  "No gastar el cobre de mañana", "Not Spending Tomorrow's Copper", "Los banqueros de Nueva York se van con la valija llena de folletos. El ministro de Obras no le habla más al de Finanzas.",
  "The New York bankers leave with a suitcase full of brochures. The public works minister is no longer speaking to the finance minister.", avail="date > 2012.1.1", ai=ALT, mutex=("E37",))
idea_def("mdr_mon_no_debt", "well_balanced", {"interest_rate_multiplier_modifier": -0.41, "productivity_growth_modifier": -0.002, "stability_factor": 0.02},
         "País sin bonos", "A Country without Bonds", "Creció menos en 2012. En 2016 nadie supo cómo agradecerlo.", "It grew less in 2012. By 2016 nobody knew whom to thank.")
R("E39", pre="E21|E82")
R("E22", pre="E19 & E21|E82 & E44|E46")
R("E57", pre="E27")
R("E60", pre="E59")
R("E35", pre="E22")

# ================================================================ S: the steppe
R("S8", pre="S1", des="Tras el dzud, cientos de miles de pastores sin rebaño plantan su ger en las laderas de la capital. No hay agua, ni cloacas, ni a dónde volver.",
  den="After the dzud hundreds of thousands of herders without herds pitch their gers on the capital's hillsides. There is no water, no sewer and nothing to go back to.")
R("S2", ai=30)
N("S60", "S1", "Generic_Hedonism", [ECO, STA], [money(0.09), stab(0.01)],
  "Vender la carne antes de la nieve", "Sell the Meat before the Snow", "Faenar en noviembre lo que enero mataría gratis. Es buen negocio mientras el invierno sea normal.",
  "Slaughter in November what January would kill for free. It is good business as long as the winter is normal.", ai=ALT, mutex=("S2",))
R("S5", pre="S3|S60")
R("S4", pre="S2|S60")
R("S16", ai=20)
N("S61", "S15", "focus_generic_land_redistribution", [ECO, POL], [money(0.07), idea("mdr_mon_fences"), stab(-0.02)],
  "Alambrar la estepa", "Fence the Steppe", "El primer poste se clava en Töv. El primer caballo que se lo lleva por delante es del gobernador.",
  "The first post goes in at Töv. The first horse to run into it belongs to the governor.", ai=ALT, mutex=("S16",))
idea_def("mdr_mon_fences", "agricultural_reforms", {"productivity_growth_modifier": 0.005, "stability_factor": -0.03, "tax_gain_multiplier_modifier": 0.01},
         "Estepa alambrada", "Fenced Steppe", "Más carne por hectárea y menos vecinos por invierno.", "More meat per hectare and fewer neighbours per winter.")
R("S17", pre="S16|S61")
N("S65", "S8", "border_patrol_increase", [POL, INT], [pp(13), stab(-0.02), idea("mdr_mon_closed_capital")],
  "Cerrar la capital", "Close the Capital", "Desde enero de 2017 nadie nuevo puede registrarse en Ulán Bator. Llegan igual; solo que ahora no figuran.",
  "From January 2017 no newcomer may register in Ulaanbaatar. They come anyway; they just do not appear on any list.", avail="date > 2017.1.9", ai=12, mutex=("S42",))
idea_def("mdr_mon_closed_capital", "generic_repression", {"stability_factor": 0.01, "productivity_growth_modifier": -0.002, "social_cost_multiplier_modifier": -0.05},
         "Capital cerrada", "Closed Capital", "Sin registro no hay médico ni escuela. Tampoco estadística.", "No registration means no doctor and no school. No statistics either.")
R("S29", ai=20)
N("S62", "S28", "focus_generic_agricultural_subsidies", [ECO, FOR], [money(0.13), opin("KOR", "mdr_mon_rel_25"), infl("KOR", "MON", 2.7), stab(-0.02)],
  "Arrendar el trigo a Seúl", "Lease the Wheat to Seoul", "Corea busca graneros fuera de casa y Dornod tiene llanura de sobra. En el bazar preguntan qué pasa si un año falta pan acá.",
  "Korea is looking for granaries abroad and Dornod has plains to spare. At the bazaar they ask what happens the year we run short of bread.", avail="date > 2009.6.1", ai=ALT, mutex=("S29",))
R("S30", pre="S29|S62")
N("S63", "S12 & S15", "BRA_reforest_amazon", [ENV, STA], [stab(0.02), "mdr_mon_green_wall = yes", money(-0.06)],
  "Mil millones de árboles", "A Billion Trees", "Octubre de 2021: cada minera se compromete a plantar. Los viveros descubren que nadie había contado los baldes.",
  "October 2021: every mining firm pledges to plant. The nurseries discover that nobody had counted the buckets.", avail="date > 2021.10.3", ai=20)
R("S14", pre="S5 & S12", des="Un pastor con placa solar, teléfono y doscientas ovejas sabe el precio de la lana en Milán y el lugar exacto donde está el pozo.",
  den="A herder with a solar panel, a phone and two hundred sheep knows the price of wool in Milan and the exact spot where the well is.")
N("S64", "S26|S51", "dpr_snow", [STA, ENV], [fire(8)],
  "El dzud blanco de 2024", "The White Dzud of 2024", "Sesenta centímetros de nieve sobre hielo. Los animales oyen el pasto debajo y no llegan.",
  "Sixty centimetres of snow over ice. The animals can smell the grass underneath and cannot reach it.", avail="date > 2024.1.15", ai=40)
R("S45", pre="S14|S32")
R("S38", ai=30)
R("S47", pre="S17 & S39|S40 & S44|S64")

# ================================================================ X: the third neighbour
N("X51", "X1", "Russian_Statocratic_Government" if False else "align_to_russia", [FOR, ECO], [fire(22)],
  "Once mil millones de rublos", "Eleven Billion Roubles", "La deuda soviética es más grande que el país. En diciembre de 2003 Moscú ofrece borrar el 98%.",
  "The Soviet debt is bigger than the country. In December 2003 Moscow offers to wipe out 98% of it.", avail="date > 2003.12.1", ai=35)
N("X52", "X1", "align_to_china", [FOR, ECO], [opin("CHI", "mdr_mon_rel_25"), money(0.15), infl("CHI", "MON", 3.1)],
  "Una visita de Pekín", "A Visit from Beijing", "Junio de 2003: el presidente chino elige Ulán Bator para uno de sus primeros viajes y deja trescientos millones en préstamos blandos sobre la mesa.",
  "June 2003: China's president picks Ulaanbaatar for one of his first trips and leaves three hundred million in soft loans on the table.", avail="date > 2003.6.3", ai=30)
R("X9A", pre="X4 & X5|X6|X8", ai=60)
R("X9B", pre="X52", ai=6)
R("X9C", pre="X51", ai=6)
R("X10", pre="X9A|X9C")
R("X13", pre="X10 & X11", ai=30)
R("X38", pre="X9C")
R("X39", pre="X9C|X9A", ai=20)
N("X54", "X33", "modern_refinery_industry", [ECO, FOR], [rmidea("mdr_mon_oil_dependence"), build(E, "synthetic_refinery"), opin("RAJ", "mdr_mon_rel_25"), opin("SOV", "mdr_mon_rel_neg_15"), idea("mdr_mon_own_fuel")],
  "Una refinería con crédito indio", "A Refinery on Indian Credit", "Más de mil millones de dólares a mil kilómetros de cualquier puerto. Rosneft, que vende casi toda la nafta del país, felicita por escrito.",
  "More than a billion dollars, a thousand kilometres from any port. Rosneft, which sells the country nearly all its petrol, sends written congratulations.", avail="date > 2018.6.22", ai=30)
idea_def("mdr_mon_own_fuel", "generic_oil", {"foreign_influence_defense_modifier": 0.07, "productivity_growth_modifier": 0.002},
         "Nafta propia", "Our Own Petrol", "En enero, cuando Siberia tose, los tractores arrancan igual.", "In January, when Siberia coughs, the tractors still start.")
N("X55", "X39", "NordStream", [ECO, FOR], [money(0.17), idea("mdr_mon_gas_toll"), fire(19, 410)],
  "Cobrar el paso en gas", "Collect the Toll in Gas", "Novecientos sesenta kilómetros de caño por la estepa. Se cobra en gas para las estufas de la capital y en divisas, si llegan.",
  "Nine hundred and sixty kilometres of pipe across the steppe. We are paid in gas for the capital's stoves and in hard currency, if it arrives.", avail="date > 2025.9.2", ai=20)
idea_def("mdr_mon_gas_toll", "generic_oil", {"tax_gain_multiplier_modifier": 0.03, "energy_gain_multiplier": 0.05, "foreign_influence_defense_modifier": -0.05},
         "País de tránsito", "Transit Country", "Dos gigantes atados con un caño, y nosotros sentados encima.", "Two giants tied together by a pipe, with us sitting on top.")
R("X16", ai=25, des="Washington pone 285 millones. La mitad era para el tren, hasta que alguien pidió ver los libros del ferrocarril.",
  den="Washington puts up 285 million. Half was meant for the railway, until somebody asked to see the railway's books.")
N("X57", "X16", "focus_generic_railway_gun" if False else "Great_northern_railway", [FOR, COR], [fire(20)],
  "Auditar el Transmongoliano", "Audit the Trans-Mongolian", "La mitad de la empresa es rusa. Los contadores estadounidenses esperan en la puerta con sus planillas.",
  "Half the company is Russian. The American accountants wait at the door with their spreadsheets.", avail="date > 2008.6.1", ai=5)
N("X58", "X16", "generic_hospital", [STA, EXP], [stab(0.03), build(E, "infrastructure"), opin("SOV", "mdr_mon_rel_15")],
  "Rutas y clínicas en lugar de trenes", "Roads and Clinics Instead of Trains", "La plata del tren termina en escuelas técnicas, asfalto hacia el sur y consultorios para el corazón. Moscú, tranquila.",
  "The railway money ends up in trade schools, tarmac to the south and heart clinics. Moscow is content.", avail="date > 2009.4.1", ai=25, mutex=("X57",))
R("X43", pre="X29|X20|X58|X57|X23")
N("X56", "X27", "Generic_Secret_Meeting", [FOR, STA], [fire(23)],
  "Una mesa para enemigos", "A Table for Enemies", "Tren directo desde Pionyang, ninguna base extranjera y hoteles discretos. En la primavera de 2018 el mundo busca un lugar así.",
  "A direct train from Pyongyang, no foreign bases and discreet hotels. In the spring of 2018 the world is looking for just such a place.", avail="date > 2018.3.8", ai=20)
R("X44", pre="X41|X43|X56")
R("X25", pre="X15|X24")
R("X49", pre="X24")

# ================================================================ N: infrastructure
R("N2", ai=20)
N("N56", "N1", "amtrak", [ECO, IND], [build(E, "rail_terminal"), stab(0.01), money(-0.05)],
  "Primero el tren", "The Train First", "Un camión carga veinte toneladas y rompe el pasto en veinte huellas distintas. Un tren hace una sola.",
  "A lorry carries twenty tonnes and tears the grass into twenty different tracks. A train makes only one.", ai=ALT, mutex=("N2",))
R("N3", pre="N2|N56")
R("N4", pre="N2|N56")
R("N47", pre="N2|N56")
R("N51", pre="N5")
R("N6", pre="N5")
mx("N51", "N6")
R("N51", des="Las rutas pasan a manos privadas por treinta años. El asfalto brilla y el peaje también.", den="The roads go into private hands for thirty years. The tarmac shines, and so does the toll.")
R("N9", pre="N7", avail="date > 2018.1.1 has_completed_focus = mdr_mon_E9")
R("N48", pre="N47 & N9|N10")
R("N20", ai=25, add=[fire(18, 1180)])
R("N21", ai=8, add=[fire(18, 1180)])
mx("N20", "N21")
N("N57", "N25", "focus_focus_generic_build_dam", [ECO, FOR], [money(-0.11), fire(10, 4, to="SOV")],
  "La represa de Egiin Gol", "The Egiin Gol Dam", "Trescientos quince megavatios en un río que termina, varios meses después, en el lago Baikal. China presta; Rusia mide el nivel del agua.",
  "Three hundred and fifteen megawatts on a river that ends, several months later, in Lake Baikal. China lends; Russia measures the water level.", avail="date > 2013.11.1", ai=18, mutex=("N54",))
R("N24", pre="N20|N21")
N("N59", "N34", "public_transportation", [STA, EXP], [stab(0.03), money(-0.05), idea("mdr_mon_cable_car")],
  "Un teleférico sobre los ger", "A Cable Car over the Gers", "Las laderas no admiten vías. Desde la cabina se ve quién quema neumáticos y quién ya no.",
  "The hillsides will not take rails. From the cabin you can see who is burning tyres and who no longer is.", avail="date > 2022.6.1", ai=25, mutex=("N11",))
idea_def("mdr_mon_cable_car", "bsh_transport_idea", {"stability_factor": 0.02, "productivity_growth_modifier": 0.002},
         "Teleférico urbano", "Urban Cable Car", "Cuarenta minutos de barro resueltos en ocho de cielo.", "Forty minutes of mud solved in eight of sky.")
R("N11", pre="N34", ai=12)
R("N10", pre="N7")
R("N35", ai=20)
N("N58", "N34", "Generic_Major_City", [ECO, STA], [build(E, "infrastructure"), stab(0.02), money(-0.05)],
  "Quedarse en el valle", "Stay in the Valley", "En vez de fundar otra capital, arreglar esta: cuatro ríos, un millón y medio de vecinos y un solo invierno.",
  "Instead of founding another capital, mend this one: four rivers, a million and a half residents and a single winter.", avail="date > 2020.1.1", ai=8, mutex=("N35",))
R("N50", pre="N6|N51 & N12|N48 & N30 & N35|N58")

# ================================================================ M: armed forces
R("M16", ai=20)
R("M17", pre="M1", ai=8)
mx("M16", "M17")
R("M27", pre="M7 & M16|M17")
R("M5", add=[fire(21, 330)], ai=40)
N("M52", "M4", "align_nobody", [FOR, STA], [stab(0.03), opin("USA", "mdr_mon_rel_neg_15"), opin("SOV", "mdr_mon_rel_15"), opin("CHI", "mdr_mon_rel_15")],
  "La última vez fue en 1258", "The Last Time Was in 1258", "La última vez que un ejército mongol entró en Bagdad quedó escrito en todos los libros. Esta vez se manda té y harina.",
  "The last time a Mongol army entered Baghdad it made every history book. This time we send tea and flour.", avail="date > 2003.3.1", ai=ALT, mutex=("M5",))
R("M23", pre="M5")
R("M10A", pre="M5|M52", ai=20)
R("M10B", pre="M5|M52")
R("M25", pre="M6")
R("M33", ai=15)
N("M53", "M14", "blr_mig29", [AIR, FOR], ["air_experience = 11", opin("SOV", "mdr_mon_rel_25"), infl("SOV", "MON", 2.9), exp(5)],
  "Dos MiG de regalo", "Two MiGs for Free", "Noviembre de 2019: Rusia dona dos MiG-29 de entrenamiento. El combustible, los repuestos y la gratitud van aparte.",
  "November 2019: Russia donates two MiG-29 trainers. Fuel, spares and gratitude are extra.", avail="date > 2019.11.1", ai=20, mutex=("M33",))
R("M34", pre="M33|M53")
R("M36", ai=8)
N("M54", "M35", "apc", [ARM, FOR], [exp(11), money(-0.04), opin("SOV", "mdr_mon_rel_15")],
  "BTR usados y bien usados", "Used, Well-Used BTRs", "Llegan pintados de nuevo sobre la pintura vieja. Los mecánicos de Zuunbayan los conocen por el ruido.",
  "They arrive freshly painted over the old paint. The mechanics at Zuunbayan can tell them by the sound.", ai=25, mutex=("M36",))
R("M37", pre="M36|M54")
R("M42", pre="M41|M39")
R("M50", pre="M31 & M32")
R("M43", pre="M42|M25")

# ================================================================ I: identity
N("I34", "I3", "BLR_East_or_West" if False else "generic_mail", [STA, EXP], [stab(0.02), pp(13), opin("SOV", "mdr_mon_rel_15")],
  "Quedarse con el cirílico", "Keep the Cyrillic", "Tres generaciones aprendieron a leer así. Cambiar de letras es fácil para quien no tiene que volver a primer grado.",
  "Three generations learned to read this way. Changing alphabets is easy for those who do not have to repeat first grade.", avail="date > 2014.1.1", ai=ALT, mutex=("I6",))
R("I8", pre="I6|I34 & I5")
R("I6", ai=25)
N("I36", "I12", "Leninist_Rhetoric", [POL, STA], [party(P_DP, 0.03), pp(11), idea("mdr_mon_memory"), opin("SOV", "mdr_mon_rel_neg_15")],
  "Bajar a Lenin", "Take Lenin Down", "Octubre de 2012: la grúa lo levanta por las axilas frente al hotel que lleva el nombre del país. Alguien le tira un zapato; otro lo compra.",
  "October 2012: the crane lifts him by the armpits outside the hotel named after the country. Somebody throws a shoe at him; somebody else buys him.", avail="date > 2012.10.1", ai=25)
idea_def("mdr_mon_memory", "generic_political_discourse", {"stability_factor": 0.01, "political_power_gain": 0.03, "foreign_influence_defense_modifier": 0.03},
         "Memoria de 1937", "Memory of 1937", "Treinta mil fusilados, más de la mitad lamas. Por fin tienen una lista y una pared.", "Thirty thousand shot, more than half of them lamas. At last they have a list and a wall.")
N("I37", "I12", "Focus_Stalin", [POL, STA], [party(P_MPP, 0.05), stab(0.02), opin("SOV", "mdr_mon_rel_15")],
  "Dejar las estatuas donde están", "Leave the Statues Where They Are", "Choibalsan sigue de pie frente a la universidad. Mató a miles y consiguió el voto de la independencia: las dos cosas están talladas en el mismo bronce.",
  "Choibalsan still stands outside the university. He killed thousands and won the vote for independence: both are cast in the same bronze.", avail="date > 2012.10.1", ai=8, mutex=("I36",))
R("I13", pre="I12")
R("I16", pre="I15")
R("I19", ai=20)
N("I32", "I19", "buddhism", [FOR, STA], [fire(13)],
  "Cuatro días de noviembre", "Four Days in November", "En noviembre de 2016 el Dalai Lama vuelve a Gandan. A la semana, los camiones de cobre hacen cola en la frontera.",
  "In November 2016 the Dalai Lama returns to Gandan. A week later the copper lorries are queueing at the border.", avail="date > 2016.11.17", ai=25)
N("I33", "I32", "smiling_buddha", [FOR, STA], [fire(15)],
  "La décima reencarnación", "The Tenth Reincarnation", "Durante tres siglos Mongolia tuvo un Bogd. En marzo de 2023, en Dharamsala, alguien es presentado como el siguiente.",
  "For three centuries Mongolia had a Bogd. In March 2023, in Dharamsala, somebody is presented as the next one.", avail="date > 2023.3.8", ai=25)
N("I35", "I14|I34", "focus_CHI_students_to_the_countryside", [FOR, STA], [fire(16)],
  "Las escuelas del otro lado", "The Schools on the Other Side", "Septiembre de 2020: en Mongolia Interior los libros de texto cambian de idioma y los padres dejan los pupitres vacíos.",
  "September 2020: in Inner Mongolia the textbooks change language and the parents leave the desks empty.", avail="date > 2020.8.31", ai=25)
R("I14", pre="I6")
R("I21", pre="I20")
R("I28", pre="I26 & I24A|I24B")
R("I10", ai=30)

# ================================================================ G: beyond the border (only with a weakened neighbour)
R("G1", ai=aim(1, (0, BLK)))
N("G41", "G2", "economic_community", [FOR, ECO], [idea("mdr_mon_union"), pp(31), opin("CHI", "mdr_mon_rel_15"), opin("SOV", "mdr_mon_rel_15")],
  "Una unión, no un imperio", "A Union, Not an Empire", "Pasaporte común, feria común y ninguna guarnición. A los nietos de Gengis les cuesta la idea; a los comerciantes, nada.",
  "A common passport, a common fair and no garrisons. The grandchildren of Genghis struggle with the idea; the merchants do not.", ai=ALT)
idea_def("mdr_mon_union", "national_unity", {"foreign_influence_modifier": 0.07, "tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.03},
         "Comunidad de pueblos mongoles", "Community of Mongol Peoples", "Ulán-Udé, Kyzyl, Elistá y Hohhot en el mismo directorio telefónico.", "Ulan-Ude, Kyzyl, Elista and Hohhot in the same phone book.")
mx("G41", "G3")
mx("G41", "G6")
N("G42", "G41 & G22", "focus_generic_pan_scandinavism" if False else "accept_treaty", [FOR, STA], [stab(0.06), pp(47), infl("MON", "CHI", 1.3), infl("MON", "SOV", 1.3)],
  "La carta de Karakórum", "The Karakorum Charter", "Cinco pueblos firman sobre la tortuga de piedra de la vieja capital. Pekín y Moscú mandan observadores, y los observadores se quedan a la fiesta.",
  "Five peoples sign on the stone tortoise of the old capital. Beijing and Moscow send observers, and the observers stay for the party.", ai=ALT)
R("G15", ai=ALT)
R("G34", pre="G16")
R("G37", pre="G34|G36 & G27|G30")

# ================================================================ K: culture
R("K4", ai=20)
R("K7", ai=20)
N("K49", "K3", "horse_white_plain", [STA], [stab(0.03), party(P_NAT, 0.03), fire(24, 640)],
  "La carrera es la carrera", "The Race Is the Race", "Treinta kilómetros al galope, jinetes de siete años. Así fue siempre, dicen los que apuestan.",
  "Thirty kilometres at a gallop, riders aged seven. It was always like this, say the ones placing bets.", ai=6, mutex=("K7",))
R("K46", pre="K7|K49")
R("K38", pre="K36", avail="date > 2012.5.20", add=[fire(17)], des="Mayo de 2012: en Nueva York se remata un esqueleto entero de Tarbosaurus. Solo hay un desierto en el mundo de donde pudo salir.",
  den="May 2012: a complete Tarbosaurus skeleton is auctioned in New York. There is only one desert in the world it could have come from.")
R("K41", ai=8, des="Radar, satélites y un equipo extranjero sobre la montaña Burkhan Khaldun. Los guardaparques miran para otro lado; los ancianos, no.",
  den="Radar, satellites and a foreign team on Burkhan Khaldun mountain. The rangers look away; the elders do not.")
N("K50", "K40", "a_land_of_mountains", [STA, ENV], [stab(0.04), idea("mdr_mon_taboo")],
  "No buscar la tumba", "Do Not Look for the Tomb", "Mil jinetes pisaron la tierra para borrar el lugar y después mataron a los jinetes. Quien se tomó tanto trabajo merece que lo dejen en paz.",
  "A thousand horsemen trampled the ground to hide the place, and then the horsemen were killed. Anyone who went to such trouble deserves to be left alone.", ai=25, mutex=("K41",))
idea_def("mdr_mon_taboo", "orthodox_community", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "El Gran Tabú", "The Great Taboo", "La montaña es Patrimonio Mundial. Lo que hay debajo, de nadie.", "The mountain is a World Heritage site. What lies beneath belongs to no one.")
R("K44", pre="K10 & K22 & K25|K46 & K38")

shortcut("CARBON", "P38", "El carbón robado", "The Stolen Coal")
shortcut("CARTA", "G41", "Unión sin imperio", "Union without Empire")

# ================================================================ second pass: more ways in, fewer loose ends
drop("X20", "X5")     # partnership with Japan, twice
drop("X18")           # Peace Corps volunteers
drop("X46")           # APEC candidacy
R("X21", pre="X19|X5")
R("N13", en="A New Airport in the Khushig Valley", es="Un aeropuerto en el valle de Khushig")
R("S63", pre="S12", avail="date > 2021.10.3 has_completed_focus = mdr_mon_S15")
R("S43", pre="S42|S65")
R("S20", pre="S19|S6")
R("S46", pre="S45")
R("N30", pre="N28|N29")
R("N52", pre="N28|N30")
R("K5", pre="K4|K6")
R("K35", pre="K34|K36")
R("M21", pre="M20|M3")
R("M46", pre="M45|M18")
R("I30", pre="I16|I13")
R("I25", pre="I9|I22")
R("G20", pre="G18|G21")
R("G24", pre="G23|G28")
R("E38", pre="E37|E80")
R("E60", pre="E59|E13")
R("E72", pre="E71|E12")
R("P26", pre="P25|P15")
R("P20A", pre="P12A|P18A")
R("X24", pre="X15|X28")
# fewer long lines: the far requirement is a condition, not a line
R("E22", pre="E19 & E44|E46", avail=done("E21", "E82"))
R("E72", pre="E71")
R("X43", pre="X29|X23", avail=done("X21", "X57", "X58", "X30", "X54"))
R("X24", pre="X15")
R("X44", pre="X41|X43|X56")
R("M47", pre="M38 & M43", avail=done("M21", "M41"))
R("X21", pre="X19")
R("X23", pre="X22")
R("X48", pre="X29|X45")
R("M43", pre="M42")
R("M47", pre="M38 & M43", avail=done("M21", "M41", "M25"))
