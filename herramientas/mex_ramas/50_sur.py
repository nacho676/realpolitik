# South branch: Chiapas and the Zapatistas, indigenous rights, poverty programmes, Oaxaca and Guerrero, the Central American neighbours.
# Runs inside make_mexico.py.

# ---- spirits ----
idea_def("mdr_mex_ezln", "revolutionary_army", {"stability_factor": -0.02, "political_power_gain": -0.01},
         "El EZLN en las montañas", "The EZLN in the Mountains", "Desde 1994 el Ejército Zapatista controla comunidades de la selva Lacandona.", "Since 1994 the Zapatista Army controls communities in the Lacandon jungle.")
idea_def("mdr_mex_san_andres", "democracy", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Acuerdos de San Andrés", "San Andrés Accords", "Autonomía, tierras y cultura para los pueblos indígenas, acordadas con el EZLN.", "Autonomy, land and culture for indigenous peoples, agreed with the EZLN.")
idea_def("mdr_mex_indigenous_law", "national_unity", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Ley indígena de 2001", "The 2001 Indigenous Law", "Reforma constitucional que reconoce a los pueblos indígenas, aunque menos de lo que pidieron.", "A constitutional reform that recognises indigenous peoples, though less than they asked.")
idea_def("mdr_mex_caravan", "national_unity", {"stability_factor": 0.02},
         "Marcha del color de la tierra", "March of the Color of the Earth", "Marcos y los comandantes zapatistas hablan ante el Congreso en 2001.", "Marcos and the Zapatista commanders speak before Congress in 2001.")
idea_def("mdr_mex_oportunidades", "Labor_Reform", {"stability_factor": 0.03, "tax_gain_multiplier_modifier": -0.01},
         "Oportunidades", "Oportunidades", "Pagos a madres que mandan a los hijos a la escuela y al centro de salud.", "Payments to mothers who send children to school and to the health centre.")
idea_def("mdr_mex_seguro_popular", "fully_nationalized_healthcare", {"stability_factor": 0.03, "monthly_population": 0.002},
         "Seguro Popular", "Seguro Popular", "Seguro de salud para quienes no tienen empleo formal.", "Health insurance for those without formal jobs.")
idea_def("mdr_mex_insabi", "fully_nationalized_healthcare", {"stability_factor": 0.03, "tax_gain_multiplier_modifier": -0.01},
         "Salud para el bienestar", "Health for Wellbeing", "Atención gratuita para quienes no tienen seguridad social.", "Free care for those without social security.")
idea_def("mdr_mex_appo", "generic_protest", {"stability_factor": -0.04},
         "La rebelión de Oaxaca", "The Oaxaca Rebellion", "Maestros y organizaciones toman la capital del estado durante meses en 2006.", "Teachers and organisations hold the state capital for months in 2006.")
idea_def("mdr_mex_cnte", "generic_protest", {"stability_factor": -0.02, "political_power_gain": -0.01},
         "La CNTE", "The CNTE", "La disidencia magisterial bloquea carreteras en Oaxaca, Chiapas y Guerrero.", "Teacher dissidents block highways in Oaxaca, Chiapas and Guerrero.")
idea_def("mdr_mex_indigenous_languages", "national_unity", {"stability_factor": 0.02, "political_power_gain": 0.01},
         "Lenguas indígenas oficiales", "Official Indigenous Languages", "68 lenguas nacionales: se enseñan y se usan en juzgados.", "68 national languages: taught and used in courts.")
idea_def("mdr_mex_ppp", "generic_trade", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": 0.01},
         "Plan Puebla-Panamá", "Puebla-Panama Plan", "Carreteras, puertos y electricidad para el sur de México y Centroamérica.", "Roads, ports and electricity for southern Mexico and Central America.")
idea_def("mdr_mex_mesoamerica", "generic_trade", {"tax_gain_multiplier_modifier": 0.02, "political_power_gain": 0.01},
         "Proyecto Mesoamérica", "Mesoamerica Project", "Un fondo de desarrollo con Colombia y los países centroamericanos.", "A development fund with Colombia and the Central American countries.")
idea_def("mdr_mex_epr", "revolutionary_army", {"stability_factor": -0.02},
         "Guerrilla en Guerrero", "Guerrero Guerrillas", "El EPR y otros grupos armados actúan en la sierra.", "The EPR and other armed groups operate in the sierra.")
idea_def("mdr_mex_sembrando", "farmers", {"stability_factor": 0.03, "productivity_growth_modifier": 0.002},
         "Sembrando Vida", "Sowing Life", "Pagos mensuales a campesinos que plantan árboles frutales y maderables.", "Monthly payments to farmers who plant fruit and timber trees.")
idea_def("mdr_mex_south_investment", "construct_factory", {"productivity_growth_modifier": 0.003, "stability_factor": 0.02},
         "Desarrollo del sur-sureste", "South-Southeast Development", "Parques industriales, trenes y puertos para el atraso histórico del sur.", "Industrial parks, trains and ports for the south's historic backwardness.")
idea_def("mdr_mex_autonomy", "democracy", {"stability_factor": 0.03, "political_power_gain": -0.01},
         "Municipios autónomos", "Autonomous Municipalities", "Caracoles y Juntas de Buen Gobierno: la autonomía zapatista funciona.", "Caracoles and Good Government Councils: Zapatista autonomy works.")
idea_def("mdr_mex_south_repression", "generic_military_junta", {"stability_factor": -0.02, "army_org_factor": 0.02},
         "Mano dura en la selva", "Crackdown in the Jungle", "Más cuarteles y patrullas contra las comunidades rebeldes.", "More barracks and patrols against rebel communities.")
idea_def("mdr_mex_afro", "national_unity", {"stability_factor": 0.01, "political_power_gain": 0.01},
         "Pueblo afromexicano", "Afro-Mexican People", "Reconocimiento constitucional en 2019 a las comunidades de la Costa Chica.", "Constitutional recognition in 2019 of the communities of the Costa Chica.")
idea_def("mdr_mex_education_south", "farmers", {"stability_factor": 0.02, "research_speed_factor": 0.01},
         "Escuelas del sur", "Southern Schools", "Escuelas bilingües y universidades interculturales.", "Bilingual schools and intercultural universities.")
idea_def("mdr_mex_tarahumara", "national_unity", {"stability_factor": 0.01},
         "Sierra Tarahumara", "Sierra Tarahumara", "Programas para los rarámuri entre el narco y la sequía.", "Programmes for the Rarámuri amid narco violence and drought.")
idea_def("mdr_mex_hurricanes", "generic_protest", {"stability_factor": -0.02, "tax_gain_multiplier_modifier": -0.02},
         "Huracanes en el sureste", "Southeast Hurricanes", "Stan, Wilma, Otis y Beryl dejan ciudades y puertos arrasados.", "Stan, Wilma, Otis and Beryl leave cities and ports wrecked.")

# ---- trunk ----
f("S1", [], 5, "MEX_Socialism_in_rural_areas", [STA, INT], [idea("mdr_mex_ezln"), pp(19)],
  "El EZLN y Chiapas", "The EZLN and Chiapas", "El 1 de enero de 1994 se alzaron en armas. En 2000 siguen en las montañas, sin pelear.",
  "On 1 January 1994 they rose in arms. In 2000 they are still in the mountains, not fighting.", ai=40)
f("S2", [["S1"]], 10, "MEX_Defend_the_constitution", [STA, POL], [idea("mdr_mex_san_andres"), stab(0.03)],
  "Los Acuerdos de San Andrés", "The San Andrés Accords", "En 1996 el gobierno firmó compromisos con el EZLN que nunca cumplió. Fox promete hacerlos ley.",
  "In 1996 the government signed commitments with the EZLN it never fulfilled. Fox promises to enshrine them in law.", ai=35)
f("S3", [["S2"]], 10, "Generic_Religious_Unity", [STA, POL], [idea("mdr_mex_caravan"), ev(4, 3), stab(0.02)],
  "La marcha del color de la tierra", "The March of the Color of the Earth", "En marzo de 2001 la comandancia zapatista cruza el país hasta el Congreso.",
  "In March 2001 the Zapatista leadership crosses the country to Congress.", avail="date > 2001.2.1", ai=40)
f("S4", [["S3"]], 10, "MEX_Rewrite_the_constitution", [STA, POL], [idea("mdr_mex_indigenous_law"), pp(19)],
  "Ley indígena de 2001", "The 2001 Indigenous Law", "El Congreso aprueba una versión recortada. El EZLN rompe el diálogo.",
  "Congress passes a trimmed version. The EZLN breaks off the dialogue.", avail="date > 2001.4.1", ai=40)
f("S5", [["S4"]], 10, "MEX_Left_wing_radicals", [STA, INT], [flag("mdr_mex_ezln_autonomy"), idea("mdr_mex_autonomy")],
  "Caracoles y juntas de buen gobierno", "Caracoles and Good Government Councils", "En 2003 los zapatistas organizan su autonomía sin pedir permiso.",
  "In 2003 the Zapatistas organise their autonomy without asking permission.", avail="date > 2003.6.1", ai=30)
f("S6", [["S4"]], 10, "Generic_Jungle_Insurgency", [STA, INT], [tidea("mdr_mex_south_repression", 1095), exp(5)],
  "Paramilitares y presencia militar", "Paramilitaries and Military Presence", "Grupos armados y cuarteles rodean las comunidades de Los Altos y la selva.",
  "Armed groups and barracks ring the communities of Los Altos and the jungle.", ai=15)
f("S7", [["S5"]], 10, "MEX_Social_investments", [STA, ECO], [build(CHP, "infrastructure"), stab(0.02)],
  "Caminos y clínicas en la selva", "Roads and Clinics in the Jungle", "Obras que llegan por acuerdo con los municipios autónomos.",
  "Works that arrive through agreement with the autonomous municipalities.", ai=25)
f("S8", [["S5"]], 10, "MEX_Condemn_the_PRI", [STA, POL], [pp(23), stab(0.02)],
  "La otra campaña", "The Other Campaign", "En 2006 el subcomandante Marcos recorre el país por fuera de los partidos.",
  "In 2006 Subcomandante Marcos tours the country outside the parties.", avail="date > 2005.6.1", ai=25)
f("S9", [["S8"]], 10, "Generic_Woman2", [STA], [stab(0.02), pp(13)],
  "Leyes revolucionarias de las mujeres", "Women's Revolutionary Laws", "Las comunidades zapatistas pioneras en derechos de las mujeres.",
  "Zapatista communities as pioneers in women's rights.", ai=20)
f("S10", [["S9", "S7"]], 15, "focus_generic_democratic_europe", [STA, POL], [stab(0.05), pp(37)],
  "La paz con los pueblos indígenas", "Peace With the Indigenous Peoples", "Un acuerdo duradero entre el Estado y las comunidades en resistencia.",
  "A lasting agreement between the state and the communities in resistance.", mutex=("S11",), ai=aim(15, (2, "date > 2018.12.1")))
f("S11", [["S6"]], 15, "Generic_Jungle_Ghost", [STA, INT], [idea("mdr_mex_south_repression"), ws(0.03)],
  "Plan de seguridad del sureste", "Southeast Security Plan", "Se amplía la presencia militar en los Altos, la selva y la frontera sur.",
  "The military presence is expanded in the Highlands, the jungle and the southern border.", mutex=("S10",), ai=ahist(5))

# ---- poverty and social programmes ----
f("S12", [["S1"]], 10, "Generic_Working_Class_Family", [STA, EXP], [idea("mdr_mex_oportunidades"), money(-0.05)],
  "Progresa y Oportunidades", "Progresa and Oportunidades", "Un programa para que los niños pobres no dejen la escuela.",
  "A programme so poor children do not leave school.", ai=40)
f("S13", [["S12"]], 10, "focus_generic_field_hostpital", [STA, EXP], [idea("mdr_mex_seguro_popular"), stab(0.02)],
  "Seguro Popular", "Seguro Popular", "En 2003 se crea el seguro de salud universal para quienes no tienen empleo formal.",
  "In 2003 a universal health insurance is created for those without formal jobs.", avail="date > 2003.4.1", ai=40)
f("S14", [["S13"]], 10, "generic_hospital", [STA, INT], [build(GRO, "infrastructure"), stab(0.02)],
  "Hospitales rurales", "Rural Hospitals", "Clínicas en Oaxaca, Guerrero y Chiapas.",
  "Clinics in Oaxaca, Guerrero and Chiapas.", ai=25)
f("S15", [["S12"]], 10, "MEX_Social_investments", [STA, EXP], [stab(0.03), money(-0.05)],
  "Prospera y programas sociales", "Prospera and Social Programmes", "El programa se amplía a más de seis millones de hogares.",
  "The programme extends to over six million households.", avail="date > 2014.9.1", ai=30)
f("S16", [["S15", "P36B"]], 10, "Generic_Public_Works", [STA, EXP], [idea("mdr_mex_insabi")],
  "Salud para el Bienestar (INSABI)", "Health for Wellbeing (INSABI)", "En 2020 el Seguro Popular se sustituye por un sistema gratuito.",
  "In 2020 Seguro Popular is replaced by a free system.", avail="date > 2020.1.1", ai=aim(30, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("S17", [["S15"]], 10, "farms_red_barn", [STA, ECO], [idea("mdr_mex_sembrando"), stab(0.02)],
  "Sembrando Vida", "Sowing Life", "Campesinos pagados para plantar árboles en el sureste y en el norte.",
  "Farmers paid to plant trees in the southeast and the north.", avail="date > 2019.1.1", ai=aim(30, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("S18", [["S17"]], 10, "BRA_reforest_amazon", [STA, ENV], [stab(0.02), pp(13)],
  "Reforestación de la selva", "Jungle Reforestation", "Más de un millón de hectáreas de parcelas agroforestales.",
  "Over a million hectares of agroforestry plots.", ai=25)

# ---- Oaxaca and Guerrero ----
f("S19", [["S1"]], 10, "MEX_Left_wing_radicals", [STA, INT], [idea("mdr_mex_epr"), stab(-0.02)],
  "Guerrillas de Guerrero y Oaxaca", "Guerrero and Oaxaca Guerrillas", "El EPR y el ERPI atacan instalaciones de energía y policía.",
  "The EPR and ERPI attack energy installations and police.", avail="date > 2007.1.1", ai=30)
f("S20", [["S19"]], 10, "peasant_rebellion", [STA, INT], [tidea("mdr_mex_appo", 1095), stab(-0.04)],
  "La APPO y Oaxaca, 2006", "The APPO and Oaxaca, 2006", "El conflicto magisterial se convierte en una revuelta de ciudad.",
  "The teachers' conflict turns into a city revolt.", avail="date > 2006.6.1", ai=40)
f("S21", [["S20"]], 10, "Generic_Policeman", [STA, INT], [pp(13), stab(0.03)],
  "Fuerza de reacción en Oaxaca", "Reaction Force in Oaxaca", "La policía federal retoma el centro de la ciudad.",
  "The federal police retake the city centre.", ai=30)
f("S22", [["S20"]], 10, "focus_generic_education", [STA, POL], [tidea("mdr_mex_cnte", 1460), pp(-13)],
  "La CNTE y la reforma educativa", "The CNTE and the Education Reform", "La disidencia magisterial bloquea carreteras contra la evaluación docente.",
  "Teacher dissidents block highways against teacher evaluation.", avail="date > 2013.9.1", ai=40)
f("S23", [["S22"]], 10, "MEX_Social_investments", [STA, POL], [stab(0.03), pp(19)],
  "Derogar la reforma educativa", "Repealing the Education Reform", "En 2019 se reemplaza por el sistema de carrera de maestras y maestros.",
  "In 2019 it is replaced by the teachers' career system.", avail="date > 2019.1.1", ai=aim(30, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("S24", [["S19"]], 10, "MEX_Reform_police_training", [STA, INT], [cartel(-2, 0), stab(0.02)],
  "Policías y comunidades en Guerrero", "Police and Communities in Guerrero", "Se reordenan policías municipales y comunitarias de la sierra.",
  "Municipal and community police of the sierra are reorganised.", ai=25)
f("S25", [["S21", "S24"]], 10, "MEX_Industrialize_the_north", [STA, ECO], [build(GRO, "infrastructure"), money(0.05)],
  "Acapulco y la Costa Grande", "Acapulco and the Costa Grande", "Reconstruir el puerto y el turismo tras los huracanes.",
  "Rebuild the port and tourism after the hurricanes.", ai=25)
f("S26", [["S25"]], 10, "MEX_Social_investments", [STA], [tidea("mdr_mex_hurricanes", 730), stab(-0.02)],
  "Huracanes Otis y John", "Hurricanes Otis and John", "En 2023 Otis arrasa Acapulco con vientos de 270 km/h.",
  "In 2023 Otis wrecks Acapulco with 270 km/h winds.", avail="date > 2023.10.1", ai=40)
f("S27", [["S26"]], 10, "MEX_Social_investments", [STA, EXP], [money(-0.07), stab(0.03)],
  "Plan de reconstrucción", "Reconstruction Plan", "Casas, hoteles y hospitales con ayuda federal.",
  "Houses, hotels and hospitals with federal aid.", ai=40)

# ---- south development and Central America ----
f("S28", [["S2"]], 10, "Great_northern_railway", [ECO, DIP], [idea("mdr_mex_ppp"), build(CHP, "infrastructure")],
  "Plan Puebla-Panamá", "Puebla-Panama Plan", "Fox propone integrar el sur de México con Centroamérica.",
  "Fox proposes integrating southern Mexico with Central America.", avail="date > 2001.3.1", ai=40)
f("S29", [["S28"]], 10, "ExpandTrade", [ECO, DIP], [opin("GUA", "mdr_mex_rel_25"), opin("ELS", "mdr_mex_rel_15"), opin("HON", "mdr_mex_rel_15")],
  "Acuerdo de San José", "San José Accord", "México y Venezuela suministran petróleo a Centroamérica con créditos blandos.",
  "Mexico and Venezuela supply oil to Central America on soft credit.", ai=35)
f("S30", [["S29"]], 10, "focus_ARG_pan_american_cooperation", [ECO, DIP], [idea("mdr_mex_mesoamerica"), opin("COL", "mdr_mex_rel_15")],
  "Proyecto Mesoamérica", "Mesoamerica Project", "En 2008 el plan se rehace con Colombia y se financia con el BID.",
  "In 2008 the plan is remade with Colombia and funded by the IDB.", avail="date > 2008.6.1", ai=35)
f("S31", [["S28"]], 10, "focus_generic_improve_roads", [ECO], [build(CHP, "infrastructure"), money(0.05)],
  "Carretera Costera del Pacífico", "Pacific Coast Highway", "Una vía rápida de Tapachula a Tijuana.",
  "A fast road from Tapachula to Tijuana.", ai=25)
f("S32", [["S31"]], 10, "economic_water_supply", [ECO], [build(YUC, "infrastructure"), stab(0.02)],
  "Agua y drenaje en el sureste", "Water and Sewage in the Southeast", "El 30% de los hogares del sur no tiene agua potable.",
  "30% of southern households lack drinking water.", ai=20)
f("S33", [["S28"]], 10, "construct_factory", [ECO, IND], [idea("mdr_mex_south_investment"), build(VER, "industrial_complex")],
  "Zonas económicas especiales", "Special Economic Zones", "Puertos y parques con incentivos fiscales en Chiapas, Oaxaca y Tabasco.",
  "Ports and parks with tax incentives in Chiapas, Oaxaca and Tabasco.", avail="date > 2016.6.1", ai=30)
f("S34", [["S2"]], 10, "focus_generic_education", [STA], [idea("mdr_mex_indigenous_languages")],
  "Ley de lenguas indígenas, 2003", "Indigenous Languages Law, 2003", "68 lenguas indígenas se vuelven lenguas nacionales, con el español.",
  "68 indigenous languages become national languages, along with Spanish.", avail="date > 2003.3.1", ai=35)
f("S35", [["S34"]], 10, "focus_generic_education", [STA, RES], [idea("mdr_mex_education_south"), pp(13)],
  "Universidades interculturales", "Intercultural Universities", "Doce instituciones superiores para jóvenes de pueblos originarios.",
  "Twelve higher-education institutions for young people from indigenous peoples.", avail="date > 2004.1.1", ai=30)
f("S36", [["S34"]], 10, "Generic_Religious_Unity", [STA, POL], [idea("mdr_mex_afro"), stab(0.02)],
  "Reconocimiento afromexicano", "Afro-Mexican Recognition", "La Costa Chica de Guerrero y Oaxaca entra a la Constitución en 2019.",
  "The Costa Chica of Guerrero and Oaxaca enters the Constitution in 2019.", avail="date > 2019.1.1", ai=35)
f("S37", [["S4"]], 10, "MEX_Social_investments", [STA, INT], [idea("mdr_mex_tarahumara"), pp(11)],
  "Sierra Tarahumara y Sonora", "Sierra Tarahumara and Sonora", "Programas para los rarámuri, los yaquis y los seris.",
  "Programmes for the Rarámuri, Yaqui and Seri.", avail="date > 2005.1.1", ai=25)
f("S38", [["S37"]], 10, "MEX_Industrialize_the_north", [STA, INT], [stab(0.02), build(SON, "infrastructure")],
  "Plan de Justicia del Pueblo Yaqui", "Yaqui Justice Plan", "Agua, tierras y reparaciones para el pueblo yaqui.",
  "Water, land and reparations for the Yaqui people.", avail="date > 2020.1.1", ai=25)
f("S39", [["S36", "S35"]], 15, "focus_generic_democratic_europe", [STA, POL], [stab(0.05), pp(29)],
  "México pluricultural", "A Pluricultural Mexico", "Una nación con muchos pueblos y lenguas reconocidos por la ley.",
  "A nation of many peoples and languages recognised by law.", ai=30)
