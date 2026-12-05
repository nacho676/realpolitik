# South Africa, economy and mining branch (E): GEAR, BEE, gold, platinum, coal, manganese, uranium, rare earths, industry, finance, farming.
# Runs inside make_sudafrica.py.

def res(kind, amount, state): return f"add_resource = {{ type = {kind} amount = {amount} state = {state} }}"


# ---- spirits ----
idea_def("mdr_saf_gear", "economic_boom", {"productivity_growth_modifier": 0.003, "political_power_gain": -0.03, "stability_factor": 0.02},
         "GEAR", "GEAR", "Crecimiento, Empleo y Redistribución: déficit bajo y apertura comercial.", "Growth, Employment and Redistribution: a low deficit and open trade.")
idea_def("mdr_saf_inflation_targeting", "great_power", {"stability_factor": 0.02, "receiving_investment_cost_modifier": -0.05},
         "Metas de inflación", "Inflation Targeting", "El Banco de la Reserva busca una inflación de 3 a 6%.", "The Reserve Bank aims at inflation of 3 to 6%.")
idea_def("mdr_saf_bee", "african_tribalism", {"stability_factor": 0.03, "receiving_investment_cost_modifier": 0.03, "political_power_gain": 0.03},
         "Empoderamiento económico negro", "Black Economic Empowerment", "Las empresas con socios negros ganan contratos; los socios son pocos y muy ricos.", "Companies with black partners win contracts; the partners are few and very rich.")
idea_def("mdr_saf_mining_charter", "economic_motivated_mining", {"tax_gain_multiplier_modifier": 0.02, "receiving_investment_cost_modifier": 0.03, "stability_factor": 0.02},
         "Carta de la Minería", "Mining Charter", "Las mineras deben ceder 26% a socios negros en diez años.", "Mining companies must hand 26% to black partners within ten years.")
idea_def("mdr_saf_asgisa", "fast_growth", {"productivity_growth_modifier": 0.004, "research_speed_factor": 0.02},
         "ASGISA y JIPSA", "ASGISA and JIPSA", "Crecimiento acelerado y una iniciativa de capacitación para sumar 6%.", "Accelerated growth and a skills initiative aiming at 6%.")
idea_def("mdr_saf_developmental_state", "bul_nationalized_industry", {"political_power_gain": 0.04, "productivity_growth_modifier": 0.002, "tax_gain_multiplier_modifier": -0.03},
         "Estado desarrollista", "Developmental State", "El Estado guía la inversión y reparte contratos.", "The state steers investment and hands out contracts.")
idea_def("mdr_saf_market_reform", "economic_boom", {"receiving_investment_cost_modifier": -0.07, "stability_factor": -0.01, "productivity_growth_modifier": 0.004},
         "Apertura de mercado", "Market Opening", "Menos aranceles, más competencia y menos protección laboral.", "Fewer tariffs, more competition and less labour protection.")
idea_def("mdr_saf_platinum_belt", "economic_motivated_mining", {"tax_gain_multiplier_modifier": 0.04, "stability_factor": -0.01},
         "El cinturón del platino", "The Platinum Belt", "Casi tres cuartas partes del platino del mundo salen de Bushveld.", "Nearly three quarters of the world's platinum comes out of the Bushveld.")
idea_def("mdr_saf_marikana", "factory_strikes", {"stability_factor": -0.04, "productivity_growth_modifier": -0.003, "political_power_gain": -0.03},
         "Herencia de Marikana", "Marikana Legacy", "Treinta y cuatro mineros muertos a manos de la policía en 2012.", "Thirty-four miners shot dead by police in 2012.")
idea_def("mdr_saf_kimberley_diamonds", "blood_diamond_trade", {"tax_gain_multiplier_modifier": 0.03},
         "Diamantes de Kimberley", "Kimberley Diamonds", "De Beers y el Proceso de Kimberley dan una renta estable.", "De Beers and the Kimberley Process provide a stable rent.")
idea_def("mdr_saf_coal_exports", "coal", {"tax_gain_multiplier_modifier": 0.03, "political_power_gain": 0.01},
         "Exportaciones de carbón", "Coal Exports", "La terminal de Richards Bay despacha 70 millones de toneladas.", "The Richards Bay terminal ships 70 million tonnes.")
idea_def("mdr_saf_beneficiation", "agricultural_investments_idea", {"productivity_growth_modifier": 0.003, "tax_gain_multiplier_modifier": 0.02},
         "Beneficiación local", "Local Beneficiation", "Procesar aquí los minerales en vez de venderlos en bruto.", "Process the minerals here instead of selling them raw.")
idea_def("mdr_saf_auto_hub", "china_factory", {"productivity_growth_modifier": 0.003, "research_speed_factor": 0.02},
         "Polo automotriz", "Auto Hub", "BMW, Mercedes, Ford, Toyota y Volkswagen exportan desde Pretoria, Durban y el Cabo Oriental.", "BMW, Mercedes, Ford, Toyota and Volkswagen export from Pretoria, Durban and the Eastern Cape.")
idea_def("mdr_saf_sez", "export_economy", {"receiving_investment_cost_modifier": -0.05, "productivity_growth_modifier": 0.002},
         "Zonas económicas especiales", "Special Economic Zones", "Coega, Dube y Richards Bay con impuestos reducidos.", "Coega, Dube and Richards Bay with reduced taxes.")
idea_def("mdr_saf_big_four", "bricks_bank", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.02},
         "Los cuatro grandes bancos", "The Big Four Banks", "Standard, FNB, Absa y Nedbank sobrevivieron intactos a la crisis de 2008.", "Standard, FNB, Absa and Nedbank came through the 2008 crisis intact.")
idea_def("mdr_saf_junk_rating", "depression", {"receiving_investment_cost_modifier": 0.09, "stability_factor": -0.02},
         "Calificación basura", "Junk Rating", "Moody's y S&P recortan a bono basura y los inversionistas se alejan.", "Moody's and S&P cut to junk and investors drift away.")
idea_def("mdr_saf_vulindlela", "economic_boom", {"productivity_growth_modifier": 0.004, "receiving_investment_cost_modifier": -0.05},
         "Operación Vulindlela", "Operation Vulindlela", "Una unidad de la presidencia que empuja las reformas de energía, puertos y telecomunicaciones.", "A presidency unit that pushes energy, port and telecom reforms.")
idea_def("mdr_saf_soe_state", "construct_factory", {"political_power_gain": 0.03, "productivity_growth_modifier": -0.002, "stability_factor": 0.02},
         "Empresas públicas fuertes", "Strong State Companies", "Eskom, Transnet, SAA y Denel con apoyo del Tesoro.", "Eskom, Transnet, SAA and Denel backed by the Treasury.")
idea_def("mdr_saf_privatization", "economic_boom", {"tax_gain_multiplier_modifier": 0.04, "stability_factor": -0.02},
         "Privatización parcial", "Partial Privatisation", "Venta de acciones de Telkom, aeropuertos y sociedades de servicios.", "Share sales in Telkom, airports and service companies.")
idea_def("mdr_saf_wine_tourism", "tourism", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": 0.01},
         "Vino y turismo", "Wine and Tourism", "Las bodegas de Stellenbosch y el Cabo atraen visitantes del mundo.", "The wineries of Stellenbosch and the Cape draw visitors from everywhere.")
idea_def("mdr_saf_commercial_farming", "agricultural_reforms", {"productivity_growth_modifier": 0.003, "stability_factor": 0.01},
         "Agricultura comercial", "Commercial Farming", "Maíz, cítricos y carne con maquinaria moderna.", "Maize, citrus and beef with modern machinery.")
idea_def("mdr_saf_phakisa", "agriculture", {"productivity_growth_modifier": 0.002, "tax_gain_multiplier_modifier": 0.02},
         "Operación Phakisa", "Operation Phakisa", "Economía azul: pesca, acuicultura, puertos y gas marino.", "A blue economy: fishing, aquaculture, ports and offshore gas.")
idea_def("mdr_saf_saa", "faction_british_commonwealth", {"political_power_gain": 0.02, "tax_gain_multiplier_modifier": -0.02},
         "South African Airways", "South African Airways", "La aerolínea de bandera, con pérdidas desde hace años.", "The flag carrier, losing money for years.")

idea_def("mdr_saf_new_growth_path", "fast_growth", {"productivity_growth_modifier": 0.003, "political_power_gain": 0.02},
         "Nuevo camino de crecimiento", "New Growth Path", "Cinco millones de empleos con infraestructura, minería, agricultura y economía verde.", "Five million jobs through infrastructure, mining, farming and the green economy.")
idea_def("mdr_saf_jse", "bricks_bank", {"tax_gain_multiplier_modifier": 0.02, "receiving_investment_cost_modifier": -0.03},
         "La JSE", "The JSE", "Una bolsa profunda para el tamaño de la economía.", "A deep exchange for the size of the economy.")
idea_def("mdr_saf_rand_crash", "depression", {"stability_factor": -0.02, "tax_gain_multiplier_modifier": -0.03},
         "Caída del rand", "Rand Crash", "El rand barato encarece el combustible y la comida importada.", "A cheap rand makes imported fuel and food dearer.")
idea_def("mdr_saf_tourism_boom", "tourism", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.01},
         "Auge turístico", "Tourism Boom", "Safaris, playas y Ciudad del Cabo traen divisas.", "Safaris, beaches and Cape Town bring foreign currency.")

# ---- macro trunk ----
f("E1", [], 5, "focus_generic_industry_investment", [ECO], [idea("mdr_saf_gear"), pp(31)],
  "GEAR: déficit bajo y mercado abierto", "GEAR: Low Deficit, Open Market",
  "El programa de 1996 recorta el déficit al 3% del PIB y baja aranceles a cambio de confianza de los inversionistas.",
  "The 1996 programme cuts the deficit to 3% of GDP and lowers tariffs in exchange for investor confidence.", ai=40)
f("E2", [["E1"]], 10, "federal_reserve", [ECO, EXP], [idea("mdr_saf_inflation_targeting"), stab(0.03)],
  "Metas de inflación", "Inflation Targeting",
  "Desde 2000 el Banco de la Reserva fija una banda de 3 a 6% y deja flotar al rand.",
  "From 2000 the Reserve Bank sets a 3 to 6% band and lets the rand float.", avail="date > 2000.1.1", ai=35)
f("E3", [["E1"]], 10, "African_union_focus", [ECO, STA], [idea("mdr_saf_bee"), pp(23), stab(0.03)],
  "Ley de empoderamiento económico negro", "Black Economic Empowerment Act",
  "La ley de 2003 crea puntajes para contratistas y un Consejo Asesor presidencial.",
  "The 2003 law creates scorecards for contractors and a presidential advisory council.", avail="date > 2003.1.1", ai=30)
f("E4", [["E3"]], 10, "mining", [ECO], [idea("mdr_saf_mining_charter"), money(0.21)],
  "La Carta de la Minería", "The Mining Charter",
  "El código de 2004 exige a las mineras ceder 26% de su capital a socios históricamente desfavorecidos.",
  "The 2004 code requires mining companies to hand 26% of their equity to historically disadvantaged partners.", avail="date > 2004.5.1", ai=30)
f("E5", [["E2"]], 10, "focus_generic_industrialists", [ECO], [idea("mdr_saf_asgisa"), growth()],
  "ASGISA y JIPSA", "ASGISA and JIPSA",
  "Un plan de 2006 para crecer 6% y una iniciativa para formar ingenieros, artesanos y contadores.",
  "A 2006 plan to grow 6% and an initiative to train engineers, artisans and accountants.", avail="date > 2005.6.1", ai=35)
f("E6A", [["E5"]], 10, "focus_generic_communist_industry", [ECO], [idea("mdr_saf_developmental_state"), pp(23)],
  "El Estado desarrollista", "The Developmental State",
  "Planes sectoriales, bancos de desarrollo y compras públicas con contenido local.",
  "Sector plans, development banks and public procurement with local content.", mutex=("E6B",), ai=aim(25, (0.4, "date < 2008.1.1")))
f("E6B", [["E5"]], 10, "economic_banks", [ECO], [idea("mdr_saf_market_reform"), growth()],
  "Apertura de mercado", "Market Opening",
  "Más competencia y menos aranceles: la línea de los tecnócratas del Tesoro.",
  "More competition and lower tariffs: the line of the Treasury technocrats.", mutex=("E6A",), ai=aim(20, (0.5, "date > 2009.4.1")))
f("E7A", [["E6A"]], 10, "construct_factory", [ECO, IND], [build(GAU, "industrial_complex"), pp(17)],
  "Política industrial IPAP", "The IPAP Industrial Policy",
  "El Plan de Acción de Política Industrial (2007) pone metas por sector.",
  "The Industrial Policy Action Plan (2007) sets targets sector by sector.", avail="date > 2007.1.1", ai=30)
f("E8A", [["E7A"]], 10, "Generic_Public_Works", [ECO], [growth(), tidea("mdr_saf_new_growth_path", 1825)],
  "El nuevo camino de crecimiento", "The New Growth Path",
  "Zuma lanza en 2010 una meta de cinco millones de empleos hacia 2020.",
  "In 2010 Zuma launches a goal of five million jobs by 2020.", avail="date > 2010.2.1", ai=30)
f("E9A", [["E8A"]], 10, "focus_generic_modernize_agriculture_2", [ECO], [build(GAU, "infrastructure"), build(ECA, "industrial_complex")],
  "Plan Nacional de Desarrollo 2030", "The National Development Plan 2030",
  "Una hoja de ruta de 2012 para eliminar la pobreza extrema y bajar el desempleo a 6%.",
  "A 2012 roadmap to end extreme poverty and cut unemployment to 6%.", avail="date > 2012.8.1", ai=30)
f("E7B", [["E6B"]], 10, "economic_banks", [ECO], [idea("mdr_saf_privatization"), money(0.57)],
  "Venta de acciones públicas", "Selling Public Shares",
  "Telkom sale a la bolsa en 2003 y los aeropuertos reciben socios privados.",
  "Telkom is listed in 2003 and the airports take private partners.", avail="date > 2002.6.1", ai=25)
f("E8B", [["E7B"]], 10, "Generic_Loadsamoney", [ECO], [growth(), stab(-0.04)],
  "Mercado laboral flexible", "A Flexible Labour Market",
  "Menos barreras a despedir y salarios mínimos por sector: COSATU responde con huelgas.",
  "Fewer barriers to dismissal and sector minimum wages: COSATU responds with strikes.", ai=15)
f("E9B", [["E8B"]], 10, "EU_banking_new", [ECO], [tidea("mdr_saf_market_reform", 1460), money(0.43)],
  "Banco central autónomo y tributos bajos", "An Independent Central Bank and Low Taxes",
  "El impuesto a las empresas baja a 27% y los capitales entran.",
  "The corporate tax falls to 27% and capital comes in.", ai=15)

# ---- mining ----
f("E11", [["E4"]], 10, "geo_goldmine", [ECO], [res("steel", 3, GAU), money(0.37)],
  "El oro del Witwatersrand", "Witwatersrand Gold",
  "Las minas más profundas del mundo siguen dando oro, aunque ya son caras y viejas.",
  "The deepest mines in the world still give gold, though they are costly and old.", ai=30)
f("E12", [["E4"]], 10, "PB_Generic_Mining_Industry", [ECO], [idea("mdr_saf_platinum_belt"), res("aluminium", 2, NWE)],
  "El platino de Bushveld", "Bushveld Platinum",
  "Rustenburg y Limpopo producen casi 70% del platino mundial para catalizadores.",
  "Rustenburg and Limpopo produce almost 70% of the world's platinum for catalytic converters.", ai=30)
f("E13", [["E12"]], 10, "Farmers_strike", [ECO, STA], ["country_event = { id = mdr_saf.1 }"],
  "Marikana", "Marikana",
  "El 16 de agosto de 2012 la policía mata a 34 mineros en huelga en la mina de Lonmin. Hay que responder.",
  "On 16 August 2012 the police kill 34 striking miners at the Lonmin mine. We must respond.", avail="date > 2012.8.1", ai=40)
f("E14", [["E4"]], 10, "diamond_mining", [ECO], [idea("mdr_saf_kimberley_diamonds"), res("steel", 1, NCA)],
  "Los diamantes de Kimberley", "Kimberley Diamonds",
  "De Beers y Petra explotan Venetia y Cullinan con precios del Proceso de Kimberley.",
  "De Beers and Petra work Venetia and Cullinan at Kimberley Process prices.", ai=25)
f("E15", [["E4"]], 10, "mining_research", [ECO], [res("chromium", 3, NCA), build(NCA, "industrial_complex")],
  "Manganeso y cromo del Kalahari", "Kalahari Manganese and Chrome",
  "Casi 80% de las reservas mundiales de manganeso y gran parte del cromo.",
  "Almost 80% of the world's manganese reserves and much of its chrome.", ai=30)
f("E16", [["E4"]], 10, "coal_mining", [ECO], [idea("mdr_saf_coal_exports"), res("oil", 4, MPU)],
  "Carbón de Mpumalanga y Richards Bay", "Mpumalanga Coal and Richards Bay",
  "El carbón mueve las centrales de Eskom y llena los barcos de la terminal de Richards Bay.",
  "Coal feeds Eskom's plants and fills the ships at the Richards Bay terminal.", ai=30)
f("E17", [["E11"]], 10, "uranium_production", [ECO], [build(NCA, "mdr_uranium_mine", 2), pp(17)],
  "Uranio de la Karoo y del Rand", "Karoo and Rand Uranium",
  "Un subproducto del oro desde los años cincuenta, hoy con minas propias en la Karoo.",
  "A by-product of gold since the 1950s, now with mines of its own in the Karoo.", ai=aim(20, (0.4, "date < 2004.1.1")))
f("E18", [["E15"]], 10, "economic_machina_tools_factory", [ECO], [build(LIM, "mdr_rare_earth_complex", 2), build(WCA, "mdr_rare_earth_complex", 1)],
  "Tierras raras de Phalaborwa y Steenkampskraal", "Phalaborwa and Steenkampskraal Rare Earths",
  "Una mina de monacita en el Cabo Occidental y un complejo en Limpopo.",
  "A monazite mine in the Western Cape and a complex in Limpopo.", ai=20)
f("E19", [["E13"]], 10, "Open_Cast_Mining", [ECO], [tidea("mdr_saf_mining_charter", 1460), money(0.29)],
  "Carta de la Minería III", "Mining Charter III",
  "El texto de 2018 fija 30% de propiedad negra con requisitos de un año y las mineras aceptan.",
  "The 2018 text sets 30% black ownership with one-year requirements and the miners accept.", avail="date > 2018.9.1", ai=30)
f("E20", [["E19"]], 10, "modern_refinery_industry", [ECO, IND], [idea("mdr_saf_beneficiation"), build(GAU, "industrial_complex", 2)],
  "Beneficiación local", "Local Beneficiation",
  "Refinar el platino, fundir cromo y fabricar aleaciones dentro del país.",
  "Refine the platinum, smelt the chrome and make alloys inside the country.", ai=25)
f("E24", [["E4"]], 10, "steel_production", [ECO, IND], [res("steel", 4, KZN), build(KZN, "industrial_complex")],
  "Acero y aluminio de Richards Bay", "Richards Bay Steel and Aluminium",
  "Hillside produce aluminio con energía barata y ArcelorMittal tiene altos hornos en Newcastle.",
  "Hillside produces aluminium with cheap power and ArcelorMittal has blast furnaces at Newcastle.", ai=30)

# ---- industry and infrastructure ----
f("E22", [["E6A", "E6B"]], 10, "bmw_car", [ECO, IND], [idea("mdr_saf_auto_hub"), build(ECA, "industrial_complex")],
  "El polo automotriz", "The Auto Hub",
  "El plan de 2013 premia a quien fabrique localmente: BMW en Rosslyn, Toyota en Durban, VW en Uitenhage.",
  "The 2013 plan rewards local production: BMW in Rosslyn, Toyota in Durban, VW in Uitenhage.", avail="date > 2012.6.1", ai=30)
f("E23", [["E22"]], 10, "free_economic_zones", [ECO, IND], [idea("mdr_saf_sez"), build(ECA, "infrastructure")],
  "Zonas económicas especiales", "Special Economic Zones",
  "Coega, Dube TradePort y Richards Bay con impuesto reducido y trámites rápidos.",
  "Coega, Dube TradePort and Richards Bay with reduced tax and quick paperwork.", avail="date > 2014.1.1", ai=30)
f("E25", [["E5"]], 10, "focus_generic_industry_investment", [ECO, IND], [build(GAU, "offices"), money(0.21)],
  "Corporación de Desarrollo Industrial", "Industrial Development Corporation",
  "La IDC financia fundiciones, automotrices y energías verdes con créditos subsidiados.",
  "The IDC funds smelters, auto makers and green energy with subsidised loans.", ai=30)
f("E26", [["E25"]], 10, "Generic_Railroads", [ECO], [build(KZN, "infrastructure", 2), build(KZN, "dockyard")],
  "Transnet y los puertos", "Transnet and the Ports",
  "Durban es el mayor puerto de contenedores de África; Transnet tiene que ampliarlo y mantenerlo.",
  "Durban is the largest container port in Africa; Transnet has to widen and maintain it.", ai=30)
f("E27", [["E26"]], 10, "Great_northern_railway", [ECO], [build(GAU, "infrastructure", 2), pp(11)],
  "El Gautrain", "The Gautrain",
  "Un tren rápido une Johannesburgo, Pretoria y el aeropuerto desde 2010.",
  "A fast train links Johannesburg, Pretoria and the airport since 2010.", avail="date > 2010.6.1", ai=25)
f("E33", [["E26"], ["E32"]], 10, "focus_generic_industry_investment", [ECO], [build(KZN, "infrastructure"), tidea("mdr_saf_vulindlela", 1095)],
  "Reforma portuaria", "Port Reform",
  "En 2022 el Tesoro abre la gestión de terminales a operadores privados.",
  "In 2022 the Treasury opens terminal management to private operators.", avail="date > 2022.1.1", ai=30)

# ---- finance, crisis, recovery ----
f("E28", [["E2"]], 10, "EU_Banking", [ECO], [idea("mdr_saf_big_four"), stab(0.02)],
  "Los cuatro grandes bancos", "The Big Four Banks",
  "Un sistema financiero concentrado, sólido y bien regulado.",
  "A concentrated, sound and well-regulated financial system.", ai=30)
f("E29", [["E28"]], 10, "ING_bank", [ECO], [money(0.37), tidea("mdr_saf_jse", 1825)],
  "La Bolsa de Johannesburgo", "The Johannesburg Stock Exchange",
  "La JSE es la mayor de África y financia a las mineras y los bancos.",
  "The JSE is the largest in Africa and funds the miners and banks.", ai=25)
f("E30", [["E28"]], 10, "IMFC", [ECO], [growth(), money(-0.29), pp(23)],
  "Respuesta a la crisis de 2008", "Answering the 2008 Crisis",
  "La recesión de 2009 borra un millón de empleos; el Tesoro y el Banco bajan tasas y gastan.",
  "The 2009 recession wipes out a million jobs; Treasury and the Bank cut rates and spend.", avail="date > 2008.9.1", ai=40)
f("E31", [["E30"]], 10, "SER_nodebts", [ECO], [idea("mdr_saf_junk_rating"), money(-0.43)],
  "Calificación basura", "Junk Rating",
  "En 2017 S&P y en 2020 Moody's bajan la deuda soberana a grado especulativo.",
  "S&P in 2017 and Moody's in 2020 cut sovereign debt to speculative grade.", avail="date > 2017.4.1", ai=40)
f("E32", [["E31"]], 10, "focus_generic_industry_investment", [ECO], [idea("mdr_saf_vulindlela"), growth()],
  "Operación Vulindlela", "Operation Vulindlela",
  "La presidencia crea en 2020 una unidad para destrabar energía, puertos, agua y telecomunicaciones.",
  "In 2020 the presidency creates a unit to unblock energy, ports, water and telecoms.", avail="date > 2020.10.1", ai=40)
f("E34", [["E16"]], 10, "enviroment_tax", [ECO, ENV], [money(0.29), stab(-0.01)],
  "Impuesto al carbono", "Carbon Tax",
  "La ley de 2019 cobra 120 rands por tonelada de CO2 con muchos descuentos.",
  "The 2019 law charges 120 rand per tonne of CO2 with many discounts.", avail="date > 2019.6.1", ai=25)
f("E46", [["E2"]], 10, "money", [ECO], [money(-0.37), tidea("mdr_saf_rand_crash", 365)],
  "La crisis del rand de 2001", "The 2001 Rand Crisis",
  "En diciembre de 2001 el rand cae 35% frente al dólar y el Banco de la Reserva interviene.",
  "In December 2001 the rand drops 35% against the dollar and the Reserve Bank steps in.", avail="date > 2001.12.1", ai=40)

# ---- agriculture, tourism and the sea ----
f("E35", [["E1"]], 10, "focus_generic_modernize_agriculture_2", [ECO], [idea("mdr_saf_commercial_farming"), growth()],
  "Agricultura comercial", "Commercial Farming",
  "Cerca de 35.000 granjas comerciales producen maíz, cítricos, uvas y carne.",
  "Roughly 35,000 commercial farms produce maize, citrus, grapes and beef.", ai=30)
f("E36", [["E35"]], 10, "Wine_Industry", [ECO], [tidea("mdr_saf_wine_tourism", 3650), money(0.21)],
  "El vino del Cabo", "Cape Wine",
  "Stellenbosch, Paarl y Franschhoek exportan a Europa y a China.",
  "Stellenbosch, Paarl and Franschhoek export to Europe and China.", ai=25)
f("E37", [["E1"]], 10, "Tourism_is_our_oil", [ECO], [tidea("mdr_saf_tourism_boom", 3650), money(0.29)],
  "Turismo y safaris", "Tourism and Safaris",
  "El Kruger, Ciudad del Cabo y las playas del Índico reciben 9 millones de turistas por año.",
  "Kruger, Cape Town and the Indian Ocean beaches receive 9 million tourists a year.", ai=30)
f("E38", [["E37"]], 10, "stop_illegal_fishing", [ECO], [idea("mdr_saf_phakisa"), build(WCA, "infrastructure")],
  "Operación Phakisa", "Operation Phakisa",
  "En 2014 el gobierno apuesta por la economía azul: pesca, astilleros y gas marino.",
  "In 2014 the government bets on the blue economy: fishing, shipyards and offshore gas.", avail="date > 2014.7.1", ai=25)
f("E39", [["E35"]], 10, "Dairy_Industry", [ECO, IND], [build(FRS, "industrial_complex")],
  "Agroprocesamiento", "Agroprocessing",
  "Fábricas de jugo, lácteos y conservas en las provincias productoras.",
  "Juice, dairy and canning plants in the farming provinces.", ai=20)

# ---- state companies ----
f("E40A", [["E5"]], 10, "construct_factory", [ECO], [idea("mdr_saf_soe_state"), pp(17)],
  "Empresas públicas fuertes", "Strong State Companies",
  "Eskom, Transnet, SAA, Denel y PetroSA siguen en manos del Estado y reciben capital.",
  "Eskom, Transnet, SAA, Denel and PetroSA stay in state hands and receive capital.", mutex=("E40B",), ai=aim(22, (0.5, "date > 2019.1.1")))
f("E40B", [["E5"]], 10, "economic_banks", [ECO], [idea("mdr_saf_privatization"), money(0.43)],
  "Privatización parcial", "Partial Privatisation",
  "Se venden participaciones de empresas públicas para pagar deuda y atraer socios.",
  "Stakes in state companies are sold to pay down debt and attract partners.", mutex=("E40A",), ai=aim(8, (2, "date > 2019.1.1")))
f("E41", [["E40A"]], 10, "SAF_saa", [ECO], [idea("mdr_saf_saa"), pp(11)],
  "La aerolínea nacional", "The National Airline",
  "South African Airways recibe garantías públicas aunque pierde dinero desde 2000.",
  "South African Airways receives public guarantees though it has lost money since 2000.", ai=20)
f("E42", [["E41"]], 10, "crm_airport", [ECO], [rmidea("mdr_saf_saa"), money(-0.37), build(GAU, "infrastructure")],
  "Rescate y reestructuración de SAA", "SAA Rescue and Restructuring",
  "El rescate de 2019 termina en liquidación voluntaria en 2020 y una aerolínea reducida.",
  "The 2019 rescue ends in business rescue in 2020 and a shrunken airline.", avail="date > 2019.12.1", ai=30)
f("E43", [["E40B"]], 10, "software_tech_park", [ECO], [build(GAU, "internet_station"), money(0.29)],
  "Fibra, 4G y telecomunicaciones", "Fibre, 4G and Telecoms",
  "Se abre el espectro, baja el costo de datos y las empresas privadas tienden fibra.",
  "Spectrum is opened, data costs fall and private firms lay fibre.", avail="date > 2009.1.1", ai=25)

# ---- convergence ----
f("E50", [["E9A", "E9B"]], 10, "economic_community", [ECO], [growth(), pp(23)],
  "Una economía de la mitad del continente", "Half the Continent's Economy",
  "Sudáfrica produce más de una cuarta parte del PIB del África subsahariana.",
  "South Africa produces more than a quarter of sub-Saharan GDP.", avail="date > 2013.1.1", ai=25)
f("E51", [["E32"], ["E33"]], 10, "export_economy", [ECO], [growth(), money(0.57)],
  "Reformas que empiezan a rendir", "Reforms Start to Pay Off",
  "Más energía privada, puertos más fluidos y trámites más cortos suben el crecimiento.",
  "More private power, smoother ports and shorter paperwork raise growth.", ai=30)
