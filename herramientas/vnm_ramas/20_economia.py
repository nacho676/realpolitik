# Economy branch: Doi Moi, trade agreements (US 2001, WTO 2007, CPTPP, EVFTA), export factories and multinationals,
# state firms vs equitisation, oil and coal, power (solar vs nuclear), rare earths, infrastructure, finance and services.

# ---- spirits ----
idea_def("mdr_vnm_five_year_plan", "economic_motivated_mining", {"productivity_growth_modifier": 0.003, "political_power_gain": 0.02},
         "Plan quinquenal 2001-2005", "Five-Year Plan 2001-2005", "El plan fija metas de crecimiento, exportaciones y empleo rural.", "The plan sets goals for growth, exports and rural jobs.")
idea_def("mdr_vnm_us_trade", "export_economy", {"tax_gain_multiplier_modifier": 0.03, "receiving_investment_cost_modifier": -0.03},
         "Acuerdo comercial con EE. UU.", "US Trade Agreement", "Los aranceles estadounidenses bajan del 40% al 3% para muchos productos.", "US tariffs fall from 40% to 3% on many goods.")
idea_def("mdr_vnm_unified_enterprise_law", "small_medium_business_owners", {"productivity_growth_modifier": 0.004, "receiving_investment_cost_modifier": -0.03},
         "Ley de empresas unificada", "Unified Enterprise Law", "Las empresas privadas y extranjeras compiten con reglas iguales.", "Private and foreign firms compete under the same rules.")
idea_def("mdr_vnm_wto_member", "wto_icon", {"tax_gain_multiplier_modifier": 0.04, "productivity_growth_modifier": 0.004, "receiving_investment_cost_modifier": -0.05},
         "Miembro de la OMC", "WTO Member", "Desde 2007 Vietnam sigue las reglas del comercio mundial.", "Since 2007 Vietnam follows the rules of world trade.")
idea_def("mdr_vnm_export_zones", "foreign_capital", {"productivity_growth_modifier": 0.003, "tax_gain_multiplier_modifier": 0.02},
         "Zonas de exportación", "Export Processing Zones", "Parques industriales con aduana propia cerca de Saigón y Hanói.", "Industrial parks with their own customs near Saigon and Hanoi.")
idea_def("mdr_vnm_garment_hub", "generic_trade", {"tax_gain_multiplier_modifier": 0.03, "monthly_population": 0.02},
         "Capital de la confección", "Garment Hub", "Millones de costureras exportan camisas y zapatos.", "Millions of seamstresses export shirts and shoes.")
idea_def("mdr_vnm_electronics_cluster", "jap_supremacy_of_technology", {"productivity_growth_modifier": 0.005, "research_speed_factor": 0.03},
         "Polo electrónico", "Electronics Cluster", "Teléfonos y chips se ensamblan en Bac Ninh, Thai Nguyen y Saigón.", "Phones and chips are assembled in Bac Ninh, Thai Nguyen and Saigon.")
idea_def("mdr_vnm_state_champions", "bul_nationalized_industry", {"political_power_gain": 0.05, "productivity_growth_modifier": -0.003},
         "Campeones estatales", "State Champions", "Las grandes empresas del Estado reciben crédito y contratos.", "Big state firms receive credit and contracts.")
idea_def("mdr_vnm_equitisation", "fra_market_dynamism", {"productivity_growth_modifier": 0.004, "tax_gain_multiplier_modifier": 0.03},
         "Equitización", "Equitisation", "Las empresas estatales venden acciones y salen a bolsa.", "State firms sell shares and list on the stock market.")
idea_def("mdr_vnm_bad_debt", "debt", {"interest_rate_multiplier_modifier": 0.05, "tax_gain_multiplier_modifier": -0.02},
         "Deuda mala", "Bad Debt", "Los bancos cargan préstamos que no se cobran.", "Banks carry loans that will not be repaid.")
idea_def("mdr_vnm_bank_clean", "CHI_bank_of_china", {"interest_rate_multiplier_modifier": -0.04, "stability_factor": 0.02},
         "Banca saneada", "Cleaner Banks", "Una sociedad de activos compra la deuda mala.", "An asset company buys the bad debt.")
idea_def("mdr_vnm_oil_state", "BRA_nationalized_industries", {"tax_gain_multiplier_modifier": 0.03, "political_power_gain": 0.02},
         "PetroVietnam", "PetroVietnam", "El petróleo y el gas aportan una buena parte del presupuesto.", "Oil and gas bring in a large share of the budget.")
idea_def("mdr_vnm_solar_boom", "electric_bulb", {"productivity_growth_modifier": 0.003, "stability_factor": 0.01},
         "Boom solar", "Solar Boom", "En 2019 y 2020 se instalan más de 16 GW de paneles solares.", "In 2019 and 2020 more than 16 GW of solar panels are installed.")
idea_def("mdr_vnm_grid_strain", "electric_grid", {"productivity_growth_modifier": -0.003, "stability_factor": -0.01},
         "Red saturada", "Strained Grid", "La red no da abasto y hay cortes en verano.", "The grid cannot cope and there are summer blackouts.")
idea_def("mdr_vnm_nuclear_plan", "nuclear_energy", {"research_speed_factor": 0.03, "political_power_gain": 0.02},
         "Plan nuclear de Ninh Thuan", "Ninh Thuan Nuclear Plan", "Rusia y Japón se ofrecen a construir las centrales.", "Russia and Japan offer to build the plants.")
idea_def("mdr_vnm_rare_earth_strategy", "strip_mining", {"tax_gain_multiplier_modifier": 0.03, "research_speed_factor": 0.02},
         "Estrategia de tierras raras", "Rare Earths Strategy", "Vietnam tiene una de las mayores reservas del mundo y quiere procesarlas en casa.", "Vietnam has one of the world's biggest reserves and wants to process them at home.")
idea_def("mdr_vnm_expressways", "generic_infrastructure", {"productivity_growth_modifier": 0.004, "tax_gain_multiplier_modifier": 0.02},
         "Autopistas del Norte al Sur", "North-South Expressways", "Un eje de 2.000 km une Hanói con el delta.", "A 2,000 km spine joins Hanoi with the delta.")
idea_def("mdr_vnm_tourism_boom", "generic_tourism", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.01},
         "Auge del turismo", "Tourism Boom", "Ha Long, Hoi An y Da Nang atraen a millones.", "Ha Long, Hoi An and Da Nang draw millions.")
idea_def("mdr_vnm_viet_kieu", "generic_trade", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.01},
         "Remesas de la diáspora", "Diaspora Remittances", "Los viet kieu mandan más de diez mil millones al año.", "The Viet Kieu send more than ten billion a year.")
idea_def("mdr_vnm_software_exports", "digitalize_idea", {"research_speed_factor": 0.03, "productivity_growth_modifier": 0.003},
         "Exportación de software", "Software Exports", "FPT y otras firmas venden código a Japón y a Estados Unidos.", "FPT and others sell code to Japan and the United States.")
idea_def("mdr_vnm_vinfast", "Generic_Vehicle_Company", {"productivity_growth_modifier": 0.003, "tax_gain_multiplier_modifier": 0.02},
         "VinFast", "VinFast", "Un fabricante nacional de coches, ahora eléctricos.", "A national carmaker, now electric.")
idea_def("mdr_vnm_dong_float", "eco_currency_icon", {"inflation_cost_multiplier_modifier": -0.04, "stability_factor": 0.02},
         "Dong flexible", "Managed Dong", "El tipo de cambio sigue una banda controlada.", "The exchange rate follows a controlled band.")
idea_def("mdr_vnm_inflation_2008", "inflation", {"inflation_cost_multiplier_modifier": 0.07, "stability_factor": -0.03},
         "Inflación de 2008", "2008 Inflation", "Los precios suben 23% en un año.", "Prices rise 23% in a year.")

# ---- trunk ----
f("E1", [], 5, "focus_generic_communist_industry", [ECO], [idea("mdr_vnm_five_year_plan"), pp(23)],
  "Plan quinquenal 2001-2005", "Five-Year Plan 2001-2005", "Doi Moi sigue: crecimiento de 7% al año y más fábricas.",
  "Doi Moi goes on: 7% a year growth and more factories.", ai=60)
f("E2", [["E1"]], 10, "ExpandTrade", [ECO, DIP], [idea("mdr_vnm_us_trade"), opin("USA", "mdr_vnm_rel_25"), money(0.07)],
  "Acuerdo comercial con EE. UU.", "The US Trade Agreement", "Firmado en 2000 y vigente desde diciembre de 2001, abre el mercado más grande del mundo.",
  "Signed in 2000 and in force since December 2001, it opens the world's biggest market.", avail="date > 2001.11.30", ai=50)
f("E3", [["E1"]], 10, "business_man", [ECO, POL], [idea("mdr_vnm_unified_enterprise_law"), pp(17)],
  "Ley de empresas unificada", "Unified Enterprise Law", "Las leyes de 2005 igualan a empresas privadas, estatales y extranjeras.",
  "The 2005 laws put private, state and foreign firms on equal terms.", avail="date > 2005.6.1", ai=40)
f("E4", [["E2"], ["E3"]], 10, "align_to_asean", [ECO, DIP], [idea("mdr_vnm_wto_member"), growth(), opin("USA", "mdr_vnm_rel_15")],
  "Ingreso a la OMC", "WTO Accession", "En enero de 2007 Vietnam es el miembro 150 de la Organización Mundial del Comercio.",
  "In January 2007 Vietnam becomes the 150th member of the World Trade Organization.", avail="date > 2006.12.31", ai=70)
f("E5", [["E1"]], 10, "construct_factory", [ECO, IND], [idea("mdr_vnm_export_zones"), build(SGN, "industrial_complex")],
  "Zonas de exportación", "Export Processing Zones", "Parques industriales en Binh Duong, Dong Nai y la costa de Hanói.",
  "Industrial parks in Binh Duong, Dong Nai and around Hanoi.", ai=35)
f("E6", [["E5"]], 10, "economic_silk_factory", [ECO, IND], [idea("mdr_vnm_garment_hub"), build(HAN, "industrial_complex")],
  "Capital de la confección", "Garment Hub", "Vinatex, Nike y sus proveedores emplean a millones de costureras.",
  "Vinatex, Nike and their suppliers employ millions of seamstresses.", ai=30)
f("E7", [["E4"]], 10, "economic_machina_tools_factory", [ECO, IND], [mnc("intel"), pp(13)],
  "Intel en Saigón", "Intel in Saigon", "La mayor planta de ensamblaje y prueba de chips de Intel abre en 2010 tras la inversión de 2006.",
  "Intel's biggest chip assembly and test plant opens in 2010 after the 2006 investment.", avail="date > 2006.6.1", ai=35)
f("E8", [["E4"]], 10, "economic_civil_industry", [ECO, IND], [mnc("samsung"), build(HAN, "industrial_complex")],
  "Samsung en Bac Ninh", "Samsung in Bac Ninh", "En 2009 empieza la producción de teléfonos que llegará a un tercio de las exportaciones.",
  "In 2009 phone production starts and will reach a third of the exports.", avail="date > 2008.6.1", ai=45)
f("E9", [["E7", "E8"]], 10, "focus_generic_industry_investment", [ECO, IND], [idea("mdr_vnm_electronics_cluster"), growth()],
  "Polo electrónico", "Electronics Cluster", "Proveedores coreanos, japoneses y chinos se mudan cerca de las ensambladoras.",
  "Korean, Japanese and Chinese suppliers move next to the assemblers.", ai=30)
f("E10", [["E4"]], 10, "FRA_car_icon", [ECO, IND], [mnc("toyota"), build(SGN, "industrial_complex")],
  "Automóviles y motos", "Cars and Motorbikes", "Toyota, Ford y Honda arman en Vietnam; las motos llegan a 40 millones.",
  "Toyota, Ford and Honda assemble in Vietnam; motorbikes reach 40 million.", ai=20)
f("E11", [["E9"]], 10, "economic_hard_glass_factory", [ECO], [mnc("foxconn"), pp(13)],
  "Foxconn y las cadenas de valor", "Foxconn and Value Chains", "Los subcontratistas de Apple y Samsung llegan al norte.",
  "Apple and Samsung subcontractors arrive in the north.", avail="date > 2013.1.1", ai=25)
f("E12", [["E10"]], 10, "general_motors", [ECO, IND], [idea("mdr_vnm_vinfast"), build(HAN, "arms_factory")],
  "Vingroup y VinFast", "Vingroup and VinFast", "Un conglomerado privado construye coches y baterías en Hai Phong.",
  "A private conglomerate builds cars and batteries in Hai Phong.", avail="date > 2017.1.1", ai=25)

# ---- state sector ----
f("E13", [["E3"]], 10, "focus_generic_stockpile_currency", [ECO], [money(0.13), tidea("mdr_vnm_bad_debt", 1460)],
  "Auge del crédito", "Credit Boom", "Los bancos prestan a mansalva y la bolsa sube.", "Banks lend freely and the stock market soars.",
  avail="date > 2006.6.1", ai=20)
f("E14", [["E13"]], 10, "economic_crisis", [ECO, STA], [idea("mdr_vnm_inflation_2008"), stab(-0.02)],
  "La inflación de 2008", "The 2008 Inflation", "Los precios suben 23% y el déficit de comercio llega a 14.000 millones.",
  "Prices rise 23% and the trade deficit reaches 14 billion.", avail="date > 2008.1.1", ai=60)
f("E15", [["E14"]], 10, "IMF_Bailout_Focus_Icon", [ECO], [rmidea("mdr_vnm_inflation_2008"), idea("mdr_vnm_dong_float"), money(0.07)],
  "Resolución 11", "Resolution 11", "En 2011 el gobierno frena el crédito y la inflación, con una banda más flexible para el dong.",
  "In 2011 the government curbs credit and inflation, with a more flexible band for the dong.", avail="date > 2011.1.1", ai=60)
f("E16", [["E15"]], 10, "asian_bank", [ECO], [rmidea("mdr_vnm_bad_debt"), idea("mdr_vnm_bank_clean")],
  "Sociedad de gestión de deuda mala", "Bad-Debt Asset Company", "La VAMC compra deuda mala de los bancos desde 2013.",
  "VAMC buys the banks' bad debt from 2013.", avail="date > 2013.6.1", ai=40)
f("E17", [["E15"]], 10, "focus_generic_financial_agreement", [ECO], [idea("mdr_vnm_equitisation"), money(0.11)],
  "Equitización de empresas estatales", "Equitisation of State Firms", "Se venden acciones de miles de empresas estatales, aunque el Estado conserva la mayoría de las grandes.",
  "Shares of thousands of state firms are sold, though the state keeps control of the big ones.", mutex=("E18",), ai=aim(25, (0.6, "has_government = communism")))
f("E18", [["E15"]], 10, "Generic_Corporatism", [ECO, POL], [idea("mdr_vnm_state_champions"), pp(27)],
  "Campeones estatales", "State Champions", "Las empresas del Estado quedan como columna vertebral de la economía.",
  "State firms stay as the backbone of the economy.", mutex=("E17",), ai=aim(12, (2, "has_government = communism")))
f("E19", [["E17"]], 10, "focus_RAJ_issue_bonds_on_the_stock_market", [ECO], [growth(), tidea("mdr_vnm_equitisation", 1825)],
  "Mercado de capitales", "Capital Market", "La bolsa de Ho Chi Minh y Hanói crece con empresas privadas.",
  "The Ho Chi Minh and Hanoi exchanges grow with private companies.", avail="date > 2014.1.1", ai=25)
f("E20", [["E18"]], 10, "economic_community", [ECO], [build(HAN, "industrial_complex"), pp(23)],
  "Grandes grupos económicos", "Large Economic Groups", "Se formalizan los grupos de empresas con holding estatal.",
  "State-holding company groups are formalised.", ai=20)
f("E21", [["E19"], ["E20"]], 10, "focus_generic_currency_reforms", [ECO], [tidea("mdr_vnm_dong_float", 1825), money(0.05)],
  "Fondo soberano SCIC", "SCIC Sovereign Fund", "El fondo SCIC maneja las participaciones del Estado en empresas.",
  "The SCIC fund manages the state's shareholdings in firms.", ai=20)

# ---- oil, coal and power ----
f("E22", [["E1"]], 10, "CUBoil", [ECO, RSC], [idea("mdr_vnm_oil_state"), res(SGN, "oil", 4)],
  "Bach Ho y Nam Con Son", "Bach Ho and Nam Con Son", "Los campos frente a Vung Tau dan unos 350.000 barriles al día.",
  "The fields off Vung Tau yield about 350,000 barrels a day.", ai=40)
f("E23", [["E22"]], 10, "modern_refinery_industry", [ECO, IND], [build(CEN, "industrial_complex"), res(CEN, "oil", 2)],
  "La refinería de Dung Quat", "Dung Quat Refinery", "Primera refinería del país, en Quang Ngai (2009).",
  "The country's first refinery, in Quang Ngai (2009).", avail="date > 2008.6.1", ai=30)
f("E24", [["E23"]], 10, "Efficient_Oil_Production_Focus_Icon_V2", [ECO, IND], [build(NOR, "industrial_complex"), money(0.07)],
  "Nghi Son", "Nghi Son", "Una refinería y petroquímica con capital kuwaití y japonés (2018).",
  "A refinery and petrochemical complex with Kuwaiti and Japanese capital (2018).", avail="date > 2017.6.1", ai=25)
f("E25", [["E22"]], 10, "coal_mining", [ECO, DIP], [opin("SOV", "mdr_vnm_rel_15"), res(SGN, "oil", 2)],
  "Vietsovpetro", "Vietsovpetro", "La empresa mixta con Rusia explota Bach Ho desde 1981.",
  "The joint venture with Russia has worked Bach Ho since 1981.", ai=25)
f("E26", [["E1"]], 10, "coal_mining", [ECO, RSC], [res(NEA, "steel", 3), pp(11)],
  "Carbón de Quang Ninh", "Quang Ninh Coal", "Las minas del noreste alimentan las centrales y las exportaciones.",
  "The north-eastern mines feed the power plants and exports.", ai=35)
f("E27", [["E26"]], 10, "Coal_Power_Plant", [ECO], [build(NEA, "infrastructure"), "add_stability = -0.01"],
  "Centrales a carbón", "Coal Power Plants", "El plan eléctrico de la década de 2010 apuesta por el carbón.",
  "The power plan of the 2010s bets on coal.", avail="date > 2008.1.1", ai=25)
f("E28", [["E1"]], 10, "Hydro_sheep", [ECO], [build(NOR, "infrastructure"), pp(13)],
  "Presas del Río Negro", "Black River Dams", "Hoa Binh y Son La dan la mayor parte de la electricidad del norte (Son La, 2012).",
  "Hoa Binh and Son La give most of the north's electricity (Son La, 2012).", ai=35)
f("E29", [["E28", "E27"]], 10, "ast_energy_crisis", [ECO, STA], [tidea("mdr_vnm_grid_strain", 730), build(SGN, "infrastructure")],
  "Cortes de luz", "Power Cuts", "El consumo crece 10% al año y en 2023 hay apagones en el norte.",
  "Consumption grows 10% a year and in 2023 blackouts hit the north.", avail="date > 2014.1.1", ai=20)
f("E30", [["E29"]], 10, "generic_solar", [ECO, ENV], [idea("mdr_vnm_solar_boom"), build(CEN, "renewable_energy_infra"), rmidea("mdr_vnm_grid_strain")],
  "Boom solar y eólico", "Solar and Wind Boom", "Precios de compra garantizados llevan a 16 GW de solar entre 2019 y 2020.",
  "Guaranteed purchase prices bring 16 GW of solar between 2019 and 2020.", mutex=("E31",), avail="date > 2018.1.1", ai=aim(30, (1.5, "date > 2019.1.1")))
f("E31", [["E29"]], 10, "nuclear_energy", [ECO, RES], [idea("mdr_vnm_nuclear_plan"), build(CEN, "nuclear_reactor"), opin("SOV", "mdr_vnm_rel_15")],
  "Ninh Thuan", "Ninh Thuan", "Las dos primeras centrales nucleares, con Rosatom y Japón, que la historia real canceló en 2016.",
  "The first two nuclear plants, with Rosatom and Japan, which real history cancelled in 2016.", mutex=("E30",),
  ai=aim(2, (0, "mdr_ai_hist_war_blocked = yes")))
f("E32", [["E30"]], 10, "windmills", [ECO, ENV], [build(MEK, "renewable_energy_infra"), pp(13)],
  "Eólica marina", "Offshore Wind", "Parques frente a Binh Thuan y Ca Mau.", "Wind farms off Binh Thuan and Ca Mau.", avail="date > 2020.1.1", ai=25)

# ---- critical minerals ----
f("E33", [["E1"]], 10, "economic_machina_tools_factory", [ECO, RSC], [build(NOR, "mdr_rare_earth_complex"), idea("mdr_vnm_rare_earth_strategy")],
  "Tierras raras de Dong Pao", "Dong Pao Rare Earths", "Lai Chau y Lao Cai guardan unos 22 millones de toneladas, la segunda reserva del mundo.",
  "Lai Chau and Lao Cai hold about 22 million tonnes, the world's second reserve.", ai=30)
f("E34", [["E33"]], 10, "economic_hard_glass_factory", [ECO, IND], [build(NOR, "mdr_rare_earth_complex"), tidea("mdr_vnm_rare_earth_strategy", 1825)],
  "Procesar en casa", "Process at Home", "Una planta de separación evita vender mineral crudo.", "A separation plant avoids selling raw ore.", avail="date > 2010.1.1", ai=25)
f("E35", [["E34"]], 10, "uranium_processing", [ECO, DIP], [pp(17), opin("JAP", "mdr_vnm_rel_15")],
  "Acuerdo con Japón sobre tierras raras", "Rare Earths Deal with Japan", "Japón financia minas para reducir su dependencia de China.",
  "Japan funds mines to reduce its dependence on China.", avail="date > 2010.10.1", ai=30)
f("E36", [["E35"]], 10, "focus_generic_mineral_prospecting", [ECO, DIP], [pp(23), opin("USA", "mdr_vnm_rel_15")],
  "Cadena de suministro para EE. UU.", "Supply Chain for the US", "Washington busca a Vietnam como socio de tierras raras fuera de China.",
  "Washington seeks Vietnam as a rare-earths partner outside China.", avail="date > 2023.6.1", ai=25)
f("E37", [["E1"]], 10, "construction_engineering", [ECO, RSC], [res(NOR, "aluminium", 3), res(HIG, "aluminium", 3)],
  "Bauxita de Tay Nguyen", "Central Highlands Bauxite", "Una de las mayores reservas de bauxita, con el apoyo de capital chino.",
  "One of the biggest bauxite reserves, with Chinese capital behind it.", avail="date > 2008.1.1", ai=20)

# ---- infrastructure ----
f("E38", [["E1"]], 10, "blr_better_roads", [ECO], [idea("mdr_vnm_expressways"), build(HAN, "infrastructure")],
  "Autopista Norte-Sur", "North-South Expressway", "Un eje de 2.000 km que une Hanói, Hue, Da Nang y Saigón.",
  "A 2,000 km spine joining Hanoi, Hue, Da Nang and Saigon.", ai=35)
f("E39", [["E38"]], 10, "Great_northern_railway", [ECO], [build(SGN, "infrastructure"), money(0.05)],
  "Puerto de Lach Huyen", "Lach Huyen Port", "Un puerto de aguas profundas en Hai Phong abre el norte a los buques grandes (2018).",
  "A deep-water port in Hai Phong opens the north to big ships (2018).", avail="date > 2016.1.1", ai=25)
f("E40", [["E38"]], 10, "build_airport", [ECO], [build(SGN, "air_base"), pp(13)],
  "Aeropuerto de Long Thanh", "Long Thanh Airport", "El mayor aeropuerto del país, a una hora de Saigón.",
  "The country's biggest airport, an hour from Saigon.", avail="date > 2015.1.1", ai=20)
f("E41", [["E39"]], 10, "Generic_Train", [ECO, IND], [growth(), money(-0.07)],
  "Tren de alta velocidad", "High-Speed Rail", "En 2025 se aprueba la línea de 1.540 km entre Hanói y Saigón.",
  "In 2025 the 1,540 km line between Hanoi and Saigon is approved.", avail="date > 2024.10.1", ai=15)
f("E42", [["E38"]], 10, "Generic_Major_City", [ECO, STA], [pp(17), stab(0.02), build(SGN, "infrastructure")],
  "Metro de Hanói y de Saigón", "Hanoi and Saigon Metros", "Las dos primeras líneas abren en 2021 y 2024.",
  "The first lines open in 2021 and 2024.", avail="date > 2015.1.1", ai=20)

# ---- services and trade deals ----
f("E43", [["E4"]], 10, "Tourism_is_our_oil", [ECO], [idea("mdr_vnm_tourism_boom"), pp(11)],
  "Auge del turismo", "Tourism Boom", "Ha Long, Hoi An, Da Nang y Phu Quoc llegan a 18 millones de visitantes en 2019.",
  "Ha Long, Hoi An, Da Nang and Phu Quoc reach 18 million visitors in 2019.", ai=30)
f("E44", [["E4"]], 10, "BRA_public_housing_programs", [ECO, STA], [idea("mdr_vnm_viet_kieu"), opin("USA", "mdr_vnm_rel_15")],
  "Remesas de los viet kieu", "Viet Kieu Remittances", "Más de cuatro millones de vietnamitas viven afuera y mandan dinero a casa.",
  "More than four million Vietnamese live abroad and send money home.", ai=25)
f("E45", [["E9"]], 10, "software_tech_park", [ECO, RES], [idea("mdr_vnm_software_exports"), tidea("mdr_vnm_electronics_cluster", 1095)],
  "Software de exportación", "Software Exports", "FPT y las empresas de Da Nang venden código a Japón y a Estados Unidos.",
  "FPT and Da Nang firms sell code to Japan and the United States.", avail="date > 2008.1.1", ai=25)
f("E46", [["E45"]], 10, "focus_chips", [ECO, RES], [growth(), pp(17), opin("USA", "mdr_vnm_rel_15")],
  "Semiconductores", "Semiconductors", "La asociación estratégica de 2023 con EE. UU. trae diseño y empaquetado de chips.",
  "The 2023 strategic partnership with the US brings chip design and packaging.", avail="date > 2023.6.1", ai=25)
f("E47", [["E4"]], 10, "asian_investmentnew", [ECO, DIP], [money(0.07), tidea("mdr_vnm_wto_member", 1460)],
  "Entrada al CPTPP", "CPTPP Entry", "El acuerdo transpacífico rebajado entra en vigor para Vietnam a fines de 2018.",
  "The slimmed-down trans-Pacific pact enters into force for Vietnam at the end of 2018.", avail="date > 2018.12.14", ai=45)
f("E48", [["E47"]], 10, "EU_2007", [ECO, DIP], [money(0.07), opin("GER", "mdr_vnm_rel_15"), opin("FRA", "mdr_vnm_rel_15")],
  "Acuerdo con la Unión Europea", "EU Free Trade Agreement", "El EVFTA, vigente desde agosto de 2020, baja casi todos los aranceles europeos.",
  "The EVFTA, in force since August 2020, lowers almost all European tariffs.", avail="date > 2020.8.1", ai=45)
f("E49", [["E48"]], 10, "asean_mutual_trade", [ECO, DIP], [growth(), opin("JAP", "mdr_vnm_rel_15"), opin("CHI", "mdr_vnm_rel_15")],
  "La RCEP", "RCEP", "El mayor bloque comercial del mundo, con China, Japón, Corea y ASEAN (2022).",
  "The biggest trade bloc in the world, with China, Japan, Korea and ASEAN (2022).", avail="date > 2022.1.1", ai=40)
f("E50", [["E5"]], 10, "Generic_Digital_Agriculture", [ECO, RES], [build(HAN, "industrial_complex"), tidea("mdr_vnm_electronics_cluster", 730)],
  "Parque de alta tecnología de Hoa Lac", "Hoa Lac High-Tech Park", "Universidades, laboratorios y empresas en las afueras de Hanói.",
  "Universities, labs and companies on the outskirts of Hanoi.", avail="date > 2008.1.1", ai=20)
f("E51", [["E21", "E49"]], 10, "economic_community", [ECO], [growth(), idea("mdr_vnm_dong_float"), pp(29)],
  "Meta de 2045: país de ingreso alto", "2045 Goal: High-Income Country", "La estrategia para el centenario fija crecimiento anual de 7% o más.",
  "The centenary strategy sets annual growth of 7% or more.", avail="date > 2021.1.1", ai=35)
