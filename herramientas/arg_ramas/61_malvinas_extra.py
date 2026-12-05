# Malvinas branch, more real episodes (runs after 60_malvinas.py, same branch letter F).
h("F21", [["F2"]], "focus_ARG_improving_the_islands", [DIP], [opin("ENG", "mdr_arg_rel_15"), pp(11)],
  "Menem, los peluches y las cartas", "Menem, the Teddy Bears and the Letters", "En 1999 el canciller Di Tella manda cartas navideñas y regalos a cada familia isleña; la estrategia de seducción no convence.",
  "In 1999 foreign minister Di Tella sends Christmas letters and gifts to every islander family; the seduction strategy does not persuade.", avail="date > 1999.12.1", ai=aim(20, (1.4, rp(13))))
h("F22", [["F3"]], "focus_ARG_defense_and_democracy", [DIP], [pp(17), stab(0.01)],
  "La resolución 2065", "Resolution 2065", "En diciembre de 1965 la Asamblea General reconoce la disputa y pide negociar teniendo en cuenta los 'intereses' de los isleños, no sus deseos.",
  "In December 1965 the General Assembly recognises the dispute and calls for negotiation considering the islanders' 'interests', not their wishes.", ai=30)
h("F23", [["F12"]], "focus_ARG_navy", [DIP, MIL], [pp(17), stab(0.012)],
  "El Belgrano", "The General Belgrano", "El 2 de mayo de 1982 un submarino británico hunde al crucero ARA General Belgrano fuera de la zona de exclusión: mueren 323 de sus 1.093 tripulantes.",
  "On 2 May 1982 a British submarine sinks the cruiser ARA General Belgrano outside the exclusion zone: 323 of its 1,093 crew die.", ai=25)
h("F24", [["F5"]], "focus_ARG_yacimientos_petroliferos_fiscales", [DIP, ECO], [pp(17), opin("ENG", "mdr_arg_rel_neg_15")],
  "Sanciones a las petroleras de las islas", "Sanctions on the Islands' Oil Firms", "La ley 26.659 de 2011 prohíbe operar en el país a las empresas que exploran en la plataforma de Malvinas, como Rockhopper y Premier Oil.",
  "Law 26,659 of 2011 bans from operating in the country the firms exploring the Malvinas shelf, such as Rockhopper and Premier Oil.", avail="date > 2011.4.1", ai=aim(25, (1.4, rp(6))))
h("F25", [["F9"]], "focus_ARG_envoy_to_london", [DIP], [opin("ENG", "mdr_arg_rel_25"), pp(17)],
  "Cameron en Buenos Aires", "Cameron in Buenos Aires", "En febrero de 2024 el canciller británico visita a Milei, y Londres reitera que no negociará la soberanía.",
  "In February 2024 the British foreign secretary visits Milei, and London reiterates it will not negotiate sovereignty.", avail="date > 2024.2.1", ai=aim(25, (1.5, rp(16))))
h("F26", [["F15"]], "focus_ARG_help_the_allies", [DIP], [pp(17), money(1.1)],
  "La ley de la plataforma continental", "The Continental Shelf Law", "En 2020 la ley 27.557 fija el límite exterior hasta las 350 millas y suma 1,7 millones de kilómetros cuadrados de plataforma extendida.",
  "In 2020 Law 27,557 sets the outer limit out to 350 miles and adds 1.7 million square kilometres of extended shelf.", avail="date > 2020.12.1", ai=25)
h("F27", [["F3"]], "focus_ARG_bastion_of_peace", [DIP], [pp(17), stab(0.01)],
  "La OEA y la CELAC", "The OAS and CELAC", "Cada año la Asamblea de la OEA aprueba una declaración que insta a retomar las negociaciones.",
  "Each year the OAS Assembly passes a declaration urging a return to negotiations.", ai=25)
h("F28", [["F26"]], "focus_ARG_study_the_battle_of_the_river_plate", [DIP, ECO], [money(1.1), pp(11)],
  "Los derechos de pesca en el Atlántico Sur", "Fishing Rights in the South Atlantic", "Las licencias de pesca de las islas aportan casi la mitad del presupuesto isleño: unos 50 millones de libras al año.",
  "The islands' fishing licences supply nearly half of the islander budget: about 50 million pounds a year.", ai=20)
