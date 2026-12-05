# Economy, China and CPEC: IMF programmes, privatisation, exports, remittances, Gwadar, CPEC, minerals.
f("C1", [], "IMF_Bailout_Focus_Icon", [ECO], [money(0.11), idea("mdr_pak_imf_2000")],
  "Programa con el FMI de 2000", "The 2000 IMF Programme",
  "Un acuerdo de ajuste a cambio de crédito, tras la parálisis causada por las sanciones y el golpe.",
  "An adjustment deal in exchange for credit, after the paralysis caused by the sanctions and the coup.", ai=36, cost=5)
f("C2", [["C1"]], "money", [ECO], [fx("mdr_pak_debt_rescheduling"), money(0.29)],
  "Reprogramación de deuda del Club de París", "Paris Club Debt Rescheduling",
  "En diciembre de 2001, los acreedores dan 38 años para pagar 12.500 millones de dólares.",
  "In December 2001, creditors give 38 years to repay 12.5 billion dollars.", avail="date > 2001.12.1", ai=32)
f("C3", [["C2"]], "modern_refinery_industry", [ECO], [idea("mdr_pak_privatisation"), growth()],
  "Las reformas de Aziz", "The Aziz Reforms",
  "Liberalización, privatización de bancos y empresas públicas, y una economía que crece 7% por tres años.",
  "Liberalisation, privatisation of banks and state firms, and an economy that grows 7% for three years.", avail="date > 2004.8.1", ai=30)
f("C4", [["C3"]], "focus_RAJ_issue_bonds_on_the_stock_market", [ECO], [money(0.29), idea("mdr_pak_ptcl_sale")],
  "La venta de PTCL", "The PTCL Sale",
  "En 2006, Etisalat compra 26% de la empresa telefónica estatal.", "In 2006, Etisalat buys 26% of the state telephone company.", avail="date > 2005.12.1", ai=24)
f("C5", [["C3"]], "Generic_Loadsamoney", [ECO], [tidea("mdr_pak_kse_boom", 1095), money(0.07)],
  "El auge de la Bolsa de Karachi", "The Karachi Stock Boom",
  "El índice KSE-100 sube de 1.500 a 14.000 puntos entre 2002 y 2007.", "The KSE-100 index goes from 1,500 to 14,000 points between 2002 and 2007.", avail="date > 2003.1.1", ai=22)
f("C6", [["C3"]], "focus_generic_currency_reforms", [ECO], [idea("mdr_pak_islamic_banking"), tidea("mdr_pak_banking_boom", 1825)],
  "Banca privada y finanzas islámicas", "Private Banking and Islamic Finance",
  "El primer banco islámico de pleno derecho abre en 2002; la banca crece al triple de velocidad.",
  "The first full-fledged Islamic bank opens in 2002; banking grows at triple speed.", avail="date > 2002.1.1", ai=22)
f("C7", [["C5"]], "economic_tech", [ECO], [fx("mdr_pak_2008_crisis")],
  "La crisis de 2008", "The 2008 Crisis",
  "Con petróleo a 140 dólares y alimentos caros, la balanza de pagos se rompe. El FMI vuelve con 7.600 millones.",
  "With oil at 140 dollars and dear food, the balance of payments breaks. The IMF returns with 7.6 billion.", avail="date > 2008.10.1", ai=34)
f("C8", [["C7"]], "Coal_Power_Plant" if False else "economic_hard_glass_factory", [ECO, IND], [fx("mdr_pak_energy_crisis")],
  "La crisis de energía y la deuda circular", "The Energy Crisis and Circular Debt",
  "Cortes de luz de 12 horas, fábricas paradas y compañías que no pagan a las que no pagan.",
  "12-hour blackouts, idle factories and firms that do not pay the ones that do not pay.", avail="date > 2009.1.1", ai=26)
f("C9", [["C8"]], "IMF_Bailout_Focus_Icon", [ECO], [money(0.13), idea("mdr_pak_imf_2013")],
  "El programa de 2013", "The 2013 Programme",
  "Un préstamo de 6.700 millones a tres años para frenar la deuda y reformar las empresas públicas.",
  "A 6.7 billion, three-year loan to stop the debt and reform state firms.", avail="date > 2013.9.1", ai=28)
f("C10", [["C9"]], "focus_generic_stockpile_currency", [ECO], [money(0.07), fx("mdr_pak_imf_exit_2016")],
  "Salir del programa en 2016", "Exiting the Programme in 2016",
  "Pakistán completa un programa por primera vez en años, con reservas de 23.000 millones de dólares.",
  "Pakistan completes a programme for the first time in years, with reserves of 23 billion dollars.", avail="date > 2016.9.30", ai=20)
f("C11", [["C10"]], "IMF_Bailout_Focus_Icon", [ECO], [money(0.11), idea("mdr_pak_imf_2019"), stab(-0.02)],
  "El programa de 2019", "The 2019 Programme",
  "Un préstamo de 6.000 millones a cambio de subir impuestos y precios de la energía.",
  "A 6 billion loan in exchange for higher taxes and energy prices.", avail="date > 2019.7.3", ai=26)
f("C12", [["C11"]], "focus_generic_arms_trade", [ECO, DIP], [fx("mdr_pak_gulf_deposits"), money(0.19)],
  "Depósitos de Arabia Saudita, Emiratos y China", "Deposits from Saudi Arabia, the UAE and China",
  "Los amigos giran divisas al banco central para evitar un impago en 2022-2023.",
  "Friends send hard currency to the central bank to avoid a default in 2022–2023.", avail="date > 2022.6.1", ai=26)
f("C13", [["C12"]], "Tourism_is_our_oil" if False else "focus_generic_commission", [ECO, POL], [fx("mdr_pak_sifc"), growth()],
  "Consejo de Facilitación de Inversiones", "Investment Facilitation Council",
  "Un órgano civil-militar acelera permisos y atrae inversión del Golfo en minería, agricultura y TI.",
  "A civil-military body speeds permits and attracts Gulf investment in mining, farming and IT.", avail="date > 2023.6.1", ai=22)
f("C14", [["C11", "C13"]], "Generic_Lowering_Taxes" if False else "economic_blue_print", [ECO], [idea("mdr_pak_tax_base"), corr_down()],
  "Ampliar la base impositiva", "Broaden the Tax Base",
  "Menos de 1% de la población paga impuesto a la renta: la reforma de la FBR intenta cambiarlo.",
  "Under 1% of the population pays income tax: the FBR reform tries to change it.", avail="date > 2019.1.1", ai=18)

# Exports and remittances
f("C20", [["C1"]], "economic_silk_factory", [ECO], [build(CPUN, "industrial_complex"), idea("mdr_pak_textiles")],
  "Parques textiles de Faisalabad", "Faisalabad Textile Parks",
  "El algodón de Punjab se hila y teje en casa: 60% de las exportaciones.", "Punjab's cotton is spun and woven at home: 60% of exports.", ai=30)
f("C21", [["C20"]], "Generic_Cotton_Farming", [ECO], [tidea("mdr_pak_cotton_expansion", 1825), money(0.05)],
  "Expansión del algodón", "Cotton Expansion",
  "Semillas, riego y precios apoyados para más hectáreas de algodón.", "Seeds, irrigation and supported prices for more cotton acreage.", ai=22)
f("C22", [["C20"]], "economic_civil_industry", [ECO], [build(CPUN, "industrial_complex"), money(0.05)],
  "Ropa y marcas de exportación", "Apparel and Export Brands",
  "De hilo a prenda terminada: las marcas europeas compran en Lahore y Karachi.", "From yarn to finished garments: European brands buy in Lahore and Karachi.", ai=18)
f("C23", [["C1"]], "Wheat_Industry", [ECO], [tidea("mdr_pak_rice_exports", 1825), money(0.05)],
  "Arroz basmati y agroexportación", "Basmati Rice and Agro-Exports",
  "Pakistán exporta cerca de la mitad de su arroz a Oriente Medio y la UE.", "Pakistan exports about half its rice to the Middle East and the EU.", ai=20)
f("C24", [["C20"]], "Generic_Hammer_Star", [ECO], [build(CPUN, "industrial_complex"), tidea("mdr_pak_sialkot", 1825)],
  "Sialkot: deportes y cirugía", "Sialkot: Sports and Surgery",
  "Un distrito hace balones para los Mundiales y bisturíes para medio mundo.", "One district makes footballs for the World Cups and scalpels for half the world.", ai=14)
f("C25", [["C1"]], "ExpandTrade", [ECO, DIP], [idea("mdr_pak_remittances"), money(0.11)],
  "Remesas del Golfo", "Gulf Remittances",
  "Millones de trabajadores en Arabia Saudita y Emiratos mandan 20.000 millones al año hacia 2020.",
  "Millions of workers in Saudi Arabia and the UAE send 20 billion a year by 2020.", ai=28)
f("C26", [["C25"]], "focus_generic_currency_reforms", [ECO], [fx("mdr_pak_roshan"), money(0.07)],
  "Roshan Digital Account", "Roshan Digital Account",
  "Cuentas para la diáspora con interés y seguro en rupias: 8.000 millones en cuatro años.",
  "Accounts for the diaspora with rupee interest and insurance: 8 billion in four years.", avail="date > 2020.9.1", ai=16)
f("C27", [["C1"]], "economic_it", [ECO, RES], [build(NPUN, "industrial_complex"), tb("mdr_pak_it", "information_technology")],
  "Parque de Software de Arfa Karim", "Arfa Karim Software Park",
  "El corredor tecnológico de Lahore atrae empresas de software y centros de datos.",
  "Lahore's tech corridor attracts software firms and data centres.", avail="date > 2003.1.1", ai=22)
f("C28", [["C27"]], "economic_machina_tools_factory", [ECO], [idea("mdr_pak_it_exports"), money(0.07)],
  "Exportación de servicios de TI", "IT Services Exports",
  "Autónomos y empresas locales venden software y servicios por 3.000 millones de dólares al año.",
  "Freelancers and local firms sell software and services worth 3 billion dollars a year.", avail="date > 2012.1.1", ai=18)
f("C29", [["C28"]], "focus_ARG_capitalize_the_beef_industry" if False else "Hydro_sheep" if False else "economic_sciencer", [ECO, RES], [tb("mdr_pak_startups", "artificial_intelligence"), pp(11)],
  "Startups y capital de riesgo", "Startups and Venture Capital",
  "Karachi y Lahore ven nacer unicornios y fondos de riesgo.", "Karachi and Lahore see unicorns and venture funds born.", avail="date > 2019.1.1", ai=12)

# CPEC and Gwadar
f("C30", [["C1"]], "aden_port", [ECO, IND], [build(BAL, "infrastructure"), fx("mdr_pak_gwadar_start")],
  "El puerto de Gwadar", "Gwadar Port",
  "Un puerto de aguas profundas en Baluchistán, proyectado en 2002 con ayuda china y abierto en 2007.",
  "A deep-water port in Balochistan, planned in 2002 with Chinese help and opened in 2007.", avail="date > 2002.3.1", ai=30)
f("C31", [["C30"]], "Trade_with_the_east", [ECO, DIP], [opin("CHI", "mdr_pak_rel_25"), build(SIND, "dockyard")],
  "Gwadar pasa a manos chinas", "Gwadar Passes to Chinese Hands",
  "En 2013 una empresa china toma la concesión del puerto por cuarenta años.",
  "In 2013 a Chinese company takes the port concession for forty years.", avail="date > 2013.2.1", ai=26)
f("C32", [["C31"]], "focus_RAJ_tryst_with_destiny_PAK", [ECO, DIP], [fx("mdr_pak_cpec"), opin("CHI", "mdr_pak_rel_50")],
  "El Corredor Económico China–Pakistán", "The China–Pakistan Economic Corridor",
  "Abril de 2015: Xi Jinping anuncia 46.000 millones de dólares en carreteras, trenes, energía y puertos.",
  "April 2015: Xi Jinping announces 46 billion dollars in roads, railways, energy and ports.", avail="date > 2015.4.20", ai=aim(34, (0.0, "has_war_with = CHI")))
f("C33", [["C32"]], "Generic_Railroads", [ECO, IND], [build(SIND, "infrastructure"), build(CPUN, "infrastructure"), build(KPK, "infrastructure")],
  "Autopistas y el ferrocarril ML-1", "Motorways and the ML-1 Railway",
  "Una línea Karachi–Peshawar y la autopista Karachi–Lahore, pagadas con crédito chino.",
  "A Karachi–Peshawar line and the Karachi–Lahore motorway, paid with Chinese credit.", ai=26)
f("C34", [["C32"]], "Coal_Power_Plant", [ECO, IND], [build(SIND, "industrial_complex", 2), idea("mdr_pak_cpec_power")],
  "Centrales de carbón del CPEC", "CPEC Coal Plants",
  "Hub, Sahiwal y Port Qasim: 10.000 MW nuevos acaban con los cortes de luz.", "Hub, Sahiwal and Port Qasim: 10,000 new MW end the blackouts.", ai=26)
f("C35", [["C32"]], "economic_community", [ECO], [fx("mdr_pak_sez"), build(CPUN, "industrial_complex"), build(KPK, "industrial_complex")],
  "Zonas económicas especiales", "Special Economic Zones",
  "Nueve zonas industriales con ventajas fiscales: Rashakai, Dhabeji, Bostan, Allama Iqbal.", "Nine industrial zones with tax breaks: Rashakai, Dhabeji, Bostan, Allama Iqbal.", ai=22)
f("C36", [["C34"]], "tokamak_reactor" if False else "windmills", [ECO, ENV], [build(SIND, "renewable_energy_infra"), pp(11)],
  "Parques solares y eólicos", "Solar and Wind Parks",
  "Quaid-e-Azam Solar Park (1.000 MW) y los parques de Jhimpir.", "Quaid-e-Azam Solar Park (1,000 MW) and the Jhimpir wind farms.", ai=20)
f("C37", [["C32"]], "Generic_Major_City", [ECO, STA], [build(SIND, "infrastructure"), tidea("mdr_pak_orange_line", 3650)],
  "Metro de Lahore: la Línea Naranja", "Lahore Metro: the Orange Line",
  "El primer metro del país (2020) mueve 250.000 pasajeros al día.", "The country's first metro (2020) moves 250,000 passengers a day.", avail="date > 2019.1.1", ai=14)
f("C38", [["C32"]], "uranium_imports" if False else "ahmadi_research" if False else "focus_RAJ_special_economic_zones", [ECO, DIP], [fx("mdr_pak_cpec_phase2"), money(0.09)],
  "CPEC fase 2", "CPEC Phase 2",
  "Industria, agricultura y minería con capital chino, tras 2020.", "Industry, agriculture and mining with Chinese capital, after 2020.", avail="date > 2020.1.1", ai=20)
f("C39", [["C33", "C34"]], "Generic_Socialist_Man" if False else "money", [ECO, DIP], [fx("mdr_pak_china_debt"), idea("mdr_pak_china_debt_idea")],
  "La deuda con China", "The Debt to China",
  "Pakistán debe más de 26.000 millones a China y pide rollovers cada año.", "Pakistan owes China over 26 billion and asks for rollovers every year.", avail="date > 2019.1.1", ai=16)
f("C40", [["C32"]], "economic_it", [ECO, MIL], [idea("mdr_pak_cpec_security"), exp(10)],
  "Seguridad del CPEC", "CPEC Security",
  "Una división especial de 15.000 hombres protege a los trabajadores chinos.", "A special division of 15,000 men protects the Chinese workers.", ai=22)

# Minerals
f("C45", [["C1"]], "PB_Generic_Mining_Industry", [ECO, RSC], [build(BAL, "industrial_complex"), res("steel", 4, BAL)],
  "Saindak: cobre y oro", "Saindak: Copper and Gold",
  "Una mina de cobre y oro en Chagai: China Metallurgical la opera desde 2002.", "A copper and gold mine in Chagai: China Metallurgical runs it from 2002.", avail="date > 2002.1.1", ai=24)
f("C46", [["C45"]], "focus_generic_expand_gold_mining", [ECO, RSC], [fx("mdr_pak_reko_diq"), money(0.07)],
  "Reko Diq", "Reko Diq",
  "Uno de los mayores yacimientos de cobre y oro sin explotar, tras años de arbitraje con Tethyan.", "One of the largest untapped copper and gold deposits, after years of arbitration with Tethyan.", avail="date > 2011.7.1", ai=24)
f("C47", [["C45"]], "coal_mining", [ECO, RSC], [build(SIND, "industrial_complex"), res("oil", 4, SIND)],
  "El carbón de Thar", "Thar Coal",
  "Diecisiete mil millones de toneladas en el desierto: un cambio de matriz energética.", "Seventeen billion tonnes in the desert: a change in the energy mix.", avail="date > 2008.1.1", ai=22)
f("C48", [["C46"]], "geo_goldmine", [ECO, RSC], [build(BAL, "industrial_complex"), money(0.11)],
  "Acuerdo con Barrick (2022)", "The 2022 Barrick Deal",
  "Barrick Gold, con Arabia Saudita, retoma el proyecto con 50% para Pakistán.", "Barrick Gold, with Saudi Arabia, restarts the project with 50% for Pakistan.", avail="date > 2022.3.1", ai=18)
f("C49", [["C46"]], "economic_machina_tools_factory", [ECO, RSC], [build(BAL, "mdr_rare_earth_complex"), pp(11)],
  "Litio y tierras raras", "Lithium and Rare Earths",
  "Estudios geológicos con Estados Unidos y China en las montañas de Baluchistán y Gilgit.", "Geological surveys with the US and China in the mountains of Balochistan and Gilgit.", avail="date > 2024.1.1", ai=14)
f("C50", [["C1"]], "Mountain_Top_Mining" if False else "construct_factory", [ECO, IND], [build(SIND, "industrial_complex"), build(CPUN, "arms_factory") if False else build(CPUN, "industrial_complex")],
  "Acería de Karachi", "Karachi Steel Mills",
  "Pakistan Steel Mills, de la era soviética, se moderniza con capital privado.", "Pakistan Steel Mills, from the Soviet era, is modernised with private capital.", ai=18)
f("C51", [["C50"]], "automobile_industry" if False else "economic_civil_industry", [ECO, IND], [build(CPUN, "industrial_complex"), tidea("mdr_pak_car_industry", 1825)],
  "La industria automotriz", "The Auto Industry",
  "Suzuki, Toyota y Honda arman autos en Pakistán con alta protección.", "Suzuki, Toyota and Honda assemble cars in Pakistan under high protection.", ai=14)
f("C52", [["C14"]], "focus_generic_commission", [ECO, COR], [fx("mdr_pak_soe_reform"), corr_down()],
  "Reforma de empresas públicas", "State Enterprise Reform",
  "PIA, Pakistan Steel y las eléctricas pierden miles de millones: se reforman o se privatizan.",
  "PIA, Pakistan Steel and the power utilities lose billions: they are reformed or privatised.", avail="date > 2019.1.1", ai=16)

# Two models: market or state-led
f("C60A", [["C3"]], "focus_RAJ_just_good_business", [ECO], [idea("mdr_pak_market_model"), tidea("mdr_pak_market_boost", 1460)],
  "El modelo de mercado", "The Market Model",
  "Menos subsidios y menos empresas públicas: los precios mandan.", "Fewer subsidies and fewer state firms: prices rule.", mutex=("C60B",), ai=20)
f("C60B", [["C3", "C9"]], "Generic_Socialist_Industry", [ECO], [idea("mdr_pak_state_model"), pp(23)],
  "Capitalismo de Estado", "State Capitalism",
  "El Estado decide industrias estratégicas y fija precios clave.", "The state picks strategic industries and sets key prices.", mutex=("C60A",), ai=10)
f("C61", [["C60A"]], "focus_RAJ_special_economic_zones", [ECO], [growth(), money(0.07)],
  "Apertura comercial", "Trade Opening",
  "Aranceles más bajos y tratados de libre comercio con China, Malasia y Sri Lanka.", "Lower tariffs and free-trade deals with China, Malaysia and Sri Lanka.", ai=16)
f("C62", [["C60B"]], "economic_comitee", [ECO, IND], [build(NPUN, "industrial_complex"), build(SIND, "industrial_complex")],
  "Planificación estatal de industrias", "State Planning of Industries",
  "La Comisión de Planificación fija metas por sector.", "The Planning Commission sets sector targets.", ai=14)

# ---- spirits ----
idea_def("mdr_pak_imf_2000", "generic_diplomatic_pressure", {"stability_factor": -0.01, "receiving_investment_cost_modifier": -0.05, "tax_gain_multiplier_modifier": 0.02},
         "Programa del FMI", "IMF Programme", "Crédito a cambio de disciplina fiscal.", "Credit in exchange for fiscal discipline.")
idea_def("mdr_pak_privatisation", "modern_reformist", {"productivity_growth_modifier": 0.011, "receiving_investment_cost_modifier": -0.06},
         "Privatización", "Privatisation", "Bancos y empresas pasan al sector privado.", "Banks and firms pass to the private sector.")
idea_def("mdr_pak_ptcl_sale", "generic_political_reform", {"productivity_growth_modifier": 0.005, "tax_gain_multiplier_modifier": 0.02},
         "Telecomunicaciones abiertas", "Open Telecoms", "El mercado móvil crece de 2 a 100 millones de líneas.", "The mobile market grows from 2 to 100 million lines.")
idea_def("mdr_pak_kse_boom", "generic_political_reform", {"tax_gain_multiplier_modifier": 0.04, "productivity_growth_modifier": 0.004},
         "Auge bursátil", "Stock Boom", "Los precios de acciones atraen capital y consumo.", "Share prices attract capital and consumption.")
idea_def("mdr_pak_islamic_banking", "generic_political_reform", {"productivity_growth_modifier": 0.004, "stability_factor": 0.01},
         "Banca islámica", "Islamic Banking", "Una banca dual con bancos convencionales e islámicos.", "A dual banking system with conventional and Islamic banks.")
idea_def("mdr_pak_banking_boom", "modern_reformist", {"productivity_growth_modifier": 0.006},
         "Crecimiento bancario", "Banking Growth", "Más crédito para empresas y hogares.", "More credit for firms and households.")
idea_def("mdr_pak_imf_2013", "generic_diplomatic_pressure", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": -0.01, "receiving_investment_cost_modifier": -0.04},
         "Programa de 2013", "2013 Programme", "Reformas de energía e impuestos en el marco del FMI.", "Energy and tax reforms under the IMF.")
idea_def("mdr_pak_imf_2019", "generic_diplomatic_pressure", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": -0.02, "productivity_growth_modifier": -0.004},
         "Programa de 2019", "2019 Programme", "Ajuste fuerte y subida de tarifas.", "Strong adjustment and tariff hikes.")
idea_def("mdr_pak_tax_base", "generic_political_reform", {"tax_gain_multiplier_modifier": 0.05, "stability_factor": -0.01},
         "Base impositiva más amplia", "Broader Tax Base", "Más contribuyentes y menos evasión.", "More taxpayers and less evasion.")
idea_def("mdr_pak_textiles", "generic_cotton_farming" if False else "generic_political_reform", {"productivity_growth_modifier": 0.008, "tax_gain_multiplier_modifier": 0.02},
         "Industria textil", "Textile Industry", "La mayor fuente de exportaciones y empleo industrial.", "The largest source of exports and industrial jobs.")
idea_def("mdr_pak_cotton_expansion", "agricultural_reforms", {"productivity_growth_modifier": 0.005},
         "Algodón ampliado", "Expanded Cotton", "Más tierra y mejores semillas.", "More land and better seeds.")
idea_def("mdr_pak_rice_exports", "agricultural_reforms", {"productivity_growth_modifier": 0.004, "tax_gain_multiplier_modifier": 0.01},
         "Exportación de arroz", "Rice Exports", "Un cultivo de divisas.", "A hard-currency crop.")
idea_def("mdr_pak_sialkot", "generic_political_reform", {"productivity_growth_modifier": 0.004},
         "Industria de Sialkot", "Sialkot Industry", "Una región exportadora de nicho.", "A niche exporting region.")
idea_def("mdr_pak_remittances", "generic_political_reform", {"tax_gain_multiplier_modifier": 0.04, "stability_factor": 0.02},
         "Remesas", "Remittances", "Las transferencias de trabajadores en el exterior sostienen el consumo.", "Transfers from workers abroad hold up consumption.")
idea_def("mdr_pak_it_exports", "modern_reformist", {"productivity_growth_modifier": 0.006, "research_speed_factor": 0.02},
         "Exportación de TI", "IT Exports", "Servicios que se pagan en dólares.", "Services paid in dollars.")
idea_def("mdr_pak_cpec_power", "nuclear_energy", {"productivity_growth_modifier": 0.008, "stability_factor": 0.02},
         "Energía del CPEC", "CPEC Power", "Fin de los apagones con capital chino.", "End of blackouts with Chinese capital.")
idea_def("mdr_pak_china_debt_idea", "generic_diplomatic_pressure", {"tax_gain_multiplier_modifier": -0.03, "political_power_factor": -0.03},
         "Deuda con China", "Debt to China", "Pagos que pesan y dependencias que se notan.", "Payments that weigh and dependencies that show.")
idea_def("mdr_pak_cpec_security", "generic_military_industry", {"army_org_factor": 0.02, "stability_factor": 0.02},
         "Seguridad del CPEC", "CPEC Security", "Una fuerza que protege a trabajadores chinos.", "A force that protects Chinese workers.")
idea_def("mdr_pak_car_industry", "generic_political_reform", {"productivity_growth_modifier": 0.004},
         "Industria automotriz", "Auto Industry", "Ensambladoras con alto arancel.", "Assemblers behind high tariffs.")
idea_def("mdr_pak_market_model", "modern_reformist", {"productivity_growth_modifier": 0.01, "stability_factor": -0.01},
         "Modelo de mercado", "Market Model", "Precios libres y menos subsidios.", "Free prices and fewer subsidies.")
idea_def("mdr_pak_market_boost", "generic_political_reform", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.005},
         "Impulso de mercado", "Market Boost", "Los inversores responden.", "Investors respond.")
idea_def("mdr_pak_state_model", "generic_corruption", {"political_power_factor": 0.07, "productivity_growth_modifier": 0.004, "tax_gain_multiplier_modifier": -0.02},
         "Capitalismo de Estado", "State Capitalism", "El gobierno guía industrias clave.", "The government guides key industries.")
idea_def("mdr_pak_energy_crisis", "generic_civil_unrest", {"productivity_growth_modifier": -0.01, "stability_factor": -0.04},
         "Crisis de energía", "Energy Crisis", "Cortes de luz de 12 horas.", "12-hour blackouts.")
idea_def("mdr_pak_crisis_2008", "great_depression", {"stability_factor": -0.04, "tax_gain_multiplier_modifier": -0.04},
         "Crisis de 2008", "2008 Crisis", "Petróleo caro, inflación de 25% y reservas bajas.", "Dear oil, 25% inflation and low reserves.")
idea_def("mdr_pak_orange_line", "generic_political_reform", {"stability_factor": 0.02, "productivity_growth_modifier": 0.003},
         "Línea Naranja", "Orange Line", "Un metro moderno para Lahore.", "A modern metro for Lahore.")
