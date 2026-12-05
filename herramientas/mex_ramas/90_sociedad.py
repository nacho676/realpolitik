# Society and identity branch: the Church, education, culture, the press, women's and LGBT rights, public health, earthquakes, football.
# Runs inside make_mexico.py.

# ---- spirits ----
idea_def("mdr_mex_guadalupe", "christian_idea", {"stability_factor": 0.04, "war_support_factor": 0.02},
         "Virgen de Guadalupe", "Virgin of Guadalupe", "La devoción que une a casi todos los mexicanos.", "The devotion that unites almost all Mexicans.")
idea_def("mdr_mex_church_state", "christian_idea", {"political_power_gain": 0.02, "stability_factor": 0.01},
         "Relación Iglesia-Estado", "Church-State Relations", "Las reformas de 1992 restablecieron relaciones con el Vaticano y reconocieron a las iglesias.", "The 1992 reforms restored ties with the Vatican and recognised the churches.")
idea_def("mdr_mex_santa_muerte", "narcos", {"stability_factor": -0.01},
         "Culto a la Santa Muerte", "Santa Muerte Cult", "Un culto popular que la Iglesia rechaza y el crimen adopta.", "A popular cult the Church rejects and crime adopts.")
idea_def("mdr_mex_unam", "public_service_investment_idea", {"research_speed_factor": 0.04, "stability_factor": 0.01},
         "La UNAM", "UNAM", "La mayor universidad de América Latina, con más de 350.000 alumnos.", "The largest university in Latin America, with over 350,000 students.")
idea_def("mdr_mex_education_reform", "public_service_investment_idea", {"research_speed_factor": 0.02, "stability_factor": -0.01},
         "Reforma educativa de 2013", "2013 Education Reform", "Evaluación de maestros y concurso de plazas, contra la resistencia del sindicato.", "Teacher evaluation and competition for posts, against union resistance.")
idea_def("mdr_mex_snte", "army_corruption", {"corruption_cost_factor": 0.04, "stability_factor": -0.01},
         "El sindicato de maestros", "The Teachers' Union", "Un sindicato con más de un millón de afiliados y un peso político enorme.", "A union of over a million members with enormous political weight.")
idea_def("mdr_mex_basic_education", "public_service_investment_idea", {"research_speed_factor": 0.02, "stability_factor": 0.02},
         "Educación básica universal", "Universal Basic Education", "Secundaria obligatoria y becas de transporte.", "Compulsory lower secondary and transport scholarships.")
idea_def("mdr_mex_conacyt", "public_service_investment_idea", {"research_speed_factor": 0.04},
         "Ciencia y tecnología: Conacyt", "Science and Technology: Conacyt", "Becas de posgrado y centros públicos de investigación.", "Graduate scholarships and public research centres.")
idea_def("mdr_mex_cine", "generic_tourism", {"political_power_gain": 0.02, "stability_factor": 0.02},
         "Nuevo cine mexicano", "New Mexican Cinema", "Cuarón, Iñárritu y del Toro ganan premios en Hollywood.", "Cuarón, Iñárritu and del Toro win awards in Hollywood.")
idea_def("mdr_mex_telenovelas", "generic_tourism", {"political_power_gain": 0.02, "tax_gain_multiplier_modifier": 0.01},
         "Telenovelas y música", "Telenovelas and Music", "El español de México se oye en cien países.", "Mexican Spanish is heard in a hundred countries.")
idea_def("mdr_mex_heritage", "generic_tourism", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.01},
         "Patrimonio cultural: Día de Muertos", "Cultural Heritage: Day of the Dead", "La UNESCO reconoce el Día de Muertos (2008) y la cocina mexicana (2010).", "UNESCO recognises the Day of the Dead (2008) and Mexican cuisine (2010).")
idea_def("mdr_mex_murals", "national_unity", {"stability_factor": 0.02, "political_power_gain": 0.01},
         "Herencia muralista", "Muralist Heritage", "Rivera, Orozco y Siqueiros siguen en los muros de la capital.", "Rivera, Orozco and Siqueiros are still on the capital's walls.")
idea_def("mdr_mex_press_danger", "generic_protest", {"stability_factor": -0.02, "political_power_gain": -0.01},
         "Periodistas asesinados", "Murdered Journalists", "Uno de los países más peligrosos para ejercer el periodismo.", "One of the most dangerous countries to practise journalism.")
idea_def("mdr_mex_pegasus", "spy_coup", {"political_power_gain": 0.03, "stability_factor": -0.03},
         "El escándalo Pegasus", "The Pegasus Scandal", "Un programa de espionaje israelí usado contra periodistas y activistas.", "An Israeli spyware used against journalists and activists.")
idea_def("mdr_mex_free_press", "democracy", {"stability_factor": 0.02, "corruption_cost_factor": -0.03},
         "Prensa protegida", "Protected Press", "Un mecanismo federal para proteger a periodistas y defensores.", "A federal mechanism to protect journalists and rights defenders.")
idea_def("mdr_mex_ni_una_menos", "well_balanced", {"stability_factor": 0.01, "political_power_gain": 0.02},
         "Movimiento feminista", "Feminist Movement", "Marchas masivas contra los feminicidios desde 2019.", "Mass marches against femicides since 2019.")
idea_def("mdr_mex_abortion", "well_balanced", {"stability_factor": 0.01, "political_power_gain": 0.01},
         "Despenalización del aborto", "Abortion Decriminalised", "La Suprema Corte declara inconstitucional penalizarlo en 2021.", "The Supreme Court declares criminal penalties unconstitutional in 2021.")
idea_def("mdr_mex_lgbt", "democracy", {"stability_factor": 0.01, "political_power_gain": 0.01},
         "Matrimonio igualitario", "Same-Sex Marriage", "La capital lo aprueba en 2009 y la Corte lo extiende a todo el país en 2015.", "The capital approves it in 2009 and the Court extends it nationwide in 2015.")
idea_def("mdr_mex_soda_tax", "fully_nationalized_healthcare", {"tax_gain_multiplier_modifier": 0.01, "monthly_population": 0.001},
         "Impuesto a los refrescos", "Soda Tax", "Una de las primeras tasas del mundo contra la obesidad.", "One of the world's first taxes against obesity.")
idea_def("mdr_mex_obesity", "fully_nationalized_healthcare", {"stability_factor": -0.01, "productivity_growth_modifier": -0.001},
         "Obesidad y diabetes", "Obesity and Diabetes", "Siete de cada diez adultos con sobrepeso.", "Seven out of ten adults overweight.")
idea_def("mdr_mex_quake_2017", "generic_protest", {"stability_factor": -0.02, "tax_gain_multiplier_modifier": -0.01},
         "Terremoto del 19 de septiembre", "The 19 September Earthquake", "El de 2017 mata a 370 personas en el centro del país.", "The 2017 one kills 370 people in the centre of the country.")
idea_def("mdr_mex_civil_protection", "MEX_The_Mexican_army_idea", {"stability_factor": 0.02},
         "Protección civil y alerta sísmica", "Civil Protection and Seismic Alert", "Sirenas, simulacros y construcciones más seguras.", "Sirens, drills and safer construction.")
idea_def("mdr_mex_world_cup", "generic_tourism", {"stability_factor": 0.03, "war_support_factor": 0.01, "tax_gain_multiplier_modifier": 0.01},
         "Copa del Mundo de 2026", "2026 World Cup", "México es sede junto con Estados Unidos y Canadá.", "Mexico is a host along with the United States and Canada.")
idea_def("mdr_mex_football", "generic_tourism", {"stability_factor": 0.02},
         "Pasión por el fútbol", "Football Passion", "El Tri y las Chivas, el América y los Pumas mueven al país.", "El Tri and Chivas, América and Pumas move the country.")
idea_def("mdr_mex_olympic_legacy", "generic_tourism", {"stability_factor": 0.01, "political_power_gain": 0.01},
         "Legado olímpico", "Olympic Legacy", "Juegos de 1968, la Plaza de las Tres Culturas y la memoria de Tlatelolco.", "The 1968 Games, the Plaza of the Three Cultures and the memory of Tlatelolco.")
idea_def("mdr_mex_unam_strike", "generic_protest", {"stability_factor": -0.02},
         "La huelga de la UNAM", "The UNAM Strike", "Casi diez meses de huelga en 1999 y 2000 contra el cobro de colegiaturas.", "Almost ten months of strike in 1999 and 2000 against tuition fees.")
idea_def("mdr_mex_internet", "internet_icon", {"research_speed_factor": 0.02, "productivity_growth_modifier": 0.002},
         "Internet para todos", "Internet for All", "Telecomunicaciones y banda ancha como derecho constitucional.", "Telecommunications and broadband as a constitutional right.")
idea_def("mdr_mex_humanist", "democracy", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Humanismo mexicano", "Mexican Humanism", "Una idea de nación que pone la dignidad de las personas en el centro.", "An idea of a nation that puts people's dignity at the centre.")
idea_def("mdr_mex_pope", "christian_idea", {"stability_factor": 0.02, "political_power_gain": 0.01},
         "Visitas papales", "Papal Visits", "Juan Pablo II, Benedicto XVI y Francisco recorren el país.", "John Paul II, Benedict XVI and Francis tour the country.")
idea_def("mdr_mex_youth", "Labor_Reform", {"stability_factor": 0.02, "productivity_growth_modifier": 0.002},
         "Jóvenes Construyendo el Futuro", "Youth Building the Future", "Un año de aprendiz pagado en empresas y talleres.", "A paid apprenticeship year in firms and workshops.")
idea_def("mdr_mex_mestizo", "national_unity", {"stability_factor": 0.03, "political_power_gain": 0.01},
         "Identidad mestiza", "Mestizo Identity", "Una nación de mezclas, orgullosa de sus raíces indígenas y españolas.", "A nation of blends, proud of its indigenous and Spanish roots.")

# ---- faith and church ----
f("I1", [], 5, "catholicism", [STA], [idea("mdr_mex_guadalupe"), stab(0.03)],
  "La Virgen de Guadalupe", "The Virgin of Guadalupe", "La Basílica recibe más peregrinos que cualquier otro santuario católico del mundo.",
  "The Basilica receives more pilgrims than any other Catholic shrine in the world.", ai=40)
f("I2", [["I1"]], 10, "Church_icon", [STA, POL], [idea("mdr_mex_church_state"), pp(13)],
  "Iglesia y Estado después de 1992", "Church and State After 1992", "Reformas que dan personalidad jurídica a las iglesias y permiten a los curas votar.",
  "Reforms that give legal personality to the churches and let priests vote.", ai=35)
f("I3", [["I2"]], 10, "Generic_Religious_Unity", [STA, DIP], [idea("mdr_mex_pope"), stab(0.02)],
  "Visitas de los papas", "Papal Visits", "Juan Pablo II en 2002, Benedicto XVI en 2012 y Francisco en 2016.",
  "John Paul II in 2002, Benedict XVI in 2012 and Francis in 2016.", avail="date > 2002.1.1", ai=40)
f("I4", [["I1"]], 10, "Generic_Cult_of_Reason", [STA, INT], [tidea("mdr_mex_santa_muerte", 3650), stab(-0.01)],
  "El culto a la Santa Muerte", "The Santa Muerte Cult", "Una devoción popular nacida en barrios pobres que crece pese al rechazo de la Iglesia.",
  "A popular devotion born in poor neighbourhoods that grows despite the Church's rejection.", ai=25)
f("I5", [["I3"]], 10, "Generic_Public_Works", [STA, EXP], [stab(0.02), pp(13)],
  "Caridad y albergues eclesiales", "Church Charity and Shelters", "Cáritas y las diócesis sostienen comedores y casas de migrantes.",
  "Cáritas and the dioceses run soup kitchens and migrant houses.", ai=25)
f("I6", [["I3"]], 10, "Generic_Pyramid", [STA], [stab(0.02), money(0.05)],
  "Peregrinación al Tepeyac", "The Tepeyac Pilgrimage", "Millones de fieles caminan el 12 de diciembre hacia la Villa.",
  "Millions of faithful walk to the Villa every 12 December.", ai=25)

# ---- education ----
f("I7", [], 5, "focus_generic_education", [STA, RES], [idea("mdr_mex_basic_education"), pp(19)],
  "La escuela pública: SEP", "The Public School: SEP", "La SEP educa a más de 30 millones de alumnos. México está entre los últimos de la OCDE en PISA.",
  "The SEP educates over 30 million pupils. Mexico is near the bottom of the OECD in PISA.", ai=40)
f("I8", [["I7"]], 10, "Generic_Tear_Paper", [STA, POL], [tidea("mdr_mex_unam_strike", 365), pp(-13)],
  "La huelga de la UNAM termina", "The UNAM Strike Ends", "En febrero de 2000 la policía entra en Ciudad Universitaria tras diez meses de paro.",
  "In February 2000 police enter University City after ten months of stoppage.", avail="date > 2000.1.1", ai=40)
f("I9", [["I8"]], 10, "education_reform", [STA, RES], [idea("mdr_mex_unam"), pp(13)],
  "La UNAM y la educación superior", "UNAM and Higher Education", "La mayor universidad de América Latina vuelve a abrir sus puertas.",
  "Latin America's largest university opens its doors again.", ai=35)
f("I10", [["I9"]], 10, "continuous_research", [STA, RES], [idea("mdr_mex_conacyt"), pp(13)],
  "Conacyt y los centros de investigación", "Conacyt and Research Centres", "Becas de posgrado y laboratorios públicos.",
  "Graduate scholarships and public laboratories.", ai=35)
f("I11", [["I7"]], 10, "Generic_Corporatism", [STA, COR], [idea("mdr_mex_snte"), corr_up()],
  "El sindicato de maestros", "The Teachers' Union", "La líder del SNTE controla plazas, votos y presupuestos durante dos décadas.",
  "The SNTE's leader controls posts, votes and budgets for two decades.", avail="date > 2003.1.1", ai=30)
f("I12", [["I11"]], 10, "education_reform", [STA, POL], [idea("mdr_mex_education_reform"), pp(19)],
  "Reforma educativa de 2013", "The 2013 Education Reform", "Evaluación de docentes y concurso de plazas: fin de las plazas heredadas.",
  "Teacher evaluation and competition for posts: an end to inherited posts.", avail="date > 2013.2.1", ai=45)
f("I13", [["I12"]], 10, "Generic_Tear_Paper", [STA, POL], [pp(-13), stab(-0.01)],
  "La detención de Elba Esther Gordillo", "The Arrest of Elba Esther Gordillo", "La lideresa del SNTE va presa en 2013 por desvío de fondos.",
  "The SNTE leader goes to jail in 2013 for diverting funds.", avail="date > 2013.2.26", ai=40)
f("I14", [["I9", "I10"]], 10, "focus_generic_education", [STA, RES], [pp(13), stab(0.02)],
  "Becas Benito Juárez", "Benito Juárez Scholarships", "Más de once millones de becarios de primaria a universidad.",
  "Over eleven million scholarship holders from primary school to university.", avail="date > 2019.1.1", ai=aim(30, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("I15", [["I14"]], 10, "Generic_Working_Class_Family", [STA, ECO], [idea("mdr_mex_youth"), money(-0.05)],
  "Jóvenes Construyendo el Futuro", "Youth Building the Future", "Un año de aprendiz pagado en empresas y talleres.",
  "A paid apprenticeship year in firms and workshops.", avail="date > 2019.1.1", ai=aim(30, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("I16", [["I10"]], 10, "economic_internet", [STA, RES], [idea("mdr_mex_internet"), build(CDMX, "internet_station")],
  "Internet como derecho", "Internet as a Right", "La reforma de 2013 declara el acceso a internet derecho constitucional.",
  "The 2013 reform declares internet access a constitutional right.", avail="date > 2013.6.1", ai=40)

# ---- culture and heritage ----
f("I17", [], 5, "Generic_Pyramid", [STA, POL], [idea("mdr_mex_mestizo"), stab(0.03)],
  "Una nación mestiza", "A Mestizo Nation", "La identidad oficial nace de la mezcla indígena y española.",
  "The official identity is born of the indigenous and Spanish blend.", ai=40)
f("I18", [["I17"]], 10, "ARM_greater_armenia_culture", [STA, POL], [idea("mdr_mex_murals"), stab(0.02)],
  "Muralismo y arte público", "Muralism and Public Art", "Rivera, Orozco y Siqueiros siguen en los muros de la capital.",
  "Rivera, Orozco and Siqueiros are still on the capital's walls.", ai=30)
f("I19", [["I18"]], 10, "economic_tourism", [STA, ECO], [idea("mdr_mex_heritage"), money(0.05)],
  "Patrimonio de la humanidad", "World Heritage", "El Día de Muertos (2008) y la cocina mexicana (2010) son patrimonio inmaterial de la UNESCO.",
  "The Day of the Dead (2008) and Mexican cuisine (2010) are UNESCO intangible heritage.", avail="date > 2008.1.1", ai=40)
f("I20", [["I18"]], 10, "USA_ministry_for_art_and_national_culture", [STA, POL], [idea("mdr_mex_cine"), pp(13)],
  "Nuevo cine mexicano", "New Mexican Cinema", "Cuarón, Iñárritu y del Toro ganan Oscares: el cine mexicano gana el mundo.",
  "Cuarón, Iñárritu and del Toro win Oscars: Mexican cinema wins the world.", avail="date > 2001.1.1", ai=35)
f("I21", [["I20"]], 10, "Generic_Hedonism", [STA, ECO], [idea("mdr_mex_telenovelas"), money(0.05)],
  "Telenovelas y música", "Telenovelas and Music", "Televisa, el mariachi y el reguetón con acento mexicano llegan a cien países.",
  "Televisa, mariachi and reggaeton with a Mexican accent reach a hundred countries.", ai=30)
f("I22", [["I17"]], 10, "olympics", [STA, DIP], [idea("mdr_mex_olympic_legacy"), stab(0.02)],
  "La herencia de 1968", "The 1968 Legacy", "Tlatelolco no se olvida. Las Olimpiadas son parte del orgullo y de la herida.",
  "Tlatelolco is not forgotten. The Olympics are part of the pride and of the wound.", ai=25)
f("I23", [["I22"]], 10, "Generic_Pyramid", [STA, DIP], [idea("mdr_mex_football"), stab(0.02)],
  "Fútbol: pasión nacional", "Football: National Passion", "El Tri, las Chivas, el América y los Pumas.",
  "El Tri, Chivas, América and Pumas.", ai=30)
f("I24", [["I23"]], 10, "focus_generic_conference", [STA, DIP], [idea("mdr_mex_world_cup"), opin("USA", "mdr_mex_rel_15"), opin("CAN", "mdr_mex_rel_15")],
  "Copa del Mundo de 2026", "The 2026 World Cup", "México inaugura el torneo en el Estadio Azteca con Estados Unidos y Canadá.",
  "Mexico opens the tournament at the Azteca Stadium with the United States and Canada.", avail="date > 2018.6.1", ai=40)
f("I25", [["I19"]], 10, "Generic_Major_City", [STA, ECO], [build(CDMX, "infrastructure"), stab(0.02)],
  "La Ciudad de México", "Mexico City", "Una de las ciudades más grandes del mundo, con más de veinte millones en su área.",
  "One of the world's biggest cities, with over twenty million in its area.", ai=30)
f("I26", [["I25"]], 10, "focus_generic_low_cost_housing", [STA, ECO], [build(CDMX, "industrial_complex"), stab(0.02)],
  "Vivienda social", "Social Housing", "El Infonavit financia casas para trabajadores formales.",
  "The Infonavit finances homes for formal workers.", ai=30)

# ---- press, civil society ----
f("I27", [["I17"]], 10, "internet_censorship", [STA, POL], [idea("mdr_mex_press_danger"), stab(-0.02)],
  "Periodistas asesinados", "Murdered Journalists", "Decenas de reporteros mueren cada década, casi siempre sin castigo.",
  "Dozens of reporters die each decade, almost always without punishment.", avail="date > 2005.1.1", ai=30)
f("I28", [["I27"]], 10, "Generic_Intelligence_Gathering", [STA, POL], [idea("mdr_mex_pegasus"), pp(-13)],
  "El escándalo Pegasus", "The Pegasus Scandal", "En 2017 se revela espionaje con software israelí contra periodistas y activistas.",
  "In 2017 spying with Israeli software against journalists and activists comes to light.", avail="date > 2017.6.1", ai=40)
f("I29", [["I28"]], 10, "free_internet", [STA, POL], [idea("mdr_mex_free_press"), stab(0.02)],
  "Mecanismo de protección a periodistas", "Journalists' Protection Mechanism", "Escoltas, alarmas y casas seguras para quienes denuncian.",
  "Escorts, alarms and safe houses for those who report.", avail="date > 2012.6.1", ai=30)
f("I30", [["I29"]], 10, "Generic_Policeman", [STA, POL], [stab(0.02), pp(13)],
  "Fiscalía especial para periodistas", "Special Prosecutor for Journalists", "Una unidad para investigar los crímenes contra la prensa.",
  "A unit to investigate crimes against the press.", ai=25)

# ---- women, LGBT, health, earthquakes ----
f("I31", [["I17"]], 10, "Generic_Working_Women", [STA, POL], [idea("mdr_mex_ni_una_menos"), pp(13)],
  "Movimiento feminista", "Feminist Movement", "Marchas masivas contra los feminicidios, con paro nacional de mujeres en 2020.",
  "Mass marches against femicides, with a national women's strike in 2020.", avail="date > 2016.6.1", ai=35)
f("I32", [["I31"]], 10, "Generic_Woman", [STA, POL], [idea("mdr_mex_abortion"), stab(0.01)],
  "Aborto despenalizado", "Abortion Decriminalised", "La Corte declara inconstitucional castigarlo en 2021.",
  "The Court declares it unconstitutional to punish it in 2021.", avail="date > 2021.9.1", ai=30)
f("I33", [["I31"]], 10, "Generic_Woman2", [STA, POL], [pp(13), stab(0.02)],
  "Ley Olimpia y violencia digital", "Olimpia Law and Digital Violence", "Se castiga la difusión de imágenes íntimas sin consentimiento.",
  "Sharing intimate images without consent is punished.", avail="date > 2020.1.1", ai=30)
f("I34", [["I17"]], 10, "Generic_Liberalism", [STA, POL], [idea("mdr_mex_lgbt"), pp(13)],
  "Matrimonio igualitario", "Same-Sex Marriage", "La Ciudad de México lo aprueba en 2009; la Suprema Corte lo extiende al país en 2015.",
  "Mexico City approves it in 2009; the Supreme Court extends it nationwide in 2015.", avail="date > 2009.12.1", ai=35)
f("I35", [["I17"]], 10, "generic_hospital2", [STA, EXP], [ev(9, 3), idea("mdr_mex_obesity"), stab(-0.01)],
  "Obesidad y diabetes", "Obesity and Diabetes", "México es de los países con más obesidad infantil.",
  "Mexico is among the countries with the most childhood obesity.", avail="date > 2009.4.25", ai=30)
f("I36", [["I35"]], 10, "health_care_reform", [STA, EXP], [idea("mdr_mex_soda_tax"), money(0.05)],
  "El impuesto a los refrescos", "The Soda Tax", "En 2014 se grava la comida chatarra y las bebidas azucaradas.",
  "In 2014 junk food and sugary drinks are taxed.", avail="date > 2014.1.1", ai=40)
f("I37", [["I36"]], 10, "generic_healthcare", [STA, EXP], [stab(0.02), pp(13)],
  "Etiquetado frontal de alimentos", "Front-of-Package Labelling", "Octágonos negros avisan del exceso de azúcar y grasa.",
  "Black octagons warn of excess sugar and fat.", avail="date > 2020.10.1", ai=30)
f("I38", [["I17"]], 10, "Generic_Red_Cross", [STA, INT], [tidea("mdr_mex_quake_2017", 730), ev(3, 3), stab(-0.03)],
  "El terremoto de 2017", "The 2017 Earthquake", "El 19 de septiembre de 2017 un sismo de 7,1 derriba edificios en la capital, 32 años después de 1985.",
  "On 19 September 2017 a 7.1 quake brings down buildings in the capital, 32 years after 1985.", avail="date > 2017.9.19", ai=40)
f("I39", [["I38"]], 10, "Generic_Public_Works", [STA, INT], [idea("mdr_mex_civil_protection"), build(CDMX, "infrastructure")],
  "Protección civil y alerta sísmica", "Civil Protection and Seismic Alert", "Sirenas, simulacros y reglas de construcción más estrictas.",
  "Sirens, drills and stricter building rules.", ai=40)
f("I40", [["I39", "I30"]], 10, "focus_generic_democratic_europe", [STA, POL], [idea("mdr_mex_humanist"), stab(0.03)],
  "Humanismo mexicano", "Mexican Humanism", "Una idea de país centrada en la dignidad de las personas y en la justicia social.",
  "An idea of the country centred on people's dignity and social justice.", ai=30)
f("I41", [["I24", "I21", "I40"]], 15, "focus_DEN_national_unity", [STA], [stab(0.06), pp(43), ws(0.03)],
  "Orgullo nacional", "National Pride", "Una nación que celebra su cultura, su pasado y su futuro.",
  "A nation that celebrates its culture, its past and its future.", ai=30)
