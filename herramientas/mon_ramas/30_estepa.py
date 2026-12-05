# Steppe branch, part 2: pastures, herds, crops, water, wildlife, the ger districts and clean air.
idea_def("mdr_mon_pasture_groups", "farmers", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "Comités de pastizales", "Pasture Committees", "Los pastores deciden juntos cuántos animales cabe en cada valle.", "Herders decide together how many animals each valley can carry.")
idea_def("mdr_mon_halal_meat", "agricultural_investments_idea", {"tax_gain_multiplier_modifier": 0.03, "productivity_growth_modifier": 0.002},
         "Carne mongola certificada", "Certified Mongolian Meat", "Carne de oveja y caballo con certificado halal para los países del Golfo.", "Mutton and horse meat with halal certificates for the Gulf countries.")
idea_def("mdr_mon_wheat_revival", "agricultural_reforms", {"stability_factor": 0.02, "productivity_growth_modifier": 0.003},
         "Renacimiento del trigo", "Wheat Revival", "El país vuelve a producir la mayor parte de su harina.", "The country again grows most of its own flour.")
idea_def("mdr_mon_clean_air", "PRC_urbanization_idea", {"stability_factor": 0.03, "monthly_population": 0.003},
         "Aire limpio en Ulán Bator", "Clean Air in Ulaanbaatar", "Sin carbón crudo, el invierno de la capital se puede respirar.", "Without raw coal, the capital's winter can be breathed.")
idea_def("mdr_mon_wildlife", "BOT_army_of_peacekeepers", {"stability_factor": 0.01, "tax_gain_multiplier_modifier": 0.01},
         "Fauna recuperada", "Wildlife Recovered", "El takhi y el leopardo de las nieves vuelven a ser orgullo nacional.", "The takhi and the snow leopard are a national pride again.")

# ---- pastures and herds ----
f("S15", [["S1"]], 10, "focus_generic_land_redistribution", [INT, ECO], [pp(17), stab(0.02)],
  "Ley de pastizales", "Pasture Law", "Quién puede pastorear dónde, tras años de sobrepastoreo en el centro del país.", "Who may graze where, after years of overgrazing in the heartland.")
f("S16", [["S15"]], 10, "Farm_national_movement", [INT], [idea("mdr_mon_pasture_groups")],
  "Comités de pastizales", "Pasture Committees", "Los pastores deciden juntos cuántos animales cabe en cada valle.", "Herders decide together how many animals each valley can carry.")
f("S17", [["S16"]], 10, "focus_generic_agricultural_subsidies", [ECO, INT], [money(0.05), stab(0.02)],
  "Derechos de uso registrados", "Registered Use Rights", "Cada campamento de invierno tiene un título que se puede heredar.", "Every winter camp has a title that can be inherited.")
f("S18", [["S3"]], 10, "economic_banks", [ECO], [money(0.07), stab(0.02)],
  "Reaseguro nacional", "National Reinsurance", "El Estado respalda al seguro ganadero cuando las pérdidas pasan de cierto nivel.", "The state backs livestock insurance when losses pass a threshold.")
f("S19", [["S5"]], 10, "farms_red_barn", [ECO], [money(0.05), growth()],
  "Cooperativas lecheras", "Dairy Cooperatives", "Leche de yegua, de yak y de vaca recogida por camiones frigoríficos.", "Mare's, yak and cow milk collected by refrigerated trucks.")
f("S20", [["S19"]], 10, "focus_generic_sheep", [ECO], [build(E, "industrial_complex"), money(0.05)],
  "Mataderos modernos", "Modern Slaughterhouses", "La carne se faena cerca de los rebaños, no en el patio de un mercado.", "Meat is slaughtered near the herds, not in a market yard.")
f("S23", [["S20"]], 10, "focus_generic_arms_trade", [ECO, FOR], [idea("mdr_mon_halal_meat")],
  "Carne mongola certificada", "Certified Mongolian Meat", "Carne de oveja y caballo con certificado halal para los países del Golfo.", "Mutton and horse meat with halal certificates for the Gulf states.")
f("S21", [["S6"]], 10, "focus_generic_field_hostpital", [INT], [stab(0.02), man(3000)],
  "Vacunación contra la fiebre aftosa", "Foot-and-Mouth Vaccination", "Cada rebaño de frontera se vacuna antes del invierno.", "Every border herd is vaccinated before winter.")
f("S22", [["S21"]], 10, "Generic_Red_Cross", [INT], [stab(0.03), pp(11)],
  "Control de zoonosis", "Zoonosis Control", "Brucelosis, carbunco y peste: los pastores aprenden a no tocar animales muertos.", "Brucellosis, anthrax and plague: herders learn not to touch dead animals.")
f("S25", [["S7"]], 10, "agriculture2", [INT, ECO], [stab(0.03), man(4000)],
  "Reconstruir los rebaños", "Rebuilding the Herds", "Ocho millones de animales muertos en 2010: créditos y animales de cría.", "Eight million animals dead in 2010: credit and breeding stock.", avail="date > 2010.3.1")
f("S26", [["S25"]], 10, "Generic_Outside_Aid", [INT, FOR], [stab(0.03), opin("JAP", "mdr_mon_rel_15")],
  "Ayuda internacional ante el dzud", "International Dzud Aid", "Cruz Roja, la ONU y los vecinos mandan forraje, combustible y dinero.", "The Red Cross, the UN and neighbours send fodder, fuel and money.")
f("S27", [["S12"]], 10, "focus_generic_conference", [ENV, FOR], [pp(31), stab(0.02)],
  "Sede de la cumbre contra la desertificación", "Host of the Desertification Summit", "La COP17 de la ONU se celebra en Ulán Bator en 2026.", "The UN's COP17 is held in Ulaanbaatar in 2026.", avail="date > 2024.1.1")

# ---- crops ----
f("S28", [["S4"]], 10, "focus_generic_modernize_agriculture_2", [ECO], [growth(), stab(0.02)],
  "Campaña Atar 3", "The Atar-3 Campaign", "El plan de 2008 para recuperar el trigo y las papas.", "The 2008 plan to bring back wheat and potatoes.", avail="date > 2007.6.1")
f("S29", [["S28"]], 10, "economic_fertiliser", [ECO], [money(0.05), "mdr_mon_steppe_wells = yes"],
  "Cinturón de trigo", "The Wheat Belt", "Selenge, Tuv y Bulgan siembran más hectáreas.", "Selenge, Tuv and Bulgan sow more hectares.")
f("S30", [["S29"]], 10, "farming", [ECO, ENV], [idea("mdr_mon_wheat_revival")],
  "Renacimiento del trigo", "Wheat Revival", "El país vuelve a producir la mayor parte de su harina.", "The country again grows most of its own flour.")
f("S31", [["S28"]], 10, "focus_generic_low_cost_housing", [ECO], [money(0.05), stab(0.02)],
  "Invernaderos de invierno", "Winter Greenhouses", "Tomates y pepinos en Ulán Bator con termómetros bajo cero.", "Tomatoes and cucumbers in Ulaanbaatar with sub-zero thermometers.")
f("S32", [["S31"]], 10, "farming_sector", [ECO], [growth(), money(0.05)],
  "Riego con paneles solares", "Solar-Powered Irrigation", "Bombas de pozo alimentadas por el sol.", "Well pumps run by the sun.")
f("S33", [["S28"]], 10, "focus_generic_agricultural_subsidies", [ECO], [man(3000), stab(0.02)],
  "Papas y hortalizas", "Potatoes and Vegetables", "Una cadena de frío para que no se pudran en el invierno.", "A cold chain so they don't rot in winter.")

# ---- parks and wildlife ----
f("S34", [["S12"]], 10, "focus_generic_land_reclamation", [ENV, INT], [stab(0.02), pp(17)],
  "Parques nacionales y reservas", "National Parks and Reserves", "Casi un cuarto del territorio protegido.", "Nearly a quarter of the territory under protection.")
f("S35", [["S34"]], 10, "focus_generic_horse_studs", [ENV], [idea("mdr_mon_wildlife")],
  "El regreso del takhi", "The Return of the Takhi", "Caballos de Przewalski criados en Europa vuelven a la estepa.", "Przewalski's horses bred in Europe return to the steppe.")
f("S36", [["S34"]], 10, "focus_generic_mountain_troops", [ENV], [stab(0.02), money(0.03)],
  "Reserva del leopardo de las nieves", "Snow Leopard Reserve", "El Altái protege a uno de los últimos grandes felinos de montaña.", "The Altai protects one of the last great mountain cats.")
f("S37", [["S35", "S36"]], 10, "Tourism_is_our_oil", [ECO, ENV], [money(0.07), stab(0.02)],
  "Ecoturismo con yurtas", "Yurt Ecotourism", "Viajeros que duermen en un ger y pagan a la familia dueña.", "Travellers who sleep in a ger and pay the family that owns it.")

# ---- ger districts and air ----
f("S42", [["S8"]], 10, "generic_housing", [INT], [stab(0.02), man(5000)],
  "Parcelas para los ger", "Plots for the Gers", "Cada familia recién llegada recibe un terreno con título.", "Every newly arrived family receives a titled plot.")
f("S43", [["S42"]], 10, "focus_generic_worker_expansion", [INT, ECO], [stab(0.03), build(E, "infrastructure")],
  "Agua y desagüe en los distritos de ger", "Water and Sewage for Ger Districts", "Cañerías donde hoy llega un camión cisterna.", "Pipes where a water truck arrives today.")
f("S44", [["S43"]], 10, "focus_generic_childcare", [INT], [stab(0.03), pp(13)],
  "Escuelas y salas de salud en los ger", "Schools and Clinics in the Ger Districts", "Un jardín de infantes y un médico a pie de cada calle de tierra.", "A kindergarten and a doctor on every dirt street.")
f("S41", [["S9"]], 10, "cyber_police", [ENV, INT], [stab(0.02), pp(11)],
  "Red de medición del aire", "Air Quality Network", "Sensores en cada distrito y un aviso diario para las familias.", "Sensors in every district and a daily warning for families.")
f("S38", [["S10A"]], 10, "coal_mining", [ENV, INT], [stab(-0.02), pp(23)],
  "Prohibición del carbón crudo", "Raw Coal Ban", "Desde 2019 no se puede quemar carbón crudo en la capital.", "From 2019 raw coal may not be burnt in the capital.", avail="date > 2018.6.1")
f("S39", [["S38"]], 10, "economic_recultivation", [ENV], [idea("mdr_mon_clean_air")],
  "Briquetas de carbón limpio", "Clean Coal Briquettes", "Un combustible casi sin humo, hecho en plantas a las afueras.", "A nearly smokeless fuel made in plants on the outskirts.")
f("S40", [["S10B"]], 10, "construction2", [INT, ECO], [build(E, "infrastructure", 2), stab(0.03)],
  "Ciudades satélite", "Satellite Towns", "Barrios nuevos a 20 kilómetros de la capital con trenes y trabajo.", "New districts 20 kilometres from the capital with trains and jobs.")

# ---- modern nomads ----
f("S45", [["S14"]], 10, "windmills", [INT, ENV], [stab(0.03), growth()],
  "Paneles solares en cada ger", "Solar Panels in Every Ger", "Los pastores se cargan el celular con el sol.", "Herders charge their phones from the sun.")
f("S46", [["S45"]], 10, "education_reform", [INT, RES], [pp(17), stab(0.02)],
  "Escuelas con internado y a distancia", "Boarding and Distance Schools", "Los hijos de los pastores estudian sin dejar la estepa.", "Herders' children study without leaving the steppe.")
f("S47", [["S17"], ["S23"], ["S39", "S40"], ["S44"]], 10, "focus_generic_population_growth", [INT, STA], [stab(0.07), growth()],
  "Una estepa que alimenta y respira", "A Steppe That Feeds and Breathes", "Pastores, granjas y ciudad en un mismo país con aire limpio y rebaños sanos.", "Herders, farms and cities in a single country with clean air and healthy herds.")
