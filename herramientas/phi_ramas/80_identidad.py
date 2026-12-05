# Identity and society branch: the Church, reproductive health, Muslim and indigenous Filipinos, language and schooling, health,
# diaspora, tourism, press and culture.
idea_def("church_influence", "christian_idea", {"stability_factor": 0.03, "political_power_gain": 0.02, "research_speed_factor": -0.01},
         "Influencia de la Iglesia", "Church Influence", "El 80% es católico y los obispos pesan en cada ley moral.", "80% are Catholic and the bishops weigh on every moral law.")
idea_def("rh_law", "health_care2", {"stability_factor": 0.02, "monthly_population": -0.01, "political_power_gain": -0.02},
         "Ley de Salud Reproductiva", "Reproductive Health Law", "La ley de 2012 da anticonceptivos y educación sexual; la Iglesia protesta 14 años.", "The 2012 law gives contraceptives and sex education; the Church protests for 14 years.")
idea_def("pro_life", "christian_idea", {"stability_factor": 0.02, "monthly_population": 0.01, "research_speed_factor": -0.01},
         "Posición provida", "Pro-Life Position", "Se respalda la postura de los obispos y no hay anticonceptivos públicos.", "The bishops' position is backed and there are no public contraceptives.")
idea_def("ipra", "farmers", {"stability_factor": 0.02, "political_power_gain": 0.01},
         "Derechos indígenas (IPRA)", "Indigenous Rights (IPRA)", "La ley de 1997 reconoce el dominio ancestral de los pueblos de montaña.", "The 1997 law recognises the ancestral domain of mountain peoples.")
idea_def("mother_tongue", "well_balanced", {"research_speed_factor": 0.02, "stability_factor": 0.01},
         "Educación en lengua materna", "Mother-Tongue Education", "Desde 2012 se enseña en lengua local los tres primeros años.", "Since 2012 the first three grades are taught in the local language.")
idea_def("k12", "research_bonus", {"research_speed_factor": 0.03, "stability_factor": 0.01, "consumer_goods_factor": 0.01},
         "K-12", "K-12", "Dos años más de escuela, desde 2013, para alinear con el resto del mundo.", "Two more school years, from 2013, to align with the rest of the world.")
idea_def("free_college", "research_minstry", {"research_speed_factor": 0.04, "stability_factor": 0.02, "consumer_goods_factor": 0.01},
         "Universidad gratuita", "Free College", "La ley de 2017 eliminó la matrícula en universidades estatales.", "A 2017 law removed tuition at state universities.")
idea_def("uhc", "health_care", {"stability_factor": 0.03, "monthly_population": 0.01},
         "Cobertura universal de salud", "Universal Health Coverage", "La ley de 2019 inscribe a todo filipino en PhilHealth.", "A 2019 law enrols every Filipino in PhilHealth.")
idea_def("tourism_push", "tourism", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": 0.01},
         "Más divertido en Filipinas", "It's More Fun in the Philippines", "La campaña de 2012 sube el turismo a 8 millones al año.", "The 2012 campaign raises tourism to 8 million a year.")
idea_def("boracay", "economy_housing", {"tax_gain_multiplier_modifier": -0.01, "mdr_pollution_factor": -0.02},
         "Boracay limpia", "Cleaned Boracay", "En 2018 la isla cerró seis meses para limpiar sus aguas.", "In 2018 the island closed for six months to clean its waters.")
idea_def("press_freedom", "internet_icon", {"stability_factor": 0.02, "political_power_gain": -0.01, "research_speed_factor": 0.01},
         "Prensa libre", "Free Press", "Una prensa ruidosa, con periodistas amenazados y premios internacionales.", "A noisy press, with threatened journalists and international prizes.")
idea_def("pop_culture", "national_unity", {"political_power_gain": 0.02, "stability_factor": 0.02},
         "Cultura popular filipina", "Filipino Pop Culture", "Pacquiao, concursos de belleza, teleseries y música hacen país.", "Pacquiao, beauty pageants, soap operas and music build a country.")
idea_def("diaspora", "migration_open_borders", {"political_power_gain": 0.02, "tax_gain_multiplier_modifier": 0.01},
         "La diáspora filipina", "The Filipino Diaspora", "Diez millones de filipinos en 170 países.", "Ten million Filipinos in 170 countries.")
idea_def("sulu_claim", "Autonomy1", {"political_power_gain": 0.01, "stability_factor": -0.01},
         "La reclamación sobre Sabah", "The Sabah Claim", "Una vieja reclamación del sultanato de Sulu sobre el norte de Borneo, hoy en pausa.", "An old claim by the Sultanate of Sulu to North Borneo, now on hold.")
idea_def("bayanihan", "national_unity", {"stability_factor": 0.03, "political_power_gain": 0.01},
         "Bayanihan", "Bayanihan", "Un viejo ideal de ayuda comunitaria que se activa en cada desastre.", "An old ideal of community help that activates in every disaster.")
idea_def("covid_response", "health_care2", {"stability_factor": -0.02, "consumer_goods_factor": 0.02},
         "Confinamiento más largo de Asia", "Asia's Longest Lockdown", "Manila pasó más de 400 días en alguna forma de cuarentena.", "Manila spent over 400 days in some form of lockdown.")
idea_def("urban_planning", "economy_housing", {"production_speed_buildings_factor": 0.02, "consumer_goods_factor": -0.01},
         "Gran Manila ordenada", "Orderly Greater Manila", "Metro, buses y vivienda cerca del trabajo.", "Metro, buses and housing near work.")

f("I1", [], "catholicism", [STA], [idea("mdr_phi_church_influence"), stab(0.03)],
  "Una nación católica", "A Catholic Nation",
  "Filipinas y Timor Oriental son los dos países de mayoría católica en Asia. La Iglesia tuvo un rol central en EDSA I y II.", "The Philippines and East Timor are Asia's two Catholic-majority countries. The Church played a central role in EDSA I and II.", ai=35)
f("I2", [["I1"]], "Generic_Piety", [STA, POL], [stab(0.02), pp(17)],
  "La Iglesia y la política", "The Church and Politics",
  "Los obispos hablan de elecciones, pena de muerte y divorcio.", "Bishops speak on elections, the death penalty and divorce.")
f("I3A", [["I2"]], "generic_healthcare", [STA, POL], [idea("mdr_phi_rh_law"), stab(0.02), party(P_LP, 0.03)],
  "Ley de Salud Reproductiva", "Reproductive Health Law",
  "La Ley 10354 se aprueba en diciembre de 2012 tras 14 años de debate y se valida en 2014.", "Law 10354 passes in December 2012 after 14 years of debate and is upheld in 2014.", mutex=("I3B",), avail="date > 2012.12.1", ai=aim(25))
f("I3B", [["I2"]], "Church_icon", [STA, POL], [idea("mdr_phi_pro_life"), stab(0.02), party(P_LAKAS, 0.03)],
  "Posición provida", "Pro-Life Position",
  "Los obispos ganan: no hay ley de salud reproductiva.", "The bishops win: there is no reproductive health law.", mutex=("I3A",), ai=aim(8))
f("I4", [["I1"]], "Generic_Working_Class_Family", [STA], [stab(0.02), man(3000)],
  "Familia y bayanihan", "Family and Bayanihan",
  "La familia extendida cuida a ancianos y a niños mientras los padres trabajan fuera.", "The extended family cares for the elderly and children while parents work abroad.")
f("I5", [["I4"]], "focus_generic_childcare", [STA], [idea("mdr_phi_bayanihan"), pp(11)],
  "Ayuda comunitaria", "Community Help",
  "Cada barrio tiene un comité para desastres y festividades.", "Each neighbourhood has a committee for disasters and festivals.")
# Muslim Filipinos and indigenous peoples
f("I10", [["I1"]], "islam", [STA, INT], [stab(0.02), milf(-1)],
  "Los moros dentro de la nación", "Moros Inside the Nation",
  "Cinco millones de musulmanes viven en Mindanao y Sulu; su historia como sultanatos es previa a la colonia española.", "Five million Muslims live in Mindanao and Sulu; their history as sultanates predates Spanish colonisation.")
f("I11", [["I10"]], "islam_laws", [STA], [stab(0.02), pp(13)],
  "Cortes de la sharía", "Shari'a Courts",
  "Los códigos de estatus personal musulmán funcionan junto con la ley civil.", "Muslim personal-status codes operate alongside civil law.")
f("I12", [["I10"]], "Generic_Religious_Unity", [STA, DIP], [opin("MAY", "mdr_phi_rel_15"), idea("mdr_phi_sulu_claim")],
  "La reclamación sobre Sabah", "The Sabah Claim",
  "Una vieja reclamación del sultanato de Sulu sobre el norte de Borneo, con un litigio internacional hasta 2022.", "An old claim by the Sultanate of Sulu to North Borneo, with international litigation until 2022.", avail="date > 2013.2.1")
f("I13", [["I1"]], "farms_red_barn", [STA, INT], [idea("mdr_phi_ipra"), stab(0.02)],
  "Pueblos indígenas", "Indigenous Peoples",
  "La Ley IPRA de 1997 reconoce dominios ancestrales en la Cordillera y en Mindanao.", "The 1997 IPRA law recognises ancestral domains in the Cordillera and Mindanao.")
f("I14", [["I13"]], "focus_generic_mountain_troops", [STA], [build(CORDILLERA, "infrastructure"), stab(0.01)],
  "Cordillera autónoma", "Cordillera Autonomy",
  "Dos plebiscitos (1990, 1998) rechazaron la autonomía; sus líderes buscan un tercero.", "Two plebiscites (1990, 1998) rejected autonomy; its leaders seek a third.")
# language and school
f("I20", [["I1"]], "focus_generic_education", [STA, RES], [idea("mdr_phi_mother_tongue"), pp(11)],
  "Filipino y lenguas regionales", "Filipino and Regional Languages",
  "Filipino, inglés y 130 lenguas locales: las escuelas deben elegir a qué hablarle a los niños.", "Filipino, English and 130 local languages: schools must choose how to speak to children.", avail="date > 2009.1.1")
f("I21", [["I20"]], "focus_generic_university_1", [STA, RES], [idea("mdr_phi_k12"), stab(-0.01)],
  "Educación K-12", "K-12 Education",
  "La Ley de 2013 añade el jardín de infantes y dos años de secundaria: se alinea con el resto del mundo.", "The 2013 law adds kindergarten and two years of high school: it aligns with the rest of the world.", avail="date > 2013.5.1", ai=aim(25))
f("I22", [["I21"]], "focus_generic_university_2", [STA, RES], [idea("mdr_phi_free_college"), money(-0.07)],
  "Universidad gratuita", "Free College",
  "La Ley 10931 de 2017 elimina la matrícula en 112 universidades estatales.", "Law 10931 of 2017 removes tuition at 112 state universities.", avail="date > 2017.8.1", ai=aim(20))
f("I23", [["I22"]], "focus_generic_university_3", [RES, STA], [stab(0.02), pp(11)],
  "Ciencia y tecnología", "Science and Technology",
  "Becas del DOST para estudiar ingeniería y ciencias; la fuga de talento sigue.", "DOST scholarships to study engineering and science; brain drain continues.")
f("I24", [["I21"]], "Generic_Woman", [STA], [stab(0.02), pp(11)],
  "Escuelas con comedores", "Schools with Canteens",
  "Programas de alimentación reducen la desnutrición en escuelas públicas.", "Feeding programmes reduce malnutrition in public schools.")
f("I25", [["I20"]], "focus_generic_commission", [STA], [stab(0.01), pp(11)],
  "Bibliotecas y aprendizaje a distancia", "Libraries and Distance Learning",
  "Plataformas de aprendizaje remoto llegan a islas pequeñas.", "Remote-learning platforms reach small islands.", avail="date > 2020.3.1")
# health
f("I30", [["I1"]], "generic_healthcare", [STA], [stab(0.02), pp(11)],
  "Seguro de salud PhilHealth", "PhilHealth Health Insurance",
  "Desde 1995 un seguro estatal cubre a empleados, jubilados y pobres.", "Since 1995 a state insurance covers employees, retirees and the poor.", ai=30)
f("I31", [["I30"]], "generic_hospital", [STA], [idea("mdr_phi_uhc"), money(-0.07)],
  "Ley de cobertura universal", "Universal Health Coverage Law",
  "La ley de 2019 inscribe automáticamente a todos los filipinos y financia con impuestos al tabaco.", "The 2019 law enrols all Filipinos automatically and funds itself with tobacco taxes.", avail="date > 2019.2.1")
f("I32", [["I31"]], "Generic_Red_Cross", [STA], ["country_event = { id = mdr_phi.13 days = 1 }"],
  "La respuesta a la pandemia", "The Pandemic Response",
  "Una de las cuarentenas más largas del mundo y una vacunación lenta al comienzo.", "One of the world's longest lockdowns and a slow start to vaccination.", avail="date > 2020.3.15")
f("I33", [["I30"]], "Generic_Working_Class_Family", [STA], [stab(0.02), man(2000)],
  "Médicos y enfermeras", "Doctors and Nurses",
  "Filipinas forma enfermeras para el mundo; la fuga deja hospitales con falta de personal.", "The Philippines trains nurses for the world; the drain leaves hospitals short of staff.")
# tourism, press, culture
f("I40", [["I1"]], "Tourism_is_our_oil", [ECO, STA], [idea("mdr_phi_tourism_push"), money(0.05)],
  "Más divertido en Filipinas", "It's More Fun in the Philippines",
  "La campaña de 2012 usa playas, buceo y fiestas: 8 millones de turistas en 2019.", "The 2012 campaign uses beaches, diving and fiestas: 8 million tourists in 2019.", avail="date > 2012.1.1", ai=30)
f("I41", [["I40"]], "economic_tourism", [ECO, ENV], [idea("mdr_phi_boracay"), money(0.03)],
  "Boracay cerrada", "Boracay Closed",
  "En 2018 la isla se cierra seis meses por aguas negras y construcciones ilegales.", "In 2018 the island closes for six months over sewage and illegal construction.", avail="date > 2018.4.1")
f("I42", [["I1"]], "Generic_Ripping_Papers", [STA, POL], [idea("mdr_phi_press_freedom"), pp(11)],
  "Prensa libre y ruidosa", "A Free and Noisy Press",
  "Filipinas tiene una de las prensas más animadas y peligrosas de Asia.", "The Philippines has one of Asia's liveliest and most dangerous presses.")
f("I43", [["I42"]], "Generic_Liberty_Calling", [STA, POL], [stab(0.02), "mdr_phi_media_step_down = yes"],
  "El Nobel de la Paz de 2021", "The 2021 Nobel Peace Prize",
  "Maria Ressa gana el premio compartido con Dmitri Muratov por defender la libertad de expresión.", "Maria Ressa shares the prize with Dmitry Muratov for defending freedom of expression.", avail="date > 2021.10.8")
f("I44", [["I1"]], "Generic_Major_City", [STA], [idea("mdr_phi_pop_culture"), stab(0.02)],
  "Cultura popular y deporte", "Pop Culture and Sport",
  "Pacquiao, concursos de belleza, teleseries y música hacen país.", "Pacquiao, beauty pageants, soap operas and music build a country.", ai=30)
f("I45", [["I44"]], "Generic_Working_Women", [STA], [stab(0.02), ws(0.02)],
  "Los Juegos del Sudeste Asiático de 2019", "The 2019 Southeast Asian Games",
  "Manila acoge los juegos y gana la tabla de medallas, con polémicas de organización.", "Manila hosts the games and tops the medals, with organisational controversies.", avail="date > 2019.11.1")
f("I46", [["I1"]], "Generic_Cult_of_Reason", [STA], [idea("mdr_phi_diaspora"), pp(11)],
  "La diáspora", "The Diaspora",
  "Diez millones de filipinos en 170 países sostienen lazos con su tierra.", "Ten million Filipinos in 170 countries maintain ties with their homeland.")
f("I47", [["I46"]], "Generic_Major_City", [STA, DIP], [opin("USA", "mdr_phi_rel_15"), opin("CAN", "mdr_phi_rel_15"), pp(11)],
  "Votar desde el extranjero", "Voting from Abroad",
  "La ley de 2003 permite a los trabajadores en el exterior votar en elecciones nacionales.", "The 2003 law lets workers abroad vote in national elections.", avail="date > 2003.2.1")
f("I48", [["I1"]], "Generic_Major_City", [STA, ECO], [idea("mdr_phi_urban_planning"), build(MANILA, "infrastructure")],
  "El tráfico de Manila", "Manila Traffic",
  "El tráfico cuesta miles de millones de pesos al año: metro, buses de tránsito rápido y trabajo remoto.", "Traffic costs billions of pesos a year: metro, bus rapid transit and remote work.", ai=30)
f("I49", [["I48"]], "generic_housing", [STA, ECO], [stab(0.02), money(-0.05)],
  "Vivienda cerca del trabajo", "Housing Near Work",
  "Un programa de vivienda en altura en vez de barrios marginales en la periferia.", "A programme of high-rise housing instead of slums on the periphery.")
f("I50", [["I48", "I49"]], "Generic_Public_Works", [STA, ECO], [growth(), stab(0.02)],
  "Ciudad conectada", "A Connected City",
  "Una red de trenes y buses que conecta a diez millones de personas.", "A rail and bus network connecting ten million people.")
