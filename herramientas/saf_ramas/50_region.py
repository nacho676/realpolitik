# South Africa, region branch (R): SADC, SACU, NEPAD and the African Union, Zimbabwe, Mozambique, Angola, the DRC, peacekeeping, trade and corridors.
# Runs inside make_sudafrica.py.

# ---- spirits ----
idea_def("mdr_saf_sadc_lead", "faction_british_commonwealth", {"political_power_gain": 0.03, "stability_factor": 0.01},
         "Pretoria en la SADC", "Pretoria in the SADC", "Sudáfrica produce dos tercios del PIB de la comunidad austral.", "South Africa produces two thirds of the southern community's GDP.")
idea_def("mdr_saf_sacu_formula", "export_economy", {"tax_gain_multiplier_modifier": -0.02, "political_power_gain": 0.02},
         "Fórmula de la SACU", "SACU Formula", "Pretoria reparte la renta aduanera con Botsuana, Lesoto, Namibia y Suazilandia.", "Pretoria shares customs revenue with Botswana, Lesotho, Namibia and Swaziland.")
idea_def("mdr_saf_au_host", "African_union1", {"political_power_gain": 0.04, "stability_factor": 0.01},
         "Cuna de la Unión Africana", "Birthplace of the African Union", "La Unión Africana se lanza en Durban en 2002 y el Parlamento Panafricano tiene sede en Midrand.", "The African Union is launched in Durban in 2002 and the Pan-African Parliament sits in Midrand.")
idea_def("mdr_saf_nepad", "African_union2", {"receiving_investment_cost_modifier": -0.04, "political_power_gain": 0.02},
         "NEPAD", "NEPAD", "Una nueva alianza: buen gobierno a cambio de inversión y ayuda.", "A new partnership: good governance in return for investment and aid.")
idea_def("mdr_saf_quiet_diplomacy", "generic_diplomatic_pressure", {"political_power_gain": 0.03, "stability_factor": 0.01, "receiving_investment_cost_modifier": 0.02},
         "Diplomacia silenciosa", "Quiet Diplomacy", "Hablar con Mugabe en privado, nunca criticarlo en público.", "Talk to Mugabe in private, never criticise him in public.")
idea_def("mdr_saf_zim_refugees", "pal_refugee_camp", {"stability_factor": -0.02, "political_power_gain": -0.01},
         "Refugiados de Zimbabue", "Zimbabwean Refugees", "Entre uno y tres millones de zimbabuenses viven en Sudáfrica.", "Between one and three million Zimbabweans live in South Africa.")
idea_def("mdr_saf_zim_gnu", "coalition_army", {"political_power_gain": 0.02, "stability_factor": 0.02},
         "Gobierno de unidad de Zimbabue", "Zimbabwe Unity Government", "El acuerdo de 2008 mediado por Mbeki reparte los ministerios.", "The 2008 deal mediated by Mbeki shares out the ministries.")
idea_def("mdr_saf_peacekeeper_corps", "coalition_army", {"army_org_factor": 0.02, "political_power_gain": 0.03},
         "Cascos azules sudafricanos", "South African Peacekeepers", "Burundi, la RDC, Sudán y Comoras reciben tropas de Pretoria.", "Burundi, the DRC, Sudan and the Comoros receive troops from Pretoria.")
idea_def("mdr_saf_african_stand_by", "African_union1", {"army_morale_factor": 0.02, "political_power_gain": 0.02},
         "Fuerza africana en reserva", "African Standby Force", "Cinco brigadas regionales, una de ellas austral.", "Five regional brigades, one of them southern.")
idea_def("mdr_saf_car_trauma", "bad_army_idea", {"war_support_factor": -0.03, "army_morale_factor": -0.02},
         "Trauma de Bangui", "Bangui Trauma", "Trece soldados mueren en la República Centroafricana en marzo de 2013.", "Thirteen soldiers die in the Central African Republic in March 2013.")
idea_def("mdr_saf_cabo_delgado", "political_violence", {"stability_factor": -0.01, "political_power_gain": 0.01},
         "Misión en Cabo Delgado", "Cabo Delgado Mission", "La SADC envía una fuerza para frenar la insurgencia en el norte de Mozambique.", "The SADC sends a force to stop the insurgency in northern Mozambique.")
idea_def("mdr_saf_african_investment", "trade", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.002},
         "Empresas sudafricanas en África", "South African Firms in Africa", "MTN, Shoprite, Standard Bank y Sasol operan en el continente.", "MTN, Shoprite, Standard Bank and Sasol operate across the continent.")
idea_def("mdr_saf_corridors", "export_economy", {"tax_gain_multiplier_modifier": 0.02, "production_speed_buildings_factor": 0.03},
         "Corredores de desarrollo", "Development Corridors", "El corredor de Maputo y el norte-sur conectan puertos con las minas.", "The Maputo and north-south corridors connect ports with the mines.")
idea_def("mdr_saf_afcfta", "trade", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.01},
         "Zona de libre comercio africana", "African Free Trade Area", "Un mercado continental de 1.300 millones de personas.", "A continental market of 1.3 billion people.")
idea_def("mdr_saf_regional_gendarme", "power_projection_spirit", {"war_support_factor": 0.04, "political_power_gain": 0.03, "stability_factor": -0.02},
         "Gendarme regional", "Regional Gendarme", "Pretoria asume el papel de policía de África austral.", "Pretoria takes the role of policeman of southern Africa.")

idea_def("mdr_saf_sadc_power", "electric_grid", {"energy_gain_multiplier": 0.03, "stability_factor": 0.01},
         "Fondo común de energía", "Southern African Power Pool", "Los países australes se prestan electricidad según la hora.", "The southern states lend each other power by the hour.")

# ---- SADC and the trunk ----
f("R1", [], 5, "SAF_sadc", [DIP], [idea("mdr_saf_sadc_lead"), opin("BOT", "mdr_saf_rel_15"), opin("NAM", "mdr_saf_rel_15"), opin("MOZ", "mdr_saf_rel_15")],
  "La SADC y el sur de África", "The SADC and Southern Africa",
  "La Comunidad de Desarrollo de África Austral reúne a catorce países con Sudáfrica como motor económico.",
  "The Southern African Development Community gathers fourteen states with South Africa as the economic engine.", ai=40)
f("R2", [["R1"]], 10, "customs_union", [DIP, ECO], [idea("mdr_saf_sacu_formula"), opin("BOT", "mdr_saf_rel_15"), opin("LES", "mdr_saf_rel_15"), opin("SWA", "mdr_saf_rel_15")],
  "La Unión Aduanera de África Austral", "The Southern African Customs Union",
  "El acuerdo de 2002 cambia la fórmula de reparto y crea instituciones comunes.",
  "The 2002 agreement changes the revenue formula and creates shared institutions.", avail="date > 2002.1.1", ai=30)
f("R3", [["R1"]], 10, "African_union_focus", [DIP], [idea("mdr_saf_nepad"), pp(31)],
  "NEPAD", "NEPAD",
  "Mbeki, Obasanjo y Bouteflika lanzan en 2001 la Nueva Alianza para el Desarrollo de África.",
  "Mbeki, Obasanjo and Bouteflika launch the New Partnership for Africa's Development in 2001.", avail="date > 2001.1.1", ai=40)
f("R4", [["R3"]], 10, "AFR_unite_africa", [DIP], [idea("mdr_saf_au_host"), pp(37)],
  "La Unión Africana nace en Durban", "The African Union Is Born in Durban",
  "En julio de 2002 la OUA se disuelve y Mbeki preside la primera cumbre.",
  "In July 2002 the OAU is dissolved and Mbeki chairs the first summit.", avail="date > 2002.7.1", ai=40)
f("R5", [["R4"]], 10, "African_union_focus", [DIP, MIL], [idea("mdr_saf_african_stand_by"), exp(10)],
  "Fuerza africana en reserva", "The African Standby Force",
  "La brigada austral recibe oficiales sudafricanos y fondos de entrenamiento.",
  "The southern brigade receives South African officers and training funds.", ai=30)
f("R6", [["R4"]], 10, "Generic_Public_Works", [DIP], [pp(23), build(GAU, "infrastructure")],
  "Parlamento Panafricano en Midrand", "The Pan-African Parliament in Midrand",
  "La sede de un parlamento africano en Gauteng reafirma el papel de Pretoria.",
  "Hosting an African parliament in Gauteng reaffirms Pretoria's role.", avail="date > 2004.3.1", ai=25)

# ---- Zimbabwe ----
f("R10", [["R1"]], 10, "Farmers_strike", [DIP], [idea("mdr_saf_zim_refugees"), pp(-11)],
  "La crisis de Zimbabue", "The Zimbabwe Crisis",
  "Desde 2000 las ocupaciones de tierras y la inflación empujan a millones a cruzar el Limpopo.",
  "From 2000 land occupations and inflation push millions across the Limpopo.", avail="date > 2000.3.1", ai=40)
f("R11A", [["R10"]], 10, "Generic_Intelligence_Gathering", [DIP], [idea("mdr_saf_quiet_diplomacy"), opin("ZIM", "mdr_saf_rel_25")],
  "Diplomacia silenciosa", "Quiet Diplomacy",
  "Mbeki rechaza sanciones, vota con Mugabe en la ONU y mantiene abierta la frontera.",
  "Mbeki rejects sanctions, votes with Mugabe at the UN and keeps the border open.", mutex=("R11B",), ai=aim(30, (0.3, "date > 2013.1.1")))
f("R11B", [["R10"]], 10, "Generic_Spy_Sabotage", [DIP], [opin("ZIM", "mdr_saf_rel_neg_25"), opin("ENG", "mdr_saf_rel_15"), opin("USA", "mdr_saf_rel_15")],
  "Sanciones contra Mugabe", "Sanctions on Mugabe",
  "Pretoria apoya las sanciones de Occidente y cierra el crédito eléctrico.",
  "Pretoria backs Western sanctions and shuts the electricity credit.", mutex=("R11A",), ai=ahist(2))
f("R12", [["R11A", "R11B"]], 10, "Generic_Intelligence_Gathering", [DIP], [pp(23), opin("ZIM", "mdr_saf_rel_15")],
  "Mediación de Mbeki en 2007", "Mbeki's 2007 Mediation",
  "La SADC encarga a Mbeki que medie entre ZANU-PF y el MDC.",
  "The SADC asks Mbeki to mediate between ZANU-PF and the MDC.", avail="date > 2007.3.1", ai=40)
f("R13", [["R12"]], 10, "KHM_democratic_coalition", [DIP], [idea("mdr_saf_zim_gnu"), stab(0.02)],
  "Acuerdo político global", "The Global Political Agreement",
  "En septiembre de 2008 Mugabe y Tsvangirai firman un gobierno compartido que termina en 2013.",
  "In September 2008 Mugabe and Tsvangirai sign a power-sharing government that ends in 2013.", avail="date > 2008.9.1", ai=40)
f("R14", [["R13"]], 10, "Generic_Redraw_Borders", [DIP], [pp(17), opin("ZIM", "mdr_saf_rel_15")],
  "El golpe de noviembre de 2017", "The November 2017 Coup",
  "El ejército saca a Mugabe y Pretoria reconoce a Emmerson Mnangagwa.",
  "The army removes Mugabe and Pretoria recognises Emmerson Mnangagwa.", avail="date > 2017.11.15", ai=40)
f("R15", [["R14"]], 10, "focus_generic_industry_investment", [DIP, ECO], [opin("ZIM", "mdr_saf_rel_15"), money(0.29)],
  "Zimbabue: deuda y energía", "Zimbabwe: Debt and Power",
  "Pretoria negocia pagos de electricidad y libra permisos de trabajo.",
  "Pretoria negotiates electricity payments and eases work permits.", ai=25)

# ---- Mozambique, Angola, the Great Lakes ----
f("R20", [["R1"]], 10, "Generic_Transport_Helicopter", [DIP, MIL], [opin("MOZ", "mdr_saf_rel_25"), exp(10)],
  "Las inundaciones de Mozambique", "The Mozambique Floods",
  "En febrero de 2000 helicópteros sudafricanos rescatan a miles de personas del río Limpopo.",
  "In February 2000 South African helicopters rescue thousands from the Limpopo river.", avail="date > 2000.2.1", ai=35)
f("R21", [["R20"]], 10, "africa_rail", [DIP, ECO], [idea("mdr_saf_corridors"), build(MPU, "infrastructure")],
  "El corredor de Maputo", "The Maputo Corridor",
  "Una autopista, un puerto y una vía llevan los minerales del Transvaal al Índico.",
  "A highway, a port and a rail line carry Transvaal minerals to the Indian Ocean.", ai=30)
f("R22", [["R21"]], 10, "Generic_Transport_Aircraft", [DIP, MIL], [idea("mdr_saf_cabo_delgado"), exp(10), opin("MOZ", "mdr_saf_rel_25")],
  "Misión en Cabo Delgado", "Cabo Delgado Mission",
  "En 2021 una fuerza de la SADC va a combatir la insurgencia de Ansar al Sunna.",
  "In 2021 a SADC force goes to fight the Ansar al-Sunna insurgency.", avail="date > 2021.7.1", ai=35)
f("R25", [["R1"]], 10, "angolan_oil", [DIP, ECO], [opin("AGL", "mdr_saf_rel_25"), money(0.21)],
  "Angola y la reconstrucción", "Angola and Reconstruction",
  "Tras la muerte de Savimbi en 2002 las empresas sudafricanas obtienen contratos de obras y supermercados.",
  "After Savimbi's death in 2002 South African firms win construction and retail contracts.", avail="date > 2002.2.22", ai=35)
f("R30", [["R3"]], 10, "Generic_African_Soldier", [DIP, MIL], [idea("mdr_saf_peacekeeper_corps"), exp(15)],
  "Cascos azules en Burundi y la RDC", "Peacekeepers in Burundi and the DRC",
  "Desde 2001 tropas sudafricanas protegen a los políticos de Burundi y ayudan en la transición congolesa.",
  "From 2001 South African troops protect Burundi's politicians and help the Congolese transition.", avail="date > 2001.4.1", ai=40)
f("R31", [["R30"]], 10, "Focus_African_Liberation", [DIP], [pp(31), opin("DRC", "mdr_saf_rel_25")],
  "Los acuerdos de Sun City", "The Sun City Accords",
  "Pretoria alberga en 2002 el acuerdo que pone fin a la guerra de la RDC.",
  "Pretoria hosts the 2002 agreement that ends the DRC war.", avail="date > 2002.4.1", ai=35)
f("R32", [["R31"]], 10, "african_conflict", [DIP, MIL], [exp(15), opin("DRC", "mdr_saf_rel_15")],
  "La brigada de intervención de la ONU", "The UN Intervention Brigade",
  "En 2013 tropas sudafricanas, tanzanas y malauíes derrotan al M23 en Kivu.",
  "In 2013 South African, Tanzanian and Malawian troops defeat the M23 in Kivu.", avail="date > 2013.3.1", ai=35)
f("R33", [["R32"]], 10, "african_expedition", [DIP, MIL], [exp(10), opin("DRC", "mdr_saf_rel_15"), ws(0.02)],
  "Misión de la SADC en el Congo", "SADC Mission in the Congo",
  "En 2023 Pretoria envía una fuerza contra los grupos armados en el este.",
  "In 2023 Pretoria sends a force against the armed groups in the east.", avail="date > 2023.12.1", ai=30)
f("R35", [["R30"]], 10, "Generic_African_Soldier", [DIP, MIL], [idea("mdr_saf_car_trauma"), ws(-0.03)],
  "El desastre de Bangui", "The Bangui Disaster",
  "En marzo de 2013 trece paracaidistas mueren defendiendo Bangui de los rebeldes de Séléka.",
  "In March 2013 thirteen paratroopers die defending Bangui from the Séléka rebels.", avail="date > 2013.3.22", ai=40)

# ---- Libya, Ethiopia, Sudan ----
f("R40", [["R4"]], 10, "Influence_North_Africa", [DIP], [pp(17), opin("LBA", "mdr_saf_rel_neg_15")],
  "Libia y la resolución 1973", "Libya and Resolution 1973",
  "En 2011 Pretoria vota a favor del texto y luego acusa a la OTAN de exceder el mandato.",
  "In 2011 Pretoria votes for the text and then accuses NATO of exceeding its mandate.", avail="date > 2011.3.17", ai=40)
f("R41", [["R4"]], 10, "NKO_korea_peace", [DIP], [pp(23), opin("SUD", "mdr_saf_rel_15")],
  "Mediación en el Sudán", "Mediation in Sudan",
  "Mbeki dirige el panel de la UA sobre Sudán y Sudán del Sur desde 2008.",
  "Mbeki leads the AU panel on Sudan and South Sudan from 2008.", avail="date > 2008.1.1", ai=30)
f("R42", [["R4"]], 10, "ARM_peace_policy", [DIP], [pp(23), opin("ETH", "mdr_saf_rel_25")],
  "Paz en Pretoria: Tigré", "Peace in Pretoria: Tigray",
  "El acuerdo de noviembre de 2022 pone fin a la guerra del norte de Etiopía.",
  "The November 2022 agreement ends the war in northern Ethiopia.", avail="date > 2022.11.2", ai=35)

# ---- trade and investment ----
f("R50", [["R2"]], 10, "african_investment", [DIP, ECO], [idea("mdr_saf_african_investment"), money(0.37)],
  "Empresas sudafricanas en África", "South African Firms in Africa",
  "MTN, Shoprite, Standard Bank, Sasol y Anglo se expanden de Ghana a Zambia.",
  "MTN, Shoprite, Standard Bank, Sasol and Anglo expand from Ghana to Zambia.", ai=35)
f("R51", [["R50"]], 10, "export_economy", [DIP, ECO], [tidea("mdr_saf_corridors", 1825), build(LIM, "infrastructure")],
  "Zona de libre comercio tripartita", "Tripartite Free Trade Area",
  "En 2015 la SADC, el COMESA y la Comunidad de África Oriental firman un acuerdo que abarca 26 países.",
  "In 2015 the SADC, COMESA and the East African Community sign an agreement spanning 26 countries.", avail="date > 2015.6.10", ai=30)
f("R52", [["R51"]], 10, "AFR_unite_africa", [DIP, ECO], [idea("mdr_saf_afcfta"), growth()],
  "Zona de libre comercio continental", "The Continental Free Trade Area",
  "El área africana empieza a funcionar en 2021 con un mercado de 1.300 millones de personas.",
  "The African area starts working in 2021 with a market of 1.3 billion people.", avail="date > 2018.3.21", ai=35)
f("R53", [["R50"]], 10, "EU_Banking", [DIP, ECO], [money(0.29), opin("BOT", "mdr_saf_rel_15"), opin("ZAM", "mdr_saf_rel_15")],
  "Banca sudafricana en la región", "South African Banking in the Region",
  "Los bancos prestan a mineras y gobiernos de toda la comunidad.",
  "The banks lend to mines and governments across the community.", ai=25)
f("R54", [["R21"]], 10, "Generic_Railroads", [DIP, ECO], [build(LIM, "infrastructure", 2), opin("ZIM", "mdr_saf_rel_15"), opin("ZAM", "mdr_saf_rel_15")],
  "El corredor norte-sur", "The North-South Corridor",
  "Una línea de carretera y ferrocarril lleva cobre de Zambia al puerto de Durban.",
  "A road and rail line carries Zambian copper to the port of Durban.", ai=25)
f("R55", [["R1"]], 10, "generic_gas", [DIP, IND], [opin("MOZ", "mdr_saf_rel_15"), opin("ZAM", "mdr_saf_rel_15"), tidea("mdr_saf_sadc_power", 1460)],
  "El Fondo Común de Energía Austral", "The Southern African Power Pool",
  "Una red regional para intercambiar electricidad entre Cahora Bassa, Kariba y Eskom.",
  "A regional grid to trade power between Cahora Bassa, Kariba and Eskom.", ai=25)

# ---- hegemony fork (2009 on) ----
f("R60A", [["R50"], ["R12"]], 10, "SAF_sadc", [DIP], [pp(31), stab(0.02)],
  "Hegemonía benévola", "Benevolent Hegemony",
  "Sudáfrica ayuda con créditos, misiones y mediación sin imponer nada.",
  "South Africa helps with credit, missions and mediation without imposing anything.", mutex=("R60B",), ai=40)
f("R61A", [["R60A"]], 10, "Generic_Public_Works", [DIP, ECO], [opin("LES", "mdr_saf_rel_25"), opin("SWA", "mdr_saf_rel_25"), money(0.21)],
  "Proyectos con Lesoto y Suazilandia", "Projects with Lesotho and Swaziland",
  "Aguas, caminos y subsidios a los dos enclaves del sur.",
  "Water, roads and subsidies for the two southern enclaves.", ai=30)
f("R60B", [["R50"], ["R12"]], 10, "Generic_Army_Focus_Red02", [DIP, MIL], [idea("mdr_saf_regional_gendarme"), ws(0.04)],
  "El gendarme de África austral", "The Gendarme of Southern Africa",
  "Pretoria interviene con su ejército para fijar el orden donde la SADC se divide.",
  "Pretoria intervenes with its army to impose order where the SADC splits.", mutex=("R60A",), ai=ahist(2))
f("R61B", [["R60B"]], 10, "Generic_Soldier_Aiming", [DIP, MIL], ["if = { limit = { country_exists = ZIM } create_wargoal = { type = topple_government target = ZIM } }", pp(-19)],
  "Intervención en Zimbabue", "Intervention in Zimbabwe",
  "Un gobierno que ya no obedece a la SADC es derribado con la fuerza.",
  "A government that no longer obeys the SADC is toppled by force.", ai=ahist(2))
