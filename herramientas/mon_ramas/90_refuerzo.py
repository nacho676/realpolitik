# Last pass: extra focuses on every branch so each one reaches a good size.
# politics
f("P22", [["P3"]], 10, "focus_generic_improve_the_administration", [POL, INT], [stab(0.02), pp(13)],
  "Gobiernos locales", "Local Governments", "Cada aimag elige su propio Jural.", "Every aimag elects its own Khural.")
f("P23", [["P22"]], 10, "focus_generic_commission", [POL, EXP], [stab(0.02), corr_down()],
  "Presupuestos participativos", "Participatory Budgets", "Los vecinos deciden una parte del gasto local.", "Residents decide part of local spending.")
f("P24", [["P13"]], 10, "economic_blue_print", [POL, ECO], [money(0.05), stab(0.02)],
  "Registro de propiedad y catastro", "Property Registry and Cadastre", "Cada terreno con dueño y título.", "Every plot with an owner and a title.")
f("P25", [["P16"]], 10, "Generic_Corporatism", [POL, COR], [corr_down(), pp(11)],
  "Financiamiento público de partidos", "Public Party Funding", "Menos dinero oscuro en las campañas.", "Less dark money in campaigns.")
f("P26", [["P25"]], 10, "Generic_Political_Killing", [POL, COR], [corr_down(), stab(0.02)],
  "Comisión de ética del Gran Jural", "Great Khural Ethics Committee", "Reglas y sanciones para los diputados.", "Rules and sanctions for deputies.")
f("P27", [["P5"]], 10, "focus_generic_freedom_council", [POL], [stab(0.03), pp(17)],
  "Pacto de gobernabilidad", "Governability Pact", "Los dos grandes partidos acuerdan las reglas básicas.", "The two big parties agree on the basic rules.")
f("P28", [["P27"]], 10, "focus_generic_election", [POL], [pp(13), stab(0.02)],
  "Elecciones presidenciales en dos vueltas", "Two-Round Presidential Elections", "Un presidente con la mayoría del país.", "A president with the country's majority.")
# economy
f("E67", [["E1"]], 10, "economic_comitee", [ECO, POL], [pp(11), corr_down()],
  "Agencia de minerales y petróleo", "Minerals and Petroleum Authority", "Un organismo propio para licencias y concursos.", "A body of our own for licences and tenders.")
f("E68", [["E67"]], 10, "economic_it", [ECO, COR], [corr_down(), money(0.03)],
  "Catastro minero en línea", "Online Mining Cadastre", "Cada licencia a la vista de todos.", "Every licence in plain sight.", avail="date > 2006.1.1")
f("E69", [["E68"]], 10, "focus_generic_land_reclamation", [ECO, ENV], [stab(0.02), money(-0.05)],
  "Ley de zonas protegidas de la minería", "Law Banning Mining at Water Sources", "Sin minas en nacimientos de ríos ni bosques.", "No mines at river sources or in forests.", avail="date > 2009.6.1")
f("E70", [["E69"]], 10, "Generic_Working_Class_Family", [ECO, INT], [stab(0.03), pp(11)],
  "Formalizar a los mineros artesanales", "Formalising Artisanal Miners", "Decenas de miles de buscadores de oro con permiso y seguro.", "Tens of thousands of gold prospectors with permits and insurance.")
f("E71", [["E13"]], 10, "Generic_Hammer_Star", [ECO], [money(0.07), build(E, "industrial_complex")],
  "El oro de Boroo", "Boroo Gold", "Una mina de oro a cielo abierto en Selenge.", "An open-pit gold mine in Selenge.", avail="date > 2004.1.1")
f("E72", [["E71"]], 10, "focus_generic_stockpile_currency", [ECO], [money(0.11), stab(0.02)],
  "Compras de oro del banco central", "Central Bank Gold Purchases", "El Banco de Mongolia compra el oro local.", "The Bank of Mongolia buys the local gold.", avail="date > 2013.1.1")
f("E73", [["E57"]], 10, "focus_generic_arms_trade", [ECO], [money(0.09), pp(11)],
  "Contrato de carbón a largo plazo", "Long-Term Coal Contract", "Compradores fijos para tres décadas.", "Fixed buyers for three decades.")
# steppe
f("S48", [["S34"]], 10, "Generic_Maritime", [ENV, ECO], [stab(0.02), money(0.03)],
  "Protección del lago Khövsgöl", "Protecting Lake Khövsgöl", "El lago más profundo del país, con reglas para visitantes.", "The country's deepest lake, with rules for visitors.")
f("S49", [["S48"]], 10, "Generic_Veggies", [ECO], [money(0.03), stab(0.02)],
  "Piscicultura y pesca sostenible", "Fish Farming and Sustainable Fishing", "Peces de agua fría en criaderos nuevos.", "Cold-water fish in new hatcheries.")
f("S50", [["S25"]], 10, "focus_generic_welfare", [ECO, INT], [stab(0.03), money(-0.03)],
  "Seguro de ingresos para pastores", "Income Insurance for Herders", "Un pago cuando el invierno mata más de la mitad del rebaño.", "A payment when winter kills more than half the herd.")
f("S51", [["S50"]], 10, "Generic_Socialist_Man", [INT], [stab(0.03), pp(11)],
  "Pensión del pastor", "Herder's Pension", "Una pensión mínima para quienes viven sobre el caballo.", "A minimum pension for those who live on horseback.")
f("S52", [["S46"]], 10, "focus_generic_field_hostpital", [INT], [stab(0.03), man(2000)],
  "Médicos móviles para los nómadas", "Mobile Doctors for the Nomads", "Camionetas con consultorio que siguen a los campamentos.", "Vans with a clinic that follow the camps.")
f("S53", [["S35"]], 10, "focus_generic_camel_corps", [ENV, INT], [stab(0.02), pp(11)],
  "Reserva de caballos de Hustai", "Hustai Horse Reserve", "Una manada de takhi que vuelve al valle de Tuul.", "A herd of takhi that returns to the Tuul valley.")
# infrastructure
f("N51", [["N6"]], 10, "economic_nationalisation", [IND, ECO], [money(0.05), growth()],
  "Concesiones al sector privado", "Concessions to the Private Sector", "Peajes y mantenimiento con empresas privadas.", "Tolls and maintenance with private firms.")
f("N52", [["N30"]], 10, "Generic_Espionage02", [RES, STA], [stab(0.02), pp(13)],
  "Ciberseguridad del Estado", "State Cybersecurity", "Un centro que vigila las redes públicas.", "A centre that watches public networks.")
f("N53", [["N12"]], 10, "construction_engineering", [IND, INT], [stab(0.02), build(E, "rail_terminal")],
  "Estaciones modernas", "Modern Stations", "Terminales nuevas en Ulán Bator, Darkhan y Erdenet.", "New terminals in Ulaanbaatar, Darkhan and Erdenet.")
f("N54", [["N25"]], 10, "focus_generic_hydroelectric_energy", [IND, ENV], [build(W, "renewable_energy_infra"), stab(0.02)],
  "Minicentrales hidroeléctricas", "Small Hydropower Plants", "Electricidad para aldeas lejos de la red.", "Power for villages far from the grid.")
f("N55", [["N47"]], 10, "Great_northern_railway", [IND, ECO], [build(E, "rail_terminal"), money(0.05)],
  "Zona logística de Zamyn-Üüd", "Zamyn-Üüd Logistics Zone", "Un puerto seco en la frontera con China.", "A dry port on the Chinese border.")
# third neighbour
f("X47", [["X30"]], 10, "focus_generic_university_3", [FOR, RES], [pp(13), stab(0.02)],
  "Universidad germano-mongola", "German-Mongolian University", "Un campus con títulos de dos países.", "A campus with degrees from two countries.")
f("X48", [["X29"]], 10, "focus_generic_agricultural_subsidies", [FOR, ECO], [money(0.05), stab(0.01)],
  "Normas europeas para la carne", "European Meat Standards", "Mataderos con sello para exportar a la UE.", "Slaughterhouses certified to export to the EU.")
f("X49", [["X24"]], 10, "Generic_Liberation", [FOR], [pp(29), stab(0.02)],
  "Un puesto en el Consejo de Seguridad", "A Seat on the Security Council", "Mongolia presenta su candidatura.", "Mongolia presents its candidacy.")
f("X50", [["X19"]], 10, "Generic_Italy", [FOR, ECO], [stab(0.02), opin("JAP", "mdr_mon_rel_15")],
  "Ciudades hermanas con Japón", "Sister Cities with Japan", "Hiroshima, Osaka y Sapporo con sus pares mongoles.", "Hiroshima, Osaka and Sapporo with their Mongolian counterparts.")
# armed forces
f("M48", [["M22"]], 10, "Generic_Support_Equipment", [ARM], [stab(0.02), exp(5)],
  "Entrenamiento médico con la OTAN", "Medical Training with NATO", "Médicos militares con cursos de campo.", "Military doctors with field courses.")
f("M49", [["M18"]], 10, "focus_generic_commission", [ARM], [exp(10), pp(11)],
  "Academia militar", "Military Academy", "Oficiales formados en Ulán Bator.", "Officers trained in Ulaanbaatar.")
f("M50", [["M31"]], 10, "Generic_Mortar", [AIR], [exp(10), stab(0.01)],
  "Defensa aérea integrada", "Integrated Air Defence", "Radares y misiles conectados en una sola red.", "Radars and missiles tied into a single network.")
f("M51", [["M28"]], 10, "Generic_Transport_Helicopter", [ARM, ENV], [stab(0.02), pp(11)],
  "Brigada de incendios forestales", "Wildfire Brigade", "Helicópteros y brigadas para los bosques del norte.", "Helicopters and crews for the northern forests.")
# identity and world
f("I29", [["I13"]], 10, "Generic_Cult_of_Reason", [INT], [stab(0.02), pp(13)],
  "Día de Gengis Kan", "Chinggis Khaan Day", "Una fiesta nacional para el fundador.", "A national holiday for the founder.")
f("I30", [["I16"]], 10, "Generic_Public_Works", [INT], [stab(0.02), pp(11)],
  "Salón del Gran Estado", "Hall of the Great State", "Un palacio de gobierno con el trono de Gengis.", "A government palace with Chinggis's throne.")
f("I31", [["I17"]], 10, "Generic_Divine_Right", [INT], [stab(0.02), pp(13)],
  "El museo de Zanabazar", "The Zanabazar Museum", "El escultor-santo y su obra.", "The sculptor-saint and his works.")
f("G38", [["G22"]], 10, "Generic_Female_Spies", [FOR], [pp(13), stab(0.01)],
  "Casas de cultura mongola", "Mongolian Culture Houses", "Un centro cultural en cada ciudad con mongoles.", "A cultural centre in every city with Mongols.")
f("G39", [["G29"]], 10, "focus_generic_land_redistribution", [POL, INT], [stab(0.02), pp(13)],
  "Registro de pastizales imperiales", "Imperial Pasture Registry", "Un catastro único de la estepa.", "A single cadastre of the steppe.")
f("G40", [["G33"]], 10, "Generic_Military_Equipment", [MIL], [exp(15), ws(0.03)],
  "El desfile de los tumenes", "The Tumen Parade", "Diez mil jinetes por Karakórum.", "Ten thousand riders through Karakorum.")
# culture
f("K45", [["K31"]], 10, "Generic_Loadsamoney", [ECO, INT], [money(0.05), stab(0.02)],
  "Mercado de artesanías", "Handicraft Market", "Fieltro, plata y cachemira con sello de origen.", "Felt, silver and cashmere with a label of origin.")
f("K46", [["K7"]], 10, "focus_generic_horse_studs", [INT], [stab(0.02), pp(11)],
  "Hípica regulada", "Regulated Horse Racing", "Reglas y federación para las carreras.", "Rules and a federation for racing.")
f("K47", [["K13"]], 10, "Generic_Imperial_Eagle", [INT, ECO], [money(0.03), pp(13)],
  "Museo del Gengis Kan", "The Chinggis Khan Museum", "Un complejo con una estatua de acero.", "A complex with a steel statue.")
f("K48", [["K47"]], 10, "focus_generic_diverse_army", [INT], [stab(0.02), pp(11)],
  "Escuela de equitación", "Riding School", "Para que los niños de la ciudad aprendan a montar.", "So city children learn to ride.")
