# Branch T: tourism, sport and culture.
shortcut("marca", "T1", "Turismo, deporte y cultura", "Tourism, Sport and Culture")
idea_def("aerolinea", "planess_idea", {"stability_factor": 0.01, "trade_opinion_factor": 0.04, "bureaucracy_cost_multiplier_modifier": 0.03}, "Aerolínea de bandera", "Flag Carrier",
         "Cuatro aviones, once gerentes y la mejor comida del continente.", "Four aircraft, eleven managers and the best food on the continent.")
idea_def("cielos", "generic_tourism", {"tax_gain_multiplier_modifier": 0.02, "receiving_investment_cost_modifier": -0.02}, "Cielos abiertos", "Open Skies",
         "Se llega por diecinueve euros. La valija paga aparte.", "One arrives for nineteen euros. The suitcase pays separately.")
idea_def("masas", "tourism", {"tax_gain_multiplier_modifier": 0.05, "mdr_pollution_factor": 0.04, "stability_factor": -0.01}, "Temporada alta", "High Season",
         "Los del lugar se mudaron tierra adentro. Vienen a trabajar.", "The locals have moved inland. They come back to work.")
idea_def("pocos", "well_balanced", {"tax_gain_multiplier_modifier": 0.03, "mdr_pollution_factor": -0.02, "trade_opinion_factor": 0.03}, "Pocos y caros", "Few and Dear",
         "Un permiso por día y un guía que sabe el nombre de cada pájaro.", "One permit a day and a guide who knows the name of every bird.")
idea_def("patrimonio", "political_support", {"stability_factor": 0.01, "political_power_gain": 0.02}, "Patrimonio de la humanidad", "World Heritage",
         "Ahora es de la humanidad. La humanidad paga entrada.", "It now belongs to humanity. Humanity buys a ticket.")
idea_def("casino", "arm_corporatcracy", {"tax_gain_multiplier_modifier": 0.04, "corruption_cost_factor": 0.05, "stability_factor": -0.01}, "La ruleta", "The Roulette",
         "La casa siempre gana, y un tercio de la casa es el Tesoro.", "The house always wins, and a third of the house is the Treasury.")
idea_def("festival", "political_freedom", {"stability_factor": 0.02, "political_power_gain": 0.02}, "Festival nacional", "National Festival",
         "Cinco días al año el país está de acuerdo en algo.", "For five days a year the country agrees on something.")
idea_def("escuelas_dep", "arm_sport", {"stability_factor": 0.01, "health_cost_multiplier_modifier": -0.03}, "Escuelas de campeones", "Schools for Champions",
         "De cada diez mil chicos sale un campeón y nueve mil novecientos noventa y nueve que saben nadar.", "Out of ten thousand children come one champion and nine thousand nine hundred and ninety-nine who can swim.")
idea_def("elefante", "disjointed_government", {"bureaucracy_cost_multiplier_modifier": 0.05, "stability_factor": -0.02}, "Elefante blanco", "White Elephant",
         "Sesenta mil asientos y un cuidador con perro.", "Sixty thousand seats and a watchman with a dog.")
idea_def("cine", "democracy", {"political_power_gain": 0.02, "foreign_influence_modifier": 0.05, "stability_factor": 0.01}, "Cine nacional", "National Cinema",
         "Ganó un premio en un festival francés. La vieron más franceses.", "It won a prize at a French festival. More French people saw it.")
idea_def("canal", "propaganda", {"political_power_gain": 0.05, "drift_defence_factor": 0.09, "stability_factor": 0.01}, "El canal del Estado", "The State Channel",
         "Transmite el himno, el pronóstico y al ministro, en orden de credibilidad.", "It broadcasts the anthem, the forecast and the minister, in order of credibility.")
idea_def("lenguas", "multi_ethnic_state_idea", {"stability_factor": 0.02, "education_cost_multiplier_modifier": 0.03}, "Todas las lenguas", "Every Language",
         "Los billetes dicen cuánto valen de cuatro maneras.", "The banknotes say what they are worth in four ways.")
idea_def("una_lengua", "national_mobilization", {"war_support_factor": 0.03, "political_power_gain": 0.03, "stability_factor": -0.02}, "Una sola lengua", "One Language",
         "En la escuela del norte hay un cartel nuevo que la mitad de los padres no entiende.", "In the northern school there is a new sign that half the parents cannot read.")
idea_def("sede", "triumphant_will", {"stability_factor": 0.02, "political_power_gain": 0.07, "bureaucracy_cost_multiplier_modifier": 0.05}, "País anfitrión", "Host Country",
         "Pintaron las fachadas que se ven desde el micro.", "They painted the façades one can see from the bus.")
idea_def("marca", "political_power_bonus", {"stability_factor": 0.02, "foreign_influence_modifier": 0.07, "receiving_investment_cost_modifier": -0.04, "political_power_gain": 0.04}, "El país que se ve", "The Country They See",
         "En los mapas de afuera, por fin, escriben bien el nombre.", "On foreign maps, at last, they spell the name right.")

N("T1", "", "broadway", [POL, DIP], [pp(17), money(-0.02)], "La marca país", "The Country as a Brand",
  "Una agencia cobra por descubrir que somos «auténticos». El logotipo es un pájaro.", "An agency is paid to discover that we are «authentic». The logo is a bird.", avail=gen("strengthen_government", "diplomatic_positions", "trade_with_the_neighbors"))
N("T2", "T1", "women_in_aviation", [IND, STA], [idea("aerolinea"), money(-0.21), ws(0.01), fire(41, 850)], "Aerolínea de bandera", "A Flag Carrier",
  "Un país sin avión propio llega a las cumbres por escala. Se compran cuatro, usados.", "A country without its own aeroplane reaches summits by connecting flight. Four are bought, second-hand.", ai=aim(1, (1.9, NOVOTES), (0.3, BROKE)))
N("T3", "T1", "build_airport", [ECO, DIP], [idea("cielos"), near("good_15"), money(-0.05)], "Cielos abiertos", "Open Skies",
  "Aterriza quien quiera. El primer mes aterrizan una compañía barata y tres despedidas de soltero.", "Anyone may land. In the first month there land a cheap airline and three stag parties.", ai=aim(1, (1.7, WEST)))
N("T4", "T2|T3", "economic_tourism", [ECO, IND], [idea("masas"), money(0.14), works("infrastructure"), fac("small_medium_business_owners", 5)], "Hoteles hasta el horizonte", "Hotels to the Horizon",
  "Hay una sombrilla por habitante y un habitante por sombrilla.", "There is one parasol per inhabitant and one inhabitant per parasol.", ai=aim(1, (1.7, BROKE), (1.5, "controls_a_coastal_state = yes")))
N("T5", "T2|T3", "Mountain_Top_Mining", [ECO, ENV], [idea("pocos"), money(0.05), stab(0.01)], "Pocos y caros", "Few and Dear",
  "La montaña admite treinta visitantes por día. El de la cola treinta y uno ofrece comprar la montaña.", "The mountain admits thirty visitors a day. Number thirty-one offers to buy the mountain.")
N("T6", "T4|T5", "partnership_with_unesco", [DIP, STA], [idea("patrimonio"), money(-0.05), pp(7)], "Ruinas con cartel", "Ruins with a Sign",
  "Un comité de París declara que las piedras donde pastaban las cabras son de todos. Se avisa a las cabras.", "A committee in Paris declares that the stones where the goats grazed belong to everyone. The goats are told.")
N("T7", "T6", "algeria_culture", [DIP, POL], [ws(0.02), gov(0.009), opin("ENG", "bad_15"), opin("FRA", "bad_15"), fire(42, 90)], "Que devuelvan las piezas", "Give Back the Pieces",
  "Están en la sala 24, detrás de un vidrio, con una etiqueta que dice «adquirido».", "They are in room 24, behind glass, with a label that says «acquired».",
  avail="NOT = { tag = ENG } NOT = { tag = FRA } country_exists = ENG", ai=aim(1, (1.6, "has_government = nationalist"), (0.3, RICH)))
N("T8", "T4", "Focus_Roll_the_Dice", [ECO, COR], [idea("casino"), money(0.23), corr_up(), fac("the_clergy", -9), fac("the_ulema", -13)], "La ruleta", "The Roulette",
  "Un barrio entero de luces donde está prohibido jugar a los que nacieron acá.", "A whole quarter of lights where those born here are forbidden to play.", ai=aim(1, (2.1, CROOKED), (0, "has_government = fascism")))
N("T9", "T4|T5", "film_industry2", [STA, POL], [idea("festival"), money(-0.06), protest(-5)], "Cinco días de música", "Five Days of Music",
  "El presidente baila. Las encuestas suben dos puntos y los memes, doscientos.", "The president dances. The polls go up two points and the memes two hundred.", ai=aim(1, (1.6, VOTES)))
N("T10", "T1", "olympics", [STA, EXP], [idea("escuelas_dep"), money(-0.09), stab(0.01)], "Escuelas de campeones", "Schools for Champions",
  "Pileta, leche y un entrenador que perdió una final hace veinte años y no lo superó.", "A pool, milk and a coach who lost a final twenty years ago and has not got over it.", ai=aim(1, (1.6, LEFT), (1.5, POOR)))
N("T11", "T1", "expandyouthnati", [POL, DIP], [money(-0.04), ws(0.03), gov(0.007), corr_up()], "Un goleador con pasaporte nuevo", "A Striker with a New Passport",
  "Aprendió el himno en el avión. Canta la segunda estrofa mejor que el capitán.", "He learned the anthem on the plane. He sings the second verse better than the captain.", ai=aim(1, (1.6, RICH)))
N("T12", "T10|T11", "Generic_Pyramid", [IND, STA], [money(-0.53), gov(0.023), growth(), fac("industrial_conglomerates", 7), fire(45, 950)], "El estadio más grande", "The Biggest Stadium",
  "Sesenta mil asientos para una ciudad de noventa mil. El arquitecto dice que es una declaración.", "Sixty thousand seats for a city of ninety thousand. The architect says it is a statement.", ai=aim(1, (1.9, CROOKED), (1.6, NOVOTES), (0.3, BROKE)))
N("T13", "T10|T11", "family", [STA, INT], [money(-0.08), unrest(-6), stab(0.02), fac("labour_unions", 3)], "Quinientas canchas", "Five Hundred Pitches",
  "Un arco, una luz y un vecino con la llave. A las once se apaga la luz y sigue el partido.", "A goal, a light and a neighbour with the key. At eleven the light goes off and the match goes on.", ai=aim(1, (1.7, VOTES)))
N("T14", "T12|T13", "focus_generic_commission", [DIP, STA], [money(-0.07), pp(-23), fire(43, 240)], "Candidatura a los Juegos regionales", "Bid for the Regional Games",
  "El comité visita la sede durante tres días de sol. Se había rezado por el sol.", "The committee visits the venue for three days of sunshine. There had been prayers for the sunshine.", avail=PEACE, ai=aim(1, (0.4, BROKE)), cost=8)
N("T15", "T1", "film_industry", [STA, POL], [idea("cine"), money(-0.05), media(-1)], "Una ley de cine", "A Film Law",
  "El Estado paga la película y la película se burla del Estado. Es la cláusula más discutida.", "The state pays for the film and the film mocks the state. It is the most disputed clause.", ai=aim(1, (2.1, WEST), (0.2, NOVOTES)))
N("T16", "T1", "nasser_tv", [POL, INT], [idea("canal"), money(-0.07), media(1), unrest(3)], "El canal del Estado", "The State Channel",
  "Horario central: una telenovela histórica en la que siempre tuvimos razón.", "Prime time: a historical soap opera in which we were always right.", ai=aim(1, (2.7, NOVOTES), (0.4, WEST)))
N("T17", "T15|T16", "duolingo", [STA, INT], [idea("lenguas"), money(-0.06), unrest(-7), home(1.7)], "Todas las lenguas", "Every Language",
  "La maestra enseña a leer en la lengua de la abuela. La abuela aprende también.", "The teacher teaches reading in the grandmother's language. The grandmother learns too.", ai=aim(1, (1.7, VOTES), (0.3, "has_government = nationalist")))
N("T18", "T15|T16", "nationalist_education", [POL, INT], [idea("una_lengua"), unrest(7), ws(0.03), home(2.9), fire(44, 310)], "Una sola lengua", "One Language",
  "Un idioma, una bandera, una escuela. Dos provincias escriben la queja en el otro idioma.", "One language, one flag, one school. Two provinces write their complaint in the other language.", ai=aim(1, (3.1, "has_government = nationalist"), (1.5, NOVOTES), (0.4, SHAKY)))
N("T19", "T14|T9 & T17|T18", "Generic_Major_City", [POL, DIP], [idea("marca"), rmidea("elefante"), pp(23)], "El país que se ve", "The Country They See",
  "Un presentador extranjero pronuncia bien la capital. Es tema de tapa.", "A foreign newsreader pronounces the capital correctly. It makes the front page.", cost=9)
mx("T2", "T3")
mx("T4", "T5")
mx("T10", "T11")
mx("T12", "T13")
mx("T15", "T16")
mx("T17", "T18")
mx("T8", "T9")
