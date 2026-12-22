"""Vietnam: events of the restructured tree (called by make_vietnam.py). Writes events/mdr_vietnam_ramas_events.txt."""
from mdr_gen import O, Mod, money
from arbol_comun import op, hist

A, B = hist()
LET, PRO, NEG, SOL, COU, BAN = "GFX_letter_event", "GFX_politics_protest", "GFX_politics_negotiations", "GFX_generic_soldiers", "GFX_court", "GFX_banking_crisis"
ARR, ELE, UN = "GFX_report_event_Arrest", "GFX_PNL_elections", "GFX_UN_emergency_meeting"
FAC, OIL, POW, RAIL, MIG = "GFX_generic_factory", "GFX_burning_oil_refinery", "GFX_powerplant", "GFX_ETH_railway", "GFX_migrant_protest"
ONE = "base = 100"


def party(i, v):
    return f"set_temp_variable = {{ party_index = {i} }} set_temp_variable = {{ party_popularity_increase = {v} }} set_temp_variable = {{ temp_outlook_increase = {v} }} change_relative_party_popularity = yes"


def back(n, days=7):
    return f"hidden_effect = {{ if = {{ limit = {{ country_exists = VIE }} VIE = {{ country_event = {{ id = mdr_vnmx.{n} days = {days} }} }} }} }}"


def tidea(i, days): return f"add_timed_idea = {{ idea = {i} days = {days} }}"
def pp(n): return f"add_political_power = {n}"
def stab(v): return f"add_stability = {v}"
def ws(v): return f"add_war_support = {v}"
def here(i, days): return f"if = {{ limit = {{ country_exists = VIE }} VIE = {{ {tidea(i, days)} }} }}"
def rm(i): return f"if = {{ limit = {{ has_idea = {i} }} remove_ideas = {i} }}"


def write():
    m = Mod("mdr_vnmx", "vietnam_eventos.py (run by make_vietnam.py)")
    REF, HARD, FRONT, LIB, DEM, JUNTA = 19, 4, 5, 2, 3, 22
    I, E = m.idea, m.ev
    P15, P25, P50, N15, N25 = ("mdr_vnm_rel_" + x for x in ("15", "25", "50", "neg_15", "neg_25"))
    UP, DOWN, GROW = "increase_corruption = yes", "decrease_corruption = yes", "increase_economic_growth = yes"
    HERE = "country_exists = VIE"
    WAR = "create_wargoal = { type = take_state_focus target = VIE generator = { 801 } expire = 365 }"

    E(1, ("Las cintas del general", "The General's Tapes"),
      ("Tres años después, los escuchados son mayoría en el Comité Central. Cada uno pide su cinta. El Departamento General II dice que algunas se borraron y que otras, no.",
       "Three years on, the men who were listened to are a majority in the Central Committee. Each asks for his tape. General Department II says that some were erased and others were not."),
      [O(("Devolverlas y jubilarse", "Hand them back and retire"), pp(-19) + " " + stab(0.04) + " " + party(REF, 0.04) + " " + party(HARD, -0.03), "base = 65"),
       O(("Escuchar un poco más", "Listen a little longer"), pp(29) + " " + stab(-0.05) + " " + UP + " " + ws(0.02), "base = 35")], pic=NEG)
    E(2, ("El que no se declaró culpable", "The One Who Did Not Plead Guilty"),
      ("Nguyen Viet Chien, de Thanh Nien, sale en libertad por una amnistía de Tet. Es poeta además de periodista; en la celda escribió. El otro caso, el de las apuestas, todavía no llegó a la mitad.",
       "Nguyen Viet Chien of Thanh Nien walks out under a Tet amnesty. He is a poet as well as a reporter; he wrote in his cell. The other case, the one about the bets, is not half finished."),
      [O(("Devolverle el escritorio", "Give him back his desk"), stab(0.02) + " " + op("USA", P15) + " " + party(LIB, 0.02), A),
       O(("Que publique poemas", "Let him publish poems"), pp(9) + " " + stab(-0.01), "base = 10")], pic=COU, comment="Real: released in January 2009.")
    E(3, ("Un nombre muy conocido", "A Very Familiar Name"),
      ("El diario llega al cuñado de un miembro del Politburó. El director de Tuoi Tre llama a medianoche: tiene la página armada y quiere saber si mañana sigue siendo director.",
       "The newspaper reaches the brother-in-law of a Politburo member. The editor of Tuoi Tre rings at midnight: the page is made up and he wants to know whether he will still be editor tomorrow."),
      [O(("Imprimir", "Print"), DOWN + " " + DOWN + " " + stab(-0.03) + " " + party(REF, -0.03) + " " + party(LIB, 0.04), "base = 55"),
       O(("Poner una receta de pho", "Run a pho recipe"), UP + " " + pp(17) + " " + stab(-0.02), "base = 45")], pic=LET)
    E(4, ("La segunda reunión", "The Second Meeting"),
      ("Ya son nueve mil firmas y piden una sala más grande. Alguien propuso el Teatro de la Ópera. El Frente de la Patria pregunta si ahora también tiene que tener opinión.",
       "There are nine thousand signatures by now and they want a larger room. Someone suggested the Opera House. The Fatherland Front asks whether it is now supposed to have opinions too."),
      [O(("La Ópera, un martes", "The Opera House, on a Tuesday"), party(LIB, 0.06) + " " + party(FRONT, 0.03) + " " + stab(-0.03) + " " + op("USA", P15), "base = 55"),
       O(("Se acabó el té", "The tea has run out"), stab(-0.05) + " " + pp(19) + " " + party(HARD, 0.03) + " " + op("USA", N15), "base = 45")], pic=PRO)
    E(5, ("Elliott contra Vinashin", "Elliott versus Vinashin"),
      ("Un fondo de Nueva York compró la deuda impaga con descuento y demanda en Londres. Mientras tanto, a cualquier empresa vietnamita le cobran dos puntos más.",
       "A New York fund has bought the unpaid debt at a discount and is suing in London. Meanwhile any Vietnamese company is charged two points more."),
      [O(("Canjear por bonos a doce años", "Swap it for twelve-year bonds"), money(-0.17) + " " + DOWN + " " + pp(-9), A),
       O(("Que demanden", "Let them sue"), tidea("mdr_vnmx_two_points", 1095) + " " + pp(11), "base = 10")], pic=BAN, comment="Real: settled with bonds in 2013.")
    E(6, ("Los barcos siguen ahí", "The Ships Are Still There"),
      ("El Estado pagó todo. El crucero Hoa Sen lleva dos años amarrado en Cam Ranh, con percebes y con una tripulación mínima que cultiva albahaca en cubierta.",
       "The state paid for everything. The ferry Hoa Sen has been tied up at Cam Ranh for two years, with barnacles and a skeleton crew growing basil on deck."),
      [O(("Venderlo como chatarra", "Sell it for scrap"), money(0.07) + " " + stab(-0.01) + " " + DOWN, "base = 60"),
       O(("Encargar dos más, hay que dar trabajo", "Order two more, people need jobs"), money(-0.31) + " " + UP + " " + stab(0.02), "base = 40")], pic=FAC)
    E(7, ("Los tres mil de X", "X's Three Thousand"),
      ("Ningún trámite avanza en Saigón. No hay huelga ni protesta: falta siempre una firma, y el que firma está en un curso.",
       "No paperwork moves in Saigon. There is no strike and no protest: a signature is always missing, and the man who signs is on a course."),
      [O(("Pactar con ellos", "Come to terms"), pp(-13) + " " + UP + " " + stab(0.04) + " " + party(REF, 0.03), "base = 45"),
       O(("Reemplazarlos de a cien", "Replace them a hundred at a time"), DOWN + " " + pp(-29) + " " + tidea("mdr_vnmx_no_signature", 730) + " " + party(HARD, 0.03), "base = 55")], pic=NEG)
    E(8, ("El mismo banco", "The Same Bank"),
      ("El banco que financió los tres aeropuertos pide que le devuelvan alguno. Quedan dos pistas sin aviones y un barrio de torres donde solo hay luz en la caseta del guardia.",
       "The bank that financed the three airports asks for one of them back. There are two runways without aircraft and a district of towers where the only light is in the guard's hut."),
      [O(("Frenar y sanear", "Brake and clean up"), rm("mdr_vnm_fast_lane") + " " + money(-0.43) + " " + stab(0.03) + " " + DOWN, "base = 65"),
       O(("Refinanciar hasta el próximo congreso", "Refinance until the next congress"), money(0.37) + " " + tidea("mdr_vnm_bad_debt", 1460) + " " + UP + " " + pp(13), "base = 35")], pic=BAN)
    E(9, ("Una camioneta alquilada en Praga", "A Van Rented in Prague"),
      ("La policía siguió por el GPS una camioneta de Praga a Berlín, de Berlín a la embajada vietnamita y de ahí a Moravia. El hombre que falta había pedido asilo; su audiencia era al día siguiente.",
       "By its GPS the police followed a van from Prague to Berlin, from Berlin to the Vietnamese embassy and from there to Moravia. The missing man had asked for asylum; his hearing was the next day."),
      [O(("Echar a dos diplomáticos y enfriar todo", "Expel two diplomats and cool everything"), op("VIE", N25) + " " + pp(7) + " " + here("mdr_vnmx_berlin_chill", 730), A, trig=HERE),
       O(("Una nota de protesta", "A note of protest"), pp(-11) + " " + stab(-0.01), "base = 10")], pic=ARR, comment="Real: partnership suspended in September 2017.")
    E(10, ("Thanh pide un micrófono", "Thanh Wants a Microphone"),
      ("El juez de Berlín niega la extradición y el prófugo da una entrevista. Habla de una torre en Hanói, de quién la firmó y de un reloj. El video tiene subtítulos.",
       "The Berlin judge refuses extradition and the fugitive gives an interview. He speaks of a tower in Hanoi, of who signed for it and of a watch. The video has subtitles."),
      [O(("Investigar lo que contó", "Investigate what he said"), DOWN + " " + DOWN + " " + party(REF, -0.04) + " " + op("GER", P15), "base = 60"),
       O(("Bloquear el video", "Block the video"), stab(-0.03) + " " + pp(9) + " " + party(LIB, 0.03), "base = 40")], pic=COU)
    E(11, ("Cincuenta y cuatro acusados", "Fifty-Four Defendants"),
      ("Viceministros, cónsules y policías explican por qué un asiento de avión costaba cinco veces su precio. Uno cuenta que tiró el dinero al jardín del vecino cuando tocaron el timbre.",
       "Deputy ministers, consuls and policemen explain why an airline seat cost five times its price. One says he threw the money into his neighbour's garden when the bell rang."),
      [O(("Que caiga quien caiga, hasta el presidente", "Let them fall, up to the president"), DOWN + " " + DOWN + " " + stab(-0.04) + " " + party(HARD, 0.03), A),
       O(("Que devuelvan y ya", "Give it back and that's that"), money(0.13) + " " + UP + " " + stab(-0.02), "base = 10")], pic=COU, comment="Real: rescue flights trial, July 2023; president Phuc resigned in January.")
    E(12, ("Los generales y las carpetas", "The Generals and the Files"),
      ("El ministerio de Seguridad entrega su archivo al Ejército, incompleto y con índice. Falta la letra L, que en Vietnam es mucha gente.",
       "The security ministry hands its archive to the army, incomplete and with an index. The letter L is missing, which in Vietnam is a great many people."),
      [O(("Quemar todas las carpetas", "Burn all the files"), rm("mdr_vnm_generals_turn") + " " + stab(0.06) + " " + pp(-27) + " " + party(LIB, 0.03), "base = 40"),
       O(("Buscar la letra L", "Look for the letter L"), pp(31) + " " + stab(-0.04) + " " + party(JUNTA, 0.05) + " " + DOWN, "base = 60")], pic=SOL)
    E(13, ("Cómo se llama ahora", "What Is It Called Now"),
      ("Media provincia tiene que cambiar el documento, la patente y el cartel de la escuela. En Ha Giang preguntan por qué son Tuyen Quang; en Tuyen Quang, también.",
       "Half a province has to change its identity cards, its number plates and the sign on the school. In Ha Giang they ask why they are now Tuyen Quang; in Tuyen Quang they ask too."),
      [O(("Dejar los nombres viejos en las comunas", "Keep the old names for the communes"), stab(0.03) + " " + pp(-9), A),
       O(("Numerarlas", "Number them"), stab(-0.04) + " " + pp(13) + " " + money(0.07), "base = 10")], pic=LET, comment="Real: numbered commune names were dropped after protests, April 2025.")
    E(14, ("La noche del escrutinio", "The Night of the Count"),
      ("El Norte votó por el Partido, aunque por menos. Saigón votó por seis listas a la vez. A las tres de la mañana nadie tiene mayoría y los periodistas aprenden la palabra coalición.",
       "The North voted for the Party, though by less. Saigon voted for six lists at once. At three in the morning nobody has a majority and the reporters are learning the word coalition."),
      [O(("Gobierno con el sur", "A government with the south"), party(LIB, 0.05) + " " + party(DEM, 0.05) + " " + stab(-0.02) + " " + GROW, "base = 60"),
       O(("Gobierno con los reformistas de siempre", "A government with the old reformers"), party(REF, 0.07) + " " + stab(0.03) + " " + pp(17), "base = 40")], pic=ELE)
    E(15, ("Cuota: cinco por ciento", "Quota: Five Per Cent"),
      ("La caja de una aldea de Thai Binh dice que había que encontrar cinco terratenientes por cada cien vecinos. Encontraron tres y completaron. Un nieto de los otros dos es diputado.",
       "The box from a village in Thai Binh says that five landlords had to be found for every hundred villagers. They found three and made up the number. A grandson of the other two sits in parliament."),
      [O(("Devolver nombres y tierras", "Give back names and land"), stab(0.07) + " " + money(-0.23) + " " + party(DEM, 0.04) + " " + party(HARD, -0.04), "base = 65"),
       O(("Devolver solo los nombres", "Give back only the names"), stab(0.02) + " " + party(FRONT, 0.03), "base = 35")], pic=COU)
    E(16, ("El reactor uno se enciende", "Reactor One Switches On"),
      ("Cuatro años tarde y al doble, hay luz de uranio en Ninh Thuan. El operador jefe habla ruso con el tablero. Rosatom manda la factura del combustible en la misma caja que la torta.",
       "Four years late and at twice the price, there is uranium light in Ninh Thuan. The chief operator speaks Russian to the panel. Rosatom sends the fuel bill in the same box as the cake."),
      [O(("Pagar con gusto", "Pay with pleasure"), money(-0.47) + " " + tidea("mdr_vnmx_own_atom", 3650) + " " + op("SOV", P25), "base = 70"),
       O(("Comprar el combustible en otro lado", "Buy the fuel elsewhere"), money(-0.29) + " " + tidea("mdr_vnmx_own_atom", 3650) + " " + op("SOV", N15) + " " + op("USA", P15), "base = 30")], pic=POW)
    E(17, ("¿Quién pone el reactor?", "Whose Reactor?"),
      ("Rosatom conoce el terreno y ofrece crédito en rublos. Kepco los hizo en plazo en Abu Dabi. Westinghouse los hizo en Georgia, y prefiere no hablar de plazos.",
       "Rosatom knows the ground and offers credit in roubles. Kepco built them on time in Abu Dhabi. Westinghouse built them in Georgia and would rather not discuss deadlines."),
      [O(("Rosatom", "Rosatom"), tidea("mdr_vnmx_own_atom", 3650) + " " + op("SOV", P25) + " " + op("USA", N15), A),
       O(("Kepco", "Kepco"), tidea("mdr_vnmx_own_atom", 3650) + " " + op("KOR", P25) + " " + money(-0.37), "base = 7"),
       O(("Westinghouse", "Westinghouse"), tidea("mdr_vnmx_own_atom", 2920) + " " + op("USA", P25) + " " + op("SOV", N15) + " " + money(-0.61), "base = 3")], pic=POW)
    E(18, ("La reja de Phan Thiet", "The Gate at Phan Thiet"),
      ("Miles de personas gritan «ni un día» frente al gobierno de Binh Thuan. Los antidisturbios dejan los escudos en el suelo y se van a pie. La firma de la ley tiene una semana.",
       "Thousands shout «not one day» outside the Binh Thuan government. The riot police leave their shields on the ground and walk away. The signature on the bill is a week old."),
      [O(("Derogar los noventa y nueve años", "Repeal the ninety-nine years"), money(-0.41) + " " + stab(0.06) + " " + op("CHI", N15) + " " + pp(-17), "base = 60"),
       O(("Mantener la ley", "Keep the law"), tidea("mdr_vnmx_not_one_day", 1095) + " " + op("CHI", P25) + " " + money(0.29) + " " + party(FRONT, -0.03), "base = 40")], pic=PRO)
    E(19, ("El terreno de Chatham", "The Lot in Chatham"),
      ("Donde iba la fábrica hay pasto, una carpa y un cartel. La empresa perdió más de dos mil millones este año y el dueño ofrece poner los suyos.",
       "Where the factory was to be there is grass, a tent and a sign. The company has lost more than two billion this year and its owner offers to put in his own."),
      [O(("Volver a Hanói y vender ahí", "Come home and sell there"), GROW + " " + op("USA", N15) + " " + money(0.13), A),
       O(("Aguantar hasta que se venda", "Hold on until it sells"), money(-0.53) + " " + op("USA", P15), "base = 10")], pic=FAC, comment="Real: opening postponed to 2028 in July 2024.")
    E(20, ("Hecho en Vietnam, más o menos", "Made in Vietnam, More or Less"),
      ("En un galpón de Lang Son se despegan etiquetas y se pegan otras. La aduana estadounidense mandó a dos inspectores que cuentan los segundos por caja.",
       "In a shed in Lang Son labels are peeled off and others stuck on. US customs has sent two inspectors who are timing each box."),
      [O(("Cerrar los galpones", "Close the sheds"), money(-0.19) + " " + DOWN + " " + op("USA", P15) + " " + op("CHI", N15), "base = 65"),
       O(("Etiquetar más rápido", "Label faster"), money(0.27) + " " + UP + " " + op("CHI", P15) + " " + tidea("mdr_vnm_tariff_wall", 540), "base = 35")], pic=FAC)
    E(21, ("Zapatillas para São Paulo", "Trainers for São Paulo"),
      ("Al año y medio las ventas perdidas volvieron en dos tercios, repartidas entre cuarenta puertos. La otra parte está en un depósito de Dong Nai, en talles para pies de Ohio.",
       "After a year and a half two thirds of the lost sales are back, spread over forty ports. The rest is in a warehouse in Dong Nai, in sizes for Ohio feet."),
      [O(("Seguir abriendo mercados", "Keep opening markets"), GROW + " " + op("BRA", P15) + " " + op("RAJ", P15) + " " + pp(11), "base = 60"),
       O(("Volver a la mesa de Washington", "Go back to the table in Washington"), money(0.21) + " " + op("USA", P25) + " " + pp(-13), "base = 40")], pic=FAC)
    E(22, ("Pena de muerte por un banco", "The Death Penalty for a Bank"),
      ("Truong My Lan es condenada a muerte por la mayor estafa del sudeste asiático. La ley ofrece una salida: si devuelve tres cuartas partes, vive. Pide tiempo para vender la calle.",
       "Truong My Lan is sentenced to death for the biggest fraud in South-East Asia. The law offers a way out: if she returns three quarters, she lives. She asks for time to sell the street."),
      [O(("Darle tiempo", "Give her time"), money(0.47) + " " + stab(0.02), A),
       O(("Que se cumpla", "Carry it out"), stab(-0.03) + " " + pp(13) + " " + op("GER", N15) + " " + party(HARD, 0.03), "base = 10")], pic=COU, comment="Real: sentenced 11 April 2024; the death penalty for embezzlement was abolished in 2025.")
    E(23, ("La segunda cola", "The Second Queue"),
      ("Cerró un banco y a la semana hay cola en otros cinco. En Can Tho una jubilada saca sus ahorros, los cuenta en la vereda y vuelve a entrar a preguntar si puede dejarlos en una caja.",
       "One bank closed and within a week there are queues at five others. In Can Tho a pensioner takes out her savings, counts them on the pavement and goes back in to ask whether she may leave them in a box."),
      [O(("Garantizar todos los depósitos", "Guarantee every deposit"), money(-1.1) + " " + stab(0.05), "base = 70"),
       O(("Feriado bancario de diez días", "A ten-day bank holiday"), stab(-0.07) + " " + tidea("mdr_vnm_bad_debt", 1095) + " " + pp(-17), "base = 30")], pic=BAN)
    E(24, ("El tren llega a Vinh", "The Train Reaches Vinh"),
      ("Van trescientos kilómetros. Es puntual, silencioso y va medio vacío: el pasaje cuesta una semana de sueldo. Tokio recuerda con mucha cortesía la primera cuota.",
       "Three hundred kilometres are done. It is punctual, silent and half empty: a ticket costs a week's wages. Tokyo mentions the first instalment with great courtesy."),
      [O(("Terminarlo", "Finish it"), money(-1.7) + " " + tidea("mdr_vnmx_shinkansen", 3650) + " " + op("JAP", P25), "base = 55"),
       O(("Que Vinh sea la última estación", "Let Vinh be the last stop"), money(-0.31) + " " + stab(-0.03) + " " + op("JAP", N15), "base = 45")], pic=RAIL)
    E(25, ("El oro se escapa", "The Gold Slips Away"),
      ("El tael sube, el dong baja y por Moc Bai pasan motos con el asiento muy pesado. Las joyerías de la calle Ha Trung cambian dólares en la trastienda, que es la parte más grande.",
       "The tael rises, the dong falls and motorbikes with very heavy seats cross at Moc Bai. The jewellers of Ha Trung street change dollars in the back room, which is the larger part."),
      [O(("Vender reservas para calmarlo", "Sell reserves to calm it"), money(-0.33) + " " + stab(0.02), "base = 55"),
       O(("Allanar la calle Ha Trung", "Raid Ha Trung street"), stab(-0.03) + " " + pp(11) + " " + DOWN, "base = 45")], pic=BAN)
    E(26, ("Los que vendieron", "Those Who Sold"),
      ("Cuatro años de título de propiedad: una de cada seis familias del delta vendió. Las fincas grandes rinden el doble y contratan a los antiguos dueños por día.",
       "Four years of title deeds: one family in six in the delta has sold. The big farms yield twice as much and hire the former owners by the day."),
      [O(("Poner un tope de hectáreas", "Set a limit on hectares"), stab(0.05) + " " + party(FRONT, 0.03) + " " + pp(-13), "base = 55"),
       O(("El campo se moderniza así", "This is how farming modernises"), GROW + " " + money(0.23) + " " + stab(-0.05) + " " + party(HARD, 0.04), "base = 45")], pic=PRO)
    E(27, ("El juicio de los de Dong Tam", "The Trial of the Dong Tam Villagers"),
      ("Veintinueve acusados, casi todos parientes. La fiscalía pide dos penas de muerte. En la sala proyectan un documental de la policía y no dejan entrar a las esposas.",
       "Twenty-nine defendants, almost all related. The prosecution asks for two death sentences. A police documentary is shown in court and the wives are not let in."),
      [O(("Dictar las dos penas", "Hand down both sentences"), stab(-0.02) + " " + pp(17) + " " + party(HARD, 0.03) + " " + op("GER", N15), A),
       O(("Abrir el expediente del mapa", "Open the file on the map"), DOWN + " " + stab(0.04) + " " + pp(-23), "base = 10")], pic=COU, comment="Real: September 2020.")
    E(28, ("La pista y el arrozal", "The Runway and the Paddy"),
      ("Los ingenieros midieron: cincuenta y nueve hectáreas nunca fueron del aeropuerto. El Ejército pide otro terreno, y otras cuarenta aldeas piden que también les midan.",
       "The surveyors have measured: fifty-nine hectares never belonged to the airfield. The army asks for another site, and forty more villages ask to be measured as well."),
      [O(("Medir las cuarenta", "Measure all forty"), stab(0.05) + " " + money(-0.17) + " " + DOWN + " " + party(REF, 0.03), "base = 60"),
       O(("Solo Dong Tam", "Only Dong Tam"), stab(-0.02) + " " + pp(13), "base = 40")], pic=NEG)
    E(29, ("La casa que se fue al río", "The House That Went into the River"),
      ("En An Giang, la orilla del Vam Nao se come catorce casas en una mañana. La dueña de la última había vendido arena a la misma draga, dos años antes, para pagar el techo.",
       "In An Giang the bank of the Vam Nao swallows fourteen houses in one morning. The owner of the last one had sold sand to the same dredger, two years before, to pay for the roof."),
      [O(("Cortar la exportación", "Stop the exports"), money(-0.21) + " " + op("SIN", N15) + " " + stab(0.02), A),
       O(("Mudar a los vecinos", "Move the residents"), money(-0.09) + " " + tidea("mdr_vnmx_sinking_banks", 1825), "base = 10")], pic="GFX_JAP_event_tottori_earthquake", comment="Real: April 2017; sand exports were banned that year.")
    E(30, ("Después del Tet", "After Tet"),
      ("Se comieron las gallinas y la gripe se repartió por cuarenta provincias. La OMS se enteró por un médico que llamó desde un teléfono público.",
       "The chickens were eaten and the flu spread over forty provinces. The WHO found out from a doctor who rang from a public telephone."),
      [O(("Contarlo todo, tarde", "Tell it all, late"), money(-0.31) + " " + "add_manpower = -4000 " + stab(-0.04) + " " + DOWN, "base = 65"),
       O(("Buscar al médico", "Look for the doctor"), "add_manpower = -9000 " + stab(-0.07) + " " + pp(9) + " " + op("USA", N15), "base = 35")], pic=PRO)
    E(31, ("Quebró otro", "Somebody Else Went Under"),
      ("Una helada en Minas Gerais y el café vuelve a valer. Dak Lak es otra vez el segundo del mundo, con la moto recomprada y el agua del subsuelo tres metros más abajo.",
       "A frost in Minas Gerais and coffee is worth something again. Dak Lak is once more second in the world, with the motorbike bought back and the groundwater three metres lower."),
      [O(("Plantar más", "Plant more"), money(0.29) + " " + GROW + " " + tidea("mdr_vnm_saltwater", 365), "base = 50"),
       O(("Guardar para la próxima", "Save for the next time"), money(0.17) + " " + stab(0.03), "base = 50")], pic=FAC)
    E(32, ("Socio y vecino", "Partner and Neighbour"),
      ("Luang Prabang da luz y dividendos. En Ben Tre el agua de la canilla sale salada desde enero, y el gobernador pregunta si los dividendos se pueden beber.",
       "Luang Prabang gives power and dividends. In Ben Tre the tap water has been salty since January, and the governor asks whether dividends can be drunk."),
      [O(("Usar la silla para pedir agua", "Use the seat to ask for water"), "add_to_variable = { mdr_food_stock = 13 } " + op("LAO", N15) + " " + stab(0.02) + " " + money(-0.09), "base = 55"),
       O(("Repartir tanques y cobrar", "Hand out tanks and collect"), money(0.23) + " " + stab(-0.03), "base = 45")], pic=POW)
    E(33, ("Una carta desde Hanói", "A Letter from Hanoi"),
      ("Vietnam pide un tratado de defensa. El Pentágono tarda un rato en responder porque alguien busca, en el archivo, el anterior.",
       "Vietnam asks for a defence treaty. The Pentagon takes a while to answer because someone is looking in the archive for the last one."),
      [O(("Firmar la garantía", "Sign the guarantee"), op("VIE", P50) + " give_guarantee = VIE " + pp(-23) + " " + back(57, 6), "base = 40", trig=HERE),
       O(("Armas sí, tratado no", "Arms yes, treaty no"), op("VIE", P15) + " " + here("mdr_vnmx_arms_yes", 1460) + " " + back(58, 6), "base = 60")], pic=LET)
    E(34, ("Ciento sesenta kilómetros", "A Hundred and Sixty Kilometres"),
      ("Vietnam abre la puerta a los estadounidenses. En Kunming guardan los mapas de febrero de 1979, con las rutas marcadas en rojo hasta Lang Son.",
       "Vietnam is opening the door to the Americans. In Kunming they still keep the maps of February 1979, with the roads marked in red as far as Lang Son."),
      [O(("Cerrar la frontera a los camiones", "Close the border to lorries"), op("VIE", N25) + " " + here("mdr_vnmx_closed_border", 900), "base = 65", trig=HERE),
       O(("Maniobras y un reclamo", "Manoeuvres and a claim"), op("VIE", N25) + " " + ws(0.05) + " " + WAR + " " + here("mdr_vnmx_closed_border", 540), "base = 5", trig=HERE),
       O(("Ofrecer algo mejor", "Offer something better"), op("VIE", P15) + " " + pp(-19) + " " + money(-0.43), "base = 30", trig=HERE)], pic=SOL)
    E(36, ("Doscientas páginas a favor", "Two Hundred Pages in Favour"),
      ("Los jueces de La Haya le dan la razón a Vietnam en casi todo y China no asistió ni piensa cumplir. En Ly Son compran el fallo impreso y lo ponen junto al altar.",
       "The judges in The Hague find for Vietnam on almost everything and China neither attended nor means to comply. On Ly Son they buy the printed ruling and place it by the altar."),
      [O(("Llevarlo a cada cumbre", "Take it to every summit"), pp(23) + " " + ws(0.03) + " " + op("CHI", N15) + " " + op("PHI", P25) + " " + op("JAP", P15), "base = 55"),
       O(("Guardarlo y negociar", "Put it away and negotiate"), op("CHI", P15) + " " + money(0.19) + " " + stab(-0.02), "base = 45")], pic=COU)
    E(37, ("Las viudas de Quang Nam", "The Widows of Quang Nam"),
      ("Hanói, que nunca había preguntado, pregunta por Phong Nhi. Seúl conoce bien el otro lado de esa carta: la escribe a Tokio desde hace setenta años.",
       "Hanoi, which had never asked, is asking about Phong Nhi. Seoul knows the other end of that letter well: it has been writing it to Tokyo for seventy years."),
      [O(("Pedir perdón y pagar", "Apologise and pay"), op("VIE", P50) + " " + stab(-0.03) + " " + pp(-13) + " " + back(59, 8), "base = 40", trig=HERE),
       O(("Lamentar lo ocurrido, sin detalles", "Regret what happened, without details"), op("VIE", N15) + " " + pp(7), "base = 60")], pic=LET)
    E(39, ("El botón verde de Hanói", "Hanoi's Green Button"),
      ("Vietnam votó contra nosotros. Sus aviones son nuestros, sus submarinos son nuestros y los tornillos de los dos también.",
       "Vietnam has voted against us. Its aircraft are ours, its submarines are ours and so are the screws in both."),
      [O(("Que los repuestos se demoren", "Let the spare parts be delayed"), op("VIE", N25) + " " + here("mdr_vnmx_no_screws", 1095), "base = 70", trig=HERE),
       O(("Olvidarlo: compra mucho", "Forget it: they buy a lot"), op("VIE", P15) + " " + pp(-9), "base = 30")], pic=UN)
    E(42, ("El Deepsea Metro no se mueve", "The Deepsea Metro Is Not Moving"),
      ("La perforadora vietnamita sigue abajo pese a la advertencia. La Marina china ofrece tres maneras de hacerla parar, ordenadas por ruido.",
       "The Vietnamese drill is still going down despite the warning. The Chinese navy offers three ways of stopping it, in order of noise."),
      [O(("Rodearla con pesqueros", "Surround it with fishing boats"), op("VIE", N25) + " " + here("mdr_vnm_cable_cut", 900), "base = 65", trig=HERE),
       O(("Tomar un puesto de las Spratly", "Seize a Spratly outpost"), op("VIE", N25) + " " + ws(0.03) + " " + WAR + " " + back(60, 10), "base = 5", trig=HERE),
       O(("Proponer explotarlo a medias", "Propose sharing it"), op("VIE", P15) + " " + money(0.11) + " " + pp(-13), "base = 30", trig=HERE)], pic=OIL)
    E(43, ("Las madres de Gac Ma", "The Mothers of Gac Ma"),
      ("El primer curso que estudió el arrecife en el manual escribe a las familias. Hay una carta para cada uno. La embajada china pregunta si el aniversario será muy grande.",
       "The first class to study the reef in the textbook writes to the families. There is a letter for each man. The Chinese embassy asks whether the anniversary will be a large one."),
      [O(("Muy grande", "Very large"), ws(0.04) + " " + op("CHI", N15) + " " + stab(0.02), "base = 50"),
       O(("Una corona en Cam Ranh, al amanecer", "A wreath at Cam Ranh, at dawn"), stab(0.02) + " " + pp(7), "base = 50")], pic=SOL)
    E(44, ("La aduana de Vinh Xuong", "The Vinh Xuong Customs Post"),
      ("Las barcazas camboyanas esperan nueve días en la frontera vietnamita. El arroz fermenta y un exportador de Kampong Cham propone una bebida.",
       "Cambodian barges wait nine days at the Vietnamese border. The rice is fermenting and an exporter in Kampong Cham suggests a drink."),
      [O(("Sacar a los chinos de Ream", "Get the Chinese out of Ream"), op("CHI", N25) + " " + op("VIE", P25) + " " + pp(-19), "base = 25"),
       O(("Cavar una salida propia", "Dig a way out of our own"), op("VIE", N25) + " " + op("CHI", P25) + " " + money(-0.17), "base = 75")], pic="GFX_letter_event")
    E(45, ("Un canal con dos sillas", "A Canal with Two Chairs"),
      ("Hanói quiere pagar la mitad del canal y tener una llave de las compuertas. Pekín quiere pagarlo todo y no pide llave; pide cincuenta años de peaje.",
       "Hanoi wants to pay half the canal and hold one key to the gates. Beijing wants to pay for all of it and asks for no key; it asks for fifty years of tolls."),
      [O(("Las dos sillas", "The two chairs"), op("VIE", P50) + " " + op("CHI", N15) + " " + money(0.29) + " " + back(61, 9), "base = 40", trig=HERE),
       O(("El peaje", "The tolls"), op("CHI", P25) + " " + op("VIE", N15), "base = 60")], pic=NEG)
    E(46, ("Menos agua, menos barcos", "Less Water, Fewer Ships"),
      ("El primer tramo ya lleva agua. En Chau Doc el río baja veinte centímetros antes de tiempo y el puerto de Cai Mep pierde clientes que nunca se quejaron.",
       "The first stretch already carries water. At Chau Doc the river drops twenty centimetres early and the port of Cai Mep loses customers who never complained."),
      [O(("Más compuertas de nuestro lado", "More gates on our side"), money(-0.23) + " " + tidea("mdr_vnm_delta_dikes", 1825), "base = 65"),
       O(("Bajar las tarifas del puerto", "Cut the port fees"), money(-0.11) + " " + op("CBD", P15) + " " + tidea("mdr_vnm_saltwater", 540), "base = 35")], pic=NEG)
    E(47, ("Las torres de Mytel", "The Mytel Towers"),
      ("Los generales birmanos dieron un golpe y Mytel paga sus sueldos. La gente rompe los chips en la calle y la guerrilla voló ya trescientas antenas, con número de serie vietnamita.",
       "The Burmese generals have staged a coup and Mytel pays their wages. People snap their SIM cards in the street and the guerrillas have already blown up three hundred masts with Vietnamese serial numbers."),
      [O(("Quedarse callados y reparar", "Stay quiet and repair"), money(-0.29) + " " + op("BRM", P15) + " " + op("USA", N15), A),
       O(("Vender y salir de Rangún", "Sell up and leave Yangon"), money(-0.41) + " " + op("BRM", N25) + " " + op("USA", P15) + " " + pp(9), "base = 10")], pic="GFX_generic_soldiers", comment="Real: coup of 1 February 2021.")
    E(48, ("El casino de Kandal", "The Kandal Casino"),
      ("Los que cruzaron cuentan que quedan miles, en edificios con rejas del lado de adentro. Muchos fueron con una oferta de trabajo en informática; a uno lo vendieron tres veces.",
       "Those who crossed say that thousands remain, in buildings barred on the inside. Many went with an offer of computer work; one was sold three times."),
      [O(("Negociar con Phnom Penh, edificio por edificio", "Negotiate with Phnom Penh, building by building"), pp(-13) + " " + stab(0.03) + " " + op("CBD", P15), A),
       O(("Mandar un equipo sin uniforme", "Send a team out of uniform"), stab(0.04) + " " + ws(0.02) + " " + op("CBD", N25) + " army_experience = 7", "base = 10")], pic=MIG)
    E(49, ("Aviones que nadie pagó", "Aircraft Nobody Paid For"),
      ("Vietnam compra armas rusas con las ganancias de un pozo en Nenetsia. No pasó un dólar por ningún banco, así que la ley de 2017 no sabe por dónde empezar.",
       "Vietnam is buying Russian arms with the profits of a well in Nenetsia. Not a dollar went through any bank, so the 2017 law does not know where to begin."),
      [O(("Mirar para otro lado", "Look the other way"), op("VIE", P15) + " " + pp(-9), "base = 75"),
       O(("Sancionar a la petrolera", "Sanction the oil company"), op("VIE", N25) + " " + here("mdr_vnmx_oil_sanction", 1095), "base = 20", trig=HERE),
       O(("Sanciones secundarias", "Secondary sanctions"), "mdr_sec_start = yes " + op("VIE", N25), "base = 3", trig=HERE)], pic=OIL)
    E(50, ("Un nombre para la caja 4.107", "A Name for Box 4,107"),
      ("El laboratorio encuentra la primera coincidencia: un maestro de Thai Binh, dieciocho años. Su madre recibe la carta y pregunta si además encontraron el reloj.",
       "The laboratory finds its first match: a teacher from Thai Binh, aged eighteen. His mother gets the letter and asks whether they found the watch as well."),
      [O(("Analizar también a los del otro bando", "Test those of the other side too"), stab(0.05) + " " + op("USA", P15) + " " + money(-0.07) + " " + party(HARD, -0.02), "base = 45"),
       O(("Seguir con los nuestros", "Carry on with our own"), stab(0.03) + " " + ws(0.02), "base = 55")], pic=LET)
    E(51, ("Dos hospitales, después nueve", "Two Hospitals, Then Nine"),
      ("La gripe de extranjeros ya habla vietnamita. Bach Mai no recibe a nadie, los hoteles se vaciaron igual y la OMS pide ver las fichas.",
       "The foreigners' flu speaks Vietnamese by now. Bach Mai is taking nobody, the hotels emptied anyway and the WHO is asking to see the charts."),
      [O(("Abrir las fichas", "Open the charts"), "add_manpower = -3000 " + money(-0.27) + " " + stab(-0.03) + " " + op("USA", P15), "base = 75"),
       O(("Decir que se perdieron", "Say they were lost"), "add_manpower = -9000 " + stab(-0.07) + " " + op("USA", N15), "base = 25")], pic=PRO)
    E(52, ("Saigón, agosto de 2021", "Saigon, August 2021"),
      ("La variante Delta no espera al quinto contacto. El Ejército reparte arroz en Binh Tan, los hornos no dan abasto y cientos de miles de obreros vuelven a sus aldeas en moto, con el gallo en la canasta.",
       "The Delta variant does not wait for the fifth contact. The army hands out rice in Binh Tan, the crematoria cannot keep up and hundreds of thousands of workers ride home to their villages, with the cockerel in the basket."),
      [O(("Dejar de contar ceros y vacunar", "Stop counting zeros and vaccinate"), "add_manpower = -11000 " + money(-0.23) + " " + stab(0.02) + " " + GROW, A),
       O(("Encerrar hasta el cero", "Lock down until zero"), "add_manpower = -7000 " + stab(-0.07) + " " + money(-0.61), "base = 10")], pic=MIG, comment="Real: zero-Covid was dropped with Resolution 128 on 11 October 2021.")
    E(53, ("El número que falta", "The Missing Number"),
      ("El comité quiere la eficacia y la empresa manda los anticuerpos. Hay cien millones de dosis posibles y ninguna firma. En Hanói hay quien ya se la puso y se siente bien.",
       "The committee wants efficacy and the company sends antibodies. A hundred million doses are possible and there is not one signature. In Hanoi some have already had it and feel fine."),
      [O(("Sin número no hay firma", "No number, no signature"), DOWN + " " + money(-0.09) + " " + stab(0.01), A),
       O(("Aprobarla para julio", "Approve it by July"), stab(0.03) + " " + UP + " " + "add_manpower = -4000 " + pp(13), "base = 10")], pic=COU)
    E(54, ("Un vuelo desde San José", "A Flight from San Jose"),
      ("Llegan setenta exiliados de California con incienso, y una bandera amarilla que la aduana no sabe si está prohibida doblada. Un coronel retirado del Norte los espera en la reja con agua.",
       "Seventy exiles arrive from California with incense, and a yellow flag which customs is not sure is forbidden when folded. A retired colonel from the North waits at the gate with water."),
      [O(("Dejar pasar la bandera doblada", "Let the folded flag through"), stab(0.04) + " " + money(0.17) + " " + op("USA", P15) + " " + party(HARD, -0.03), "base = 45"),
       O(("El incienso sí, la bandera no", "Incense yes, flag no"), stab(0.02) + " " + pp(7) + " " + money(0.07), "base = 55")], pic=NEG)
    E(55, ("Thanh Phong lee el diario", "Thanh Phong Reads the Paper"),
      ("En la aldea vive una mujer que estaba esa noche. El director de la universidad dice que el perdón también se enseña; una diplomática jubilada, que hay otros candidatos.",
       "In the village lives a woman who was there that night. The university's director says forgiveness can be taught too; a retired diplomat, that there are other candidates."),
      [O(("Buscar otro presidente", "Find another chairman"), stab(0.02) + " " + pp(7) + " " + op("USA", N15), A),
       O(("Invitarlo a Thanh Phong", "Invite him to Thanh Phong"), stab(-0.02) + " " + op("USA", P25) + " " + party(LIB, 0.02), "base = 10")], pic=LET, comment="Real: replaced in 2017.")
    E(56, ("Las caobas eran otra cosa", "The Mahoganies Were Something Else"),
      ("Los árboles nuevos no son los que decía el contrato, sino una especie más barata. La madera de los viejos no figura en ningún depósito y en la calle Nguyen Chi Thanh da el sol de lleno.",
       "The new trees are not the ones in the contract but a cheaper kind. The timber from the old ones is not listed in any depot and on Nguyen Chi Thanh street the sun beats straight down."),
      [O(("Castigar y replantar", "Punish and replant"), DOWN + " " + money(-0.07) + " " + stab(0.02), "base = 70"),
       O(("Son árboles", "They are trees"), stab(-0.04) + " " + party(LIB, 0.03) + " " + tidea("mdr_vnmx_hot_streets", 1825), "base = 30")], pic=PRO)
    E(57, ("La garantía", "The Guarantee"),
      ("Washington firma. En la cena, el embajador y el ministro descubren que en 1968 estuvieron a once kilómetros. Los dos dicen que hacía calor.",
       "Washington signs. At dinner the ambassador and the minister discover that in 1968 they were eleven kilometres apart. Both say that it was hot."),
      [O(("Brindar", "Drink to it"), tidea("mdr_vnmx_guarantee", 3650) + " " + stab(0.03) + " " + op("USA", P25), ONE)], pic=NEG)
    E(58, ("Armas sí, tratado no", "Arms Yes, Treaty No"),
      ("Los noes ya se quemaron y la respuesta es una lista de precios. En el ministerio alguien busca si quedó copia.",
       "The noes have already been burnt and the reply is a price list. At the ministry somebody is checking whether a copy survives."),
      [O(("Comprar lo que haya", "Buy what there is"), money(-0.37) + " army_experience = 15 " + pp(-7), "base = 50"),
       O(("Volver a escribir los noes", "Write out the noes again"), "add_ideas = mdr_vnm_four_nos " + pp(-19) + " " + op("CHI", P15), "base = 50")], pic=LET)
    E(59, ("Destapan la lápida", "The Gravestone Is Uncovered"),
      ("Un ministro coreano se arrodilla en Ha My. Dos albañiles sacan las flores de loto con agua y debajo el texto está intacto. Lo lee en voz alta una mujer que entonces tenía ocho años.",
       "A Korean minister kneels at Ha My. Two masons take off the lotus flowers with water and underneath the text is intact. It is read aloud by a woman who was eight at the time."),
      [O(("Aceptar las disculpas", "Accept the apology"), stab(0.05) + " " + money(0.11) + " " + op("KOR", P50) + " " + pp(13), ONE)], pic=NEG)
    E(60, ("Se perdió un puesto", "An Outpost Is Lost"),
      ("La radio del arrecife dejó de contestar a las cinco. A las siete hay otra bandera. El Politburó está reunido y el pozo, por ahora, sigue dando gas.",
       "The reef's radio stopped answering at five. At seven there is another flag. The Politburo is in session and the well, for now, still gives gas."),
      [O(("Sacar la perforadora", "Withdraw the rig"), ws(-0.04) + " " + stab(-0.05) + " " + op("CHI", P15) + " " + money(-0.31), "base = 65"),
       O(("Movilizar", "Mobilise"), ws(0.09) + " " + stab(0.02) + " army_experience = 13 " + tidea("mdr_vnm_maritime_war_economy", 1095), "base = 35")], pic=SOL)
    E(61, ("La mesa de las compuertas", "The Table of the Gates"),
      ("Phnom Penh acepta. La primera reunión dura once horas y decide cuánta agua pasa en marzo. Nadie quedó contento, que es como se sabe que el número está bien.",
       "Phnom Penh accepts. The first meeting lasts eleven hours and settles how much water flows in March. Nobody is happy, which is how one knows the number is right."),
      [O(("Firmar por cien años", "Sign for a hundred years"), op("CBD", P25) + " " + stab(0.03) + " " + tidea("mdr_vnm_live_with_water", 3650), ONE)], pic=NEG)

    I("mdr_vnmx_two_points", "debt", {"receiving_investment_cost_modifier": 0.07, "interest_rate_multiplier_modifier": 0.05}, "Dos puntos más", "Two Points More", "Lo que cuesta no contestar una carta.", "The price of not answering a letter.")
    I("mdr_vnmx_no_signature", "generic_civil_unrest", {"political_power_gain": -0.11, "productivity_growth_modifier": -0.003}, "Falta una firma", "A Signature Is Missing", "Vuelva el jueves.", "Come back on Thursday.")
    I("mdr_vnmx_berlin_chill", "embargo", {"trade_opinion_factor": -0.05, "political_power_gain": -0.03}, "Frío en Berlín", "A Chill in Berlin", "El acuerdo con Europa espera a que alguien explique la camioneta.", "The deal with Europe waits for someone to explain the van.")
    I("mdr_vnmx_own_atom", "nuclear_energy", {"energy_gain_multiplier": 0.07, "consumer_goods_factor": 0.01, "research_speed_factor": 0.013}, "Átomo propio", "An Atom of Our Own", "Los que aprendieron ruso ya no explican para qué.", "Those who learned Russian no longer have to explain why.")
    I("mdr_vnmx_not_one_day", "generic_protest", {"stability_factor": -0.06, "political_power_gain": -0.05}, "«Ni un día»", "«Not One Day»", "Está pintado en las persianas de Saigón a Phan Thiet.", "It is painted on the shutters from Saigon to Phan Thiet.")
    I("mdr_vnmx_shinkansen", "generic_train_tracks", {"productivity_growth_modifier": 0.009, "production_speed_buildings_factor": 0.04, "consumer_goods_factor": 0.02}, "Hanói-Saigón en cinco horas", "Hanoi to Saigon in Five Hours", "Antes eran treinta y dos, con gallinas.", "It used to be thirty-two, with chickens.")
    I("mdr_vnmx_sinking_banks", "water_crisis", {"stability_factor": -0.02, "mdr_food_production_factor": -0.03}, "Las orillas se hunden", "The Banks Are Sinking", "El delta baja y el mar no.", "The delta goes down and the sea does not.")
    I("mdr_vnmx_arms_yes", "generic_military_industry", {"experience_gain_army_factor": 0.05, "air_attack_factor": 0.03}, "Catálogo estadounidense", "The American Catalogue", "Con garantía de fábrica y de ninguna otra clase.", "With a factory guarantee and no other kind.")
    I("mdr_vnmx_closed_border", "migration_close_borders", {"trade_opinion_factor": -0.13, "consumer_goods_factor": 0.03, "productivity_growth_modifier": -0.007}, "Frontera china cerrada", "Chinese Border Closed", "Seis mil camiones de sandías en Lang Son.", "Six thousand lorries of watermelons at Lang Son.")
    I("mdr_vnmx_no_screws", "lack_of_fuel", {"air_attack_factor": -0.07, "army_org_factor": -0.03}, "Sin tornillos rusos", "No Russian Screws", "Un Su-30 vuela con piezas de otros dos.", "One Su-30 flies on parts from two others.")
    I("mdr_vnmx_oil_sanction", "oil_profits", {"trade_opinion_factor": -0.05, "production_factory_efficiency_gain_factor": -0.03}, "Petrolera sancionada", "Oil Company Sanctioned", "Rusvietpetro busca un contador discreto.", "Rusvietpetro is looking for a discreet accountant.")
    I("mdr_vnmx_hot_streets", "economy_housing", {"stability_factor": -0.01, "mdr_pollution_factor": 0.03}, "Calles sin sombra", "Streets without Shade", "Tres grados más, y se nota en la moto.", "Three degrees more, and on a motorbike you notice.")
    I("mdr_vnmx_guarantee", "generic_partnership", {"army_defence_factor": 0.07, "stability_factor": 0.02, "receiving_investment_cost_modifier": -0.04}, "Garantía de Washington", "Washington's Guarantee", "Firmada con la misma lapicera que otras cosas.", "Signed with the same pen as other things.")
    m.write_events("mdr_vietnam_ramas_events")
    m.write_ideas("mdr_vietnam_ramas_ideas")
    m.write_loc("mdr_vietnam_ramas")
    m.check_sprites()
