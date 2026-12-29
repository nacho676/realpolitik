"""Ultimatums reales de la historia, en los dos inicios (25 de diciembre de 2026). El de Rusia y Ucrania esta en make_2020_after.py.

Una fila por ultimatum en ROWS: quien lo manda, a quien, fecha, condiciones, lo que hizo la historia y que pasa si se acepta. Los dos lados eligen; la IA hace siempre lo
que paso. Solo con la regla de acontecimientos historicos. Si se rechaza y hay un jugador en alguno de los dos lados, el que lo mando recibe una justificacion de guerra
(entre dos IA no: esas guerras no pasaron o las hace otro sistema). La exigencia de diciembre de 2026 a Cuba sale de prensa con fuentes anonimas y no tiene desenlace.
Escribe events/mdr_hul_events.txt, common/scripted_effects/mdr_hul.txt, common/on_actions/mdr_hul_on_actions.txt, common/ideas/mdr_hul_ideas.txt y los textos.
    python herramientas/make_ultimatos_historicos.py      (despues, anotar_eventos.py y make_diag_opciones.py)
"""
from datetime import date, timedelta
from mdr_gen import HIST, O, Mod

m = Mod("mdr_hul", "make_ultimatos_historicos.py")
YES, NO = "base = 100", "base = 0"
G = "gfx/leaders/generic_politicians/"
def op(a, b, mod): return f"{a} = {{ add_opinion_modifier = {{ target = {b} modifier = {mod} }} }} "
def leader(name, pic, ideo, traits=""): return f'kill_country_leader = yes create_country_leader = {{ name = "{name}" picture = "{pic}" ideology = {ideo} traits = {{ {traits} }} }} '
def pop(i, v): return f"set_temp_variable = {{ party_index = {i} }} set_temp_variable = {{ party_popularity_increase = {v} }} set_temp_variable = {{ temp_outlook_increase = {v} }} change_relative_party_popularity = yes "
def govern(i, votes=0): return f"set_temp_variable = {{ disable_elections = {1 - votes} }} set_temp_variable = {{ rul_party_temp = {i} }} change_ruling_party_effect = yes "
def rules(name): return f'has_country_leader = {{ name = "{name}" ruling_only = yes }}'

m.idea("mdr_hul_oil", "embargo", {"stability_factor": -0.07, "production_speed_buildings_factor": -0.13, "industrial_capacity_factory": -0.11, "political_power_factor": -0.07},
       "Bloqueo petrolero", "Oil Blockade", "Ningún tanquero quiere pagar el arancel ni perder el barco. Hay apagones de veinte horas y los camiones de basura no tienen con qué salir.",
       "No tanker wants to pay the tariff or lose the ship. Blackouts last twenty hours and the rubbish trucks have nothing to run on.")

# id, sender, target, date, extra conditions, does history accept?, sender's event (title, text, yes, no), target's event (title, text, accept, reject), what accepting does (scope: target),
# its tooltip, picture, headline when it is sent, headline when it is accepted
ROWS = [
 dict(i="tal", s="USA", t="TAL", d="2001.9.21", yields=False, cond="USA = { has_country_flag = USA_wot_attack_occurred } NOT = { USA = { has_country_flag = USA_wot_enduring_freedom } }", pic="GFX_USA_War_On_Terrorism",
  se=(("Entréguenlo", "Hand Him Over"), ("El presidente habla esta noche ante el Congreso. El borrador le exige al Talibán que entregue a Osama bin Laden y cierre los campamentos, sin negociación. El Pentágono necesita dos semanas más.", "The president speaks to Congress tonight. The draft demands that the Taliban hand over Osama bin Laden and close the camps, with no negotiation. The Pentagon needs two more weeks."),
      ("Exigirlo ante todo el mundo.", "Demand it in front of the world."), ("Buscarlo sin hacer ruido.", "Look for him quietly.")),
  te=(("El huésped", "The Guest"), ("Los estadounidenses quieren a Bin Laden y quieren los campamentos cerrados. Es un huésped, y la costumbre manda protegerlo. Del otro lado de la frontera, Pakistán dejó de contestar el teléfono.", "The Americans want bin Laden and they want the camps closed. He is a guest, and custom says he must be protected. Across the border, Pakistan has stopped answering the phone."),
      ("Entregarlo.", "Hand him over."), ("No se entrega a un huésped.", "A guest is not handed over.")),
  ok="add_stability = -0.13 add_political_power = -110 " + op("USA", "TAL", "eased_border_tensions"), okt=("Estados Unidos no invade. Perdemos estabilidad: muchos combatientes no lo perdonan.", "The United States does not invade. We lose stability: many fighters will not forgive it."),
  news=(("El ultimátum al Talibán", "The Ultimatum to the Taliban"), ("Estados Unidos exige que el Talibán entregue a Osama bin Laden y cierre sus campamentos. «Entregarán a los terroristas o compartirán su destino», dice el presidente.", "The United States demands that the Taliban hand over Osama bin Laden and close his camps. They will hand over the terrorists or share their fate, the president says.")),
  nok=(("Bin Laden, entregado", "Bin Laden Handed Over"), ("Un avión sin marcas salió de Kandahar con el hombre más buscado del mundo. Los aviones estadounidenses que iban hacia allá dan la vuelta.", "An unmarked plane left Kandahar with the most wanted man in the world. The American aircraft on their way there turn back."))),
 dict(i="irq", s="USA", t="IRQ", d="2003.3.17", yields=False, cond="USA = { has_country_flag = USA_wot_attack_occurred } NOT = { USA = { has_country_flag = USA_wot_iraqi_freedom } } NOT = { USA = { has_country_flag = mdr_gore_no_iraq } } IRQ = { " + rules("Saddam Hussein") + " }", pic="GFX_america_and_iraq",
  se=(("Cuarenta y ocho horas", "Forty-Eight Hours"), ("La segunda resolución no va a salir. Las divisiones están en Kuwait y el calor llega en abril. El discurso le da a Sadam Huseín y a sus hijos dos días para irse de Irak.", "The second resolution will not pass. The divisions are in Kuwait and the heat comes in April. The speech gives Saddam Hussein and his sons two days to leave Iraq."),
      ("Leer el discurso.", "Read the speech."), ("Darles más tiempo a los inspectores.", "Give the inspectors more time.")),
  te=(("Dos días para irse", "Two Days to Leave"), ("El presidente estadounidense lo dijo por televisión: Sadam y sus hijos tienen cuarenta y ocho horas para salir del país. Baréin ofrece una casa. En palacio nadie se anima a mencionarla.", "The American president said it on television: Saddam and his sons have forty-eight hours to leave the country. Bahrain offers a house. In the palace nobody dares to mention it."),
      ("Aceptar el exilio.", "Accept exile."), ("Esperarlos en Bagdad.", "Wait for them in Baghdad.")),
  gov=(22, "Military Council"), ok=govern(22) + leader("Military Council", G + "middleeast_007.dds", "Nat_Autocracy") + pop(22, 0.23) + "add_stability = -0.17 add_political_power = -130 " + op("USA", "IRQ", "eased_border_tensions"), okt=("Cae Sadam Huseín, el partido Baaz deja el gobierno y manda un consejo militar. No hay invasión.", "Saddam Hussein falls, the Ba'ath Party leaves government and a military council takes over. There is no invasion."),
  news=(("Dos días para Sadam", "Two Days for Saddam"), ("Estados Unidos le da cuarenta y ocho horas a Sadam Huseín y a sus hijos para dejar Irak. Los inspectores de la ONU hacen las valijas. En Bagdad se vacían las panaderías.", "The United States gives Saddam Hussein and his sons forty-eight hours to leave Iraq. The UN inspectors pack their bags. In Baghdad the bakeries sell out.")),
  nok=(("Sadam se va", "Saddam Leaves"), ("Un avión con cuatro ministros y muchas cajas aterrizó en Baréin. En Bagdad unos bailan y otros buscan armas. Las divisiones de Kuwait se quedan donde están.", "A plane with four ministers and many boxes landed in Bahrain. In Baghdad some people dance and others look for weapons. The divisions in Kuwait stay where they are."))),
 dict(i="syr", s="USA", t="SYR", d="2013.9.9", yields=True, cond="has_global_flag = GLOBAL_syrian_civil_war_started SYR = { " + rules("Bashar Al Assad") + " }", pic="GFX_news_damascus_spring",
  se=(("La línea roja", "The Red Line"), ("El gas sarín mató a cientos de personas en Guta mientras dormían. Hay cinco destructores en el Mediterráneo. En Londres le preguntaron al secretario de Estado qué podría evitar el ataque, y contestó que entregar todas las armas químicas en una semana.", "Sarin gas killed hundreds of people in Ghouta as they slept. There are five destroyers in the Mediterranean. In London the secretary of state was asked what could prevent the strike, and answered: handing over every chemical weapon within a week."),
      ("Convertirlo en una oferta.", "Turn it into an offer."), ("Fue solo una frase.", "It was only a remark.")),
  te=(("Una semana para entregarlas", "A Week to Hand Them Over"), ("Estados Unidos no ataca si entregamos las armas químicas. Moscú, que nos defiende en todo, esta vez dice que es buena idea.", "The United States will not strike if we hand over the chemical weapons. Moscow, which defends us in everything, says this time that it is a good idea."),
      ("Firmar la convención y entregarlas.", "Sign the convention and hand them over."), ("Qué armas químicas.", "What chemical weapons.")),
  ok="add_stability = -0.02 add_political_power = -40 ", okt=("Entregamos el arsenal químico. No hay bombardeos.", "We hand over the chemical arsenal. There are no strikes."),
  news=(("Una frase en Londres", "A Remark in London"), ("Estados Unidos dice que Siria puede evitar el bombardeo si entrega todas sus armas químicas en una semana. Rusia le toma la palabra el mismo día.", "The United States says Syria can avoid being bombed if it hands over all its chemical weapons within a week. Russia takes it at its word the same day.")),
  nok=(("Siria entrega el gas", "Syria Hands Over the Gas"), ("Damasco firma la convención y los inspectores empiezan a cargar bidones en un barco danés. La guerra sigue, con todo lo demás.", "Damascus signs the convention and inspectors begin loading drums onto a Danish ship. The war goes on, with everything else."))),
 dict(i="gam", s="SEN", t="GAM", d="2017.1.19", yields=True, cond="GAM = { " + rules("Yahya Jammeh") + " }", pic="GFX_african_treaty",
  se=(("El vecino que no se va", "The Neighbour Who Will Not Leave"), ("Yahya Jammeh perdió la elección, lo admitió por televisión y una semana después cambió de idea. El ganador juró en la embajada de Gambia en Dakar. Las tropas de la región esperan en la frontera de Gambia.", "Yahya Jammeh lost the election, admitted it on television and changed his mind a week later. The winner was sworn in at The Gambia's embassy in Dakar. The region's troops are waiting on the Gambian border."),
      ("Que se vaya o entramos.", "He leaves or we go in."), ("Es un asunto de Gambia.", "It is Gambia's business.")),
  te=(("Los tanques en la frontera", "Tanks on the Border"), ("El jefe del Ejército dice que sus hombres no van a pelear por un problema político. Guinea y Mauritania mandaron a sus presidentes con un avión. Hay lugar para los autos.", "The head of the army says his men will not fight over a political problem. Guinea and Mauritania have sent their presidents with a plane. There is room for the cars."),
      ("Subir al avión.", "Board the plane."), ("Mil millones de años más.", "A billion more years.")),
  gov=(2, "Adama Barrow"), ok=govern(2, 1) + leader("Adama Barrow", "gfx/leaders/GAM/Adama_Barrow.dds", "liberalism") + pop(2, 0.17) + "add_stability = 0.07 ", okt=("Jammeh se exilia y asume Adama Barrow.", "Jammeh goes into exile and Adama Barrow takes office."),
  news=(("Ultimátum a Gambia", "Ultimatum to The Gambia"), ("Senegal y sus vecinos le dan a Yahya Jammeh un último plazo para dejar el poder que perdió en las urnas. Miles de turistas hacen fila en el aeropuerto de Banjul.", "Senegal and its neighbours give Yahya Jammeh a final deadline to leave the power he lost at the polls. Thousands of tourists queue at Banjul airport.")),
  nok=(("Jammeh se va", "Jammeh Leaves"), ("Después de veintidós años, Yahya Jammeh sube a un avión hacia Guinea Ecuatorial. Las tropas senegalesas entran entre aplausos.", "After twenty-two years, Yahya Jammeh boards a plane for Equatorial Guinea. Senegalese troops enter to applause."))),
 dict(i="ngr", s="NIG", t="NGR", d="2023.7.30", yields=False, cond="NGR = { check_variable = { ruling_party = 22 } }", pic="GFX_africa_niger_military",
  se=(("Una semana", "One Week"), ("Cuatro días después del golpe en Niamey, los presidentes de la región están en Abuya. Piden que el presidente Bazoum vuelva a su puesto en siete días. La frase «uso de la fuerza» entró en el comunicado por un voto.", "Four days after the coup in Niamey, the region's presidents are in Abuja. They ask for President Bazoum to be back in office in seven days. The words use of force made it into the statement by one vote."),
      ("Darles siete días.", "Give them seven days."), ("Quitar esa frase.", "Take those words out.")),
  te=(("Siete días", "Seven Days"), ("Nigeria y sus aliados quieren que devolvamos el poder en una semana o van a entrar. Ya nos cortaron la luz. En el estadio de Niamey hay treinta mil personas gritando.", "Nigeria and its allies want us to give power back within a week or they will come in. They have already cut off our electricity. In the Niamey stadium there are thirty thousand people shouting."),
      ("Devolver el palacio.", "Give back the palace."), ("Cerrar el espacio aéreo.", "Close the airspace.")),
  gov=(3, "Mohamed Bazoum"), ok=govern(3, 1) + leader("Mohamed Bazoum", "gfx/leaders/NGR/Mohamed_Bazoum.dds", "socialism") + pop(3, 0.19) + "add_stability = -0.05 ", okt=("La junta se va y vuelve el presidente Bazoum.", "The junta leaves and President Bazoum returns."),
  news=(("Ultimátum a la junta de Níger", "Ultimatum to Niger's Junta"), ("Los países de África Occidental le dan una semana a la junta para devolver el poder y no descartan la fuerza. Mali y Burkina Faso avisan que lo tomarían como una guerra contra ellos.", "West African states give the junta one week to return power and do not rule out force. Mali and Burkina Faso warn that they would take it as a war against them.")),
  nok=(("Bazoum vuelve", "Bazoum Returns"), ("Los generales abrieron las puertas del palacio. El presidente salió en pijama y pidió su corbata.", "The generals opened the palace gates. The president came out in his pyjamas and asked for his tie."))),
 dict(i="per", s="USA", t="PER", d="2025.3.12", yields=False, cond="", pic="GFX_iranian_american_flag",
  se=(("Una carta para Jamenei", "A Letter for Khamenei"), ("La lleva un enviado de los Emiratos. Propone un acuerdo nuevo sobre el programa nuclear y pone un plazo de dos meses. Si no, dice, hay otras formas de resolverlo.", "An Emirati envoy is carrying it. It proposes a new deal on the nuclear programme and sets a two-month deadline. Otherwise, it says, there are other ways to solve it."),
      ("Mandarla.", "Send it."), ("Seguir solo con las sanciones.", "Carry on with sanctions alone.")),
  te=(("Dos meses", "Two Months"), ("La carta es amable en la primera página y no tanto en la segunda. Quieren un acuerdo nuevo, rápido, y con menos centrifugadoras. Desde 2018 nadie en Teherán cree en una firma estadounidense.", "The letter is polite on the first page and less so on the second. They want a new deal, soon, and with fewer centrifuges. Since 2018 nobody in Tehran believes in an American signature."),
      ("Apagar las centrifugadoras.", "Switch off the centrifuges."), ("Hablar, pero sin apagarlas.", "Talk, but keep them running.")),
  ok="add_stability = -0.07 add_political_power = -90 " + "".join(f"{s} = {{ if = {{ limit = {{ is_owned_by = PER enrichment_facility > 0 }} remove_building = {{ type = enrichment_facility level = 1 }} }} }} " for s in (976, 1144)) + op("USA", "PER", "eased_border_tensions"),
  okt=("Perdemos dos plantas de enriquecimiento. No habrá guerra en junio de 2025 ni en febrero de 2026.", "We lose two enrichment plants. There will be no war in June 2025 or February 2026."),
  news=(("Dos meses para Irán", "Two Months for Iran"), ("Estados Unidos le manda una carta al líder supremo con un plazo de dos meses para un nuevo acuerdo nuclear. Teherán contesta que con amenazas no se negocia, y después negocia en Omán.", "The United States sends the supreme leader a letter with a two-month deadline for a new nuclear deal. Tehran replies that it does not negotiate under threat, and then negotiates in Oman.")),
  nok=(("Irán apaga las centrifugadoras", "Iran Switches Off the Centrifuges"), ("Los inspectores ponen los precintos en Natanz y en Fordo. En Israel nadie lo celebra. El petróleo baja cuatro dólares en una tarde.", "Inspectors put the seals on Natanz and Fordow. In Israel nobody celebrates. Oil falls four dollars in an afternoon."))),
 dict(i="ven", s="USA", t="VEN", d="2025.11.21", yields=False, cond="VEN = { " + rules("Nicolás Maduro") + " }", pic="GFX_venez_carac",
  se=(("Una llamada a Caracas", "A Call to Caracas"), ("Maduro está del otro lado de la línea. La oferta es simple: se va ahora, con su familia, a donde quiera. Hay quince mil soldados en el Caribe para que la oferta se entienda.", "Maduro is on the other end of the line. The offer is simple: he leaves now, with his family, for wherever he likes. There are fifteen thousand troops in the Caribbean to make the offer clear."),
      ("Darle una semana.", "Give him a week."), ("Colgar.", "Hang up.")),
  te=(("Una semana para salvarse", "A Week to Save Yourself"), ("El estadounidense no gritó. Dijo que podemos salvarnos nosotros y a los nuestros si salimos del país ahora. Pedimos una amnistía y contestó que no era una negociación.", "The American did not shout. He said we can save ourselves and our people if we leave the country now. We asked for an amnesty and he said it was not a negotiation."),
      ("Aceptar el salvoconducto.", "Accept safe passage."), ("De aquí no me saca nadie.", "Nobody is getting me out of here.")),
  gov=(2, "Edmundo González"), ok=govern(2, 1) + leader("Edmundo González", G + "latin_004.dds", "liberalism") + pop(2, 0.31) + "add_stability = -0.06 " + op("USA", "VEN", "eased_border_tensions"), okt=("Maduro se exilia y gobierna la oposición. No hay operación en enero.", "Maduro goes into exile and the opposition takes office. There is no operation in January."),
  news=(("Ultimátum a Maduro", "Ultimatum to Maduro"), ("Según la prensa, Estados Unidos le ofreció a Nicolás Maduro salir a salvo con su familia si renunciaba de inmediato. Pidió una amnistía y no hubo acuerdo. Washington da por cerrado el cielo de Venezuela.", "According to the press, the United States offered Nicolás Maduro safe passage with his family if he resigned at once. He asked for an amnesty and there was no deal. Washington declares Venezuela's skies closed.")),
  nok=(("Maduro deja Caracas", "Maduro Leaves Caracas"), ("El avión salió de noche, sin luces. A la mañana Edmundo González entró en Miraflores y encontró las computadoras sin disco.", "The plane left at night with its lights off. In the morning Edmundo González walked into Miraflores and found the computers without their hard drives."))),
 dict(i="cub", s="USA", t="CUB", d="2026.1.30", yields=False, cond="CUB = { " + rules("Miguel Díaz-Canel") + " }", pic="GFX_hard_choice_cuba",
  se=(("Ni una gota para Cuba", "Not a Drop for Cuba"), ("Sin el petróleo de Venezuela, la isla tiene para tres semanas. La orden pone aranceles a cualquier país que le venda. El mensaje a La Habana es que haga un trato antes de que sea tarde.", "Without Venezuela's oil the island has enough for three weeks. The order puts tariffs on any country that sells to it. The message to Havana is to make a deal before it is too late."),
      ("Firmar la orden.", "Sign the order."), ("Dejar el embargo como está.", "Leave the embargo as it is.")),
  te=(("Antes de que sea tarde", "Before It Is Too Late"), ("Washington quiere un trato, pero no dice cuál. Se habla de puertos, de minas y de hoteles. El último tanquero dio la vuelta ayer, a la vista del Malecón.", "Washington wants a deal, but does not say which. There is talk of ports, mines and hotels. The last tanker turned back yesterday, within sight of the Malecón."),
      ("Abrir los puertos y las minas.", "Open the ports and the mines."), ("Resistir.", "Resist.")),
  ok="add_stability = -0.05 add_political_power = -90 set_temp_variable = { percent_change = 11 } set_temp_variable = { tag_index = USA.id } set_temp_variable = { influence_target = CUB.id } change_influence_percentage = yes " + op("USA", "CUB", "eased_border_tensions"),
  okt=("No hay bloqueo petrolero, y Estados Unidos gana influencia en Cuba.", "There is no oil blockade, and the United States gains influence in Cuba."), bad="add_timed_idea = { idea = mdr_hul_oil days = 730 }", badt=("Dos años de bloqueo petrolero.", "Two years of oil blockade."),
  news=(("Cuba se queda sin petróleo", "Cuba Runs Out of Oil"), ("Estados Unidos castiga con aranceles a quien le venda petróleo a Cuba. Hay apagones de veinte horas. La Habana dice que puede hablar de todo, menos de quién gobierna.", "The United States punishes with tariffs anyone who sells oil to Cuba. Blackouts last twenty hours. Havana says it can talk about anything except who governs.")),
  nok=(("Un trato con La Habana", "A Deal with Havana"), ("Cuba abre puertos y minas a empresas estadounidenses, y los tanqueros vuelven a entrar en la bahía. Nadie en ninguna de las dos orillas explica bien qué se firmó.", "Cuba opens ports and mines to American companies, and tankers enter the bay again. Nobody on either shore quite explains what was signed."))),
 dict(i="cub2", s="USA", t="CUB", d="2026.12.11", yields=False, cond="CUB = { " + rules("Miguel Díaz-Canel") + " } NOT = { has_global_flag = mdr_hul_ok_cub }", pic="GFX_important_decision_cuba",
  se=(("Tres asientos a Turquía", "Three Seats to Turkey"), ("Los asesores proponen repetir la oferta de Caracas: exilio en Turquía para el presidente cubano y para los Castro, o lo mismo que le pasó a Maduro. China avisa que no se quedaría mirando.", "Advisers propose repeating the Caracas offer: exile in Turkey for the Cuban president and the Castros, or the same thing that happened to Maduro. China warns that it would not stand by."),
      ("Hacer la oferta.", "Make the offer."), ("Seguir solo con el bloqueo.", "Carry on with the blockade alone.")),
  te=(("La oferta de Estambul", "The Istanbul Offer"), ("Nos ofrecen una casa en el Bósforo y un avión. La otra opción no la dijeron, pero todos vimos las imágenes de Caracas.", "They are offering us a house on the Bosphorus and a plane. They did not say what the other option was, but we all saw the pictures from Caracas."),
      ("Subir al avión.", "Board the plane."), ("Aquí no se rinde nadie.", "Nobody surrenders here.")),
  gov=(18, "Transition Council"), ok=govern(18, 1) + leader("Transition Council", G + "latin_003.dds", "neutral_Social") + pop(18, 0.27) + "add_stability = -0.11 add_political_power = -90 if = { limit = { has_idea = mdr_hul_oil } remove_ideas = mdr_hul_oil } " + op("USA", "CUB", "eased_border_tensions"),
  okt=("El presidente se exilia, el Partido Comunista deja el gobierno a un consejo de transición y termina el bloqueo petrolero.", "The president goes into exile, the Communist Party hands government to a transition council and the oil blockade ends."),
  news=(("Exilio o lo de Maduro", "Exile, or Maduro's Fate"), ("La prensa estadounidense, con fuentes que no da a conocer, dice que Washington le ofreció al presidente cubano exiliarse en Turquía. La Habana contesta que son fábulas.", "The American press, citing unnamed sources, says Washington offered Cuba's president exile in Turkey. Havana replies that these are fables.")),
  nok=(("Cambio en La Habana", "Change in Havana"), ("Miguel Díaz-Canel dejó la isla. Un consejo que nadie eligió promete orden, luz y conversaciones, en ese orden.", "Miguel Díaz-Canel has left the island. A council that nobody elected promises order, electricity and talks, in that order."))),
]

USED = ("tal", "irq", "per", "cub")      # read elsewhere: mdr_wot_push.txt, guerras_2026.py and the second one to Cuba
eff = """# Scope of the target (ROOT): it refused. A war goal only if a player is on one of the two sides: between two AI, history goes its own way.
"""
days = ""
for k, r in enumerate(ROWS):
    i, S, T = r["i"], r["s"], r["t"]; n = 10 * (k + 1)
    y, mo, d = map(int, r["d"].split("."))
    end = date(y, mo, d) + timedelta(days=40); end = f"{end.year}.{end.month}.{end.day}"
    pic = r["pic"]
    m.ev(n + 3, *r["news"], [O(("Tomamos nota.", "We take note."), ai="base = 1")], pic, news=True)
    m.ev(n + 4, *r["nok"], [O(("Tomamos nota.", "We take note."), ai="base = 1")], pic, news=True)
    human = "OR = { is_ai = no " + T + " = { is_ai = no } }"
    check = ""
    if "gov" in r:      # the change is real: party and leader, looked at a day later (revisar_logs.pl reads MDR DIAG lines)
        idx, who = r["gov"]
        check = f"{'' if r['yields'] or i == 'ngr' else 'set_country_flag = mdr_hul_new_gov'} country_event = {{ id = mdr_hul.{n + 5} days = 1 }}"
        m.ev(n + 5, hidden=True, imm=f'if = {{ limit = {{ mdr_diag_on = yes }} if = {{ limit = {{ check_variable = {{ ruling_party = {idx} }} has_country_leader = {{ name = "{who}" ruling_only = yes }} }} log = "MDR DIAG OK Ultimatums: {T} cambio de gobierno ([Root.GetLeader], partido [?ruling_party|0]) [GetDateText]" }} else = {{ log = "MDR DIAG FALLA Ultimatums: {T} no cambio de gobierno ([Root.GetLeader], partido [?ruling_party|0]) [GetDateText]" }} }}', comment=f"{T}, a day after giving in: is the new government really there?")
    eff += f"""mdr_hul_{i}_yes = {{ {r['ok']} {check} {'set_global_flag = mdr_hul_ok_' + i if i in USED else ''} news_event = {{ id = mdr_hul.{n + 4} hours = 8 }} }}
mdr_hul_{i}_no = {{ {r.get('bad', '')}
    {S} = {{ if = {{ limit = {{ {human} NOT = {{ has_wargoal_against = {T} }} }} create_wargoal = {{ type = topple_government target = {T} expire = 181 }} }} country_event = {{ id = mdr_hul.{n + 2} hours = 6 }} }} }}
"""
    st, sd, sy, sn = r["se"]; tt, td, ty, tn = r["te"]
    m.ev(n, st, sd, [O(sy, f"add_political_power = -20 {T} = {{ country_event = {{ id = mdr_hul.{n + 1} hours = 6 }} }} hidden_effect = {{ news_event = {{ id = mdr_hul.{n + 3} hours = 12 }} }}", YES,
                       tt=("El otro país elige. Si se niega, tendremos una justificación de guerra.", "The other country chooses. If it refuses, we will have a justification for war.")),
                     O(sn, "add_political_power = 30", NO)], pic)
    bad = r.get("badt", ("", ""))
    m.ev(n + 1, tt, td, [O(ty, f"hidden_effect = {{ mdr_hul_{i}_yes = yes }}", YES if r["yields"] else NO, tt=r["okt"]),
                         O(tn, f"add_war_support = 0.05 hidden_effect = {{ mdr_hul_{i}_no = yes }}", NO if r["yields"] else YES,
                           tt=((bad[0] + " Pueden atacarnos.").strip(), (bad[1] + " They may attack us.").strip()))], pic)
    m.ev(n + 2, ("Dijeron que no", "They Said No"), ("El plazo pasó y del otro lado no hubo ningún avión. La respuesta llegó por la televisión, para que la viera todo el mundo.", "The deadline passed and there was no plane on the other side. The answer came on television, for everyone to see."),
         [O(("Todas las opciones siguen sobre la mesa.", "Every option remains on the table."), "add_political_power = 10", "base = 1", tt=("Tenemos una justificación de guerra por medio año.", "We have a justification for war for half a year."))], pic)
    # An AI that sends to another AI does what happened; a player gets the event in time to choose.
    days += f"""if = {{ limit = {{ NOT = {{ has_global_flag = mdr_hul_s_{i} }} date > {r['d']} date < {end} }}
    set_global_flag = mdr_hul_s_{i}
    if = {{ limit = {{ country_exists = {S} country_exists = {T} {S} = {{ is_subject = no has_civil_war = no NOT = {{ has_war_with = {T} }} NOT = {{ is_in_faction_with = {T} }} }} {T} = {{ is_subject = no }} {r['cond']} }}
        {S} = {{ country_event = {{ id = mdr_hul.{n} hours = 1 }} }} }}
    else = {{ if = {{ limit = {{ mdr_diag_on = yes }} log = "[GetDateText]: MDR ULTIMATUM {i}: no se dan las condiciones" }} }}
}}
"""
m.write("common/scripted_effects/mdr_hul.txt", "# Real ultimatums of history: the two sides choose, the AI does what happened (make_ultimatos_historicos.py).\n" + eff
        + f"# World scope inside a country, once a day: {len(ROWS)} date checks.\nmdr_hul_daily = {{ if = {{ limit = {{ {HIST} }}\n" + days + "} }")
m.write("common/on_actions/mdr_hul_on_actions.txt", "on_actions = { on_daily_USA = { effect = { mdr_hul_daily = yes } } }")
m.write_events("mdr_hul_events"); m.write_ideas("mdr_hul_ideas"); m.write_loc("mdr_hul")
m.check_sprites()
print(len(ROWS), "ultimatums,", len(m.events), "eventos")
