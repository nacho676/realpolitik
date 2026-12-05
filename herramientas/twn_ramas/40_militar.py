# Armed forces: reform, conscription, indigenous industry, the "porcupine" doctrine and whole-of-society resilience.

idea_def("mdr_twn_defense_law", "democracy", {"stability_factor": 0.02, "army_org_factor": 0.02},
         "Ley de Defensa Nacional", "National Defense Law", "El control civil de las fuerzas armadas queda por escrito (2000).", "Civilian control of the armed forces is written into law (2000).")
idea_def("mdr_twn_streamlined_army", "defense_industry", {"army_org_factor": 0.03, "conscription_factor": -0.02},
         "Ejército reducido", "Streamlined Army", "De 450.000 a unos 215.000 soldados, con más equipo por soldado.", "From 450,000 down to about 215,000 soldiers, with more kit per soldier.")
idea_def("mdr_twn_volunteer_force", "drafted_women", {"army_org_factor": 0.02, "conscription_factor": -0.04, "experience_gain_army_factor": 0.03},
         "Ejército voluntario", "All-Volunteer Force", "Los reclutas hacen solo cuatro meses y faltan voluntarios.", "Conscripts serve just four months and volunteers are short.")
idea_def("mdr_twn_one_year_service", "war_support_boost", {"conscription_factor": 0.07, "army_org_factor": 0.02, "stability_factor": -0.01},
         "Servicio de un año", "One-Year Service", "Desde enero de 2024 los reclutas vuelven a hacer doce meses.", "From January 2024 conscripts serve twelve months again.")
idea_def("mdr_twn_han_kuang", "armor2", {"army_org_factor": 0.03, "experience_gain_army_factor": 0.03},
         "Ejercicios Han Kuang", "Han Kuang Exercises", "Maniobras anuales con fuego real y la sociedad civil dentro.", "Annual drills with live fire and civil society inside.")
idea_def("mdr_twn_indigenous_subs", "defense_industry", {"experience_gain_navy_factor": 0.04, "industrial_capacity_dockyard": 0.02},
         "Submarinos propios", "Indigenous Submarines", "El Hai Kun, botado en 2023, empieza una serie construida en Kaohsiung.", "The Hai Kun, launched in 2023, begins a series built in Kaohsiung.")
idea_def("mdr_twn_odc", "war_support_boost", {"army_defence_factor": 0.05, "army_org_factor": 0.02},
         "Concepto de defensa integral", "Overall Defense Concept", "Una defensa asimétrica: minas, misiles y drones en vez de blindados.", "An asymmetric defence: mines, missiles and drones instead of armour.")
idea_def("mdr_twn_ncsist", "research_bonus", {"research_speed_factor": 0.02, "production_factory_efficiency_gain_factor": 0.02},
         "Instituto Chung-Shan", "Chung-Shan Institute", "Misiles Hsiung Feng y Tien Kung, y el cerebro de la industria militar.", "Hsiung Feng and Tien Kung missiles, and the brain of the defence industry.", )
idea_def("mdr_twn_resilience", "defense_industry", {"stability_factor": 0.02, "war_support_factor": 0.03, "consumer_goods_factor": 0.01},
         "Comité de resiliencia", "Whole-of-Society Resilience", "Refugios, reservas y simulacros que incluyen a toda la ciudadanía.", "Shelters, stockpiles and drills that include every citizen.")
idea_def("mdr_twn_mobilization_agency", "war_support_boost", {"conscription_factor": 0.03, "land_reinforce_rate": 0.02},
         "Agencia de movilización", "All-Out Defense Mobilization Agency", "Reservistas, empresas y alcaldes bajo un solo mando (2022).", "Reservists, firms and mayors under one command (2022).")
idea_def("mdr_twn_drone_team", "air_research", {"air_attack_factor": 0.02, "army_attack_factor": 0.02, "research_speed_factor": 0.02},
         "Equipo nacional de drones", "National Drone Team", "Decenas de empresas fabrican drones pequeños para el mar y la tierra.", "Dozens of firms build small drones for sea and land.")
idea_def("mdr_twn_military_justice", "freedom", {"stability_factor": 0.02, "army_org_factor": -0.01},
         "Justicia militar civil", "Civilian Military Justice", "Los delitos en tiempo de paz pasan a los tribunales civiles (2013).", "Peacetime offences move to civilian courts (2013).")

f("M1", [], 5, "TAI_forces", [MIL, MLAW], [idea("mdr_twn_defense_law"), exp(10), pp(17)],
  "La Ley de Defensa Nacional", "The National Defense Law",
  "En 2000 se crea un Ministerio de Defensa civil con jefe de gabinete separado.",
  "In 2000 a civilian Defense Ministry is created with a separate chief of general staff.", ai=35)
f("M2", [["M1"]], 10, "Generic_Command_Power", [MIL, MLAW], [idea("mdr_twn_streamlined_army"), exp(10)],
  "Reducir las fuerzas armadas", "Streamlining the Armed Forces",
  "Los planes Jingshih, Jinshi y Jingtsui bajan el ejército de 450.000 a unos 215.000.",
  "The Jingshih, Jinshi and Jingtsui plans cut the army from 450,000 to about 215,000.", avail="date > 2003.1.1", ai=25)
f("M3", [["M2"]], 10, "conscription", [MIL, MLAW], [idea("mdr_twn_volunteer_force"), man(-11)],
  "Un ejército voluntario", "An All-Volunteer Force",
  "Se promete pasar a soldados voluntarios; el servicio se reduce a cuatro meses en 2013.",
  "A shift to volunteer soldiers is promised; service falls to four months in 2013.", avail="date > 2008.5.1", ai=aim(20, (1.6, BLUE)))
f("M4", [["M3"]], 10, "conscription", [MIL, MLAW], [swap("mdr_twn_volunteer_force", "mdr_twn_one_year_service"), man(29000)],
  "Servicio de un año", "One-Year Service",
  "Ante la presión china y los voluntarios que faltan, el servicio vuelve a doce meses desde 2024.",
  "Facing Chinese pressure and missing volunteers, service returns to twelve months from 2024.",
  avail="date > 2022.12.1 has_idea = mdr_twn_volunteer_force", ai=30)
f("M5", [["M1"]], 10, "Generic_Infantry_Training", [MIL], [idea("mdr_twn_han_kuang"), exp(15)],
  "Los ejercicios Han Kuang", "The Han Kuang Exercises",
  "Maniobras anuales desde 1984: fuego real, reservistas y defensa civil.", "Annual drills since 1984: live fire, reservists and civil defence.", ai=30)
f("M6", [["M2"]], 10, "NATO_squad_doctrine", [MIL, MLAW], [exp(10), pp(11)],
  "Revisión cuadrienal de defensa", "Quadrennial Defense Review",
  "Desde 2009 el Ministerio publica un plan a cuatro años a la manera del Pentágono.",
  "From 2009 the ministry publishes a four-year plan in the Pentagon manner.", avail="date > 2009.3.1", ai=20)
f("M7", [["M6"]], 10, "Generic_Policeman", [MIL, INT], [idea("mdr_twn_military_justice"), stab(0.02)],
  "Reforma de la justicia militar", "Military Justice Reform",
  "La muerte del soldado Hung Chung-chiu en 2013 lleva los casos de paz a los tribunales civiles.",
  "Conscript Hung Chung-chiu's death in 2013 moves peacetime cases to civilian courts.", avail="date > 2013.8.1", ai=18)
f("M8", [["M6"]], 10, "Generic_Female_Commander", [MIL, STA], [man(7000), stab(0.01)],
  "Más mujeres en las fuerzas armadas", "More Women in the Armed Forces",
  "Las mujeres llegan a más del 14% del personal y a puestos de mando.", "Women reach over 14% of personnel and command posts.", avail="date > 2010.1.1", ai=15)
f("M9", [["M6"]], 10, "Generic_Loadsamoney", [MIL, EXP], [money(0.05), man(5000)],
  "Pensiones militares", "Military Pension Reform",
  "En 2018 se recortan los beneficios de los retirados para pagar equipo y personal activo.",
  "In 2018 retiree benefits are trimmed to pay for equipment and active personnel.", avail="date > 2018.1.1", ai=aim(15, (1.4, GREEN)))
f("M10", [["M1"]], 10, "focus_generic_industrial_experts", [MIL, RES], [idea("mdr_twn_ncsist"), tech("CAT_missiles", 0.15)],
  "El Instituto Chung-Shan", "Chung-Shan Institute",
  "Misiles Hsiung Feng, Tien Kung y Yun Feng salen de su centro de Taoyuan.",
  "Hsiung Feng, Tien Kung and Yun Feng missiles come from its Taoyuan centre.", ai=30)
f("M11", [["M10"]], 10, "guided_missile", [MIL, AIR], [tech("CAT_missiles", 0.15), aexp(10)],
  "Hsiung Feng III", "Hsiung Feng III",
  "Un misil antibuque supersónico que desde 2007 desafía a la flota china.", "A supersonic anti-ship missile that from 2007 challenges the Chinese fleet.", avail="date > 2007.1.1", ai=25)
f("M12", [["M10"]], 10, "guided_missile2", [MIL], [tech("CAT_surface_to_air_missiles", 0.15), build(TPE, "anti_air_building")],
  "Tien Kung III", "Sky Bow III",
  "El sistema antiaéreo propio de largo alcance, desplegado desde 2006.", "The home-made long-range air defence system, deployed from 2006.", avail="date > 2006.1.1", ai=25)
f("M13", [["M10"]], 10, "guided_missile", [MIL, ARM], [tech("CAT_missiles", 0.15), exp(10)],
  "Yun Feng y Hsiung Feng IIE", "Yun Feng and Hsiung Feng IIE",
  "Misiles de crucero para atacar los puertos y misiles de la costa china.", "Cruise missiles that can strike Chinese ports and coastal sites.", avail="date > 2008.1.1", ai=22)
f("M14", [["M10"]], 10, "Jet_Fighters", [MIL, AIR], [tech("CAT_aircraft", 0.15), aexp(10)],
  "El caza IDF y el T-5 Brave Eagle", "The IDF Fighter and T-5 Brave Eagle",
  "Un caza ligero de los años 90 y un entrenador avanzado que vuela en 2020.", "A light fighter from the 1990s and an advanced trainer that flew in 2020.", avail="date > 2005.1.1", ai=22)
f("M15", [["M5"]], 10, "Generic_Submarine2", [MIL, NAV], [idea("mdr_twn_indigenous_subs"), nexp(20), build(KHH, "dockyard")],
  "El submarino Hai Kun", "The Hai Kun Submarine",
  "Programa iniciado en 2016 y lanzado en septiembre de 2023, construido en Kaohsiung por CSBC.",
  "A programme begun in 2016 and launched in September 2023, built at Kaohsiung by CSBC.", avail="date > 2016.1.1", ai=aim(25, (1.4, GREEN)))
f("M16", [["M5"]], 10, "Generic_CIWS", [MIL, NAV], [nexp(10), tech("CAT_surface_ships", 0.15)],
  "Corbetas Tuo Chiang", "Tuo Chiang Corvettes",
  "Catamaranes lanzamisiles de 2014, con producción en serie desde 2021.", "Catamaran missile boats from 2014, in series production from 2021.", avail="date > 2014.1.1", ai=25)
f("M17", [["M16"]], 10, "Generic_Maritime", [MIL, NAV], [nexp(10), build(KHH, "naval_base")],
  "Buque anfibio Yushan", "The Yushan Amphibious Ship",
  "Un buque de asalto anfibio botado en 2021 que también sirve para socorro.", "An amphibious assault ship launched in 2021 that also serves in relief.", avail="date > 2021.1.1", ai=20)
f("M18", [["M5"]], 10, "focus_generic_mountain_troops", [MIL], [exp(10), tech("CAT_infantry", 0.15)],
  "Misiles portátiles y antitanque", "Man-Portable Missiles",
  "Stinger, Javelin y TOW-2B reparten la defensa entre pequeñas unidades.", "Stingers, Javelins and TOW-2Bs spread the defence among small units.", avail="date > 2015.12.1", ai=22)
f("M19", [["M18"]], 10, "armor_production", [MIL, ARM], [exp(10), tech("CAT_armor", 0.15)],
  "El blindado Clouded Leopard", "The Clouded Leopard Vehicle",
  "El CM-32 sustituye a los viejos M113 y es ya la espina del ejército.", "The CM-32 replaces old M113s and becomes the army's backbone.", avail="date > 2005.1.1", ai=20)
f("M20", [["M18"]], 10, "Drones", [MIL, AIR], [idea("mdr_twn_drone_team"), tech("CAT_aircraft", 0.15)],
  "El equipo nacional de drones", "The National Drone Team",
  "En 2024, el Estado reúne a 30 empresas para producir 3.200 drones al año.", "In 2024 the state gathers 30 firms to build 3,200 drones a year.", avail="date > 2024.1.1", ai=aim(20, (1.3, GREEN)))
f("M21", [["M5"]], 10, "cyberwarfare", [MIL, INT], [exp(5), tech("CAT_information_technology", 0.15)],
  "Comando de Información y Comunicaciones", "Information and Cyber Command",
  "Fundado en 2017 para la guerra electrónica y cibernética.", "Founded in 2017 for electronic and cyber warfare.", avail="date > 2017.7.1", ai=25)
f("M22", [["M5"]], 10, "mobilization_plan", [MIL, STA], [idea("mdr_twn_mobilization_agency"), man(23000)],
  "Agencia de movilización", "All-Out Defense Mobilization Agency",
  "En enero de 2022 se crea para coordinar reservistas, empresas y autoridades locales.", "Created in January 2022 to coordinate reservists, firms and local authorities.", avail="date > 2022.1.1", ai=25)
f("M23", [["M22"]], 10, "mobilization_plan", [MIL, STA], [idea("mdr_twn_resilience"), stab(0.03)],
  "Comité de resiliencia de toda la sociedad", "Whole-of-Society Resilience Committee",
  "Desde junio de 2024, simulacros, refugios y existencias de alimentos con la ciudadanía.", "From June 2024, drills, shelters and food stocks with the public.", avail="date > 2024.6.1", ai=22)
f("M24", [["M22"]], 10, "focus_generic_full_social_mobilization", [MIL], [man(37000), exp(10)],
  "Fuerza de reserva", "The Reserve Force Command",
  "Un mando propio para 2,3 millones de reservistas con entrenamiento más serio.", "A command of its own for 2.3 million reservists with more serious training.", avail="date > 2022.1.1", ai=22)
f("M25", [["M2"]], 10, "Generic_Command_Power", [MIL], [idea("mdr_twn_odc"), exp(15)],
  "Concepto de defensa integral", "Overall Defense Concept",
  "El almirante Lee Hsi-min propone en 2017 una defensa «puercoespín»: minas, misiles y movilidad.", "Admiral Lee Hsi-min proposes in 2017 a «porcupine» defence: mines, missiles and mobility.", avail="date > 2017.1.1", ai=25)
f("M26", [["M25"]], 10, "Generic_Soldiers_Defense", [MIL, ARM], [build(TPE, "coastal_bunker"), build(KHH, "coastal_bunker")],
  "Fortificar las playas de desembarco", "Fortifying the Landing Beaches",
  "Campos de minas, cañones y búnkeres en los 14 puntos de desembarco probables.", "Minefields, guns and bunkers at the 14 likely landing points.", ai=25)
f("M27", [["M25"]], 10, "construct_factory", [MIL, IND], [build(KHH, "arms_factory"), build(TXG, "arms_factory")],
  "Industria de defensa de producción propia", "Home-Grown Defence Production",
  "Aerospace Industrial Development (AIDC), CSBC y Chung-Shan fabrican más aquí.", "AIDC, CSBC and Chung-Shan build more at home.", ai=25)
f("M28", [["M27"]], 10, "Generic_Transport_Aircraft", [MIL, AIR], [aexp(10), build(TXG, "air_base")],
  "Base aérea de Taichung", "Taichung Air Base",
  "Una base protegida en la montaña para aviones de combate, como la de Chiashan.", "A mountain-protected base for fighter aircraft, like Chiashan.", ai=22)
f("M29", [["M27"]], 10, "Generic_Naval_Helicopter", [MIL, NAV], [build(KHH, "dockyard"), tech("CAT_submarines", 0.15)],
  "Astilleros de Kaohsiung", "Kaohsiung Shipyards",
  "CSBC amplía diques para submarinos y corbetas.", "CSBC widens dry docks for submarines and corvettes.", ai=22)
f("M30", [["M12"], ["M25"]], 10, "air_defense", [MIL], [exp(15), build(HUA, "air_base")],
  "Bases en el este", "Bases in the East",
  "Las bases de Hualien y Taitung, protegidas por montañas, son el último refugio de la aviación.", "Hualien and Taitung bases, shielded by mountains, are the air force's last refuge.", ai=22)
f("M31", [["M15"], ["M16"]], 10, "Generic_Submarine3", [MIL, NAV], [nexp(20), tech("CAT_submarines", 0.15)],
  "Serie de submarinos propios", "Home-Built Submarine Series",
  "Se encarga una serie de siete submarinos más, con mejoras de lo aprendido.", "A series of seven more submarines is ordered, improved from what was learned.", avail="date > 2025.1.1", ai=22)
f("M32", [["M25"]], 10, "intelligence_exchange", [MIL, INT], [exp(10), tech("CAT_information_technology", 0.15)],
  "Inteligencia militar y satelital", "Military and Satellite Intelligence",
  "Satélites Formosat, radares y alianza de datos con Estados Unidos y Japón.", "Formosat satellites, radars and data sharing with the United States and Japan.", ai=22)
f("M33", [["M1"]], 10, "Generic_Military_Equipment", [MIL, EXP], [money(-0.07), exp(10)],
  "El sueldo de los soldados", "Soldiers' Pay",
  "Aumentos salariales y vivienda para atraer a los voluntarios que faltan.", "Pay rises and housing to attract the volunteers who are missing.", avail="date > 2013.1.1", ai=20)
f("M34", [["M20"], ["M32"]], 10, "isr_drone_attack", [MIL, AIR], [tech("CAT_aircraft", 0.15), aexp(15)],
  "Guerra no tripulada", "Unmanned Warfare",
  "Drones aéreos, de superficie y submarinos pequeños como línea de defensa barata.", "Aerial, surface and small underwater drones as a cheap line of defence.", ai=22)
f("M35", [["M23"], ["M24"]], 10, "focus_generic_nuclear_development", [MIL, STA], [stab(0.04), ws(0.05)],
  "Una sociedad que se defiende", "A Society That Defends Itself",
  "Reservistas, voluntarios y mapas de refugios: la defensa se vuelve tarea de todos.", "Reservists, volunteers and shelter maps: defence becomes everyone's job.")
