"""Philippines: events of the restructured tree (called by make_filipinas.py). Writes events/mdr_filipinas_ramas_events.txt."""
from mdr_gen import O, Mod, money
from arbol_comun import op, hist

A, B = hist()
LET, PRO, NEG, SOL, COU, BAN = "GFX_letter_event", "GFX_politics_protest", "GFX_politics_negotiations", "GFX_generic_soldiers", "GFX_court", "GFX_banking_crisis"
ARR, ELE, UN = "GFX_report_event_Arrest", "GFX_PNL_elections", "GFX_UN_emergency_meeting"
FAC, RAIL, MIG = "GFX_generic_factory", "GFX_ETH_railway", "GFX_migrant_protest"
ONE = "base = 100"


def party(i, v):
    return f"set_temp_variable = {{ party_index = {i} }} set_temp_variable = {{ party_popularity_increase = {v} }} set_temp_variable = {{ temp_outlook_increase = {v} }} change_relative_party_popularity = yes"


def change(n, eff): return f"set_temp_variable = {{ temp_change = {n} }} {eff} = yes"
def milf(n): return change(n, "PHI_change_strength_of_milf")
def npa(n): return change(n, "PHI_change_strength_of_npa")
def corr(n): return change(n, "PHI_change_the_strength_of_corruption")


def back(n, days=7):
    return f"hidden_effect = {{ if = {{ limit = {{ country_exists = PHI }} PHI = {{ country_event = {{ id = mdr_phix.{n} days = {days} }} }} }} }}"


def tidea(i, days): return f"add_timed_idea = {{ idea = {i} days = {days} }}"
def pp(n): return f"add_political_power = {n}"
def stab(v): return f"add_stability = {v}"
def ws(v): return f"add_war_support = {v}"
def here(i, days): return f"if = {{ limit = {{ country_exists = PHI }} PHI = {{ {tidea(i, days)} }} }}"
def rm(i): return f"if = {{ limit = {{ has_idea = {i} }} remove_ideas = {i} }}"


def write():
    m = Mod("mdr_phix", "filipinas_eventos.py (run by make_filipinas.py)")
    PFP, LAKAS, LP, AKB, CPP, PDP, PMP = 0, 1, 2, 3, 4, 5, 13
    I, E = m.idea, m.ev
    P15, P25, P50, N15, N25, N50 = ("mdr_phi_rel_" + x for x in ("15", "25", "50", "neg_15", "neg_25", "neg_50"))
    GROW = "increase_economic_growth = yes"
    HERE = "country_exists = PHI"
    WAR = "create_wargoal = { type = take_state_focus target = PHI generator = { 802 } expire = 365 }"

    E(1, ("EDSA Tres", "EDSA Three"),
      ("El primero de mayo de 2001 los que no estaban en la segunda revuelta hacen la tercera. Llegan de Tondo y de Payatas, sin camisetas impresas, y caminan hasta la reja del palacio con piedras y un camión de basura.",
       "On 1 May 2001 those who were not at the second uprising hold the third. They come from Tondo and Payatas, without printed T-shirts, and walk to the palace gate with stones and a rubbish lorry."),
      [O(("Estado de rebelión", "State of rebellion"), pp(19) + " " + stab(-0.03) + " " + party(PMP, 0.03) + " army_experience = 3", A),
       O(("Subir la ración de arroz y hablar con ellos", "Raise the rice ration and talk to them"), stab(0.04) + " " + money(-0.11) + " " + party(LAKAS, 0.02) + " " + pp(-9), "base = 10")], pic=PRO, comment="Real: 1 May 2001.")
    E(2, ("Erap otra vez", "Erap Again"),
      ("El indultado que no iba a buscar más cargos presenta su candidatura para 2010. En las encuestas está segundo. La Comisión Electoral lee el indulto y descubre que la promesa está en un «considerando».",
       "The pardoned man who would seek no more office files his candidacy for 2010. He is second in the polls. The Election Commission reads the pardon and finds the promise is in a «whereas»."),
      [O(("Que lo decidan los votantes", "Let the voters decide"), party(PMP, 0.07) + " " + stab(0.02), A),
       O(("Un considerando también obliga", "A whereas is binding too"), party(PMP, -0.04) + " " + stab(-0.03) + " " + corr(-2), "base = 10")], pic=ELE, comment="Real: he came second in 2010 and became mayor of Manila in 2013.")
    E(3, ("La silla del Panday", "The Panday's Chair"),
      ("Seis meses después de ganar, el presidente se desploma en una fiesta de Navidad. Detrás del ataúd caminan dos millones de personas. La vicepresidenta que juró no hizo ninguna película.",
       "Six months after winning, the president collapses at a Christmas party. Two million people walk behind the coffin. The vice president who takes the oath has never made a film."),
      [O(("Terminar lo que empezó", "Finish what he started"), stab(0.05) + " " + money(-0.17) + " " + party(PMP, 0.03) + " " + npa(-2), "base = 55"),
       O(("Volver a lo de siempre", "Back to business"), pp(23) + " " + stab(-0.04) + " " + party(LAKAS, 0.05) + " " + corr(3), "base = 45")], pic=LET)
    E(4, ("Los fusiles sobrantes", "The Leftover Rifles"),
      ("Se recogieron once mil armas. En tres provincias los clanes entregaron las viejas y compraron nuevas, y dicen que sin ellas no pueden garantizar las elecciones, lo cual es cierto de dos maneras.",
       "Eleven thousand weapons have been collected. In three provinces the clans handed in the old ones and bought new, and say that without them they cannot guarantee the elections, which is true in two ways."),
      [O(("Otra vuelta, con el Ejército", "Another round, with the army"), stab(0.03) + " " + corr(-3) + " army_experience = 5 " + pp(-17), "base = 60"),
       O(("Registrarlos como policía auxiliar", "Register them as auxiliary police"), pp(13) + " " + corr(4) + " " + milf(-2) + " " + stab(-0.02), "base = 40")], pic=SOL)
    E(5, ("El que cantaba", "The One Who Sang"),
      ("Cuatro años después, el tribunal absuelve al senador del video musical y le pide que devuelva ciento veinticuatro millones. Él pregunta cómo se devuelve algo que no robó y se presenta a senador.",
       "Four years later the court acquits the senator of the music video and asks him to return a hundred and twenty-four million. He asks how one returns what one did not steal, and runs for the senate."),
      [O(("Acatar", "Abide by it"), stab(-0.02) + " " + corr(2) + " " + pp(7), A),
       O(("Apelar y cobrar", "Appeal and collect"), corr(-4) + " " + money(0.05) + " " + pp(-13), "base = 10")], pic=COU, comment="Real: acquittal of Bong Revilla in December 2018.")
    E(6, ("La planilla de Navotas", "The Navotas Ledger"),
      ("En la morgue de Navotas no caben más cuerpos y una forense, Raquel Fortun, reabre siete tumbas vencidas. En los certificados dice neumonía. En los cráneos hay un agujero.",
       "The Navotas morgue has no more room, and a forensic pathologist, Raquel Fortun, opens seven expired graves. The certificates say pneumonia. The skulls have a hole in them."),
      [O(("Corregir los certificados", "Correct the certificates"), corr(-3) + " " + stab(0.02) + " " + party(PDP, -0.04) + " " + party(LP, 0.03) + " " + op("GER", P15), "base = 45"),
       O(("Cerrar el laboratorio", "Close the laboratory"), stab(-0.05) + " " + pp(11) + " " + op("GER", N15) + " " + corr(3), "base = 55")], pic=COU)
    E(7, ("Un candidato desde Scheveningen", "A Candidate from Scheveningen"),
      ("Preso en Holanda, con ochenta años, gana la alcaldía de Davao con siete de cada ocho votos. Su familia pregunta si el juramento se puede tomar por video.",
       "Held in the Netherlands at the age of eighty, he wins the mayoralty of Davao with seven votes out of eight. His family asks whether the oath may be taken by video."),
      [O(("Que asuma el vicealcalde", "Let the vice mayor take over"), stab(-0.02) + " " + party(PDP, 0.04) + " " + pp(7), A),
       O(("Pedir que lo devuelvan", "Ask for him back"), party(PDP, 0.02) + " " + party(PFP, -0.03) + " " + stab(0.03) + " " + op("GER", N15), "base = 10")], pic=ELE, comment="Real: elected on 12 May 2025.")
    E(8, ("El informe con apellidos", "The Report with Surnames"),
      ("La comisión entrega treinta y siete nombres: seis senadores, dos exministros, un primo. Uno está en España, otro en Singapur y otro sentado en la primera fila, tomando nota.",
       "The commission hands in thirty-seven names: six senators, two former ministers, one cousin. One is in Spain, another in Singapore and another sitting in the front row, taking notes."),
      [O(("Todos, por orden de monto", "All of them, in order of amount"), corr(-8) + " " + stab(0.04) + " " + party(PFP, -0.04) + " " + money(0.17) + " " + pp(-19), "base = 55"),
       O(("Empezar por los contratistas", "Start with the contractors"), corr(-3) + " " + pp(11) + " " + stab(-0.02) + " " + money(0.09), "base = 45")], pic=COU)
    E(9, ("Davao cierra las persianas", "Davao Pulls Down the Shutters"),
      ("La vicepresidenta inhabilitada vuelve a Davao en un convoy de cuarenta kilómetros. En Mindanao se imprimen banderas con tres estrellas, y en una de ellas las otras dos son más chicas.",
       "The barred vice president returns to Davao in a convoy forty kilometres long. In Mindanao they are printing flags with three stars, and on one of them the other two are smaller."),
      [O(("Dinero y ministerios para Mindanao", "Money and ministries for Mindanao"), money(-0.29) + " " + stab(0.05) + " " + party(PDP, 0.02), "base = 60"),
       O(("Que marchen", "Let them march"), stab(-0.06) + " " + party(PDP, 0.06) + " " + pp(17) + " " + tidea("mdr_phix_mindanao_angry", 1095), "base = 40")], pic=PRO)
    E(11, ("Los otros tres cuartos", "The Other Three Quarters"),
      ("La familia abrió un museo con los zapatos y una fundación con lo demás. Un Picasso que nadie declaró se ve en el fondo de una foto de cumpleaños.",
       "The family has opened a museum with the shoes and a foundation with the rest. A Picasso nobody declared can be seen in the background of a birthday photograph."),
      [O(("Ir a buscar el Picasso", "Go and get the Picasso"), corr(-4) + " " + money(0.13) + " " + party(PFP, -0.02) + " " + pp(-9), "base = 50"),
       O(("Es una copia", "It is a copy"), corr(3) + " " + party(PFP, 0.04) + " " + pp(13), "base = 50")], pic=LET)
    E(12, ("Los cristianos de Iligan", "The Christians of Iligan"),
      ("El territorio ancestral pasa por la mitad de setecientos doce pueblos. En Iligan el alcalde reparte silbatos, y un comandante moro al que nadie consultó quema dos.",
       "The ancestral domain runs through the middle of seven hundred and twelve villages. In Iligan the mayor hands out whistles, and a Moro commander whom nobody consulted burns two of them."),
      [O(("Un plebiscito pueblo por pueblo", "A plebiscite, village by village"), stab(0.05) + " " + milf(-7) + " " + money(-0.09) + " " + tidea("mdr_phix_early_peace", 2190), "base = 60"),
       O(("Suspender el mapa", "Suspend the map"), milf(9) + " " + stab(-0.03) + " " + ws(0.02), "base = 40")], pic=NEG)
    E(13, ("El puente de Mapandi", "Mapandi Bridge"),
      ("El cura cruza a pie, flaco y con la misma camisa. Los padres cruzan en sentido contrario. Dos días después la madre habla por un video y pide voluntarios.",
       "The priest crosses on foot, thin and in the same shirt. The parents cross the other way. Two days later the mother speaks in a video and asks for volunteers."),
      [O(("Seguir negociando la salida", "Keep negotiating a way out"), stab(0.03) + " " + milf(4) + " " + op("USA", N15) + " " + rm("mdr_phi_marawi_rubble"), "base = 45"),
       O(("Ahora sí, casa por casa", "House by house, then"), "army_experience = 13 " + ws(0.04) + " add_manpower = -3000 " + milf(-4), "base = 55")], pic=SOL)
    E(14, ("La zona más afectada", "The Most Affected Area"),
      ("Cuatro años después la grúa puso una mezquita nueva y un estadio. Los dueños de las casas viven en contenedores en Sagonsongan y tienen un permiso para visitar su baldío los domingos.",
       "Four years later the crane has put up a new mosque and a stadium. The owners of the houses live in containers in Sagonsongan and have a permit to visit their empty lot on Sundays."),
      [O(("Pagar y dejarlos construir", "Pay them and let them build"), money(-0.27) + " " + stab(0.05) + " " + milf(-5), "base = 55"),
       O(("Primero el centro de convenciones", "The convention centre first"), money(-0.13) + " " + corr(4) + " " + milf(5) + " " + stab(-0.03), "base = 45")], pic=MIG, comment="Real: a compensation law passed in April 2022.")
    E(15, ("El mapa de Samar", "The Map of Samar"),
      ("La tregua lleva dieciséis meses. En Samar los guerrilleros y el batallón 63 arreglan el mismo puente, cada uno desde su orilla. Falta decidir quién lo inaugura y de quién es la tierra a los costados.",
       "The truce is sixteen months old. In Samar the guerrillas and the 63rd battalion are mending the same bridge, each from its own bank. It remains to decide who opens it and who owns the land on either side."),
      [O(("Tierra a cambio de fusiles", "Land in exchange for rifles"), npa(-23) + " " + stab(0.06) + " " + money(-0.23) + " " + party(AKB, 0.04), "base = 55"),
       O(("Puente sí, tierra no", "Bridge yes, land no"), npa(7) + " " + stab(-0.02) + " " + pp(11), "base = 45")], pic=NEG)
    E(16, ("Cenizas por el inodoro", "Ashes down the Toilet"),
      ("Un empresario coreano fue estrangulado dentro del cuartel central de la policía filipina, incinerado con otro nombre y sus cenizas tiradas por un inodoro. A la viuda le habían cobrado rescate.",
       "A Korean businessman was strangled inside Philippine police headquarters, cremated under another name and his ashes flushed down a toilet. His widow had been charged a ransom."),
      [O(("Aviso de viaje y congelar inversiones", "Travel warning and frozen investment"), op("PHI", N25) + " " + here("mdr_phix_korean_warning", 730), "base = 60", trig=HERE),
       O(("Mandar investigadores propios", "Send investigators of our own"), op("PHI", N15) + " " + pp(-7) + " " + stab(0.01), "base = 40")], pic=LET)
    E(17, ("El barco que no se va", "The Ship That Will Not Leave"),
      ("El tifón pasó y el Gregorio del Pilar sigue en Scarborough. Tenemos cinco patrulleros alrededor y un almirante que pregunta por la palabra «alrededor».",
       "The typhoon has passed and the Gregorio del Pilar is still at Scarborough. We have five patrol ships around her and an admiral who asks about the word «around»."),
      [O(("Que no entren bananas", "No more bananas"), op("PHI", N25) + " " + here("mdr_phix_bananas", 730), "base = 70", trig=HERE),
       O(("Embestirlo", "Ram her"), op("PHI", N50) + " " + ws(0.04) + " " + WAR + " " + back(35, 4), "base = 4", trig=HERE),
       O(("Irnos los dos, esta vez en serio", "Both leave, and this time we mean it"), op("PHI", P25) + " " + pp(-17), "base = 26", trig=HERE)], pic=SOL)
    E(18, ("Leche en polvo de fraguado rápido", "Quick-Setting Powdered Milk"),
      ("Los drones ven más alto el casco del Sierra Madre que en abril. Lo que iba a hundirse solo ya no se hunde. En Pekín hay quien calculó cuántos años tardaría y perdió la apuesta.",
       "The drones see the hull of the Sierra Madre standing higher than in April. What was going to sink by itself no longer sinks. In Beijing someone had worked out how many years it would take, and has lost the bet."),
      [O(("Cerrar el paso a los botes", "Block the boats"), op("PHI", N25) + " " + here("mdr_phix_blockade", 730), "base = 65", trig=HERE),
       O(("Cortar el cable del ancla", "Cut the anchor cable"), op("PHI", N50) + " " + ws(0.03) + " " + WAR, "base = 3", trig=HERE),
       O(("Protestar cada lunes", "Protest every Monday"), op("PHI", N15) + " " + pp(7), "base = 32")], pic=SOL)
    E(19, ("El cheque del Yuemaobinyu", "The Yuemaobinyu's Cheque"),
      ("Después de dos años el dueño del barco chino paga seis millones de pesos, la mitad de lo pedido. El capitán del Gem-Ver ya había vendido su casa para comprar otro bote, más chico.",
       "After two years the owner of the Chinese ship pays six million pesos, half of what was asked. The captain of the Gem-Ver had already sold his house to buy another boat, a smaller one."),
      [O(("Poner la otra mitad", "Put in the other half"), money(-0.03) + " " + stab(0.03) + " " + party(PDP, 0.02), "base = 65"),
       O(("Seguir el pleito", "Carry on suing"), pp(-7) + " " + op("CHI", N15) + " " + ws(0.02), "base = 35")], pic=COU)
    E(20, ("Un embajador que rescata gente", "An Ambassador Who Rescues People"),
      ("Manila prohíbe viajar a Kuwait. Mientras tanto su embajada saca a empleadas domésticas por la puerta de servicio, en camionetas alquiladas, y sube los videos a internet.",
       "Manila has banned travel to Kuwait. Meanwhile its embassy is taking maids out through the service entrance, in hired vans, and posting the videos online."),
      [O(("Expulsar al embajador", "Expel the ambassador"), op("PHI", N25) + " " + pp(7), "base = 45"),
       O(("Firmar el contrato con pasaporte y teléfono", "Sign the contract with passport and telephone"), op("PHI", P25) + " " + stab(0.01) + " " + back(36, 20), "base = 55")], pic=LET, comment="Real: both happened, in April and May 2018.")
    E(21, ("Cagayán apunta al norte", "Cagayan Points North"),
      ("Manila firmó que sus pistas de Luzón sirven para una guerra por Taiwán. El Canal de Bashi es la puerta por la que sale nuestra flota, y ahora tiene mirilla.",
       "Manila has signed that its runways in Luzon are for a war over Taiwan. The Bashi Channel is the door our fleet uses, and now it has a peephole."),
      [O(("Ejercicios al este de Luzón", "Exercises east of Luzon"), op("PHI", N50) + " " + here("mdr_phix_blockade", 1095) + " " + ws(0.02), "base = 60", trig=HERE),
       O(("Recordarles a sus ciento cincuenta mil", "Remind them of their hundred and fifty thousand"), op("PHI", N25) + " " + pp(11) + " " + back(37, 6), "base = 40", trig=HERE)], pic=SOL)
    E(22, ("Mil seiscientos kilómetros de alcance", "A Range of Sixteen Hundred Kilometres"),
      ("El lanzador estadounidense que iba a quedarse quince días en Laoag cumple un año. El ministerio de Exteriores usó ya las palabras grave, muy grave y juego con fuego.",
       "The American launcher that was to stay a fortnight in Laoag is a year old. The foreign ministry has already used the words serious, very serious and playing with fire."),
      [O(("Sanciones a los que lo invitaron", "Sanctions on those who invited it"), op("PHI", N25) + " " + here("mdr_phix_bananas", 730), "base = 60", trig=HERE),
       O(("Apuntarle uno nuestro", "Point one of ours at it"), op("PHI", N15) + " army_experience = 5 " + ws(0.02), "base = 40")], pic=SOL)
    E(23, ("La fundición de Surigao", "The Surigao Smelter"),
      ("Está en pie, es china de punta a punta y consume la luz de dos provincias. Da cuatro mil empleos. El río cambió de rojo a verde y nadie sabe cuál era peor.",
       "It is up, it is Chinese from end to end and it eats the power of two provinces. It gives four thousand jobs. The river has gone from red to green and nobody knows which was worse."),
      [O(("Filtros o cierre", "Filters or closure"), money(-0.17) + " " + stab(0.03) + " " + tidea("mdr_phix_nickel", 3650), "base = 60"),
       O(("Que funda día y noche", "Let it smelt day and night"), money(0.33) + " " + tidea("mdr_phix_nickel", 3650) + " " + stab(-0.04) + " " + corr(3) + " " + op("CHI", P15), "base = 40")], pic=FAC)
    E(24, ("El arroz que sobró", "The Rice Left Over"),
      ("Se compró tanto que no cabe. En Bulacan hay sacos bajo lonas en una cancha de básquet y los gorriones engordaron. La agencia del arroz debe ciento setenta mil millones de pesos.",
       "So much was bought that it does not fit. In Bulacan there are sacks under tarpaulins on a basketball court and the sparrows have grown fat. The rice agency owes a hundred and seventy billion pesos."),
      [O(("Repartirlo en las escuelas", "Hand it out in schools"), stab(0.04) + " " + money(-0.11), "base = 55"),
       O(("Venderlo a quien sepa callarse", "Sell it to someone discreet"), money(0.13) + " " + corr(5), "base = 45")], pic=FAC)
    E(25, ("Los sorteados", "The Lottery"),
      ("Cada trabajador sacó de un bolillero un lote de seis mil seiscientos metros. Sin agua ni crédito, uno de cada tres ya lo alquiló a un intermediario que siembra caña.",
       "Every worker drew a plot of sixty-six hundred square metres from a drum. With no water and no credit, one in three has already let it to a middleman who grows sugar cane."),
      [O(("Riego y semilla", "Irrigation and seed"), money(-0.13) + " " + npa(-4) + " " + stab(0.03) + " " + party(AKB, 0.02), "base = 60"),
       O(("La tierra es suya, que decidan", "It is their land, let them decide"), npa(3) + " " + pp(9), "base = 40")], pic=NEG, comment="Real: lots were drawn in 2013.")
    E(26, ("La alcaldesa de Bamban", "The Mayor of Bamban"),
      ("Detrás del municipio de Bamban había treinta y seis edificios de estafas. La alcaldesa, Alice Guo, dice que creció en una granja; sus huellas digitales dicen que nació en Fujian. Se fue en barco.",
       "Behind Bamban town hall there were thirty-six buildings full of scams. The mayor, Alice Guo, says she grew up on a farm; her fingerprints say she was born in Fujian. She left by boat."),
      [O(("Buscarla en Yakarta", "Find her in Jakarta"), corr(-5) + " " + stab(0.03) + " " + op("IND", P15) + " " + pp(7), A),
       O(("Buscar quién le dio los papeles", "Find who gave her the papers"), corr(-9) + " " + pp(-23) + " " + stab(-0.02) + " " + op("CHI", N15), "base = 10")], pic=ARR, comment="Real: arrested in Indonesia in September 2024, sentenced to life in 2025.")
    E(27, ("Las casas de Tacloban", "The Houses of Tacloban"),
      ("Dieciocho meses después se terminaron quinientas casas de catorce mil. La oposición lo cuenta en cada mitin, desde un palco, con el apellido Romualdez en letras grandes.",
       "Eighteen months on, five hundred houses out of fourteen thousand are finished. The opposition says so at every rally, from a stand, with the name Romualdez in large letters."),
      [O(("Darle las obras al alcalde", "Give the works to the mayor"), stab(0.04) + " " + party(PFP, 0.03) + " " + money(-0.09), "base = 50"),
       O(("Construir y firmar cada ladrillo", "Build, and sign every brick"), money(-0.19) + " " + party(LP, 0.03) + " " + stab(0.01), "base = 50")], pic=MIG)
    E(28, ("Otra vez a las tres de la tarde", "Again at Three in the Afternoon"),
      ("El Taal hace el mismo ruido que en enero. En la isla hay cuatrocientas personas dando de comer a los caballos y diecinueve botes.",
       "Taal is making the same noise as in January. There are four hundred people on the island feeding the horses, and nineteen boats."),
      [O(("Todos los botes, los caballos después", "Every boat, horses later"), stab(0.03) + " " + money(-0.07) + " " + tidea("mdr_phi_taal_zone", 1825), "base = 80"),
       O(("Esperar el boletín de las cuatro", "Wait for the four o'clock bulletin"), "add_manpower = -400 " + stab(-0.07) + " " + pp(-19), "base = 20")], pic="GFX_JAP_event_tottori_earthquake")
    E(29, ("La playa se fue", "The Beach Has Gone"),
      ("El tifón se llevó tres mil toneladas de dolomita al fondo de la bahía. Un ministro dice que no se erosionó: que se cubrió de arena negra, que es distinto.",
       "The typhoon has taken three thousand tonnes of dolomite to the bottom of the bay. A minister says it did not erode: it was covered by black sand, which is different."),
      [O(("Otra capa", "Another layer"), money(-0.05) + " " + corr(3) + " " + pp(7), A),
       O(("Plantar mangles y no decir nada", "Plant mangroves and say nothing"), tidea("mdr_phi_sewers", 1825) + " " + money(-0.07), "base = 10")], pic=PRO)
    E(30, ("Botas", "Boots"),
      ("Se sabe cuánto costó el arreglo del contralor y cuánto cuesta un par de botas. Un sargento de Basilan hace la división en una carta abierta: trescientos mil pares.",
       "It is known what the comptroller's deal cost and what a pair of boots costs. A sergeant in Basilan does the division in an open letter: three hundred thousand pairs."),
      [O(("Comprar las botas", "Buy the boots"), money(-0.07) + " " + stab(0.02) + " army_experience = 5 " + corr(-3), "base = 65"),
       O(("Trasladar al sargento", "Transfer the sergeant"), stab(-0.03) + " " + corr(3) + " " + ws(-0.02), "base = 35")], pic=LET)
    E(31, ("Mangos en efectivo", "Mangoes in Cash"),
      ("Un aliado con tratado paga a Moscú el último helicóptero en billetes. La ley de 2017 es clara y el embajador en Manila también: preferiría no aplicarla.",
       "A treaty ally is paying Moscow for the last helicopter in banknotes. The 2017 law is clear and so is the ambassador in Manila: he would rather not apply it."),
      [O(("Una exención, la última", "A waiver, the last one"), op("PHI", N15) + " " + pp(-7), "base = 70"),
       O(("Congelar la ayuda militar", "Freeze military aid"), op("PHI", N25) + " " + here("mdr_phix_no_aid", 1095), "base = 27", trig=HERE),
       O(("Sanciones secundarias", "Secondary sanctions"), "mdr_sec_start = yes " + op("PHI", N50), "base = 3", trig=HERE)], pic=LET)
    E(32, ("Un pasaporte con nuestra provincia", "A Passport with Our State on It"),
      ("Los nuevos pasaportes filipinos traen Sabah en la guarda, en verde claro. En Kota Kinabalu un funcionario de migraciones lo mira a trasluz y llama a Kuala Lumpur.",
       "The new Philippine passports have Sabah on the inside cover, in pale green. In Kota Kinabalu an immigration officer holds one up to the light and rings Kuala Lumpur."),
      [O(("No sellarlos", "Do not stamp them"), op("PHI", N50) + " " + here("mdr_phix_sabah_deported", 1095) + " " + back(38, 25), "base = 65", trig=HERE),
       O(("Dejar de pagar los cinco mil trescientos", "Stop paying the five thousand three hundred"), op("PHI", N25) + " " + pp(7), "base = 35")], pic=LET, comment="Real: Malaysia stopped paying in 2013.")
    E(33, ("Sarampión", "Measles"),
      ("Febrero de 2019: el hospital San Lázaro pone tres chicos por cama. No es el dengue. Son hijos de madres que vieron las autopsias en la televisión y cerraron la puerta a la enfermera.",
       "February 2019: San Lazaro hospital has three children to a bed. It is not dengue. They are the children of mothers who watched the autopsies on television and shut the door on the nurse."),
      [O(("Vacunar puerta por puerta", "Vaccinate door to door"), money(-0.13) + " " + rm("mdr_phi_vaccine_fear") + " add_manpower = -1500 " + stab(0.02), A),
       O(("Otra audiencia pública", "Another public hearing"), "add_manpower = -5000 " + stab(-0.04) + " " + pp(9), "base = 10")], pic=PRO, comment="Real: over 500 deaths in 2019.")
    E(34, ("Huelga en la avenida Commonwealth", "Strike on Commonwealth Avenue"),
      ("Tres días sin jeepneys. Millones van a pie y descubren que Manila tiene muy pocas veredas. Los choferes piden lo mismo con un altavoz: que el minibús lo pague el que lo quiere.",
       "Three days without jeepneys. Millions walk and discover that Manila has very few pavements. The drivers ask for one thing through a megaphone: let the minibus be paid for by whoever wants it."),
      [O(("Subsidio y dos años más", "A subsidy and two more years"), money(-0.13) + " " + stab(0.04), "base = 65"),
       O(("Camiones del Ejército y plazo firme", "Army lorries and a firm deadline"), stab(-0.05) + " " + pp(17) + " " + party(AKB, 0.03) + " " + GROW, "base = 35")], pic=PRO)
    E(35, ("Dos marinos en el agua", "Two Sailors in the Water"),
      ("El choque fue de noche. El Gregorio del Pilar flota de costado y Washington estudia si el tratado de 1951 dice «barco público» o «ataque armado».",
       "The collision was at night. The Gregorio del Pilar is floating on her side and Washington is studying whether the 1951 treaty says «public vessel» or «armed attack»."),
      [O(("Invocar el tratado", "Invoke the treaty"), ws(0.09) + " " + op("USA", P25) + " " + pp(-17) + " navy_experience = 9", "base = 55"),
       O(("Remolcarlo a Subic", "Tow her to Subic"), ws(-0.05) + " " + stab(-0.03) + " " + op("CHI", P15), "base = 45")], pic=SOL)
    E(36, ("El acuerdo de Kuwait", "The Kuwait Agreement"),
      ("Pasaporte en mano, teléfono, un día libre y doce horas entre jornada y jornada. Una de las que volvieron pregunta quién va a contar las horas.",
       "Passport in hand, a telephone, a day off and twelve hours between shifts. One of those who came back asks who is going to count the hours."),
      [O(("Reabrir los viajes, con inspectores", "Reopen travel, with inspectors"), money(0.13) + " " + stab(0.03) + " " + op("KUW", P25), ONE)], pic=NEG)
    E(37, ("Ciento cincuenta mil", "A Hundred and Fifty Thousand"),
      ("El embajador chino aconseja a Manila oponerse a la independencia de Taiwán si de verdad le importan sus trabajadores allá. Lo dice en un foro, con café y medialunas.",
       "The Chinese ambassador advises Manila to oppose Taiwan's independence if it genuinely cares about its workers there. He says it at a forum, over coffee and pastries."),
      [O(("Citarlo a cancillería", "Summon him"), pp(9) + " " + ws(0.03) + " " + op("CHI", N15), "base = 65"),
       O(("Una sola China, y silencio sobre las pistas", "One China, and silence about the runways"), op("CHI", P15) + " " + op("TAI", N25) + " " + stab(0.01), "base = 35")], pic=NEG, comment="Based on the ambassador's speech of April 2023.")
    E(38, ("Los barcos de Sandakan", "The Ships from Sandakan"),
      ("Malasia deporta. En Zamboanga bajan cuatrocientas personas por día, muchas nacidas en Sabah, que no hablan tagalo y preguntan dónde están.",
       "Malaysia is deporting. In Zamboanga four hundred people come ashore a day, many born in Sabah, who speak no Tagalog and ask where they are."),
      [O(("Recibirlos con papeles y escuela", "Receive them with papers and a school"), money(-0.15) + " " + stab(0.03) + " add_manpower = 11000", "base = 60"),
       O(("Cambiar la guarda del pasaporte", "Change the inside cover"), rm("mdr_phi_sabah_on_map") + " " + op("MAY", P50) + " " + pp(-17), "base = 40")], pic=MIG)

    I("mdr_phix_mindanao_angry", "generic_protest", {"stability_factor": -0.05, "political_power_gain": -0.04}, "Mindanao enojada", "Angry Mindanao", "Davao mira el noticiero sin sonido.", "Davao watches the news with the sound off.")
    I("mdr_phix_early_peace", "national_unity", {"stability_factor": 0.04, "political_power_gain": 0.03}, "Paz antes de tiempo", "Peace ahead of Time", "Diez años antes de lo que tardó.", "Ten years sooner than it took.")
    I("mdr_phix_korean_warning", "embargo", {"receiving_investment_cost_modifier": 0.05, "trade_opinion_factor": -0.03}, "Aviso de viaje coreano", "Korean Travel Warning", "Los campos de golf de Clark están vacíos.", "The golf courses at Clark are empty.")
    I("mdr_phix_bananas", "farmers", {"trade_opinion_factor": -0.07, "consumer_goods_factor": 0.01, "stability_factor": -0.01}, "Bananas en cuarentena", "Bananas in Quarantine", "Mil quinientos contenedores se pudren en Shenzhen por una cochinilla.", "Fifteen hundred containers are rotting in Shenzhen over a mealybug.")
    I("mdr_phix_blockade", "lack_of_fuel", {"army_org_factor": -0.02, "war_support_factor": 0.03, "trade_opinion_factor": -0.05}, "Cañones de agua", "Water Cannon", "Los víveres llegan mojados, o no llegan.", "The supplies arrive wet, or do not arrive.")
    I("mdr_phix_nickel", "strip_mining", {"productivity_growth_modifier": 0.007, "mdr_pollution_factor": 0.05}, "Níquel fundido en casa", "Nickel Smelted at Home", "La mitad de una batería sale de Caraga.", "Half a battery comes out of Caraga.")
    I("mdr_phix_no_aid", "cold_war", {"army_org_factor": -0.03, "experience_gain_army_factor": -0.05}, "Sin ayuda militar", "No Military Aid", "Los repuestos de los C-130 están «en revisión».", "The C-130 spares are «under review».")
    I("mdr_phix_sabah_deported", "migrant_crisis_europe", {"stability_factor": -0.02, "consumer_goods_factor": 0.02}, "Deportados de Sabah", "Deported from Sabah", "Carpas en el muelle de Zamboanga.", "Tents on the quay at Zamboanga.")
    m.write_events("mdr_filipinas_ramas_events")
    m.write_ideas("mdr_filipinas_ramas_ideas")
    m.write_loc("mdr_filipinas_ramas")
    m.check_sprites()
