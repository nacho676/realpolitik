# Armed forces branch (M): post-dictatorship doctrine, UN missions, army, navy, air force, defence industry. Runs inside make_argentina.py.
idea_def("mdr_arg_ffaa_civil", "army_planning", {"stability_factor": 0.02, "army_org_factor": 0.02},
         "Conducción civil de las Fuerzas Armadas", "Civilian Control of the Armed Forces", "Un ministerio civil y un Estado Mayor Conjunto ordenan a las tres fuerzas.", "A civilian ministry and a Joint Staff coordinate the three services.")
idea_def("mdr_arg_presupuesto_bajo", "disorganized_army", {"army_org_factor": -0.04, "experience_gain_army": -0.03},
         "Presupuesto de defensa bajo", "Low Defence Budget", "Menos de 1% del PIB: equipos viejos y poco entrenamiento.", "Under 1% of GDP: old kit and little training.")
idea_def("mdr_arg_cascos_azules", "coalition_army", {"experience_gain_army": 0.04, "political_power_gain": 0.02},
         "Cascos azules argentinos", "Argentine Blue Helmets", "Haití, Chipre y los Balcanes forman cuadros con experiencia real.", "Haiti, Cyprus and the Balkans build cadres with real experience.")
idea_def("mdr_arg_blindados", "army_tank_good", {"army_defence_factor": 0.03, "army_attack_factor": 0.02},
         "Blindados modernizados", "Modernised Armour", "El TAM 2C y los vehículos VCTP renuevan la flota.", "The TAM 2C and VCTP vehicles renew the fleet.")
idea_def("mdr_arg_fadea", "ARG_fadea", {"research_speed_factor": 0.02, "stability_factor": 0.01},
         "FAdeA", "FAdeA", "La Fábrica Argentina de Aviones de Córdoba ensambla y repara.", "The Argentine Aircraft Factory in Córdoba assembles and repairs.")
idea_def("mdr_arg_san_juan", "generic_protest", {"stability_factor": -0.03, "army_org_factor": -0.02},
         "La tragedia del ARA San Juan", "The ARA San Juan Tragedy", "Cuarenta y cuatro tripulantes perdidos: la Armada pierde su único submarino operativo.", "Forty-four crew lost: the Navy loses its only operational submarine.")
idea_def("mdr_arg_pampa_azul", "generic_research", {"research_speed_factor": 0.03, "political_power_gain": 0.02},
         "Pampa Azul", "Pampa Azul", "Un programa científico y naval para el mar argentino.", "A scientific and naval programme for the Argentine sea.")
idea_def("mdr_arg_defensa_total", "gentlemen_officers", {"army_defence_factor": 0.04, "war_support_factor": 0.03},
         "Plan de defensa de la Patagonia", "Patagonia Defence Plan", "Guarniciones y radares en el sur.", "Garrisons and radars in the south.")
idea_def("mdr_arg_f16", "air_research", {"experience_gain_army": 0.02, "war_support_factor": 0.02},
         "Cazas F-16", "F-16 Fighters", "Después de décadas sin cazas supersónicos, llegan F-16 daneses usados.", "After decades without supersonic fighters, second-hand Danish F-16s arrive.")
idea_def("mdr_arg_seguridad_interior", "generic_repression", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Fuerzas Armadas en seguridad interior", "Armed Forces in Internal Security", "Los militares apoyan en fronteras y operativos: la ley lo limitaba.", "The military supports at borders and operations: the law once limited it.")

f("M1", [], 5, "focus_ARG_army", [MIL], [idea("mdr_arg_ffaa_civil"), idea("mdr_arg_presupuesto_bajo")],
  "Fuerzas Armadas sin Estado dentro del Estado", "Armed Forces Under Civilian Rule", "Desde 1983 el poder militar está subordinado; el presupuesto de defensa ronda el 1% del PIB.",
  "Since 1983 the military is subordinate; the defence budget hovers around 1% of GDP.", ai=40)
h("M2", [["M1"]], "Generic_Infantry_Training", [MIL], [exp(7), pp(17)],
  "Servicio militar voluntario", "Voluntary Military Service", "Desde 1995 sin conscripción: un ejército profesional pero chico.",
  "Since 1995 no conscription: a professional but small army.", ai=30)
h("M3", [["M2"]], "army_officers_communist", [MIL, POL], [pp(23), stab(0.02)],
  "Nilda Garré en Defensa", "Nilda Garré at Defence", "En 2005 la primera ministra civil de Defensa lanza reformas y depura a oficiales de la dictadura.",
  "In 2005 the first civilian defence minister launches reforms and purges dictatorship-era officers.", avail="date > 2005.12.1", ai=30)
h("M4", [["M3"]], "Generic_Soldiers_Defense", [MIL], [exp(7), pp(11)],
  "Estado Mayor Conjunto", "Joint Staff", "El decreto de 2006 crea el mando conjunto para coordinar tierra, mar y aire.",
  "The 2006 decree creates a joint command to coordinate land, sea and air.", avail="date > 2006.7.1", ai=30)
h("M5", [["M2"]], "coalition_army", [MIL, DIP], [idea("mdr_arg_cascos_azules"), exp(10)],
  "MINUSTAH en Haití", "MINUSTAH in Haiti", "Desde 2004 unos 600 soldados argentinos sirven en la misión de la ONU.",
  "From 2004 about 600 Argentine soldiers serve in the UN mission.", avail="date > 2004.6.1", ai=35)
h("M6", [["M5"]], "focus_ETH_peacekeeping_forces", [MIL, DIP], [opin("BRA", "mdr_arg_rel_15"), exp(5)],
  "Cooperación con Brasil y Chile en misiones", "Joint Missions with Brazil and Chile", "Cruz del Sur, una fuerza binacional con Chile para misiones de paz (2006).",
  "Cruz del Sur, a joint force with Chile for peace missions (2006).", avail="date > 2006.1.1", ai=25)
h("M7", [["M4"]], "Modernization_of_Armored_Forces", [ARM, MIL], [idea("mdr_arg_blindados"), build(PAMPAS, "arms_factory")],
  "El TAM 2C y los blindados", "The TAM 2C and Armour", "Modernización del tanque argentino y compra de vehículos de ruedas.",
  "Modernisation of the Argentine tank and purchase of wheeled vehicles.", ai=30)
h("M8", [["M7"]], "Generic_Refit_Tanks", [ARM], [exp(5), pp(11)],
  "El Ejército en el sur", "The Army in the South", "Brigadas de montaña y patagónicas para vigilar la frontera.",
  "Mountain and Patagonian brigades to watch the border.", ai=25)
h("M9", [["M4"]], "air_force", [AIR, MIL], [idea("mdr_arg_fadea"), build(CORD, "air_base")],
  "FAdeA y la fábrica de Córdoba", "FAdeA and the Córdoba Factory", "Desde 2009 la fábrica de aviones pasa a ser empresa estatal.",
  "From 2009 the aircraft factory becomes a state company.", avail="date > 2009.1.1", ai=30)
h("M10", [["M9"]], "Jet_Fighters", [AIR], [exp(5), build(CORD, "air_base")],
  "IA-63 Pampa III", "IA-63 Pampa III", "El entrenador avanzado local, con radar y capacidad ofensiva básica (2015).",
  "The local advanced trainer, with radar and basic strike ability (2015).", avail="date > 2015.1.1", ai=25)
h("M11", [["M9"]], "air_superiority", [AIR, DIP], [pp(-11), opin("ENG", "mdr_arg_rel_neg_15")],
  "La búsqueda del caza: Gripen y el veto británico", "The Fighter Search: Gripen and the British Veto", "El embargo británico a piezas con componentes ingleses bloquea una compra tras otra.",
  "A British embargo on British-made components blocks one purchase after another.", avail="date > 2015.1.1", ai=20)
h("M12", [["M11"]], "advan_fighters", [AIR], [idea("mdr_arg_f16"), exp(7), build(PAMPAS, "air_base")],
  "Los F-16 daneses", "The Danish F-16s", "En abril de 2024 se compran 24 F-16 de segunda mano a Dinamarca.",
  "In April 2024 24 second-hand F-16s are bought from Denmark.", avail="date > 2024.4.16", ai=aim(30, (2, rp(16))))
h("M13", [["M4"]], "Argentine_Navy", [NAV, MIL], [exp(5), build(PAMPAS, "dockyard")],
  "La Armada y Puerto Belgrano", "The Navy and Puerto Belgrano", "La base naval de Bahía Blanca concentra la flota de mar.",
  "The Bahía Blanca naval base concentrates the sea fleet.", ai=30)
h("M14", [["M13"]], "anti_submarine", [NAV], [exp(5), build(TDF, "dockyard")],
  "Submarinos TR-1700", "TR-1700 Submarines", "El ARA Santa Cruz y el San Juan, de fabricación alemana, son la fuerza submarina.",
  "The ARA Santa Cruz and San Juan, German-built, are the submarine force.", ai=25)
h("M15", [["M14"]], "battleships", [NAV, STA], [idea("mdr_arg_san_juan"), exp(-3)],
  "La tragedia del ARA San Juan", "The ARA San Juan Tragedy", "El 15 de noviembre de 2017 se pierde el submarino con 44 tripulantes: un golpe a la Armada.",
  "On 15 November 2017 the submarine is lost with 44 crew: a blow to the Navy.", avail="date > 2017.11.15", ai=35)
h("M16", [["M13"]], "350_ship_navy", [NAV], [exp(5), money(-0.5)],
  "Patrulleros oceánicos", "Ocean Patrol Vessels", "En 2018 se firman cuatro patrulleros de Naval Group; el contrato se cancela en 2021.",
  "In 2018 four Naval Group patrol ships are signed; the contract is cancelled in 2021.", avail="date > 2018.12.1", ai=20)
h("M17", [["M13"]], "Generic_Maritime", [NAV, DIP], [idea("mdr_arg_pampa_azul"), pp(11)],
  "Rompehielos Almirante Irízar", "Icebreaker Almirante Irízar", "El buque reparado tras el incendio de 2007 vuelve a la Antártida en 2017.",
  "The ship repaired after the 2007 fire returns to Antarctica in 2017.", avail="date > 2008.1.1", ai=25)
h("M18", [["M13"]], "Generic_Naval_Treaty", [NAV, DIP], [pp(-17), stab(-0.02)],
  "El embargo a la Fragata Libertad", "The Embargo of the Frigate Libertad", "En octubre de 2012 un fondo buitre logra embargar el buque escuela en Ghana.",
  "In October 2012 a vulture fund gets the training ship seized in Ghana.", avail="date > 2012.10.2", ai=15)
h("M19", [["M4"]], "army_tank_industry", [MIL, IND], [build(CHACO, "arms_factory"), money(0.3)],
  "Fabricaciones Militares", "Military Manufacturing", "La empresa estatal fabrica municiones, explosivos y armas ligeras.",
  "The state company makes ammunition, explosives and small arms.", ai=25)
h("M20", [["M19"]], "armor_production", [MIL, IND], [build(PAMPAS, "arms_factory"), money(0.3)],
  "Tandanor y Río Santiago", "Tandanor and Río Santiago", "Los astilleros del Estado reparan y fabrican buques.",
  "The state shipyards repair and build vessels.", ai=25)
h("M21", [["M4"]], "air_defense", [MIL], [build(PAMPAS, "anti_air_building"), build(PATA, "anti_air_building")],
  "El radar nacional", "The National Radar", "INVAP fabrica radares primarios y secundarios para vigilar todo el espacio aéreo.",
  "INVAP builds primary and secondary radars to watch the whole airspace.", avail="date > 2010.1.1", ai=30)
h("M22", [["M21"]], "Drones", [MIL, AIR], [exp(5), pp(11)],
  "Drones de vigilancia", "Surveillance Drones", "Vehículos no tripulados para la frontera y el mar.",
  "Unmanned vehicles for the border and sea.", avail="date > 2015.1.1", ai=20)
h("M23", [["M4"]], "border_patrol_increase", [MIL, INT], [build(NOA, "infrastructure"), build(CHACO, "infrastructure")],
  "Operativo Escudo Norte", "Operation Northern Shield", "Radares y gendarmes en la frontera norte para frenar el narcotráfico (2011).",
  "Radars and gendarmes on the northern border to curb drug trafficking (2011).", avail="date > 2011.1.1", ai=25)
h("M24A", [["M23"]], "border_war", [MIL, INT], [idea("mdr_arg_seguridad_interior"), pp(23), stab(0.02)],
  "Militares en la seguridad interior", "Military in Internal Security", "El decreto de 2018 permite apoyo militar en seguridad; se retoma en 2025.",
  "The 2018 decree allows military support in security; revived in 2025.", mutex=("M24B",), avail="date > 2018.7.1", ai=aim(3, (10, rp(1)), (10, rp(16))))
h("M24B", [["M23"]], "Generic_Policeman", [MIL, INT], [stab(0.02), pp(17)],
  "Separación entre Defensa y Seguridad", "Separation of Defence and Security", "Los militares solo defienden contra amenazas externas, como dice la ley.",
  "The military only defends against external threats, as the law says.", mutex=("M24A",), avail="date > 2018.7.1", ai=aim(3, (10, rp(6))))
h("M25", [["M8"]], "Armored_Troops", [ARM], [exp(7), man(17000)],
  "Reservistas y Guardia Nacional", "Reservists and a National Guard", "Un cuerpo de reserva para completar a un ejército profesional pequeño.",
  "A reserve corps to fill out a small professional army.", ai=20)
h("M26", [["M4"]], "Generic_Female_Commander", [MIL, STA], [stab(0.02), man(9000)],
  "Mujeres en las Fuerzas Armadas", "Women in the Armed Forces", "Desde 1997 las mujeres acceden a todos los cargos de combate.",
  "Since 1997 women can fill all combat posts.", ai=20)
h("M27", [["M4"]], "Generic_Intelligence_Gathering", [MIL], [pp(17), exp(3)],
  "Ley de Inteligencia", "Intelligence Law", "Tras el escándalo de la SIDE, en 2015 nace la Agencia Federal de Inteligencia.",
  "After the SIDE scandal, in 2015 the Federal Intelligence Agency is born.", avail="date > 2015.1.1", ai=20)
h("M28", [["M12", "M10"]], "air_training", [AIR], [exp(7), pp(11)],
  "Entrenamiento aéreo", "Air Training", "Horas de vuelo y simuladores para una fuerza aérea de pocos aviones.",
  "Flight hours and simulators for an air force of few aircraft.", ai=20)
h("M29", [["M20"]], "focus_generic_nuclear_development", [MIL, RES], [exp(3), pp(11)],
  "Submarino de propulsión nuclear (la idea)", "A Nuclear-Powered Submarine (the Idea)", "Argentina tiene el CAREM y Brasil el PROSUB: la Armada sueña con un submarino nuclear.",
  "Argentina has the CAREM and Brazil the PROSUB: the Navy dreams of a nuclear submarine.", avail="date > 2010.1.1", ai=aim(5, (0, BLK)))
