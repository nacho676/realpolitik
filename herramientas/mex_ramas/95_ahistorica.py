# Ahistorical branch: paths that never happened. All focuses use ahist(): the AI cannot take them before 2030, a human can at any time.
# Runs inside make_mexico.py.

TX, NM, CO, UT, AZ, NV, CA = 800, 803, 804, 805, 806, 807, 811
GUA, BLZ = 841, 845

# ---- spirits ----
idea_def("mdr_mex_reconquista", "revolutionary_army", {"war_support_factor": 0.08, "stability_factor": -0.02},
         "Reconquista", "Reconquista", "El sueño de recuperar los territorios perdidos en 1848.", "The dream of recovering the territories lost in 1848.")
idea_def("mdr_mex_aztlan", "national_unity", {"war_support_factor": 0.05, "political_power_gain": 0.03},
         "Orgullo de Aztlán", "Aztlán Pride", "Una identidad que cruza la frontera en los dos sentidos.", "An identity that crosses the border in both directions.")
idea_def("mdr_mex_junta", "army_corruption", {"stability_factor": 0.04, "political_power_gain": 0.08, "corruption_cost_factor": 0.05},
         "Junta militar", "Military Junta", "Los generales gobiernan en nombre del orden.", "The generals rule in the name of order.")
idea_def("mdr_mex_revolution", "revolutionary_army", {"war_support_factor": 0.06, "political_power_gain": 0.05, "stability_factor": -0.03},
         "Segunda revolución", "Second Revolution", "Una revolución social que reparte tierra y poder.", "A social revolution that redistributes land and power.")
idea_def("mdr_mex_commune", "national_unity", {"stability_factor": 0.03, "tax_gain_multiplier_modifier": -0.02, "productivity_growth_modifier": 0.001},
         "Economía comunal", "Communal Economy", "Ejidos, cooperativas y planificación de abajo hacia arriba.", "Ejidos, cooperatives and bottom-up planning.")
idea_def("mdr_mex_pan_latin", "national_unity", {"stability_factor": 0.02, "political_power_gain": 0.03},
         "Unión latinoamericana", "Latin American Union", "Una confederación de pueblos hermanos desde el Bravo hasta la Patagonia.", "A confederation of sister peoples from the Río Bravo to Patagonia.")
idea_def("mdr_mex_central_union", "national_unity", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.01},
         "Provincias Unidas de Centroamérica", "United Provinces of Central America", "El sueño de Morazán, con el mismo trono que el de Iturbide.", "Morazán's dream, with the same throne as Iturbide's.")
idea_def("mdr_mex_usna", "national_unity", {"tax_gain_multiplier_modifier": 0.03, "stability_factor": 0.02},
         "Integración norteamericana", "North American Integration", "Una sola economía de Alaska a Yucatán.", "A single economy from Alaska to Yucatán.")
idea_def("mdr_mex_defiance", "revolutionary_army", {"war_support_factor": 0.05, "army_morale_factor": 0.04, "tax_gain_multiplier_modifier": -0.02},
         "Desafío a Washington", "Defiance of Washington", "Un país que se planta ante el vecino poderoso.", "A country that stands up to its powerful neighbour.")
idea_def("mdr_mex_non_aligned", "national_unity", {"stability_factor": 0.02, "political_power_gain": 0.02},
         "No alineamiento", "Non-Alignment", "Ni con Washington ni con Moscú ni con Pekín.", "Neither with Washington nor Moscow nor Beijing.")
idea_def("mdr_mex_empire", "national_unity", {"political_power_gain": 0.06, "stability_factor": 0.03, "war_support_factor": 0.03},
         "Segundo Imperio", "Second Empire", "Una monarquía que mira a los Habsburgo y a Iturbide.", "A monarchy that looks to the Habsburgs and to Iturbide.")
idea_def("mdr_mex_autarky", "national_unity", {"production_speed_buildings_factor": 0.07, "tax_gain_multiplier_modifier": -0.03},
         "Autarquía", "Autarky", "Producir todo en casa, aunque cueste más.", "Produce everything at home, even at higher cost.")
idea_def("mdr_mex_green_state", "national_unity", {"stability_factor": 0.03, "productivity_growth_modifier": 0.001},
         "Estado verde", "Green State", "Una economía que pone el agua y el aire primero.", "An economy that puts water and air first.")
idea_def("mdr_mex_unity_gov", "democracy", {"stability_factor": 0.05, "political_power_gain": 0.03},
         "Gobierno de unidad nacional", "National Unity Government", "Todos los partidos en el mismo gabinete.", "All parties in the same cabinet.")

# ---- roots ----
f("A1", [], 5, "MEX_Allign_the_government", [POL], [pp(25), flag("mdr_mex_ahist_open")],
  "Una nación que se piensa distinta", "A Nation Thinking Differently", "La historia no está escrita. México puede tomar otros caminos.",
  "History is not written. Mexico can take other paths.", ai=ahist(6))

# ---- reconquista ----
f("A2", [["A1"]], 10, "Generic_Pyramid", [POL, STA], [idea("mdr_mex_aztlan"), stab(0.02)],
  "Aztlán", "Aztlán", "Millones de mexicanos viven al norte del Bravo. Su voz crece en Los Ángeles, Houston y Chicago.",
  "Millions of Mexicans live north of the Río Bravo. Their voice grows in Los Angeles, Houston and Chicago.", mutex=("A18",), ai=ahist(4))
f("A3", [["A2"]], 15, "Generic_Intelligence_Gathering", [MIL, POL], [idea("mdr_mex_reconquista"), ws(0.05)],
  "El sueño de la Reconquista", "The Reconquista Dream", "Texas, Nuevo México, Arizona, California: las tierras del Tratado de Guadalupe Hidalgo.",
  "Texas, New Mexico, Arizona, California: the lands of the Treaty of Guadalupe Hidalgo.", ai=ahist(3, (0.4, "NOT = { has_war = yes }")))
f("A4", [["A3"]], 10, "Generic_Policeman", [MIL], [claim(TX), claim(NM)],
  "Reclamar Texas y Nuevo México", "Claim Texas and New Mexico", "Las provincias de Tejas y Santa Fe de Nuevo México se vuelven un reclamo nacional.",
  "The provinces of Tejas and Santa Fe de Nuevo México become a national claim.", ai=ahist(3))
f("A5", [["A4"]], 10, "Generic_Policeman", [MIL], [claim(AZ), claim(CA), claim(NV), claim(UT), claim(CO)],
  "Reclamar el Suroeste", "Claim the Southwest", "Arizona, California, Nevada, Utah y Colorado completan el mapa de 1821.",
  "Arizona, California, Nevada, Utah and Colorado complete the 1821 map.", ai=ahist(2))
f("A6", [["A5"]], 15, "Generic_Intelligence_Gathering", [MIL, INT], [exp(40), opin("USA", "mdr_mex_rel_neg_50")],
  "Plan de movilización nacional", "National Mobilisation Plan", "Reservistas, industria y propaganda en pie de guerra.",
  "Reservists, industry and propaganda on a war footing.", ai=ahist(2))

# ---- anti-US front ----
f("A7", [["A1"]], 10, "Generic_Corporatism", [DIP, POL], [idea("mdr_mex_defiance"), ws(0.03)],
  "Desafío a Washington", "Defiance of Washington", "Una política exterior que dice no al vecino más poderoso.",
  "A foreign policy that says no to the most powerful neighbour.", mutex=("A18",), ai=ahist(4))
f("A8", [["A7"]], 10, "focus_generic_conference", [DIP], [opin("CUB", "mdr_mex_rel_25"), opin("VEN", "mdr_mex_rel_25")],
  "Eje del sur", "Southern Axis", "Cuba, Venezuela, Nicaragua y Bolivia se acercan a México.",
  "Cuba, Venezuela, Nicaragua and Bolivia draw closer to Mexico.", ai=ahist(3))
f("A9", [["A8"]], 10, "Generic_Intelligence_Gathering", [DIP, INT], [opin("CHI", "mdr_mex_rel_25"), opin("SOV", "mdr_mex_rel_25")],
  "Carta china y rusa", "The China and Russia Card", "Pekín y Moscú ofrecen créditos y armas a quien desafía a Washington.",
  "Beijing and Moscow offer credit and arms to those who challenge Washington.", ai=ahist(3))
f("A10", [["A9"]], 15, "focus_generic_conference", [DIP, MIL], [exp(25), opin("USA", "mdr_mex_rel_neg_25")],
  "Pacto de defensa antiimperialista", "Anti-Imperialist Defence Pact", "Una alianza que garantiza protección en caso de agresión.",
  "An alliance guaranteeing protection in case of aggression.", ai=ahist(2))
f("A11", [["A10"]], 10, "Generic_Intelligence_Gathering", [MIL], [exp(30), ws(0.04)],
  "Defensa de la frontera norte", "Defence of the Northern Border", "Fortificaciones y brigadas en Sonora, Chihuahua y Tamaulipas.",
  "Fortifications and brigades in Sonora, Chihuahua and Tamaulipas.", ai=ahist(2))

# ---- Latin American and Central American union ----
f("A12", [["A1"]], 10, "Generic_Pyramid", [DIP, POL], [idea("mdr_mex_pan_latin"), stab(0.02)],
  "Unión latinoamericana", "Latin American Union", "El ideal de Bolívar con sede en la Ciudad de México.",
  "Bolívar's ideal headquartered in Mexico City.", mutex=("A18",), ai=ahist(4))
f("A13", [["A12"]], 10, "focus_generic_conference", [DIP], [opin("COL", "mdr_mex_rel_25"), opin("BRA", "mdr_mex_rel_25"), opin("ARG", "mdr_mex_rel_25")],
  "Cumbres bolivarianas", "Bolivarian Summits", "Presidentes del continente firman un plan de integración.",
  "Presidents across the continent sign an integration plan.", ai=ahist(3))
f("A14", [["A13"]], 15, "Generic_Public_Works", [DIP, ECO], [money(0.1), growth()],
  "Moneda y banco comunes", "Common Currency and Bank", "Un banco del sur y una moneda de cuenta compartida.",
  "A bank of the south and a shared unit of account.", ai=ahist(2))
f("A15", [["A12"]], 10, "Generic_Pyramid", [DIP, POL], [idea("mdr_mex_central_union"), opin("GUA", "mdr_mex_rel_50"), opin("HON", "mdr_mex_rel_50"), opin("ELS", "mdr_mex_rel_50")],
  "Provincias Unidas de Centroamérica", "United Provinces of Central America", "Guatemala, Honduras, El Salvador, Nicaragua y Costa Rica miran hacia el norte.",
  "Guatemala, Honduras, El Salvador, Nicaragua and Costa Rica look north.", ai=ahist(3))
f("A16", [["A15"]], 15, "Generic_Public_Works", [DIP, POL], [claim(GUA), claim(BLZ)],
  "Reclamar Guatemala y Belice", "Claim Guatemala and Belize", "Una unión de pueblos mayas bajo una sola bandera.",
  "A union of Maya peoples under a single flag.", ai=ahist(2))
f("A17", [["A14", "A16"]], 15, "Generic_Liberalism", [POL, DIP], [stab(0.04), pp(43)],
  "Confederación latinoamericana", "Latin American Confederation", "Una comunidad política desde el Bravo hasta el Cabo de Hornos.",
  "A political community from the Río Bravo to Cape Horn.", ai=ahist(2))

# ---- North American integration ----
f("A18", [["A1"]], 10, "focus_generic_conference", [DIP, ECO], [idea("mdr_mex_usna"), money(0.08)],
  "Integración norteamericana", "North American Integration", "Libre tránsito de personas, capital y mercancías entre tres países.",
  "Free movement of people, capital and goods across three countries.", mutex=("A2", "A7", "A12"), ai=ahist(4))
f("A19", [["A18"]], 15, "Generic_Public_Works", [DIP, ECO], [opin("USA", "mdr_mex_rel_50"), opin("CAN", "mdr_mex_rel_50")],
  "Pasaporte norteamericano", "North American Passport", "Un documento común, un mercado laboral común.",
  "A common document, a common labour market.", ai=ahist(2))
f("A20", [["A19"]], 15, "focus_generic_democratic_europe", [DIP, POL], [stab(0.04), pp(43), growth()],
  "Estados Unidos de Norteamérica", "United States of North America", "Una federación con tres miembros fundadores.",
  "A federation with three founding members.", ai=ahist(2))

# ---- political authoritarian, revolutionary, empire ----
f("A21", [["A1"]], 10, "Generic_Policeman", [POL, MIL], [idea("mdr_mex_junta"), pp(25)],
  "Junta militar", "Military Junta", "Un golpe de generales en nombre del orden.", "A generals' coup in the name of order.", mutex=("A23", "A28"), ai=ahist(2, (0.1, "NOT = { has_stability < 0.35 }")))
f("A22", [["A21"]], 10, "Generic_Policeman", [POL, INT], [stab(0.05), corr_up()],
  "Estado de excepción", "State of Exception", "Suspender garantías, limitar prensa, vigilar a la oposición.",
  "Suspend guarantees, limit the press, watch the opposition.", ai=ahist(2))
f("A23", [["A1"]], 10, "MEX_Allign_the_government", [POL, MIL], [idea("mdr_mex_revolution"), pp(25)],
  "Segunda revolución", "Second Revolution", "Una insurgencia popular que quiere cambiar el régimen.", "A popular insurgency that wants to change the regime.", mutex=("A21", "A28"), ai=ahist(2))
f("A24", [["A23"]], 10, "Generic_Public_Works", [POL, ECO], [idea("mdr_mex_commune"), stab(0.03)],
  "Reforma agraria radical", "Radical Land Reform", "Los ejidos se vuelven cooperativas con tierra para quien la trabaja.",
  "Ejidos become cooperatives with land for those who work it.", ai=ahist(2))
f("A25", [["A24"]], 10, "Generic_Corporatism", [ECO, POL], [idea("mdr_mex_autarky"), money(-0.1)],
  "Nacionalizar los sectores clave", "Nationalise Key Sectors", "Banca, minería, energía y telecomunicaciones pasan al Estado.",
  "Banking, mining, energy and telecoms pass to the State.", ai=ahist(2))
f("A26", [["A25"]], 10, "Generic_Intelligence_Gathering", [POL, INT], [stab(0.03), pp(25)],
  "Comités populares", "People's Committees", "Asambleas de barrio, de fábrica y de ejido toman decisiones.",
  "Neighbourhood, factory and ejido assemblies take decisions.", ai=ahist(2))
f("A27", [["A21", "A26"]], 15, "Generic_Policeman", [POL, MIL], [stab(0.04), exp(25)],
  "Consolidar el nuevo régimen", "Consolidate the New Regime", "Purgas, relevos en el mando y nueva constitución.",
  "Purges, command reshuffles and a new constitution.", ai=ahist(2))
f("A28", [["A1"]], 10, "Generic_Pyramid", [POL], [idea("mdr_mex_empire"), pp(25)],
  "Segundo Imperio", "Second Empire", "Una monarquía con corona, ejército y bendición de la Iglesia.",
  "A monarchy with crown, army and the Church's blessing.", mutex=("A21", "A23"), ai=ahist(1))
f("A29", [["A28"]], 10, "Generic_Pyramid", [POL], [stab(0.04), idea("mdr_mex_guadalupe")],
  "La corona y la Virgen", "The Crown and the Virgin", "La monarquía se apoya en la Virgen de Guadalupe y en el Vaticano.",
  "The monarchy leans on the Virgin of Guadalupe and the Vatican.", ai=ahist(1))

# ---- neutral, green, unity ----
f("A30", [["A1"]], 10, "focus_generic_conference", [DIP], [idea("mdr_mex_non_aligned"), stab(0.02)],
  "No alineamiento activo", "Active Non-Alignment", "Ningún bloque y todos los foros: puente entre norte y sur.",
  "No bloc and every forum: a bridge between north and south.", ai=ahist(3))
f("A31", [["A30"]], 10, "Generic_Liberalism", [DIP], [opin("IND", "mdr_mex_rel_25"), opin("BRA", "mdr_mex_rel_25"), opin("TUR", "mdr_mex_rel_25")],
  "Nuevo movimiento de países no alineados", "New Non-Aligned Movement", "Brasil, India, Indonesia y México coordinan posiciones.",
  "Brazil, India, Indonesia and Mexico coordinate positions.", ai=ahist(3))
f("A32", [["A1"]], 10, "Generic_Public_Works", [ECO, STA], [idea("mdr_mex_green_state"), stab(0.03)],
  "Estado verde", "The Green State", "Agua, aire y suelo primero: una economía de largo plazo.",
  "Water, air and soil first: a long-term economy.", ai=ahist(2))
f("A33", [["A32"]], 10, "Generic_Public_Works", [ECO, STA], [growth(), stab(0.02)],
  "Transición total a renovables", "Full Transition to Renewables", "Sol, viento y geotermia llevan la economía del siglo XXI.",
  "Sun, wind and geothermal power the 21st-century economy.", ai=ahist(2))
f("A34", [["A1"]], 10, "Generic_Pyramid", [POL], [idea("mdr_mex_unity_gov"), stab(0.04)],
  "Gobierno de unidad nacional", "National Unity Government", "PRI, PAN, PRD y Morena en el mismo gabinete.",
  "PRI, PAN, PRD and Morena in the same cabinet.", ai=ahist(2))
f("A35", [["A34"]], 10, "Generic_Policeman", [POL, INT], [stab(0.03), corr_down()],
  "Pacto de Estado", "State Pact", "Un acuerdo de largo plazo sobre seguridad, economía y justicia.",
  "A long-term accord on security, economy and justice.", ai=ahist(2))
f("A36", [["A35"]], 15, "Generic_Liberalism", [POL, STA], [stab(0.05), pp(43)],
  "La república de todos", "A Republic for All", "Un nuevo pacto de convivencia con instituciones y justicia fuertes.",
  "A new compact of coexistence with strong institutions and justice.", ai=ahist(2))

# ---- finale ----
f("A37", [["A6", "A11", "A17", "A20", "A27", "A29", "A31", "A33", "A36"]], 15, "focus_DEN_national_unity", [POL, STA], [stab(0.05), pp(43)],
  "El rumbo está fijado", "The Course Is Set", "Mexico escoge un camino que no estaba en los libros de historia.",
  "Mexico chooses a path that was not in the history books.", ai=ahist(2))
