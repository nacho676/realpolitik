# Society: health, ageing and demography, labour, housing, disasters and the energy debate (nuclear exit or restart).

idea_def("mdr_twn_nhi", "health_care", {"stability_factor": 0.03, "monthly_population": 0.02},
         "Seguro Nacional de Salud", "National Health Insurance", "Un solo pagador, cobertura de 99% desde 1995: orgullo nacional y déficit crónico.", "A single payer, 99% coverage since 1995: national pride and a chronic deficit.")
idea_def("mdr_twn_sars", "health_01", {"stability_factor": -0.02, "consumer_goods_factor": 0.01, "political_power_gain": -0.02},
         "Epidemia de SARS", "SARS Outbreak", "346 casos y 73 muertos en 2003: hospitales cerrados y turismo caído.", "346 cases and 73 deaths in 2003: hospitals closed and tourism down.")
idea_def("mdr_twn_cdc_reform", "health_03", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Centro de control de enfermedades", "Disease Control Centre", "Una lección aprendida: vigilancia de fronteras y mando único de crisis.", "A lesson learned: border surveillance and a single crisis command.")
idea_def("mdr_twn_covid_model", "health_05", {"stability_factor": 0.03, "political_power_gain": 0.04, "monthly_population": 0.01},
         "Modelo contra el COVID", "COVID Model", "Rastreo, cuarentenas y mascarillas contuvieron el virus hasta 2022.", "Tracing, quarantine and masks held the virus off until 2022.")
idea_def("mdr_twn_921_recovery", "construction", {"production_speed_buildings_factor": 0.04, "stability_factor": 0.01},
         "Reconstrucción tras el 921", "Post-921 Reconstruction", "Casas y escuelas nuevas, y códigos antisísmicos, tras el terremoto de 1999.", "New houses, schools and earthquake codes after the 1999 quake.")
idea_def("mdr_twn_nuclear_exit", "antinuclear", {"stability_factor": 0.01, "political_power_gain": 0.03, "consumer_goods_factor": 0.01},
         "Patria sin energía nuclear", "Nuclear-Free Homeland", "Los reactores se apagan uno por uno hasta mayo de 2025.", "The reactors shut down one by one until May 2025.")
idea_def("mdr_twn_nuclear_restart", "EU_nuke_power", {"stability_factor": -0.01, "consumer_goods_factor": -0.01, "political_power_gain": 0.02},
         "Reinicio nuclear", "Nuclear Restart", "Se estudia reabrir reactores para cubrir la demanda de chips y servidores.", "Reopening reactors is studied to cover chip and server demand.")
idea_def("mdr_twn_offshore_wind", "Windturbine_State_Modifier", {"consumer_goods_factor": -0.01, "stability_factor": 0.01, "political_power_gain": 0.02},
         "Eólica marina", "Offshore Wind", "El estrecho de Taiwán tiene unos de los mejores vientos del mundo para turbinas.", "The Taiwan Strait has some of the best winds in the world for turbines.")
idea_def("mdr_twn_blackouts", "generic_oil", {"stability_factor": -0.02, "production_factory_efficiency_gain_factor": -0.02},
         "Apagones", "Blackouts", "Cortes en mayo de 2021 y marzo de 2022 muestran un sistema sin reserva.", "Outages in May 2021 and March 2022 reveal a system with no reserve.")
idea_def("mdr_twn_lng", "generic_oil", {"consumer_goods_factor": 0.01, "stability_factor": 0.01},
         "Terminales de GNL", "LNG Terminals", "El gas natural importado sustituye al carbón y al reactor.", "Imported natural gas replaces coal and the reactor.")
idea_def("mdr_twn_aged_society", "Labor_Reform", {"stability_factor": -0.01, "consumer_goods_factor": 0.01, "production_factory_efficiency_gain_factor": -0.01},
         "Sociedad envejecida", "Aged Society", "En 2018 los mayores de 65 años superan 14%; en 2025, 20%.", "In 2018 over-65s pass 14%; in 2025, 20%.")
idea_def("mdr_twn_baby_bonus", "afg_family_Idea", {"monthly_population": 0.03, "consumer_goods_factor": 0.01, "political_power_gain": 0.01},
         "Bono de nacimiento", "Baby Bonus", "Pagos por hijo y guarderías; la natalidad, aun así, sigue entre las más bajas.", "Payments per child and daycare; the birth rate nonetheless stays among the lowest.")
idea_def("mdr_twn_long_term_care", "health_care2", {"stability_factor": 0.03, "consumer_goods_factor": 0.01},
         "Cuidados de largo plazo", "Long-Term Care", "El plan 2.0 de 2016 lleva cuidado a domicilio y centros de día a todo el país.", "The 2016 plan 2.0 brings home care and day centres nationwide.")
idea_def("mdr_twn_labor_two_days", "Labor_Reform", {"stability_factor": 0.02, "production_factory_efficiency_gain_factor": -0.01, "political_power_gain": 0.02},
         "Dos días libres por semana", "Two Days Off a Week", "La Ley Laboral de 2016 limita las horas y paga extras.", "The 2016 Labour Standards Act caps hours and pays overtime.")
idea_def("mdr_twn_pension_reform", "Labor_Reform", {"stability_factor": -0.02, "political_power_gain": 0.03},
         "Reforma de pensiones", "Pension Reform", "Se recortan los beneficios de militares, maestros y funcionarios en 2017–2018.", "Benefits for the military, teachers and civil servants are cut in 2017–2018.")
idea_def("mdr_twn_social_housing", "economy_housing", {"stability_factor": 0.02, "consumer_goods_factor": 0.01},
         "Vivienda social", "Social Housing", "Un plan de 200.000 viviendas de alquiler subsidiado desde 2016.", "A plan for 200,000 subsidised rental units since 2016.")
idea_def("mdr_twn_morakot", "fire", {"stability_factor": -0.03, "monthly_population": -0.01},
         "Tifón Morakot", "Typhoon Morakot", "En agosto de 2009 un tifón mata a casi 700 personas y entierra la aldea de Xiaolin.", "In August 2009 a typhoon kills nearly 700 and buries Xiaolin village.")
idea_def("mdr_twn_disaster_ready", "full_environmental_protections", {"stability_factor": 0.02, "political_power_gain": 0.01},
         "Sociedad preparada ante desastres", "Disaster-Ready Society", "Edificios sísmicos, alerta temprana y simulacros anuales.", "Earthquake-resistant buildings, early warning and yearly drills.")
idea_def("mdr_twn_education_12", "generic_research", {"research_speed_factor": 0.02, "stability_factor": 0.02},
         "Educación obligatoria de doce años", "Twelve-Year Education", "Desde 2014 la secundaria superior es gratuita en casi todo el país.", "Since 2014 upper secondary is free nearly nationwide.")
idea_def("mdr_twn_clean_air", "generic_environment", {"stability_factor": 0.02, "consumer_goods_factor": 0.01},
         "Plan de aire limpio", "Clean Air Action", "Se cierran centrales de carbón y se frena la industria más contaminante.", "Coal plants are closed and the dirtiest industry is curbed.")
idea_def("mdr_twn_food_scandals", "famine", {"stability_factor": -0.02, "political_power_gain": -0.02},
         "Escándalos alimentarios", "Food Scandals", "Aceite reciclado y plastificantes en 2011 y 2014 rompen la confianza.", "Recycled oil and plasticisers in 2011 and 2014 break trust.")
idea_def("mdr_twn_new_immigrants", "arab_workers_union", {"monthly_population": 0.02, "stability_factor": 0.01},
         "Nuevos inmigrantes", "New Immigrants", "Cónyuges de Vietnam, Indonesia y China forman una nueva minoría.", "Spouses from Vietnam, Indonesia and China form a new minority.")

f("S1", [], 5, "generic_healthcare", [STA], [idea("mdr_twn_nhi"), stab(0.03)],
  "El Seguro Nacional de Salud", "National Health Insurance",
  "El sistema de pagador único de 1995 cubre a casi todos por una prima pequeña.", "The 1995 single-payer system covers almost everyone for a small premium.", ai=35)
f("S2", [["S1"]], 10, "generic_hospital", [STA], [tidea("mdr_twn_sars", 365), stab(-0.01)],
  "La epidemia de SARS", "The SARS Outbreak",
  "Entre marzo y julio de 2003 mueren 73 personas y el hospital Heping cierra con médicos dentro.", "Between March and July 2003, 73 die and Heping Hospital is sealed with doctors inside.", avail="date > 2003.3.1", ai=30)
f("S3", [["S2"]], 10, "generic_hospital2", [STA, INT], [idea("mdr_twn_cdc_reform"), stab(0.02)],
  "Reforma del control de enfermedades", "Disease Control Reform",
  "Nace un mando único de crisis y un sistema de alerta que sirve diecisiete años después.", "A single crisis command and warning system are born, and serve seventeen years later.", avail="date > 2003.7.1", ai=30)
f("S4", [["S3"]], 10, "medicine", [STA], [idea("mdr_twn_covid_model"), pp(23)],
  "El modelo taiwanés contra el COVID", "The Taiwanese COVID Model",
  "En 2020 solo siete muertes en todo el año: rastreo, cuarentena y mascarillas.", "In 2020 only seven deaths in the whole year: tracing, quarantine and masks.", avail="date > 2020.1.20", ai=30)
f("S5", [["S1"]], 10, "health_care_reform", [STA, EXP], [money(0.05), stab(0.01)],
  "Prima complementaria", "Supplementary Premium",
  "En 2013 se cobra un 2% extra sobre bonos y dividendos para cerrar el déficit del seguro.", "In 2013 a 2% surcharge on bonuses and dividends closes the insurance deficit.", avail="date > 2013.1.1", ai=20)
f("S6", [["S1"]], 10, "Generic_Red_Cross", [STA, INT], [idea("mdr_twn_921_recovery"), build(TXG, "infrastructure")],
  "Tras el terremoto 921", "After the 921 Earthquake",
  "El sismo de septiembre de 1999 dejó 2.400 muertos; la reconstrucción sigue en 2000.", "The September 1999 quake left 2,400 dead; reconstruction continues in 2000.", avail="date < 2008.1.1", ai=30)
f("S7", [["S6"]], 10, "radar", [STA, INT], [build(HUA, "mdr_early_warning_center"), idea("mdr_twn_disaster_ready")],
  "Alerta temprana de terremotos", "Earthquake Early Warning",
  "Una red de sensores avisa segundos antes: tiempo para parar trenes y cerrar fábricas.", "A sensor network warns seconds ahead: time to stop trains and close fabs.", ai=28)
f("S8", [["S7"]], 10, "Generic_Underground_Factories", [STA, INT], [tidea("mdr_twn_morakot", 730), money(-0.09)],
  "El tifón Morakot", "Typhoon Morakot",
  "En agosto de 2009 un tifón mata a 681 personas y desata una crisis de confianza en Ma.", "In August 2009 a typhoon kills 681 people and triggers a confidence crisis for Ma.", avail="date > 2009.8.1", ai=28)
f("S9", [["S8"]], 10, "dutch_windmill", [STA, ENV], [build(TNN, "mdr_coastal_dikes"), build(KHH, "mdr_coastal_dikes")],
  "Diques y ríos", "Dikes and Rivers",
  "Se refuerzan diques, drenaje y presas para los tifones y las inundaciones.", "Dikes, drainage and dams are reinforced against typhoons and floods.", ai=25)
f("S10", [["S6"]], 10, "nuclear_banned_1", [STA, RSC], [flag("mdr_twn_lungmen_halt"), pp(-17), party(P_DPP, 0.03)],
  "Lungmen se detiene", "Lungmen Is Halted",
  "En octubre de 2000 el gobierno anuncia que cancela la cuarta central; el tribunal la restablece en 2001.", "In October 2000 the government announces it will cancel the fourth plant; the court restores it in 2001.", avail="date > 2000.10.1", ai=aim(15, (1.6, GREEN)))
f("S11", [["S10"]], 10, "nuclear_energy", [STA, RSC], [flag("mdr_twn_lungmen_mothball"), pp(-11), money(-0.05)],
  "Lungmen en el congelador", "Lungmen in Mothballs",
  "Tras Fukushima y las protestas masivas de 2014, la cuarta central se sella sin entrar a operar.", "After Fukushima and the 2014 mass protests, the fourth plant is sealed without operating.", avail="date > 2014.4.1", ai=25)
f("S12A", [["S11"]], 10, "nuclear_banned_1", [STA, RSC], [idea("mdr_twn_nuclear_exit"), pp(23)],
  "Patria sin energía nuclear", "A Nuclear-Free Homeland",
  "La ley eléctrica de enero de 2017 fija 2025 como el año del último reactor.", "The January 2017 electricity law sets 2025 as the year of the last reactor.", mutex=("S12B",), avail="date > 2016.5.20", ai=aim(25, (1.6, GREEN)))
f("S12B", [["S11"]], 10, "Eu_nuclear_power", [STA, RSC], [idea("mdr_twn_nuclear_restart"), pp(23)],
  "Reiniciar la energía nuclear", "Restart Nuclear Power",
  "Tras el referendo de 2021 y la ley de 2025, Maanshan y otras plantas se ven como reserva.", "After the 2021 referendum and the 2025 law, Maanshan and other plants are seen as backup.", mutex=("S12A",), avail="date > 2018.11.1", ai=aim(18, (1.8, BLUE)))
f("S13", [["S12A", "S12B"]], 10, "generic_solar", [STA, ENV], [build(TNN, "renewable_energy_infra"), build(TXG, "renewable_energy_infra")],
  "Techos solares", "Rooftop Solar",
  "Paneles en tejados, estanques de peces y fábricas llevan la solar al 10% de la electricidad.", "Panels on roofs, fish ponds and factories bring solar to 10% of electricity.", ai=25)
f("S14", [["S13"]], 10, "windmills", [STA, ENV], [idea("mdr_twn_offshore_wind"), build(HSZ, "renewable_energy_infra")],
  "Eólica marina en el Estrecho", "Offshore Wind in the Strait",
  "El parque Formosa 1 abre en 2019 y se licitan 15 GW más para 2035.", "The Formosa 1 farm opens in 2019 and 15 GW more are tendered for 2035.", avail="date > 2018.1.1", ai=25)
f("S15", [["S13"]], 10, "Generic_Major_City", [STA, RSC], [idea("mdr_twn_lng"), build(TXG, "fossil_powerplant")],
  "Gas natural licuado", "Liquefied Natural Gas",
  "Terminales en Taichung y Taoyuan sustituyen al carbón y a la nuclear en la matriz.", "Terminals in Taichung and Taoyuan replace coal and nuclear in the mix.", ai=22)
f("S16", [["S14"], ["S15"]], 10, "Coal_Power_Plant", [STA, ENV], [tidea("mdr_twn_blackouts", 365), stab(-0.01)],
  "Los apagones de 2021 y 2022", "The 2021 and 2022 Blackouts",
  "Un fallo en Hsinta apaga a 5 millones de hogares y expone la fragilidad de la red.", "A failure at Hsinta blacks out 5 million homes and exposes the grid's fragility.", avail="date > 2021.5.1", ai=25)
f("S17", [["S16"]], 10, "economic_machina_tools_factory", [STA, ECO], [build(HSZ, "mdr_smart_grid_center"), stab(0.02)],
  "Redes inteligentes y baterías", "Smart Grids and Batteries",
  "Almacenamiento y redes inteligentes para chips, hospitales y defensa.", "Storage and smart grids for chips, hospitals and defence.", ai=25)
f("S18", [["S13"]], 10, "focus_generic_electrification", [STA, ENV], [idea("mdr_twn_clean_air"), stab(0.02)],
  "Aire limpio", "Clean Air",
  "El carbón baja de 45% y el PM2.5 se reduce en un tercio, con el plan de 2017.", "Coal falls from 45% and PM2.5 drops by a third under the 2017 plan.", avail="date > 2017.1.1", ai=22)
# ---- ageing and demography ----
f("S20", [["S1"]], 10, "Generic_Working_Class_Family", [STA], [flag("mdr_twn_fertility_debate"), stab(0.01)],
  "Una natalidad en caída", "A Falling Birth Rate",
  "De 1,7 hijos por mujer en 2000 a 0,87 en 2022: el país con menos nacimientos del mundo.", "From 1.7 children per woman in 2000 to 0.87 in 2022: the world's lowest birth rate.", ai=30)
f("S21", [["S20"]], 10, "focus_generic_childcare", [STA, EXP], [idea("mdr_twn_baby_bonus"), money(-0.07)],
  "Bono de nacimiento y guarderías", "Baby Bonus and Daycare",
  "Pagos por cada niño, guarderías públicas y licencia parental de 2022.", "Payments per child, public daycare and 2022 parental leave.", avail="date > 2008.1.1", ai=25)
f("S22", [["S20"]], 10, "Generic_Woman2", [STA], [stab(0.02), man(7000)],
  "Mujeres y trabajo", "Women and Work",
  "Licencias, horarios flexibles y igualdad salarial para que las mujeres trabajen sin dejar de ser madres.", "Leave, flexible hours and pay equality so women can work while remaining mothers.", ai=22)
f("S23", [["S20"]], 10, "Generic_Religious_Unity", [STA, INT], [idea("mdr_twn_new_immigrants"), man(5000)],
  "Nuevos inmigrantes", "New Immigrants",
  "Los cónyuges de Vietnam, Indonesia y China y sus hijos ya son un millón de personas.", "Spouses from Vietnam, Indonesia and China, and their children, already number a million.", ai=22)
f("S24", [["S21"], ["S22"]], 10, "generic_housing", [STA, EXP], [idea("mdr_twn_social_housing"), stab(0.02)],
  "Vivienda social", "Social Housing",
  "Un plan de 200.000 viviendas subsidiadas para familias jóvenes, desde 2016.", "A plan for 200,000 subsidised homes for young families, from 2016.", avail="date > 2016.5.1", ai=aim(20, (1.4, GREEN)))
f("S25", [["S20"]], 10, "Generic_Working_Women", [STA], [idea("mdr_twn_aged_society"), stab(-0.01)],
  "La sociedad envejecida", "The Aged Society",
  "En 2018 los mayores de 65 años son 14%; en 2025 serán 20%: el país «superenvejecido».", "In 2018 over-65s are 14%; by 2025 they will be 20%: the «super-aged» country.", avail="date > 2018.3.1", ai=30)
f("S26", [["S25"]], 10, "generic_healthcare", [STA, EXP], [idea("mdr_twn_long_term_care"), money(-0.07)],
  "Cuidados de largo plazo 2.0", "Long-Term Care 2.0",
  "Cuidadores a domicilio, centros comunitarios y apoyo a familias, en 2016 y después.", "Home carers, community centres and family support, in 2016 and after.", avail="date > 2016.5.1", ai=25)
f("S27", [["S26"]], 10, "Generic_Loadsamoney", [STA, EXP], [idea("mdr_twn_pension_reform"), money(0.09)],
  "Reforma de pensiones", "Pension Reform",
  "Se recortan los beneficios de militares, maestros y funcionarios y se sube la edad de retiro.", "Benefits for the military, teachers and civil servants are cut and retirement age is raised.", avail="date > 2017.1.1", ai=aim(20, (1.4, GREEN)))
f("S28", [["S27"]], 10, "focus_generic_full_social_mobilization", [STA], [man(23000), stab(0.02)],
  "Trabajar más años", "Working Longer",
  "Políticas para mantener empleados a los mayores de 60 años en fábricas y oficinas.", "Policies to keep over-60s employed in factories and offices.", avail="date > 2020.1.1", ai=22)
f("S29", [["S25"]], 10, "free_higher_education", [STA, EXP], [tech("CAT_genetics", 0.15), stab(0.01)],
  "Biomedicina para el envejecimiento", "Biomedicine for Ageing",
  "Investigación en geriatría, medicina de precisión y robots de cuidado.", "Research in geriatrics, precision medicine and care robots.", ai=20)
f("S30", [["S24"], ["S28"]], 10, "focus_generic_population_growth", [STA], [stab(0.03), man(11000)],
  "Un país de todas las edades", "A Country for Every Age",
  "Familias, mayores y jóvenes: el contrato social se renueva.", "Families, the elderly and the young: the social contract is renewed.")
# ---- labour and food ----
f("S31", [["S1"]], 10, "Generic_Working_Class_Family", [STA, ECO], [idea("mdr_twn_labor_two_days"), stab(0.02)],
  "Dos días libres", "Two Days Off",
  "La Ley Laboral de diciembre de 2016 fija el descanso semanal y las horas extras.", "The December 2016 Labour Standards Act sets weekly rest and overtime.", avail="date > 2016.12.1", ai=aim(22, (1.4, GREEN)))
f("S32", [["S31"]], 10, "Generic_Loadsamoney", [STA, ECO], [stab(0.02), money(-0.05)],
  "Salario mínimo", "Minimum Wage",
  "Desde 2016 sube casi todos los años por encima de la inflación.", "Since 2016 it rises almost every year above inflation.", avail="date > 2016.1.1", ai=22)
f("S33", [["S1"]], 10, "Generic_Veggies", [STA, INT], [tidea("mdr_twn_food_scandals", 730), stab(-0.01)],
  "Escándalos alimentarios", "Food Scandals",
  "Plastificantes en 2011 y aceite reciclado en 2014 llevan a revisar la inspección.", "Plasticisers in 2011 and recycled oil in 2014 lead to an inspection overhaul.", avail="date > 2011.5.1", ai=20)
f("S34", [["S33"]], 10, "Generic_Policeman", [STA, INT], [stab(0.02), corr_down()],
  "Administración de seguridad alimentaria", "Food Safety Administration",
  "La agencia de alimentos y medicinas se refuerza con rastreo de lote en lote.", "The food and drug agency is strengthened with batch-by-batch tracing.", avail="date > 2013.1.1", ai=20)
f("S35", [["S1"]], 10, "focus_generic_education", [STA, RES], [idea("mdr_twn_education_12"), stab(0.02)],
  "Doce años de educación", "Twelve Years of Education",
  "Desde 2014 la secundaria superior es gratuita y sin examen para la mayoría.", "From 2014 upper secondary is free and exam-free for most.", avail="date > 2014.1.1", ai=25)
f("S36", [["S35"]], 10, "generic_university", [STA, RES], [build(TXG, "mdr_regional_university"), tech("CAT_industry", 0.15)],
  "Universidades y su crisis", "Universities and Their Crisis",
  "Faltan estudiantes: más de veinte universidades cierran, mientras las mejores se refuerzan.", "Students are short: over twenty universities close, while the best are reinforced.", avail="date > 2010.1.1", ai=22)
f("S37", [["S35"]], 10, "free_internet", [STA, RES], [tech("CAT_internet", 0.15), stab(0.01)],
  "Escuelas conectadas", "Connected Schools",
  "Fibra óptica en cada escuela y banda ancha en la montaña y las islas.", "Fibre in every school and broadband on mountains and islands.", ai=22)
f("S38", [["S31"], ["S32"]], 10, "Generic_Socialist_Man", [STA], [stab(0.03), pp(19)],
  "Un contrato social", "A Social Contract",
  "Salarios, vivienda y salud forman un acuerdo que los votantes protegen.", "Wages, housing and health form a pact that voters protect.")
