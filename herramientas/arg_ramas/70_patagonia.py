# Patagonia and Antarctica branch (T): the south, Tierra del Fuego, Chile border, the Argentine Antarctic sector.
# Antarctic states (1271, 1272) exist only on the Realpolitik map: effects use antarctic(). Runs inside make_argentina.py.
idea_def("mdr_arg_patagonia_desarrollo", "ARG_invest_in_roads", {"productivity_growth_modifier": 0.004, "stability_factor": 0.02},
         "Desarrollo patagónico", "Patagonian Development", "Rutas, gas y turismo para uno de los territorios más vacíos del continente.", "Roads, gas and tourism for one of the emptiest territories on the continent.")
idea_def("mdr_arg_fueguino", "generic_trade", {"productivity_growth_modifier": 0.003, "tax_gain_multiplier_modifier": -0.01},
         "Régimen fueguino", "Fuegian Regime", "Beneficios fiscales para ensamblar electrónicos en Río Grande.", "Tax breaks to assemble electronics in Río Grande.")
idea_def("mdr_arg_aluar", "ARG_resource_extration_focus", {"productivity_growth_modifier": 0.003, "tax_gain_multiplier_modifier": 0.02},
         "Aluar", "Aluar", "La fundición de aluminio de Puerto Madryn, con la energía de Futaleufú.", "The Puerto Madryn aluminium smelter, powered by Futaleufú.")
idea_def("mdr_arg_turismo_sur", "generic_trade", {"tax_gain_multiplier_modifier": 0.02, "stability_factor": 0.01},
         "Turismo del sur", "Southern Tourism", "El Perito Moreno, Ushuaia y Bariloche reciben más de dos millones de visitantes.", "The Perito Moreno, Ushuaia and Bariloche receive over two million visitors.")
idea_def("mdr_arg_mapuche", "generic_protest", {"stability_factor": -0.02, "political_power_gain": 0.01},
         "Reclamos mapuches", "Mapuche Claims", "Comunidades que reclaman tierras en Río Negro, Chubut y Neuquén.", "Communities claiming land in Río Negro, Chubut and Neuquén.")
idea_def("mdr_arg_antartida", "antarctic_research", {"research_speed_factor": 0.03, "political_power_gain": 0.03},
         "Sector antártico argentino", "Argentine Antarctic Sector", "Seis bases permanentes y una historia de presencia desde 1904.", "Six permanent bases and a presence since 1904.")
idea_def("mdr_arg_polo_antartico", "generic_trade", {"productivity_growth_modifier": 0.002, "research_speed_factor": 0.02},
         "Polo logístico antártico", "Antarctic Logistics Hub", "Ushuaia gestiona barcos, vuelos y proveedores hacia el continente helado.", "Ushuaia handles ships, flights and suppliers for the icy continent.")
idea_def("mdr_arg_tratado_antartico", "antarctic_research", {"stability_factor": 0.01, "political_power_gain": 0.02},
         "Tratado Antártico", "Antarctic Treaty", "La soberanía queda congelada: ciencia y paz primero.", "Sovereignty is frozen: science and peace first.")

f("T1", [], 5, "focus_ARG_improve_patagonia", [ECO], [idea("mdr_arg_patagonia_desarrollo"), build(PATA, "infrastructure")],
  "La Patagonia olvidada", "Forgotten Patagonia", "Casi un tercio del territorio con el 5% de la población.",
  "Nearly a third of the territory with 5% of the population.", ai=35)
h("T2", [["T1"]], "free_economic_zones", [ECO, IND], [idea("mdr_arg_fueguino"), build(TDF, "industrial_complex")],
  "El régimen de Tierra del Fuego", "The Tierra del Fuego Regime", "Desde 1972 la ley 19.640 exime de impuestos y atrae a ensambladoras de electrónicos a Río Grande.",
  "Since 1972 Law 19,640 exempts taxes and attracts electronics assemblers to Río Grande.", ai=30)
h("T3", [["T1"]], "industry", [ECO, IND], [idea("mdr_arg_aluar"), build(PATA, "industrial_complex")],
  "Aluar y Puerto Madryn", "Aluar and Puerto Madryn", "El aluminio argentino se produce con la hidroelectricidad de Futaleufú.",
  "Argentine aluminium is made with Futaleufú hydropower.", ai=30)
h("T4", [["T1"]], "economic_tourism", [ECO], [idea("mdr_arg_turismo_sur"), build(PATA, "infrastructure")],
  "Calafate, Ushuaia y Bariloche", "Calafate, Ushuaia and Bariloche", "El Perito Moreno y el fin del mundo atraen turistas de todo el planeta.",
  "The Perito Moreno and the end of the world draw tourists from across the planet.", ai=30)
h("T5", [["T1"]], "focus_generic_improve_roads", [ECO, EXP], [build(PATA, "infrastructure", 2), pp(11)],
  "La Ruta 40", "Route 40", "La carretera más larga del país une la cordillera de punta a punta.",
  "The country's longest road runs along the Andes from end to end.", ai=25)
h("T6", [["T5"]], "build_new_airports", [ECO], [build(PATA, "air_base"), build(TDF, "air_base")],
  "Aeropuertos del sur", "Southern Airports", "Pistas en El Calafate, Ushuaia y Río Gallegos para el turismo y los vuelos antárticos.",
  "Airstrips at El Calafate, Ushuaia and Río Gallegos for tourism and Antarctic flights.", ai=25)
h("T7", [["T1"]], "Generic_Redraw_Borders", [DIP], [opin("CHL", "mdr_arg_rel_25"), pp(17)],
  "Hielos Continentales y Laguna del Desierto", "Southern Ice Fields and Laguna del Desierto", "Los límites con Chile quedan cerrados: 1994 por arbitraje y 1998 por acuerdo.",
  "The limits with Chile are settled: 1994 by arbitration and 1998 by agreement.", ai=30)
h("T8", [["T7"]], "Generic_Child_Soldiers", [ECO, DIP], [build(CUYO, "infrastructure"), opin("CHL", "mdr_arg_rel_15")],
  "El Paso de Agua Negra y los corredores bioceánicos", "Agua Negra Pass and the Bioceanic Corridors", "Túneles y rutas que unen el Atlántico con los puertos chilenos del Pacífico.",
  "Tunnels and roads linking the Atlantic with Chile's Pacific ports.", ai=25)
h("T9", [["T7"]], "focus_ARG_pan_american_cooperation", [DIP, MIL], [exp(3), opin("CHL", "mdr_arg_rel_15")],
  "Cooperación militar con Chile", "Military Cooperation With Chile", "Ejercicios conjuntos y la patrulla antártica naval combinada con Chile.",
  "Joint drills and the combined Antarctic naval patrol with Chile.", ai=25)
h("T10", [["T1"]], "focus_generic_mineral_prospecting", [ECO], [oil(PATA, 2), money(0.4)],
  "Comodoro Rivadavia, capital del petróleo", "Comodoro Rivadavia, Oil Capital", "El primer yacimiento del país sigue produciendo después de más de un siglo.",
  "The country's first field keeps producing after more than a century.", ai=25)
h("T11", [["T1"]], "Generic_Religious_Unity", [STA], [stab(0.02), pp(11)],
  "Los galeses del Chubut", "The Welsh of Chubut", "Trelew y Gaiman conservan la lengua y el té de 1865.",
  "Trelew and Gaiman keep the language and tea of 1865.", ai=15)
h("T12", [["T11"]], "Generic_Cincinnatus", [ENV, ECO], [stab(0.02), money(0.3)],
  "Parque marino Banco Burdwood", "Burdwood Bank Marine Park", "La primera área marina protegida de aguas profundas, en 2013.",
  "The first deep-sea marine protected area, in 2013.", avail="date > 2013.1.1", ai=20)
h("T13", [["T1"]], "Generic_Partisan", [STA, INT], [idea("mdr_arg_mapuche"), stab(-0.01)],
  "Los pueblos originarios del sur", "Native Peoples of the South", "La ley 26.160 suspende desalojos y ordena relevar las tierras mapuches.",
  "Law 26,160 suspends evictions and orders a survey of Mapuche land.", avail="date > 2006.11.1", ai=20)
h("T14", [["T13"]], "Generic_Colonial_Army", [INT], [stab(0.02), pp(11)],
  "Diálogo con las comunidades", "Dialogue With the Communities", "Mesas de tierras con las comunidades de la cordillera.",
  "Land roundtables with the Andean communities.", ai=15)
h("T15", [["T4"]], "Generic_Hedonism", [ECO], [money(0.6), stab(0.01)],
  "Los Glaciares y el turismo de naturaleza", "Los Glaciares and Nature Tourism", "Parques nacionales de clase mundial con ingresos para el sur.",
  "World-class national parks with revenue for the south.", ai=20)
h("T16", [["T3"]], "Generic_Colonial_Soldier", [ECO, EXP], [build(PATA, "industrial_complex"), money(0.4)],
  "El puerto de Puerto Madryn", "The Port of Puerto Madryn", "Aluminio, pesca y turismo exigen más muelle.",
  "Aluminium, fishing and tourism need more quay.", ai=20)
h("T17", [["T2"]], "industry_civilian", [IND], [build(TDF, "industrial_complex"), money(0.4)],
  "Polo electrónico de Río Grande", "Río Grande Electronics Hub", "Celulares y televisores armados con piezas importadas.",
  "Phones and TVs assembled from imported parts.", ai=20)
# Antarctica
h("T20", [["T1"]], "antarctica", [DIP], [idea("mdr_arg_antartida"), antarctic(claim(PENIN))],
  "La Antártida Argentina", "Argentine Antarctica", "Un sector entre los 25° y 74° de longitud oeste, con presencia permanente desde 1904.",
  "A sector between 25° and 74° west, with a permanent presence since 1904.", ai=35)
h("T21", [["T20"]], "focus_ARG_air_force", [DIP, MIL], [exp(3), pp(17)],
  "Marambio y Esperanza", "Marambio and Esperanza", "La base con pista de aterrizaje y la pequeña población con escuela.",
  "The base with an airstrip and the small settlement with a school.", ai=30)
h("T22", [["T20"]], "Generic_Colonial_Soldiers", [ECO, DIP], [idea("mdr_arg_polo_antartico"), build(TDF, "infrastructure")],
  "Ushuaia, puerta de la Antártida", "Ushuaia, Gateway to Antarctica", "Un polo logístico para vuelos y buques que parten hacia la Península.",
  "A logistics hub for flights and ships leaving for the Peninsula.", avail="date > 2013.1.1", ai=30)
h("T23", [["T20"]], "Generic_Intelligence_Gathering", [RES], [pp(11), exp(1)],
  "El Instituto Antártico Argentino", "The Argentine Antarctic Institute", "El más antiguo del mundo en ciencia polar, creado en 1951.",
  "The world's oldest in polar science, created in 1951.", ai=25)
h("T24", [["T21"]], "Generic_Naval_Helicopter", [NAV, DIP], [exp(3), pp(11)],
  "Rompehielos y logística", "Icebreaker and Logistics", "Una campaña antártica de verano cada año.",
  "An Antarctic summer campaign each year.", ai=25)
h("T25", [["T21"]], "Generic_Outside_Aid", [DIP, RES], [antarctic(claim(COATS)), pp(17)],
  "Belgrano II y la Tierra de Coats", "Belgrano II and Coats Land", "La base más austral, a 1.300 km del Polo, sobre el mar de Weddell.",
  "The southernmost base, 1,300 km from the Pole, on the Weddell Sea.", ai=20)
h("T26", [["T22"]], "Generic_Command_Power", [DIP], [idea("mdr_arg_tratado_antartico"), pp(23)],
  "Sede del Tratado Antártico", "Host of the Antarctic Treaty Meeting", "Buenos Aires organiza la reunión consultiva y ordena la ciencia y el turismo.",
  "Buenos Aires hosts the consultative meeting and sets order on science and tourism.", avail="date > 2012.1.1", ai=25)
h("T27", [["T26"]], "Generic_Naval_Treaty", [DIP], [opin("CHL", "mdr_arg_rel_15"), opin("ENG", "mdr_arg_rel_15"), pp(11)],
  "Superposición de reclamos", "Overlapping Claims", "Argentina, Chile y el Reino Unido reclaman la Península: el tratado congela la disputa.",
  "Argentina, Chile and the UK claim the Peninsula: the treaty freezes the dispute.", ai=25)
h("T28", [["T22"]], "Canned_Fish", [ECO, ENV], [money(0.3), stab(0.01)],
  "Kril y la CCRVMA", "Krill and CCAMLR", "El país participa en las cuotas de pesca del Océano Austral.",
  "The country takes part in Southern Ocean fishing quotas.", ai=20)
h("T29", [["T22"]], "Generic_Pilots", [MIL, DIP], [exp(3), opin("USA", "mdr_arg_rel_15")],
  "Base Naval Integrada Ushuaia", "Ushuaia Integrated Naval Base", "Un proyecto para un puerto estratégico en el estrecho de Drake, con apoyo de EE. UU.",
  "A project for a strategic port on the Drake Passage, with US support.", avail="date > 2024.1.1", ai=aim(10, (2, rp(16)), (0.2, rp(6))))
h("T30", [["T21"]], "Generic_Infantry_Training", [MIL, RES], [exp(2), pp(11)],
  "Bases temporales de verano", "Summer Temporary Bases", "Refugios en Petrel, Brown y San Martín para ampliar la presencia.",
  "Shelters at Petrel, Brown and San Martín to widen the presence.", ai=20)
