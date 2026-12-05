# New branch N: infrastructure and cities (roads, rails, air, power, digital state, Ulaanbaatar and the provincial cities).
shortcut("N", "N1", "Infraestructura y ciudades", "Infrastructure and Cities")
shortcut("NE", "N16", "Energía", "Energy")

idea_def("mdr_mon_millennium_road", "PRC_urbanization_idea", {"productivity_growth_modifier": 0.003, "stability_factor": 0.02},
         "Camino del Milenio", "Millennium Road", "Una ruta asfaltada de este a oeste que une las provincias.", "A paved east-west road that ties the provinces together.")
idea_def("mdr_mon_e_government", "CZE_reform_of_the_ministries_idea", {"political_power_factor": 0.05, "stability_factor": 0.02},
         "Gobierno electrónico", "E-Government", "Trámites, impuestos y registros por internet.", "Procedures, taxes and registries online.")
idea_def("mdr_mon_green_grid", "economic_motivated_mining", {"productivity_growth_modifier": 0.004, "stability_factor": 0.02},
         "Red verde del Gobi", "Gobi Green Grid", "Viento y sol del desierto conectados a la red nacional.", "Desert wind and sun connected to the national grid.")
idea_def("mdr_mon_coal_power", "bul_nationalized_industry", {"productivity_growth_modifier": 0.003, "stability_factor": -0.01},
         "Electricidad a carbón", "Coal Power", "Energía barata y abundante, con humo.", "Cheap, plentiful power, with smoke.")
idea_def("mdr_mon_transit_bridge", "west_east_rivalry_balanced", {"tax_gain_multiplier_modifier": 0.04, "stability_factor": 0.02},
         "Puente terrestre de Eurasia", "Eurasian Land Bridge", "Trenes y camiones que cruzan el país entre Rusia y China.", "Trains and trucks crossing the country between Russia and China.")
idea_def("mdr_mon_connected", "national_unity", {"productivity_growth_modifier": 0.006, "stability_factor": 0.04, "political_power_gain": 0.04},
         "Una Mongolia conectada", "A Connected Mongolia", "Caminos, rieles, red eléctrica y fibra llegan a cada provincia.", "Roads, rails, power grid and fibre reach every province.")

f("N1", [], 5, "construct_infrastructure", [IND, ECO], [build(E, "infrastructure"), build(W, "infrastructure"), pp(19)],
  "Plan de infraestructura nacional", "National Infrastructure Plan", "Un país del tamaño de Europa occidental con 3 millones de habitantes necesita un plan.", "A country the size of Western Europe with 3 million people needs a plan.", ai=aim(30))

# roads
f("N2", [["N1"]], 10, "economic_roads_new", [IND], [idea("mdr_mon_millennium_road"), build(E, "infrastructure")],
  "El Camino del Milenio", "The Millennium Road", "El proyecto de 2000 para una ruta este-oeste de unos 2.600 kilómetros.", "The 2000 project for an east-west road of about 2,600 kilometres.")
f("N3", [["N2"]], 10, "focus_generic_improve_roads", [IND], [build(W, "infrastructure"), stab(0.02)],
  "Asfaltar el oeste", "Paving the West", "Bayan-Ölgii y Khovd dejan de quedar aislados en el invierno.", "Bayan-Ölgii and Khovd stop being cut off in winter.")
f("N4", [["N2"]], 10, "focus_generic_improve_roads", [IND, FOR], [build(E, "infrastructure"), opin("CHI", "mdr_mon_rel_15")],
  "Corredor asiático AH3", "Asian Highway AH3", "Un tramo de la red de carreteras de Asia hacia China.", "A stretch of the Asian road network toward China.")
f("N5", [["N3"], ["N4"]], 10, "construction3", [IND, ECO], [money(0.05), growth()],
  "Autopistas de peaje", "Toll Motorways", "Ulán Bator–Darkhan en cuatro carriles pagados por quienes la usan.", "Ulaanbaatar–Darkhan in four lanes paid for by those who use it.")
f("N6", [["N5"]], 10, "construction_buldozer", [IND], [stab(0.02), money(-0.05)],
  "Puentes y mantenimiento", "Bridges and Maintenance", "Un presupuesto fijo para que los caminos no se rompan en los inviernos.", "A fixed budget so the roads do not break in winter.")

# rails
f("N7", [["N1"]], 10, "Generic_Railroads", [IND, FOR], [build(E, "rail_terminal"), opin("SOV", "mdr_mon_rel_15")],
  "Modernizar el Transmongoliano", "Modernising the Trans-Mongolian", "La línea que une Ulán Bator con Rusia, en manos mixtas de los dos países.", "The line that joins Ulaanbaatar to Russia, in joint hands of the two countries.")
f("N8", [["N7"]], 10, "economic_railroads", [IND, ECO], [build(E, "infrastructure", 2), money(0.07)],
  "Ferrocarril de Tavan Tolgoi", "The Tavan Tolgoi Railway", "Una línea desde el carbón del Gobi hasta la frontera china.", "A line from the Gobi coal to the Chinese border.", avail="date > 2008.1.1")
f("N9", [["N8"]], 10, "focus_generic_supply_line", [IND, FOR], [build(E, "rail_terminal"), money(0.07)],
  "Conexión a Gashuunsukhait", "The Gashuunsukhait Link", "Los vagones de carbón cruzan la frontera por riel, no por camión.", "Coal wagons cross the border by rail, not by truck.", avail="date > 2018.1.1")
f("N10", [["N7"]], 10, "focus_generic_railroad", [IND], [build(E, "infrastructure"), stab(0.02)],
  "Ferrocarril del este", "The Eastern Railway", "Una línea hasta Choibalsan y la frontera con Rusia en Ereentsav.", "A line to Choibalsan and the Russian border at Ereentsav.")
f("N11", [["N10"]], 10, "construction4", [IND, INT], [stab(0.03), pp(19)],
  "Metro de Ulán Bator", "Ulaanbaatar Metro", "La capital pierde horas en atascos; el subsuelo queda para los trenes.", "The capital loses hours in jams; the underground is for trains.", avail="date > 2015.1.1")
f("N12", [["N7"]], 10, "Generic_Train", [IND, INT], [growth(), stab(0.02)],
  "Trenes de pasajeros rápidos", "Fast Passenger Trains", "Ulán Bator–Darkhan–Erdenet en la mitad del tiempo.", "Ulaanbaatar–Darkhan–Erdenet in half the time.")

# air
f("N13", [["N1"]], 10, "generic_airport_icon", [IND, ECO], [build(E, "infrastructure"), pp(23)],
  "El aeropuerto Chinggis Khaan", "Chinggis Khaan Airport", "Un aeropuerto nuevo en el valle de Khushig, lejos del smog de la capital.", "A new airport in the Khushig Valley, far from the capital's smog.", avail="date > 2013.1.1")
f("N14", [["N13"]], 10, "economic_avia_industry", [IND, ECO], [money(0.05), stab(0.02)],
  "Aerolíneas nacionales", "National Airlines", "MIAT y nuevas compañías unen Ulán Bator con Seúl, Tokio y Fráncfort.", "MIAT and new carriers link Ulaanbaatar with Seoul, Tokyo and Frankfurt.")
f("N15", [["N14"]], 10, "focus_generic_merchant_fleet", [ECO, FOR], [money(0.09), growth()],
  "Centro de carga Asia–Europa", "Asia–Europe Cargo Hub", "Aviones carguero que hacen escala entre los dos continentes.", "Freighters making a stop between the two continents.")

# power
f("N16", [["N1"]], 10, "Coal_Power_Plant", [IND, ECO], [build(E, "fossil_powerplant"), stab(0.02)],
  "Central térmica de Ulán Bator", "Ulaanbaatar Thermal Plant", "Calor y electricidad para la capital con carbón.", "Heat and power for the capital from coal.")
f("N17", [["N16"]], 10, "focus_generic_electrification", [IND], [build(E, "energy_infrastructure"), build(W, "energy_infrastructure")],
  "Red eléctrica del sistema central", "Central Power Grid", "Líneas hacia Erdenet, Darkhan y el sur.", "Lines to Erdenet, Darkhan and the south.")
f("N18A", [["N17"]], 10, "coal_mining_2", [IND, ECO], [idea("mdr_mon_coal_power"), build(E, "fossil_powerplant", 2)],
  "Central a carbón de Tavan Tolgoi", "Tavan Tolgoi Coal Plant", "Electricidad barata para las minas y para exportar.", "Cheap power for the mines and for export.",
  mutex=("N18B",), ai=aim(15, (2, "has_government = communism")))
f("N19A", [["N18A"]], 10, "economic_comitee", [IND, ENV], [stab(0.02), build(E, "energy_infrastructure")],
  "Filtros y torres de enfriamiento", "Filters and Cooling Towers", "Menos humo de cada chimenea.", "Less smoke from every chimney.")
f("N23", [["N19A"]], 10, "modern_refinery_industry", [IND, RES], [build(E, "synthetic_refinery"), money(0.05)],
  "Gasificación del carbón", "Coal Gasification", "Combustible líquido y gas de carbón mongol.", "Liquid fuel and gas from Mongolian coal.")
f("N18B", [["N17"]], 10, "windmills", [IND, ENV], [idea("mdr_mon_green_grid"), build(E, "renewable_energy_infra", 2)],
  "Corredor eólico y solar del Gobi", "Gobi Wind and Solar Corridor", "El mejor viento y sol de Asia, en un solo desierto.", "Some of Asia's best wind and sun, in a single desert.",
  mutex=("N18A",), ai=aim(15, (2, "has_government = democratic")))
f("N19B", [["N18B"]], 10, "focus_generic_hydroelectric_energy", [IND, ENV], [stab(0.02), build(W, "renewable_energy_infra")],
  "Baterías y almacenamiento", "Batteries and Storage", "El viento sobra de noche; hay que guardarlo para el día.", "Wind is plentiful at night; it must be stored for the day.")
f("N22", [["N19B"]], 10, "economic_prosperity", [IND, FOR], [money(0.11), opin("JAP", "mdr_mon_rel_15")],
  "Supergrid de Asia", "Asia Super Grid", "Exportar electricidad del Gobi a China, Corea y Japón.", "Export Gobi electricity to China, Korea and Japan.", avail="date > 2012.1.1")
f("N20", [["N17"]], 10, "energy_ukraine", [IND, FOR], [opin("SOV", "mdr_mon_rel_15"), money(0.05)],
  "Interconexión con Rusia", "Link with Russia", "Una línea de transmisión desde Siberia.", "A transmission line from Siberia.")
f("N21", [["N17"]], 10, "economic_un_money", [IND, FOR], [opin("CHI", "mdr_mon_rel_15"), money(0.05)],
  "Interconexión con China", "Link with China", "Una línea desde Mongolia Interior.", "A line from Inner Mongolia.")
f("N24", [["N20", "N21"]], 10, "construction_development", [IND], [stab(0.02), growth()],
  "Una red sin cortes", "A Grid Without Blackouts", "Dos conexiones y un sistema central robusto bastan para que el invierno no apague la ciudad.", "Two links and a sturdy central system keep winter from switching off the city.")
f("N25", [["N16"]], 10, "focus_generic_hydroelectric_energy", [IND, ENV], [build(W, "renewable_energy_infra"), money(0.05)],
  "Hidroeléctricas del Selenge", "Selenge Hydropower", "Egiin Gol y otras presas sobre el río que desemboca en el Baikal.", "Egiin Gol and other dams on the river flowing into Baikal.")

# digital state
f("N26", [["N1"]], 10, "economic_internet", [IND, RES], [build(E, "internet_station"), build(W, "internet_station")],
  "Fibra transcontinental", "Trans-continental Fibre", "Cable óptico a lo largo del ferrocarril.", "Optical cable along the railway.")
f("N27", [["N26"]], 10, "economic_it", [POL, INT], [idea("mdr_mon_e_government"), corr_down()],
  "e-Mongolia", "e-Mongolia", "Trámites, impuestos y registros por internet.", "Procedures, taxes and registries online.", avail="date > 2012.1.1")
f("N28", [["N27"]], 10, "cyber_server_pope", [POL, RES], [stab(0.02), pp(17)],
  "Identidad y firma digital", "Digital Identity and Signature", "Cada ciudadano, con una identidad digital única.", "Every citizen with a single digital identity.")
f("N29", [["N27"]], 10, "economic_robots", [ECO, RES], [build(E, "internet_station"), money(0.07)],
  "Centros de datos fríos", "Cold-Climate Data Centres", "El frío ahorra aire acondicionado a los servidores.", "The cold saves air conditioning for the servers.")
f("N30", [["N29"]], 10, "cyberspace_protection", [IND, RES], [growth(), stab(0.02)],
  "La nube nacional", "The National Cloud", "Datos del Estado en servidores propios.", "State data on servers of our own.")
f("N31", [["N26"]], 10, "economic_tech", [IND, ECO], [stab(0.03), growth()],
  "Internet en cada sum", "Internet in Every Soum", "Antenas y satélite hasta el campamento más lejano.", "Masts and satellite up to the farthest camp.")
f("N32", [["N31"]], 10, "focus_generic_flight_instructors", [RES], [pp(17), stab(0.02)],
  "Los primeros satélites mongoles", "The First Mongolian Satellites", "Un cubesat propio, 2017: una puerta al programa espacial.", "A cubesat of our own, 2017: a door to a space programme.", avail="date > 2016.1.1")

# cities
f("N33", [["N1"]], 10, "focus_generic_public_works", [IND, INT], [pp(19), stab(0.02)],
  "Plan maestro de Ulán Bator", "Ulaanbaatar Master Plan", "Un tercio de los mongoles vive en una sola ciudad.", "A third of Mongolians live in a single city.")
f("N34", [["N33"]], 10, "construction_development", [INT, IND], [build(E, "infrastructure"), stab(0.03)],
  "Descongestionar la capital", "Decongesting the Capital", "Trasladar ministerios y universidades a la periferia.", "Moving ministries and universities to the periphery.")
f("N35", [["N34"]], 10, "focus_generic_central_planning", [POL, INT], [pp(31), stab(0.02)],
  "La nueva capital de Kharkhorum", "New Kharkhorum", "Una ciudad satélite pensada desde cero, con el nombre de la capital imperial.", "A satellite city planned from scratch, named for the imperial capital.", avail="date > 2020.1.1")
f("N36", [["N33"]], 10, "focus_generic_low_cost_housing", [INT, ECO], [stab(0.04), man(6000)],
  "Programa de 40.000 viviendas", "The 40,000 Homes Programme", "Departamentos con crédito hipotecario subsidiado.", "Flats with subsidised mortgage credit.", avail="date > 2009.6.1")
f("N37", [["N36"]], 10, "focus_generic_industrial_experts", [IND, INT], [build(E, "industrial_complex"), stab(0.02)],
  "Darkhan, Erdenet y Choibalsan", "Darkhan, Erdenet and Choibalsan", "Ciudades de provincia con trabajo propio.", "Provincial cities with jobs of their own.")
f("N38", [["N37"]], 10, "construct_factory", [IND, ECO], [build(E, "industrial_complex", 2), growth()],
  "Parque industrial de Sainshand", "Sainshand Industrial Park", "Una zona franca en el desierto, sobre el ferrocarril.", "A free zone in the desert, on the railway.")
f("N39", [["N33"]], 10, "focus_generic_reorient_production", [INT, ENV], [stab(0.02), pp(11)],
  "Buses eléctricos", "Electric Buses", "Menos humo y menos ruido en el centro.", "Less smoke and noise downtown.")
f("N40", [["N39"]], 10, "economic_lumber", [INT, ENV], [stab(0.02), build(E, "mdr_recycling_plant")],
  "Reciclaje urbano", "Urban Recycling", "Plantas que separan y reciclan los residuos de la capital.", "Plants that sort and recycle the capital's waste.")

# education and logistics
f("N44", [["N1"]], 10, "focus_generic_university_1", [RES, INT], [build(E, "mdr_regional_university"), stab(0.02)],
  "Universidad técnica regional", "Regional Technical University", "Ingenieros de minas e informática, formados en el país.", "Mining and computing engineers, trained at home.")
f("N45", [["N44"]], 10, "focus_generic_university_2", [RES], [build(W, "mdr_regional_university"), pp(13)],
  "Ciudad universitaria del oeste", "The Western University Town", "Una segunda universidad lejos de la capital.", "A second university far from the capital.")
f("N46", [["N45"]], 10, "focus_generic_university_3", [RES, ECO], [growth(), money(0.05)],
  "Parque tecnológico", "Technology Park", "Programadores y empresas de software, hijos del e-Mongolia.", "Programmers and software companies, children of e-Mongolia.")
f("N47", [["N2"]], 10, "focus_generic_reinforcing_the_supply_network", [IND, ECO], [build(E, "supply_node"), money(0.05)],
  "Puertos secos", "Dry Ports", "Centros logísticos sobre el ferrocarril, para el comercio con los dos vecinos.", "Logistics hubs on the railway, for trade with both neighbours.")
f("N48", [["N47"], ["N9"]], 10, "economic_roads_new", [ECO, FOR], [idea("mdr_mon_transit_bridge")],
  "Puente terrestre de Eurasia", "The Eurasian Land Bridge", "Trenes y camiones que cruzan el país entre Rusia y China.", "Trains and trucks crossing the country between Russia and China.")
f("N49", [["N48"]], 10, "Great_northern_railway", [ECO, FOR], [money(0.11), opin("SOV", "mdr_mon_rel_15"), opin("CHI", "mdr_mon_rel_15")],
  "Corredor China–Mongolia–Rusia", "China–Mongolia–Russia Corridor", "Un acuerdo trilateral para un corredor económico.", "A trilateral accord for an economic corridor.", avail="date > 2015.6.1")
f("N41", [["N1"]], 10, "focus_generic_full_employment", [IND, INT], [build(E, "infrastructure"), stab(0.03)],
  "Agua potable en las ciudades", "Drinking Water for the Cities", "Cañerías y pozos nuevos en Darkhan, Erdenet y Ulán Bator.", "New pipes and wells in Darkhan, Erdenet and Ulaanbaatar.")
f("N42", [["N41"]], 10, "focus_generic_commission", [IND, ENV], [stab(0.02), pp(11)],
  "Plantas de tratamiento", "Treatment Plants", "Las aguas servidas ya no van al río Tuul.", "Sewage no longer flows into the Tuul river.")
f("N50", [["N5"], ["N12"], ["N15"], ["N30"], ["N35", "N38"]], 10, "construction", [IND, STA], [idea("mdr_mon_connected"), growth()],
  "Una Mongolia conectada", "A Connected Mongolia", "Caminos, rieles, red eléctrica y fibra llegan a cada provincia.", "Roads, rails, power grid and fibre reach every province.", ai=aim(15))
