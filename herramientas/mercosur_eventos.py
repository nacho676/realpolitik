"""MERCOSUR: events (read by make_mercosur.py; runs with its helpers in scope). Texts in Spanish and English."""
from mdr_gen import O, HIST, DYN, money, influence

PIC, PACT, PRESS = "GFX_country_event_mercosur", "GFX_news_trade_agreement", "GFX_news_press_conference"
IS = lambda *t: "OR = { " + " ".join(f"original_tag = {x}" for x in t) + " }"
SELF = "THIS"


def integ(v):
    return f"set_temp_variable = {{ mdr_mer_add = {v} }} mdr_mer_integ_add = yes"


def breach(v):
    return f"set_temp_variable = {{ mdr_mer_add = {v} }} mdr_mer_breach_add = yes"


def opin(tag, mod):
    return f"if = {{ limit = {{ country_exists = {tag} NOT = {{ tag = {tag} }} }} {tag} = {{ add_opinion_modifier = {{ target = PREV modifier = {mod} }} }} }}"


def add(m):
    ev = m.ev
    # ---------------------------------------------------------------- the vote
    ev(1, ("Se vota en el MERCOSUR", "MERCOSUR Puts It to the Vote"),
       [("check_variable = { global.mdr_mer_vote < 90 }",
         "[?global.mdr_mer_vote_by.GetNameWithFlag] puso sobre la mesa: §Y[MdrMerVoteName]§!.\\n\\nMientras no haya voto por mayoría, un solo «no» alcanza para frenarlo. En el pasillo ya hay quien ofrece cambiar votos por cuotas de azúcar.",
         "[?global.mdr_mer_vote_by.GetNameWithFlag] has tabled: §Y[MdrMerVoteName]§!.\\n\\nUntil there is majority voting, a single no is enough to stop it. In the corridor someone is already offering votes for sugar quotas."),
        ("check_variable = { global.mdr_mer_vote > 89 }",
         "[?global.mdr_mer_vote_by.GetNameWithFlag] pide una decisión que no se toma todos los días: §Y[MdrMerVoteName]§!.\\n\\nEl país señalado no vota. Los demás tienen treinta días.",
         "[?global.mdr_mer_vote_by.GetNameWithFlag] asks for a decision that is not taken every day: §Y[MdrMerVoteName]§!.\\n\\nThe country in question has no vote. The others have thirty days.")],
       [O(("Votamos a favor", "We vote in favour"), "hidden_effect = { mdr_mer_vote_yes = yes }", "base = 50"),
        O(("Votamos en contra", "We vote against"), "hidden_effect = { mdr_mer_vote_no = yes }", "base = 10"),
        O(("Lo pensamos: votaremos desde la ventana", "Let us think: we will vote from the window"), "", "base = 1",
          tt=("Tenemos 30 días para votar en la pestaña Consejo. Si no lo hacemos, contamos como abstención, que no frena nada.",
              "We have 30 days to vote in the Council tab. If we do not, it counts as an abstention, which stops nothing."))],
       pic=PIC, comment="A human member gets the ballot; the AI votes by script (mdr_mer_ai_vote).")
    ev(2, hidden=True, imm="mdr_mer_resolve = yes", comment="30 days later: count the votes.")
    ev(3, ("El resultado en Montevideo", "The Result in Montevideo"),
       [("has_global_flag = mdr_mer_last_passed",
         "Se aprobó §Y[MdrMerLastName]§!. A favor: [?global.mdr_mer_last_yes|0]; en contra: [?global.mdr_mer_last_no|0].\\n\\nHubo aplausos, foto y una segunda foto porque en la primera alguien cerró los ojos.",
         "§Y[MdrMerLastName]§! has passed. In favour: [?global.mdr_mer_last_yes|0]; against: [?global.mdr_mer_last_no|0].\\n\\nThere was applause, a photo, and a second photo because someone blinked in the first."),
        ("NOT = { has_global_flag = mdr_mer_last_passed }",
         "§Y[MdrMerLastName]§! no salió. A favor: [?global.mdr_mer_last_yes|0]; en contra: [?global.mdr_mer_last_no|0].\\n\\nEl comunicado final dice que se avanzó mucho y que se seguirá trabajando. Todos saben qué quiere decir.",
         "§Y[MdrMerLastName]§! failed. In favour: [?global.mdr_mer_last_yes|0]; against: [?global.mdr_mer_last_no|0].\\n\\nThe final communiqué says much progress was made and work will continue. Everyone knows what that means.")],
       [O(("Tomamos nota", "Noted"), "", "base = 100")], pic=PIC)
    ev(4, ("El MERCOSUR da un paso: [MdrMerLastName]", "MERCOSUR Takes a Step: [MdrMerLastName]"),
       ("Los presidentes del bloque firmaron §Y[MdrMerLastName]§!. Los mercados preguntan si esta vez va en serio; los camioneros de la frontera, si mañana hay que hacer la misma cola.",
        "The bloc's presidents signed §Y[MdrMerLastName]§!. Markets ask whether this time they mean it; truck drivers at the border, whether tomorrow's queue will be any shorter."),
       [O(("El sur también se organiza", "The South gets organized too"), "", "base = 100")], pic=PACT, news=True)
    ev(5, ("Nuestro semestre", "Our Six Months"),
       ("Recibimos la presidencia pro tempore. Seis meses, una mesa larga y una agenda que cabe en una hoja. ¿Qué ponemos en el primer renglón?",
        "The pro tempore presidency is ours. Six months, a long table and an agenda that fits on one sheet. What goes on the first line?"),
       [O(("Comercio: destrabar los camiones", "Trade: get the trucks moving"), money(0.9) + " " + integ(2), "base = 30 modifier = { factor = 2 mdr_mer_right = yes }"),
        O(("La gente: escuelas y hospitales de frontera", "People: schools and hospitals on the border"),
          "add_stability = 0.017 for_each_scope_loop = { array = global.mercosur_member_state " + integ(1.3) + " }",
          "base = 30 modifier = { factor = 2 mdr_mer_left = yes }"),
        O(("Lo nuestro primero", "Our own business first"), "add_political_power = 43 " + integ(-3), "base = 17")], pic=PIC,
       comment="Start of a term of the rotating presidency.")
    ev(6, ("La casa común se achica", "The Common House Shrinks"),
       ("[From.GetNameWithFlag] se va del MERCOSUR. En Montevideo descuelgan una bandera y dejan el mástil, por si acaso.",
        "[From.GetNameWithFlag] is leaving MERCOSUR. In Montevideo they take down a flag and leave the pole standing, just in case."),
       [O(("Que cierren la puerta sin golpear", "Do not slam the door"), "", "base = 100")], pic=PRESS, news=True)

    # ---------------------------------------------------------------- suspension
    ev(10, ("La silla vacía", "The Empty Chair"),
       ("El bloque nos suspendió. En la próxima cumbre habrá un cartel con nuestro nombre delante de una silla sin nadie.",
        "The bloc has suspended us. At the next summit there will be a sign with our name in front of an empty chair."),
       [O(("Volveremos por la puerta grande", "We will be back through the front door"), "add_political_power = -17 set_country_flag = mdr_mer_wants_back", "base = 60"),
        O(("Es un golpe contra nuestra soberanía", "This is a blow to our sovereignty"),
          "add_war_support = 0.03 add_stability = 0.013 for_each_scope_loop = { array = global.mercosur_member_state add_opinion_modifier = { target = ROOT modifier = mdr_mer_insulted } reverse_add_opinion_modifier = { target = ROOT modifier = mdr_mer_insulted } }",
          "base = 30 modifier = { factor = 3 original_tag = VEN }"),
        O(("Hay otros bloques en el mundo", "There are other blocs in the world"),
          "set_country_flag = mdr_mer_looks_east if = { limit = { country_exists = CHI NOT = { tag = CHI } } " + influence("CHI", "THIS", 5.3) + " } " + money(1.1),
          "base = 10")], pic=PIC)
    ev(11, ("De vuelta en la mesa", "Back at the Table"),
       [("NOT = { has_country_flag = mdr_mer_was_ex }",
         "Levantaron la suspensión. Nadie pide perdón, pero alguien nos guardó el lugar y la taza de café.",
         "The suspension is lifted. Nobody apologizes, but someone kept our place and our coffee cup."),
        ("has_country_flag = mdr_mer_was_ex",
         "Somos socios otra vez. En Montevideo el mástil seguía en su lugar; faltaba la bandera, y la trajimos doblada en la valija.",
         "We are partners again. In Montevideo the pole was still standing; only the flag was missing, and we brought it folded in the suitcase.")],
       [O(("Sin rencores", "No hard feelings"), "add_political_power = 23 " + integ(5), "base = 70"),
        O(("Volvemos, pero no olvidamos", "We are back, but we do not forget"), "set_country_flag = mdr_mer_grudge add_war_support = 0.017 " + integ(-7), "base = 20 modifier = { factor = 3 original_tag = PAR }")], pic=PIC)
    ev(12, ("Suspensión en el MERCOSUR", "A Suspension in MERCOSUR"),
       ("El MERCOSUR suspendió a [?global.mdr_mer_last_target.GetNameWithFlag] por la cláusula democrática. El país conserva el tratado colgado en la pared, y nada más.",
        "MERCOSUR has suspended [?global.mdr_mer_last_target.GetNameWithFlag] under the democratic clause. The country keeps the treaty on the wall, and little else."),
       [O(("La democracia también se vota afuera", "Democracy is also voted on abroad"), "", "base = 100")], pic=PRESS, news=True)

    # ---------------------------------------------------------------- 2001: foot-and-mouth disease
    ev(20, ("Las vacas de Trenque Lauquen", "The Cows of Trenque Lauquen"),
       ("Un veterinario rural mandó un sobre a Buenos Aires con fotos de lenguas llagadas. Es aftosa, y el certificado que nos abrió el mercado europeo todavía huele a tinta. Los frigoríficos piden silencio unas semanas; los vecinos comparten la misma frontera y el mismo viento.",
        "A country vet sent an envelope to Buenos Aires with photos of blistered tongues. It is foot-and-mouth, and the certificate that opened the European market still smells of ink. The meatpackers ask for a few weeks of silence; the neighbours share the same border and the same wind."),
       [O(("Callar y vacunar de noche", "Say nothing and vaccinate at night"), "set_global_flag = mdr_mer_aftosa_hidden " + money(1.7) + " country_event = { id = mdr_mer.21 days = 34 random_days = 23 }",
          "base = 90", tt=("Ganamos tiempo y exportaciones. Alguien guarda una copia del sobre.", "We gain time and exports. Somebody keeps a copy of the envelope.")),
        O(("Avisar al mundo hoy mismo", "Tell the world today"), "add_stability = -0.017 " + money(-1.9) + " " + integ(4) + " for_each_scope_loop = { array = global.mercosur_member_state add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } }",
          f"base = 25 modifier = {{ factor = 0 {HIST} }}")], pic="GFX_report_event_Sicily_Farms", comment="Argentina hid the 2001 outbreak for weeks.")
    ev(21, ("Aftosa: se supo", "Foot-and-Mouth: The News Is Out"),
       ("El brote ya está en Uruguay y en Rio Grande do Sul. Los diarios publican la fecha de la primera denuncia, y es muy anterior a la del comunicado oficial. Europa cierra el mercado de la carne.",
        "The outbreak is now in Uruguay and Rio Grande do Sul. The papers print the date of the first report, much earlier than the official statement. Europe shuts its beef market."),
       [O(("Asumir el costo", "Pay the price"),
          money(-2.3) + " add_stability = -0.02 " + breach(1) + " for_each_scope_loop = { array = global.mercosur_member_state add_opinion_modifier = { target = ROOT modifier = mdr_mer_insulted } if = { limit = { OR = { original_tag = URG original_tag = BRA } } " + money(-0.7) + " } }",
          "base = 100")], pic="GFX_report_event_Closed_Factory_1")
    ev(22, ("El sobre del veterinario", "The Vet's Envelope"),
       ("Un estudio de abogados de Porto Alegre encontró la copia del sobre de 2001. Tres mil productores brasileños y uruguayos quieren cobrar sus vacas, con intereses. El tribunal del bloque les abrió la puerta.",
        "A law firm in Porto Alegre has found the copy of the 2001 envelope. Three thousand Brazilian and Uruguayan farmers want to be paid for their cows, with interest. The bloc's court has opened its door to them."),
       [O(("Pagar y cerrar el tema", "Pay and close the matter"), money(-1.3) + " " + integ(3) + " " + breach(-1), "base = 50"),
        O(("Negar la firma del ministro", "Deny the minister's signature"), "add_political_power = -31 " + breach(2) + " hidden_effect = { set_country_flag = mdr_scandal_hidden country_event = { id = mdr_scandal.2 days = 180 } }", "base = 20",
          tt=("La mentira puede filtrarse y volver como escándalo.", "The lie may leak and come back as a scandal."))], pic="GFX_report_event_Mazzette",
       comment="Years later, only if the outbreak was hidden.")

    # ---------------------------------------------------------------- the football final that riots postponed (December 2001)
    ev(30, ("La final que no se podía jugar", "The Final That Could Not Be Played"),
       ("San Lorenzo y Flamengo tienen que definir la Copa Mercosur en el Bajo Flores. Afuera hay cacerolas, humo y estado de sitio. La Conmebol pregunta si la pelota rueda igual.",
        "San Lorenzo and Flamengo are due to decide the Copa Mercosur in Bajo Flores. Outside there are pots and pans, smoke and a state of siege. Conmebol asks whether the ball rolls anyway."),
       [O(("Se posterga hasta enero", "Postpone it until January"), "add_political_power = -7 country_event = { id = mdr_mer.31 days = 35 }", "base = 90"),
        O(("Que se juegue: la gente necesita noventa minutos", "Play it: people need ninety minutes"), "random_list = { 40 = { add_stability = 0.023 } 60 = { add_stability = -0.031 } }", "base = 5",
          tt=("Puede calmar los ánimos una noche o terminar en otra batalla.", "It may calm things for one night or end in another battle."))], pic="GFX_ivory_coast_football",
       comment="Real: the second leg of the last Copa Mercosur was moved to January 2002.")
    ev(31, ("Penales en el Bajo Flores", "Penalties in Bajo Flores"),
       ("Un mes y varios presidentes después, la final se jugó. Hubo penales, y un barrio entero cruzó la ciudad cantando mientras los bancos seguían cerrados. La copa no se volverá a disputar: es la última y se queda acá.",
        "One month and several presidents later, the final was played. It went to penalties, and a whole neighbourhood crossed the city singing while the banks were still shut. The cup will not be contested again: this is the last one, and it stays here."),
       [O(("Una noche sin hablar del dólar", "One night without talking about the dollar"), "add_stability = 0.013 " + opin("BRA", "mdr_mer_partner"), "base = 100")], pic="GFX_ivory_coast_football")

    # ---------------------------------------------------------------- pulp mills (2005-2010)
    ev(40, ("Dos chimeneas en Fray Bentos", "Two Chimneys in Fray Bentos"),
       ("Una pastera finlandesa quiere invertir 1.200 millones frente a Gualeguaychú: la obra privada más grande de nuestra historia. Del otro lado del río, los vecinos ya pintaron las banderas: «No a las papeleras».",
        "A Finnish pulp company wants to invest 1.2 billion across from Gualeguaychú: the largest private project in our history. Across the river the neighbours have already painted their banners: No to the pulp mills."),
       [O(("Autorizar la planta", "Authorize the plant"),
          "one_random_industrial_complex = yes " + money(1.3) + " set_global_flag = mdr_mer_mill_built if = { limit = { country_exists = ARG } ARG = { country_event = { id = mdr_mer.41 days = 23 } } }", "base = 95"),
        O(("Mudarla lejos del río", "Move it away from the river"), "add_political_power = -29 " + money(0.4) + " " + integ(5) + " " + opin("ARG", "mdr_mer_grateful"), f"base = 15 modifier = {{ factor = 0 {HIST} }}")],
       pic="GFX_report_event_Infrastructure_1", comment="Uruguay authorizes the Botnia mill.")
    ev(41, ("El puente cortado", "The Blocked Bridge"),
       ("La asamblea de Gualeguaychú puso un camión, dos carpas y una olla en la ruta 136. El puente a Fray Bentos quedó mudo. El intendente jura que es por unos días.",
        "The Gualeguaychú assembly has parked a truck, two tents and a stew pot on Route 136. The bridge to Fray Bentos has gone quiet. The mayor swears it is only for a few days."),
       [O(("Es una causa nacional", "This is a national cause"), "add_political_power = 27 add_war_support = 0.013 set_global_flag = mdr_mer_bridge_cut " + opin("URG", "mdr_mer_insulted") + " " + integ(-3), "base = 90"),
        O(("Despejar la ruta", "Clear the road"), "add_stability = -0.031 add_political_power = -23 " + opin("URG", "mdr_mer_grateful") + " " + integ(3), f"base = 10 modifier = {{ factor = 0 {HIST} }}")],
       pic="GFX_brazilian_nativers")
    ev(42, ("El tribunal del bloque contra los piquetes", "The Bloc's Court against the Pickets"),
       ("Uruguay llevó el corte al tribunal del MERCOSUR y ganó: el Estado argentino debió evitar el bloqueo y no lo hizo. El fallo no trae multa. Trae una pregunta: ¿para qué firmamos?",
        "Uruguay took the blockade to MERCOSUR's court and won: Argentina should have prevented it and did not. The ruling carries no fine. It carries a question: why did we sign?"),
       [O(("Acatar: el puente se abre", "Comply: the bridge opens"), "add_stability = -0.023 clr_global_flag = mdr_mer_bridge_cut " + integ(4) + " " + opin("URG", "mdr_mer_grateful"), f"base = 20 modifier = {{ factor = 0 {HIST} }}"),
        O(("Con todo respeto, no", "With all due respect, no"), "add_political_power = 13 " + breach(2) + " " + opin("URG", "mdr_mer_insulted"), "base = 80")],
       pic="GFX_const_court_arm", comment="The ad hoc court ruled for Uruguay in September 2006.")
    ev(43, ("La Haya habla del río", "The Hague Speaks about the River"),
       ("La Corte Internacional dice que Uruguay debió consultar, pero que la planta puede seguir. Un científico de cada lado medirá el agua. En la ruta quedan las carpas, ya sin lona, y tres vecinos que no se saludan con sus primos de enfrente.",
        "The International Court says Uruguay should have consulted, but the plant may go on. One scientist from each side will measure the water. On the road the tents remain, without canvas, and three neighbours who no longer greet their cousins across the river."),
       [O(("Monitoreo conjunto y a otra cosa", "Joint monitoring and move on"), "clr_global_flag = mdr_mer_bridge_cut add_political_power = 17 " + integ(5) + " if = { limit = { country_exists = URG } URG = { " + integ(5) + " add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } } }", "base = 90"),
        O(("Seguir el corte hasta que se vaya", "Keep the blockade until it leaves"), "add_stability = -0.027 add_war_support = 0.017 " + breach(2) + " " + opin("URG", "mdr_mer_insulted"), "base = 5")], pic="GFX_const_court_arm")

    # ---------------------------------------------------------------- Paraguay 2012 and Venezuela through the window
    ev(50, ("Juicio político en veinticuatro horas", "Impeachment in Twenty-Four Hours"),
       ("Once campesinos y seis policías murieron en Curuguaty. El Senado le dio al presidente Lugo dos horas para defenderse. Los cancilleres de la región ya están en el aire, rumbo a Asunción, para pedir más tiempo.",
        "Eleven peasants and six policemen died at Curuguaty. The Senate has given President Lugo two hours to defend himself. The region's foreign ministers are already in the air, bound for Asunción, to ask for more time."),
       [O(("El Congreso es soberano: que se vote", "Congress is sovereign: let it vote"),
          "add_stability = -0.043 add_political_power = 31 hidden_effect = { mdr_mer_par_consult = yes }", "base = 95"),
        O(("Darle tres semanas de defensa", "Give him three weeks to defend himself"), "add_stability = -0.017 add_political_power = -37 " + integ(4), f"base = 15 modifier = {{ factor = 0 {HIST} }}")],
       pic="GFX_ecu_protest", comment="Fernando Lugo's removal, 22 June 2012.")
    ev(51, ("¿Golpe o Constitución?", "Coup or Constitution?"),
       ("[From.GetNameWithFlag] destituyó a su presidente en un día, con todos los artículos en regla y ninguna paciencia. La cláusula democrática se escribió por ellos. ¿Se aplica ahora contra ellos?",
        "[From.GetNameWithFlag] removed its president in one day, with every article in order and no patience at all. The democratic clause was written because of them. Is it now applied against them?"),
       [O(("Suspenderlo hasta que vuelva a votar", "Suspend it until it votes again"), "hidden_effect = { mdr_mer_par_yes = yes }", "base = 80 modifier = { factor = 2 mdr_mer_left = yes }"),
        O(("Fue legal: no nos metemos", "It was legal: we stay out"), "add_political_power = -13 FROM = { add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } }", f"base = 20 modifier = {{ factor = 0 {HIST} }}")], pic=PIC)
    ev(52, ("Por la ventana", "Through the Window"),
       ("El Senado paraguayo era el único que frenaba el ingreso de Venezuela. Ahora Paraguay está suspendido y su voto no cuenta. En Mendoza alguien hizo la cuenta en voz alta y nadie tosió.",
        "The Paraguayan Senate was the only one blocking Venezuela's entry. Now Paraguay is suspended and its vote does not count. In Mendoza someone did the arithmetic out loud, and nobody coughed."),
       [O(("Que entre Venezuela, ya", "Let Venezuela in, now"), "hidden_effect = { mdr_mer_ven_enter = yes } add_political_power = 19",
          "base = 90", tt=("Venezuela entra como socio pleno con el ingreso de Millennium Dawn. Paraguay no lo va a olvidar.", "Venezuela joins as a full member through Millennium Dawn's accession. Paraguay will not forget.")),
        O(("Esperar a Paraguay", "Wait for Paraguay"), integ(3) + " if = { limit = { country_exists = PAR } PAR = { add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } clr_country_flag = mdr_mer_grudge } }", f"base = 15 modifier = {{ factor = 0 {HIST} }}")], pic=PIC)
    ev(53, ("El MERCOSUR ya llega al Caribe", "MERCOSUR Now Reaches the Caribbean"),
       ("Venezuela es socio pleno del MERCOSUR. El bloque suma las mayores reservas de petróleo del mundo y un problema con acento caribeño que todavía nadie quiere mirar de frente.",
        "Venezuela is a full member of MERCOSUR. The bloc adds the largest oil reserves in the world, and a problem with a Caribbean accent that nobody wants to look in the eye yet."),
       [O(("Nuestro norte es el sur", "Our north is the south"), "", "base = 100")], pic=PACT, news=True)

    ev(60, ("El turno de Caracas", "Caracas's Turn"),
       ("Según el abecedario, hoy nos toca la presidencia pro tempore. Según tres socios, no cumplimos la mitad de las normas. La canciller averigua qué puerta del edificio queda sin llave.",
        "By the alphabet, the pro tempore presidency is ours today. According to three partners, we have not adopted half the rules. The foreign minister is finding out which door of the building is left unlocked."),
       [O(("Izar la bandera y asumir igual", "Raise the flag and take office anyway"), "add_political_power = 23 add_war_support = 0.017 " + breach(3) + " hidden_effect = { mdr_mer_ven_clash = yes }", "base = 95"),
        O(("Aceptar que coordinen entre todos", "Accept joint coordination"), "add_political_power = -41 " + breach(-2) + " " + integ(4), f"base = 10 modifier = {{ factor = 0 {HIST} }}")],
       pic="GFX_venez_carac", comment="August 2016: Venezuela declares itself president of the bloc.")
    ev(61, ("Una presidencia que nadie entregó", "A Presidency Nobody Handed Over"),
       [("has_country_flag = mdr_mer_grudge",
         "Venezuela se proclamó presidenta del bloque. En Asunción nadie se sorprende: guardaban este día desde 2012, cuando la hicieron entrar por la ventana.",
         "Venezuela has proclaimed itself president of the bloc. Nobody in Asunción is surprised: they had been saving this day since 2012, when it was let in through the window."),
        ("NOT = { has_country_flag = mdr_mer_grudge }",
         "Venezuela se proclamó presidenta del bloque sin que nadie le pasara el mando. Tiene atrasadas cientos de normas y presos a varios opositores.",
         "Venezuela has proclaimed itself president of the bloc without anyone handing over. It is behind on hundreds of rules and has several opponents in jail.")],
       [O(("Intimar: cuatro meses para cumplir, o suspensión", "Notice: four months to comply, or suspension"), "hidden_effect = { mdr_mer_ven_no = yes }", "base = 80 modifier = { factor = 2 mdr_mer_right = yes } modifier = { factor = 3 has_country_flag = mdr_mer_grudge }"),
        O(("Reconocer su turno", "Recognize its turn"), integ(-3) + " VEN = { add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } }", f"base = 25 modifier = {{ factor = 2 mdr_mer_left = yes }} modifier = {{ factor = 0.1 {HIST} }}")], pic=PIC)
    ev(62, hidden=True, imm="mdr_mer_ven_deadline = yes", comment="December 2016: the deadline runs out.")

    # ---------------------------------------------------------------- Uruguay and China
    ev(70, ("Un TLC por la nuestra", "A Free Trade Deal of Our Own"),
       ("China compra la mitad de nuestra carne y ofrece un tratado de libre comercio con nosotros solos. El artículo primero del Tratado de Asunción dice que se negocia juntos. El segundo, según el ministro, no dice que esté prohibido mirar.",
        "China buys half our beef and offers a free trade deal with us alone. Article one of the Treaty of Asunción says we negotiate together. Article two, the minister says, does not forbid looking."),
       [O(("Firmar el estudio de factibilidad", "Sign the feasibility study"), "set_country_flag = mdr_mer_solo_fta add_political_power = 19 " + integ(-7) + " if = { limit = { country_exists = CHI } " + influence("CHI", "THIS", 4.7) + " } hidden_effect = { mdr_mer_uru_consult = yes }", "base = 80 modifier = { factor = 0.3 mdr_mer_left = yes }"),
        O(("Llevarlo a la mesa del bloque", "Bring it to the bloc's table"), integ(6) + " set_global_flag = mdr_mer_china_on_table", "base = 20",
          tt=("Los gobiernos de los demás socios mirarán con mejores ojos un tratado del bloque con China.", "The other partners' governments will look more kindly on a bloc-wide treaty with China."))], pic=PIC)
    ev(71, ("El socio chico quiere jugar solo", "The Small Partner Wants to Play Alone"),
       ("[From.GetNameWithFlag] negocia con China por su cuenta. En el salón alguien dijo «lastre»; en el pasillo, cosas peores.",
        "[From.GetNameWithFlag] is negotiating with China on its own. In the hall someone said ballast; in the corridor, worse."),
       [O(("Si firma, está afuera", "If it signs, it is out"), "add_political_power = 11 FROM = { add_opinion_modifier = { target = ROOT modifier = mdr_mer_insulted } " + breach(1) + " }", "base = 60 modifier = { factor = 2 mdr_mer_left = yes }"),
        O(("Tiene razón: flexibilicemos", "It has a point: let us be flexible"), integ(-3) + " FROM = { add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } }", "base = 40 modifier = { factor = 2 mdr_mer_right = yes }")], pic=PIC)
    ev(72, ("Pekín contesta", "Beijing Replies"),
       ("La respuesta llegó en una carpeta roja: a China le interesa el bloque entero o nada. Nos quedamos con el estudio, muy bien encuadernado, y con los vecinos ofendidos.",
        "The reply came in a red folder: China is interested in the whole bloc or nothing. We keep the study, beautifully bound, and a set of offended neighbours."),
       [O(("Volver a la mesa común", "Return to the common table"), "clr_country_flag = mdr_mer_solo_fta " + integ(5) + " set_global_flag = mdr_mer_china_on_table", "base = 70"),
        O(("Insistir con un acuerdo sectorial", "Insist on a sector deal"), "clr_country_flag = mdr_mer_solo_fta " + money(1.3) + " " + integ(-5) + " " + breach(1), "base = 30")], pic="GFX_letter_event",
       comment="Two years later.")

    # ---------------------------------------------------------------- Itaipú
    ev(80, ("La luz que vendemos barata", "The Power We Sell Cheap"),
       ("La mitad de Itaipú es nuestra y casi toda se va a San Pablo a precio de 1973. El tratado lo firmaron dos dictaduras. En los barrios de Asunción, mientras tanto, se corta la luz.",
        "Half of Itaipú is ours, and nearly all of it goes to São Paulo at 1973 prices. Two dictatorships signed the treaty. Meanwhile, in the neighbourhoods of Asunción, the power goes out."),
       [O(("Pedir precio justo", "Ask for a fair price"), "add_political_power = -13 if = { limit = { country_exists = BRA } BRA = { country_event = { id = mdr_mer.81 days = 9 } } }", "base = 90"),
        O(("No molestar al vecino grande", "Do not bother the big neighbour"), "add_political_power = 11 " + opin("BRA", "mdr_mer_grateful"), "base = 10")], pic="GFX_report_event_Infrastructure_1")
    ev(81, ("Paraguay reclama por Itaipú", "Paraguay Wants More for Itaipú"),
       ("Paraguay pide triplicar lo que pagamos por la energía que no usa. Son 240 millones más por año. Para nosotros es un redondeo; para ellos, un ministerio.",
        "Paraguay asks to triple what we pay for the power it does not use. That is 240 million more a year. For us it is a rounding error; for them, a ministry."),
       [O(("Pagar el triple", "Pay three times as much"), money(-1.1) + " set_global_flag = mdr_mer_itaipu_fair " + integ(3) + " PAR = { " + money(1.1) + " " + integ(7) + " add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } }", "base = 60 modifier = { factor = 3 mdr_mer_left = yes }"),
        O(("Un tratado es un tratado", "A treaty is a treaty"), "add_political_power = 13 PAR = { add_opinion_modifier = { target = ROOT modifier = mdr_mer_insulted } " + integ(-9) + " set_country_flag = mdr_mer_itaipu_grudge }", "base = 40 modifier = { factor = 2 mdr_mer_right = yes }")], pic=PIC)
    ev(82, ("Cincuenta años de Itaipú", "Fifty Years of Itaipú"),
       [("has_country_flag = mdr_mer_itaipu_grudge",
         "La deuda de la represa está pagada y el tratado se puede reescribir. Los negociadores llevan en la carpeta una copia de la respuesta de 2009, subrayada.",
         "The dam's debt is paid and the treaty can be rewritten. The negotiators carry in their folder a copy of the 2009 reply, underlined."),
        ("NOT = { has_country_flag = mdr_mer_itaipu_grudge }",
         "La deuda de la represa está pagada y el tratado se puede reescribir. Hay café, traductores y, por una vez, buena voluntad.",
         "The dam's debt is paid and the treaty can be rewritten. There is coffee, there are interpreters and, for once, goodwill.")],
       [O(("Vender la energía a quien pague más", "Sell the power to the highest bidder"), money(2.3) + " add_political_power = 17 " + opin("BRA", "mdr_mer_insulted"), "base = 30 modifier = { factor = 3 has_country_flag = mdr_mer_itaipu_grudge }"),
        O(("Usarla acá: centros de datos y fábricas", "Use it here: data centres and factories"), "one_random_industrial_complex = yes " + money(-0.7), "base = 40"),
        O(("Renovar con Brasil, mejor precio", "Renew with Brazil, better price"), money(1.3) + " " + integ(5) + " " + opin("BRA", "mdr_mer_grateful"), "base = 40")], pic="GFX_report_event_Infrastructure_1")

    # ---------------------------------------------------------------- blue helmets in Haiti
    ev(90, ("Emboscada en Cité Soleil", "Ambush in Cité Soleil"),
       ("Una patrulla de la Cruz del Sur quedó encerrada entre dos callejones. Hay dos soldados muertos y una banda que reparte arroz con nuestra marca. El comandante pide permiso para entrar de noche.",
        "A Southern Cross patrol was trapped between two alleys. Two soldiers are dead and a gang is handing out rice with our logo. The commander asks permission to go in at night."),
       [O(("Entrar de noche", "Go in at night"), "army_experience = 13 add_war_support = 0.013 random_list = { 60 = { if = { limit = { country_exists = HAI } HAI = { add_stability = 0.05 } } } 40 = { add_stability = -0.023 set_global_flag = mdr_mer_haiti_dark } }", "base = 40",
          tt=("Puede traer orden o dejar un barrio entero de luto.", "It may bring order or leave a whole neighbourhood in mourning.")),
        O(("Abrir una escuela y quedarnos", "Open a school and stay"), money(-0.3) + " add_political_power = 19 set_global_flag = mdr_mer_haiti_school if = { limit = { country_exists = HAI } HAI = { add_stability = 0.031 add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } } }", "base = 40"),
        O(("Traerlos a casa", "Bring them home"), "remove_ideas = mdr_mer_blue_helmets clr_global_flag = mdr_mer_haiti_on add_stability = 0.013 add_political_power = -23", "base = 10")], pic="GFX_report_event_Gun_2")
    ev(91, ("Treinta y cinco segundos", "Thirty-Five Seconds"),
       [("has_global_flag = mdr_mer_haiti_school",
         "La tierra se movió en Puerto Príncipe. La escuela que abrimos en Cité Soleil quedó en pie y ahora es hospital. Un chico que aprendió ahí nuestro idioma guía a los rescatistas.",
         "The ground moved in Port-au-Prince. The school we opened in Cité Soleil is still standing and is now a hospital. A boy who learned our language there is guiding the rescuers."),
        ("has_global_flag = mdr_mer_haiti_dark",
         "La tierra se movió en Puerto Príncipe. Nuestros soldados cavan con las manos en el mismo barrio donde entraron de noche hace años. Al principio nadie les alcanza agua. Después, sí.",
         "The ground moved in Port-au-Prince. Our soldiers dig with their hands in the same district they entered at night years ago. At first nobody brings them water. Later, they do."),
        ("NOT = { has_global_flag = mdr_mer_haiti_school } NOT = { has_global_flag = mdr_mer_haiti_dark }",
         "La tierra se movió en Puerto Príncipe. Los cascos azules del sur son los primeros en llegar porque ya estaban ahí.",
         "The ground moved in Port-au-Prince. The southern blue helmets are the first to arrive because they were already there.")],
       [O(("Mandar todo lo que vuele", "Send everything that flies"), money(-0.9) + " add_political_power = 37 " + integ(3) + " if = { limit = { country_exists = HAI } HAI = { " + money(0.9) + " add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } } " + influence("ROOT", "HAI", 7.3) + " }", "base = 80"),
        O(("Ya hicimos bastante", "We have done enough"), "add_political_power = -11", "base = 10")], pic="GFX_report_event_Terremoto_2009")

    # ---------------------------------------------------------------- oddities
    ev(100, ("¿De quién es el mate?", "Whose Is the Mate?"),
       ("Una denominación de origen para la yerba. Misiones manda un tango, Rio Grande do Sul un gaúcho a caballo, Uruguay las estadísticas de consumo y Paraguay un termo con hielo y una frase: antes de ustedes ya lo tomaban los guaraníes. La Secretaría pide mediación urgente.",
        "A designation of origin for yerba mate. Misiones sends a tango, Rio Grande do Sul a gaúcho on horseback, Uruguay its consumption statistics, and Paraguay a flask of ice and one line: the Guaraní drank it before any of you. The Secretariat requests urgent mediation."),
       [O(("Es de todos: marca MERCOSUR", "It belongs to all: a MERCOSUR brand"), "add_political_power = 7 " + integ(5), "base = 60"),
        O(("Es nuestro y no se discute", "It is ours, end of discussion"), "add_stability = 0.017 " + integ(-5), "base = 25"),
        O(("Lo que digan los guaraníes", "Whatever the Guaraní say"), "add_stability = 0.007 if = { limit = { country_exists = PAR NOT = { tag = PAR } } PAR = { add_stability = 0.023 add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } } }", "base = 15")], pic="GFX_brazilian_nativers")
    ev(101, ("Los Gauchos de la caja fuerte", "The Gauchos in the Safe"),
       ("Al mudar el tesoro del Banco Central aparece una caja lacrada de 1987: billetes de prueba del Gaucho, la moneda que Argentina y Brasil inventaron y nunca usaron. Un coleccionista suizo ofrece una fortuna. Un historiador llora.",
        "While moving the Central Bank's vault a sealed box from 1987 turns up: test notes of the Gaucho, the currency Argentina and Brazil invented and never used. A Swiss collector offers a fortune. A historian is crying."),
       [O(("Al museo del bloque", "To the bloc's museum"), "add_political_power = 13 " + integ(6), "base = 60"),
        O(("Vender la caja", "Sell the box"), money(0.23) + " " + integ(-2), "base = 20"),
        O(("Usarlos de modelo: hagámosla en serio", "Use them as a model: let us do it for real"), "set_global_flag = mdr_mer_gaucho_found " + integ(4), "base = 20",
          tt=("La moneda común tendrá 11 puntos más de apoyo en cada voto.", "The common currency gets 11 more points of support in every vote."))], pic="GFX_report_event_Money_ITA_1",
       comment="Rarity: only once, needs local currency payments.")
    ev(102, ("El galpón de Ciudad del Este", "The Warehouse in Ciudad del Este"),
       ("El Comando de la Triple Frontera abrió un galpón de «repuestos de licuadora»: fusiles con la numeración limada. Uno conserva tres cifras y son de un arsenal nuestro.",
        "The Tri-Border Command opened a warehouse of blender parts: rifles with the serial numbers filed off. One still shows three digits, and they belong to one of our own arsenals."),
       [O(("Investigar hasta el final", "Investigate to the end"), "add_political_power = -37 decrease_corruption = yes " + integ(3), "base = 50"),
        O(("Cambiar al jefe del arsenal y listo", "Replace the head of the arsenal and be done"), "add_political_power = -7 hidden_effect = { set_country_flag = mdr_scandal_hidden country_event = { id = mdr_scandal.2 days = 210 } }", "base = 50",
          tt=("El tema puede volver como escándalo.", "It may come back as a scandal."))], pic="GFX_report_event_Gun_Smuggling_1")
    ev(110, ("Tractores en los Campos Elíseos", "Tractors on the Champs-Élysées"),
       ("El MERCOSUR y la Unión Europea cerraron su acuerdo y los ganaderos franceses estacionaron el estiércol frente al ministerio. Un cartel dice, con buena letra: la carne viaja 11.000 kilómetros, la bronca llega antes.",
        "MERCOSUR and the European Union have closed their deal, and French cattle farmers have parked their manure outside the ministry. One banner reads, in fine handwriting: the beef travels 11,000 kilometres, the anger gets here first."),
       [O(("Votar en contra y perder con honor", "Vote against and lose with honour"), "add_political_power = -19 add_stability = 0.013", "base = 80"),
        O(("Apoyarlo a cambio de salvaguardas", "Support it in exchange for safeguards"), money(1.7) + " add_stability = -0.031 for_each_scope_loop = { array = global.mercosur_member_state add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } }", "base = 20")], pic="GFX_fire_the_farmer")
    # ---------------------------------------------------------------- bank and currency
    ev(120, ("El socio que no paga", "The Partner Who Does Not Pay"),
       ("Vence la cuota del Banco del Sur y el tesoro está seco. El gerente llamó dos veces. La segunda, muy amable, preguntó por la familia.",
        "The Bank of the South instalment is due and the treasury is dry. The manager has called twice. The second time, very kindly, he asked after the family."),
       [O(("Pagar como sea", "Pay, whatever it takes"), "add_political_power = -31 add_stability = -0.013 " + breach(-1), "base = 50"),
        O(("Refinanciar: más plazo, más interés", "Refinance: more time, more interest"), "add_to_variable = { mdr_mer_debt = 0.37 } add_political_power = -11", "base = 40"),
        O(("No pagar", "Do not pay"), "hidden_effect = { mdr_mer_default = yes }", "base = 10 modifier = { factor = 3 has_active_mission = bankruptcy_incoming_collapse }",
          tt=("Borramos la deuda, sumamos 3 incumplimientos y el banco pierde ese capital.", "We wipe the debt, add 3 breaches, and the bank loses that capital."))], pic="GFX_report_event_Mazzette")
    ev(121, ("Contagio", "Contagion"),
       ("Un socio de la moneda común quebró, y la corrida no pide pasaporte. En las casas de cambio de Montevideo, Asunción y Porto Alegre las colas dan la vuelta a la manzana.",
        "A partner in the common currency has gone broke, and a bank run needs no passport. At the exchange houses of Montevideo, Asunción and Porto Alegre the queues go around the block."),
       [O(("Rescatarlo entre todos", "Bail it out together"), money(-1.9) + " " + integ(3), "base = 60"),
        O(("Que cada uno pague lo suyo", "Everyone pays their own way"), "add_timed_idea = { idea = mdr_mer_contagion days = 270 } " + integ(-5), "base = 40")], pic="GFX_report_event_Closed_Shop")
