# Armed forces branch, part 2: conscription, peacekeeping, border, reserves, air, industry, doctrine.
idea_def("mdr_mon_volunteer_force", "CUB_army_modern", {"war_support_factor": 0.03, "stability_factor": 0.02},
         "Tropa profesional", "Professional Troops", "Una parte del ejército ya es de voluntarios con contrato.", "Part of the army is already contract volunteers.")
idea_def("mdr_mon_peace_school", "ETH_peacekeeping_forces", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "Escuela de paz", "Peace School", "Mongolia entrena a cascos azules de otros países.", "Mongolia trains peacekeepers from other countries.")
idea_def("mdr_mon_border_net", "ARG_social_welfare_fund_ns", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Red de frontera", "Border Net", "Torres, sensores y patrullas a lo largo de 8.000 kilómetros.", "Towers, sensors and patrols along 8,000 kilometres.")
idea_def("mdr_mon_nema", "European_Commission", {"stability_factor": 0.03},
         "Agencia de emergencias", "Emergency Agency", "Una fuerza civil para dzud, incendios e inundaciones.", "A civil force for dzud, fires and floods.")
idea_def("mdr_mon_modern_forces", "helicopter_cavalry_spirit", {"war_support_factor": 0.05, "stability_factor": 0.03, "political_power_gain": 0.03},
         "Fuerzas armadas modernas", "Modern Armed Forces", "Pequeñas, móviles y bien entrenadas.", "Small, mobile and well trained.")

f("M16", [["M1"]], 10, "focus_generic_full_social_mobilization", [MLAW, MIL], [man(5000), stab(-0.02)],
  "Servicio militar de un año", "One-Year Conscription", "La conscripción baja de 18 a 12 meses.", "Conscription drops from 18 to 12 months.")
f("M17", [["M16"]], 10, "Generic_Socialist_Volunteers", [MLAW, MIL], [idea("mdr_mon_volunteer_force")],
  "Tropa profesional", "Professional Troops", "Contratos para voluntarios en las unidades de élite.", "Contracts for volunteers in the elite units.")
f("M18", [["M3"]], 10, "Generic_Infantry_Training", [ARM], [exp(10), pp(13)],
  "Escuela de suboficiales", "NCO School", "Sargentos entrenados en lugar de solo oficiales.", "Trained sergeants, not only officers.")
f("M19", [["M4"]], 10, "focus_generic_diverse_army", [ARM, FOR], [exp(10), opin("USA", "mdr_mon_rel_15")],
  "Kosovo y Chad", "Kosovo and Chad", "Pelotones mongoles en dos misiones lejanas.", "Mongolian platoons on two distant missions.", avail="date > 2005.1.1")
f("M20", [["M19"]], 10, "Generic_African_Soldier", [ARM, FOR], [exp(15), pp(11)],
  "Sudán del Sur y Mali", "South Sudan and Mali", "Cascos azules en dos misiones más duras.", "Blue helmets on two tougher missions.", avail="date > 2010.1.1")
f("M21", [["M20"]], 10, "Generic_Command_Power", [ARM], [idea("mdr_mon_peace_school")],
  "Escuela de operaciones de paz", "Peace Operations School", "Cinco Colinas recibe oficiales de otros países.", "Five Hills receives officers from other countries.")
f("M22", [["M2"]], 10, "Generic_Red_Cross", [ARM, STA], [stab(0.02), man(2000)],
  "Hospital de campaña", "Field Hospital", "Un cuerpo médico que sirve a la paz y al país.", "A medical corps that serves peace and the country.")
f("M23", [["M5"]], 10, "Generic_Soldier_Aiming", [ARM], [exp(15), pp(11)],
  "Contrainsurgencia de coalición", "Coalition Counterinsurgency", "La experiencia de Irak y Afganistán, puesta en doctrina.", "Iraq and Afghanistan experience, turned into doctrine.")
f("M24", [["M6"]], 10, "Generic_Military_Equipment", [ARM], [stab(0.01), pp(13)],
  "Torres de vigilancia", "Watchtowers", "Puestos fijos en los pasos más usados.", "Fixed posts on the busiest crossings.")
f("M25", [["M24"]], 10, "cyber_police", [ARM, RES], [idea("mdr_mon_border_net")],
  "Sensores y drones de frontera", "Border Sensors and Drones", "Menos soldados y más cámaras.", "Fewer soldiers and more cameras.", avail="date > 2008.1.1")
f("M26A", [["M25"]], 10, "SOV_i_like_trains", [ARM, FOR], [opin("SOV", "mdr_mon_rel_15"), pp(13)],
  "Patrullas con Rusia", "Joint Patrols with Russia", "Un acuerdo para la frontera norte.", "An accord for the northern border.", mutex=("M26B",), ai=aim(10, (2, "has_government = communism")))
f("M26B", [["M25"]], 10, "Generic_Train", [ARM, FOR], [opin("CHI", "mdr_mon_rel_15"), pp(13)],
  "Patrullas con China", "Joint Patrols with China", "Un acuerdo para la frontera sur.", "An accord for the southern border.", mutex=("M26A",), ai=aim(10, (2, "has_government = democratic")))
f("M27", [["M7"]], 10, "focus_generic_mountain_troops", [MLAW, MIL], [man(8000), exp(5)],
  "Reserva organizada por soum", "A Reserve Organised by Soum", "Cada soum tiene su pelotón de reservistas.", "Every soum has its reservist platoon.")
f("M28", [["M27"]], 10, "Generic_Red_Crescent", [ARM, INT], [idea("mdr_mon_nema")],
  "Agencia nacional de emergencias", "National Emergency Agency", "Una fuerza civil para dzud, incendios e inundaciones.", "A civil force for dzud, fires and floods.")
f("M29", [["M28"]], 10, "Generic_Morale_Bonus_Focus", [ARM, STA], [stab(0.02), pp(11)],
  "Ejercicios de desastres", "Disaster Drills", "Simulacros anuales con el ejército y los bomberos.", "Annual drills with the army and the firefighters.")
f("M30", [["M8"]], 10, "air_defense", [AIR], [build(E, "radar_station"), pp(11)],
  "Radares de largo alcance", "Long-Range Radars", "Cobertura sobre un cielo enorme y vacío.", "Coverage of a huge, empty sky.")
f("M31", [["M30"]], 10, "Generic_CIWS", [AIR], [exp(10), stab(0.01)],
  "Defensa de punto", "Point Defence", "Misiles portátiles para los lugares claves.", "Portable missiles for key sites.")
f("M32", [["M9"]], 10, "Generic_Transport_Aircraft", [AIR, ECO], [exp(10), money(0.03)],
  "Transporte aéreo militar", "Military Air Transport", "Un avión de carga para misiones y emergencias.", "A cargo plane for missions and emergencies.")
f("M33", [["M14"]], 10, "Generic_Pilots", [AIR], [exp(15), pp(13)],
  "Pilotos entrenados en el exterior", "Pilots Trained Abroad", "Cursos en Rusia, Corea y los Estados Unidos.", "Courses in Russia, Korea and the United States.")
f("M34", [["M33"]], 10, "focus_generic_flight_instructors", [AIR], [exp(10), build(W, "air_base")],
  "Aviones de entrenamiento", "Trainer Aircraft", "Un escuadrón pequeño para formar pilotos en casa.", "A small squadron to train pilots at home.")
f("M35", [["M12"]], 10, "construct_factory", [MIL, IND], [build(E, "arms_factory"), money(0.03)],
  "Fábrica de municiones", "Ammunition Factory", "Cartuchos y granadas hechos aquí.", "Cartridges and grenades made here.")
f("M36", [["M35"]], 10, "focus_generic_tankette", [MIL], [exp(10), pp(13)],
  "Blindados con licencia", "Licence-Built Armour", "Montaje local de vehículos blindados de Rusia o China.", "Local assembly of Russian or Chinese armoured vehicles.")
f("M37", [["M36"]], 10, "focus_generic_tank_assault", [MIL], [exp(15), pp(11)],
  "Modernizar los T-72", "Modernising the T-72s", "Visores nocturnos y blindaje adicional.", "Night sights and add-on armour.")
f("M38", [["M37"]], 10, "focus_generic_self_propelled_gun", [MIL], [exp(15), pp(11)],
  "Artillería autopropulsada", "Self-Propelled Artillery", "Piezas móviles para una estepa sin caminos.", "Mobile guns for a steppe without roads.")
f("M39", [["M13"]], 10, "focus_generic_camel_corps", [MIL, ARM], [exp(10), man(3000)],
  "Caballería de montaña del Altái", "Altai Mountain Cavalry", "Jinetes y camellos para el terreno más duro.", "Riders and camels for the harshest terrain.")
f("M40", [["M39"]], 10, "Generic_Partisan", [MIL], [exp(10), pp(11)],
  "Tropas de montaña y nieve", "Mountain and Snow Troops", "Esquíes y trineos en el norte.", "Skis and sleds in the north.")
f("M41", [["M11"]], 10, "focus_CHI_guerrilla_warfare", [MIL, MLAW], [exp(15), stab(0.02)],
  "Defensa móvil y guerrilla", "Mobile Defence and Guerrilla", "Un enemigo grande se pierde en una estepa grande.", "A large enemy gets lost in a large steppe.")
f("M42", [["M41"]], 10, "Generic_ENG_SAS", [MIL], [exp(20), pp(17)],
  "Fuerzas especiales", "Special Forces", "Un batallón pequeño y entrenado con los aliados.", "A small battalion trained with allies.")
f("M43", [["M42"]], 10, "cyberwarfare", [MIL, RES], [exp(10), pp(23)],
  "Ciberdefensa", "Cyber Defence", "Una unidad contra las intrusiones en las redes del Estado.", "A unit against intrusions into state networks.", avail="date > 2012.1.1")
f("M44", [["M10B"]], 10, "Generic_Soldiers_Defense", [MIL], [stab(0.02), pp(11)],
  "Fortificaciones del Gobi", "Gobi Fortifications", "Búnkeres en los pasos del sur.", "Bunkers on the southern passes.")
f("M45", [["M10A"]], 10, "ARM_peace_policy", [FOR, MIL], [exp(15), opin("USA", "mdr_mon_rel_15")],
  "Brigada de paz permanente", "Permanent Peace Brigade", "Una brigada lista para partir con la ONU.", "A brigade ready to leave with the UN.")
f("M46", [["M45"]], 10, "Generic_Female_Commander", [MIL, STA], [stab(0.02), pp(13)],
  "Mujeres en las fuerzas armadas", "Women in the Armed Forces", "Más mujeres en las misiones de la ONU.", "More women on the UN missions.")
f("M47", [["M21"], ["M38"], ["M43"]], 10, "Generic_Sun_Tzu", [MIL, STA], [idea("mdr_mon_modern_forces")],
  "Fuerzas armadas modernas", "Modern Armed Forces", "Pequeñas, móviles y bien entrenadas.", "Small, mobile and well trained.")
