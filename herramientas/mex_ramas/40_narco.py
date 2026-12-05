# Narco and security branch: cartels, the 2006 drug war, Merida, the National Guard, fentanyl, and two ahistorical endings.
# Uses Millennium Dawn's cartel system (strength_of_cartels, cartel_political_influence) through cartel().
# Runs inside make_mexico.py.

# ---- spirits ----
idea_def("mdr_mex_cartel_era", "cartels", {"stability_factor": -0.01, "political_power_gain": -0.02},
         "La era de los cárteles", "The Cartel Era", "Sinaloa, el Golfo y Juárez controlan las rutas hacia el norte.", "Sinaloa, the Gulf and Juárez control the routes north.")
idea_def("mdr_mex_drug_war", "narcos", {"stability_factor": -0.03, "army_morale_factor": 0.03},
         "La guerra contra el narco", "The War on Drugs", "El ejército en las calles de Michoacán, Tamaulipas y Chihuahua.", "The army on the streets of Michoacán, Tamaulipas and Chihuahua.")
idea_def("mdr_mex_merida", "USA_USAID", {"stability_factor": 0.01, "political_power_gain": 0.02},
         "Iniciativa Mérida", "Mérida Initiative", "Helicópteros, escáneres y entrenamiento de Estados Unidos.", "Helicopters, scanners and training from the United States.")
idea_def("mdr_mex_federal_police", "police_02", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Policía Federal", "Federal Police", "Una policía nacional con 35.000 elementos y control de confianza.", "A national police force of 35,000 with vetting.")
idea_def("mdr_mex_kingpin_strategy", "police_02", {"stability_factor": 0.01},
         "Estrategia contra los capos", "Kingpin Strategy", "Caen los líderes y los cárteles se dividen en docenas de grupos.", "The leaders fall and the cartels split into dozens of groups.")
idea_def("mdr_mex_autodefensas", "revolutionary_army", {"stability_factor": -0.02, "army_morale_factor": 0.02},
         "Autodefensas de Michoacán", "Michoacán Self-Defence Groups", "Vecinos armados contra los Caballeros Templarios.", "Armed neighbours against the Knights Templar.")
idea_def("mdr_mex_national_guard", "MEX_The_Mexican_army_idea", {"stability_factor": 0.03, "army_org_factor": 0.02},
         "Guardia Nacional", "National Guard", "Un cuerpo de seguridad de más de 100.000 elementos, bajo mando militar.", "A security body of over 100,000 under military command.")
idea_def("mdr_mex_hugs", "generic_protest", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Abrazos, no balazos", "Hugs, Not Bullets", "Atacar las causas sociales y no confrontar a los capos.", "Tackle social causes and avoid confronting the capos.")
idea_def("mdr_mex_fentanyl", "drug_trade_afg", {"stability_factor": -0.02, "tax_gain_multiplier_modifier": -0.01},
         "La crisis del fentanilo", "The Fentanyl Crisis", "Laboratorios de Sinaloa surten a un mercado que mata a cien mil estadounidenses al año.", "Sinaloa labs supply a market that kills a hundred thousand Americans a year.")
idea_def("mdr_mex_cannabis", "narcos", {"tax_gain_multiplier_modifier": 0.01, "stability_factor": 0.01},
         "Cannabis regulado", "Regulated Cannabis", "La Suprema Corte tumba la prohibición del uso personal.", "The Supreme Court strikes down the ban on personal use.")
idea_def("mdr_mex_border_posts", "migration_close_borders", {"stability_factor": 0.01, "army_org_factor": 0.01},
         "Controles internos", "Internal Checkpoints", "Retenes militares y policiales en las carreteras de la frontera.", "Military and police checkpoints on border highways.")
idea_def("mdr_mex_anti_money", "international_bankers", {"corruption_cost_factor": -0.04, "tax_gain_multiplier_modifier": 0.01},
         "Unidad de Inteligencia Financiera", "Financial Intelligence Unit", "Congelar cuentas de lavadores y de políticos coludidos.", "Freeze the accounts of launderers and of complicit politicians.")
idea_def("mdr_mex_prisons", "police_03", {"stability_factor": 0.02},
         "Penales federales de máxima seguridad", "Federal Maximum-Security Prisons", "El Altiplano y Puente Grande tienen celdas, cámaras y menos fugas.", "Altiplano and Puente Grande have cells, cameras and fewer escapes.")
idea_def("mdr_mex_intel", "police_03", {"army_org_factor": 0.01, "stability_factor": 0.01},
         "Centro de Investigación y Seguridad Nacional", "National Security Investigation Centre", "Inteligencia propia contra los cárteles.", "Own intelligence against the cartels.")
idea_def("mdr_mex_narco_state", "narcos", {"tax_gain_multiplier_modifier": 0.03, "political_power_gain": 0.04, "corruption_cost_factor": 0.10, "stability_factor": -0.03},
         "Estado narco", "Narco-State", "Los cárteles pagan campañas, jueces y gobernadores.", "The cartels pay for campaigns, judges and governors.")
idea_def("mdr_mex_cartel_pact", "cartels", {"stability_factor": 0.04, "political_power_gain": 0.02, "corruption_cost_factor": 0.06},
         "Pacto con los cárteles", "Pact with the Cartels", "Hay paz en las calles a cambio de dejar hacer.", "There is peace in the streets in exchange for letting things be.")
idea_def("mdr_mex_total_war_cartels", "revolutionary_army", {"army_morale_factor": 0.05, "stability_factor": -0.04, "war_support_factor": 0.04},
         "Guerra total contra el crimen", "Total War on Crime", "Las fuerzas armadas con carta blanca contra los grupos criminales.", "The armed forces have carte blanche against criminal groups.")
idea_def("mdr_mex_victory_cartels", "narcos", {"stability_factor": 0.05, "political_power_gain": 0.03},
         "El fin de los cárteles", "The End of the Cartels", "Los grandes grupos criminales ya no mandan en ningún estado.", "The big criminal groups no longer rule any state.")
idea_def("mdr_mex_missing", "generic_protest", {"stability_factor": -0.02},
         "Las desapariciones", "The Disappeared", "Más de cien mil personas desaparecidas, y madres que las buscan con picos y palas.", "Over a hundred thousand missing, and mothers searching for them with picks and shovels.")
idea_def("mdr_mex_rights_commission", "democracy", {"stability_factor": 0.02, "political_power_gain": 0.01},
         "Comisión Nacional de los Derechos Humanos", "National Human Rights Commission", "Un organismo que señala abusos de policías y soldados.", "A body that points out abuses by police and soldiers.")
idea_def("mdr_mex_extradition", "USA_USAID", {"political_power_gain": 0.02, "stability_factor": -0.01},
         "Extradiciones a Estados Unidos", "Extraditions to the United States", "Decenas de capos entregados a tribunales estadounidenses.", "Dozens of capos handed to American courts.")
idea_def("mdr_mex_community_police", "revolutionary_army", {"stability_factor": 0.02},
         "Policías comunitarias", "Community Police", "Guerrero y Oaxaca reconocen a sus propias policías indígenas.", "Guerrero and Oaxaca recognise their own indigenous police.")

# ---- trunk ----
f("N1", [], 5, "MEX_Erradicate_the_cartels", [INT], [idea("mdr_mex_cartel_era"), cartel(0, 0)],
  "La era de los cárteles", "The Cartel Era", "En 2000 Tijuana, Juárez, el Golfo y Sinaloa se reparten el negocio. El sistema político los deja trabajar.",
  "In 2000 Tijuana, Juárez, the Gulf and Sinaloa split the business. The political system lets them work.", ai=40)
f("N2", [["N1"]], 10, "MEX_Reform_police_training", [INT], [idea("mdr_mex_prisons"), cartel(-2, 0)],
  "Máxima seguridad: El Altiplano", "Maximum Security: El Altiplano", "Se construye una prisión federal de alta seguridad tras la fuga de El Chapo en 2001.",
  "A high-security federal prison is built after El Chapo's 2001 escape.", avail="date > 2001.3.1", ai=35)
f("N3", [["N2"]], 10, "Generic_Policeman", [INT], [idea("mdr_mex_federal_police"), pp(19)],
  "Agencia Federal de Investigación", "Federal Investigation Agency", "Se crea la AFI en 2001 para reemplazar a la policía judicial.",
  "The AFI is created in 2001 to replace the judicial police.", avail="date > 2001.11.1", ai=35)
f("N4", [["N3"]], 10, "MEX_Infiltrate_the_government", [INT, COR], [cartel(2, 3), corr_up()],
  "La infiltración de los cárteles", "Cartel Infiltration", "Los Zetas, antiguos soldados de élite, ofrecen servicios a los cárteles del Golfo.",
  "The Zetas, former elite soldiers, offer services to the Gulf cartel.", avail="date > 2002.1.1", ai=35)
f("N5", [["N4"]], 10, "Generic_Execute_Dissidents02", [INT], [cartel(3, 2), stab(-0.03)],
  "Ciudad Juárez y Nuevo Laredo", "Ciudad Juárez and Nuevo Laredo", "Las plazas fronterizas se vuelven campo de batalla entre cárteles.",
  "Border cities become battlefields between cartels.", avail="date > 2005.1.1", ai=35)
f("N6", [["N5"]], 15, "MEX_Cartel_terrorism", [INT, MIL], [ev(7, 3), idea("mdr_mex_drug_war"), exp(15), cartel(-3, 0)],
  "Operativo Conjunto Michoacán", "Joint Operation Michoacán", "Diciembre de 2006: Calderón manda 6.500 soldados a su estado natal. Empieza la guerra.",
  "December 2006: Calderón sends 6,500 soldiers to his home state. The war begins.", avail="date > 2006.12.1", ai=60)
f("N7", [["N6"]], 10, "align_to_nato", [INT, DIP], [ev(8, 3), idea("mdr_mex_merida"), opin("USA", "mdr_mex_rel_25"), exp(10)],
  "Iniciativa Mérida", "Mérida Initiative", "Estados Unidos aprueba 1.400 millones de dólares en equipos y entrenamiento.",
  "The United States approves 1.4 billion dollars in equipment and training.", avail="date > 2008.6.1", ai=60)
f("N8", [["N6"]], 10, "MEX_Reform_police_training", [INT], [idea("mdr_mex_kingpin_strategy"), cartel(-4, -2)],
  "Detener a los capos", "Take Down the Capos", "Decenas de líderes caen, pero los cárteles se dividen y se vuelven más violentos.",
  "Dozens of leaders fall, but the cartels split and become more violent.", avail="date > 2008.1.1", ai=50)
f("N9", [["N8"]], 10, "MEX_Support_the_cartels", [INT], [cartel(3, 0), stab(-0.04)],
  "La fractura de los Zetas", "The Zetas Split", "En 2010 los Zetas rompen con el cártel del Golfo y la violencia se multiplica.",
  "In 2010 the Zetas break with the Gulf cartel and violence multiplies.", avail="date > 2010.1.1", ai=50)
f("N10", [["N9"]], 10, "general_strike", [INT, STA], [idea("mdr_mex_missing"), stab(-0.03), pp(-13)],
  "San Fernando y las desapariciones", "San Fernando and the Disappeared", "72 migrantes asesinados y fosas clandestinas en 2010 y 2011.",
  "72 migrants murdered and clandestine graves in 2010 and 2011.", avail="date > 2010.8.1", ai=45)
f("N11", [["N10"]], 10, "MEX_Social_investments", [INT, STA], [ev(10, 3), idea("mdr_mex_rights_commission"), stab(0.02)],
  "Movimiento por la Paz", "Movement for Peace", "Javier Sicilia marcha por la paz y los familiares exigen cambios.",
  "Javier Sicilia marches for peace and families demand change.", avail="date > 2011.4.1", ai=40)
f("N12", [["N8"]], 10, "MEX_Defend_the_constitution", [INT, POL], [idea("mdr_mex_anti_money"), corr_down()],
  "Ley antilavado de 2012", "The 2012 Anti-Laundering Law", "Mayor control a los bancos y a las operaciones en efectivo.",
  "Tighter control of banks and cash operations.", avail="date > 2012.7.1", ai=40)
f("N13", [["N11", "N7"]], 10, "MEX_Allign_the_government", [INT, POL], [stab(0.02), pp(23)],
  "Mando único y policías estatales", "Single Command and State Police", "Calderón propone que las policías municipales pasen a mando estatal.",
  "Calderón proposes that municipal police move under state command.", avail="date > 2010.10.1", ai=30)
f("N14", [["N9"]], 10, "MEX_Erradicate_the_cartels", [INT], [cartel(-5, -3), stab(0.02)],
  "Caída de El Chapo, 2014", "El Chapo Falls, 2014", "El capo más buscado cae en Mazatlán, se fuga en 2015 y es recapturado en 2016.",
  "The most wanted capo falls in Mazatlán, escapes in 2015 and is recaptured in 2016.", avail="date > 2014.2.1", ai=50)
f("N15", [["N14"]], 10, "diplomatic_treaty", [INT, DIP], [idea("mdr_mex_extradition"), opin("USA", "mdr_mex_rel_15")],
  "Extradición de Guzmán, 2017", "Guzmán Extradited, 2017", "El Chapo viaja a Nueva York y los cárteles se fragmentan más.",
  "El Chapo travels to New York and the cartels fragment further.", avail="date > 2017.1.1", ai=50)
f("N16", [["N9"]], 10, "MEX_Support_the_carteles_unidos", [INT], [cartel(4, 1)],
  "El auge del CJNG", "The Rise of the CJNG", "El Cártel Jalisco Nueva Generación se expande de Jalisco a media república.",
  "The Jalisco New Generation Cartel expands from Jalisco across half the republic.", avail="date > 2012.1.1", ai=50)
f("N17", [["N16"]], 10, "peasant_rebellion", [INT], [idea("mdr_mex_autodefensas"), cartel(-2, 0)],
  "Autodefensas de Michoacán, 2013", "Michoacán Self-Defence Groups, 2013", "Los agricultores se arman contra los Caballeros Templarios.",
  "Farmers arm themselves against the Knights Templar.", avail="date > 2013.2.1", ai=45)
f("N18", [["N17"]], 10, "MEX_Reform_police_training", [INT, STA], [idea("mdr_mex_community_police"), stab(0.02)],
  "Policías comunitarias", "Community Police", "Guerrero y Michoacán reconocen a policías locales con reglas y registro.",
  "Guerrero and Michoacán recognise local police with rules and registries.", ai=25)

# ---- National Guard and the 2018+ era ----
f("N19", [["N15", "P23"]], 10, "Generic_Soldiers_Defense", [INT, MIL], [ev(13, 3), idea("mdr_mex_hugs"), stab(0.03)],
  "Abrazos, no balazos", "Hugs, Not Bullets", "El nuevo gobierno promete atender las causas y no los síntomas del crimen.",
  "The new government promises to address causes, not symptoms of crime.", avail="date > 2018.12.1", ai=aim(40, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("N20", [["N19"]], 15, "MEX_The_Mexican_army", [INT, MIL], [idea("mdr_mex_national_guard"), man(30000)],
  "Guardia Nacional", "National Guard", "Un cuerpo de más de cien mil elementos: se crea en 2019 y pasa a mando militar en 2022.",
  "A body of over a hundred thousand: created in 2019 and moved under military command in 2022.", avail="date > 2019.3.1", ai=aim(45, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("N21", [["N20"]], 10, "MEX_Cartel_terrorism", [INT], [cartel(3, 1), stab(-0.03)],
  "El Culiacanazo", "The Culiacanazo", "Octubre de 2019: tras detener a Ovidio Guzmán, el gobierno lo libera ante la violencia en Culiacán.",
  "October 2019: after arresting Ovidio Guzmán, the government releases him in the face of violence in Culiacán.", avail="date > 2019.10.1", ai=40)
f("N22", [["N21"]], 10, "MEX_A_narco_state", [INT, POL], [cartel(2, 3), corr_up()],
  "Narcopolítica", "Narco-Politics", "Aumentan los asesinatos de candidatos y el control criminal de las campañas.",
  "Killings of candidates and criminal control of campaigns increase.", avail="date > 2021.1.1", ai=40)
f("N23", [["N20"]], 10, "MEX_The_Mexican_army", [INT, MIL], [pp(23), exp(15)],
  "Militarización de la seguridad", "Militarisation of Security", "El Ejército construye aeropuertos, trenes y aduanas, además de cuidar calles.",
  "The Army builds airports, trains and customs offices, besides patrolling streets.", avail="date > 2020.1.1", ai=aim(40, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("N24", [["N16"]], 10, "Drug_Fueled", [INT, DIP], [idea("mdr_mex_fentanyl"), cartel(2, 0)],
  "La crisis del fentanilo", "The Fentanyl Crisis", "Los laboratorios de Sinaloa fabrican fentanilo con precursores de China. Washington presiona.",
  "Sinaloa labs make fentanyl with precursors from China. Washington presses.", avail="date > 2018.1.1", ai=45)
f("N25", [["N24"]], 10, "MEX_Reform_police_training", [INT, DIP], [cartel(-4, -2), opin("USA", "mdr_mex_rel_15")],
  "Plan contra el fentanilo", "Plan Against Fentanyl", "Decomisos de precursores, laboratorios cerrados y cooperación con Estados Unidos.",
  "Seizures of precursors, closed labs and cooperation with the United States.", avail="date > 2023.1.1", ai=50)
f("N26", [["N24"]], 10, "MEX_Allow_money_laundering_companies", [INT, DIP], [cartel(-2, -2), pp(-17)],
  "Cártel como terrorista, 2025", "Cartels as Terrorists, 2025", "Washington designa a los principales cárteles como organizaciones terroristas.",
  "Washington designates the main cartels as terrorist organisations.", avail="date > 2025.1.1", ai=45)
f("N27", [["N25", "N26"]], 10, "MEX_Allign_the_government", [INT, DIP], [pp(23), opin("USA", "mdr_mex_rel_15"), cartel(-4, -2)],
  "Entrega de capos a Estados Unidos", "Handing Capos to the United States", "Traslados masivos de reos a cortes norteamericanas.",
  "Mass transfers of prisoners to American courts.", avail="date > 2025.1.1", ai=45)
f("N28", [["N20"]], 10, "MEX_Reform_police_training", [INT], [idea("mdr_mex_intel"), pp(19)],
  "Inteligencia contra el crimen", "Intelligence Against Crime", "Un centro de análisis conjunto entre Ejército, Marina y Guardia Nacional.",
  "A joint analysis centre across Army, Navy and National Guard.", ai=35)
f("N29", [["N28"]], 10, "Generic_Policeman", [INT, STA], [stab(0.03), cartel(-3, -1)],
  "Fuerza de reacción contra extorsión", "Anti-Extortion Reaction Force", "Unidades especiales para negocios y transportistas bajo extorsión.",
  "Special units for businesses and truckers under extortion.", ai=35)

# ---- reforms ----
f("N30", [["N2"]], 10, "MEX_Purge_corrupt_judges", [INT, COR], [corr_down(), cartel(-2, -2)],
  "Depuración de policías", "Police Purge", "Pruebas de confianza: miles de policías son destituidos.",
  "Vetting tests: thousands of police officers are dismissed.", ai=30)
f("N31", [["N30"]], 10, "Generic_Policeman", [INT], [pp(19), stab(0.02)],
  "Policía de proximidad", "Community-Oriented Policing", "Policías con barrio, con nombre y con rostro.",
  "Police with a neighbourhood, a name and a face.", avail="date > 2012.1.1", ai=25)
f("N32", [["N30"]], 10, "judiciary_reform", [INT, POL], [stab(0.02), pp(13)],
  "Fiscalía General de la República", "Attorney General's Office", "En 2018 la procuraduría se vuelve fiscalía autónoma.",
  "In 2018 the prosecutor's office becomes an autonomous fiscalía.", avail="date > 2014.2.1", ai=30)
f("N33", [["N32"]], 10, "MEX_War_on_corruption", [INT, COR], [corr_down(), cartel(-3, -3)],
  "Caso García Luna", "The García Luna Case", "El jefe de la policía federal es condenado en Nueva York por proteger a Sinaloa.",
  "The head of the federal police is convicted in New York of protecting Sinaloa.", avail="date > 2023.1.1", ai=30)
f("N34", [["N11"]], 10, "Generic_Public_Works", [INT, STA], [pp(13), stab(0.02)],
  "Búsqueda de personas desaparecidas", "Search for Missing Persons", "Ley general, comisión nacional de búsqueda y un registro de fosas.",
  "A general law, a national search commission and a registry of graves.", avail="date > 2017.1.1", ai=30)
f("N35", [["N34"]], 10, "MEX_Social_investments", [INT, STA], [stab(0.03)],
  "Centros de identificación forense", "Forensic Identification Centres", "Miles de cuerpos sin nombre esperan en morgues y en camiones refrigerados.",
  "Thousands of unnamed bodies wait in morgues and refrigerated trucks.", ai=25)
f("N36", [["N19"]], 10, "focus_generic_education", [INT, STA], [stab(0.03), money(-0.05)],
  "Jóvenes en lugar de pistoleros", "Youth Instead of Gunmen", "Becas y empleo en las colonias más violentas.",
  "Scholarships and jobs in the most violent neighbourhoods.", ai=aim(30, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("N37", [["N36"]], 10, "focus_generic_childcare", [INT, STA], [stab(0.02), pp(13)],
  "Prevención del delito", "Crime Prevention", "Programas contra las adicciones y la deserción escolar.",
  "Programmes against addictions and school dropout.", ai=25)
f("N38", [["N36"]], 10, "legalize_all_drugs", [INT, POL], [idea("mdr_mex_cannabis")],
  "Cannabis y la Corte", "Cannabis and the Court", "La Suprema Corte declara inconstitucional la prohibición del uso personal.",
  "The Supreme Court rules the ban on personal use unconstitutional.", avail="date > 2018.11.1", ai=30)
f("N39", [["N33", "N29"]], 15, "MEX_Erradicate_the_cartels", [INT, STA], [stab(0.05), cartel(-6, -5)],
  "Ofensiva contra la corrupción policial", "Offensive Against Police Corruption", "Se desmantelan las redes que protegían al crimen desde adentro.",
  "The networks that protected crime from within are dismantled.", ai=30)

# ---- ahistorical endings (the AI cannot take these before 2030) ----
f("N40A", [["N39"]], 15, "MEX_Destroy_the_carteles_unidos", [INT, MIL], [idea("mdr_mex_total_war_cartels"), cartel(-10, -5), ws(0.05)],
  "Guerra total contra los cárteles", "Total War on the Cartels", "Las fuerzas armadas con carta blanca. Costará mucho, y habrá abusos.",
  "The armed forces get carte blanche. It will cost a great deal, and there will be abuses.", mutex=("N40B", "N40C"), ai=ahist(8))
f("N41A", [["N40A"]], 15, "MEX_The_black_flag", [INT, MIL], [cartel(-12, -8), pp(-23), stab(-0.02)],
  "Operación Aniquilar", "Operation Annihilate", "Ofensivas simultáneas en Sinaloa, Michoacán, Jalisco y Tamaulipas.",
  "Simultaneous offensives in Sinaloa, Michoacán, Jalisco and Tamaulipas.", ai=ahist(6))
f("N42A", [["N41A"]], 15, "MEX_Erradicate_the_cartels", [INT, STA], [idea("mdr_mex_victory_cartels"), cartel(-20, -15), stab(0.05)],
  "El fin de los cárteles", "The End of the Cartels", "Los grandes grupos ya no mandan en ningún estado.",
  "The big groups no longer rule any state.", ai=ahist(6))
f("N40B", [["N39"]], 15, "MEX_Corruption_deal", [INT, POL], [idea("mdr_mex_cartel_pact"), cartel(5, 8), stab(0.04)],
  "Pacto con los cárteles", "Pact with the Cartels", "Paz en las calles a cambio de no estorbar su negocio.",
  "Peace in the streets in exchange for staying out of their business.", mutex=("N40A", "N40C"), ai=ahist(5))
f("N41B", [["N40B"]], 10, "MEX_Allow_money_laundering_companies", [INT, ECO], [money(0.15), corr_up()],
  "Lavado de dinero tolerado", "Tolerated Money Laundering", "Los bancos y las constructoras aceptan dinero sin preguntar.",
  "Banks and construction firms accept money without asking.", ai=ahist(5))
f("N42B", [["N41B"]], 15, "MEX_A_narco_state", [INT, POL], [idea("mdr_mex_narco_state"), cartel(8, 10)],
  "El Estado narco", "The Narco-State", "Los cárteles financian campañas, jueces y gobernadores.",
  "The cartels fund campaigns, judges and governors.", ai=ahist(5))
f("N40C", [["N39"]], 15, "Generic_Intelligence_Gathering", [INT, DIP], [cartel(-3, -2), opin("USA", "mdr_mex_rel_25"), pp(37)],
  "Cooperación total con Washington", "Full Cooperation with Washington", "Agentes y drones estadounidenses operan en suelo mexicano con permiso.",
  "American agents and drones operate on Mexican soil with permission.", mutex=("N40A", "N40B"), ai=ahist(6))
f("N41C", [["N40C"]], 10, "Drones", [INT, MIL], [cartel(-8, -4), exp(10)],
  "Drones sobre Sinaloa", "Drones Over Sinaloa", "Vigilancia y ataques de precisión contra laboratorios y pistas clandestinas.",
  "Surveillance and precision strikes against labs and clandestine airstrips.", ai=ahist(6))
