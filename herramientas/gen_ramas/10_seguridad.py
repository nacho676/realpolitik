# Branch S: internal security. Three doctrines that exclude each other; each one leaves its own bill (generico_eventos.py).
shortcut("seguridad", "S1", "Seguridad interna", "Internal Security")
idea_def("barrio", "police_02", {"stability_factor": 0.01, "police_cost_multiplier_modifier": 0.05, "corruption_cost_factor": -0.05}, "Policía de barrio", "Neighbourhood Police",
         "El agente sabe el nombre del panadero y el panadero sabe el del agente. Eso no sale en las estadísticas.", "The officer knows the baker's name and the baker knows the officer's. No statistic counts it.")
idea_def("mano_dura", "roit_police_idea", {"stability_factor": 0.02, "political_power_gain": 0.03, "police_cost_multiplier_modifier": 0.09, "foreign_influence_defense_modifier": 0.03}, "Mano dura", "The Iron Hand",
         "El delito bajó. También bajaron las denuncias, y nadie investiga cuál de las dos cosas pasó primero.", "Crime is down. So are the reports, and nobody is asking which came first.")
idea_def("cuartel", "politicised_army2", {"stability_factor": 0.02, "army_org_factor": -0.03, "personnel_cost_multiplier_modifier": 0.05, "war_support_factor": 0.02}, "Soldados de patrulla", "Soldiers on Patrol",
         "Los soldados aprendieron a pedir documentos. Desaprendieron otras cosas.", "The soldiers have learned to ask for papers. They have unlearned other things.")
idea_def("carceles", "prisoners", {"stability_factor": 0.01, "police_cost_multiplier_modifier": 0.05}, "Celdas llenas", "Full Cells",
         "Cada celda para cuatro tiene once. El presupuesto sigue diciendo cuatro.", "Every cell for four holds eleven. The budget still says four.")
idea_def("tregua", "deal_with_the_devil", {"stability_factor": 0.03, "political_power_gain": -0.03, "corruption_cost_factor": 0.07}, "La tregua", "The Truce",
         "Nadie la firmó y todos la cumplen, por ahora.", "Nobody signed it and everybody keeps it, for now.")
idea_def("legal", "marijuana", {"tax_gain_multiplier_modifier": 0.02, "police_cost_multiplier_modifier": -0.05, "stability_factor": -0.01}, "Mercado legal", "A Legal Market",
         "Lo que antes se quemaba ahora lleva factura.", "What used to be burned now comes with an invoice.")
idea_def("frontera", "ces_border_reform", {"police_cost_multiplier_modifier": 0.05, "foreign_influence_defense_modifier": 0.05, "trade_opinion_factor": -0.03}, "Guardia de fronteras", "Border Guard",
         "Garitas nuevas, perros nuevos y los senderos de siempre.", "New posts, new dogs and the same old footpaths.")
idea_def("calle_paz", "police_badge", {"stability_factor": 0.02, "police_cost_multiplier_modifier": -0.05, "productivity_growth_modifier": 0.003}, "La calle en paz", "A Quiet Street",
         "Las persianas bajan a las diez, porque es tarde y no por miedo.", "The shutters come down at ten, because it is late and not out of fear.")

N("S1", "", "Ministry_of_internal_affairs_soo", [INT, POL], [pp(37)], "La calle y el cuartel", "The Street and the Barracks",
  "El Ministerio del Interior tiene cuatro cuerpos de policía, dos radios incompatibles y ningún mapa común. Alguien tiene que decidir para quién trabajan.",
  "The Interior Ministry has four police forces, two incompatible radio systems and no shared map. Somebody has to decide whom they work for.",
  avail=gen("political_reform"), ai=aim(1, (2.3, SHAKY)))
N("S2", "S1", "police_reform", [INT, COR], [stab(0.01), money(-0.03), corr_down()], "Contar a los policías", "Counting the Police",
  "El censo encuentra once mil agentes en la nómina y nueve mil en la calle. Los dos mil de diferencia cobran puntualmente.",
  "The census finds eleven thousand officers on the payroll and nine thousand on the street. The other two thousand are paid on time.", ai=aim(1, (2.1, CROOKED)))
N("S3", "S2", "HK_police_department", [INT, STA], [idea("barrio"), money(-0.07), protest(-5)], "Policía de barrio", "Neighbourhood Police",
  "Menos patrulleros y más zapatos. Es lento, no luce en los noticieros y en cinco años se nota.",
  "Fewer cars and more shoes. It is slow, it looks dull on the news, and in five years it shows.", ai=aim(1, (3.1, VOTES), (0.3, NOVOTES), (0.4, SHAKY)))
N("S4", "S2", "secret_police", [INT, STA], [idea("mano_dura"), civil("assembly", 3), unrest(5), fire(1, 300)], "Mano dura", "The Iron Hand",
  "Penas dobles, allanamientos sin orden y conferencias de prensa con los detenidos de rodillas. Funciona enseguida. Después también hay que explicarlo.",
  "Double sentences, raids without warrants and press conferences with prisoners on their knees. It works at once. Later it also has to be explained.", ai=aim(1, (3.3, NOVOTES), (0.4, WEST), (1.9, SHAKY)))
N("S5", "S2", "army_marching", [INT, ARM], [idea("cuartel"), exp(9), fac("the_military", 7), fire(3, 400)], "El ejército a la esquina", "The Army on the Corner",
  "Hay soldados de sobra y policías de menos. La Constitución dice algo al respecto, pero está escrita en futuro.",
  "There are soldiers to spare and policemen to seek. The constitution has a view on this, but it is written in the future tense.", ai=aim(1, (2.7, "has_idea = the_military"), (0.2, WAR), (1.7, SHAKY)))
N("S6", "S3", "Generic_Working_Class_Family", [INT, STA], [protest(-7), gov(0.013), pp(-11)], "Mesas de vecinos", "Neighbours at the Table",
  "Los martes, en la escuela, los vecinos dicen dónde falta una lámpara. El comisario anota. El milagro es que después hay una lámpara.",
  "On Tuesdays, at the school, the neighbours say where a street light is missing. The chief takes notes. The miracle is that later there is a light.", ai=aim(1, (1.9, VOTES)))
N("S7", "S4|S5", "HK_elite_team", [INT, ARM], [exp(13), ws(0.02), fac("the_military", 3), money(-0.05)], "Unidades de élite", "Elite Units",
  "Cascos negros, visores verdes y un nombre de animal. El primer año entran por puertas de narcotraficantes; el segundo, por puertas.",
  "Black helmets, green visors and an animal for a name. In the first year they go through drug lords' doors; in the second, through doors.")
N("S8", "S4|S5", "focus_indonesian_prison", [INT, STA], [idea("carceles"), money(-0.19), unrest(3), fire(4, 450)], "Más celdas", "More Cells",
  "Un penal nuevo cada año. Las empresas constructoras votan a favor.", "A new prison every year. The building firms are in favour.", ai=aim(1, (1.7, SHAKY)))
N("S9", "S3", "alg_judge", [INT, POL], [stab(0.01), money(0.04), unrest(-4), fire(5, 380)], "Menos presos", "Fewer Prisoners",
  "Tobilleras, trabajo comunitario y libertad vigilada para quien robó una bicicleta. Hasta que uno roba otra cosa.",
  "Ankle tags, community work and probation for whoever stole a bicycle. Until one of them steals something else.", ai=aim(1, (1.7, WEST), (0.3, SHAKY)))
N("S10", "S2", "anti_mafia", [INT, COR], [pp(-13), exp(3)], "Comisión contra las bandas", "Commission on the Gangs",
  "El informe tiene trescientas páginas y un anexo secreto con nombres. El anexo es lo único que todos leyeron.",
  "The report runs to three hundred pages and a secret annex with names. The annex is the only part everyone has read.", ai=aim(1, (1.9, CROOKED)))
N("S11", "S10", "money_laundering", [COR, ECO], [corr_down(), money(0.17), fac("international_bankers", -5), fac("oligarchs", -5)], "Seguir el dinero", "Follow the Money",
  "Las bandas entierran a sus muertos y depositan sus billetes. Es más fácil abrir una cuenta que una tumba.",
  "The gangs bury their dead and bank their notes. An account is easier to open than a grave.", ai=aim(1, (2.3, VOTES), (0.4, CROOKED)))
N("S12", "S10", "Generic_Secret_Meeting", [INT, STA], [idea("tregua"), corr_up(), protest(-9), fire(6, 600)], "Pactar una tregua", "Make a Truce",
  "Un obispo, un exsargento y tres jefes de banda en una casa sin número. Los homicidios bajan a la mitad el lunes.",
  "A bishop, a former sergeant and three gang leaders in a house without a number. By Monday the murders have halved.", ai=aim(1, (2.7, CROOKED), (0.3, WEST)))
N("S13", "S10", "legalize_all_drugs", [ECO, INT], [idea("legal"), fac("the_clergy", -7), opin("USA", "bad_15"), gov(-0.007)], "Legalizar y cobrar", "Legalise and Tax",
  "Hacienda calcula que la mitad de la guerra contra las drogas cabe en un formulario.", "The Treasury reckons that half of the war on drugs fits on one form.",
  ai=aim(0.4, (3.1, "has_government = democratic check_variable = { gdp_per_capita > 13 }"), (0, "has_government = fascism"), (0.2, "date < 2012.1.1")))
N("S14", "S11|S9", "judiciary_reform", [POL, COR], [corr_down(), pp(-17), stab(0.02)], "Jueces con escolta", "Judges with Bodyguards",
  "Una jueza vive en un hotel con cuatro custodios desde que firmó una sentencia. Las otras miran el hotel.",
  "One judge has lived in a hotel with four guards since she signed a sentence. The others look at the hotel.", ai=aim(1, (1.9, VOTES)))
N("S15", "S6|S7", "Generic_Intelligence_Gathering", [INT, POL], [stab(0.01), money(-0.09), "increase_centralization = yes"], "Cédula única", "One Identity Card",
  "Hay personas con tres documentos y pueblos sin ninguno. La nueva cédula los junta a todos en la misma base de datos, lo cual tranquiliza e inquieta.",
  "Some people have three papers and some villages have none. The new card puts them all in the same database, which is both a comfort and a worry.")
N("S16", "S15", "cctv", [INT, STA], [civil("surveillance", 3), stab(0.03), unrest(6), fac("intelligence_community", 9), money(-0.13)], "Una cámara en cada esquina", "A Camera on Every Corner",
  "El contrato incluye reconocimiento facial y un folleto donde todos sonríen.", "The contract includes facial recognition and a brochure in which everyone is smiling.",
  ai=aim(1, (3.1, NOVOTES), (0.4, WEST), (1.5, SHAKY)))
N("S17", "S15", "Generic_Liberalism", [POL, STA], [civil("surveillance", 1), gov(0.011), unrest(-7), fac("intelligence_community", -7)], "La carta sigue cerrada", "The Letter Stays Sealed",
  "Una ley corta: el Estado no lee lo que no le escribieron. Los servicios piden una excepción por página.",
  "A short law: the state does not read what was not written to it. The services ask for one exception per page.", ai=aim(1, (2.9, WEST), (0.1, NOVOTES)))
N("S18", "S3|S12", "restrictive_gun_laws", [INT, STA], [stab(0.03), money(-0.08), unrest(-3)], "Fusiles por bicicletas", "Rifles for Bicycles",
  "Se entrega un arma y nadie pregunta. Aparecen escopetas de los abuelos, una ametralladora y un cañón que nadie sabe cómo llegó.",
  "Hand in a gun and no questions are asked. In come grandfathers' shotguns, a machine gun and a cannon nobody can account for.")
N("S19", "S2", "border_guard_nss", [INT, ARM], [idea("frontera"), "increase_migration_law = yes", exp(5), near("bad_15")], "Cerrar los senderos", "Close the Footpaths",
  "La frontera tiene once pasos oficiales y ciento cuarenta con nombre propio.", "The border has eleven official crossings and a hundred and forty with names of their own.",
  ai=aim(1, (2.3, "has_government = nationalist"), (2.1, tt("camps", "check_variable = { mdr_ref_camp_k > 1 }", "Tenemos refugiados en campamentos.", "We have refugees in camps."))))
N("S20", "S2", "Generic_Redraw_Borders", [INT, ECO], ["decrease_migration_law = yes", near("good_15"), growth(), stab(-0.01)], "La frontera que deja pasar", "A Border That Lets Through",
  "La feria del domingo cruza la línea dos veces. Se legaliza la feria.", "The Sunday market crosses the line twice. The market is made legal.", ai=aim(1, (1.7, WEST), (0.3, SHAKY)))
N("S21", "S14|S8|S18 & S16|S17", "police_funding_bonus", [STA, INT], [idea("calle_paz"), rmidea("carceles"), rmidea("tregua"), pp(43)], "La calle en paz", "A Quiet Street",
  "Un verano entero sin titulares. El ministro pregunta si pasa algo.", "A whole summer without headlines. The minister asks whether something is wrong.",
  avail=tt("firm", FIRM, "La estabilidad supera el 57%.", "Stability is above 57%."), cost=9)
mx("S3", "S4", "S5")
mx("S11", "S12", "S13")
mx("S16", "S17")
mx("S19", "S20")
