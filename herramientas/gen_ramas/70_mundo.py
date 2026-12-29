# Branch W: our place in the world (peacekeepers, neighbours, aid, refugees, treaties, the Security Council).
shortcut("mundo", "W1", "Lugar en el mundo", "Our Place in the World")
idea_def("cascos_azules", "united_nations_blue", {"experience_gain_army_factor": 0.05, "political_power_gain": 0.04, "personnel_cost_multiplier_modifier": 0.03}, "Cascos azules", "Blue Helmets",
         "Ochocientos soldados nuestros separan a gente que no conocen.", "Eight hundred of our soldiers keep apart people they do not know.")
idea_def("contingente", "international_treaty2", {"experience_gain_army_factor": 0.09, "political_power_gain": 0.07, "personnel_cost_multiplier_modifier": 0.05, "army_org_factor": 0.02}, "Contingente permanente", "Standing Contingent",
         "La ONU paga en dólares, tarde y completo.", "The UN pays in dollars, late and in full.")
idea_def("en_casa", "neutrality", {"stability_factor": 0.01, "foreign_influence_defense_modifier": 0.05, "army_core_defence_factor": 0.03}, "Ni un soldado afuera", "Not One Soldier Abroad",
         "El ejército desfila, planta árboles y conoce el himno completo.", "The army parades, plants trees and knows the whole anthem.")
idea_def("mediador", "generic_diplomatic_treaty", {"political_power_gain": 0.05, "trade_opinion_factor": 0.05}, "Casa neutral", "Neutral House",
         "Hay una mesa redonda, dos puertas y café a cualquier hora.", "There is a round table, two doors and coffee at any hour.")
idea_def("mercado_comun", "generic_trade", {"trade_opinion_factor": 0.09, "productivity_growth_modifier": 0.003, "foreign_influence_defense_modifier": -0.04}, "Mercado común", "Common Market",
         "El camión cruza sin parar. El camionero extraña la parada.", "The lorry crosses without stopping. The driver misses the stop.")
idea_def("aduanas", "GENERIC_protectionism", {"tax_gain_multiplier_modifier": 0.03, "trade_opinion_factor": -0.07, "foreign_influence_defense_modifier": 0.05}, "Cada uno en su casa", "Each in His Own House",
         "La aduana tiene un salón para requisas y otro para lo requisado.", "The customs house has one room for seizures and another for what was seized.")
idea_def("donantes", "generic_diplomatic_pressure", {"social_cost_multiplier_modifier": -0.06, "health_cost_multiplier_modifier": -0.06, "foreign_influence_defense_modifier": -0.06}, "Proyectos con cartel", "Projects with a Sign",
         "Cada pozo tiene un cartel con doce logotipos.", "Every well has a sign with twelve logos.")
idea_def("prestamo_chino", "bricks_bank", {"production_speed_infrastructure_factor": 0.09, "foreign_influence_defense_modifier": -0.07}, "Préstamo de Pekín", "The Peking Loan",
         "Llegó con ingenieros, cemento y un anexo en mandarín.", "It came with engineers, cement and an annex in Mandarin.")
idea_def("sin_limosnas", "nationalism", {"stability_factor": 0.01, "foreign_influence_defense_modifier": 0.09, "receiving_investment_cost_modifier": 0.05}, "Sin limosnas", "No Alms",
         "Lo que se hace se hace con lo que hay.", "What gets done is done with what there is.")
idea_def("donante", "USA_USAID", {"foreign_influence_modifier": 0.09, "political_power_gain": 0.03, "social_cost_multiplier_modifier": 0.03}, "País donante", "Donor Country",
         "Nuestro logotipo es el tercero del cartel.", "Our logo is the third on the sign.")
idea_def("papeles", "migration_open_borders", {"total_workforce_modifier": 0.01, "tax_gain_multiplier_modifier": 0.01, "stability_factor": -0.01}, "Papeles para los que llegaron", "Papers for Those Who Came",
         "El albañil resultó ser ingeniero. La obra lo notó antes que nosotros.", "The bricklayer turned out to be an engineer. The building noticed before we did.")
idea_def("diaspora", "kaz_migr", {"foreign_influence_modifier": 0.05, "receiving_investment_cost_modifier": -0.04, "political_power_gain": 0.02}, "Los de afuera", "Those Abroad",
         "Votan por correo, opinan por teléfono y mandan por giro.", "They vote by post, argue by telephone and send by wire.")
idea_def("consejero", "international_treaty", {"political_power_gain": 0.11, "foreign_influence_modifier": 0.07, "trade_opinion_factor": 0.03}, "Dos años en el Consejo", "Two Years on the Council",
         "Una silla, un cartel con el nombre y veintitrés países que de golpe nos saludan.", "A chair, a name plate and twenty-three countries that suddenly say good morning.")

HOSTS = tt("hosts", "OR = { check_variable = { mdr_ref_k > 0.4 } check_variable = { mdr_ref_camp_k > 0.4 } any_neighbor_country = { has_war = yes } }",
           "Recibimos refugiados o hay una guerra en un país vecino.", "We host refugees or there is a war in a neighbouring country.")
N("W1", "", "focus_generic_league_of_nations", [DIP, POL], [pp(31)], "Una silla en la mesa", "A Seat at the Table",
  "En la foto de la cumbre estamos en la tercera fila, detrás de un hombre alto.", "In the summit photograph we are in the third row, behind a tall man.",
  avail=gen("our_place", "international_diplomacy", "diplomatic_positions"))
N("W2", "W1", "USA_diplomatic_corps", [DIP, FOR], [money(-0.03), near("good_15"), home(1.3)], "Embajadores que sepan el idioma", "Ambassadors Who Speak the Language",
  "Se terminan los nombramientos por amistad. Hay once excepciones, todas amigas.", "Appointments through friendship are over. There are eleven exceptions, all of them friends.", ai=aim(1, (0.6, CROOKED)))
N("W3", "W2", "un_peace_keeping", [DIP, ARM], [idea("cascos_azules"), exp(11), money(0.03), fac("the_military", 5), fire(35, 330)], "Cascos azules", "Blue Helmets",
  "Un batallón, una pista de tierra y un mandato de noventa páginas que cabe en una orden: no disparar.", "A battalion, a dirt airstrip and a ninety-page mandate that boils down to one order: do not shoot.",
  avail=f"{PEACE} num_divisions > 3", ai=aim(1, (2.1, VOTES), (0.3, SHAKY)))
N("W4", "W2", "peace_wall", [DIP, STA], [idea("en_casa"), ws(-0.01), pp(13)], "Ni un soldado afuera", "Not One Soldier Abroad",
  "La última vez que salieron volvieron menos. No hizo falta debatirlo mucho.", "The last time they went out, fewer came back. It did not take much debate.", ai=aim(1, (1.7, NOVOTES), (1.5, SHAKY)))
N("W5", "W3", "peacekeeping_brig_arm", [DIP, ARM], [upg("cascos_azules", "contingente"), money(-0.09), exp(17), opin("FRA", "good_15"), fire(36, 500)], "Contingente permanente", "A Standing Contingent",
  "Escuela propia de mantenimiento de la paz, con un pueblo falso donde los actores gritan en tres idiomas.", "Our own peacekeeping school, with a fake village where actors shout in three languages.", avail=PEACE)
N("W6", "W3|W4", "white_peace", [DIP, FOR], [idea("mediador"), money(-0.04), near("good_15"), fire(37, 190)], "La casa neutral", "The Neutral House",
  "Se ofrece una mansión junto al lago para que otros se insulten en privado.", "A mansion by the lake is offered so that others may insult each other in private.",
  avail=PEACE, ai=aim(1, (2.1, FIRM)))
N("W7", "W3|W4", "examine_foreign_small_arms", [DIP, ECO], [law("arm", 4), money(0.21), corr_up(), fac("defense_industry", 9), near("bad_15")], "Venderles a los dos", "Sell to Both",
  "La neutralidad, bien llevada, es un negocio con dos clientes.", "Neutrality, properly run, is a business with two customers.", ai=aim(1, (2.3, CROOKED), (0.3, WEST), (1.5, "has_idea = defense_industry")))
N("W8", "W2", "customs_union", [DIP, ECO], [idea("mercado_comun"), near("good_30"), growth(), fac("farmers", -5), home(-1.9)], "Mercado común con los vecinos", "A Common Market with the Neighbours",
  "Arancel cero para todo, salvo para una lista de excepciones de cuatrocientas páginas.", "Zero tariffs on everything, except for a four-hundred-page list of exceptions.", avail=PEACE, ai=aim(1, (2.1, WEST), (0.4, "has_government = nationalist")))
N("W9", "W2", "protectionist_economics", [ECO, POL], [idea("aduanas"), near("bad_15"), fac("small_medium_business_owners", 7), fac("farmers", 5), gov(0.011)], "Cada uno en su casa", "Each in His Own House",
  "Los zapatos nacionales aprietan, pero aprietan a favor.", "National shoes pinch, but they pinch for the right side.", ai=aim(1, (2.7, "has_government = nationalist"), (1.5, LEFT)))
N("W10", "W8", "northern_citizenship_question", [DIP, STA], ["decrease_migration_law = yes", near("good_15"), growth(), stab(-0.01)], "Un pasaporte para la región", "One Passport for the Region",
  "La fila de «residentes» es ahora la más larga del aeropuerto.", "The «residents» queue is now the longest in the airport.", ai=aim(1, (0.4, SHAKY)))
N("W11", "W8|W9", "border", [DIP, FOR], [near("good_15"), pp(-13), money(-0.05), stab(0.02)], "Mojones de común acuerdo", "Boundary Stones by Agreement",
  "Dos topógrafos, dos soldados y una mula caminan la frontera durante un verano. Encuentran un pueblo que paga impuestos a los dos países.",
  "Two surveyors, two soldiers and a mule walk the border for a summer. They find a village that pays taxes to both countries.", avail=PEACE)
N("W12", "W1", "focus_usaid", [DIP, STA], [idea("donantes"), money(0.29), opin("USA", "good_15"), sway("USA", 2.1), sway("GER", 1.3)], "Los donantes del norte", "The Donors of the North",
  "Traen un informe, una plantilla y una consultora que ya conocía la respuesta.", "They bring a report, a template and a consultant who already knew the answer.",
  avail=tt("poorish", "check_variable = { gdp_per_capita < 17 }", "El PIB por habitante es menor a 17 mil dólares.", "GDP per head is below 17 thousand dollars."), ai=aim(1, (2.7, POOR), (1.7, WEST)))
N("W13", "W1", "Trade_with_the_east", [DIP, IND], [idea("prestamo_chino"), money(0.37), debt(1.7), opin("CHI", "good_30"), sway("CHI", 4.1), fire(39, 1100)], "El préstamo de Pekín", "The Peking Loan",
  "No preguntan por las elecciones. Preguntan por el puerto.", "They do not ask about elections. They ask about the port.",
  avail="country_exists = CHI date > 2003.1.1 " + tt("poorish", "check_variable = { gdp_per_capita < 17 }", "El PIB por habitante es menor a 17 mil dólares.", "GDP per head is below 17 thousand dollars."),
  ai=aim(1, (2.3, POOR), (1.9, NOVOTES), (0, "tag = CHI")))
N("W14", "W1", "focus_generic_entrenched_patriotism", [POL, DIP], [idea("sin_limosnas"), home(4.3), ws(0.02)], "Sin limosnas", "No Alms",
  "Se devuelve un cheque con una nota amable. La nota la copian en tres países.", "A cheque is returned with a polite note. The note is copied in three countries.", ai=aim(1, (2.1, "has_government = nationalist"), (0.4, POOR)))
N("W15", "W1", "Generic_Outside_Aid", [DIP, FOR], [idea("donante"), money(-0.31), pp(17), opin("ETH", "good_15"), opin("BAN", "good_15"), opin("KEN", "good_15")], "Ser el que da", "To Be the One Who Gives",
  "El 0,7% del ingreso, según la promesa. El 0,31%, según el cheque.", "0.7% of income, according to the promise. 0.31%, according to the cheque.",
  avail=tt("rich", RICH, "El PIB por habitante supera los 23 mil dólares.", "GDP per head is above 23 thousand dollars."), ai=aim(2, (0.4, BROKE)))
N("W16", "W12|W13", "focus_generic_improve_roads", [IND, ECO], [works("infrastructure", "infrastructure"), money(-0.07), stab(0.01)], "La ruta que faltaba", "The Missing Road",
  "Doscientos kilómetros que antes eran dos días y ahora son una mañana. El primer camión va vacío, para la foto.", "Two hundred kilometres that used to be two days and are now a morning. The first lorry is empty, for the photograph.", ai=aim(2))
N("W17", "W2", "refugees", [STA, DIP], [idea("papeles"), opin("GER", "good_15"), gov(-0.013),
  "custom_effect_tooltip = mdr_gen_tt_camps_open\n\t\thidden_effect = { if = { limit = { has_variable = mdr_ref_camp_k check_variable = { mdr_ref_camp_k > 0.4 } } set_temp_variable = { mdr_ref_people = mdr_ref_camp_k } multiply_temp_variable = { mdr_ref_people = 1000 } add_to_variable = { mdr_ref_k = mdr_ref_camp_k } set_variable = { mdr_ref_camp_k = 0 } capital_scope = { add_manpower = mdr_ref_people } mdr_ref_refresh = yes } }"],
  "Papeles para los que llegaron", "Papers for Those Who Came",
  "Un sello, una foto y el derecho a trabajar. En la fila hay un juez, dos parteras y un campeón de ajedrez.", "A stamp, a photograph and the right to work. In the queue there are a judge, two midwives and a chess champion.",
  avail=HOSTS, ai=aim(1, (2.1, WEST), (0.4, SHAKY), (0.2, "has_government = nationalist")))
txt("mdr_gen_tt_camps_open", "Los refugiados de los campamentos se instalan en el país y pueden trabajar.", "The refugees in the camps settle in the country and may work.")
N("W18", "W2", "un_pko", [STA, DIP], [money(0.05), pp(11), stab(0.01), unrest(2), opin("GER", "good_15")], "Campamentos con fecha", "Camps with an End Date",
  "Carpas blancas para seis meses. En el campamento del sur ya hay una panadería y un cementerio.", "White tents for six months. The southern camp already has a bakery and a cemetery.", avail=HOSTS, ai=aim(1, (1.7, POOR)))
N("W19", "W3|W4", "diplomatic_treaty", [DIP, FOR], ["if = { limit = { NOT = { has_country_flag = mdr_treaty_8 } } set_temp_variable = { mdr_treaty_id = 8 } mdr_treaty_join = yes }",
  "if = { limit = { date > 2008.12.3 NOT = { has_country_flag = mdr_treaty_9 } } set_temp_variable = { mdr_treaty_id = 9 } mdr_treaty_join = yes }", opin("CAN", "good_15"), opin("NRY", "good_15"), pp(9)],
  "Firmar contra las minas", "Sign against Mines",
  "Se destruyen cuarenta mil minas en un pozo. El sargento que las sembró indica dónde estaban las otras.", "Forty thousand mines are destroyed in a pit. The sergeant who laid them points out where the others were.", avail=PEACE, ai=aim(1, (2.1, WEST)))
N("W20", "W3|W4", "refuse_treaty", [DIP, ARM], [exp(9), ws(0.02), fac("the_military", 5), opin("CAN", "bad_15"), home(1.3)], "No firmar nada", "Sign Nothing",
  "Los tratados los escriben los que tienen aviones para no necesitar minas.", "Treaties are written by those who have aeroplanes, so as not to need mines.", ai=aim(1, (1.7, NOVOTES), (2.1, WAR), (0.4, WEST)))
N("W21", "W12|W13|W14|W15", "american_partnerships", [DIP, ECO], [idea("diaspora"), money(0.08)], "Los que viven afuera", "Those Who Live Abroad",
  "Hay más compatriotas en tres barrios extranjeros que en nuestra segunda ciudad. Se les abre un consulado con sillas.", "There are more of our people in three foreign neighbourhoods than in our second city. They get a consulate with chairs.", ai=aim(1, (1.7, POOR)))
N("W22", "W6|W7 & W10|W11", "united_nations", [DIP, POL], [pp(-41), money(-0.05), fire(40, 110)], "Candidatura al Consejo de Seguridad", "Candidacy for the Security Council",
  "Hacen falta ciento veintiocho votos. Cada uno tiene un embajador, un almuerzo y un precio que no es dinero.", "It takes a hundred and twenty-eight votes. Each has an ambassador, a lunch and a price that is not money.",
  avail=f"{PEACE} mdr_is_under_western_sanctions = no", ai=aim(1, (1.7, FIRM)), cost=9)
mx("W3", "W4")
mx("W6", "W7")
mx("W8", "W9")
mx("W12", "W13", "W14", "W15")
mx("W17", "W18")
mx("W19", "W20")
