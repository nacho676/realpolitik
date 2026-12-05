# Agriculture and climate branch: rice, coffee, aquaculture, the Mekong Delta, sea level, typhoons, adaptation.
# Ties into the food system (mdr_food_*), cropland, fishing (mdr_fishing_food), climate and disaster resilience.

idea_def("mdr_vnm_rice_security", "agricultural_investments_idea", {"stability_factor": 0.02, "monthly_population": 0.01},
         "Seguridad del arroz", "Rice Security", "Tres millones de hectáreas de arroz quedan protegidas de la urbanización.", "Three million hectares of rice land are protected from urbanisation.")
idea_def("mdr_vnm_rice_export_ban", "generic_trade", {"tax_gain_multiplier_modifier": -0.02, "stability_factor": 0.02},
         "Veda de exportación de arroz", "Rice Export Ban", "En 2008 se frena la salida de arroz para evitar hambre y precios altos.", "In 2008 rice shipments are curbed to avoid hunger and high prices.")
idea_def("mdr_vnm_rice_brand", "farmers", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.002},
         "Arroz de calidad", "Premium Rice", "El arroz fragante ST25 y las variedades de calidad ganan precio.", "Fragrant ST25 and other quality varieties fetch a higher price.")
idea_def("mdr_vnm_coffee_belt", "ETH_coffee_exports", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.01},
         "Cinturón del café", "Coffee Belt", "El segundo exportador de café del mundo, casi todo robusta.", "The world's second coffee exporter, almost all of it robusta.")
idea_def("mdr_vnm_coffee_brand", "generic_trade", {"tax_gain_multiplier_modifier": 0.02, "productivity_growth_modifier": 0.002},
         "Café con marca propia", "Coffee with Our Own Brand", "Café instantáneo y cadenas locales en vez de grano verde.", "Instant coffee and local chains instead of green beans.")
idea_def("mdr_vnm_rubber_pepper", "economic_motivated_mining", {"tax_gain_multiplier_modifier": 0.02},
         "Caucho, pimienta y anacardo", "Rubber, Pepper and Cashew", "Vietnam es líder mundial de pimienta y anacardo.", "Vietnam leads the world in pepper and cashew.")
idea_def("mdr_vnm_aquaculture", "agriculture", {"mdr_fishing_food": 120, "tax_gain_multiplier_modifier": 0.02},
         "Acuicultura del delta", "Delta Aquaculture", "Pangasius y camarón de criadero en Can Tho y Ca Mau.", "Farmed pangasius and shrimp in Can Tho and Ca Mau.")
idea_def("mdr_vnm_sustainable_aqua", "agricultural_investments_idea", {"mdr_fishing_food": 70, "mdr_pollution_factor": -0.01},
         "Acuicultura certificada", "Certified Aquaculture", "Criaderos con menos antibióticos y más trazabilidad.", "Hatcheries with fewer antibiotics and more traceability.")
idea_def("mdr_vnm_saltwater", "famine", {"stability_factor": -0.03, "productivity_growth_modifier": -0.003},
         "Intrusión salina", "Saltwater Intrusion", "La sequía de 2015-2016 hace entrar el mar 90 km por el delta.", "The 2015-2016 drought sends the sea 90 km up the delta.")
idea_def("mdr_vnm_delta_dikes", "generic_infrastructure", {"mdr_disaster_resilience": 0.07, "stability_factor": 0.01},
         "Diques y compuertas del delta", "Delta Dikes and Sluices", "Compuertas contra la sal y diques contra la marea.", "Sluices against salt and dikes against the tide.")
idea_def("mdr_vnm_live_with_water", "decentralization_government_idea", {"mdr_disaster_resilience": 0.09, "productivity_growth_modifier": 0.003},
         "Convivir con el agua", "Living with Water", "La Resolución 120 cambia el arroz por camarón, frutas y casas sobre pilotes.", "Resolution 120 swaps rice for shrimp, fruit and houses on stilts.")
idea_def("mdr_vnm_mekong_commission", "democracy", {"stability_factor": 0.01, "political_power_gain": 0.02},
         "Comisión del Mekong", "Mekong River Commission", "Un foro con Laos, Tailandia y Camboya para repartir el agua.", "A forum with Laos, Thailand and Cambodia to share the water.")
idea_def("mdr_vnm_mangroves", "AST_green_islands_green", {"mdr_pollution_factor": -0.02, "mdr_disaster_resilience": 0.04},
         "Manglares", "Mangroves", "Los manglares frenan las olas y limpian el agua.", "Mangroves slow the waves and clean the water.")
idea_def("mdr_vnm_early_warning", "electric_grid", {"mdr_disaster_resilience": 0.06, "stability_factor": 0.01},
         "Alerta de tifones", "Typhoon Warning", "Refugios, radares y alertas por teléfono en la costa central.", "Shelters, radars and phone alerts on the central coast.")
idea_def("mdr_vnm_net_zero", "solar_energy", {"mdr_pollution_factor": -0.03, "receiving_investment_cost_modifier": -0.03},
         "Cero neto 2050", "Net Zero 2050", "El compromiso de la COP26 abre financiación verde.", "The COP26 pledge opens green finance.")
idea_def("mdr_vnm_land_law", "small_medium_business_owners", {"stability_factor": 0.02, "productivity_growth_modifier": 0.002},
         "Ley de tierras", "Land Law", "Los campesinos reciben títulos de uso por 50 años.", "Farmers receive 50-year use titles.")
idea_def("mdr_vnm_farm_coops", "gre_agricultural_communes", {"stability_factor": 0.02, "productivity_growth_modifier": 0.002},
         "Cooperativas agrícolas", "Farm Cooperatives", "Las cooperativas negocian mejor semillas, crédito y venta.", "Cooperatives bargain better on seed, credit and sales.")
idea_def("mdr_vnm_mechanised_farms", "agricultural_investments_idea", {"productivity_growth_modifier": 0.003, "mdr_food_storage_factor": 0.04},
         "Mecanización", "Mechanisation", "Cosechadoras y secadores reducen las pérdidas.", "Harvesters and dryers cut losses.")
idea_def("mdr_vnm_grain_reserve", "generic_stockpile_preparation", {"mdr_food_storage_factor": 0.08, "stability_factor": 0.01},
         "Reserva nacional de granos", "National Grain Reserve", "Silos en cada región para los años malos.", "Silos in every region for the bad years.")
idea_def("mdr_vnm_swine_fever", "famine", {"stability_factor": -0.02, "tax_gain_multiplier_modifier": -0.01},
         "Peste porcina", "Swine Fever", "En 2019 se sacrifica una cuarta parte de los cerdos.", "In 2019 a quarter of the pigs are culled.")
idea_def("mdr_vnm_agent_orange", "demographic_crisis", {"stability_factor": -0.01, "political_power_gain": -0.01},
         "Legado del agente naranja", "Agent Orange Legacy", "La dioxina sigue en el suelo de Bien Hoa y Da Nang.", "Dioxin remains in the soil at Bien Hoa and Da Nang.")

# cropland on arable soil, like Mongolia's wells (Realpolitik cropland needs mdr_arable_land)
f("A1", [], 5, "agriculture", [STA, ECO], [idea("mdr_vnm_rice_security"), food(60), pp(17)],
  "Seguridad del arroz", "Rice Security", "Proteger la tierra de arroz es política de Estado: un tercio de los vietnamitas vive del campo.",
  "Protecting rice land is state policy: a third of Vietnamese live off the land.", ai=60)
f("A2", [["A1"]], 10, "mechanized_agriculture", [ECO, STA], [fx("mdr_vnm_cropland"), idea("mdr_vnm_mechanised_farms")],
  "Mecanización del arroz", "Rice Mechanisation", "Cosechadoras y secaderos en el delta del Mekong.", "Harvesters and dryers in the Mekong Delta.", ai=30)
f("A3", [["A1"]], 10, "focus_generic_agricultural_subsidies", [ECO], [idea("mdr_vnm_land_law"), stab(0.02)],
  "Ley de tierras", "Land Law", "Títulos de uso de 20 y luego 50 años y límites a los latifundios.", "20- and then 50-year use titles and limits on large estates.", ai=30)
f("A4", [["A3"]], 10, "Farm_national_movement", [STA, ECO], [idea("mdr_vnm_farm_coops"), pp(11)],
  "Cooperativas agrícolas", "Farm Cooperatives", "La ley de 2012 renueva las cooperativas con socios voluntarios.", "The 2012 law renews cooperatives with voluntary members.", avail="date > 2011.6.1", ai=20)
f("A5", [["A2"]], 10, "goal_JAP_riceprod_up", [ECO], [food(90), money(0.05)],
  "Récord de cosecha", "Record Harvest", "Con variedades nuevas el país supera los 40 millones de toneladas de arroz.", "With new varieties the country passes 40 million tonnes of rice.", ai=30)
f("A6", [["A5"]], 10, "ExpandTrade", [ECO, DIP], [money(0.11), opin("PHI", "mdr_vnm_rel_15")],
  "Exportar arroz", "Exporting Rice", "El segundo exportador del mundo vende a Filipinas, Indonesia y África.", "The world's second exporter sells to the Philippines, Indonesia and Africa.", mutex=("A7",), ai=aim(25, (0.5, "check_variable = { mdr_food_self_sufficiency < 110 }")))
f("A7", [["A5"]], 10, "focus_generic_stockpile_currency", [STA], [idea("mdr_vnm_rice_export_ban"), food(120)],
  "Veda a la exportación", "Export Ban", "En 2008 el Estado frena las ventas para proteger la mesa nacional.", "In 2008 the state curbs sales to protect the national table.", mutex=("A6",), avail="date > 2008.1.1", ai=10)
f("A8", [["A6"]], 10, "Generic_Tea_Farming", [ECO], [idea("mdr_vnm_rice_brand")],
  "Arroz de calidad ST25", "Premium ST25 Rice", "El mejor arroz del mundo en 2019 abre mercados de precio alto.", "The world's best rice in 2019 opens high-price markets.", avail="date > 2018.1.1", ai=25)
f("A9", [["A1"]], 10, "coffee_plantation", [ECO], [idea("mdr_vnm_coffee_belt"), res(HIG, "rubber", 2)],
  "Café del Altiplano", "Highlands Coffee", "Dak Lak y Lam Dong producen robusta para el mundo.", "Dak Lak and Lam Dong grow robusta for the world.", ai=40)
f("A10", [["A9"]], 10, "Focus_Cake_and_Coffee", [ECO], [idea("mdr_vnm_coffee_brand"), money(0.05)],
  "Café con marca propia", "Coffee with Our Own Brand", "Trung Nguyen y las cadenas locales venden café instantáneo y de especialidad.", "Trung Nguyen and local chains sell instant and specialty coffee.", ai=20)
f("A11", [["A9"]], 10, "Open_Cast_Mining", [ECO], [idea("mdr_vnm_rubber_pepper"), res(HIG, "rubber", 3)],
  "Caucho, pimienta y anacardo", "Rubber, Pepper and Cashew", "Los cultivos de exportación del sudeste y las tierras altas.", "Export crops from the south-east and highlands.", ai=25)
f("A12", [["A1"]], 10, "Canned_Fish", [ECO, STA], [idea("mdr_vnm_aquaculture"), build(MEK, "industrial_complex")],
  "Pangasius y camarón", "Pangasius and Shrimp", "Criaderos del delta que exportan a EE. UU., Europa y Japón.", "Delta hatcheries exporting to the US, Europe and Japan.", ai=40)
f("A13", [["A12"]], 10, "Ban_River_Fish", [STA, ENV], [idea("mdr_vnm_sustainable_aqua"), corr_down()],
  "Acuicultura certificada", "Certified Aquaculture", "Sellos internacionales y menos antibióticos.", "International labels and fewer antibiotics.", avail="date > 2008.1.1", ai=25)
f("A14", [["A12"]], 10, "economic_water_supply", [ECO], [res(MEK, "steel", 1), food(60)],
  "Pesca costera", "Coastal Fishing", "Una flota de 100.000 barcos pequeños alimenta la costa.", "A fleet of 100,000 small boats feeds the coast.", ai=25)
f("A15", [["A1"]], 10, "focus_SIA_irrigation", [STA, ECO], [build(MEK, "infrastructure"), idea("mdr_vnm_delta_dikes")],
  "Diques y compuertas", "Dikes and Sluices", "Las compuertas de Cai Lon-Cai Be y los diques de mareas, un proyecto de décadas.", "The Cai Lon-Cai Be sluices and tidal dikes, a decades-long project.", ai=40)
f("A16", [["A15"]], 10, "economic_water_supply", [STA, ENV], [fx("mdr_vnm_early_warning_state"), pp(11)],
  "Centro de alerta del delta", "Delta Early-Warning Centre", "Se vigilan mareas, salinidad y tifones.", "Tides, salinity and typhoons are monitored.", ai=30)
f("A17", [["A16"]], 10, "focus_generic_winter_warfare", [STA], [idea("mdr_vnm_saltwater"), "mdr_vnm_saltwater_hit = yes"],
  "La sequía de 2015-2016", "The 2015-2016 Drought", "El peor El Niño en 90 años mete sal en 400.000 hectáreas del delta.", "The worst El Niño in 90 years puts salt into 400,000 hectares of the delta.", avail="date > 2015.6.1", ai=60)
f("A18", [["A17"]], 10, "Decentralization", [STA, ENV], [rmidea("mdr_vnm_saltwater"), idea("mdr_vnm_live_with_water")],
  "Resolución 120", "Resolution 120", "En 2017 se cambia el arroz por camarón y frutas donde el agua es salada: vivir con el agua.", "In 2017 rice gives way to shrimp and fruit where the water is salty: living with the water.", mutex=("A19",), avail="date > 2017.9.1", ai=aim(45, (1.4, "date > 2018.1.1")))
f("A19", [["A17"]], 10, "mechanized_agriculture", [STA, ECO], [fx("mdr_vnm_cropland"), build(MEK, "infrastructure"), food(90)],
  "Triple cosecha con diques cerrados", "Triple Cropping Behind Closed Dikes", "Más arroz con compuertas cerradas todo el año, a costa del agua y de la pesca.", "More rice behind year-round sluices, at the cost of water and fish.", mutex=("A18",), ai=10)
f("A20", [["A18"]], 10, "windmills", [ENV, ECO], [idea("mdr_vnm_mangroves"), fx("mdr_vnm_clean_air")],
  "Manglares y camaroneras", "Mangroves and Shrimp Farms", "Camarón bajo bosque de manglar: ingresos sin destruir la costa.", "Shrimp under mangrove forest: income without wrecking the coast.", ai=30)
f("A21", [["A18"]], 10, "economic_community", [ECO, ENV], [growth(), money(0.07)],
  "Frutas y camarón del delta", "Delta Fruit and Shrimp", "Durián, mango y camarón exportados a China y Japón.", "Durian, mango and shrimp exported to China and Japan.", ai=30)
f("A22", [["A16"]], 10, "dutch_windmill", [STA, ENV], [idea("mdr_vnm_early_warning"), build(CEN, "mdr_early_warning_center")],
  "Refugios y alerta de tifones", "Typhoon Shelters and Warnings", "Cada año 10 tifones tocan la costa central; hay que salvar vidas y cosechas.", "Ten typhoons a year hit the central coast; lives and harvests must be saved.", ai=40)
f("A23", [["A22"]], 10, "Generic_Public_Works", [STA], [build(CEN, "infrastructure"), tidea("mdr_vnm_early_warning", 1825)],
  "Casas resistentes al viento", "Wind-Resistant Homes", "Ayuda para construir casas que aguanten 150 km/h.", "Aid to build homes that withstand 150 km/h winds.", ai=25)
f("A24", [["A15"]], 10, "Generic_Major_City", [STA, INT], [build(SGN, "infrastructure"), idea("mdr_vnm_delta_dikes")],
  "Contra las inundaciones de Saigón", "Saigon Anti-Flood Project", "Una barrera de mareas y bombas para una ciudad que se hunde 2 cm al año.", "A tide barrier and pumps for a city sinking 2 cm a year.", avail="date > 2010.1.1", ai=30)
f("A25", [["A24", "A20"]], 10, "economic_water_supply", [ENV, STA], [tidea("mdr_vnm_live_with_water", 1825), stab(0.02)],
  "Plan del delta 2050", "Delta Plan 2050", "Un plan integral para cuando el mar suba medio metro.", "A full plan for when the sea rises half a metre.", avail="date > 2018.1.1", ai=30)
f("A26", [["A1"]], 10, "democracy", [DIP, STA], [idea("mdr_vnm_mekong_commission"), opin("SIA", "mdr_vnm_rel_15"), opin("LAO", "mdr_vnm_rel_15")],
  "Comisión del Río Mekong", "Mekong River Commission", "Sentarse con Laos, Tailandia y Camboya para repartir el caudal.", "Sit down with Laos, Thailand and Cambodia to share the flow.", mutex=("A27",), ai=aim(25, (1.3, "date > 2010.1.1")))
f("A27", [["A1"]], 10, "Hydro_sheep", [ECO], [build(HIG, "infrastructure"), opin("LAO", "mdr_vnm_rel_neg_15"), opin("SIA", "mdr_vnm_rel_neg_15")],
  "Presas propias en los afluentes", "Our Own Dams on the Tributaries", "Presas en Tay Nguyen que cortan el agua de Camboya.", "Dams in the Central Highlands that cut the water to Cambodia.", mutex=("A26",), ai=8)
f("A28", [["A26"]], 10, "water_dam", [DIP], [pp(19), opin("CHI", "mdr_vnm_rel_neg_15")],
  "Presas chinas en el alto Mekong", "Chinese Dams on the Upper Mekong", "Pekín retiene agua río arriba; Hanói presiona por datos abiertos.", "Beijing holds water upstream; Hanoi presses for open data.", avail="date > 2010.1.1", ai=20)
f("A29", [["A26"]], 10, "EU_2013", [DIP, ENV], [money(0.07), opin("JAP", "mdr_vnm_rel_15")],
  "Cooperación Mekong-Japón", "Mekong-Japan Cooperation", "Japón financia puentes y estudios hídricos.", "Japan funds bridges and water studies.", ai=20)
f("A30", [["A25"]], 10, "generic_solar", [ENV], [idea("mdr_vnm_net_zero"), fx("mdr_vnm_clean_air")],
  "Cero neto 2050", "Net Zero 2050", "En la COP26 de 2021 Vietnam promete emisiones netas cero.", "At COP26 in 2021 Vietnam pledges net-zero emissions.", avail="date > 2021.11.1", ai=40)
f("A31", [["A30"]], 10, "asian_bank", [ENV, ECO], [money(0.19), opin("ENG", "mdr_vnm_rel_15")],
  "Asociación de transición energética", "Just Energy Transition Partnership", "El grupo de países ricos ofrece 15.500 millones de dólares para dejar el carbón.", "The group of rich countries offers 15.5 billion dollars to leave coal.", avail="date > 2022.12.1", ai=35)
f("A32", [["A1"]], 10, "Farm_national_movement", [ECO], [food(50), stab(0.02)],
  "Nueva ruralidad", "New Rural Areas", "Caminos, escuelas y agua para 5.000 comunas rurales.", "Roads, schools and water for 5,000 rural communes.", avail="date > 2010.1.1", ai=25)
f("A33", [["A2"]], 10, "economic_fertiliser", [ECO], [build(SGN, "industrial_complex"), food(60)],
  "Urea de Phu My y Ca Mau", "Phu My and Ca Mau Urea", "Plantas de fertilizante con gas nacional.", "Fertiliser plants fed by national gas.", ai=25)
f("A34", [["A5"]], 10, "federal_reserve", [STA], [idea("mdr_vnm_grain_reserve"), food(200)],
  "Reserva nacional de granos", "National Grain Reserve", "Silos para cubrir meses de consumo.", "Silos to cover months of consumption.", ai=30)
f("A35", [["A2"]], 10, "Generic_Digital_Agriculture", [ECO, RES], [growth(), tidea("mdr_vnm_mechanised_farms", 1825)],
  "Agricultura digital", "Digital Farming", "Drones, sensores y aplicaciones de precios para campesinos.", "Drones, sensors and price apps for farmers.", avail="date > 2015.1.1", ai=20)
f("A36", [["A12"]], 10, "focus_ARG_capitalize_the_beef_industry", [ECO], [tidea("mdr_vnm_swine_fever", 730), food(-40)],
  "Cerdos y aves de corral", "Pigs and Poultry", "La cabaña porcina crece hasta que la peste de 2019 mata a millones.", "The pig herd grows until the 2019 fever kills millions.", avail="date > 2018.12.1", ai=15)
f("A37", [["A1"]], 10, "chemical_warfare", [STA, INT], [idea("mdr_vnm_agent_orange"), pp(-11)],
  "El legado del agente naranja", "The Agent Orange Legacy", "Millones de víctimas y suelo contaminado reclaman ayuda.", "Millions of victims and contaminated soil demand help.", ai=15)
f("A38", [["A37"]], 10, "USA_CHI_research_treaty", [DIP, STA], [rmidea("mdr_vnm_agent_orange"), opin("USA", "mdr_vnm_rel_25"), stab(0.02)],
  "Limpieza de Da Nang y Bien Hoa", "Da Nang and Bien Hoa Cleanup", "Washington financia la limpieza de las antiguas bases (desde 2012).", "Washington funds the cleanup of the old bases (from 2012).", avail="date > 2011.6.1", ai=30)
f("A39", [["A21", "A8"]], 10, "economic_prosperity", [ECO, STA], [growth(), idea("mdr_vnm_rice_brand")],
  "Agroindustria de valor", "High-Value Agribusiness", "Procesar y marcar los productos en vez de exportar materia prima.", "Process and brand products instead of exporting raw material.", ai=25)
