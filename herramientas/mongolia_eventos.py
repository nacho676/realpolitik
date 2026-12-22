"""Mongolia: events of the restructured tree (called by make_mongolia.py). Writes events/mdr_mongolia_ramas_events.txt."""
from mdr_gen import O, Mod, influence, money
from arbol_comun import op, hist

A, B = hist()
P = "GFX_politics_protest"
N = "GFX_politics_negotiations"


def party(i, v):
    return f"set_temp_variable = {{ party_index = {i} }} set_temp_variable = {{ party_popularity_increase = {v} }} set_temp_variable = {{ temp_outlook_increase = {v} }} change_relative_party_popularity = yes"


def write():
    m = Mod("mdr_monx", "mongolia_eventos.py (run by make_mongolia.py)")
    MPP, DP, NAT = 4, 18, 20
    m.ev(1, ("Descalzo en la puerta de su casa", "Barefoot at His Own Front Door"),
         ("Nambaryn Enkhbayar fue primer ministro, presidente del parlamento y presidente. Ahora está acusado de quedarse con equipos de televisión donados a un monasterio y con un hotel del Estado, y hace huelga de hambre a semanas de las elecciones de 2012. Los fiscales tienen las pruebas; la televisión tiene la imagen.",
          "Nambaryn Enkhbayar was prime minister, speaker and president. He now stands accused of taking television equipment donated to a monastery and a state hotel, and he is on hunger strike weeks before the 2012 election. The prosecutors have the evidence; television has the picture."),
         [O(("Juicio y condena", "Trial and sentence"), "decrease_corruption = yes add_stability = -0.02 " + party(MPP, -0.03) + " set_country_flag = mdr_mon_enkh_jail hidden_effect = { country_event = { id = mdr_monx.25 days = 470 } }", A),
          O(("Que espere el juicio en su casa", "Let him await trial at home"), "add_stability = 0.02 add_political_power = -19 " + party(DP, -0.02), B),
          O(("Archivar la causa", "Shelve the case"), "increase_corruption = yes add_political_power = 23 " + party(MPP, 0.03), B)], pic="GFX_report_event_Arrest")
    m.ev(25, ("El indulto", "The Pardon"),
         ("El expresidente lleva meses internado bajo custodia. El presidente actual, su viejo rival, tiene el decreto listo. Un indulto cierra una herida y abre una costumbre.",
          "The former president has spent months in hospital under guard. The sitting president, his old rival, has the decree ready. A pardon closes a wound and opens a habit."),
         [O(("Firmarlo", "Sign it"), "add_stability = 0.03 add_political_power = 11 clr_country_flag = mdr_mon_enkh_jail", A),
          O(("Que cumpla la pena", "Let him serve his time"), "decrease_corruption = yes add_stability = -0.03 " + party(NAT, 0.02), B)], pic="GFX_letter_event", comment="Real: pardoned in August 2013.", trigger="has_country_flag = mdr_mon_enkh_jail")
    m.ev(2, ("Créditos para panaderos", "Loans for Bakers"),
         ("El fondo prestaba al 3% a talleres chicos. Entre los talleres chicos hay empresas de la familia de un ministro, de una diputada y de otro diputado. En enero de 2019 miles de personas se juntan a treinta bajo cero contra lo que llaman MANAN, la niebla: los dos partidos juntos.",
          "The fund lent at 3% to small workshops. Among the small workshops are firms belonging to the family of a minister, an MP and another MP. In January 2019 thousands gather at thirty below against what they call MANAN, the fog: both parties at once."),
         [O(("Que caiga el presidente del parlamento", "Let the speaker fall"), "decrease_corruption = yes add_stability = 0.02 add_political_power = -29 " + party(MPP, -0.02), A),
          O(("Ya devolvieron la plata, no es para tanto", "They gave the money back; it is not such a big deal"), "increase_corruption = yes add_stability = -0.05 add_political_power = 31 set_country_flag = mdr_mon_fog", B),
          O(("Publicar todos los préstamos desde 2009", "Publish every loan since 2009"), "decrease_corruption = yes decrease_corruption = yes add_political_power = -47 " + party(MPP, -0.05) + " " + party(DP, -0.05) + " " + party(NAT, 0.05), B)], pic=P)
    m.ev(3, ("Trescientos ochenta y cinco mil toneladas", "Three Hundred and Eighty-Five Thousand Tonnes"),
         [("has_country_flag = mdr_mon_fog", "La aduana china anotó carbón que la nuestra nunca vio salir. Es la segunda vez que esta plaza se llena, y la primera nadie la escuchó. Los jóvenes intentan entrar al Palacio de Gobierno; adentro, los guardias tienen la misma edad y el mismo frío.",
           "Chinese customs recorded coal that ours never saw leave. This is the second time this square has filled, and the first time nobody listened. The young people try to get into the Government Palace; inside, the guards are the same age and just as cold."),
          ("NOT = { has_country_flag = mdr_mon_fog }", "La aduana china anotó carbón que la nuestra nunca vio salir. Los jóvenes intentan entrar al Palacio de Gobierno; adentro, los guardias tienen la misma edad y el mismo frío.",
           "Chinese customs recorded coal that ours never saw leave. The young people try to get into the Government Palace; inside, the guards are the same age and just as cold.")],
         [O(("Desclasificar los contratos de la estatal", "Declassify the state company's contracts"), "decrease_corruption = yes add_political_power = -31 " + money(0.11) + " " + party(MPP, -0.03), A),
          O(("Vender el carbón en la bolsa, a la vista", "Sell the coal on the exchange, in plain sight"), "decrease_corruption = yes " + money(0.17) + " " + op("CHI", "mdr_mon_rel_neg_15") + " add_ideas = mdr_monx_exchange", "base = 30"),
          O(("Despejar la plaza", "Clear the square"), "add_stability = -0.07 add_political_power = 37 increase_corruption = yes if = { limit = { has_country_flag = mdr_mon_fog } add_stability = -0.05 set_country_flag = mdr_mon_square_lost }", B,
            tt=("Si ya ignoramos la plaza en 2019, esta vez cuesta más.", "If we already ignored the square in 2019, this time it costs more."))], pic=P)
    m.ev(4, ("Ochenta y dos votos", "Eighty-Two Votes"),
         ("Decenas de miles firman un pedido simple: que el primer ministro explique la cuenta bancaria de la familia. Él dice que todo es un ataque por haber creado el fondo soberano que cobra a las mineras. Puede que las dos cosas sean ciertas.",
          "Tens of thousands sign a simple request: that the prime minister explain the family's bank account. He says it is all an attack for having created the sovereign fund that taxes the mines. Both things may be true."),
         [O(("Perder la votación e irse", "Lose the vote and go"), "add_stability = 0.03 add_political_power = -37 decrease_corruption = yes", A),
          O(("Resistir hasta el final del mandato", "Hold on until the end of the term"), "add_stability = -0.06 add_political_power = 29 if = { limit = { has_country_flag = mdr_mon_square_lost } add_stability = -0.05 " + party(NAT, 0.07) + " }", B),
          O(("Salvar el fondo soberano, aunque caiga el gobierno", "Save the sovereign fund even if the government falls"), "add_ideas = mdr_monx_wealth add_political_power = -53", "base = 25")], pic=N, comment="Real: Oyun-Erdene lost the confidence vote on 3 June 2025.")
    m.ev(5, ("La cuenta de Khan Resources", "The Khan Resources Bill"),
         ("Un tribunal arbitral de París da la razón a la minera a la que le quitamos Dornod: cien millones de dólares, con intereses. La mina, mientras tanto, sigue sin producir un gramo.",
          "An arbitration tribunal in Paris finds for the miner we stripped of Dornod: a hundred million dollars, with interest. The mine, meanwhile, has yet to produce a single gram."),
         [O(("Negociar setenta y pagar", "Haggle down to seventy and pay"), money(-0.07) + " " + op("CAN", "mdr_mon_rel_15"), A),
          O(("No pagar y que nos busquen", "Refuse, and let them come looking"), "add_political_power = 23 " + party(NAT, 0.04) + " add_timed_idea = { idea = mdr_monx_blacklist days = 1095 } " + op("CAN", "mdr_mon_rel_neg_25"), B)], pic="GFX_letter_event", comment="Real: award of March 2015, settled for 70 million in 2016.")
    m.ev(6, ("Vence el primer bono", "The First Bond Falls Due"),
         ("Quinientos millones de dólares para enero. Con aquella plata se hicieron rutas, una planta que nunca abrió y muchos discursos. El ministro llama a los tenedores uno por uno.",
          "Five hundred million dollars due by January. That money bought roads, a plant that never opened and a great many speeches. The minister calls the bondholders one by one."),
         [O(("Canjearlo por otro más caro", "Swap it for a dearer one"), money(0.05) + " add_timed_idea = { idea = mdr_monx_rollover days = 1825 }", A),
          O(("Pagar con las reservas", "Pay out of reserves"), money(-0.31) + " add_stability = -0.02 add_political_power = 17", "base = 20"),
          O(("Pedírselo a Pekín", "Ask Beijing"), money(0.23) + " if = { limit = { country_exists = CHI } " + influence("CHI", "MON", 7.1) + " }", B)], pic="GFX_banking_crisis", trigger="has_completed_focus = mdr_mon_E37")
    m.ev(7, ("Amarillo sobre Pekín", "Yellow over Beijing"),
         ("La peor tormenta de arena en diez años nace en Dundgovi y tiñe de naranja el cielo de Pekín. En la estepa mueren pastores que salieron a buscar su rebaño. Donde hubo pasto, las cabras dejaron polvo.",
          "The worst sandstorm in ten years is born in Dundgovi and turns the sky over Beijing orange. On the steppe herders die looking for their flocks. Where there was grass, the goats have left dust."),
         [O(("Pagar por tener menos cabras", "Pay people to keep fewer goats"), money(-0.09) + " remove_ideas = mdr_mon_goat_boom add_stability = 0.02 " + op("CHI", "mdr_mon_rel_15"), "base = 60"),
          O(("Culpar al clima", "Blame the climate"), "add_political_power = 13 add_stability = -0.03 " + op("CHI", "mdr_mon_rel_neg_15") + " add_timed_idea = { idea = mdr_monx_dust days = 1460 }", "base = 40")], pic="GFX_letter_event", trigger="has_idea = mdr_mon_goat_boom")
    m.ev(8, ("Bajo la nieve, hielo", "Under the Snow, Ice"),
         [("has_country_flag = mdr_mon_fodder_reserves has_country_flag = mdr_mon_livestock_insurance", "El forraje que se guardó hace veinte años por fin tiene fecha. Los camiones salen con las llaves que nadie había encontrado en 2001 y el seguro paga sin discutir.",
           "The fodder set aside twenty years ago finally has its date. The lorries leave with the keys nobody could find in 2001, and the insurance pays without arguing."),
          ("NOT = { AND = { has_country_flag = mdr_mon_fodder_reserves has_country_flag = mdr_mon_livestock_insurance } }", "Mueren siete millones de animales antes de abril. Los galpones de forraje están donde estaban en 2001: en los planes.",
           "Seven million animals die before April. The fodder sheds are where they were in 2001: in the plans.")],
         [O(("Repartir lo guardado", "Hand out the reserves"), "add_stability = 0.04 add_political_power = 23", "base = 100", trig="has_country_flag = mdr_mon_fodder_reserves has_country_flag = mdr_mon_livestock_insurance"),
          O(("Pedir ayuda al mundo", "Appeal to the world"), "add_timed_idea = { idea = mdr_mon_dzud_mild days = 360 } add_political_power = -13 " + op("JAP", "mdr_mon_rel_15") + " " + op("USA", "mdr_mon_rel_15"), "base = 60"),
          O(("Comprar los animales antes de que caigan", "Buy the animals before they drop"), money(-0.13) + " add_stability = 0.02 add_timed_idea = { idea = mdr_mon_dzud_mild days = 180 }", "base = 40")], pic="GFX_TAJ_red_sign_snow_ice")
    m.ev(10, ("El agua del Baikal", "The Water of Lake Baikal"),
         ("Mongolia quiere represar el Eg, un afluente del Selenga. Es una parte pequeña del agua que llega al lago más profundo del mundo, y una parte grande de la electricidad que hoy nos compran a nosotros.",
          "Mongolia wants to dam the Eg, a tributary of the Selenge. It is a small share of the water reaching the world's deepest lake, and a large share of the electricity they now buy from us."),
         [O(("Llevarlo a la UNESCO", "Take it to UNESCO"), "add_political_power = 7 hidden_effect = { MON = { country_event = { id = mdr_monx.12 days = 9 } } }", "base = 80 modifier = { factor = 0.3 has_opinion = { target = MON value > 60 } }"),
          O(("Que la construyan y nos vendan", "Let them build it and sell to us"), op("MON", "mdr_mon_rel_25") + " hidden_effect = { MON = { country_event = { id = mdr_monx.11 days = 9 } } }", "base = 20")], pic="GFX_powerplant")
    m.ev(11, ("Se llena el valle del Eg", "The Eg Valley Fills Up"),
         ("Moscú no se opone. El agua sube despacio sobre los corrales vacíos, y en Ulán Bator las luces dejan de parpadear a las siete de la tarde.",
          "Moscow does not object. The water climbs slowly over the empty corrals, and in Ulaanbaatar the lights stop flickering at seven in the evening."),
         [O(("Encender todo", "Turn everything on"), "597 = { add_building_construction = { type = renewable_energy_infra level = 2 instant_build = yes } } add_stability = 0.03 if = { limit = { has_idea = mdr_monx_grid_hostage } remove_ideas = mdr_monx_grid_hostage }", "base = 100")], pic="GFX_powerplant")
    m.ev(12, ("La represa, en un cajón", "The Dam Goes into a Drawer"),
         ("La UNESCO pide otro estudio, China congela el crédito y Rusia ofrece luz barata a cambio de que no se hable más. El campamento de los ingenieros queda armado, con un perro adentro.",
          "UNESCO wants another study, China freezes the loan and Russia offers cheap power if the matter is dropped. The engineers' camp is left standing, with a dog inside."),
         [O(("Aceptar la luz barata", "Take the cheap power"), money(0.07) + " " + op("SOV", "mdr_mon_rel_15") + " if = { limit = { country_exists = SOV } " + influence("SOV", "MON", 3.7) + " }", "base = 65"),
          O(("Seguir con plata propia", "Carry on with our own money"), money(-0.27) + " " + op("SOV", "mdr_mon_rel_neg_25") + " 597 = { add_building_construction = { type = renewable_energy_infra level = 1 instant_build = yes } } add_political_power = 19", "base = 35")], pic=N)
    m.ev(13, ("El invitado y la frontera", "The Guest and the Border"),
         ("Pekín suspende las reuniones, frena un crédito y pone una tasa nueva a cada camión que cruza por Gashuunsukhait. Hay cola de cien kilómetros. El ministro de Exteriores escribe una frase de disculpa y la deja sobre la mesa.",
          "Beijing calls off the meetings, stalls a loan and slaps a new fee on every lorry crossing at Gashuunsukhait. The queue is a hundred kilometres long. The foreign minister drafts a sentence of apology and leaves it on the table."),
         [O(("Decir que no volverá a pasar", "Say it will not happen again"), "add_stability = -0.03 add_political_power = -23 " + op("CHI", "mdr_mon_rel_25") + " " + money(0.11) + " " + op("RAJ", "mdr_mon_rel_neg_15"), A),
          O(("Dejar la frase sin firmar", "Leave the sentence unsigned"), "add_stability = 0.05 set_country_flag = mdr_mon_kept_word add_timed_idea = { idea = mdr_monx_border_queue days = 540 } " + op("CHI", "mdr_mon_rel_neg_25") + " " + op("RAJ", "mdr_mon_rel_25") + " hidden_effect = { country_event = { id = mdr_monx.14 days = 200 } }", B)], pic="GFX_buddh_rally")
    m.ev(14, ("Mil millones desde Delhi", "A Billion from Delhi"),
         ("India se entera de la cola en la frontera y ofrece una línea de crédito. No resuelve cómo sacar el cobre, pero es la primera vez que el tercer vecino aparece cuando hace frío.",
          "India hears about the queue at the border and offers a credit line. It does not solve how to get the copper out, but it is the first time the third neighbour has shown up in the cold."),
         [O(("Brindar con leche de yegua", "Toast with mare's milk"), money(0.19) + " add_political_power = 17 if = { limit = { country_exists = RAJ } " + influence("RAJ", "MON", 4.1) + " }", "base = 100")], pic="GFX_RAJ_generic")
    m.ev(15, ("El trono vacío de Gandan", "The Empty Throne at Gandan"),
         [("has_country_flag = mdr_mon_kept_word", "China exige que toda reencarnación pase por una urna dorada en Lhasa. Mongolia ya se plantó una vez, y sobrevivió. Los monjes preguntan si se puede anunciar en voz alta.",
           "China insists that every reincarnation be drawn from a golden urn in Lhasa. Mongolia has already stood its ground once, and lived. The monks ask whether it may be announced out loud."),
          ("NOT = { has_country_flag = mdr_mon_kept_word }", "China exige que toda reencarnación pase por una urna dorada en Lhasa. Hace unos años prometimos no volver a molestarla. Los monjes preguntan si se puede anunciar en voz baja.",
           "China insists that every reincarnation be drawn from a golden urn in Lhasa. A few years ago we promised not to upset it again. The monks ask whether it may be announced in a whisper.")],
         [O(("La fe no es asunto del gobierno", "Faith is not government business"), "add_stability = 0.02 add_political_power = 7", A),
          O(("Coronarlo en la plaza", "Enthrone him in the square"), "add_stability = 0.05 " + party(NAT, 0.03) + " " + op("CHI", "mdr_mon_rel_neg_25") + " if = { limit = { has_country_flag = mdr_mon_kept_word } add_ideas = mdr_monx_bogd } else = { add_timed_idea = { idea = mdr_monx_border_queue days = 720 } }", B,
            tt=("Si en 2016 no pedimos disculpas, la Iglesia mongola gana un líder propio. Si las pedimos, la frontera vuelve a cerrarse.", "If we did not apologise in 2016, the Mongolian church gains a leader of its own. If we did, the border closes again.")),
          O(("Pedirles que esperen", "Ask them to wait"), "add_stability = -0.03 " + op("CHI", "mdr_mon_rel_15"), B)], pic="GFX_CHI_9th_jebtsundamba")
    m.ev(16, ("Pupitres vacíos en Tongliao", "Empty Desks in Tongliao"),
         ("Del otro lado de la frontera viven el doble de mongoles que de este. Sus escuelas pasan a enseñar en mandarín lengua, política e historia. En Ulán Bator hay velas frente a la embajada china, y en la embajada, una lista de permisos de exportación por renovar.",
          "Twice as many Mongols live on the other side of the border as on ours. Their schools are switching language, politics and history classes to Mandarin. In Ulaanbaatar there are candles outside the Chinese embassy, and in the embassy a list of export permits due for renewal."),
         [O(("No decir nada, y que se note", "Say nothing, and let it show"), "add_political_power = 7 add_stability = -0.02", A),
          O(("Abrir becas y micrófonos", "Open scholarships and microphones"), "add_stability = 0.03 " + party(NAT, 0.04) + " " + op("CHI", "mdr_mon_rel_neg_25") + " add_manpower = 2700 hidden_effect = { country_event = { id = mdr_monx.26 days = 330 } }", B),
          O(("Expulsar a los activistas", "Expel the activists"), "add_stability = -0.04 " + op("CHI", "mdr_mon_rel_25") + " " + money(0.09), B)], pic="GFX_Berlin_school")
    m.ev(26, ("Los permisos no se renuevan", "The Permits Are Not Renewed"),
         ("Ha pasado casi un año y nadie en Pekín menciona las escuelas. Simplemente faltan sellos: el del carbón, el de la carne, el de los vagones. En cambio, tres mil estudiantes de Hohhot terminaron su primer curso en Ulán Bator.",
          "Nearly a year has passed and nobody in Beijing mentions the schools. There are merely stamps missing: the one for coal, the one for meat, the one for the wagons. Meanwhile three thousand students from Hohhot have finished their first year in Ulaanbaatar."),
         [O(("Esperar los sellos el tiempo que haga falta", "Wait for the stamps as long as it takes"), "add_timed_idea = { idea = mdr_monx_border_queue days = 390 } add_political_power = 29 add_stability = 0.02", "base = 60"),
          O(("Cerrar el programa sin anunciarlo", "Close the programme without announcing it"), "add_political_power = -23 add_stability = -0.02 " + op("CHI", "mdr_mon_rel_15"), "base = 40")], pic="GFX_letter_event")
    m.ev(17, ("Estados Unidos contra un tiranosaurio", "The United States v. One Tyrannosaur"),
         ("El caso se llama así de verdad. El esqueleto se vendió por algo más de un millón de dólares, pero un fallo ordena devolverlo. Hace falta decidir dónde se para un animal de ocho metros en una ciudad sin museo para él.",
          "That really is the name of the case. The skeleton sold for just over a million dollars, but a ruling orders its return. Somebody has to decide where an eight-metre animal stands in a city without a museum for it."),
         [O(("En el viejo museo de Lenin", "In the old Lenin museum"), "add_stability = 0.02 add_political_power = 11 " + op("USA", "mdr_mon_rel_15"), "base = 80"),
          O(("De gira por el mundo, con entrada paga", "On a world tour, with paid admission"), money(0.07) + " add_political_power = 5", "base = 20")], pic="GFX_court", comment="Real: United States v. One Tyrannosaurus Bataar Skeleton; returned in 2013.")
    m.ev(18, ("Una noche de enero", "A Night in January"),
         ("Cuarenta y un grados bajo cero y el país pide más luz que nunca. El vecino que nos vende el resto tiene un problema técnico, o eso dice. A las siete se apaga la mitad de los distritos de ger.",
          "Forty-one below, and the country is asking for more power than ever. The neighbour that sells us the rest has a technical problem, or so it says. At seven, half the ger districts go dark."),
         [O(("Pagar la tarifa de urgencia", "Pay the emergency rate"), money(-0.08) + " add_timed_idea = { idea = mdr_monx_grid_hostage days = 900 }", "base = 60"),
          O(("Cortar primero a las minas", "Cut off the mines first"), money(-0.05) + " add_stability = 0.02 add_political_power = -11", "base = 40"),
          O(("Alcanza con lo nuestro", "Our own is enough"), "add_stability = 0.03 add_political_power = 19", "base = 200", trig="OR = { has_completed_focus = mdr_mon_N19B has_completed_focus = mdr_mon_N19A }")], pic="GFX_CAN_ontario_goes_dark")
    m.ev(19, ("El peaje que no llega", "The Toll That Never Arrives"),
         ("Rusia paga el tránsito, pero el banco del medio devuelve la transferencia. Con Moscú sancionada, nadie quiere tocar esa plata. Gazprom propone pagar con diésel.",
          "Russia pays for the transit, but the bank in the middle returns the transfer. With Moscow under sanctions, nobody wants to touch the money. Gazprom offers to pay in diesel."),
         [O(("Diésel, entonces", "Diesel, then"), "add_stability = 0.01 add_fuel = 470 if = { limit = { country_exists = SOV } " + influence("SOV", "MON", 3.3) + " }", "base = 60"),
          O(("Abrir una cuenta en yuanes", "Open an account in yuan"), money(0.09) + " if = { limit = { country_exists = CHI } " + influence("CHI", "MON", 3.3) + " } " + op("USA", "mdr_mon_rel_neg_15"), "base = 40")], pic="GFX_iran_arm_pipeline",
         trigger="country_exists = SOV SOV = { OR = { has_idea = mdr_swift_cut_idea has_war = yes } }")
    m.ev(20, ("El libro de actas del ferrocarril", "The Railway's Minute Book"),
         ("Los auditores piden tres años de balances. El socio ruso pide que los auditores se vayan. Con 188 millones en juego, la reunión dura cuatro horas y nadie se saca el abrigo.",
          "The auditors ask for three years of accounts. The Russian partner asks for the auditors to leave. With 188 million at stake the meeting lasts four hours and nobody takes their coat off."),
         [O(("Abrir los libros", "Open the books"), money(0.19) + " decrease_corruption = yes 596 = { add_building_construction = { type = rail_terminal level = 1 instant_build = yes } } " + op("USA", "mdr_mon_rel_25") + " " + op("SOV", "mdr_mon_rel_neg_25"), "base = 50"),
          O(("Cerrarlos y pedir perdón a los dos", "Close them and apologise to both"), "add_political_power = -17 " + op("USA", "mdr_mon_rel_neg_15") + " " + op("SOV", "mdr_mon_rel_15"), "base = 50")], pic="GFX_ETH_railway", comment="Real: Russia refused the audit in 2009 and the rail project was dropped.")
    m.ev(21, ("El camión de Al Hilla", "The Lorry at Al Hillah"),
         ("Febrero de 2004. Un sargento mongol de guardia en el campamento Charlie dispara contra un camión que no frena. Iba cargado de explosivos y adentro dormían cientos de soldados de varios países. En Bagdad, a los nuestros los miran distinto.",
          "February 2004. A Mongolian sergeant on guard at Camp Charlie fires at a lorry that does not slow down. It was packed with explosives, and hundreds of soldiers from several countries were asleep inside. In Baghdad they now look at our men differently."),
         [O(("Una medalla y otra rotación", "A medal and another rotation"), "army_experience = 11 " + op("USA", "mdr_mon_rel_25") + " add_war_support = 0.02", "base = 80"),
          O(("Una medalla y todos a casa", "A medal, and everybody home"), "add_stability = 0.02 army_experience = 5 " + op("USA", "mdr_mon_rel_neg_15"), "base = 20")], pic="GFX_generic_soldiers")
    m.ev(22, ("El 98% de una deuda imposible", "98% of an Impossible Debt"),
         ("Moscú borra once mil cuatrocientos millones de rublos transferibles si se paga el resto al contado: unos 250 millones de dólares. Para juntarlos hay que vaciar la caja en una semana.",
          "Moscow will wipe out 11.4 billion transferable roubles if the rest is paid in cash: some 250 million dollars. Raising it means emptying the till within a week."),
         [O(("Pagar y dormir tranquilos", "Pay, and sleep soundly"), money(-0.17) + " add_political_power = 37 add_stability = 0.03 " + op("SOV", "mdr_mon_rel_25"), A),
          O(("Pagar con acciones de Erdenet", "Pay with shares in Erdenet"), money(-0.03) + " " + op("SOV", "mdr_mon_rel_50") + " if = { limit = { country_exists = SOV } " + influence("SOV", "MON", 6.7) + " }", B),
          O(("La deuda es de otra época", "The debt belongs to another age"), "add_political_power = 23 " + party(NAT, 0.03) + " " + op("SOV", "mdr_mon_rel_neg_25"), B)], pic=N)
    m.ev(23, ("Dos aviones para una misma pista", "Two Planes for One Runway"),
         ("Washington y Pionyang buscan una ciudad neutral para verse las caras. Ulán Bator ofrece un palacio, una línea de tren y silencio. Singapur ofrece lo mismo, con mejores hoteles.",
          "Washington and Pyongyang are looking for a neutral city in which to meet. Ulaanbaatar offers a palace, a railway line and silence. Singapore offers the same, with better hotels."),
         [O(("Insistir en privado", "Press the case in private"), "add_political_power = -11 random_list = { 71 = { add_political_power = 7 } 29 = { add_stability = 0.05 add_political_power = 61 " + op("USA", "mdr_mon_rel_25") + " " + op("NKO", "mdr_mon_rel_25") + " } }", "base = 60",
            tt=("Hay algo menos de un tercio de probabilidades de ser sede.", "There is slightly less than a one in three chance of hosting.")),
          O(("Mejor un encuentro entre familias japonesas y coreanas", "A meeting of Japanese and Korean families instead"), "add_stability = 0.02 add_political_power = 17 " + op("JAP", "mdr_mon_rel_25"), "base = 40")], pic="GFX_CHI_event_korean_peninsula")
    m.ev(24, ("Diecisiete kilómetros", "Seventeen Kilometres"),
         ("Una yegua tropieza en la carrera de primavera y su jinete no se levanta. Tenía ocho años. El dueño del caballo ofrece pagar el entierro; el padre pregunta por qué se corría en marzo, sobre hielo.",
          "A mare stumbles in the spring race and her rider does not get up. He was eight. The horse's owner offers to pay for the funeral; the father asks why anyone was racing in March, on ice."),
         [O(("Prohibir las carreras de invierno", "Ban the winter races"), "add_stability = 0.02 add_political_power = -13 " + party(NAT, -0.02), "base = 75"),
          O(("Un minuto de silencio y seguir", "A minute's silence, then carry on"), "add_stability = -0.05 add_political_power = 11", "base = 25")], pic="GFX_letter_event")
    I = m.idea
    I("mdr_monx_exchange", "generic_trade", {"tax_gain_multiplier_modifier": 0.03, "corruption_cost_factor": -0.05}, "Carbón en pizarra", "Coal on the Board", "Cada camión tiene precio, comprador y hora. Es aburrido y rinde.", "Every lorry has a price, a buyer and a time. It is dull and it pays.")
    I("mdr_monx_wealth", "economic_prosperity", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.03, "receiving_investment_cost_modifier": 0.03}, "Fondo Chinggis", "Chinggis Fund", "Un tercio de cada mina estratégica, en una cuenta a nombre de todos.", "A third of every strategic mine, in an account under everyone's name.")
    I("mdr_monx_blacklist", "debt", {"receiving_investment_cost_modifier": 0.13, "interest_rate_multiplier_modifier": 0.7}, "Mal pagador", "Bad Debtor", "Los abogados de Toronto tienen un mapa con todo lo nuestro que se puede embargar.", "The lawyers in Toronto have a map of everything of ours that can be seized.")
    I("mdr_monx_rollover", "debt", {"interest_rate_multiplier_modifier": 0.9, "tax_gain_multiplier_modifier": -0.01}, "Deuda refinanciada", "Rolled-Over Debt", "Un bono nuevo para pagar el viejo, con un cupón de casi nueve por ciento.", "A new bond to pay off the old one, with a coupon of nearly nine per cent.")
    I("mdr_monx_dust", "generic_environment", {"productivity_growth_modifier": -0.003, "stability_factor": -0.02}, "Polvo amarillo", "Yellow Dust", "Tres cuartos del pastizal están degradados. El otro cuarto queda lejos.", "Three quarters of the pasture is degraded. The other quarter is a long way off.")
    I("mdr_monx_border_queue", "generic_embargo", {"resource_export_multiplier_modifier": -0.09, "tax_gain_multiplier_modifier": -0.03}, "Cola en la frontera", "Queue at the Border", "Los choferes se conocen los cumpleaños.", "The drivers know each other's birthdays.")
    I("mdr_monx_bogd", "pluralist_religion_idea", {"stability_factor": 0.05, "foreign_influence_defense_modifier": 0.07, "political_power_gain": 0.03}, "El Bogd en casa", "The Bogd at Home", "Tres siglos de historia volvieron a ocupar su silla.", "Three centuries of history are back in their chair.")
    I("mdr_monx_grid_hostage", "generic_economic_decrease", {"energy_gain_multiplier": -0.05, "foreign_influence_defense_modifier": -0.03}, "Luz prestada", "Borrowed Light", "El interruptor está del otro lado de la frontera.", "The switch is on the other side of the border.")
    m.write_events("mdr_mongolia_ramas_events")
    m.write_ideas("mdr_mongolia_ramas_ideas")
    m.write_loc("mdr_mongolia_ramas")
    m.check_sprites()
