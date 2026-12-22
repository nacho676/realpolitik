"""South Africa: events of the restructured tree (called by make_sudafrica.py). Writes events/mdr_sudafrica_ramas_events.txt."""
from mdr_gen import O, Mod, money
from arbol_comun import op, hist

A, B = hist()
LET, PRO, NEG, SOL, COU, BAN = "GFX_letter_event", "GFX_politics_protest", "GFX_politics_negotiations", "GFX_generic_soldiers", "GFX_court", "GFX_banking_crisis"
ARR, ELE, UN = "GFX_report_event_Arrest", "GFX_PNL_elections", "GFX_UN_emergency_meeting"
ONE = "base = 100"


def party(i, v):
    return f"set_temp_variable = {{ party_index = {i} }} set_temp_variable = {{ party_popularity_increase = {v} }} set_temp_variable = {{ temp_outlook_increase = {v} }} change_relative_party_popularity = yes"


def back(n, days=7):
    return f"hidden_effect = {{ if = {{ limit = {{ country_exists = SAF }} SAF = {{ country_event = {{ id = mdr_safx.{n} days = {days} }} }} }} }}"


def later(n, days): return f"hidden_effect = {{ country_event = {{ id = mdr_safx.{n} days = {days} }} }}"
def tidea(i, days): return f"add_timed_idea = {{ idea = {i} days = {days} }}"
def pp(n): return f"add_political_power = {n}"
def stab(v): return f"add_stability = {v}"
def ws(v): return f"add_war_support = {v}"
def here(i, days): return f"if = {{ limit = {{ country_exists = SAF }} SAF = {{ {tidea(i, days)} }} }}"
def rm(i): return f"if = {{ limit = {{ has_idea = {i} }} remove_ideas = {i} }}"


def write():
    m = Mod("mdr_safx", "sudafrica_eventos.py (run by make_sudafrica.py)")
    DA, SACP, ANC, IFP, EFF, FFP = 2, 4, 5, 14, 19, 20
    I, E = m.idea, m.ev
    P15, P25, P50, N15, N25, N50 = ("mdr_saf_rel_" + x for x in ("15", "25", "50", "neg_15", "neg_25", "neg_50"))
    UP, DOWN = "increase_corruption = yes", "decrease_corruption = yes"

    E(1, ("Las cintas, por fin", "The Tapes, at Last"),
      ("La oposición pleiteó cinco años para escuchar a dos fiscales hablar mal de un tercero. Los jueces dicen ahora que retirar los cargos fue irracional. Los setecientos ochenta y tres siguen en su caja, en orden.",
       "The opposition litigated for five years to hear two prosecutors speak ill of a third. The judges now say that dropping the charges was irrational. The seven hundred and eighty-three are still in their box, in order."),
      [O(("Volver a acusar", "Charge again"), DOWN + " " + stab(-0.02) + " " + party(ANC, -0.02) + " " + pp(-11), A),
       O(("Apelar hasta el último tribunal", "Appeal to the last court"), money(-0.05) + " " + UP + " " + party(DA, 0.03) + " " + pp(13), "base = 10")], pic=COU, comment="Real: charges reinstated in March 2018.")
    E(2, ("Cuarenta sobres", "Forty Envelopes"),
      ("La comisión suspendió a un ministro, a dos primeros ministros provinciales y a una sobrina. Los suspendidos descubren que juntos suman más delegados que el presidente.",
       "The commission has suspended one minister, two provincial premiers and a niece. The suspended discover that together they command more delegates than the president."),
      [O(("Que sigan abriendo sobres", "Keep opening envelopes"), DOWN + " " + party(ANC, -0.03) + " " + pp(-23) + " " + stab(0.03), "base = 60"),
       O(("Que abran los de a uno por mes", "Open one a month"), pp(17) + " " + stab(-0.02), "base = 40")], pic=COU)
    E(3, ("Tres años de más", "Three Years Too Many"),
      ("El hombre que cambió la Constitución para quedarse ahora no puede irse: nadie sabe quién sigue. En Harare, un vecino con más experiencia manda un telegrama de felicitación.",
       "The man who changed the Constitution in order to stay now cannot leave: nobody knows who comes next. In Harare a more experienced neighbour sends a telegram of congratulation."),
      [O(("Devolver la palabra al artículo 88", "Put the word back into section 88"), rm("mdr_saf_third_term") + " " + stab(0.07) + " " + pp(-31), "base = 65"),
       O(("Preparar el cuarto", "Prepare the fourth"), stab(-0.09) + " " + UP + " " + party(EFF, 0.04) + " " + party(DA, 0.04) + " " + pp(37), "base = 35")], pic=ELE)
    E(4, ("Un comunicado de cuatro párrafos", "A Four-Paragraph Statement"),
      ("El viceministro cuenta por escrito lo que le ofrecieron en Saxonwold. La familia lo niega, el presidente se ríe en el Parlamento y la oficina de la defensora del pueblo abre una carpeta.",
       "The deputy minister sets down in writing what he was offered in Saxonwold. The family denies it, the president laughs in parliament and the office of the Public Protector opens a file."),
      [O(("Dejar trabajar a la defensora", "Let the Public Protector work"), DOWN + " " + party(ANC, -0.03) + " " + stab(0.02), A),
       O(("Trasladar al viceministro", "Move the deputy minister elsewhere"), UP + " " + stab(-0.04) + " " + pp(17) + " " + party(DA, 0.03), "base = 10")], pic=LET, comment="Real: statement of 16 March 2016.")
    E(5, ("El comedor decide", "The Dining Room Decides"),
      ("Dos años después no queda un contrato público sin consultor. El Tesoro paga intereses como un país en guerra y los últimos técnicos se fueron juntos, un viernes, con sus plantas.",
       "Two years on there is not one public contract without a consultant. The Treasury pays interest like a country at war and the last technicians left together, one Friday, with their pot plants."),
      [O(("Pedir ayuda y abrir los libros", "Ask for help and open the books"), rm("mdr_saf_captured_treasury") + " " + money(-0.37) + " " + DOWN + " " + party(ANC, -0.05) + " " + pp(-29), "base = 60"),
       O(("Un consultor más", "One more consultant"), money(0.13) + " " + tidea("mdr_saf_junk_rating", 1825) + " " + UP + " " + stab(-0.07), "base = 40")], pic=BAN)
    E(6, ("El paciente de Estcourt", "The Estcourt Patient"),
      ("A los dos meses, el director de prisiones firma una libertad por razones de salud contra la opinión de sus propios médicos. Kwazulu-Natal todavía barre vidrios.",
       "After two months the head of prisons signs a medical parole against the advice of his own doctors. KwaZulu-Natal is still sweeping up glass."),
      [O(("Que vaya a su casa", "Let him go home"), stab(0.03) + " " + UP + " " + party(DA, 0.02), A),
       O(("Que vuelva a la celda", "Back to the cell"), stab(-0.05) + " " + DOWN + " " + party(IFP, 0.02) + " " + party(ANC, -0.02), "base = 10")], pic=ARR, comment="Real: medical parole on 5 September 2021.")
    E(7, ("Un año con otros", "A Year with the Others"),
      ("Los baches de Johannesburgo se tapan y las estadísticas mejoran. En los asentamientos preguntan por qué los baches primero. El ANC, por primera vez en la oposición, descubre que no sabe hacer preguntas.",
       "Johannesburg's potholes are filled and the figures improve. In the settlements they ask why potholes first. The ANC, in opposition for the first time, discovers it does not know how to ask questions."),
      [O(("Subir los subsidios antes que nada", "Raise the grants before anything else"), money(-0.31) + " " + stab(0.07) + " " + party(DA, 0.02), "base = 55"),
       O(("Que el crecimiento alcance a todos, a su tiempo", "Growth will reach everyone in due course"), "increase_economic_growth = yes " + stab(-0.05) + " " + party(EFF, 0.05), "base = 45")], pic=NEG)
    E(8, ("El platino es del pueblo sudafricano", "The Platinum Belongs to the South African People"),
      ("Pretoria nacionalizó las minas. De ahí salen casi tres cuartas partes del platino del mundo y buena parte del cromo de los motores estadounidenses. Los accionistas ya reservaron sala en Washington.",
       "Pretoria has nationalised the mines. They supply almost three quarters of the world's platinum and much of the chrome in American engines. The shareholders have already booked a room in Washington."),
      [O(("Sanciones secundarias", "Secondary sanctions"), "mdr_sec_start = yes " + op("SAF", N50), "base = 30", trig="country_exists = SAF"),
       O(("Fuera de AGOA y juicio en Londres", "Out of AGOA, and a lawsuit in London"), here("mdr_safx_lawsuits", 1460) + " " + op("SAF", N25), "base = 55"),
       O(("Comprar el platino igual", "Buy the platinum anyway"), op("SAF", P15) + " " + pp(-7), "base = 15")], pic=LET)
    E(9, ("El pozo tres, dos años después", "Number Three Shaft, Two Years On"),
      ("La mina es del Estado, el gerente es primo de un diputado y la bomba de agua es de 1987. El sindicato pide lo mismo que pedía antes, al mismo edificio, con otro cartel.",
       "The mine belongs to the state, the manager is a legislator's cousin and the water pump dates from 1987. The union asks for the same as before, at the same building, with a different sign."),
      [O(("Traer un socio que sepa bombear", "Bring in a partner who can pump"), money(0.31) + " " + op("CHI", P25) + " " + party(EFF, -0.04) + " " + stab(0.03), "base = 60"),
       O(("Despedir al primo", "Sack the cousin"), DOWN + " " + pp(-23) + " " + money(-0.19) + " " + party(EFF, 0.02), "base = 40")], pic="GFX_generic_factory")
    E(10, ("La papeleta del Cabo", "The Cape Ballot"),
      ("Se cuentan los votos en un gimnasio de Bellville. En los suburbios de la montaña ganó el sí, en los Flats se partió por la mitad y en Khayelitsha hicieron su propia votación, sobre el agua.",
       "The votes are counted in a gymnasium in Bellville. In the suburbs under the mountain yes won, on the Flats it split down the middle, and in Khayelitsha they held a ballot of their own, about water."),
      [O(("Darles los trenes y la policía", "Give them the trains and the police"), tidea("mdr_saf_cape_devolution", 3650) + " " + stab(0.05) + " " + party(DA, 0.03) + " " + pp(-13), "base = 60"),
       O(("Una provincia no vota su salida", "A province does not vote itself out"), stab(-0.07) + " " + party(FFP, 0.04) + " " + pp(17) + " " + party(ANC, 0.02), "base = 40")], pic=ELE)
    E(11, ("El pan a doce rands", "Bread at Twelve Rand"),
      ("Hubo empleo dos años. Al tercero, el almacenero de Umlazi cambia los precios con tiza porque la tinta no le conviene. El rand cayó un tercio.",
       "There were jobs for two years. In the third, the grocer in Umlazi changes his prices in chalk because ink does not pay. The rand has fallen by a third."),
      [O(("Volver a la meta de inflación", "Return to the inflation target"), tidea("mdr_saf_inflation_targeting", 3650) + " " + stab(-0.03) + " " + party(SACP, -0.03), "base = 65"),
       O(("Controlar precios", "Control prices"), tidea("mdr_saf_rand_crash", 540) + " " + stab(0.03) + " " + party(SACP, 0.03) + " " + money(-0.23), "base = 35")], pic=BAN)
    E(12, ("La fiesta de los accionistas", "The Shareholders' Party"),
      ("Un cumpleaños en Sandton sirve sushi sobre personas. La foto sale el mismo día que la tasa de desempleo. Un ministro estuvo y dice que solo comió arroz.",
       "A birthday in Sandton serves sushi off people. The photograph comes out on the same day as the unemployment figure. A minister was there and says he only had the rice."),
      [O(("Exigir socios de base amplia", "Require broad-based partners"), stab(0.03) + " " + pp(-17) + " " + DOWN, "base = 60"),
       O(("Cada uno cumple años como quiere", "People may celebrate as they like"), pp(13) + " " + party(EFF, 0.03) + " " + stab(-0.02), "base = 40")], pic=NEG)
    E(13, ("El memorando fotocopiado", "The Photocopied Memo"),
      ("«Cuatro mil demandantes menos por año». La frase sale en la tapa del diario con el membrete completo. El juez pide que alguien se la explique en voz alta a la sala, donde hay treinta y una personas con oxígeno.",
       "«Four thousand fewer claimants a year». The line appears on the front page with its full letterhead. The judge asks for somebody to explain it aloud to the courtroom, where there are thirty-one people on oxygen."),
      [O(("Pagar el doble", "Pay double"), money(-0.67) + " " + stab(0.03) + " " + DOWN, "base = 70"),
       O(("Discutir si el papel es auténtico", "Dispute the document's authenticity"), stab(-0.06) + " " + party(EFF, 0.04) + " " + op("LES", N15), "base = 30")], pic=COU)
    E(14, ("Doscientas locomotoras paradas", "Two Hundred Locomotives Standing Still"),
      ("Los repuestos están en Dalian y Dalian no contesta: hay un juicio. El carbón de Mpumalanga viaja en camiones y la ruta N2 ya no parece una ruta.",
       "The spare parts are in Dalian and Dalian does not answer: there is a lawsuit. Mpumalanga's coal travels by lorry and the N2 no longer looks like a road."),
      [O(("Arreglar con el fabricante", "Settle with the manufacturer"), money(-0.23) + " " + op("CHI", P15) + " " + stab(0.02), "base = 55"),
       O(("Recuperar el dinero en tribunales", "Recover the money in court"), money(0.19) + " " + DOWN + " " + op("CHI", N15) + " " + tidea("mdr_safx_trucks", 900), "base = 45")], pic="GFX_ETH_railway", comment="Real: CRRC contract dispute, 2018 onwards.")
    E(15, ("Seiscientos millones por trece trenes altos", "Six Hundred Million for Thirteen Tall Trains"),
      ("Quien los aprobó firmaba «doctor» y nunca tuvo el título. El presidente de la empresa ferroviaria quiere ir a juicio; su consejo, no.",
       "The man who approved them signed as «doctor» and never earned the title. The chairman of the rail company wants to go to court; his board does not."),
      [O(("Anular el contrato", "Annul the contract"), DOWN + " " + money(0.07) + " " + pp(-9), A),
       O(("Bajar las vías", "Lower the tracks"), money(-0.29) + " " + UP + " " + stab(-0.02), "base = 10")], pic="GFX_ETH_railway", comment="Real: contract set aside in July 2017.")
    E(16, ("La fila de Thohoyandou", "The Queue in Thohoyandou"),
      ("Abuelas con la libreta en una bolsa de plástico hacen fila desde las tres de la mañana. En las cooperativas funerarias guardaban el dinero de su propio entierro.",
       "Grandmothers with their savings book in a plastic bag have been queuing since three in the morning. The burial societies had kept the money for their own funerals there."),
      [O(("Garantizar hasta cien mil rands", "Guarantee up to a hundred thousand rand"), money(-0.17) + " " + stab(0.03) + " " + DOWN, A),
       O(("El que presta, arriesga", "Lenders take risks"), stab(-0.06) + " " + party(EFF, 0.02) + " " + party(ANC, -0.03), "base = 10")], pic=BAN, comment="Real: curatorship on 11 March 2018.")
    E(17, ("Diecinueve millones a Washington", "Nineteen Million to Washington"),
      ("La comisión de valores de Estados Unidos multa a Hitachi por pagarle al partido de gobierno de otro país. El otro país no multa a nadie. Medupi tiene siete mil soldaduras por rehacer.",
       "The United States securities commission fines Hitachi for paying another country's ruling party. The other country fines nobody. Medupi has seven thousand welds to redo."),
      [O(("Vender la parte y callar", "Sell the stake and keep quiet"), UP + " " + party(ANC, -0.02) + " " + pp(7), A),
       O(("Devolver los dividendos a Eskom", "Return the dividends to Eskom"), DOWN + " " + party(ANC, -0.03) + " " + stab(0.03), "base = 10")], pic="GFX_powerplant", comment="Real: SEC settlement of 28 September 2015.")
    E(18, ("La taza de Megawatt Park", "The Cup at Megawatt Park"),
      ("La máquina de café del piso ejecutivo estaba rota y trajeron una taza de otro piso. El médico dice que fue cianuro; la policía tarda tres días en tomar la denuncia y pregunta si tenía sinusitis.",
       "The coffee machine on the executive floor was broken and a cup was fetched from another. The doctor says it was cyanide; the police take three days to open the case and ask whether he had sinusitis."),
      [O(("El ejército a las centrales", "The army to the power stations"), "army_experience = 3 " + stab(0.02) + " " + tidea("mdr_safx_guarded_plants", 730), "base = 65"),
       O(("Una investigación con nombres de ministros", "An inquiry with ministers' names in it"), DOWN + " " + party(ANC, -0.04) + " " + pp(-19), "base = 35")], pic="GFX_powerplant", comment="Real: 13 December 2022.")
    E(19, ("La primera cuota de Thyspunt", "The First Instalment for Thyspunt"),
      ("Hay un pozo de cimientos con agua de mar, dos pulpos y una factura en dólares. El rand vale la mitad que cuando se firmó. Moscú ofrece refinanciar a cambio de un puerto.",
       "There is a foundation pit full of sea water, two octopuses and an invoice in dollars. The rand is worth half what it was at the signing. Moscow offers to refinance in exchange for a port."),
      [O(("Pagar", "Pay"), money(-1.13) + " " + op("SOV", P15) + " " + tidea("mdr_saf_junk_rating", 1095), "base = 40"),
       O(("El puerto de Simon's Town, por quince años", "The port of Simon's Town, for fifteen years"), "if = { limit = { country_exists = SOV } give_military_access = SOV } " + op("SOV", P50) + " " + op("USA", N50) + " " + op("ENG", N25) + " " + stab(-0.05), "base = 20", trig="country_exists = SOV"),
       O(("Parar la obra", "Stop the works"), money(-0.47) + " " + op("SOV", N50) + " " + stab(0.03), "base = 40")], pic="GFX_powerplant")
    E(20, ("Diecisiete años por delante", "Seventeen Years to Go"),
      ("La emergencia pasó y los barcos siguen. Cobran aunque no se los encienda. Un abogado encuentra que la licitación se escribió con las medidas exactas de esos barcos, incluida la eslora.",
       "The emergency is over and the ships remain. They are paid even when switched off. A lawyer finds that the tender was written to the exact measurements of those ships, length included."),
      [O(("Rescindir y pagar la multa", "Cancel and pay the penalty"), rm("mdr_saf_turkish_ships") + " " + money(-0.29) + " " + op("TUR", N25) + " " + DOWN, "base = 60"),
       O(("Un contrato es un contrato", "A contract is a contract"), money(-0.11) + " " + UP + " " + op("TUR", P15), "base = 40")], pic="GFX_powerplant")
    E(21, ("Trescientas treinta mil", "Three Hundred and Thirty Thousand"),
      ("Un estudio de Harvard cuenta las vidas que costó no repartir las pastillas a tiempo. Los cementerios de Soweto ya lo habían contado de otra manera: abren los sábados desde las siete, cada media hora.",
       "A Harvard study counts the lives it cost not to hand out the pills in time. The cemeteries of Soweto had already counted them another way: they open on Saturdays from seven, every half hour."),
      [O(("Pedir perdón en nombre del Estado", "Apologise in the name of the state"), stab(0.03) + " " + party(ANC, -0.03) + " " + tidea("mdr_saf_hct_campaign", 1825), "base = 70"),
       O(("Discutir el método del estudio", "Dispute the study's method"), stab(-0.04) + " " + party(ANC, -0.04) + " " + pp(11), "base = 30")], pic=PRO, comment="Real: Chigwedere et al., November 2008.")
    E(22, ("Ciento cuarenta y cuatro", "A Hundred and Forty-Four"),
      ("Murieron de hambre, de frío y de no recibir la pastilla. La responsable provincial de salud renuncia la noche antes del informe. En el arbitraje, las familias leen los nombres despacio.",
       "They died of hunger, of cold and of not being given their pills. The provincial health chief resigns the night before the report. At the arbitration the families read out the names, slowly."),
      [O(("Indemnizar a cada familia", "Compensate each family"), money(-0.07) + " " + stab(0.03) + " " + DOWN, A),
       O(("Las casas eran de las ONG", "The homes belonged to the NGOs"), stab(-0.06) + " " + party(ANC, -0.04), "base = 10")], pic=COU, comment="Real: award of March 2018.")
    E(23, ("La segunda ola en Alexandra", "The Second Wave in Alexandra"),
      ("El virus entró igual, pero más despacio. Hay camas. También hay una lista de barrios cerrados que se parece demasiado a un mapa de 1976, y alguien puso los dos lado a lado.",
       "The virus got in all the same, but more slowly. There are beds. There is also a list of closed districts that looks too much like a map from 1976, and somebody has put the two side by side."),
      [O(("Cerrar también Sandton", "Close Sandton as well"), stab(0.04) + " " + money(-0.13) + " " + party(DA, -0.02), "base = 60"),
       O(("Los números son los números", "The figures are the figures"), stab(-0.05) + " " + party(EFF, 0.03) + " " + money(0.07), "base = 40")], pic=PRO)
    E(24, ("La camioneta del hijo", "The Son's Pick-Up"),
      ("La unidad especial sigue el dinero de la campaña sanitaria hasta una estación de servicio, una camioneta y un salón de uñas. El ministro de Salud era popular; había contado los muertos cada noche.",
       "The special unit follows the health campaign's money to a petrol station, a pick-up and a nail bar. The health minister was popular; he had read out the dead every evening."),
      [O(("Aceptar su renuncia", "Accept his resignation"), DOWN + " " + party(ANC, -0.02) + " " + stab(0.01), A),
       O(("Licencia hasta que se olvide", "Leave until it is forgotten"), UP + " " + stab(-0.03) + " " + pp(9), "base = 10")], pic=COU, comment="Real: resignation on 5 August 2021.")
    E(25, ("Cuarenta mil millones sin cobrar", "Forty Billion Uncollected"),
      ("La primera camada se recibió. Hay ingenieras que manejan para una aplicación y un historiador que vende seguros funerarios. La carta de cobro llega con su nombre bien escrito.",
       "The first intake has graduated. There are engineers driving for an app and a historian selling funeral insurance. The demand letter arrives with their names spelled correctly."),
      [O(("Condonar la deuda", "Cancel the debt"), money(-0.43) + " " + stab(0.05) + " " + party(ANC, 0.02), "base = 55"),
       O(("Descontarla del sueldo que consigan", "Deduct it from whatever wage they find"), money(0.13) + " " + stab(-0.05) + " " + party(EFF, 0.04), "base = 45")], pic=PRO)
    E(26, ("La cuenta de las letrinas", "Counting the Pits"),
      ("El tribunal ordena un plazo. El ministerio responde con una planilla: a este ritmo, 2030. Una empresa ofrece baños secos por la décima parte de lo que cuesta un estadio.",
       "The court orders a deadline. The ministry replies with a spreadsheet: at this pace, 2030. A firm offers dry toilets for a tenth of what a stadium costs."),
      [O(("Todas en dos años", "All of them in two years"), money(-0.27) + " " + stab(0.05) + " " + pp(-13), "base = 45"),
       O(("El plazo de la planilla", "The deadline on the spreadsheet"), stab(-0.04) + " " + pp(7) + " " + party(ANC, -0.02), "base = 55")], pic=COU)
    E(27, ("La jaula de Stilfontein", "The Stilfontein Cage"),
      ("Un juez ordenó dejar pasar comida y después la jaula. Suben doscientos cuarenta y seis vivos y setenta y ocho muertos. Casi todos son de Mozambique, Zimbabue y Lesoto.",
       "A judge ordered that food be let through, and then the cage. Two hundred and forty-six come up alive and seventy-eight dead. Nearly all are from Mozambique, Zimbabwe and Lesotho."),
      [O(("Investigar a la policía y a los compradores", "Investigate the police and the buyers"), DOWN + " " + stab(0.02) + " " + op("MOZ", P15) + " " + pp(-13), "base = 45"),
       O(("Eran delincuentes", "They were criminals"), stab(-0.03) + " " + op("MOZ", N15) + " " + op("ZIM", N15) + " " + party(DA, 0.02), "base = 55")], pic=ARR, comment="Real: January 2025.")
    E(28, ("El silo de Bothaville", "The Bothaville Silo"),
      ("La capital del maíz importa maíz. En la granja repartida viven cuarenta familias, tres vacas y un funcionario que se quedó con la casa grande. El banco no presta sobre una tierra sin papeles.",
       "The maize capital is importing maize. On the shared-out farm live forty families, three cows and an official who kept the big house. The bank will not lend on land without papers."),
      [O(("Dar títulos y tractores", "Hand out titles and tractors"), rm("mdr_saf_land_seizures") + " " + money(-0.41) + " " + stab(0.05) + " " + tidea("mdr_saf_market_land", 3650), "base = 65"),
       O(("La tierra es del Estado", "The land belongs to the state"), stab(-0.05) + " " + party(EFF, 0.04) + " " + party(ANC, -0.04) + " " + UP, "base = 35")], pic=PRO)
    E(29, ("Un tribunal lee los formularios", "A Court Reads the Forms"),
      ("Los jueces dicen que nadie consultó a los afectados ni pensó en los niños. La cancelación es nula. El ministro promete apelar y los permisos se prorrogan en silencio.",
       "The judges say nobody consulted those affected or thought of the children. The cancellation is void. The minister promises to appeal and the permits are quietly extended."),
      [O(("Prorrogar", "Extend them"), op("ZIM", P15) + " " + stab(0.02) + " " + pp(-7), A),
       O(("Deportar igual", "Deport them anyway"), "mdr_border_tighten = yes " + op("ZIM", N50) + " " + stab(-0.05) + " " + party(ANC, 0.02) + " " + money(-0.07), "base = 10")], pic="GFX_migrant_protest", comment="Real: High Court ruling of 28 June 2023.")
    E(30, ("Se apagó Bulawayo", "Bulawayo Has Gone Dark"),
      ("Pretoria cerró Beitbridge: ni diésel, ni maíz, ni los trescientos megavatios. El embajador trae una sola condición escrita: observadores en todas las mesas.",
       "Pretoria has closed Beitbridge: no diesel, no maize, none of the three hundred megawatts. The ambassador brings a single written condition: observers at every polling station."),
      [O(("Aceptar a los observadores", "Accept the observers"), stab(-0.05) + " " + pp(-29) + " " + back(53, 20), "base = 45"),
       O(("El colonialismo volvió con otro color", "Colonialism is back in another colour"), ws(0.05) + " " + tidea("mdr_safx_beitbridge", 540) + " " + op("SAF", N50) + " " + back(54, 40), "base = 55")], pic=LET)
    E(31, ("Para qué eran", "What They Were For"),
      ("Entre la primera y la segunda vuelta mueren cerca de doscientos opositores. En un galpón de Mutare, un periodista fotografía una caja con el sello del puerto de Durban.",
       "Between the first and second rounds about two hundred opposition supporters die. In a shed in Mutare a journalist photographs a crate stamped by the port of Durban."),
      [O(("Exigir un gobierno compartido", "Demand a power-sharing government"), pp(-19) + " " + op("ZIM", N15) + " " + stab(0.02), "base = 65"),
       O(("El sello puede ser falso", "The stamp could be a forgery"), stab(-0.05) + " " + op("ENG", N25) + " " + op("ZIM", P15), "base = 35")], pic=LET)
    E(32, ("La base rodeada de Goma", "The Surrounded Base at Goma"),
      ("Los ataúdes vuelven por Uganda porque el aeropuerto de Goma está cerrado. Kigali pregunta quién invitó a los sudafricanos. Los que quedan tienen agua para nueve días.",
       "The coffins come home through Uganda because Goma airport is closed. Kigali asks who invited the South Africans. Those who remain have water for nine days."),
      [O(("Negociar la salida", "Negotiate a way out"), "army_experience = 5 " + ws(-0.03) + " " + op("DRC", N15) + " " + stab(0.02), A),
       O(("Mandar refuerzos a Lubumbashi", "Send reinforcements to Lubumbashi"), money(-0.27) + " army_experience = 17 " + op("DRC", P25) + " " + op("RWA", N50) + " " + ws(0.03) + " " + stab(-0.03), B)], pic=SOL, comment="Real: SADC ended the mission in March 2025.")
    E(33, ("«Vergonzoso»", "Disgraceful"),
      ("El tribunal supremo de apelaciones dice que dejar ir al presidente de Sudán fue ilegal. En el gabinete proponen una solución: si el Estatuto de Roma molesta, salirse del Estatuto.",
       "The Supreme Court of Appeal says that letting Sudan's president go was unlawful. In the cabinet somebody proposes a solution: if the Rome Statute is a nuisance, leave the Statute."),
      [O(("Anunciar la salida y arrepentirse", "Announce the exit and think better of it"), pp(-17) + " " + op("GER", N15) + " " + stab(-0.01), "base = 75"),
       O(("Salir de verdad", "Really leave"), op("SOV", P15) + " " + op("GER", N25) + " " + op("ENG", N25) + " " + party(DA, 0.03) + " " + pp(23), "base = 25 modifier = { factor = 0 mdr_ai_hist_war_blocked = yes }")], pic=COU, comment="Real: withdrawal notified in October 2016 and revoked in March 2017.")
    E(34, ("El presidente no vuelve de la cumbre", "The President Does Not Return from the Summit"),
      ("Omar al-Bashir está en una celda de Pretoria. En Jartum, los generales se reúnen a rezar y a contar divisiones. Alguien pregunta si conviene que lo devuelvan.",
       "Omar al-Bashir is in a cell in Pretoria. In Khartoum the generals meet to pray and to count divisions. Somebody asks whether it would be convenient to have him back."),
      [O(("Un consejo militar provisional", "A provisional military council"), stab(-0.13) + " " + pp(-41) + " " + op("SAF", N25), "base = 55"),
       O(("Cerrar la embajada y exigirlo de vuelta", "Close the embassy and demand him back"), op("SAF", N50) + " " + ws(0.05) + " " + stab(-0.07), "base = 45")], pic=ARR)
    E(35, ("Sesenta y cuatro mineros en Malabo", "Sixty-Four Miners in Malabo"),
      ("Aterrizan de madrugada con cascos amarillos y fusiles nuevos. El palacio está a doce minutos del aeropuerto y la guardia duerme.",
       "They land before dawn with yellow helmets and new rifles. The palace is twelve minutes from the airport and the guard is asleep."),
      [O(("Resistir en el palacio", "Hold out in the palace"), "random_list = { 61 = { " + ws(0.05) + " " + stab(-0.07) + " " + op("SAF", N50) + " } 39 = { " + stab(-0.23) + " " + pp(-83) + " " + op("SAF", P25) + " } }", ONE,
         tt=("Más de la mitad de las veces el golpe fracasa; si triunfa, hay un gobierno nuevo que le debe el petróleo a otros.", "More than half the time the coup fails; if it succeeds, there is a new government that owes its oil to others."))], pic=SOL)
    E(36, ("El vecino de Constantia", "The Neighbour from Constantia"),
      ("Uno de los que financiaron el avión vive en Ciudad del Cabo y es hijo de una ex primera ministra británica. Tiene la casa en venta y cuatro valijas en el pasillo.",
       "One of those who financed the aircraft lives in Cape Town and is the son of a former British prime minister. His house is up for sale and there are four suitcases in the hall."),
      [O(("Detenerlo; aceptará una multa", "Arrest him; he will accept a fine"), DOWN + " " + op("ENG", N15) + " " + money(0.02) + " " + pp(7), "base = 70"),
       O(("Que tenga buen viaje", "Wish him a pleasant journey"), UP + " " + op("EGU", N25) + " " + op("ENG", P15), "base = 30")], pic=ARR, comment="Real: guilty plea and fine, January 2005.")
    E(37, ("Anular una conclusión", "Setting Aside a Conclusion"),
      ("Dos organizaciones civiles llevan la comisión a los tribunales y los jueces la anulan entera: no preguntó, no leyó y no abrió. Los submarinos, mientras tanto, siguen amarrados en Simon's Town.",
       "Two civic groups take the commission to court and the judges set the whole of it aside: it did not ask, did not read and did not open. The submarines, meanwhile, remain tied up at Simon's Town."),
      [O(("Aceptar el fallo", "Accept the ruling"), DOWN + " " + party(ANC, -0.02) + " " + pp(-7), "base = 75"),
       O(("Una comisión sobre la comisión", "A commission on the commission"), money(-0.05) + " " + pp(17) + " " + stab(-0.02), "base = 25")], pic=COU, comment="Real: findings set aside on 21 August 2019.")
    E(38, ("El Umkhonto habla árabe", "The Umkhonto Speaks Arabic"),
      ("La fábrica de Centurion está llena de pedidos y vacía de ingenieros: los mejores viven ahora en Riad, con colegio y pileta. Allá presentan un misil propio que se parece mucho.",
       "The Centurion plant is full of orders and empty of engineers: the best now live in Riyadh, with a school and a pool. Over there they unveil a missile of their own that looks very familiar."),
      [O(("Cobrar regalías", "Charge royalties"), money(0.23) + " " + op("SAU", P15) + " " + tidea("mdr_saf_equipment_decline", 1095), "base = 55"),
       O(("Recomprar la mitad", "Buy half of it back"), money(-0.47) + " " + op("SAU", N25) + " " + tidea("mdr_saf_denel_revival", 1825), "base = 45")], pic="GFX_generic_factory")
    E(39, ("Una aleta con número de serie", "A Fin with a Serial Number"),
      ("Un investigador de la ONU levanta un pedazo de metal en Hodeida y lo gira hacia la cámara. El número lleva a Boksburg. El puerto de destino en los papeles era otro.",
       "A UN investigator picks up a piece of metal in Hodeida and turns it to the camera. The number leads to Boksburg. The port of destination on the papers was a different one."),
      [O(("Suspender las ventas", "Suspend the sales"), money(-0.29) + " " + op("SAU", N25) + " " + stab(0.02) + " " + DOWN, "base = 55"),
       O(("La firma del inspector es ilegible", "The inspector's signature is illegible"), UP + " " + op("GER", N15) + " " + money(0.13) + " " + party(DA, 0.02), "base = 45")], pic=UN)
    E(40, ("La noche del 8 de noviembre", "The Night of 8 November"),
      ("Cuatro hombres armados cortan la cerca eléctrica de Pelindaba, caminan hasta el centro de emergencias, le disparan a un bombero y se van con una computadora que dejan en el pasto. Un segundo grupo entró por el otro lado.",
       "Four armed men cut Pelindaba's electric fence, walk to the emergency centre, shoot a fireman and leave with a computer that they drop on the grass. A second group had come in from the other side."),
      [O(("Fue un robo común", "It was an ordinary robbery"), pp(7) + " " + stab(-0.02) + " " + op("USA", N15), A),
       O(("Invitar a los inspectores a mirar la cerca", "Invite the inspectors to look at the fence"), DOWN + " " + money(-0.07) + " " + op("USA", P25), "base = 20")], pic=SOL, comment="Real: November 2007.")
    E(41, ("La séptima bomba de Pelindaba", "Pelindaba's Seventh Bomb"),
      ("El único país que las había hecho y las había desarmado las hace otra vez. El ejemplo que se usaba en todas las conferencias queda en una diapositiva que alguien borra.",
       "The only country that had made them and dismantled them is making them again. The example used at every conference is left on a slide that somebody deletes."),
      [O(("Sanciones hasta que la desarmen", "Sanctions until it is dismantled"), "mdr_sec_start = yes " + op("SAF", N50), "base = 55", trig="country_exists = SAF"),
       O(("Negociar en Ginebra", "Negotiate in Geneva"), op("SAF", N25) + " " + pp(-11) + " " + back(42, 60), "base = 45")], pic=UN)
    E(42, ("El vecindario responde", "The Neighbourhood Replies"),
      ("Gaborone, Windhoek y Maputo firman una nota de media página: el tratado que hizo de África un continente sin bombas lleva el nombre de Pelindaba. Piden que se le cambie el nombre a una de las dos cosas.",
       "Gaborone, Windhoek and Maputo sign a half-page note: the treaty that made Africa a continent without bombs is named after Pelindaba. They ask that one of the two be renamed."),
      [O(("Desarmarla ante las cámaras", "Dismantle it before the cameras"), rm("mdr_saf_seventh") + " " + stab(0.05) + " " + op("USA", P25) + " " + op("NAM", P25) + " " + op("BOT", P25), "base = 60"),
       O(("La casa se defiende sola", "The house looks after itself"), ws(0.05) + " " + op("NAM", N25) + " " + op("MOZ", N25) + " " + stab(-0.03), "base = 40")], pic=LET)
    E(43, ("El segundo juicio", "The Second Trial"),
      ("Primero cayó un general de la policía de seguridad. El segundo expediente es de un campamento en Angola y el acusado es diputado, héroe y padrino de media bancada.",
       "First a general of the security police went down. The second file concerns a camp in Angola, and the accused is an MP, a hero and godfather to half the caucus."),
      [O(("La ley no lleva uniforme", "The law wears no uniform"), DOWN + " " + party(ANC, -0.04) + " " + stab(0.05) + " " + pp(-23), "base = 50"),
       O(("Una guerra justa es otra cosa", "A just war is something else"), stab(-0.05) + " " + party(FFP, 0.03) + " " + party(ANC, 0.02), "base = 50")], pic=COU)
    E(44, ("El décimo piso de John Vorster Square", "The Tenth Floor of John Vorster Square"),
      ("La familia de un maestro muerto en 1971 consigue que un juez vuelva a mirar. No saltó: lo empujaron. Entonces aparece la lista del cajón y la pregunta de quién ordenó guardarla.",
       "The family of a teacher who died in 1971 gets a judge to look again. He did not jump: he was pushed. Then the list in the drawer turns up, and the question of who ordered it put away."),
      [O(("Una comisión sobre el cajón", "A commission on the drawer"), DOWN + " " + party(ANC, -0.02) + " " + stab(0.03), "base = 70"),
       O(("Han muerto casi todos", "Nearly all of them are dead"), stab(-0.04) + " " + pp(11), "base = 30")], pic=COU, comment="Real: Timol inquest, October 2017; commission on suppressed TRC cases, 2025.")
    E(45, ("El corral de los toros", "The Cattle Kraal"),
      ("El presidente reconoce a Misuzulu y le entrega un certificado enmarcado del tamaño de una puerta. El otro príncipe dice que un certificado no mata a un león, y tiene razón en ese punto.",
       "The president recognises Misuzulu and hands him a framed certificate the size of a door. The other prince says that a certificate does not kill a lion, and on that point he is right."),
      [O(("Reconocer al del testamento", "Recognise the one in the will"), party(IFP, 0.03) + " " + stab(0.02) + " " + pp(-7), A),
       O(("Que lo decida la familia", "Let the family decide"), stab(-0.04) + " " + party(IFP, -0.02) + " " + pp(9), "base = 10")], pic=NEG, comment="Real: certificate handed over on 29 October 2022.")
    E(46, ("La carta de los diez millones", "The Ten Million Letter"),
      ("Está firmada, fechada y dirigida a Zúrich. El ministro de Deportes dice que no fue soborno porque nadie lo llamó así. En Soweto, el estadio de la calabaza se alquila para funerales.",
       "It is signed, dated and addressed to Zurich. The sports minister says it was no bribe because nobody called it one. In Soweto the calabash stadium is hired out for funerals."),
      [O(("Era para la diáspora africana", "It was for the African diaspora"), UP + " " + stab(-0.02) + " " + pp(7), A),
       O(("Abrir los libros del comité", "Open the committee's books"), DOWN + " " + party(ANC, -0.03) + " " + op("USA", P15), "base = 10")], pic=LET, comment="Real: June 2015.")
    E(47, ("Veintitrés acusados y nueve años", "Twenty-Three Accused and Nine Years"),
      ("Los agarraron por un informante y por un camión con carne enlatada. Quieren declarar en afrikáans, discutir la jurisdicción de un Estado que no reconocen y que el Estado les pague los abogados.",
       "An informer gave them away, and a lorry of tinned meat. They want to testify in Afrikaans, dispute the jurisdiction of a state they do not recognise, and have the state pay their lawyers."),
      [O(("Un juicio largo y en regla", "A long trial, by the book"), money(-0.05) + " " + stab(0.05) + " " + party(FFP, -0.02), A),
       O(("Leyes de emergencia", "Emergency laws"), "mdr_saf_surveillance_up = yes " + stab(-0.03) + " " + party(FFP, 0.04) + " " + ws(0.02), "base = 10")], pic=ARR, comment="Real: trial from 2003 to 2013.")
    E(48, ("El monje en Ciudad del Cabo", "The Monk in Cape Town"),
      ("El hombre cuyo nombre no se escribe comió torta con un arzobispo anglicano. Una mina de manganeso, un banco y ochenta mil contenedores dependen de lo que se conteste.",
       "The man whose name is not written down ate cake with an Anglican archbishop. A manganese mine, a bank and eighty thousand containers depend on the reply."),
      [O(("Congelar el banco seis meses", "Freeze the bank for six months"), here("mdr_safx_cold_beijing", 365) + " " + op("SAF", N25), "base = 60"),
       O(("El manganeso no es budista", "Manganese is not a Buddhist"), op("SAF", N15) + " " + pp(-5), "base = 40")], pic=LET)
    E(49, ("El invitado aterrizó", "The Guest Has Landed"),
      ("Un socio comercial con acceso libre a nuestro mercado recibió con banda militar a un hombre buscado por La Haya. En el Congreso ya circula un proyecto de una página.",
       "A trading partner with free access to our market has received, with a military band, a man wanted by The Hague. A one-page bill is already going round Congress."),
      [O(("Sacarlos de AGOA", "Remove them from AGOA"), here("mdr_safx_no_agoa", 1460) + " " + op("SAF", N25), "base = 60"),
       O(("Sanciones secundarias", "Secondary sanctions"), "mdr_sec_start = yes " + op("SAF", N50), "base = 15", trig="country_exists = SAF"),
       O(("Una nota de protesta", "A note of protest"), op("SAF", N15), "base = 25")], pic=LET)
    E(50, ("Los que se van y los que preguntan", "Those Who Leave and Those Who Ask"),
      ("Setenta mil llenaron el formulario. Un granjero de Bethlehem, en el Estado Libre, dice que no se va porque acaba de sembrar. En Washington muestran fotos de cruces que en realidad son de otro lado.",
       "Seventy thousand have filled in the form. A farmer from Bethlehem, in the Free State, says he is not leaving because he has just planted. In Washington they show photographs of crosses that are in fact from somewhere else."),
      [O(("Llevar a dos golfistas a la Casa Blanca", "Take two golfers to the White House"), op("USA", P15) + " " + pp(-13) + " " + stab(0.02), A),
       O(("Cerrar la oficina que recibe los formularios", "Close the office that takes the forms"), op("USA", N25) + " " + stab(-0.02) + " " + party(EFF, 0.03) + " " + party(FFP, 0.02), "base = 15")], pic="GFX_migrant_protest", comment="Real: May 2025.")
    E(51, ("El fin de semana largo", "The Long Weekend"),
      ("Botsuana lo anunció el domingo. Ahora todos preguntan qué sabía Pretoria el jueves. La viróloga que había encontrado la variante entrega su correo electrónico, con la hora.",
       "Botswana announced it on Sunday. Now everybody asks what Pretoria knew on Thursday. The virologist who had found the variant hands over her email, with the time on it."),
      [O(("Pedir disculpas a la OMS", "Apologise to the WHO"), pp(-19) + " " + op("BOT", P15) + " " + stab(0.02), "base = 65"),
       O(("Acusar a la viróloga", "Blame the virologist"), stab(-0.05) + " " + tidea("mdr_safx_scientists_leave", 1460) + " " + op("GER", N15), "base = 35")], pic=LET)
    E(52, ("Castigados por avisar", "Punished for Telling"),
      ("El laboratorio publica la secuencia un jueves. El viernes, dieciocho países cierran los aeropuertos a los vuelos de Johannesburgo. En dos semanas la variante está en todos, y vino de otros lados.",
       "The laboratory publishes the sequence on a Thursday. On Friday eighteen countries close their airports to flights from Johannesburg. Within two weeks the variant is in all of them, and it came from elsewhere."),
      [O(("Volver a avisar la próxima vez", "Tell them again next time"), stab(0.03) + " " + money(-0.11) + " " + op("GER", P15) + " add_tech_bonus = { name = mdr_safx_omicron bonus = 0.17 uses = 1 category = CAT_genetics }", "base = 80"),
       O(("Pedir una indemnización en Ginebra", "Ask for compensation in Geneva"), pp(17) + " " + money(-0.07) + " " + op("ENG", N15), "base = 20")], pic=LET, comment="Real: 25 November 2021.")
    E(53, ("Observadores en Bulawayo", "Observers in Bulawayo"),
      ("Harare acepta. Los observadores duermen en escuelas, cuentan boletas con linterna y anotan lo que ven. La luz volvió la misma tarde.",
       "Harare accepts. The observers sleep in schools, count ballots by torchlight and write down what they see. The power came back the same afternoon."),
      [O(("Quedarse hasta el escrutinio", "Stay until the count"), pp(23) + " " + op("ENG", P15) + " " + op("ZIM", P15) + " " + stab(0.02), ONE)], pic=ELE)
    E(54, ("Tres mil por noche en el Limpopo", "Three Thousand a Night across the Limpopo"),
      ("Harare no cedió y su gente sí: cruzan el río de noche, con chicos en los hombros y cocodrilos en los dos lados. La llave de Beitbridge cerraba una puerta y abrió la cerca entera.",
       "Harare did not give way and its people did: they cross the river by night, with children on their shoulders and crocodiles on both sides. The key of Beitbridge locked a door and opened the whole fence."),
      [O(("Volver a dar la luz", "Turn the power back on"), pp(-23) + " " + op("ZIM", P25) + " " + stab(-0.01), "base = 65"),
       O(("Aguantar", "Hold firm"), tidea("mdr_saf_zim_refugees", 1095) + " " + stab(-0.05) + " " + op("ENG", P15), "base = 35")], pic="GFX_migrant_protest")

    I("mdr_safx_lawsuits", "embargo", {"trade_opinion_factor": -0.11, "consumer_goods_factor": 0.02}, "Juicios en Londres", "Lawsuits in London", "Un barco con platino espera en el Támesis con una faja judicial.", "A ship carrying platinum waits on the Thames with a court seal on it.")
    I("mdr_safx_trucks", "economic_motivated_mining", {"productivity_growth_modifier": -0.005, "consumer_goods_factor": 0.01}, "El carbón va en camión", "The Coal Goes by Road", "Diez mil camiones hacen el trabajo de un tren.", "Ten thousand lorries do the work of one train.")
    I("mdr_safx_guarded_plants", "political_violence", {"energy_gain_multiplier": 0.03, "army_org_factor": -0.01}, "Soldados en las centrales", "Soldiers at the Power Stations", "El carbón que entra pesa lo mismo que el que sale en la planilla.", "The coal that arrives weighs what the sheet says it does.")
    I("mdr_safx_beitbridge", "lack_of_fuel", {"energy_gain_multiplier": -0.09, "stability_factor": -0.05, "consumer_goods_factor": 0.03}, "Beitbridge cerrado", "Beitbridge Closed", "Ni diésel, ni maíz, ni luz.", "No diesel, no maize, no light.")
    I("mdr_safx_cold_beijing", "embargo", {"trade_opinion_factor": -0.05, "productivity_growth_modifier": -0.002}, "Frío en Pekín", "A Chill in Beijing", "Los contratos están «en estudio».", "The contracts are «under review».")
    I("mdr_safx_no_agoa", "embargo", {"trade_opinion_factor": -0.07, "productivity_growth_modifier": -0.004}, "Fuera de AGOA", "Out of AGOA", "Los autos de East London pagan como los de cualquiera.", "East London's cars pay like anybody else's.")
    I("mdr_safx_scientists_leave", "neglected_education", {"research_speed_factor": -0.04}, "Los virólogos se van", "The Virologists Leave", "Durban exporta secuencias y también a quienes las leen.", "Durban exports sequences and also those who can read them.")
    m.write_events("mdr_sudafrica_ramas_events")
    m.write_ideas("mdr_sudafrica_ramas_ideas")
    m.write_loc("mdr_sudafrica_ramas")
    m.check_sprites()
