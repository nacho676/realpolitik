# Economy branch: remittances, BPO, fiscal reform, power sector, mining, farming and the 60/40 rule.
idea_def("remittances", "migration_open_borders", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.02, "productivity_growth_modifier": -0.002},
         "Remesas de los OFW", "OFW Remittances", "Diez millones de filipinos trabajan fuera y envían cerca del 10% del PIB.", "Ten million Filipinos work abroad and send close to 10% of GDP.")
idea_def("bpo_boom", "digitalize_idea", {"tax_gain_multiplier_modifier": 0.03, "research_speed_factor": 0.02},
         "Auge de los centros de llamadas", "BPO Boom", "Manila pasa a la India como capital mundial de los centros de contacto.", "Manila overtakes India as the world capital of contact centres.")
idea_def("evat", "State_led_economy", {"tax_gain_multiplier_modifier": 0.04, "stability_factor": -0.02},
         "IVA ampliado", "Expanded VAT", "En 2005 el IVA sube a 12% y se amplía a petróleo y electricidad.", "In 2005 the VAT rises to 12% and extends to oil and electricity.")
idea_def("epira", "energy_efficiency", {"consumer_goods_factor": -0.01, "tax_gain_multiplier_modifier": 0.02},
         "Reforma eléctrica EPIRA", "EPIRA Power Reform", "La ley de 2001 privatiza generación y distribución; las tarifas son de las más altas de Asia.", "The 2001 law privatises generation and distribution; tariffs are among Asia's highest.")
idea_def("geothermal", "hydroelectric", {"consumer_goods_factor": -0.01, "mdr_pollution_factor": -0.03},
         "Geotermia", "Geothermal", "Filipinas es el segundo productor mundial de geotermia.", "The Philippines is the world's second geothermal producer.")
idea_def("coal_dependency", "coal", {"consumer_goods_factor": 0.01, "mdr_pollution_factor": 0.05},
         "Dependencia del carbón", "Coal Dependence", "El carbón genera más de la mitad de la electricidad.", "Coal supplies over half of electricity.")
idea_def("bataan_nuclear", "nuclear_power", {"consumer_goods_factor": -0.01, "political_power_gain": 0.02},
         "La central de Bataán", "The Bataan Plant", "Una central terminada en 1984 que nunca operó, ahora candidata a revivir.", "A plant finished in 1984 that never operated, now a candidate for revival.")
idea_def("rice_policy", "agricultural_reforms", {"stability_factor": 0.02, "consumer_goods_factor": 0.01},
         "Política del arroz", "Rice Policy", "El alimento básico concentra subsidios, aranceles e importaciones.", "The staple food concentrates subsidies, tariffs and imports.")
idea_def("rice_liberalised", "agriculture", {"stability_factor": 0.01, "consumer_goods_factor": -0.01},
         "Arroz liberalizado", "Rice Tariffication", "Desde 2019 el arroz se importa con arancel de 35% y un fondo para agricultores.", "Since 2019 rice is imported at 35% tariff with a farmers' fund.")
idea_def("coconut_levy", "farmers", {"stability_factor": 0.01, "tax_gain_multiplier_modifier": -0.01},
         "Fondo del coco", "Coconut Levy", "Tres millones de campesinos, mil millones de dólares en un fondo discutido.", "Three million farmers, a billion dollars in a contested fund.")
idea_def("mining_open", "oil_profits", {"tax_gain_multiplier_modifier": 0.03, "mdr_pollution_factor": 0.04, "stability_factor": -0.01},
         "Minería abierta", "Open Mining", "La Ley de Minería de 1995 abre las minas a capital extranjero.", "The 1995 Mining Act opens mines to foreign capital.")
idea_def("mining_ban", "farmers", {"tax_gain_multiplier_modifier": -0.02, "mdr_pollution_factor": -0.04, "stability_factor": 0.02},
         "Minas cerradas", "Mines Closed", "Veintitrés minas cerradas por daño ambiental en 2017.", "Twenty-three mines closed for environmental damage in 2017.")
idea_def("peza", "china_factory", {"production_speed_buildings_factor": 0.03, "tax_gain_multiplier_modifier": 0.02},
         "Zonas económicas", "Economic Zones", "Más de 400 zonas de la PEZA con electrónica y manufactura.", "Over 400 PEZA zones with electronics and manufacturing.")
idea_def("economic_charter", "nationalism", {"receiving_investment_cost_modifier": 0.05, "stability_factor": 0.01},
         "Cláusulas 60/40", "60/40 Clauses", "La Constitución limita a 40% la propiedad extranjera de tierras y servicios públicos.", "The Constitution limits foreign ownership of land and public utilities to 40%.")
idea_def("open_investment", "internet_icon", {"receiving_investment_cost_modifier": -0.06, "tax_gain_multiplier_modifier": 0.02},
         "Inversión abierta", "Open Investment", "Las reformas de 2022 abren aerolíneas, telecom y transporte al capital externo.", "The 2022 reforms open airlines, telecoms and transport to foreign capital.")
idea_def("create_act", "State_led_economy", {"tax_gain_multiplier_modifier": 0.02, "production_speed_buildings_factor": 0.02},
         "Ley CREATE", "CREATE Act", "Baja el impuesto de sociedades de 30% a 25% con incentivos fiscales.", "Cuts the corporate tax from 30% to 25% with fiscal incentives.")
idea_def("train_law", "economy_housing", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": -0.01},
         "Ley TRAIN", "TRAIN Law", "La reforma de 2018: menos impuesto a la renta, más a combustibles y azúcar.", "The 2018 reform: less income tax, more on fuels and sugar.")
idea_def("digital_economy", "digitalize_idea", {"research_speed_factor": 0.03, "tax_gain_multiplier_modifier": 0.02},
         "Economía digital", "Digital Economy", "Pagos móviles, comercio en línea y trabajo remoto.", "Mobile payments, e-commerce and remote work.")
idea_def("semicon_cluster", "research_bonus", {"research_speed_factor": 0.03, "production_speed_buildings_factor": 0.02},
         "Cúmulo de semiconductores", "Semiconductor Cluster", "Cavite, Laguna y Cebú ensamblan chips para medio mundo.", "Cavite, Laguna and Cebu assemble chips for half the world.")

f("E1", [], "economic_comitee", [ECO], [pp(19), money(0.05)],
  "El legado de la crisis asiática", "The Legacy of the Asian Crisis",
  "El peso perdió 40% en 1997; Filipinas sale con menos daño que Tailandia gracias a un sector bancario más sobrio.",
  "The peso lost 40% in 1997; the Philippines comes out with less damage than Thailand thanks to a sober banking sector.", ai=35)
f("E2", [["E1"]], "Generic_Public_Works", [ECO, EXP], [idea("mdr_phi_remittances"), money(0.07)],
  "Remesas de los OFW", "OFW Remittances",
  "Los trabajadores filipinos en el exterior son el 'nuevo héroe' nacional: su dinero sostiene el consumo.", "Filipino workers abroad are the national 'new heroes': their money sustains consumption.", ai=35)
f("E3", [["E2"]], "economic_banks", [ECO], [growth(), money(0.05)],
  "Bancos de remesas", "Remittance Banks",
  "Los bancos compiten por canalizar remesas hacia vivienda y pequeños negocios.", "Banks compete to channel remittances into housing and small business.")
f("E4", [["E1"]], "economic_internet", [ECO, RES], [idea("mdr_phi_bpo_boom"), build(MANILA, "mdr_data_center")],
  "Centros de llamadas y BPO", "Call Centres and BPO",
  "Desde 2000 los centros de contacto crecen 25% al año; Filipinas supera a la India en voz hacia 2010.", "From 2000 contact centres grow 25% a year; the Philippines overtakes India in voice around 2010.", avail="date > 2003.1.1", ai=35)
f("E5", [["E4"]], "economic_it", [ECO, RES], [build(NMIN, "mdr_data_center"), money(0.07)],
  "Ciudades digitales", "Digital Cities",
  "Cebú, Davao y Clark reciben parques tecnológicos.", "Cebu, Davao and Clark get technology parks.", avail="date > 2008.1.1")
f("E6", [["E4"]], "Generic_Working_Women", [ECO, STA], [stab(0.02), money(0.04)],
  "Trabajo nocturno y mujeres", "Night Work and Women",
  "Más de un millón de empleos con horario nocturno, muchos de jóvenes universitarias.", "Over a million jobs on night shifts, many held by young university graduates.")
f("E7", [["E1"]], "economic_nationalisation", [ECO, POL], [idea("mdr_phi_epira"), money(0.07)],
  "Ley EPIRA de reforma eléctrica", "EPIRA Power Reform",
  "La ley de 2001 privatiza las plantas de Napocor y crea un mercado mayorista; las tarifas se disparan.", "The 2001 law privatises Napocor plants and creates a wholesale market; tariffs soar.", avail="date > 2001.6.1", ai=30)
f("E8", [["E7"]], "focus_generic_hydroelectric_energy", [ECO, ENV], [idea("mdr_phi_geothermal"), build(EVIS, "renewable_energy_infra")],
  "Geotermia de Leyte y Luzón", "Leyte and Luzon Geothermal",
  "Tiwi, Mak-Ban y Tongonan: casi 1.900 megavatios de geotermia.", "Tiwi, Mak-Ban and Tongonan: nearly 1,900 megawatts of geothermal.")
f("E9", [["E7"]], "focus_generic_electrification", [ECO], [idea("mdr_phi_coal_dependency"), build(SLUZON, "fossil_powerplant")],
  "Auge del carbón", "The Coal Boom",
  "Pagbilao, Masinloc y Sual dan electricidad barata de día y contaminación todo el año.", "Pagbilao, Masinloc and Sual give cheap electricity by day and pollution all year.", mutex=("E10",), ai=aim(20))
f("E10", [["E7"]], "generic_solar", [ECO, ENV], [build(NLUZON, "renewable_energy_infra"), money(-0.05)],
  "Viento y sol", "Wind and Sun",
  "Bangui, Burgos y Cadiz: Filipinas es el primer parque eólico del sudeste asiático.", "Bangui, Burgos and Cadiz: the Philippines hosts Southeast Asia's first wind farm.", mutex=("E9",), avail="date > 2010.1.1", ai=aim(10, (3, "date > 2018.1.1")))
f("E11", [["E9"], ["E10"]], "focus_generic_nuclear_development", [ECO, RES], [idea("mdr_phi_bataan_nuclear"), build(NLUZON, "nuclear_reactor")],
  "Revivir Bataán", "Reviving Bataan",
  "Marcos Jr. y la Ley Nuclear de 2025 reactivan la idea de un parque de reactores modulares.", "Marcos Jr. and the 2025 Nuclear Law revive the idea of a modular reactor fleet.", avail="date > 2022.7.1", ai=aim(8))
f("E12", [["E1"]], "construct_factory", [ECO, COR], [idea("mdr_phi_evat"), money(0.11), stab(-0.02)],
  "Reforma fiscal de 2005", "The 2005 Fiscal Reform",
  "Arroyo sube el IVA y amplía la base: la deuda deja de ser una crisis anual.", "Arroyo raises the VAT and widens the base: debt stops being an annual crisis.", avail="date > 2005.5.1", ai=30)
f("E13", [["E12"]], "economic_privatisation", [ECO], [money(0.07), corr(-3)],
  "Privatización de aeropuertos y agua", "Airport and Water Privatisation",
  "Contratos de concesión para Manila Water y Maynilad; el aeropuerto de Clark pasa a gestión privada.", "Concession contracts for Manila Water and Maynilad; Clark Airport passes to private management.")
f("E14", [["E12"]], "focus_generic_currency_reforms", [ECO], [stab(0.02), growth()],
  "Grado de inversión", "Investment Grade",
  "En 2013 Filipinas obtiene su primera calificación de grado de inversión.", "In 2013 the Philippines earns its first investment-grade rating.", avail="date > 2013.3.1", ai=30)
f("E15", [["E14"]], "Generic_Public_Works", [ECO], [idea("mdr_phi_train_law"), money(0.09)],
  "Ley TRAIN", "TRAIN Law",
  "La reforma tributaria de 2018 baja el impuesto a la renta y sube combustibles y azúcar; la inflación sube a 6,7%.", "The 2018 tax reform cuts income tax and raises fuels and sugar; inflation rises to 6.7%.", avail="date > 2018.1.1")
f("E16", [["E14"]], "economic_prosperity", [ECO], [idea("mdr_phi_create_act"), growth()],
  "Ley CREATE", "CREATE Act",
  "En 2021 el impuesto de sociedades baja a 25% con incentivos fiscales más simples.", "In 2021 the corporate tax falls to 25% with simpler fiscal incentives.", avail="date > 2021.3.1")
f("E17", [["E4"]], "economic_robots", [ECO, RES], [idea("mdr_phi_digital_economy"), build(MANILA, "mdr_data_center")],
  "Economía digital", "Digital Economy",
  "Pagos móviles, comercio electrónico y plataformas de trabajo remoto crecen con la pandemia.", "Mobile payments, e-commerce and remote work platforms grow with the pandemic.", avail="date > 2018.1.1")
f("E18", [["E3"]], "Generic_Working_Class_Family", [ECO, STA], [stab(0.03), pp(13)],
  "Microfinanzas", "Microfinance",
  "Bancos rurales y cooperativas ofrecen crédito a mujeres del campo y vendedoras.", "Rural banks and cooperatives lend to country women and market vendors.")
# economic nationalism fork
f("E20", [["E1"]], "economic_nationalisation", [ECO, POL], [pp(19), money(0.03)],
  "El debate de la Constitución económica", "The Economic Constitution Debate",
  "Las cláusulas 60/40 de 1987 limitan la propiedad extranjera: ¿protegen al país o lo atrasan?", "The 1987 60/40 clauses limit foreign ownership: do they protect the country or hold it back?", ai=20)
f("E21A", [["E20"]], "focus_generic_american_investments", [ECO], [idea("mdr_phi_open_investment"), money(0.11)],
  "Abrir la inversión extranjera", "Open Foreign Investment",
  "Las reformas de 2022 amplían la inversión en servicios públicos, telecomunicaciones y transporte.", "The 2022 reforms widen investment in public services, telecoms and transport.", mutex=("E21B",), avail="date > 2019.1.1", ai=aim(20, (2, "date > 2022.6.30")))
f("E21B", [["E20"]], "Generic_Cult_of_Washington", [ECO, POL], [idea("mdr_phi_economic_charter"), stab(0.02), party(P_AKB, 0.03)],
  "Proteger la Constitución económica", "Protect the Economic Constitution",
  "Se mantiene el límite de 40% a la propiedad extranjera, para preservar tierra y servicios.", "The 40% foreign-ownership cap is kept, to preserve land and utilities.", mutex=("E21A",), ai=aim(8))
f("E22", [["E21A"]], "ExpandTrade", [ECO], [res(CLUZON, "steel", 2), money(0.07)],
  "Acero y cemento locales", "Local Steel and Cement",
  "Fábricas de acero y cemento aprovechan la ola de infraestructura.", "Steel and cement mills take advantage of the infrastructure wave.")
f("E23", [["E21B"]], "focus_generic_expropriate_industrialist", [ECO, POL], [stab(0.02), money(-0.03)],
  "Empresas públicas estratégicas", "Strategic State Enterprises",
  "Agua, electricidad y transporte quedan bajo control estatal reforzado.", "Water, electricity and transport stay under reinforced state control.")
# industry and manufacturing
f("E30", [["E4"]], "economic_machina_tools_factory", [ECO, IND], [build(CLUZON, "industrial_complex"), money(0.04)],
  "Manufactura en Subic", "Manufacturing in Subic",
  "Electrónica, textiles y autopartes en zonas francas, con tasas de empleo juvenil altas.", "Electronics, textiles and auto parts in free zones, with high youth employment.", avail="date > 2001.1.1")
f("E31", [["E30"]], "economic_tech", [ECO, RES], [idea("mdr_phi_semicon_cluster"), build(SLUZON, "industrial_complex")],
  "Semiconductores en Cavite", "Semiconductors in Cavite",
  "Texas Instruments, Intel y Samsung ensamblan chips: 60% de las exportaciones son electrónica.", "Texas Instruments, Intel and Samsung assemble chips: 60% of exports are electronics.", avail="date > 2005.1.1")
f("E32", [["E30"]], "focus_generic_merchant_fleet", [ECO, NAV], [build(VISAYAS, "industrial_complex"), money(0.05)],
  "Centros industriales en Visayas", "Industrial Hubs in the Visayas",
  "Cebú se convierte en la segunda industria del país, con muebles, fábricas de hielo y puertos.", "Cebu becomes the country's second industry, with furniture, ice plants and ports.")
f("E33", [["E31"]], "focus_generic_steel_mill", [ECO, IND], [build(SLUZON, "industrial_complex"), growth()],
  "Cadenas de valor", "Value Chains",
  "El país pasa de ensamblar a diseñar componentes.", "The country moves from assembling to designing components.", avail="date > 2015.1.1")
f("E34", [["E33"]], "economic_sciencer", [ECO, RES], [res(CLUZON, "chromium", 1), money(0.07)],
  "Semicon 2.0", "Semicon 2.0",
  "Un plan para llegar al 4% de la producción mundial de semiconductores y entrenar 100.000 ingenieros.", "A plan to reach 4% of world semiconductor output and train 100,000 engineers.", avail="date > 2022.7.1")
# mining fork
f("E40", [["E1"]], "focus_generic_mineral_prospecting", [ECO, RSC], [res(NMIN, "chromium", 2), money(0.04)],
  "Níquel y cromo", "Nickel and Chromium",
  "Filipinas es el segundo productor de níquel del mundo, con minas en Surigao y Palawan.", "The Philippines is the world's second nickel producer, with mines in Surigao and Palawan.", ai=30)
f("E41A", [["E40"]], "focus_generic_resource_extraction", [ECO, RSC], [idea("mdr_phi_mining_open"), res(CARAGA, "aluminium", 3), money(0.09)],
  "Minería abierta", "Open Mining",
  "Se confirma la Ley de Minería de 1995: el capital externo explota minas con regalías bajas.", "The 1995 Mining Act stands: external capital exploits mines with low royalties.", mutex=("E41B",), ai=aim(25, (0.3, "date > 2016.6.30 date < 2017.9.1")))
f("E41B", [["E40"]], "economic_recultivation", [ECO, ENV], [idea("mdr_phi_mining_ban"), stab(0.02), money(-0.05)],
  "Cerrar las minas dañinas", "Close the Harmful Mines",
  "En 2016 la ministra Gina Lopez cierra 23 minas por daño ambiental; un año después el nombramiento no se confirma.", "In 2016 secretary Gina Lopez closes 23 mines for environmental damage; a year later her appointment is not confirmed.", mutex=("E41A",), avail="date > 2016.6.30", ai=aim(4))
f("E42", [["E41A", "E41B"]], "economic_prosperity2", [ECO, RSC], [growth(), money(0.07)],
  "Procesamiento de níquel", "Nickel Processing",
  "Una prohibición parcial de exportar mineral en bruto, para procesar en el país.", "A partial ban on raw-ore exports, to process at home.")
# agriculture
f("E50", [["E1"]], "farming", [ECO, STA], [idea("mdr_phi_rice_policy"), stab(0.02)],
  "El arroz, un asunto de Estado", "Rice, a State Matter",
  "El NFA importa y vende arroz subsidiado; la dependencia de los importadores es una preocupación nacional.", "The NFA imports and sells subsidised rice; dependence on importers is a national concern.", ai=30)
f("E51", [["E50"]], "focus_generic_agricultural_subsidies", [ECO, STA], [stab(0.02), money(-0.05)],
  "Semillas y riego", "Seeds and Irrigation",
  "El IRRI de Los Baños y obras de riego en Nueva Écija elevan el rendimiento.", "IRRI at Los Baños and irrigation works in Nueva Ecija raise yields.")
f("E52", [["E51"]], "Generic_Digital_Agriculture", [ECO, RES], [stab(0.01), build(CLUZON, "infrastructure")],
  "Mecanización del arroz", "Rice Mechanisation",
  "Cosechadoras y secadoras reducen pérdidas posteriores a la cosecha.", "Harvesters and dryers cut post-harvest losses.")
f("E53", [["E50"]], "Farm_national_movement", [ECO, STA], [idea("mdr_phi_rice_liberalised"), money(0.07)],
  "Ley de Arancel del Arroz", "Rice Tariffication Law",
  "La ley de 2019 libera importaciones con arancel de 35% y un fondo de 10.000 millones de pesos.", "The 2019 law liberalises imports at 35% tariff and a 10-billion-peso fund.", avail="date > 2019.2.1")
f("E54", [["E50"]], "focus_generic_land_redistribution", [ECO, STA], [idea("mdr_phi_coconut_levy"), stab(0.01)],
  "El fondo del coco", "The Coconut Levy",
  "Una disputa de décadas por el dinero recaudado de 3 millones de campesinos.", "A decades-long dispute over money collected from 3 million farmers.")
f("E55", [["E50"]], "agriculture", [ECO, RSC], [money(0.05)],
  "Banano y piña de Mindanao", "Mindanao Bananas and Pineapples",
  "Dole, Del Monte y Del Monte Pacific exportan fruta tropical a Japón y Corea.", "Dole, Del Monte and local firms export tropical fruit to Japan and Korea.")
f("E56", [["E55"]], "Generic_Veggies", [ECO, STA], [stab(0.02), money(0.05)],
  "Cooperativas de agricultores", "Farmers' Cooperatives",
  "Los pequeños propietarios venden juntos y compran semillas en conjunto.", "Smallholders sell together and buy seed collectively.")
# infrastructure
f("E60", [["E1"]], "focus_generic_improve_roads", [ECO], [build(CLUZON, "infrastructure"), build(MANILA, "infrastructure")],
  "Autopistas de peaje", "Toll Expressways",
  "NLEX, SLEX y SCTEX conectan Luzón por concesiones privadas.", "NLEX, SLEX and SCTEX connect Luzon through private concessions.", avail="date > 2000.6.1")
f("E61", [["E60"]], "economic_railroads", [ECO], [build(SLUZON, "infrastructure"), money(-0.04)],
  "Ferrocarril Norte-Sur", "North-South Commuter Railway",
  "Un tren de 147 kilómetros desde Clark hasta Calamba, con apoyo de Japón.", "A 147-kilometre train from Clark to Calamba, backed by Japan.", avail="date > 2018.1.1")
f("E62", [["E60"]], "focus_generic_reinforcing_the_supply_network", [ECO, NAV], [build(VISAYAS, "infrastructure"), build(MINDANAO, "infrastructure")],
  "Autopista náutica", "Nautical Highway",
  "Barcos roll-on roll-off unen islas entre sí y bajan costos.", "Roll-on roll-off ferries link islands and cut costs.")
f("E63", [["E62"]], "focus_generic_merchant_fleet", [ECO, NAV], [build(MINDANAO, "dockyard"), money(0.04)],
  "Puertos de Mindanao", "Mindanao Ports",
  "General Santos y Davao reciben terminales de contenedores.", "General Santos and Davao receive container terminals.")
