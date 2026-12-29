# Branch C: science and the digital state.
shortcut("ciencia", "C1", "Ciencia y digital", "Science and Digital")
idea_def("consejo", "scientists_defect", {"research_speed_factor": 0.02}, "Consejo de Investigación", "Research Council",
         "Doce sabios que solo coinciden en que falta presupuesto.", "Twelve scholars who agree only that the budget is short.")
idea_def("becas", "ukr_our_education", {"education_cost_multiplier_modifier": 0.05, "research_speed_factor": 0.01}, "Becas con regreso", "Scholarships with a Return Ticket",
         "Firman que vuelven. La cláusula está en letra chica y ellos tienen buena vista.", "They sign that they will come back. The clause is in small print and they have good eyes.")
idea_def("volvieron", "research_bonus", {"research_speed_factor": 0.04, "productivity_growth_modifier": 0.003}, "Los que volvieron", "Those Who Came Back",
         "Trajeron un doctorado, una pareja y otra manera de hacer café.", "They brought a doctorate, a partner and another way of making coffee.")
idea_def("de_afuera", "shared_research", {"research_speed_factor": 0.03, "receiving_investment_cost_modifier": -0.04, "foreign_influence_defense_modifier": -0.03}, "Cerebros de afuera", "Brains from Abroad",
         "En el laboratorio se habla inglés con siete acentos.", "In the laboratory English is spoken in seven accents.")
idea_def("remesas", "foreign_capital", {"tax_gain_multiplier_modifier": 0.03, "consumer_goods_factor": 0.01, "total_workforce_modifier": -0.01}, "Giros a fin de mes", "Transfers at Month's End",
         "El país exporta enfermeras e importa sus sueldos.", "The country exports nurses and imports their wages.")
idea_def("red_publica", "internet_icon", {"productivity_growth_modifier": 0.003, "stability_factor": 0.01}, "Red pública", "Public Network",
         "Hay señal en la plaza, en la escuela y debajo del mango.", "There is a signal in the square, at the school and under the mango tree.")
idea_def("operadoras", "tower_investment", {"tax_gain_multiplier_modifier": 0.02, "receiving_investment_cost_modifier": -0.03}, "Tres operadoras", "Three Operators",
         "Compiten en todo menos en el precio.", "They compete in everything but price.")
idea_def("cortafuegos", "political_censorship", {"foreign_influence_defense_modifier": 0.11, "productivity_growth_modifier": -0.003, "research_speed_factor": -0.01, "political_power_gain": 0.04}, "Cortafuegos", "Firewall",
         "La mitad de las páginas no existe. Los chicos de catorce años conocen el camino.", "Half of all pages do not exist. Fourteen-year-olds know the way round.")
idea_def("sin_papel", "digitalize_idea", {"bureaucracy_cost_multiplier_modifier": -0.09, "corruption_cost_factor": -0.05}, "Gobierno sin papel", "Paperless Government",
         "Se nace, se vota y se hereda desde el teléfono.", "One is born, votes and inherits by telephone.")
idea_def("escudo", "cctv_cluster", {"cyber_defense_rating_modifier": 2, "foreign_influence_defense_modifier": 0.03}, "Guardia digital", "Digital Guard",
         "Veintidós personas sin sol defienden la red eléctrica.", "Twenty-two people without sunlight defend the power grid.")
idea_def("parque", "freedom", {"research_speed_factor": 0.02, "tax_gain_multiplier_modifier": 0.01, "receiving_investment_cost_modifier": -0.04}, "Parque de garajes", "A Park of Garages",
         "De cada cien empresas mueren noventa. Las otras diez pagan los almuerzos.", "Of every hundred companies ninety die. The other ten pay for lunch.")
idea_def("satelite", "satellite_treaties_icon", {"research_speed_factor": 0.02, "stability_factor": 0.01, "political_power_gain": 0.02}, "Uno nuestro allá arriba", "One of Ours Up There",
         "Los chicos lo buscan de noche. Suelen señalar un avión.", "Children look for it at night. They usually point at an aeroplane.")
idea_def("saber", "industrial_focus", {"research_speed_factor": 0.04, "productivity_growth_modifier": 0.005, "education_cost_multiplier_modifier": 0.05}, "Economía del saber", "Knowledge Economy",
         "Lo que más vendemos no pesa nada.", "What we sell most weighs nothing.")

N("C1", "", "science", [RES, INT], [pp(19)], "Un laboratorio con luz", "A Laboratory with Electricity",
  "El microscopio llegó hace seis años. El enchufe, esta semana.", "The microscope arrived six years ago. The socket, this week.", avail=gen("network_infrastructure", "assure_access_to_education", "microchip_research_and_development"))
N("C2", "C1", "focus_generic_university_1", [RES, EXP], [idea("consejo"), money(-0.05)], "Consejo de Investigación", "Research Council",
  "Se convoca a los mejores. Los mejores preguntan si hay viáticos.", "The best are summoned. The best ask about travel expenses.", ai=aim(1, (1.6, MID)))
N("C3", "C2", "scientific_exchange", [RES, EXP], [idea("becas"), money(-0.11), fire(31, 1000)], "Becas con regreso", "Scholarships with a Return Ticket",
  "Trescientos chicos con una valija prestada y un pasaje de ida y vuelta abierto.", "Three hundred youngsters with a borrowed suitcase and an open return.", ai=aim(1, (1.7, MID), (0.4, BROKE)))
N("C4", "C2", "german_greencard", [RES, DIP], [idea("de_afuera"), money(-0.05), gov(-0.007)], "Cerebros de afuera", "Brains from Abroad",
  "Visa en una semana, vecinos amables y un colegio que enseña en inglés. Lo difícil fue lo de los vecinos.", "A visa in a week, kind neighbours and a school that teaches in English. The hard part was the neighbours.", ai=aim(1, (2.7, RICH), (0.2, POOR), (0.4, "has_government = nationalist")))
N("C5", "C2", "generic_airport_icon", [ECO, STA], [idea("remesas"), unrest(-5), stab(0.01)], "Que se vayan y manden", "Let Them Go and Send",
  "El Estado imprime formularios para emigrar. En el aeropuerto hay un mural que dice «no nos olviden».", "The state prints forms for emigrants. At the airport a mural says «do not forget us».", ai=aim(1, (3.1, POOR), (0.1, RICH)))
N("C6", "C3|C4|C5", "generic_university", [RES, IND], [build("mdr_regional_university"), money(-0.33), stab(0.01)], "Universidad en la provincia", "A University in the Provinces",
  "La capital dice que no hay profesores dispuestos. Los profesores dicen que nadie les preguntó.", "The capital says no professors are willing. The professors say nobody asked them.", ai=aim(1, (0.4, BROKE)), cost=8)
N("C7", "C1", "economic_internet", [IND, STA], [idea("red_publica"), works("network_infrastructure"), money(-0.23), gov(0.009)], "La red es del Estado", "The Network Belongs to the State",
  "El cable llega primero a los pueblos que votan bien y al año siguiente a los demás.", "The cable reaches first the towns that vote well, and the year after, the rest.", ai=aim(1, (2.1, LEFT), (0.4, BROKE)))
N("C8", "C1", "KyivStar", [IND, ECO], [idea("operadoras"), works("network_infrastructure"), money(0.09)], "Tres operadoras y un regulador", "Three Operators and a Regulator",
  "Las licencias se subastan en una mañana. El regulador llega al mediodía.", "The licences are auctioned in one morning. The regulator arrives at noon.", ai=aim(1, (1.7, WEST), (1.6, BROKE)))
N("C9", "C7|C8", "free_internet", [INT, POL], [media(-1), unrest(-4), bonus("CAT_internet", 0.23), stab(0.01)], "Red abierta", "An Open Network",
  "Insultos, recetas, denuncias y gatos. El ministro lee lo que dicen de él y cierra la pestaña, que es todo lo que puede cerrar.",
  "Insults, recipes, complaints and cats. The minister reads what they say of him and closes the tab, which is all he can close.", ai=aim(1, (3.1, WEST), (0.1, NOVOTES)))
N("C10", "C7|C8", "great_firewall_china", [INT, POL], [media(1), idea("cortafuegos"), unrest(5), opin("USA", "bad_15"), money(-0.09), fire(33, 360)], "Cortafuegos", "Firewall",
  "Un edificio sin ventanas decide qué ventanas se abren.", "A building without windows decides which windows open.", ai=aim(1, (3.7, NOVOTES), (0.1, WEST)))
N("C11", "C9|C10", "generic_mail", [INT, COR], [idea("sin_papel"), corr_down(), money(-0.13), fire(32, 400)], "Gobierno sin papel", "Paperless Government",
  "El sello de goma tenía ciento dos años y tres empleados. Se jubilan los cuatro.", "The rubber stamp was a hundred and two years old and had three clerks. All four retire.", ai=aim(1, (1.7, MID)))
N("C12", "C11", "cyberspace_protection", [IND, RES], [build("mdr_data_center", "internet_station > 1"), money(-0.39), home(2.1)], "Nube propia", "A Cloud of Our Own",
  "Los datos del país duermen en el país, en un galpón frío que gasta lo que una ciudad.", "The country's data sleep in the country, in a cold shed that uses as much power as a city.",
  avail="date > 2008.1.1 " + tt("net2", "any_owned_state = { internet_station > 1 }", "Tenemos un estado con red de internet de nivel 2.", "We have a state with a level 2 internet network."), ai=aim(1, (2.1, RICH), (0.3, POOR)))
N("C13", "C11", "cyberwarfare", [ECO, DIP], [money(0.05), sway("USA", 2.3), opin("USA", "good_15"), bonus("CAT_information_technology", 0.23)], "Nube alquilada", "A Rented Cloud",
  "Es más barata, más rápida y está en Virginia.", "It is cheaper, faster and in Virginia.", avail="date > 2008.1.1 country_exists = USA", ai=aim(1, (1.9, POOR), (0.3, LEFT), (0, "tag = USA")))
N("C14", "C6", "generic_office_construct", [RES, ECO], [idea("parque"), money(-0.17), bonus("CAT_information_technology", 0.27), fac("small_medium_business_owners", 7)], "Parque de garajes", "A Park of Garages",
  "Un galpón con wifi, sillas de colores y una mesa de ping-pong que Auditoría observó dos veces.", "A shed with wifi, coloured chairs and a ping-pong table that the auditors have queried twice.", ai=aim(1, (1.7, MID)))
N("C15", "C6", "microschip_production", [IND, RES], [works("microchip_plant"), money(-0.57), fac("industrial_conglomerates", 5), bonus("CAT_microchips", 0.23)], "Una fábrica sin polvo", "A Factory without Dust",
  "Adentro hay menos polvo que en un quirófano. Afuera, el camino sigue siendo de tierra.", "Inside there is less dust than in an operating theatre. Outside, the road is still dirt.",
  avail=gen("microchip_domestic_production") + " " + tt("middle", MID, "El PIB por habitante supera los 13 mil dólares.", "GDP per head is above 13 thousand dollars."), ai=aim(1, (0.3, BROKE)), cost=10)
N("C16", "C12|C13", "cyber_police", [INT, RES], [idea("escudo"), money(-0.07), fac("intelligence_community", 5)], "Guardia digital", "Digital Guard",
  "El primer ataque simulado dura cuatro minutos. La contraseña era el nombre del ministerio.", "The first simulated attack lasts four minutes. The password was the name of the ministry.")
N("C17", "C14|C15", "generic_space", [RES, STA], [money(-0.43), bonus("CAT_satellites", 0.29), pp(-11), fire(34, 420)], "Uno nuestro allá arriba", "One of Ours Up There",
  "Pesa ciento ochenta kilos, lleva la bandera de un lado y una cámara del otro. Falta subirlo.", "It weighs a hundred and eighty kilos, with the flag on one side and a camera on the other. It only needs to go up.", ai=aim(1, (2.1, RICH), (0.2, POOR), (0.3, BROKE)))
N("C18", "C14|C15", "recon", [ECO, DIP], [money(-0.06), growth(), sway("USA", 0.9), bonus("CAT_agriculture", 0.17)], "Alquilar una órbita", "Rent an Orbit",
  "El pronóstico, el catastro y el fútbol llegan por el satélite de otro.", "The forecast, the land registry and the football arrive by someone else's satellite.", ai=aim(1, (1.7, POOR)))
N("C19", "C16 & C17|C18", "fusion_science", [RES, ECO], [idea("saber"), rmidea("consejo"), pp(29)], "Lo que no pesa", "What Weighs Nothing",
  "El primer producto de exportación ya no viaja en barco.", "The leading export no longer travels by ship.", cost=9)
mx("C3", "C4", "C5")
mx("C7", "C8")
mx("C9", "C10")
mx("C12", "C13")
mx("C14", "C15")
mx("C17", "C18")
