# Pemex and energy branch: Cantarell, the oil dependence, the 2013 energy reform, Dos Bocas, CFE, renewables, Laguna Verde.
# Runs inside make_mexico.py.

# ---- spirits ----
idea_def("mdr_mex_pemex", "oil_profits", {"tax_gain_multiplier_modifier": 0.05, "productivity_growth_modifier": -0.002},
         "Renta petrolera de Pemex", "Pemex Oil Rent", "Casi un tercio del presupuesto federal sale del petróleo estatal.", "Almost a third of the federal budget comes from state oil.")
idea_def("mdr_mex_cantarell", "oil_profits", {"tax_gain_multiplier_modifier": 0.04},
         "Auge de Cantarell", "Cantarell Boom", "El gran campo marino de Campeche produce más de dos millones de barriles al día.", "The big offshore field off Campeche produces over two million barrels a day.")
idea_def("mdr_mex_cantarell_decline", "oil_profits", {"tax_gain_multiplier_modifier": -0.03, "stability_factor": -0.01},
         "Declive de Cantarell", "Cantarell Decline", "El campo cae más de 10% al año y nadie encontró otro igual.", "The field falls over 10% a year and nobody found another like it.")
idea_def("mdr_mex_pemex_union", "army_corruption", {"corruption_cost_factor": 0.05, "productivity_growth_modifier": -0.002},
         "El sindicato de Pemex", "The Pemex Union", "Un sindicato con cargos, contratos y plazas heredables.", "A union with posts, contracts and inheritable jobs.")
idea_def("mdr_mex_pemex_debt", "army_corruption", {"tax_gain_multiplier_modifier": -0.03},
         "La deuda de Pemex", "Pemex Debt", "La petrolera más endeudada del mundo, con más de cien mil millones de dólares.", "The most indebted oil company in the world, owing over a hundred billion dollars.")
idea_def("mdr_mex_energy_reform", "oil_profits", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.003, "receiving_investment_cost_modifier": -0.05},
         "Reforma energética de 2013", "The 2013 Energy Reform", "Rondas de licitación abiertas a petroleras extranjeras y un mercado eléctrico competitivo.", "Bidding rounds open to foreign oil companies and a competitive power market.")
idea_def("mdr_mex_energy_sovereignty", "oil_profits", {"political_power_gain": 0.04, "stability_factor": 0.02, "productivity_growth_modifier": -0.002},
         "Soberanía energética", "Energy Sovereignty", "Pemex y la CFE vuelven a ser el centro del sistema.", "Pemex and the CFE are the centre of the system again.")
idea_def("mdr_mex_huachicol", "cartels", {"tax_gain_multiplier_modifier": -0.02, "stability_factor": -0.02},
         "Huachicol", "Fuel Theft", "Las bandas perforan ductos y venden gasolina robada.", "Gangs tap pipelines and sell stolen gasoline.")
idea_def("mdr_mex_gasoline_import", "oil_profits", {"tax_gain_multiplier_modifier": -0.02},
         "Gasolina importada", "Imported Gasoline", "México exporta crudo e importa gasolina, porque sus refinerías son viejas.", "Mexico exports crude and imports gasoline, because its refineries are old.")
idea_def("mdr_mex_refining", "construct_factory", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.002},
         "Refinación propia", "Domestic Refining", "Dos Bocas y las seis refinerías producen casi toda la gasolina del país.", "Dos Bocas and the six refineries make nearly all the country's gasoline.")
idea_def("mdr_mex_deep_water", "oil_profits", {"tax_gain_multiplier_modifier": 0.03, "research_speed_factor": 0.02},
         "Aguas profundas", "Deep Water", "Plataformas en el Golfo, a 2.000 metros de profundidad.", "Platforms in the Gulf, at 2,000 metres' depth.")
idea_def("mdr_mex_shale", "oil_profits", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.002},
         "Lutitas de Burgos", "Burgos Shale", "El gas de lutitas del noreste, al lado de Eagle Ford.", "The shale gas of the northeast, next to Eagle Ford.")
idea_def("mdr_mex_gas_pipelines", "generic_oil", {"tax_gain_multiplier_modifier": 0.02, "productivity_growth_modifier": 0.002},
         "Gasoductos desde Texas", "Gas Pipelines from Texas", "Gas natural barato del norte alimenta las centrales eléctricas.", "Cheap natural gas from the north feeds the power plants.")
idea_def("mdr_mex_cfe", "solar_energy", {"productivity_growth_modifier": 0.002, "stability_factor": 0.01},
         "Fortalecimiento de la CFE", "A Stronger CFE", "La Comisión Federal de Electricidad vuelve a generar más de la mitad de la luz.", "The Federal Electricity Commission again generates over half the power.")
idea_def("mdr_mex_renewables", "solar_energy", {"productivity_growth_modifier": 0.003, "tax_gain_multiplier_modifier": 0.02},
         "Energías renovables", "Renewable Energy", "Parques eólicos en Oaxaca y solares en Sonora y Yucatán.", "Wind farms in Oaxaca and solar farms in Sonora and Yucatán.")
idea_def("mdr_mex_geothermal", "solar_energy", {"productivity_growth_modifier": 0.002},
         "Geotermia de Cerro Prieto", "Cerro Prieto Geothermal", "Una de las mayores plantas geotérmicas del mundo, en Baja California.", "One of the world's biggest geothermal plants, in Baja California.")
idea_def("mdr_mex_nuclear", "solar_energy", {"productivity_growth_modifier": 0.003, "stability_factor": 0.01},
         "Nucleoeléctrica de Laguna Verde", "Laguna Verde Nuclear", "Dos reactores y una promesa de más.", "Two reactors and a promise of more.")
idea_def("mdr_mex_hydro", "solar_energy", {"productivity_growth_modifier": 0.002},
         "Hidroeléctricas del Grijalva", "Grijalva Hydropower", "Presas en Chiapas dan el 10% de la electricidad del país.", "Chiapas dams give 10% of the country's power.")
idea_def("mdr_mex_blackouts", "generic_protest", {"stability_factor": -0.03, "productivity_growth_modifier": -0.003},
         "Apagones", "Blackouts", "La helada de 2021 y el calor de 2024 dejan sin luz a millones.", "The 2021 freeze and the 2024 heat leave millions without power.")
idea_def("mdr_mex_climate_law", "rainforest", {"stability_factor": 0.01, "tax_gain_multiplier_modifier": -0.01},
         "Ley General de Cambio Climático", "General Climate Change Law", "Metas de reducción de emisiones desde 2012.", "Emission cuts targets from 2012.")
idea_def("mdr_mex_fuel_subsidy", "generic_oil", {"stability_factor": 0.04, "tax_gain_multiplier_modifier": -0.03},
         "Subsidio a la gasolina", "Gasoline Subsidy", "El Estado absorbe el aumento del precio para que el litro no suba.", "The state absorbs the rise so that the litre does not go up.")
idea_def("mdr_mex_gasolinazo", "generic_protest", {"stability_factor": -0.04},
         "El gasolinazo", "The Gasolinazo", "Enero de 2017: el litro sube 20% y estallan protestas y saqueos.", "January 2017: the litre jumps 20% and protests and looting erupt.")
idea_def("mdr_mex_lithium_batteries", "generic_exploit_mines_edit", {"research_speed_factor": 0.02, "productivity_growth_modifier": 0.002},
         "Baterías y autos eléctricos", "Batteries and Electric Cars", "Tesla, BYD y Ford producen o evalúan producir en México.", "Tesla, BYD and Ford produce or consider producing in Mexico.")

# ---- Pemex ----
f("O1", [], 5, "Efficient_Oil_Production_Focus_Icon_V2", [ECO, RSC], [idea("mdr_mex_pemex"), res(VER, "oil", 3)],
  "Pemex y la renta petrolera", "Pemex and the Oil Rent", "Desde 1938 el petróleo es de la nación. Pemex paga casi un tercio del presupuesto federal.",
  "Since 1938 oil belongs to the nation. Pemex pays almost a third of the federal budget.", ai=40)
f("O2", [["O1"]], 10, "Imperial_oil", [ECO, RSC], [idea("mdr_mex_cantarell"), res(YUC, "oil", 5)],
  "El auge de Cantarell", "The Cantarell Boom", "Un campo marino frente a Campeche da más de la mitad del crudo del país.",
  "An offshore field off Campeche yields over half the country's crude.", ai=40)
f("O3", [["O2"]], 10, "BRA_corruption_in_petrobras", [ECO, COR], [idea("mdr_mex_pemex_union"), corr_up()],
  "Pemexgate y el sindicato", "Pemexgate and the Union", "Fondos de Pemex desviados a la campaña de 2000 y un sindicato que nadie se atreve a tocar.",
  "Pemex funds diverted to the 2000 campaign and a union nobody dares touch.", avail="date > 2002.1.1", ai=30)
f("O4", [["O2"]], 10, "focus_generic_industry_investment", [ECO, RSC], [money(0.07), res(YUC, "oil", 2)],
  "Pidiregas: inversión financiada", "Pidiregas: Financed Investment", "Pemex contrata deuda para perforar y la deja fuera del balance del gobierno.",
  "Pemex borrows to drill and keeps the debt off the government's balance sheet.", avail="date > 2000.6.1", ai=30)
f("O5", [["O3"]], 10, "economic_machina_tools_factory", [ECO], [tidea("mdr_mex_cantarell_decline", 3650), money(-0.05)],
  "Cantarell se agota", "Cantarell Runs Dry", "Desde 2005 el campo declina más de 10% anual y la producción cae.",
  "From 2005 the field declines over 10% a year and output falls.", avail="date > 2005.1.1", ai=40)
f("O6", [["O5"]], 10, "focus_generic_arms_trade", [ECO], [idea("mdr_mex_pemex_debt")],
  "La deuda de Pemex", "Pemex Debt", "Con precios altos y mal manejo, Pemex pierde dinero. Su deuda sube sin parar.",
  "With high prices and poor management, Pemex loses money. Its debt keeps climbing.", avail="date > 2010.1.1", ai=25)
f("O7", [["O4"]], 10, "modern_refinery_industry", [ECO, IND], [build(VER, "synthetic_refinery")],
  "Nueva refinería en Tula", "A New Refinery at Tula", "La coquizadora de Tula intenta procesar crudo pesado.",
  "Tula's coker tries to process heavy crude.", avail="date > 2006.1.1", ai=25)
f("O8", [["O6", "O5"]], 10, "Drenthe_Oil", [ECO, RSC], [idea("mdr_mex_deep_water"), res(VER, "oil", 3)],
  "Aguas profundas", "Deep Water", "Plataformas en el Golfo de México, lejos de la costa.",
  "Platforms in the Gulf of Mexico, far from shore.", avail="date > 2008.1.1", ai=30)
f("O9", [["O8"]], 10, "focus_generic_commission", [ECO, COR], [corr_down(), money(0.05)],
  "Reforma de Pemex de 2008", "The 2008 Pemex Reform", "Un consejo con consejeros externos y contratos por desempeño.",
  "A board with outside directors and performance-based contracts.", avail="date > 2008.9.1", ai=30)

# ---- 2013 reform, markets ----
f("O10", [["O9"], ["P16"]], 15, "MEX_Investments_in_the_gulf", [ECO, POL], [ev(11, 3), idea("mdr_mex_energy_reform"), opin("USA", "mdr_mex_rel_15")],
  "Reforma energética de 2013", "The 2013 Energy Reform", "Termina el monopolio de Pemex: licitaciones abiertas a privados y mercado eléctrico competitivo.",
  "Pemex's monopoly ends: bids open to private firms and a competitive power market.", avail="date > 2013.12.1", ai=50)
f("O11", [["O10"]], 10, "Great_northern_railway", [ECO, RSC], [res(VER, "oil", 4), money(0.09)],
  "Ronda Uno", "Round One", "Las primeras licitaciones en aguas someras y terrestres.",
  "The first tenders in shallow waters and onshore.", avail="date > 2014.7.1", ai=50)
f("O12", [["O11"]], 10, "Efficient_Oil_Production_Focus_Icon_V2", [ECO, RSC], [res(VER, "oil", 3), res(YUC, "oil", 3), money(0.09)],
  "Contratos con Eni, Shell y Total", "Contracts with Eni, Shell and Total", "Los campos de Zama, Trion y Amoca se adjudican a empresas extranjeras.",
  "The Zama, Trion and Amoca fields are awarded to foreign firms.", avail="date > 2015.12.1", ai=40)
f("O13", [["O10"]], 10, "focus_generic_electrification", [ECO, IND], [idea("mdr_mex_gas_pipelines"), build(NLE, "renewable_energy_infra")],
  "Gasoductos desde Texas", "Gas Pipelines from Texas", "La red de ductos trae gas barato de Estados Unidos.",
  "The pipeline network brings cheap gas from the United States.", avail="date > 2014.1.1", ai=40)
f("O14", [["O10"]], 10, "windmills", [ECO, ENV], [idea("mdr_mex_renewables"), build(GRO, "renewable_energy_infra")],
  "Subastas de energía renovable", "Renewable Energy Auctions", "Las subastas de 2015 a 2017 dan precios récord bajos para eólica y solar.",
  "The 2015 to 2017 auctions yield record-low prices for wind and solar.", avail="date > 2015.3.1", ai=40)
f("O15", [["O14"]], 10, "generic_solar", [ECO, ENV], [build(SON, "renewable_energy_infra", 2), money(0.05)],
  "Solar en Sonora y Yucatán", "Solar in Sonora and Yucatán", "Plantas fotovoltaicas en el desierto y en el sureste.",
  "Photovoltaic plants in the desert and in the southeast.", ai=35)
f("O16", [["O12"]], 10, "focus_generic_improve_roads", [ECO], [res(VER, "oil", 3), build(VER, "infrastructure")],
  "Campos del Golfo: Zama", "Gulf Fields: Zama", "Un descubrimiento de más de 800 millones de barriles frente a Tabasco.",
  "A discovery of over 800 million barrels off Tabasco.", avail="date > 2017.7.1", ai=30)
f("O17", [["O13"]], 10, "Coal_Power_Plant", [ECO], [build(NLE, "infrastructure"), money(0.05)],
  "Ciclo combinado en el norte", "Combined Cycle in the North", "Centrales de gas de ciclo combinado, más eficientes que el combustóleo.",
  "Combined-cycle gas plants, more efficient than fuel oil.", ai=30)
f("O18", [["O12"]], 10, "focus_generic_hydroelectric_energy", [ECO, ENV], [idea("mdr_mex_hydro"), build(CHP, "infrastructure")],
  "Presas del Grijalva", "Grijalva Dams", "Malpaso y Chicoasén dan electricidad barata al sur y centro del país.",
  "Malpaso and Chicoasén give cheap power to the south and centre.", ai=25)
f("O19", [["O10"]], 10, "MEX_Scientific_investment", [ECO, RES], [pp(19), idea("mdr_mex_climate_law")],
  "Ley de Cambio Climático", "Climate Change Law", "Meta de reducir emisiones 30% para 2020 y 50% para 2050.",
  "A goal of cutting emissions 30% by 2020 and 50% by 2050.", avail="date > 2012.6.1", ai=30)
f("O20", [["O1"]], 10, "money", [ECO, STA], [idea("mdr_mex_fuel_subsidy"), stab(0.03)],
  "Subsidio a los combustibles", "Fuel Subsidies", "El gobierno fija el precio de la gasolina y paga la diferencia.",
  "The government fixes the gasoline price and pays the difference.", ai=35)
f("O21", [["O20"]], 10, "general_strike", [ECO, STA], [tidea("mdr_mex_gasolinazo", 365), stab(-0.04)],
  "El gasolinazo de 2017", "The 2017 Gasolinazo", "La liberalización del precio sube la gasolina 20% de un día para otro: protestas y saqueos.",
  "Price liberalisation raises gasoline 20% overnight: protests and looting.", avail="date > 2016.12.1", ai=35)
f("O22", [["O21"]], 10, "MEX_Reform_police_training", [ECO, INT], [idea("mdr_mex_huachicol"), stab(-0.02)],
  "El huachicol", "Fuel Theft", "Las bandas del Bajío y Puebla roban combustible de los ductos: miles de tomas clandestinas.",
  "Gangs in the Bajío and Puebla steal fuel from pipelines: thousands of illegal taps.", avail="date > 2017.1.1", ai=35)
f("O23", [["O22"]], 10, "MEX_Erradicate_the_cartels", [ECO, INT], [cartel(-4, -2), money(0.05), stab(0.02)],
  "Plan contra el huachicol", "Plan Against Fuel Theft", "Cierre de ductos, patrullas militares y camiones cisterna en vez de ductos.",
  "Pipeline closures, military patrols and tanker trucks instead of pipelines.", avail="date > 2018.12.1", ai=35)

# ---- state-led alternative (Fourth Transformation) ----
f("O24", [["P33B"]], 10, "MEX_Expell_western_influence", [ECO, POL], [idea("mdr_mex_energy_sovereignty"), pp(37)],
  "Soberanía energética", "Energy Sovereignty", "Se suspenden las rondas y se vuelve al papel central de Pemex y la CFE.",
  "Bidding rounds are suspended and Pemex and the CFE regain a central role.", avail="date > 2018.12.1", ai=aim(35, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("O25", [["O24"]], 10, "construct_factory", [ECO, IND], [idea("mdr_mex_refining"), build(CHP, "synthetic_refinery")],
  "Refinería de Dos Bocas", "Dos Bocas Refinery", "Una refinería nueva en Paraíso, Tabasco, para dejar de importar gasolina.",
  "A new refinery at Paraíso, Tabasco, to stop importing gasoline.", avail="date > 2019.6.1", ai=aim(35, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("O26", [["O25"]], 10, "modern_refinery_industry", [ECO, IND], [build(VER, "synthetic_refinery"), money(-0.05)],
  "Compra de Deer Park", "Purchase of Deer Park", "Pemex compra el 100% de la refinería de Texas a Shell en 2022.",
  "Pemex buys 100% of the Texas refinery from Shell in 2022.", avail="date > 2022.1.1", ai=aim(30, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("O27", [["O24"]], 10, "solar_bill", [ECO], [idea("mdr_mex_cfe"), pp(23)],
  "Reforma eléctrica y la CFE", "Electricity Reform and the CFE", "La ley de 2021 da prioridad a las plantas de la CFE sobre las privadas.",
  "The 2021 law gives CFE plants priority over private ones.", avail="date > 2021.3.1", ai=aim(35, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("O28", [["O27"]], 10, "Generic_Public_Works", [ECO, EXP], [money(-0.07), build(CDMX, "infrastructure")],
  "Rescate financiero de Pemex", "Pemex Financial Rescue", "Capitalizaciones y deuda del gobierno para mantener a la petrolera a flote.",
  "Capital injections and government debt to keep the oil company afloat.", avail="date > 2019.1.1", ai=aim(35, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
f("O29", [["O27"]], 10, "generic_solar", [ECO, ENV], [build(SON, "renewable_energy_infra"), pp(13)],
  "Plan Sonora de energía limpia", "Sonora Clean Energy Plan", "Una planta solar de 1.000 megavatios en Puerto Peñasco.",
  "A 1,000-megawatt solar plant at Puerto Peñasco.", avail="date > 2019.1.1", ai=30)
f("O30", [["O27"]], 10, "uranium_production", [ECO, RES], [idea("mdr_mex_nuclear"), build(VER, "nuclear_reactor")],
  "Laguna Verde y la energía nuclear", "Laguna Verde and Nuclear Power", "Los dos reactores de Veracruz reciben extensión de vida; se evalúa un tercero.",
  "Veracruz's two reactors receive life extensions; a third is considered.", avail="date > 2019.1.1", ai=25)

# ---- other energy ----
f("O31", [["O1"]], 10, "windmills", [ECO, ENV], [build(GRO, "renewable_energy_infra"), money(0.05)],
  "El viento de Tehuantepec", "The Tehuantepec Wind", "Oaxaca tiene algunos de los mejores vientos de América.",
  "Oaxaca has some of the best winds in the Americas.", avail="date > 2006.1.1", ai=35)
f("O32", [["O31"]], 10, "focus_generic_hydroelectric_energy", [ECO, ENV], [idea("mdr_mex_geothermal"), build(BAJA, "renewable_energy_infra")],
  "Geotermia de Cerro Prieto", "Cerro Prieto Geothermal", "Una de las mayores plantas geotérmicas del mundo.",
  "One of the world's biggest geothermal plants.", ai=25)
f("O33", [["O32"]], 10, "economic_water_supply", [ECO, ENV], [money(0.05), stab(0.02)],
  "Plantas desaladoras", "Desalination Plants", "Agua de mar para Baja California y Sonora.",
  "Seawater for Baja California and Sonora.", avail="date > 2010.1.1", ai=25)
f("O34", [["O31"]], 10, "economic_it", [ECO, ENV], [idea("mdr_mex_lithium_batteries"), pp(11)],
  "Baterías y autos eléctricos", "Batteries and Electric Cars", "Fábricas de baterías para el mercado norteamericano.",
  "Battery factories for the North American market.", avail="date > 2020.1.1", ai=30)
f("O35", [["O13", "O14"]], 10, "economic_community", [ECO, ENV], [growth(), stab(0.02)],
  "Red eléctrica nacional", "National Power Grid", "Líneas de transmisión para sacar la luz del sur y del desierto.",
  "Transmission lines to carry power from the south and the desert.", ai=30)
f("O36", [["O35"]], 10, "focus_generic_commission", [ECO, ENV], [tidea("mdr_mex_blackouts", 365), stab(-0.03)],
  "Apagones de 2021 y 2024", "Blackouts of 2021 and 2024", "Heladas en Texas y olas de calor dejan a millones sin luz.",
  "Freezes in Texas and heat waves leave millions without power.", avail="date > 2021.2.1", ai=30)
f("O37", [["O36"]], 10, "focus_generic_industry_investment", [ECO], [build(NLE, "renewable_energy_infra"), money(-0.05), stab(0.03)],
  "Inversión urgente en la red", "Urgent Grid Investment", "Plan para sumar generación y almacenamiento antes del siguiente verano.",
  "A plan to add generation and storage before next summer.", ai=40)
f("O38", [["O10"]], 10, "refineries_abroad", [ECO, DIP], [opin("USA", "mdr_mex_rel_15"), money(0.07)],
  "Exportación de crudo Maya", "Maya Crude Exports", "México vende crudo pesado a Estados Unidos y compra productos refinados.",
  "Mexico sells heavy crude to the United States and buys refined products.", ai=30)
f("O39", [["O38"]], 10, "focus_generic_arms_trade", [ECO, DIP], [money(0.05), opin("JAP", "mdr_mex_rel_15")],
  "Venta de crudo a Asia", "Crude Sales to Asia", "Cargamentos hacia India, Corea y España.",
  "Cargoes heading to India, Korea and Spain.", ai=25)
f("O40", [["O4"]], 10, "modern_refinery_industry", [ECO, IND], [idea("mdr_mex_gasoline_import"), money(-0.05)],
  "Importar gasolina de Texas", "Importing Gasoline from Texas", "Pemex exporta crudo y trae gasolina por barco y por ducto.",
  "Pemex exports crude and brings gasoline by ship and pipeline.", avail="date > 2008.1.1", ai=25)
f("O41", [["O13"]], 10, "focus_generic_industral_devlopment_bucket", [ECO, RSC], [idea("mdr_mex_shale"), res(NLE, "oil", 3)],
  "Lutitas de Burgos", "Burgos Shale", "Perforar en la cuenca de Tamaulipas con técnicas de fracturación hidráulica.",
  "Drill in the Tamaulipas basin with hydraulic fracturing techniques.", avail="date > 2012.1.1", ai=25)
f("O42", [["O41"]], 10, "construct_factory", [ECO, IND], [build(NLE, "industrial_complex"), money(0.05)],
  "Petroquímica del Golfo", "Gulf Petrochemicals", "Etileno, polietileno y fertilizantes a partir del gas barato.",
  "Ethylene, polyethylene and fertilisers from cheap gas.", ai=25)
f("O43", [["O19"]], 10, "BRA_reforest_amazon", [ECO, ENV], [stab(0.02), pp(13)],
  "Acuerdo de París y metas 2030", "Paris Agreement and 2030 Goals", "México ratifica el acuerdo de París en 2016.",
  "Mexico ratifies the Paris Agreement in 2016.", avail="date > 2016.1.1", ai=25)
f("O44", [["O43"]], 10, "water_conservation", [ECO, ENV], [money(0.05), stab(0.02)],
  "Bonos verdes y certificados limpios", "Green Bonds and Clean Certificates", "Pemex y el gobierno emiten deuda para obras con impacto ambiental positivo.",
  "Pemex and the government issue debt for works with positive environmental impact.", avail="date > 2020.1.1", ai=25)
f("O45", [["O25", "O26"]], 15, "MEX_Industrialize_the_north", [ECO, IND], [growth(), res(CHP, "oil", 3)],
  "Autosuficiencia en combustibles", "Fuel Self-Sufficiency", "Seis refinerías, coquizadoras y la de Dos Bocas: México deja de importar gasolina.",
  "Six refineries, cokers and Dos Bocas: Mexico stops importing gasoline.", avail="date > 2023.1.1", ai=aim(30, (0.1, "NOT = { has_idea = mdr_mex_fourth_transformation }")))
