# Structure of the South Africa tree (runs last): forks, joins, shortcuts and dead ends. Helpers: herramientas/arbol_comun.py.
import arbol_comun
arbol_comun.install(globals(), "saf", "SAF")

# ================================================================ repeated focuses and filler
drop("M25", "M31B")  # reserve force, also M31B
drop("M6")           # helicopters and transport, also M28 and M31A
drop("M32")          # one more arms factory
drop("M26")          # special forces, only experience
drop("E53")          # retail trade
drop("E25", "E5")    # Industrial Development Corporation, also E7A
drop("E39")          # agro-processing, also E56
drop("E58", "E20")   # precious metal refineries, also E20
drop("E54", "E9A")   # national infrastructure plan, also the NDP
drop("E40A", "E6A")  # the state companies: the same choice as E6A / E6B, twice
drop("E40B", "E7B")
drop("N30")          # Temane gas, also N9
drop("N24")          # one more smart grid
drop("S25")          # research universities, also T30
drop("S56")          # police commissions, also S31
drop("S57", "S41B")  # support for new farmers, also S41B
drop("R54", "R51")   # corridors, also R21 and R59
drop("R53", "R50")   # banks in the region, also R50
drop("I17", "I9")    # cinema and television, also I9
drop("I16")          # Heritage Day
drop("I10")          # churches
drop("X37", "X8")    # a voice at the IMF, also X8
drop("X36", "X7")    # Security Council reform, also X7
drop("X39", "X38")   # investment summit
drop("T15")          # optics industry
drop("T37")          # Pretoria engineering hub
drop("T34")          # precision instruments
drop("T35", "T23")   # bioinformatics, also T23
drop("T36")          # climate research
drop("P56", "S41A")  # section 25, also S41A


def after(d, *more): return f"date > {d}" + "".join(" " + m for m in more)


# ================================================================ P: politics
N("P7B", "P5", "Generic_Factionalism", [POL], [stab(0.02), party(P_DA, 0.02), pp(-11)],
  "La banca es del partido", "The Seat Belongs to the Party", "Quien cambia de partido pierde el escaño. Dieciséis diputados que ya habían encargado tarjetas nuevas las guardan en un cajón.",
  "Whoever changes party loses the seat. Sixteen MPs who had already ordered new business cards put them away in a drawer.", avail=after("2002.6.1"), ai=ALT, mutex=("P7",))
R("P8", pre="P3 & P7|P7B")
N("P57", "P13A", "focus_generic_conspiracy", [POL, COR], [party(P_ANC, 0.03), corr_up(), stab(-0.02), fire(1, 2560)],
  "Las cintas del espía", "The Spy Tapes", "Alguien grabó por teléfono a los fiscales hablando de fechas. Dieciséis días antes de votar, la fiscalía retira setecientos ochenta y tres cargos y no deja escuchar las cintas.",
  "Somebody recorded the prosecutors discussing dates over the phone. Sixteen days before the vote the prosecution drops seven hundred and eighty-three charges and will not let anyone hear the tapes.", avail=after("2009.3.1"), ai=40, cost=5)
N("P58", "P13A", "judiciary", [POL, COR], [corr_down(), stab(-0.05), party(P_ANC, -0.04), party(P_DA, 0.03), pp(-23)],
  "Que lo decida un juez", "Let a Judge Decide", "Los cargos siguen en pie el día de la elección. El Congreso Nacional Africano necesita un candidato que no tenga que pedir permiso al tribunal de Pietermaritzburg para viajar.",
  "The charges still stand on election day. The African National Congress needs a candidate who does not have to ask the Pietermaritzburg court for leave to travel.", avail=after("2009.3.1"), ai=ALT, mutex=("P57",), cost=5)
R("P15A", pre="P57")
N("P59", "P58", "SAF_ANC_focus", [POL], [pp(37), stab(0.05), party(P_ANC, 0.03), corr_down()],
  "Motlanthe se queda", "Motlanthe Stays", "Iba a cuidar la silla siete meses. Estuvo diez años preso en Robben Island y aprendió a esperar; resulta que también a gobernar.",
  "He was to keep the chair warm for seven months. He spent ten years imprisoned on Robben Island and learned to wait; as it turns out, also to govern.", avail=after("2009.5.1"), ai=ALT)
N("P59B", "P59", "focus_generic_commission", [POL, COR], [corr_down(), stab(0.02), party(P_ANC, -0.02), fire(2, 900)],
  "Una comisión de integridad con llave", "An Integrity Commission with a Key", "Tres veteranos de más de setenta años pueden suspender a un ministro sin pedirle permiso a nadie. En la primera semana reciben cuarenta sobres sin remitente.",
  "Three veterans over seventy may suspend a minister without asking anybody. In the first week they receive forty envelopes with no sender.", avail=after("2010.6.1"), ai=ALT)
N("P14C", "P13A", "police_reform", [POL, COR], [corr_down(), pp(-29), party(P_ANC, -0.03), stab(0.02), tidea("mdr_saf_scorpions", 1825)],
  "Los Escorpiones no se tocan", "The Scorpions Stay", "Investigaron a más de un tercio de quienes iban a votar su cierre. El Parlamento los conserva por once votos y varios diputados faltan por enfermedad.",
  "They were investigating a good many of those due to vote on closing them. Parliament keeps them by eleven votes and several members are absent through illness.", avail=after("2008.10.1"), ai=ALT, mutex=("P14A",))
idea_def("mdr_saf_third_term", "generic_political_pressure", {"stability_factor": -0.05, "political_power_gain": 0.11, "corruption_cost_factor": 0.07},
         "Un tercer mandato", "A Third Term", "La Constitución de 1996 dice dos. Se le agregó una nota al pie.", "The 1996 Constitution says two. A footnote has been added.")
N("P14D", "P13B", "MEX_Defy_the_constitution", [POL, STA], ["mdr_saf_media_up = yes", idea("mdr_saf_third_term"), stab(-0.07), party(P_ANC, -0.05), fire(3, 1100)],
  "Un tercer mandato", "A Third Term", "Hace falta cambiar una palabra del artículo 88. Mandela, con ochenta y nueve años, no dice nada, y todo el país escucha cómo no lo dice.",
  "One word of section 88 has to be changed. Mandela, at eighty-nine, says nothing, and the whole country hears him not saying it.", avail=after("2008.1.1"), ai=ALT, mutex=("P14B",))
N("P15C", "P14D", "Generic_Bell_Tolls", [POL], [pp(41), stab(-0.05), "add_ideas = mdr_saf_technocrats", party(P_DA, 0.05)],
  "El renacimiento no termina", "The Renaissance Never Ends", "Los discursos citan a Yeats y a Langston Hughes. En los barrios citan la lista de espera de las casas.",
  "The speeches quote Yeats and Langston Hughes. The townships quote the housing waiting list.", avail=after("2009.6.1"), ai=ALT)
N("P60", "P17A", "Generic_Enough", [POL, COR], [corr_down(), pp(-17), stab(0.02), fire(4, 150)],
  "Decir que no en Saxonwold", "Saying No in Saxonwold", "En una casa de Johannesburgo le ofrecen al viceministro de Hacienda el ministerio y seiscientos millones de rands. Parte del dinero cabe en una bolsa. Se levanta y se va.",
  "In a Johannesburg house the deputy finance minister is offered the ministry and six hundred million rand. Part of the money fits in a bag. He gets up and leaves.", avail=after("2015.10.1"), ai=40)
idea_def("mdr_saf_captured_treasury", "corruption_10", {"corruption_cost_factor": 0.13, "productivity_growth_modifier": -0.009, "political_power_gain": 0.13, "stability_factor": -0.04},
         "Hacienda capturada", "A Captured Treasury", "La última puerta cerrada del Estado se abrió desde adentro.", "The last locked door in the state was opened from the inside.")
N("P61", "P17A", "economic_black_market", [POL, COR], [idea("mdr_saf_captured_treasury"), corr_up(), money(0.23), pp(43), stab(-0.05), fire(5, 730)],
  "Seiscientos millones en una bolsa", "Six Hundred Million in a Bag", "El viceministro acepta el té, el cargo y la bolsa. Desde el lunes, las licitaciones de Transnet se leen en el comedor de una familia.",
  "The deputy minister accepts the tea, the post and the bag. From Monday, Transnet's tenders are read in a family's dining room.", avail=after("2015.10.1"), ai=ALT, mutex=("P60",))
R("P18A", pre="P60|P61")
R("P19A", pre="P60|P61")
R("P20A", pre="P18A|P61")
R("P42", pre="P17A|P59")
R("P21", pre="P20A|P19A|P15B|P15C|P59B")
N("P64", "P23R", "Prisongert", [POL, COR], [corr_down(), stab(-0.05), party(P_ANC, -0.02), pp(-13), fire(6, 66)],
  "Quince meses por desacato", "Fifteen Months for Contempt", "El expresidente no quiso declarar. El Tribunal Constitucional lo condena y le da cinco días. A las 23.15 del último, una caravana sale de Nkandla hacia la cárcel de Estcourt.",
  "The former president would not testify. The Constitutional Court sentences him and gives him five days. At 11.15 p.m. on the last, a convoy leaves Nkandla for Estcourt prison.", avail=after("2021.6.29"), ai=40)
N("P65", "P23R", "Generic_Tea_Farming", [POL], [stab(0.03), corr_up(), party(P_EFF, 0.03), party(P_DA, 0.02), pp(-19)],
  "Un té en Nkandla", "Tea at Nkandla", "Un helicóptero aterriza junto a la pileta que era para apagar incendios. Se sirve té, se habla de salud y la sentencia se convierte en una carta de disculpas.",
  "A helicopter lands beside the pool that was meant for putting out fires. Tea is poured, health is discussed and the sentence becomes a letter of apology.", avail=after("2021.2.1"), ai=ALT, mutex=("P64",))
R("P26R", pre="P64|P65 & P24R")
R("P52", pre="P23R")
R("P25R", pre="P22R")
N("P25Z", "P22Z", "Generic_Ripping_Papers", [POL, COR], [corr_up(), pp(29), stab(-0.05), party(P_DA, 0.04)],
  "La comisión se queda sin sala", "The Commission Loses Its Room", "El juez Zondo llega y han cambiado la cerradura. Los testigos protegidos se enteran por la radio de que ya no lo están.",
  "Judge Zondo arrives to find the lock changed. The protected witnesses learn from the radio that they no longer are.", avail=after("2018.8.1"), ai=ALT)
R("P24Z", pre="P23Z|P25Z")
R("P30", pre="P26R|P24Z")
DA_RULES = tt("da_rules", "check_variable = { ruling_party = 2 }", "Gobierna la Alianza Democrática.", "The Democratic Alliance is in power.")
N("P31D", "P30", "SAF_DA_focus", [POL], [pp(47), party(P_DA, 0.05), party(P_EFF, 0.04), stab(-0.03), corr_down(), fire(7, 400)],
  "Los Union Buildings cambian de color", "The Union Buildings Change Colour", "Por primera vez desde 1994 gobierna otro. En la explanada, unos bailan y otros preguntan si van a cortar los subsidios.",
  "For the first time since 1994 somebody else governs. On the lawns some dance and others ask whether the grants will be cut.", avail=DA_RULES + " date > 2009.5.1", ai=20)
mx("P31A", "P31B", "P31C", "P31D")
R("P32A", pre="P31A|P31D")
R("P33A", pre="P32A")
N("P68", "P32A", "Generic_Loadsamoney", [POL, ECO], [money(0.47), stab(-0.05), party(P_DA, 0.02), party(P_ANC, -0.04), pp(-19)],
  "Medio punto de IVA", "Half a Point of VAT", "El ministro aumenta el impuesto que pagan todos, incluso los que compran pan. Uno de los socios del gobierno se entera al mismo tiempo que la prensa.",
  "The minister raises the tax everybody pays, even those buying bread. One of the partners in government finds out at the same time as the press.", avail=after("2025.2.1"), ai=ALT)
N("P69", "P32A", "Generic_Tear_Paper", [POL, ECO], [money(-0.23), stab(0.03), party(P_DA, 0.02), pp(11)],
  "El presupuesto se escribe tres veces", "A Budget Written Three Times", "Por primera vez desde 1994 un presupuesto no sale a la primera. El aumento del IVA se retira una semana antes de entrar en vigor; las cajas registradoras ya estaban cambiadas.",
  "For the first time since 1994 a budget does not pass at the first attempt. The VAT rise is withdrawn a week before it takes effect; the tills had already been changed.", avail=after("2025.2.1"), ai=40, mutex=("P68",))
N("P34C", "P31C", "SAF_EFF_focus", [POL], [party(P_EFF, 0.07), pp(23), stab(-0.05), money(-0.57)],
  "Un vicepresidente de boina roja", "A Deputy President in a Red Beret", "Entra a la sesión en overol de minero, como hace once años, pero esta vez se sienta del lado del gobierno.",
  "He enters the chamber in miner's overalls, as he did eleven years ago, but this time he sits on the government side.", avail=after("2024.7.1"), ai=ALT)
N("P35C", "P34C", "economic_nationalisation", [POL, ECO], [flag("mdr_saf_nationalised_mines"), money(1.13), growth(), stab(-0.09), opin("USA", "mdr_saf_rel_neg_50"), opin("ENG", "mdr_saf_rel_neg_50"), opin("CHI", "mdr_saf_rel_neg_15"), fire(8, 14, to="USA"), fire(9, 700)],
  "Minas y bancos del pueblo", "Mines and Banks for the People", "La Carta de la Libertad de 1955 lo decía en su tercer párrafo. Sesenta y nueve años después alguien lo lee como una orden y no como un poema.",
  "The Freedom Charter of 1955 said so in its third paragraph. Sixty-nine years later somebody reads it as an order rather than a poem.", avail=after("2024.9.1"), ai=ALT)
R("P50", pre="P49 & P33A|P34C|P31B")
R("P53", pre="P26R")
R("P55", pre="P41", avail=after("2020.6.1"), ai=ALT, mutex=("P43",))
idea_def("mdr_saf_cape_devolution", "decentralization_government_idea", {"stability_factor": -0.02, "productivity_growth_modifier": 0.005, "political_power_gain": -0.04},
         "Trenes y policía propios", "Trains and Police of Its Own", "Ciudad del Cabo administra lo que Pretoria dejaba oxidar.", "Cape Town runs what Pretoria was leaving to rust.")
N("P72", "P55", "align_to_cape", [POL, STA], [stab(-0.05), pp(-29), fire(10, 60)],
  "Un referendo en el Cabo", "A Referendum in the Cape", "Hay viñedos, un puerto y una pregunta que Pretoria no autorizó. En Khayelitsha nadie recibió la papeleta.",
  "There are vineyards, a harbour and a question that Pretoria did not authorise. In Khayelitsha nobody received a ballot.", avail=after("2022.6.1"), ai=ALT)

# ================================================================ E: economy
N("E60", "E1", "general_strike", [ECO, POL], [stab(0.04), party(P_SACP, 0.04), money(-0.43), growth(), pp(-11), fire(11, 1300)],
  "Un banco central para el empleo", "A Central Bank for Jobs", "COSATU gana la discusión: la tasa de interés mira al desempleo y no a la inflación. En el banco de la calle Church, dos subgobernadores vacían el escritorio.",
  "COSATU wins the argument: interest rates look at unemployment and not at inflation. At the bank on Church Street two deputy governors clear their desks.", ai=ALT, mutex=("E2",))
R("E5", pre="E2|E60")
R("E46", pre="E2|E60")
R("E28", pre="E2|E60")
idea_def("mdr_saf_worker_shares", "labour_unions", {"stability_factor": 0.04, "consumer_goods_factor": 0.01, "productivity_growth_modifier": 0.003},
         "Acciones para quien trabaja", "Shares for Those Who Work", "Los dividendos llegan en el mismo sobre que el sueldo.", "The dividends come in the same envelope as the wages.")
N("E62", "E1", "Generic_Workers_Democracy", [ECO, STA], [idea("mdr_saf_worker_shares"), stab(0.03), party(P_ANC, -0.03), pp(-23)],
  "Acciones para los de overol", "Shares for Those in Overalls", "El empoderamiento no va a cuatro socios con traje sino a un fideicomiso por empresa. Los cuatro socios con traje financiaban el partido.",
  "Empowerment goes not to four partners in suits but to a trust in each company. The four partners in suits used to fund the party.", avail=after("2003.1.1"), ai=ALT, mutex=("E3",))
R("E4", pre="E3|E62")
N("E63", "E3", "Generic_Pyramid", [ECO, COR], [money(0.17), corr_up(), stab(-0.02), fire(12, 60)],
  "Siempre los mismos cuatro", "Always the Same Four", "Uno era sindicalista minero; ahora tiene acciones de la mina, del banco y de las hamburguesas. La ley pedía manos negras y encontró ocho.",
  "One used to be a mineworkers' union man; now he owns shares in the mine, the bank and the hamburgers. The law asked for black hands and found eight.", avail=after("2004.6.1"), ai=12)
R("E57", pre="E3|E62")
N("E65", "E11", "generic_healthcare", [ECO, STA], [money(-0.37), stab(0.04), opin("LES", "mdr_saf_rel_15"), opin("MOZ", "mdr_saf_rel_15"), corr_down()],
  "El polvo en los pulmones", "The Dust in the Lungs", "Seis mineras pagan cinco mil millones de rands a los que perforaron sin máscara desde 1965. Muchos ya volvieron a Lesoto a toser; algunos cheques los cobran las viudas.",
  "Six mining houses pay five billion rand to those who drilled without a mask from 1965 on. Many have already gone home to Lesotho to cough; some cheques are cashed by widows.", avail=after("2018.5.1"), ai=30)
N("E66", "E11", "focus_generic_court", [ECO], [money(0.29), stab(-0.04), opin("LES", "mdr_saf_rel_neg_15"), fire(13, 1200)],
  "Apelar hasta que tosan menos", "Appeal until They Cough Less", "Los abogados calculan que cada año de demora ahorra cuatro mil demandantes. Lo escriben en un memorando y alguien lo fotocopia.",
  "The lawyers reckon that each year of delay saves four thousand claimants. They write it in a memo and somebody photocopies it.", avail=after("2018.5.1"), ai=ALT, mutex=("E65",))
R("E14", pre="E11|E12")
R("E17", pre="E11")
N("E67", "E12", "accept_treaty", [ECO, STA], [stab(0.05), money(-0.29), pp(-17), party(P_ANC, 0.03), party(P_EFF, -0.03)],
  "Subir a la koppie", "Climbing the Koppie", "Tres mil hombres sentados en una loma piden doce mil quinientos rands. Un negociador sube sin escolta y con un megáfono, y tarda cuatro horas en bajar con un acuerdo.",
  "Three thousand men sitting on a hillock are asking for twelve thousand five hundred rand. A negotiator climbs up without an escort, carrying a megaphone, and takes four hours to come down with an agreement.", avail=after("2012.8.9"), ai=ALT, mutex=("E13",))
R("E19", pre="E13|E67")
N("E70", "E26", "africa_rail", [ECO, COR], [build(KZN, "infrastructure"), money(-0.67), corr_up(), opin("CHI", "mdr_saf_rel_15"), fire(14, 1400)],
  "Mil sesenta y cuatro locomotoras", "One Thousand and Sixty-Four Locomotives", "El precio subió de treinta y ocho mil a cincuenta y cuatro mil millones entre dos reuniones. La diferencia tiene domicilio en Dubái.",
  "The price rose from thirty-eight to fifty-four billion between two meetings. The difference has an address in Dubai.", avail=after("2014.3.1"), ai=30)
N("E71", "E26", "focus_generic_railroad", [ECO, COR], [build(KZN, "infrastructure"), money(-0.41), corr_down(), pp(-17)],
  "Licitar a sobre cerrado", "Sealed Bids", "Menos locomotoras, más baratas y con repuestos. Un asesor de Dubái llama nueve veces y le contesta siempre la misma secretaria.",
  "Fewer locomotives, cheaper, and with spare parts. A consultant from Dubai rings nine times and always gets the same secretary.", avail=after("2014.3.1"), ai=ALT, mutex=("E70",))
R("E33", pre="E70|E71 & E32")
N("E72", "E26", "Generic_Train", [ECO, STA], [build(GAU, "infrastructure"), stab(0.04), money(-0.33), party(P_ANC, 0.02)],
  "Trenes para Soweto", "Trains for Soweto", "Dos millones viajan colgados de la puerta. El dinero del tren al aeropuerto se gasta en vagones con ventanas y en guardias que no cobren entrada.",
  "Two million people travel hanging from the door. The money for the airport train goes on carriages with windows and guards who do not charge admission.", avail=after("2006.1.1"), ai=ALT, mutex=("E27",))
N("E73", "E27|E72", "amtrak", [ECO, COR], [corr_up(), money(-0.17), stab(-0.02), fire(15, 3)],
  "La locomotora no entra en el túnel", "The Engine Does Not Fit", "Llegan trece locomotoras españolas, nuevas y brillantes. Miden unos centímetros más de lo que permite la red. El ingeniero jefe que las aprobó no era ingeniero.",
  "Thirteen Spanish locomotives arrive, new and shining. They stand a few centimetres taller than the network allows. The chief engineer who approved them was not an engineer.", avail=after("2015.7.1"), ai=14)
N("E74", "E30", "economic_prosperity", [ECO], [growth(), money(0.31), pp(-23)],
  "Un escalón por encima de la basura", "One Notch above Junk", "El director del Tesoro viaja a Nueva York con una planilla y un sindicalista. Las agencias esperaban la planilla.",
  "The head of the Treasury travels to New York with a spreadsheet and a trade unionist. The agencies were expecting the spreadsheet.", avail=after("2016.1.1", CALM, "NOT = { has_idea = mdr_saf_captured_treasury }"), ai=ALT, mutex=("E31",))
R("E32", pre="E31|E74")
N("E75", "E28", "ING_bank", [ECO, COR], [money(-0.13), fire(16, 5)],
  "El banco de Venda", "The Bank from Venda", "VBS prestaba a los que ningún banco atendía. También a un presidente, para devolver lo de Nkandla. Faltan casi dos mil millones y catorce municipios tenían allí la plata del agua.",
  "VBS lent to those no bank would serve. Also to a president, so he could pay back Nkandla. Almost two billion are missing, and fourteen municipalities kept their water money there.", avail=after("2018.3.1"), ai=20)
R("E43", pre="E7B")
N("E76", "E41", "economic_avia_industry", [ECO], [rmidea("mdr_saf_saa"), money(0.27), stab(-0.03), party(P_ANC, -0.02), pp(-13)],
  "Aterrizar el Springbok", "Landing the Springbok", "Treinta y dos mil millones en rescates para una aerolínea que volaba medio vacía. Los aviones quedan en Kempton Park, con cinta en las turbinas.",
  "Thirty-two billion in bailouts for an airline that flew half empty. The aircraft stay at Kempton Park with tape over the engines.", avail=after("2019.12.5"), ai=ALT, mutex=("E42",))
R("E50", pre="E9A|E9B")
R("E51", pre="E32 & E33")

# ================================================================ N: energy and water
N("N31", "N1", "Coal_Power_Plant", [IND, ECO], [build(MPU, "fossil_powerplant", 2), money(-0.53), pp(-19)],
  "Construir antes de que falte", "Building before It Runs Out", "El Libro Blanco de 1998 puso la fecha: a fines de 2007 la demanda pasa a la oferta. Alguien en el gabinete lo lee hasta la página 53.",
  "The White Paper of 1998 gave the date: by the end of 2007 demand overtakes supply. Somebody in the cabinet reads it as far as page 53.", avail="date < 2005.1.1", ai=ALT, mutex=("N2",))
N("N32", "N31", "electricity", [IND, STA], [growth(), stab(0.05), opin("BOT", "mdr_saf_rel_15"), opin("ZIM", "mdr_saf_rel_15"), party(P_ANC, 0.03)],
  "Enero de 2008, con luz", "January 2008, with the Lights On", "Las minas de oro no paran cinco días, los semáforos funcionan y nadie aprende la expresión «etapa seis». Tampoco le dan las gracias a nadie.",
  "The gold mines do not stop for five days, the traffic lights work and nobody learns the phrase «stage six». Nobody is thanked for it either.", avail=after("2007.12.1"), ai=ALT)
R("N4", pre="N3|N32")
R("N5", pre="N3|N32")
R("N6", pre="N3|N32")
N("N33", "N4", "economic_blue_print", [IND, COR], [money(0.11), corr_up(), party(P_ANC, 0.02), fire(17, 1500)],
  "El socio de Hitachi", "Hitachi's Partner", "Chancellor House tiene el 25% de la empresa que fabrica las calderas de Medupi. Chancellor House es del partido que aprobó Medupi. Las soldaduras no aprueban la inspección.",
  "Chancellor House holds 25% of the firm that makes Medupi's boilers. Chancellor House belongs to the party that approved Medupi. The welds do not pass inspection.", ai=30)
N("N34", "N4", "judiciary_reform", [IND, COR], [corr_down(), party(P_ANC, -0.02), money(-0.07), pp(-13), growth()],
  "El partido no vende calderas", "The Party Does Not Sell Boilers", "La participación se vende y las soldaduras se rehacen con el proveedor pagando. Medupi se atrasa ahora y no después.",
  "The stake is sold and the welds are redone at the supplier's expense. Medupi is delayed now rather than later.", ai=ALT, mutex=("N33",))
R("N28", pre="N6")
N("N35", "N28", "Skull_Focus", [IND, COR], [stab(-0.03), fire(18, 2)],
  "Café con cianuro", "Coffee with Cyanide", "El director de Eskom toma un sorbo en Megawatt Park y deja de entender lo que le dicen. Había presentado la renuncia el día anterior. Cuatro bandas roban carbón en Mpumalanga.",
  "The head of Eskom takes a sip at Megawatt Park and stops understanding what people say to him. He had resigned the day before. Four gangs are stealing coal in Mpumalanga.", avail=after("2022.12.12"), ai=25)
R("N12", pre="N4 & N5")
N("N36", "N26", "nuclear_rector", [IND, DIP], [build(ECA, "nuclear_reactor"), money(-1.37), opin("SOV", "mdr_saf_rel_50"), opin("USA", "mdr_saf_rel_neg_15"), flag("mdr_saf_rosatom_built"), corr_up(), fire(19, 1500)],
  "Nueve coma seis gigavatios", "Nine Point Six Gigawatts", "Ocho reactores en Thyspunt, entre las dunas y los pulpos, a pagar durante sesenta años. El contrato está en ruso, en inglés y en una carpeta que nadie encuentra.",
  "Eight reactors at Thyspunt, among the dunes and the octopuses, to be paid for over sixty years. The contract is in Russian, in English and in a folder nobody can find.", avail=after("2015.12.10", "NOT = { has_war_with = SOV }"), ai=ALT, mutex=("N27",))
N("N37", "N9", "economic_recultivation", [ENV, STA], [stab(0.03), money(0.07), pp(7)],
  "Agua antes que gas", "Water before Gas", "En la Karoo los granjeros miden el pozo con una piedra atada a un hilo. Fracturar pide veinte millones de litros por perforación. La cuenta la hace un niño.",
  "In the Karoo farmers measure the well with a stone on a string. Fracking needs twenty million litres a hole. A child could do the sum.", avail=after("2012.9.1"), ai=ALT, mutex=("N10",))
N("N38", "N20", "economic_water_supply", [IND, STA], [build(WCA, "infrastructure"), money(-0.19), party(P_DA, 0.02), pp(-11)],
  "El Berg antes de la sequía", "The Berg before the Drought", "Un trasvase aburrido, votado un martes, que nadie va a recordar. En 2018 nadie junta agua de la ducha en un balde y tampoco sabe por qué no.",
  "A dull water transfer, voted on a Tuesday, that nobody will remember. In 2018 nobody saves shower water in a bucket, nor knows why they do not have to.", avail="date < 2016.6.1 date > 2007.1.1", ai=ALT, mutex=("N21",))
R("N22", pre="N21|N38", avail=after("2018.1.1"))
idea_def("mdr_saf_turkish_ships", "generic_stockpile_fuel", {"energy_gain_multiplier": 0.06, "consumer_goods_factor": 0.015, "stability_factor": -0.01},
         "Barcos con chimenea", "Ships with Chimneys", "Tres centrales flotantes con contrato hasta 2042.", "Three floating plants with a contract until 2042.")
N("N40", "N6", "generic_ship1", [IND, COR], [idea("mdr_saf_turkish_ships"), money(-0.31), corr_up(), opin("TUR", "mdr_saf_rel_15"), fire(20, 1100)],
  "Barcos turcos por veinte años", "Turkish Ships for Twenty Years", "Una emergencia de tres años con un contrato de veinte. Los barcos queman gas en Saldanha y los pescadores dicen que el snoek ya no pasa.",
  "A three-year emergency with a twenty-year contract. The ships burn gas at Saldanha and the fishermen say the snoek no longer comes by.", avail=after("2021.3.1"), ai=ALT, mutex=("N11",))
N("N42", "N9", "oilrig_design", [IND, RSC], [f"add_resource = {{ type = oil amount = 3 state = {WCA} }}", opin("FRA", "mdr_saf_rel_15"), money(0.13)],
  "Brulpadda, a 175 kilómetros de Mossel Bay", "Brulpadda, 175 Kilometres off Mossel Bay", "Le pusieron nombre de rana toro al primer gran yacimiento del país. Está bajo la corriente de Agulhas, que hunde barcos desde 1488.",
  "They named the country's first great field after a bullfrog. It lies under the Agulhas current, which has been sinking ships since 1488.", avail=after("2019.2.7"), ai=14)
R("N18", pre="N12 & N15A|N15B")

# ================================================================ S: society
R("S2A", add=[fire(21, 2700)])
R("S3", pre="S2A")
R("S4", pre="S3|S2B")
N("S18", "S11", "Generic_Bell_Tolls", [STA], [money(0.17), stab(-0.05), corr_up(), fire(22, 220)],
  "El traslado de Life Esidimeni", "The Life Esidimeni Transfer", "Para ahorrar, mil setecientos pacientes psiquiátricos salen en camionetas hacia veintisiete casas sin licencia. Las familias preguntan adónde. Nadie llevaba lista.",
  "To save money, seventeen hundred psychiatric patients leave in pick-ups for twenty-seven unlicensed homes. The families ask where to. Nobody kept a list.", avail=after("2015.10.1"), ai=22)
N("S19", "S11", "Generic_Red_Cross", [STA], [money(-0.19), stab(0.03), corr_down()],
  "Renovar el contrato", "Renewing the Contract", "Trescientos veinte rands por cama y por día. La provincia protesta, paga y no sale en los diarios. Ciento cuarenta y cuatro personas tampoco.",
  "Three hundred and twenty rand per bed per day. The province grumbles, pays and does not make the papers. Neither do a hundred and forty-four people.", avail=after("2015.10.1"), ai=ALT, mutex=("S18",))
R("S12", pre="S18|S19")
N("S16", "S11", "generic_hospital", [STA, ECO], [flag("mdr_saf_covid_done"), tidea("mdr_saf_vaccine_hub", 365), money(-0.21), stab(0.02), pp(-13), growth(), fire(23, 120)],
  "Cerrar barrios y no el país", "Closing Districts, Not the Country", "Rastreadores que ya sabían buscar tuberculosis golpean puertas en Alexandra. Se puede comprar cigarrillos, pollo asado y sandalias, tres cosas que el otro plan prohibía.",
  "Tracers who already knew how to hunt tuberculosis knock on doors in Alexandra. You can buy cigarettes, roast chicken and sandals, three things the other plan banned.", avail=after("2020.3.5"), ai=ALT, mutex=("S13",))
R("S14", pre="S13|S16")
N("S17", "S14", "MEX_War_on_corruption", [STA, COR], [fire(24, 4)],
  "Digital Vibes", "Digital Vibes", "Ciento cincuenta millones de rands para explicar el virus. Con parte del dinero se compró una camioneta y se arregló un muro; la explicación sigue pendiente.",
  "A hundred and fifty million rand to explain the virus. Part of the money bought a pick-up and mended a wall; the explanation is still pending.", avail=after("2021.5.1"), ai=20)
N("S26", "S23A", "economic_banks", [STA, ECO], [money(-0.11), stab(-0.03), idea("mdr_saf_free_higher_ed"), pp(-11), fire(25, 1500)],
  "Estudiar ahora, devolver después", "Study Now, Pay Later", "Un crédito que se devuelve solo si hay sueldo. Con uno de cada dos jóvenes sin trabajo, el Tesoro ya sabe cuánto va a volver.",
  "A loan repaid only if there is a wage. With one young person in two out of work, the Treasury already knows how much is coming back.", avail=after("2017.12.1"), ai=ALT, mutex=("S23B",))
N("S27", "S21", "CHI_school", [STA], [fire(26, 4)],
  "Las letrinas de Limpopo", "The Pit Toilets of Limpopo", "Cuatro mil escuelas tienen un pozo con un techo de chapa. En 2014 un alumno de cinco años cayó en uno durante su primera semana de clases. La familia demandó y le ofrecieron pagar el entierro.",
  "Four thousand schools have a pit with a tin roof. In 2014 a five-year-old pupil fell into one in the first week of school. The family sued and was offered the cost of the funeral.", avail=after("2014.2.1"), ai=20)
N("S47", "S30", "Generic_Policeman", [STA, COR], [corr_down(), stab(-0.03), pp(-17), party(P_ANC, -0.02)],
  "El jefe de Interpol en el banquillo", "The Head of Interpol in the Dock", "El comisionado nacional presidía la policía del mundo y recibía ropa de un traficante. La fiscalía lo acusa y él renuncia a Lyon en una carta de dos líneas.",
  "The national commissioner chaired the world's police and accepted clothes from a drug trafficker. The prosecution charges him and he resigns from Lyon in a two-line letter.", avail=after("2008.1.10"), ai=30)
N("S48", "S30", "Generic_Secret_Meeting", [STA, COR], [corr_up(), pp(19), stab(-0.02), tidea("mdr_saf_scorpions_closed", 1095)],
  "Suspender al fiscal", "Suspend the Prosecutor", "La orden de arresto estaba firmada. El fiscal también quedó firmado: suspendido con sueldo, por diferencias de comunicación con la ministra.",
  "The arrest warrant had been signed. So, as it turned out, had the prosecutor: suspended on full pay over a breakdown of communication with the minister.", avail=after("2007.9.23"), ai=ALT, mutex=("S47",))
R("S31", pre="S30")
R("S33", pre="S31")
R("S34", pre="S47|S48")
N("S38", "S37", "Generic_Barricade", [STA], [stab(-0.03), pp(13), opin("MOZ", "mdr_saf_rel_neg_15"), opin("LES", "mdr_saf_rel_neg_15"), fire(27, 60)],
  "Vala Umgodi: cerrar el pozo", "Vala Umgodi: Close the Hole", "En Stilfontein la policía corta las sogas, el agua y la comida para que los mineros suban solos. El pozo tiene dos kilómetros y arriba nadie sabe cuántos son.",
  "At Stilfontein the police cut off ropes, water and food so that the miners come up by themselves. The shaft is two kilometres deep and nobody on top knows how many they are.", avail=after("2024.8.1"), ai=30)
N("S39", "S37", "coal_mining_2", [STA, ECO], [stab(0.03), money(-0.09), opin("MOZ", "mdr_saf_rel_15"), opin("LES", "mdr_saf_rel_15"), opin("ZIM", "mdr_saf_rel_15")],
  "Bajar la jaula", "Lower the Cage", "Una empresa de rescate baja una jaula para trece personas, cuarenta y cinco minutos por viaje. A los que suben les toman las huellas, la presión y el nombre del que compra el oro.",
  "A rescue firm lowers a cage for thirteen people, forty-five minutes a trip. Those who come up have their fingerprints taken, their blood pressure, and the name of whoever buys the gold.", avail=after("2024.8.1"), ai=ALT, mutex=("S38",))
idea_def("mdr_saf_land_seizures", "landowners", {"mdr_food_production_factor": -0.13, "stability_factor": -0.05, "trade_opinion_factor": -0.07},
         "Tranqueras rotas", "Broken Farm Gates", "Hay tractores sin dueño y dueños sin tractor.", "There are tractors without owners and owners without tractors.")
N("S59", "S40", "Generic_Revanchism", [STA, POL], [idea("mdr_saf_land_seizures"), rmidea("mdr_saf_land_reform"), party(P_EFF, 0.09), stab(-0.09), opin("ZIM", "mdr_saf_rel_25"), opin("ENG", "mdr_saf_rel_neg_25"), opin("USA", "mdr_saf_rel_neg_25"), fire(28, 700)],
  "Tomarla primero, legislar después", "Take It First, Legislate Later", "Al otro lado del Limpopo ya lo hicieron: banderas, tractores y un silo vacío al tercer año. Los camiones salen de noche hacia las granjas del Estado Libre.",
  "Across the Limpopo they have already done it: flags, tractors and an empty silo by the third year. The lorries set out at night for the farms of the Free State.", avail=after("2003.1.1"), ai=ALT, mutex=("S41A", "S41B"))
N("S62", "S46", "focus_generic_welfare", [STA, ECO], [idea("mdr_saf_basic_income"), stab(0.07), party(P_ANC, 0.03)],
  "Renta básica universal", "A Universal Basic Income", "De trescientos cincuenta rands de emergencia a un derecho sin fecha. El ministro de Hacienda pregunta de dónde sale y le señalan su propia silla.",
  "From an emergency three hundred and fifty rand to a right without an expiry date. The finance minister asks where it will come from and people point at his own chair.", avail=after("2022.3.1"), ai=ALT)
idea_def("mdr_saf_basic_income", "economy_housing", {"stability_factor": 0.05, "consumer_goods_factor": 0.03, "productivity_growth_modifier": 0.002},
         "Renta básica", "Basic Income", "Llega el día 25 a dieciocho millones de teléfonos.", "It reaches eighteen million phones on the 25th.")
N("S63", "S46", "generic_mail", [STA, ECO], [money(-0.27), stab(0.02), pp(11)],
  "Renovarla cada marzo", "Renew It Every March", "Una ayuda «temporal» que cumple años. Nueve millones de personas se enteran en febrero de si comen en abril.",
  "A «temporary» grant that keeps having birthdays. Nine million people find out in February whether they eat in April.", avail=after("2022.3.1"), ai=30, mutex=("S62",))
R("S46", pre="S44 & S45")
N("S64", "S51", "Generic_Redraw_Borders", [STA, DIP], ["mdr_border_tighten = yes", stab(-0.03), opin("ZIM", "mdr_saf_rel_neg_25"), pp(13), fire(29, 560)],
  "Ciento setenta y ocho mil permisos", "A Hundred and Seventy-Eight Thousand Permits", "Doce meses para juntar los papeles o las valijas. Hay maestras, plomeros y niños que nunca vieron Bulawayo.",
  "Twelve months to gather the papers or the suitcases. There are teachers, plumbers and children who have never seen Bulawayo.", avail=after("2021.11.25"), ai=30)
N("S65", "S51", "Generic_Outside_Aid", [STA, DIP], [opin("ZIM", "mdr_saf_rel_50"), stab(-0.02), man(23000), party(P_ANC, -0.02), growth()],
  "Residencia para los que ya están", "Residence for Those Already Here", "El permiso especial se convierte en documento. La fila en Beitbridge es más corta; la de Diepsloot, donde un grupo pide papeles en la puerta de la clínica, no.",
  "The special permit becomes an identity document. The queue at Beitbridge is shorter; the one in Diepsloot, where a group demands papers at the clinic door, is not.", avail=after("2021.11.25"), ai=ALT, mutex=("S64",))
N("S73", "S70", "Farmers_strike", [STA, POL], [party(P_SACP, 0.03), party(P_ANC, -0.03), stab(-0.03), pp(-7)],
  "Los metalúrgicos se van", "The Metalworkers Walk Out", "Trescientos mil afiliados expulsados de la central en una votación de madrugada. Se llevan la caja de huelga y la mitad de las canciones.",
  "Three hundred thousand members expelled from the federation in a vote in the small hours. They take the strike fund and half the songs with them.", avail=after("2014.11.8"), ai=25)
N("S74", "S70", "Focus_Socialist_Worker", [STA, POL], [stab(0.03), party(P_ANC, 0.02), money(-0.17), pp(-13)],
  "Una sola central", "One Federation", "El ministro promete congelar el peaje electrónico de Gauteng y la central no se parte. Las cámaras de la autopista siguen sacando fotos a nadie.",
  "The minister promises to freeze Gauteng's electronic tolls and the federation does not split. The motorway cameras go on photographing nobody.", avail=after("2014.11.8"), ai=ALT, mutex=("S73",))
R("S71", pre="S70")

# ================================================================ R: the region
N("R11C", "R10", "electric_traps", [DIP, FOR], [opin("ZIM", "mdr_saf_rel_neg_50"), opin("ENG", "mdr_saf_rel_25"), opin("ZAM", "mdr_saf_rel_neg_15"), money(-0.13), pp(23), fire(30, 21, to="ZIM")],
  "La llave de Beitbridge", "The Key to Beitbridge", "Pretoria ya lo hizo una vez: en 1976 cerró el grifo y Rodesia se sentó a negociar en Ginebra. La electricidad, el diésel y el maíz pasan por el mismo puente.",
  "Pretoria has done it once before: in 1976 it turned off the tap and Rhodesia sat down to talk in Geneva. Electricity, diesel and maize all cross the same bridge.", avail=after("2002.3.13"), ai=ALT, mutex=("R11A", "R11B"))
R("R12", pre="R11A|R11B|R11C")
N("R16", "R12", "Generic_Maritime", [DIP, STA], [stab(0.03), opin("CHI", "mdr_saf_rel_neg_15"), opin("ZIM", "mdr_saf_rel_neg_15"), opin("ENG", "mdr_saf_rel_15"), party(P_SACP, 0.02)],
  "El barco que nadie descargó", "The Ship Nobody Unloaded", "El An Yue Jiang trae setenta y siete toneladas de armas chinas para Harare. Los estibadores de Durban leen el manifiesto, se cruzan de brazos y un obispo consigue un juez.",
  "The An Yue Jiang carries seventy-seven tonnes of Chinese weapons for Harare. The Durban dockers read the manifest, fold their arms, and a bishop finds a judge.", avail=after("2008.4.10"), ai=30)
N("R17", "R12", "economic_railroads", [DIP], [opin("CHI", "mdr_saf_rel_15"), opin("ZIM", "mdr_saf_rel_25"), stab(-0.04), opin("ENG", "mdr_saf_rel_neg_15"), fire(31, 90)],
  "Es un trámite comercial", "A Commercial Matter", "Los contenedores cruzan de noche con custodia. A las tres semanas, en Harare, se sabe para qué eran.",
  "The containers cross by night under escort. Three weeks later, in Harare, it becomes clear what they were for.", avail=after("2008.4.10"), ai=ALT, mutex=("R16",))
R("R13", pre="R16|R17")
N("R34", "R32", "refuse_treaty", [DIP, MIL], [exp(5), stab(0.02), opin("DRC", "mdr_saf_rel_neg_15"), opin("RWA", "mdr_saf_rel_15"), money(0.07)],
  "No volver a Goma", "Not Goma Again", "El general explica al Parlamento cuántos helicópteros vuelan de los que hay. La respuesta cabe en una mano y la misión no se manda.",
  "The general explains to parliament how many of the existing helicopters actually fly. The answer fits on one hand, and the mission is not sent.", avail=after("2023.12.1"), ai=ALT, mutex=("R33",))
N("R36", "R33", "Skull_Focus", [DIP, MIL], [fire(32, 5)],
  "Catorce ataúdes desde Goma", "Fourteen Coffins from Goma", "En enero de 2025 el M23 entra en la ciudad y la base sudafricana queda adentro. Los soldados comen de lo que les dejan pasar los que los rodean.",
  "In January 2025 the M23 enters the city and the South African base is left inside it. The soldiers eat what those surrounding them let through.", avail=after("2025.1.27"), ai=25)
N("R37", "R30", "Generic_Transport_Aircraft", [DIP, MIL], [exp(5), opin("CAR", "mdr_saf_rel_neg_15"), pp(-7), ws(0.02)],
  "Salir de Bangui a tiempo", "Leaving Bangui in Time", "El tratado con Bozizé era de instructores, no de guardaespaldas. Doscientos paracaidistas embarcan una semana antes de que llegue la Séléka.",
  "The treaty with Bozizé was for instructors, not bodyguards. Two hundred paratroopers board a week before the Séléka arrives.", avail=after("2013.1.1"), ai=ALT, mutex=("R35",))
N("R43", "R4", "Generic_Tear_Paper", [DIP, FOR], [opin("LBA", "mdr_saf_rel_50"), opin("FRA", "mdr_saf_rel_neg_25"), opin("ENG", "mdr_saf_rel_neg_15"), opin("USA", "mdr_saf_rel_neg_15"), pp(19)],
  "Votar que no a la 1973", "Vote No on 1973", "«Todas las medidas necesarias» son cuatro palabras. El embajador pide que alguien le explique la segunda y vota en contra.",
  "«All necessary measures» is three words. The ambassador asks for somebody to explain the second and votes against.", avail="date > 2011.3.10 date < 2011.12.31", ai=ALT, mutex=("R40",))
N("R44", "R41", "Generic_Disguise", [DIP, FOR], [opin("SUD", "mdr_saf_rel_25"), opin("ENG", "mdr_saf_rel_neg_15"), stab(-0.02), pp(-11), fire(33, 180)],
  "Un avión en Waterkloof", "A Plane at Waterkloof", "El Tribunal de Pretoria ordena que Omar al-Bashir no salga del país. A esa hora su avión despega de una base militar. El abogado del Estado dice que cree que sigue en el hotel.",
  "The Pretoria court orders that Omar al-Bashir not leave the country. At that hour his plane is taking off from a military base. The state's lawyer says he believes the man is still at the hotel.", avail=after("2015.6.13"), ai=30)
N("R45", "R41", "icc_justice_court", [DIP, FOR], [opin("SUD", "mdr_saf_rel_neg_50"), opin("ENG", "mdr_saf_rel_25"), opin("GER", "mdr_saf_rel_25"), opin("ETH", "mdr_saf_rel_neg_15"), pp(-23), stab(0.02), fire(34, 3, to="SUD")],
  "Cumplir el Estatuto de Roma", "Honour the Rome Statute", "Dos policías suben al piso once de un hotel de Sandton con un papel de La Haya. Es la primera vez que un presidente en ejercicio escucha sus derechos en inglés, zulú y afrikáans.",
  "Two policemen go up to the eleventh floor of a Sandton hotel with a paper from The Hague. It is the first time a sitting president has had his rights read to him in English, Zulu and Afrikaans.", avail=after("2015.6.13"), ai=ALT, mutex=("R44",))
N("R46", "R30", "Generic_Espionage02", [DIP, MIL], [opin("ZIM", "mdr_saf_rel_15"), opin("EGU", "mdr_saf_rel_25"), pp(17), exp(5)],
  "Un Boeing 727 con sesenta y cuatro pasajeros", "A Boeing 727 with Sixty-Four Passengers", "Veteranos del Batallón 32 vuelan desde Polokwane a derrocar al presidente de Guinea Ecuatorial. Hacen escala en Harare para cargar fusiles. Alguien ya había llamado a Harare.",
  "Veterans of 32 Battalion fly from Polokwane to overthrow the president of Equatorial Guinea. They stop in Harare to load rifles. Somebody had already telephoned Harare.", avail=after("2004.3.1"), ai=30)
N("R47", "R30", "Generic_Coup02", [DIP, MIL], [opin("EGU", "mdr_saf_rel_neg_50"), money(0.07), corr_up(), fire(35, 12, to="EGU"), fire(36, 200)],
  "No vimos despegar nada", "We Saw Nothing Take Off", "El plan de vuelo dice «equipo minero». Los pasajeros miden un metro noventa y ninguno sabe de minería. La torre les desea buen viaje.",
  "The flight plan says «mining equipment». The passengers are all six foot three and none of them knows anything about mining. The tower wishes them a good trip.", avail=after("2004.3.1"), ai=ALT, mutex=("R46",))

# ================================================================ M: armed forces
N("M8", "M2", "Generic_Ripping_Papers", [MIL, ECO], [money(0.61), corr_down(), stab(0.03), party(P_ANC, 0.02), opin("SWE", "mdr_saf_rel_neg_25"), opin("GER", "mdr_saf_rel_neg_15"), opin("ENG", "mdr_saf_rel_neg_15"), exp(-7)],
  "Treinta mil millones en casas", "Thirty Billion in Houses", "Ni submarinos, ni Gripen, ni comisiones. Los enviados de cuatro países europeos cancelan el regalo que ya habían envuelto. La fuerza aérea vuela lo que tiene, cuando vuela.",
  "No submarines, no Gripens, no commissions. The envoys of four European countries cancel the present they had already wrapped. The air force flies what it has, when it flies.", avail="date < 2002.1.1", ai=ALT, mutex=("M3",))
R("M7", pre="M3|M8")
R("M10", pre="M3|M8")
N("M9", "M3", "Generic_Cult_of_Reason", [MIL, COR], [corr_up(), pp(23), stab(-0.02), fire(37, 1200)],
  "Una comisión que no encuentra nada", "A Commission That Finds Nothing", "Cuatro años, ciento treinta y siete millones de rands y dos contenedores de documentos sin abrir en Pretoria. Conclusión: ninguna irregularidad.",
  "Four years, a hundred and thirty-seven million rand and two unopened containers of documents in Pretoria. Conclusion: no irregularities.", avail=after("2011.10.1"), ai=30)
N("M17", "M3", "alg_judge", [MIL, COR], [corr_down(), stab(-0.04), party(P_ANC, -0.05), money(0.23), opin("GER", "mdr_saf_rel_neg_15"), pp(-19)],
  "Abrir los contenedores", "Open the Containers", "Adentro hay cuatro millones setecientas mil páginas, y en la tercera caja, un fax en francés cifrado con un nombre fácil de descifrar.",
  "Inside are four million seven hundred thousand pages and, in the third box, an encrypted fax in French with a name that is easy to decrypt.", avail=after("2011.10.1"), ai=ALT, mutex=("M9",))
N("M18", "M10", "Generic_Transport_Aircraft", [MIL, IND], [money(-0.71), build(WCA, "arms_factory"), "air_experience = 11", opin("FRA", "mdr_saf_rel_15"), opin("SPR", "mdr_saf_rel_15")],
  "Ocho A400M, cuesten lo que cuesten", "Eight A400Ms, Whatever They Cost", "Se atrasan cuatro años y suben a cuarenta y siete mil millones. A cambio, el fuselaje se hace en Ciudad del Cabo y los cascos azules dejan de alquilar aviones ucranianos.",
  "They run four years late and climb to forty-seven billion. In exchange, part of the fuselage is made in Cape Town and the blue helmets stop chartering Ukrainian aircraft.", avail=after("2009.11.5"), ai=ALT, mutex=("M11",))
N("M19", "M12", "Generic_Arabia", [MIL, DIP], [money(0.57), rmidea("mdr_saf_denel_decay"), opin("SAU", "mdr_saf_rel_50"), stab(-0.02), infl("SAU", "SAF", 4.3), party(P_ANC, -0.02), fire(38, 900)],
  "Riad compra Denel", "Riyadh Buys Denel", "Mil millones de dólares, sueldos al día y los planos del misil Umkhonto en un maletín. El sindicato pide que al menos el casino siga teniendo cerveza.",
  "A billion dollars, wages paid on time and the plans of the Umkhonto missile in a briefcase. The union asks that at least the canteen go on serving beer.", avail=after("2018.10.1"), ai=ALT, mutex=("M13",))
N("M34", "M16", "Generic_Artillery_Barrel", [MIL, DIP], [opin("SAU", "mdr_saf_rel_neg_15"), money(-0.13), stab(0.02), pp(11)],
  "El certificado de usuario final", "The End-User Certificate", "Quien compra tiene que dejar entrar al inspector. Riad y Abu Dabi dicen que no y medio polígono de Boksburg se queda sin turnos. Los morteros que caían en Yemen venían de ahí.",
  "Whoever buys must let the inspector in. Riyadh and Abu Dhabi refuse, and half the works at Boksburg loses its shifts. The mortar rounds falling on Yemen came from there.", avail=after("2019.11.1"), ai=30)
N("M35", "M16", "focus_generic_arms_trade", [MIL, ECO], [money(0.41), opin("SAU", "mdr_saf_rel_25"), corr_up(), build(GAU, "arms_factory"), fire(39, 600)],
  "El inspector viaja en turista", "The Inspector Flies Economy", "Se borra una cláusula de la página 11 y vuelven los pedidos: artillería, morteros y drones, con entrega en puerto. Lo que pase después del puerto no es sudafricano.",
  "A clause on page 11 is deleted and the orders come back: artillery, mortar rounds and drones, delivered to port. What happens beyond the port is not South African.", avail=after("2019.11.1"), ai=ALT, mutex=("M34",))
N("M36", "M20", "army_upgrade", [MIL, EXP], [money(-0.49), exp(17), ws(0.03), rmidea("mdr_saf_equipment_decline"), idea("mdr_saf_two_percent"), pp(-13)],
  "El dos por ciento", "The Two Percent", "La Revisión de Defensa de 2014 pedía plata para detener el declive crítico. Por una vez, alguien suma la columna y paga.",
  "The Defence Review of 2014 asked for money to arrest the critical decline. For once, somebody adds up the column and pays.", avail=after("2014.3.1"), ai=ALT, mutex=("M29",))
idea_def("mdr_saf_two_percent", "army_good_officer", {"army_org_factor": 0.05, "experience_gain_army_factor": 0.05, "consumer_goods_factor": 0.015, "planning_speed": 0.05},
         "El dos por ciento", "The Two Percent", "Los Gripen tienen contrato de motores otra vez.", "The Gripens have an engine contract again.")
R("M42", add=[fire(40, 300)])
N("M37", "M42", "uranium_processing", [MIL, DIP], [pp(19), opin("USA", "mdr_saf_rel_neg_15"), flag("mdr_saf_heu_kept"), ws(0.02)],
  "Doscientos veinte kilos en una bóveda", "Two Hundred and Twenty Kilos in a Vault", "Es lo que quedó de las seis bombas, fundido en lingotes. Washington escribe tres veces ofreciendo cambiarlo por otro que no explote. Pretoria contesta que es suyo.",
  "It is what remained of the six bombs, melted into ingots. Washington writes three times offering to swap it for some that does not explode. Pretoria replies that it is hers.", avail=after("2011.8.1"), ai=30)
N("M38", "M42", "USA_tennesse", [MIL, DIP], [opin("USA", "mdr_saf_rel_50"), opin("SOV", "mdr_saf_rel_neg_15"), money(0.19), tidea("mdr_saf_necsa", 1825), pp(-7)],
  "Embarcarlo a Tennessee", "Ship It to Tennessee", "Un buque sin nombre visible carga de noche en Saldanha. El último uranio de bomba de África viaja en barriles que dicen «herramientas».",
  "A ship with no visible name loads by night at Saldanha. Africa's last bomb-grade uranium travels in drums marked «tools».", avail=after("2011.8.1"), ai=ALT, mutex=("M37",))
R("M43", pre="M37")
N("M46", "M45", "army_nuclear_boom", [MIL, DIP], [idea("mdr_saf_seventh"), ws(0.09), stab(-0.07), pp(-43), opin("NAM", "mdr_saf_rel_neg_25"), opin("BOT", "mdr_saf_rel_neg_25"), opin("BRA", "mdr_saf_rel_neg_25"), fire(41, 7, to="USA"), fire(42, 30)],
  "La séptima", "The Seventh", "En 1990 quedó una a medio hacer. En el edificio 5000 de Pelindaba un técnico de ochenta y un años enseña a dos de treinta dónde iba cada tornillo.",
  "In 1990 one was left half made. In Building 5000 at Pelindaba a technician of eighty-one shows two aged thirty where each screw went.", avail="has_country_flag = mdr_saf_heu_kept", ai=ALT, cost=15)
idea_def("mdr_saf_seventh", "nuclear_power_def", {"war_support_factor": 0.05, "trade_opinion_factor": -0.17, "stability_factor": -0.03, "army_core_defence_factor": 0.09},
         "La séptima bomba", "The Seventh Bomb", "Nadie la confirma y nadie la desmiente.", "Nobody confirms it and nobody denies it.")

# ================================================================ I: identity
N("I23", "I2", "judiciary", [STA, POL], [stab(-0.02), corr_down(), party(P_FFP, 0.02), party(P_ANC, 0.02), pp(-17), fire(43, 700)],
  "Los trescientos casos", "The Three Hundred Cases", "La Comisión entregó a la fiscalía una lista de quienes no pidieron amnistía o no la obtuvieron. Se abre la caja. Hay generales jubilados y también camaradas.",
  "The Commission handed prosecutors a list of those who did not seek amnesty or were denied it. The box is opened. There are retired generals in it, and comrades too.", avail=after("2003.4.15"), ai=ALT)
N("I24", "I2", "Generic_Ripping_Papers", [STA, POL], [stab(0.02), pp(13), fire(44, 5200)],
  "Una lista en un cajón", "A List in a Drawer", "Treinta mil rands por víctima, una sola vez, y nada más. La lista de la fiscalía queda en un cajón cuya llave tiene mucha gente.",
  "Thirty thousand rand per victim, once, and nothing more. The prosecutors' list stays in a drawer to which a good many people have the key.", avail=after("2003.4.15"), ai=30, mutex=("I23",))
R("I8", pre="I23|I24")
R("I13", pre="I23|I24")
N("I28", "I1", "Generic_Conservatism", [STA], [stab(0.03), party(P_ANC, -0.02), money(0.05)],
  "Pretoria se queda", "Pretoria Stays", "Cambiar los carteles cuesta mil quinientos millones. Se deja el nombre de un general bóer en la capital y se pone el de una huelga de mujeres en la avenida que la cruza.",
  "Changing the signs costs a billion and a half. The capital keeps the name of a Boer general, and the avenue that crosses it takes that of the women who marched.", avail=after("2005.5.1"), ai=ALT, mutex=("I5",))
N("I29", "I11", "align_to_zululand", [STA, POL], [fire(45, 6)],
  "Dos reyes en KwaNongoma", "Two Kings at KwaNongoma", "Muere el rey que reinó cincuenta años. Hay un testamento, seis reinas y dos príncipes. A uno lo reconoce el presidente; el otro entra al corral sagrado antes del amanecer.",
  "The king who reigned for fifty years dies. There is a will, six queens and two princes. One is recognised by the president; the other enters the sacred cattle kraal before dawn.", avail=after("2021.5.7"), ai=22)
N("I34", "I6", "Focus_Dice_Roll", [STA, COR], [fire(46, 4)],
  "Diez millones para la diáspora", "Ten Million for the Diaspora", "Una carta de 2008 pide a la FIFA que mande diez millones de dólares a una cuenta en el Caribe. El FBI la leyó y no encuentra la diáspora.",
  "A letter of 2008 asks FIFA to send ten million dollars to an account in the Caribbean. The FBI has read it and cannot find the diaspora.", avail=after("2015.5.27"), ai=22)
N("I35", "I1", "Focus_Generic_Molotov", [STA, MIL], [fire(47, 6), stab(-0.03)],
  "Las bombas de la Boeremag", "The Boeremag Bombs", "En octubre de 2002 estallan ocho bombas en las vías de Soweto. Los autores tienen un plan de cinco etapas y un camión de comida para que la población huya, cantando, hacia Durban.",
  "In October 2002 eight bombs go off on the Soweto railway. The authors have a five-stage plan and lorries of food so that the population will flee, singing, towards Durban.", avail=after("2002.10.30"), ai=22)
R("I32", pre="I22A|I22B")

# ================================================================ X: the world
N("X16", "X7", "Generic_Qing", [DIP], [opin("BRM", "mdr_saf_rel_25"), opin("CHI", "mdr_saf_rel_15"), opin("SOV", "mdr_saf_rel_15"), opin("USA", "mdr_saf_rel_neg_15"), stab(-0.02)],
  "El voto por Birmania", "The Burma Vote", "Es la primera votación importante de Sudáfrica en el Consejo y vota con China y Rusia. En Ciudad del Cabo, un arzobispo que ganó el Nobel pide que alguien se lo explique.",
  "It is South Africa's first big vote on the Council and it votes with China and Russia. In Cape Town an archbishop with a Nobel prize asks for somebody to explain it to him.", avail=after("2007.1.10"), ai=30, cost=5)
N("X17", "X7", "Generic_Liberty_Calling", [DIP], [opin("BRM", "mdr_saf_rel_neg_25"), opin("CHI", "mdr_saf_rel_neg_15"), opin("USA", "mdr_saf_rel_25"), opin("ENG", "mdr_saf_rel_25"), stab(0.02), pp(-11)],
  "Votar como en 1985", "Voting as in 1985", "El embajador recuerda quién levantaba la mano por ellos cuando el país era el paria. Levanta la suya.",
  "The ambassador remembers who used to raise a hand for them when the country was the pariah. He raises his.", avail=after("2007.1.10"), ai=ALT, mutex=("X16",), cost=5)
R("X10", pre="X9 & X16|X17")
N("X18", "X13", "Generic_Imperial_China_Diplomacy", [DIP], [opin("CHI", "mdr_saf_rel_25"), money(0.13), stab(-0.03), party(P_DA, 0.02)],
  "La visa está en trámite", "The Visa Is Being Processed", "El Dalái Lama fue invitado al cumpleaños ochenta de Desmond Tutu. El consulado pide un papel más. Cumple años por videollamada.",
  "The Dalai Lama was invited to Desmond Tutu's eightieth birthday. The consulate asks for one more paper. The birthday is held by video call.", avail=after("2009.3.20"), ai=30)
N("X19", "X13", "Generic_Piety", [DIP], [opin("CHI", "mdr_saf_rel_neg_25"), stab(0.04), pp(-13), opin("RAJ", "mdr_saf_rel_15"), fire(48, 10, to="CHI")],
  "Dos premios Nobel y una torta", "Two Nobel Laureates and a Cake", "Bailan los dos, mal, en el patio de la catedral de San Jorge. Una delegación comercial de Pekín cambia el vuelo a Nairobi.",
  "The two of them dance, badly, in the courtyard of St George's Cathedral. A trade delegation from Beijing rebooks its flight to Nairobi.", avail=after("2009.3.20"), ai=ALT, mutex=("X18",))
R("X38", pre="X18|X19")
N("X29", "X38", "align_to_taiwan", [DIP], [opin("CHI", "mdr_saf_rel_25"), opin("TAI", "mdr_saf_rel_neg_25"), opin("USA", "mdr_saf_rel_neg_15")],
  "La oficina de Taiwán se muda", "The Taiwan Office Moves", "Pretoria le pide que se vaya a Johannesburgo y se llame «oficina comercial». El representante responde que el contrato de alquiler es de 1997 y que sabe leer.",
  "Pretoria asks it to move to Johannesburg and call itself a «trade office». The representative replies that the lease dates from 1997 and that he can read.", avail=after("2024.10.18"), ai=16)
N("X22", "X12", "economic_internet", [DIP], [opin("SOV", "mdr_saf_rel_15"), opin("GER", "mdr_saf_rel_15"), pp(23), stab(0.01)],
  "Que venga por videollamada", "Let Him Come by Video", "Hay una cumbre en Sandton y una orden de arresto de La Haya con el nombre de un invitado. Después de cuatro meses se encuentra una pantalla suficientemente grande.",
  "There is a summit in Sandton and a Hague arrest warrant bearing a guest's name. After four months a big enough screen is found.", avail=after("2023.3.17"), ai=30, cost=5)
N("X23", "X12", "Russia_of_Patriots", [DIP], [opin("SOV", "mdr_saf_rel_50"), opin("GER", "mdr_saf_rel_neg_25"), opin("ENG", "mdr_saf_rel_neg_25"), opin("USA", "mdr_saf_rel_neg_25"), pp(29), stab(-0.04), fire(49, 25, to="USA")],
  "Alfombra roja en Sandton", "Red Carpet in Sandton", "El avión aterriza y nadie sube con un papel. El tribunal de Pretoria había ordenado lo contrario; es la segunda vez en ocho años.",
  "The plane lands and nobody goes up with a paper. The Pretoria court had ordered otherwise; it is the second time in eight years.", avail=after("2023.3.17", "country_exists = SOV"), ai=ALT, mutex=("X22",), cost=5)
R("X20A", pre="X22|X23")
R("X20B", pre="X22")
R("X20C", pre="X22|X23")
N("X25", "X30", "accept_pal_basic_law", [DIP], [opin("ISR", "mdr_saf_rel_25"), opin("PAL", "mdr_saf_rel_neg_15"), opin("USA", "mdr_saf_rel_15"), pp(17), party(P_ANC, -0.02)],
  "La casa de Kempton Park", "The House at Kempton Park", "En vez de abogados, Pretoria ofrece el salón donde se negoció el fin del apartheid y a dos viejos negociadores que ya no se odian. Los dos invitados preguntan primero quién se sienta más cerca de la puerta.",
  "Instead of lawyers, Pretoria offers the hall where the end of apartheid was negotiated and two old negotiators who no longer hate each other. Both guests first ask who sits nearer the door.", avail=after("2023.11.1"), ai=ALT, mutex=("X31",))
N("X26", "X32", "Trade_with_the_east", [DIP, ECO], [opin("USA", "mdr_saf_rel_25"), rmidea("mdr_saf_us_tariff"), money(-0.19), opin("CHI", "mdr_saf_rel_neg_15"), pp(-19), stab(-0.02)],
  "Gas de Luisiana por naranjas de Citrusdal", "Louisiana Gas for Citrusdal Oranges", "Pretoria ofrece comprar gas, aflojar las reglas de empoderamiento para un vendedor de satélites y bajar el arancel del pollo. A cambio, las naranjas vuelven a Filadelfia.",
  "Pretoria offers to buy gas, loosen the empowerment rules for a certain satellite vendor and lower the chicken tariff. In exchange, the oranges return to Philadelphia.", avail=after("2025.5.21"), ai=ALT)
N("X27", "X32", "china_far_east_asia", [DIP, ECO], [opin("CHI", "mdr_saf_rel_25"), opin("USA", "mdr_saf_rel_neg_15"), money(0.17), infl("CHI", "SAF", 2.7)],
  "Barcos que doblan a la derecha", "Ships That Turn Right", "Los que salían de Durban hacia Nueva Jersey ahora cruzan el Índico. Pekín quita aranceles a cincuenta y tres países africanos y manda la foto.",
  "Ships that used to leave Durban for New Jersey now cross the Indian Ocean. Beijing drops tariffs for fifty-three African countries and sends the photograph.", avail=after("2025.6.10"), ai=30, mutex=("X26",))
R("X33", pre="X8 & X26|X27")
N("X28", "X32", "Generic_Conquistador", [DIP, STA], [fire(50, 5)],
  "Cincuenta y nueve pasajeros a Dulles", "Fifty-Nine Passengers to Dulles", "Un chárter lleva afrikáners a Estados Unidos con estatus de refugiados. En la sala de espera, uno pregunta si puede volver para Navidad.",
  "A charter flies Afrikaners to the United States with refugee status. In the departure lounge one asks whether he can come back for Christmas.", avail=after("2025.5.11"), ai=22)

# ================================================================ T: science
N("T7", "T2", "nuclear_science", [RES, IND], [money(-0.59), "add_tech_bonus = { name = mdr_saf_pbmr_done bonus = 0.31 uses = 2 category = CAT_nuclear_reactors }", pp(-17)],
  "Terminar el prototipo de Koeberg", "Finish the Koeberg Prototype", "Mil quinientos ingenieros no se van a Estados Unidos. Las bolas de grafito, del tamaño de una de tenis, ruedan por primera vez en un reactor que no se puede fundir.",
  "Fifteen hundred engineers do not leave for the United States. The graphite pebbles, the size of tennis balls, roll for the first time inside a reactor that cannot melt down.", avail=after("2010.2.1"), ai=ALT, mutex=("T3",))
N("T8", "T7", "nuclear_rector", [RES, ECO], [money(0.67), build(WCA, "nuclear_reactor"), opin("CHI", "mdr_saf_rel_15"), opin("USA", "mdr_saf_rel_15"), growth()],
  "Reactores por catálogo", "Reactors by Catalogue", "Shandong construyó uno igual con planos alemanes. El de Koeberg viene con garantía y con un manual en once idiomas.",
  "Shandong built one like it from German plans. Koeberg's comes with a guarantee and a manual in eleven languages.", avail=after("2018.1.1"), ai=ALT)
N("T16", "T10", "army_radar", [RES, DIP], [build(NCA, "infrastructure"), money(-0.41), opin("AST", "mdr_saf_rel_neg_25"), tidea("mdr_saf_ska", 5475), pp(-13)],
  "Todas las antenas en el Karoo", "Every Dish in the Karoo", "La comisión técnica prefería el Karoo y el mapa político prefería repartir. Pretoria se levanta de la mesa y vuelve con todo el telescopio y toda la factura.",
  "The technical panel preferred the Karoo and the political map preferred to share. Pretoria walks away from the table and comes back with the whole telescope and the whole bill.", avail=after("2012.5.25"), ai=ALT, mutex=("T11",))
R("T12", pre="T11|T16")
N("T18", "T20", "Generic_Political_Killing", [RES, STA], [money(0.19), stab(-0.02), opin("BOT", "mdr_saf_rel_neg_15"), opin("ENG", "mdr_saf_rel_neg_25"), fire(51, 60)],
  "Esperar al lunes", "Wait until Monday", "El laboratorio encuentra treinta mutaciones en la espiga. El ministro de Turismo pide un fin de semana largo antes de avisar.",
  "The laboratory finds thirty mutations on the spike. The tourism minister asks for a long weekend before telling anyone.", avail=after("2021.11.20"), ai=ALT, mutex=("T23",))
R("T23", add=[fire(52, 6)])
R("T24", pre="T23|T18")

# ================================================================ more joins and meeting points
R("I32", pre="I22A|I22B & I15")
R("T33", pre="T31 & T32")
R("M12", pre="M11|M18")
R("M31A", pre="M30A & M11|M18")
R("M23", pre="M30A|M30B")
R("S72", pre="S71 & S73|S74")
R("S52", pre="S64|S65", avail=after("2022.1.1"))
R("S36", pre="S47|S48")
R("X12", pre="X11 & X18|X19")
R("R42", pre="R44|R45")
R("P54", pre="P43|P55")
R("M27", pre="M9|M17")
R("E20", pre="E19 & E15")

# ================================================================ shorter lines, and Ukraine (2022) before the summit (2023)
R("P50", pre="P33A|P34C|P31B")
R("I15", pre="I20")
for _x in ("X20A", "X20B", "X20C"):
    R(_x, pre="X11")
R("X22", pre="X20A|X20C")
R("X23", pre="X20A|X20C")
R("X12", pre="X22|X23|X20B & X18|X19")
