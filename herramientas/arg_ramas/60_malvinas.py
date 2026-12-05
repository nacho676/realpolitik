# Falklands/Malvinas and the South Atlantic branch (F). The diplomatic line follows history; the armed option is ahistorical
# (AI factor 0 before 2030, BLK). Runs inside make_argentina.py.
idea_def("mdr_arg_malvinas_causa", "national_unity", {"stability_factor": 0.02, "war_support_factor": 0.03},
         "Causa Malvinas", "The Malvinas Cause", "La recuperación por medios pacíficos es mandato de la Constitución.", "Recovery by peaceful means is a constitutional mandate.")
idea_def("mdr_arg_c24", "generic_partnership", {"political_power_gain": 0.03, "stability_factor": 0.01},
         "Apoyo del C-24 y la ONU", "UN C-24 Support", "Cada junio el país defiende su reclamo ante el Comité de Descolonización.", "Every June the country argues its claim before the Decolonisation Committee.")
idea_def("mdr_arg_sanciones_malvinas", "generic_diplomatic_pressure", {"political_power_gain": 0.02, "stability_factor": 0.01},
         "Presión sobre las islas", "Pressure on the Islands", "Permisos de navegación y trabas a empresas con licencia británica.", "Shipping permits and obstacles for firms with British licences.")
idea_def("mdr_arg_distension", "generic_partnership", {"receiving_investment_cost_modifier": -0.03, "political_power_gain": 0.02},
         "Distensión con Londres", "Détente with London", "Vuelos, inversión y diálogo, con la soberanía en pausa.", "Flights, investment and dialogue, with sovereignty on hold.")
idea_def("mdr_arg_pampa_azul_f", "generic_research", {"research_speed_factor": 0.02, "stability_factor": 0.01},
         "Plataforma continental extendida", "Extended Continental Shelf", "Un millón de kilómetros cuadrados más de mar bajo jurisdicción argentina.", "A million more square kilometres of sea under Argentine jurisdiction.")
idea_def("mdr_arg_pesca_ilegal", "generic_corruption", {"tax_gain_multiplier_modifier": -0.02, "stability_factor": -0.01},
         "Pesca ilegal en el Agujero Azul", "Illegal Fishing in the Blue Hole", "Flotas extranjeras faenan al borde de la zona económica.", "Foreign fleets work at the edge of the economic zone.")
idea_def("mdr_arg_ocupacion_islenos", "generic_oppression", {"stability_factor": -0.03, "war_support_factor": 0.05},
         "Camino militar a las islas", "The Military Road to the Islands", "El país vuelve a pensar en una operación armada.", "The country thinks again about an armed operation.")
idea_def("mdr_arg_memoria_malvinas", "ARG_rapid_militarization", {"war_support_factor": 0.02, "stability_factor": 0.02},
         "Memoria de Malvinas", "Memory of the Malvinas", "649 caídos en 1982 y un duelo todavía abierto.", "649 dead in 1982 and a grief still open.")

f("F1", [], 5, "Falklands", [DIP], [idea("mdr_arg_malvinas_causa"), pp(23)],
  "La cuestión Malvinas", "The Malvinas Question", "La Constitución de 1994 declara la soberanía sobre las islas como objetivo permanente e irrenunciable.",
  "The 1994 Constitution declares sovereignty over the islands a permanent, unrenounceable aim.", ai=40)
h("F2", [["F1"]], "focus_ARG_envoy_to_london", [DIP], [idea("mdr_arg_distension"), opin("ENG", "mdr_arg_rel_15")],
  "El paraguas de soberanía", "The Sovereignty Umbrella", "Desde 1989-90 el reclamo sigue con relaciones normales con Londres: pesca y petróleo en conjunto.",
  "Since 1989-90 the claim goes on with normal relations with London: joint fishing and oil.", ai=aim(25, (1.4, rp(1))))
h("F3", [["F1"]], "focus_ARG_argentine_island_sovereignty", [DIP], [idea("mdr_arg_c24"), pp(17)],
  "El Comité de Descolonización", "The Decolonisation Committee", "Cada año se presenta el caso ante el C-24; la ONU insta a negociar.",
  "Each year the case is put before the C-24; the UN urges negotiation.", ai=35)
h("F4", [["F3"]], "align_to_argentina", [DIP], [opin("BRA", "mdr_arg_rel_15"), opin("CHL", "mdr_arg_rel_15"), opin("URG", "mdr_arg_rel_15"), opin("VEN", "mdr_arg_rel_15")],
  "Apoyo latinoamericano", "Latin American Backing", "Mercosur, Unasur y la OEA respaldan el reclamo; los barcos con bandera de las islas no entran a sus puertos.",
  "Mercosur, Unasur and the OAS back the claim; ships under the islands' flag are barred from their ports.", avail="date > 2008.1.1", ai=30)
h("F5", [["F3"]], "focus_ARG_the_old_enemy", [DIP], [opin("ENG", "mdr_arg_rel_neg_15"), pp(23)],
  "Fin del acuerdo de hidrocarburos", "End of the Hydrocarbons Accord", "En marzo de 2007 Kirchner anula el acuerdo de 1995 de exploración conjunta de petróleo.",
  "In March 2007 Kirchner cancels the 1995 joint oil exploration accord.", mutex=("F5B",), avail="date > 2007.3.27", ai=aim(25, (1.4, rp(6))))
h("F5B", [["F3"]], "Generic_CIWS", [DIP, ECO], [opin("ENG", "mdr_arg_rel_25"), money(0.7)],
  "Mantener la cooperación pesquera", "Keep Fisheries Cooperation", "Se sostiene la comisión de pesca y el diálogo técnico con Londres.",
  "The fisheries commission and technical dialogue with London continue.", mutex=("F5",), avail="date > 2007.3.27", ai=aim(3, (0, BLK)))
h("F6", [["F5"]], "Generic_Naval_Treaty", [DIP, ECO], [idea("mdr_arg_sanciones_malvinas"), opin("ENG", "mdr_arg_rel_neg_15")],
  "El decreto 256 de 2010", "Decree 256 of 2010", "Todo buque que viaje a las islas por aguas argentinas necesita permiso: la respuesta a Rockhopper.",
  "Every ship sailing to the islands through Argentine waters needs a permit: the answer to Rockhopper.", avail="date > 2010.2.17", ai=aim(25, (1.4, rp(6))))
h("F7", [["F6"]], "focus_ARG_chilean_ultimatum", [DIP, STA], [pp(29), stab(0.02)],
  "Treinta años de la guerra", "Thirty Years of the War", "En 2012 Cristina Fernández lleva el reclamo a la ONU en el aniversario.",
  "In 2012 Cristina Fernández takes the claim to the UN on the anniversary.", avail="date > 2012.4.2", ai=30)
h("F8", [["F7"]], "Generic_Caesar", [DIP, POL], [pp(-23), stab(-0.02)],
  "El referéndum de 2013", "The 2013 Referendum", "El 92% de los isleños vota; 99,8% elige seguir siendo británico y nadie vota por Argentina.",
  "92% of islanders vote; 99.8% choose to remain British.", avail="date > 2013.3.11", ai=25)
h("F9", [["F8", "F2"]], "focus_ARG_the_buenos_aires_conference", [DIP], [idea("mdr_arg_distension"), opin("ENG", "mdr_arg_rel_25"), pp(17)],
  "El comunicado Foradori–Duncan", "The Foradori–Duncan Communiqué", "En septiembre de 2016 ambos países acuerdan quitar obstáculos al comercio y a las comunicaciones.",
  "In September 2016 both countries agree to remove obstacles to trade and communications.", mutex=("F9B",), avail="date > 2016.9.13", ai=aim(3, (12, rp(1))))
h("F9B", [["F8", "F2"]], "focus_ARG_cut_ties_with_britain", [DIP], [opin("ENG", "mdr_arg_rel_neg_25"), pp(23)],
  "Reclamo sin concesiones", "No-Concessions Claim", "Se mantiene la línea dura de toda la década anterior.",
  "The hard line of the preceding decade is kept.", mutex=("F9",), avail="date > 2016.9.13", ai=aim(3, (0, BLK)))
h("F10", [["F9"]], "focus_ARG_help_the_allies", [DIP, STA], [stab(0.03), pp(17), opin("ENG", "mdr_arg_rel_15")],
  "El Plan de Proyecto Humanitario", "The Humanitarian Project Plan", "La Cruz Roja identifica a 115 soldados desconocidos del cementerio de Darwin (2017-2018).",
  "The Red Cross identifies 115 unknown soldiers in the Darwin cemetery (2017-2018).", avail="date > 2017.12.1", ai=25)
h("F11", [["F4"]], "focus_ARG_islas_del_atlantico_sur", [DIP], [antarctic(claim(SGEO)), pp(17)],
  "Georgias y Sandwich del Sur", "South Georgia and the South Sandwich Islands", "El país reclama también las islas administradas desde Stanley.",
  "The country also claims the islands administered from Stanley.", ai=25)
h("F12", [["F1"]], "focus_ARG_revisit_the_roca_runciman_treaty", [DIP, ECO], [idea("mdr_arg_pampa_azul_f"), pp(17)],
  "La plataforma continental", "The Continental Shelf", "En 2009 se presenta ante la ONU el límite exterior; la ley de 2020 lo incorpora al mapa oficial.",
  "In 2009 the outer limit is filed with the UN; the 2020 law puts it on the official map.", avail="date > 2009.4.21", ai=30)
h("F13", [["F12"]], "Canned_Fish", [ECO, DIP], [idea("mdr_arg_pesca_ilegal"), build(PATA, "infrastructure")],
  "El Agujero Azul", "The Blue Hole", "Calamares y merluza se pescan fuera de las 200 millas: se refuerza la Prefectura.",
  "Squid and hake are fished outside the 200 miles: the Coast Guard is reinforced.", ai=25)
h("F14", [["F13"]], "Generic_Policeman", [MIL, DIP], [exp(3), stab(0.01)],
  "Prefectura Naval y la ZEE", "The Coast Guard and the EEZ", "Guardacostas y aviones patrullan la zona económica exclusiva.",
  "Patrol boats and aircraft watch the exclusive economic zone.", ai=25)
h("F15", [["F12"]], "Generic_Maritime", [ECO, RES], [idea("mdr_arg_pampa_azul_f"), build(PATA, "mdr_regional_university")],
  "Pampa Azul", "Pampa Azul", "Un programa de 2014 para investigar el mar con buques científicos.",
  "A 2014 programme to study the sea with research ships.", avail="date > 2014.1.1", ai=25)
h("F16", [["F10", "F8"]], "focus_ARG_the_war_machine", [STA], [idea("mdr_arg_memoria_malvinas"), stab(0.02)],
  "Memoria de los veteranos", "Remembering the Veterans", "Pensiones y reconocimiento a los 23.000 combatientes de 1982.",
  "Pensions and recognition for the 23,000 combatants of 1982.", ai=25)
h("F17", [["F16"]], "Generic_Bell_Tolls", [STA], [stab(0.02), pp(11)],
  "El Cementerio de Darwin", "The Darwin Cemetery", "Familias viajan a las tumbas de sus hijos en las islas.",
  "Families travel to their sons' graves on the islands.", ai=20)
h("F18", [["F2"]], "ExpandTrade", [DIP, ECO], [money(0.7), opin("ENG", "mdr_arg_rel_15")],
  "Vuelos y comercio con las islas", "Flights and Trade With the Islands", "Un vuelo semanal vía Córdoba y comercio de alimentos reducen la tensión.",
  "A weekly flight via Córdoba and food trade lower tension.", avail="date > 2017.1.1", ai=aim(15, (1.4, rp(16))))
h("F19", [["F18"]], "Generic_Canada", [DIP], [opin("ENG", "mdr_arg_rel_25"), pp(11)],
  "Seducir a los isleños", "Courting the Islanders", "El gobierno ofrece respetar el modo de vida, la ciudadanía y el idioma de los isleños.",
  "The government offers to respect the islanders' way of life, citizenship and language.", avail="date > 2024.1.1", ai=aim(12, (1.5, rp(16))))
h("F20", [["F19"]], "Generic_Austria_Friend", [DIP, ECO], [opin("ENG", "mdr_arg_rel_25"), money(0.9)],
  "Acuerdo de pesca y petróleo compartido", "Shared Fisheries and Oil Deal", "Explorar el crudo del Mar Argentino con empresas de ambos lados.",
  "Explore Argentine Sea oil with firms from both sides.", ai=aim(8, (0, BLK)))
# Ahistorical: the armed option
h("F30", [["F7"]], "Generic_Invasion", [DIP, MIL], [idea("mdr_arg_ocupacion_islenos"), ws(0.07), pp(-23)],
  "Plan de recuperación militar", "Military Recovery Plan", "Estado Mayor y Cancillería estudian una operación en las islas.",
  "The staff and the Foreign Ministry study an operation on the islands.", ai=aim(1, (0, BLK)))
h("F31", [["F30"]], "Generic_Espionage02", [MIL], [exp(5), pp(-11)],
  "Inteligencia sobre las islas", "Intelligence on the Islands", "Mapas, patrullas y reconocimiento en Stanley.",
  "Maps, patrols and reconnaissance at Stanley.", ai=aim(1, (0, BLK)))
h("F32", [["F31"]], "Generic_Military_Equipment", [MIL], [exp(7), man(11000)],
  "Preparar la fuerza de tarea", "Preparing the Task Force", "Buques, aviones y una brigada para operar a 500 km de la costa.",
  "Ships, aircraft and a brigade to operate 500 km from the coast.", ai=aim(1, (0, BLK)))
h("F33", [["F32"]], "Generic_Redraw_Borders", [DIP, MIL], [claim(FALK), wargoal(FALK), ws(0.07), opin("ENG", "mdr_arg_rel_neg_50")],
  "Operación Rosario II", "Operation Rosario II", "Un segundo desembarco para recuperar Puerto Argentino; la guerra con el Reino Unido es inevitable.",
  "A second landing to retake Port Stanley; war with the United Kingdom is inevitable.", avail="date > 2005.1.1", ai=aim(1, (0, BLK)))
h("F34", [["F33"]], "focus_ARG_argentine_nationalism", [STA], [stab(0.03), ws(0.05)],
  "Soberanía recuperada", "Sovereignty Recovered", "Con las islas en manos argentinas, el país celebra y se prepara.",
  "With the islands in Argentine hands the country celebrates and prepares.", avail="owns_state = 26", ai=aim(1, (0, BLK)))
