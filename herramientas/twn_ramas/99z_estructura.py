# Structure of the Taiwan tree (runs last): forks, joins, shortcuts and dead ends. Helpers: herramientas/arbol_comun.py.
import re
import arbol_comun
arbol_comun.install(globals(), "twn", "TAI")

# ================================================================ repeated focuses and filler
drop("P45", "P40")   # lobbying law, also P40
drop("P46")          # open primaries
drop("X43", "X9")    # direct flights, also X9 and X10
drop("X14")          # medical agreement, same spirit as ECFA
drop("X42")          # Six Assurances, also D16
drop("D26", "D31")   # radars, also D31
drop("D32", "D27")   # Tien Kung, also M12
drop("D33")          # runways, also M30
drop("M41", "M11")   # Hsiung Feng III twice
drop("M42", "M24")   # reservists, also M24
drop("M28")          # one more air base
drop("R33", "R26")   # the remaining allies, also R26
drop("R35")          # Indonesia, Thailand and Malaysia, also R11
drop("R36", "D8")    # Travel Act, also D8
drop("C31")          # machine tools, also E25
drop("C40", "C12")   # advanced packaging twice
drop("E16")          # mass tourism, also X12
drop("E35")          # high-value economy, also E31
drop("E36")          # energy reserves, also S15
drop("S29")          # biomedicine, also C32
drop("S37")          # connected schools
drop("S38")          # social contract, also S30
drop("S43", "S14")   # offshore wind twice
drop("S44")          # health insurance, also S1
drop("I27", "I19")   # history curriculum twice

PRE_GOV = lambda flag_, green: f"has_country_flag = {flag_} " + (GREEN if green else "NOT = { " + GREEN + " }")

# ================================================================ P: politics. Every election opens two governments; what they do joins again before the next one
N("P0", None, "elections_01", [POL], [pp(23), stab(0.02)],
  "Las papeletas del 18 de marzo", "The 2000 Presidential Election", "Cincuenta y cinco años de Kuomintang caben en una urna de cartón. En las escuelas de Tainan la fila empieza antes de que abran la puerta.",
  "Fifty-five years of Kuomintang fit into a cardboard ballot box. At the schools of Tainan the queue starts before the door opens.", ai=90, cost=5)
for _i, _w, _t in [
    (0, "A", (("Chen Shui-bian en el palacio", "The Chen Shui-bian Presidency", "El hijo de un jornalero de Tainan entra al edificio que construyó el gobernador japonés y ocupó Chiang. Tiene el sillón; el Parlamento es de los otros.", "The son of a Tainan day labourer enters the building a Japanese governor built and Chiang occupied. He has the chair; parliament belongs to the others."),
              ("Cincuenta y cinco años y uno más", "The Kuomintang Stays in Power", "El Kuomintang conserva la presidencia. La maquinaria más rica del mundo libre respira y promete, otra vez, vender sus empresas.", "The Kuomintang keeps the presidency. The richest party machine in the free world breathes out and promises, once more, to sell its companies."))),
    (1, "A", (("Treinta mil votos de diferencia", "Chen Re-elected", "Chen repite por el 0,2%. La mitad del país festeja y la otra mitad acampa frente a su ventana.", "Chen wins again by 0.2%. Half the country celebrates and the other half camps outside his window."),
              ("Lien y Soong, por fin juntos", "The Lien-Soong Ticket Wins", "Los dos que se odiaban en 2000 besaron el suelo en campaña y ganaron. Falta que se hablen.", "The two men who hated each other in 2000 kissed the ground on the campaign trail and won. Now they only have to talk to each other."))),
    (2, "A", (("Ma sale a correr", "The Ma Ying-jeou Presidency", "Siete millones seiscientos mil votos y tres cuartas partes del Yuan. El alcalde de los pantaloncitos rojos gobierna sin tener que pedirle nada a nadie.", "Seven million six hundred thousand votes and three quarters of the Yuan. The mayor in the red running shorts governs without having to ask anybody for anything."),
              ("Un tercer mandato verde", "A Third DPP Term", "Contra las encuestas y la bolsa, el DPP sigue en el palacio. En Pekín cancelan una rueda de prensa que ya tenía sillas.", "Against the polls and the stock market, the DPP stays in the palace. In Beijing a press conference that already had its chairs out is cancelled."))),
    (3, "A", (("Otros cuatro años de Ma", "Ma Re-elected", "Gana con seis puntos y los empresarios vuelven de Shanghái a votar en vuelos llenos. A los cuatro meses sube la luz y su aprobación baja al 9%.", "He wins by six points while businessmen fly home from Shanghai to vote on full planes. Four months later electricity goes up and his approval falls to 9%."),
              ("Tsai llega antes de tiempo", "Tsai Wins in 2012", "La profesora de derecho comercial gana cuatro años antes de lo previsto por todos, ella incluida.", "The trade-law professor wins four years before anyone expected, herself included."))),
    (4, "A", (("La primera presidenta", "The Tsai Ing-wen Presidency", "Tsai Ing-wen tiene dos gatos, ningún apellido político y, por primera vez en la historia del partido, mayoría en el Yuan.", "Tsai Ing-wen has two cats, no political surname and, for the first time in the party's history, a majority in the Yuan."),
              ("El Kuomintang resiste", "The Kuomintang Holds On", "Cambió de candidato a tres meses de la elección y aun así ganó. Los estudiantes de 2014 no entienden qué pasó; los suegros, sí.", "It changed candidates three months before the vote and won anyway. The students of 2014 do not understand what happened; their parents-in-law do."))),
    (5, "A", (("Ocho millones de votos", "Tsai Re-elected", "Hong Kong ardió todo el otoño por televisión. Nadie en Taiwán había sacado nunca tantos votos.", "Hong Kong burned on television all autumn. Nobody in Taiwan had ever won so many votes."),
              ("Han Kuo-yu y la verdulería", "The Han Kuo-yu Presidency", "Un exgerente del mercado mayorista promete que «todos se harán ricos». Banderas de la República, sudor y canciones viejas llenan el bulevar Ketagalan.", "A former manager of the wholesale market promises that everyone will get rich. Republic flags, sweat and old songs fill Ketagalan Boulevard."))),
    (6, "A", (("Lai, el hijo del minero", "The Lai Ching-te Presidency", "Tercer mandato seguido del mismo partido: no había pasado nunca. Pero sin mayoría, y con un padre muerto en una mina de Wanli que le enseñó a no confiar en los techos.", "A third straight term for one party: it had never happened. But without a majority, and with a father killed in a Wanli mine who taught him not to trust ceilings."),
              ("Un policía en la presidencia", "The Hou Yu-ih Presidency", "Hou Yu-ih se hizo famoso en un tiroteo con secuestradores. Ahora negocia con gente que también tiene rehenes: el presupuesto.", "Hou Yu-ih made his name in a shoot-out with kidnappers. Now he negotiates with people who also hold a hostage: the budget."))),
]:
    _yr = (2000, 2004, 2008, 2012, 2016, 2020, 2024)[_i]
    _g = "A" if _yr not in (2008, 2012) else "B"          # which id is the DPP government
    for _side in "AB":
        _green = _side == _g
        # texts are listed winner first; ids ending in A are the historical winner
        _es, _en, _des, _den = _t[0 if _side == "A" else 1]
        R(f"P10{_i}{_side}", pre=("P0", "P7", "P9", "P15", "P63", "P24", "P44")[_i], avail=PRE_GOV(f"mdr_twn_evt_{_yr}", _green),
          es=_es, en=_en, des=_des, den=_den, icon="TAI_dpp" if _green else "TAI_kmt", ai=aim(70) if _side == "A" else ALT)

R("P2", pre="P100A", ai=40)
R("P3", pre="P100A", ai=45)
N("P47", "P100A", "Generic_Tear_Paper", [POL, DIP], [pp(-13), ws(0.05), party(P_TSU, 0.07), pop("CHI", -25), pop("USA", -15), fire(1, 30)],
  "Una asunción sin noes", "Leave Out the Five Noes", "En el discurso del 20 de mayo falta un párrafo. En Washington lo buscan en las tres traducciones; en Pekín cuentan los segundos del silencio.",
  "A paragraph is missing from the 20 May speech. In Washington they look for it in all three translations; in Beijing they time the silence.", ai=ALT, mutex=("P3",))
R("P5", pre="P2")
R("P6", pre="P2|P100B")
R("P7", pre="P5|P6", ai=40)
R("P40", pre="P6")
N("P51", "P101A|P101B", "goal_JAP_ballot_simulation", [POL, STA], [stab(0.05), pp(-19), party(P_KMT, 0.02)],
  "Contar otra vez trece millones de votos", "Recount the 2004 Vote", "Mayo de 2004: jueces y escribanos abren todas las urnas del país en diez días. La diferencia se achica en unos miles y no cambia nada, salvo que ahora nadie puede decir que no se contó.",
  "May 2004: judges and clerks open every ballot box in the country over ten days. The margin shrinks by a few thousand and nothing changes, except that now nobody can say it was not counted.", avail="date > 2004.5.9", ai=45, mutex=("P52",))
N("P52", "P101A|P101B", "Generic_Policeman", [POL], [pp(23), stab(-0.07), party(P_KMT, 0.05)],
  "Urnas selladas y vallas", "Refuse a Recount", "La ley no obliga a recontar y el gobierno se aferra a la ley. En el bulevar Ketagalan los abuelos llegan con banquito plegable.",
  "The law does not require a recount and the government clings to the law. On Ketagalan Boulevard the grandparents arrive with folding stools.", avail="date > 2004.3.27", ai=ALT, mutex=("P51",))
N("P53", "P51|P52", "goal_JAP_newspaper_nowar", [POL, INT], [pp(11), fire(2, 40)],
  "¿Quién disparó en la calle Jinhua?", "The Shooting of President Chen", "Dos balas caseras, un jeep descubierto y un hombre calvo de campera amarilla en un video. El sospechoso apareció ahogado en un estanque de peces y su familia quemó la nota.",
  "Two home-made bullets, an open jeep and a bald man in a yellow jacket on a video. The suspect turned up drowned in a fish pond and his family burned the note.", avail="date > 2005.3.7", ai=25)
R("P9", pre="P101A|P101B", ai=45)
N("P55", "P53", "Generic_Barricade", [POL], [stab(-0.05), pp(29), party(P_DPP, -0.05)],
  "Aguantar en el palacio", "Chen Refuses to Resign", "Septiembre de 2006. Un antiguo jefe del partido junta cien dólares por persona y una multitud de rojo. El presidente no sale al balcón: baja las persianas.",
  "September 2006. A former party chairman collects a hundred dollars a head and a crowd in red. The president does not come out on the balcony: he lowers the blinds.", avail="date > 2006.9.9 " + GREEN, ai=45, mutex=("P56",))
N("P56", "P53", "USA_Letter_of_Resignation", [POL, STA], [stab(0.07), pp(-37), party(P_DPP, 0.05), corr_down(), rmidea("mdr_twn_red_shirts"), flag("mdr_twn_chen_resigned"), fire(3, 20)],
  "Renunciar con la multitud en la calle", "Chen Resigns", "Diez de sus propios intelectuales se lo piden por carta. La vicepresidenta Annette Lu, que estuvo cinco años presa por un discurso de veinte minutos, manda a planchar un traje.",
  "Ten of his own intellectuals ask him to in a letter. Vice-President Annette Lu, who spent five years in prison for a twenty-minute speech, has a suit ironed.", avail="date > 2006.7.15 " + GREEN, ai=ALT, mutex=("P55",))
N("P58", "P55|P56", "alg_judge", [POL, COR], [corr_down(), stab(0.02), pp(-11), party(P_DPP, -0.04), fire(4, 2300)],
  "El recluso 2630", "Imprison Chen Shui-bian", "El expresidente entra esposado al centro de detención de Tucheng y levanta las manos para la foto. El dinero dio la vuelta por Singapur, las Caimán y un banco suizo.",
  "The former president enters the Tucheng detention centre in handcuffs and raises them for the photograph. The money went round by way of Singapore, the Caymans and a Swiss bank.", avail="date > 2008.11.11", ai=45, mutex=("P59",))
N("P59", "P55|P56", "Generic_Ripping_Papers", [POL, COR], [stab(-0.04), pp(-23), corr_up(), party(P_DPP, 0.04), fire(5, 500)],
  "Un indulto antes del juicio", "Pardon Chen Shui-bian", "Se firma un viernes a la noche y habla de reconciliación. Las cuentas de Suiza no se reconcilian con nada.",
  "It is signed on a Friday night and speaks of reconciliation. The Swiss accounts do not reconcile with anything.", avail="date > 2008.5.20", ai=ALT, mutex=("P58",))
R("P15", pre="P102A|P102B", ai=45)
R("P14", pre="P102A|P102B")
R("P16", pre="P14 & P15")
R("P17", pre="P58|P59")
R("P110K", pre="P102A", eff=[party(P_KMT, 0.02), pop("CHI", 15), pp(19)])
N("P61", "P103A|P103B", "HK_police_department", [POL, INT], [pp(23), stab(-0.05), party(P_KMT, -0.05), fire(6, 330)],
  "La madrugada del 24 de marzo", "Clear the Executive Yuan", "Los estudiantes toman también el Yuan Ejecutivo y la policía entra a las cuatro con cañones de agua. Hay ciento setenta heridos y un reloj roto en la sala de reuniones.",
  "The students take the Executive Yuan as well, and the police go in at four with water cannon. A hundred and seventy people are hurt and a clock is broken in the meeting room.", avail="date > 2014.3.23", ai=18, mutex=("P62",))
N("P62", "P103A|P103B", "algeria_protests", [POL, STA], [stab(0.04), pp(-17), party(P_DPP, 0.03), flag("mdr_twn_oversight_promise")],
  "Primero la ley, después el pacto", "Pass an Oversight Law First", "El presidente del Yuan entra al hemiciclo ocupado y promete no votar el pacto sin una ley de supervisión. Los estudiantes se van a los tres días; antes, barren.",
  "The Speaker walks into the occupied chamber and promises no vote on the pact without an oversight law. The students leave three days later; first they sweep the floor.", avail="date > 2014.4.6", ai=45, mutex=("P61",))
N("P63", "P61|P62", "free_internet", [POL], [party(P_TSU, 0.07), pp(13)],
  "Los que salieron del Yuan", "Heirs of the Sunflower Movement", "Un cantante de metal, un abogado de mártires y una hermana de recluta fundan el Partido Nuevo Poder. Pagan el alquiler con conciertos.",
  "A heavy-metal singer, a martyrs' lawyer and a conscript's sister found the New Power Party. They pay the rent with concerts.", avail="date > 2015.1.25", ai=45)
R("P23", pre="P104A")
R("P43", pre="P104A|P104B", des="Hung Hsiu-chu, Wu Den-yih, Johnny Chiang, Eric Chu: cuatro presidentes en cinco años para un partido que antes cambiaba uno por generación.",
  den="Hung Hsiu-chu, Wu Den-yih, Johnny Chiang, Eric Chu: four chairmen in five years for a party that used to change one per generation.")
R("P24", pre="P104A|P104B", ai=45)
R("P37", pre="P104A|P104B", avail="date > 2017.12.12")
R("P26", pre="P24 & P37")
R("P41", pre="P37", avail="date > 2022.11.26", eff=[stab(-0.01), pp(19), party(P_PFP, 0.03)], es="Votar a los 18, casi", en="The Voting Age Referendum",
  des="Todos los partidos lo apoyan en público. Hacen falta nueve millones seiscientos mil síes para cambiar la Constitución y llegan cinco millones y medio.",
  den="Every party backs it in public. Changing the constitution takes nine million six hundred thousand yes votes; five and a half million turn up.")
R("P38", pre="P37")
R("P110D", pre="P37", eff=[tidea("mdr_twn_digital_democracy", 3650), party(P_DPP, 0.02), pp(19)])
N("P64", "P105A|P105B", "blue_white_coalit", [POL], [stab(-0.03), pp(17), party(P_KMT, -0.03), party(P_PFP, 0.03)],
  "Cinco hombres y un margen de error", "The Opposition Alliance Collapses", "Noviembre de 2023, salón del hotel Grand Hyatt, transmisión en vivo. La fórmula azul y blanca se rompe porque uno cree que el margen de error es 3 y otro que es 1,5.",
  "November 2023, a room at the Grand Hyatt, broadcast live. The blue and white ticket falls apart because one thinks the margin of error is 3 and another thinks it is 1.5.", avail="date > 2023.11.23", ai=45, mutex=("P65",))
N("P65", "P105A|P105B", "blue_white_coalit", [POL], [stab(0.05), pp(-19), party(P_KMT, 0.07), party(P_PFP, 0.05), fire(7, 200)],
  "Una sola boleta azul y blanca", "A Joint Opposition Ticket", "A las tres de la mañana alguien propone tirar una moneda y resulta que funciona. Hou va primero y Ko segundo; se reparten los ministerios en una servilleta.",
  "At three in the morning somebody suggests tossing a coin, and it turns out to work. Hou goes first and Ko second; they divide the ministries on a napkin.", avail="date > 2023.11.15", ai=ALT, mutex=("P64",))
R("P44", pre="P64|P65", icon="election3", es="Tres candidatos para una isla", en="The 2024 Presidential Election", eff=[pp(19), party(P_DPP, 0.02)],
  des="Lai, Hou y Ko debaten vivienda, techos sin permiso y qué hacer si pasa lo que nadie nombra. Es la primera elección del mundo en 2024.",
  den="Lai, Hou and Ko debate housing, unlicensed roofs and what to do if the thing nobody names should happen. It is the world's first election of 2024.", avail="date > 2023.11.24", ai=45)
R("P42", pre="P106A|P106B")
N("P66", "P42", "goal_JAP_ballot_simulation", [POL, STA], [stab(-0.04), pp(-23), party(P_KMT, 0.04)],
  "Revocar a treinta y uno", "The 2025 Recall Campaign", "Voluntarias con impermeable juntan un millón de firmas para echar a los diputados del Kuomintang. En julio y agosto de 2025 votan treinta y un distritos, y no cae ninguno.",
  "Volunteers in raincoats collect a million signatures to throw out Kuomintang legislators. In July and August 2025 thirty-one districts vote, and not one seat falls.", avail="date > 2025.7.26", ai=45, mutex=("P67",))
N("P67", "P42", "Compromise_military_iran", [POL, STA], [stab(0.07), pp(-31), party(P_DPP, -0.03), party(P_KMT, 0.02), idea("mdr_twn_three_colours")],
  "La mesa de los tres colores", "A Three-Party Agreement", "Verde, azul y blanco cenan los jueves en un sótano del Yuan. El presupuesto de defensa sale antes que el postre.",
  "Green, blue and white dine on Thursdays in a basement of the Yuan. The defence budget comes out before the dessert.", avail="date > 2025.2.1", ai=ALT, mutex=("P66",))
idea_def("mdr_twn_three_colours", "national_unity", {"stability_factor": 0.04, "political_power_gain": 0.05, "army_org_factor": 0.02},
         "Los jueves de tres colores", "Three-Party Agreement", "Un gobierno en minoría que aprendió a cenar con la oposición.", "A minority government that learned to dine with the opposition.")
R("P32", pre="P9")
N("P69", "P34B", "Focus_Parliament_Constitution", [POL, MLAW], [stab(-0.11), pp(53), ws(0.07), flag("mdr_twn_temporary_provisions"), party(P_DPP, -0.05), fire(8, 540)],
  "Disposiciones temporales, segunda parte", "Restore the Temporary Provisions", "Las primeras se dictaron en 1948 por dos años y duraron cuarenta y tres. Ahora también hay una guerra, también son temporales y también las firma alguien que no quiere irse.",
  "The first ones were passed in 1948 for two years and lasted forty-three. Now there is a war too, they are temporary too, and they are signed by someone who does not want to leave either.", avail="has_war = yes", ai=ALT)
R("P39", pre="P36 & P38")

# ================================================================ X: the Strait
R("X2", pre="X1", ai=35)
N("X45", "X1", "Generic_Secret_Meeting", [DIP, POL], [pop("CHI", 25), pp(-17), party(P_TSU, -0.05), party(P_KMT, 0.02), flag("mdr_twn_integration")],
  "La teoría de la integración", "The Integration Theory", "En el mensaje de Año Nuevo de 2001 Chen habló de una «integración política» gradual y nadie en Pekín contestó el teléfono. Esta vez se insiste por escrito.",
  "In his New Year message of 2001 Chen spoke of a gradual «political integration» and nobody in Beijing picked up the phone. This time it is repeated in writing.", avail="date > 2001.1.1", ai=ALT, mutex=("X2",))
R("X4", pre="X2|X45", ai=45)
R("X5", ai=40)
N("X46", "X4", "Generic_Pawns", [DIP, POL], [pp(19), pop("USA", 15), party(P_TSU, -0.05), stab(0.02)],
  "Un consejo de treinta dólares al año", "Suspend the Unification Council", "El Consejo de Unificación tiene un presupuesto de mil dólares taiwaneses y no se reúne desde 1999. Dejarlo dormir irrita a los propios y tranquiliza a todos los demás.",
  "The Unification Council has a budget of a thousand Taiwan dollars and has not met since 1999. Letting it sleep annoys one's own side and reassures everyone else.", avail="date > 2006.1.29", ai=ALT, mutex=("X6",))
R("X6", ai=40)
R("X7", pre="X5|X6|X46", ai=40)
N("X47", "X7", "refuse_treaty2", [DIP, POL], [ws(0.03), pop("CHI", -25), party(P_DPP, 0.04), stab(-0.02)],
  "En 1992 no se acordó nada", "Reject the 1992 Consensus", "El inventor del término reconoció en 2006 que lo había inventado en 2000. Taiwán publica las actas de Hong Kong enteras, incluidas las páginas donde discuten el almuerzo.",
  "The man who coined the term admitted in 2006 that he had made it up in 2000. Taiwan publishes the Hong Kong minutes in full, including the pages where they argue over lunch.", avail="date > 2008.5.20", ai=ALT, mutex=("X8",))
R("X8", ai=45)
R("X9", ai=45)
R("X13", pre="X9", es="Bandidos, bancos y normas", en="Judicial and Financial Agreements",
  des="El acuerdo de 2009 permite traer de vuelta a los estafadores y prófugos que vivían tranquilos en Fujian. En diez años, Pekín devuelve a cuatrocientos ochenta y seis.",
  den="The 2009 agreement lets Taiwan bring home the swindlers and fugitives who lived quietly in Fujian. In ten years Beijing hands back four hundred and eighty-six.")
R("X10", pre="X9", ai=45)
R("X11", pre="X10 & X13", ai=45)
N("X48", "X10 & X13", "goal_JAP_ballot_simulation", [POL, DIP], [pp(-19), stab(0.03), pop("CHI", -15), party(P_TSU, 0.03), fire(9, 90)],
  "El ECFA, a las urnas", "An ECFA Referendum", "Un anciano de noventa y un años ayunó frente al palacio pidiendo este referendo. El comité rechazó tres veces la pregunta; ahora la escribe él.",
  "A ninety-one-year-old man fasted outside the palace asking for this referendum. The committee rejected the question three times; now he writes it himself.", avail="date > 2010.6.1", ai=ALT, mutex=("X11",))
R("X44", pre="X12")
R("X15", pre="X11|X48")
R("X28", pre="X15", ai=45, mutex=("X49",))
N("X49", "X15", "focus_generic_financial_agreement", [ECO, DIP], [growth(), money(0.11), stab(-0.07), pop("CHI", 25), party(P_KMT, -0.05), fire(10, 380)],
  "Ratificado en treinta segundos", "Force the Services Agreement Through", "El presidente de la comisión lo dio por aprobado en medio minuto, con un micrófono portátil y desde el baño. Por una vez, vale.",
  "The committee chairman declared it passed in half a minute, with a portable microphone and from the lavatory. For once, it counts.", avail="date > 2014.3.17", ai=ALT)
R("X16", pre="X28|X49")
R("X17", mutex=("X50",))
N("X50", "X16", "accept_treaty", [DIP, POL], [pop("CHI", 50), pop("USA", -15), party(P_KMT, -0.07), stab(-0.05), flag("mdr_twn_joint_statement"), fire(11, 60)],
  "Un comunicado con dos firmas", "A Joint Communiqué with Beijing", "En Singapur se saludaron ochenta segundos y pagaron la cena a medias. Aquí además firman un papel, y el papel dice «una China» sin decir cuál.",
  "In Singapore they shook hands for eighty seconds and split the dinner bill. Here they also sign a paper, and the paper says «one China» without saying which.", avail="date > 2015.11.7", ai=ALT)
R("X18", pre="X28|X49|X47", ai=45)
N("X51", "X28|X49|X47", "Generic_Conservatism", [DIP, POL], [pop("CHI", 25), money(0.07), party(P_DPP, -0.07), party(P_TSU, 0.05), stab(-0.03)],
  "Decir las dos palabras", "Accept the 1992 Consensus", "Pekín llamó a la fórmula de Tsai «un examen incompleto». Completarlo cuesta media base del partido y mantiene abierta la línea telefónica.",
  "Beijing called Tsai's formula «an unfinished exam paper». Finishing it costs half the party's base and keeps the phone line open.", avail="date > 2016.5.20", ai=ALT, mutex=("X18",))
R("X20", pre="X19|X51", ai=45)
R("X26", pre="X20")
N("X53", "X20", "refugees", [DIP, STA], [man(17000), pp(-23), stab(-0.02), pop("CHI", -25), pop("ENG", 15), idea("mdr_twn_asylum"), fire(12, 60)],
  "Una ley de asilo", "An Asylum Law", "Taiwán nunca tuvo una: si la aprueba, tiene que decidir si un hongkonés es extranjero. En el barrio de Gongguan ya abrieron tres cafés de Mong Kok.",
  "Taiwan never had one: to pass it, it must decide whether a Hongkonger is a foreigner. In Gongguan three Mong Kok cafés have already opened.", avail="date > 2019.12.1", ai=ALT, mutex=("X26",))
idea_def("mdr_twn_asylum", "arab_workers_union", {"stability_factor": 0.01, "research_speed_factor": 0.02, "productivity_growth_modifier": 0.003},
         "Los que llegaron de Hong Kong", "Hong Kong Refugees", "Periodistas, médicos y dueños de café con una valija y un juicio pendiente.", "Journalists, doctors and café owners with one suitcase and a trial pending.")
R("X22", ai=45)
N("X54", "X22", "bombers", [MIL, DIP], [ws(0.07), aexp(15), pop("CHI", -25), fire(13, 75)],
  "El primer disparo es nuestro", "Authorise Firing First", "Las reglas de enfrentamiento decían esperar. Las nuevas dicen que un avión sobre las doce millas ya disparó.",
  "The rules of engagement said wait. The new ones say that an aircraft inside twelve miles has already fired.", avail="date > 2022.10.5", ai=ALT, mutex=("X27",))
R("X23", pre="X22", ai=45, mutex=("X55",))
N("X55", "X22", "Generic_Enough", [DIP], [pop("USA", -25), pop("CHI", 15), stab(-0.02), pp(17), party(P_DPP, -0.03)],
  "Pedirle que no aterrice", "Turn Down the Pelosi Visit", "El vuelo SPAR19 ya rodea Filipinas para no cruzar el mar de la China Meridional. Una llamada discreta a Kuala Lumpur le ahorra a Taipéi una noche histórica y once misiles.",
  "Flight SPAR19 is already skirting the Philippines to avoid the South China Sea. A discreet call to Kuala Lumpur spares Taipei a historic night and eleven missiles.", avail="date > 2022.8.1", ai=ALT)
R("X24", pre="X23|X55")
N("X56", "X24", "blockadeeconomy", [MIL, ECO], [nexp(10), pp(11), fire(14, 120)],
  "El juego de la cuarentena", "A Chinese Quarantine", "Nadie dispara. La guardia costera china pide papeles a los cargueros, «por motivos sanitarios», y las aseguradoras hacen el resto. Los oficiales lo juegan con fichas de mahjong.",
  "Nobody fires. The Chinese coast guard asks freighters for their papers, «on health grounds», and the insurers do the rest. The officers play it out with mahjong tiles.", avail="date > 2024.5.23", ai=25)
N("X57", "X56", "Irish_Naval_Service_2", [MIL, NAV], [nexp(20), ws(0.03), idea("mdr_twn_convoys"), money(-0.05)],
  "Escoltar los metaneros", "Escort the Gas Carriers", "Cada barco de Catar pasa a tener una fragata adelante. En Yung-An el práctico del puerto recibe un casco y un aumento.",
  "Every ship from Qatar now gets a frigate ahead of it. At Yung-An the harbour pilot is given a helmet and a pay rise.", ai=25, mutex=("X58",))
idea_def("mdr_twn_convoys", "CHI_republic_of_china_navy", {"convoy_escort_efficiency": 0.11, "navy_max_range_factor": 0.03, "consumer_goods_factor": 0.01},
         "Convoyes del gas", "The Gas Convoys", "Once días de reserva y una marina que lleva la cuenta.", "Eleven days of reserves and a navy that keeps count.")
N("X58", "X56", "DEN_maersk_ship", [DIP, ECO], [growth(), stab(-0.05), pop("CHI", 25), pop("USA", -15), ws(-0.05)],
  "Mostrar los papeles", "Submit to Chinese Inspections", "Un sello más, una demora de seis horas. La soberanía se pierde como el pelo: nadie recuerda qué día empezó.",
  "One more stamp, a six-hour delay. Sovereignty is lost like hair: nobody remembers the day it started.", ai=ALT)
R("X25", pre="X24")
R("X41", pre="X24", avail="date > 2024.5.20", es="Dos partes que no se subordinan", en="The Two Countries Doctrine")
R("X39", pre="X20", avail="date > 2023.3.27")
R("X30", pre="X1", ai=45)
R("X31A", ai=60)
R("X34B", pre="X32B|X33B", add=[fire(15, 25)])
R("X36B", add=[fire(16, 3, "CHI"), fire(17, 5, "USA")])
R("X37B", add=[fire(18, 12, "JAP")])
R("X34C", add=[fire(19, 30)])
R("X35C", pre="X34C")
N("X36C", "X35C", "HKG_national_security_law", [POL, DIP], [party(P_KMT, -0.09), stab(-0.13), pp(-53), note("sar", "Taiwán pasa a ser una región administrativa especial de China: deja de tener política exterior propia. No tiene vuelta atrás.", "Taiwan becomes a special administrative region of China: it no longer has a foreign policy of its own. There is no way back.",
      "if = { limit = { country_exists = CHI NOT = { is_subject = yes } NOT = { has_war_with = CHI } } CHI = { set_autonomy = { target = TAI autonomous_state = autonomy_special_administrative_region_TAI } } }")],
  "Gobernar como Hong Kong", "Governed Like Hong Kong", "Cincuenta años sin cambios, dice el papel. Un librero que ya escuchó esa frase en Causeway Bay baja la persiana de su local de Zhongshan y no deja dirección.",
  "Fifty years without change, says the paper. A bookseller who has heard that sentence before, in Causeway Bay, pulls down the shutter of his shop in Zhongshan and leaves no address.", avail="country_exists = CHI NOT = { has_war_with = CHI }", ai=ALT, mutex=("X37C",))
N("X37C", "X35C", "focus_generic_league_of_nations", [POL, DIP], [stab(0.05), pp(-37), pop("CHI", 25), idea("mdr_twn_confederation"), fire(20, 20, "CHI")],
  "Una confederación de dos", "A Confederation of Two", "Dos gobiernos, dos ejércitos, un equipo olímpico y un solo tomo de historia que nadie termina de redactar. Pekín pide tiempo para pensarlo.",
  "Two governments, two armies, one Olympic team and a single history book that nobody finishes writing. Beijing asks for time to think about it.", avail="country_exists = CHI NOT = { has_war_with = CHI }", ai=ALT)
idea_def("mdr_twn_confederation", "CHI_the_republic_restored", {"trade_opinion_factor": 0.09, "stability_factor": -0.03, "political_power_gain": 0.05, "war_support_factor": -0.07},
         "Confederación del Estrecho", "Strait Confederation", "Dos Estados que comparten himno en los Juegos Olímpicos y nada más.", "Two states that share an anthem at the Olympics and nothing else.")

# ================================================================ D: arms and the islands
N("D0", None, "american_partnerships", [DIP, MIL], [exp(5), pop("USA", 15)],
  "Una ley y seis garantías", "Taiwan Relations Act and Six Assurances", "Estados Unidos no reconoce a Taiwán, pero una ley de 1979 lo obliga a venderle armas defensivas. Nadie define «defensivas»; de eso viven cuatro oficinas en Arlington.",
  "The United States does not recognise Taiwan, but a law of 1979 obliges it to sell it defensive arms. Nobody defines «defensive»; four offices in Arlington live off that.", ai=60)
R("D1", pre="D0", ai=50)
R("D20", pre="D0")
R("D40", pre="D0")
N("D45", "D0", "ENG_type31_frigate", [MIL, COR], [corr_down(), nexp(5), pp(-13), pop("FRA", -15), fire(21, 3000)],
  "El capitán Yin y las fragatas", "The Lafayette Frigate Scandal", "En diciembre de 1993 apareció flotando frente a Yilan el oficial que revisaba la compra de seis La Fayette. Las comisiones fueron de cientos de millones. Se abre el sumario y se demanda en París.",
  "In December 1993 the officer checking the purchase of six La Fayettes was found floating off Yilan. The commissions ran to hundreds of millions. The case is opened and a suit is filed in Paris.", avail="date > 2001.8.1", ai=30, mutex=("D46",))
N("D46", "D0", "Generic_Ripping_Papers", [MIL, DIP], [pop("FRA", 25), corr_up(), tech("CAT_surface_ships", 0.17), stab(-0.02)],
  "Secreto de defensa", "Keep the Frigate Files Secret", "Francia selló los nombres en tres ocasiones y ofrece repuestos a buen precio. La viuda del capitán sigue yendo a cada audiencia.",
  "France sealed the names three times and offers spare parts at a good price. The captain's widow still goes to every hearing.", avail="date > 2001.8.1", ai=ALT)
R("D2", ai=ALT, mutex=("D43",))
N("D43", "D1", "Generic_Barricade", [POL, EXP], [money(0.07), pp(-17), pop("USA", -15), stab(-0.02), fire(22, 900)],
  "Cincuenta y seis veces no", "Block the Special Budget", "La comisión del Yuan rechaza el presupuesto especial de armas cincuenta y seis veces. Un diputado explica en televisión cuántas viandas escolares caben en un submarino.",
  "The Yuan committee blocks the special arms budget fifty-six times. A legislator explains on television how many school lunches fit into a submarine.", avail="date > 2004.12.1", ai=45)
R("D4", pre="D2|D43")
N("D47", "D5", "F16_2", [MIL, AIR], [pop("USA", -15), pp(-23), ws(0.03), fire(23, 10, "USA")],
  "Los C/D o nada", "Insist on New F-16s", "Taiwán pide sesenta y seis F-16 nuevos desde 2006 y le devuelven la carta sin abrir, porque abrirla obligaría a contestar. Esta vez se entrega en mano.",
  "Taiwan has asked for sixty-six new F-16s since 2006 and the letter comes back unopened, because opening it would mean answering. This time it is delivered by hand.", avail="date > 2011.4.1", ai=ALT, mutex=("D6",))
R("D7", pre="D6|D47")
R("D14", pre="D11 & D12")
R("D13", pre="D12")
R("D29", pre="D14", mutex=("D48",))
N("D48", "D14", "focus_generic_arms_trade", [MIL, DIP], [money(-0.09), exp(15), pop("KOR", 15), "add_equipment_to_stockpile = { type = infantry_weapons_type amount = 3700 producer = TAI }", idea("mdr_twn_no_flag_guns"), corr_up()],
  "Cañones sin bandera", "Buy Arms on the Grey Market", "Veinte mil millones de dólares en armas pagadas y sin entregar. Un señor de Seúl y otro de Estambul conocen a gente que conoce a gente, y ninguno firma.",
  "Twenty billion dollars of arms paid for and undelivered. A gentleman in Seoul and another in Istanbul know people who know people, and neither signs anything.", avail="date > 2023.6.1", ai=ALT)
idea_def("mdr_twn_no_flag_guns", "cold_war", {"production_factory_max_efficiency_factor": 0.02, "army_attack_factor": 0.03, "corruption_cost_factor": 0.05},
         "Proveedores sin nombre", "Grey-Market Arms", "Los contenedores dicen «maquinaria agrícola».", "The containers say «agricultural machinery».")
R("D15", pre="D29|D48", mutex=("D49",))
N("D49", "D29|D48", "generic_banks", [MIL, EXP], [idea("mdr_twn_defense_5pct"), pop("USA", 25), ws(0.05), money(-0.17), stab(-0.02)],
  "El cinco por ciento antes de 2030", "Five Per Cent before 2030", "Más que casi toda la OTAN y menos que el diez que alguien pide en campaña. En Taipéi hay ministros que hacen la cuenta en guarderías.",
  "More than almost all of NATO and less than the ten somebody asks for on the campaign trail. In Taipei there are ministers who work it out in nurseries.", avail="date > 2025.8.22", ai=12)
idea_def("mdr_twn_defense_5pct", "defense_industry", {"production_speed_arms_factory_factor": 0.09, "army_org_factor": 0.04, "consumer_goods_factor": 0.04, "military_industrial_organization_research_bonus": 0.05},
         "Cinco por ciento del PIB", "Defence at 5% of GDP", "Una economía de semiconductores con presupuesto de trinchera.", "A semiconductor economy with a trench budget.")
R("D17", ai=ALT, mutex=("D50",), add=[fire(24, 4, "CHI")])
N("D50", "D16", "nuclear_science", [MIL, RES], [flag("mdr_twn_nuclear_restart_secret"), pp(-41), money(-0.17), stab(-0.03), fire(25, 400)],
  "Reabrir el edificio de Taoyuan", "Restart the Nuclear Weapons Programme", "En enero de 1988 el subdirector del instituto se fue a Estados Unidos con los planos, y a la semana llegaron unos señores a llenar el reactor de cemento. El plano se puede volver a dibujar.",
  "In January 1988 the institute's deputy director left for the United States with the plans, and within a week some gentlemen arrived to fill the reactor with concrete. A plan can be drawn again.", avail="OR = { has_war = yes date > 2016.11.9 }", ai=ALT)
N("D51", "D50", "army_nuclear_boom", [MIL, DIP], [idea("mdr_twn_threshold"), ws(0.09), stab(-0.05), pop("USA", -50), pop("JAP", -25), pop("CHI", -50), fire(26, 6, "USA"), fire(27, 9, "CHI")],
  "A un destornillador de distancia", "Reach the Nuclear Threshold", "No se prueba ni se anuncia. Alguien deja que un satélite comercial fotografíe un camión, y el camión hace lo que tiene que hacer: existir.",
  "Nothing is tested and nothing is announced. Somebody lets a commercial satellite photograph a lorry, and the lorry does what it has to do: exist.", ai=ALT, cost=20)
idea_def("mdr_twn_threshold", "cold_war", {"war_support_factor": 0.09, "stability_factor": -0.04, "trade_opinion_factor": -0.11, "army_defence_factor": 0.05},
         "Estado en el umbral", "Threshold State", "Nadie sabe si la tiene. Es la idea.", "Nobody knows whether it has one. That is the idea.")
R("D21", mutex=("D52",), ai=40)
N("D52", "D20", "TAI_soldier", [MIL], [man(-9000), exp(15), ws(0.05), pop("CHI", -15), "1158 = { add_building_construction = { type = bunker level = 2 instant_build = yes } }"],
  "Volver a llenar los túneles", "Garrison Kinmen in Strength", "Kinmen llegó a tener cien mil soldados y cobraba en licor de sorgo. Los túneles de Zhaishan vuelven a oler a gasoil y a sopa.",
  "Kinmen once had a hundred thousand soldiers and was paid in sorghum liquor. The Zhaishan tunnels smell of diesel and soup again.", avail="date > 2002.1.1", ai=ALT)
R("D25", pre="D21|D52")
R("D22", mutex=("D53",))
N("D53", "D20", "CHI_south_chinese_sea", [DIP, MIL], [pop("USA", 25), pop("CHI", -25), pop("PHI", -15), pop("VIE", -15), pp(17), money(0.05)],
  "Taiping, puerto de socorro", "Open Taiping Island to Allies", "La isla más grande de las Spratly tiene pozo de agua dulce, un hospital de diez camas y un templo a Guanyin. Se ofrece el muelle a cualquier marina que lo necesite, y todos entienden a cuál.",
  "The largest of the Spratlys has a freshwater well, a ten-bed hospital and a temple to Guanyin. The pier is offered to any navy that may need it, and everybody understands which one.", avail="date > 2016.7.12", ai=ALT)
R("D24", pre="D23", mutex=("D54",))
N("D54", "D23", "CZE_pavel_soldier", [DIP, STA], [pop("CHI", 25), pop("USA", -15), stab(-0.02), growth(), "1158 = { remove_building = { type = bunker level = 1 } }"],
  "Un puente a Xiamen", "The Kinmen-Xiamen Bridge", "Ocho concejales de Kinmen quieren retirar las tropas y cruzar en colectivo a cenar. Los cuchillos de la isla se siguen forjando con obuses chinos de 1958.",
  "Eight Kinmen councillors want the troops out and a bus across for dinner. The island's knives are still forged from Chinese shells of 1958.", avail="date > 2023.2.1", ai=ALT)
R("D31", pre="D25 & D4", eff=[build(HUA, "radar_station"), build(PEN, "radar_station"), exp(10), pp(11)])
N("D55", "D40", "book2", [POL, STA], [stab(0.03), pp(19), party(P_KMT, -0.02), rmidea("mdr_twn_guoguang")],
  "Abrir el archivo de Guoguang", "Declassify the Guoguang Plan", "Hay veintiséis planes de invasión que ningún soldado llegó a leer. El puesto de mando secreto de Cihu pasa a vender entradas y postales.",
  "There are twenty-six invasion plans that no soldier ever read. The secret command post at Cihu starts selling tickets and postcards.", avail="date > 2009.4.1", ai=ALT, mutex=("D41",))

# Retaking the mainland: a real war behind a window, and the victory branch (effect: common/scripted_effects/mdr_taiwan.txt).
WAR_AI = aim(3, HB, (0, "NOT = { mdr_twn_path_allows_war = yes }"))
R("D40", ai=WAR_AI)
R("D41", ai=WAR_AI, pre="D40|D65")
R("D42", ai=WAR_AI, cost=5,
  avail="date > 2002.1.1 country_exists = CHI is_subject = no NOT = { has_war_with = CHI } "
        + tt("not_retaken", "NOT = { has_global_flag = mdr_twn_retake_done }", "Todavía no se intentó la reconquista.", "The reconquest has not been attempted yet.") + " "
        + tt("window", "mdr_twn_window = yes",
             "China está en problemas: guerra, guerra civil, recesión, depresión, riesgo de quiebra, estabilidad menor a 42% o agitación provocada (decisión «Agitar el continente»).",
             "China is in trouble: war, civil war, recession, depression, looming bankruptcy, stability below 42% or unrest we stirred up (decision «Stir Up the Mainland»)."),
  eff=[note("retake", "Declaramos la guerra a China. La guarnición de §YFujian§! se pasa a nuestro bando (4 divisiones; 8 si China ya estaba en guerra), tenemos la ofensiva «Gloria Nacional» y el ejército chino se desordena por año y medio. Si China capitula, todo su territorio es nuestro.",
            "We declare war on China. The garrison of §YFujian§! comes over to us (4 divisions; 8 if China was already at war), we get the «National Glory» offensive and the Chinese army is in disarray for a year and a half. If China capitulates, all its territory is ours.",
            "mdr_twn_retake_mainland = yes")],
  des="Se cruza el Estrecho solo cuando Pekín no puede mirar. Declara la guerra: el sueño de 1949 ya no es un lema.",
  den="We cross the Strait only when Beijing cannot watch. It declares war: the dream of 1949 is no longer a slogan.")
idea_def("mdr_twn_glory", "war_support_boost", {"army_attack_factor": 0.23, "army_defence_factor": 0.19, "army_org_factor": 0.09, "amphibious_invasion": 0.33, "naval_invasion_prep_speed": 0.27, "conscription_factor": 0.11},
         "Gloria Nacional", "National Glory", "Guoguang, el nombre del plan de 1961, pintado en los cascos. Esta vez los barcos salen.", "Guoguang, the name of the 1961 plan, painted on the helmets. This time the ships sail.")
idea_def("mdr_twn_chi_broken", "generic_diplomatic_pressure", {"army_attack_factor": -0.21, "army_defence_factor": -0.23, "army_org_factor": -0.13, "air_attack_factor": -0.11, "navy_org_factor": -0.11, "surrender_limit": -0.17},
         "Órdenes que no llegan", "Orders That Never Arrive", "La cadena de mando duda de cada firma y varias guarniciones esperan a ver quién gana.", "The chain of command doubts every signature and several garrisons wait to see who wins.")
idea_def("mdr_twn_chi_collapse", "depression", {"army_defence_factor": -0.13, "surrender_limit": -0.09, "industrial_capacity_factory": -0.13},
         "Dos frentes y ninguno", "Two Fronts and Neither", "El país ya estaba partido antes de que apareciera la flota.", "The country was already split before the fleet appeared.")
N("D60", "D42", "nanjing_airport", [POL, DIP], ["set_cosmetic_tag = MDR_TWN_ROC", "if = { limit = { owns_state = 536 } set_capital = { state = 536 } }", stab(0.11), ws(0.07), pp(150), rmidea("mdr_twn_guoguang")],
  "La bandera sobre Nanjing", "Retake Nanjing", "La capital de la Constitución vuelve a serlo. Volvemos a llamarnos República de China en todo el mapa, sin asteriscos.",
  "The capital of the Constitution is the capital again. We are the Republic of China across the whole map, with no asterisks.",
  avail="owns_state = 536 controls_state = 536 owns_state = 547 is_subject = no NOT = { has_war_with = CHI }", ai=60, cost=5)
N("D61", "D60", "Focus_Parliament_Constitution", [POL, STA], [idea("mdr_twn_one_constitution"), party(P_KMT, 0.05), pp(75)],
  "Una Constitución para todos", "One Constitution for All", "La de 1946 sale de la vitrina. Hay que explicar a mil trescientos millones de personas que van a votar, y que se puede elegir mal.",
  "The one of 1946 comes out of its display case. Thirteen hundred million people have to be told that they will vote, and that they may choose badly.", ai=40,
  avail=tt("voting", "NOT = { has_country_flag = mdr_twn_one_party }", "No gobierna un partido único.", "There is no single-party rule."))
N("D62", "D60", "focus_generic_stockpile_currency", [ECO, STA], [idea("mdr_twn_one_dollar"), growth(), corr_down()],
  "Del renminbi al dólar nuevo", "Replace the Renminbi", "Se canjea a la vista, con un límite por persona y colas de tres cuadras. Los bancos del Estado cambian de dueño y de contadores.",
  "It is exchanged over the counter, with a limit per person and queues three blocks long. The state banks change owner and accountants.", ai=40)
N("D63", "D62", "Generic_Public_Works", [ECO, IND], [build(536, "infrastructure", 2), build(547, "infrastructure", 2), build(537, "infrastructure", 2), build(540, "industrial_complex", 3), stab(0.07), man(137000)],
  "Reconstruir el continente", "Rebuild the Mainland", "Puentes, escuelas y un ejército que se desmoviliza por provincias. Los ingenieros de Hsinchu descubren lo que es una distancia.",
  "Bridges, schools and an army demobilised province by province. The engineers from Hsinchu find out what a distance is.", ai=40)
idea_def("mdr_twn_one_constitution", "CHI_the_republic_restored", {"political_power_gain": 0.13, "stability_factor": 0.09},
         "Constitución restaurada", "Constitution Restored", "Cinco poderes, como quería Sun Yat-sen, y alguien tiene que llenar los cinco.", "Five powers, as Sun Yat-sen wanted, and somebody has to staff all five.")
idea_def("mdr_twn_one_dollar", "economy_housing", {"consumer_goods_factor": -0.03, "production_speed_buildings_factor": 0.11, "stability_factor": 0.02},
         "Una sola moneda", "A Single Currency", "Los billetes con Mao se guardan de recuerdo, por las dudas.", "The notes with Mao are kept as souvenirs, just in case.")

# ================================================================ K: back to the old regime (undoing the democratisation of 2000)
OLD_AI = aim(2, HB, (0, "has_game_rule = { rule = mdr_rule_path_twn option = historical }"))
CRISIS_NOW = tt("old_crisis", "OR = { has_completed_focus = mdr_twn_P69 has_war = yes has_stability < 0.43 has_idea = recession has_idea = depression has_active_mission = bankruptcy_incoming_collapse }",
                "Hay una crisis: guerra, estabilidad menor a 43%, recesión, depresión, riesgo de quiebra o las disposiciones temporales ya firmadas.",
                "There is a crisis: war, stability below 43%, recession, depression, looming bankruptcy or the temporary provisions already signed.")
MARTIAL = ("set_temp_variable = { mdr_media_target = 4 } mdr_media_set_level = yes set_temp_variable = { mdr_civil_target = 4 } mdr_assembly_set = yes "
           "set_temp_variable = { mdr_civil_target = 3 } mdr_surveillance_set = yes")
N("K1", None, "Generic_Barricade", [POL, STA], [stab(-0.09), pp(75), idea("mdr_twn_martial_law"), flag("mdr_twn_martial"), pop("USA", -25), fire(64, 14),
    note("martial", "Vuelve la ley marcial: prensa censurada, reuniones prohibidas y vigilancia masiva.", "Martial law returns: a censored press, banned assemblies and mass surveillance.", MARTIAL)],
  "Volver a la ley marcial", "Back to Martial Law", "Se levantó en 1987, después de treinta y ocho años. El decreto viejo sigue en un cajón, y solo hay que cambiarle la fecha.",
  "It was lifted in 1987, after thirty-eight years. The old decree is still in a drawer, and only the date needs changing.",
  avail="is_subject = no " + tt("no_independence", "NOT = { has_global_flag = mdr_twn_independence_done }", "Taiwán no declaró la independencia.", "Taiwan has not declared independence.") + " " + CRISIS_NOW, ai=OLD_AI)
N("K2", "K1", "generic_government", [POL, INT], ["mdr_gov_tai_chiang = yes", stab(-0.07), pp(150), party(P_KMT, 0.17), party(P_DPP, -0.13),
    flag("mdr_twn_one_party"), flag("mdr_twn_temporary_provisions"), pop("USA", -50), pop("JAP", -25), fire(65, 5, "USA"), fire(66, 30),
    note("one_party", "Se suspenden las elecciones: gobierna solo el Kuomintang, con un nieto de Chiang al frente.", "Elections are suspended: the Kuomintang rules alone, with a grandson of Chiang at its head.",
         "set_temp_variable = { mdr_media_target = 5 } mdr_media_set_level = yes set_temp_variable = { mdr_civil_target = 4 } mdr_ngo_set = yes")],
  "Un partido, un líder", "One Party, One Leader", "Las elecciones se postergan hasta recuperar el continente. Nadie pregunta cuándo, porque preguntar pasó a ser delito.",
  "Elections are postponed until the mainland is recovered. Nobody asks when, since asking has become a crime.",
  avail=tt("martial_on", "has_country_flag = mdr_twn_martial", "Rige la ley marcial.", "Martial law is in force."), ai=OLD_AI)
N("D65", "D0", "Generic_Invasion2", [MIL, POL], [idea("mdr_twn_guoguang"), ws(0.11), exp(25), man(23000), pop("CHI", -50)],
  "«Recuperar el continente»", "Revive Project National Glory", "La consigna de Chiang vuelve a las paredes de las escuelas. El cuerpo de desembarco ya no necesita un plan secreto: es el programa de gobierno.",
  "Chiang's slogan returns to the school walls. The landing corps no longer needs a secret plan: it is the government programme.",
  avail=tt("party_on", "has_country_flag = mdr_twn_one_party", "Gobierna el partido único.", "The single party rules."), ai=OLD_AI)
R("D41", avail=None)
# No yearly elections under the single party.
NO_VOTE = tt("elections", "NOT = { has_country_flag = mdr_twn_one_party }", "Las elecciones no están suspendidas.", "Elections are not suspended.")
for _i, _x in BY.items():
    if re.fullmatch(r"P10\d[AB]", _i):
        _x["avail"] = ((_x["avail"] + " ") if _x["avail"] else "") + NO_VOTE
idea_def("mdr_twn_martial_law", "war_support_boost", {"stability_factor": 0.05, "political_power_gain": 0.19, "conscription_factor": 0.09, "drift_defence_factor": 0.33, "consumer_goods_factor": 0.03, "research_speed_factor": -0.05, "trade_opinion_factor": -0.13},
         "Ley marcial", "Martial Law", "Toque de queda, tribunales militares y una generación que creía que eso era historia.", "Curfew, military courts and a generation that thought all that was history.")

# ================================================================ M: the armed forces
R("M3", ai=45)
N("M43", "M2", "conscription", [MIL, MLAW], [man(31000), stab(-0.03), ws(0.03), idea("mdr_twn_two_years")],
  "Dos años para todos", "Restore Two-Year Conscription", "Los padres hicieron tres años en Matsu y los hijos piden cuatro meses. Se quedan en dos años, y el Ministerio compra colchones.",
  "The fathers did three years in Matsu and the sons ask for four months. It stays at two years, and the ministry buys mattresses.", avail="date > 2008.5.1", ai=ALT, mutex=("M3",))
idea_def("mdr_twn_two_years", "war_support_boost", {"conscription_factor": 0.09, "army_org_factor": 0.02, "consumer_goods_factor": 0.02, "stability_factor": -0.02},
         "Servicio de dos años", "Two-Year Service", "Todo taiwanés sabe tender una cama con esquinas de noventa grados.", "Every Taiwanese man can make a bed with ninety-degree corners.")
R("M6", pre="M3|M43")
R("M7", des="El cabo Hung Chung-chiu murió de un golpe de calor tres días antes de la baja, castigado por entrar con un teléfono. Doscientas cincuenta mil personas de blanco llenaron la avenida y en tres días cambió la ley.",
  den="Corporal Hung Chung-chiu died of heatstroke three days before his discharge, punished for bringing in a phone. Two hundred and fifty thousand people in white filled the avenue, and the law changed in three days.", ai=40, mutex=("M44",))
N("M44", "M6", "Generic_Command_Power", [MIL, MLAW], [exp(15), stab(-0.05), pp(13), party(P_KMT, -0.04)],
  "Lo juzgan los cuarteles", "Keep the Military Courts", "Los ochenta minutos de video que faltan se perdieron «por un problema técnico». El Ministerio investiga al Ministerio.",
  "The eighty missing minutes of video were lost «through a technical problem». The ministry investigates the ministry.", avail="date > 2013.8.1", ai=ALT)
R("M9", mutex=("M45",))
N("M45", "M6", "FRA_riot", [MIL, STA], [money(-0.07), stab(0.03), party(P_KMT, 0.02), party(P_DPP, -0.02)],
  "Los ochocientos valientes", "The Pension Protests", "Coroneles retirados acampan un año frente al Yuan contra el recorte. Uno trepa la fachada con una bandera y cae. El recorte vuelve al cajón.",
  "Retired colonels camp outside the Yuan for a year against the cut. One climbs the façade with a flag and falls. The cut goes back in the drawer.", avail="date > 2018.1.1", ai=ALT)
N("M51", "M7|M44", "Generic_Spy_Communist", [MIL, INT], [pp(11), fire(28, 25)],
  "Un topo en la guardia presidencial", "The Presidential Guard Spy Case", "Suboficiales de la escolta de la presidenta fotografiaban papeles por el equivalente de veinte mil dólares cada uno. El más joven no había nacido cuando cayó el muro.",
  "Sergeants of the president's escort photographed papers for the equivalent of twenty thousand dollars each. The youngest had not been born when the Wall came down.", avail="date > 2024.8.1", ai=30)
R("M11", pre="M36")
R("M13", mutex=("M47",), ai=35, es="Yun Feng, el misil que no existe", en="The Yun Feng Cruise Missile",
  des="El ministro no confirma ni desmiente un misil de crucero de mil quinientos kilómetros. Los planificadores buscan pistas y radares, no ciudades.",
  den="The minister neither confirms nor denies a cruise missile with a range of fifteen hundred kilometres. The planners look for runways and radars, not cities.")
N("M47", "M10", "water_dam", [MIL, DIP], [tech("CAT_missiles", 0.23), ws(0.05), pop("CHI", -50), pop("USA", -15), stab(-0.03), fire(29, 8, "CHI")],
  "Apuntar a la presa", "Threaten the Three Gorges Dam", "Un diputado lo dijo en voz alta y ya no se puede desdecir: las Tres Gargantas están a mil cien kilómetros. Es la clase de amenaza que solo sirve si nadie la cree del todo.",
  "A legislator said it aloud and it cannot be unsaid: the Three Gorges are eleven hundred kilometres away. It is the kind of threat that only works if nobody quite believes it.", avail="date > 2008.1.1", ai=ALT)
R("M14", es="Un entrenador hecho en Taichung", en="The T-5 Brave Eagle Trainer", avail="date > 2017.2.7", mutex=("M48",), ai=35,
  des="El T-5 Brave Eagle desciende del caza que Taiwán diseñó en los ochenta cuando nadie quiso venderle uno. Sesenta y seis unidades y dos mil puestos de trabajo.",
  den="The T-5 Brave Eagle descends from the fighter Taiwan designed in the eighties when nobody would sell it one. Sixty-six aircraft and two thousand jobs.")
N("M48", "M10", "Jet_Fighters", [MIL, AIR], [aexp(20), pop("ITA", 25), money(-0.09), party(P_DPP, -0.02)],
  "Comprar el M-346 en Italia", "Buy the M-346 from Italy", "El avión de Varese vuela ya, cuesta menos y entrena mejor. En Taichung cuelgan un cartel en la puerta del hangar: «gracias por nada».",
  "The aeroplane from Varese already flies, costs less and trains better. In Taichung they hang a sign on the hangar door: «thanks for nothing».", avail="date > 2017.2.7", ai=ALT)
R("M19", pre="M5")
N("M50", "M2", "battleships", [MIL, NAV], [nexp(20), aexp(15), money(-0.13), idea("mdr_twn_big_platforms")],
  "Barcos grandes para la foto", "Prioritise Large Warships", "Un almirante retirado pide mil lanchas y diez mil misiles; el resto de los almirantes pide fragatas. Las fragatas salen mejor en los desfiles y duran, según los simulacros, seis horas.",
  "One retired admiral asks for a thousand launches and ten thousand missiles; the rest of the admirals ask for frigates. Frigates look better at parades and last, according to the war games, six hours.", avail="date > 2017.1.1", ai=14, mutex=("M25",))
idea_def("mdr_twn_big_platforms", "CHI_republic_of_china_navy", {"navy_org_factor": 0.07, "air_attack_factor": 0.03, "army_defence_factor": -0.02, "consumer_goods_factor": 0.02},
         "Plataformas convencionales", "Conventional Platforms", "Fragatas, cazas y tanques: pocos, caros y muy visibles.", "Frigates, fighters and tanks: few, expensive and highly visible.")
R("M27", pre="M25|M50")
R("M32", pre="M25|M50")
R("M30", pre="M12", avail=done("M25", "M50"))
R("M31", mutex=("M49",))
N("M49", "M15 & M16", "Generic_Submarine_Drone", [MIL, NAV], [nexp(25), tech("CAT_surface_ships", 0.17), idea("mdr_twn_sea_drones"), money(0.05)],
  "Cien lanchas en vez de siete submarinos", "Small Missile Boats Instead of Submarines", "El primer submarino costó mil quinientos millones y todavía hace agua. Con eso se compran las lanchas sin tripulación que hundieron media flota en el mar Negro.",
  "The first submarine cost a billion and a half and still lets in water. That buys the crewless launches that sank half a fleet in the Black Sea.", avail="date > 2025.1.1", ai=ALT)
idea_def("mdr_twn_sea_drones", "CHI_republic_of_china_navy", {"navy_submarine_attack_factor": -0.03, "coastal_bunker_effectiveness_factor": 0.07, "navy_screen_attack_factor": 0.09},
         "Enjambre del Estrecho", "Naval Drone Swarm", "Lanchas de fibra de vidrio construidas donde antes se hacían yates.", "Fibreglass launches built where yachts used to be made.")
R("M35", icon="Generic_Volunteer_Corps")
R("M34", pre="M20 & M32")

# ================================================================ R: diplomacy
N("R43", "R7", "Generic_Loadsamoney", [DIP, COR], [money(-0.11), corr_up(), pop("CHI", -25), pop("PAN", 15), pop("HON", 15), fire(30, 420)],
  "Seguir comprando banderas", "Keep Funding Diplomatic Allies", "Dos intermediarios de Singapur se llevaron treinta millones para conseguir a Papúa Nueva Guinea y no consiguieron ni a Papúa ni a los intermediarios. Se prueba otra vez, con recibo.",
  "Two middlemen in Singapore took thirty million to win over Papua New Guinea, and delivered neither Papua nor themselves. It is tried again, with a receipt.", avail="date > 2008.5.20", ai=ALT, mutex=("R9",))
R("R9", ai=40)
R("R11", pre="R9|R43 & R10")
N("R37", "R10", "Generic_Corporatism", [DIP, EXP], [money(-0.13), pop("HON", 25), pop("PAN", 15), pop("NIC", 15), stab(-0.02), fire(31, 700)],
  "Igualar la oferta de Pekín", "Match Beijing's Offer", "Un hospital, una represa y la condonación de la deuda: dos mil quinientos millones por un voto en Naciones Unidas. El ministro pregunta si aceptan cuotas.",
  "A hospital, a dam and debt relief: two and a half billion for one vote at the United Nations. The minister asks whether they take instalments.", avail="date > 2017.6.13", ai=ALT, mutex=("R39",))
N("R39", "R10", "refuse_treaty", [DIP], [money(0.07), stab(0.02), pp(13), ws(0.02)],
  "No entrar en la subasta", "Stop Paying for Recognition", "Se baja la bandera, se cierra la embajada y se le pide al nuevo socio de Pekín que devuelva las llaves de la escuela de oficios.",
  "The flag comes down, the embassy closes, and Beijing's new partner is asked to return the keys of the trade school.", avail="date > 2017.6.13", ai=45)
R("R26", pre="R37|R39", es="Los doce que quedan", en="The Twelve That Remain")
R("R32", pre="R26")
N("R40", "R26", "Church_icon", [DIP], [pp(11), fire(32, 45)],
  "La Santa Sede en la calle Aikuo", "Relations with the Holy See", "Es la única embajada que queda en Europa y no tiene nuncio desde 1971. En Roma negocian con Pekín quién nombra a los obispos.",
  "It is the only embassy left in Europe, and it has had no nuncio since 1971. In Rome they are negotiating with Beijing over who appoints bishops.", avail="date > 2018.9.22", ai=25)
N("R44", "R7", "focus_INS_just_a_fisherman", [DIP, MIL], [pop("PHI", -25), ws(0.03), stab(0.02), nexp(5), flag("mdr_twn_guang_da_xing")],
  "El Guang Da Xing 28", "The Guang Da Xing No. 28 Incident", "Mayo de 2013: guardacostas filipinos disparan cuarenta y cinco balas a un pesquero y matan a un hombre de sesenta y cinco años. Taipéi congela las visas de trabajo y manda destructores a pescar.",
  "May 2013: Philippine coast guards fire forty-five bullets into a fishing boat and kill a sixty-five-year-old man. Taipei freezes work visas and sends destroyers fishing.", avail="date > 2013.5.9", ai=40, mutex=("R45",))
N("R45", "R7", "alliance", [DIP], [pop("PHI", 25), stab(-0.03), party(P_KMT, -0.03), pp(11)],
  "Aceptar la primera disculpa", "Accept the Philippine Apology", "La carta habla de una pérdida «no intencional». Doscientos mil cocineros, cuidadoras y soldadores filipinos no pierden el trabajo, y la viuda no abre la puerta.",
  "The letter speaks of an «unintended» loss. Two hundred thousand Filipino cooks, carers and welders keep their jobs, and the widow does not open the door.", avail="date > 2013.5.15", ai=ALT)
R("R12", pre="R44|R45")
R("R13", add=[fire(33, 60)])
R("R14", es="Obreros de Mizoram, chips de Gujarat", en="Workers from Mizoram, Chips from Gujarat", des="India necesita fábricas de semiconductores y Taiwán necesita manos. El acuerdo de mano de obra se firma por videollamada, porque nadie quiere una foto.",
  den="India needs semiconductor plants and Taiwan needs hands. The labour agreement is signed by video call, because nobody wants a photograph.", avail="date > 2024.2.16")
R("R15", es="Un tratado con Nueva Zelanda", en="A Treaty with New Zealand", des="Julio de 2013: el primer acuerdo de libre comercio con un país que no lo reconoce. Tiene un capítulo sobre pueblos indígenas, porque maoríes y amis son primos lejanos.",
  den="July 2013: the first free-trade agreement with a country that does not recognise it. It has a chapter on indigenous peoples, because Maori and Amis are distant cousins.", avail="date > 2013.7.10", eff=[pop("NZL", 25), pop("AST", 15), growth()])
N("R46", "R20", "Generic_Conservatism", [DIP], [pop("LIT", 15), pop("CHI", 15), pp(7)],
  "Que la placa diga Taipéi", "Call the Vilnius Office 'Taipei'", "Una palabra en una placa de bronce en la avenida Jasinskio. Con «Taipéi» no pasa nada, que es exactamente lo que pasa.",
  "One word on a brass plaque on Jasinskio Street. With «Taipei» nothing happens, which is exactly what happens.", avail="date > 2021.11.1", ai=ALT, mutex=("R22",))
R("R22", ai=40, es="Una placa en Vilna", en="A Plaque in Vilnius", add=[fire(34, 30, "LIT")])
N("R47", "R22", "winston_churchill", [DIP, ECO], [pop("LIT", 25), money(-0.03), stab(0.02), pp(11)],
  "Veinte mil botellas de ron", "Buy Embargoed Lithuanian Goods", "La aduana china rechaza un barco con ron lituano. La tabacalera estatal lo compra entero, publica un ponche en Facebook y se agota en un día.",
  "Chinese customs turn away a shipload of Lithuanian rum. The state tobacco company buys all of it, posts a punch recipe on Facebook and sells out in a day.", avail="date > 2022.1.4", ai=35)
N("R48", "R20", "embrace_economic_partnership", [DIP, MIL], [pop("UKR", 25), pop("POL", 15), pop("CZE", 15), money(-0.05), exp(11), ws(0.03)],
  "Generadores para Járkov", "Aid for Ukraine", "Un bombero de Hsinchu manda su viejo camión autobomba por tren desde Gdansk. Los oficiales de Taipéi, mientras, toman nota de todo lo que hace un dron de quinientos dólares.",
  "A Hsinchu fireman sends his old engine by rail from Gdansk. The officers in Taipei, meanwhile, take note of everything a five-hundred-dollar drone can do.", avail="date > 2022.2.24 country_exists = UKR", ai=30)
N("R49", "R4", "alliance", [DIP], [pop("SML", 50), pop("SOM", -25), pp(17), infl("TAI", "SML", 4.3)],
  "Dos países que no existen", "Relations with Somaliland", "Somalilandia y Taiwán se abren oficinas mutuas. Ninguno de los dos figura en la lista de países del formulario de envío.",
  "Somaliland and Taiwan open offices in each other's capitals. Neither of them appears in the drop-down list of countries on the shipping form.", avail="date > 2020.7.1 country_exists = SML", ai=30)
N("R42", "R6", "align_to_united_nations", [DIP], [pp(23), pop("USA", 15), party(P_DPP, 0.02), stab(0.01)],
  "La 2758 no nos nombra", "Challenge UN Resolution 2758", "La resolución de 1971 echa a «los representantes de Chiang Kai-shek» y no dice la palabra Taiwán. Abogados de cinco parlamentos la leen en voz alta, que casi nadie lo había hecho.",
  "The resolution of 1971 expels «the representatives of Chiang Kai-shek» and does not contain the word Taiwan. Lawyers from five parliaments read it aloud, which hardly anybody had done.", avail="date > 2024.7.30", ai=25)
R("R30", ai=ALT)

# ================================================================ C: chips
N("C41", "C2", "focus_CHI_g2_summit", [IND, DIP], [money(0.09), pop("CHI", 15), growth(), flag("mdr_twn_songjiang")],
  "Ocho pulgadas en Songjiang", "Allow a TSMC Plant in Shanghai", "La primera fábrica de TSMC en China usa máquinas usadas y tecnología de dos generaciones atrás. El permiso trae catorce condiciones y un señor que cuenta los ingenieros en el aeropuerto.",
  "TSMC's first plant in China uses second-hand machines and technology two generations old. The permit comes with fourteen conditions and a man who counts the engineers at the airport.", avail="date > 2002.3.29", ai=35, mutex=("C42",))
N("C42", "C2", "Generic_Barricade", [IND, INT], [pop("CHI", -15), money(-0.05), tech("CAT_microchips", 0.13), party(P_TSU, 0.03)],
  "Ni una oblea al otro lado", "Ban Chip Investment in China", "Los profesores que marcharon en 2002 tenían razón en una cosa: detrás de la fábrica se van los proveedores, y detrás de los proveedores, los primos.",
  "The professors who marched in 2002 were right about one thing: after the factory go the suppliers, and after the suppliers, the cousins.", avail="date > 2002.3.1", ai=ALT)
R("C5", pre="C41|C42")
N("C43", "C5", "Generic_Spy_Sabotage", [IND, INT], [pp(13), fire(35, 60)],
  "SMIC en el banquillo", "Sue SMIC", "Un correo pide a una empleada de TSMC «la receta completa». Los abogados de Hsinchu presentan en California quince mil páginas que se parecen demasiado a otras quince mil.",
  "An e-mail asks a TSMC employee for «the full recipe». The Hsinchu lawyers file in California fifteen thousand pages that look too much like another fifteen thousand.", avail="date > 2003.12.19", ai=30)
R("C9", pre="C5")
N("C45", "C9", "focus_SIA_night_time_training", [IND, RES], [tech("CAT_microchips", 0.23), stab(-0.02), idea("mdr_twn_nightingale")],
  "El ejército del ruiseñor", "Round-the-Clock 10 nm Research", "Cuatrocientos ingenieros investigan en tres turnos, las veinticuatro horas, para ganarle a Samsung la carrera de los 10 nanómetros. El hígado, dicen los médicos, no trabaja de noche.",
  "Four hundred engineers do research in three shifts, round the clock, to beat Samsung to 10 nanometres. The liver, doctors say, does not work nights.", avail="date > 2014.7.1", ai=45, mutex=("C46",))
idea_def("mdr_twn_nightingale", "research_bonus", {"research_speed_factor": 0.04, "monthly_population": -0.03, "production_factory_efficiency_gain_factor": 0.03},
         "Tres turnos de laboratorio", "Round-the-Clock Research", "Sueldos altos, camas vacías.", "High pay, empty beds.")
N("C46", "C9", "generic_housing", [IND, STA], [stab(0.04), tech("CAT_microchips", 0.09), pop("KOR", 15), money(-0.05), "add_manpower = 5000"],
  "Que los 10 nanómetros esperen", "Delay the 10 nm Node", "Samsung llega primero por seis meses. En Hsinchu, los padres conocen a sus hijos despiertos.",
  "Samsung gets there first by six months. In Hsinchu, fathers meet their children awake.", avail="date > 2014.7.1", ai=ALT)
R("C10", pre="C45|C46")
R("C13", ai=40, mutex=("C47",))
N("C47", "C11", "Generic_Enough", [IND, DIP], [pop("USA", -25), stab(0.03), party(P_KMT, 0.03), growth(), fire(36, 8, "USA")],
  "La mejor fábrica no se muda", "Keep the Best Fabs at Home", "Al fundador, con noventa años, le preguntaron por Arizona y contestó que saldría un cincuenta por ciento más caro. Esta vez le hacen caso.",
  "Asked about Arizona, the ninety-year-old founder replied that it would cost fifty per cent more. This time somebody listens.", avail="date > 2020.5.1", ai=ALT)
R("C38", pre="C13|C14")
N("C48", "C16", "asml_military", [IND, MIL], [ws(0.03), pp(17), pop("HOL", 15), pop("USA", 15), idea("mdr_twn_kill_switch")],
  "El interruptor de Veldhoven", "A Remote Shutdown for the Fabs", "Las máquinas de litografía pesan ciento ochenta toneladas y se pueden apagar desde Holanda. No hace falta volar nada: basta con que el que llegue lo sepa.",
  "The lithography machines weigh a hundred and eighty tonnes and can be switched off from Holland. Nothing needs blowing up: it is enough for whoever arrives to know it.", avail="date > 2024.5.21", ai=25, mutex=("C49",))
idea_def("mdr_twn_kill_switch", "great_power", {"stability_factor": 0.02, "war_support_factor": 0.03, "army_defence_factor": 0.02},
         "Apagado a distancia", "Remote Shutdown", "Quien tome la fábrica se queda con ciento ochenta toneladas de chatarra muy limpia.", "Whoever takes the plant gets a hundred and eighty tonnes of very clean scrap.")
N("C49", "C16", "explosion_with_badass_tank", [IND, MIL], [ws(0.09), stab(-0.07), pop("USA", 15), pop("CHI", -25), money(-0.07), fire(37, 15)],
  "Nido roto", "Plan to Destroy the Fabs", "Dos profesores del Ejército de Estados Unidos propusieron volar las fábricas si llegan los chinos. En Hsinchu, cuarenta mil empleados se enteran por el diario de que su oficina es un explosivo.",
  "Two US Army academics proposed blowing up the fabs if the Chinese arrive. In Hsinchu, forty thousand employees learn from the newspaper that their office is an explosive.", avail="date > 2021.11.15", ai=ALT)
R("C27", ai=40, mutex=("C50",))
N("C50", "C11", "ExpandTrade", [IND, DIP], [money(0.17), growth(), pop("CHI", 25), pop("USA", -25), fire(38, 12, "USA")],
  "Venderles a los dos", "Sell to Both the US and China", "Huawei compra el 14% de todo lo que sale de Hsinchu y paga por adelantado. La neutralidad, en semiconductores, se mide en nanómetros.",
  "Huawei buys 14% of everything that leaves Hsinchu and pays in advance. Neutrality, in semiconductors, is measured in nanometres.", avail="date > 2020.5.15", ai=ALT)
R("C22", ai=40, mutex=("C51",))
N("C51", "C2", "focus_SIA_rice_husk_steam_turbines", [STA, ENV], [stab(0.04), money(-0.11), party(P_KMT, 0.02), "add_resource = { type = wheat amount = 3 state = 1157 }"],
  "El agua, primero para el arroz", "Prioritise Water for Farming", "Una fábrica gasta ciento cincuenta mil toneladas de agua por día y un arrozal de Chiayi, según el abuelo que lo cuida, las que Mazu mande. TSMC alquila camiones cisterna.",
  "One plant uses a hundred and fifty thousand tonnes of water a day, and a Chiayi paddy field, according to the grandfather who tends it, whatever Mazu sends. TSMC hires tanker lorries.", avail="date > 2021.3.1", ai=ALT)
R("C23", pre="C22|C51")
R("C7", add=[fire(39, 2300)])
R("C36", pre="C12", avail="date > 2023.1.1 " + done("C11"))
R("C12", pre="C4")
R("C39", pre="C21")

# ================================================================ E: economy
N("E37", "E3", "Generic_Conservatism", [ECO, POL], [pop("CHI", -15), stab(0.02), idea("mdr_twn_no_haste"), party(P_TSU, 0.03)],
  "Sin prisa, con paciencia", "Keep Limits on Investment in China", "Era el lema de Lee Teng-hui: ninguna inversión de más de cincuenta millones en el continente. Se queda, y los hijos de los industriales aprenden vietnamita.",
  "It was Lee Teng-hui's motto: no investment above fifty million on the mainland. It stays, and the industrialists' children learn Vietnamese.", avail="date > 2001.8.1", ai=ALT, mutex=("E4",))
idea_def("mdr_twn_no_haste", "industrial_concern", {"industrial_capacity_factory": 0.03, "productivity_growth_modifier": -0.003, "trade_opinion_factor": -0.04, "stability_factor": 0.02},
         "Las fábricas que no se fueron", "Limits on Investment in China", "Menos ganancia, menos rehenes.", "Less profit, fewer hostages.")
R("E4", ai=45)
R("E15", pre="E5|E37")
N("E38", "E5", "focus_generic_financial_agreement", [ECO], [money(0.09), growth(), pop("CHI", 15), stab(-0.01)],
  "Se levanta el tope del cuarenta por ciento", "Lift the Limits on Investment in China", "Desde agosto de 2008 una empresa puede poner en China más de la mitad de su capital. Muchas ya lo tenían, vía las Islas Vírgenes.",
  "From August 2008 a company may put more than half its capital into China. Many already had, by way of the Virgin Islands.", avail="date > 2008.8.1", ai=30)
R("E18", pre="E17")
N("E39", "E23", "Ban_River_Fish", [ENV, STA], [stab(0.03), pp(19), money(-0.05)],
  "Los delfines rosados de Dacheng", "Cancel the Kuokuang Plant", "Quedan menos de cien delfines blancos en la costa de Changhua, donde iba a estar el octavo cracker de nafta. Miles de personas compran un metro cuadrado de humedal cada una.",
  "Fewer than a hundred white dolphins are left off the Changhua coast, where the eighth naphtha cracker was to stand. Thousands of people buy a square metre of wetland each.", avail="date > 2011.4.22", ai=40, mutex=("E40",))
N("E40", "E23", "Drenthe_Oil", [ECO, IND], [build(TXG, "industrial_complex"), growth(), stab(-0.04), "1156 = { add_to_variable = { mdr_pollution = 7 } clamp_variable = { var = mdr_pollution min = 0 max = 100 } }"],
  "Kuokuang se construye", "Build the Kuokuang Plant", "Ochocientas mil toneladas de etileno al año. Un ministro asegura que los delfines saben dar la vuelta.",
  "Eight hundred thousand tonnes of ethylene a year. A minister assures the public that dolphins know how to turn round.", avail="date > 2011.4.22", ai=ALT)
N("E41", "E13", "TAI_fruits", [ECO, DIP], [pop("JAP", 15), stab(0.02), pp(17), money(-0.03)],
  "La piña de la libertad", "The Pineapple Ban", "Marzo de 2021: China encuentra una cochinilla y prohíbe la piña, de la que compraba el 97% de lo exportado. En cuatro días los taiwaneses y los japoneses compran la cosecha entera.",
  "March 2021: China finds a mealybug and bans pineapples, 97% of which it used to buy. In four days Taiwanese and Japanese buyers take the entire crop.", avail="date > 2021.3.1", ai=40, mutex=("E43",))
N("E43", "E13", "Generic_Tea_Farming", [ECO, DIP], [money(0.05), pop("CHI", 15), party(P_KMT, 0.02), party(P_DPP, -0.02), stab(-0.01)],
  "Un certificado para la chirimoya", "Certified Fruit Exports to China", "Pekín readmite la fruta de los condados que votan bien. Un alcalde de Taitung viaja con una caja de regalo y vuelve con un cupo.",
  "Beijing readmits fruit from the counties that vote the right way. A Taitung mayor travels with a gift box and comes back with a quota.", avail="date > 2021.9.20", ai=ALT)
R("E32", pre="E41|E43")
N("E44", "E17", "agriculture2", [ECO, DIP], [pop("USA", 25), stab(-0.04), party(P_DPP, -0.03), fire(40, 330)],
  "El cerdo con ractopamina", "Allow US Pork Imports", "Agosto de 2020: se abre la puerta a la carne de Estados Unidos para poder negociar un tratado. La oposición contesta en el recinto con baldes de tripas.",
  "August 2020: the door opens to American pork so that a treaty can be negotiated. The opposition replies in the chamber with buckets of offal.", avail="date > 2020.8.28", ai=40, mutex=("E45",))
N("E45", "E17", "Generic_Tear_Paper", [ECO, STA], [stab(0.03), pop("USA", -15), party(P_KMT, 0.03)],
  "Ni un cerdo de Iowa", "Ban US Pork Imports", "Tres toneladas de tripas en el suelo del Parlamento son un argumento. El tratado con Washington espera; el lomo con arroz, no.",
  "Three tonnes of offal on the floor of parliament are an argument. The treaty with Washington can wait; braised pork rice cannot.", avail="date > 2020.8.28", ai=ALT)
R("E26", pre="E18 & E44|E45")
R("E28", mutex=("E42",), ai=40)
N("E42", "E27", "Generic_Tear_Paper", [ECO, DIP], [pop("USA", -25), stab(-0.03), pp(19), ws(0.02), money(-0.07), pop("JAP", 15)],
  "Arancel por arancel", "Retaliatory Tariffs", "Taiwán grava la soja y los coches y descubre que el que vende servidores a todo el mundo también tiene ventanilla.",
  "Taiwan taxes soya and cars, and discovers that whoever sells servers to the whole world has a counter window too.", avail="date > 2025.4.9", ai=ALT)
R("E31", pre="E29 & E28|E42")

# ================================================================ S: society and energy
R("S6", avail="", ai=35)
N("S45", "S2", "generic_hospital2", [STA], [stab(-0.03), pp(23), man(-37)],
  "Sellar el hospital Hoping", "Seal Off Hoping Hospital", "24 de abril de 2003, mediodía: mil personas quedan encerradas adentro, sanas y enfermas. En las ventanas cuelgan sábanas escritas. Mueren treinta y una.",
  "24 April 2003, midday: a thousand people are locked inside, the healthy with the sick. Sheets with writing on them hang from the windows. Thirty-one die.", avail="date > 2003.4.24", ai=45, mutex=("S46",))
N("S46", "S2", "generic_hospital", [STA, EXP], [stab(0.02), money(-0.05), pp(-13), man(-19)],
  "Vaciarlo piso por piso", "Evacuate Hoping Hospital", "Cada enfermo a una habitación distinta de un hospital distinto, con un chofer que se ofrece voluntario. Tarda nueve días y nadie cuelga sábanas.",
  "Each patient to a different room in a different hospital, with a driver who volunteers. It takes nine days and nobody hangs out sheets.", avail="date > 2003.4.24", ai=ALT)
R("S3", pre="S45|S46", ai=45)
N("S47", "S4", "medicine2", [STA, DIP], [money(-0.05), stab(0.03), pp(11), party(P_DPP, -0.02)],
  "Vacunas con intermediarios", "Buy Vaccines through Private Donors", "El contrato con la empresa de Maguncia se cayó por una palabra: «país». Lo compran TSMC, Foxconn y una fundación budista, que no son un país.",
  "The contract with the company in Mainz collapsed over one word: «country». TSMC, Foxconn and a Buddhist foundation buy the doses instead, since they are not one.", avail="date > 2021.7.12", ai=45, mutex=("S48",))
N("S48", "S4", "Generic_Volunteer_Corps", [STA, RES], [tech("CAT_genetics", 0.23), stab(-0.04), money(0.03), fire(41, 200)],
  "Medigen para todos", "Back the Medigen Vaccine", "Una vacuna propia, aprobada sin fase tres. La presidenta se la aplica en cámara. El problema aparece en los aeropuertos: nadie la reconoce.",
  "A home-grown vaccine, approved without a phase three. The president takes it on camera. The trouble starts at the airports: nobody recognises it.", avail="date > 2021.7.19", ai=ALT)
R("S39", pre="S47|S48")
N("S50", "S8", "generic_housing", [STA, INT], [money(-0.07), stab(0.02), pp(11)],
  "Casas nuevas lejos de Xiaolin", "Resettle the Morakot Victims", "La ladera cayó a las seis de la mañana sobre cuatrocientas sesenta y dos personas. Tzu Chi entrega casas a los ochenta y ocho días, con una regla sobre no beber que los bunun leen dos veces.",
  "The hillside came down at six in the morning on four hundred and sixty-two people. Tzu Chi hands over houses after eighty-eight days, with a rule about not drinking that the Bunun read twice.", avail="date > 2010.2.1", ai=40, mutex=("S51",))
N("S51", "S8", "a_land_of_mountains", [STA, ENV], [stab(0.04), money(-0.11), pp(-7), flag("mdr_twn_mountain_return")],
  "Volver a la montaña", "Rebuild the Mountain Villages", "Los ancianos dicen que el problema no era el pueblo sino el túnel que perforaban arriba. Se vuelve, con caminos nuevos y un sensor de lluvia en cada ladera.",
  "The elders say the trouble was not the village but the tunnel being drilled above it. They go back, with new roads and a rain gauge on every slope.", avail="date > 2010.2.1", ai=ALT)
R("S9", pre="S50|S51")
R("S10", ai=45, mutex=("S52",))
N("S52", "S6", "Eu_nuclear_power", [STA, RSC], [money(-0.13), stab(-0.05), build(TPE, "nuclear_reactor"), party(P_DPP, -0.07), flag("mdr_twn_lungmen_runs"), fire(42, 3950)],
  "Terminar Lungmen", "Finish the Lungmen Plant", "Dos reactores avanzados en Gongliao, a cuarenta kilómetros de Taipéi y sobre una playa surfista. En la playa hay una bandera amarilla que dice «no» desde 1988.",
  "Two advanced reactors at Gongliao, forty kilometres from Taipei and above a surfers' beach. On the beach there is a yellow flag that has been saying «no» since 1988.", avail="date > 2000.10.27", ai=ALT)
N("S53", "S6", "barrels", [STA, ENV], [pp(-7), fire(43, 30)],
  "Los barriles de Lanyu", "The Orchid Island Nuclear Waste", "Al pueblo tao le dijeron que construían una conservera de pescado. Hay cien mil barriles de residuos nucleares en la isla de las Orquídeas y ninguno es de pescado.",
  "The Tao people were told a fish cannery was being built. There are a hundred thousand barrels of nuclear waste on Orchid Island, and none of them contains fish.", avail="date > 2002.5.1", ai=25)
R("S12A", ai=45)
R("S12B", pre="S11|S52", ai=ALT)
R("S13", pre="S12A|S12B")
R("S15", add=[fire(44, 1100)])
N("S54", "S15", "ast_oil", [STA, RSC], [money(-0.07), build(KHH, "fuel_silo"), ws(0.02), idea("mdr_twn_gas_tanks")],
  "Once días de gas", "The Gas Reserve Problem", "Es todo lo que cabe en los tanques. Después se apagan los semáforos, los hospitales y tres cuartas partes de los chips avanzados del planeta.",
  "That is all the tanks can hold. After that the traffic lights go out, and the hospitals, and three quarters of the planet's advanced chips.", avail="date > 2022.8.10", ai=30)
idea_def("mdr_twn_gas_tanks", "generic_oil", {"energy_gain_multiplier": 0.02, "stability_factor": 0.01, "consumer_goods_factor": 0.01},
         "Tanques nuevos en Taoyuan", "Larger Gas Reserves", "De once a veinticuatro días. Sigue siendo poco.", "From eleven days to twenty-four. It is still not much.")
R("S27", ai=45, mutex=("S56",))
N("S56", "S26", "Generic_Conservatism", [STA, EXP], [money(-0.07), stab(0.03), party(P_KMT, 0.03), fire(45, 1800)],
  "El recorte, para los nietos", "Postpone the Pension Cuts", "Los fondos de maestros y militares quiebran hacia 2030. En 2030, calcula un asesor, gobernará otro.",
  "The teachers' and soldiers' funds go bankrupt around 2030. In 2030, an adviser reckons, somebody else will be in office.", avail="date > 2017.1.1", ai=ALT)
R("S28", pre="S27|S56")
R("S30", pre="S24 & S28")

# ================================================================ I: identity
R("I3", mutex=("I28",), avail="date > 2007.5.19 " + GREEN, ai=35)
N("I28", "I2", "roman_statue", [STA, INT], [party(P_KMT, 0.03), stab(-0.02), pp(17)],
  "El Generalísimo sigue sentado", "Keep the Chiang Kai-shek Statue", "Seis metros de bronce, un cambio de guardia por hora y una tienda que vende a Chiang en miniatura con cabezón. El cartel de afuera se cambia; el de adentro, no.",
  "Six metres of bronze, a changing of the guard every hour and a shop that sells a bobble-headed Chiang. The sign outside may change; the one inside does not.", avail="date > 2007.5.19", ai=20)
R("I4", pre="I2", ai=40)
N("I29", "I4", "book3", [STA, INT], [stab(-0.04), corr_down(), pp(-19), party(P_KMT, -0.03), idea("mdr_twn_named"), fire(46, 90)],
  "Los nombres de los informantes", "Name the Informers", "Miles de vecinos, compañeros de cuarto y curas escribían informes para la Oficina de Seguridad. Cada expediente tiene un seudónimo y, en la última página, quién lo usaba.",
  "Thousands of neighbours, room-mates and priests wrote reports for the Security Bureau. Every file has a pseudonym and, on the last page, the person who used it.", avail="date > 2021.10.5", ai=ALT, mutex=("I30",))
idea_def("mdr_twn_named", "freedom", {"stability_factor": 0.02, "corruption_cost_factor": -0.05, "political_power_gain": 0.02},
         "Nombre y apellido", "State Companies Renamed", "En los velorios se habla de otra cosa.", "At funerals people talk about something else.")
N("I30", "I4", "Generic_Ripping_Papers", [STA, INT], [stab(0.02), pp(11)],
  "Los nombres, tachados", "Redact the Informers' Names", "Se entregan los expedientes con rectángulos negros. Las familias aprenden a reconocer a un tío por el largo del rectángulo.",
  "The files are handed over with black rectangles. Families learn to recognise an uncle by the length of the rectangle.", avail="date > 2019.7.1", ai=40)
N("I31", "I4", "Skull_Focus", [STA, INT], [pp(7), fire(47, 40)],
  "La casa de los Lin, 28 de febrero de 1980", "The Lin Family Murders", "Mientras el diputado Lin Yi-hsiung esperaba juicio, alguien entró en su casa vigilada por la policía y mató a su madre y a sus gemelas de seis años. El caso sigue abierto.",
  "While the assemblyman Lin Yi-hsiung awaited trial, somebody entered his house, which was under police watch, and killed his mother and his six-year-old twin daughters. The case is still open.", avail="date > 2020.2.17", ai=30)
R("I22", pre="I3|I28 & I29|I30")
R("I6", ai=35)
N("I32", "I6", "focus_CHL_mapuche_reconcilliation_campaigns_export", [STA], [stab(0.05), money(-0.09), pp(-17), party(P_KMT, -0.03), idea("mdr_twn_ancestral_land")],
  "También las tierras privadas", "Include Private Indigenous Land", "Un músico, una cineasta y un ganador del Golden Melody acampan más de seis años en el bulevar Ketagalan, que lleva el nombre de un pueblo despojado. Reclaman la mitad que falta: la que ya tiene dueño.",
  "A musician, a film-maker and a Golden Melody winner camp for over six years on Ketagalan Boulevard, named after a dispossessed people. They claim the missing half: the one that already has an owner.", avail="date > 2017.2.14", ai=ALT, mutex=("I33",))
idea_def("mdr_twn_ancestral_land", "national_unity", {"stability_factor": 0.04, "production_speed_buildings_factor": -0.03, "political_power_gain": 0.02},
         "Territorio tradicional", "Traditional Territory", "Un hotel de Hualien paga alquiler a los amis.", "A Hualien hotel pays rent to the Amis.")
N("I33", "I6", "focus_generic_commission", [STA], [pp(17), stab(-0.01), money(0.03)],
  "Solo las tierras públicas", "Recognise Public Land Only", "Ochocientas mil hectáreas quedan bajo consulta previa y otro millón queda afuera, con cemento, hoteles y una cantera de mármol.",
  "Eight hundred thousand hectares come under prior consultation, and another million stay outside it, with cement, hotels and a marble quarry.", avail="date > 2017.2.14", ai=40)
R("I9", ai=45)
R("I10", mutex=("I34",), ai=45)
N("I34", "I9", "ITA_Focus_LGBT_Rights", [STA, INT], [idea("mdr_twn_marriage_equality"), stab(-0.03), party(P_DPP, -0.04), party(P_TSU, 0.03), pp(-13), fire(48, 400)],
  "Cambiar el Código Civil", "Change the Civil Code", "No una ley aparte sino las mismas palabras para todos. Siete millones votaron en contra en 2018; el tribunal había votado antes.",
  "Not a separate law but the same words for everybody. Seven million voted against in 2018; the court had voted first.", avail="date > 2018.11.25", ai=ALT)
R("I21", pre="I8 & I10|I34")
R("I11", pre="I1")
N("I35", "I11", "focus_RAJ_temple_entry_movements", [STA, DIP], [pop("CHI", 15), stab(0.02), pp(-7), fire(49, 60)],
  "Mazu cruza el Estrecho", "Mazu Pilgrimages across the Strait", "Julio de 2000: dos mil peregrinos de Dajia llevan a la diosa del mar a su aldea natal en Fujian. El templo tiene más presupuesto que un condado y su presidente, varios juicios.",
  "July 2000: two thousand pilgrims from Dajia take the sea goddess to her home village in Fujian. The temple has a bigger budget than a county, and its chairman several lawsuits.", avail="date > 2000.7.16", ai=30)
N("I36", "I1", "CHI_passport", [STA, DIP], [party(P_DPP, 0.03), pp(17), pop("CHI", -15), pop("JAP", 15)],
  "TAIWÁN, en letras grandes", "Rename State Companies", "En la tapa del pasaporte «Taiwan» crece y «Republic of China» se achica hasta dar la vuelta al escudo. Los consulados de medio mundo ya no preguntan de qué provincia.",
  "On the passport cover «Taiwan» grows and «Republic of China» shrinks until it runs round the emblem. Consulates in half the world stop asking which province.", avail="date > 2003.9.1", ai=35, mutex=("I37",))
N("I37", "I1", "HKG_michael_suen", [STA, POL], [party(P_KMT, 0.03), pp(13), pop("CHI", 15), stab(-0.01), money(0.03)],
  "El Correo de China sigue siendo de China", "Keep the Name China Post", "La aerolínea, el correo, la petrolera y la siderúrgica llevan la palabra China y ninguna tiene un empleado allí. Cambiar los carteles cuesta más que explicarlo.",
  "The airline, the post office, the oil company and the steelworks all carry the word China, and none has a single employee there. Changing the signs costs more than explaining them.", avail="date > 2003.9.1", ai=ALT)
R("I23", pre="I16 & I17")
# shorter lines
R("C17", pre="C4")
R("E19", pre="E18")
R("E29", pre="E19")
