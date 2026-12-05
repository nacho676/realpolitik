# Armed forces branch: SEDENA and SEMAR, the Army, the Navy, the Air Force, military industry, civil defence and the military's growing civilian role.
# Runs inside make_mexico.py.

# ---- spirits ----
idea_def("mdr_mex_dn3", "MEX_The_Mexican_army_idea", {"stability_factor": 0.02, "army_org_factor": 0.01},
         "Plan DN-III-E", "Plan DN-III-E", "El Ejército responde a huracanes, sismos e inundaciones con un plan permanente.", "The Army answers hurricanes, quakes and floods with a standing plan.")
idea_def("mdr_mex_army_reform", "MEX_The_Mexican_army_idea", {"army_org_factor": 0.02, "army_morale_factor": 0.02},
         "Reforma de la SEDENA", "SEDENA Reform", "Nuevas unidades y un mando operativo, con una fuerza armada que sale a las calles.", "New units and an operational command, with an armed force that goes out onto the streets.")
idea_def("mdr_mex_xiuhcoatl", "MEX_The_Mexican_army_idea", {"army_attack_factor": 0.02, "army_defence_factor": 0.02},
         "Fusil FX-05 Xiuhcóatl", "FX-05 Xiuhcóatl Rifle", "Un fusil de diseño mexicano que sustituye al viejo G3.", "A Mexican-designed rifle replacing the old G3.")
idea_def("mdr_mex_special_forces", "MEX_The_Mexican_army_idea", {"army_morale_factor": 0.03, "army_org_factor": 0.01},
         "Fuerzas especiales", "Special Forces", "El GAFE y los Marinos de élite, entrenados con Estados Unidos y Colombia.", "The GAFE and elite Marines, trained with the United States and Colombia.")
idea_def("mdr_mex_marina", "MEX_Marina", {"army_org_factor": 0.02, "stability_factor": 0.01},
         "Prestigio de la Marina", "Navy Prestige", "La Marina es la fuerza con mejor imagen y la preferida para operaciones difíciles.", "The Navy is the best-regarded force and the preferred one for hard operations.")
idea_def("mdr_mex_naval_industry", "MEX_The_Mexican_navy_idea", {"production_speed_buildings_factor": 0.02, "research_speed_factor": 0.01},
         "Astilleros de la Marina", "Navy Shipyards", "Los astilleros de Salina Cruz, Tampico y Guaymas construyen buques propios.", "The shipyards at Salina Cruz, Tampico and Guaymas build their own ships.")
idea_def("mdr_mex_oceanic_patrol", "MEX_The_Mexican_navy_idea", {"army_morale_factor": 0.02, "research_speed_factor": 0.01},
         "Buques de patrulla oceánica", "Ocean Patrol Vessels", "Las clases Oaxaca y Sierra: patrullas hechas en México.", "The Oaxaca and Sierra classes: patrol ships made in Mexico.")
idea_def("mdr_mex_air_force", "MEX_The_Mexican_air_force_idea", {"army_morale_factor": 0.01, "research_speed_factor": 0.01},
         "Modernización de la Fuerza Aérea", "Air Force Modernisation", "Helicópteros Black Hawk y entrenadores Pilatus, con pocos cazas de combate.", "Black Hawk helicopters and Pilatus trainers, with few combat fighters.")
idea_def("mdr_mex_drones", "isr_more_drones", {"army_org_factor": 0.01, "research_speed_factor": 0.01},
         "Drones de vigilancia", "Surveillance Drones", "Aviones no tripulados sobre la frontera y la costa.", "Unmanned aircraft over the border and the coast.")
idea_def("mdr_mex_military_industry", "construct_factory", {"production_speed_buildings_factor": 0.03, "research_speed_factor": 0.01},
         "Industria militar nacional", "National Military Industry", "La Dirección General de Industria Militar produce fusiles, municiones y blindados.", "The Directorate General of Military Industry makes rifles, ammunition and armoured vehicles.")
idea_def("mdr_mex_space_agency", "aerospace_defence_focus", {"research_speed_factor": 0.03, "political_power_gain": 0.01},
         "Agencia Espacial Mexicana", "Mexican Space Agency", "Creada en 2010, coordina satélites y estudios de espacio.", "Created in 2010, it coordinates satellites and space studies.")
idea_def("mdr_mex_mexsat", "aerospace_defence_focus", {"research_speed_factor": 0.02, "tax_gain_multiplier_modifier": 0.01},
         "Satélites MEXSAT", "MEXSAT Satellites", "Una constelación propia para comunicaciones y seguridad.", "A satellite constellation of its own for communications and security.")
idea_def("mdr_mex_military_role", "MEX_The_Mexican_army_idea", {"stability_factor": 0.02, "political_power_gain": 0.03, "corruption_cost_factor": 0.03},
         "El Ejército constructor", "The Builder Army", "Soldados e ingenieros militares construyen aeropuertos, trenes y bancos.", "Soldiers and military engineers build airports, trains and banks.")
idea_def("mdr_mex_interior_security", "generic_military_junta", {"army_org_factor": 0.02, "stability_factor": -0.01},
         "Ley de Seguridad Interior", "Internal Security Law", "Formaliza el uso del Ejército en las calles, aunque la Corte la anula después.", "Formalises the Army's use on the streets, though the Court later strikes it down.")
idea_def("mdr_mex_women_military", "well_balanced", {"army_morale_factor": 0.01, "research_speed_factor": 0.01},
         "Mujeres en las fuerzas armadas", "Women in the Armed Forces", "El Colegio Militar acepta mujeres desde 2007.", "The Military College admits women from 2007.")
idea_def("mdr_mex_war_college", "MEX_The_Mexican_army_idea", {"army_org_factor": 0.02, "research_speed_factor": 0.01},
         "Colegio de Defensa Nacional", "National Defence College", "Altos mandos y civiles estudian seguridad nacional juntos.", "Senior officers and civilians study national security together.")
idea_def("mdr_mex_conscription", "MEX_The_Mexican_army_idea", {"army_morale_factor": 0.02, "stability_factor": -0.01},
         "Servicio Militar Nacional", "National Military Service", "El sorteo de conscriptos de 18 años sigue vigente, con un año de servicio los sábados.", "The draw of 18-year-old conscripts stays in force, with a year of Saturday service.")
idea_def("mdr_mex_reserve", "MEX_The_Mexican_army_idea", {"army_morale_factor": 0.02, "army_org_factor": 0.01},
         "Reserva organizada", "Organised Reserve", "Una fuerza de reserva con entrenamiento regular.", "A reserve force with regular training.")
idea_def("mdr_mex_hardening", "MEX_The_Mexican_army_idea", {"army_attack_factor": 0.04, "army_defence_factor": 0.04, "stability_factor": -0.02},
         "Preparación para el combate", "Combat Readiness", "El Ejército entrena para una guerra convencional además de la policial.", "The Army trains for conventional war as well as police work.")
idea_def("mdr_mex_coast_guard", "MEX_Marina", {"army_org_factor": 0.02, "research_speed_factor": 0.01},
         "Guardia costera", "Coast Guard", "Vigilancia del Pacífico y el Golfo contra el contrabando y la pesca ilegal.", "Surveillance of the Pacific and the Gulf against smuggling and illegal fishing.")
idea_def("mdr_mex_cadets", "MEX_The_Mexican_army_idea", {"army_morale_factor": 0.02, "research_speed_factor": 0.01},
         "Heroico Colegio Militar", "Heroic Military College", "Una de las academias más antiguas de América.", "One of the oldest academies in the Americas.")
idea_def("mdr_mex_anti_air", "MEX_The_Mexican_air_force_idea", {"army_defence_factor": 0.02, "research_speed_factor": 0.01},
         "Defensa aérea del territorio", "Territorial Air Defence", "Radares y misiles para proteger ciudades y plataformas petroleras.", "Radars and missiles to protect cities and oil platforms.")

# ---- army ----
f("M1", [], 5, "MEX_The_Mexican_army", [MIL, ARM], [idea("mdr_mex_dn3"), exp(10)],
  "El Ejército Mexicano", "The Mexican Army", "Fuerza de unos 180.000 hombres, con una larga tradición de lealtad al poder civil.",
  "A force of about 180,000 men, with a long tradition of loyalty to civilian power.", ai=40)
f("M2", [["M1"]], 10, "Generic_Infantry_Training", [MIL, ARM], [exp(15), tidea("mdr_mex_cadets", 1825)],
  "Heroico Colegio Militar", "Heroic Military College", "Los cadetes se forman en una academia con casi dos siglos.",
  "Cadets are trained at an academy almost two centuries old.", ai=35)
f("M3", [["M2"]], 10, "MEX_Allign_the_government", [MIL, ARM], [idea("mdr_mex_war_college"), exp(10)],
  "Colegio de Defensa Nacional", "National Defence College", "Altos mandos y civiles estudian seguridad nacional.",
  "Senior officers and civilians study national security.", ai=30)
f("M4", [["M1"]], 10, "MEX_Form_a_territorial_army", [MIL, ARM], [idea("mdr_mex_reserve"), man(12000)],
  "Reserva organizada", "Organised Reserve", "Una reserva instruida, además del servicio militar nacional.",
  "A trained reserve in addition to national military service.", ai=30)
f("M5", [["M1"]], 10, "Generic_Soldiers_Defense", [MIL, ARM], [idea("mdr_mex_conscription"), man(15000)],
  "Servicio Militar Nacional", "National Military Service", "Un sorteo para conscriptos de 18 años con instrucción los sábados.",
  "A draw for 18-year-old conscripts with Saturday training.", ai=30)
f("M6", [["M2"]], 10, "Generic_Soldier_Aiming", [MIL, ARM], [idea("mdr_mex_xiuhcoatl"), exp(10)],
  "Fusil FX-05 Xiuhcóatl", "FX-05 Xiuhcóatl Rifle", "En 2005 el Ejército adopta un fusil diseñado en México.",
  "In 2005 the Army adopts a rifle designed in Mexico.", avail="date > 2005.1.1", ai=40)
f("M7", [["M6"]], 10, "construct_factory", [MIL, IND], [idea("mdr_mex_military_industry"), build(CDMX, "arms_factory")],
  "Industria Militar", "Military Industry", "La Dirección General de Industria Militar fabrica fusiles, municiones y blindados.",
  "The Directorate General of Military Industry makes rifles, ammunition and armoured vehicles.", ai=35)
f("M8", [["M7"]], 10, "Generic_Refit_Tanks", [MIL, ARM], [build(JAL, "arms_factory"), exp(10)],
  "Blindados nacionales", "Domestic Armoured Vehicles", "Vehículos blindados de transporte y reconocimiento fabricados en fábricas militares.",
  "Armoured transport and reconnaissance vehicles built at military factories.", avail="date > 2008.1.1", ai=30)
f("M9", [["M8"]], 10, "Generic_Artillery_Barrel", [MIL, ARM], [exp(10), build(GTO, "arms_factory")],
  "Artillería y morteros", "Artillery and Mortars", "Producción local de morteros y municiones de artillería.",
  "Local production of mortars and artillery munitions.", ai=25)
f("M10", [["M3"]], 10, "Generic_Female_Commander", [MIL, STA], [idea("mdr_mex_women_military"), stab(0.01)],
  "Mujeres en el Colegio Militar", "Women at the Military College", "Desde 2007 las mujeres entran a las academias y al combate.",
  "From 2007 women enter the academies and combat roles.", avail="date > 2007.1.1", ai=35)
f("M11", [["M6"]], 10, "Generic_Infantry_Training", [MIL, ARM], [idea("mdr_mex_special_forces"), exp(15)],
  "GAFE y fuerzas especiales", "GAFE and Special Forces", "Grupos aeromóviles de élite, con entrenamiento en Fort Bragg.",
  "Elite airmobile groups, trained at Fort Bragg.", ai=40)
f("M12", [["M11"]], 10, "NATO_squad_doctrine", [MIL, ARM], [exp(20), opin("USA", "mdr_mex_rel_15")],
  "Doctrina contrainsurgente", "Counter-Insurgency Doctrine", "Un manual que aprende de Colombia y de Estados Unidos.",
  "A manual that learns from Colombia and the United States.", avail="date > 2007.1.1", ai=35)
f("M13", [["M12"]], 10, "MEX_SEDENA_IFV", [MIL, ARM], [idea("mdr_mex_army_reform"), exp(10)],
  "Reforma de la SEDENA", "SEDENA Reform", "Se crea un mando operativo y se amplían las brigadas especiales.",
  "An operational command is created and special brigades expanded.", avail="date > 2010.1.1", ai=35)
f("M14", [["M13"]], 10, "Generic_Military_Equipment", [MIL, ARM], [idea("mdr_mex_interior_security"), pp(19)],
  "Ley de Seguridad Interior", "Internal Security Law", "El Congreso la aprueba en 2017; la Corte la anula en 2018.",
  "Congress approves it in 2017; the Court strikes it down in 2018.", avail="date > 2017.12.1", ai=40)
f("M15", [["M14"]], 10, "MEX_The_Mexican_army", [MIL, POL], [idea("mdr_mex_military_role"), pp(23)],
  "El Ejército constructor", "The Builder Army", "Cuarteles de ingenieros construyen el AIFA y partes del Tren Maya.",
  "Engineer barracks build AIFA and parts of the Maya Train.", avail="date > 2019.1.1", ai=aim(35, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("M16", [["M15"]], 10, "MEX_Allign_the_government", [MIL, POL], [pp(23), exp(15)],
  "El Ejército administra aduanas y trenes", "The Army Runs Customs and Trains", "Aduanas, aeropuertos y el Tren Maya pasan a manos militares.",
  "Customs, airports and the Maya Train pass to military hands.", avail="date > 2021.1.1", ai=aim(30, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("M17", [["M13"]], 10, "Generic_Soldiers_Defense", [MIL, ARM], [idea("mdr_mex_hardening"), exp(15)],
  "Preparación para el combate", "Combat Readiness", "El Ejército vuelve a entrenar para la guerra convencional.",
  "The Army trains for conventional war again.", avail="date > 2020.1.1", ai=25)
f("M18", [["M9", "M17"]], 15, "MEX_Form_a_territorial_army", [MIL, ARM], [man(30000), exp(25)],
  "Ejército de defensa nacional", "National Defence Army", "Una fuerza con equipos propios, entrenada para defender el territorio.",
  "A force with its own equipment, trained to defend the territory.", ai=25)

# ---- navy ----
f("M19", [["M1"]], 10, "MEX_The_Mexican_navy", [MIL, NAV], [idea("mdr_mex_marina"), exp(5)],
  "La Marina Armada", "The Navy", "Una fuerza de patrulla con unas pocas fragatas, la más prestigiosa de las armas.",
  "A patrol force with a few frigates, the most prestigious of the services.", ai=40)
f("M20", [["M19"]], 10, "economic_machina_tools_factory", [MIL, NAV], [idea("mdr_mex_naval_industry"), build(VER, "dockyard")],
  "Astilleros de la Marina", "Navy Shipyards", "Salina Cruz, Tampico y Guaymas construyen buques propios.",
  "Salina Cruz, Tampico and Guaymas build ships of their own.", ai=35)
f("M21", [["M20"]], 10, "350_ship_navy", [MIL, NAV], [idea("mdr_mex_oceanic_patrol"), exp(10)],
  "Patrullas oceánicas Oaxaca y Sierra", "Oaxaca and Sierra Ocean Patrols", "Buques de 1.700 toneladas diseñados y construidos en México.",
  "1,700-tonne ships designed and built in Mexico.", avail="date > 2003.1.1", ai=40)
f("M22", [["M21"]], 10, "Generic_Submarine1", [MIL, NAV], [build(JAL, "dockyard"), exp(10)],
  "Fragatas modernas", "Modern Frigates", "Dos clases de fragatas para el Pacífico y el Golfo.",
  "Two classes of frigates for the Pacific and the Gulf.", avail="date > 2010.1.1", ai=30)
f("M23", [["M21"]], 10, "focus_ICE_modernizing_the_coast_guard", [MIL, NAV], [idea("mdr_mex_coast_guard"), exp(5)],
  "Guardia costera y vigilancia marítima", "Coast Guard and Maritime Surveillance", "Patrullas contra el contrabando y la pesca ilegal.",
  "Patrols against smuggling and illegal fishing.", ai=35)
f("M24", [["M22"]], 10, "Generic_Maritime", [MIL, NAV], [exp(15), build(YUC, "dockyard")],
  "Puertos militares del Pacífico", "Pacific Military Ports", "Bases en Acapulco y Salina Cruz para vigilar las rutas del Pacífico.",
  "Bases at Acapulco and Salina Cruz to watch Pacific routes.", ai=25)
f("M25", [["M24"]], 10, "Generic_Submarine2", [MIL, NAV], [exp(15)],
  "Fuerza de infantería de marina", "Marine Corps", "Batallones de infantes con entrenamiento anfibio.",
  "Battalions of marines with amphibious training.", ai=25)
f("M26", [["M20"]], 10, "EU_Navy_1", [MIL, NAV, DIP], [opin("USA", "mdr_mex_rel_15"), exp(5)],
  "Ejercicios navales con Estados Unidos", "Naval Exercises With the United States", "UNITAS y ejercicios del Golfo.",
  "UNITAS and Gulf exercises.", ai=30)
f("M27", [["M23"]], 10, "Generic_Submarine_Drone", [MIL, NAV], [exp(10)],
  "Drones marítimos", "Maritime Drones", "Vigilancia con drones de superficie de la costa.",
  "Surface-drone surveillance of the coast.", avail="date > 2018.1.1", ai=25)
f("M28", [["M25"]], 10, "Generic_Female_Commander", [MIL, NAV], [exp(10), stab(0.01)],
  "Mujeres en la Marina", "Women in the Navy", "Las primeras comandantes de buque mexicanas.",
  "The first Mexican women ship commanders.", avail="date > 2010.1.1", ai=25)

# ---- air force ----
f("M29", [["M1"]], 10, "MEX_The_Mexican_air_force", [MIL, AIR], [idea("mdr_mex_air_force"), exp(5)],
  "La Fuerza Aérea Mexicana", "The Mexican Air Force", "Pocos cazas, muchos transportes y helicópteros.",
  "Few fighters, many transports and helicopters.", ai=40)
f("M30", [["M29"]], 10, "Generic_Transport_Helicopter", [MIL, AIR], [build(JAL, "air_base"), exp(10)],
  "Helicópteros Black Hawk", "Black Hawk Helicopters", "Helicópteros para tropas, rescate y operaciones contra el narco.",
  "Helicopters for troops, rescue and anti-narco operations.", avail="date > 2008.1.1", ai=40)
f("M31", [["M30"]], 10, "Generic_Pilots", [MIL, AIR], [exp(10)],
  "Entrenadores Pilatus PC-7", "Pilatus PC-7 Trainers", "Aviones para formar pilotos militares.",
  "Aircraft to train military pilots.", ai=30)
f("M32", [["M31"]], 10, "Generic_Attack_Helicopter", [MIL, AIR], [build(SIN, "air_base"), exp(10)],
  "Base aérea del Pacífico", "Pacific Air Base", "Una pista en el noroeste para vigilar las rutas de los cárteles.",
  "A strip in the northwest to watch cartel routes.", ai=30)
f("M33", [["M32"]], 10, "Drones", [MIL, AIR], [idea("mdr_mex_drones"), exp(10)],
  "Drones de vigilancia", "Surveillance Drones", "Aviones no tripulados vigilan la frontera y la costa.",
  "Unmanned aircraft watch the border and the coast.", avail="date > 2010.1.1", ai=30)
f("M34", [["M30"]], 10, "air_defense", [MIL, AIR], [idea("mdr_mex_anti_air"), build(VER, "anti_air_building")],
  "Defensa aérea", "Air Defence", "Radares y misiles para ciudades y plataformas petroleras.",
  "Radars and missiles for cities and oil platforms.", avail="date > 2006.1.1", ai=30)
f("M35", [["M34"]], 10, "cyberspace_protection", [MIL, RES], [idea("mdr_mex_space_agency"), pp(13)],
  "Agencia Espacial Mexicana", "Mexican Space Agency", "La AEM nace en 2010 con sede en la capital.",
  "The AEM is born in 2010 with its seat in the capital.", avail="date > 2010.7.1", ai=30)
f("M36", [["M35"]], 10, "international_space_station", [MIL, RES], [idea("mdr_mex_mexsat"), pp(13)],
  "Satélites MEXSAT", "MEXSAT Satellites", "La constelación de comunicaciones se amplía en 2015.",
  "The communications constellation expands in 2015.", avail="date > 2015.1.1", ai=30)
f("M37", [["M36"]], 10, "radar", [MIL, AIR], [build(CHP, "radar_station"), exp(10)],
  "Radares en el sur", "Radars in the South", "Vigilancia aérea del sur contra vuelos clandestinos.",
  "Southern air surveillance against clandestine flights.", ai=25)
f("M38", [["M33", "M37"]], 15, "Generic_Pilots", [MIL, AIR], [exp(25), pp(13)],
  "Fuerza aérea integral", "Integrated Air Force", "Vigilancia, transporte y combate bajo un solo mando.",
  "Surveillance, transport and combat under a single command.", ai=25)
f("M39", [["M16", "M28", "M38"]], 15, "MEX_The_Mexican_army", [MIL], [exp(30), stab(0.03), pp(37)],
  "Fuerzas armadas de la nación", "Armed Forces of the Nation", "Tres armas con un mando conjunto, preparadas para la defensa y para la ayuda civil.",
  "Three services under a joint command, ready for defence and for civil aid.", avail="date > 2015.1.1", ai=30)
