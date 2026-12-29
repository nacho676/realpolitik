"""Mexico: events of the restructured tree (called by make_mexico.py). Writes events/mdr_mexico_ramas_events.txt."""
from mdr_gen import O, Mod, influence, money
from arbol_comun import op, hist

A, B = hist()
LET, PRO, NEG, SOL, COU, BAN = "GFX_letter_event", "GFX_politics_protest", "GFX_politics_negotiations", "GFX_generic_soldiers", "GFX_court", "GFX_banking_crisis"
ONE = "base = 100"


def party(i, v):
    return f"set_temp_variable = {{ party_index = {i} }} set_temp_variable = {{ party_popularity_increase = {v} }} set_temp_variable = {{ temp_outlook_increase = {v} }} change_relative_party_popularity = yes"


def cartel(s, i=0):
    return f"set_temp_variable = {{ cart_strength_change = {s} }} set_temp_variable = {{ cart_influence_change = {i} }} modify_cartel_variables_effect = yes"


def back(n, days=7):
    return f"hidden_effect = {{ if = {{ limit = {{ country_exists = MEX }} MEX = {{ country_event = {{ id = mdr_mexx.{n} days = {days} }} }} }} }}"


def later(n, days):
    return f"hidden_effect = {{ country_event = {{ id = mdr_mexx.{n} days = {days} }} }}"


def tidea(i, days):
    return f"add_timed_idea = {{ idea = {i} days = {days} }}"


def pp(n): return f"add_political_power = {n}"
def stab(v): return f"add_stability = {v}"


def write():
    m = Mod("mdr_mexx", "mexico_eventos.py (run by make_mexico.py)")
    PAN, PRI, PRD, MOR = 1, 2, 3, 5
    I, E = m.idea, m.ev
    P15, P25, P50, N15, N25, N50 = ("mdr_mex_rel_" + x for x in ("15", "25", "50", "neg_15", "neg_25", "neg_50"))
    UP, DOWN = "increase_corruption = yes", "decrease_corruption = yes"
    HALF = ("Más o menos una de cada tres veces cambia el ganador.", "Roughly one time in three the winner changes.")

    E(1, ("Una elección con un candidato menos", "An Election with One Candidate Fewer"),
      ("El nombre que iba primero en las encuestas no está en la boleta. En las mamparas aparecen papelitos pegados con cinta que dicen el nombre a mano. El instituto electoral los cuenta aparte, por curiosidad, y después guarda el número en un cajón.",
       "The name that led the polls is not on the ballot. Voters stick slips of paper on it with tape, with the name written by hand. The electoral institute counts them separately, out of curiosity, and then puts the figure away in a drawer."),
      [O(("El número queda en el cajón", "The figure stays in the drawer"), pp(19) + " " + stab(-0.07) + " " + party(PAN, 0.05) + " " + tidea("mdr_mexx_taped_names", 1460), A),
       O(("Publicarlo y convocar a una reforma", "Publish it and call for a reform"), pp(-31) + " " + stab(0.05) + " " + party(PRD, 0.09), B)], pic="GFX_PNL_elections")
    E(2, ("Se terminó de contar", "The Count Is Over"),
      ("Después de tres semanas, la última caja es de una secundaria de Iztapalapa. Trae cuatrocientas doce boletas, un chicle y una carta de amor. El presidente del tribunal pide silencio y lee dos números muy parecidos.",
       "After three weeks, the last box comes from a secondary school in Iztapalapa. It holds four hundred and twelve ballots, a piece of chewing gum and a love letter. The president of the court asks for silence and reads out two very similar numbers."),
      [O(("Que gobierne quien ganó", "Let the winner govern"), "random_list = { 63 = { mdr_gov_mex_calderon = yes " + stab(0.05) + " " + pp(23) + " " + party(PAN, 0.05) + " } 37 = { " + stab(0.03) + " " + party(PRD, 0.17) + " set_country_flag = mdr_mex_recount_left mdr_gov_mex_amlo06 = yes } }", "base = 80", tt=HALF),
       O(("Un gobierno con los dos adentro", "A government with both of them inside"), stab(0.09) + " " + pp(-43) + " " + party(PRD, 0.05) + " " + party(PAN, 0.03) + " " + tidea("mdr_mexx_cohabitation", 1095), "base = 20")], pic="GFX_PNL_elections")
    E(3, ("La verdad histórica prescribe", "The Historical Truth Expires"),
      ("Agosto de 2022. Una comisión oficial llama a Ayotzinapa por su nombre: crimen de Estado. El exprocurador es detenido en la puerta de su casa. En el informe hay capturas de pantalla, y en las capturas hay militares.",
       "August 2022. An official commission calls Ayotzinapa by its name: a crime of the state. The former attorney general is arrested on his doorstep. The report contains screenshots, and the screenshots contain soldiers."),
      [O(("Frenar en la puerta del cuartel", "Stop at the barracks gate"), pp(17) + " " + stab(-0.03) + " " + party(MOR, -0.02), A),
       O(("Veinte órdenes de aprehensión contra militares", "Twenty arrest warrants for soldiers"), pp(-29) + " " + stab(0.05) + " army_experience = -11 " + DOWN, B)], pic="GFX_report_event_Arrest", comment="Real: 18-19 August 2022.")
    E(4, ("Un exdirector en Málaga", "A Former Director in Málaga"),
      ("La policía española detiene en una urbanización de La Zagaleta a un exdirector de Pemex que llevaba nueve meses prófugo. Ofrece contar todo: quién recibió, cuánto y en qué restaurante. A cambio quiere cenar en casa.",
       "Spanish police arrest a former Pemex director in a gated estate at La Zagaleta after nine months on the run. He offers to tell everything: who received what, and in which restaurant. In exchange he wants to have dinner at home."),
      [O(("Aceptar el trato y publicar los nombres", "Take the deal and publish the names"), DOWN + " " + pp(-23) + " " + stab(-0.03) + " " + party(PRI, -0.05) + " " + party(PAN, -0.03), "base = 45"),
       O(("Que cene en la cárcel y hable igual", "Let him dine in prison, and talk all the same"), DOWN + " " + pp(-9) + " " + stab(0.02), "base = 35"),
       O(("Negociar los nombres con sus dueños", "Negotiate the names with their owners"), money(0.05) + " " + pp(37) + " " + UP, "base = 20")], pic="GFX_report_event_Arrest", comment="Real arrest: February 2020.")
    E(5, ("El primer examen", "The First Examination"),
      ("Se presentaron nueve mil abogados para mil cuatrocientos juzgados. Aprobaron quinientos. Entre los reprobados hay once apellidos que llevaban tres generaciones en el mismo circuito.",
       "Nine thousand lawyers sat for fourteen hundred judgeships. Five hundred passed. Among those who failed are eleven surnames that had spent three generations on the same circuit."),
      [O(("Dejar vacantes las sillas que falten", "Leave the remaining seats empty"), stab(-0.02) + " " + DOWN + " " + pp(-11), "base = 60"),
       O(("Bajar un poco la nota", "Lower the pass mark a little"), stab(0.03) + " " + pp(13) + " " + UP, "base = 40")], pic=COU)
    E(6, ("Los floristas de Texcoco", "The Flower Sellers of Texcoco"),
      ("Mayo de 2006. Desalojan a ocho vendedores de flores y el pueblo que perdió la tierra cierra la carretera. Entran tres mil policías. Las mujeres detenidas denuncian violaciones en los camiones. El expediente llegará a una corte en Costa Rica.",
       "May 2006. Eight flower sellers are evicted and the town that lost its land blocks the road. Three thousand police go in. The women arrested report rape on the buses. The case file will reach a court in Costa Rica."),
      [O(("Respaldar el operativo", "Stand by the operation"), stab(-0.05) + " " + pp(17) + " " + party(PRI, 0.03) + " " + party(PRD, 0.03), A),
       O(("Detener a los mandos", "Arrest the commanders"), stab(0.03) + " " + pp(-31) + " " + party(PRI, -0.04), B)], pic=PRO, comment="Real: San Salvador Atenco, 3-4 May 2006; Inter-American Court ruling in 2018.")
    E(7, ("Los bonos del aeropuerto que no existe", "The Bonds of the Airport That Does Not Exist"),
      ("Seis mil millones de dólares en bonos vencen aunque no haya pista. Los tenedores, muy educados, preguntan con qué se los va a pagar. En Texcoco vuelven las garzas a los cimientos inundados.",
       "Six billion dollars in bonds fall due even though there is no runway. The holders ask, very politely, what they will be paid with. In Texcoco the herons are back on the flooded foundations."),
      [O(("Pagarlos con la tasa del aeropuerto viejo", "Pay them with the old airport's passenger tax"), money(-0.09) + " " + stab(0.02), A),
       O(("Recomprar y hacer un parque en el lago", "Buy them back and turn the lake into a park"), money(-0.17) + " " + stab(0.05) + " add_ideas = mdr_mexx_lake", "base = 35"),
       O(("Que esperen", "Let them wait"), tidea("mdr_mexx_bond_trouble", 900) + " " + pp(13), B)], pic=BAN)
    E(8, ("México quiere sacar el maíz del tratado", "Mexico Wants Corn Out of the Treaty"),
      ("El último arancel iba a caer en enero de 2008. Iowa vende diez millones de toneladas por año del otro lado y tiene el primer caucus de la campaña presidencial. El embajador mexicano trae tortillas de regalo.",
       "The last tariff was due to fall in January 2008. Iowa sells ten million tonnes a year across the border and holds the first caucus of the presidential campaign. The Mexican ambassador brings tortillas as a gift."),
      [O(("Aceptar una cuota para el maíz blanco", "Accept a quota for white corn"), op("MEX", P15) + " " + back(32), "base = 35"),
       O(("El tratado no se reabre", "The treaty is not reopened"), op("MEX", N15) + " " + back(33), "base = 65")], pic=NEG)
    E(32, ("El maíz blanco tiene cuota", "White Corn Gets a Quota"), ("Entra el amarillo para los puercos y se queda el blanco para las tortillas. En la sierra Mixe festejan con atole; en Chicago, un analista busca en el mapa dónde queda la sierra Mixe.", "Yellow comes in for the pigs and white stays home for the tortillas. In the Mixe sierra they celebrate with atole; in Chicago an analyst looks up where the Mixe sierra is."),
      [O(("Sembrar", "Sow"), stab(0.03) + " " + pp(23) + " " + tidea("mdr_mexx_white_corn", 3650), ONE)], pic=NEG)
    E(33, ("Panel de controversias", "Dispute Panel"), ("Washington contesta con abogados. Si México cierra la puerta al grano, ellos la cierran al aguacate, tres semanas antes del Super Bowl.", "Washington replies with lawyers. If Mexico shuts the door on the grain, they shut it on the avocado, three weeks before the Super Bowl."),
      [O(("Sostener la medida", "Hold the line"), money(-0.13) + " " + stab(0.04) + " " + op("USA", N25), "base = 40"),
       O(("Retroceder con subsidios para el campo", "Back down, with subsidies for the farms"), money(-0.07) + " " + pp(-19) + " if = { limit = { has_idea = mdr_mex_corn_out } remove_ideas = mdr_mex_corn_out }", "base = 60")], pic=COU)
    E(9, ("La arcilla llega a Washington", "The Clay Reaches Washington"),
      ("La minera china a la que le cancelaron las concesiones de Bacadéhuachi demanda a México ante el tribunal del Banco Mundial. Entretanto, LitioMx cumple dos años con oficina, director y ninguna piedra.",
       "The Chinese miner whose Bacadéhuachi concessions were cancelled sues Mexico at the World Bank's tribunal. Meanwhile LitioMx turns two, with an office, a director and not a single rock."),
      [O(("Pelear el juicio", "Fight the case"), pp(11) + " " + op("CHI", N15) + " random_list = { 55 = { " + stab(0.02) + " } 45 = { " + money(-0.19) + " } }", A, tt=("Algo más de la mitad de las veces lo ganamos; si no, hay que pagar.", "Slightly more than half the time we win it; otherwise we must pay.")),
       O(("Ofrecerles ser socios minoritarios", "Offer them a minority stake"), money(0.07) + " " + op("CHI", P25) + " " + op("USA", N15) + " " + influence("CHI", "ROOT", 1.7), B)], pic=COU, comment="Real: ICSID claim filed in 2024.")
    E(10, ("Óxido en el Tramo 5", "Rust on Section 5"),
      ("Un espeleólogo sube un video: un pilote perforó el techo de la cueva y por el agujero cae concreto al agua que se toma en Playa del Carmen. Los hoteleros llaman a la secretaría. Los murciélagos se fueron la semana pasada.",
       "A caver uploads a video: a pile has gone through the roof of the cave, and concrete is falling through the hole into the water that Playa del Carmen drinks. The hoteliers ring the ministry. The bats left last week."),
      [O(("Es un montaje", "It is staged"), pp(13) + " " + stab(-0.03) + " 840 = { add_to_variable = { mdr_pollution = 7 } clamp_variable = { var = mdr_pollution min = 0 max = 100 } }", A),
       O(("Parar, limpiar y levantar el tramo", "Stop, clean up and raise the section"), money(-0.13) + " " + stab(0.04) + " if = { limit = { has_idea = mdr_mex_cenotes } remove_ideas = mdr_mex_cenotes }", B)], pic=PRO)
    E(11, ("Una lámpara a ciento cuarenta metros", "A Lamp at a Hundred and Forty Metres"),
      ("Quince años después, alguien paga la rampa que las viudas pidieron la primera semana. Los mineros nuevos bajan despacio. Encuentran un casco con un nombre escrito a mano, y arriba hay una señora que todavía reconoce la letra.",
       "Fifteen years on, somebody pays for the ramp the widows asked for in the first week. The new miners go down slowly. They find a helmet with a name written on it by hand, and above there is a woman who still knows the handwriting."),
      [O(("Seguir hasta el último", "Go on until the last one"), money(-0.07) + " " + stab(0.05) + " " + pp(11), A),
       O(("Hacer un memorial y cerrar", "Build a memorial and close"), stab(-0.02) + " " + pp(5), B)], pic=LET, comment="Real: recovery announced in 2020; first remains found in 2024.")
    E(12, ("El fondo cumple nueve años", "The Fund Turns Nine"),
      ("Hay una crisis, los gobernadores piden abrir la caja y todos tienen razón. En Oslo mandan una tarjeta de cumpleaños con un gráfico.",
       "There is a crisis, the governors want the box opened, and they are all right. Oslo sends a birthday card with a chart on it."),
      [O(("Gastar solo los intereses", "Spend only the interest"), money(0.23) + " " + stab(0.03), "base = 60"),
       O(("Abrir la caja", "Open the box"), money(0.61) + " " + stab(0.05) + " " + UP + " if = { limit = { has_idea = mdr_mex_oil_fund } remove_ideas = mdr_mex_oil_fund }", "base = 40 modifier = { factor = 3 check_variable = { treasury < 0 } }")], pic=BAN)
    E(13, ("Tlahuelilpan, viernes a las siete", "Tlahuelilpan, Friday at Seven"),
      ("Un ducto perforado lanza un chorro de gasolina de cinco metros en un campo de alfalfa. Llegan familias con cubetas, como a una feria. Veinticinco soldados miran desde el camino porque son veinticinco. Dos horas después alguien ve una luz.",
       "A tapped pipeline sends up a five-metre jet of petrol in a field of alfalfa. Families arrive with buckets, as if to a fair. Twenty-five soldiers watch from the road because there are only twenty-five of them. Two hours later somebody sees a light."),
      [O(("Eran pobres, no delincuentes", "They were poor, not criminals"), stab(0.02) + " " + money(-0.03) + " add_manpower = -137 " + pp(-7), A),
       O(("Cárcel para quien compre y para quien venda", "Prison for buyers and sellers alike"), stab(-0.03) + " add_manpower = -137 " + cartel(-1, 0) + " " + pp(11), B)], pic="GFX_burning_oil_refinery", comment="Real: 18 January 2019, 137 dead.")
    E(14, ("Una carta de Houston", "A Letter from Houston"),
      ("La empresa que encontró Zama presenta dos avisos de controversia bajo el nuevo tratado. No quiere pleito, dice: quiere su pozo.",
       "The company that found Zama files two notices of dispute under the new treaty. It does not want a fight, it says: it wants its well."),
      [O(("Que conserve una parte y la ingeniería", "Let it keep a share and the engineering"), money(0.05) + " " + op("USA", P15) + " " + pp(-7), A),
       O(("Pemex sola", "Pemex alone"), pp(17) + " " + money(-0.07) + " " + op("USA", N15), B)], pic=LET)
    E(15, ("Un kilómetro y medio de túnel", "A Mile of Tunnel"),
      ("11 de julio de 2015, Altiplano. El preso de la celda 20 se acerca a la regadera, se agacha y no vuelve a aparecer en la cámara. Abajo hay luz, ventilación y una motocicleta sobre rieles. El custodio tarda dieciocho minutos en preocuparse.",
       "11 July 2015, Altiplano. The prisoner in cell 20 walks over to the shower, bends down and never reappears on camera. Below there is light, ventilation and a motorcycle on rails. It takes the guard eighteen minutes to start worrying."),
      [O(("Buscarlo en Sinaloa y mandarlo a Brooklyn", "Hunt him down in Sinaloa and send him to Brooklyn"), stab(-0.05) + " " + pp(-23) + " " + cartel(2, 2) + " " + op("USA", N15) + " " + later(39, 180), "base = 80"),
       O(("Negociar una entrega discreta", "Negotiate a quiet surrender"), stab(-0.02) + " " + cartel(1, 4) + " " + UP, "base = 20")], pic="GFX_report_event_Arrest", comment="Real: 11 July 2015.")
    E(39, ("Los Mochis, a la salida de una alcantarilla", "Los Mochis, out of a Drain"), ("Lo encuentran seis meses después: salió por el drenaje, robó un coche rojo y lo paró una patrulla. En la foto del motel tiene la camiseta sucia y pregunta por su película.", "He is found six months later: he came out through the sewer, stole a red car and was stopped by a patrol. In the photograph at the motel his vest is dirty and he is asking about his film."),
      [O(("Extraditarlo", "Extradite him"), cartel(-3, -2) + " " + op("USA", P25) + " " + stab(0.03), ONE)], pic="GFX_report_event_Arrest", comment="Real: 8 January 2016.")
    E(16, ("Los de la camisa azul", "The Ones in the Blue Shirts"),
      ("Dos pelotones de la Fuerza Rural se mataron entre ellos en La Ruana por un retén. Uno de los comandantes figura en una lista de buscados con otro sombrero.",
       "Two platoons of the Rural Force have killed each other at La Ruana over a checkpoint. One of the commanders appears on a wanted list in a different hat."),
      [O(("Disolver la Fuerza Rural", "Disband the Rural Force"), stab(-0.02) + " " + cartel(1, -1) + " if = { limit = { has_idea = mdr_mex_rural_force } remove_ideas = mdr_mex_rural_force }", A),
       O(("Depurarla uno por uno", "Vet them one by one"), pp(-29) + " " + cartel(-2, -2) + " " + money(-0.03) + " " + DOWN, B)], pic=SOL, comment="Real: La Ruana, December 2014.")
    E(17, ("La lista de terroristas", "The Terrorist List"),
      ("Seis cárteles mexicanos están en la misma lista que Al Qaeda. México reformó su Constitución para decir que nadie entra sin permiso. En el Pentágono hay un plan con vuelo, coordenadas y ningún mexicano en copia.",
       "Six Mexican cartels are on the same list as Al-Qaeda. Mexico has amended its Constitution to say that nobody comes in without permission. At the Pentagon there is a plan with a flight path, coordinates and no Mexican copied in."),
      [O(("Pedir extradiciones, no permisos", "Ask for extraditions, not permission"), op("MEX", P15) + " " + back(34), "base = 85"),
       O(("Un solo ataque, en la sierra", "A single strike, up in the sierra"), op("MEX", N50) + " add_political_power = 23 add_threat = 2 " + back(35), "base = 15 modifier = { factor = 0 mdr_ai_hist_war_blocked = yes }")], pic=NEG)
    E(34, ("Veintinueve en un avión", "Twenty-Nine on a Plane"), ("Una noche de febrero viajan esposados veintinueve capos a ocho ciudades. Ninguno pasó por un juez de extradición. Uno de ellos llevaba cuarenta años esperando ese avión, desde el asesinato de un agente en Guadalajara.", "One February night twenty-nine drug lords travel in handcuffs to eight cities. None of them went through an extradition judge. One had been waiting forty years for that plane, ever since the murder of an agent in Guadalajara."),
      [O(("Y vendrán más", "And there will be more"), cartel(-3, -2) + " " + op("USA", P25) + " " + stab(-0.01), "base = 80"),
       O(("La próxima vez, con juez", "Next time, with a judge"), stab(0.02) + " " + pp(-13) + " " + op("USA", N15), "base = 20")], pic="GFX_report_event_Arrest", comment="Real: 27 February 2025.")
    E(35, ("Un dron en la sierra de Badiraguato", "A Drone in the Badiraguato Sierra"), ("El laboratorio ya no está. Tampoco están la casa de al lado ni sus cinco habitantes. En la escuela de abajo, los niños dibujan el avión sin piloto.", "The laboratory is gone. So are the house next door and the five people in it. At the school below, the children draw the plane with no pilot."),
      [O(("Expulsar a los agentes y a la DEA", "Expel the agents and the DEA"), op("USA", N50) + " " + stab(0.05) + " add_war_support = 0.09 " + cartel(3, 1), "base = 50"),
       O(("Llevarlo a la ONU", "Take it to the United Nations"), pp(29) + " " + op("USA", N25) + " " + stab(0.02), "base = 40"),
       O(("Guardar silencio", "Say nothing"), stab(-0.09) + " " + pp(-31) + " " + cartel(-3, 0) + " " + influence("USA", "ROOT", 3.1), "base = 10")], pic="GFX_AFG_Drone_Event")
    E(18, ("El dron tenía algo colgado", "The Drone Was Carrying Something"),
      ("El permiso decía mirar. Anoche, en Sinaloa, miró y disparó. Murió el objetivo, su chofer y una familia que volvía de una boda. El embajador recuerda que el papel no lo prohibía.",
       "The permit said look. Last night, in Sinaloa, it looked and fired. The target died, and so did his driver and a family on their way home from a wedding. The ambassador points out that the paper did not forbid it."),
      [O(("Retirar el permiso", "Withdraw the permit"), stab(0.04) + " " + op("USA", N25) + " " + pp(-11) + " " + cartel(1, 0), "base = 60"),
       O(("Pedir que avisen antes", "Ask them to call first"), stab(-0.07) + " " + cartel(-4, -2) + " " + influence("USA", "ROOT", 2.7), "base = 40")], pic="GFX_AFG_Drone_Event")
    E(19, ("Oaxaca vota", "Oaxaca Votes"),
      ("Julio de 2010. Donde hubo barricadas hay casillas. Después de ochenta y un años el partido que mandó a la policía pierde el estado. En la calle Cinco Señores todavía se ve el asfalto quemado.",
       "July 2010. Where there were barricades there are polling stations. After eighty-one years, the party that called in the police loses the state. The burnt tarmac can still be seen at Cinco Señores."),
      [O(("Reconocer el resultado", "Recognise the result"), stab(0.05) + " " + party(PRI, -0.04), "base = 90"),
       O(("Impugnar todas las casillas", "Contest every polling station"), pp(13) + " " + stab(-0.06) + " " + party(PRI, 0.02), "base = 10")], pic="GFX_PNL_elections", comment="Real: 4 July 2010.")
    E(20, ("Otis", "Otis"),
      ("Era una tormenta a la hora de comer y un huracán de categoría cinco a medianoche. En Acapulco no queda un vidrio. Los marinos murieron amarrados a sus yates, como mandaba el patrón. El teléfono vuelve al cuarto día.",
       "It was a storm at lunchtime and a category five hurricane at midnight. In Acapulco there is not a pane of glass left. The deckhands died lashed to their yachts, as the owners had ordered. The telephones come back on the fourth day."),
      [O(("Pagar con el Fonden esa misma semana", "Pay from the disaster fund that same week"), money(-0.05) + " " + stab(0.05) + " " + pp(17), "base = 100", trig="has_idea = mdr_mex_fonden"),
       O(("Mandar al Ejército con despensas", "Send the Army with food parcels"), money(-0.13) + " " + stab(-0.03) + " army_experience = 5", A),
       O(("Endeudarse y reconstruir más lejos del mar", "Borrow, and rebuild further from the sea"), money(-0.31) + " " + stab(0.03) + " " + tidea("mdr_mexx_acapulco", 1460), B)], pic="GFX_event_news_earthquake", comment="Real: 25 October 2023.")
    E(21, ("La fila ya da la vuelta", "The Queue Goes round the Block"),
      ("Se repartieron trece mil tarjetas en dos semanas y se corrió la voz hasta Puerto Príncipe y Kinshasa. En Tapachula hay más gente esperando que tapachultecos. El plástico para imprimir se terminó el martes.",
       "Thirteen thousand cards were handed out in two weeks, and word has reached Port-au-Prince and Kinshasa. In Tapachula there are more people waiting than locals. The plastic for printing ran out on Tuesday."),
      [O(("Comprar más plástico", "Buy more plastic"), money(-0.07) + " add_manpower = 17000 " + stab(-0.02) + " " + op("USA", N15), B),
       O(("Suspender el programa", "Suspend the programme"), "mdr_border_tighten = yes " + pp(9) + " " + stab(-0.02), A)], pic="GFX_migrant_protest", comment="Real: the programme was suspended at the end of January 2019.")
    E(22, ("Cinco por ciento, y subiendo", "Five Per Cent, and Rising"),
      ("Llega por una red social un jueves a las siete y media: arancel del 5% a todo, 10% en julio, 25% en octubre, hasta que no cruce nadie. Hay diez días.",
       "It arrives on social media at half past seven on a Thursday: a 5% tariff on everything, 10% in July, 25% in October, until nobody crosses. There are ten days."),
      [O(("Seis mil guardias a la frontera sur", "Six thousand guardsmen to the southern border"), "mdr_border_tighten = yes " + op("USA", P25) + " " + stab(-0.03) + " " + pp(-13), A),
       O(("Que cobren el arancel", "Let them charge the tariff"), tidea("mdr_mexx_five_percent", 540) + " " + stab(0.05) + " " + pp(19) + " " + op("USA", N25), B)], pic=NEG, comment="Real: 30 May 2019.")
    E(23, ("Una camioneta en la carretera de Delicias", "A Pick-up on the Delicias Road"),
      ("De noche, volviendo de la presa, una camioneta con una pareja de nogaleros recibe disparos de la Guardia Nacional. Ella muere. En Delicias la gente entierra a una vecina y guarda las llaves de las compuertas.",
       "At night, on the way back from the dam, a pick-up carrying a couple of pecan growers is hit by National Guard gunfire. She dies. In Delicias the people bury a neighbour and keep the keys to the sluice gates."),
      [O(("Juzgar a los guardias y pagar con agua de otra presa", "Try the guardsmen and pay with another dam's water"), stab(0.03) + " " + pp(-19) + " " + op("USA", P15), "base = 65"),
       O(("Recuperar la presa por la fuerza", "Retake the dam by force"), stab(-0.07) + " " + pp(11) + " " + op("USA", P25) + " " + party(PAN, 0.05), "base = 35")], pic=PRO, comment="Real: 8 September 2020.")
    E(24, ("Un incendio en la estación migratoria", "A Fire at the Migration Station"),
      ("Ciudad Juárez, 27 de marzo de 2023. Prenden fuego a un colchón para protestar. La cámara muestra a los custodios caminando hacia la salida y la reja cerrada. Mueren cuarenta hombres a cien metros del puente que querían cruzar.",
       "Ciudad Juárez, 27 March 2023. A mattress is set alight in protest. The camera shows the guards walking to the exit and the gate locked. Forty men die a hundred metres from the bridge they wanted to cross."),
      [O(("Procesar a los custodios", "Prosecute the guards"), stab(-0.02) + " " + pp(-7) + " " + op("GUA", N15) + " " + op("VEN", N15), A),
       O(("Procesar a quien mandaba y cerrar las celdas", "Prosecute the one in charge and close the cells"), stab(0.03) + " " + pp(-29) + " " + DOWN + " mdr_border_loosen = yes", B)], pic=PRO, comment="Real.")
    E(25, ("La cuenta del noveno voto", "The Bill for the Ninth Vote"),
      ("Washington agradece otra vez, y esta vez pide tropas: un batallón de ingenieros para Nayaf, al lado de los salvadoreños. A cambio, el acuerdo migratorio que se enterró el 11 de septiembre podría moverse un poco en su tumba.",
       "Washington says thank you again, and this time asks for troops: a battalion of engineers for Najaf, next to the Salvadorans. In exchange, the migration deal that was buried on 11 September might stir a little in its grave."),
      [O(("Mandar a los ingenieros", "Send the engineers"), op("USA", P50) + " army_experience = 23 add_manpower = -290 " + stab(-0.06) + " " + tidea("mdr_mexx_enchilada", 1825), "base = 40"),
       O(("El voto era todo", "The vote was all there was"), op("USA", N15) + " " + stab(0.03) + " " + pp(-9), "base = 60")], pic=NEG)
    E(26, ("Bourbon, puerco y maíz", "Bourbon, Pork and Corn"),
      ("México devolvió el arancel con una lista de productos que parece escrita por un encuestador: todos vienen de estados que se ganaron por poco. Llaman dos gobernadores y un fabricante de camionetas.",
       "Mexico has returned the tariff with a list of products that might have been written by a pollster: they all come from states that were won narrowly. Two governors and a pick-up truck maker are on the line."),
      [O(("Exentar lo que cumpla el tratado", "Exempt whatever complies with the treaty"), op("MEX", P15) + " " + back(36), "base = 70"),
       O(("Doblar la apuesta", "Double down"), op("MEX", N50) + " add_political_power = 17 " + back(37), "base = 30")], pic=NEG)
    E(36, ("Exentos, por ahora", "Exempt, for Now"), ("Cuatro de cada cinco camiones vuelven a cruzar Laredo sin pagar. En el despacho presidencial alguien marca en el calendario la revisión de 2026.", "Four out of every five lorries cross Laredo without paying again. In the president's office somebody marks the 2026 review on the calendar."),
      [O(("Quitar también los nuestros", "Lift ours too"), money(0.13) + " " + stab(0.04) + " " + op("USA", P15) + " " + pp(29), ONE)], pic=NEG)
    E(37, ("Treinta por ciento", "Thirty Per Cent"), ("Las armadoras de Guanajuato paran un turno. Después, otro. Los que hacen aguacates descubren que nadie en California sabe hacerlos.", "The Guanajuato car plants stop one shift. Then another. The avocado people discover that nobody in California knows how to grow enough."),
      [O(("Resistir hasta noviembre", "Hold out until November"), tidea("mdr_mexx_five_percent", 730) + " " + stab(-0.03) + " " + pp(23), "base = 45"),
       O(("Ofrecer aranceles a China", "Offer tariffs on China"), op("CHI", N25) + " " + op("USA", P25) + " " + pp(-23), "base = 55")], pic=BAN)
    E(27, ("La generación del Vicente Lombardo", "The Class of the Special Forces School"),
      ("Los que se dieron de baja en 2001 ahora tienen su propio ejército, su propia escuela y una letra pintada en los tinacos. En una bodega de San Fernando hay setenta y dos migrantes. Uno finge estar muerto y camina veintidós kilómetros.",
       "The men discharged in 2001 now have their own army, their own school and a letter painted on the water tanks. In a warehouse in San Fernando there are seventy-two migrants. One pretends to be dead and walks twenty-two kilometres."),
      [O(("Mandar a la Marina", "Send in the Navy"), cartel(-2, 0) + " navy_experience = 7 " + stab(-0.04), A),
       O(("Abrir los expedientes de los desertores", "Open the deserters' files"), DOWN + " " + cartel(-1, -2) + " army_experience = -7 " + pp(-19), B)], pic=SOL, comment="Real: San Fernando, August 2010.")
    E(28, ("Los de la huelga", "The Ones from the Strike"),
      ("Seis años después, los del auditorio Che Guevara son maestros en Oaxaca, abogados de Atenco y un diputado con corbata. El auditorio, por cierto, sigue tomado.",
       "Six years later, the people from the Che Guevara auditorium are teachers in Oaxaca, lawyers for Atenco and one member of Congress in a tie. The auditorium, incidentally, is still occupied."),
      [O(("Ofrecerles la amnistía que faltaba", "Offer the amnesty that was missing"), stab(0.03) + " " + party(PRD, 0.03) + " " + pp(-11), "base = 55"),
       O(("Vigilarlos", "Keep an eye on them"), stab(-0.03) + " " + pp(13), "base = 45")], pic=PRO)
    E(29, ("El programa seguía en la caja", "The Program Was Still in Its Box"),
      ("Un laboratorio de Toronto encuentra el programa en el teléfono de dos periodistas y de quien defiende a los familiares de Tamaulipas. Las fechas son de este gobierno. La factura, dice el Ejército, es información reservada.",
       "A Toronto laboratory finds the program on the phones of two journalists and of a defender of the Tamaulipas families. The dates belong to this government. The invoice, says the Army, is classified."),
      [O(("No espiamos: hacemos inteligencia", "We do not spy: we gather intelligence"), pp(13) + " " + stab(-0.04) + " " + UP, A),
       O(("Cancelar el contrato y entregar los registros", "Cancel the contract and hand over the logs"), stab(0.04) + " " + pp(-23) + " army_experience = -5 " + DOWN, B)], pic=LET, comment="Real: October 2022.")
    E(30, ("Cuatro años en un campamento", "Four Years in a Camp"),
      ("Jojutla, 19 de septiembre. A las 13:14 suena la alarma del simulacro y nadie corre: viven en casas de lona desde el temblor. El dinero llegó hasta la notaría.",
       "Jojutla, 19 September. At 13:14 the drill alarm sounds and nobody runs: they have lived in canvas houses since the earthquake. The money got as far as the notary's office."),
      [O(("Construir con otra partida y no preguntar", "Build with other funds and ask no questions"), money(-0.11) + " " + stab(0.02), "base = 60"),
       O(("Abrir las cuentas de la reconstrucción", "Open the reconstruction accounts"), DOWN + " " + pp(-21) + " " + stab(0.03), "base = 40")], pic="GFX_JAP_event_tottori_earthquake")
    E(31, ("El candidato de Los Ángeles y el de Zacatecas", "The Candidate from Los Angeles and Zacatecas"),
      ("Los clubes de oriundos registraron tres millones de votantes nuevos en un año. Hacen kermeses, pagan abogados y tienen dos himnos. Un senador pide investigar quién pone el dinero; otro pide la receta del pozole.",
       "The home-town clubs have registered three million new voters in a year. They hold fairs, pay lawyers and have two anthems. One senator demands to know who is putting up the money; another asks for the pozole recipe."),
      [O(("Es la política de siempre, con mejor comida", "It is politics as usual, with better food"), "add_stability = 0.01 " + op("MEX", P15) + " " + back(38), "base = 60"),
       O(("Registrar a los clubes como agentes extranjeros", "Register the clubs as foreign agents"), "add_stability = -0.03 " + op("MEX", N25), "base = 40")], pic="GFX_PNL_elections")
    E(38, ("Una secretaría para los de afuera", "A Ministry for Those Abroad"), ("El gobernador de California habla primero en español. En Jerez, Zacatecas, inauguran una plaza con dos banderas y un cajero automático.", "The governor of California speaks first in Spanish. In Jerez, Zacatecas, they open a square with two flags and a cash machine."),
      [O(("Diputados por el sexto distrito: el exterior", "Seats in Congress for those abroad"), pp(31) + " " + stab(0.03) + " " + influence("ROOT", "USA", 1.9), ONE)], pic=NEG)

    I("mdr_mexx_taped_names", "generic_protest", {"stability_factor": -0.05, "political_power_gain": -0.05}, "Boletas con cinta", "Ballots with Tape", "El presidente saluda y alguien, siempre, despega un papelito.", "The president waves and somebody, always, peels off a slip of paper.")
    I("mdr_mexx_cohabitation", "national_unity", {"stability_factor": 0.05, "political_power_gain": -0.07, "corruption_cost_factor": -0.05}, "Gobierno a dos bandas", "Two-Handed Government", "Dos despachos, un pasillo y ninguna alfombra roja.", "Two offices, one corridor and no red carpet.")
    I("mdr_mexx_lake", "water_conservation", {"stability_factor": 0.02, "mdr_pollution_factor": -0.05}, "Parque del Lago de Texcoco", "Lake Texcoco Park", "Ciento cincuenta mil aves donde iban seis pistas.", "A hundred and fifty thousand birds where six runways were to go.")
    I("mdr_mexx_bond_trouble", "international_bankers", {"interest_rate_multiplier_modifier": 0.6, "receiving_investment_cost_modifier": 0.07}, "Bonos sin aeropuerto", "Bonds without an Airport", "Los mercados preguntan qué más se puede cancelar.", "The markets ask what else can be cancelled.")
    I("mdr_mexx_white_corn", "farmers", {"mdr_food_production_factor": 0.05, "stability_factor": 0.01}, "Cuota del maíz blanco", "White Corn Quota", "La tortilla, exceptuada del libre comercio.", "The tortilla, exempt from free trade.")
    I("mdr_mexx_acapulco", "construct_factory", {"production_speed_buildings_factor": 0.05, "consumer_goods_factor": 0.02}, "Acapulco se levanta", "Acapulco Rises", "Con palmeras nuevas, más bajas.", "With new palm trees, shorter ones.")
    I("mdr_mexx_five_percent", "generic_trade", {"resource_export_multiplier_modifier": -0.09, "productivity_growth_modifier": -0.005, "stability_factor": -0.02}, "Aranceles de Estados Unidos", "American Tariffs", "En Laredo la fila de camiones es más corta que nunca, y es una mala noticia.", "At Laredo the queue of lorries is shorter than ever, and that is bad news.")
    I("mdr_mexx_enchilada", "migration_open_borders", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.02}, "Media enchilada", "Half an Enchilada", "Visas temporales para doscientos mil. La otra mitad, para después.", "Temporary visas for two hundred thousand. The other half, later.")
    m.write_events("mdr_mexico_ramas_events")
    m.write_ideas("mdr_mexico_ramas_ideas")
    m.write_loc("mdr_mexico_ramas")
    m.check_sprites()
