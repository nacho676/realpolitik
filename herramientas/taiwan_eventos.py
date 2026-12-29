"""Taiwan: events of the restructured tree (called by make_taiwan.py). Writes events/mdr_taiwan_ramas_events.txt."""
from mdr_gen import O, Mod, money
from arbol_comun import op, hist

A, B = hist()
LET, PRO, NEG, SOL, COU, BAN = "GFX_letter_event", "GFX_politics_protest", "GFX_politics_negotiations", "GFX_generic_soldiers", "GFX_court", "GFX_banking_crisis"
ARR, ELE = "GFX_report_event_Arrest", "GFX_PNL_elections"
ONE = "base = 100"


def party(i, v):
    return f"set_temp_variable = {{ party_index = {i} }} set_temp_variable = {{ party_popularity_increase = {v} }} set_temp_variable = {{ temp_outlook_increase = {v} }} change_relative_party_popularity = yes"


def back(n, days=7):
    return f"hidden_effect = {{ if = {{ limit = {{ country_exists = TAI }} TAI = {{ country_event = {{ id = mdr_twnx.{n} days = {days} }} }} }} }}"


def tidea(i, days):
    return f"add_timed_idea = {{ idea = {i} days = {days} }}"


def pp(n): return f"add_political_power = {n}"
def stab(v): return f"add_stability = {v}"
def ws(v): return f"add_war_support = {v}"
def here(i, days): return f"if = {{ limit = {{ country_exists = TAI }} TAI = {{ {tidea(i, days)} }} }}"


def write():
    m = Mod("mdr_twnx", "taiwan_eventos.py (run by make_taiwan.py)")
    KMT, DPP, PFP, TSU = 1, 2, 14, 18
    I, E = m.idea, m.ev
    P15, P25, P50, N15, N25, N50 = ("mdr_twn_rel_" + x for x in ("15", "25", "50", "neg_15", "neg_25", "neg_50"))
    UP, DOWN = "increase_corruption = yes", "decrease_corruption = yes"
    WAR = "create_wargoal = { type = annex_everything target = TAI expire = 365 }"
    FREE = "country_exists = TAI NOT = { has_war_with = TAI }"

    E(1, ("El párrafo que falta", "The Missing Paragraph"),
      ("Pekín no contesta con aviones sino con una nota: la omisión «ha sido anotada». Washington manda a un enviado con una sola pregunta escrita en una tarjeta y la bolsa de Taipéi pierde un 11% en una semana.",
       "Beijing does not answer with aircraft but with a note: the omission «has been recorded». Washington sends an envoy with a single question written on a card, and the Taipei stock market loses 11% in a week."),
      [O(("Aclarar que nada ha cambiado", "Make clear that nothing has changed"), pp(-17) + " " + stab(0.02) + " " + op("USA", P15) + " " + party(TSU, -0.04), "base = 60"),
       O(("Lo que no se dijo, no se dijo", "What was not said was not said"), ws(0.03) + " " + tidea("mdr_twnx_nervous_market", 730) + " " + party(TSU, 0.05) + " " + op("CHI", N15), "base = 40")], pic=NEG)
    E(2, ("El estanque de Anping", "The Anping Fish Pond"),
      ("El hombre de la campera amarilla se llamaba igual que miles de personas y lo encontraron en una red de pesca diez días después del atentado. La familia pidió perdón ante las cámaras y después dijo que la habían obligado. Hay que firmar el cierre.",
       "The man in the yellow jacket shared his name with thousands of people and was found in a fishing net ten days after the shooting. The family apologised on camera and later said it had been forced to. Somebody has to sign the closing of the case."),
      [O(("Firmar: actuó solo", "Sign: he acted alone"), pp(19) + " " + stab(0.02) + " " + party(KMT, 0.02), A),
       O(("Reabrir, con peritos de afuera", "Reopen it, with outside experts"), pp(-23) + " " + stab(-0.02) + " " + DOWN, B),
       O(("Dejar el expediente sobre la mesa", "Leave the file on the desk"), stab(-0.02) + " " + tidea("mdr_twnx_two_bullets", 1460), "base = 10")], pic=COU, comment="Real: case closed in August 2005, reopened and closed again in 2009.")
    E(3, ("La presidenta Lu", "President Lu"),
      ("Annette Lu jura a las siete de la mañana, sin orquesta. Es la primera mujer en gobernar un país de cultura china sin haberlo heredado de un marido o de un hijo. Su partido la detesta con cortesía.",
       "Annette Lu is sworn in at seven in the morning, without an orchestra. She is the first woman to rule a country of Chinese culture without having inherited it from a husband or a son. Her party detests her politely."),
      [O(("Un gobierno de limpieza hasta 2008", "A clean-up government until 2008"), "mdr_gov_tai_lu = yes " + DOWN + " " + stab(0.05) + " " + party(DPP, 0.03), "base = 60"),
       O(("Un gobierno de «paz y neutralidad»", "A government of «peace and neutrality»"), "mdr_gov_tai_lu = yes " + op("CHI", P15) + " " + op("USA", N15) + " " + pp(23) + " " + stab(0.02), "base = 40")], pic=NEG)
    E(4, ("El enfermo de Taichung", "The Patient of Taichung"),
      ("El recluso 2630 tiembla, tartamudea y se cae en el baño. Quince médicos piden que vuelva a casa; las encuestas también, por poco. Si sale, queda prohibido que suba a un escenario.",
       "Inmate 2630 trembles, stutters and falls in the bathroom. Fifteen doctors ask that he be sent home; so do the polls, just. If he gets out, he is forbidden to climb on a stage."),
      [O(("Libertad por razones de salud", "Medical parole"), stab(0.03) + " " + party(DPP, 0.02) + " " + pp(-7), A),
       O(("Que cumpla los diecinueve años", "Let him serve the nineteen years"), stab(-0.03) + " " + DOWN + " " + party(KMT, 0.02), B)], pic=ARR, comment="Real: medical parole on 5 January 2015.")
    E(5, ("Carta de la fiscalía de Berna", "A Letter from the Prosecutors in Bern"),
      ("Suiza devuelve el favor: tiene veintiún millones de dólares a nombre de la nuera y un formulario por llenar. El indulto prohíbe abrir una causa, pero nadie previó qué hacer con el dinero.",
       "Switzerland returns the favour: it holds twenty-one million dollars in the daughter-in-law's name and a form to be filled in. The pardon forbids opening a case, but nobody foresaw what to do with the money."),
      [O(("Repatriarlo y ponerlo en el presupuesto", "Bring it home and put it in the budget"), money(0.03) + " " + stab(0.02) + " " + party(DPP, -0.03), "base = 65"),
       O(("Contestar que no conocemos a esa señora", "Reply that we do not know the lady"), UP + " " + stab(-0.05) + " " + party(DPP, -0.07), "base = 35")], pic=BAN)
    E(6, ("Ciento setenta querellas", "A Hundred and Seventy Lawsuits"),
      ("Un profesor con dos costillas rotas, una enfermera, un diputado. Todos demandan a la policía por la misma madrugada. La policía pierde los videos; los vecinos, no.",
       "A teacher with two broken ribs, a nurse, a legislator. They all sue the police over the same small hours. The police lose their videos; the neighbours do not."),
      [O(("Indemnizar y no nombrar a nadie", "Pay compensation and name nobody"), money(-0.03) + " " + stab(-0.02) + " " + party(TSU, 0.03), "base = 60"),
       O(("Que declare quien dio la orden", "Let whoever gave the order testify"), stab(0.04) + " " + pp(-23) + " " + party(KMT, -0.04), "base = 40")], pic=COU)
    E(7, ("La servilleta", "The Napkin"),
      ("La coalición azul y blanca descubre que Educación figura dos veces en la servilleta y Defensa ninguna. Hou y Ko dejaron de hablarse el lunes; el jueves hay que votar el presupuesto.",
       "The blue and white coalition discovers that Education appears twice on the napkin and Defence not at all. Hou and Ko stopped talking on Monday; on Thursday the budget has to be voted."),
      [O(("Otra servilleta, con notario", "Another napkin, with a notary"), pp(-19) + " " + stab(0.04), "base = 55"),
       O(("Gobernar solo con los azules", "Govern with the blues alone"), party(PFP, -0.07) + " " + party(KMT, 0.03) + " " + stab(-0.04) + " " + pp(17), "base = 45")], pic=NEG)
    E(8, ("Lo temporal cumple años", "The Temporary Has a Birthday"),
      ("Las disposiciones tenían un artículo final que decía cuándo terminaban. En la imprenta oficial juran que lo pasaron a mano y que se debió de traspapelar.",
       "The provisions had a final article that said when they would end. At the government printers they swear it was copied by hand and must have been mislaid."),
      [O(("Levantarlas hoy mismo", "Lift them this very day"), "clr_country_flag = mdr_twn_temporary_provisions " + stab(0.09) + " " + pp(-41), "base = 55"),
       O(("Seis meses más", "Six months more"), stab(-0.09) + " " + pp(29) + " " + ws(-0.05) + " " + UP + " hidden_effect = { country_event = { id = mdr_twnx.8 days = 183 } }", "base = 45")], pic=PRO)
    E(9, ("El escrutinio del ECFA", "The ECFA Count"),
      ("Hace falta que vote la mitad del padrón. A las tres de la tarde faltan novecientas mil personas y en las playas de Kenting hay treinta grados.",
       "Half the electoral roll has to turn out. At three in the afternoon nine hundred thousand people are missing and on the beaches of Kenting it is thirty degrees."),
      [O(("Esperar el número", "Wait for the figure"), "random_list = { 57 = { " + tidea("mdr_twn_ecfa", 3650) + " " + stab(0.05) + " " + party(KMT, 0.04) + " } 43 = { " + stab(0.02) + " " + party(DPP, 0.05) + " " + party(KMT, -0.05) + " " + op("CHI", N25) + " } }", ONE,
         tt=("Algo más de la mitad de las veces gana el sí y el ECFA se firma con respaldo popular; si no, se cae.", "A little over half the time yes wins and ECFA is signed with popular backing; otherwise it falls."))], pic=ELE)
    E(10, ("Peluqueros de Xiamen", "Hairdressers from Xiamen"),
      ("Un año después del pacto, sesenta y cuatro sectores tienen competencia del otro lado: imprentas, lavanderías, funerarias. En Changhua, una librería cambia de dueño y deja de vender cuatro títulos.",
       "A year after the pact, sixty-four sectors have competition from the other side: printers, laundries, undertakers. In Changhua a bookshop changes hands and stops selling four titles."),
      [O(("Es comercio", "It is trade"), money(0.09) + " " + stab(-0.05) + " " + party(TSU, 0.05) + " " + tidea("mdr_twnx_services", 1825), "base = 50"),
       O(("Cerrar imprentas, medios y telecomunicaciones", "Close printing, media and telecoms"), stab(0.04) + " " + op("CHI", N15) + " " + pp(-13), "base = 50")], pic=PRO)
    E(11, ("«Una China», sin comillas", "One China, without Quotation Marks"),
      ("El comunicado de Singapur tiene once líneas. En Taipéi se imprime en camisetas, tachado. En Pekín lo enmarcan. La Casa Blanca se entera por el teletipo y llama a preguntar si es una errata.",
       "The Singapore communiqué runs to eleven lines. In Taipei it is printed on T-shirts, crossed out. In Beijing they frame it. The White House learns of it from the wires and calls to ask whether it is a misprint."),
      [O(("Explicar que cada parte lee lo suyo", "Explain that each side reads its own"), pp(-23) + " " + stab(-0.03) + " " + op("USA", P15), "base = 60"),
       O(("Llevarlo al Yuan para ratificarlo", "Take it to the Yuan for ratification"), op("CHI", P25) + " " + stab(-0.07) + " " + party(DPP, 0.07) + " " + money(0.07), "base = 40")], pic=NEG)
    E(12, ("Una lancha rumbo a Pratas", "A Speedboat Bound for Pratas"),
      ("Doce jóvenes salieron de Sai Kung hacia Taiwán y los interceptó la guardia costera de Cantón. Otra lancha, sin luces, sí llegó: cinco personas esperan en Kaohsiung a que alguien diga qué son.",
       "Twelve young people set out from Sai Kung for Taiwan and were intercepted by the Guangdong coast guard. Another boat, without lights, did arrive: five people are waiting in Kaohsiung for somebody to say what they are."),
      [O(("Primer expediente de la ley nueva", "The first file under the new law"), stab(0.02) + " " + op("USA", P15) + " " + op("CHI", N15) + " " + pp(11), "base = 55"),
       O(("Un avión discreto a Estados Unidos", "A discreet flight to the United States"), pp(17) + " " + op("USA", P15), "base = 45")], pic="GFX_migrant_protest", comment="Real: the twelve were caught on 23 August 2020; five others reached Taiwan and later the US.")
    E(13, ("Doce millas menos una", "Twelve Miles Minus One"),
      ("Un dron chino cruza la línea a las 5.48. El capitán de la batería, veintinueve años, lee en voz alta la regla nueva, pide confirmación dos veces y la recibe dos veces.",
       "A Chinese drone crosses the line at 5.48. The battery captain, twenty-nine years old, reads the new rule aloud, asks for confirmation twice and gets it twice."),
      [O(("Disparar", "Fire"), "random_list = { 71 = { " + ws(0.05) + " " + op("CHI", N25) + " air_experience = 11 } 29 = { " + ws(0.03) + " " + stab(-0.05) + " " + op("CHI", N50) + " " + tidea("mdr_twnx_mobilised_strait", 365) + " } }", "base = 45",
         tt=("Casi siempre cae el dron y nadie lo reclama; alguna vez, Pekín cierra el Estrecho un año.", "Nearly always the drone falls and nobody claims it; now and then Beijing closes the Strait for a year.")),
       O(("Bengalas, y que se vaya", "Flares, and let it go"), stab(0.02) + " " + ws(-0.03) + " " + pp(-7), "base = 55")], pic="GFX_AFG_Drone_Event")
    E(14, ("La prima del seguro", "The Insurance Premium"),
      ("El simulacro termina el tercer día. No hubo un tiro: Londres subió la prima de guerra al 4%, los cargueros se desviaron a Busan y Taipéi se quedó sin gas un martes. El general que hacía de China pide disculpas.",
       "The war game ends on the third day. Not a shot was fired: London raised the war premium to 4%, the freighters diverted to Busan and Taipei ran out of gas on a Tuesday. The general who played China apologises."),
      [O(("Un seguro estatal para los barcos", "State insurance for the ships"), money(-0.09) + " " + tidea("mdr_twnx_ship_insurance", 3650), "base = 60"),
       O(("Más reservas de comida y carbón", "Larger stocks of food and coal"), money(-0.07) + " " + stab(0.02) + " " + ws(0.03), "base = 40")], pic="GFX_generic_factory")
    E(15, ("La pregunta de trece palabras", "The Question of Thirteen Words"),
      ("Tres semanas discutieron la redacción y nadie quedó contento. A las cuatro cierran las mesas. En Kinmen, desde donde se ve China, votaron casi todos y casi todos lo mismo.",
       "They argued over the wording for three weeks and nobody was satisfied. The polls close at four. On Kinmen, from which you can see China, nearly everybody voted, and nearly everybody the same way."),
      [O(("Leer el resultado", "Read the result"), "random_list = { 53 = { " + ws(0.09) + " " + party(DPP, 0.07) + " set_country_flag = mdr_twn_yes_won } 47 = { " + stab(-0.05) + " " + party(KMT, 0.07) + " " + pp(-37) + " } }", ONE,
         tt=("Está muy parejo. El sí da apoyo a la guerra y al gobierno; el no cuesta estabilidad y poder político, y no obliga a nadie.", "It is very close. Yes brings war support and helps the government; no costs stability and political power, and binds nobody."))], pic=ELE)
    E(16, ("Taiwán declara la independencia", "Taiwan Declares Independence"),
      ("El artículo 8 de la Ley Antisecesión tiene ochenta y cuatro caracteres y ninguna alternativa. En Zhongnanhai la leen en voz alta. Alguien pregunta cuánto se tarda en llenar de barcos un puerto como el de Xiamen.",
       "Article 8 of the Anti-Secession Law has eighty-four characters and no alternatives. In Zhongnanhai they read it aloud. Somebody asks how long it takes to fill a port like Xiamen with ships."),
      [O(("Cumplir la ley", "Enforce the law"), WAR + " " + ws(0.11), "base = 45", trig=FREE),
       O(("Cerrar el Estrecho y esperar", "Close the Strait and wait"), here("mdr_twnx_blockade", 730) + " " + op("TAI", N50) + " " + ws(0.05), "base = 45"),
       O(("Una nota de protesta", "A note of protest"), op("TAI", N50) + " " + stab(-0.13) + " " + pp(-97), "base = 10")], pic="GFX_UN_emergency_meeting")
    E(17, ("Un país nuevo, un aliado viejo", "A New Country, an Old Ally"),
      ("Durante cuarenta años la política de Estados Unidos fue no contestar la pregunta. Taipéi la hizo por escrito. En el Departamento de Estado hay tres borradores y ninguno dice lo mismo.",
       "For decades the policy of the United States was not to answer the question. Taipei has now put it in writing. At the State Department there are three drafts and no two say the same."),
      [O(("Garantizar la independencia", "Guarantee its independence"), "give_guarantee = TAI " + op("TAI", P50) + " " + op("CHI", N50), "base = 35", trig="country_exists = TAI"),
       O(("Armas, sí; tropas, ya veremos", "Arms, yes; troops, we shall see"), op("TAI", P15) + " " + op("CHI", N15) + " " + here("mdr_twnx_american_arms", 1095), "base = 45"),
       O(("No es lo que habíamos acordado", "This is not what we had agreed"), op("TAI", N50) + " " + op("CHI", P25), "base = 20")], pic=LET)
    E(18, ("Tokio busca una palabra", "Tokyo Looks for a Word"),
      ("El idioma japonés tiene once maneras de no decir que sí. El ministro las usó todas entre las nueve y las diez. A las diez y media, desde Yonaguni, se ven luces de barcos.",
       "Japanese has eleven ways of not saying yes. The minister used them all between nine and ten. At half past ten, ships' lights can be seen from Yonaguni."),
      [O(("Reconocer a Taiwán", "Recognise Taiwan"), op("TAI", P50) + " " + op("CHI", N50) + " " + ws(0.03), "base = 30"),
       O(("«Seguimos la situación con interés»", "We follow the situation with interest"), op("TAI", P15) + " " + pp(11), "base = 70")], pic=NEG)
    E(19, ("Un país, dos sistemas y un millón de personas", "One Country, Two Systems and a Million People"),
      ("Van desde la estación hasta el palacio. Muchos llevan paraguas, aunque no llueve: se los trajeron de Hong Kong en 2014.",
       "They stretch from the station to the palace. Many carry umbrellas, though it is not raining: they were brought over from Hong Kong in 2014."),
      [O(("Someter el acuerdo a referendo", "Put the agreement to a referendum"), stab(0.05) + " " + pp(-37) + " " + party(KMT, -0.05) + " " + op("CHI", N15), "base = 50"),
       O(("Seguir negociando a puerta cerrada", "Go on negotiating behind closed doors"), stab(-0.11) + " " + op("CHI", P25) + " " + party(DPP, 0.09), "base = 50")], pic=PRO)
    E(20, ("La propuesta de dos", "The Proposal for Two"),
      ("Taipéi ofrece todo menos lo que se le pide: un himno, un equipo, un mercado y ningún soldado. Un anciano del comité recuerda que en 1983 Deng ofreció algo parecido y que entonces fue Taipéi la que no contestó.",
       "Taipei offers everything except what is asked of it: an anthem, a team, a market and not one soldier. An elder of the committee recalls that in 1983 Deng offered something similar, and that it was Taipei which did not answer then."),
      [O(("Aceptar; el tiempo está de nuestro lado", "Accept; time is on our side"), op("TAI", P50) + " diplomatic_relation = { country = TAI relation = non_aggression_pact active = yes } " + stab(-0.04), "base = 45", trig=FREE),
       O(("Una China no se divide por dos", "One China is not divided by two"), op("TAI", N25) + " " + pp(29), "base = 55")], pic=NEG)
    E(21, ("Thales paga las comisiones", "Thales Pays Back the Commissions"),
      ("El contrato de 1991 prohibía intermediarios. El tribunal arbitral condena a la empresa a devolver cada franco cobrado de más, con intereses de dieciocho años. La viuda del capitán recibe una llamada, no una carta.",
       "The contract of 1991 forbade middlemen. The arbitration court orders the company to return every franc overcharged, with eighteen years of interest. The captain's widow gets a phone call, not a letter."),
      [O(("Cobrar, y ponerle su nombre a un muelle", "Collect, and name a pier after him"), money(0.63) + " " + stab(0.03) + " navy_experience = 5", "base = 75"),
       O(("Gastarlo en los próximos barcos", "Spend it on the next ships"), money(0.37) + " add_tech_bonus = { name = mdr_twnx_yin bonus = 0.23 uses = 1 category = CAT_surface_ships }", "base = 25")], pic=COU, comment="Real: arbitration award of May 2010, about 590 million euros paid in 2011.")
    E(22, ("Lo que quedó del paquete", "What Is Left of the Package"),
      ("Después de tres años el presupuesto sale del cajón a la quinta parte. Hay dinero para aviones antisubmarinos y para un «estudio» sobre los submarinos que nadie en Estados Unidos sabe construir.",
       "After three years the budget comes out of the drawer at a fifth of its size. There is money for anti-submarine aircraft and for a «study» on submarines that nobody in the United States knows how to build."),
      [O(("Votar lo que hay", "Vote what there is"), money(-0.07) + " navy_experience = 11 " + op("USA", P15), A),
       O(("Devolverlo por completo", "Send all of it back"), money(0.05) + " " + op("USA", N25) + " " + ws(-0.03), B)], pic=NEG, comment="Real: 2007 budget, P-3C Orion purchase.")
    E(23, ("Una carta que ya no se puede no abrir", "A Letter That Can No Longer Go Unopened"),
      ("Taiwán pide sesenta y seis F-16 C/D. Fort Worth necesita el pedido, Pekín tiene mil millones de millones en bonos y el Consejo de Seguridad Nacional tiene una planilla con dos columnas.",
       "Taiwan is asking for sixty-six F-16 C/Ds. Fort Worth needs the order, Beijing holds a trillion dollars in bonds and the National Security Council has a sheet with two columns."),
      [O(("Venderlos", "Sell them"), op("TAI", P50) + " " + op("CHI", N50) + " " + money(0.17) + " " + here("mdr_twnx_new_falcons", 3650), "base = 20"),
       O(("Modernizar los viejos y no decir la palabra «no»", "Upgrade the old ones and avoid the word «no»"), op("TAI", P15) + " " + op("CHI", N15) + " " + here("mdr_twnx_old_falcons", 3650), "base = 60"),
       O(("Ahora no", "Not now"), op("TAI", N15) + " " + op("CHI", P15), "base = 20")], pic=LET)
    E(24, ("Un tratado de seis artículos", "A Treaty of Six Articles"),
      ("Washington y Taipéi firman lo que Carter había roto en 1979. El mapa del Estado Mayor chino hay que imprimirlo de nuevo, con otra leyenda.",
       "Washington and Taipei sign what Carter had torn up in 1979. The Chinese General Staff has to reprint its map, with a different key."),
      [O(("Romper relaciones con Washington", "Break off relations with Washington"), op("USA", N50) + " " + ws(0.07) + " " + op("TAI", N50), "base = 40"),
       O(("Cerrar el Estrecho por maniobras", "Close the Strait for manoeuvres"), here("mdr_twnx_blockade", 365) + " " + op("TAI", N50) + " navy_experience = 19", "base = 40"),
       O(("Actuar antes de que entre en vigor", "Act before it comes into force"), WAR + " " + ws(0.09), "base = 20", trig=FREE)], pic="GFX_UN_emergency_meeting")
    E(25, ("Un sobre con fotografías", "An Envelope of Photographs"),
      ("El representante de Estados Unidos pide café y deja un sobre sobre la mesa: camiones, un pozo, un tubo de plomo. En 1988 fueron menos amables. Dice que tiene toda la tarde.",
       "The American representative asks for coffee and leaves an envelope on the table: lorries, a shaft, a lead pipe. In 1988 they were less polite. He says he has all afternoon."),
      [O(("Llamar a los del cemento", "Call the men with the concrete"), "clr_country_flag = mdr_twn_nuclear_restart_secret " + op("USA", P25) + " " + pp(-29) + " " + here("mdr_twnx_american_arms", 1825), "base = 60"),
       O(("Es una planta de radioisótopos médicos", "It is a medical isotope plant"), op("USA", N25) + " " + pp(17) + " " + stab(-0.02), "base = 40")], pic=LET)
    E(26, ("La isla del umbral", "The Island on the Threshold"),
      ("El analista marca el camión con un círculo rojo. Un aliado al que nunca llamamos aliado acaba de hacer lo que le pedimos no hacer tres veces. Corea y Japón ya preguntaron si también pueden.",
       "The analyst circles the lorry in red. An ally we have never called an ally has just done what we asked it three times not to do. Korea and Japan have already asked whether they may as well."),
      [O(("Embargo tecnológico", "Technology embargo"), "mdr_te_start = yes " + op("TAI", N50), "base = 40", trig="country_exists = TAI TAI = { NOT = { has_country_flag = mdr_te_active } }"),
       O(("Un paraguas a cambio del camión", "An umbrella in exchange for the lorry"), "give_guarantee = TAI if = { limit = { country_exists = TAI } TAI = { remove_ideas = mdr_twn_threshold } } " + op("CHI", N25), "base = 35", trig="country_exists = TAI TAI = { has_idea = mdr_twn_threshold }"),
       O(("No vimos nada", "We saw nothing"), op("CHI", N15) + " " + stab(-0.02), "base = 25")], pic="GFX_UN_emergency_meeting")
    E(27, ("El camión de Taoyuan", "The Taoyuan Lorry"),
      ("Pekín siempre dijo que una bomba en Taiwán era motivo de guerra. Lo dijo tantas veces que ahora hay que decidir si era cierto.",
       "Beijing always said that a bomb on Taiwan meant war. It said so often enough that somebody now has to decide whether it was true."),
      [O(("Era cierto", "It was true"), WAR + " " + ws(0.13), "base = 35", trig=FREE),
       O(("Cerrar el Estrecho", "Close the Strait"), here("mdr_twnx_blockade", 730) + " " + ws(0.05), "base = 45"),
       O(("Más misiles, menos discursos", "More missiles, fewer speeches"), "army_experience = 29 " + stab(-0.03), "base = 20")], pic=SOL)
    E(28, ("Quién juzga a los sargentos", "Who Judges the Sergeants"),
      ("Los jueces civiles les dieron entre cinco y siete años. Un reservista pregunta en la radio cuánto vale la vida del presidente en años. La justicia militar se cerró en 2013 por un muchacho que murió de calor.",
       "The civilian judges gave them between five and seven years. A reservist asks on the radio what the president's life is worth in years. Military justice was shut in 2013 because of a boy who died of the heat."),
      [O(("Que vuelvan los tribunales militares", "Bring back the military courts"), ws(0.05) + " " + stab(-0.03) + " " + tidea("mdr_twnx_courts_martial", 3650) + " " + party(DPP, 0.02), A),
       O(("Fiscales civiles y más contrainteligencia", "Civilian prosecutors and more counter-intelligence"), money(-0.05) + " " + stab(0.02) + " " + tidea("mdr_twnx_counterintel", 3650), "base = 40"),
       O(("Taparlo; es la guardia presidencial", "Hush it up; it is the presidential guard"), pp(19) + " " + UP + " " + stab(-0.02), "base = 5")], pic=ARR)
    E(29, ("Alguien nombró la presa", "Somebody Named the Dam"),
      ("Cuatrocientos millones de personas viven aguas abajo. Un general retirado contesta en la televisión que si tocan la presa, Taiwán no será recuperada sino borrada. El conductor pasa a la publicidad.",
       "Four hundred million people live downstream. A retired general replies on television that if the dam is touched, Taiwan will not be recovered but erased. The presenter goes to the adverts."),
      [O(("Doscientos misiles más en Fujian", "Two hundred more missiles in Fujian"), "army_experience = 17 " + op("TAI", N25) + " " + here("mdr_twnx_mobilised_strait", 730), "base = 60"),
       O(("Usarlo en Naciones Unidas", "Use it at the United Nations"), pp(31) + " " + here("mdr_twnx_reproach", 1095), "base = 40")], pic=SOL)
    E(30, ("El recibo de Singapur", "The Singapore Receipt"),
      ("El intermediario jura que las transferencias llegaron a «personas influyentes del Pacífico». El banco dice que llegaron a un departamento en California. Un periódico publica los dos papeles, uno al lado del otro.",
       "The middleman swears the transfers reached «influential persons in the Pacific». The bank says they reached a flat in California. A newspaper prints the two papers side by side."),
      [O(("Renuncia el canciller", "The foreign minister resigns"), DOWN + " " + stab(0.02) + " " + pp(-19), "base = 65"),
       O(("Clasificar el expediente", "Classify the file"), UP + " " + stab(-0.05) + " " + pp(13), "base = 35")], pic=BAN)
    E(31, ("Otra vez el teléfono", "The Telephone Again"),
      ("El hospital está a medio hacer y el presidente es otro. El nuevo recibió una visita de Pekín el jueves y llama el viernes: antes de decidir, quiere saber si hay algo más.",
       "The hospital is half built and the president is somebody else. The new one had a visit from Beijing on Thursday and calls on Friday: before he decides, he would like to know whether there is anything more."),
      [O(("Hay algo más", "There is something more"), money(-0.11) + " " + op("HON", P15) + " " + tidea("mdr_twnx_auction", 1095), "base = 40"),
       O(("Quédese con el hospital", "Keep the hospital"), op("HON", N50) + " " + stab(-0.02) + " " + pp(17), "base = 60")], pic=LET, comment="Real: Honduras asked for 2.5 billion dollars in March 2023 and then switched to Beijing.")
    E(32, ("El obispo y la bandera", "The Bishop and the Flag"),
      ("Roma avisa con delicadeza que el acuerdo con Pekín es «pastoral, no político». En Taipéi hay trescientos mil católicos, muchos de ellos cuidadoras filipinas, y un encargado de negocios que ya preparó las cajas.",
       "Rome lets it be known, delicately, that the agreement with Beijing is «pastoral, not political». Taipei has three hundred thousand Catholics, many of them Filipino carers, and a chargé d'affaires who already has his boxes packed."),
      [O(("Invitar al Papa y no esperar respuesta", "Invite the Pope and expect no answer"), pp(17) + " " + stab(0.02), "base = 70"),
       O(("Ofrecerse como puente con los obispos clandestinos", "Offer to be a bridge to the underground bishops"), pp(-11) + " " + op("CHI", N15) + " " + op("ITA", P15) + " " + stab(0.03), "base = 30")], pic=LET)
    E(33, ("Los peces de Ha Tinh", "The Fish of Ha Tinh"),
      ("Una acería taiwanesa mató doscientos kilómetros de costa vietnamita y pagó quinientos millones de dólares al gobierno, no a los pescadores. Casi ocho mil de ellos demandan ahora en Taipéi.",
       "A Taiwanese steel mill killed two hundred kilometres of Vietnamese coast and paid five hundred million dollars to the government, not to the fishermen. Nearly eight thousand of them are now suing in Taipei."),
      [O(("Que el tribunal acepte el caso", "Let the court take the case"), op("VIE", N15) + " " + stab(0.02) + " " + money(-0.05) + " " + DOWN, "base = 45"),
       O(("No hay jurisdicción", "There is no jurisdiction"), op("VIE", P15) + " " + pp(13) + " " + UP, "base = 55")], pic=COU, comment="Real: Formosa Ha Tinh spill of April 2016; suit filed in Taipei in June 2019.")
    E(34, ("Lituania desaparece de la aduana", "Lithuania Vanishes from Customs"),
      ("El sistema informático chino ya no encuentra el país de origen «Lituania». Tampoco los láseres, la turba ni las piezas alemanas que llevan un tornillo de Kaunas. En Vilna, medio gobierno propone cambiar una palabra de la placa.",
       "The Chinese computer system can no longer find the country of origin «Lithuania». Nor the lasers, the peat, or the German parts with a screw from Kaunas in them. In Vilnius half the cabinet suggests changing one word on the plaque."),
      [O(("La placa se queda", "The plaque stays"), op("CHI", N50) + " " + op("TAI", P50) + " " + money(-0.03) + " " + ws(0.02), A),
       O(("«Oficina de los taiwaneses», en plural", "«Office of the Taiwanese People», in the plural"), op("CHI", P15) + " " + op("TAI", N15) + " " + pp(-13), B)], pic=LET, comment="Real: December 2021.")
    E(35, ("Quince mil páginas iguales", "Fifteen Thousand Identical Pages"),
      ("El jurado de Oakland lo entiende enseguida: hasta las erratas coinciden. SMIC ofrece doscientos millones de dólares y un 10% de sus acciones. El fundador renuncia tres días después.",
       "The Oakland jury grasps it at once: even the misprints match. SMIC offers two hundred million dollars and 10% of its shares. Its founder resigns three days later."),
      [O(("Aceptar el dinero y las acciones", "Take the money and the shares"), money(0.17) + " " + op("CHI", P15) + " " + pp(11), A),
       O(("Pedir que no vuelvan a fabricar con eso", "Demand that they never manufacture with it again"), tidea("mdr_twnx_recipe", 3650) + " " + op("CHI", N25), B)], pic=COU, comment="Real: settlements in January 2005 and November 2009.")
    E(36, ("Phoenix se queda sin fábrica", "Phoenix Is Left without a Factory"),
      ("El cartel de «Bienvenidos, ingenieros» ya estaba impreso. En el Pentágono preguntan, otra vez, de dónde salen los chips del F-35 y la respuesta sigue siendo una isla a ciento treinta kilómetros de China.",
       "The «Welcome, engineers» sign had already been printed. At the Pentagon they ask, again, where the F-35's chips come from, and the answer is still an island eighty miles from China."),
      [O(("Entonces, aranceles a los chips", "Then, tariffs on chips"), op("TAI", N25) + " " + here("mdr_twn_us_tariffs", 900), "base = 50"),
       O(("Pagarle a Intel y a Samsung", "Pay Intel and Samsung instead"), money(-0.23) + " add_tech_bonus = { name = mdr_twnx_intel bonus = 0.23 uses = 1 category = CAT_microchips }", "base = 50")], pic="GFX_generic_factory")
    E(37, ("Empleados de un explosivo", "Employees of an Explosive"),
      ("Trescientos ingenieros piden el traslado a Kumamoto o a Dresde en una sola semana. El sindicato, que nunca había existido, se funda en el estacionamiento.",
       "Three hundred engineers ask for a transfer to Kumamoto or Dresden in a single week. The trade union, which had never existed, is founded in the car park."),
      [O(("Desmentirlo todo", "Deny everything"), stab(0.03) + " " + ws(-0.03) + " " + pp(-11), "base = 55"),
       O(("Publicar el plan de evacuación de familias", "Publish the evacuation plan for the families"), stab(-0.02) + " " + ws(0.05) + " " + tidea("mdr_twnx_engineers_leave", 730) + " " + op("USA", P15), "base = 45")], pic=PRO)
    E(38, ("Hsinchu vende a los dos lados", "Hsinchu Sells to Both Sides"),
      ("Los chips de Huawei se graban con máquinas de California. El Departamento de Comercio tiene una norma de una página que lo prohíbe y otra, de cuarenta, con las excepciones.",
       "Huawei's chips are etched on machines from California. The Commerce Department has a one-page rule that forbids it and another, of forty pages, with the exceptions."),
      [O(("Cortar las máquinas", "Cut off the machines"), "mdr_te_start = yes " + op("TAI", N25), "base = 45", trig="country_exists = TAI TAI = { NOT = { has_country_flag = mdr_te_active } }"),
       O(("Una licencia por cada oblea", "A licence for every wafer"), here("mdr_twnx_licences", 1095) + " " + op("TAI", N15), "base = 40"),
       O(("Mirar la página de las excepciones", "Turn to the page with the exceptions"), op("TAI", P15) + " " + stab(-0.02), "base = 15")], pic=LET)
    E(39, ("Cristales a precio fijo", "Fixed-Price Crystals"),
      ("Durante cinco años, gerentes de las fábricas de pantallas se reunieron una vez por mes en hoteles de Taipéi para acordar precios. Uno tomaba notas. El FBI tiene las notas; California, a los gerentes.",
       "For five years, managers of the screen makers met once a month in Taipei hotels to agree on prices. One of them took notes. The FBI has the notes; California has the managers."),
      [O(("Pagar la multa y traerlos cuando salgan", "Pay the fine and bring them home afterwards"), money(-0.13) + " " + DOWN + " " + op("USA", P15), "base = 65"),
       O(("Quejarse de que Samsung confesó primero", "Complain that Samsung confessed first"), op("KOR", N25) + " " + money(-0.09) + " " + ws(0.02) + " " + pp(11), "base = 35")], pic=COU, comment="Real: crystal meetings 2001-2006; guilty pleas from 2008, AUO convicted in 2012.")
    E(40, ("Referendo sobre el cerdo", "A Referendum on Pork"),
      ("La pregunta es si se prohíbe otra vez. En la misma boleta van un arrecife, una central nuclear y la fecha de los propios referendos. La mitad del país la llena como quien contesta un examen ajeno.",
       "The question is whether to ban it again. The same ballot carries a reef, a nuclear plant and the date of referendums themselves. Half the country fills it in as if sitting somebody else's exam."),
      [O(("Hacer campaña por el «no»", "Campaign for the «no»"), "random_list = { 73 = { " + stab(0.03) + " " + party(DPP, 0.04) + " " + op("USA", P15) + " } 27 = { " + stab(-0.03) + " " + party(KMT, 0.05) + " " + op("USA", N25) + " } }", "base = 85",
         tt=("Lo más probable es que la prohibición no salga.", "Most likely the ban does not pass.")),
       O(("Etiquetar cada costilla y no opinar", "Label every rib and take no side"), stab(0.02) + " " + money(-0.03) + " " + pp(-7), "base = 15")], pic=ELE, comment="Real: 18 December 2021.")
    E(41, ("Tres sellos y ningún vuelo", "Three Stamps and No Flight"),
      ("Setecientas mil personas tienen el certificado completo y no pueden ir a ver a sus hijos a Vancouver. Una azafata propone vacunarse otra vez, en Guam, que tiene paquete con hotel.",
       "Seven hundred thousand people hold a full certificate and cannot visit their children in Vancouver. A stewardess suggests getting vaccinated again, in Guam, where there is a package with hotel."),
      [O(("Comprar la otra para quien viaje", "Buy the other one for travellers"), money(-0.05) + " " + stab(0.03), "base = 65"),
       O(("Pelear el reconocimiento país por país", "Fight for recognition country by country"), pp(-19) + " " + op("NZL", P15) + " " + op("PAR", P15) + " add_tech_bonus = { name = mdr_twnx_medigen bonus = 0.17 uses = 1 category = CAT_genetics }", "base = 35")], pic=LET)
    E(42, ("Lungmen después de Fukushima", "Lungmen after Fukushima"),
      ("Los dos reactores funcionan bien. El modelo es primo de los japoneses, hay una falla a dos kilómetros y seis millones de personas dentro del círculo. En la playa volvieron las banderas amarillas, esta vez con cochecitos.",
       "Both reactors work well. The design is a cousin of the Japanese ones, there is a fault two kilometres away and six million people inside the circle. The yellow flags are back on the beach, this time with pushchairs."),
      [O(("Apagarlos", "Switch them off"), "clr_country_flag = mdr_twn_lungmen_runs " + stab(0.05) + " " + money(-0.17) + " " + tidea("mdr_twn_blackouts", 700), "base = 45"),
       O(("Más muros, más agua y seguir", "Higher walls, more water, and carry on"), money(-0.09) + " " + stab(-0.05) + " " + party(DPP, 0.04), "base = 55")], pic="GFX_powerplant")
    E(43, ("Pez volador", "Flying Fish"),
      ("El permiso del depósito venció y los tao bloquean el muelle en canoa, con cascos de fibra de coco. Un anciano explica que hay tres clases de pescado: el que comen los hombres, el que comen las mujeres y el que ya no come nadie.",
       "The dump's permit has run out and the Tao block the pier in canoes, wearing coconut-fibre helmets. An old man explains that there are three kinds of fish: the kind men eat, the kind women eat, and the kind nobody eats any more."),
      [O(("Pagar una compensación y pedir paciencia", "Pay compensation and ask for patience"), money(-0.05) + " " + pp(7) + " " + tidea("mdr_twnx_barrels", 3650), A),
       O(("Llevarse los barriles", "Take the barrels away"), money(-0.13) + " " + stab(0.05) + " " + pp(-23) + " " + party(DPP, 0.02), B)], pic=PRO, comment="Real: lease expired in 2002; the barrels are still there.")
    E(44, ("El arrecife de siete mil años", "The Reef Seven Thousand Years Old"),
      ("La terminal de gas de Datan cae justo encima de un arrecife de algas que crece un centímetro cada diez años. Ecologistas y ecologistas se enfrentan: unos por las algas, otros por cerrar el carbón.",
       "The Datan gas terminal sits right on top of an algal reef that grows a centimetre every ten years. Environmentalists face environmentalists: some for the algae, some for closing the coal plants."),
      [O(("Correr la terminal un kilómetro mar adentro", "Move the terminal a kilometre out to sea"), money(-0.09) + " " + stab(0.03), "base = 60"),
       O(("El gas primero", "Gas first"), money(0.03) + " " + stab(-0.03) + " " + party(DPP, -0.02), "base = 20"),
       O(("El arrecife primero", "The reef first"), stab(0.02) + " " + tidea("mdr_twn_blackouts", 500), "base = 20")], pic=PRO, comment="Real: moved out in May 2021; referendum in December.")
    E(45, ("El año que iba a gobernar otro", "The Year Somebody Else Was to Govern"),
      ("El fondo de los militares se quedó sin dinero antes de lo previsto. Los nietos a los que se les dejó la cuenta tienen veintidós años, ganan mil dólares y saben usar un megáfono.",
       "The soldiers' fund ran dry earlier than expected. The grandchildren who were left the bill are twenty-two, earn a thousand dollars and know how to use a megaphone."),
      [O(("Recortar ahora, el doble", "Cut now, twice as much"), stab(-0.07) + " " + money(0.13) + " " + party(KMT, -0.05), "base = 45"),
       O(("Subir el IVA", "Raise the sales tax"), stab(-0.04) + " " + money(0.09) + " " + pp(-17), "base = 35"),
       O(("Imprimir una carta de disculpas y dinero", "Print a letter of apology, and money"), stab(0.02) + " " + tidea("mdr_twnx_pension_hole", 1825), "base = 20")], pic=BAN)
    E(46, ("Una firma conocida", "A Familiar Signature"),
      ("Entre los nombres aparece un diputado del propio partido de gobierno, un poeta que está en los manuales y el confesor de media oposición. El diputado renuncia. El poeta contesta que lo obligaron. El confesor no contesta.",
       "Among the names are a legislator of the ruling party itself, a poet who is in the schoolbooks and the confessor of half the opposition. The legislator resigns. The poet replies that he was forced. The confessor does not reply."),
      [O(("Publicar también quién los obligó", "Publish who forced them, too"), stab(0.03) + " " + DOWN + " " + party(KMT, -0.04) + " " + party(DPP, -0.02), "base = 55"),
       O(("Frenar aquí", "Stop here"), stab(-0.02) + " " + pp(17), "base = 45")], pic=LET, comment="A legislator did admit in October 2021 to having informed as a student.")
    E(47, ("Un expediente «permanentemente secreto»", "A «Permanently Secret» File"),
      ("La Oficina de Seguridad encontró una carpeta sobre los Lin que en 2009 dijo no tener. En la tapa hay una fecha, un sello y la firma del funcionario que la destruyó, según consta en la tapa.",
       "The Security Bureau has found a folder on the Lins that in 2009 it said it did not have. The cover bears a date, a stamp and the signature of the official who, according to the cover, destroyed it."),
      [O(("Desclasificarla entera", "Declassify all of it"), stab(0.03) + " " + pp(-19) + " " + party(KMT, -0.03) + " " + DOWN, "base = 60"),
       O(("Entregarla solo a la familia", "Hand it over to the family only"), pp(7) + " " + stab(0.01), "base = 40")], pic=COU)
    E(48, ("Un año de bodas", "A Year of Weddings"),
      ("Cuatro mil parejas y ningún terremoto, aunque hubo tres terremotos. La suegra de Yunlin que marchó en contra manda fotos del banquete: doce platos, dos novios y el alcalde bailando.",
       "Four thousand couples and no earthquake, although there were three earthquakes. The mother-in-law from Yunlin who marched against it sends pictures of the banquet: twelve courses, two grooms and the mayor dancing."),
      [O(("Reconocer también a los cónyuges extranjeros", "Recognise foreign spouses as well"), stab(0.03) + " " + pp(11) + " " + op("USA", P15), "base = 65"),
       O(("Dejarlo así y bajar la voz", "Leave it there and lower the volume"), stab(0.02) + " " + party(DPP, 0.03), "base = 35")], pic=NEG)
    E(49, ("La diosa y sus financistas", "The Goddess and Her Financiers"),
      ("La peregrinación volvió con incienso, fotos con funcionarios de Fujian y una propuesta: un parque temático de Mazu, financiado desde allá, con hotel. Los fieles caminan trescientos kilómetros; los fondos, bastante más.",
       "The pilgrimage came back with incense, photographs with Fujian officials and a proposal: a Mazu theme park, financed from over there, with a hotel. The faithful walk three hundred kilometres; the funds, a good deal further."),
      [O(("Que los templos publiquen sus cuentas", "Make the temples publish their accounts"), DOWN + " " + stab(-0.03) + " " + party(KMT, -0.02), "base = 45"),
       O(("Con los dioses no se discute", "One does not argue with the gods"), stab(0.03) + " " + money(0.03) + " " + tidea("mdr_twnx_temple_money", 1825), "base = 55")], pic=NEG)

    I("mdr_twnx_nervous_market", "depression", {"productivity_growth_modifier": -0.005, "stability_factor": -0.02}, "La bolsa nerviosa", "A Nervous Market", "Nadie sabe qué quiso decir el silencio.", "Nobody knows what the silence meant.")
    I("mdr_twnx_two_bullets", "generic_political_pressure", {"stability_factor": -0.02, "political_power_gain": -0.03}, "Dos balas sin dueño", "Two Bullets without an Owner", "La mitad del país cree que el presidente se disparó solo.", "Half the country believes the president shot himself.")
    I("mdr_twnx_services", "generic_trade", {"trade_opinion_factor": 0.05, "stability_factor": -0.02, "productivity_growth_modifier": 0.003}, "Pacto de servicios en vigor", "Services Pact in Force", "Sesenta y cuatro sectores abiertos.", "Sixty-four sectors open.")
    I("mdr_twnx_mobilised_strait", "cold_war", {"war_support_factor": 0.05, "trade_opinion_factor": -0.05, "stability_factor": -0.03}, "El Estrecho movilizado", "The Strait Mobilised", "Los pescadores de Penghu vuelven con la red vacía y un número de casco anotado.", "The Penghu fishermen come home with empty nets and a hull number written down.")
    I("mdr_twnx_ship_insurance", "economy_housing", {"convoy_escort_efficiency": 0.07, "consumer_goods_factor": 0.01, "stability_factor": 0.01}, "Seguro estatal de guerra", "State War Insurance", "El Tesoro cubre lo que Londres no quiere cubrir.", "The Treasury covers what London will not.")
    I("mdr_twnx_blockade", "generic_diplomatic_pressure", {"trade_opinion_factor": -0.17, "consumer_goods_factor": 0.05, "energy_gain_multiplier": -0.07, "production_factory_max_efficiency_factor": -0.07, "stability_factor": -0.05}, "El Estrecho cerrado", "The Strait Closed", "Once días de gas y contando.", "Eleven days of gas, and counting.")
    I("mdr_twnx_american_arms", "cold_war", {"army_attack_factor": 0.03, "army_defence_factor": 0.05}, "Contenedores de Indo-Pacífico", "Containers from the Indo-Pacific", "Llegan antes que las facturas.", "They arrive before the invoices.")
    I("mdr_twnx_new_falcons", "air_research", {"air_attack_factor": 0.07, "experience_gain_air_factor": 0.03}, "Sesenta y seis Falcon nuevos", "Sixty-Six New Falcons", "Pedidos en 2006.", "Ordered in 2006.")
    I("mdr_twnx_old_falcons", "air_research", {"air_attack_factor": 0.03, "experience_gain_air_factor": 0.02}, "Falcon con radar nuevo", "Falcons with a New Radar", "El mismo avión, con lentes.", "The same aircraft, with glasses on.")
    I("mdr_twnx_courts_martial", "DEN_courtly", {"army_org_factor": 0.03, "stability_factor": -0.02}, "Tribunales militares", "Military Courts", "Vuelven los jueces de uniforme, solo para espías.", "The judges in uniform return, for spies only.")
    I("mdr_twnx_counterintel", "generic_research", {"army_org_factor": 0.01, "stability_factor": 0.01, "research_speed_factor": 0.01}, "Contrainteligencia civil", "Civilian Counter-Intelligence", "Fiscales que leen mandarín continental en abreviaturas.", "Prosecutors who can read mainland abbreviations.")
    I("mdr_twnx_reproach", "generic_diplomatic_pressure", {"trade_opinion_factor": -0.05, "political_power_gain": -0.03}, "«Amenazan a civiles»", "«They Threaten Civilians»", "La frase del diputado, traducida a seis idiomas oficiales.", "The legislator's sentence, translated into six official languages.")
    I("mdr_twnx_auction", "generic_diplomatic_pressure", {"consumer_goods_factor": 0.02, "political_power_gain": 0.02}, "La subasta sigue", "The Auction Goes On", "Cada aliado sabe cuánto cobró el anterior.", "Each ally knows what the last one was paid.")
    I("mdr_twnx_recipe", "research_bonus", {"research_speed_factor": 0.03, "trade_opinion_factor": -0.02}, "La receta bajo llave", "The Recipe under Lock and Key", "Sin teléfonos con cámara en ninguna planta.", "No camera phones in any plant.")
    I("mdr_twnx_engineers_leave", "generic_research", {"research_speed_factor": -0.05, "production_factory_efficiency_gain_factor": -0.02}, "Ingenieros en Kumamoto", "Engineers in Kumamoto", "Se fueron con la familia y el gato.", "They left with the family and the cat.")
    I("mdr_twnx_licences", "generic_trade", {"trade_opinion_factor": -0.04, "productivity_growth_modifier": -0.004}, "Una licencia por oblea", "One Licence per Wafer", "El formulario tiene cuarenta páginas.", "The form has forty pages.")
    I("mdr_twnx_barrels", "antinuclear", {"stability_factor": -0.01, "consumer_goods_factor": 0.005}, "Cien mil barriles prestados", "A Hundred Thousand Barrels on Loan", "El alquiler se paga cada tres años.", "The rent is paid every three years.")
    I("mdr_twnx_pension_hole", "depression", {"productivity_growth_modifier": -0.005, "consumer_goods_factor": 0.02}, "El agujero de las pensiones", "The Pension Hole", "Se tapa con billetes nuevos.", "Filled with fresh banknotes.")
    I("mdr_twnx_temple_money", "national_unity", {"stability_factor": 0.02, "corruption_cost_factor": 0.04}, "Dinero del templo", "Temple Money", "Las alcancías no tienen contador.", "The offering boxes have no accountant.")
    # Retaking the mainland (common/scripted_effects/mdr_taiwan.txt)
    E(60, ("La flota cruzó el Estrecho", "The Fleet Has Crossed the Strait"),
      ("Taipéi avisó con seis horas, y por cortesía. Fujian izó otra bandera sin disparar. El Pentágono tiene tres planes para defender la isla y ninguno para acompañarla a la otra orilla.",
       "Taipei gave six hours' notice, as a courtesy. Fujian raised another flag without a shot. The Pentagon has three plans for defending the island and none for escorting it to the other shore."),
      [O(("Armas y dinero, sin soldados", "Arms and money, no soldiers"), "if = { limit = { country_exists = TAI } TAI = { add_equipment_to_stockpile = { type = infantry_weapons_type amount = 5300 producer = USA } set_temp_variable = { treasury_change = 13.7 } modify_treasury_effect = yes } } " + op("TAI", P25) + " " + op("CHI", N50), "base = 55"),
       O(("Entrar en la guerra", "Join the war"), "hidden_effect = { set_country_flag = { flag = mdr_ult_hit days = 365 value = 1 } } declare_war_on = { target = CHI type = annex_everything } " + ws(0.05) + " " + op("TAI", P50), "base = 4", trig="NOT = { has_war_with = CHI } country_exists = TAI"),
       O(("Pedir un alto el fuego y no mandar nada", "Call for a ceasefire and send nothing"), op("TAI", N50) + " " + pp(-23), "base = 41")], pic=NEG)
    E(61, ("Desembarco en Fujian", "Landing in Fujian"),
      ("El parte de la mañana dice que la provincia se pasó entera a los de enfrente. El de la tarde dice que nunca hubo parte de la mañana.",
       "The morning report says the whole province has gone over to the other side. The afternoon one says there never was a morning report."),
      [O(("Movilización general", "General mobilisation"), ws(0.09) + " add_manpower = 190000 " + pp(-37), "base = 70"),
       O(("Que nada de esto salga en la televisión", "None of this goes on television"), pp(31) + " " + stab(-0.05), "base = 30")], pic=SOL)
    E(62, ("Pekín se rinde", "Beijing Surrenders"),
      ("Setenta y tantos años después, un teniente de Kaohsiung iza la bandera en un edificio que solo conocía por los libros de su abuelo. Falta todo lo demás: gobernarlo.",
       "Seventy-odd years later, a lieutenant from Kaohsiung raises the flag on a building he knew only from his grandfather's books. Everything else remains: governing it."),
      [O(("A Nanjing", "To Nanjing"), ws(0.07) + " " + stab(0.05) + " " + pp(75), ONE)], pic=SOL)
    E(63, ("Octavillas en Chengdu", "Leaflets in Chengdu"),
      ("Empezó con una fábrica sin sueldos y una radio que emite desde el mar. A la semana hay tres ciudades con las persianas bajas.",
       "It began with a factory that stopped paying wages and a radio broadcasting from the sea. A week later three cities have their shutters down."),
      [O(("Cortar internet y mandar a la policía armada", "Cut the internet and send in the armed police"), pp(-41) + " " + stab(-0.02), ONE)], pic=PRO)
    # Back to the old regime (focuses mdr_twn_K1 and K2)
    FREE_AGAIN = ("clr_country_flag = mdr_twn_martial remove_ideas = mdr_twn_martial_law set_temp_variable = { mdr_media_target = 1 } mdr_media_set_level = yes "
                  "set_temp_variable = { mdr_civil_target = 1 } mdr_assembly_set = yes set_temp_variable = { mdr_civil_target = 2 } mdr_surveillance_set = yes")
    E(64, ("La plaza se llena", "The Square Fills Up"),
      ("Estudiantes, jubilados que ya vivieron esto y una señora con la foto de su hermano. Acampan frente al Yuan y preguntan hasta cuándo dura.",
       "Students, pensioners who have lived through this before and a woman holding her brother's photograph. They camp outside the Yuan and ask how long it will last."),
      [O(("Desalojar con la policía militar", "Clear it with the military police"), stab(-0.09) + " " + ws(-0.05) + " " + here("mdr_twnx_crackdown", 730) + " " + op("USA", N15), "base = 60", trig="has_country_flag = mdr_twn_martial"),
       O(("Ceder y levantar la ley marcial", "Give way and lift martial law"), stab(0.07) + " " + pp(-97) + " " + FREE_AGAIN, "base = 40", trig="has_country_flag = mdr_twn_martial NOT = { has_country_flag = mdr_twn_one_party }"),
       O(("Dejarlos acampar", "Let them camp"), stab(-0.05) + " " + pp(-29), "base = 20")], pic=PRO)
    E(65, ("Washington relee la ley de 1979", "Washington Rereads the Law of 1979"),
      ("La ley habla del futuro pacífico de Taiwán y de los derechos humanos de sus habitantes. Dos senadores la leen en voz alta y piden frenar las entregas.",
       "The law speaks of Taiwan's peaceful future and the human rights of its people. Two senators read it out loud and ask for deliveries to stop."),
      [O(("Cortar las armas y la garantía", "Cut off the arms and the guarantee"), "diplomatic_relation = { country = TAI relation = guarantee active = no } " + here("mdr_twnx_arms_cutoff", 1825) + " " + op("TAI", N50), "base = 75", trig="country_exists = TAI"),
       O(("Protestar y seguir vendiendo en silencio", "Protest and keep selling quietly"), op("TAI", N25) + " " + pp(-19), "base = 25")], pic=LET)
    E(66, ("La noche de las urnas vacías", "The Night of the Empty Ballot Boxes"),
      ("Era el día en que se votaba. En Kaohsiung alguien saca las urnas a la vereda, y a las nueve hay cien mil personas alrededor. La orden llega sin firma.",
       "This was polling day. In Kaohsiung somebody carries the ballot boxes out to the pavement, and by nine a hundred thousand people stand around them. The order arrives unsigned."),
      [O(("Disparar", "Open fire"), stab(-0.13) + " " + pp(97) + " add_manpower = -1300 " + here("mdr_twnx_crackdown", 1095) + " " + op("USA", N50) + " " + op("JAP", N25), "base = 45"),
       O(("Negociar un calendario que nadie va a cumplir", "Negotiate a timetable nobody will keep"), stab(-0.05) + " " + pp(-73) + " " + money(-0.07), "base = 55")], pic=PRO)
    I("mdr_twnx_crackdown", "generic_diplomatic_pressure", {"stability_factor": -0.11, "consumer_goods_factor": 0.04, "trade_opinion_factor": -0.17, "research_speed_factor": -0.05}, "Represión abierta", "Open Repression", "Las universidades cerradas, los juicios a puertas cerradas y los contratos que se van a otra parte.", "Universities shut, trials behind closed doors and contracts going elsewhere.")
    I("mdr_twnx_arms_cutoff", "cold_war", {"army_org_factor": -0.05, "air_attack_factor": -0.09, "naval_damage_factor": -0.07, "production_factory_efficiency_gain_factor": -0.05}, "Sin repuestos estadounidenses", "No American Spares", "Los F-16 se turnan las piezas.", "The F-16s take turns using the parts.")
    m.write_events("mdr_taiwan_ramas_events")
    m.write_ideas("mdr_taiwan_ramas_ideas")
    m.write_loc("mdr_taiwan_ramas")
    m.check_sprites()
