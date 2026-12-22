# Structure of the Pakistan tree (runs last): forks, joins, shortcuts and dead ends. Helpers: herramientas/arbol_comun.py.
import arbol_comun
arbol_comun.install(globals(), "pak", "PAK")

# ================================================================ repeated focuses
R("P80", add=[stab(0.02)])
drop("P40", "P80")    # Karachi operation, also B22A
drop("A7", "A5")      # major non-NATO ally, also D3
drop("D4", "D3")      # Coalition Support Fund, also A6
R("A16", add=[ev("mdr_pak.20")])
drop("D6", "D5")      # Salala, also A16
drop("C25")           # remittances, also D40
R("D40", add=[idea("mdr_pak_remittances")])
drop("C26")           # Roshan accounts, also D41
R("D41", add=[fx("mdr_pak_roshan")])
drop("K25")           # Karakoram Highway, also D11
drop("K26", "K23")    # Neelum-Jhelum, also E3
drop("K27")
drop("K17")           # Indus Waters Treaty, also E45
R("E45", add=[fx("mdr_pak_indus_suspension")])
drop("E34")           # basmati, also C23
drop("C21")           # cotton, also E33
drop("C47")           # Thar coal, also E12
drop("B26")
R("E12", add=[fx("mdr_pak_thar")])
drop("I35", "I3")     # Islamic banking, also C6
R("C6", add=[fx("mdr_pak_islamic_banking")])
drop("C8", "C7")      # circular debt, also E10
R("E10", add=[fx("mdr_pak_energy_crisis")])
drop("E16", "E12")    # CPEC power stations, also C34
drop("C36")
drop("K48")           # drones, also M24
drop("P71")           # women's protection act, also I12
drop("I44")           # northern tourism, also B37
drop("D13")           # security of the Chinese, also C40
drop("B25")           # Karachi shipyard, also M62

# ================================================================ P: politics
N("P95", "P2", "BRA_democracy_triumphant", [POL, STA], [stab(0.05), pp(-37), rmidea("mdr_pak_double_hat"), party(P_PPP, 0.04), party(P_PMLN, 0.04)],
  "Tres años y a los cuarteles", "Three Years and Back to Barracks", "La Corte le dio a Musharraf un plazo: octubre de 2002. Se cumple. En el comedor de oficiales nadie sabe qué se dice en estos casos.",
  "The Court gave Musharraf a deadline: October 2002. He keeps it. In the officers' mess nobody knows what one says on such occasions.", avail="date > 2002.3.1", ai=ALT, mutex=("P5",))
R("P7", pre="P6|P95")
R("P13", pre="P10 & P12")
N("P96", "P7", "accept_treaty", [POL], [pp(19), party(P_PPP, 0.04), corr_up(), flag("mdr_pak_nro"), fire(1, 800)],
  "El perdón de octubre de 2007", "The October 2007 Pardon", "La Ordenanza de Reconciliación Nacional borra ocho mil causas para que Benazir pueda volver. Son muchas causas para un solo regreso.",
  "The National Reconciliation Ordinance wipes out eight thousand cases so that Benazir can come home. That is a lot of cases for one homecoming.", avail="date > 2007.10.4", ai=60, cost=2)
N("P97", "P7", "Generic_Barricade", [POL], [pp(31), stab(-0.04), party(P_PMLQ, 0.05), corr_down()],
  "Que el exilio siga siendo exilio", "Let Exile Remain Exile", "Dos ex primeros ministros, uno en Dubái y otro en Yeda. Los aviones que intentan traerlos dan la vuelta en la pista.",
  "Two former prime ministers, one in Dubai and one in Jeddah. The planes that try to bring them back are turned round on the tarmac.", avail="date > 2007.9.10", ai=ALT, mutex=("P96",))
N("P99", "P96", "HK_police_department", [POL, INT], [flag("mdr_pak_h_bhutto"), pp(-19), stab(0.03), party(P_PPP, 0.09), fire(2, 60)],
  "Blindar la caravana de Benazir", "Armour Benazir's Convoy", "Karsaz ya dejó ciento ochenta muertos en octubre. Ella pide inhibidores, vidrios oscuros y una escolta que no elija el gobierno. Esta vez se le da todo.",
  "Karsaz already left a hundred and eighty dead in October. She asks for jammers, tinted glass and an escort the government does not choose. This time she gets everything.",
  avail="date > 2007.10.19 date < 2007.12.26", ai=ALT, cost=3)
N("P98", "P13", "focus_generic_democratic_asia", [POL, STA], [rmidea("mdr_pak_double_hat"), stab(0.05), pp(-29)],
  "Colgar el uniforme sin emergencia", "Take Off the Uniform without an Emergency", "Musharraf llamaba al uniforme su segunda piel. Se la saca antes del fallo, no después, y los jueces siguen en su lugar.",
  "Musharraf called the uniform his second skin. He sheds it before the ruling, not after, and the judges stay where they are.", avail="date > 2007.9.1", ai=ALT, mutex=("P14",))
R("P15A", pre="P14|P98", avail="date > 2008.2.18", add=[])
R("P15B", pre="P14|P98")
R("P16A", pre="P15A & P96|P97")
N("P100", "P13", "alg_judge", [POL, COR], [pp(27), stab(-0.04), idea("mdr_pak_pco_court")],
  "Jueces con juramento nuevo", "Judges under a New Oath", "Quien jura por la orden provisional conserva el despacho. Quien no, encuentra la cerradura cambiada. Sesenta magistrados aprenden cerrajería.",
  "Judges who swear by the provisional order keep their chambers. Those who do not find the lock changed. Sixty magistrates learn about locksmithing.", avail="date > 2007.11.3", ai=ALT, mutex=("P26",))
idea_def("mdr_pak_pco_court", "generic_repression", {"political_power_gain": 0.07, "stability_factor": -0.03, "corruption_cost_factor": 0.07},
         "Corte obediente", "Obedient Court", "Los fallos llegan impresos.", "The rulings arrive already printed.")
R("P27", pre="P26")
N("P101", "P27", "USA_Letter_of_Resignation", [POL], [pp(-13), corr_down(), party(P_PPP, -0.03), stab(0.03)],
  "Escribir la carta a Suiza", "Write the Letter to Switzerland", "La Corte exige pedir a Ginebra que reabra las cuentas del presidente. Son dos párrafos. Gilani tardó dos años en no escribirlos.",
  "The Court demands that Geneva be asked to reopen the president's accounts. It is two paragraphs. Gilani took two years not to write them.", avail="date > 2010.1.1", ai=ALT, mutex=("P28",))
R("P29", pre="P28|P101")
N("P102", "P16B", "elections_01", [POL], [party(P_PPP, 0.03), party(P_PMLN, 0.03), stab(0.02)],
  "Con dos partidos alcanza", "Two Parties Are Enough", "El servicio archiva la carpeta del capitán de cricket. Bhutto y Sharif llevan treinta años peleándose sin ayuda.",
  "The service shelves the cricket captain's file. The Bhuttos and the Sharifs have been fighting each other for thirty years without assistance.", avail="date > 2011.10.1", ai=ALT, mutex=("P18B",))
R("P19B", pre="P18B|P102")
N("P103", "P19B", "Pakistani_Army", [POL, MIL], [stab(0.03), pp(-23), exp(7)],
  "El bastón se entrega en fecha", "The Baton Is Passed on Time", "Un jefe del ejército que se jubila el día previsto. Los canales de televisión interrumpen la programación para contarlo.",
  "An army chief who retires on the appointed day. The television channels interrupt their programmes to report it.", avail="date > 2019.8.1", ai=ALT, mutex=("P20B",))
R("P21B", pre="P17B & P20B|P103")
N("P104", "P18C", "MEX_Defend_the_constitution", [POL, STA], [rmidea("mdr_pak_martial_law"), rmidea("mdr_pak_nsc_rule"), stab(0.07), pp(-43)],
  "Un general que convoca a votar", "A General Who Calls a Vote", "Ayub cayó, Yahya perdió medio país, Zia no bajó del avión. Este prefiere una quinta en Chak Shahzad y una fecha en el calendario.",
  "Ayub fell, Yahya lost half the country, Zia never got off the plane. This one prefers a farmhouse at Chak Shahzad and a date on the calendar.", avail="has_stability > 0.4", ai=ALT, mutex=("P19C",))
R("P20C", pre="P19C")
R("P25", pre="P22A|P23B|P20C|P104")
N("P105", "P21A", "generic_mail", [POL, STA], [party(P_PTI, 0.09), stab(-0.05), pp(23), opin("USA", "mdr_pak_rel_neg_15"), fire(3, 400)],
  "El cable cifrado", "The Cipher Cable", "Marzo de 2022: un primer ministro agita un papel en un acto y dice que lo quieren echar desde afuera. Después, nadie encuentra el papel.",
  "March 2022: a prime minister waves a sheet of paper at a rally and says a foreign power wants him out. Afterwards, nobody can find the paper.", ai=20)
R("P22A", pre="P17A|P21A")
R("P24A", pre="P19A")
R("P41", pre="P33|P35|P37", mutex=())
N("P106", "P64", "Generic_Secret_Meeting", [POL, STA], [stab(0.06), pp(-31), party(P_PTI, 0.03)],
  "Sentarse con Imran", "Sit Down with Imran", "Sin cámaras, en una casa de Bani Gala con olor a perro mojado. Se acuerda una fecha electoral y que nadie queme nada.",
  "No cameras, in a house at Bani Gala that smells of wet dog. An election date is agreed, and that nobody will burn anything.", avail="date > 2022.11.3", ai=ALT, mutex=("P65",))
R("P56", pre="P55|P52")
N("P107", "P56", "Focus_Dice_Roll", [POL], [pp(29), stab(-0.05), party(P_PTI, 0.05), flag("mdr_pak_form47"), fire(4, 210)],
  "El Formulario 47", "Form 47", "En las mesas ganó uno; en la planilla consolidada, otro. Entre las dos hojas hubo una noche sin teléfonos celulares.",
  "One candidate won at the polling stations; another on the consolidated sheet. Between the two pages lay a night without mobile phones.", avail="date > 2024.2.9", ai=25)
N("P108", "P56", "goal_JAP_ballot_simulation", [POL, STA], [stab(0.05), pp(-37), corr_down(), party(P_PTI, 0.07)],
  "El Formulario 45", "Form 45", "Se publica el acta de cada mesa, con la firma de cada fiscal. Varios ministros descubren que son diputados suplentes de sí mismos.",
  "Every polling station's return is published, signed by every agent. Several ministers discover they never actually won.", avail="date > 2024.2.9", ai=ALT, mutex=("P107",))
N("P109", "P107|P108", "Focus_Parliament_Constitution", [POL], [pp(33), stab(-0.02), fx("mdr_pak_judicial_activism")],
  "La enmienda 26, a las cinco de la mañana", "The 26th Amendment, at Five in the Morning", "Octubre de 2024: el Parlamento decide quién elige al presidente de la Corte. Los últimos votos llegan de madrugada y en autos ajenos.",
  "October 2024: Parliament decides who picks the chief justice. The last votes arrive before dawn, in other people's cars.", avail="date > 2024.10.20", ai=25)
R("P93", pre="P92|P91")
R("P94", pre="P93")
R("P46", pre="P44|P33")
R("P47", pre="P44|P45")
R("P52", pre="P51|P35")
R("P74", pre="P73")
R("P82", pre="P81")
R("P31", pre="P30")

# ================================================================ N: nuclear
N("N50", "N1", "nuclear_banned_1", [POL, MIL], [stab(0.03), pp(-27), opin("USA", "mdr_pak_rel_25"), idea("mdr_pak_civil_button")],
  "El botón en manos civiles", "A Civilian Finger on the Button", "La llave pasa de Rawalpindi a la oficina del primer ministro. Queda a doce kilómetros y a medio siglo de distancia.",
  "The key moves from Rawalpindi to the prime minister's office. It is twelve kilometres and half a century away.", avail="date > 2000.2.1", ai=ALT, mutex=("N3",))
idea_def("mdr_pak_civil_button", "non_nuclear_power", {"stability_factor": 0.03, "political_power_gain": 0.05, "army_org_factor": -0.02},
         "Comando nuclear civil", "Civilian Nuclear Command", "Los generales informan. A veces, antes.", "The generals report. Sometimes beforehand.")
R("N4", pre="N3|N50")
R("N8", pre="N3|N50")
R("N34", pre="N3|N50")
R("N6A", add=[fire(5, 1300)])
N("N51", "N6B", "Generic_Secret_Meeting", [POL, FOR], [pp(17), party(P_JI, 0.03), opin("USA", "mdr_pak_rel_neg_15"), fire(6, 1830)],
  "Un perdón por televisión", "A Pardon on Television", "4 de febrero de 2004: Khan pide disculpas en inglés, el idioma que menos entiende su público. Al día siguiente está perdonado y encerrado en su casa.",
  "4 February 2004: Khan apologises in English, the language his public understands least. The next day he is pardoned and locked up at home.", avail="date > 2004.2.4", ai=35)
N("N52", "N6B", "icc_justice_court", [POL, FOR], [stab(-0.05), opin("USA", "mdr_pak_rel_50"), pp(-29), party(P_JI, 0.05), rmidea("mdr_pak_sanctions_1998")],
  "Sentarlo frente a Viena", "Put Him in Front of Vienna", "Los inspectores del OIEA preguntan durante nueve días. Afuera, la gente reza por el padre de la bomba.",
  "The IAEA inspectors ask questions for nine days. Outside, people pray for the father of the bomb.", avail="date > 2004.2.4", ai=ALT, mutex=("N51",))
R("N7", pre="N51|N52")
R("N12", pre="N10")
R("N15", pre="N11|N14 & N10")
R("N21", pre="N19 & N20")
N("N53", "N19", "nuclear_science", [POL, FOR], [opin("USA", "mdr_pak_rel_25"), opin("RAJ", "mdr_pak_rel_15"), money(0.09), pp(-19), idea("mdr_pak_minimum_deterrence")],
  "Con las que hay alcanza", "What We Have Is Enough", "Un arsenal que crece cada año necesita más guardias, más túneles y más suerte. Se congela la cuenta y se le avisa al vecino.",
  "An arsenal that grows every year needs more guards, more tunnels and more luck. The count is frozen and the neighbour is told.", avail="date > 2011.1.1", ai=ALT, mutex=("N21",))
R("N40", pre="N15|N42 & N21|N53")
N("N54", "N14", "focus_generic_financial_agreement", [FOR, MIL], [fire(7, 5, to="SAU"), pp(-7)],
  "Un paraguas para Riad", "An Umbrella for Riyadh", "En los setenta los saudíes pagaron parte de la cuenta. Nunca hubo recibo, pero en Riad guardan memoria de los precios.",
  "In the seventies the Saudis paid part of the bill. There was never a receipt, but in Riyadh they remember the prices.", avail="date > 2015.4.1", ai=8)
R("N41", pre="N7")
R("N33", pre="N30|N31")
R("N38", pre="N37")

# ================================================================ K: Kashmir and India
R("K6", pre="K5")
R("K8", pre="K6|K30")
N("K50", "K7", "USA_CHI_research_treaty", [FOR, STA], [fire(8, 7, to="RAJ"), pp(-23)],
  "Firmar el borrador", "Sign the Draft", "Fronteras que no se mueven pero dejan de importar, autogobierno, menos soldados y una comisión conjunta. Faltan dos firmas y sobra una crisis de jueces.",
  "Borders that do not move but stop mattering, self-rule, fewer soldiers and a joint commission. Two signatures are missing and a judges' crisis is in the way.", avail="date > 2007.1.1 date < 2008.11.26", ai=ALT)
N("K51", "K7", "Generic_Pawns", [FOR, POL], [pp(19), ws(0.02), rmidea("mdr_pak_four_point")],
  "Guardarlo en un cajón", "Put It in a Drawer", "Los enviados se despiden en un hotel de Bangkok con un texto casi terminado. El cajón donde quedó todavía existe.",
  "The envoys say goodbye in a Bangkok hotel with an almost finished text. The drawer it ended up in still exists.", avail="date > 2007.3.9", ai=25, mutex=("K50",))
N("K52", "K9", "Generic_Tear_Paper", [ECO, FOR], [pp(11), party(P_JI, 0.02), stab(0.01)],
  "Una nación casi más favorecida", "Almost Most Favoured Nation", "El gabinete aprueba el comercio con India. Nadie firma el decreto. Pasan los años y la noticia sigue siendo que está por firmarse.",
  "The cabinet approves trade with India. Nobody signs the decree. Years go by and the news is still that it is about to be signed.", avail="date > 2011.11.2", ai=30, mutex=("K10",))
R("K10", ai=6)
N("K53", "K13", "accept_treaty", [FOR, STA], [stab(0.04), pp(29), opin("RAJ", "mdr_pak_rel_25"), opin("USA", "mdr_pak_rel_15"), flag("mdr_pak_pilot_back")],
  "Devolver al piloto", "Send the Pilot Home", "El 1 de marzo de 2019 un piloto indio cruza a pie el portón de Wagah. Dijo que el té era fantástico. Es la parte de la guerra que todos recuerdan.",
  "On 1 March 2019 an Indian pilot walks across the gate at Wagah. He had said the tea was fantastic. It is the part of the war everybody remembers.", avail="date > 2019.2.28", ai=35)
N("K54", "K13", "Generic_Execution", [FOR, MIL], [ws(0.07), stab(-0.04), opin("RAJ", "mdr_pak_rel_neg_50"), opin("USA", "mdr_pak_rel_neg_25"), thr(4)],
  "Un prisionero vale más que un gesto", "A Prisoner Is Worth More than a Gesture", "India apunta nueve misiles. Islamabad oscurece las pistas y espera la noche. El té se enfría.",
  "India aims nine missiles. Islamabad blacks out its runways and waits for nightfall. The tea goes cold.", avail="date > 2019.2.28", ai=ALT, mutex=("K53",))
R("K15", pre="K53|K14")
R("K40", pre="K2B|K12|K54")
R("K16", pre="K15 & K47")
N("K55", "K16", "nuclear_bull", [MIL, FOR], [stab(0.05), pp(31), opin("USA", "mdr_pak_rel_25"), exp(9)],
  "Diez de mayo, cinco de la tarde", "Ten May, Five in the Afternoon", "Cuatro días de drones y misiles terminan con dos llamadas entre generales. Las dos capitales reparten dulces por la misma victoria.",
  "Four days of drones and missiles end with two phone calls between generals. Both capitals hand out sweets for the same victory.", avail="date > 2025.5.9", ai=35)
N("K56", "K29", "a_land_of_mountains", [MIL, STA], [stab(0.04), money(0.07), rmidea("mdr_pak_siachen"), fire(9, 5, to="RAJ")],
  "Bajar del glaciar", "Come Down from the Glacier", "Abril de 2012: una avalancha en Gayari sepulta a ciento cuarenta hombres. En Siachen murieron más por la montaña que por las balas.",
  "April 2012: an avalanche at Gayari buries a hundred and forty men. On Siachen the mountain has killed more than bullets have.", avail="date > 2012.4.7", ai=6)
R("K34", pre="K33|K50")
N("K57", "K43", "elections_01", [FOR, STA], [stab(0.07), pp(-31), opin("RAJ", "mdr_pak_rel_25"), opin("ENG", "mdr_pak_rel_25"), opin("USA", "mdr_pak_rel_25")],
  "El plebiscito que se prometió en 1948", "The Plebiscite Promised in 1948", "Se ganó la guerra y ahora se pregunta. La boleta trae una tercera opción que nadie en Islamabad quería imprimir.",
  "The war is won and now the question is asked. The ballot carries a third option nobody in Islamabad wanted to print.", ai=ALT, mutex=("K44",))
R("K45", pre="K44|K57")
R("K22", pre="K21")
R("K33", pre="K15|K55")

# ================================================================ A: Afghanistan and terrorism
N("A60", "A4B", "ExpandTrade", [ECO, FOR], [money(-0.11), stab(-0.05), idea("mdr_pak_defiant"), party(P_JI, 0.07)],
  "La cuenta de decir que no", "The Bill for Saying No", "El FMI cierra la valija, los fletes suben y en Peshawar nadie encuentra un dólar. En la mezquita de al lado, en cambio, todos los días es viernes.",
  "The IMF closes its briefcase, freight rates rise and nobody in Peshawar can find a dollar. At the mosque next door, though, every day is Friday.", ai=10)
idea_def("mdr_pak_defiant", "embargo", {"resource_export_multiplier_modifier": -0.09, "foreign_influence_defense_modifier": 0.13, "receiving_investment_cost_modifier": 0.11},
         "Solos contra Washington", "Alone against Washington", "Hay orgullo en todas las esquinas y nafta en ninguna.", "There is pride on every corner and petrol on none.")
N("A61", "A60", "islamic_emirate_of_syria1", [FOR, INT], [ws(0.05), stab(-0.05), opin("USA", "mdr_pak_rel_neg_50"), infl("PAK", "AFG", 7.3), thr(4), fire(10, 700)],
  "Un refugio para Kandahar", "A Refuge for Kandahar", "La dirección talibán se muda a Quetta sin esconderse. Los vecinos alquilan la planta alta.",
  "The Taliban leadership moves to Quetta without bothering to hide. The neighbours let out the top floor.", ai=8)
N("A62", "A60", "accept_treaty", [FOR, INT], [opin("USA", "mdr_pak_rel_25"), pp(23), infl("PAK", "AFG", 4.1), rmidea("mdr_pak_defiant")],
  "Entregar a los árabes, salvar al Emirato", "Hand Over the Arabs, Save the Emirate", "Un avión lleno de invitados sale de Kandahar de noche. Quien firmó la lista jura que era por hospitalidad.",
  "A plane full of guests leaves Kandahar at night. Whoever signed the list swears it was a matter of hospitality.", ai=10, mutex=("A61",))
N("A63", "A8", "forceful_treaty", [MIL, INT], [exp(11), stab(-0.03), pp(17), money(-0.07)],
  "No firmar con los comandantes", "No Deals with the Commanders", "En el campo de fútbol de Miranshah iba a haber una ceremonia con guirnaldas. Hay artillería.",
  "There was going to be a ceremony with garlands on the football pitch at Miranshah. There is artillery instead.", avail="date > 2006.9.1", ai=ALT, mutex=("A9",))
R("A9", pre="A8|A62")
R("A10", pre="A9|A63|A61")
R("A14B", pre="A5|A60")
R("A11", pre="A10")
N("A64", "A15", "goal_JAP_newspaper_nowar", [POL, STA], [corr_down(), pp(-31), stab(-0.02), party(P_PTI, 0.03), opin("USA", "mdr_pak_rel_15")],
  "Publicar el informe de Abbottabad", "Publish the Abbottabad Report", "Trescientas páginas y doscientos testigos para concluir que un hombre vivió nueve años en el país y nadie se hizo la pregunta obvia.",
  "Three hundred pages and two hundred witnesses to conclude that a man lived in the country for nine years and nobody asked the obvious question.", avail="date > 2013.1.4", ai=ALT)
N("A65", "A15", "goal_JAP_newspaper_handcuffs", [POL, INT], [pp(19), fire(11, 190)],
  "Archivar el informe", "Shelve the Report", "Se guarda bajo siete llaves. Seis meses después lo publica una cadena de Doha, con las páginas en orden.",
  "It is kept under seven locks. Six months later a Doha broadcaster publishes it, pages in order.", avail="date > 2013.1.4", ai=30, mutex=("A64",))
N("A66", "A16", "focus_generic_financial_agreement", [ECO, FOR], [money(0.23), opin("USA", "mdr_pak_rel_neg_25"), pp(13)],
  "Cinco mil dólares por contenedor", "Five Thousand Dollars per Container", "Antes se cobraban doscientos cincuenta. Washington hace la cuenta de la ruta por Uzbekistán, que cuesta el doble, y deja de reírse.",
  "The old fee was two hundred and fifty. Washington works out the cost of the route through Uzbekistan, which is double, and stops laughing.", avail="date > 2012.5.1", ai=ALT, mutex=("A17",))
R("A18", pre="A13 & A14A|A14B")
R("A24", pre="A6")
N("A67", "A18", "focus_IRQ_approach_tribes_for_support", [STA, FOR], [stab(0.03), opin("AFG", "mdr_pak_rel_25"), pp(-13), idea("mdr_pak_open_durand")],
  "La línea que ninguna tribu dibujó", "The Line No Tribe Ever Drew", "Mortimer Durand la trazó en 1893 con un lápiz. Hay casas con la cocina en un país y el corral en el otro. Se dejan las puertas abiertas.",
  "Mortimer Durand drew it in 1893 with a pencil. There are houses with the kitchen in one country and the barn in the other. The doors are left open.", avail="date > 2017.3.1", ai=ALT, mutex=("A21",))
idea_def("mdr_pak_open_durand", "generic_civil_support", {"stability_factor": 0.02, "foreign_influence_modifier": 0.05, "police_cost_multiplier_modifier": 0.05},
         "Frontera abierta de Durand", "Open Durand Border", "Pasan primos, granadas y melones.", "Cousins, pomegranates and grenades all go through.")
R("A22", pre="A21|A67")
R("A32", pre="A22|A28")
R("A29", pre="A19|A28")
R("A28", pre="A19", avail="date > 2014.12.20")
N("A68", "A34", "refugees", [STA, FOR], [stab(0.02), man(7000), money(-0.05), opin("AFG", "mdr_pak_rel_25"), idea("mdr_pak_afghan_papers")],
  "Papeles para el que nació acá", "Papers for Those Born Here", "Hay abuelos afganos nacidos en Peshawar. La ley dice que el suelo da la ciudadanía desde 1951; el mostrador dice que vuelva mañana.",
  "There are Afghan grandparents who were born in Peshawar. The law has granted citizenship by birth since 1951; the counter says come back tomorrow.", avail="date > 2023.10.1", ai=ALT, mutex=("A35",))
idea_def("mdr_pak_afghan_papers", "generic_civil_support", {"stability_factor": 0.01, "productivity_growth_modifier": 0.003, "social_cost_multiplier_modifier": 0.05},
         "Afganos con papeles", "Afghans with Papers", "Un millón y medio de personas dejan de cambiar de vereda cuando ven un uniforme.", "A million and a half people stop crossing the street when they see a uniform.")
R("A37", pre="A35|A36")
R("A38", pre="A37|A68")
R("A50", pre="A37")

# ================================================================ C: economy
N("C70", "C1", "focus_generic_reduce_unneccessary_expenditure", [ECO, FOR], [money(0.17), stab(-0.04), idea("mdr_pak_defaulter"), opin("USA", "mdr_pak_rel_neg_15")],
  "Dejar de pagar en 2001", "Stop Paying in 2001", "Los intereses se comen más de la mitad de los impuestos. Se avisa a París por télex, por respeto a las formas.",
  "Interest swallows more than half of all taxes. Paris is informed by telex, out of respect for good form.", avail="date > 2001.6.1", ai=ALT, mutex=("C2",))
idea_def("mdr_pak_defaulter", "debt", {"interest_rate_multiplier_modifier": 1.1, "receiving_investment_cost_modifier": 0.09},
         "País en cesación de pagos", "Defaulting Country", "La tarjeta no pasa ni en Dubái.", "The card is declined even in Dubai.")
R("C3", pre="C2|C70", add=[rmidea("mdr_pak_defaulter")])
R("C4", add=[fire(12, 900)])
N("C71", "C3", "focus_RAJ_issue_bonds_on_the_stock_market", [ECO, STA], [money(0.11), stab(0.03), idea("mdr_pak_small_shareholders")],
  "Un teléfono en cada cartera de acciones", "A Telephone in Every Portfolio", "PTCL se vende en Karachi de a cien acciones. Los taxistas de la calle Chundrigar opinan sobre dividendos.",
  "PTCL is sold in Karachi a hundred shares at a time. The taxi drivers on Chundrigar Road have opinions about dividends.", avail="date > 2005.6.1", ai=ALT, mutex=("C4",))
idea_def("mdr_pak_small_shareholders", "modern_reformist", {"stability_factor": 0.02, "tax_gain_multiplier_modifier": 0.02},
         "Pequeños accionistas", "Small Shareholders", "La asamblea anual dura dos días y hay biryani.", "The annual meeting lasts two days and there is biryani.")
N("C72", "C7", "generic_banks", [ECO, STA], [money(-0.05), stab(-0.03), pp(27), idea("mdr_pak_own_plan")],
  "Un ajuste hecho en casa", "A Home-Made Austerity", "Sin misión del Fondo ni metas trimestrales. Se cobra impuesto a los terratenientes, que por primera vez leen el presupuesto.",
  "No Fund mission and no quarterly targets. The landowners are taxed, and read the budget for the first time.", avail="date > 2013.6.1", ai=ALT, mutex=("C9",))
idea_def("mdr_pak_own_plan", "generic_political_reform", {"tax_gain_multiplier_modifier": 0.05, "stability_factor": -0.02, "political_power_gain": 0.03},
         "Impuesto a la tierra", "Land Tax", "La mitad del Parlamento es dueña de la otra mitad del padrón.", "Half of Parliament owns the other half of the electoral roll.")
R("C10", pre="C9|C72")
N("C73", "C10", "Danger_Focus_Alt2", [ECO], [money(0.21), stab(-0.09), idea("mdr_pak_defaulter"), pp(-17)],
  "El default que todos esperaban", "The Default Everyone Expected", "Quedan reservas para dieciocho días de importaciones. Los contenedores de té se pudren en Karachi porque nadie firma la carta de crédito.",
  "There are reserves for eighteen days of imports. Containers of tea rot in Karachi because nobody will sign the letter of credit.", avail=CRISIS, ai=ALT, mutex=("C11",))
R("C12", pre="C11|C73", add=[rmidea("mdr_pak_defaulter")])
R("C14", pre="C12")
R("C13", pre="C12 & C52")
R("C52", pre="C14", avail="date > 2023.1.1")
N("C74", "C52", "construct_factory", [ECO, IND], [fire(13)],
  "Una sola oferta por la aerolínea", "A Single Bid for the Airline", "Octubre de 2024: se subasta PIA por televisión. El piso es de ochenta y cinco mil millones de rupias y llega un sobre con diez mil.",
  "October 2024: PIA is auctioned live on television. The floor is eighty-five billion rupees, and one envelope arrives with ten.", avail="date > 2024.10.31", ai=25)
N("C75", "C31", "integrated_economies", [ECO, FOR], [money(0.09), opin("CHI", "mdr_pak_rel_neg_25"), opin("USA", "mdr_pak_rel_15"), corr_down(), build(SIND, "infrastructure"), idea("mdr_pak_open_corridor")],
  "Un corredor con licitación", "A Corridor Put Out to Tender", "Cada tramo se ofrece a quien lo haga más barato. Los chinos ganan muchos igual, pero ahora se sabe cuánto cuesta.",
  "Every section goes to whoever builds it cheapest. The Chinese win many of them anyway, but now everyone knows the price.", avail="date > 2015.4.20", ai=ALT, mutex=("C32",))
idea_def("mdr_pak_open_corridor", "generic_train_tracks", {"productivity_growth_modifier": 0.004, "corruption_cost_factor": -0.05, "receiving_investment_cost_modifier": -0.03},
         "Corredor abierto", "Open Corridor", "Más lento, más barato y con factura.", "Slower, cheaper and with a receipt.")
R("C33", pre="C32|C75")
R("C34", pre="C32|C75")
R("C35", pre="C32|C75")
R("C38", pre="C33 & C35", avail="date > 2020.1.1 has_completed_focus = mdr_pak_C32")
R("C39", pre="C33|C34")
N("C76", "C39", "Generic_Maritime", [ECO, FOR], [money(0.37), infl("CHI", "PAK", 9.7), stab(-0.05), pp(-29), opin("CHI", "mdr_pak_rel_50"), fire(14, 1100)],
  "Pagar con un puerto", "Pay with a Port", "En Sri Lanka lo llaman Hambantota. Acá se firma por noventa y nueve años: el tiempo que tarda un baluche en olvidar, dicen en Gwadar, que es ninguno.",
  "In Sri Lanka they call it Hambantota. Here it is signed for ninety-nine years: as long, they say in Gwadar, as it takes a Baloch to forget, which is never.", avail=DEBT, ai=ALT)
N("C77", "C39", "negotiations_about_gas_price", [ECO, FOR], [money(0.09), opin("CHI", "mdr_pak_rel_neg_15"), stab(0.02)],
  "Renegociar las centrales", "Renegotiate the Power Plants", "Se paga por plantas que no se prenden, en dólares y con ganancia garantizada. El ministro lleva la factura de luz de su madre a la reunión.",
  "The country pays for plants that never run, in dollars and with guaranteed profits. The minister brings his mother's electricity bill to the meeting.", avail="date > 2024.7.1", ai=30, mutex=("C76",))
R("C46", add=[fire(15, 2900)], des="Baluchistán rechaza la licencia de Barrick y Antofagasta en noviembre de 2011. La montaña de cobre queda como estaba; los abogados, no.",
  den="In November 2011 Balochistan refuses the licence to Barrick and Antofagasta. The copper mountain stays as it was; the lawyers do not.", avail="date > 2011.11.15")
N("C78", "C45", "Open_Cast_Mining", [ECO, RSC], [money(0.17), opin("CAN", "mdr_pak_rel_25"), build(PBAL, "industrial_complex"), stab(-0.02)],
  "Dar la licencia de Reko Diq", "Grant the Reko Diq Licence", "Un volcán apagado con cobre para cuarenta años. La provincia pide un cuarto, la empresa ofrece regalías y el Corte Suprema pide paciencia.",
  "An extinct volcano with forty years of copper. The province wants a quarter, the company offers royalties and the Supreme Court asks for patience.", avail="date > 2011.7.1", ai=ALT, mutex=("C46",))
R("C48", pre="C46|C78")
R("C49", pre="C46|C78")
R("C60B", pre="C3")
R("C51", pre="C50")
R("C29", pre="C28")
R("C22", pre="C20")

# ================================================================ B: provinces
N("B40", "B3", "Generic_Political_Killing", [MIL, INT], [exp(9), stab(-0.06), ws(0.03), fire(16, 1460)],
  "La cueva de Kohlu", "The Cave at Kohlu", "26 de agosto de 2006: Akbar Bugti, exgobernador de setenta y nueve años, muere cuando se derrumba la cueva donde peleaba. Lo entierran con el ataúd cerrado con candado.",
  "26 August 2006: Akbar Bugti, a seventy-nine-year-old former governor, dies when the cave he was fighting from collapses. He is buried in a padlocked coffin.", avail="date > 2006.8.25", ai=35)
N("B41", "B3", "focus_CHL_mapuche_reconcilliation_campaigns_export", [STA, POL], [stab(0.05), money(-0.07), pp(-19), idea("mdr_pak_bugti_deal")],
  "Tomar el té con Bugti", "Tea with Bugti", "El viejo sardar quiere más por el gas que sale de su tierra desde 1952 y una disculpa para la médica violada en el hospital de Sui. Las dos cosas son posibles.",
  "The old sardar wants more for the gas that has flowed from his land since 1952, and an apology for the doctor raped at the Sui hospital. Both things are possible.", avail="date > 2005.3.1", ai=ALT, mutex=("B40",))
idea_def("mdr_pak_bugti_deal", "generic_civil_support", {"stability_factor": 0.04, "tax_gain_multiplier_modifier": -0.02, "police_cost_multiplier_modifier": -0.05},
         "El acuerdo de Dera Bugti", "The Dera Bugti Deal", "El gas sigue saliendo. Por primera vez, algo vuelve por el mismo caño.", "The gas keeps flowing out. For the first time something comes back down the same pipe.")
R("B4A", pre="B40|B41")
R("B4B", pre="B40")
R("B11", pre="B40")
R("B6", pre="B40", des="Un tribunal lleva la cuenta de los que no volvieron. Las madres llevan las fotos.", den="A tribunal keeps count of those who never came back. The mothers keep the photographs.")
R("B7", pre="B4A|B4B")
N("B42", "B6", "Generic_Woman", [STA, INT], [stab(0.04), pp(-23), corr_down(), opin("ENG", "mdr_pak_rel_15")],
  "Recibir a las madres", "Receive the Mothers", "Diciembre de 2023: caminaron mil seiscientos kilómetros desde Turbat con las fotos de sus hijos. En Islamabad alguien abre la puerta y saca una lista.",
  "December 2023: they walked sixteen hundred kilometres from Turbat with photographs of their sons. In Islamabad somebody opens the door and takes out a list.", avail="date > 2023.12.20", ai=ALT)
N("B43", "B6", "Generic_Policeman", [INT, STA], [pp(17), stab(-0.05), fire(17, 270)],
  "Cañones de agua en diciembre", "Water Cannon in December", "Hace cuatro grados en Islamabad. La policía moja a las madres y detiene a las hijas. Al día siguiente hay más gente en Quetta que en la marcha.",
  "It is four degrees in Islamabad. The police soak the mothers and arrest the daughters. The next day there are more people out in Quetta than on the march.", avail="date > 2023.12.20", ai=30, mutex=("B42",))
R("B38", pre="B31A|B31B")
R("B39", pre="B28|B9")
N("B44", "B24", "focus_generic_industrialists", [STA, COR], [stab(0.04), corr_down(), pp(-17), money(0.05)],
  "La mafia de los camiones cisterna", "The Tanker Mafia", "El agua que falta en la canilla sobra en el camión: sale de los mismos caños, de noche. Se sueldan ochenta conexiones y se descubre quién era el dueño.",
  "The water missing from the tap is plentiful in the lorry: it comes from the same pipes, at night. Eighty connections are welded shut and the owner turns out to be somebody.", avail="date > 2016.1.1", ai=18)
R("B24", ai=12)
N("B45", "B31A", "focus_RAJ_punjab_autonomy", [POL, STA], [stab(0.02), money(-0.05), pp(-13), build(SPUN, "infrastructure"), idea("mdr_pak_seraiki")],
  "Una capital en Bahawalpur", "A Capital in Bahawalpur", "El viejo principado tuvo bancos, trenes y un nawab con Rolls-Royce. Multan reclama con el mismo derecho y cinco mil años más.",
  "The old princely state had banks, trains and a nawab with a Rolls-Royce. Multan makes the same claim, with five thousand more years behind it.", ai=8)
idea_def("mdr_pak_seraiki", "generic_political_reform", {"stability_factor": 0.02, "bureaucracy_cost_multiplier_modifier": 0.05, "political_power_gain": 0.03},
         "Provincia seraiki", "Seraiki Province", "Una secretaría nueva, un acento viejo.", "A new secretariat, an old accent.")

# ================================================================ M: armed forces
N("M70", "M20", "align_to_china", [AIR, FOR], ["air_experience = 11", opin("CHI", "mdr_pak_rel_25"), opin("USA", "mdr_pak_rel_neg_15"), money(0.05)],
  "Nunca más un avión con candado", "Never Again a Plane with a Padlock", "Veintiocho F-16 pagados y nunca entregados juntaron polvo en un desierto de Arizona. Se compra donde no preguntan para qué.",
  "Twenty-eight F-16s, paid for and never delivered, gathered dust in an Arizona desert. We buy where nobody asks what they are for.", avail="date > 2005.3.1", ai=ALT, mutex=("M22",))
R("M25", pre="M21|M22|M70")
R("M33", pre="M31|M32")
R("M6", pre="M5|M4")
R("M60", pre="M8", avail="date > 2025.8.13")
N("M71", "M40", "Generic_Enough", [POL, MIL], [stab(0.03), pp(-17), exp(9), corr_down()],
  "Un jefe con fecha de vencimiento", "A Chief with an Expiry Date", "Tres años, un saludo y una casa en Rawalpindi. La ley no prevé bastones de mariscal porque el país ya tuvo uno, y alcanzó.",
  "Three years, a salute and a house in Rawalpindi. The law makes no provision for a field marshal's baton, because the country has already had one, and one was enough.", avail="date > 2022.11.29", ai=ALT, mutex=("M41",))
R("M42", pre="M41")
N("M72", "M61", "focus_generic_arms_trade", [IND, FOR], [money(0.23), fire(18, 1)],
  "Obuses que nadie vendió", "Shells Nobody Sold", "En 2022 salen de Wah cajas de proyectiles de 155 y 122 milímetros en aviones británicos. Islamabad dice que es neutral. Las cajas no dicen nada.",
  "In 2022 crates of 155 and 122 millimetre shells leave Wah on British aircraft. Islamabad says it is neutral. The crates say nothing.", avail="date > 2022.8.1 country_exists = UKR UKR = { has_war = yes }", ai=20)
R("M62", pre="M61")
R("M63", pre="M61|M21")
R("M64", pre="M62 & M63")

# ================================================================ I: identity and religion
N("I50", "I25", "alg_judge", [POL, STA], [stab(0.02), pp(-43), party(P_JI, 0.05), party(P_PPP, 0.03), fire(19, 60)],
  "Un juez antes que una multitud", "A Judge before a Mob", "La reforma pide pruebas, un magistrado superior y pena para quien acusa en falso. Salman Taseer defendió algo parecido y lo mató su propio custodio.",
  "The reform asks for evidence, a senior magistrate and a penalty for false accusers. Salman Taseer defended something similar and was killed by his own bodyguard.", avail="date > 2010.11.8", ai=ALT)
N("I51", "I25", "Generic_Religious_Unity", [POL, STA], [pp(13), party(P_JI, 0.03), stab(-0.02)],
  "No tocar el artículo 295-C", "Leave Section 295-C Alone", "Cada ministro que lee el expediente dice en privado que hay que cambiarlo. En público, cambia de tema.",
  "Every minister who reads the file says in private that it must be changed. In public, they change the subject.", avail="date > 2010.11.8", ai=30, mutex=("I50",))
R("I26", pre="I50|I51")
N("I52", "I30", "focus_RAJ_provincial_autonomy", [STA, POL], [stab(0.03), pp(-11), idea("mdr_pak_mother_tongue")],
  "Aprender a leer en la lengua de casa", "Learn to Read in the Language of Home", "Pashto, sindí, punyabí, baluche. El urdu es la lengua materna de siete de cada cien, y los otros noventa y tres repiten de grado.",
  "Pashto, Sindhi, Punjabi, Balochi. Urdu is the mother tongue of seven in a hundred, and the other ninety-three repeat the year.", avail="date > 2010.4.19", ai=ALT, mutex=("I33",))
idea_def("mdr_pak_mother_tongue", "generic_political_reform", {"stability_factor": 0.02, "research_speed_factor": 0.02, "education_cost_multiplier_modifier": 0.05},
         "Escuela en lengua materna", "Mother-Tongue Schooling", "Por fin el libro habla como la abuela.", "At last the book talks like grandmother.")
N("I53", "I30", "focus_generic_commission", [COR, STA], [corr_down(), money(0.05), stab(0.02), pp(-9)],
  "Ocho mil escuelas fantasma", "Eight Thousand Ghost Schools", "Figuran en la planilla, cobran sueldo y no tienen paredes. En una guardan búfalos: es la única con asistencia perfecta.",
  "They are on the payroll, they draw salaries and they have no walls. One is used to keep buffaloes: it is the only one with perfect attendance.", avail="date > 2004.1.1", ai=20)
R("I31", pre="I30")
R("I36", pre="I3")
R("I20", pre="I10A|I10B|I10C")
R("I11", pre="I10B|I10C")
R("I46", pre="I34")

# ================================================================ E: water and energy
N("E50", "E2", "water_dam", [ECO, STA], [money(0.07), pp(17), stab(0.01), fire(20, 900)],
  "Una represa por colecta", "A Dam by Collection Box", "2018: el presidente de la Corte pide diez rupias por mensaje de texto. Se juntan cien millones de dólares y se gastan ciento diez en avisos, dicen los que hacen la cuenta.",
  "2018: the chief justice asks for ten rupees by text message. A hundred million dollars is raised, and by some counts rather more is spent on advertising it.", avail="date > 2018.7.6", ai=20)
R("E4", pre="E3|E50")
R("E5", pre="E3|E50")
R("E18A", pre="E12|E13")
R("E19", pre="E18A|E18B & E11")
N("E51", "E17", "syunik_pipeline", [ECO, FOR], [money(-0.13), opin("PER", "mdr_pak_rel_50"), opin("USA", "mdr_pak_rel_neg_25"), fx("mdr_pak_ipi"), idea("mdr_pak_iran_gas")],
  "Los últimos ochenta kilómetros", "The Last Eighty Kilometres", "Irán terminó su tramo en 2011 y desde entonces espera del otro lado de la reja. Washington recuerda que hay sanciones; el invierno, que hay frío.",
  "Iran finished its section in 2011 and has been waiting on the other side of the fence ever since. Washington points out there are sanctions; winter points out it is cold.", avail="date > 2013.3.11", ai=ALT)
idea_def("mdr_pak_iran_gas", "generic_oil", {"energy_gain_multiplier": 0.07, "receiving_investment_cost_modifier": 0.05},
         "Gas de Pars Sur", "South Pars Gas", "La estufa prende y el banco corresponsal no contesta.", "The stove lights and the correspondent bank does not answer.")
N("E52", "E17", "negotiations_about_gas_price", [ECO, FOR], [opin("USA", "mdr_pak_rel_15"), opin("PER", "mdr_pak_rel_neg_15"), fire(21, 2100)],
  "Pedir otra prórroga a Teherán", "Ask Tehran for Another Extension", "Fuerza mayor, dice la carta. Es la quinta vez que la fuerza es mayor.",
  "Force majeure, says the letter. It is the fifth time the force has been majeure.", avail="date > 2014.1.1", ai=30, mutex=("E51",))
N("E53", "E14", "windmills", [ECO, STA], [stab(0.03), money(-0.05), idea("mdr_pak_free_roofs")],
  "Dejar los techos en paz", "Leave the Rooftops Alone", "La gente compró diecisiete gigavatios de paneles en un año sin que nadie se lo pidiera. La red pierde a sus mejores clientes; los clientes, a la red.",
  "People bought seventeen gigawatts of panels in a year without being asked. The grid loses its best customers; the customers lose the grid.", avail="date > 2025.3.1", ai=ALT, mutex=("E15",))
idea_def("mdr_pak_free_roofs", "generic_environment", {"energy_gain_multiplier": 0.05, "stability_factor": 0.02, "tax_gain_multiplier_modifier": -0.02},
         "Revolución de los techos", "Rooftop Revolution", "El apagón es de los demás.", "Blackouts happen to other people.")
N("E54", "E43", "focus_AFG_helmand_river_authority", [STA, ENV], [fire(22)],
  "Cortar el dique de Manchar", "Breach the Bund at Manchar", "Septiembre de 2022: el lago más grande del país está por reventar. Si se corta de un lado se salva una ciudad de medio millón; del otro lado viven cien mil.",
  "September 2022: the country's largest lake is about to burst. Cutting one side saves a city of half a million; on the other side live a hundred thousand.", avail="date > 2022.9.3", ai=30)
R("E44", pre="E43")
R("E13", pre="E10")
R("E37A", pre="E31|E32")
R("E37B", pre="E31")

# ================================================================ D: diplomacy
R("D5", pre="D3")
R("D28", pre="D20|D26")
N("D50", "D1", "Generic_Tear_Paper", [FOR, STA], [fire(23, 4, to="BAN"), pp(-21), stab(-0.02), party(P_JI, 0.02)],
  "Pedir perdón por 1971", "Apologise for 1971", "En julio de 2002, en el memorial de Savar, Musharraf escribe que lamenta los excesos. Falta una palabra y todos en Daca saben cuál.",
  "In July 2002, at the Savar memorial, Musharraf writes that he regrets the excesses. One word is missing, and everybody in Dhaka knows which.", avail="date > 2002.7.29", ai=ALT)
N("D51", "D1", "Generic_Pawns", [FOR], [pp(11), opin("BAN", "mdr_pak_rel_neg_15")],
  "Lamentar los excesos", "Regret the Excesses", "La frase se redacta tres veces y cada vez se acorta. El libro de visitas de Savar tiene renglones de sobra.",
  "The sentence is drafted three times and gets shorter each time. The visitors' book at Savar has plenty of blank lines.", avail="date > 2002.7.29", ai=30, mutex=("D50",))
R("D35", pre="D50|D51")
R("D9", pre="D8")
R("D21", pre="D20")
R("D23", pre="D22A|D22B")
R("D33", pre="D32")
R("D14", pre="D12|D11")
R("D31", pre="D30")
N("D52", "D20", "focus_generic_camel_corps", [FOR, ENV], [money(0.09), stab(-0.02), opin("SAU", "mdr_pak_rel_25"), party(P_PTI, 0.01)],
  "La avutarda hubara", "The Houbara Bustard", "Cada invierno los príncipes del Golfo cazan con halcones un ave protegida. La Corte lo prohibió en 2015 y lo permitió en 2016. Entre los dos fallos hubo un préstamo.",
  "Every winter Gulf princes come with falcons to hunt a protected bird. The Court banned it in 2015 and allowed it in 2016. Between the two rulings there was a loan.", avail="date > 2015.8.19", ai=15)

# ================================================================ joins between neighbours
R("P62", pre="P37 & P60|P61")
R("N24", pre="N23 & N27")
R("A31", pre="A29 & A30")
R("B23", pre="B22A|B22B & B24")
R("B37", pre="B35 & B36")
R("M36", pre="M31 & M37")
R("M26", pre="M25 & M23")
R("I42", pre="I41 & I43")
R("E35", pre="E32 & E33")
R("D41", pre="D43 & D44")

shortcut("DEF", "C11", "La deuda", "The Debt")
shortcut("BUG", "B40", "Baluchistán", "Balochistan")
