# Border and migration branch: the northern border, the wall, migration policy, the southern border with Guatemala, caravans, deportations.
# Runs inside make_mexico.py.

# ---- spirits ----
idea_def("mdr_mex_open_border", "migration_open_borders", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": 0.01},
         "Frontera abierta de hecho", "De-Facto Open Border", "Medio millón de mexicanos cruza cada año a Estados Unidos en busca de trabajo.", "Half a million Mexicans cross to the United States each year in search of work.")
idea_def("mdr_mex_consular_id", "national_unity", {"stability_factor": 0.02, "political_power_gain": 0.01},
         "Matrícula consular", "Consular ID", "Una identificación que bancos y policías de Estados Unidos aceptan.", "An ID that American banks and police accept.")
idea_def("mdr_mex_smart_border", "migration_close_borders", {"tax_gain_multiplier_modifier": -0.01, "stability_factor": 0.01},
         "Frontera inteligente", "Smart Border", "Tras el 11 de septiembre, cruzar tarda horas y se vigilan camiones y trenes.", "After 9/11, crossing takes hours and trucks and trains are screened.")
idea_def("mdr_mex_wall_anger", "generic_protest", {"stability_factor": -0.02, "political_power_gain": 0.02},
         "Indignación por el muro", "Anger Over the Wall", "La Ley de Cerco Seguro de 2006 autoriza 1.100 km de valla.", "The 2006 Secure Fence Act authorises 1,100 km of fence.")
idea_def("mdr_mex_daca", "national_unity", {"stability_factor": 0.02},
         "Dreamers", "Dreamers", "Cientos de miles de jóvenes mexicanos sin papeles en Estados Unidos.", "Hundreds of thousands of undocumented young Mexicans in the United States.")
idea_def("mdr_mex_frontera_sur", "migration_close_borders", {"stability_factor": 0.01, "army_org_factor": 0.01},
         "Programa Frontera Sur", "Southern Border Programme", "México deporta más centroamericanos que Estados Unidos.", "Mexico deports more Central Americans than the United States.")
idea_def("mdr_mex_caravans", "migrant_crisis_europe", {"stability_factor": -0.03},
         "Las caravanas de migrantes", "The Migrant Caravans", "Miles de hondureños, salvadoreños y guatemaltecos cruzan el país a pie.", "Thousands of Hondurans, Salvadorans and Guatemalans cross the country on foot.")
idea_def("mdr_mex_waiting_room", "migrant_crisis_europe", {"stability_factor": -0.02, "tax_gain_multiplier_modifier": -0.01},
         "Quédate en México", "Remain in Mexico", "Los solicitantes de asilo esperan meses en Tijuana y Matamoros.", "Asylum seekers wait for months in Tijuana and Matamoros.")
idea_def("mdr_mex_tariff_pressure", "generic_protest", {"stability_factor": -0.03, "tax_gain_multiplier_modifier": -0.02},
         "Amenaza arancelaria", "Tariff Threat", "Washington amenaza con aranceles de 5% a todo producto mexicano si no frena la migración.", "Washington threatens 5% tariffs on all Mexican goods unless migration is stopped.")
idea_def("mdr_mex_deportees", "migration_regulation_hard", {"stability_factor": -0.02, "tax_gain_multiplier_modifier": -0.01},
         "Deportados que regresan", "Returning Deportees", "Cientos de miles de mexicanos regresan de Estados Unidos.", "Hundreds of thousands of Mexicans return from the United States.")
idea_def("mdr_mex_reintegration", "Labor_Reform", {"stability_factor": 0.02, "productivity_growth_modifier": 0.002},
         "Reinserción de deportados", "Deportee Reintegration", "Empleos, vivienda y papeles para quienes regresan.", "Jobs, housing and papers for those who return.")
idea_def("mdr_mex_border_city", "construct_factory", {"productivity_growth_modifier": 0.003, "stability_factor": 0.01},
         "Ciudades de la frontera", "Border Cities", "Tijuana, Mexicali, Juárez y Matamoros: millones de habitantes y ensambladoras.", "Tijuana, Mexicali, Juárez and Matamoros: millions of people and assembly plants.")
idea_def("mdr_mex_cbp_one", "migration_regulation_hard", {"stability_factor": 0.01},
         "Citas para solicitar asilo", "Asylum Appointments", "Una aplicación decide quién entra y cuándo.", "An app decides who enters and when.")
idea_def("mdr_mex_water_treaty", "water_conservation", {"stability_factor": 0.01, "tax_gain_multiplier_modifier": 0.01},
         "Tratado de aguas de 1944", "1944 Water Treaty", "México entrega agua del Bravo y recibe agua del Colorado.", "Mexico delivers Rio Grande water and receives Colorado water.")
idea_def("mdr_mex_nafta_trucks", "generic_trade", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.002},
         "Puentes y aduanas modernas", "Modern Bridges and Customs", "Laredo, El Paso y San Diego mueven 2 millones de camiones al año.", "Laredo, El Paso and San Diego move 2 million trucks a year.")
idea_def("mdr_mex_border_security", "migration_close_borders", {"stability_factor": 0.02, "army_org_factor": 0.02},
         "Vigilancia fronteriza", "Border Surveillance", "Torres, drones y retenes militares en la frontera.", "Towers, drones and military checkpoints on the border.")
idea_def("mdr_mex_safe_third_country", "migration_regulation_hard", {"tax_gain_multiplier_modifier": 0.01, "stability_factor": -0.01},
         "Tercer país seguro", "Safe Third Country", "México acepta recibir solicitantes de asilo de otras nacionalidades.", "Mexico agrees to receive asylum seekers of other nationalities.")
idea_def("mdr_mex_bi_national", "national_unity", {"political_power_gain": 0.03, "stability_factor": 0.02},
         "Mexicoamericanos", "Mexican Americans", "Treinta y seis millones de personas de origen mexicano en Estados Unidos.", "Thirty-six million people of Mexican origin in the United States.")
idea_def("mdr_mex_border_open_trade", "generic_trade", {"tax_gain_multiplier_modifier": 0.04, "stability_factor": 0.01},
         "Comercio fronterizo sin trabas", "Frictionless Border Trade", "Aduanas conjuntas y carriles rápidos para empresas certificadas.", "Joint customs and fast lanes for certified firms.")
idea_def("mdr_mex_migrant_health", "fully_nationalized_healthcare", {"stability_factor": 0.02},
         "Salud del migrante", "Migrant Health", "Clínicas en los albergues y en los consulados.", "Clinics in shelters and consulates.")
idea_def("mdr_mex_refuge", "migration_open_borders", {"stability_factor": 0.01, "monthly_population": 0.002},
         "Refugio humanitario", "Humanitarian Refuge", "México acepta más solicitudes de asilo, sobre todo de venezolanos y haitianos.", "Mexico accepts more asylum claims, mostly from Venezuelans and Haitians.")

# ---- trunk ----
f("B1", [], 5, "mexican_border_wall", [DIP, INT], [idea("mdr_mex_open_border"), pp(19)],
  "La frontera más cruzada del mundo", "The World's Most Crossed Border", "3.100 kilómetros con Estados Unidos y casi 400 millones de cruces legales al año.",
  "3,100 kilometres with the United States and nearly 400 million legal crossings a year.", ai=40)
f("B2", [["B1"]], 10, "Generic_Intelligence_Gathering", [DIP, POL], [idea("mdr_mex_consular_id"), opin("USA", "mdr_mex_rel_15")],
  "La matrícula consular", "The Consular ID", "Los consulados mexicanos emiten una identificación para quienes viven sin papeles en el norte.",
  "Mexican consulates issue an ID for those living without papers in the north.", ai=35)
f("B3", [["B1"]], 10, "anti_immigration1", [DIP, INT], [idea("mdr_mex_smart_border"), stab(-0.01)],
  "La frontera inteligente", "The Smart Border", "En 2002, México y Estados Unidos acuerdan 22 puntos para vigilar el comercio y el cruce.",
  "In 2002, Mexico and the United States agree on 22 points to monitor trade and crossings.", avail="date > 2002.3.1", ai=40)
f("B4", [["B3"]], 10, "Generic_Barricade", [DIP, INT], [idea("mdr_mex_wall_anger"), pp(13), opin("USA", "mdr_mex_rel_neg_15")],
  "La Ley de Cerco Seguro", "The Secure Fence Act", "En 2006 el Congreso de Estados Unidos autoriza más de mil kilómetros de valla en la frontera.",
  "In 2006 the United States Congress authorises over a thousand kilometres of fence along the border.", avail="date > 2006.10.1", ai=40)
f("B5", [["B4"]], 10, "Generic_Secret_Meeting", [DIP, POL], [opin("USA", "mdr_mex_rel_15"), pp(23)],
  "Diplomacia migratoria", "Migration Diplomacy", "Calderón pide a Washington una reforma integral a la ley migratoria.",
  "Calderón asks Washington for comprehensive reform of immigration law.", avail="date > 2007.1.1", ai=30)
f("B6", [["B5"]], 10, "Generic_Working_Women", [DIP, STA], [idea("mdr_mex_daca"), pp(13)],
  "Dreamers y DACA", "Dreamers and DACA", "En 2012 Obama protege a los jóvenes llegados de niños. México los acoge en su diplomacia.",
  "In 2012 Obama protects the young who arrived as children. Mexico embraces them in its diplomacy.", avail="date > 2012.6.1", ai=35)
f("B7", [["B6"]], 10, "Generic_Red_Cross", [DIP, STA], [stab(-0.02), pp(-13)],
  "La crisis de menores no acompañados", "The Unaccompanied Minors Crisis", "En 2014 decenas de miles de niños centroamericanos llegan solos a Texas.",
  "In 2014 tens of thousands of Central American children reach Texas alone.", avail="date > 2014.5.1", ai=40)
f("B8", [["B7"]], 10, "anti_immigration2", [DIP, INT], [idea("mdr_mex_frontera_sur"), opin("USA", "mdr_mex_rel_15")],
  "Programa Frontera Sur", "Southern Border Programme", "En 2014 México refuerza su frontera con Guatemala y deporta más centroamericanos.",
  "In 2014 Mexico reinforces its Guatemala border and deports more Central Americans.", avail="date > 2014.7.1", ai=45)
f("B9", [["B8"]], 10, "refugees", [DIP, INT], [tidea("mdr_mex_caravans", 730), stab(-0.03)],
  "Las caravanas de 2018", "The 2018 Caravans", "Miles de hondureños salen a pie hacia el norte por Chiapas.",
  "Thousands of Hondurans set out on foot to the north through Chiapas.", avail="date > 2018.10.1", ai=40)
f("B10", [["B9"]], 10, "Generic_Transport_Helicopter", [DIP, INT], [idea("mdr_mex_waiting_room"), opin("USA", "mdr_mex_rel_15")],
  "Quédate en México", "Remain in Mexico", "A partir de 2019 los solicitantes de asilo esperan en territorio mexicano el resultado de su caso.",
  "From 2019 asylum seekers wait on Mexican territory for the result of their case.", avail="date > 2019.1.1", ai=40)
f("B11", [["B10"]], 10, "Trade_with_the_east", [DIP, ECO], [tidea("mdr_mex_tariff_pressure", 90), stab(-0.02)],
  "La amenaza de aranceles", "The Tariff Threat", "En junio de 2019 Trump amenaza con aranceles; México despliega la Guardia Nacional.",
  "In June 2019 Trump threatens tariffs; Mexico deploys the National Guard.", avail="date > 2019.5.1", ai=45)
f("B12", [["B11"]], 10, "MEX_The_Mexican_army", [DIP, MIL], [idea("mdr_mex_border_security"), man(20000)],
  "La Guardia Nacional en las fronteras", "The National Guard on the Borders", "Seis mil guardias en la frontera norte y la sur. Los cruces caen un 70% en meses.",
  "Six thousand guards on the northern and southern borders. Crossings fall by 70% within months.", avail="date > 2019.6.1", ai=45)
f("B13", [["B12"]], 10, "Generic_Policeman", [DIP, INT], [idea("mdr_mex_cbp_one"), stab(0.01)],
  "CBP One y citas de asilo", "CBP One and Asylum Appointments", "Una aplicación decide quién entra y cuándo.",
  "An app decides who enters and when.", avail="date > 2023.1.1", ai=40)
f("B14", [["B13"]], 10, "Generic_Naval_Treaty", [DIP], [idea("mdr_mex_safe_third_country"), opin("USA", "mdr_mex_rel_15")],
  "Acuerdo de tercer país seguro", "Safe Third Country Agreement", "México acepta recibir devueltos de otras nacionalidades.",
  "Mexico agrees to receive returnees of other nationalities.", avail="date > 2023.5.1", ai=40)
f("B15", [["B14"]], 10, "Generic_Red_Cross", [DIP, STA], [tidea("mdr_mex_deportees", 730), stab(-0.02)],
  "Deportaciones masivas, 2025", "Mass Deportations, 2025", "Washington expulsa a cientos de miles hacia México.",
  "Washington expels hundreds of thousands to Mexico.", avail="date > 2025.1.1", ai=45)
f("B16", [["B15"]], 10, "labor_unions", [DIP, STA], [idea("mdr_mex_reintegration"), money(-0.05)],
  "México te abraza", "Mexico Embraces You", "Un programa para dar identidad, empleo y vivienda a quienes regresan.",
  "A programme to give identity, jobs and housing to those who return.", avail="date > 2025.1.1", ai=45)

# ---- northern border economy and water ----
f("B17", [["B1"]], 10, "construct_factory", [ECO, INT], [idea("mdr_mex_border_city"), build(BAJA, "infrastructure")],
  "Tijuana y Mexicali", "Tijuana and Mexicali", "Una de las zonas urbanas de más rápido crecimiento del continente.",
  "One of the continent's fastest-growing urban areas.", ai=30)
f("B18", [["B17"]], 10, "Generic_Major_City", [ECO, INT], [build(CHI, "infrastructure"), stab(0.02)],
  "Ciudad Juárez", "Ciudad Juárez", "Una ciudad de un millón y medio sobre un desierto, entre fábricas y violencia.",
  "A city of one and a half million on a desert, between factories and violence.", ai=30)
f("B19", [["B18"]], 10, "MEX_Reform_police_training", [INT, STA], [cartel(-3, -1), stab(0.03)],
  "Todos somos Juárez", "We Are All Juárez", "Un plan federal de 2010 para recuperar una de las ciudades más violentas del mundo.",
  "A federal plan from 2010 to recover one of the world's most violent cities.", avail="date > 2010.2.1", ai=40)
f("B20", [["B17"]], 10, "Generic_Public_Works", [ECO], [idea("mdr_mex_nafta_trucks"), build(NLE, "infrastructure")],
  "Puentes de Laredo y El Paso", "Laredo and El Paso Bridges", "Más de la mitad del comercio terrestre cruza por Laredo.",
  "More than half of land trade crosses at Laredo.", ai=35)
f("B21", [["B20"]], 10, "Generic_Railroads", [ECO, INT], [build(NLE, "infrastructure"), money(0.05)],
  "Trenes de carga al norte", "Freight Trains North", "Kansas City Southern y Ferromex mueven el comercio por ferrocarril.",
  "Kansas City Southern and Ferromex move trade by rail.", ai=30)
f("B22", [["B21"]], 10, "Generic_Transport_Aircraft", [ECO], [build(NLE, "air_base"), money(0.05)],
  "Aeropuertos de la frontera", "Border Airports", "Monterrey, Tijuana y Ciudad Juárez crecen como centros de carga.",
  "Monterrey, Tijuana and Ciudad Juárez grow as cargo hubs.", ai=25)
f("B23", [["B20"]], 10, "water_conservation", [ECO, DIP], [idea("mdr_mex_water_treaty"), opin("USA", "mdr_mex_rel_15")],
  "Tratado de aguas de 1944", "The 1944 Water Treaty", "El agua del río Bravo y del Colorado, repartida entre vecinos.",
  "The water of the Rio Grande and the Colorado, shared among neighbours.", ai=30)
f("B24", [["B23"]], 10, "economic_water_supply", [ECO, ENV], [build(CHI, "infrastructure"), stab(0.02)],
  "Sequía en el norte", "Drought in the North", "Chihuahua y Tamaulipas pelean con Estados Unidos por cada metro cúbico.",
  "Chihuahua and Tamaulipas fight with the United States over every cubic metre.", avail="date > 2020.1.1", ai=30)
f("B25", [["B23"]], 10, "economic_water_supply", [ECO], [build(BAJA, "infrastructure"), money(0.05)],
  "Desaladora de Rosarito", "Rosarito Desalination", "Agua del Pacífico para Tijuana y para el sur de California.",
  "Pacific water for Tijuana and southern California.", avail="date > 2015.1.1", ai=25)
f("B26", [["B20"]], 10, "Generic_Policeman", [INT, ECO], [idea("mdr_mex_border_open_trade"), pp(11)],
  "Aduanas conjuntas", "Joint Customs", "Inspecciones coordinadas con Estados Unidos y carriles rápidos para empresas confiables.",
  "Customs inspections coordinated with the United States and fast lanes for reliable firms.", avail="date > 2008.1.1", ai=30)
f("B27", [["B26"]], 10, "economic_it", [ECO], [money(0.07), corr_down()],
  "Ventanilla única de comercio", "Single Trade Window", "Un solo trámite digital para cruzar con mercancías.",
  "A single digital procedure to cross with goods.", avail="date > 2012.1.1", ai=30)

# ---- migration policy and southern border ----
f("B28", [["B8"]], 10, "refugees", [INT, STA], [idea("mdr_mex_refuge"), stab(0.01)],
  "Comisión Mexicana de Ayuda a Refugiados", "Mexican Commission for Refugee Aid", "Se multiplican las solicitudes de asilo en Tapachula.",
  "Asylum claims multiply at Tapachula.", avail="date > 2015.1.1", ai=30)
f("B29", [["B28"]], 10, "Generic_Red_Cross", [STA, INT], [idea("mdr_mex_migrant_health"), stab(0.02)],
  "Albergues para migrantes", "Migrant Shelters", "La Iglesia y las ONG sostienen casas de acogida en el sur y en el norte.",
  "The Church and NGOs sustain shelters in the south and the north.", ai=25)
f("B30", [["B28"]], 10, "pro_immigration1", [INT, POL], [stab(0.02), pp(13)],
  "Ley de migración de 2011", "The 2011 Migration Law", "La nueva ley despenaliza la entrada irregular y crea la visa humanitaria.",
  "The new law decriminalises irregular entry and creates the humanitarian visa.", avail="date > 2011.5.1", ai=30)
f("B31", [["B30"]], 10, "Generic_Support_Equipment", [INT, DIP], [opin("GUA", "mdr_mex_rel_15"), opin("HON", "mdr_mex_rel_15"), opin("ELS", "mdr_mex_rel_15")],
  "Plan de desarrollo con Centroamérica", "Development Plan With Central America", "Empleo en el origen para reducir los motivos de salir.",
  "Jobs at the origin to reduce the reasons for leaving.", avail="date > 2019.1.1", ai=35)
f("B32", [["B31"]], 10, "MEX_Social_investments", [ECO, DIP], [money(-0.05), opin("GUA", "mdr_mex_rel_15")],
  "Sembrando Vida en Centroamérica", "Sowing Life in Central America", "Se extiende el programa a Honduras y El Salvador.",
  "The programme extends to Honduras and El Salvador.", avail="date > 2019.12.1", ai=aim(25, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("B33", [["B29", "B16"]], 15, "focus_generic_democratic_europe", [STA, DIP], [stab(0.04), idea("mdr_mex_bi_national")],
  "México binacional", "Binational Mexico", "Treinta y seis millones de personas de origen mexicano en Estados Unidos hacen un puente vivo entre los dos países.",
  "Thirty-six million people of Mexican origin in the United States form a living bridge between the two countries.", ai=30)
