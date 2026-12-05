# New branch K: culture, religion, sport and tourism.
shortcut("K", "K1", "Cultura, fe y deporte", "Culture, Faith and Sport")
shortcut("KT", "K33", "Marca y turismo", "Brand and Tourism")

idea_def("mdr_mon_naadam_unesco", "farmers", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Naadam, patrimonio de la humanidad", "Naadam, World Heritage", "La fiesta de los tres juegos es patrimonio de la UNESCO.", "The festival of the three games is UNESCO heritage.")
idea_def("mdr_mon_sumo_pride", "national_unity", {"stability_factor": 0.02, "war_support_factor": 0.02},
         "Orgullo de los yokozuna", "Pride of the Yokozuna", "Luchadores mongoles en la cima del sumo japonés.", "Mongolian wrestlers at the top of Japanese sumo.")
idea_def("mdr_mon_throat_singing", "state_religion_buddhism", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "Canto difónico", "Throat Singing", "El khöömii, patrimonio inmaterial, se enseña en el conservatorio.", "Khöömii, intangible heritage, is taught at the conservatory.")
idea_def("mdr_mon_music_export", "CHI_new_culture_movement", {"tax_gain_multiplier_modifier": 0.02, "political_power_gain": 0.03},
         "Rock folk mongol", "Mongolian Folk Rock", "Grupos que mezclan morin khuur y guitarras llegan a Europa y América.", "Bands mixing the morin khuur with guitars reach Europe and America.")
idea_def("mdr_mon_tengerism", "temujin_heir", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Renacer del Tengerismo", "Tengerism Revival", "El culto del Cielo Azul vuelve junto al budismo.", "The cult of the Blue Sky returns beside Buddhism.")
idea_def("mdr_mon_olympic_pride", "well_balanced", {"stability_factor": 0.03, "war_support_factor": 0.02},
         "Medallas olímpicas", "Olympic Medals", "El oro de 2008 inició una racha.", "The 2008 gold started a run.")
idea_def("mdr_mon_blue_sky_brand", "bsh_tourism_idea", {"tax_gain_multiplier_modifier": 0.04, "stability_factor": 0.02},
         "Marca Cielo Azul Eterno", "Eternal Blue Sky Brand", "Mongolia, un destino con nombre propio.", "Mongolia, a destination with a name of its own.")
idea_def("mdr_mon_living_heritage", "CUB_touristhub", {"political_power_gain": 0.05, "stability_factor": 0.04, "tax_gain_multiplier_modifier": 0.03},
         "Patrimonio vivo", "Living Heritage", "Una cultura que se practica, no solo se exhibe.", "A culture that is practised, not just displayed.")

f("K1", [], 5, "Generic_Pyramid", [POL, INT], [pp(19), stab(0.02)],
  "Estrategia de cultura nacional", "National Culture Strategy", "Un plan para el patrimonio vivo de la estepa.", "A plan for the living heritage of the steppe.", ai=aim(25))

# festivals and sport tradition
f("K2", [["K1"]], 10, "Generic_Hedonism", [INT], [stab(0.03), pp(11)],
  "Tsagaan Sar", "Tsagaan Sar", "El Año Nuevo lunar, con leche, carne y regalos.", "The lunar new year, with milk, meat and gifts.")
f("K3", [["K1"]], 10, "focus_generic_horse_studs", [INT], [idea("mdr_mon_naadam_unesco")],
  "Naadam, patrimonio de la humanidad", "Naadam, World Heritage", "La UNESCO reconoce la fiesta de los tres juegos en 2010.", "UNESCO recognises the festival of the three games in 2010.", avail="date > 2010.1.1")
f("K4", [["K3"]], 10, "Generic_Soldier_Aiming", [INT, FOR], [idea("mdr_mon_sumo_pride"), opin("JAP", "mdr_mon_rel_15")],
  "Los yokozuna mongoles", "The Mongolian Yokozuna", "Asashoryu y Hakuho dominan el sumo japonés.", "Asashoryu and Hakuho dominate Japanese sumo.", avail="date > 2003.1.1")
f("K5", [["K4"]], 10, "Generic_Infantry_Training", [INT], [stab(0.02), man(2000)],
  "Academia de lucha bökh", "Bökh Wrestling Academy", "Un lugar para formar a los luchadores del futuro.", "A place to form the wrestlers of the future.")
f("K6", [["K3"]], 10, "Generic_Pilots", [INT], [stab(0.02), pp(11)],
  "Arquería y tiro a caballo", "Archery and Mounted Shooting", "El segundo de los tres juegos viejos, con equipos nacionales.", "The second of the three old games, with national teams.")
f("K7", [["K3"]], 10, "Generic_Child_Soldiers", [INT], [stab(0.02), pp(13)],
  "Seguridad de los niños jinetes", "Safety of Child Jockeys", "Cascos, edad mínima y cuidados médicos para los jockeys.", "Helmets, minimum age and medical care for the jockeys.")

# music, film, writing
f("K8", [["K1"]], 10, "Generic_Bell_Tolls", [INT], [idea("mdr_mon_throat_singing")],
  "Canto difónico khöömii", "Khöömii Throat Singing", "La UNESCO lo inscribe en 2010.", "UNESCO inscribes it in 2010.", avail="date > 2010.1.1")
f("K9", [["K8"]], 10, "focus_generic_university_1", [INT, RES], [pp(11), stab(0.02)],
  "Conservatorio de música tradicional", "Traditional Music Conservatory", "Aprender el morin khuur y el canto con maestros.", "Learning the morin khuur and singing from masters.")
f("K10", [["K9"]], 10, "Generic_Liberty_Calling", [INT, ECO], [idea("mdr_mon_music_export")],
  "El rock folk mongol", "Mongolian Folk Rock", "Grupos como The Hu llevan el sonido al mundo.", "Bands like The Hu take the sound abroad.", avail="date > 2018.1.1")
f("K11", [["K1"]], 10, "film_industry", [INT, ECO], [money(0.03), pp(13)],
  "Cine y televisión nacional", "National Film and Television", "Un fondo para películas y series propias.", "A fund for films and series of our own.")
f("K12", [["K11"]], 10, "film_industry2", [INT, FOR], [pp(11), stab(0.02)],
  "Festival de cine de Ulán Bator", "Ulaanbaatar Film Festival", "Estrenos y premios con jurados de otros países.", "Premieres and prizes with juries from other countries.")
f("K13", [["K11"]], 10, "Generic_Cincinnatus", [INT], [stab(0.02), ws(0.02)],
  "Series sobre Gengis y los kanes", "Series About Chinggis and the Khans", "Historia con presupuesto y caballos.", "History with a budget and horses.")
f("K14", [["K1"]], 10, "Generic_Ripping_Papers", [INT, RES], [pp(13), stab(0.02)],
  "Literatura y traducciones", "Literature and Translations", "Libros mongoles en otros idiomas y viceversa.", "Mongolian books in other languages and vice versa.")
f("K15", [["K14"]], 10, "cyber_server_pope", [INT, RES], [stab(0.02), pp(11)],
  "Biblioteca nacional digital", "National Digital Library", "Manuscritos antiguos escaneados y abiertos a todos.", "Old manuscripts scanned and open to everyone.")

# faith
f("K16", [["K1"]], 10, "Generic_Religious_Unity", [INT], [stab(0.03), pp(11)],
  "Libertad religiosa", "Religious Freedom", "Budistas, chamanes, cristianos y musulmanes pueden practicar.", "Buddhists, shamans, Christians and Muslims may practise.")
f("K17", [["K16"]], 10, "Generic_Iconoclasts", [INT], [idea("mdr_mon_tengerism")],
  "Renacer del Tengerismo", "Tengerism Revival", "El culto del Cielo Azul vuelve junto al budismo.", "The cult of the Blue Sky returns beside Buddhism.")
f("K18", [["K17"]], 10, "Generic_Pyramid", [INT], [stab(0.02), pp(13)],
  "Los túmulos ovoo", "The Ovoo Cairns", "Rutas de peregrinaje a montes sagrados.", "Pilgrimage routes to sacred mountains.")
f("K19", [["K16"]], 10, "Generic_Red_Crescent", [INT, FOR], [stab(0.02), opin("KAZ", "mdr_mon_rel_15")],
  "Mezquitas de Bayan-Ölgii", "Mosques of Bayan-Ölgii", "El islam kazajo del oeste tiene sus propios templos.", "The Kazakh Islam of the west has its own temples.")
f("K20", [["K16"]], 10, "buddhism", [INT], [stab(0.03), pp(13)],
  "Jóvenes monjes", "Young Monks", "Escuelas en Dashchoilin y Gandan para novicios.", "Schools at Dashchoilin and Gandan for novices.")
f("K21", [["K20"]], 10, "Generic_Piety", [INT, RES], [pp(17), stab(0.02)],
  "Imprimir el Kangyur", "Printing the Kangyur", "Una edición mongola de los textos budistas.", "A Mongolian edition of the Buddhist texts.")
f("K22", [["K20"]], 10, "Generic_Taj_Mahal", [ECO, INT], [money(0.05), stab(0.02)],
  "Peregrinos de Erdene Zuu", "Pilgrims at Erdene Zuu", "Turismo religioso hacia el primer monasterio de la estepa.", "Religious tourism to the steppe's first monastery.")

# sport
f("K23", [["K1"]], 10, "Generic_Female_Commander", [INT], [idea("mdr_mon_olympic_pride")],
  "El oro olímpico de 2008", "The 2008 Olympic Gold", "El primer oro de Mongolia, en judo, en Pekín.", "Mongolia's first gold, in judo, in Beijing.", avail="date > 2008.8.1")
f("K24", [["K23"]], 10, "Generic_Morale_Bonus_Focus", [INT], [stab(0.02), man(2000)],
  "Judo y boxeo", "Judo and Boxing", "Academias en cada aimag.", "Academies in every aimag.")
f("K25", [["K24"]], 10, "Generic_Female_Spies", [INT], [stab(0.02), pp(11)],
  "Medallas en Tokio 2020", "Medals at Tokyo 2020", "Mongolia vuelve con cuatro medallas.", "Mongolia returns with four medals.", avail="date > 2021.8.1")
f("K26", [["K23"]], 10, "construction2", [INT, ECO], [stab(0.02), build(E, "infrastructure")],
  "Pista de hielo y centro de esquí", "Ice Rink and Ski Centre", "Un lugar de entrenamiento en Gachuurt.", "A training place at Gachuurt.")
f("K27", [["K26"]], 10, "focus_generic_conference", [FOR, INT], [pp(17), stab(0.02)],
  "Candidatura a los Juegos de la Juventud", "Youth Games Bid", "Mongolia quiere ser sede de un evento regional.", "Mongolia wants to host a regional event.")
f("K28", [["K1"]], 10, "Generic_Sun_Tzu", [INT], [pp(11), stab(0.02)],
  "Ajedrez y juegos de mesa", "Chess and Board Games", "Una escuela de ajedrez en cada colegio.", "A chess school in every school.")

# food
f("K29", [["K1"]], 10, "focus_generic_sheep", [INT, ECO], [stab(0.02), money(0.03)],
  "Cocina de la estepa", "Steppe Cuisine", "Buuz, khuushuur y airag con una norma de calidad.", "Buuz, khuushuur and airag with a quality standard.")
f("K30", [["K29"]], 10, "economic_wine", [ECO], [money(0.05), pp(-11)],
  "Marcas de vodka y de leche de yegua", "Vodka and Mare's Milk Brands", "Una industria de bebidas con marca propia.", "A drinks industry with a brand of its own.")
f("K31", [["K29"]], 10, "Generic_Cotton_Farming", [INT, ECO], [stab(0.02), pp(11)],
  "Festivales gastronómicos", "Food Festivals", "Una semana de cocina en cada aimag.", "A cuisine week in every aimag.")

# tourism and brand
f("K33", [["K1"]], 10, "economic_tourism", [ECO, INT], [idea("mdr_mon_blue_sky_brand")],
  "Marca Cielo Azul Eterno", "Eternal Blue Sky Brand", "Mongolia, un destino con nombre propio.", "Mongolia, a destination with a name of its own.")
f("K34", [["K33"]], 10, "Generic_Ripping_Papers", [ECO], [money(0.05), stab(0.01)],
  "Visa electrónica", "E-Visa", "Un permiso por internet en 48 horas.", "A permit online within 48 hours.", avail="date > 2013.1.1")
f("K35", [["K34"]], 10, "generic_airport_icon", [ECO, FOR], [money(0.07), pp(11)],
  "Visita Mongolia", "Visit Mongolia", "Una campaña con vuelos directos a varios países.", "A campaign with direct flights from several countries.", avail="date > 2015.1.1")
f("K36", [["K33"]], 10, "Generic_Conquistador", [ECO, INT], [money(0.05), stab(0.02)],
  "La ruta de Gengis Kan", "The Chinggis Khan Route", "Khentii y la montaña sagrada Burkhan Khaldun, patrimonio en 2015.", "Khentii and the sacred mountain Burkhan Khaldun, heritage in 2015.", avail="date > 2015.1.1")
f("K37", [["K36"]], 10, "Generic_Caesar", [ECO], [money(0.05), pp(11)],
  "El circuito del Gobi", "The Gobi Circuit", "Dunas, dinosaurios y camellos.", "Dunes, dinosaurs and camels.")
f("K38", [["K37"]], 10, "Generic_Support_Equipment", [ECO, RES], [stab(0.02), pp(17)],
  "Repatriar los dinosaurios", "Repatriating the Dinosaurs", "Fósiles que salieron del país vuelven a un museo propio.", "Fossils that left the country return to a museum of our own.")

# science and heritage
f("K39", [["K1"]], 10, "economic_sciencer", [RES], [pp(13), stab(0.02)],
  "Academia de ciencias", "Academy of Sciences", "Historiadores y arqueólogos con presupuesto propio.", "Historians and archaeologists with a budget of their own.")
f("K40", [["K39"]], 10, "Generic_Spy_Sabotage", [RES], [pp(13), stab(0.02)],
  "Arqueología de los kanes", "Archaeology of the Khans", "Búsquedas en Khentii y en el Orkhon.", "Searches in Khentii and the Orkhon.")
f("K41", [["K40"]], 10, "Generic_Divine_Right", [RES, INT], [pp(17), stab(0.03)],
  "El misterio de la tumba de Gengis", "The Mystery of Chinggis's Tomb", "Nadie sabe dónde está, y es mejor así.", "No one knows where it is, and it is better so.")
f("K42", [["K1"]], 10, "education_priv", [RES], [pp(11), stab(0.02)],
  "Becas Gengis", "Chinggis Scholarships", "Estudiantes mongoles en las mejores universidades del mundo.", "Mongolian students at the world's best universities.")
f("K43", [["K42"]], 10, "focus_generic_university_2", [RES, FOR], [pp(13), opin("ENG", "mdr_mon_rel_15")],
  "Intercambio con Oxford y Seúl", "Exchange with Oxford and Seoul", "Alianzas de universidades en dos continentes.", "University alliances across two continents.")

f("K44", [["K10"], ["K22"], ["K25"], ["K38"]], 10, "Generic_Crown_Box", [INT, STA], [idea("mdr_mon_living_heritage")],
  "Una cultura viva", "A Living Culture", "Una cultura que se practica, no solo se exhibe.", "A culture that is practised, not just displayed.", ai=aim(15))
