"""Generic tree: later consequences of its focuses (called by make_generico.py). Writes events/mdr_generico_ramas_events.txt.

Every event comes months or years after a focus, and most answers leave another trace. Nothing here depends on a real country or date:
the same text has to work anywhere. The AI answers by what it is (votes, corruption, debt, stability), never at random only."""
from mdr_gen import O, Mod

LET, PRO, NEG, SOL, COU, BAN = "GFX_letter_event", "GFX_politics_protest", "GFX_politics_negotiations", "GFX_generic_soldiers", "GFX_court", "GFX_banking_crisis"
PRESS, FAC, MINE, OIL, HOSP, UNA = "GFX_news_press_conference", "GFX_generic_factory", "GFX_mining", "GFX_burning_oil_refinery", "GFX_hospital", "GFX_UN_gen_assembly"
SHIP, SILO, TALK, CYB, PLANE, CON = "GFX_cargo_ship", "GFX_generic_grain_silo", "GFX_politics_talks", "GFX_computer", "GFX_passenger_plane", "GFX_gen_construction"
CRIME, FOREST, MARKET, SCHOOL, UNC, RALLY = "GFX_crime_fighting", "GFX_country_event_amazon_rainforest_devastation", "GFX_marketplace", "GFX_generic_education_event_picture", "GFX_UN_emergency_meeting_event", "GFX_election_rally"


def ai(base, *mods):
    return f"base = {base} " + " ".join(f"modifier = {{ factor = {k} {t} }}" for k, t in mods)


def write(G):
    m = Mod("mdr_genx", "generico_eventos.py (run by make_generico.py)")
    globals().update({k: G[k] for k in "pp stab ws idea tidea rmidea upg exp corr_down corr_up growth money debt fac gov home sway opin near works build bonus law civil media unrest protest fire deposit "
                                      "VOTES NOVOTES LEFT WEST POOR MID RICH SHAKY FIRM BROKE CLEAN CROOKED INDEBTED".split()})
    j = " ".join
    E = m.ev

    # ---------------------------------------------------------------- internal security
    E(1, ("El detenido 4117", "Prisoner 4117"),
      ("Entró caminando a la comisaría a las nueve de la noche. A las tres de la mañana el parte dice «descompensación». El médico de guardia pide que lo dejen escribir otra cosa.",
       "He walked into the police station at nine in the evening. At three in the morning the report says «sudden illness». The duty doctor asks to be allowed to write something else."),
      [O(("Que el médico escriba lo que vio", "Let the doctor write what he saw"), j([corr_down(), stab(0.01), fac("the_military", -3), gov(-0.007), unrest(-6)]), ai(50, (2.3, VOTES), (0.3, NOVOTES))),
       O(("Descompensación", "Sudden illness"), j([pp(13), unrest(7), fire(2, 500)]), ai(50, (2.1, NOVOTES)))], pic=CRIME)
    E(2, ("Once minutos de video", "Eleven Minutes of Video"),
      ("Lo grabó un cadete con el teléfono y lo guardó año y medio. Dura once minutos. En el décimo se oye al comisario preguntar si alguien grabó.",
       "A cadet filmed it on his telephone and kept it for a year and a half. It lasts eleven minutes. In the tenth the chief can be heard asking whether anyone filmed it."),
      [O(("Juicio al comisario y a quien firmó", "Try the chief and whoever signed"), j([corr_down(), stab(-0.02), unrest(-11), gov(-0.017), upg("mano_dura", "barrio")]), ai(50, (2.5, VOTES))),
       O(("Juicio al cadete", "Try the cadet"), j([unrest(13), protest(11), opin("USA", "bad_15"), opin("GER", "bad_15"), civil("ngo", 3)]), ai(35, (2.5, NOVOTES), (0.2, WEST)))], pic=PRO)
    E(3, ("El coronel pide un ministerio", "The Colonel Asks for a Ministry"),
      ("Sus hombres llevan más de un año haciendo de policías. El coronel trae una carpeta con encuestas: a él lo quiere el 61%. Al ministro, el 19%. Deja la carpeta sobre la mesa y la gorra sobre la carpeta.",
       "His men have been acting as policemen for over a year. The colonel brings a folder of polls: 61% like him. The minister, 19%. He leaves the folder on the desk and his cap on the folder."),
      [O(("Darle el ministerio", "Give him the ministry"), j([fac("the_military", 13), stab(0.02), pp(-23), corr_up(), fire(50, 520)]), ai(40, (2.1, SHAKY), (1.7, NOVOTES))),
       O(("Una embajada con playa", "An embassy with a beach"), j([fac("the_military", -5), money(-0.02), stab(-0.01)]), ai(60)),
       O(("Los soldados, al cuartel", "Soldiers back to barracks"), j([rmidea("cuartel"), fac("the_military", -13), stab(-0.02), exp(7), pp(17)]), ai(40, (2.1, WEST), (0.3, SHAKY)))], pic=SOL)
    E(50, ("El ministro de uniforme", "The Minister in Uniform"),
      ("El ministro ya no trae carpetas. Trae una lista de gobernadores para reemplazar y un proyecto de ley de una sola página. En la antesala hay oficiales que nadie citó.",
       "The minister no longer brings folders. He brings a list of governors to replace and a one-page bill. In the anteroom there are officers nobody sent for."),
      [O(("Pedirle la renuncia por la mañana, con testigos", "Ask for his resignation in the morning, before witnesses"), j([pp(-37), fac("the_military", -11), stab(0.03), ws(-0.02), rmidea("cuartel")]), ai(60, (2.1, VOTES))),
       O(("Firmar la página", "Sign the page"), j([civil("assembly", 4), unrest(17), stab(0.05), gov(-0.03), fac("the_military", 11), opin("USA", "bad_30")]), ai(25, (2.3, NOVOTES), (0.1, WEST)))], pic="GFX_army_coup_event")
    E(4, ("Pabellón 3", "Block 3"),
      ("Colchones ardiendo, nueve guardias en la azotea y una sábana que dice «agua». Adentro hay mil cien personas en un edificio para cuatrocientas.",
       "Burning mattresses, nine guards on the roof and a sheet that says «water». Inside there are eleven hundred people in a building for four hundred."),
      [O(("Negociar: agua, jueces y visitas", "Negotiate: water, judges and visits"), j([money(-0.07), unrest(-5), stab(-0.01), rmidea("carceles")]), ai(55, (2.1, VOTES))),
       O(("Entrar", "Go in"), j([exp(5), unrest(9), stab(-0.03), opin("GER", "bad_15"), pp(7)]), ai(45, (1.9, NOVOTES)))], pic="GFX_report_event_Arrest")
    E(5, ("El de la bicicleta", "The One with the Bicycle"),
      ("Lo soltaron con tobillera por robar una bicicleta. Esta vez robó un auto con un chico en el asiento de atrás. El chico está bien. El programa, no.",
       "He was released with an ankle tag for stealing a bicycle. This time he stole a car with a child in the back seat. The child is fine. The programme is not."),
      [O(("Defender el programa con las cifras", "Defend the programme with the figures"), j([gov(-0.019), stab(0.02), pp(-9), unrest(-3)]), ai(50, (1.7, FIRM))),
       O(("Suspenderlo esta noche", "Suspend it tonight"), j([gov(0.013), idea("carceles"), unrest(4), pp(5)]), ai(50, (1.9, SHAKY)))], pic=PRESS)
    E(6, ("Fin de semana de setenta muertos", "A Weekend of Seventy Dead"),
      ("Uno de los tres jefes quería una ruta más. La tregua que nadie firmó deja de cumplirse un viernes a las siete. El obispo no atiende.",
       "One of the three leaders wanted one more route. The truce nobody signed stops being kept on a Friday at seven. The bishop does not answer."),
      [O(("Estado de excepción", "State of exception"), j([rmidea("tregua"), civil("assembly", 3), stab(-0.01), unrest(8), protest(-7), pp(-11), "increase_policing_budget = yes"]), ai(50, (2.1, NOVOTES))),
       O(("Volver a la casa sin número", "Back to the house without a number"), j([money(-0.11), corr_up(), gov(-0.021)]), ai(35, (2.3, CROOKED))),
       O(("Seguir el dinero, tarde", "Follow the money, late"), j([rmidea("tregua"), corr_down(), stab(-0.04), fac("oligarchs", -7)]), ai(35, (2.1, CLEAN)))], pic="GFX_handgun")

    # ---------------------------------------------------------------- health and society
    E(7, ("La factura", "The Invoice"),
      ("Una maestra se quebró la cadera y perdió la casa. La clínica explica que la casa cubrió el 80%. El periódico publica las dos radiografías: la de la cadera y la de la cuenta.",
       "A schoolteacher broke her hip and lost her house. The clinic explains that the house covered 80%. The newspaper prints both X-rays: the hip's and the bill's."),
      [O(("Poner un tope a lo que se cobra", "Cap what may be charged"), j([stab(0.02), fac("international_bankers", -5), money(-0.09), "increase_healthcare_budget = yes"]), ai(50, (1.9, VOTES), (0.5, BROKE))),
       O(("Un seguro para el próximo", "Insurance for the next one"), j([upg("sal_privada", "sal_seguro"), money(-0.05), gov(0.011)]), ai(50, (2.1, MID))),
       O(("Es un caso aislado", "An isolated case"), j([unrest(7), gov(-0.017), pp(9)]), ai(25, (1.9, NOVOTES)))], pic=HOSP)
    E(8, ("Sesenta y dos dólares", "Sixty-Two Dollars"),
      ("El laboratorio demanda por la patente rota y pide, además, que se retiren las preferencias arancelarias. En la sala, su abogado se toma una de las nuestras para el dolor de cabeza.",
       "The laboratory sues over the broken patent and also asks for our tariff preferences to be withdrawn. In the courtroom its lawyer takes one of ours for his headache."),
      [O(("Pelear hasta la última instancia", "Fight to the last court"), j([money(-0.07), opin("USA", "bad_15"), stab(0.02), gov(0.015), opin("RAJ", "good_15"), opin("BRA", "good_15")]), ai(55, (1.9, POOR))),
       O(("Arreglar por una regalía chica", "Settle for a small royalty"), j([money(-0.11), opin("USA", "good_15"), opin("SWI", "good_15")]), ai(45, (1.7, MID))),
       O(("Retirar el decreto", "Withdraw the decree"), j([rmidea("genericos"), opin("USA", "good_30"), gov(-0.021), unrest(5)]), ai(15))], pic=COU)
    E(9, ("Se vende", "For Sale"),
      ("Hay un cartel por cuadra. Las casas valen menos que las hipotecas y el banco que regalaba tostadoras cierra dos sucursales por día. En la puerta de una hay una fila que empezó anoche.",
       "There is one sign per street. The houses are worth less than the mortgages, and the bank that gave away toasters is closing two branches a day. At the door of one there is a queue that formed last night."),
      [O(("Salvar al banco", "Save the bank"), j([debt(3.1), rmidea("hipotecas"), fac("international_bankers", 13), unrest(9), gov(-0.027)]), ai(50, (1.9, WEST), (0.4, INDEBTED))),
       O(("Salvar a los deudores", "Save the borrowers"), j([debt(2.3), rmidea("hipotecas"), idea("titulos"), fac("international_bankers", -11), gov(0.013), "decrease_economic_growth = yes"]), ai(40, (2.3, LEFT))),
       O(("Que caiga lo que tenga que caer", "Let fall what must fall"), j([rmidea("hipotecas"), "decrease_economic_growth = yes", "decrease_economic_growth = yes", stab(-0.03), pp(11)]), ai(20, (2.1, INDEBTED)))], pic=BAN)
    E(10, ("Mañana no sale el tren", "No Train Tomorrow"),
      ("Paro general por la ley de despido. Paran los trenes, los hospitales, el puerto y, por solidaridad, el equipo que jugaba la final.",
       "A general strike over the dismissal law. Trains stop, and hospitals, and the port, and, out of solidarity, the team that was to play the final."),
      [O(("Indemnización y se vota de nuevo", "Severance pay and a new vote"), j([rmidea("despido"), fac("labour_unions", 13), fac("small_medium_business_owners", -7), protest(-11), pp(-17)]), ai(50, (1.9, SHAKY), (1.7, LEFT))),
       O(("Aguantar una semana más que ellos", "Last a week longer than they do"), j([money(-0.17), protest(9), fac("labour_unions", -7), stab(-0.02), pp(13)]), ai(45, (2.1, FIRM))),
       O(("Declarar ilegal el paro", "Declare the strike illegal"), j([civil("union", 3), unrest(15), protest(-9), opin("FRA", "bad_15")]), ai(20, (2.7, NOVOTES), (0.1, WEST)))], pic="GFX_generic_labor_crowd")

    # ---------------------------------------------------------------- mining. 11 is the drill: what comes up is luck.
    uran = build("mdr_uranium_mine", "", 1, "mdr_uranium_grant_tech = yes")
    E(11, None, None, hidden=True, imm=f"""random_list = {{
        41 = {{ country_event = {{ id = mdr_genx.51 }} }}
        23 = {{ modifier = {{ factor = 0 NOT = {{ {deposit('oil', 'iron', 'aluminium', 'tungsten')} }} }} country_event = {{ id = mdr_genx.52 }} }}
        17 = {{ {uran} country_event = {{ id = mdr_genx.53 }} }}
        19 = {{ country_event = {{ id = mdr_genx.54 }} }} }}""", comment="The drill (focus mdr_gen_M10): nothing, more of the same, uranium or water.")
    E(51, ("Nada", "Nothing"),
      ("Mil doscientos metros de roca gris en cajitas numeradas. El geólogo las ordena con cariño. En el metro 804 hay un caracol de hace cien millones de años.",
       "Twelve hundred metres of grey rock in numbered little boxes. The geologist arranges them fondly. At metre 804 there is a snail from a hundred million years ago."),
      [O(("Otro pozo, trescientos metros al este", "Another hole, three hundred metres east"), j([money(-0.07), fire(11, 130)]), ai(45, (0.3, BROKE))),
       O(("El caracol, al museo", "The snail to the museum"), j([bonus("CAT_excavation", 0.17).replace("@ID@", "mdr_gen_M10"), pp(5), stab(0.01)]), ai(55))], pic=MINE)
    E(52, ("La veta sigue", "The Seam Goes On"),
      ("Lo que creíamos el final del yacimiento era una falla. Del otro lado continúa, más ancho. El capataz jubilado dice que lo avisó en 1981.",
       "What we took for the end of the deposit was a fault. On the other side it goes on, and wider. The retired foreman says he warned us in 1981."),
      [O(("Abrirla", "Open it"), j([money(-0.09), f"if = {{ limit = {{ {deposit('oil')} }} {build('mdr_oil_well', 'mdr_oil_deposit > 0')} }}",
                                   f"else_if = {{ limit = {{ {deposit('iron')} }} {build('mdr_iron_mine', 'mdr_iron_deposit > 0')} }}",
                                   f"else_if = {{ limit = {{ {deposit('aluminium')} }} {build('mdr_aluminium_mine', 'mdr_aluminium_deposit > 0')} }}",
                                   f"else = {{ {build('mdr_tungsten_mine', 'mdr_tungsten_deposit > 0')} }}"]), ai(80)),
       O(("Venderla cerrada", "Sell it unopened"), j([money(0.27), sway("CAN", 1.7), fac("industrial_conglomerates", 3)]), ai(20, (3.1, BROKE)))], pic=MINE)
    E(53, ("El contador hace ruido", "The Counter Clicks"),
      ("En el metro 611 el aparato empieza a sonar. El operario pregunta si es malo. El geólogo pregunta si alguien más lo escuchó.",
       "At metre 611 the device starts to click. The workman asks whether that is bad. The geologist asks whether anyone else heard it."),
      [O(("Avisar a Viena", "Tell Vienna"), j([pp(13), opin("USA", "good_15"), opin("FRA", "good_15"), stab(0.01)]), ai(75)),
       O(("Avisar al Ministerio de Defensa", "Tell the Ministry of Defence"), j([ws(0.02), opin("USA", "bad_15"), fac("the_military", 7), bonus("CAT_nuclear_reactors", 0.17).replace("@ID@", "mdr_gen_M10")]), ai(25, (2.3, NOVOTES), (0.2, WEST)))], pic="GFX_nuclear_test", comment="The mine is already placed by event 11.")
    E(54, ("Agua", "Water"),
      ("No era metal. Es agua de la última glaciación, fría y limpia, debajo del distrito más seco del país. Los cuatro geólogos se sacan una foto bebiendo.",
       "It was not metal. It is water from the last ice age, cold and clean, under the driest district in the country. The four geologists have their picture taken drinking."),
      [O(("Para los pueblos", "For the villages"), j([idea("pozos"), money(-0.05), gov(0.017)]), ai(65)),
       O(("Para quien la embotelle", "For whoever bottles it"), j([money(0.17), unrest(5), sway("FRA", 1.3)]), ai(35, (1.9, CROOKED)))], pic="GFX_african_meeting", comment="The spirit is the one of mdr_gen_F10.")
    E(12, ("El arbitraje", "The Arbitration"),
      ("Tres árbitros, en un salón de París, van a decir cuánto valía la mina. La empresa pide lo que habría ganado en treinta años. Nosotros ofrecemos lo que declaró que ganaba en uno.",
       "Three arbitrators, in a Paris drawing room, will say what the mine was worth. The company asks for what it would have earned in thirty years. We offer what it declared it earned in one."),
      [O(("Pagar el fallo", "Pay the award"), j([debt(1.3), opin("CAN", "good_15"), opin("USA", "good_15"), pp(-9)]), ai(50, (1.9, WEST))),
       O(("Mostrar las declaraciones de impuestos", "Produce the tax returns"), "random_list = { 47 = { " + j([debt(0.4), gov(0.017), pp(19)]) + " } 53 = { " + j([debt(1.9), pp(-13)]) + " } }", ai(40), tt=("La mitad de las veces sale bien.", "It works about half the time.")),
       O(("No reconocemos ese salón", "We do not recognise that drawing room"), j([tidea("lista_negra", 900), home(3.1), opin("USA", "bad_30"), ws(0.02)]), ai(20, (3.1, LEFT), (0.2, WEST)))], pic=COU)
    E(13, ("La cláusula 48", "Clause 48"),
      ("Estaba en la versión inglesa del contrato y faltaba en la nuestra: el agua del valle también se entregó. Lo descubre una estudiante de Derecho que buscaba otra cosa.",
       "It was in the English version of the contract and missing from ours: the water of the valley was handed over too. A law student finds it while looking for something else."),
      [O(("Renegociar todo", "Renegotiate everything"), j([upg("mina_abierta", "mina_socia"), pp(-19), opin("CAN", "bad_15"), gov(0.015), law("res", 2)]), ai(50, (1.9, VOTES))),
       O(("Publicar solo nuestra versión", "Publish only our version"), j([corr_up(), unrest(9), money(0.07)]), ai(40, (2.3, CROOKED))),
       O(("Contratar a la estudiante", "Hire the student"), j([corr_down(), money(-0.03), pp(7), opin("CAN", "bad_15")]), ai(30, (2.3, CLEAN)))], pic=LET)
    E(14, ("La grieta que pasaba por el cero", "The Crack That Ran through the Zero"),
      ("El turno de la noche tiene treinta y siete hombres. A las 4:10 el túnel se cierra detrás de ellos. A las 5 se oyen golpes en el caño: tres cortos, tres largos.",
       "The night shift is thirty-seven men. At 4.10 the tunnel closes behind them. At 5 there is knocking on the pipe: three short, three long."),
      [O(("Traer la mejor perforadora del mundo, cueste lo que cueste", "Fetch the best drill in the world, whatever it costs"), j([money(-0.21), stab(0.05), gov(0.027), ws(0.02), upg("a_destajo", "cascos")]), ai(65, (0.6, BROKE))),
       O(("Cavar con lo que hay", "Dig with what there is"), "random_list = { 37 = { " + j([stab(0.03), upg("a_destajo", "cascos")]) + " } 63 = { " + j([stab(-0.03), protest(11), unrest(7)]) + " } }", ai(40), tt=("Puede alcanzar o no.", "It may or may not be enough.")),
       O(("Informar que no hubo golpes", "Report that there was no knocking"), j([unrest(16), corr_up(), pp(5)]), ai(8, (3.1, NOVOTES)))], pic=MINE)
    E(15, ("Neumáticos en la ruta", "Tyres on the Road"),
      ("El pueblo que ya no se ve desde el pueblo cortó la ruta del tajo. Hay olla común, un cura y un cartel con la fecha del último arroyo limpio.",
       "The village that can no longer be seen from the village has blocked the road to the pit. There is a common pot, a priest and a sign with the date of the last clean stream."),
      [O(("Limpiar el arroyo y pagar un canon", "Clean the stream and pay a levy"), j([money(-0.13), unrest(-7), fac("farmers", 5), stab(0.01)]), ai(50, (1.7, VOTES))),
       O(("Despejar la ruta", "Clear the road"), j([protest(9), unrest(9), exp(2), stab(-0.02)]), ai(40, (2.1, NOVOTES))),
       O(("Cerrar el tajo", "Close the pit"), j([rmidea("tajo"), money(-0.07), gov(0.013), fac("industrial_conglomerates", -9)]), ai(20, (2.1, RICH)))], pic=PRO)
    E(16, ("El precio que nunca bajaba", "The Price That Never Fell"),
      ("Bajó. Quedan cuatro autopistas a medio hacer, un canal de televisión y nueve mil empleados del subsidio. El ministro pregunta qué pasó con el fondo. Le recuerdan que votó en contra.",
       "It fell. That leaves four half-built motorways, a television channel and nine thousand employees of the subsidy. The minister asks what became of the fund. He is reminded that he voted against it."),
      [O(("Cortar los subsidios de golpe", "Cut the subsidies at a stroke"), j([rmidea("bonanza"), protest(15), unrest(9), money(0.19), gov(-0.031)]), ai(40, (2.1, BROKE))),
       O(("Pedir prestado hasta que suba", "Borrow until it rises"), j([rmidea("bonanza"), debt(4.3), tidea("resaca", 700)]), ai(45, (1.7, SHAKY), (0.4, INDEBTED))),
       O(("Guardar algo, por fin", "Put something aside, at last"), j([upg("bonanza", "fondo"), stab(-0.03), pp(-17), tidea("resaca", 400)]), ai(35, (2.1, CLEAN)))], pic=OIL)

    # ---------------------------------------------------------------- food and environment
    E(17, ("Siete mil tractores", "Seven Thousand Tractors"),
      ("Los nuevos dueños sembraron a mano. La cosecha alcanzó para la familia y para hablar de ella. Una comisión propone tres cosas distintas y se levanta la sesión.",
       "The new owners sowed by hand. The harvest was enough for the family and for talking about it. A commission proposes three different things and adjourns."),
      [O(("Crédito, semilla y un agrónomo por valle", "Credit, seed and one agronomist per valley"), j([money(-0.19), upg("parcelas", "coop"), fac("farmers", 9), stab(0.02)]), ai(60, (0.5, BROKE))),
       O(("Permitir que vendan la parcela", "Let them sell the plot"), j([upg("parcelas", "estancias"), fac("landowners", 9), fac("farmers", -9), unrest(7)]), ai(30, (1.7, CROOKED))),
       O(("Esperar otra lluvia", "Wait for another rain"), j([unrest(3), pp(11)]), ai(25, (2.3, BROKE)))], pic="GFX_generic_tractor_manufacturer")
    E(18, ("Carpas en el alambrado", "Tents along the Fence"),
      ("Seiscientas familias que trabajaban la finca acampan del lado de afuera. Del lado de adentro hay soja y un guardia. Entre los dos, una nena vende limonada a ambos.",
       "Six hundred families who used to work the estate are camped outside the fence. Inside there are soybeans and a guard. Between the two, a little girl sells lemonade to both."),
      [O(("Comprar la mitad y repartirla", "Buy half of it and share it out"), j([money(-0.23), upg("estancias", "coop"), fac("landowners", -9), fac("farmers", 11), unrest(-9)]), ai(45, (2.3, LEFT), (0.5, BROKE))),
       O(("Trabajo en la ciudad", "Work in the city"), j([money(-0.09), works("infrastructure"), stab(0.01)]), ai(45)),
       O(("Desalojar", "Evict"), j([unrest(11), protest(7), fac("landowners", 7), stab(-0.02)]), ai(30, (2.1, NOVOTES)))], pic="GFX_migrant_protest")
    E(19, ("Aguas abajo", "Downstream"),
      ("El río llegó siempre a los vecinos sin preguntar. Este verano llega la mitad. Una delegación trae una botella con agua marrón y la pone en la mesa, sin decir nada.",
       "The river always reached the neighbours without asking. This summer half of it does. A delegation brings a bottle of brown water and puts it on the table without a word."),
      [O(("Firmar un caudal mínimo", "Sign a minimum flow"), j([near("good_30"), money(-0.05), pp(-7), stab(0.01)]), ai(60, (1.7, WEST))),
       O(("Venderles la luz barata", "Sell them cheap electricity"), j([near("good_15"), money(0.05), growth()]), ai(45)),
       O(("El agua nace acá", "The water is born here"), j([near("bad_30"), ws(0.03), home(1.9)]), ai(25, (2.7, "has_government = nationalist")))], pic=NEG)
    E(20, ("La red vuelve vacía", "The Net Comes Up Empty"),
      ("Los arrastreros pescaron hasta el fondo y después pescaron el fondo. El contrato vence en marzo. Los pescadores del puerto aprendieron a pintar casas.",
       "The trawlers fished down to the bottom and then they fished the bottom. The contract runs out in March. The harbour's fishermen have learned to paint houses."),
      [O(("Veda de tres años", "A three-year ban"), j([tidea("sin_peces", 1095), money(-0.07), opin("CHI", "bad_15"), opin("SPR", "bad_15"), stab(0.01)]), ai(50, (1.9, MID))),
       O(("Renovar: pagan el doble", "Renew: they pay double"), j([idea("sin_peces"), money(0.33), corr_up(), unrest(5)]), ai(45, (2.3, BROKE), (1.7, CROOKED))),
       O(("Apresar uno y ver qué pasa", "Seize one and see what happens"), j(["navy_experience = 7", tidea("sin_peces", 700), opin("CHI", "bad_30"), money(0.05), ws(0.03)]), ai(20, (2.1, "has_government = nationalist")))], pic=SHIP)
    E(21, ("Tres semanas de humo", "Three Weeks of Smoke"),
      ("El fuego lo prendió alguien para limpiar cuatro hectáreas. Van cuarenta mil. En la capital el sol se ve rojo y sin rayos, como dibujado por un chico.",
       "Somebody lit the fire to clear four hectares. It is now at forty thousand. In the capital the sun is red and has no rays, as if a child had drawn it."),
      [O(("Pedir aviones prestados", "Ask to borrow aeroplanes"), j([money(-0.09), sway("USA", 1.3), pp(-5), stab(0.01)]), ai(55)),
       O(("Todo el ejército con palas", "The whole army with shovels"), j([exp(5), fac("the_military", 3), money(-0.05), ws(0.01)]), ai(45)),
       O(("Vedar el desmonte", "Ban the clearing"), j([idea("bosque"), fac("landowners", -11), opin("GER", "good_15"), opin("NRY", "good_15"), pp(-13)]), ai(35, (2.1, WEST), (0.3, "has_idea = mdr_gen_crecer")))], pic=FOREST)
    E(22, ("La maleza aprendió", "The Weed Has Learned"),
      ("Hace unos años el herbicida la mataba. Ahora la riega. El proveedor tiene una semilla nueva, un producto nuevo y un precio nuevo.",
       "A few years ago the herbicide killed it. Now it waters it. The supplier has a new seed, a new product and a new price."),
      [O(("Pagar la próxima versión", "Pay for the next version"), j([money(-0.11), sway("USA", 1.1), bonus("CAT_agriculture", 0.23).replace("@ID@", "mdr_gen_F6")]), ai(50)),
       O(("Rotar, carpir y mezclar", "Rotate, hoe and mix"), j([upg("transgenica", "criolla"), fac("farmers", 7), fac("landowners", -3)]), ai(35, (1.7, "has_idea = mdr_gen_coop"))),
       O(("Guardar semilla igual, contrato o no", "Keep the seed anyway, contract or not"), j([opin("USA", "bad_15"), fac("farmers", 5), money(0.05)]), ai(30, (2.1, LEFT)))], pic=SILO)
    E(23, ("El precio del pan", "The Price of Bread"),
      ("El trigo sale por el puerto a un precio y entra a la panadería al mismo. Una mujer paga con monedas, las cuenta dos veces y deja dos panes. Alguien lo filmó.",
       "Wheat leaves the port at one price and enters the bakery at the same. A woman pays in coins, counts them twice and leaves two rolls behind. Somebody filmed it."),
      [O(("Cerrar las exportaciones", "Close exports"), j([law("agr", 4), fac("landowners", -13), money(-0.11), protest(-9), "if = { limit = { has_variable = mdr_food_stock } add_to_variable = { mdr_food_stock = 90 } }"]), ai(35, (2.3, LEFT), (1.7, SHAKY))),
       O(("Subsidiar el pan", "Subsidise bread"), j([money(-0.27), law("agr", 2), stab(0.01), protest(-5)]), ai(50, (0.4, BROKE))),
       O(("Es el precio internacional", "It is the world price"), j([protest(13), unrest(6), money(0.07)]), ai(25, (2.1, BROKE), (0.3, SHAKY)))], pic=MARKET)

    # ---------------------------------------------------------------- debt
    E(24, ("La carpeta azul", "The Blue Folder"),
      ("Entre los bonos hay uno que pagó una fábrica que no existe y otro que pagó la fiesta de inauguración. Los firmaron dos gobiernos distintos y el mismo escribano.",
       "Among the bonds there is one that paid for a factory that does not exist and another that paid for its opening party. They were signed by two different governments and the same notary."),
      [O(("Declararlos nulos", "Declare them void"), j([debt(-2.3), fac("international_bankers", -11), opin("USA", "bad_15"), gov(0.013)]), ai(40, (2.3, LEFT), (1.7, INDEBTED))),
       O(("Pagar y procesar al escribano", "Pay, and prosecute the notary"), j([corr_down(), fac("international_bankers", 5), pp(7)]), ai(55, (1.7, WEST))),
       O(("Archivar la carpeta", "File the folder"), j([corr_up(), pp(23)]), ai(25, (2.7, CROOKED)))], pic="GFX_report_event_Corruption_1")
    E(25, ("El muelle vacío", "The Empty Jetty"),
      ("Los yates zarparon de noche con las cuentas a bordo. Hacienda calculó lo que iba a cobrar sobre un muelle que ahora sirve para pescar.",
       "The yachts sailed by night with the accounts on board. The Treasury had worked out its takings from a jetty that is now good for fishing."),
      [O(("Bajar la tasa y que vuelvan", "Lower the rate and let them come back"), j([rmidea("yates"), money(0.09), fac("oligarchs", 7), gov(-0.015)]), ai(45, (1.7, WEST))),
       O(("Control de salida de capitales", "Controls on capital leaving"), j([tidea("lista_negra", 540), money(0.23), fac("international_bankers", -9), corr_up()]), ai(35, (2.1, LEFT))),
       O(("Perseguirlos con abogados", "Chase them with lawyers"), j([money(-0.05), pp(-11), corr_down(), fac("oligarchs", -7)]), ai(35, (2.1, CLEAN)))], pic=SHIP)
    E(26, ("La lista", "The List"),
      ("Un club de países ricos publica la lista de los que ayudan a esconder dinero. Estamos entre una isla y otra. Nuestro mejor cliente, dicen, es un país que está en el club.",
       "A club of rich countries publishes the list of those who help to hide money. We are between one island and another. Our best customer, they say, is a country in the club."),
      [O(("Abrir los libros", "Open the books"), j([rmidea("paraiso"), corr_down(), opin("USA", "good_15"), opin("GER", "good_15"), opin("FRA", "good_15"), money(-0.13)]), ai(45, (2.1, WEST))),
       O(("Abrir algunos libros", "Open some of the books"), j([money(-0.03), pp(-9), tidea("lista_negra", 365)]), ai(50)),
       O(("Publicar nosotros la lista de clientes", "Publish our own list of customers"), j([rmidea("paraiso"), pp(41), opin("USA", "bad_30"), opin("ENG", "bad_30"), opin("FRA", "bad_30"), corr_down()]), ai(5))], pic=LET)
    E(27, ("Un café, cuatro millones", "One Coffee, Four Million"),
      ("El mozo cobra antes de servir porque después sale más caro. El ministro propone quitarle seis ceros a la moneda. Los ceros piden una indemnización.",
       "The waiter charges before serving, because afterwards it costs more. The minister proposes taking six zeros off the currency. The zeros ask for compensation."),
      [O(("Apagar la máquina y subir la tasa", "Switch off the machine and raise the rate"), j([idea("banco_libre"), "decrease_economic_growth = yes", protest(5), fac("international_bankers", 7)]), ai(50, (2.1, WEST))),
       O(("Moneda nueva, imprenta vieja", "New currency, old press"), j([tidea("ceros", 900), pp(13), gov(0.007)]), ai(45, (1.7, NOVOTES))),
       O(("Precios fijos por decreto", "Prices fixed by decree"), j([tidea("ceros", 700), fac("small_medium_business_owners", -9), protest(-9), corr_up(), "if = { limit = { has_variable = mdr_food_stock check_variable = { mdr_food_stock > 90 } } add_to_variable = { mdr_food_stock = -70 } }"]), ai(35, (2.3, LEFT)))], pic=BAN)
    E(28, ("El puente o la cuenta", "The Bridge or the Bill"),
      ("El puente se terminó y es hermoso. Une dos orillas que empezaron a comerciar. También une al Tesoro con cuatro bancos que preguntan por el pagaré.",
       "The bridge is finished and it is beautiful. It joins two banks of a river that have begun to trade. It also joins the Treasury to four banks of the other kind, who are asking about the note."),
      [O(("Peaje", "A toll"), j([money(0.13), gov(-0.009), growth()]), ai(50)),
       O(("Otra obra: el puente necesita rutas", "More works: the bridge needs roads"), j([debt(1.9), works("infrastructure"), stab(0.02), growth()]), ai(35, (2.1, LEFT), (0.3, INDEBTED))),
       O(("Terminar acá y pagar", "Stop here and pay"), j([rmidea("obra"), debt(-1.3), money(-0.7), fac("international_bankers", 7), fac("labour_unions", -7)]), ai(35, (2.1, INDEBTED)))], pic="GFX_broken_infrastructure")
    E(29, ("El agua viene los jueves", "Water Comes on Thursdays"),
      ("La empresa que compró el agua explica que en los barrios altos la presión no es rentable. En los barrios altos viven doscientas mil personas y un geranio.",
       "The company that bought the water explains that pressure in the upper districts is not profitable. In the upper districts live two hundred thousand people and one geranium."),
      [O(("Rescindir y volver a comprar", "Cancel and buy it back"), j([upg("vendido", "empresa_estado"), debt(1.1), gov(0.023), opin("FRA", "bad_15"), fac("international_bankers", -7)]), ai(35, (2.7, LEFT), (0.5, INDEBTED))),
       O(("Un regulador con dientes", "A regulator with teeth"), j([corr_down(), pp(-17), money(-0.05), stab(0.01)]), ai(50, (1.9, WEST))),
       O(("Que compren tanques", "Let them buy tanks"), j([unrest(11), protest(7), gov(-0.021)]), ai(20, (2.1, CROOKED)))], pic=PRO)
    E(30, ("Cacerolas", "Saucepans"),
      ("Empieza a las ocho, en un balcón, con una olla. A las ocho y cuarto es la calle entera. El ministro sube el volumen del televisor, donde muestran la calle.",
       "It starts at eight, on a balcony, with a pot. By a quarter past it is the whole street. The minister turns up the television, which is showing the street."),
      [O(("Devolver una parte del recorte", "Give back part of the cut"), j([rmidea("tijera"), money(-0.21), protest(-13), gov(0.009)]), ai(45, (2.1, SHAKY))),
       O(("Explicarlo por cadena nacional", "Explain it on every channel"), j([protest(5), pp(-9), stab(-0.01), fac("international_bankers", 5)]), ai(45, (1.7, INDEBTED))),
       O(("Gases", "Tear gas"), j([unrest(13), protest(-7), stab(-0.03), opin("GER", "bad_15")]), ai(20, (2.5, NOVOTES), (0.2, WEST)))], pic="GFX_ENG_riot")

    # ---------------------------------------------------------------- science
    E(31, ("Vuelo de las 6:40", "The 6.40 Flight"),
      ("Bajan ciento noventa de los trescientos. Los demás mandan una carta muy linda. Entre los que bajan hay una física nuclear, un pastelero y dos bebés que no figuraban en la beca.",
       "A hundred and ninety of the three hundred step off. The rest send a very nice letter. Among those who do there are a nuclear physicist, a pastry cook and two babies who were not in the scholarship."),
      [O(("Darles un laboratorio", "Give them a laboratory"), j([upg("becas", "volvieron"), money(-0.13), bonus("CAT_industry", 0.23).replace("@ID@", "mdr_gen_C3")]), ai(70, (0.6, BROKE))),
       O(("Darles un ministerio", "Give them a ministry"), j([rmidea("becas"), corr_down(), pp(27), gov(0.007), fac("oligarchs", -5)]), ai(30, (1.7, CLEAN))),
       O(("Cobrarles a los que se quedaron", "Bill the ones who stayed"), j([rmidea("becas"), money(0.05), near("bad_15")]), ai(15, (2.3, BROKE)))], pic=PLANE)
    E(32, ("Once dólares el millón", "Eleven Dollars a Million"),
      ("En un foro se vende la base completa: nombres, domicilios, grupos sanguíneos. Once dólares el millón de ciudadanos. El Presidente está en el tercer millón, sin recargo.",
       "The whole database is for sale on a forum: names, addresses, blood groups. Eleven dollars per million citizens. The President is in the third million, at no extra charge."),
      [O(("Contarlo y arreglarlo", "Own up and fix it"), j([money(-0.09), gov(-0.013), bonus("CAT_encryption", 0.23).replace("@ID@", "mdr_gen_C11"), stab(0.01)]), ai(55, (1.7, VOTES))),
       O(("Comprarla y no decir nada", "Buy it and say nothing"), j([money(-0.01), corr_up(), unrest(5)]), ai(40, (2.1, CROOKED))),
       O(("Culpar a una potencia", "Blame a foreign power"), j([ws(0.02), pp(9), opin("SOV", "bad_15"), opin("CHI", "bad_15")]), ai(25, (1.7, WEST)))], pic="GFX_cyber_attack")
    E(33, ("El día que se cayó todo", "The Day Everything Went Down"),
      ("Para frenar un video de cuarenta segundos se apagó la red once horas. No anduvieron los cajeros, los hospitales ni el video, que ya lo había visto todo el mundo.",
       "To stop a forty-second video the network was switched off for eleven hours. The cash machines did not work, nor the hospitals, nor the video, which everybody had already seen."),
      [O(("Abrir la mano", "Loosen the grip"), j([rmidea("cortafuegos"), media(-1), unrest(-7), growth(), pp(-11)]), ai(35, (2.3, VOTES))),
       O(("Una red propia, sin la otra", "A network of our own, without the other"), j([money(-0.23), home(3.7), bonus("CAT_information_technology", 0.23).replace("@ID@", "mdr_gen_C10"), unrest(4)]), ai(50, (1.7, NOVOTES))),
       O(("Fue mantenimiento", "It was maintenance"), j([unrest(9), money(-0.11)]), ai(35))], pic=CYB)
    E(34, None, None, hidden=True, imm="random_list = { 71 = { modifier = { factor = 1.3 has_idea = mdr_gen_volvieron } country_event = { id = mdr_genx.55 } } 29 = { country_event = { id = mdr_genx.56 } } }", comment="The launch (focus mdr_gen_C17).")
    E(55, ("Beep", "Beep"),
      ("A los noventa y cuatro minutos vuelve a pasar por encima y dice «beep». Cuarenta ingenieros que llevan tres noches sin dormir se abrazan con un guardia que no sabe qué pasó.",
       "After ninety-four minutes it passes overhead again and says «beep». Forty engineers who have not slept for three nights embrace a guard who has no idea what has happened."),
      [O(("Imágenes gratis para el campo", "Free pictures for the farms"), j([idea("satelite"), bonus("CAT_agriculture", 0.23).replace("@ID@", "mdr_gen_C17"), fac("farmers", 5)]), ai(60)),
       O(("Imágenes para el Estado Mayor", "Pictures for the General Staff"), j([idea("satelite"), exp(11), fac("the_military", 7), near("bad_15")]), ai(40, (2.1, NOVOTES)))], pic="GFX_space_debris")
    E(56, ("Setenta y tres segundos", "Seventy-Three Seconds"),
      ("Subió derecho, se inclinó como para mirar el mar y cayó en él. El seguro cubre el cohete. La maqueta que tienen los chicos de cuarto grado no la cubre nadie.",
       "It rose straight, leaned as if to look at the sea and fell into it. The insurance covers the rocket. Nobody covers the model the fourth-graders have."),
      [O(("Construir otro", "Build another"), j([money(-0.23), fire(34, 500), stab(0.01)]), ai(55, (0.3, BROKE))),
       O(("Una placa y a otra cosa", "A plaque, and on to other things"), j([money(0.11), stab(-0.01), pp(7)]), ai(45, (2.1, BROKE)))], pic="GFX_missiles_on_road")

    # ---------------------------------------------------------------- the world
    E(35, ("Kilómetro 41", "Kilometre 41"),
      ("Una bomba al costado del camino y cuatro cajones con bandera. El mandato decía que no había enemigo. Alguien, evidentemente, no leyó el mandato.",
       "A bomb by the roadside and four coffins with a flag. The mandate said there was no enemy. Somebody, evidently, had not read the mandate."),
      [O(("Quedarse y pedir blindados", "Stay and ask for armour"), j([money(-0.05), exp(13), opin("FRA", "good_15"), gov(-0.009), pp(13)]), ai(60, (1.7, FIRM))),
       O(("Traerlos a casa", "Bring them home"), j([rmidea("cascos_azules"), rmidea("contingente"), opin("FRA", "bad_15"), stab(0.02), gov(0.007), pp(-17)]), ai(40, (2.1, SHAKY)))], pic=SOL)
    E(36, ("El informe interno", "The Internal Report"),
      ("Una investigadora de la ONU escribe que nuestros soldados cambiaban comida por algo que el informe llama «servicios». Hay nombres, fechas y una nena de catorce años.",
       "A UN investigator writes that our soldiers traded food for something the report calls «services». There are names, dates and a girl of fourteen."),
      [O(("Juicio acá, con la puerta abierta", "A trial here, with the door open"), j([corr_down(), fac("the_military", -9), stab(0.01), opin("GER", "good_15"), pp(7)]), ai(55, (2.1, VOTES))),
       O(("Trasladar al batallón", "Transfer the battalion"), j([unrest(3), pp(-9), opin("GER", "bad_15"), upg("contingente", "cascos_azules")]), ai(45, (1.7, CROOKED)))], pic=UNC)
    E(37, ("La cena de los que no se hablan", "Dinner for Two Who Do Not Speak"),
      ("Dos delegaciones, dos entradas, una sopa. Llevan cuatro horas discutiendo la forma de la mesa. El cocinero manda preguntar si puede servir el postre.",
       "Two delegations, two entrances, one soup. They have spent four hours arguing about the shape of the table. The cook sends to ask whether he may serve dessert."),
      [O(("Que nadie se vaya hasta firmar", "Nobody leaves until it is signed"), "random_list = { 43 = { " + j([pp(47), near("good_30"), opin("USA", "good_30"), ws(0.01)]) + " " + fire(38, 60) + " } 57 = { " + j([pp(-13), stab(-0.01)]) + " } }", ai(45), tt=("Puede salir muy bien o terminar a los gritos.", "It may go very well or end in shouting.")),
       O(("Postre, y otra ronda en otoño", "Dessert, and another round in autumn"), j([pp(11), opin("USA", "good_15"), opin("SOV", "good_15"), money(-0.02)]), ai(55))], pic=NEG)
    E(38, ("El acuerdo lleva nuestro nombre", "The Accord Bears Our Name"),
      ("Lo firmaron en nuestra casa y lo bautizaron con el nombre de nuestra ciudad. Un comité escandinavo pide la grafía exacta.",
       "They signed it in our house and named it after our city. A Scandinavian committee asks for the exact spelling."),
      [O(("La foto, para la escuela", "The photograph, for the schools"), j([stab(0.03), gov(0.027), pp(19)]), ai(60)),
       O(("La foto, para la campaña de turismo", "The photograph, for the tourist campaign"), j([money(0.11), near("good_15"), pp(7)]), ai(40))], pic="GFX_peace_plan_signing")
    E(39, ("El anexo en mandarín", "The Annex in Mandarin"),
      ("Hay tres cuotas atrasadas. Dos señores muy amables traen el anexo, que alguien por fin tradujo: el puerto está en garantía, o el aeropuerto si no hay puerto.",
       "Three instalments are overdue. Two very kind gentlemen bring the annex, which somebody has at last translated: the port is collateral, or the airport if there is no port."),
      [O(("Pagar, como sea", "Pay, somehow"), j([money(-1.1), opin("CHI", "good_15"), pp(-9)]), ai(45, (0.2, BROKE))),
       O(("Noventa y nueve años de concesión", "A ninety-nine-year lease"), j([debt(-1.9), sway("CHI", 9.7), unrest(7), gov(-0.019), rmidea("prestamo_chino")]), ai(45, (2.1, BROKE), (1.7, CROOKED))),
       O(("Auditar el préstamo", "Audit the loan"), j([opin("CHI", "bad_30"), rmidea("prestamo_chino"), corr_down(), debt(0.5), opin("USA", "good_15")]), ai(30, (2.1, WEST)))], pic="GFX_china_ccecc")
    E(40, None, None, hidden=True, imm="random_list = { 53 = { modifier = { factor = 1.4 has_idea = mdr_gen_mediador } modifier = { factor = 1.3 OR = { has_idea = mdr_gen_cascos_azules has_idea = mdr_gen_contingente } } modifier = { factor = 0.4 mdr_is_under_western_sanctions = yes } country_event = { id = mdr_genx.57 } } "
      "47 = { country_event = { id = mdr_genx.58 } } }", comment="The vote for the Security Council (focus mdr_gen_W22).")
    E(57, ("Ciento treinta y uno", "A Hundred and Thirty-One"),
      ("Tres votos más de los necesarios. Durante dos años tendremos una silla junto a los cinco que mandan. La primera carpeta que llega a la mesa trae una guerra ajena.",
       "Three votes more than needed. For two years we shall have a chair beside the five who rule. The first folder to reach the desk holds someone else's war."),
      [O(("Votar con los nuestros", "Vote with our region"), j([tidea("consejero", 730), near("good_30"), pp(17)]), ai(50)),
       O(("Votar con quien más ofrezca", "Vote with whoever offers most"), j([tidea("consejero", 730), money(0.19), corr_up(), sway("USA", 1.7), sway("CHI", 1.7)]), ai(35, (2.3, CROOKED))),
       O(("Abstenerse con elegancia", "Abstain with elegance"), j([tidea("consejero", 730), stab(0.01), home(2.3)]), ai(40, (1.7, "has_idea = mdr_gen_en_casa")))], pic=UNA)
    E(58, ("Sesenta y cuatro", "Sixty-Four"),
      ("Ochenta embajadores habían dicho que sí. En la urna hay sesenta y cuatro. Se sirvieron noventa almuerzos.",
       "Eighty ambassadors had said yes. There are sixty-four in the box. Ninety lunches had been served."),
      [O(("Agradecer a los sesenta y cuatro", "Thank the sixty-four"), j([pp(7), near("good_15")]), ai(60)),
       O(("Averiguar quiénes mintieron", "Find out who lied"), j([exp(1), fac("intelligence_community", 5), near("bad_15"), pp(13)]), ai(40, (1.9, NOVOTES)))], pic=UNA)

    # ---------------------------------------------------------------- tourism, sport and culture
    E(41, ("Vuelo 001", "Flight 001"),
      ("De los cuatro aviones vuela uno. Los otros tres le prestan piezas. La empresa pierde lo que cuestan dos hospitales y su himno publicitario lo canta todo el país.",
       "Of the four aeroplanes one flies. The other three lend it parts. The company loses what two hospitals cost, and the whole country sings its jingle."),
      [O(("Cerrarla", "Close it"), j([rmidea("aerolinea"), money(0.07), stab(-0.02), fac("labour_unions", -7)]), ai(40, (2.3, BROKE))),
       O(("Cuatro aviones nuevos", "Four new aeroplanes"), j([money(-0.37), ws(0.01), stab(0.01)]), ai(35, (0.2, BROKE), (1.7, NOVOTES))),
       O(("Vender la mitad a una del Golfo", "Sell half to one from the Gulf"), j([upg("aerolinea", "cielos"), money(0.17), sway("UAE", 1.9)]), ai(45))], pic=PLANE)
    E(42, ("Estimado señor ministro", "Dear Minister"),
      ("El museo responde en papel grueso. Lamenta, celebra, valora y propone un préstamo de seis meses de lo que es nuestro, con seguro a nuestro cargo.",
       "The museum replies on thick paper. It regrets, celebrates, values and proposes a six-month loan of what is ours, with insurance at our expense."),
      [O(("Aceptar el préstamo y no devolverlo", "Accept the loan and not return it"), j([opin("ENG", "bad_30"), ws(0.03), gov(0.021), pp(11)]), ai(25, (2.7, "has_government = nationalist"), (0.3, WEST))),
       O(("Aceptar el préstamo", "Accept the loan"), j([opin("ENG", "good_15"), money(0.05), stab(0.01)]), ai(50)),
       O(("Una vitrina vacía con la carta adentro", "An empty case with the letter inside"), j([stab(0.02), pp(9), opin("FRA", "bad_15"), opin("EGY", "good_15"), opin("GRE", "good_15")]), ai(35))], pic=LET)
    E(43, None, None, hidden=True, imm="random_list = { 57 = { modifier = { factor = 1.4 has_completed_focus = mdr_gen_T12 } country_event = { id = mdr_genx.59 } } 43 = { country_event = { id = mdr_genx.60 } } }", comment="The award of the regional games (focus mdr_gen_T14).")
    E(59, ("«…y la sede es…»", "«...and the Host Is...»"),
      ("Somos nosotros. Hay fuegos artificiales, un abrazo del embajador rival y una planilla que dice cuánto cuesta. La planilla la mira una sola persona, que no festeja.",
       "It is us. There are fireworks, an embrace from the rival ambassador and a spreadsheet that says what it costs. Only one person is looking at the spreadsheet, and she is not celebrating."),
      [O(("Todo nuevo, todo grande", "All new, all big"), j([tidea("sede", 900), money(-0.61), works("infrastructure"), corr_up(), fire(46, 760)]), ai(45, (1.7, CROOKED), (0.4, BROKE))),
       O(("Usar lo que ya hay", "Use what there is"), j([tidea("sede", 900), money(-0.17), pp(-7), fire(46, 760)]), ai(55, (1.7, CLEAN))),
       O(("Renunciar a la sede", "Give up the games"), j([gov(-0.017), money(0.03), near("bad_15"), stab(0.01)]), ai(10, (4.1, BROKE)))], pic=RALLY)
    E(60, ("La ciudad del otro lado del río", "The City across the River"),
      ("Ganaron ellos por un voto. Tenían un estadio, un video con delfines y un primo en el comité.",
       "They won by one vote. They had a stadium, a video with dolphins and a cousin on the committee."),
      [O(("Felicitar y mandar atletas", "Congratulate them and send athletes"), j([near("good_15"), stab(0.01)]), ai(65)),
       O(("Pedir que se investigue al primo", "Ask for the cousin to be investigated"), j([near("bad_15"), pp(11), ws(0.01)]), ai(35))], pic=PRESS)
    E(46, ("Ceremonia de clausura", "Closing Ceremony"),
      ("Una niña apaga la llama. En el palco hay siete presidentes que se fueron antes del final para no hacer cola. El saldo: cuarenta y una medallas y una sola escalera mecánica rota.",
       "A little girl puts out the flame. In the box are seven presidents who left before the end to avoid the queue. The balance: forty-one medals and only one broken escalator."),
      [O(("Convertir la villa en viviendas", "Turn the village into homes"), j([idea("festival"), stab(0.03), money(-0.05), unrest(-6)]), ai(65)),
       O(("Vender la villa", "Sell the village"), j([money(0.27), corr_up(), growth()]), ai(35, (2.3, BROKE)))], pic=RALLY)
    E(44, ("El cartel de la escuela del norte", "The Sign at the Northern School"),
      ("La maestra tapó el cartel nuevo con el viejo. El inspector lo destapó. Los padres sentaron a los chicos en la vereda, y desde hace un mes dan clase ahí, en la lengua que no figura.",
       "The teacher covered the new sign with the old one. The inspector uncovered it. The parents sat the children on the pavement, where for a month lessons have been given in the language that is not listed."),
      [O(("Dos carteles", "Two signs"), j([upg("una_lengua", "lenguas"), unrest(-11), fac("the_clergy", 3), ws(-0.01)]), ai(45, (2.1, VOTES))),
       O(("Vaciar la vereda", "Clear the pavement"), j([unrest(12), protest(9), near("bad_15"), ws(0.01)]), ai(40, (2.1, NOVOTES), (1.7, "has_government = nationalist"))),
       O(("Trasladar al inspector", "Transfer the inspector"), j([pp(-7), unrest(-3)]), ai(30))], pic=SCHOOL)
    E(45, ("Sesenta mil asientos", "Sixty Thousand Seats"),
      ("El equipo local juega en segunda y lleva mil doscientos hinchas. El mantenimiento cuesta por mes lo que la temporada. En el córner norte crecen tomates, muy buenos.",
       "The local team plays in the second division before twelve hundred fans. Upkeep costs per month what the season brings in. Tomatoes grow at the northern corner flag, and very good ones."),
      [O(("Conciertos, ferias y un hospital en la tribuna", "Concerts, fairs and a hospital in the stand"), j([money(-0.09), stab(0.02), gov(0.007)]), ai(50, (0.6, BROKE))),
       O(("Seguir pagando", "Keep paying"), j([idea("elefante"), pp(7)]), ai(30, (2.1, CROOKED))),
       O(("Dinamita, un domingo a la mañana", "Dynamite, on a Sunday morning"), j([money(0.05), gov(-0.013), stab(-0.01), fac("industrial_conglomerates", -3)]), ai(25, (1.9, BROKE)))], pic=CON)

    m.check_sprites()
    m.write_events("mdr_generico_ramas_events")
    m.write_loc("mdr_generico_ramas")
    print(f"{len(m.events)} events")
    return " ".join(m.events)
