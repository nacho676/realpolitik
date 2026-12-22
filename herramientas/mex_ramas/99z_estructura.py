# Structure of the Mexico tree (runs last): forks, joins, shortcuts and dead ends. Helpers: herramientas/arbol_comun.py.
import arbol_comun
arbol_comun.install(globals(), "mex", "MEX")
LEFT = done("P33B", "P15C", "P9B", "P2C")

# ================================================================ repeated focuses and filler
drop("P14")          # judicial reform, also P12
drop("P29")          # fiscal pact, also P38A
drop("E18")          # one more airport
drop("E54")          # generic infrastructure plan
drop("E26")          # Korea and China as partners, also U33 and U35
drop("O33")          # desalination, also B25
drop("N37")          # prevention, also N36
drop("S18")          # reforestation, also S17
drop("S21", "S20")   # one more reaction force
drop("S32")          # generic water works
drop("B22")          # border airports
drop("M32", "M31")   # one more air base
drop("M28", "M25")   # women in the Navy, also M10
drop("I5")           # church shelters, also B29
drop("I12", "I11")   # 2013 education reform, also S22
drop("I16")          # internet, also E16
drop("I30", "I29")   # press prosecutor, also I29

# ================================================================ P: politics
R("P6", pre="P3|P2B1|P2C1")
R("P27", pre="P3|P2B1|P2C1")
N("P50", "P5", "icc_justice_court", [POL, STA], [stab(-0.03), pp(-29), exp(-3), party(P_PRI, -0.03), idea("mdr_mex_truth")],
  "Sentar a Echeverría", "Put Echeverría in the Dock", "En San Jerónimo hay un expresidente de ochenta años que era secretario de Gobernación en Tlatelolco. Esta vez el actuario toca el timbre y no se va.",
  "In San Jerónimo lives an eighty-year-old former president who was interior minister at the time of Tlatelolco. This time the clerk rings the bell and does not go away.", avail="date > 2004.7.1", ai=ALT, mutex=("P51",))
idea_def("mdr_mex_truth", "democracy", {"stability_factor": 0.03, "corruption_cost_factor": -0.05, "army_org_factor": -0.02},
         "Memoria con sentencia", "Memory with a Verdict", "Las plazas del 2 de octubre tienen, por fin, un responsable con nombre.", "The 2 October squares finally have somebody responsible, by name.")
N("P51", "P5", "Generic_Ripping_Papers", [POL], [pp(17), party(P_PRI, 0.02)],
  "Un caso prescrito", "A Case Out of Time", "El delito era genocidio y el juez lo declara viejo. Los archivos de Lecumberri vuelven a su celda: el Archivo General funciona en una antigua cárcel.",
  "The charge was genocide and the judge rules it too old. The Lecumberri files go back to their cell: the National Archive is housed in a former prison.", avail="date > 2004.7.24", ai=25)
R("P8", ai=25)
N("P52", "P8", "focus_generic_court", [POL], [party(P_PRD, -0.05), pp(29), stab(-0.09), fire(1, 400)],
  "Que decida el juez", "Let the Judge Decide", "Por una calle abierta frente a un hospital en Santa Fe, el jefe de gobierno pierde el fuero y la candidatura. Un millón de personas marcha en silencio por Reforma.",
  "Over a street opened in front of a hospital in Santa Fe, the mayor loses his immunity and his candidacy. A million people march down Reforma in silence.", avail="date > 2005.4.7", ai=ALT, mutex=("P53",))
N("P53", "P8", "USA_Letter_of_Resignation", [POL, STA], [stab(0.05), pp(-13), party(P_PRD, 0.05)],
  "Renuncia el procurador", "The Attorney General Resigns", "Abril de 2005: Fox sale en cadena nacional, cambia de procurador y el expediente se traba solo.",
  "April 2005: Fox goes on national television, changes attorney general, and the case file gets stuck all by itself.", avail="date > 2005.4.24", ai=45)
R("P9", pre="P52|P53")
R("P9B", pre="P53")
R("P10", pre="P9")
N("P54", "P9", "goal_JAP_ballot_simulation", [POL, STA], [stab(0.06), pp(-31), party(P_PRD, 0.03), fire(2, 20)],
  "Voto por voto, casilla por casilla", "Vote by Vote, Booth by Booth", "Cuarenta y un millones de boletas sobre mesas de escuela. Los contadores llevan termo; los partidos, abogados; nadie lleva la cuenta de los días.",
  "Forty-one million ballots on school tables. The counters bring flasks, the parties bring lawyers, and nobody keeps count of the days.", avail="date > 2006.7.6", ai=ALT, mutex=("P55",))
N("P55", "P9", "Focus_Dice_Roll", [POL], [pp(23), stab(-0.05), party(P_PRD, 0.03)],
  "Se recuenta el nueve por ciento", "Nine Per Cent Is Recounted", "El tribunal reabre once mil paquetes, corrige unos miles de votos y valida la elección. En el Zócalo alguien se pone una banda presidencial hecha en casa.",
  "The court reopens eleven thousand packets, corrects a few thousand votes and upholds the election. In the Zócalo somebody puts on a home-made presidential sash.", avail="date > 2006.8.5", ai=45)
R("P11", pre="P54|P55")
R("P15", pre="P9|P9B1")
R("P15B", pre="P9")
R("P15C", pre="P9")
N("P56", "P19", "Generic_Ripping_Papers", [POL, INT], [pp(23), stab(-0.05), corr_up(), fire(3, 2700)],
  "La verdad histórica", "The Historical Truth", "Enero de 2015: el procurador dice que los cuarenta y tres fueron quemados en el basurero de Cocula. Esa noche llovió, contestan los peritos.",
  "January 2015: the attorney general says the forty-three were burned at the Cocula rubbish dump. It rained that night, the experts reply.", avail="date > 2015.1.26", ai=45)
N("P57", "P19", "Generic_Barricade", [POL, INT], [pp(-37), stab(0.05), exp(-7), corr_down(), idea("mdr_mex_iguala")],
  "Abrir el cuartel de Iguala", "Open the Iguala Barracks", "El 27 Batallón tenía un informante entre los estudiantes y cámaras en el C4. Los padres entran por la puerta principal con las fotos en el pecho.",
  "The 27th Battalion had an informer among the students and cameras at the C4. The parents walk in through the main gate with the photographs on their chests.", avail="date > 2015.1.12", ai=ALT, mutex=("P56",))
idea_def("mdr_mex_iguala", "democracy", {"stability_factor": 0.03, "army_org_factor": -0.02, "corruption_cost_factor": -0.05},
         "El cuartel abierto", "The Open Barracks", "Un general aprende a responder preguntas de una madre.", "A general learns to answer a mother's questions.")
R("P20", pre="P56|P57")
N("P58", "P21", "MEX_War_on_corruption", [POL, COR], [corr_down(), pp(-31), stab(0.03), party(P_PRI, -0.04), fire(4, 900)],
  "Seguir el dinero de Odebrecht", "Follow the Odebrecht Money", "Diez millones y medio de dólares en sobornos, confesados en Brooklyn. En doce países hubo presos. Acá alguien pide el expediente original.",
  "Ten and a half million dollars in bribes, confessed in Brooklyn. In twelve countries people went to jail. Here somebody asks for the original file.", avail="date > 2016.12.21", ai=ALT, mutex=("P59",))
N("P59", "P21", "Generic_Pawns", [POL, COR], [pp(27), corr_up()],
  "Un sistema con la silla vacía", "A System with an Empty Chair", "El Sistema Nacional Anticorrupción tiene logotipo, comité y página de internet. Le falta el fiscal. Le faltará tres años.",
  "The National Anti-Corruption System has a logo, a committee and a website. It lacks a prosecutor. It will lack one for three years.", avail="date > 2017.7.19", ai=40)
R("P23", pre="P20|P58|P59|P15B1|P15C1")
R("P31", pre="P11")
N("P60", "P37C", "elections_01", [POL, STA], [stab(0.07), pp(-37), rmidea("mdr_mex_metaconstitutional"), party(P_PRI, -0.05)],
  "Perder una elección a tiempo", "Lose an Election in Time", "El dinosaurio se despierta y todavía hay urnas. Entregar la banda una vez cada tanto resultó ser el secreto de durar setenta años.",
  "The dinosaur wakes up and the ballot boxes are still there. Handing over the sash now and then turns out to be the secret of lasting seventy years.", ai=aim(4, (0, "mdr_ai_hist_war_blocked = yes")), mutex=("P38C",))
R("P39C", pre="P38C")
N("P61", "P39B", "judiciary_reform", [POL, STA], [stab(0.04), pp(-31), corr_down(), fire(5, 300)],
  "Carrera judicial con examen público", "Judges by Public Examination", "Una reforma pactada: concurso abierto, sueldos publicados y un tribunal que persigue parientes en la nómina. Ni tómbola ni boleta de colores.",
  "A negotiated reform: open competition, published salaries and a tribunal that hunts for relatives on the payroll. No raffle, no coloured ballots.", avail="date > 2024.6.3", ai=ALT, mutex=("P40B",))
R("P42B", pre="P40B|P61 & P41B")
R("P39A", pre="P35A & P37A|P38A")
R("P25", pre="P18")

# ================================================================ E: economy
N("E60", "E1", "Generic_Barricade", [ECO, STA], [pp(-17), stab(0.03), party(P_PRD, 0.02)],
  "Devolver la tierra de Atenco", "Give Atenco Its Land Back", "Agosto de 2002: los ejidatarios bajan a caballo con machetes porque les pagan siete pesos el metro. Fox cancela su aeropuerto.",
  "August 2002: the ejido farmers ride down with machetes because they are being paid seven pesos a square metre. Fox cancels his airport.", avail="date > 2002.7.11", ai=45, mutex=("E61",))
N("E61", "E1", "build_airport", [ECO, INT], [pp(19), stab(-0.09), money(-0.09), build(CDMX, "air_base"), idea("mdr_mex_atenco"), fire(6, 1200)],
  "Un aeropuerto sobre los machetes", "An Airport over the Machetes", "Cinco mil hectáreas de lago seco, expropiadas por decreto. La policía entra a San Salvador Atenco con escudos; la gente, con las campanas de la iglesia.",
  "Five thousand hectares of dry lake, expropriated by decree. The police enter San Salvador Atenco with shields; the people, with the church bells.", avail="date > 2002.7.11", ai=ALT)
idea_def("mdr_mex_atenco", "generic_protest", {"stability_factor": -0.03, "productivity_growth_modifier": 0.004},
         "Pistas en Texcoco", "Runways at Texcoco", "Despegan los aviones y se hunde el suelo: veinte centímetros por año.", "The planes take off and the ground goes down: twenty centimetres a year.")
N("E62", "E60|E61", "build_airport", [ECO, IND], [money(-0.13), build(CDMX, "infrastructure"), pp(13), idea("mdr_mex_naicm")],
  "El aeropuerto de Texcoco", "The Texcoco Airport", "Septiembre de 2014: Norman Foster dibuja una equis de vidrio sobre un lecho de lago. Trece mil millones de dólares y casi ninguna columna.",
  "September 2014: Norman Foster draws a glass X on a lake bed. Thirteen billion dollars and hardly any columns.", avail="date > 2014.9.2", ai=35)
idea_def("mdr_mex_naicm", "construct_factory", {"production_speed_infrastructure_factor": 0.05, "receiving_investment_cost_modifier": -0.03},
         "Obras del NAICM", "NAICM Works", "Hay más camiones de tezontle que aviones.", "There are more lorries of volcanic gravel than aeroplanes.")
R("E49", pre="E62", avail="date > 2018.12.1 " + LEFT, add=[rmidea("mdr_mex_naicm"), money(-0.07), fire(7, 200)],
  des="Una consulta con urnas de cartón cancela Texcoco con un tercio construido. El nuevo aeropuerto se hace en una base militar, a cincuenta kilómetros y con un mamut en la entrada.",
  den="A consultation with cardboard ballot boxes cancels Texcoco with a third already built. The new airport goes to a military base, fifty kilometres away and with a mammoth at the entrance.")
N("E63", "E62", "aviation_industry", [ECO, IND], [money(-0.11), build(CDMX, "air_base", 2), build(CDMX, "infrastructure"), growth(), rmidea("mdr_mex_naicm"), idea("mdr_mex_hub")],
  "Terminar lo que está empezado", "Finish What Was Started", "Cancelarlo cuesta casi lo mismo que terminarlo. Se inaugura con seis pistas, humedad en el sótano y vuelos directos a medio mundo.",
  "Cancelling it costs almost as much as finishing it. It opens with six runways, damp in the basement and direct flights to half the world.", avail="date > 2018.12.1", ai=ALT, mutex=("E49",))
idea_def("mdr_mex_hub", "generic_tourism", {"productivity_growth_modifier": 0.004, "tax_gain_multiplier_modifier": 0.02},
         "Centro de conexiones", "Air Hub", "Escala obligada entre Santiago y Tokio.", "The inevitable stopover between Santiago and Tokyo.")
N("E64", "E19", "MEX_Purge_corrupt_judges", [ECO, COR], [corr_down(), stab(0.03), pp(-33), money(0.09), party(P_PAN, -0.03)],
  "Los nombres del Fobaproa", "The Names in the Fobaproa", "La lista viene en un disco con cinco claves, una por partido. Los banqueros descubren que sus préstamos a sí mismos eran, técnicamente, préstamos a sí mismos.",
  "The list comes on a disc with five passwords, one per party. The bankers discover that the loans to themselves were, technically, loans to themselves.", avail="date > 2000.9.1", ai=ALT, mutex=("E65",))
N("E65", "E19", "generic_banks", [ECO], [pp(17), money(-0.05), stab(-0.01)],
  "Una deuda hasta 2070", "A Debt until 2070", "El rescate de 1995 se convierte en bonos del IPAB. Los nietos de quienes no podían pagar la hipoteca seguirán pagando la de los bancos.",
  "The 1995 bailout becomes IPAB bonds. The grandchildren of those who could not pay their mortgage will go on paying the banks'.", avail="date > 2000.9.1", ai=45)
R("E20", pre="E64|E65")
N("E66", "E27", "a_mobail", [ECO, POL], [corr_down(), pp(-31), growth(), rmidea("mdr_mex_telmex"), idea("mdr_mex_three_phones")],
  "Partir Telmex en tres", "Split Telmex in Three", "Una llamada de larga distancia cuesta más que un kilo de tortillas. Se separan los cables, los celulares y la larga distancia, y los tres discuten por quién se queda con el edificio.",
  "A long-distance call costs more than a kilo of tortillas. The cables, the mobiles and the long distance are separated, and all three argue over who keeps the building.", avail="date > 2003.1.1", ai=ALT, mutex=("E67",))
idea_def("mdr_mex_three_phones", "democracy", {"productivity_growth_modifier": 0.005, "research_speed_factor": 0.02},
         "Tres teléfonos", "Three Telephones", "La competencia llama a la hora de la cena.", "Competition calls at dinner time.")
N("E67", "E27", "Focus_SOV_To_Get_Rich", [ECO], [money(0.07), corr_up(), pp(13)],
  "El hombre más rico del mundo", "The Richest Man in the World", "Vive en México, compró una paraestatal en 1990 y le paga la renta a nadie. En 2010 la revista Forbes lo confirma.",
  "He lives in Mexico, bought a state company in 1990 and pays rent to nobody. In 2010 Forbes magazine confirms it.", avail="date > 2007.1.1", ai=40)
R("E28", pre="E66|E67")
N("E68", "E34", "Generic_Veggies", [ECO, FOR], [pp(-23), stab(0.03), opin("USA", "mdr_mex_rel_neg_25"), idea("mdr_mex_corn_out"), fire(8, 6, to="USA")],
  "Sin maíz no hay tratado", "No Corn, No Treaty", "Hay cincuenta y nueve razas de maíz en México y una en Iowa. Se pide sacar el grano del tratado antes de enero de 2008, cuando cae el último arancel.",
  "There are fifty-nine races of maize in Mexico and one in Iowa. Mexico asks for the grain to be taken out of the treaty before January 2008, when the last tariff falls.", avail="date > 2007.1.31", ai=ALT, mutex=("E69",))
idea_def("mdr_mex_corn_out", "farmers", {"mdr_food_production_factor": 0.07, "consumer_goods_factor": 0.02, "stability_factor": 0.02},
         "Milpa protegida", "Protected Milpa", "Más caro, más azul y con mejor sabor.", "Dearer, bluer and better tasting.")
N("E69", "E34", "agriculture", [ECO, STA], [stab(0.02), money(-0.05), pp(11)],
  "El pacto de la tortilla", "The Tortilla Pact", "Enero de 2007: el kilo salta de seis a quince pesos. El presidente firma con los molineros un precio tope de ocho cincuenta, el acuerdo más leído de su sexenio.",
  "January 2007: a kilo jumps from six to fifteen pesos. The president signs a ceiling of eight fifty with the millers, the most widely read agreement of his term.", avail="date > 2007.1.17", ai=45)
R("E35", pre="E34")
R("E38", pre="E68|E69")
N("E70", "E43", "align_to_china", [ECO, RSC, FOR], [money(0.11), opin("CHI", "mdr_mex_rel_25"), res(SON, "aluminium", 3), infl("CHI", "MEX", 2.3), idea("mdr_mex_ganfeng")],
  "Bacadéhuachi para Ganfeng", "Bacadéhuachi for Ganfeng", "Un pueblo de mil habitantes en la sierra de Sonora duerme sobre una de las mayores arcillas de litio del mundo. Los inversionistas llegan de Jiangxi con intérprete y sombrero nuevo.",
  "A village of a thousand people in the Sonora sierra sleeps on one of the world's largest lithium clays. The investors arrive from Jiangxi with an interpreter and brand new hats.", avail="date > 2019.10.1", ai=ALT, mutex=("E46",))
idea_def("mdr_mex_ganfeng", "generic_exploit_mines_edit", {"receiving_investment_cost_modifier": -0.03, "foreign_influence_defense_modifier": -0.05},
         "Litio concesionado", "Lithium under Concession", "Sacarlo de la arcilla todavía no lo logró nadie. Pero la foto fue buena.", "Nobody has yet managed to get it out of the clay. The photograph was good, though.")
R("E46", add=[opin("CHI", "mdr_mex_rel_neg_15"), fire(9, 700)])
N("E71", "E47", "focus_generic_railroad", [ECO, ENV], [money(-0.11), stab(-0.02), build(YUC, "infrastructure"), idea("mdr_mex_cenotes"), fire(10, 900)],
  "Quince mil pilotes en los cenotes", "Fifteen Thousand Piles in the Cenotes", "El Tramo 5 se muda a la selva para no molestar a los hoteles. Debajo está el río subterráneo más largo del mundo, y ahora tiene columnas.",
  "Section 5 moves into the jungle so as not to bother the hotels. Below it lies the longest underground river in the world, and now it has columns.", avail="date > 2022.2.1", ai=40, mutex=("E72",))
idea_def("mdr_mex_cenotes", "generic_protest", {"mdr_pollution_factor": 0.03, "production_speed_infrastructure_factor": 0.03},
         "Pilotes en el agua dulce", "Piles in the Fresh Water", "Los buzos encuentran óxido donde había huesos de mastodonte.", "The divers find rust where there used to be mastodon bones.")
N("E72", "E47", "focus_generic_improve_roads", [ECO, ENV], [money(-0.07), stab(0.02), build(YUC, "infrastructure"), pp(-13)],
  "Por el camellón de la 307", "Down the Middle of the 307", "El trazado original iba por la carretera, sin talar un árbol. Los hoteleros de Playa del Carmen protestan por el polvo; los murciélagos, por una vez, no.",
  "The original route ran along the highway without felling a tree. The Playa del Carmen hoteliers complain about the dust; the bats, for once, do not.", avail="date > 2022.1.1", ai=ALT)
R("E48", pre="E71|E72")
N("E73", "E43", "Generic_Red_Cross", [ECO, STA], [stab(0.04), money(-0.07), pp(-19), idea("mdr_mex_mine_safety")],
  "Bajar por los sesenta y tres", "Go Down for the Sixty-Three", "19 de febrero de 2006, Pasta de Conchos. La empresa sella la mina a los cinco días por gas. Las viudas piden que baje alguien; esta vez baja alguien.",
  "19 February 2006, Pasta de Conchos. After five days the company seals the mine because of the gas. The widows ask somebody to go down; this time somebody does.", avail="date > 2006.2.24", ai=ALT, mutex=("E74",))
idea_def("mdr_mex_mine_safety", "Labor_Reform", {"stability_factor": 0.02, "local_resources_factor": -0.02, "productivity_growth_modifier": 0.002},
         "Inspectores que bajan", "Inspectors Who Go Down", "Llevan canario y libreta.", "They carry a canary and a notebook.")
N("E74", "E43", "Generic_Enough", [ECO, STA], [pp(11), stab(-0.04), fire(11, 5400)],
  "Sellar Pasta de Conchos", "Seal Pasta de Conchos", "Quedan sesenta y tres hombres abajo, cincuenta y cinco mil pesos por familia y una cruz en el portón. En Coahuila le siguen llamando rescate.",
  "Sixty-three men remain below, fifty-five thousand pesos per family and a cross on the gate. In Coahuila they still call it a rescue.", avail="date > 2006.2.24", ai=40)
R("E45", pre="E73|E74")
N("E75", "E20", "BRA_simplify_the_tax_system", [ECO], [money(0.15), stab(-0.06), party(P_PAN, -0.04), idea("mdr_mex_vat")],
  "IVA a la tortilla", "VAT on Tortillas", "Gravar alimentos y medicinas parejo, y devolver el dinero a los más pobres. Fox lo intentó en 2001 y el Congreso le contestó con anuncios de radio.",
  "Tax food and medicine like everything else and hand the money back to the poorest. Fox tried it in 2001 and Congress answered him with radio adverts.", avail="date > 2001.4.1", ai=ALT, mutex=("E23",))
idea_def("mdr_mex_vat", "public_service_investment_idea", {"tax_gain_multiplier_modifier": 0.07, "consumer_goods_factor": 0.02, "stability_factor": -0.02},
         "IVA parejo", "Flat VAT", "Recauda mucho y se nota en la caja del súper.", "It raises a lot, and you can tell at the supermarket till.")
R("E24", pre="E23|E75")
R("E10", pre="E9 & E6")
R("E53", pre="E51|E52 & E14")
R("E13", pre="E3 & E2")
R("E42", pre="E41")
R("E39", pre="E36")

# ================================================================ O: oil and energy
N("O50", "O2", "focus_generic_stockpile_currency", [ECO], [money(-0.09), pp(-23), idea("mdr_mex_oil_fund"), fire(12, 3300)],
  "Un fondo como el noruego", "A Fund like Norway's", "Por cada barril caro, un peso a una cuenta que ningún gobernador puede tocar. Los gobernadores preguntan la dirección de la cuenta.",
  "For every expensive barrel, a peso goes into an account no governor can touch. The governors ask for the account's address.", avail="date > 2000.12.1", ai=ALT, mutex=("O51",))
idea_def("mdr_mex_oil_fund", "oil_profits", {"interest_rate_multiplier_modifier": -0.4, "tax_gain_multiplier_modifier": -0.02},
         "Fondo del petróleo", "Oil Fund", "Los nietos agradecen sin saber por qué.", "The grandchildren are grateful without knowing why.")
N("O51", "O2", "Generic_Loadsamoney", [ECO], [money(0.21), corr_up(), pp(19)],
  "Que lo pague Cantarell", "Let Cantarell Pay", "Uno de cada tres pesos del presupuesto sale de un solo yacimiento frente a Campeche. Nadie pregunta cuánto queda porque la respuesta está en el informe.",
  "One in every three pesos of the budget comes from a single field off Campeche. Nobody asks how much is left, because the answer is in the report.", avail="date > 2000.12.1", ai=50)
R("O5", pre="O3 & O50|O51")
R("O8", pre="O5")
R("O10", pre="O9", avail="date > 2013.8.1 " + done("P16", "P15B"))
N("O52", "O20", "negotiations_about_gas_price", [ECO, STA], [money(-0.17), stab(0.04), pp(9)],
  "Nafta barata, cueste lo que cueste", "Cheap Petrol at Any Price", "Cuesta más que todas las universidades públicas juntas y beneficia sobre todo a quien tiene dos autos. Pero nadie saquea un supermercado.",
  "It costs more than all the public universities put together and mostly helps people with two cars. But nobody loots a supermarket.", avail="date > 2016.12.1", ai=ALT, mutex=("O21",))
R("O22", pre="O21|O52")
N("O53", "O22", "Generic_Enough", [ECO, INT], [stab(-0.03), pp(19), rmidea("mdr_mex_huachicol"), fire(13, 14)],
  "Cerrar las válvulas", "Shut the Valves", "Enero de 2019: se cierran los ductos para cortar el robo y la gasolina viaja en pipas. En las filas de la Ciudad de México la gente se casa, se divorcia y desayuna.",
  "January 2019: the pipelines are shut to stop the theft and petrol travels by lorry. In the Mexico City queues people marry, divorce and have breakfast.", avail="date > 2018.12.27", ai=45, mutex=("O54",))
N("O54", "O22", "Generic_Spy_Sabotage", [ECO, COR], [corr_down(), pp(-27), cartel(-2, -2), rmidea("mdr_mex_huachicol")],
  "El huachicol de cuello blanco", "White-Collar Petrol Theft", "Para pinchar un ducto a sesenta bares hay que saber cuándo baja la presión. Eso lo sabe quien la baja. Se empieza por la sala de control.",
  "To tap a pipeline at sixty bars you have to know when the pressure drops. The person who knows is the one who drops it. The search starts in the control room.", avail="date > 2017.5.1", ai=ALT)
R("O23", pre="O53|O54")
R("O24", pre="O22", avail="date > 2018.12.1 " + LEFT)
N("O55", "O24", "modern_refinery_industry", [ECO, IND], [money(-0.07), build(VER, "synthetic_refinery"), stab(0.01), pp(-13)],
  "Reparar las seis que hay", "Repair the Six We Have", "Tula, Salamanca, Cadereyta, Madero, Minatitlán y Salina Cruz trabajan al cuarenta por ciento. Arreglarlas cuesta la mitad y no tiene inauguración.",
  "Tula, Salamanca, Cadereyta, Madero, Minatitlán and Salina Cruz run at forty per cent. Fixing them costs half as much and there is no ribbon to cut.", avail="date > 2018.12.1", ai=ALT, mutex=("O25",))
R("O26", pre="O25|O55")
R("O45", pre="O26")
N("O56", "O6", "Danger_Focus_Alt2", [ECO], [money(0.19), stab(-0.07), pp(-31), corr_down(), idea("mdr_mex_pemex_chapter")],
  "Pemex pide quita", "Pemex Asks for a Haircut", "Es la petrolera más endeudada del planeta: cien mil millones de dólares. Los acreedores vuelan a la torre de Marina Nacional y encuentran el elevador descompuesto.",
  "It is the most indebted oil company on the planet: a hundred billion dollars. The creditors fly in to the Marina Nacional tower and find the lift out of order.", avail="date > 2016.1.1 " + DEBT, ai=ALT, mutex=("O28",))
idea_def("mdr_mex_pemex_chapter", "army_corruption", {"interest_rate_multiplier_modifier": 0.9, "receiving_investment_cost_modifier": 0.09, "tax_gain_multiplier_modifier": 0.02},
         "Pemex en reestructura", "Pemex under Restructuring", "Menos deuda, menos crédito y un consejo que por fin lee los balances.", "Less debt, less credit and a board that finally reads the accounts.")
R("O28", pre="O6", avail="date > 2019.2.1")
N("O57", "O16", "Drenthe_Oil", [ECO, FOR], [money(0.13), opin("USA", "mdr_mex_rel_15"), res(VER, "oil", 2)],
  "Zama es de quien lo encontró", "Zama Belongs to Whoever Found It", "Julio de 2017: la texana Talos halla mil millones de barriles donde Pemex tenía un mapa y nada más. Que opere quien perforó.",
  "July 2017: Texan Talos finds a billion barrels where Pemex had a map and nothing else. Let the one who drilled operate it.", avail="date > 2019.1.1", ai=ALT, mutex=("O58",))
N("O58", "O16", "Generic_Hammer_Star", [ECO, FOR], [pp(19), opin("USA", "mdr_mex_rel_neg_15"), res(VER, "oil", 1), fire(14, 120)],
  "La mitad más uno para Pemex", "Half Plus One for Pemex", "El yacimiento cruza una línea imaginaria y el 50,43% cae del lado de Pemex, que lo opera sin tener un barco en la zona.",
  "The field crosses an imaginary line and 50.43% falls on the side of Pemex, which will operate it without having a single ship in the area.", avail="date > 2021.7.2", ai=40)
N("O59", "O13", "Green_logo", [ECO, ENV], [stab(0.03), pp(-11), idea("mdr_mex_no_fracking")],
  "Ni una gota para el fracking", "Not One Drop for Fracking", "Cada pozo de Burgos bebe quince millones de litros en un desierto. En Coahuila lo resumen mejor: primero la gente, después las vacas y nunca la roca.",
  "Every Burgos well drinks fifteen million litres in a desert. In Coahuila they put it better: people first, then the cows, and never the rock.", avail="date > 2014.8.1", ai=ALT, mutex=("O41",))
idea_def("mdr_mex_no_fracking", "rainforest", {"mdr_pollution_factor": -0.03, "stability_factor": 0.01, "local_resources_oil_factor": -0.02},
         "Fracking prohibido", "Fracking Banned", "El gas sigue llegando de Texas, donde sí lo hacen.", "The gas still comes from Texas, where they do it.")
R("O35", pre="O13 & O14")
R("O38", pre="O11")
N("O60", "O36", "Groningen_Oil", [ECO, STA], [money(-0.09), stab(0.03), idea("mdr_mex_gas_storage")],
  "Gas guardado bajo tierra", "Gas Stored Underground", "Febrero de 2021: se congela Texas y se apagan cinco millones de casas en Monterrey y Chihuahua. Había reservas para dos días y medio. Se llenan las cavernas de sal de Tuzandépetl.",
  "February 2021: Texas freezes and five million homes go dark in Monterrey and Chihuahua. There were reserves for two and a half days. The Tuzandépetl salt caverns are filled.", avail="date > 2021.2.15", ai=8, mutex=("O37",))
idea_def("mdr_mex_gas_storage", "generic_oil", {"energy_gain_multiplier": 0.05, "stability_factor": 0.01},
         "Cavernas de gas", "Gas Caverns", "Cuarenta y cinco días de invierno ajeno.", "Forty-five days of somebody else's winter.")
R("O43", pre="O19")
R("O44", pre="O43 & O14")

# ================================================================ N: security
N("N50", "N5", "Generic_Policeman", [INT, STA], [pp(-23), stab(0.03), cartel(-1, 1), idea("mdr_mex_no_war")],
  "Investigar antes que desplegar", "Investigate before Deploying", "En diciembre de 2006 hay sesenta y cinco mil soldados disponibles y once peritos contables. Se contratan contadores.",
  "In December 2006 there are sixty-five thousand soldiers available and eleven forensic accountants. Accountants are hired.", avail="date > 2006.12.1", ai=ALT, mutex=("N6",))
idea_def("mdr_mex_no_war", "police_02", {"stability_factor": 0.03, "army_core_attack_factor": -0.02, "corruption_cost_factor": -0.05},
         "Sin declarar la guerra", "No War Declared", "Los cárteles siguen ahí. Los muertos, en cambio, son la mitad.", "The cartels are still there. The dead, though, are half as many.")
R("N8", pre="N6|N50")
N("N51", "N14", "Generic_Barricade", [INT, POL], [pp(13), fire(15, 500)],
  "Lo juzgamos nosotros", "We Will Try Him Ourselves", "Lo piden siete fiscalías de Estados Unidos. El procurador contesta que habrá extradición dentro de trescientos o cuatrocientos años. En el Altiplano, mientras, alguien taladra.",
  "Seven American districts want him. The attorney general replies that extradition may come in three or four hundred years. At the Altiplano, meanwhile, somebody is drilling.", avail="date > 2014.2.22", ai=45, mutex=("N52",))
N("N52", "N14", "Generic_Transport_Aircraft", [INT, FOR], [opin("USA", "mdr_mex_rel_25"), cartel(-3, -2), pp(-9), stab(-0.02)],
  "Al avión esta misma noche", "On the Plane Tonight", "De Mazatlán al hangar y del hangar a Brooklyn, con la misma camisa. No conoce la regadera de la celda 20.",
  "From Mazatlán to the hangar and from the hangar to Brooklyn in the same shirt. He never gets to see the shower in cell 20.", avail="date > 2014.2.22", ai=ALT)
R("N15", pre="N51|N52")
N("N53", "N17", "Generic_Partisan", [INT, STA], [cartel(-3, 1), stab(-0.02), idea("mdr_mex_rural_force"), fire(16, 900)],
  "Uniforme para las autodefensas", "A Uniform for the Self-Defence Groups", "Mayo de 2014: los limoneros de Tepalcatepec registran sus rifles y reciben camisa azul. En la misma fila hacen cola algunos que hasta ayer cobraban derecho de piso.",
  "May 2014: the lime growers of Tepalcatepec register their rifles and are given a blue shirt. In the same queue stand a few who until yesterday were collecting protection money.", avail="date > 2014.5.10", ai=40, mutex=("N54",))
idea_def("mdr_mex_rural_force", "revolutionary_army", {"stability_factor": -0.01, "army_core_defence_factor": 0.03, "corruption_cost_factor": 0.05},
         "Fuerza Rural", "Rural Force", "Conocen cada brecha y a cada primo.", "They know every dirt track and every cousin.")
N("N54", "N17", "banned_guns", [INT, STA], [cartel(2, 0), stab(-0.03), corr_down(), pp(11)],
  "Entregar los cuernos de chivo", "Hand Over the Kalashnikovs", "El Estado pide el monopolio de la fuerza en un lugar donde hace diez años que no lo tiene. El doctor Mireles prefiere la cárcel.",
  "The state asks for the monopoly of force in a place where it has not had it for ten years. Doctor Mireles prefers prison.", avail="date > 2014.5.10", ai=ALT)
R("N18", pre="N53|N54")
R("N19", pre="N15|N16", avail="date > 2018.12.1 " + LEFT)
N("N55", "N16", "MEX_Destroy_the_carteles_unidos", [INT, MIL], [cartel(-4, 0), stab(-0.05), exp(11)],
  "La misma guerra, otro sexenio", "The Same War, Another Term", "El operativo cambia de nombre: Titán, Escudo, Relámpago. Los muertos no notan la diferencia.",
  "The operation changes name: Titan, Shield, Lightning. The dead cannot tell the difference.", avail="date > 2018.12.1", ai=aim(10, (0.1, "has_idea = mdr_mex_fourth_transformation")), mutex=("N19",))
R("N20", pre="N19|N55")
N("N56", "N24", "generic_healthcare", [INT, STA], [stab(0.03), money(-0.05), opin("USA", "mdr_mex_rel_15"), cartel(-1, 0), idea("mdr_mex_naloxone")],
  "Naloxona en Tijuana", "Naloxone in Tijuana", "Una enfermera de la calle Primera la reparte de contrabando porque está clasificada como droga. Se legaliza, y se buscan los tambos de Manzanillo.",
  "A nurse on Calle Primera hands it out as contraband because it is classified as a drug. It is legalised, and somebody starts looking for the drums at Manzanillo.", avail="date > 2018.6.1", ai=ALT, mutex=("N57",))
idea_def("mdr_mex_naloxone", "fully_nationalized_healthcare", {"stability_factor": 0.02, "health_cost_multiplier_modifier": 0.05},
         "Reducción de daños", "Harm Reduction", "Los muertos por sobredosis ahora tienen quien los cuente, y a veces quien los reviva.", "Overdose deaths now have someone to count them, and sometimes someone to reverse them.")
N("N57", "N24", "Generic_Pawns", [INT, FOR], [pp(17), opin("USA", "mdr_mex_rel_neg_25"), cartel(2, 1)],
  "Acá no se produce", "None Is Made Here", "Marzo de 2023: el presidente dice que en México no se fabrica fentanilo. La semana anterior el Ejército había decomisado un laboratorio de fentanilo.",
  "March 2023: the president says no fentanyl is made in Mexico. The week before, the Army had seized a fentanyl laboratory.", avail="date > 2023.3.9", ai=40)
R("N25", pre="N56|N57")
N("N58", "N26", "MEX_Defend_the_constitution", [INT, FOR], [stab(0.05), pp(23), opin("USA", "mdr_mex_rel_neg_25"), ws(0.05), fire(17, 5, to="USA")],
  "Ni un soldado extranjero", "Not One Foreign Soldier", "Se reforma el artículo 40 para decirlo con todas las letras. En las escuelas vuelven a contar la historia de los Niños Héroes con el final completo.",
  "Article 40 is amended to spell it out. In the schools they are telling the story of the Boy Heroes again, complete with the ending.", avail="date > 2025.2.20", ai=45, mutex=("N59",))
N("N59", "N26", "drone", [INT, FOR], [cartel(-6, -3), stab(-0.07), opin("USA", "mdr_mex_rel_50"), infl("USA", "MEX", 5.3), pp(-23), fire(18, 240)],
  "Permiso para mirar desde arriba", "Permission to Look from Above", "Los drones de la CIA vuelan sobre la sierra desde antes de que se los autorice. Ahora hay un papel. El papel no dice qué pasa si llevan algo colgado.",
  "The CIA's drones were flying over the sierra before anyone authorised them. Now there is a piece of paper. The paper does not say what happens if they are carrying something.", avail="date > 2025.2.20", ai=ALT)
R("N27", pre="N58|N59 & N25")
N("N60", "N38", "agriculture2", [INT, ECO], [money(0.09), stab(0.02), cartel(-2, -1), idea("mdr_mex_legal_weed")],
  "Una planta con factura", "A Plant with a Receipt", "La Corte resolvió cinco veces lo mismo y el Congreso pidió prórroga cuatro. Se aprueba. Los primeros impuestos se pagan en Sinaloa y nadie sabe en qué ventanilla.",
  "The Court ruled the same way five times and Congress asked for four extensions. It passes. The first taxes are paid in Sinaloa, and nobody knows at which counter.", avail="date > 2021.6.28", ai=ALT, mutex=("N61",))
idea_def("mdr_mex_legal_weed", "narcos", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": 0.01},
         "Cannabis legal", "Legal Cannabis", "Los cárteles pierden un negocio que ya habían abandonado.", "The cartels lose a business they had already given up.")
N("N61", "N38", "Generic_Tear_Paper", [INT, POL], [pp(9)],
  "Pídalo por amparo", "Apply for an Injunction", "Fumar es un derecho, comprar es un delito y sembrar depende del juez. Frente al Senado crece un jardín de marihuana de dos metros, con riego por goteo.",
  "Smoking is a right, buying is a crime and growing it depends on the judge. In front of the Senate stands a two-metre marijuana garden, with drip irrigation.", avail="date > 2021.6.28", ai=35)
R("N39", pre="N33 & N29")
R("N13", pre="N7")
R("N12", pre="N8|N7")
R("N35", pre="N34")

# ================================================================ S: the south
N("S50", "S3", "accept_treaty", [STA, POL], [stab(0.07), pp(-37), party(P_PAN, -0.03), rmidea("mdr_mex_ezln"), idea("mdr_mex_cocopa")],
  "Cumplir San Andrés", "Honour San Andrés", "28 de marzo de 2001: la comandanta Esther habla en la tribuna del Congreso con el rostro cubierto y el reglamento en la mano. Se aprueba el texto que se había firmado, con todas sus comas.",
  "28 March 2001: Comandanta Esther speaks from the rostrum of Congress with her face covered and the rule book in her hand. The text that had been signed is passed, commas included.", avail="date > 2001.3.28", ai=ALT, mutex=("S4",))
idea_def("mdr_mex_cocopa", "democracy", {"stability_factor": 0.04, "political_power_gain": -0.03, "bureaucracy_cost_multiplier_modifier": 0.05},
         "Autonomía de verdad", "Real Autonomy", "Sesenta y ocho lenguas y ninguna pide permiso para hablar.", "Sixty-eight languages, and none of them asks permission to speak.")
R("S5", pre="S4|S50")
R("S37", pre="S4|S50")
R("S10", pre="S7 & S9")
R("S11", pre="S6")
N("S51", "S20", "HK_police_department", [INT, STA], [stab(-0.04), pp(17), exp(5), fire(19, 1500)],
  "La PFP entra a Oaxaca", "The Federal Police Enter Oaxaca", "29 de octubre de 2006: tanquetas en el Zócalo y barricadas de autobuses quemados. Un camarógrafo neoyorquino filma su propia muerte en Calicanto.",
  "29 October 2006: armoured cars in the Zócalo and barricades of burnt-out buses. A cameraman from New York films his own death in Calicanto.", avail="date > 2006.10.28", ai=45, mutex=("S52",))
N("S52", "S20", "USA_Letter_of_Resignation", [POL, STA], [stab(0.05), party(P_PRI, -0.05), pp(-23)],
  "Que se vaya el gobernador", "The Governor Must Go", "El Senado declara desaparecidos los poderes de un estado que llevaba cinco meses gobernado por una radio. Los maestros levantan el plantón y vuelven a dar clases, con catorce días de retraso.",
  "The Senate declares the powers of a state extinct after five months of being governed by a radio station. The teachers strike camp and go back to class, a little behind schedule.", avail="date > 2006.9.1", ai=ALT)
R("S22", pre="S51|S52")
R("S25", pre="S24")
N("S53", "S25", "MEX_Social_investments", [STA, ECO], [money(-0.09), pp(-13), idea("mdr_mex_fonden")],
  "Conservar el Fonden", "Keep the Disaster Fund", "Un fideicomiso para el día en que el mar entre al hotel. Es aburrido, está lleno de dinero y todos los secretarios lo miran con ternura.",
  "A trust for the day the sea walks into the hotel. It is dull, full of money, and every minister gazes at it tenderly.", avail="date > 2020.10.1", ai=ALT, mutex=("S54",))
idea_def("mdr_mex_fonden", "MEX_The_Mexican_army_idea", {"industry_repair_factor": 0.13, "stability_factor": 0.02},
         "Fondo de desastres", "Disaster Fund", "Un seguro que nadie quiere cobrar.", "An insurance policy nobody wants to claim on.")
N("S54", "S25", "Generic_Ripping_Papers", [ECO, POL], [money(0.13), pp(19)],
  "Ciento nueve fideicomisos menos", "A Hundred and Nine Trusts Fewer", "Octubre de 2020: se extinguen los fondos de la ciencia, del cine y de los desastres. El ahorro cabe en una lámina de la mañanera.",
  "October 2020: the funds for science, cinema and disasters are abolished. The savings fit on one slide of the morning press conference.", avail="date > 2020.10.20", ai=45)
R("S26", pre="S53|S54", avail="date > 2023.10.25", add=[fire(20, 1)])
N("S55", "S6", "focus_generic_court", [INT, STA], [stab(0.04), exp(-3), pp(-23), corr_down()],
  "Acteal: los de arriba", "Acteal: The Ones at the Top", "Cuarenta y cinco tsotsiles muertos en una capilla en 1997. Los presos son otros campesinos. La orden subía por una cadena de mando que alguien, al fin, recorre.",
  "Forty-five Tzotzils killed in a chapel in 1997. Those in prison are other peasants. The order ran up a chain of command that somebody, at last, follows.", avail="date > 2005.1.1", ai=ALT, mutex=("S11",))
R("S39", pre="S35 & S36")
R("S16", pre="S13 & S15", avail="date > 2020.1.1 " + done("P36B", "P9B2", "P15C2"))
R("S33", pre="S28")

# ================================================================ B: the border
N("B40", "B9", "refugees", [STA, FOR], ["mdr_border_loosen = yes", stab(0.02), money(-0.05), opin("USA", "mdr_mex_rel_neg_15"), man(5000), fire(21, 60)],
  "Visas humanitarias en Tapachula", "Humanitarian Visas in Tapachula", "Enero de 2019: trece mil personas forman fila en el puente Rodolfo Robles. Cada una recibe una pulsera, un número y una tarjeta por un año.",
  "January 2019: thirteen thousand people queue on the Rodolfo Robles bridge. Each is given a wristband, a number and a card good for a year.", avail="date > 2018.12.1", ai=35, mutex=("B41",))
N("B41", "B9", "border_patrol_increase", [INT, FOR], ["mdr_border_tighten = yes", stab(-0.02), opin("USA", "mdr_mex_rel_25"), pp(13)],
  "Cerrar el puente Rodolfo Robles", "Shut the Rodolfo Robles Bridge", "La caravana salió de San Pedro Sula con una bandera hondureña y canciones. En el Suchiate la esperan los escudos. Muchos cruzan igual, en balsas de cámara de camión.",
  "The caravan left San Pedro Sula with a Honduran flag and songs. At the Suchiate the shields are waiting. Many cross anyway, on rafts made of lorry tyres.", avail="date > 2018.10.19", ai=20)
R("B10", pre="B40|B41")
N("B42", "B40|B41", "refuse_treaty", [FOR, STA], [stab(0.04), pp(-11), opin("USA", "mdr_mex_rel_neg_50"), fire(22, 60)],
  "No somos sala de espera", "We Are Not a Waiting Room", "Setenta mil personas aguardarían su juicio de asilo en Matamoros, bajo lonas, junto a un río. México contesta que su territorio no se renta.",
  "Seventy thousand people would wait for their asylum hearings in Matamoros, under tarpaulins, beside a river. Mexico replies that its territory is not for rent.", avail="date > 2019.1.24", ai=ALT, mutex=("B10",))
R("B11", pre="B10|B42")
N("B43", "B13", "Generic_Enough", [FOR, STA], [stab(0.03), pp(-17), opin("USA", "mdr_mex_rel_neg_25"), opin("GUA", "mdr_mex_rel_15"), opin("HON", "mdr_mex_rel_15")],
  "Ningún tercer país es seguro", "No Third Country Is Safe", "Para firmar que México es seguro habría que explicarle la palabra a Reynosa. El canciller guarda la pluma.",
  "To sign that Mexico is safe, someone would have to explain the word to Reynosa. The foreign minister puts the pen away.", avail="date > 2023.5.12", ai=30, mutex=("B14",))
R("B14", ai=10)
R("B15", pre="B14|B43")
N("B44", "B23", "water_dam", [FOR, ENV], [opin("USA", "mdr_mex_rel_15"), stab(-0.04), pp(-13), fire(23, 3)],
  "Abrir La Boquilla", "Open La Boquilla", "Septiembre de 2020: hay que pagarle a Texas el agua del tratado antes del 24 de octubre. Los nogaleros de Delicias toman la presa con palos y la Guardia Nacional se va corriendo.",
  "September 2020: the treaty water owed to Texas is due by 24 October. The pecan growers of Delicias take the dam with sticks and the National Guard runs for it.", avail="date > 2020.9.1", ai=40, mutex=("B45",))
N("B45", "B23", "Generic_Veggies", [FOR, ENV], [opin("USA", "mdr_mex_rel_neg_25"), stab(0.03), party(P_PAN, 0.03), idea("mdr_mex_water_debt")],
  "Quedar a deber el agua", "Owe the Water", "El Conchos está seco y nadie puede dar lo que no llueve, dice el tratado de 1944 con otras palabras. En el valle del Río Grande, la última azucarera de Texas cierra.",
  "The Conchos is dry and nobody can give what does not rain, as the 1944 treaty says in other words. In the Rio Grande Valley, the last sugar mill in Texas closes.", avail="date > 2020.9.1", ai=ALT)
idea_def("mdr_mex_water_debt", "water_conservation", {"mdr_food_production_factor": 0.03, "opinion_gain_monthly_factor": -0.05},
         "Deuda de agua", "Water Debt", "Mil quinientos millones de metros cúbicos, sin intereses por ahora.", "One and a half billion cubic metres, interest free for now.")
R("B24", pre="B44|B45")
R("B33", pre="B16")
R("B29", pre="B28")
R("B13", add=[fire(24, 20)])

# ================================================================ U: foreign policy
N("U40", "U3", "align_to_america", [FOR, POL], [opin("USA", "mdr_mex_rel_50"), stab(-0.07), pp(-23), party(P_PAN, -0.05), idea("mdr_mex_iraq_partner"), fire(25, 420)],
  "El noveno voto", "The Ninth Vote", "Marzo de 2003: a Washington le faltan votos en el Consejo de Seguridad. México tiene uno, un presidente recién operado de la espalda y al 80% del país en contra.",
  "March 2003: Washington is short of votes on the Security Council. Mexico has one, a president fresh from back surgery and 80% of the country against.", avail="date > 2003.2.1", ai=ALT, mutex=("U4",))
idea_def("mdr_mex_iraq_partner", "USA_USAID", {"foreign_influence_defense_modifier": -0.05, "receiving_investment_cost_modifier": -0.05, "stability_factor": -0.02},
         "Socio de la coalición", "Coalition Partner", "La migra sigue igual, pero saluda.", "The border patrol is just the same, but it says hello.")
R("U5", pre="U4|U40")
N("U41", "U24", "align_nobody", [FOR, ECO], [opin("VEN", "mdr_mex_rel_neg_15"), opin("ARG", "mdr_mex_rel_neg_15"), opin("USA", "mdr_mex_rel_25"), pp(11)],
  "Defender el ALCA en Mar del Plata", "Defend the FTAA at Mar del Plata", "Noviembre de 2005: Fox pide seguir sin los que no quieran. Afuera, en el estadio mundialista, le contestan con un entierro. En Caracas lo llaman cachorro del imperio.",
  "November 2005: Fox proposes going ahead without those who object. Outside, in the World Cup stadium, they answer him with a funeral. In Caracas he is called a lapdog of empire.", avail="date > 2005.11.3", ai=45, mutex=("U42",))
N("U42", "U24", "align_to_celac", [FOR, ECO], [opin("VEN", "mdr_mex_rel_25"), opin("ARG", "mdr_mex_rel_25"), opin("BRA", "mdr_mex_rel_25"), opin("USA", "mdr_mex_rel_neg_25"), pp(-17), infl("MEX", "GUA", 2.7)],
  "Al estadio con los otros", "To the Stadium with the Others", "El presidente mexicano llega en el tren del Alba, con sombrero. Su canciller se queda en el hotel, redactando.",
  "The Mexican president arrives on the Alba train, hat on. His foreign minister stays at the hotel, drafting.", avail="date > 2005.11.3", ai=ALT)
R("U19", pre="U41|U42")
R("U24", avail="date > 2005.6.1")
N("U43", "U7", "refuse_treaty2", [FOR, STA], [stab(0.05), pp(17), party(P_PRI, 0.05), opin("USA", "mdr_mex_rel_neg_15")],
  "El candidato que no fue invitado", "The Candidate Who Was Not Invited", "Agosto de 2016: llega una carta a los dos candidatos. Se contesta solo una, con amabilidad y sin helicóptero.",
  "August 2016: letters go out to both candidates. Only one is answered, politely and without a helicopter.", avail="date > 2016.8.26", ai=ALT, mutex=("U8",))
R("U9", pre="U8|U43")
N("U44", "U14", "blockadeeconomy", [FOR, ECO], [stab(0.04), money(-0.09), opin("USA", "mdr_mex_rel_neg_50"), pp(19), fire(26, 7, to="USA")],
  "Aranceles al maíz, al puerco y al bourbon", "Tariffs on Corn, Pork and Bourbon", "La lista se escribe con un mapa electoral al lado: Iowa, Wisconsin, Kentucky. Es la misma que funcionó en 2018.",
  "The list is drawn up beside an electoral map: Iowa, Wisconsin, Kentucky. It is the same one that worked in 2018.", avail="date > 2025.3.4", ai=ALT, mutex=("U45",))
N("U45", "U14", "Generic_Secret_Meeting", [FOR, ECO], [pp(23), stab(0.02), opin("USA", "mdr_mex_rel_15")],
  "Cabeza fría", "A Cool Head", "Una llamada, treinta días más. Otra llamada, treinta días más. La presidenta aprende a cortar los meses en pedazos.",
  "One phone call, thirty more days. Another call, thirty more. The president learns to slice months into pieces.", avail="date > 2025.3.4", ai=50)
R("U15", pre="U44|U45")
N("U46", "U33", "Generic_Train", [FOR, ECO], [opin("CHI", "mdr_mex_rel_25"), infl("CHI", "MEX", 3.7), money(-0.13), build(GTO, "infrastructure", 2), corr_up(), idea("mdr_mex_queretaro_train")],
  "Un tren chino a Querétaro", "A Chinese Train to Querétaro", "Noviembre de 2014: una sola oferta, de una ferroviaria de Pekín asociada a la constructora que hizo cierta casa blanca. Se firma igual. Es el primero en América.",
  "November 2014: a single bid, from a Beijing railway firm partnered with the builder of a certain white house. It is signed anyway. It is the first in the Americas.", avail="date > 2014.11.3", ai=ALT, mutex=("U47",))
idea_def("mdr_mex_queretaro_train", "construct_factory", {"production_speed_infrastructure_factor": 0.05, "productivity_growth_modifier": 0.003},
         "Trescientos por hora", "Three Hundred an Hour", "Cincuenta y ocho minutos hasta el semáforo de Buenavista.", "Fifty-eight minutes to the traffic light at Buenavista.")
N("U47", "U33", "Generic_Ripping_Papers", [FOR, COR], [opin("CHI", "mdr_mex_rel_neg_15"), money(-0.03), corr_down(), pp(-7)],
  "Cancelar la licitación en tres días", "Cancel the Tender in Three Days", "El contrato duró setenta y dos horas. La indemnización a la empresa china, varios años.",
  "The contract lasted seventy-two hours. The compensation claim from the Chinese company, several years.", avail="date > 2014.11.6", ai=40)
R("U34", pre="U46|U47")
R("U38", pre="U19 & U21")
N("U48", "U27", "icc_justice_court", [FOR], [pp(17), stab(0.02), infl("MEX", "ECU", 1.9)],
  "Demandar a Ecuador en La Haya", "Sue Ecuador at The Hague", "La noche del 5 de abril de 2024 la policía salta el muro de la embajada en Quito. Se rompen relaciones, un florero y la Convención de Viena.",
  "On the night of 5 April 2024 the police climb the embassy wall in Quito. Diplomatic relations are broken, and so are a vase and the Vienna Convention.", avail="date > 2024.4.6", ai=30)
R("U36", pre="U28")
R("U39", pre="U38")

# ================================================================ M: armed forces
N("M40", "M11", "Generic_Spy_Sabotage", [MIL, INT], [exp(-3), corr_down(), pp(-19), cartel(-2, -1), idea("mdr_mex_loyal_forces")],
  "Buscar a los que se fueron", "Find the Ones Who Left", "Treinta y tantos comandos de élite desertaron para cuidarle la espalda a un capo de Matamoros. Se los busca antes de que recluten a su promoción.",
  "Thirty-odd elite commandos deserted to guard the back of a Matamoros drug lord. They are hunted down before they recruit their old classmates.", avail="date > 2001.1.1", ai=ALT, mutex=("M41",))
idea_def("mdr_mex_loyal_forces", "MEX_The_Mexican_army_idea", {"army_org_factor": 0.02, "corruption_cost_factor": -0.05},
         "Pase de lista", "Roll Call", "Mejor paga, mejor comida y alguien que pregunta por los que faltan.", "Better pay, better food and someone who asks about the absent.")
N("M41", "M11", "Generic_Pawns", [MIL, INT], [pp(13), cartel(2, 1), fire(27, 2600)],
  "Baja por deserción", "Discharged for Desertion", "El expediente cabe en una hoja: abandono del servicio. No dice que se llevaron el manual, los visores nocturnos y la costumbre de obedecer.",
  "The file fits on one page: absent without leave. It does not mention that they took the manual, the night sights and the habit of obeying.", avail="date > 2001.1.1", ai=45)
R("M12", pre="M40|M41")
N("M42", "M13", "army_marching", [MIL, POL], [stab(0.05), pp(-29), exp(-5), idea("mdr_mex_barracks")],
  "Los soldados vuelven con fecha", "The Soldiers Go Back, on a Date", "Un calendario por municipio: llega la policía, sale el pelotón. En Tamaulipas nadie lo cree hasta que ve pasar el último camión.",
  "A timetable, municipality by municipality: the police arrive, the platoon leaves. In Tamaulipas nobody believes it until the last lorry drives past.", avail="date > 2017.12.1", ai=ALT, mutex=("M14",))
idea_def("mdr_mex_barracks", "MEX_The_Mexican_army_idea", {"army_org_factor": 0.03, "stability_factor": 0.02, "police_cost_multiplier_modifier": 0.09},
         "Al cuartel", "Back to Barracks", "El Ejército ensaya para una guerra y la policía aprende a cuidar una esquina.", "The Army rehearses for a war and the police learn to watch a street corner.")
R("M15", pre="M14")
N("M43", "M13", "Generic_Transport_Aircraft", [MIL, FOR], [pp(19), exp(9), opin("USA", "mdr_mex_rel_neg_25"), corr_up()],
  "Traer de vuelta al general", "Bring the General Back", "Octubre de 2020: detienen al general Cienfuegos en el aeropuerto de Los Ángeles, con la familia y las maletas. México amenaza con echar a la DEA y un mes después lo devuelven sin cargos.",
  "October 2020: General Cienfuegos is arrested at Los Angeles airport with his family and his suitcases. Mexico threatens to throw out the DEA, and a month later he is sent back without charges.", avail="date > 2020.10.15", ai=45, mutex=("M44",))
N("M44", "M13", "icc_justice_court", [MIL, FOR], [stab(-0.03), exp(-9), corr_down(), opin("USA", "mdr_mex_rel_25"), cartel(-1, -3), pp(-23)],
  "Que lo juzguen en Brooklyn", "Let Brooklyn Try Him", "Le dicen El Padrino en 743 páginas de mensajes interceptados. En los comedores militares se come en silencio.",
  "He is called The Godfather in 743 pages of intercepted messages. In the officers' messes they eat in silence.", avail="date > 2020.10.15", ai=ALT)
N("M45", "M22", "generic_ship1", [MIL], ["navy_experience = 7", money(-0.05), build(SIN, "dockyard")],
  "Una fragata llamada Reformador", "A Frigate Called Reformador", "Diseño holandés, casco armado en Salina Cruz en módulos. Se prometieron ocho. Navega una, muy bien pintada.",
  "Dutch design, hull assembled in modules at Salina Cruz. Eight were promised. One is sailing, beautifully painted.", avail="date > 2018.11.23", ai=35, mutex=("M46",))
N("M46", "M22", "generic_ship2", [MIL], ["navy_experience = 19", money(-0.21), build(SIN, "dockyard", 2), idea("mdr_mex_eight_frigates")],
  "Las ocho que se prometieron", "The Eight That Were Promised", "Dos océanos, once mil kilómetros de costa y, por primera vez, barcos suficientes para mirarlos al mismo tiempo.",
  "Two oceans, eleven thousand kilometres of coastline and, for the first time, enough ships to watch both at once.", avail="date > 2018.11.23", ai=ALT)
idea_def("mdr_mex_eight_frigates", "MEX_The_Mexican_navy_idea", {"navy_org_factor": 0.05, "production_speed_dockyard_factor": 0.05},
         "Clase Reformador", "Reformador Class", "Hechas en casa, con manual en holandés.", "Made at home, with a manual in Dutch.")
R("M24", pre="M45|M46")
R("M38", pre="M33 & M37")
R("M39", pre="M16|M25|M38")

# ================================================================ I: society
R("I1", pre="I17")
R("I7", pre="I17")
N("I42", "I8", "HK_police_department", [INT, POL], [stab(-0.03), pp(17), rmidea("mdr_mex_unam_strike"), fire(28, 2200)],
  "La policía entra a Ciudad Universitaria", "The Police Enter the University City", "Domingo 6 de febrero de 2000, seis de la mañana. Se llevan a setecientos huelguistas del auditorio Che Guevara y dejan el mural.",
  "Sunday 6 February 2000, six in the morning. Seven hundred strikers are taken from the Che Guevara auditorium, and the mural is left behind.", avail="date > 2000.2.5", ai=45, mutex=("I43",))
N("I43", "I8", "Cambridge_Uni", [STA, RES], [stab(0.04), pp(-19), money(-0.03), rmidea("mdr_mex_unam_strike"), idea("mdr_mex_uni_congress")],
  "Un congreso universitario", "A University Congress", "Nueve meses de asamblea para volver a la cuota de veinte centavos. Se pacta otra asamblea, ahora con actas, para decidir qué es una universidad pública.",
  "Nine months of assemblies to bring back the twenty-cent fee. Another assembly is agreed, this time with minutes, to decide what a public university is.", avail="date > 2000.1.20", ai=ALT)
idea_def("mdr_mex_uni_congress", "public_service_investment_idea", {"research_speed_factor": 0.02, "stability_factor": 0.01, "education_cost_multiplier_modifier": 0.05},
         "Universidad de todos", "Everybody's University", "Entra el que quiere, sale el que puede.", "Anyone may enter; those who can, leave.")
R("I9", pre="I42|I43")
N("I44", "I28", "goal_JAP_newspaper_nowar", [POL, STA], [corr_down(), pp(-23), stab(0.03), rmidea("mdr_mex_pegasus")],
  "Publicar la lista de los espiados", "Publish the List of the Spied-On", "Quince mil teléfonos: periodistas, un cardiólogo, la madre de un desaparecido y el actual presidente. Se imprime entera en el Diario Oficial.",
  "Fifteen thousand telephones: journalists, a cardiologist, the mother of one of the disappeared and the current president. It is printed in full in the official gazette.", avail="date > 2017.6.19", ai=ALT, mutex=("I45",))
N("I45", "I28", "secret_police", [POL, INT], [pp(23), corr_up(), stab(-0.03), fire(29, 1900)],
  "Se compró, pero no se usó", "It Was Bought but Not Used", "Treinta y dos millones de dólares por un programa que, según el gobierno, está en una caja. El programa entra al teléfono sin que nadie toque un enlace.",
  "Thirty-two million dollars for a program that, according to the government, is still in its box. The program gets into a phone without anyone touching a link.", avail="date > 2017.6.19", ai=45)
R("I29", pre="I44|I45")
N("I46", "I31", "Generic_Woman", [STA, POL], [stab(0.03), pp(11), party(P_MOR, 0.02)],
  "La glorieta de las mujeres que luchan", "The Roundabout of the Women Who Fight", "Donde estaba Colón, una mañana hay una niña de madera morada con el puño en alto. El gobierno de la ciudad busca el permiso y no lo encuentra; tampoco el de Colón.",
  "Where Columbus stood there is, one morning, a purple wooden girl with her fist raised. The city government looks for her permit and cannot find it; it cannot find Columbus's either.", avail="date > 2021.9.25", ai=30, mutex=("I47",))
N("I47", "I31", "Generic_Barricade", [INT, POL], [stab(-0.03), pp(13)],
  "Vallas en Palacio Nacional", "Barriers at the National Palace", "Tres metros de acero el 7 de marzo. El 8 por la mañana están cubiertas con los nombres de mil mujeres asesinadas, y al gobierno le cuesta más quitarlas que ponerlas.",
  "Three metres of steel on 7 March. By the morning of the 8th they carry the names of a thousand murdered women, and the government finds it harder to take them down than to put them up.", avail="date > 2021.3.5", ai=15)
R("I32", pre="I46|I47")
N("I48", "I35", "Generic_Hedonism", [ECO, POL], [money(0.05), pp(13), corr_up(), idea("mdr_mex_soda_pact")],
  "Un compromiso con las refresqueras", "A Pledge with the Soda Makers", "Ciento sesenta litros por persona al año, récord mundial. La industria promete una botella más chica. En San Juan Chamula se usa para rezar.",
  "A hundred and sixty litres per person a year, a world record. The industry promises a smaller bottle. In San Juan Chamula it is used for prayer.", avail="date > 2013.9.1", ai=ALT, mutex=("I36",))
idea_def("mdr_mex_soda_pact", "fully_nationalized_healthcare", {"health_cost_multiplier_modifier": 0.05, "tax_gain_multiplier_modifier": 0.01},
         "Autorregulación", "Self-Regulation", "Cada uno se cuida solo, dijo el azúcar.", "Everyone looks after themselves, said the sugar.")
R("I37", pre="I36|I48")
N("I49", "I38", "MEX_War_on_corruption", [COR, STA], [corr_down(), pp(-17), stab(0.03)],
  "Los planos del colegio Rébsamen", "The Plans of the Rébsamen School", "Diecinueve niños y siete adultos. En la azotea había un departamento con jacuzzi que nadie había autorizado y varios funcionarios habían firmado.",
  "Nineteen children and seven adults. On the roof was a flat with a jacuzzi that nobody had authorised and several officials had signed for.", avail="date > 2017.10.1", ai=25, mutex=("I50",))
N("I50", "I38", "Generic_Loadsamoney", [ECO, POL], [money(0.05), corr_up(), stab(-0.04), fire(30, 1460)],
  "Donativos sin lista", "Donations without a List", "Llegan millones de todo el mundo para reconstruir. Hay ciento setenta mil casas dañadas y once dependencias a cargo, que es otra forma de decir ninguna.",
  "Millions arrive from all over the world for reconstruction. There are a hundred and seventy thousand damaged homes and eleven agencies in charge, which is another way of saying none.", avail="date > 2017.10.1", ai=25)
R("I39", pre="I49|I50")
R("I40", pre="I39 & I29")
R("I41", pre="I24|I21 & I40")
R("I14", pre="I9 & I10")
R("I25", pre="I19")

# ================================================================ A: roads not taken
R("A31", eff=[opin("RAJ", "mdr_mex_rel_25"), opin("BRA", "mdr_mex_rel_25"), opin("TUR", "mdr_mex_rel_25")])
N("A38", "A3", "elections_01", [POL, FOR], [infl("MEX", "USA", 3.1), pp(-23), stab(0.03), idea("mdr_mex_forty_million"), fire(31, 9, to="USA")],
  "Cuarenta millones de votos al otro lado", "Forty Million Votes on the Other Side", "No hace falta mover la frontera si la gente ya la cruzó. Clubes de oriundos, radios, consulados que abren los sábados. El mapa de 1821 se vuelve padrón electoral.",
  "There is no need to move the border if the people have already crossed it. Home-town clubs, radio stations, consulates open on Saturdays. The map of 1821 becomes an electoral roll.", ai=ahist(4), mutex=("A4",))
idea_def("mdr_mex_forty_million", "national_unity", {"foreign_influence_modifier": 0.09, "stability_factor": 0.02},
         "El otro México", "The Other Mexico", "Los Ángeles es la segunda ciudad mexicana del mundo.", "Los Angeles is the world's second Mexican city.")
N("A39", "A7", "focus_generic_financial_agreement", [FOR, ECO], [money(-0.11), stab(0.02), pp(17), opin("USA", "mdr_mex_rel_neg_25"), idea("mdr_mex_dollar_free")],
  "Vender en cualquier moneda menos una", "Sell in Any Currency but One", "Crudo en euros, autos en yuanes, aguacates en lo que traigan. Los contadores piden otra columna.",
  "Crude in euros, cars in yuan, avocados in whatever they have. The accountants ask for another column.", ai=ahist(3), mutex=("A8",))
idea_def("mdr_mex_dollar_free", "generic_trade", {"interest_rate_multiplier_modifier": 0.5, "foreign_influence_defense_modifier": 0.11},
         "Sin dólares", "Dollar-Free", "En la frontera nadie se enteró.", "On the border nobody noticed.")
R("A9", pre="A8|A39")
N("A40", "A21", "Generic_Cincinnatus", [POL, STA], [stab(0.07), pp(-37), rmidea("mdr_mex_junta"), corr_down()],
  "Un general que se jubila", "A General Who Retires", "Ávila Camacho fue el último militar presidente y lo dejó en 1946. El manual sigue en la biblioteca: convocar, contar, irse.",
  "Ávila Camacho was the last soldier president, and he left in 1946. The manual is still in the library: call the vote, count it, leave.", ai=ahist(4), mutex=("A22",))
R("A27", pre="A22|A40|A26")
N("A41", "A28", "Habsburg", [POL, FOR], [stab(-0.03), pp(23), opin("AUS", "mdr_mex_rel_25"), infl("AUS", "MEX", 1.3), idea("mdr_mex_miramar")],
  "Una carta a Viena", "A Letter to Vienna", "La última vez salió mal: Querétaro, 1867, cinco balas. Una delegación viaja igual con un retrato de Maximiliano y un seguro de vida.",
  "It went badly last time: Querétaro, 1867, five bullets. A delegation sets out regardless, with a portrait of Maximilian and a life insurance policy.", ai=ahist(1), mutex=("A42",))
idea_def("mdr_mex_miramar", "legacy_of_the_revolution", {"stability_factor": -0.02, "foreign_influence_modifier": 0.05, "political_power_gain": 0.05},
         "Corte de Chapultepec", "Chapultepec Court", "Hay vals los jueves y república los demás días.", "There are waltzes on Thursdays and a republic on the other days.")
N("A42", "A28", "aztec_icon", [POL, STA], [stab(0.04), pp(-17), idea("mdr_mex_elected_emperor")],
  "Un emperador por votación", "An Emperor by Ballot", "Los mexicas elegían a su tlatoani en consejo. Se rescata la costumbre: veinte electores, un cargo vitalicio y ninguna reelección, por razones obvias.",
  "The Mexica chose their tlatoani in council. The custom is revived: twenty electors, a post for life and no re-election, for obvious reasons.", ai=ahist(1))
idea_def("mdr_mex_elected_emperor", "national_unity", {"stability_factor": 0.04, "political_power_gain": -0.03, "war_support_factor": 0.03},
         "Tlatoani electo", "Elected Tlatoani", "La corona es de plumas y está en Viena. Se usa una copia.", "The crown is made of feathers and is in Vienna. A copy is used.")
R("A29", pre="A41|A42")

shortcut("TX", "E62", "El aeropuerto", "The Airport")
shortcut("AY", "P19", "Ayotzinapa", "Ayotzinapa")

# ---- more forks that close again ----
R("P32", pre="P13|P57")
R("N28", pre="N20|N23")
R("O42", pre="O41|O17")
R("I23", pre="I22|I21")
R("S17", pre="S15|S14")
R("S33", pre="S31|S29")
R("M27", pre="M23|M33")
R("M34", pre="M30|M31")
R("B26", pre="B20|B18")
R("B27", pre="B26|B21")
R("U30", pre="U28|U29")
R("U37", pre="U36|U38")
R("E17", pre="E5|E4")
R("E32", pre="E30 & E31")
R("U39", pre="U38 & U26")
