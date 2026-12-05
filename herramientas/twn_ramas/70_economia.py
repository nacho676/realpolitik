# Economy: from the 2001 recession to the 5+2 industries, trade opening, infrastructure and the 2025 tariff shock.

idea_def("mdr_twn_wto", "economy_housing", {"trade_opinion_factor": 0.05, "consumer_goods_factor": 0.01},
         "Miembro de la OMC", "WTO Member", "Desde 2002 Taiwán comercia bajo reglas multilaterales como «Taipéi Chino».", "Since 2002 Taiwan trades under multilateral rules as «Chinese Taipei».")
idea_def("mdr_twn_recession_2001", "depression", {"stability_factor": -0.03, "consumer_goods_factor": 0.02, "political_power_gain": -0.03},
         "Recesión de 2001", "The 2001 Recession", "El PIB cae 1,4% por primera vez en décadas y el paro llega a 5%.", "GDP falls 1.4% for the first time in decades and unemployment reaches 5%.")
idea_def("mdr_twn_taishang", "production_bonus", {"production_factory_efficiency_gain_factor": 0.02, "tax_gain_multiplier_modifier": 0.02, "stability_factor": -0.01},
         "Los taishang", "The Taishang", "Más de un millón de taiwaneses trabajan en China, y miles de fábricas se mudan.", "Over a million Taiwanese work in China, and thousands of factories relocate.")
idea_def("mdr_twn_hsr", "construction", {"production_speed_buildings_factor": 0.05, "consumer_goods_factor": 0.01},
         "Tren de alta velocidad", "High-Speed Rail", "Una línea de 345 km une Taipéi y Kaohsiung en 90 minutos desde 2007.", "A 345 km line joins Taipei and Kaohsiung in 90 minutes since 2007.")
idea_def("mdr_twn_gfc", "great_depression", {"stability_factor": -0.03, "consumer_goods_factor": 0.02},
         "Crisis financiera de 2008", "The 2008 Financial Crisis", "Las exportaciones caen 20% y el PIB cae 1,6% en 2009.", "Exports fall 20% and GDP falls 1.6% in 2009.")
idea_def("mdr_twn_vouchers", "consumer_goods", {"consumer_goods_factor": -0.02, "stability_factor": 0.02},
         "Bonos de consumo", "Consumption Vouchers", "NT$3.600 por habitante para estimular el comercio local en 2009.", "NT$3,600 per person to stimulate local trade in 2009.")
idea_def("mdr_twn_five_plus_two", "industrial_concern", {"industrial_capacity_factory": 0.03, "research_speed_factor": 0.03},
         "Industrias 5+2", "The 5+2 Industries", "Maquinaria inteligente, Silicon Valley de Asia, energía verde, biomedicina, defensa y más.", "Smart machinery, Asia Silicon Valley, green energy, biomedicine, defence and more.")
idea_def("mdr_twn_free_zones", "economy_housing", {"production_factory_efficiency_gain_factor": 0.02, "trade_opinion_factor": 0.02},
         "Zonas económicas piloto", "Free Economic Pilot Zones", "Puertos y aeropuertos con reglas más flexibles (2013).", "Ports and airports with looser rules (2013).")
idea_def("mdr_twn_reshoring", "production_bonus", {"production_factory_max_efficiency_factor": 0.03, "industrial_capacity_factory": 0.02, "consumer_goods_factor": -0.01},
         "Regreso de los taishang", "Taishang Reshoring", "Más de un billón de dólares taiwaneses de empresas que vuelven a la isla desde 2019.", "Over NT$1 trillion from firms returning to the island since 2019.")
idea_def("mdr_twn_us_tariffs", "depression", {"consumer_goods_factor": 0.02, "stability_factor": -0.02, "trade_opinion_factor": -0.03},
         "Aranceles de 2025", "The 2025 Tariffs", "Washington grava las exportaciones taiwanesas y pide más inversión a cambio.", "Washington taxes Taiwanese exports and asks for more investment in exchange.")
idea_def("mdr_twn_migrant_workers", "arab_workers_union", {"consumer_goods_factor": -0.01, "production_factory_efficiency_gain_factor": 0.02, "stability_factor": -0.01},
         "Trabajadores migrantes", "Migrant Workers", "Más de 700.000 personas de Vietnam, Indonesia, Filipinas y Tailandia trabajan en fábricas y hogares.", "Over 700,000 people from Vietnam, Indonesia, the Philippines and Thailand work in factories and homes.")
idea_def("mdr_twn_niche_agri", "farmers", {"consumer_goods_factor": 0.01, "stability_factor": 0.01},
         "Agricultura de nicho", "Niche Agriculture", "Té, piñas, mangos y orquídeas en vez de arroz barato.", "Tea, pineapples, mangoes and orchids instead of cheap rice.")
idea_def("mdr_twn_petrochem", "industrial_concern", {"industrial_capacity_factory": 0.02, "stability_factor": -0.01},
         "Petroquímica de Formosa", "Formosa Petrochemicals", "El sexto complejo de Mailiao procesa petróleo para toda la industria.", "The sixth Mailiao complex processes oil for the whole industry.")

f("E1", [], 5, "TAI_trifle", [ECO], [growth(), money(0.05)],
  "Una economía de 330.000 millones", "A 330-Billion Economy",
  "En 2000 el PIB per cápita roza 14.600 dólares, con exportaciones del 50% del PIB.", "In 2000 GDP per capita is about 14,600 dollars, with exports at 50% of GDP.", ai=40)
f("E2", [["E1"]], 10, "economic_community", [ECO, DIP], [idea("mdr_twn_wto"), growth()],
  "El ingreso a la OMC", "WTO Accession",
  "El 1 de enero de 2002 Taiwán entra como «Territorio aduanero separado de Taiwán, Penghu, Kinmen y Matsu».",
  "On 1 January 2002 Taiwan enters as the «Separate Customs Territory of Taiwan, Penghu, Kinmen and Matsu».", avail="date > 2001.11.1", ai=35)
f("E3", [["E1"]], 10, "economic_hard_glass_factory", [ECO, STA], [tidea("mdr_twn_recession_2001", 730), stab(-0.01)],
  "La recesión de 2001", "The 2001 Recession",
  "El estallido de las puntocom pega al país de los chips: primera contracción en décadas.", "The dot-com bust hits the chip country: its first contraction in decades.", avail="date > 2001.1.1", ai=25)
f("E4", [["E3"]], 10, "Generic_Corporatism", [ECO, POL], [flag("mdr_twn_active_opening"), growth()],
  "Apertura activa, gestión eficaz", "Active Opening, Effective Management",
  "La conferencia de agosto de 2001 relaja los límites a la inversión en China.", "The August 2001 conference relaxes limits on investment in China.", avail="date > 2001.8.1", ai=28)
f("E5", [["E4"]], 10, "Generic_Pawns", [ECO], [idea("mdr_twn_taishang"), money(0.07)],
  "Los taishang", "The Taishang",
  "Foxconn en Shenzhen, Pegatron y Quanta en Shanghái: la fábrica taiwanesa vive en China.", "Foxconn in Shenzhen, Pegatron and Quanta in Shanghai: the Taiwanese factory lives in China.", ai=25)
f("E6", [["E1"]], 10, "construct_factory", [ECO, EXP], [money(0.07), tech("CAT_industry", 0.15)],
  "Desafío 2008", "Challenge 2008",
  "Un plan de seis años de 2002: «dos billones y dos estrellas», chips y pantallas como líderes.", "A 2002 six-year plan: «two trillion and twin stars», chips and panels as leaders.", avail="date > 2002.5.1", ai=25)
f("E7", [["E2"]], 10, "Generic_Loadsamoney", [ECO], [growth(), stab(0.01)],
  "Reforma financiera", "Financial Reform",
  "La ley de holdings de 2001 y las fusiones bancarias; la crisis de las tarjetas de 2005 obliga a ordenar.", "The 2001 holding law and bank mergers; the 2005 card crisis forces order.", avail="date > 2001.7.1", ai=22)
f("E8", [["E2"]], 10, "Generic_Railroads", [ECO, IND], [idea("mdr_twn_hsr"), build(TPE, "infrastructure"), build(HSZ, "infrastructure")],
  "El tren de alta velocidad", "High-Speed Rail",
  "Se abre el 5 de enero de 2007: Taipéi a Kaohsiung en 90 minutos, con 12 estaciones.", "Opens on 5 January 2007: Taipei to Kaohsiung in 90 minutes, with 12 stations.", avail="date > 2007.1.1", ai=28)
f("E9", [["E3"]], 10, "Generic_Public_Works", [ECO, EXP], [build(KHH, "infrastructure"), build(TNN, "infrastructure"), money(-0.07)],
  "Doce grandes obras", "The Twelve Major Projects",
  "Chen y luego Ma lanzan planes de infraestructura: puertos, metro, carreteras.", "Chen and then Ma launch infrastructure plans: ports, metro, highways.", avail="date > 2004.1.1", ai=25)
f("E10", [["E8"]], 10, "economic_machina_tools_factory", [ECO, STA], [tidea("mdr_twn_gfc", 730), money(-0.09)],
  "La crisis financiera global", "The Global Financial Crisis",
  "En 2009 el comercio cae y el desempleo llega a 6%: se pide «un nuevo modelo».", "In 2009 trade falls and unemployment reaches 6%: a «new model» is demanded.", avail="date > 2008.9.1", ai=25)
f("E11", [["E10"]], 10, "Generic_Working_Class_Family", [ECO, STA], [tidea("mdr_twn_vouchers", 365), growth()],
  "Bonos de consumo", "Consumption Vouchers",
  "NT$3.600 por persona en enero de 2009 para salvar al comercio local.", "NT$3,600 per person in January 2009 to save local trade.", avail="date > 2009.1.1", ai=28)
f("E12", [["E11"]], 10, "economic_machina_tools_factory", [ECO, EXP], [build(TXG, "infrastructure"), money(-0.07), growth()],
  "Estímulo de cuatro años", "The Four-Year Stimulus",
  "NT$500.000 millones en obras para sostener el empleo en 2009–2012.", "NT$500 billion of works to sustain jobs in 2009–2012.", avail="date > 2009.2.1", ai=25)
f("E13", [["E9"]], 10, "focus_generic_agricultural_subsidies", [ECO], [idea("mdr_twn_niche_agri"), stab(0.01)],
  "Agricultura de alto valor", "High-Value Agriculture",
  "Tras abrir el arroz y el trigo a la OMC, los agricultores pasan a té, frutas y flores.", "After opening rice and wheat to the WTO, farmers shift to tea, fruit and flowers.", avail="date > 2002.1.1", ai=22)
f("E14", [["E12"]], 10, "economic_community", [ECO], [idea("mdr_twn_free_zones"), growth()],
  "Zonas económicas piloto", "Free Economic Pilot Zones",
  "En 2013 se abren zonas francas en puertos y aeropuertos, con menos trabas aduaneras.", "In 2013 free zones open at ports and airports, with fewer customs obstacles.", avail="date > 2013.1.1", ai=22)
f("E15", [["E5"]], 10, "Generic_Pawns", [ECO, DIP], [idea("mdr_twn_migrant_workers"), man(9000)],
  "Trabajadores migrantes", "Migrant Workers",
  "Más de 700.000 trabajadores de Vietnam, Indonesia, Filipinas y Tailandia sostienen la industria.", "Over 700,000 workers from Vietnam, Indonesia, the Philippines and Thailand sustain industry.", ai=22)
f("E16", [["E14"]], 10, "Tourism_is_our_oil", [ECO], [money(0.07), tidea("mdr_twn_mainland_tourists", 730)],
  "Turismo masivo", "Mass Tourism",
  "De 2,6 millones de visitantes en 2000 a 11,8 millones en 2019: la mitad de China.", "From 2.6 million visitors in 2000 to 11.8 million in 2019: half from China.", avail="date > 2008.7.1", ai=20)
f("E17", [["E15"]], 10, "focus_generic_industrial_experts", [ECO, IND], [idea("mdr_twn_five_plus_two"), tech("CAT_industry", 0.15)],
  "Las industrias 5+2", "The 5+2 Industries",
  "En 2016 Tsai promueve maquinaria inteligente, defensa, energías verdes y agricultura nueva.", "In 2016 Tsai promotes smart machinery, defence, green energy and new agriculture.", avail="date > 2016.6.1", ai=aim(25, (1.4, GREEN)))
f("E18", [["E17"]], 10, "construct_factory", [ECO, IND], [build(TXG, "industrial_complex"), build(TNN, "industrial_complex"), money(0.07)],
  "Regreso de los taishang", "Taishang Reshoring",
  "Desde 2019 el plan «Invertir en Taiwán» atrae un billón de dólares taiwaneses.", "From 2019 the «Invest Taiwan» scheme draws NT$1 trillion.", avail="date > 2019.1.1", ai=aim(25, (1.4, GREEN)))
f("E19", [["E17"]], 10, "Generic_Railroads", [ECO, EXP], [build(HUA, "infrastructure"), build(TXG, "infrastructure"), money(-0.07)],
  "Infraestructura de futuro", "Forward-Looking Infrastructure",
  "En 2017 se invierten NT$840.000 millones en ferrocarriles, energía verde y digital.", "In 2017 NT$840 billion go into railways, green energy and digital networks.", avail="date > 2017.3.1", ai=aim(22, (1.4, GREEN)))
f("E20", [["E7"]], 10, "focus_generic_currency_reforms", [ECO], [money(0.07), growth()],
  "Impuesto y banca central", "Tax and Central Bank",
  "Un impuesto de sociedades de 17% y un dólar taiwanés fuerte, que cuida los chips.", "A 17% corporate tax and a strong Taiwan dollar, which guards the chips.", avail="date > 2010.1.1", ai=20)
f("E21", [["E7"]], 10, "focus_generic_financial_agreement", [ECO, DIP], [pop("USA", 15), money(0.05)],
  "Fintech y bancos digitales", "Fintech and Digital Banks",
  "Un espacio de pruebas desde 2018 y tres bancos solo digitales en 2020.", "A regulatory sandbox since 2018 and three digital-only banks in 2020.", avail="date > 2018.4.1", ai=20)
f("E22", [["E9"]], 10, "Generic_Maritime", [ECO, IND], [build(KHH, "industrial_complex"), money(0.05)],
  "Puerto de Kaohsiung", "The Port of Kaohsiung",
  "Evergreen, Yang Ming y Wan Hai mueven millones de contenedores desde el cuarto mayor puerto del mundo.", "Evergreen, Yang Ming and Wan Hai move millions of containers from one of the world's biggest ports.", ai=25)
f("E23", [["E9"]], 10, "focus_generic_offshore_oil_rig", [ECO, IND], [idea("mdr_twn_petrochem"), build(TNN, "industrial_complex")],
  "Petroquímica de Mailiao", "Mailiao Petrochemicals",
  "La Formosa Petrochemical Corporation levanta el sexto cracker de nafta, uno de los mayores del mundo.", "Formosa Petrochemical raises its sixth naphtha cracker, one of the world's biggest.", avail="date > 2000.6.1", ai=22)
f("E24", [["E9"]], 10, "focus_generic_steel_mill", [ECO, IND], [build(KHH, "industrial_complex"), money(0.05)],
  "China Steel", "China Steel Corporation",
  "El mayor acerista de la isla vende acero a la industria de máquinas y autos.", "The island's biggest steelmaker sells steel to machinery and car industries.", ai=22)
f("E25", [["E6"]], 10, "Generic_Cotton_Farming", [ECO], [tech("CAT_industry", 0.15), money(0.05)],
  "Bicicletas y máquinas herramienta", "Bicycles and Machine Tools",
  "Giant y Merida, y los fabricantes de máquinas de Taichung, venden cadenas de valor enteras.", "Giant and Merida, and Taichung's machine makers, sell whole value chains.", ai=20)
f("E26", [["E18"]], 10, "focus_generic_american_investments", [ECO, DIP], [pop("USA", 25), money(0.07)],
  "Iniciativa comercial con EE. UU.", "The US–Taiwan Trade Initiative",
  "En junio de 2022 comienza la Iniciativa del Siglo XXI: aduanas, normas y comercio digital.", "In June 2022 the 21st-Century Initiative begins: customs, standards and digital trade.", avail="date > 2022.6.1", ai=25)
f("E27", [["E26"]], 10, "IMF_Bailout_Focus_Icon", [ECO, STA], [tidea("mdr_twn_us_tariffs", 730), money(-0.09)],
  "Los aranceles de 2025", "The 2025 Tariffs",
  "Washington grava las exportaciones; Taiwán promete invertir más y comprar más.", "Washington taxes exports; Taiwan pledges to invest and buy more.", avail="date > 2025.4.1", ai=25)
f("E28", [["E27"]], 10, "focus_generic_reorient_production", [ECO, DIP], [pop("USA", 15), growth()],
  "Acuerdo de inversión con EE. UU.", "Investment Deal With the US",
  "Una promesa de cientos de miles de millones a cambio de aranceles menores.", "A pledge of hundreds of billions in exchange for lower tariffs.", avail="date > 2025.6.1", ai=22)
f("E29", [["E18"], ["E19"]], 10, "focus_generic_full_employment", [ECO, STA], [growth(), stab(0.03)],
  "Pleno empleo", "Full Employment",
  "El desempleo baja a 3,4%, menos que casi todo el mundo; faltan trabajadores.", "Unemployment falls to 3.4%, lower than almost everyone; workers are short.", avail="date > 2018.1.1", ai=22)
f("E30", [["E2"]], 10, "focus_generic_stockpile_currency", [ECO, EXP], [money(0.09), pp(-11)],
  "Fondo de desarrollo nacional", "National Development Fund",
  "Un fondo estatal que invierte en TSMC y otras firmas clave.", "A state fund that invests in TSMC and other key firms.", ai=20)
f("E31", [["E29"], ["E28"]], 10, "economic_community", [ECO], [growth(), idea("mdr_twn_five_plus_two")],
  "La economía de 800.000 millones", "The 800-Billion Economy",
  "El PIB supera los 800.000 millones de dólares con chips y servidores como motor.", "GDP exceeds 800 billion dollars with chips and servers as the engine.")
