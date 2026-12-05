# Economy branch, part 2: mining laws and disputes, coal, critical minerals, finance, industry.
idea_def("mdr_mon_windfall_tax", "foreign_capital", {"tax_gain_multiplier_modifier": 0.05, "receiving_investment_cost_modifier": 0.05},
         "Impuesto a las ganancias extraordinarias", "Windfall Profits Tax", "El Estado se queda con una parte grande de las ganancias del cobre y el oro, y los inversores dudan.",
         "The state keeps a large share of copper and gold profits, and investors hesitate.")
idea_def("mdr_mon_local_content", "economic_motivated_mining", {"productivity_growth_modifier": 0.004, "receiving_investment_cost_modifier": 0.03},
         "Contenido local", "Local Content", "Las mineras compran a proveedores mongoles.", "The mining firms buy from Mongolian suppliers.")
idea_def("mdr_mon_chinggis_bond", "imf", {"tax_gain_multiplier_modifier": 0.04, "stability_factor": 0.02},
         "Bonos Chinggis", "Chinggis Bonds", "Mongolia sale a los mercados internacionales con deuda en dólares.", "Mongolia goes to the international markets with dollar debt.")
idea_def("mdr_mon_fiscal_rule", "well_balanced", {"stability_factor": 0.03, "political_power_factor": 0.03},
         "Regla fiscal", "Fiscal Rule", "El déficit tiene un techo escrito en la ley.", "The deficit has a ceiling written into law.")
idea_def("mdr_mon_cashmere_brand", "CHI_new_culture_movement", {"productivity_growth_modifier": 0.003, "tax_gain_multiplier_modifier": 0.03},
         "Marca de cachemira mongola", "Mongolian Cashmere Brand", "Hilado y prendas con sello propio en lugar de lana cruda.", "Yarn and garments with our own label instead of raw wool.")

# ---- mining laws and the Oyu Tolgoi dispute ----
f("E23", [["E2"]], 10, "focus_generic_mineral_prospecting", [ECO, POL], [idea("mdr_mon_windfall_tax"), money(0.11)],
  "Impuesto a las ganancias extraordinarias", "Windfall Profits Tax", "La ley de 2006 grava el precio del cobre y el oro por encima de un umbral.",
  "The 2006 law taxes copper and gold prices above a threshold.", avail="date > 2006.1.1")
f("E24", [["E23"]], 10, "economic_nationalisation", [ECO, POL], [money(-0.07), party(P_NAT, 0.05)],
  "Ley de yacimientos estratégicos", "Strategic Deposits Law", "El Estado puede quedarse con hasta el 34% de un yacimiento grande.",
  "The state may take up to 34% of a large deposit.", avail="date > 2011.6.1")
f("E25", [["E24"]], 10, "focus_generic_financial_agreement", [ECO], [money(0.13), tidea("mdr_mon_open_mining", 1095)],
  "Ley de inversión de 2013", "Investment Law of 2013", "Se suaviza la ley de yacimientos para que vuelva el capital extranjero.",
  "The deposits law is softened so foreign capital returns.", avail="date > 2013.1.1")
f("E54A", [["E6A"]], 10, "focus_generic_conference", [ECO, DIP], [money(0.19), opin("ENG", "mdr_mon_rel_15")],
  "Acuerdo con Rio Tinto de 2015", "The 2015 Deal with Rio Tinto", "La disputa por costos y gobernanza se arregla con una negociación.",
  "The dispute over costs and governance is settled by negotiation.", mutex=("E54B",), avail="date > 2013.6.1", ai=aim(20, (1.5, "has_government = democratic")))
f("E55", [["E54A"]], 10, "economic_roads_new", [ECO], [money(0.23), growth()],
  "La mina subterránea de Oyu Tolgoi", "The Oyu Tolgoi Underground Mine", "El financiamiento de 4.400 millones de dólares abre el túnel bajo el tajo.",
  "A 4.4-billion-dollar financing opens the tunnel under the open pit.", avail="date > 2015.1.1")
f("E54B", [["E6A"]], 10, "focus_generic_court", [ECO, POL], [pp(31), party(P_NAT, 0.07)],
  "Arbitraje en Londres", "Arbitration in London", "El gobierno lleva la disputa a un tribunal internacional.",
  "The government takes the dispute to an international tribunal.", mutex=("E54A",), avail="date > 2013.6.1", ai=aim(6, (2, "has_government = communism")))
f("E56", [["E54B"]], 10, "economic_hard_glass_factory", [ECO], [money(0.11), stab(-0.02)],
  "Renegociar el contrato", "Renegotiating the Contract", "Un contrato nuevo con más participación estatal, pero con socios menos cómodos.",
  "A new contract with a bigger state share, but with less comfortable partners.")
f("E29", [["E2"]], 10, "construct_factory", [ECO, IND], [build(E, "industrial_complex"), growth()],
  "La concentradora de Oyu Tolgoi", "The Oyu Tolgoi Concentrator", "La planta que convierte la roca en concentrado de cobre empieza a producir.",
  "The plant that turns rock into copper concentrate starts production.", avail="date > 2011.6.1")
f("E30", [["E29"]], 10, "construction_engineering", [ECO], [money(0.17), pp(19)],
  "Fase subterránea", "The Underground Phase", "Cuatro décadas más de cobre bajo el Gobi.", "Four more decades of copper under the Gobi.", avail="date > 2015.1.1")

# ---- Erdenet, coal, smelting ----
f("E28", [["E3"]], 10, "economic_machina_tools_factory", [ECO, IND], [build(E, "industrial_complex"), money(0.05)],
  "Molibdeno en Erdenet", "Molybdenum at Erdenet", "Además del cobre, el yacimiento da molibdeno para aceros especiales.",
  "Besides copper, the deposit yields molybdenum for special steels.")
f("E26", [["E4"]], 10, "coal_mining_2", [ECO, RSC], [money(0.11), "add_resource = { type = oil amount = 3 state = 596 }"],
  "Carbón para China", "Coal for China", "Camiones y trenes cargados de carbón térmico y coquizable hacia la frontera.",
  "Trucks and trains loaded with thermal and coking coal toward the border.")
f("E27", [["E26"]], 10, "focus_generic_industry_investment", [ECO], [money(0.17), pp(17)],
  "El consorcio de Tavan Tolgoi", "The Tavan Tolgoi Consortium", "Un concurso internacional para explotar uno de los mayores yacimientos de carbón.",
  "An international tender to mine one of the largest coal deposits.", avail="date > 2008.1.1")
f("E57", [["E27"]], 10, "economic_hard_glass_factory", [ECO, IND], [build(E, "industrial_complex"), growth()],
  "Coquería y acería", "Coking Plant and Steelworks", "El carbón se procesa aquí en vez de salir crudo.", "The coal is processed here instead of leaving raw.")
f("E46", [["E13"]], 10, "focus_generic_steel_mill", [ECO, IND], [build(E, "industrial_complex"), "add_resource = { type = steel amount = 2 state = 596 }"],
  "Siderurgia nacional", "National Steelworks", "Un horno propio para el hierro de Darkhan.", "A furnace of our own for Darkhan's iron.")
f("E47", [["E46"]], 10, "focus_generic_arms_trade", [ECO, MIL], [build(E, "arms_factory"), pp(13)],
  "Industria militar de uso doble", "Dual-Use Defence Industry", "Talleres que fabrican tanto tractores como piezas de repuesto para el ejército.",
  "Workshops that make both tractors and spare parts for the army.")
f("E48", [["E19"]], 10, "focus_generic_industral_devlopment_bucket", [ECO, IND], [build(E, "industrial_complex", 2), growth()],
  "Parque industrial de Ulán Bator", "Ulaanbaatar Industrial Park", "Fábricas de alimentos y textiles en las afueras de la capital.",
  "Food and textile plants on the outskirts of the capital.")

# ---- critical minerals ----
f("E32", [["E16"]], 10, "economic_sciencer", [ECO, RSC], [build(W, "mdr_rare_earth_complex"), money(0.05)],
  "Segundo yacimiento de tierras raras", "A Second Rare Earth Deposit", "Mongolia occidental también guarda elementos raros.",
  "Western Mongolia also holds rare elements.")
f("E33", [["E15"]], 10, "uranium_processing", [ECO, RSC], [build(E, "mdr_uranium_mine"), money(0.05)],
  "Una segunda mina de uranio", "A Second Uranium Mine", "El mercado mundial vuelve a pagar por el óxido de uranio.", "The world market is paying for uranium oxide again.")
f("E34", [["E14"], ["E16"]], 10, "focus_generic_resource_extraction", [ECO, FOR], [opin("JAP", "mdr_mon_rel_15"), opin("KOR", "mdr_mon_rel_15"), money(0.09)],
  "Minerales críticos para Japón y Corea", "Critical Minerals for Japan and Korea", "Contratos de largo plazo con compradores que no son vecinos.",
  "Long-term contracts with buyers who are not neighbours.")
f("E35", [["E22"]], 10, "economic_community", [ECO, FOR], [build(E, "industrial_complex"), build(W, "infrastructure"), growth()],
  "Zonas francas fronterizas", "Border Free Zones", "Altanbulag y Zamyn-Üüd para comerciar con Rusia y China.", "Altanbulag and Zamyn-Üüd for trade with Russia and China.")

# ---- local content and value chain ----
f("E59", [["E6B"]], 10, "focus_generic_industrialists", [ECO], [idea("mdr_mon_local_content")],
  "Contenido local", "Local Content", "Las mineras tienen que comprar a proveedores mongoles.", "Mining firms must buy from Mongolian suppliers.")
f("E60", [["E59"]], 10, "modern_refinery_industry", [ECO, IND], [build(E, "industrial_complex"), growth()],
  "Cobre refinado, no concentrado", "Refined Copper, Not Concentrate", "Una refinería propia para vender un producto más caro.",
  "A refinery of our own, to sell a more valuable product.")
f("E43", [["E17"]], 10, "economic_silk_factory", [ECO], [idea("mdr_mon_cashmere_brand")],
  "Marca Gobi", "Gobi Brand", "Hilado y prendas con sello propio en lugar de lana cruda.", "Yarn and garments with our own label instead of raw wool.")
f("E44", [["E43"]], 10, "focus_generic_mass_production", [ECO], [build(E, "industrial_complex"), money(0.07)],
  "Textiles para exportar", "Textiles for Export", "Cuotas y preferencias comerciales para ropa mongola.", "Quotas and trade preferences for Mongolian clothing.")

# ---- finance ----
f("E37", [["E8"]], 10, "focus_generic_monetary_union", [ECO], [idea("mdr_mon_chinggis_bond"), money(0.35)],
  "Bonos Chinggis", "Chinggis Bonds", "Los primeros bonos soberanos, en 2012, con un rendimiento de 4,1%.", "The first sovereign bonds, in 2012, at a 4.1% yield.", avail="date > 2012.1.1")
f("E38", [["E37"]], 10, "economic_banks", [ECO], [money(0.17), pp(-11)],
  "Bonos en yuanes y yenes", "Yuan and Yen Bonds", "Deuda en monedas de los compradores de nuestros minerales.", "Debt in the currencies of the buyers of our minerals.", avail="date > 2013.1.1")
f("E39", [["E21"]], 10, "focus_generic_reduce_unneccessary_expenditure", [ECO, EXP], [idea("mdr_mon_fiscal_rule"), corr_down()],
  "Ley de estabilidad fiscal", "Fiscal Stability Law", "Un techo para el déficit y un ahorro para los años flacos.", "A ceiling on the deficit and savings for the lean years.")
f("E40", [["E39"]], 10, "economic_banks", [ECO], [growth(), stab(0.02)],
  "Reforma bancaria", "Banking Reform", "Menos bancos y más capital, después de las crisis de 2008 y 2016.", "Fewer banks and more capital, after the crises of 2008 and 2016.", avail="date > 2010.1.1")
f("E63", [["E11"]], 10, "focus_generic_welfare", [ECO, EXP], [stab(0.05), money(-0.09)],
  "Pagos directos a ciudadanos", "Direct Payments to Citizens", "Cada ciudadano recibe un cheque con la renta minera.", "Every citizen receives a cheque from mining rents.")
f("E62", [["E12"]], 10, "economic_prosperity", [ECO], [growth(), money(0.07)],
  "Inversión del Fondo en el exterior", "Foreign Fund Investments", "Parte del ahorro compra activos fuera del país.", "Part of the savings buys assets abroad.")
f("E65", [["E20"]], 10, "focus_generic_improve_the_administration", [ECO, EXP], [corr_down(), stab(0.02)],
  "Recortes bajo el programa del FMI", "IMF Programme Cuts", "Menos subsidios y empleo público.", "Fewer subsidies and less public employment.")
f("E66", [["E40"], ["E62"]], 10, "economic_prosperity2", [ECO], [growth(), idea("mdr_mon_stable_togrog")],
  "Moneda e inflación en orden", "Currency and Inflation in Order", "El tugrik deja de ser una apuesta contra el cobre.", "The togrog stops being a bet against copper.")
