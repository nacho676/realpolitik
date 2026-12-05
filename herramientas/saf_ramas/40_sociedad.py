# South Africa, society branch (S): HIV/AIDS and health, schools and universities, crime, land, grants, immigration, unrest, civil laws.
# Runs inside make_sudafrica.py.

# ---- spirits ----
idea_def("mdr_saf_aids_epidemic", "demographic_crisis", {"stability_factor": -0.04, "monthly_population": -0.08, "productivity_growth_modifier": -0.003},
         "La epidemia de VIH", "The HIV Epidemic", "Casi uno de cada cinco adultos vive con el virus: la mayor epidemia del mundo.", "Almost one adult in five lives with the virus: the largest epidemic in the world.")
idea_def("mdr_saf_aids_denial", "neglected_education", {"stability_factor": -0.03, "political_power_gain": 0.02, "monthly_population": -0.05},
         "Denialismo del sida", "AIDS Denialism", "El gobierno duda de la relación entre el virus y la enfermedad y retrasa los medicamentos.", "The government doubts the link between virus and disease and delays the medicines.")
idea_def("mdr_saf_arv_program", "health_care2", {"stability_factor": 0.03, "monthly_population": 0.06, "productivity_growth_modifier": 0.002},
         "Programa de antirretrovirales", "Antiretroviral Programme", "El mayor programa de tratamiento del mundo, con más de cinco millones de pacientes.", "The largest treatment programme in the world, with over five million patients.")
idea_def("mdr_saf_hct_campaign", "health_03", {"stability_factor": 0.02, "monthly_population": 0.03},
         "Campaña de pruebas", "Testing Campaign", "Veinte millones de pruebas voluntarias desde 2010.", "Twenty million voluntary tests since 2010.")
idea_def("mdr_saf_clinic_network", "health_02", {"stability_factor": 0.03, "monthly_population": 0.03},
         "Red de clínicas", "Clinic Network", "Atención gratuita primaria para madres y niños, con 1.500 clínicas nuevas.", "Free primary care for mothers and children, with 1,500 new clinics.")
idea_def("mdr_saf_nhi", "partially_nationalized_healthcare", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": -0.03, "monthly_population": 0.03},
         "Seguro nacional de salud", "National Health Insurance", "Un fondo único para pagar la atención de todos.", "A single fund to pay for everyone's care.")
idea_def("mdr_saf_covid_lockdown", "great_depression2", {"stability_factor": -0.03, "productivity_growth_modifier": -0.005, "political_power_gain": 0.03},
         "Confinamiento estricto", "Strict Lockdown", "Cinco semanas de nivel 5 con alcohol y cigarrillos prohibidos.", "Five weeks at level 5 with alcohol and cigarettes banned.")
idea_def("mdr_saf_vaccine_hub", "generic_healthcare", {"stability_factor": 0.02, "research_speed_factor": 0.04},
         "Polo de vacunas", "Vaccine Hub", "Aspen, Biovac y el centro de ARNm de Afrigen fabrican en el continente.", "Aspen, Biovac and Afrigen's mRNA hub make vaccines on the continent.")
idea_def("mdr_saf_obe", "ukr_our_education", {"research_speed_factor": 0.02, "stability_factor": -0.01},
         "Educación por resultados", "Outcomes-Based Education", "El currículo de 1998 se descarta por confuso.", "The 1998 curriculum is dropped as confusing.")
idea_def("mdr_saf_no_fee_schools", "ukr_our_education", {"stability_factor": 0.03, "research_speed_factor": 0.02},
         "Escuelas sin cuota", "No-Fee Schools", "Los dos quintiles más pobres no pagan matrícula.", "The poorest two quintiles pay no school fees.")
idea_def("mdr_saf_fees_must_fall", "youth_radicalization", {"stability_factor": -0.04, "research_speed_factor": -0.03},
         "Las tasas deben caer", "Fees Must Fall", "Los estudiantes toman las universidades en 2015 y 2016.", "Students occupy the universities in 2015 and 2016.")
idea_def("mdr_saf_free_higher_ed", "ukr_our_education", {"research_speed_factor": 0.05, "stability_factor": 0.03, "tax_gain_multiplier_modifier": -0.02},
         "Educación superior gratuita", "Free Higher Education", "Los hogares pobres no pagan matrícula universitaria desde 2018.", "Poor households pay no university fees from 2018.")
idea_def("mdr_saf_crime_wave", "political_violence", {"stability_factor": -0.03, "political_power_gain": -0.02},
         "Ola de crimen", "Crime Wave", "Casi 60 homicidios por día en 2010 y más de 70 en 2023.", "Nearly 60 murders a day in 2010 and over 70 in 2023.")
idea_def("mdr_saf_police_reform", "police_04", {"stability_factor": 0.03, "political_power_gain": 0.02},
         "Reforma policial", "Police Reform", "Una fuerza más civil, con unidades especializadas.", "A more civilian force with specialist units.")
idea_def("mdr_saf_gbv_emergency", "generic_political_pressure", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Plan contra la violencia de género", "Gender-Based Violence Plan", "Tras las marchas de 2019 el gobierno financia refugios y fiscales especiales.", "After the 2019 marches the government funds shelters and special prosecutors.")
idea_def("mdr_saf_land_reform", "farmers", {"stability_factor": 0.02, "productivity_growth_modifier": -0.002, "political_power_gain": 0.03},
         "Reforma agraria", "Land Reform", "Se compran fincas a voluntarios y se las entregan a beneficiarios con poco apoyo técnico.", "Farms are bought from willing sellers and handed to beneficiaries with little technical support.")
idea_def("mdr_saf_expropriation", "landowners", {"political_power_gain": 0.06, "receiving_investment_cost_modifier": 0.07, "stability_factor": -0.02},
         "Expropiación sin compensación", "Expropriation Without Compensation", "La ley permite expropiar por un rand en casos de abandono o especulación.", "The law allows expropriation for a rand in cases of abandonment or speculation.")
idea_def("mdr_saf_market_land", "agricultural_reforms", {"productivity_growth_modifier": 0.003, "stability_factor": -0.01},
         "Reforma con mercado", "Market-Led Land Reform", "Créditos y asesoría para compradores negros que adquieren tierra de mercado.", "Loans and advice for black buyers acquiring land at market prices.")
idea_def("mdr_saf_social_grants", "economy_housing", {"stability_factor": 0.04, "tax_gain_multiplier_modifier": -0.03},
         "Subsidios sociales", "Social Grants", "Cerca de 18 millones de personas reciben una pensión, un subsidio infantil o por discapacidad.", "About 18 million people receive a pension, child or disability grant.")
idea_def("mdr_saf_rdp_housing", "economy_housing", {"stability_factor": 0.03, "production_speed_buildings_factor": 0.03},
         "Casas RDP", "RDP Housing", "Más de cuatro millones de viviendas subsidiadas desde 1994.", "More than four million subsidised homes since 1994.")
idea_def("mdr_saf_youth_unemployment", "unemployment_rate_che", {"stability_factor": -0.03, "productivity_growth_modifier": -0.002},
         "Desempleo juvenil", "Youth Unemployment", "Uno de cada dos jóvenes busca trabajo y no lo encuentra.", "One in two young people seeks work and does not find it.")
idea_def("mdr_saf_min_wage", "labour_unions", {"stability_factor": 0.03, "productivity_growth_modifier": -0.002},
         "Salario mínimo nacional", "National Minimum Wage", "Desde 2019, un piso de 20 rands por hora.", "From 2019, a floor of 20 rand an hour.")
idea_def("mdr_saf_xenophobia", "pal_refugee_camp", {"stability_factor": -0.03, "political_power_gain": -0.02},
         "Ataques xenófobos", "Xenophobic Attacks", "Los disturbios de 2008, 2015 y 2019 dejan decenas de muertos entre inmigrantes.", "The 2008, 2015 and 2019 riots leave dozens of immigrants dead.")
idea_def("mdr_saf_july_unrest", "factory_strikes", {"stability_factor": -0.04, "productivity_growth_modifier": -0.004},
         "Disturbios de julio", "July Unrest", "Tras la cárcel de Zuma, saqueos en KwaZulu-Natal y Gauteng dejan 354 muertos.", "After Zuma's jailing, looting in KwaZulu-Natal and Gauteng leaves 354 dead.")
idea_def("mdr_saf_resilience", "economic_boom", {"stability_factor": 0.03, "productivity_growth_modifier": 0.002},
         "Resiliencia tras los disturbios", "Post-Unrest Resilience", "Se reconstruye Durban y se refuerza la inteligencia.", "Durban is rebuilt and intelligence is strengthened.")
idea_def("mdr_saf_cosatu_power", "unionist_movement", {"political_power_gain": 0.04, "stability_factor": 0.02, "productivity_growth_modifier": -0.002},
         "Poder de COSATU", "COSATU Power", "La central sindical negocia salarios por sector con cobertura amplia.", "The union federation bargains sector wages with wide coverage.")
idea_def("mdr_saf_service_protests", "generic_oppression", {"stability_factor": -0.02, "political_power_gain": -0.01},
         "Protestas por servicios", "Service-Delivery Protests", "Miles de protestas locales por agua, luz y vivienda cada año.", "Thousands of local protests a year over water, power and housing.")
idea_def("mdr_saf_rica_surveillance", "secret_police", {"political_power_gain": 0.03, "stability_factor": 0.01},
         "Ley RICA", "RICA Surveillance", "Intervención de comunicaciones sin control suficiente.", "Interception of communications without enough oversight.")

idea_def("mdr_saf_research_push", "ukr_our_education", {"research_speed_factor": 0.04},
         "Impulso a la investigación", "Research Push", "Más doctorados y más patentes.", "More doctorates and more patents.")
idea_def("mdr_saf_youth_employment", "unemployment_rate_che", {"stability_factor": 0.02, "productivity_growth_modifier": 0.002},
         "Incentivo al empleo juvenil", "Youth Employment Incentive", "El Estado paga parte del salario del primer empleo.", "The state pays part of the first job's wage.")
idea_def("mdr_saf_border_agency", "pal_refugee_camp", {"stability_factor": 0.02, "political_power_gain": 0.01},
         "Autoridad de fronteras", "Border Management Authority", "Un cuerpo propio para los 71 pasos fronterizos.", "A body of its own for the 71 border posts.")

# ---- HIV/AIDS: the fork of 2000 ----
f("S1", [], 5, "NKO_healthcare", [STA], [idea("mdr_saf_aids_epidemic"), pp(19)],
  "La epidemia de VIH", "The HIV Epidemic",
  "En 2000 el 24% de las embarazadas es positivo; hay 4,2 millones de infectados y la esperanza de vida cae a 55 años.",
  "In 2000 24% of pregnant women test positive; there are 4.2 million infected and life expectancy falls to 55.", ai=45)
f("S2A", [["S1"]], 10, "Generic_Spy_Communist", [STA, POL], ["country_event = { id = mdr_saf.6 }", idea("mdr_saf_aids_denial"), pp(19)],
  "Dudar de la ciencia", "Doubting the Science",
  "El presidente Mbeki y la ministra Tshabalala-Msimang cuestionan el vínculo entre VIH y sida y promueven remedios caseros.",
  "President Mbeki and Minister Tshabalala-Msimang question the HIV-AIDS link and promote home remedies.", mutex=("S2B",), avail="date < 2008.9.25", ai=aim(30, (0.3, "date > 2003.1.1")))
f("S2B", [["S1"]], 10, "ARM_free_healthcare", [STA], [idea("mdr_saf_arv_program"), pp(-19), money(-0.29)],
  "Tratamiento antirretroviral temprano", "Early Antiretroviral Treatment",
  "El Estado compra medicamentos genéricos desde 2000 y salva a cientos de miles de personas.",
  "The state buys generic medicines from 2000 and saves hundreds of thousands of lives.", mutex=("S2A",), ai=ahist(2))
f("S3", [["S2A", "S2B"]], 10, "Generic_Ripping_Papers", [STA, POL], [pp(-13), stab(0.02)],
  "La Corte ordena tratar", "The Court Orders Treatment",
  "En 2002 la Corte Constitucional ordena dar nevirapina a las embarazadas tras la demanda de la Campaña de Acción por el Tratamiento.",
  "In 2002 the Constitutional Court orders nevirapine for pregnant women after the Treatment Action Campaign's suit.", avail="date > 2002.7.5", ai=40)
f("S4", [["S3"]], 10, "NKO_healthcare", [STA], [rmidea("mdr_saf_aids_denial"), idea("mdr_saf_arv_program"), money(-0.43)],
  "Plan nacional de antirretrovirales", "National Antiretroviral Plan",
  "El gabinete aprueba en noviembre de 2003 el plan de tratamiento universal.",
  "In November 2003 the cabinet approves the universal treatment plan.", avail="date > 2003.11.1", ai=40)
f("S5", [["S4"]], 10, "american_healthcare", [STA], [idea("mdr_saf_hct_campaign"), stab(0.02)],
  "Campaña de pruebas de 2010", "The 2010 Testing Drive",
  "Zuma se hace la prueba en público y el país multiplica las pruebas voluntarias.",
  "Zuma takes a test in public and the country multiplies voluntary tests.", avail="date > 2010.4.1", ai=40)
f("S6", [["S5"]], 10, "NKO_healthcare", [STA], [stab(0.02), tidea("mdr_saf_arv_program", 1825)],
  "90-90-90 y tratamiento para todos", "90-90-90 and Treatment for All",
  "Desde 2016 cualquier infectado recibe tratamiento sin esperar al conteo bajo de defensas.",
  "From 2016 anyone infected receives treatment without waiting for a low count.", avail="date > 2016.9.1", ai=35)

# ---- health ----
f("S10", [["S1"]], 10, "ARM_free_healthcare", [STA], [idea("mdr_saf_clinic_network"), build(GAU, "infrastructure")],
  "Clínicas de atención primaria", "Primary Care Clinics",
  "Atención gratuita desde 1994 para embarazadas y niños menores de seis años, ampliada a toda la población primaria.",
  "Free care since 1994 for pregnant women and children under six, widened to the whole primary system.", ai=35)
f("S11", [["S10"]], 10, "London_Health_Academy", [STA, RES], [stab(0.02), tidea("mdr_saf_vaccine_hub", 1460)],
  "Reforma de hospitales y médicos", "Hospital and Doctor Reform",
  "Cuba envía médicos, se abren escuelas de medicina y se paga mejor en el campo.",
  "Cuba sends doctors, medical schools open and rural pay improves.", ai=25)
f("S12", [["S11"]], 10, "american_healthcare", [STA, EXP], [idea("mdr_saf_nhi"), money(-0.29)],
  "Seguro nacional de salud", "National Health Insurance",
  "El libro blanco de 2011 y la ley de 2024 crean un fondo único; la oposición y las aseguradoras litigan.",
  "The 2011 white paper and the 2024 law create a single fund; the opposition and insurers go to court.", avail="date > 2011.8.1", ai=30)
f("S13", [["S11"]], 10, "NKO_healthcare", [STA], ["mdr_saf_covid_start = yes"],
  "Confinamiento por COVID", "COVID Lockdown",
  "El 26 de marzo de 2020 el país entra en nivel 5, el confinamiento más estricto del continente.",
  "On 26 March 2020 the country enters level 5, the strictest lockdown on the continent.", avail="date > 2020.3.15", ai=40)
f("S14", [["S13"]], 10, "american_healthcare", [STA], [tidea("mdr_saf_covid_lockdown", 120), stab(0.02), money(-0.37)],
  "Vacunación contra el COVID", "COVID Vaccination",
  "La campaña de 2021 llega tarde por la compra tardía, pero acaba cubriendo a la mitad de los adultos.",
  "The 2021 campaign starts late after late purchases, but ends up covering half of all adults.", avail="date > 2021.2.17", ai=40)
f("S15", [["S14"]], 10, "Generic_Intelligence_Gathering", [STA, RES], [idea("mdr_saf_vaccine_hub"), build(GAU, "industrial_complex")],
  "Polo de vacunas de África", "Africa's Vaccine Hub",
  "Afrigen copia la vacuna de ARNm y Aspen y Biovac llenan viales en el continente.",
  "Afrigen copies the mRNA vaccine and Aspen and Biovac fill vials on the continent.", avail="date > 2021.6.1", ai=30)

# ---- schools and universities ----
f("S20", [["S1"]], 10, "Communist_Education", [STA, RES], [idea("mdr_saf_obe"), stab(0.02)],
  "Curriculum 2005", "Curriculum 2005",
  "La educación por resultados se aplica con pocos maestros capacitados y se descarta en 2010.",
  "Outcomes-based education is applied with few trained teachers and dropped in 2010.", ai=25)
f("S21", [["S20"]], 10, "BLR_High_quality_education", [STA, RES], [idea("mdr_saf_no_fee_schools"), stab(0.03)],
  "Escuelas sin cuota", "No-Fee Schools",
  "Desde 2007 las escuelas de los dos quintiles más pobres no cobran matrícula.",
  "From 2007 schools in the poorest two quintiles charge no fees.", avail="date > 2006.6.1", ai=35)
f("S22", [["S21"]], 10, "CHI_school", [STA, RES], [pp(17), tidea("mdr_saf_free_higher_ed", 730)],
  "Becas de la NSFAS", "NSFAS Bursaries",
  "El plan de ayuda financiera estudiantil crece y llega a casi un millón de universitarios.",
  "The student financial aid scheme grows to nearly a million university students.", ai=30)
f("S23A", [["S22"]], 10, "Farmers_strike", [STA, POL], ["country_event = { id = mdr_saf.11 }", idea("mdr_saf_fees_must_fall"), pp(-13)],
  "Las tasas deben caer", "Fees Must Fall",
  "En octubre de 2015 las marchas estudiantiles obligan a congelar la matrícula.",
  "In October 2015 student marches force a freeze on fees.", avail="date > 2015.10.1", ai=40)
f("S23B", [["S23A"]], 10, "BLR_High_quality_education", [STA, RES, EXP], [rmidea("mdr_saf_fees_must_fall"), idea("mdr_saf_free_higher_ed"), money(-0.57)],
  "Educación superior gratuita", "Free Higher Education",
  "En diciembre de 2017 Zuma anuncia la gratuidad para los hogares con menos de 350.000 rands al año.",
  "In December 2017 Zuma announces free tuition for households under 350,000 rand a year.", avail="date > 2017.12.16", ai=40)
f("S24", [["S21"]], 10, "mining_research", [STA, RES], [stab(0.02), pp(23)],
  "Escuelas técnicas y TVET", "Technical and TVET Colleges",
  "Fusión de 150 institutos técnicos en 50 colegios para formar artesanos y electricistas.",
  "Fifty colleges are formed from 150 technical institutes to train artisans and electricians.", ai=25)
f("S25", [["S22"]], 10, "Generic_Cult_of_Reason", [RES], [tidea("mdr_saf_research_push", 1825)],
  "Universidades de investigación", "Research Universities",
  "Wits, Ciudad del Cabo y Stellenbosch compiten con las mejores de África.",
  "Wits, Cape Town and Stellenbosch compete with Africa's best.", ai=25)

# ---- crime ----
f("S30", [["S1"]], 10, "Generic_Policeman", [INT, STA], [idea("mdr_saf_crime_wave"), pp(11)],
  "La inseguridad", "Insecurity",
  "Con 40 homicidios por cada 100.000 habitantes y violencia en las casas y las calles, la seguridad domina las encuestas.",
  "With 40 murders per 100,000 and violence in homes and streets, security dominates the polls.", ai=40)
f("S31", [["S30"]], 10, "ISR_police_stuff", [INT, STA], [idea("mdr_saf_police_reform"), stab(0.02)],
  "Reforma de la policía", "Police Reform",
  "La policía se desmilitariza, vuelve a usar grados civiles en 1995 y crea unidades de investigación especiales.",
  "The police are demilitarised, return to civilian ranks and create special investigation units.", ai=25)
f("S32", [["S31"]], 10, "Dutch_Military_Police", [INT, MIL], [pp(17), stab(0.03)],
  "Operación Mundial 2010", "Operation World Cup 2010",
  "Se compran helicópteros, vehículos y radios y se entrenan 40.000 policías para el torneo.",
  "Helicopters, vehicles and radios are bought and 40,000 police trained for the tournament.", avail="date > 2008.1.1", ai=35)
f("S33", [["S31"]], 10, "Generic_Working_Women", [INT, STA], ["country_event = { id = mdr_saf.3 }"],
  "Violencia de género", "Gender-Based Violence",
  "En 2019 miles marchan por las mujeres asesinadas y el presidente declara una segunda pandemia.",
  "In 2019 thousands march for murdered women and the president declares a second pandemic.", avail="date > 2019.9.1", ai=40)
f("S34", [["S31"]], 10, "ITA_Focus_Prisoners_Rights", [INT], [stab(0.02), pp(11)],
  "Prisiones y justicia penal", "Prisons and Criminal Justice",
  "Cárceles al 130% de su capacidad, juicios más lentos y pocas condenas en delitos graves.",
  "Prisons at 130% capacity, slower trials and few convictions in serious crimes.", ai=20)
f("S35", [["S31"]], 10, "cyber_police", [INT, POL], [idea("mdr_saf_rica_surveillance"), "mdr_saf_surveillance_up = yes"],
  "Vigilancia y ley RICA", "Surveillance and RICA",
  "La ley de 2002 permite interceptar comunicaciones; en 2021 un tribunal exige más control.",
  "The 2002 law allows intercepting communications; in 2021 a court demands more oversight.", avail="date > 2002.1.1", ai=20)
f("S36", [["S32"]], 10, "HK_police_department", [INT], [build(GAU, "infrastructure"), stab(0.02)],
  "Seguridad privada y comunitaria", "Private and Community Security",
  "Más de 2.500 empresas de seguridad privada emplean a más personas que la policía.",
  "More than 2,500 private security firms employ more people than the police.", ai=20)
f("S37", [["S31"]], 10, "Mountain_Top_Mining", [INT, ECO], [stab(0.02), pp(11)],
  "Los zama zamas", "The Zama Zamas",
  "Mineros ilegales y bandas armadas explotan las galerías abandonadas del Rand.",
  "Illegal miners and armed gangs work the abandoned galleries of the Rand.", avail="date > 2010.1.1", ai=25)

# ---- land, grants and work ----
f("S40", [["S1"]], 10, "Farm_national_movement", [STA, ECO], [idea("mdr_saf_land_reform"), pp(17)],
  "Reforma agraria y restitución", "Land Reform and Restitution",
  "Desde 1994 se compra tierra a quien quiera vender con la meta de pasar 30% a manos negras; se logra menos de la mitad.",
  "Since 1994 land is bought from willing sellers with a 30% target for black ownership; less than half is reached.", ai=35)
f("S41A", [["S40"]], 10, "Farmers_strike", [STA, POL], ["country_event = { id = mdr_saf.17 }", rmidea("mdr_saf_land_reform"), idea("mdr_saf_expropriation"), party(P_EFF, 0.05), party(P_ANC, 0.03)],
  "Expropiación sin compensación", "Expropriation Without Compensation",
  "En 2018 el ANC aprueba la meta, y la ley de 2024 permite expropiar sin pagar en casos acotados.",
  "In 2018 the ANC approves the aim, and the 2024 law allows expropriation without payment in narrow cases.", mutex=("S41B",), avail="date > 2018.2.27", ai=aim(14, (2, "date > 2024.10.1")))
f("S41B", [["S40"]], 10, "focus_generic_agricultural_subsidies", [STA, ECO], [idea("mdr_saf_market_land"), money(-0.21), growth()],
  "Reforma con mercado y apoyo técnico", "Market-Led Reform with Support",
  "Créditos, tractores y asesores para quienes reciben fincas, a ritmo de mercado.",
  "Loans, tractors and advisers for farm beneficiaries, at market pace.", mutex=("S41A",), ai=aim(16, (0.5, "date > 2024.10.1")))
f("S42", [["S1"]], 10, "Generic_Working_Class_Family", [STA, EXP], [idea("mdr_saf_social_grants"), money(-0.43)],
  "Subsidios sociales", "Social Grants",
  "El subsidio infantil de 1998 y las pensiones sostienen a 18 millones de personas.",
  "The 1998 child grant and the pensions sustain 18 million people.", ai=35)
f("S43", [["S42"]], 10, "BRA_public_housing_programs", [STA], [idea("mdr_saf_rdp_housing"), build(GAU, "industrial_complex")],
  "Vivienda RDP", "RDP Housing",
  "Cuatro millones de casas desde 1994, pero con barrios sin transporte ni servicios.",
  "Four million houses since 1994, but in neighbourhoods without transport or services.", ai=30)
f("S44", [["S42"]], 10, "ENG_labour", [STA, EXP], [idea("mdr_saf_min_wage"), stab(0.02)],
  "Salario mínimo nacional", "National Minimum Wage",
  "La ley de 2018 fija desde 2019 un piso de 20 rands por hora.",
  "The 2018 law sets a floor of 20 rand an hour from 2019.", avail="date > 2018.11.1", ai=35)
f("S45", [["S42"]], 10, "Generic_Working_Class_Family", [STA, EXP], [idea("mdr_saf_youth_unemployment"), tidea("mdr_saf_youth_employment", 1460)],
  "Empleo juvenil", "Youth Employment",
  "El incentivo tributario de 2014 y la iniciativa presidencial subsidian el primer empleo.",
  "The 2014 tax incentive and the presidential initiative subsidise the first job.", avail="date > 2013.6.1", ai=30)
f("S46", [["S44"], ["S45"]], 10, "Generic_Loadsamoney", [STA, EXP], [money(-0.37), stab(0.04)],
  "La subvención por desastre social", "The Social Relief of Distress Grant",
  "En 2020 un subsidio de 350 rands por mes llega a once millones de desempleados.",
  "In 2020 a 350 rand monthly grant reaches eleven million jobless people.", avail="date > 2020.5.1", ai=35)

# ---- immigration and unrest ----
f("S50", [["S30"]], 10, "ITA_Focus_Passport", [STA, INT], ["country_event = { id = mdr_saf.9 }", idea("mdr_saf_xenophobia"), pp(-13)],
  "Xenofobia", "Xenophobia",
  "En mayo de 2008 las turbas matan a 62 personas y desplazan a 100.000 inmigrantes de Zimbabue, Mozambique y Somalia.",
  "In May 2008 mobs kill 62 and displace 100,000 immigrants from Zimbabwe, Mozambique and Somalia.", avail="date > 2008.5.1", ai=40)
f("S51", [["S50"]], 10, "CHI_passport", [INT], [stab(0.03), pp(17)],
  "Permisos para zimbabuenses", "Permits for Zimbabweans",
  "Un régimen especial de 2010 regulariza a 275.000 trabajadores.",
  "A special regime in 2010 regularises 275,000 workers.", avail="date > 2010.4.1", ai=30)
f("S52", [["S50"]], 10, "Generic_Redraw_Borders", [INT], [pp(11), tidea("mdr_saf_border_agency", 1460)],
  "Ley de migración y control de fronteras", "Immigration and Border Control",
  "Más inspectores en las fronteras y un libro blanco de 2017 que endurece el asilo.",
  "More inspectors on the borders and a 2017 white paper that tightens asylum.", avail="date > 2017.3.1", ai=25)
f("S60", [["S42"]], 10, "focus_PER_stage_mass_protests", [STA], ["country_event = { id = mdr_saf.4 }"],
  "Los disturbios de julio de 2021", "The July 2021 Unrest",
  "Con Zuma en la cárcel por desacato, el saqueo se extiende desde KwaZulu-Natal a Gauteng y deja 354 muertos.",
  "With Zuma jailed for contempt, looting spreads from KwaZulu-Natal to Gauteng and leaves 354 dead.", avail="date > 2021.7.7", ai=40)
f("S61", [["S60"]], 10, "construct_factory", [STA], [idea("mdr_saf_resilience"), build(KZN, "infrastructure")],
  "Reconstruir Durban", "Rebuilding Durban",
  "El gobierno repara centros comerciales, depósitos y el puerto, y refuerza la inteligencia.",
  "The government repairs malls, depots and the port, and strengthens intelligence.", ai=40)

# ---- civil laws ----
f("S70", [["S42"]], 10, "Labourist", [STA, POL], [idea("mdr_saf_cosatu_power"), "mdr_saf_unions_free = yes"],
  "COSATU y la ley laboral", "COSATU and Labour Law",
  "La Ley de Relaciones Laborales de 1995 protege la negociación sectorial y las huelgas.",
  "The 1995 Labour Relations Act protects sector bargaining and strikes.", ai=25)
f("S71", [["S70"]], 10, "Focus_Generic_Labour_Camps", [STA, POL], [idea("mdr_saf_service_protests"), "mdr_saf_assembly_free = yes"],
  "Protestas por servicios", "Service Protests",
  "Las marchas por agua, luz y casas se vuelven rutina y la policía las reprime con balas de goma.",
  "Marches for water, power and homes become routine and police answer with rubber bullets.", ai=30)
f("S72", [["S71"]], 10, "Generic_Cult_of_Reason", [STA, POL], ["mdr_saf_ngo_free = yes", stab(0.02)],
  "Sociedad civil activa", "An Active Civil Society",
  "ONG como la Campaña de Acción por el Tratamiento litigan, vigilan y exigen.",
  "NGOs such as the Treatment Action Campaign litigate, monitor and demand.", ai=30)
