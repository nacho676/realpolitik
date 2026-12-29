"""Pakistan: events of the restructured tree (called by make_pakistan.py). Writes events/mdr_pakistan_ramas_events.txt."""
from mdr_gen import O, Mod, influence, money
from arbol_comun import op, hist

A, B = hist()
LET, PRO, NEG, SOL = "GFX_letter_event", "GFX_politics_protest", "GFX_politics_negotiations", "GFX_generic_soldiers"


def party(i, v):
    return f"set_temp_variable = {{ party_index = {i} }} set_temp_variable = {{ party_popularity_increase = {v} }} set_temp_variable = {{ temp_outlook_increase = {v} }} change_relative_party_popularity = yes"


def back(n, days=7):
    return f"hidden_effect = {{ if = {{ limit = {{ country_exists = PAK }} PAK = {{ country_event = {{ id = mdr_pakx.{n} days = {days} }} }} }} }}"


def write():
    m = Mod("mdr_pakx", "pakistan_eventos.py (run by make_pakistan.py)")
    PPP, PMLN, PTI, JI = 3, 6, 20, 12
    I, E = m.idea, m.ev
    P25, N25, P15, N15, P50, N50 = ("mdr_pak_rel_" + x for x in ("25", "neg_25", "15", "neg_15", "50", "neg_50"))
    E(1, ("Ocho mil causas vuelven a la vida", "Eight Thousand Cases Come Back to Life"),
      ("La Corte Suprema anula el perdón de 2007. En la lista de los que vuelven a estar procesados hay ministros, embajadores y el presidente. El del Interior se entera en la aduana, cuando no lo dejan subir al avión.",
       "The Supreme Court strikes down the 2007 pardon. The list of those facing trial again includes ministers, ambassadors and the president. The defence minister finds out at passport control, when he is not allowed to board."),
      [O(("Acatar y esperar que prescriba", "Comply, and hope the clock runs out"), "add_political_power = -23 add_stability = -0.02", A),
       O(("Que renuncien los que figuran", "Those on the list must resign"), "decrease_corruption = yes add_political_power = -37 add_stability = 0.03 " + party(PPP, 0.03), B),
       O(("La Corte hace política", "The Court is playing politics"), "add_political_power = 19 add_stability = -0.05 increase_corruption = yes", B)], pic="GFX_court", trigger="has_country_flag = mdr_pak_nro")
    E(2, ("Rawalpindi, 27 de diciembre: nada", "Rawalpindi, 27 December: Nothing"),
      ("El acto termina a las cinco y diez. Los inhibidores zumban, la camioneta sale con el techo cerrado y un muchacho con un chaleco pesado se queda mirando desde el parque Liaquat. Lo detienen dos cuadras después. Los diarios del día siguiente hablan del precio de la harina.",
       "The rally ends at ten past five. The jammers hum, the car leaves with its roof shut, and a boy in a heavy waistcoat is left watching from Liaquat Park. He is arrested two streets away. The next day's papers are about the price of flour."),
      [O(("Benazir gana en febrero", "Benazir wins in February"), "mdr_gov_pak_benazir = yes add_stability = 0.05 " + party(PPP, 0.11) + " set_country_flag = mdr_pak_benazir_alive hidden_effect = { country_event = { id = mdr_pakx.31 days = 900 } }", "base = 70"),
       O(("Gobernará con Sharif, o no gobernará", "She governs with Sharif, or not at all"), "mdr_gov_pak_benazir = yes add_stability = 0.07 " + party(PPP, 0.05) + " " + party(PMLN, 0.05) + " add_political_power = -13 set_country_flag = mdr_pak_benazir_alive", "base = 30")], pic=PRO)
    E(31, ("La tercera vez de Benazir", "Benazir's Third Time"),
      ("Tres mandatos, y ninguno terminado. El presidente de la Corte le pide las cuentas suizas, los generales le piden presupuesto y su hijo le pide volver a Oxford. Esta vez, dice ella, se va cuando le toque.",
       "Three terms, and none of them finished. The chief justice wants her Swiss accounts, the generals want their budget and her son wants to go back to Oxford. This time, she says, she will leave when it is time."),
      [O(("Terminar un mandato: nadie lo hizo", "Finish a term: nobody ever has"), "add_stability = 0.05 add_political_power = -19 add_ideas = mdr_pakx_full_term", "base = 60"),
       O(("Enfrentar a los generales por el presupuesto", "Take on the generals over the budget"), "add_stability = -0.03 add_political_power = 41 " + party(PPP, 0.05) + " army_experience = -7", "base = 40")], pic=NEG)
    E(3, ("El juicio del papel perdido", "The Trial of the Missing Paper"),
      ("Un tribunal dentro de una cárcel juzga al ex primer ministro por haber revelado un secreto de Estado. La fiscalía pide diez años. La prueba principal es un cable que nadie puede mostrar, porque es secreto.",
       "A court inside a prison tries the former prime minister for revealing a state secret. The prosecution asks for ten years. The main exhibit is a cable nobody can show, because it is secret."),
      [O(("Condenarlo", "Convict him"), "add_political_power = 23 add_stability = -0.05 " + party(PTI, 0.05), A),
       O(("Desclasificar el cable", "Declassify the cable"), "add_stability = 0.02 add_political_power = -19 " + op("USA", N15) + " " + party(PTI, 0.03), B),
       O(("Archivar", "Drop it"), "add_stability = 0.04 add_political_power = -31", B)], pic="GFX_court")
    E(4, ("Contenedores en Islamabad", "Shipping Containers in Islamabad"),
      ("Setecientos contenedores cierran las entradas de la capital. Del otro lado viene una columna desde Peshawar que pregunta por el Formulario 45. A la noche se apagan las luces de la avenida Jinnah y nadie se pone de acuerdo sobre cuántos murieron.",
       "Seven hundred shipping containers block the roads into the capital. Beyond them a column from Peshawar is coming to ask about Form 45. At night the lights go out on Jinnah Avenue, and nobody agrees on how many died."),
      [O(("Despejar la avenida a oscuras", "Clear the avenue in the dark"), "add_stability = -0.05 add_political_power = 19 " + party(PTI, 0.04), A),
       O(("Dejarlos llegar y hablar", "Let them through, and talk"), "add_stability = 0.03 add_political_power = -41", B)], pic=PRO, trigger="has_country_flag = mdr_pak_form47")
    E(5, ("Un barco llamado BBC China", "A Ship Called BBC China"),
      ("En Taranto, inspectores italianos abren cinco contenedores que van a Libia. Hay miles de piezas de centrifugadora y una dirección de Dubái. Trípoli, para quedar bien, entrega además los planos: vienen en bolsas de una sastrería de Rawalpindi.",
       "At Taranto, Italian inspectors open five containers bound for Libya. Inside are thousands of centrifuge parts and an address in Dubai. Tripoli, keen to make a good impression, also hands over the blueprints: they come in bags from a Rawalpindi tailor."),
      [O(("Fue un hombre solo", "It was one man acting alone"), "add_political_power = -17 add_stability = -0.03 " + op("USA", N25) + " if = { limit = { has_idea = mdr_pak_khan_network } remove_ideas = mdr_pak_khan_network }", "base = 80"),
       O(("Un país soberano vende lo que quiere", "A sovereign country sells what it likes"), "add_timed_idea = { idea = mdr_pakx_proliferator days = 1825 } add_war_support = 0.05 " + op("USA", N50) + " " + op("PER", P15), B)], pic=LET, comment="Real: seized in October 2003.")
    E(6, ("Khan vuelve a hablar", "Khan Speaks Again"),
      ("Un juez levanta el arresto domiciliario. Desde el jardín, el ingeniero dice que cargó con la culpa de otros para salvar al país. No da nombres. Todos entienden cuáles.",
       "A judge lifts the house arrest. From his garden the engineer says he took the blame for others to save the country. He gives no names. Everyone understands which ones."),
      [O(("Ponerle más guardias en la puerta", "Put more guards at the gate"), "add_political_power = 7 " + party(JI, 0.02), A),
       O(("Dejarlo hablar", "Let him talk"), "add_stability = -0.03 " + party(JI, 0.04) + " " + op("USA", N15) + " army_experience = -5", B)], pic="GFX_letter_event", comment="Real: February 2009.")
    E(7, ("Una oferta de Islamabad", "An Offer from Islamabad"),
      ("Pakistán deja caer, sin escribirlo, que su disuasión podría cubrir al reino. Costaría tropas acantonadas, petróleo a crédito y la mirada fija de Washington.",
       "Pakistan lets it be known, without writing it down, that its deterrent could cover the kingdom. It would cost garrisoned troops, oil on credit and Washington's fixed stare."),
      [O(("Aceptar el paraguas", "Accept the umbrella"), op("PAK", "mdr_pak_rel_50") + " " + back(24), "base = 45"),
       O(("Seguir con el que ya tenemos", "Keep the one we already have"), back(25), "base = 55")], pic=NEG)
    E(24, ("El paraguas se abre", "The Umbrella Opens"),
      ("No hay foto ni tratado. Hay un depósito de tres mil millones en el banco central y una base nueva cerca de Tabuk donde se habla urdu.",
       "There is no photograph and no treaty. There is a three-billion deposit at the central bank and a new base near Tabuk where Urdu is spoken."),
      [O(("Agradecer en privado", "Say thank you in private"), money(0.31) + " add_political_power = 23 add_threat = 3 " + op("USA", N15) + " " + op("PER", N25), "base = 100")], pic=SOL)
    E(25, ("Un té largo y ninguna respuesta", "A Long Tea and No Answer"), ("Riad agradece la conversación y pregunta por la salud de todos los generales, uno por uno.", "Riyadh is grateful for the conversation and asks after the health of every general, one by one."),
      [O(("Volver a casa", "Go home"), "add_political_power = 5", "base = 100")], pic=NEG)
    E(8, ("Un borrador desde Islamabad", "A Draft from Islamabad"),
      ("Ninguna frontera cambia, los soldados se van de los pueblos, Cachemira se administra sola de los dos lados y una comisión mixta se ocupa del agua. El enviado dice que solo falta la fecha. El partido dice que falta explicarlo en Jammu.",
       "No border moves, the soldiers leave the villages, Kashmir runs itself on both sides and a joint commission looks after the water. The envoy says only the date is missing. The party says somebody still has to explain it in Jammu."),
      [O(("Firmar", "Sign"), "add_stability = 0.04 add_political_power = -47 " + op("PAK", "mdr_pak_rel_50") + " " + back(26), "base = 35 modifier = { factor = 0 " + "mdr_ai_hist_war_blocked = yes }"),
       O(("Más adelante", "Later"), back(27), "base = 65")], pic=NEG)
    E(26, ("Srinagar sin puestos de control", "Srinagar without Checkpoints"),
      ("Los camiones de manzanas cruzan el puente de la Paz con una planilla de una sola hoja. En Muzaffarabad hay hermanos que se ven por primera vez desde 1947 y discuten a los diez minutos por la casa del padre.",
       "The apple lorries cross the Peace Bridge with a single sheet of paper. In Muzaffarabad there are brothers who see each other for the first time since 1947 and are quarrelling over their father's house within ten minutes."),
      [O(("Que discutan", "Let them quarrel"), "add_stability = 0.07 add_political_power = 43 add_ideas = mdr_pakx_soft_border if = { limit = { has_idea = mdr_pak_kashmir_standoff } remove_ideas = mdr_pak_kashmir_standoff }", "base = 80"),
       O(("Que discutan, y que el ISI escuche", "Let them quarrel, and let the ISI listen"), "add_stability = 0.02 add_political_power = 29 hidden_effect = { country_event = { id = mdr_pakx.32 days = 730 } }", "base = 20")], pic=NEG)
    E(32, ("Alguien cruzó con otra carga", "Somebody Crossed with a Different Load"),
      ("En un camión de alfombras aparecen cuarenta fusiles. India cierra el puente por una semana y pide una explicación por escrito.",
       "Forty rifles turn up in a lorry full of carpets. India shuts the bridge for a week and asks for an explanation in writing."),
      [O(("Dar los nombres", "Give them the names"), "add_political_power = -31 add_stability = 0.02 add_ideas = mdr_pakx_soft_border", "base = 60"),
       O(("Negarlo", "Deny it"), "add_stability = -0.04 " + op("RAJ", N50) + " add_war_support = 0.03", "base = 40")], pic=SOL)
    E(27, ("Delhi necesita tiempo", "Delhi Needs Time"), ("El primer ministro indio guarda el texto en el mismo tipo de carpeta que usa para las cosas que no van a pasar.", "The Indian prime minister puts the text in the kind of folder used for things that are not going to happen."),
      [O(("Nosotros también tenemos carpetas", "We have folders too"), "add_political_power = -11 " + op("RAJ", P15), "base = 100")], pic=LET)
    E(9, ("Pakistán ofrece bajar de Siachen", "Pakistan Offers to Come Down from Siachen"),
      ("Mantener la guarnición más alta del mundo cuesta más de un millón de dólares por día. El ejército quiere que primero se marquen las posiciones en un mapa. El glaciar, entretanto, retrocede solo.",
       "Holding the highest garrison on earth costs over a million dollars a day. The army wants the positions marked on a map first. The glacier, meanwhile, is retreating on its own."),
      [O(("Bajar todos el mismo día", "Everybody down on the same day"), "add_stability = 0.02 " + money(0.07) + " " + back(28), "base = 30 modifier = { factor = 0 mdr_ai_hist_war_blocked = yes }"),
       O(("Primero el mapa", "The map first"), back(29), "base = 70")], pic=SOL)
    E(28, ("Un parque en el techo del mundo", "A Park on the Roof of the World"), ("Los helicópteros bajan estufas, latas y cuerpos. Una comisión conjunta mide el hielo. Es la primera frontera desmilitarizada por falta de aire.", "The helicopters bring down stoves, tins and bodies. A joint commission measures the ice. It is the first border to be demilitarised for lack of air."),
      [O(("Dejar la montaña en silencio", "Leave the mountain in silence"), "add_stability = 0.04 add_political_power = 19 " + op("RAJ", P25), "base = 100")], pic="GFX_TAJ_red_sign_snow_ice")
    E(29, ("Bajamos solos", "We Come Down Alone"), ("India no se mueve. Ya hay menos madres esperando carta en Skardu, y en Rawalpindi alguien pregunta quién autorizó esto.", "India does not move. There are now fewer mothers waiting for letters in Skardu, and somebody in Rawalpindi wants to know who authorised this."),
      [O(("Fue barato", "It was cheap at the price"), "add_stability = 0.01 add_political_power = -13", "base = 60"),
       O(("Volver a subir", "Go back up"), "add_ideas = mdr_pak_siachen add_political_power = 9 " + money(-0.07), "base = 40")], pic="GFX_TAJ_red_sign_snow_ice")
    E(10, ("Un misil en el barrio de Pashtunabad", "A Missile in Pashtunabad"),
      ("Un avión no tripulado vuela una casa de Quetta. Adentro había dos comandantes talibanes y una boda. Washington lamenta la boda.",
       "An unmanned aircraft blows up a house in Quetta. Inside were two Taliban commanders and a wedding. Washington regrets the wedding."),
      [O(("Pedirles que se muden", "Ask them to move out"), "add_stability = -0.02 add_political_power = -17 " + op("USA", P15), "base = 50"),
       O(("Darles una casa más grande", "Give them a bigger house"), "add_war_support = 0.05 add_stability = -0.05 " + op("USA", N50) + " add_threat = 3", "base = 50")], pic="GFX_AFG_Drone_Event")
    E(11, ("El informe sale en Doha", "The Report Comes Out in Doha"),
      ("Al Jazeera publica las 336 páginas. Falta una, y es la única de la que se habla durante un mes.", "Al Jazeera publishes all 336 pages. One is missing, and it is the only one anybody talks about for a month."),
      [O(("Bloquear el sitio", "Block the website"), "add_political_power = 7 add_stability = -0.02", A), O(("Publicar la que falta", "Publish the missing one"), "decrease_corruption = yes add_political_power = -29 add_stability = 0.02", B)], pic=LET)
    E(12, ("Etisalat no paga la última parte", "Etisalat Withholds the Last Instalment"),
      ("La venta de PTCL incluía miles de terrenos que nadie terminó de escriturar. La empresa de los Emiratos retiene ochocientos millones de dólares hasta que aparezcan los papeles. Algunos lotes tienen mezquitas arriba; otro, un cuartel.",
       "The sale of PTCL included thousands of plots nobody ever finished registering. The Emirati company holds back eight hundred million dollars until the papers turn up. Some plots have mosques on them; one has a barracks."),
      [O(("Seguir reclamando", "Keep asking"), "add_political_power = -9", A),
       O(("Descontar los lotes y cerrar", "Write off the plots and settle"), money(0.17) + " add_political_power = -17", B),
       O(("Escriturar de una vez, cuartel incluido", "Register the lot, barracks included"), money(0.29) + " add_political_power = -47 decrease_corruption = yes army_experience = -5", B)], pic=LET, comment="Real: about 800 million dollars still unpaid two decades later.")
    E(13, ("Diez mil millones de rupias y una firma", "Ten Billion Rupees and a Signature"),
      ("La única oferta viene de una inmobiliaria que nunca tuvo un avión. La aerolínea pierde más que eso por mes y le quedan menos aviones que sindicatos.",
       "The only bid comes from a property developer that has never owned an aircraft. The airline loses more than that in a month and has fewer planes left than unions."),
      [O(("Rechazar y limpiar la deuda primero", "Refuse, and clean up the debt first"), "add_political_power = -7 " + money(-0.05) + " hidden_effect = { country_event = { id = mdr_pakx.33 days = 410 } }", A),
       O(("Venderla por eso", "Sell it for that"), money(0.03) + " add_stability = -0.03 add_political_power = 13", B),
       O(("Que la opere la Fuerza Aérea", "Let the Air Force run it"), "add_stability = 0.01 " + money(-0.05) + " air_experience = 5 increase_corruption = yes", B)], pic=NEG)
    E(33, ("Segundo remate", "Second Auction"), ("Sin deudas en el balance y con la ruta a Londres abierta otra vez, tres consorcios levantan la mano. El martillo cae en ciento treinta y cinco mil millones.", "With its debts off the books and the London route open again, three consortiums raise their hands. The hammer falls at a hundred and thirty-five billion."),
      [O(("Vendida", "Sold"), money(0.19) + " add_political_power = 17 increase_economic_growth = yes", "base = 100")], pic=NEG, comment="Real: December 2025.")
    E(14, ("La reja alrededor de Gwadar", "The Fence around Gwadar"),
      ("El puerto tiene ahora aduana china, policía china y una reja de veinticuatro kilómetros. Los pescadores salen con permiso y vuelven con arrastreros extranjeros adelante. Un maestro de escuela junta a treinta mil personas en la rambla.",
       "The port now has Chinese customs, Chinese police and a twenty-four-kilometre fence. The fishermen need a permit to go out, and come back behind foreign trawlers. A schoolteacher brings thirty thousand people onto the seafront."),
      [O(("Tirar la reja y pagar la multa", "Tear down the fence and pay the penalty"), money(-0.17) + " add_stability = 0.05 " + op("CHI", N25) + " if = { limit = { country_exists = CHI } " + influence("CHI", "PAK", -4.3) + " }", "base = 40"),
       O(("Detener al maestro", "Arrest the teacher"), "add_stability = -0.07 add_political_power = 11 " + op("CHI", P15) + " add_timed_idea = { idea = mdr_pakx_baloch_anger days = 1460 }", "base = 60")], pic=PRO)
    E(15, ("Cinco mil ochocientos millones", "Five Point Eight Billion"),
      ("Un tribunal del Banco Mundial falla sobre la licencia que Baluchistán negó en 2011. La multa se parece mucho al préstamo que el Fondo acaba de aprobar.",
       "A World Bank tribunal rules on the licence Balochistan refused in 2011. The fine looks a great deal like the loan the Fund has just approved."),
      [O(("Invitar a Barrick a volver", "Invite Barrick back"), "add_political_power = -23 " + money(-0.05) + " " + op("CAN", P25) + " add_stability = 0.01", A),
       O(("Pelear la anulación en todos los tribunales", "Fight for annulment in every court"), money(-0.13) + " add_timed_idea = { idea = mdr_pakx_seized days = 1460 } add_political_power = 17", B)], pic="GFX_court", trigger="NOT = { has_completed_focus = mdr_pak_C48 }", comment="Real: ICSID award of July 2019.")
    E(16, ("El nieto de alguien", "Somebody's Grandson"),
      ("Los que tenían quince años cuando cerraron aquel ataúd con candado tienen ahora diecinueve. No esperan que un sardar les diga qué hacer. Varios estudiaron en Quetta y dejaron la carrera de Física.",
       "Those who were fifteen when that coffin was padlocked are now nineteen. They are not waiting for a sardar to tell them what to do. Several were at university in Quetta and dropped out of Physics."),
      [O(("Más puestos de control", "More checkpoints"), "add_timed_idea = { idea = mdr_pakx_baloch_anger days = 1825 } army_experience = 9 add_stability = -0.03", A),
       O(("Una disculpa pública en Dera Bugti", "A public apology in Dera Bugti"), "add_political_power = -37 add_stability = 0.04", B)], pic=SOL)
    E(17, ("La médica de Quetta", "The Doctor from Quetta"),
      ("La vocera de las madres está presa. En las cárceles de Baluchistán ya no queda lugar y en las plazas tampoco. Un comité noruego la menciona en una lista larga; en Islamabad la consideran corta.",
       "The mothers' spokeswoman is in prison. There is no room left in Balochistan's jails, nor in its squares. A Norwegian committee has her on a long list; Islamabad considers it a short one."),
      [O(("Mantenerla detenida", "Keep her in detention"), "add_stability = -0.03 add_political_power = 7 add_timed_idea = { idea = mdr_pakx_baloch_anger days = 1095 }", A),
       O(("Soltarla y publicar la lista", "Release her and publish the list"), "add_stability = 0.05 add_political_power = -31", B)], pic="GFX_report_event_Arrest")
    E(18, ("Una pregunta del embajador ruso", "A Question from the Russian Ambassador"),
      ("Trae una foto de un cráter y un fragmento con una marca de Wah. Quiere saber si es nuestra. Londres, por otro lado, ya transfirió.",
       "He has brought a photograph of a crater and a fragment stamped Wah. He would like to know whether it is ours. London, on the other hand, has already wired the money."),
      [O(("Es una falsificación excelente", "It is an excellent forgery"), "add_political_power = 7 " + op("SOV", N15) + " " + op("ENG", P15), "base = 70"),
       O(("Vender también petróleo ruso, y en paz", "Buy Russian oil as well, and call it even"), "add_fuel = 390 " + money(-0.05) + " " + op("SOV", P15) + " " + op("USA", N15), "base = 30")], pic=NEG)
    E(19, ("Setenta mil en Faizabad", "Seventy Thousand at Faizabad"),
      ("El cruce que une Islamabad con Rawalpindi está tapado de alfombras y altoparlantes. Piden la cabeza del ministro de Justicia, y no es una forma de decir.",
       "The junction linking Islamabad to Rawalpindi is covered with rugs and loudspeakers. They want the law minister's head, and it is not a figure of speech."),
      [O(("Sostener la ley y custodiar al ministro", "Keep the law and guard the minister"), "add_stability = -0.05 add_political_power = -23 add_ideas = mdr_pakx_due_process", "base = 40"),
       O(("Retirarla por un error de redacción", "Withdraw it over a drafting error"), "add_stability = 0.01 add_political_power = -31 " + party(JI, 0.05), "base = 60")], pic="GFX_generic_islamic_rally")
    E(20, ("¿Dónde está la represa?", "Where Is the Dam?"),
      ("El juez de la colecta se jubiló. El dinero sigue en una cuenta del Banco del Estado y rinde más que cualquier turbina. Una maestra de Multan pide que le devuelvan sus diez rupias.",
       "The judge behind the collection has retired. The money is still in a State Bank account and earning more than any turbine would. A teacher in Multan wants her ten rupees back."),
      [O(("Pasarlo a WAPDA y empezar a excavar", "Hand it to WAPDA and start digging"), "421 = { add_building_construction = { type = infrastructure level = 1 instant_build = yes } } add_political_power = 7", "base = 70"),
       O(("Pagar sueldos con los intereses", "Pay salaries with the interest"), money(0.09) + " increase_corruption = yes add_stability = -0.02", "base = 30")], pic="GFX_powerplant")
    E(21, ("Teherán va a París", "Tehran Goes to Paris"),
      ("Después de la última prórroga, Irán presenta la demanda: dieciocho mil millones de dólares por un gasoducto que nunca llevó gas.",
       "After the last extension, Iran files its claim: eighteen billion dollars for a pipeline that never carried any gas."),
      [O(("Construir un tramo simbólico desde Gwadar", "Build a token stretch from Gwadar"), money(-0.05) + " " + op("PER", P15) + " " + op("USA", N15), "base = 50"),
       O(("Pedirle a Washington que pague la multa", "Ask Washington to pay the fine"), "add_political_power = -11 " + op("USA", N15), "base = 50")], pic="GFX_iran_arm_pipeline")
    E(22, ("El lago o la ciudad", "The Lake or the City"),
      ("El ingeniero de turno tiene una excavadora, un mapa y veinte minutos. Sehwan, con el santuario de los sufíes, está de un lado. Del otro hay cuatrocientos pueblos que no salen en el mapa.",
       "The engineer on duty has a digger, a map and twenty minutes. Sehwan, with its Sufi shrine, is on one side. On the other are four hundred villages that are not on the map."),
      [O(("Cortar del lado de los pueblos", "Cut on the villages' side"), "add_stability = -0.04 add_manpower = -1900 add_political_power = 11", A),
       O(("No cortar y rezar", "Do not cut, and pray"), "random_list = { 37 = { add_stability = 0.04 } 63 = { add_stability = -0.09 add_manpower = -3700 " + money(-0.13) + " } }", B, tt=("Hay poco más de un tercio de probabilidades de que el dique aguante.", "There is slightly more than a one in three chance that the bund holds.")),
       O(("Evacuar primero, cortar después, pagar a todos", "Evacuate first, cut later, pay everyone"), money(-0.19) + " add_stability = 0.02 add_political_power = -17", B)], pic="GFX_letter_event")
    E(23, ("Una palabra en el libro de visitas", "A Word in the Visitors' Book"),
      ("El presidente de Pakistán escribió la palabra que faltaba desde 1971. En la universidad de Daca, donde empezó aquella noche de marzo, dejan de dar clases un rato.",
       "Pakistan's president has written the word that had been missing since 1971. At Dhaka University, where that March night began, classes stop for a while."),
      [O(("Aceptarla", "Accept it"), "add_stability = 0.03 " + op("PAK", P50) + " " + back(30), "base = 80"),
       O(("Aceptarla y pedir las cuentas", "Accept it, and ask for the accounts"), "add_stability = 0.02 " + op("PAK", P25) + " " + back(34), "base = 20")], pic=LET)
    E(30, ("Un vuelo directo a Daca", "A Direct Flight to Dhaka"), ("Va lleno de primos. En Karachi, los biharíes que esperan pasaporte desde 1972 llevan el recorte del diario en la billetera.", "It is full of cousins. In Karachi, the Biharis who have been waiting for a passport since 1972 carry the newspaper cutting in their wallets."),
      [O(("Abrir también el consulado", "Open the consulate too"), "add_political_power = 23 add_stability = 0.02 " + money(0.05), "base = 100")], pic=NEG)
    E(34, ("La mitad de una caja de 1971", "Half of a 1971 Till"), ("Daca calcula lo que le corresponde de las reservas, los barcos y los aviones de entonces: más de cuatro mil millones de dólares.", "Dhaka works out its share of the reserves, ships and aircraft of the day: over four billion dollars."),
      [O(("Pagar una parte simbólica", "Pay a token share"), money(-0.07) + " add_political_power = 29 add_stability = 0.02", "base = 45"),
       O(("La disculpa era gratis", "The apology was free"), "add_political_power = -11 " + op("BAN", N15), "base = 55")], pic=LET)
    I("mdr_pakx_full_term", "democracy", {"stability_factor": 0.05, "political_power_gain": 0.05}, "Un mandato entero", "A Full Term", "Ningún primer ministro pakistaní llegó a su último día. Hasta ahora.", "No Pakistani prime minister had ever reached the last day. Until now.")
    I("mdr_pakx_proliferator", "embargo", {"receiving_investment_cost_modifier": 0.17, "resource_export_multiplier_modifier": -0.07}, "Estado proliferador", "Proliferator State", "Los contenedores pakistaníes se abren dos veces.", "Pakistani containers get opened twice.")
    I("mdr_pakx_soft_border", "generic_civil_support", {"stability_factor": 0.05, "tax_gain_multiplier_modifier": 0.03, "army_org_factor": -0.02}, "Frontera irrelevante", "An Irrelevant Border", "La línea sigue en el mapa. En la ruta, ya no.", "The line is still on the map. On the road, it is gone.")
    I("mdr_pakx_baloch_anger", "generic_civil_unrest", {"stability_factor": -0.03, "police_cost_multiplier_modifier": 0.1}, "Baluchistán encendido", "Balochistan Ablaze", "Cada entierro es un acto político.", "Every funeral is a rally.")
    I("mdr_pakx_seized", "debt", {"receiving_investment_cost_modifier": 0.11, "interest_rate_multiplier_modifier": 0.6}, "Embargos en el exterior", "Assets Seized Abroad", "Hasta un hotel de Nueva York figura en la lista.", "Even a New York hotel is on the list.")
    I("mdr_pakx_due_process", "generic_political_reform", {"stability_factor": 0.03, "political_power_gain": -0.03, "foreign_influence_defense_modifier": 0.03}, "Pruebas antes que gritos", "Evidence before Shouting", "Las denuncias falsas bajaron a la mitad cuando mentir empezó a costar algo.", "False accusations halved once lying began to cost something.")
    m.write_events("mdr_pakistan_ramas_events")
    m.write_ideas("mdr_pakistan_ramas_ideas")
    m.write_loc("mdr_pakistan_ramas")
    m.check_sprites()
