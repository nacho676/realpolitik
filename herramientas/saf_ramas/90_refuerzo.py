# South Africa: second pass. Extra focuses that deepen each branch with real events and policies (all hang under existing focuses).
# Runs inside make_sudafrica.py.

idea_def("mdr_saf_party_funding", "dutch_GL_transparent_government_idea", {"political_power_gain": 0.02, "stability_factor": 0.02},
         "Financiación de partidos", "Party Funding Law", "Desde 2018 los partidos publican sus donantes grandes.", "From 2018 parties disclose their big donors.")
idea_def("mdr_saf_iec", "ukr_region_anti_corruption", {"stability_factor": 0.03},
         "Comisión Electoral independiente", "Independent Electoral Commission", "Elecciones limpias y resultados aceptados por todos.", "Clean elections and results accepted by all.")
idea_def("mdr_saf_mk_party", "african_tribalism", {"political_power_gain": 0.03, "stability_factor": -0.03},
         "Partido MK", "The MK Party", "Zuma funda en 2023 un partido que roba votos al ANC en KwaZulu-Natal.", "Zuma founds a party in 2023 that takes ANC votes in KwaZulu-Natal.")
idea_def("mdr_saf_capexit", "decentralization_government_idea", {"political_power_gain": 0.03, "stability_factor": -0.04},
         "Capexit", "Capexit", "Un movimiento que pide independencia para el Cabo Occidental.", "A movement that asks for Western Cape independence.")
idea_def("mdr_saf_eskom_capture", "corruption_8", {"energy_gain_multiplier": -0.04, "stability_factor": -0.02},
         "Captura en Eskom", "Capture at Eskom", "Contratos inflados y sabotaje de piezas dentro de la empresa eléctrica.", "Inflated contracts and part sabotage inside the power company.")
idea_def("mdr_saf_climate_law", "greenbook", {"energy_use_multiplier": -0.03, "stability_factor": 0.01},
         "Ley del cambio climático", "Climate Change Act", "La ley de 2024 fija presupuestos de carbono por sector.", "The 2024 law sets carbon budgets by sector.")
idea_def("mdr_saf_tb_plan", "health_05", {"stability_factor": 0.02, "monthly_population": 0.02},
         "Plan contra la tuberculosis", "TB Plan", "Pruebas rápidas y tratamiento de la tuberculosis resistente.", "Rapid tests and treatment of resistant tuberculosis.")
idea_def("mdr_saf_cholera", "water_crisis_1", {"stability_factor": -0.02, "monthly_population": -0.03},
         "Cólera y agua", "Cholera and Water", "Plantas de tratamiento rotas dejan sin agua potable a municipios enteros.", "Broken treatment plants leave whole municipalities without safe water.")
idea_def("mdr_saf_literacy", "ukr_our_education", {"research_speed_factor": 0.02, "stability_factor": 0.02},
         "Todos a leer", "Kha Ri Gude", "La campaña de alfabetización de adultos de 2008 llegó a cuatro millones.", "The 2008 adult literacy campaign reached four million.")
idea_def("mdr_saf_pic_pensions", "bricks_bank", {"tax_gain_multiplier_modifier": 0.01, "political_power_gain": 0.02},
         "Pensiones públicas", "Public Pensions", "El fondo de funcionarios es el mayor del continente.", "The civil servants' fund is the largest on the continent.")
idea_def("mdr_saf_iron_ore", "economic_motivated_mining", {"tax_gain_multiplier_modifier": 0.03},
         "Mineral de hierro de Sishen", "Sishen Iron Ore", "Mineral para China desde el Cabo Norte.", "Ore for China from the Northern Cape.")
idea_def("mdr_saf_citrus", "agriculture", {"tax_gain_multiplier_modifier": 0.02, "productivity_growth_modifier": 0.001},
         "Cítricos de exportación", "Citrus Exports", "Segundo exportador mundial de naranjas.", "Second largest exporter of oranges in the world.")
idea_def("mdr_saf_informal", "generic_oppression", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": -0.01},
         "Economía informal", "The Informal Economy", "Vendedores, minibuses y talleres: un tercio del empleo.", "Hawkers, minibuses and workshops: a third of employment.")
idea_def("mdr_saf_sapmil", "coalition_army", {"army_morale_factor": 0.02, "political_power_gain": 0.02},
         "Misión en Lesoto", "Lesotho Mission", "La SADC envía soldados en 2017 tras el golpe fallido.", "The SADC sends troops in 2017 after the failed coup.")
idea_def("mdr_saf_defence_cut", "army_problems", {"army_morale_factor": -0.02, "army_org_factor": -0.02},
         "Recortes de defensa", "Defence Cuts", "El presupuesto cae de 1,5% a 0,9% del PIB.", "The budget falls from 1.5% to 0.9% of GDP.")
idea_def("mdr_saf_frigate_upkeep", "close_combat_navy_spirit", {"naval_hit_chance": 0.02},
         "Mantenimiento naval", "Naval Upkeep", "Un contrato de mantenimiento mantiene a flote la flota.", "A maintenance contract keeps the fleet afloat.")
idea_def("mdr_saf_cuba_training", "army_good_officer", {"experience_gain_army_factor": 0.04},
         "Instructores de Cuba", "Cuban Instructors", "Ingenieros y médicos militares reciben formación cubana.", "Military engineers and doctors receive Cuban training.")
idea_def("mdr_saf_heritage_day", "national_unity", {"stability_factor": 0.02},
         "Día del Patrimonio", "Heritage Day", "El 24 de septiembre se celebra con el braai y los trajes.", "24 September is celebrated with the braai and traditional dress.")
idea_def("mdr_saf_climate_adapt", "greenbook", {"stability_factor": 0.01, "productivity_growth_modifier": 0.001},
         "Adaptación climática", "Climate Adaptation", "Sequías e inundaciones obligan a nuevos planes.", "Droughts and floods force new plans.")

# ---- politics ----
f("P51", [["P8"]], 10, "elections_01", [POL], [idea("mdr_saf_iec"), stab(0.03)],
  "Comisión Electoral independiente", "The Independent Electoral Commission",
  "Desde 1994 la IEC organiza elecciones cuyos resultados todos aceptan.",
  "Since 1994 the IEC runs elections whose results all accept.", ai=30)
f("P52", [["P23R"]], 10, "Generic_Ripping_Papers", [POL, COR], [idea("mdr_saf_party_funding"), corr_down()],
  "Ley de financiación de partidos", "Party Funding Law",
  "La ley de 2018 obliga a declarar donaciones superiores a 100.000 rands.",
  "The 2018 law requires declaring donations above 100,000 rand.", avail="date > 2018.4.1", ai=30)
f("P53", [["P26R"]], 10, "SAF_IFP_focus", [POL], [idea("mdr_saf_mk_party"), party(P_ANC, -0.03), party(P_IFP, 0.02)],
  "El partido MK de Zuma", "Zuma's MK Party",
  "En diciembre de 2023 el expresidente lanza un partido que quita votos al ANC en KwaZulu-Natal.",
  "In December 2023 the former president launches a party that takes ANC votes in KwaZulu-Natal.", avail="date > 2023.12.16", ai=30)
f("P54", [["P41"]], 10, "Generic_Public_Works", [POL], [stab(-0.02), party(P_ANC, -0.03), party(P_DA, 0.03)],
  "Elecciones municipales de 2021", "The 2021 Municipal Elections",
  "El ANC cae por primera vez por debajo del 50% a nivel local y el voto se dispersa.",
  "The ANC falls below 50% locally for the first time and the vote scatters.", avail="date > 2021.11.1", ai=35)
f("P55", [["P30"]], 10, "Decentralization", [POL], [idea("mdr_saf_capexit"), party(P_DA, -0.02), stab(-0.03)],
  "El movimiento Capexit", "The Capexit Movement",
  "Un grupo pide un referéndum para independizar el Cabo Occidental.",
  "A group asks for a referendum to make the Western Cape independent.", ai=ahist(2))
f("P56", [["P23R"]], 10, "Generic_Redraw_Borders", [POL], [stab(0.02), pp(17)],
  "La reforma de la sección 25", "The Section 25 Reform",
  "La enmienda constitucional de 2021 para permitir expropiar sin compensación no obtiene los dos tercios del Parlamento.",
  "The 2021 constitutional amendment to allow expropriation without compensation fails to win two thirds of Parliament.", avail="date > 2021.12.7", ai=25)

# ---- economy ----
f("E52", [["E28"]], 10, "ING_bank", [ECO], [idea("mdr_saf_pic_pensions"), money(0.21)],
  "Pensiones públicas y la PIC", "Public Pensions and the PIC",
  "La Corporación de Inversión Pública administra los ahorros de los funcionarios.",
  "The Public Investment Corporation manages civil servants' savings.", ai=20)
f("E53", [["E1"]], 10, "Generic_Cotton_Farming", [ECO], [build(GAU, "industrial_complex"), money(0.13)],
  "Comercio minorista", "Retail",
  "Shoprite, Pick n Pay y Woolworths dominan las compras de las ciudades y salen hacia el norte.",
  "Shoprite, Pick n Pay and Woolworths dominate city shopping and move north.", ai=20)
f("E54", [["E5"]], 10, "Generic_Railroads", [ECO], [build(GAU, "infrastructure"), build(KZN, "infrastructure")],
  "El Plan Nacional de Infraestructura", "The National Infrastructure Plan",
  "En 2012 el gobierno lista 18 proyectos estratégicos: rieles, caminos, puertos y agua.",
  "In 2012 the government lists 18 strategic projects: rail, roads, ports and water.", avail="date > 2012.2.1", ai=30)
f("E55", [["E15"]], 10, "steel_production", [ECO, IND], [idea("mdr_saf_iron_ore"), res("steel", 3, NCA)],
  "Mineral de hierro de Sishen", "Sishen Iron Ore",
  "Kumba exporta unos 40 millones de toneladas por año a China.",
  "Kumba exports about 40 million tonnes a year to China.", ai=25)
f("E56", [["E35"]], 10, "farming", [ECO], [idea("mdr_saf_citrus"), money(0.13)],
  "Cítricos de exportación", "Citrus Exports",
  "Limpopo y el Cabo Oriental envían naranjas y limones a Europa, Asia y Oriente Medio.",
  "Limpopo and the Eastern Cape ship oranges and lemons to Europe, Asia and the Middle East.", ai=20)
f("E57", [["E3"]], 10, "Generic_Socialist_Industry", [ECO, STA], [idea("mdr_saf_informal"), stab(0.02)],
  "Economía informal y pequeñas empresas", "The Informal Economy and Small Business",
  "Un tercio del empleo es informal: taxis colectivos, vendedores y talleres.",
  "A third of jobs are informal: minibus taxis, hawkers and workshops.", ai=25)
f("E58", [["E12"]], 10, "mining_friend", [ECO, IND], [build(NWE, "industrial_complex"), money(0.21)],
  "Refinerías de metales preciosos", "Precious Metals Refineries",
  "Anglo Platinum y Impala procesan en Rustenburg y Springs.",
  "Anglo Platinum and Impala process at Rustenburg and Springs.", ai=25)

# ---- energy ----
f("N28", [["N6"]], 10, "Generic_Ripping_Papers", [IND, COR], [idea("mdr_saf_eskom_capture"), corr_up()],
  "La captura de Eskom", "The Capture of Eskom",
  "Entre 2014 y 2018 contratos inflados con los Gupta y piezas sabotadas deterioran la empresa.",
  "Between 2014 and 2018 inflated contracts with the Guptas and sabotaged parts erode the company.", avail="date > 2014.1.1", ai=30)
f("N29", [["N18"]], 10, "oil_green", [IND, ENV], [idea("mdr_saf_climate_law"), stab(0.01)],
  "Ley del cambio climático", "The Climate Change Act",
  "La ley de 2024 fija presupuestos de carbono para cada sector y obliga a informar.",
  "The 2024 law sets carbon budgets for each sector and requires reporting.", avail="date > 2024.7.1", ai=30)
f("N30", [["N7"]], 10, "Efficient_Oil_Production_Focus_Icon_V2", [IND], [build(MPU, "synthetic_refinery"), pp(11)],
  "Sasol: gas de Temane", "Sasol: Temane Gas",
  "El campo de Mozambique abastece a Secunda y sube la producción de combustible sintético.",
  "The Mozambique field supplies Secunda and raises synthetic fuel output.", ai=25)

# ---- society ----
f("S53", [["S6"]], 10, "ARM_free_healthcare", [STA], [idea("mdr_saf_tb_plan"), stab(0.02)],
  "Plan contra la tuberculosis", "TB Plan",
  "Pruebas moleculares y tratamiento corto para una de las mayores cargas de TB del mundo.",
  "Molecular tests and shorter treatment for one of the world's highest TB burdens.", avail="date > 2012.3.1", ai=30)
f("S54", [["S24"]], 10, "Communist_Education", [STA], [idea("mdr_saf_literacy"), stab(0.02)],
  "Kha Ri Gude: todos a leer", "Kha Ri Gude: Let Us Learn",
  "La campaña de 2008 alfabetiza a cuatro millones de adultos.",
  "The 2008 campaign teaches four million adults to read.", avail="date > 2008.1.1", ai=25)
f("S55", [["S43"]], 10, "economic_water_supply", [STA], [idea("mdr_saf_cholera"), pp(-11)],
  "Agua y saneamiento", "Water and Sanitation",
  "En 2023 el cólera brota en Hammanskraal por plantas de tratamiento rotas.",
  "In 2023 cholera breaks out in Hammanskraal from broken treatment plants.", avail="date > 2023.5.1", ai=35)
f("S56", [["S35"]], 10, "Dutch_Military_Police", [INT, POL], [stab(0.02), pp(17)],
  "Comisiones de investigación de la policía", "Police Oversight Commissions",
  "La Dirección Independiente de Investigación Policial recibe más facultades.",
  "The Independent Police Investigative Directorate receives more powers.", ai=20)
f("S57", [["S40"]], 10, "Generic_Digital_Agriculture", [STA, ECO], [build(FRS, "industrial_complex"), growth()],
  "Apoyo a agricultores nuevos", "Support for Emerging Farmers",
  "Créditos, tractores y mercados garantizados para pequeños productores.",
  "Credit, tractors and guaranteed markets for small producers.", ai=25)

# ---- region ----
f("R56", [["R2"]], 10, "SAF_sadc", [DIP, MIL], [idea("mdr_saf_sapmil"), opin("LES", "mdr_saf_rel_25"), exp(5)],
  "Lesoto: la misión de la SADC", "Lesotho: the SADC Mission",
  "Tras el intento de golpe de 2014 y el asesinato de un general, Pretoria lidera la misión estabilizadora de 2017.",
  "After the 2014 coup attempt and the killing of a general, Pretoria leads the 2017 stabilisation mission.", avail="date > 2014.8.30", ai=35)
f("R57", [["R2"]], 10, "African_union_focus", [DIP], [opin("SWA", "mdr_saf_rel_15"), pp(17), stab(0.01)],
  "Esuatini: mediación y reformas", "Eswatini: Mediation and Reforms",
  "Las protestas de 2021 contra la monarquía absoluta llevan a Pretoria a mediar.",
  "The 2021 protests against the absolute monarchy lead Pretoria to mediate.", avail="date > 2021.6.1", ai=25)
f("R58", [["R12"]], 10, "NKO_korea_peace", [DIP], [pp(17), opin("MAD", "mdr_saf_rel_15")],
  "Madagascar: mediación de 2009", "Madagascar: the 2009 Mediation",
  "Tras el golpe de Rajoelina la SADC pide a Pretoria apoyar el diálogo.",
  "After Rajoelina's coup the SADC asks Pretoria to back the dialogue.", avail="date > 2009.3.17", ai=25)
f("R59", [["R50"]], 10, "Great_northern_railway", [DIP, ECO], [opin("NAM", "mdr_saf_rel_25"), opin("BOT", "mdr_saf_rel_25"), build(NCA, "infrastructure")],
  "El corredor del Kalahari", "The Kalahari Corridor",
  "Un camino y una línea eléctrica que unen a Botsuana, Namibia y el Cabo Norte.",
  "A road and power line joining Botswana, Namibia and the Northern Cape.", ai=25)

# ---- armed forces ----
f("M27", [["M5"]], 10, "Portuguese_Navy", [MIL, NAV], [idea("mdr_saf_frigate_upkeep"), exp(5)],
  "Mantenimiento de las fragatas", "Frigate Upkeep",
  "Simon's Town y Durban reciben dinero para mantener los barcos en el mar.",
  "Simon's Town and Durban receive money to keep the ships at sea.", ai=25)
f("M28", [["M4"]], 10, "close_air_support", [MIL, AIR], [exp(10), build(KZN, "air_base")],
  "Rooivalk y la fuerza de ataque", "Rooivalk and the Strike Force",
  "Los helicópteros de ataque nacionales se modernizan con misiles propios.",
  "The home-built attack helicopters are upgraded with domestic missiles.", ai=25)
f("M29", [["M20"]], 10, "NKO_reserve", [MIL, EXP], [idea("mdr_saf_defence_cut"), money(0.21)],
  "El presupuesto de defensa", "The Defence Budget",
  "Desde 2010 el gasto cae hacia menos del 1% del PIB y la flota aérea se queda en tierra.",
  "From 2010 spending falls toward under 1% of GDP and the air fleet is grounded.", avail="date > 2010.1.1", ai=25)
f("M33", [["M7"]], 10, "Generic_Infantry_Training", [MIL], [idea("mdr_saf_cuba_training"), opin("CUB", "mdr_saf_rel_15")],
  "Instructores cubanos", "Cuban Instructors",
  "Un convenio de ingeniería y medicina militar con La Habana.",
  "An engineering and military medicine agreement with Havana.", ai=20)

# ---- identity ----
f("I16", [["I1"]], 10, "Generic_Major_City", [STA], [idea("mdr_saf_heritage_day"), stab(0.02)],
  "El Día del Patrimonio", "Heritage Day",
  "El 24 de septiembre, braai, trajes y cada cultura en la mesa.",
  "On 24 September, braai, traditional dress and every culture at the table.", ai=20)
f("I17", [["I9"]], 10, "Election_graphics", [STA, ECO], [tidea("mdr_saf_culture_export", 1825), money(0.13)],
  "Cine y televisión", "Film and Television",
  "Ciudad del Cabo y Johannesburgo atraen rodajes por costos bajos.",
  "Cape Town and Johannesburg attract shoots with low costs.", ai=20)
f("I18", [["I4"]], 10, "arm_sport", [STA], [ws(0.03), stab(0.03)],
  "El Mundial de Rugby de 2019 y 2023", "The 2019 and 2023 Rugby World Cups",
  "Los Springboks capitanean por primera vez a un negro y ganan los títulos.",
  "The Springboks are captained by a black player for the first time and win the titles.", avail="date > 2019.11.2", ai=25)

# ---- international ----
f("X36", [["X7"]], 10, "African_union_focus", [DIP], [pp(17), opin("GER", "mdr_saf_rel_15")],
  "Reforma del Consejo de Seguridad", "Security Council Reform",
  "Pretoria reclama un asiento permanente para África junto con Egipto y Nigeria.",
  "Pretoria demands a permanent seat for Africa together with Egypt and Nigeria.", ai=25)
f("X37", [["X8"]], 10, "IMF_Bailout_Focus_Icon", [DIP, ECO], [pp(11), money(0.21)],
  "Voz en el FMI y el Banco Mundial", "A Voice at the IMF and the World Bank",
  "Pretoria negocia una cuota mayor y un asiento más para África subsahariana.",
  "Pretoria negotiates a larger quota and one more chair for sub-Saharan Africa.", ai=20)
f("X38", [["X13"]], 10, "IND_silkroad", [DIP, ECO], [build(KZN, "infrastructure"), opin("CHI", "mdr_saf_rel_25")],
  "Franja y Ruta en África austral", "Belt and Road in Southern Africa",
  "Puertos, trenes y zonas industriales con préstamos chinos.",
  "Ports, trains and industrial zones with Chinese loans.", ai=25)

# ---- science ----
f("T34", [["T11"]], 10, "economic_machina_tools_factory", [RES, IND], [build(GAU, "industrial_complex"), tidea("mdr_saf_ska", 1460)],
  "Fabricación de instrumentos de precisión", "Precision Instrument Making",
  "Talleres de Pretoria hacen antenas, receptores y óptica para astronomía.",
  "Pretoria workshops make antennas, receivers and optics for astronomy.", ai=20)
f("T35", [["T24"]], 10, "London_Health_Academy", [RES], [idea("mdr_saf_genomics"), pp(11)],
  "Bioinformática africana", "African Bioinformatics",
  "Un centro de datos genómicos del continente en Ciudad del Cabo.",
  "A continental genomic data centre in Cape Town.", ai=20)
f("T36", [["T22"]], 10, "oil_green", [RES, ENV], [idea("mdr_saf_climate_adapt"), pp(11)],
  "Investigación del clima y del agua", "Climate and Water Research",
  "Modelos de sequía y de inundación para las provincias.",
  "Drought and flood models for the provinces.", ai=20)
