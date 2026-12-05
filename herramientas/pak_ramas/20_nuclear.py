# Nuclear program and deterrence: the 1998 tests, A. Q. Khan, missiles, fissile material, civil reactors, treaties.
# Ties into the uranium system (mdr_uranium_mine) and the treaties of mdr_treaties.txt (1 NPT, 2 CTBT).
f("N1", [], "nuclear_bomb", [STA, MIL], [idea("mdr_pak_deterrent"), ws(0.05)],
  "El legado de Chagai", "The Chagai Legacy",
  "El 28 de mayo de 1998 Pakistán probó cinco bombas en respuesta a India. La disuasión es la base de la defensa nacional.",
  "On 28 May 1998 Pakistan tested five devices in answer to India. Deterrence is the base of national defence.", ai=40, cost=5)
f("N2", [["N1"]], "embargo", [DIP, ECO], [fx("mdr_pak_lift_1998_sanctions")],
  "Fin de las sanciones de 1998", "End of the 1998 Sanctions",
  "Tras el 11 de septiembre Washington levanta las sanciones por las pruebas nucleares y el FMI vuelve.",
  "After 11 September Washington lifts the sanctions over the nuclear tests and the IMF returns.", avail="date > 2001.9.20", ai=34)
f("N3", [["N1"]], "start_nuke_prog", [MIL, POL], [idea("mdr_pak_nca"), pp(23)],
  "Autoridad de Comando Nacional", "National Command Authority",
  "Febrero de 2000: un comité de civiles y generales decide el uso de las armas nucleares.",
  "February 2000: a committee of civilians and generals decides on the use of nuclear weapons.", avail="date > 2000.2.1", ai=32)
f("N4", [["N3"]], "nuclear_banned_1", [MIL], [exp(10), idea("mdr_pak_spd")],
  "División de Planes Estratégicos", "Strategic Plans Division",
  "Un estado mayor propio guarda, protege y mueve el arsenal, con 8.000 soldados de seguridad.",
  "A dedicated staff stores, protects and moves the arsenal, with 8,000 security troops.", ai=26)
f("N5", [["N1"]], "ahmadi_research", [RES, MIL], [tb("mdr_pak_krl", "nuclear_weapons"), flag("mdr_pak_krl")],
  "Laboratorios Khan Research", "Khan Research Laboratories",
  "Kahuta enriquece uranio con centrifugadoras. Su fundador, A. Q. Khan, es un héroe nacional.",
  "Kahuta enriches uranium with centrifuges. Its founder, A. Q. Khan, is a national hero.", ai=28)
f("N6A", [["N5"]], "circumvent_npt", [DIP], [idea("mdr_pak_khan_network"), money(0.07), thr(5)],
  "Mirar a otro lado", "Look the Other Way",
  "La red de Khan vende centrifugadoras a Irán, Libia y Corea del Norte: dinero y armas a cambio.",
  "Khan's network sells centrifuges to Iran, Libya and North Korea: money and arms in return.", mutex=("N6B",), ai=aim(3, (0, "date > 2003.12.1")))
f("N6B", [["N5"]], "abide_npt", [DIP, POL], [fx("mdr_pak_close_khan_network"), opin("USA", "mdr_pak_rel_25")],
  "Cerrar la red de Khan", "Close Khan's Network",
  "Febrero de 2004: Khan confiesa en televisión y queda bajo arresto domiciliario. Se cierra el mercado negro.",
  "February 2004: Khan confesses on television and is placed under house arrest. The black market is closed.",
  mutex=("N6A",), avail="date > 2004.2.1", ai=30)
f("N7", [["N6B"]], "nukes_under_usa", [MIL, DIP], [idea("mdr_pak_nuclear_security"), exp(10)],
  "Cultura de seguridad nuclear", "Nuclear Security Culture",
  "Cerrojos de acceso, dos personas por llave y revisiones de personal: el arsenal es seguro ante terroristas.",
  "Access locks, two-person rule and personnel reviews: the arsenal is safe from terrorists.", ai=22)
f("N8", [["N3"]], "guided_missile", [MIL, RES], [tb("mdr_pak_ghauri", "missiles"), build(SIND, "arms_factory")],
  "Misiles Ghauri y Shaheen", "Ghauri and Shaheen Missiles",
  "Los misiles de medio alcance, hechos con ayuda de Corea del Norte y China, llegan a todas las ciudades indias.",
  "Medium-range missiles, built with North Korean and Chinese help, reach every Indian city.", ai=28)
f("N9", [["N8"]], "indian_rocket", [MIL, RES], [tb("mdr_pak_shaheen2", "intercontinental_ballistic_missiles"), exp(10)],
  "El Shaheen-II", "The Shaheen-II",
  "Un misil de 1.500 km probado en 2004: toda India queda a su alcance.",
  "A 1,500 km missile tested in 2004: all of India within reach.", avail="date > 2004.3.1", ai=26)
f("N10", [["N8"]], "guided_missile2", [MIL, RES], [tb("mdr_pak_babur", "missiles"), idea("mdr_pak_cruise_missiles")],
  "Misiles de crucero Babur y Ra'ad", "Babur and Ra'ad Cruise Missiles",
  "Misiles de crucero terrestres desde 2005 y aire-tierra desde 2007: más difíciles de interceptar.",
  "Ground-launched cruise missiles from 2005 and air-launched ones from 2007: harder to intercept.", avail="date > 2005.8.1", ai=24)
f("N11", [["N9"]], "SIA_missiles", [MIL, RES], [tb("mdr_pak_ababeel", "intercontinental_ballistic_missiles", 0.5, 2)],
  "Ababeel y los cabezales múltiples", "Ababeel and Multiple Warheads",
  "En 2017 se prueba un misil con varios cabezales para burlar la defensa antimisiles india.",
  "In 2017 a multiple-warhead missile is tested to defeat Indian missile defence.", avail="date > 2017.1.1", ai=20)
f("N12", [["N10"]], "rosatom", [MIL, DIP], [idea("mdr_pak_tactical_nukes"), ws(0.03)],
  "El Nasr y las armas tácticas", "The Nasr and Tactical Weapons",
  "Un misil de 60 km con cabeza nuclear pequeña responde a la doctrina india de 'arranque en frío'.",
  "A 60 km missile with a small nuclear warhead answers India's 'Cold Start' doctrine.", mutex=("N13",), avail="date > 2011.4.1", ai=22)
f("N13", [["N10"]], "nuclear_banned_1", [MIL, DIP], [idea("mdr_pak_minimum_deterrence"), opin("USA", "mdr_pak_rel_15")],
  "Disuasión mínima creíble", "Credible Minimum Deterrence",
  "Pocas armas, sin uso temprano, y sin armas tácticas: la doctrina que Pakistán defendió hasta 2011.",
  "Few weapons, no early use and no tactical arms: the doctrine Pakistan defended until 2011.", mutex=("N12",), ai=8)
f("N14", [["N12"]], "generic_space", [MIL], [idea("mdr_pak_full_spectrum"), exp(10)],
  "Disuasión de espectro completo", "Full-Spectrum Deterrence",
  "Armas estratégicas, operativas y tácticas: una respuesta para cada escalón.",
  "Strategic, operational and tactical weapons: an answer for every rung of escalation.", avail="date > 2013.1.1", ai=20)
f("N15", [["N11", "N14"]], "attack_submarine" if False else "army_nuclear_boom", [MIL, NAV], [tb("mdr_pak_sub_launch", "submarines"), idea("mdr_pak_second_strike")],
  "Segundo ataque en el mar", "Second Strike at Sea",
  "El Babur-3, lanzado desde submarino en 2017, busca asegurar una respuesta tras un primer golpe.",
  "The Babur-3, submarine-launched in 2017, seeks to guarantee a reply after a first strike.", avail="date > 2017.1.1", ai=18)

# Fissile material
f("N16", [["N5"]], "uranium_processing", [IND, RES], [build(SPUN, "mdr_uranium_mine"), pp(13)],
  "Uranio en Dera Ghazi Khan", "Uranium at Dera Ghazi Khan",
  "Las minas de Baduanzai y Dera Ghazi Khan alimentan las centrifugadoras de Kahuta.",
  "The Baduanzai and Dera Ghazi Khan mines feed the Kahuta centrifuges.", ai=26)
f("N17", [["N16"]], "uranium_production", [IND, RES], [build(KPK, "mdr_uranium_mine"), money(-0.05)],
  "Una segunda mina en Bannu", "A Second Mine at Bannu",
  "Una mina en la Provincia de la Frontera reduce la dependencia de importaciones.",
  "A mine in the Frontier province cuts the dependence on imports.", ai=18)
f("N18", [["N5"]], "nuclear_rector", [IND, MIL], [idea("mdr_pak_khushab"), build(NPUN, "industrial_complex")],
  "Khushab: plutonio", "Khushab: Plutonium",
  "Un reactor de agua pesada produce plutonio para armas más chicas y ligeras.",
  "A heavy-water reactor makes plutonium for smaller, lighter weapons.", ai=22)
f("N19", [["N18"]], "nukes_in_production", [IND, MIL], [build(NPUN, "industrial_complex"), pp(11)],
  "Khushab II, III y IV", "Khushab II, III and IV",
  "Tres reactores nuevos entre 2010 y 2016 triplican la producción de plutonio.",
  "Three new reactors between 2010 and 2016 triple plutonium output.", avail="date > 2010.6.1", ai=20)
f("N20", [["N16"]], "nuclear_science", [RES], [tb("mdr_pak_enrichment", "nuclear_reactors"), pp(11)],
  "Enriquecimiento más eficiente", "More Efficient Enrichment",
  "Centrifugadoras de segunda generación hechas en casa.", "Second-generation centrifuges made at home.", ai=18)
f("N21", [["N19", "N20"]], "bombs3", [MIL], [ws(0.03), fx("mdr_pak_warhead_stock")],
  "Más ojivas", "More Warheads",
  "El arsenal pasa de unas 30 a más de 150 ojivas entre 2000 y 2020.",
  "The arsenal goes from about 30 to over 150 warheads between 2000 and 2020.", avail="date > 2015.1.1", ai=16)

# Civil nuclear
f("N22", [["N1"]], "nuclear_energy", [IND], [fx("mdr_pak_chashma_1"), build(NPUN, "industrial_complex")],
  "Chashma-1", "Chashma-1",
  "Una central china de 300 MW entra en servicio en el año 2000.", "A Chinese 300 MW plant enters service in 2000.", ai=30)
f("N23", [["N22"]], "nuclear_energy", [IND], [build(NPUN, "industrial_complex"), pp(11)],
  "Chashma-2 y la cooperación con China", "Chashma-2 and Cooperation with China",
  "Una segunda unidad desde 2011 y dos más después: China es el proveedor nuclear.",
  "A second unit from 2011 and two more later: China is the nuclear supplier.", avail="date > 2011.1.1", ai=24)
f("N24", [["N23"]], "tokamak_reactor", [IND, RES], [build(SIND, "industrial_complex"), tb("mdr_pak_hualong", "nuclear_reactors")],
  "Karachi K-2 y K-3", "Karachi K-2 and K-3",
  "Dos reactores Hualong One de 1.100 MW cada uno, los primeros de ese diseño en el exterior.",
  "Two Hualong One reactors of 1,100 MW each, the first of that design abroad.", avail="date > 2015.1.1", ai=20)
f("N25", [["N22"]], "diplomatic_treaty", [DIP], [fx("mdr_pak_nsg_bid"), opin("CHI", "mdr_pak_rel_15")],
  "Pedir entrar al Grupo de Proveedores Nucleares", "Apply to the Nuclear Suppliers Group",
  "En 2016 Pakistán pide un trato igual al de India, y China apoya la solicitud.",
  "In 2016 Pakistan asks for the same treatment India got, and China backs the bid.", avail="date > 2016.5.1", ai=14)
f("N26", [["N22"]], "bombay_university", [RES, STA], [stab(0.02), tidea("mdr_pak_isotopes", 1825)],
  "Isótopos para la medicina", "Isotopes for Medicine",
  "Hospitales de la Comisión de Energía Atómica tratan a un millón de enfermos de cáncer al año.",
  "Atomic Energy Commission hospitals treat a million cancer patients a year.", ai=14)
f("N27", [["N22"]], "energoatom", [IND], [idea("mdr_pak_nuclear_workforce"), tb("mdr_pak_reactor_training", "nuclear_reactors")],
  "Ingenieros nucleares", "Nuclear Engineers",
  "El Instituto de Ciencias de la Ingeniería de Pakistán forma físicos y operadores.",
  "The Pakistan Institute of Engineering and Applied Sciences trains physicists and operators.", ai=14)

# Treaties and tests
f("N28", [["N1"]], "refuse_treaty", [DIP], [flag("mdr_pak_outside_npt"), opin("RAJ", "mdr_pak_rel_neg_15")],
  "Fuera del TNP", "Outside the NPT",
  "Pakistán no firmará el TNP mientras India no lo haga: un trato igual para los dos.",
  "Pakistan will not sign the NPT while India does not: equal treatment for both.", mutex=("N29",), ai=26)
f("N29", [["N1"]], "accept_treaty", [DIP], [treaty(1), opin("USA", "mdr_pak_rel_25"), pp(-23)],
  "Entrar al TNP como no nuclear", "Join the NPT as a Non-Nuclear State",
  "Una renuncia a las armas: inaceptable para el ejército, hoy imposible para casi todos.",
  "A renunciation of weapons: unacceptable to the army, today impossible for nearly all.", mutex=("N28",), ai=aim(0.4, NOAI))
f("N30", [["N28"]], "treaty", [DIP], [flag("mdr_pak_test_moratorium"), opin("USA", "mdr_pak_rel_15"), pp(11)],
  "Moratoria unilateral de pruebas", "Unilateral Test Moratorium",
  "Pakistán promete no probar mientras India no pruebe: el compromiso de 1998 se sostiene.",
  "Pakistan promises not to test as long as India does not: the 1998 pledge holds.", mutex=("N31", "N32"), ai=24)
f("N31", [["N28"]], "treaty3", [DIP], [treaty(2), opin("USA", "mdr_pak_rel_25"), stab(0.02)],
  "Firmar el CTBT", "Sign the CTBT",
  "Pakistán firma el tratado de prohibición de pruebas si India lo firma primero.",
  "Pakistan signs the test-ban treaty if India signs first.", mutex=("N30", "N32"), avail="has_country_flag = mdr_pak_outside_npt", ai=aim(1.7, NOAI))
f("N32", [["N28"]], "nuclear_explosion_1", [DIP, MIL], [fx("mdr_pak_nuclear_test")],
  "Reanudar las pruebas", "Resume Testing",
  "Una nueva prueba para validar diseños más pequeños. El mundo castiga.",
  "A new test to validate smaller designs. The world punishes.", mutex=("N30", "N31"), ai=aim(1.2, NOAI))
f("N33", [["N30", "N31"]], "refuse_treaty2", [DIP], [fx("mdr_pak_fmct_veto"), pp(13)],
  "Vetar el tratado de material fisible", "Veto the Fissile Material Treaty",
  "Pakistán bloquea en Ginebra un tratado que congele su producción mientras India ya tiene reservas.",
  "Pakistan blocks in Geneva a treaty that would freeze its production while India already has stocks.", ai=16)
f("N34", [["N3"]], "treaty2", [DIP], [opin("RAJ", "mdr_pak_rel_15"), pp(11)],
  "Declaración de Lahore y la línea directa", "Lahore Declaration and the Hotline",
  "Los dos países se avisan de errores nucleares y mantienen una línea directa de cancilleres.",
  "The two countries warn each other of nuclear accidents and keep a foreign-ministers' hotline.", ai=22)
f("N35", [["N34"]], "diplomatic_treaty", [DIP], [opin("RAJ", "mdr_pak_rel_15"), stab(0.02)],
  "Aviso de pruebas de misiles", "Missile Test Notification",
  "Desde octubre de 2005 los dos países se avisan antes de lanzar misiles balísticos.",
  "Since October 2005 the two countries warn each other before ballistic missile launches.", avail="date > 2005.10.1", ai=18)
f("N36", [["N34"]], "examine_foreign_science", [DIP], [pp(11), flag("mdr_pak_list_exchange")],
  "Intercambio anual de listas nucleares", "Annual Exchange of Nuclear Lists",
  "Cada 1 de enero se intercambian las listas de instalaciones nucleares, desde 1992.",
  "Every 1 January the lists of nuclear installations are exchanged, as since 1992.", ai=14)

# Space program
f("N37", [["N8"]], "radar", [RES, ECO], [tb("mdr_pak_suparco", "satellites"), pp(13)],
  "SUPARCO", "SUPARCO",
  "La comisión espacial lanza satélites desde 1990, ahora con ayuda china.",
  "The space commission has launched satellites since 1990, now with Chinese help.", ai=20)
f("N38", [["N37"]], "generic_space", [RES], [tb("mdr_pak_prss", "space"), idea("mdr_pak_eo_satellites")],
  "Satélites de observación", "Earth-Observation Satellites",
  "PRSS-1 y PakSat-MM1 vigilan fronteras y cosechas desde plataformas lanzadas en China.",
  "PRSS-1 and PakSat-MM1 watch borders and harvests from platforms launched in China.", avail="date > 2011.8.1", ai=18)
f("N39", [["N38"]], "international_space_station", [RES, DIP], [opin("CHI", "mdr_pak_rel_15"), pp(11)],
  "Un astronauta pakistaní en China", "A Pakistani Astronaut in China",
  "Pekín ofrece a Pakistán el primer astronauta extranjero en su estación espacial.",
  "Beijing offers Pakistan the first foreign astronaut on its space station.", avail="date > 2025.1.1", ai=14)
f("N40", [["N15", "N21"]], "focus_generic_nuclear_development", [STA, MIL], [stab(0.05), ws(0.05)],
  "Potencia nuclear reconocida", "Recognised Nuclear Power",
  "Un cuarto de siglo después de Chagai, la disuasión es aceptada hasta por sus críticos.",
  "A quarter of a century after Chagai, deterrence is accepted even by its critics.", avail="date > 2022.1.1", ai=12)
f("N41", [["N7"]], "natanz_nuclear_facility", [MIL, DIP], [fx("mdr_pak_ctr_center"), opin("USA", "mdr_pak_rel_15")],
  "Centro de Excelencia en Seguridad Nuclear", "Nuclear Security Centre of Excellence",
  "Un centro de Islamabad forma inspectores y custodios de varios países.",
  "An Islamabad centre trains inspectors and custodians from several countries.", avail="date > 2014.1.1", ai=12)
f("N42", [["N14"]], "bombs", [MIL], [ws(0.03), exp(15)],
  "Ejercicio de la fuerza estratégica", "Strategic Force Exercise",
  "Ensayos periódicos de movilización del arsenal con fuerzas convencionales.",
  "Regular drills mobilising the arsenal alongside conventional forces.", ai=14)

# ---- spirits ----
idea_def("mdr_pak_deterrent", "nuclear_power_def", {"war_support_factor": 0.05, "stability_factor": 0.03, "army_defence_factor": 0.04},
         "Disuasión nuclear", "Nuclear Deterrence", "El miedo a una escalada protege las fronteras y consolida el apoyo a las fuerzas armadas.", "Fear of escalation protects the borders and cements support for the armed forces.")
idea_def("mdr_pak_sanctions_1998", "embargo" if False else "generic_diplomatic_pressure", {"stability_factor": -0.03, "receiving_investment_cost_modifier": 0.09, "productivity_growth_modifier": -0.007},
         "Sanciones de 1998", "1998 Sanctions", "Washington frena créditos y ventas por las pruebas.", "Washington halts credits and sales over the tests.")
idea_def("mdr_pak_nca", "generic_military_government", {"political_power_gain": 0.04, "stability_factor": 0.02},
         "Autoridad de Comando Nacional", "National Command Authority", "Civiles y militares comparten el control del arsenal.", "Civilians and the military share control of the arsenal.")
idea_def("mdr_pak_spd", "nuclear_power", {"army_defence_factor": 0.03, "army_org_factor": 0.02},
         "División de Planes Estratégicos", "Strategic Plans Division", "Un estado mayor propio protege las armas.", "A dedicated staff protects the weapons.")
idea_def("mdr_pak_khan_network", "generic_corruption", {"tax_gain_multiplier_modifier": 0.03, "receiving_investment_cost_modifier": 0.06},
         "La red de Khan", "The Khan Network", "Un mercado negro de centrifugadoras trae dinero y mala fama.", "A black market in centrifuges brings money and a bad name.")
idea_def("mdr_pak_nuclear_security", "nuclear_power_def", {"stability_factor": 0.02, "receiving_investment_cost_modifier": -0.05},
         "Seguridad nuclear", "Nuclear Security", "Controles estrictos tranquilizan a los aliados.", "Strict controls reassure the allies.")
idea_def("mdr_pak_cruise_missiles", "generic_military_industry", {"army_attack_factor": 0.03, "army_org_factor": 0.02},
         "Misiles de crucero", "Cruise Missiles", "Un arsenal difícil de interceptar.", "An arsenal hard to intercept.")
idea_def("mdr_pak_tactical_nukes", "nuclear_power", {"war_support_factor": 0.04, "army_defence_factor": 0.05, "stability_factor": -0.02},
         "Armas tácticas", "Tactical Weapons", "Si India cruza la frontera, la respuesta puede ser nuclear: el riesgo sube.", "If India crosses the border the answer may be nuclear: the risk rises.")
idea_def("mdr_pak_minimum_deterrence", "non_nuclear_power", {"stability_factor": 0.03, "receiving_investment_cost_modifier": -0.05},
         "Disuasión mínima", "Minimum Deterrence", "Pocas armas y un discurso responsable.", "Few weapons and a responsible speech.")
idea_def("mdr_pak_full_spectrum", "nuclear_power", {"army_defence_factor": 0.05, "army_attack_factor": 0.02},
         "Espectro completo", "Full Spectrum", "Una respuesta nuclear para cada nivel de escalada.", "A nuclear answer for every level of escalation.")
idea_def("mdr_pak_second_strike", "nuclear_power_def", {"war_support_factor": 0.03, "stability_factor": 0.03},
         "Capacidad de segundo ataque", "Second-Strike Capability", "Un arsenal que sobrevive a un primer golpe.", "An arsenal that survives a first strike.")
idea_def("mdr_pak_khushab", "nuclear_energy", {"research_speed_factor": 0.03, "army_attack_factor": 0.01},
         "Plutonio de Khushab", "Khushab Plutonium", "Ojivas más chicas y más baratas.", "Smaller and cheaper warheads.")
idea_def("mdr_pak_isotopes", "nuclear_energy", {"stability_factor": 0.02, "productivity_growth_modifier": 0.004},
         "Medicina nuclear", "Nuclear Medicine", "Los isótopos mejoran la salud pública.", "Isotopes improve public health.")
idea_def("mdr_pak_nuclear_workforce", "nuclear_energy", {"research_speed_factor": 0.04},
         "Ingenieros nucleares", "Nuclear Engineers", "Una generación de físicos formados en casa.", "A generation of physicists trained at home.")
idea_def("mdr_pak_eo_satellites", "generic_intelligence_agency", {"army_org_factor": 0.02, "research_speed_factor": 0.02},
         "Satélites de observación", "Earth-Observation Satellites", "Imágenes propias de la frontera y los cultivos.", "Own images of the border and crops.")
