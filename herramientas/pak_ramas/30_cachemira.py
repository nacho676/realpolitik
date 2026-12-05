# Kashmir and India: Agra, Parakram, the composite dialogue, Mumbai, Balakot, Article 370, Sindoor and the Indus waters;
# plus ahistorical war paths that the AI cannot take before 2030.
f("K1", [], "focus_RAJ_the_pakistan_movement", [DIP, STA], [idea("mdr_pak_kashmir_standoff"), ws(0.05)],
  "La cuestión de Cachemira", "The Kashmir Question",
  "Después de Kargil, la Línea de Control sigue en tensión. Es la base de la política exterior desde 1947.",
  "After Kargil the Line of Control stays tense. It has been the base of foreign policy since 1947.", ai=40, cost=5)
f("K2A", [["K1"]], "align_to_india", [DIP], [opin("RAJ", "mdr_pak_rel_15"), pp(23), idea("mdr_pak_composite_dialogue")],
  "Diálogo compuesto", "Composite Dialogue",
  "Ocho temas en la mesa: Cachemira, Siachen, Sir Creek, agua, comercio, drogas, terrorismo y paz.",
  "Eight issues on the table: Kashmir, Siachen, Sir Creek, water, trade, drugs, terrorism and peace.", mutex=("K2B",), ai=28)
f("K2B", [["K1"]], "attack_india", [DIP, MIL], [ws(0.07), opin("RAJ", "mdr_pak_rel_neg_15"), idea("mdr_pak_proxy_war")],
  "Línea dura", "The Hard Line",
  "La tesis del ejército: la presión armada obliga a India a negociar. Se apoya a los grupos de Cachemira.",
  "The army's thesis: armed pressure forces India to negotiate. The Kashmir groups are backed.", mutex=("K2A",), ai=6)
f("K3", [["K1"]], "Generic_Soldiers_Defense" if False else "border_war", [MIL, DIP], [ev("mdr_pak.5")],
  "La cumbre de Agra y el pulso de 2002", "The Agra Summit and the 2002 Standoff",
  "En julio de 2001 Musharraf y Vajpayee hablan sin acuerdo. Cinco meses después, el ataque al Parlamento indio lleva a un millón de soldados a la frontera.",
  "In July 2001 Musharraf and Vajpayee talk without a deal. Five months later, the attack on India's Parliament sends a million soldiers to the border.", avail="date > 2001.12.14", ai=34)
f("K4", [["K3"]], "treaty", [DIP, STA], [opin("RAJ", "mdr_pak_rel_15"), stab(0.04), tidea("mdr_pak_ceasefire", 1825)],
  "El cese al fuego de 2003", "The 2003 Ceasefire",
  "Noviembre de 2003: las armas callan en la Línea de Control tras 14 años de disparos.",
  "November 2003: the guns fall silent on the Line of Control after 14 years of shelling.", avail="date > 2003.11.25", ai=32)
f("K5", [["K4"]], "ISR_peace_for_iran", [DIP], [opin("RAJ", "mdr_pak_rel_25"), pp(29)],
  "Diálogo de 2004", "The 2004 Dialogue",
  "Enero de 2004: Musharraf y Vajpayee acuerdan en Islamabad retomar el diálogo; el territorio de Pakistán no se usará para terrorismo.",
  "January 2004: Musharraf and Vajpayee agree in Islamabad to resume talks; Pakistan's territory will not be used for terrorism.", avail="date > 2004.1.6", ai=28)
f("K6", [["K5"]], "Generic_Train", [DIP, ECO], [build(AJK, "infrastructure"), opin("RAJ", "mdr_pak_rel_15")],
  "El autobús Srinagar–Muzaffarabad", "The Srinagar–Muzaffarabad Bus",
  "Abril de 2005: por primera vez en 60 años cruza gente la Línea de Control.",
  "April 2005: for the first time in 60 years people cross the Line of Control.", avail="date > 2005.4.7", ai=24)
f("K7", [["K5"]], "diplomatic_treaty", [DIP, POL], [pp(29), stab(0.03), idea("mdr_pak_four_point")],
  "La fórmula de cuatro puntos", "The Four-Point Formula",
  "Musharraf ofrece fronteras sin cambios, desmilitarización, autogobierno y gestión conjunta, a cambio de olvidar el plebiscito.",
  "Musharraf offers unchanged borders, demilitarisation, self-rule and joint management in exchange for dropping the plebiscite.", avail="date > 2006.12.1", ai=22)
f("K8", [["K6"]], "Trade_with_the_east", [DIP, ECO], [money(0.07), opin("RAJ", "mdr_pak_rel_15")],
  "Comercio a través de la Línea de Control", "Trade across the Line of Control",
  "Octubre de 2008: camiones cruzan la línea con productos locales de ambos lados.",
  "October 2008: trucks cross the line with local products from both sides.", avail="date > 2008.10.21", ai=18)
f("K9", [["K5"]], "counter", [DIP, MLAW], [ev("mdr_pak.6")],
  "Bombay, 26 de noviembre", "Mumbai, 26 November",
  "Diez atacantes de Lashkar-e-Taiba matan a 166 personas en Bombay. India congela el diálogo. ¿Cómo responde Islamabad?",
  "Ten Lashkar-e-Taiba gunmen kill 166 people in Mumbai. India freezes the dialogue. How does Islamabad respond?", avail="date > 2008.11.26", ai=36)
f("K10", [["K9"]], "ExpandTrade", [DIP, ECO], [fx("mdr_pak_mfn_india")],
  "Nación más favorecida para India", "Most Favoured Nation for India",
  "Noviembre de 2011: el gobierno aprueba dar a India el trato comercial más favorable, aunque los generales lo frenan.",
  "November 2011: the government approves giving India most-favoured-nation trade status, though the generals hold it back.", avail="date > 2011.11.1", ai=14)
f("K11", [["K9"]], "Generic_Major_City", [DIP], [opin("RAJ", "mdr_pak_rel_25"), pp(17)],
  "Modi en Lahore", "Modi in Lahore",
  "El 25 de diciembre de 2015 el primer ministro indio aterriza sin aviso en Lahore, para el cumpleaños de Sharif.",
  "On 25 December 2015 the Indian prime minister lands unannounced in Lahore for Sharif's birthday.", avail="date > 2015.12.25", ai=20)
f("K12", [["K11"]], "border_conflict_bunker", [DIP, MIL], [ws(0.04), opin("RAJ", "mdr_pak_rel_neg_15"), exp(10)],
  "Pathankot, Uri y los 'ataques quirúrgicos'", "Pathankot, Uri and the 'Surgical Strikes'",
  "Dos ataques a bases indias y un cruce de la línea en septiembre de 2016 acaban con el deshielo.",
  "Two attacks on Indian bases and a crossing of the line in September 2016 end the thaw.", avail="date > 2016.9.18", ai=24)
f("K13", [["K12"]], "attack_pakistan2" if False else "bombingiran", [MIL, AIR], [exp(15), ws(0.05), idea("mdr_pak_swift_retort")],
  "Balakot y 'Respuesta Rápida'", "Balakot and 'Swift Retort'",
  "Febrero de 2019: tras el bombardeo indio, la fuerza aérea derriba dos aviones y captura a un piloto.",
  "February 2019: after the Indian air raid, the air force shoots down two aircraft and captures a pilot.", avail="date > 2019.2.26", ai=24)
f("K14", [["K12"]], "Generic_Redraw_Borders", [DIP], [pp(29), flag("mdr_pak_art370"), opin("RAJ", "mdr_pak_rel_neg_25")],
  "El artículo 370", "Article 370",
  "Agosto de 2019: India anula el estatuto especial de Cachemira. Pakistán rebaja relaciones, expulsa al embajador y lleva el caso a la ONU.",
  "August 2019: India revokes Kashmir's special status. Pakistan downgrades relations, expels the ambassador and takes the case to the UN.", avail="date > 2019.8.5", ai=26)
f("K15", [["K13", "K14"]], "accept_treaty", [DIP, STA], [stab(0.03), opin("RAJ", "mdr_pak_rel_15"), tidea("mdr_pak_ceasefire", 1095)],
  "El cese al fuego de febrero de 2021", "The February 2021 Ceasefire",
  "Los directores de operaciones militares renuevan el acuerdo de 2003 en la Línea de Control.",
  "The directors-general of military operations renew the 2003 deal on the Line of Control.", avail="date > 2021.2.25", ai=22)
f("K16", [["K15"]], "attack_india", [MIL, AIR], [exp(25), ws(0.07), idea("mdr_pak_bunyan_marsoos")],
  "Operación Bunyan-um-Marsoos", "Operation Bunyan-um-Marsoos",
  "Mayo de 2025: tras el ataque de Pahalgam y los bombardeos indios, cuatro días de misiles y drones terminan con un alto el fuego mediado.",
  "May 2025: after the Pahalgam attack and the Indian strikes, four days of missiles and drones end in a mediated ceasefire.", avail="date > 2025.5.7", ai=26)
f("K17", [["K14"]], "economic_water_supply" if False else "Dutch_Watermanagement", [DIP, ECO], [fx("mdr_pak_indus_suspension")],
  "El Tratado de las Aguas del Indo", "The Indus Waters Treaty",
  "Abril de 2025: India suspende el tratado de 1960. Pakistán dice que cortar el agua es un acto de guerra.",
  "April 2025: India suspends the 1960 treaty. Pakistan says cutting the water is an act of war.", avail="date > 2025.4.23", ai=24)

# Soft power and Pakistani Kashmir
f("K20", [["K1"]], "ARM_peace_policy", [DIP], [pp(17), tidea("mdr_pak_hurriyat", 1825)],
  "La Conferencia Hurriyat", "The Hurriyat Conference",
  "Un frente político de separatistas cachemires, con voz en Islamabad.",
  "A political front of Kashmiri separatists, with a voice in Islamabad.", ai=18)
f("K21", [["K20"]], "Focus_Liberationist", [DIP], [pp(19), opin("TUR", "mdr_pak_rel_15"), opin("SAU", "mdr_pak_rel_15")],
  "Resolución 47 y autodeterminación", "Resolution 47 and Self-Determination",
  "Cada año Pakistán recuerda la resolución de la ONU de 1948 que prometía un plebiscito.",
  "Every year Pakistan recalls the 1948 UN resolution that promised a plebiscite.", ai=16)
f("K22", [["K21"]], "Generic_Liberation", [DIP], [fx("mdr_pak_oic_contact"), pp(13)],
  "Grupo de Contacto en la OCI", "OIC Contact Group",
  "La Organización de Cooperación Islámica trata el asunto cachemir en cada cumbre.",
  "The Organisation of Islamic Cooperation takes up the Kashmir issue at every summit.", ai=14)
f("K23", [["K1"]], "Mountain_Top_Mining", [ECO, STA], [build(AJK, "infrastructure"), fx("mdr_pak_ajk_reconstruction")],
  "Reconstrucción de Cachemira libre", "Rebuilding Azad Kashmir",
  "Después del terremoto de octubre de 2005, una autoridad especial reconstruye Muzaffarabad y Balakot.",
  "After the October 2005 earthquake a special authority rebuilds Muzaffarabad and Balakot.", avail="date > 2005.10.15", ai=30)
f("K24", [["K23"]], "focus_generic_improve_the_administration", [POL, INT], [stab(0.03), pp(19), fx("mdr_pak_gb_empowerment")],
  "El estatuto de Gilgit-Baltistán", "The Gilgit-Baltistan Status",
  "La orden de 2009 le da gobierno propio, primer ministro y asamblea, sin ser provincia.",
  "The 2009 order gives it self-government, a chief minister and an assembly, without being a province.", avail="date > 2009.8.29", ai=22)
f("K25", [["K24"]], "Generic_Railroads", [ECO], [build(GB, "infrastructure"), money(0.05)],
  "La carretera del Karakórum", "The Karakoram Highway",
  "La autopista a China se ensancha y se vuelve ruta comercial de todo el año.",
  "The highway to China is widened and becomes a year-round trade route.", avail="date > 2010.1.1", ai=22)
f("K26", [["K24"]], "Generic_Hammer_Star", [ECO, STA], [build(AJK, "industrial_complex"), tidea("mdr_pak_neelum_jhelum", 3650)],
  "Represas de Neelum–Jhelum", "Neelum–Jhelum Dams",
  "Una gran central hidroeléctrica sobre el río que India también quiere usar.",
  "A big hydropower plant on the river India also wants to use.", avail="date > 2008.6.1", ai=20)
f("K27", [["K26"]], "Generic_Cotton_Farming" if False else "tokamak_reactor", [ECO], [build(AJK, "industrial_complex"), pp(11)],
  "Turismo y energía en Cachemira libre", "Tourism and Energy in Azad Kashmir",
  "Valles, lagos y centrales atraen visitantes y dinero.", "Valleys, lakes and plants attract visitors and money.", ai=14)
f("K28", [["K1"]], "focus_RAJ_mountain_guns", [MIL], [exp(15), build(GB, "bunker") if False else idea("mdr_pak_siachen")],
  "Siachen: el glaciar más alto", "Siachen: the Highest Glacier",
  "Soldados a más de 6.000 metros: el conflicto armado más alto del mundo desde 1984.",
  "Soldiers above 6,000 metres: the world's highest armed conflict since 1984.", ai=20)
f("K29", [["K28"]], "Generic_Transport_Helicopter", [MIL, ARM], [exp(10), tidea("mdr_pak_high_altitude", 1825)],
  "Brigadas de gran altura", "High-Altitude Brigades",
  "Equipos y entrenamiento para combatir a 5.000 metros.", "Equipment and training for fighting at 5,000 metres.", ai=16)

# Normalisation and trade
f("K30", [["K5"]], "focus_RAJ_a_policy_of_silence", [DIP, ECO], [opin("RAJ", "mdr_pak_rel_15"), money(0.05)],
  "Visas y cruces fronterizos", "Visas and Border Crossings",
  "El tren Samjhauta, el cruce de Wagah-Attari y las visas para peregrinos y comerciantes.",
  "The Samjhauta train, the Wagah–Attari crossing and visas for pilgrims and traders.", ai=18)
f("K31", [["K30"]], "Generic_Sports_Competition" if False else "focus_RAJ_a_policy_of_silence", [DIP, STA], [stab(0.03), pp(11)],
  "Diplomacia del cricket", "Cricket Diplomacy",
  "Los partidos en Mohali (2011) y las giras de los dos países acercan a las multitudes.",
  "Matches at Mohali (2011) and tours between the two countries bring the crowds closer.", ai=12)
f("K32", [["K10"]], "Trade_with_the_east", [ECO, DIP], [money(0.09), idea("mdr_pak_india_trade")],
  "Comercio bilateral con India", "Bilateral Trade with India",
  "Cemento, textiles y fármacos pasan la frontera: el comercio se vuelve un seguro de paz.",
  "Cement, textiles and drugs cross the border: trade becomes insurance for peace.", ai=12)
f("K33", [["K15"]], "anti_war_with_big_gun", [DIP], [opin("RAJ", "mdr_pak_rel_25"), pp(23)],
  "Un pacto de no agresión", "A No-War Pact",
  "Un acuerdo escrito de no ser el primero en usar la fuerza, con arbitraje de un tercero.",
  "A written pledge not to be first to use force, with third-party arbitration.", avail="date > 2022.1.1", ai=aim(8, NOAI))
f("K34", [["K33"]], "Generic_Liberatian_Socialism" if False else "focus_DEN_national_unity", [DIP, STA], [stab(0.05), pp(37), idea("mdr_pak_indo_pak_peace")],
  "Paz con India", "Peace with India",
  "Veinticinco años de crisis terminan en un tratado: la frontera se abre y los gastos de defensa bajan.",
  "Twenty-five years of crises end in a treaty: the border opens and defence spending falls.", ai=aim(6, NOAI))

# Ahistorical: war with India. A human can take it; the AI cannot before 2030.
f("K40", [["K2B", "K12"]], "attack_india", [MIL, DIP], [ws(0.07), pp(-23), flag("mdr_pak_war_plan")],
  "Plan de guerra contra India", "War Plan against India",
  "El estado mayor prepara una ofensiva por Punjab y Cachemira, aprovechando la sorpresa.",
  "The general staff prepares an offensive through Punjab and Kashmir, banking on surprise.", ai=aim(0.6, NOAI))
f("K41", [["K40"]], "Generic_Soldiers_Defense", [MIL], [fx("mdr_pak_mobilize"), man(30000)],
  "Movilización general", "General Mobilisation",
  "Reservas, camiones y trenes se dirigen al este.", "Reserves, trucks and trains head east.", ai=aim(0.6, NOAI))
f("K42", [["K41"]], "Claim_Budjak", [DIP, MIL], [claim(KASHMIR_IN), wargoal(KASHMIR_IN)],
  "Reclamar Jammu y Cachemira", "Claim Jammu and Kashmir",
  "El valle completo debe unirse a Pakistán.", "The whole valley must join Pakistan.", ai=aim(0.6, NOAI))
f("K43", [["K42"]], "annex_country", [MIL], [exp(30), fx("mdr_pak_kashmir_offensive")],
  "La ofensiva de Cachemira", "The Kashmir Offensive",
  "Un golpe veloz para cortar la carretera de Srinagar antes de que India reaccione.",
  "A swift thrust to cut the Srinagar road before India reacts.", avail="has_war = yes", ai=aim(0.6, NOAI))
f("K44", [["K43"]], "focus_AFG_integrate_tajik_and_uzbek_republics", [POL], [flag("mdr_pak_integrate_kashmir")],
  "Integrar Cachemira", "Integrate Kashmir",
  "Los estados cachemires que controlemos se vuelven núcleo con dos años de estabilidad.",
  "Kashmiri states we control become cores after two stable years.", ai=aim(0.6, NOAI))
f("K45", [["K44"]], "focus_RAJ_the_legacy_of_babur", [STA, DIP], [stab(0.05), ws(0.05), idea("mdr_pak_kashmir_won")],
  "La victoria de Cachemira", "The Kashmir Victory",
  "Medio siglo después, el valle es parte del país.", "Half a century later, the valley is part of the country.", ai=aim(0.6, NOAI))
f("K46", [["K40"]], "focus_RAJ_the_other_solution", [DIP, MIL], [fx("mdr_pak_nuclear_signal"), ws(0.03)],
  "Señal nuclear", "Nuclear Signalling",
  "Mensajes y ejercicios que recuerdan que el arsenal existe, para frenar a India antes de empezar.",
  "Messages and drills that recall the arsenal exists, to give India pause before it starts.", ai=aim(0.6, NOAI))
f("K47", [["K13"]], "army_pzrk1", [MIL], [idea("mdr_pak_air_defence"), exp(10)],
  "Defensa aérea integrada", "Integrated Air Defence",
  "Radares y misiles chinos para evitar sorpresas aéreas.", "Chinese radars and missiles to avoid air surprises.", ai=18)
f("K48", [["K16"]], "drone2", [MIL], [tb("mdr_pak_drones", "air_drones", 0.5, 2), exp(10)],
  "Drones y municiones merodeadoras", "Drones and Loitering Munitions",
  "Después de 2025, los drones llegan a cada brigada de la frontera.",
  "After 2025, drones reach every brigade on the border.", ai=22)

# ---- spirits ----
idea_def("mdr_pak_kashmir_standoff", "generic_military_junta" if False else "army_of_aggression", {"war_support_factor": 0.05, "tax_gain_multiplier_modifier": -0.02, "army_defence_factor": 0.03},
         "Cachemira en disputa", "Kashmir Dispute", "Un conflicto sin resolver que pesa en el presupuesto y la política.", "An unresolved conflict that weighs on the budget and politics.")
idea_def("mdr_pak_composite_dialogue", "generic_diplomatic_pressure", {"stability_factor": 0.03, "political_power_factor": 0.04},
         "Diálogo compuesto", "Composite Dialogue", "Ocho mesas de trabajo con India.", "Eight working tables with India.")
idea_def("mdr_pak_proxy_war", "jihadi_fighters" if False else "foreign_jihadis", {"war_support_factor": 0.06, "receiving_investment_cost_modifier": 0.07, "stability_factor": -0.02},
         "Guerra por delegación", "Proxy War", "El apoyo a los grupos armados atrae sanciones y mala prensa.", "Support for armed groups draws sanctions and bad press.")
idea_def("mdr_pak_ceasefire", "generic_civil_support", {"stability_factor": 0.03, "army_org_factor": 0.02},
         "Cese el fuego", "Ceasefire", "Menos disparos en la Línea de Control, más campesinos en sus campos.", "Fewer shots on the Line of Control, more farmers in their fields.")
idea_def("mdr_pak_four_point", "modern_reformist", {"political_power_factor": 0.05, "stability_factor": 0.02},
         "Fórmula de cuatro puntos", "Four-Point Formula", "Una salida de compromiso que nadie firma.", "A compromise way out that nobody signs.")
idea_def("mdr_pak_swift_retort", "generic_military_industry", {"army_org_factor": 0.04, "war_support_factor": 0.03},
         "Respuesta Rápida", "Swift Retort", "La fuerza aérea sale con prestigio.", "The air force comes out with prestige.")
idea_def("mdr_pak_bunyan_marsoos", "army_strengthened", {"army_attack_factor": 0.03, "army_org_factor": 0.04, "war_support_factor": 0.05},
         "Bunyan-um-Marsoos", "Bunyan-um-Marsoos", "El ejército se siente probado y respaldado.", "The army feels tested and backed.")
idea_def("mdr_pak_hurriyat", "generic_civil_support", {"political_power_gain": 0.04},
         "Frente político de Cachemira", "Kashmiri Political Front", "Voz política para los separatistas.", "A political voice for the separatists.")
idea_def("mdr_pak_neelum_jhelum", "generic_military_industry" if False else "nuclear_energy", {"productivity_growth_modifier": 0.006, "stability_factor": 0.01},
         "Neelum–Jhelum", "Neelum–Jhelum", "Electricidad barata desde las montañas.", "Cheap electricity from the mountains.")
idea_def("mdr_pak_siachen", "army_good_officer", {"army_defence_factor": 0.03, "experience_gain_army": 0.04},
         "Siachen", "Siachen", "Un frente de gran altura que forma soldados duros.", "A high-altitude front that forges hard soldiers.")
idea_def("mdr_pak_high_altitude", "army_good_officer", {"army_speed_factor": 0.03, "army_org_factor": 0.02},
         "Brigadas de gran altura", "High-Altitude Brigades", "Unidades hechas para las montañas.", "Units built for the mountains.")
idea_def("mdr_pak_india_trade", "generic_political_reform", {"productivity_growth_modifier": 0.008, "tax_gain_multiplier_modifier": 0.02},
         "Comercio con India", "India Trade", "Más socios, más empleos.", "More partners, more jobs.")
idea_def("mdr_pak_indo_pak_peace", "generic_civil_support", {"stability_factor": 0.07, "productivity_growth_modifier": 0.008, "war_support_factor": -0.05},
         "Paz con India", "Peace with India", "La paz da un dividendo, pero baja el espíritu bélico.", "Peace pays a dividend, but it cools the war spirit.")
idea_def("mdr_pak_kashmir_won", "generic_civil_support", {"stability_factor": 0.05, "war_support_factor": 0.05},
         "Cachemira unida", "Kashmir United", "Un sueño de 80 años cumplido.", "An 80-year dream fulfilled.")
idea_def("mdr_pak_air_defence", "army_antiair" if False else "generic_military_industry", {"army_defence_factor": 0.03, "army_org_factor": 0.02},
         "Defensa aérea integrada", "Integrated Air Defence", "Radares y misiles en red.", "Networked radars and missiles.")
