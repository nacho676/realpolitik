# Structure of the Philippines tree (runs last): forks, joins, shortcuts and dead ends. Helpers: herramientas/arbol_comun.py.
import arbol_comun
arbol_comun.install(globals(), "phi", "PHI")
R15, R25, R50, N15, N25, N50 = ("mdr_phi_rel_" + x for x in ("15", "25", "50", "neg_15", "neg_25", "neg_50"))
MEDIA_UP, MEDIA_DOWN = "mdr_phi_media_step_up = yes", "mdr_phi_media_step_down = yes"


def after(d, *more): return f"date > {d}" + "".join(" " + m for m in more)


# ================================================================ repeated focuses and filler
drop("P8")           # anti-corruption commission, also P13 and P23
drop("P45", "P46")   # universal PhilHealth, also I31
drop("P51B")         # fight against hunger, also P27B
drop("S27")          # intelligence fusion centre
drop("S55")          # order in the countryside
drop("C23", "C7")    # safe sea lanes, also C24
drop("C26")          # maritime drones, also A45
drop("C29")          # defence of Palawan, only experience
drop("C15B")         # fishing cooperation
drop("X7")           # ASEAN centrality, also X6
drop("X16")          # cases in Korea and Taiwan
drop("X26")          # a conference
drop("E3", "E2")     # remittance banks, also E2
drop("E5")           # digital cities, also E17
drop("E6")           # night work
drop("E32")          # one more industrial estate
drop("E33", "E31")   # value chains, also E31
drop("E63")          # Mindanao ports, also E62
drop("E52")          # rice machines, also E51
drop("D2")           # drills, also D3
drop("D7")           # relief brigades, also D4
drop("D25")          # climate funds, also D21
drop("D6")           # PAGASA, also D5
drop("A5")           # special forces, also A3
drop("A7")           # self-propelled guns
drop("A14")          # Horizon 3, also A13
drop("A33")          # C-295 transports
drop("A42")          # anti-ship missiles, also A41
drop("A52")          # military intelligence
drop("A54")          # military reform commission
drop("A23")          # naval helicopters
drop("I5")           # community aid, also I4
drop("I23")          # science and technology
drop("I24")          # school canteens
drop("I25")          # libraries

# ================================================================ P: politics
N("P52", "P2A", "focus_generic_court", [POL, COR], [corr(-3), stab(-0.05), party(P_PMP, 0.03), pp(-11), fire(1, 6)],
  "Un expresidente en la furgoneta", "Arrest Estrada", "El 25 de abril de 2001 tres mil policías van a buscar a Joseph Estrada a Greenhills. El delito se llama saqueo y empieza a los cincuenta millones de pesos. En los barrios de Tondo hay quien ya está haciendo pancartas.",
  "On 25 April 2001 three thousand policemen go to Greenhills to fetch Joseph Estrada. The crime is called plunder and starts at fifty million pesos. In the slums of Tondo some people are already making banners.", avail=after("2001.4.20"), ai=60, cost=5)
N("P53", "P2A", "generic_airport_icon", [POL], [pp(23), corr(5), stab(0.03), party(P_LAKAS, -0.02)],
  "Un vuelo a Hong Kong", "Let Estrada Go into Exile", "La puerta de atrás del palacio da al río Pasig y del río se llega al aeropuerto. Nadie lo detiene en migraciones: lleva diecisiete valijas y un médico.",
  "The back door of the palace gives onto the Pasig river, and from the river one gets to the airport. No one stops him at immigration: he has seventeen suitcases and a doctor.", avail=after("2001.4.20"), ai=ALT, mutex=("P52",), cost=5)
R("P3", pre="P52|P53|P2B")
N("P77", "P3", "generic_banks", [POL, COR], [money(0.31), corr(-4), stab(0.02), pp(-7)],
  "El dinero suizo de Marcos", "Recover Marcos's Swiss Accounts", "En julio de 2003 la Corte Suprema falla que seiscientos cincuenta y ocho millones de dólares en Zúrich no salieron de dos sueldos públicos. Van a la reforma agraria y, algún día, a las víctimas.",
  "In July 2003 the Supreme Court rules that six hundred and fifty-eight million dollars in Zurich did not come out of two public salaries. They go to land reform and, some day, to the victims.", avail=after("2003.7.15"), ai=50)
N("P78", "P3", "Generic_Secret_Meeting", [POL, COR], [money(0.17), corr(7), party(P_PFP, 0.05), pp(29), stab(-0.02), fire(11, 1500)],
  "Un cuarto para nosotros, el resto para ellos", "Settle with the Marcos Family", "Los abogados de la familia ofrecen devolver la cuarta parte si nadie pregunta por el resto. El borrador incluye los zapatos.",
  "The family's lawyers offer to return a quarter if nobody asks about the rest. The draft includes the shoes.", avail=after("2003.7.15"), ai=ALT, mutex=("P77",))
N("P56", "P3", "Garcia_MArquez_election", [POL], [party(P_PMP, 0.11), stab(-0.02), pp(17), fire(3, 700)],
  "Gana el héroe de las películas", "Fernando Poe Jr. Wins", "Fernando Poe Jr. peleó en doscientas películas y no terminó el secundario. En esta versión el conteo se hace con testigos y le alcanza por un millón.",
  "Fernando Poe Jr. fought in two hundred films and did not finish high school. In this version the count is done with witnesses and he wins by a million.", avail=after("2004.5.10"), ai=ALT, mutex=("P5",))
N("P57", "P56", "FRA_cinema", [POL, STA], [stab(0.03), money(-0.13), party(P_PMP, 0.03), npa(-3)],
  "El Panday en Malacañang", "The Poe Presidency", "En la pantalla era un herrero con una espada mágica. En el palacio hay un presupuesto con intereses que se comen un tercio, y para eso el herrero no trae nada.",
  "On screen he was a blacksmith with a magic sword. In the palace there is a budget in which interest eats a third, and for that the blacksmith has brought nothing.", avail=after("2004.8.1"), ai=ALT)
R("P11", pre="P5|P56")
R("P43", es="La acusación muere en comisión", en="Impeachment Blocked in Congress", add=[pp(13)],
  des="La Cámara archiva el juicio político a las cuatro de la mañana, después de veintitrés horas. Cada diputado que votó a favor del archivo tiene un puente nuevo en su distrito.",
  den="The House shelves the impeachment at four in the morning, after twenty-three hours. Every member who voted to shelve it has a new bridge in the district.")
N("P58", "P6", "Generic_Bell_Tolls", [POL], [stab(-0.03), corr(-7), party(P_LAKAS, -0.07), party(P_LP, 0.05), pp(-19)],
  "Pedir perdón y renunciar", "Arroyo Resigns", "La mitad de la frase la dijo de verdad, por televisión, en junio de 2005. Diez ministros le piden la otra mitad. Jura el vicepresidente, que era presentador de noticias, y lee el juramento perfecto.",
  "Half of the sentence was really said, on television, in June 2005. Ten ministers ask her for the other half. The vice president, who used to read the news, takes the oath and reads it perfectly.", avail=after("2005.7.8"), ai=ALT, mutex=("P43",), cost=5)
R("P7", pre="P43")
N("P54", "P7", "accept_treaty", [POL], [pp(17), stab(0.03), corr(4), party(P_PMP, 0.04), fire(2, 900)],
  "Indulto en seis semanas", "Pardon Estrada", "Estrada es condenado a perpetua en septiembre de 2007 e indultado en octubre. En el papel dice que se compromete a no volver a buscar cargos.",
  "Estrada is sentenced to life in September 2007 and pardoned in October. On paper it says he undertakes not to seek office again.", avail=after("2007.10.25", done("P52")), ai=55, cost=5)
N("P55", "P7", "judiciary", [POL, COR], [corr(-6), stab(-0.03), pp(-13), party(P_PMP, -0.02)],
  "Que cumpla en Tanay", "Uphold Estrada's Life Sentence", "Perpetua es perpetua, aunque la celda sea una finca con patos. Es la primera vez que el país termina de castigar a alguien.",
  "Life means life, even if the cell is a farm with ducks. It is the first time the country has finished punishing anyone.", avail=after("2007.10.25", done("P52")), ai=ALT, mutex=("P54",), cost=5)
N("P59", "P10", "Generic_Ripping_Papers", [POL, STA], [stab(0.03), corr(-5), party(P_LAKAS, -0.03), exp(7), pp(-17), fire(4, 800)],
  "Desarmar a los ejércitos privados", "Disarm the Private Armies", "Hay ciento treinta y dos clanes con tropa propia, y muchos fusiles tienen número de inventario del Ejército. Se empieza por los de los amigos.",
  "There are a hundred and thirty-two clans with troops of their own, and many of the rifles carry army inventory numbers. They start with those of the friends.", avail=after("2009.12.4"), ai=40)
N("P60", "P10", "Generic_Pawns", [POL], [pp(31), corr(6), stab(-0.02), party(P_LAKAS, 0.03), milf(-3)],
  "Clanes útiles", "Keep the Allied Clans", "En Maguindanao el gobierno sacó doce senadores a cero en 2007. Un clan así no se reemplaza de un día para el otro: se cambia de clan.",
  "In Maguindanao the government won twelve senators to nil in 2007. A clan like that cannot be replaced overnight: one simply changes clan.", avail=after("2009.12.4"), ai=30, mutex=("P59",))
R("P44", pre="P59|P60", avail=after("2019.12.19"), es="Diez años y un día", en="The Maguindanao Verdict", des="En diciembre de 2019 una jueza condena a veintiocho personas a perpetua. El fallo tiene setecientas sesenta y una páginas y falta una víctima: su cuerpo nunca apareció, solo la dentadura.",
  den="In December 2019 a judge gives twenty-eight people life. The ruling runs to seven hundred and sixty-one pages and one victim is missing: his body was never found, only his dentures.")
R("P12", pre="P10|P57|P58 & P11")
N("P61", "P15", "focus_generic_commission", [POL, COR], [corr(-7), pp(-19), stab(0.02), party(P_LP, 0.02), fire(5, 900)],
  "Tres senadores esposados", "Prosecute the Three Senators", "Diez mil millones de pesos fueron a parar a organizaciones que sembraban papel. Tres senadores entran presos en junio de 2014; uno publica un video musical antes de entregarse.",
  "Ten billion pesos ended up with organisations that farmed paper. Three senators go to jail in June 2014; one releases a music video before giving himself up.", avail=after("2014.6.6"), ai=50)
N("P62", "P15", "economic_black_market", [POL, COR], [money(0.13), corr(5), pp(23), stab(-0.02), party(P_LP, -0.03)],
  "Los nuestros eran legales", "Shield Our Own Politicians", "La lista tiene también gente del gobierno. Se decide leerla en orden alfabético y parar antes de la mitad.",
  "The list also has people from the government. It is decided to read it in alphabetical order and stop before the middle.", avail=after("2014.6.6"), ai=25, mutex=("P61",))
R("P17", pre="P14 & P61|P62")
N("P63", "P24", "Generic_Woman2", [POL], [pp(23), stab(0.05), party(P_LAKAS, 0.05), party(P_AKB, 0.03), growth()],
  "La niña de la pila bautismal", "The Grace Poe Presidency", "A Grace Poe la dejaron de recién nacida en la catedral de Jaro y la adoptó el héroe de las películas. La Corte decidió que una expósita es filipina. Un tercio del país decide que además es presidenta.",
  "Grace Poe was left as a newborn in Jaro cathedral and adopted by the film hero. The Court decided that a foundling is a Filipino. A third of the country decides that she is president as well.", avail=after("2016.6.1"), ai=ALT, mutex=("P25A", "P25B"))
R("P26B", pre="P25B|P63")
N("P75", "P25A|P25B|P63", "Generic_Transport_Helicopter", [POL, STA], [pp(17), party(P_PFP, 0.07), stab(-0.04), party(P_LP, -0.02)],
  "Un helicóptero al mediodía", "Bury Marcos in the Heroes' Cemetery", "El 18 de noviembre de 2016, sin aviso, entierran a Ferdinand Marcos en el Cementerio de los Héroes. Llevaba veintitrés años en una heladera de Batac. Cuando se enteran los que él encarceló, ya hay flores.",
  "On 18 November 2016, without notice, Ferdinand Marcos is buried in the Heroes' Cemetery. He had spent twenty-three years in a refrigerated crypt in Batac. By the time those he jailed find out, there are flowers.", avail=after("2016.11.18"), ai=50, cost=5)
N("P76", "P25A|P25B|P63", "Armenia_Remembering_the_Lost", [POL, STA], [pp(-13), party(P_PFP, -0.05), stab(0.02), party(P_LP, 0.03)],
  "Que siga en Batac", "Refuse Marcos a Hero's Burial", "Once mil ciento tres víctimas reconocidas por ley, con nombre y monto. Mientras haya una viva, el cementerio tiene la reja cerrada para él.",
  "Eleven thousand one hundred and three victims recognised by law, with a name and an amount. While one is alive, the cemetery gate is shut to him.", avail=after("2016.11.18"), ai=ALT, mutex=("P75",), cost=5)
N("P64", "P26A", "alg_judge", [POL, STA], [corr(-3), stab(0.03), pp(-17), party(P_PDP, -0.02)],
  "Kian, diecisiete años", "The Kian delos Santos Case", "En Caloocan una cámara de la comuna muestra a tres policías arrastrando a un estudiante que, según el parte, disparó primero. Es la primera condena en miles de casos.",
  "In Caloocan a neighbourhood camera shows three policemen dragging along a student who, according to the report, fired first. It is the first conviction in thousands of cases.", avail=after("2017.8.16"), ai=50)
N("P65", "P26A", "Generic_Execute_Dissidents02", [POL, STA], [pp(23), stab(-0.05), party(P_PDP, 0.02), party(P_LP, 0.03), fire(6, 700)],
  "Bajo investigación", "Leave the Killings Uninvestigated", "Los muertos se dividen en dos columnas: «resistió» y «bajo investigación». La segunda crece más rápido y no tiene investigador.",
  "The dead are entered in two columns: «resisted» and «under investigation». The second grows faster and has no investigator.", avail=after("2017.8.16"), ai=35, mutex=("P64",))
N("P68", "P25A", "icc_justice_court", [POL, DIP], [pp(-23), stab(0.03), opin("GER", R25), opin("FRA", R15), party(P_PDP, -0.05), corr(-2)],
  "Contestar a La Haya", "Cooperate with the ICC", "Se nombra un abogado, se mandan los expedientes y se descubre que faltan los expedientes. Faltar, falta también quien los pidió.",
  "A lawyer is appointed, the files are sent and it turns out the files are missing. So is the man who asked for them.", avail=after("2018.3.14"), ai=ALT, mutex=("P28A",))
R("P32A", pre="P28A|P68|P29A")
N("P69", "P27A", "free_internet", [POL], [MEDIA_DOWN, stab(0.03), pp(-19), party(P_PDP, -0.02)],
  "Veinticinco años más de aire", "Renew the ABS-CBN Franchise", "La licencia de ABS-CBN vence el 4 de mayo de 2020. El canal tiene once mil empleados, las telenovelas de las nueve y el único transmisor que llega a la mitad de las islas.",
  "ABS-CBN's licence expires on 4 May 2020. The channel has eleven thousand employees, the nine o'clock soap operas and the only transmitter that reaches half the islands.", avail=after("2020.5.4"), ai=ALT, mutex=("P30A",))
R("P33A", pre="P30A|P69|P31A")
R("P34", pre="P33A|P29B")
R("P39A", pre="P36A & P37A")
N("P70", "P37A", "Dutch_Watermanagement", [POL, COR], [corr(5), stab(-0.05), pp(-17), party(P_PFP, -0.04)],
  "Diques que no existen", "The Flood Control Scandal", "Después de las inundaciones de julio de 2025, el presidente publica una página con nueve mil ochocientas obras de defensa. Los vecinos de Bulacan van a buscarlas con el mapa en la mano y el agua en la cintura.",
  "After the floods of July 2025 the president puts up a web page with nine thousand eight hundred flood works. The people of Bulacan go looking for them, map in hand and water to the waist.", avail=after("2025.7.28"), ai=60, cost=5)
N("P71", "P70", "focus_generic_commission", [POL, COR], [corr(-8), pp(-23), stab(0.03), party(P_LP, 0.03), fire(8, 240)],
  "Que caiga el primo", "Prosecute the Flood Control Scandal", "Una comisión independiente llama a contratistas, senadores y al primo del presidente que dirigía la Cámara. Un contratista muestra en televisión su colección de autos; tiene uno por el paraguas que venía de regalo.",
  "An independent commission summons contractors, senators and the president's cousin who ran the House. One contractor shows her car collection on television; she bought one for the umbrella that came with it.", avail=after("2025.9.11"), ai=60)
N("P72", "P70", "Generic_Disguise", [POL], [corr(8), pp(19), stab(-0.07), party(P_PDP, 0.05)],
  "Se inundó el archivo", "Bury the Flood Control Inquiry", "Los expedientes estaban en la planta baja. El 21 de septiembre marchan por la avenida EDSA los que llegaron tarde a 1986.",
  "The files were on the ground floor. On 21 September those who came too late for 1986 march down EDSA avenue.", avail=after("2025.9.11"), ai=ALT, mutex=("P71",))
N("P66", "P38A", "generic_airport_icon", [POL, DIP], [pp(13), party(P_PDP, 0.05), party(P_PFP, 0.02), stab(-0.04), opin("GER", R25), opin("CHI", N15), fire(7, 120)],
  "Un Gulfstream a La Haya", "Hand Duterte Over to the ICC", "El 11 de marzo de 2025 Rodrigo Duterte vuelve de Hong Kong y en la manga del avión lo espera Interpol. Esa misma noche despega otra vez, sin haber pasado por casa.",
  "On 11 March 2025 Rodrigo Duterte returns from Hong Kong and Interpol is waiting on the jet bridge. That same night he takes off again, without having been home.", avail=after("2025.3.11", "NOT = { has_completed_focus = mdr_phi_P68 }"), ai=60, cost=5)
N("P67", "P38A", "refuse_treaty", [POL, DIP], [pp(-7), party(P_PDP, 0.03), stab(0.02), opin("GER", N15), corr(3)],
  "Aquí hay tribunales", "Refuse the ICC Warrant", "El avión de Hong Kong aterriza, él baja, saluda y se va a Davao. Los tribunales de acá tienen el caso desde 2016, en la misma carpeta.",
  "The plane from Hong Kong lands, he gets off, waves and goes home to Davao. The courts here have had the case since 2016, in the same folder.", avail=after("2025.3.11"), ai=ALT, mutex=("P66",), cost=5)
N("P73", "P38A", "refuse_treaty2", [POL], [pp(17), party(P_PDP, 0.04), stab(0.01), corr(3)],
  "El Senado archiva el caso", "The Senate Shelves the Impeachment", "La vicepresidenta Sara Duterte fue acusada en febrero de 2025 por el uso de fondos confidenciales. En la planilla de gastos firmó alguien que se llama como una marca de papas fritas.",
  "Vice President Sara Duterte was impeached in February 2025 over the use of confidential funds. The expense sheet is signed by someone named after a brand of crisps.", avail=after("2025.8.6"), ai=60)
N("P74", "P38A", "Generic_Political_Purge", [POL, COR], [corr(-5), party(P_PDP, -0.05), stab(-0.06), pp(-13), fire(9, 200)],
  "Inhabilitada de por vida", "Bar the Vice President from Office", "Dieciséis votos de veinticuatro. La que encabezaba todas las encuestas para 2028 no puede presentarse, y su padre tampoco vota en persona.",
  "Sixteen votes out of twenty-four. The woman who led every poll for 2028 cannot stand, and her father cannot vote in person either.", avail=after("2025.8.6"), ai=ALT, mutex=("P73",))

# ================================================================ S: Mindanao, the communists and the police
N("S0", "", "generic_counter_insurgency_icon", [MIL, STA], [exp(5), pp(9), ws(0.01)],
  "Tres guerras y una policía", "Internal Security", "En 2000 el Ejército pelea contra los moros en Lanao, contra los comunistas en Samar y contra secuestradores en Joló, con los mismos camiones.",
  "In 2000 the army is fighting the Moros in Lanao, the communists in Samar and kidnappers in Jolo, with the same lorries.", ai=60, cost=5)
R("S1", pre="S0")
R("S30", pre="S0")
R("S50", pre="S0")
N("S42", "S6", "accept_treaty", [POL, STA], [milf(-11), stab(-0.05), pp(-23), opin("MAY", R25), party(P_LAKAS, -0.03), fire(12, 400)],
  "Firmar en Kuala Lumpur igual", "Sign the MOA-AD Anyway", "El 4 de agosto de 2008 los embajadores ya estaban sentados cuando la Corte suspendió la firma. Se firma lo mismo. La Corte se entera por la foto.",
  "On 4 August 2008 the ambassadors were already in their seats when the Court suspended the signing. It is signed all the same. The Court learns of it from the photograph.", avail=after("2008.8.4"), ai=ALT)
mx("S7", "S42")
R("S8", pre="S7|S42")
N("S43", "S11", "Generic_War_Propaganda05", [MIL, POL], [ws(0.07), milf(13), stab(-0.04), exp(11), pp(13)],
  "Cuarenta y cuatro ataúdes", "Avenge the Fallen 44", "En la base de Villamor las viudas esperan al presidente, que ese día inauguraba una fábrica de autos. El Congreso entierra la ley y el Ejército pide munición.",
  "At Villamor air base the widows wait for the president, who that day was opening a car factory. Congress buries the law and the army asks for ammunition.", avail=after("2015.1.29"), ai=ALT, mutex=("S12",))
R("S13A", pre="S12")
R("S13B", pre="S12|S43")
N("S44", "S21", "Generic_Secret_Meeting", [MIL, STA], [stab(-0.03), milf(3), pp(-19), ws(-0.03), fire(13, 60)],
  "Cambiar al cura por los padres", "The Marawi Prisoner Exchange", "Los Maute ofrecen soltar al padre Chito Suganob a cambio de su madre y su padre, presos en Davao. Un clérigo musulmán hace de cartero entre los dos lados del puente de Mapandi.",
  "The Mautes offer to free Father Chito Suganob in exchange for their mother and father, held in Davao. A Muslim cleric carries the messages between the two sides of Mapandi bridge.", avail=after("2017.6.1"), ai=ALT, cost=5)
N("S45", "S21", "Generic_Firebombing", [MIL], [exp(19), ws(0.03), milf(-5), opin("USA", R15), opin("AST", R15), man(-2000)],
  "Casa por casa", "Retake Marawi Block by Block", "Cinco meses. Los francotiradores usan los agujeros de los propios muros, las casas de Marawi tienen sótano por los clanes, y la aviación alguna vez se equivoca de calle.",
  "Five months. The snipers use the holes in the walls themselves, houses in Marawi have cellars because of the clan feuds, and the air force sometimes gets the street wrong.", avail=after("2017.6.1"), ai=60, mutex=("S44",), cost=5)
R("S22", pre="S44|S45")
R("S23", pre="S44|S45", add=[fire(14, 1500)])
R("S17A", pre="S15A & S16A")
N("S46", "S35", "Generic_Outside_Aid", [POL, STA], [npa(-3), stab(0.02), pp(11)],
  "Oslo, otra vez", "The 2016 Oslo Talks", "En agosto de 2016 sueltan a dieciocho comandantes para que viajen a negociar. El jefe del partido vive en Utrecht desde 1987 y fue profesor del presidente.",
  "In August 2016 eighteen commanders are released so that they can travel to negotiate. The party's leader has lived in Utrecht since 1987 and once taught the president.", avail=after("2016.8.22"), ai=50, cost=5)
N("S47", "S46", "Generic_Tear_Paper", [MIL, POL], [npa(3), ws(0.03), pp(13), stab(-0.02)],
  "Se acabó en Bukidnon", "End the Peace Talks", "En una emboscada en Bukidnon muere una beba de cuatro meses. La proclamación 360 cierra la mesa de Oslo y la 374 llama terroristas a los que ayer eran delegados.",
  "In an ambush in Bukidnon a four-month-old girl is killed. Proclamation 360 closes the Oslo table and 374 calls terrorists those who yesterday were delegates.", avail=after("2017.11.23"), ai=60, cost=5)
N("S48", "S46", "accept_treaty", [POL, STA], [npa(-13), stab(0.05), pp(-23), money(-0.17), party(P_AKB, 0.03), party(P_CPP, 0.02), fire(15, 500)],
  "Una tregua con mapa", "A Mapped Ceasefire", "Cuarenta y ocho años de guerra y es la primera vez que los dos lados marcan en el mismo mapa dónde está cada uno. Coinciden bastante.",
  "Forty-eight years of war and it is the first time both sides mark on the same map where each one is. They agree more often than not.", avail=after("2017.4.6"), ai=ALT, mutex=("S47",), cost=5)
R("S38", pre="S34|S47")
R("S41", pre="S31|S48")
R("S40", pre="S36 & S38")
N("S56", "S51", "Generic_Enough", [STA, DIP], [corr(-5), stab(0.02), opin("KOR", R15), pp(-13)],
  "Dentro del cuartel central", "Disband the Anti-Drug Squad", "Un empresario coreano, Jee Ick-joo, fue secuestrado por policías antidrogas y estrangulado en el estacionamiento de Camp Crame, a metros del despacho del jefe. Se disuelve la unidad entera.",
  "A Korean businessman, Jee Ick-joo, was kidnapped by drug squad officers and strangled in the car park of Camp Crame, yards from the chief's office. The whole unit is disbanded.", avail=after("2017.1.30"), ai=55)
N("S57", "S51", "Generic_Disguise", [STA], [corr(5), pp(17), stab(-0.03), fire(16, 9, "KOR")],
  "Son unos pocos", "Deny Police Corruption", "El cuarenta por ciento de la policía es corrupta, según el propio presidente. El caso se atribuye al otro sesenta que miraba para otro lado.",
  "Forty per cent of the police are corrupt, by the president's own estimate. The case is put down to the other sixty, who were looking elsewhere.", avail=after("2017.1.30"), ai=ALT, mutex=("S56",))

# ================================================================ C: the West Philippine Sea
N("C30", "C8", "refuse_treaty2", [DIP, NAV], [pp(-11), ws(-0.03), opin("CHI", R15), stab(-0.02)],
  "Los dos nos vamos", "Withdraw from Scarborough", "En junio de 2012, con un tifón en camino y un arreglo hecho en Washington, los barcos filipinos dejan Scarborough. Los chinos no.",
  "In June 2012, with a typhoon on the way and a deal made in Washington, the Philippine ships leave Scarborough. The Chinese do not.", avail=after("2012.6.15"), ai=60, cost=5)
N("C31", "C8", "coastal_fort", [NAV, MIL], [ws(0.07), nexp(13), opin("CHI", N25), money(-0.11), fire(17, 8, "CHI")],
  "Nadie se mueve", "Hold Scarborough", "El Gregorio del Pilar fue guardacostas de Estados Unidos y tiene cuarenta y cinco años. Se queda en la boca de la laguna, solo, con las luces prendidas.",
  "The Gregorio del Pilar was a US coastguard cutter and is forty-five years old. She stays at the mouth of the lagoon, alone, with her lights on.", avail=after("2012.6.15"), ai=ALT, mutex=("C30",), cost=5)
R("C9", pre="C30|C31")
N("C37", "C12B", "Generic_Pawns", [DIP, STA], [opin("CHI", R25), stab(-0.04), pp(7), ws(-0.02), party(P_PDP, -0.02)],
  "Un pequeño incidente marítimo", "Downplay the Gem-Ver Sinking", "El 9 de junio de 2019 un barco chino parte en dos al Gem-Ver y se va. Veintidós pescadores flotan seis horas agarrados a los bidones, hasta que los recoge un barco vietnamita.",
  "On 9 June 2019 a Chinese ship cuts the Gem-Ver in two and leaves. Twenty-two fishermen float for six hours clinging to drums until a Vietnamese boat picks them up.", avail=after("2019.6.9"), ai=55, cost=5)
N("C38", "C12B", "Canned_Fish", [DIP, STA], [opin("CHI", N15), opin("VIE", R25), stab(0.03), pp(-7), fire(19, 700)],
  "Que paguen el barco", "Demand Compensation for the Gem-Ver", "Se manda la factura a Pekín con foto, eslora y el precio del pescado. Y otra carta, a Tien Giang, para el patrón que dio de comer a veintidós desconocidos.",
  "The bill goes to Beijing with a photograph, the boat's length and the price of the fish. And another letter to Tien Giang, for the skipper who fed twenty-two strangers.", avail=after("2019.6.9"), ai=ALT, mutex=("C37",), cost=5)
N("C32", "C16B", "TAI_navy_forces", [DIP, NAV], [pp(17), ws(0.03), opin("CHI", N15), opin("USA", R15), idea("mdr_phi_assertive_wps")],
  "Que se vea todo", "Publicise Chinese Incursions", "Un periodista en cada patrullero. La transparencia es barata: una cámara de celular contra un cañón de agua, y el video está en el noticiero de las seis.",
  "A reporter on every patrol boat. Transparency comes cheap: a phone camera against a water cannon, and the video is on the six o'clock news.", avail=after("2023.2.6"), ai=60)
R("C15A", pre="C13A|C14A")
R("C16A", pre="C15A|C32")
R("C17A", pre="C15A|C32")
R("C18", pre="C15A|C16B")
R("C27", pre="C17A")
N("C34", "C16A", "Generic_Naval_Treaty", [DIP, NAV], [opin("CHI", R15), stab(0.02), pp(-7)],
  "Agua y arroz para el Sierra Madre", "Resupply the Sierra Madre", "El 17 de junio de 2024 suben a los botes filipinos con hachas y un marino pierde el pulgar. Un mes después se firma un arreglo provisorio: pasan los víveres y nadie dice qué más.",
  "On 17 June 2024 men with axes board the Philippine boats and a sailor loses his thumb. A month later a provisional arrangement is signed: the supplies get through and nobody says what else.", avail=after("2024.7.21"), ai=60)
N("C35", "C16A", "generic_ship1", [NAV, MIL], [idea("mdr_phi_concrete_ship"), money(-0.09), ws(0.04), opin("CHI", N25), fire(18, 12, "CHI")],
  "Cemento de noche", "Reinforce the Sierra Madre", "El barco encallado en 1999 está sostenido por óxido y costumbre. Cada caja de leche en polvo lleva abajo una bolsa de cemento de fraguado rápido.",
  "The ship run aground in 1999 is held up by rust and habit. Under every carton of powdered milk there is a bag of quick-setting cement.", avail=after("2024.7.21"), ai=ALT, mutex=("C34",))
idea_def("concrete_ship", "navy_strengthened", {"army_defence_factor": 0.04, "war_support_factor": 0.03, "stability_factor": -0.01}, "El barco de hormigón", "Reinforced Sierra Madre",
         "Ya no flota, y esa es la idea.", "It no longer floats, and that is the idea.")
N("C36", "C16A", "Generic_Bell_Tolls", [DIP], [opin("CHI", R50), rmidea("mdr_phi_sierra_madre"), stab(-0.07), ws(-0.07), money(0.41), pp(-17), party(P_PDP, 0.03)],
  "Remolcarlo a casa", "Remove the Sierra Madre", "Pekín dice que se lo prometieron. Nadie encuentra el papel, y se cumple igual. Los ocho marinos bajan con las gallinas que criaban a bordo.",
  "Beijing says it was promised. Nobody can find the paper, and it is honoured all the same. The eight marines come ashore with the hens they kept on board.", avail=after("2024.7.21"), ai=ALT, mutex=("C34", "C35"))
N("C40", "C21", "350_ship_navy", [NAV, ECO], [money(-0.13), build(CLUZON, "dockyard"), opin("USA", R25), nexp(9)],
  "La Marina se queda con el muelle", "The Navy Takes Over Subic Shipyard", "Hanjin quebró en 2019 debiendo mil trescientos millones, y era el quinto astillero del mundo. Un fondo estadounidense compra las grúas y la Marina alquila la parte norte.",
  "Hanjin went under in 2019 owing one point three billion, and it was the fifth largest shipyard in the world. An American fund buys the cranes and the navy rents the northern part.", avail=after("2022.3.8"), ai=55)
N("C41", "C21", "Trade_with_the_east", [NAV, ECO], [money(0.37), build(CLUZON, "dockyard"), opin("CHI", R25), opin("USA", N25), stab(-0.03)],
  "Dos empresas chinas interesadas", "Chinese Bids for Subic Shipyard", "Ofrecen al contado por Subic, que mira de frente a Scarborough. El almirante a cargo de la bahía pregunta en voz alta si alguien miró un mapa.",
  "They offer cash for Subic, which looks straight out at Scarborough. The admiral in charge of the bay asks aloud whether anyone has looked at a map.", avail=after("2019.1.20"), ai=ALT, mutex=("C40",))

# ================================================================ X: diplomacy
N("X29", "X12", "Generic_Ripping_Papers", [DIP, COR], [corr(-4), opin("CHI", N15), stab(0.02), pp(-7)],
  "Devolver la banda ancha", "Cancel the ZTE Contract", "Un contrato de trescientos veintinueve millones, un campo de golf en Shenzhen y un testigo que desaparece en el aeropuerto y aparece en un convento. Se cancela en octubre de 2007.",
  "A contract for three hundred and twenty-nine million, a golf course in Shenzhen and a witness who vanishes at the airport and turns up in a convent. It is cancelled in October 2007.", avail=after("2007.10.2"), ai=60, cost=5)
N("X30", "X12", "internet", [DIP, ECO], [corr(6), money(-0.11), opin("CHI", R25), growth(), party(P_LAKAS, -0.03)],
  "Conectar igual al país", "Go Ahead with the ZTE Network", "Los sobreprecios ya están incluidos, dice el ministro, así que por lo menos que haya internet en Samar.",
  "The mark-ups are already included, says the minister, so at least let there be internet in Samar.", avail=after("2007.10.2"), ai=ALT, mutex=("X29",), cost=5)
N("X31", "X22B", "accept_treaty", [DIP, MIL], [opin("USA", R25), pp(7), exp(5), opin("CHI", N15)],
  "Retirar la carta", "Restore the VFA", "El VFA se canceló por la visa de un senador y se prorrogó tres veces. En julio de 2021 el ministro de Defensa estadounidense viaja a Manila y vuelve con la carta de cancelación en el bolsillo.",
  "The VFA was cancelled over a senator's visa and extended three times. In July 2021 the US defence secretary flies to Manila and goes home with the cancellation letter in his pocket.", avail=after("2021.7.30"), ai=70, cost=5)
N("X32", "X22B", "Generic_Bell_Tolls", [DIP, MIL], [rmidea("mdr_phi_vfa"), rmidea("mdr_phi_balikatan"), opin("USA", N50), opin("CHI", R50), money(0.29), ws(-0.05), pp(13)],
  "Ciento ochenta días y adiós", "End the VFA", "El último instructor cierra el gimnasio de Zamboanga. En Olongapo un bar que se llamaba California pasa a llamarse Pekín, con la misma heladera.",
  "The last instructor locks the gymnasium in Zamboanga. In Olongapo a bar called California becomes one called Beijing, with the same fridge.", avail=after("2021.7.30"), ai=ALT, mutex=("X31",), cost=5)
R("X23", pre="X21A|X31|X32")
R("X25", pre="X11 & X23")
N("X33", "X14", "generic_airport_icon", [DIP, STA], [stab(0.03), money(-0.13), opin("KUW", N25), pp(9), fire(20, 8, "KUW")],
  "Nadie más viaja a Kuwait", "Ban Workers from Going to Kuwait", "En febrero de 2018 encuentran a Joanna Demafelis, empleada doméstica de Iloilo, en el congelador de un departamento vacío hacía más de un año. Hay aviones para quien quiera volver.",
  "In February 2018 Joanna Demafelis, a maid from Iloilo, is found in the freezer of a flat that had been empty for more than a year. There are planes for anyone who wants to come home.", avail=after("2018.2.12", "country_exists = KUW"), ai=60)
N("X34", "X14", "accept_treaty", [DIP, ECO], [money(0.05), opin("KUW", R15), stab(-0.02), opin("SAU", R15)],
  "Un contrato en dos idiomas", "A Labour Agreement with Kuwait", "Doscientas cincuenta mil filipinas trabajan ahí y sus familias comen de eso. Se pide que guarden el pasaporte ellas y que haya un teléfono.",
  "A quarter of a million Filipinas work there and their families eat from it. The request is that they keep their own passports and that there be a telephone.", avail=after("2018.2.12", "country_exists = KUW"), ai=25, mutex=("X33",))
R("X15", pre="X33|X34")
N("X35", "X24", "generic_convoy", [DIP, STA], [stab(0.02), money(-0.07), pp(7), opin("CHI", R15)],
  "Ciento cincuenta mil camas en Batanes", "Prepare for Refugees from Taiwan", "Esa es la cuenta: los filipinos que trabajan en Taiwán. Se cuentan transbordadores, pistas y mantas, y no se dice para qué lado se dispararía.",
  "That is the sum: the Filipinos who work in Taiwan. Ferries, runways and blankets are counted, and nobody says which way anyone would shoot.", avail=after("2023.4.1"), ai=50)
N("X36", "X24", "alliance", [DIP, MIL], [opin("TAI", R50), opin("USA", R50), opin("CHI", N50), ws(0.05), stab(-0.05), fire(21, 9, "CHI")],
  "Si arde Taiwán, ardemos", "Commit to Defending Taiwan", "Cagayán está a cuatrocientos kilómetros de Kaohsiung. Se firma que las pistas de Lal-lo y Camilo Osias sirven también para eso, con todas las letras.",
  "Cagayan is four hundred kilometres from Kaohsiung. It is put in writing that the runways of Lal-lo and Camilo Osias are for that too, in so many words.", avail=after("2023.4.1", "country_exists = TAI"), ai=ALT, mutex=("X35",))
N("X37", "X22A", "Generic_MLRS", [DIP, MIL], [exp(11), opin("USA", R25), opin("CHI", N25), idea("mdr_phi_typhon"), fire(22, 10, "CHI")],
  "El Typhon se queda en Laoag", "Keep the Typhon Missiles", "Vino para un ejercicio en abril de 2024 y nadie lo embaló. Desde Ilocos sus misiles llegan a Cantón. Pekín pide que se lo lleven; Manila pide precio.",
  "It came for an exercise in April 2024 and nobody packed it up. From Ilocos its missiles reach Canton. Beijing asks for it to be taken away; Manila asks for the price.", avail=after("2024.4.11"), ai=55)
idea_def("typhon", "SPYSAT_system", {"army_defence_factor": 0.05, "war_support_factor": 0.02, "stability_factor": -0.01}, "Lanzador en Laoag", "Typhon Missiles",
         "Llegó por quince días.", "It came for a fortnight.")
N("X38", "X22A", "refuse_treaty", [DIP], [opin("CHI", R25), opin("USA", N15), stab(0.02), ws(-0.02)],
  "Era un ejercicio", "Send the Typhon Missiles Back", "El avión de carga vuelve a Lewis-McChord con los cuatro remolques. En Laoag quedan las marcas de las ruedas y un quiosco que vendió mucho café.",
  "The cargo plane goes back to Lewis-McChord with the four trailers. What is left in Laoag are the wheel marks and a stall that sold a great deal of coffee.", avail=after("2024.4.11"), ai=ALT, mutex=("X37",))
N("X39", "X5", "Generic_Bell_Tolls", [DIP, STA], [opin("JAP", R25), money(0.17), stab(-0.03)],
  "La estatua desapareció un viernes", "Remove the Comfort Women Statue", "La mujer con los ojos vendados del bulevar Roxas recordaba a mil filipinas esclavizadas por el Ejército japonés. La sacan de noche, por «obras de desagüe», tres meses después de la visita de una ministra.",
  "The blindfolded woman on Roxas Boulevard stood for a thousand Filipinas enslaved by the Japanese army. She is removed at night, for «drainage works», three months after a minister's visit.", avail=after("2018.4.27"), ai=50, cost=5)
N("X40", "X5", "Generic_Woman", [DIP, STA], [opin("JAP", N15), opin("KOR", R15), stab(0.04), pp(-7)],
  "Las abuelas de Mapanique", "Support the Comfort Women", "Quedan pocas y cantan: contaron lo que pasó en la Casa Roja en una canción, porque hablando no podían. La estatua sigue donde está.",
  "Few are left and they sing: they told what happened in the Red House in a song, because they could not say it. The statue stays where it is.", avail=after("2018.4.27"), ai=ALT, mutex=("X39",), cost=5)
N("X42", "X2", "Church_icon", [DIP, STA], [opin("USA", R25), stab(0.04), pp(11)],
  "Las campanas de Balangiga", "The Bells of Balangiga", "Tres campanas que avisaron un ataque en 1901 y que los estadounidenses se llevaron como trofeo después de arrasar Samar. Vuelven a la iglesia el 15 de diciembre de 2018 y suenan desafinadas.",
  "Three bells that signalled an attack in 1901 and that the Americans took as a trophy after laying Samar waste. They return to the church on 15 December 2018 and ring out of tune.", avail=after("2018.12.11"), ai=60, cost=5)

# ================================================================ E: economy
R("E11", pre="E9|E10")   # E9 and E10 exclude each other: asking for both made it unreachable
N("E64", "E9|E10", "Eu_nuclear_power", [ECO, DIP], [idea("mdr_phi_small_reactors"), opin("USA", R25), money(-0.19), pp(-7)],
  "Reactores chicos", "Small Reactors", "Bataán se terminó en 1984, costó dos mil trescientos millones y no encendió una bombilla: está a nueve kilómetros de un volcán. En 2023 se firma con Washington para empezar de cero, en otro lado y en miniatura.",
  "Bataan was finished in 1984, cost two point three billion and never lit a bulb: it is nine kilometres from a volcano. In 2023 a deal is signed with Washington to start from scratch, elsewhere and in miniature.", avail=after("2023.11.17"), ai=45)
mx("E11", "E64")
idea_def("small_reactors", "nuclear_energy", {"energy_gain_multiplier": 0.05, "research_speed_factor": 0.013, "consumer_goods_factor": 0.007}, "Reactores chicos", "Small Reactors",
         "Caben en un barco. Se decidió que no vayan en un barco.", "They fit on a ship. It was decided not to put them on a ship.")
R("E34", pre="E17 & E31")
R("E42", pre="E41A|E41B")
N("E65", "E42", "embargo", [ECO, DIP], [money(-0.23), growth(), opin("CHI", N15), build(CARAGA, "industrial_complex"), fire(23, 600)],
  "Ni una piedra sin refinar", "Ban Raw Ore Exports", "Indonesia lo hizo y hoy funde la mitad del níquel del mundo. Surigao embarca tierra roja hacia China desde hace veinte años y le queda el color en los techos.",
  "Indonesia did it and today smelts half the world's nickel. Surigao has been shipping red earth to China for twenty years and is left with the colour on its roofs.", avail=after("2025.2.3"), ai=ALT)
N("E66", "E42", "generic_convoy", [ECO], [money(0.21), opin("CHI", R15), stab(-0.01)],
  "Tierra roja a granel", "Keep Exporting Raw Ore", "El Senado aprueba prohibir la exportación de mineral y la comisión final lo borra. Los barcos del puerto de Nonoc no llegan a enterarse.",
  "The Senate votes to ban ore exports and the final committee crosses it out. The ships at Nonoc port never hear about it.", avail=after("2025.6.9"), ai=60, mutex=("E65",))
N("E69", "E50", "Generic_Loadsamoney", [ECO, STA], [money(-0.37), stab(0.03), opin("VIE", R25), corr(4), fire(24, 700)],
  "Arroz a mil doscientos dólares", "The 2008 Rice Crisis", "En abril de 2008 Manila compra en pánico y el precio del mundo la persigue. En Payatas la cola del arroz subsidiado se custodia con fusiles.",
  "In April 2008 Manila buys in a panic and the world price chases it. In Payatas the queue for subsidised rice is guarded with rifles.", avail=after("2008.4.1"), ai=55)
N("E70", "E50", "Focus_Rationing", [ECO, STA], [stab(-0.02), corr(-3), pp(-11), growth()],
  "Media taza de arroz", "Rice Rationing and Irrigation", "Los restaurantes sirven media porción, los pobres tienen tarjeta y la plata del pánico va a los canales de Nueva Écija.",
  "Restaurants serve half portions, the poor have a card and the panic money goes to the canals of Nueva Ecija.", avail=after("2008.4.1"), ai=25, mutex=("E69",))
R("E51", pre="E69|E70")
R("E53", pre="E69|E70")
N("E73", "E53", "Generic_Veggies", [ECO, COR], [corr(-3), money(-0.03), stab(0.02)],
  "La cebolla más cara del mundo", "The 2022 Onion Crisis", "En diciembre de 2022 el kilo vale más que el de carne y una novia lleva un ramo de cebollas. En la aduana aparecen contenedores de «pasteles» que huelen.",
  "In December 2022 a kilo costs more than beef and a bride carries a bouquet of onions. At customs there are containers of «pastries» that smell.", avail=after("2022.12.20"), ai=40, cost=5)
N("E71", "E50", "Farm_national_movement", [ECO, STA], [stab(0.05), npa(-5), party(P_AKB, 0.03), party(P_LP, -0.02), money(-0.11), fire(25, 800)],
  "Repartir Hacienda Luisita", "Redistribute Hacienda Luisita", "Cuatro mil novecientas hectáreas de caña de la familia del presidente. La Corte ordena en 2011 repartirlas entre seis mil trabajadores, siete años después de que mataran a siete en la puerta.",
  "Four thousand nine hundred hectares of sugar cane belonging to the president's family. In 2011 the Court orders them shared among six thousand workers, seven years after seven were killed at the gate.", avail=after("2011.11.22"), ai=50)
N("E72", "E50", "generic_bank", [ECO], [money(0.13), npa(5), stab(-0.05), party(P_LP, 0.02), corr(4)],
  "Acciones en vez de tierra", "The Stock Option for Luisita Farmers", "Cada trabajador es socio de la hacienda y cobró de dividendo, algunas semanas, nueve pesos y medio.",
  "Every worker is a shareholder in the estate and has received as a dividend, some weeks, nine and a half pesos.", avail=after("2011.11.22"), ai=ALT, mutex=("E71",))
R("E54", pre="E71|E72")
N("E74", "E4", "Focus_Dice_Roll", [ECO], [money(0.23), corr(5), opin("CHI", N15), growth()],
  "Casinos para el otro lado del mar", "Offshore Gaming Operators", "Sesenta empresas reciben licencia para que gente en China apueste desde su cama. En Pasay los edificios se alquilan enteros, los carteles cambian de idioma y las ventanas se tapan.",
  "Sixty companies are licensed so that people in China can gamble from bed. In Pasay whole buildings are let, the signs change language and the windows are covered over.", avail=after("2016.9.1"), ai=40)
N("E75", "E74", "Generic_Policeman", [ECO, COR], [money(-0.19), corr(-6), stab(0.03), opin("CHI", R25), fire(26, 60)],
  "Cerrarlos antes de fin de año", "Ban Offshore Gaming", "Adentro había casinos, y después estafas, y después cuartos con esposas. El 22 de julio de 2024 el presidente lo dice en el Congreso y es la única frase que aplauden los dos bandos.",
  "Inside there were casinos, then scams, then rooms with handcuffs. On 22 July 2024 the president says it in Congress and it is the only sentence both sides applaud.", avail=after("2024.7.22"), ai=65)
N("E76", "E74", "economic_black_market", [ECO], [money(0.31), corr(8), stab(-0.05), opin("CHI", N25)],
  "Cobrarles más", "Tax Offshore Gaming", "Pagan el alquiler de media bahía y el gobierno descubre que los puede llamar «licencias de juego por internet». Los gritos se oyen igual.",
  "They pay the rent on half the bay and the government discovers it can call them «internet gaming licences». The screams can be heard just the same.", avail=after("2024.7.22"), ai=ALT, mutex=("E75",))
N("E77", "E13", "economic_water_supply", [ECO, POL], [money(-0.13), pp(19), stab(0.03), party(P_PDP, 0.03), idea("mdr_phi_water_contracts")],
  "Romper los contratos del agua", "Cancel the Water Contracts", "Un tribunal de Singapur manda pagar a las dos empresas que venden el agua de Manila porque no las dejaron subir la tarifa. El presidente promete cárcel a los dueños; los dueños renuncian al dinero en una semana.",
  "A tribunal in Singapore orders the state to pay the two companies that sell Manila its water because they were not allowed to raise the rate. The president promises the owners jail; the owners give up the money within a week.", avail=after("2019.12.3"), ai=50)
idea_def("water_contracts", "water_crisis", {"receiving_investment_cost_modifier": 0.05, "stability_factor": 0.02}, "Contratos rotos", "Cancelled Water Contracts",
         "La canilla cuesta lo mismo y el inversor pregunta dos veces.", "The tap costs the same and the investor asks twice.")
N("E78", "E13", "generic_banks", [ECO], [money(-0.27), growth(), stab(-0.03), pp(-7)],
  "Pagar el fallo de Singapur", "Honour the Singapore Arbitration", "Un contrato es un contrato, y sube el recibo. En marzo Manila estuvo una semana sin agua, así que el recibo se lee con atención.",
  "A contract is a contract, and the bill goes up. In March Manila went a week without water, so the bill is read with care.", avail=after("2019.12.3"), ai=ALT, mutex=("E77",))

# ================================================================ D: typhoons and climate
R("D11", pre="D5 & D10A|D10B")
N("D34", "D8", "focus_generic_commission", [STA, COR], [corr(-4), stab(0.03), money(0.19), opin("USA", R15), opin("GER", R15)],
  "Un portal para cada peso", "Publish Foreign Aid Spending", "Cincuenta y siete países mandaron ayuda. Se publica cuánto, de quién y dónde está. En la tercera columna hay huecos y los periodistas viajan a los huecos.",
  "Fifty-seven countries sent aid. How much, from whom and where it is are all published. The third column has gaps and the reporters travel to the gaps.", avail=after("2013.11.18"), ai=50, cost=5)
N("D35", "D8", "Generic_Factionalism", [POL], [pp(19), corr(5), stab(-0.05), party(P_LP, -0.03), party(P_PFP, 0.04), fire(27, 500)],
  "El alcalde es de los otros", "The Tacloban Aid Dispute", "Tacloban es de los Romualdez, primos de Imelda, y el presidente es un Aquino. Un ministro se lo recuerda al alcalde, y la reunión queda filmada con los muertos todavía en la calle.",
  "Tacloban belongs to the Romualdezes, Imelda's cousins, and the president is an Aquino. A minister reminds the mayor of it, and the meeting is filmed with the dead still in the street.", avail=after("2013.11.18"), ai=20, mutex=("D34",), cost=5)
R("D9", pre="D34|D35")
N("D36", "D14", "Danger_Focus_Alt2", [STA, ENV], [stab(-0.01), money(-0.05), idea("mdr_phi_taal_zone")],
  "Nadie vuelve a la isla", "Ban Settlement on Taal Volcano", "El 12 de enero de 2020 el Taal despierta en veinte minutos. En la isla vivían cinco mil personas dentro de un volcán, y trabajaban de pasear turistas a caballo hasta el cráter.",
  "On 12 January 2020 Taal wakes in twenty minutes. Five thousand people lived on the island, inside a volcano, and made their living taking tourists on horseback up to the crater.", avail=after("2020.1.12"), ai=55)
idea_def("taal_zone", "mdr_sys_disaster_moderate", {"mdr_disaster_resilience": 0.05, "consumer_goods_factor": 0.003}, "Zona prohibida del Taal", "Taal No-Go Zone",
         "Quedaron los caballos blancos, grises de ceniza.", "The white horses stayed, grey with ash.")
N("D37", "D14", "BOS_horse", [STA], [money(0.04), stab(0.02), pp(5), fire(28, 500)],
  "Los caballos también son casa", "Let the Taal Residents Return", "Vuelven en bote a darles de comer, con permiso de ocho horas. Después de doce. Después ya no se firma.",
  "They go back by boat to feed them, with an eight-hour permit. Then twelve. Then nobody signs any more.", avail=after("2020.1.12"), ai=ALT, mutex=("D36",))
N("D38", "D21", "Dutch_Watermanagement", [ECO, DIP], [money(-0.29), opin("CHI", R25), stab(-0.03), build(SLUZON, "infrastructure"), idea("mdr_phi_kaliwa")],
  "La presa de Kaliwa", "The Kaliwa Dam", "Un crédito chino y seiscientos millones de litros por día para Manila. Trescientos dumagat caminan nueve días desde la Sierra Madre hasta el palacio, en ojotas, para decir que ahí viven.",
  "A Chinese loan and six hundred million litres a day for Manila. Three hundred Dumagat walk nine days from the Sierra Madre to the palace, in flip-flops, to say that they live there.", avail=after("2021.12.1"), ai=45)
idea_def("kaliwa", "water_conservation", {"stability_factor": 0.01, "productivity_growth_modifier": 0.003}, "Agua de Kaliwa", "Kaliwa Water",
         "La canilla de Manila tiene río nuevo.", "Manila's tap has a new river.")
N("D39", "D21", "BRA_protect_the_amazon", [ENV, STA], [stab(0.03), opin("CHI", N15), "mdr_phi_ngo_step_down = yes", money(-0.05), idea("mdr_phi_windbreak")],
  "La montaña que frena tifones", "Protect the Sierra Madre Forests", "Cada temporada la Sierra Madre le quita fuerza al viento antes de Manila, gratis. Se arreglan las cañerías, que pierden más agua de la que daría la presa.",
  "Every season the Sierra Madre takes the edge off the wind before Manila, free of charge. The pipes are mended instead: they lose more water than the dam would give.", avail=after("2021.12.1"), ai=ALT, mutex=("D38",))
idea_def("windbreak", "rainforest", {"mdr_disaster_resilience": 0.05, "mdr_pollution_factor": -0.03}, "La muralla verde", "Sierra Madre Forests",
         "Quinientos kilómetros de selva contra el viento.", "Five hundred kilometres of forest against the wind.")
N("D40", "D31", "Tourism_is_our_oil", [STA, ENV], [money(-0.05), pp(11), stab(-0.02), corr(2), fire(29, 300)],
  "Una playa de dolomita", "The Manila Bay Dolomite Beach", "En plena pandemia vuelcan mármol molido de Cebú sobre la orilla más sucia de Manila. Queda blanca, la foto es preciosa y con la primera tormenta se va.",
  "In mid-pandemic they tip crushed marble from Cebu onto the dirtiest shore in Manila. It turns white, the photograph is lovely, and with the first storm it leaves.", avail=after("2020.9.5"), ai=50, cost=5)
N("D41", "D31", "BRA_reforest_amazon", [ENV], [stab(0.02), money(-0.07), pp(-5), idea("mdr_phi_sewers")],
  "Cloacas, sin foto", "Expand the Sewer Network", "Quince de cada cien casas de la capital tienen cloaca. Se ponen caños en Baseco, donde nadie inaugura nada.",
  "Fifteen in every hundred homes in the capital have sewers. Pipes are laid in Baseco, where nobody ever cuts a ribbon.", avail=after("2020.9.5"), ai=20, mutex=("D40",), cost=5)
idea_def("sewers", "health_care2", {"mdr_pollution_factor": -0.05, "stability_factor": 0.02, "monthly_population": 0.007}, "Cloacas en Baseco", "Expanded Sewer Network",
         "Lo que no se ve tampoco huele.", "What cannot be seen cannot be smelt either.")
N("D42", "D24", "icc_justice_court", [ENV, DIP], [pp(13), stab(0.02), opin("ENG", N15)],
  "Las petroleras en el banquillo", "Take Oil Companies to Court", "Sobrevivientes de Haiyan piden a la Comisión de Derechos Humanos que diga si cuarenta y siete empresas tienen que ver. La Comisión investiga siete años y dice que sí, y que no puede hacer nada.",
  "Survivors of Haiyan ask the Human Rights Commission to say whether forty-seven companies had something to do with it. The Commission investigates for seven years and says yes, and that it can do nothing.", avail=after("2019.12.9"), ai=40)

# ================================================================ A: armed forces
R("A50", pre="A3|A4")    # A3 and A4 exclude each other: asking for both made it unreachable
N("A55", "A50", "Generic_Volunteer_Corps", [MIL, STA], [man(5000), stab(0.02), idea("mdr_phi_paid_reserve"), money(-0.07)],
  "Reservistas con sueldo", "Paid Reservists", "El entrenamiento obligatorio se suspendió en 2002 porque mataron a un estudiante, Mark Chua, que denunció coimas. Esta vez va el que quiere, y cobra.",
  "Compulsory training was dropped in 2002 because a student, Mark Chua, was killed after reporting bribes. This time whoever wants to goes, and is paid.", avail=after("2019.6.1"), ai=20, mutex=("A51",))
idea_def("paid_reserve", "volunteer_defenders2", {"army_org_factor": 0.03, "conscription_factor": 0.01, "consumer_goods_factor": 0.004}, "Reserva pagada", "Paid Reserve",
         "Un sábado por mes, con almuerzo.", "One Saturday a month, lunch included.")
R("A43", pre="A30 & A40")
R("A45", pre="A13 & A43")
N("A56", "A53", "focus_generic_court", [MIL, COR], [corr(-6), stab(0.02), exp(-5), pp(-11)],
  "Juzgar al contralor", "Prosecute the Military Comptroller", "Al hijo de un general le encuentran cien mil dólares en el aeropuerto de San Francisco. La madre explica por escrito, con membrete, cuánto recibe un general de regalo. La carta es la mejor prueba del juicio.",
  "A general's son is found with a hundred thousand dollars at San Francisco airport. His mother explains in writing, on headed paper, how much a general receives in presents. The letter is the best evidence at the trial.", avail=after("2011.2.1"), ai=40)
N("A57", "A53", "Generic_Secret_Meeting", [MIL, COR], [money(0.09), corr(5), stab(-0.02), exp(7), fire(30, 400)],
  "Devuelve la mitad y se va a casa", "A Plea Deal for the Comptroller", "Un arreglo: ciento treinta y cinco millones de trescientos tres. En Basilan un batallón pelea con botas compradas por los propios soldados.",
  "A deal: a hundred and thirty-five million out of three hundred and three. In Basilan a battalion is fighting in boots the soldiers bought themselves.", avail=after("2011.2.1"), ai=30, mutex=("A56",))
N("A58", "A6", "Generic_Tear_Paper", [MIL, DIP], [money(-0.04), opin("USA", R25), opin("SOV", N15), aexp(7)],
  "Perder la seña de los Mi-17", "Cancel the Mi-17 Order", "Dieciséis helicópteros rusos pagados en parte. Después de Ucrania, el banco no quiere girar el resto y Washington ofrece treinta y dos Black Hawk hechos en Polonia.",
  "Sixteen Russian helicopters, partly paid for. After Ukraine the bank will not send the rest and Washington offers thirty-two Black Hawks made in Poland.", avail=after("2022.7.27"), ai=60)
N("A59", "A6", "Generic_Transport_Helicopter", [MIL, DIP], [money(-0.13), opin("SOV", R25), aexp(13), exp(5), fire(31, 14, "USA")],
  "Los helicópteros ya están pagos", "Complete the Mi-17 Order", "Vuelan con calor, con barro y con veinticinco soldados. El último pago va en efectivo, en un avión que lleva mangos.",
  "They fly in heat, in mud and with twenty-five soldiers. The last instalment goes in cash, on a plane carrying mangoes.", avail=after("2022.7.27", "country_exists = SOV"), ai=ALT, mutex=("A58",))
N("A62", "A34", "F16", [MIL, AIR], [money(-0.93), aexp(19), opin("USA", R25), opin("CHI", N15), idea("mdr_phi_real_fighters")],
  "Veinte F-16", "Buy the F-16", "Cinco mil quinientos ochenta millones, aprobados por Washington en abril de 2025. Es más que todo el presupuesto de defensa de un año, y vienen con bombas.",
  "Five billion five hundred and eighty million, cleared by Washington in April 2025. That is more than a whole year's defence budget, and they come with bombs.", avail=after("2025.4.1", CALM), ai=25)
N("A63", "A34", "fighter_plane", [MIL, AIR], [money(-0.57), aexp(17), opin("SWE", R25), opin("USA", N15), idea("mdr_phi_real_fighters")],
  "Doce Gripen en una carretera", "Buy the Gripen", "El avión sueco despega de una autopista y lo atienden seis conscriptos. En un país de siete mil islas y pocas pistas, alguien hizo la cuenta.",
  "The Swedish aircraft takes off from a motorway and is serviced by six conscripts. In a country of seven thousand islands and few runways, somebody did the sum.", avail=after("2025.4.1"), ai=30, mutex=("A62",))
idea_def("real_fighters", "air_support", {"air_attack_factor": 0.07, "air_defence_factor": 0.05, "war_support_factor": 0.02}, "Cazas de verdad", "Multirole Fighters",
         "El último se jubiló en 2005 y el país no tuvo ninguno por diez años.", "The last one retired in 2005 and the country had none for ten years.")

# ================================================================ I: society and identity
N("I51", "I12", "refuse_treaty2", [DIP, STA], [opin("MAY", R25), stab(-0.02), pp(-7), milf(2)],
  "Que el sultán llame a su gente", "Back the Sultan of Sulu", "En febrero de 2013 doscientos hombres del sultán de Joló desembarcan en Lahad Datu a reclamar Sabah con un título de 1878. Malasia manda aviones. Manila les pide por radio que vuelvan.",
  "In February 2013 two hundred men of the Sultan of Sulu land at Lahad Datu to claim Sabah with a deed of 1878. Malaysia sends aircraft. Manila asks them over the radio to come back.", avail=after("2013.2.26"), ai=60, cost=5)
N("I52", "I12", "Generic_Redraw_Borders", [DIP], [opin("MAY", N50), ws(0.05), pp(17), idea("mdr_phi_sabah_on_map"), fire(32, 9, "MAY")],
  "Sabah en el pasaporte", "Print Sabah on Passports", "Malasia paga cada año cinco mil trescientos ringgit a los herederos. ¿Alquiler o precio? El idioma del contrato permite las dos lecturas y se imprime una en los pasaportes.",
  "Every year Malaysia pays the heirs five thousand three hundred ringgit. Rent or price? The language of the contract allows both readings and one of them is printed in the passports.", avail=after("2013.2.26", "country_exists = MAY"), ai=ALT, mutex=("I51",), cost=5)
idea_def("sabah_on_map", "Autonomy1", {"war_support_factor": 0.04, "trade_opinion_factor": -0.04, "stability_factor": 0.01}, "Sabah en el mapa", "Sabah on the Map",
         "Ochocientos mil filipinos ya viven allá.", "Eight hundred thousand Filipinos already live there.")
N("I53", "I30", "alg_judge", [STA, POL], [stab(-0.04), pp(13), party(P_LP, -0.03), idea("mdr_phi_vaccine_fear"), fire(33, 420)],
  "Dengvaxia en los tribunales", "The Dengvaxia Trials", "Ochocientos mil chicos recibieron la vacuna del dengue antes de que el laboratorio avisara que podía agravar el primer contagio. Se hacen autopsias por televisión.",
  "Eight hundred thousand children had received the dengue vaccine before the maker warned that it could worsen a first infection. Autopsies are carried out on television.", avail=after("2017.12.1"), ai=60)
idea_def("vaccine_fear", "health_01", {"stability_factor": -0.02, "monthly_population": -0.013}, "Miedo a la jeringa", "Vaccine Hesitancy",
         "La confianza en las vacunas cayó de 93 a 32 por ciento en tres años.", "Confidence in vaccines fell from 93 to 32 per cent in three years.")
N("I54", "I30", "generic_healthcare", [STA], [money(-0.07), stab(0.01), pp(-13), corr(-2)],
  "Análisis antes que cámaras", "Dengue Screening Programme", "Se avisa a cada familia, casa por casa, y se hace un análisis gratis. No sale en el noticiero. La vacuna del sarampión sigue teniendo cola.",
  "Every family is told, house by house, and gets a free blood test. It does not make the news. The measles jab still has a queue.", avail=after("2017.12.1"), ai=ALT, mutex=("I53",))
R("I31", pre="I53|I54")
N("I55", "I32", "Generic_Policeman", [STA], [stab(-0.03), pp(13), money(-0.17), "mdr_border_tighten = yes", "mdr_phi_surveillance_step_up = yes"],
  "Soldados con termómetro", "A Military-Run Lockdown", "Pases de cuarentena, un miembro de la familia por casa y jaulas de perro para los que rompen el toque de queda, en Laguna. El grupo que maneja la pandemia tiene cuatro exgenerales.",
  "Quarantine passes, one family member per household and dog cages for those who break curfew, in Laguna. The team running the pandemic has four former generals.", avail=after("2020.4.1"), ai=50, cost=5)
N("I56", "I32", "Generic_Outside_Aid", [STA], [stab(0.05), pp(-7), "mdr_phi_assembly_step_down = yes", money(-0.05), party(P_LP, 0.03)],
  "La despensa de la calle Maginhawa", "Support the Community Pantries", "Una chica pone una mesa de bambú con arroz y un cartel: dar lo que se pueda, llevar lo que se necesite. En una semana hay ochocientas mesas, y un funcionario que pregunta quién las paga.",
  "A young woman puts out a bamboo table with rice and a sign: give what you can, take what you need. In a week there are eight hundred tables, and one official asking who pays for them.", avail=after("2021.4.14"), ai=30, mutex=("I55",), cost=5)
N("I57", "I42", "Generic_Ripping_Papers", [POL], [MEDIA_UP, pp(17), stab(-0.03), opin("USA", N15), party(P_PDP, 0.02)],
  "Once causas contra Rappler", "Prosecute Rappler", "Un portal con doce fundadoras contó a los muertos y también las cuentas falsas que los justificaban. Se le retira el registro y a su directora la arrestan de noche, para que duerma ahí.",
  "A website with a dozen founders counted the dead and also the fake accounts that justified them. Its registration is withdrawn and its editor arrested at night, so that she has to sleep there.", avail=after("2018.1.15"), ai=45)
N("I58", "I42", "free_internet", [POL, STA], [MEDIA_DOWN, stab(0.02), pp(-11), opin("USA", R15), corr(-2)],
  "Que sigan contando", "Defend Rappler", "La planilla de Rappler y la de la policía no coinciden. Se decide publicar las dos juntas.",
  "Rappler's spreadsheet and the police one do not match. It is decided to publish the two side by side.", avail=after("2018.1.15"), ai=ALT, mutex=("I57",))
R("I43", pre="I57|I58")
N("I59", "I40", "Tourism_is_our_oil", [ECO], [money(0.11), stab(-0.02), corr(3)],
  "Boracay no cierra", "Keep Boracay Open", "Dos millones de visitantes, novecientos hoteles y un caño que da al agua. Las algas verdes, dice la cámara de turismo, son de temporada.",
  "Two million visitors, nine hundred hotels and one pipe that empties into the sea. The green algae, says the tourist board, are seasonal.", avail=after("2018.4.1"), ai=ALT, mutex=("I41",))
N("I60", "I44", "generic_tennis", [STA], [stab(0.05), ws(0.03), money(0.05)],
  "El día sin crímenes", "National Boxing Heroes", "Cuando pelea Manny Pacquiao se vacían las calles, el Ejército y el NPA paran, y la policía de Manila no registra un robo. El 2 de mayo de 2015 pierde por puntos y al día siguiente todo vuelve.",
  "When Manny Pacquiao fights the streets empty, the army and the NPA stop, and Manila's police do not record a single robbery. On 2 May 2015 he loses on points and the next day everything resumes.", avail=after("2015.5.2"), ai=50, cost=5)
N("I64", "I48", "kiira_motors", [ECO, ENV], [money(-0.09), stab(-0.04), growth(), idea("mdr_phi_minibuses"), fire(34, 30)],
  "Jubilar a los jeepneys", "Phase Out the Jeepneys", "Nacieron de jeeps que dejó el Ejército estadounidense en 1945. El minibús que los reemplaza es chino, no tiene santos pintados y cuesta dos millones y medio de pesos a un chofer que gana quinientos por día.",
  "They were born from jeeps the US Army left behind in 1945. The minibus that replaces them is Chinese, has no painted saints and costs two and a half million pesos to a driver who earns five hundred a day.", avail=after("2017.6.19"), ai=50)
idea_def("minibuses", "economy_housing", {"mdr_pollution_factor": -0.04, "productivity_growth_modifier": 0.003, "stability_factor": -0.01}, "Minibuses con aire", "Modernised Jeepneys",
         "Se paga con tarjeta y nadie dice «para po».", "You pay by card and nobody calls out to stop.")
N("I65", "I48", "generic_machinery", [ECO, STA], [stab(0.03), money(-0.05), build(SLUZON, "industrial_complex"), pp(-5)],
  "Motor nuevo, mismo santo", "Locally Built Electric Jeepneys", "Los talleres de Sarao, en Las Piñas, hacen un jeepney eléctrico que parece un jeepney. Lleva la Virgen, el gallo y el nombre de las tres hijas.",
  "The Sarao workshops in Las Piñas build an electric jeepney that looks like a jeepney. It carries the Virgin, the cockerel and the names of the three daughters.", avail=after("2017.6.19"), ai=ALT, mutex=("I64",))
R("I50", pre="I49 & I64|I65")

# ================================================================ meeting points: what comes after a fork, whichever road was taken
R("P48A", pre="P64|P65")
R("S20", pre="S5|S25")
R("S52", pre="S56|S57")
R("S54", pre="S53A|S53B")
R("C20", pre="C3|C5")
R("E16", pre="E14 & E21A|E21B")
R("D15", pre="D3 & D9")
R("D32", pre="D40|D41")
R("A22", pre="A21 & A24")
R("I33", pre="I53|I54")
R("P47", pre="P46")
R("S15A", es="El MILF entrega las armas", en="The MILF Hands In Its Weapons")
