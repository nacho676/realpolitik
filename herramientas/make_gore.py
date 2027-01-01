"""La eleccion de Estados Unidos de 2000 y la presidencia de Al Gore (28 de diciembre de 2026). Solo en el inicio de 2000.

- Florida: `mdr_fl` es la probabilidad (0 a 100) de que gane Gore. La suben la campana, el recuento, Miami y el alegato ante la Corte. Con la IA el
  resultado ya esta decidido (mdr_gore_pick): Bush con acontecimientos historicos, o lo que diga la regla mdr_rule_usa_2000. MD no cuenta ese voto
  (marca generic_election_killswitch, solo esa semana) y el cambio de presidente es el 20 de enero de 2001.
- Gore: balance de la presidencia (`mdr_gore_rec`, 0 a 100) y votos del Senado para Kioto (`mdr_gore_votes`, hacen falta 67).
- 11-S: el memorando de Clarke es una pista mas de mdr_911.txt. Si el ataque ocurre, Gore elige la respuesta; mdr_gore_no_afg y mdr_gore_no_iraq frenan
  mdr_wot_push.txt, los ultimatums (make_ultimatos_historicos.py) y las decisiones de MD ("War on Terror.txt", actualizar_decisiones.py).
- Votos siguientes: mdr_gore_election_target, llamado por mdr_ai_election_target (make_ai_elections.py) cuando existe la marca mdr_gore_path.
Genera mdr_gore* y mdr_diag_gore* (no editar a mano). Despues: anotar_eventos.py y make_diag_opciones.py.
    python herramientas/make_gore.py
"""
from mdr_gen import DYN, HIST, O, Mod, influence

m = Mod("mdr_gore", "make_gore.py")
YES = "base = 100"
AIG = "has_global_flag = mdr_gore_ai"          # this AI game goes to Gore
CF = lambda f: f"has_country_flag = {f}"
SET = lambda *f: " ".join(f"set_country_flag = {x}" for x in f) + " "
N = lambda x: f"NOT = {{ {x} }}"
WG = "original_tag = USA has_country_flag = mdr_gore_president"
SADDAM = 'IRQ = { has_country_leader = { name = "Saddam Hussein" ruling_only = yes } }'
GORE = 'has_country_leader = { name = "Al Gore" ruling_only = yes }'
COP = "has_global_flag = GLOBAL_bin_laden_killed_or_captured"
TT = [0]


def T(rec=0, votes=0, fl=0):
    """Visible line plus the hidden change of the three counters."""
    TT[0] += 1
    es, en, eff = [], [], ""
    for v, var, a, b in ((fl, "mdr_fl", "Probabilidad de ganar Florida", "Chance of winning Florida"), (rec, "mdr_gore_rec", "Balance de la presidencia", "Record of the presidency"),
                         (votes, "mdr_gore_votes", "Votos en el Senado para Kioto", "Senate votes for Kyoto")):
        if v:
            c = "G" if v > 0 else "R"
            es.append(f"{a}: §{c}{v:+d}§!"); en.append(f"{b}: §{c}{v:+d}§!")
            eff += f"add_to_variable = {{ {var} = {v} }} clamp_variable = {{ var = {var} min = 0 max = 100 }} "
    m.loc(f"mdr_gore_tip_{TT[0]}", "\\n".join(es), "\\n".join(en))
    return f"custom_effect_tooltip = mdr_gore_tip_{TT[0]} hidden_effect = {{ {eff} }} "


# Never in scientific notation: round() wrote -7e-05, and the game may read it as -7.
def money(p): return f"set_temp_variable = {{ treasury_change = {{ value = gdp_total multiply = {f'{p / 100:.5f}'.rstrip('0')} }} }} modify_treasury_effect = yes "
def pop(i, v): return f"set_temp_variable = {{ party_index = {i} }} set_temp_variable = {{ party_popularity_increase = {v} }} set_temp_variable = {{ temp_outlook_increase = {v} }} change_relative_party_popularity = yes "
def op(a, b, k): return f"if = {{ limit = {{ country_exists = {a} country_exists = {b} }} {a} = {{ add_opinion_modifier = {{ target = {b} modifier = mdr_gore_{k} }} }} }} "
def both(a, b, k): return op(a, b, k) + op(b, a, k)
def pp(n): return f"add_political_power = {n} "
def stab(x): return f"add_stability = {x} "
def ev(n, when="hours = 2"): return f"country_event = {{ id = mdr_gore.{n} {when} }} "
def tidea(i, d): return f"add_timed_idea = {{ idea = {i} days = {d} }} "
def protest(n): return f"hidden_effect = {{ if = {{ limit = {{ has_variable = protest_strength NOT = {{ has_country_flag = disabled_protests_system }} }} add_to_variable = {{ protest_strength = {n} }} clamp_variable = {{ var = protest_strength min = 0 max = 100 }} }} }} "
def aq(threat=0, vis=0): return f"hidden_effect = {{ set_temp_variable = {{ wot_aq_threat_change = {threat} }} set_temp_variable = {{ wot_aq_visibility_change = {vis} }} wot_al_qaeda_shift = yes }} "
def intel(n): return f"set_temp_variable = {{ wot_aq_intel_change = {n} }} wot_al_qaeda_intel_gain = yes "
def news(n): return f"if = {{ limit = {{ NOT = {{ has_global_flag = mdr_gore_test }} }} news_event = {{ id = mdr_gore.{n} hours = 6 }} }} "
def ai(base, *mods): return f"base = {base} " + " ".join(f"modifier = {{ {x} }}" for x in mods)
SMALL_NO, SMALL_YES, MED_NO, MED_YES = (f"USA_congress_{a} = yes " for a in ("small_opposition", "small_support", "medium_opposition", "medium_support"))
def law(n): return f"hidden_effect = {{ set_temp_variable = {{ mdr_strat_target = {n} }} mdr_cli_set = yes }} "


# ================================================================ spirits
P = "production_speed_dockyard_factor"
m.idea("mdr_gore_contested", "cracked_usa", {"stability_factor": -0.037, "political_power_factor": -0.07}, "Presidente por un puñado de votos", "President by a Handful of Votes",
       "Medio país está seguro de que ganó el otro. Llevan la cuenta en los paragolpes de los autos.\\n§W--------------§!\\nVence solo a los 2 años, o antes si Gore suma a un republicano al gabinete.",
       "Half the country is sure the other man won. They keep count on the bumpers of their cars.\\n§W--------------§!\\nExpires after 2 years, or sooner if Gore brings a Republican into the cabinet.")
m.idea("mdr_gore_lockbox", "USA_capitol_building", {"interest_rate_multiplier_modifier": -0.07, "social_cost_multiplier_modifier": 0.05}, "La caja con candado", "The Lockbox",
       "El superávit de las jubilaciones no se toca: paga deuda. En la campaña lo repitió tantas veces que un programa cómico le puso música.\\n§W--------------§!\\nVence a los 4 años.",
       "The pension surplus is not to be touched: it pays down debt. He said it so often on the trail that a comedy show set it to music.\\n§W--------------§!\\nExpires after 4 years.")
m.idea("mdr_gore_clean", "solar_energy", {"renewable_energy_gain_multiplier": 0.13, "mdr_pollution_factor": -0.03, "production_speed_buildings_factor": 0.017}, "Fondo de energía limpia", "Clean Energy Trust",
       "Créditos para techos solares en Arizona y molinos en Iowa. Los granjeros que alquilan el campo para un molino dejaron de hacer chistes sobre el presidente.\\n§W--------------§!\\nVence a los 4 años.",
       "Credits for solar roofs in Arizona and turbines in Iowa. The farmers who rent out a field for a turbine have stopped telling jokes about the president.\\n§W--------------§!\\nExpires after 4 years.")
m.idea("mdr_gore_turbines", "dutch_windmill_idea", {"renewable_energy_gain_multiplier": 0.07, "mdr_pollution_factor": -0.03}, "Turbinas estadounidenses", "American Turbines",
       "Llegaron con manuales de ochocientas páginas y un técnico de Iowa que aprende a usar palitos. Los ingenieros locales ya las desarmaron para ver cómo son por dentro.\\n§W--------------§!\\nVence a los 4 años.",
       "They came with eight-hundred-page manuals and a technician from Iowa who is learning to use chopsticks. The local engineers have already taken them apart to see what is inside.\\n§W--------------§!\\nExpires after 4 years.")
m.idea("mdr_gore_hybrid", "eco_factories", {"mdr_pollution_factor": -0.03, "industrial_capacity_factory": 0.013}, "El auto de ochenta millas", "The Eighty-Mile Car",
       "Detroit guardó tres prototipos híbridos en un depósito. Con la garantía federal, uno sale a la venta.\\n§W--------------§!\\nVence a los 5 años.",
       "Detroit had three hybrid prototypes under a tarpaulin. With a federal guarantee, one goes on sale.\\n§W--------------§!\\nExpires after 5 years.")
m.idea("mdr_gore_cafe", "generic_environment", {"mdr_pollution_factor": -0.07, "industrial_capacity_factory": -0.017}, "Cuarenta millas por galón", "Forty Miles per Gallon",
       "La norma obliga a todas las marcas. Las camionetas más grandes se venden ahora como maquinaria agrícola.\\n§W--------------§!\\nVence a los 5 años.",
       "The rule binds every maker. The largest pick-ups are now sold as farm machinery.\\n§W--------------§!\\nExpires after 5 years.")
m.idea("mdr_gore_oil_deal", "generic_oil", {"local_resources_oil_factor": 0.07, "mdr_pollution_factor": 0.03}, "Trato con los petroleros", "A Deal with Big Oil",
       "Permisos nuevos en el golfo de México a cambio de no pagar avisos contra Kioto. Ninguna de las dos partes lo va a contar en público.\\n§W--------------§!\\nVence a los 4 años.",
       "New leases in the Gulf of Mexico in exchange for no more advertisements against Kyoto. Neither side will mention it in public.\\n§W--------------§!\\nExpires after 4 years.")
m.idea("mdr_gore_limited", "USA_armyi", {"stability_factor": 0.03, "war_support_factor": 0.03, "personnel_cost_multiplier_modifier": 0.05}, "Una sola guerra", "One War Only",
       "La orden al Pentágono entra en una página: Afganistán, los que lo hicieron y los que los escondieron. Alguien preguntó por Irak y le devolvieron la hoja.\\n§W--------------§!\\nVence a los 3 años.",
       "The order to the Pentagon fits on one page: Afghanistan, those who did it and those who hid them. Someone asked about Iraq and was handed the page again.\\n§W--------------§!\\nExpires after 3 years.")
m.idea("mdr_gore_raids", "usa_cia", {"war_support_factor": -0.05, "police_cost_multiplier_modifier": 0.05, "stability_factor": 0.02}, "Guerra sin frente", "A War with No Front",
       "Drones, comandos y cuentas bancarias. No hay fotos para mostrar, y la oposición las pide todos los días.\\n§W--------------§!\\nVence a los 2 años.",
       "Drones, commandos and bank accounts. There are no pictures to show, and the opposition asks for them every day.\\n§W--------------§!\\nExpires after 2 years.")
m.idea("mdr_gore_pacific", "USA_navyi", {P: 0.07, "experience_gain_navy_factor": 0.07, "foreign_influence_modifier": 0.05}, "Mirar al Pacífico", "Eyes on the Pacific",
       "Un portaaviones más en Yokosuka, submarinos en Guam y visitas a países que hace años no recibían a nadie.\\n§W--------------§!\\nVence a los 4 años.",
       "One more carrier in Yokosuka, submarines in Guam and visits to countries nobody had called on in years.\\n§W--------------§!\\nExpires after 4 years.")
m.idea("mdr_gore_gulf", "USA_energyi", {"renewable_energy_gain_multiplier": 0.07, "local_resources_oil_factor": 0.03, "tax_gain_multiplier_modifier": -0.01}, "Menos petróleo del Golfo", "Less Oil from the Gulf",
       "Reservas llenas, etanol, trenes y un crudo mexicano que nadie quería. Cada barril saudí que no se compra se anuncia en conferencia de prensa.\\n§W--------------§!\\nVence a los 4 años.",
       "Full reserves, ethanol, trains and a Mexican crude nobody wanted. Every Saudi barrel not bought is announced at a press conference.\\n§W--------------§!\\nExpires after 4 years.")
m.idea("mdr_gore_marshall", "economic_road_idea", {"stability_factor": 0.07, "production_speed_buildings_factor": 0.13, "tax_gain_multiplier_modifier": 0.05}, "Plan para Kabul", "A Plan for Kabul",
       "Una ruta asfaltada de Kabul a Kandahar, maestras con sueldo y un ejército que cobra todos los meses. Estados Unidos paga y, esta vez, se queda a mirar la obra.\\n§W--------------§!\\nVence a los 3 años.",
       "A paved road from Kabul to Kandahar, teachers with a salary and an army paid every month. The United States foots the bill and, this time, stays to watch the work.\\n§W--------------§!\\nExpires after 3 years.")
m.idea("mdr_gore_fleet", "ties_with_china_and_usa", {P: 0.09, "personnel_cost_multiplier_modifier": 0.05}, "Responder con astilleros", "An Answer in Shipyards",
       "Si ellos miran al Pacífico, el Pacífico les va a devolver la mirada. Dalian trabaja de noche.\\n§W--------------§!\\nVence a los 4 años.",
       "If they are looking at the Pacific, the Pacific will look back. Dalian is working nights.\\n§W--------------§!\\nExpires after 4 years.")

# ================================================================ Florida
SCORE = ("\\n\\nProbabilidad de que gane Gore: §Y[?mdr_fl|0]%§!", "\\n\\nChance that Gore wins: §Y[?mdr_fl|0]%§!")
def D(es, en): return es + SCORE[0], en + SCORE[1]
GO = (f"{AIG} add = 1000",)
CONCEDE = SET("mdr_fl_bush") + "hidden_effect = { " + news(20) + "} "
m.loc("mdr_gore_bush_tt", "George W. Bush asume el 20 de enero de 2001.", "George W. Bush takes office on 20 January 2001.")
m.loc("mdr_gore_gore_tt", "Al Gore asume el 20 de enero de 2001 y se abre la categoría de decisiones §YLa presidencia de Al Gore§!.", "Al Gore takes office on 20 January 2001 and the decision category §YThe Presidency of Al Gore§! opens.")
BUSH_TT = "custom_effect_tooltip = mdr_gore_bush_tt "

m.ev(1, ("Las últimas tres semanas", "The Last Three Weeks"), D(
    "Bush y Gore están empatados y queda plata para un solo esfuerzo más. Tennessee es la tierra de Gore y la está perdiendo. En Florida, el estado tachó del padrón a miles de personas porque su nombre se parece al de un preso. Y el presidente Clinton, el mejor orador del partido, está en su casa esperando que alguien lo llame.",
    "Bush and Gore are tied and there is money for one more push. Tennessee is Gore's home and he is losing it. In Florida, the state has struck thousands of people off the rolls because their name looks like a convict's. And President Clinton, the best speaker in the party, is at home waiting for someone to call."),
    [O(("Demandar por el padrón de Florida.", "Sue over the Florida rolls."), pp(-57) + stab(-0.007) + T(fl=17), ai(10, *GO), "has_political_power > 57"),
     O(("Volver a casa: Tennessee.", "Go home: Tennessee."), pp(-43) + T(fl=11), ai(30), "has_political_power > 43"),
     O(("Llamar a Clinton.", "Call Clinton."), T(fl=6) + pop(1, 0.013), ai(10)),
     O(("La campaña sigue como está.", "The campaign stays as it is."), pp(11), ai(60))], "GFX_election_2000_bush_gore",
    comment="October 2000: the last push. Real life: Gore lost Tennessee, kept Clinton off the trail and nobody touched the purge list in time.")

m.ev(2, ("Florida", "Florida"), D(
    "A las ocho de la noche las cadenas le dieron Florida a Gore. A las diez se la sacaron. A las dos de la mañana se la dieron a Bush, Gore lo llamó para felicitarlo, y una hora después volvió a llamarlo para retirar la felicitación. Son 1.784 votos entre seis millones, y Florida decide quién es presidente.",
    "At eight in the evening the networks gave Florida to Gore. At ten they took it back. At two in the morning they gave it to Bush, Gore rang to congratulate him, and an hour later rang again to withdraw the congratulations. It is 1,784 votes out of six million, and Florida decides who is president."),
    [O(("Pedir que se cuente a mano todo el estado.", "Ask for a hand count of the whole state."), pp(-73) + stab(-0.017) + T(fl=23) + ev(3, "days = 14"), ai(10, *GO), "has_political_power > 73"),
     O(("Contar a mano en los cuatro condados que nos convienen.", "Hand-count the four counties that suit us."), pp(-31) + T(fl=6) + ev(3, "days = 14"), ai(90)),
     O(("Se terminó. Ganó Bush.", "It is over. Bush won."), BUSH_TT + CONCEDE, ai(0))], "GFX_election_day",
    imm="clr_country_flag = generic_election_killswitch",
    comment="8 November 2000. A full count of the state is what might have changed the result, the four counties would not have (NORC study, 2001).")

m.ev(3, ("Los hombres de corbata", "The Men in Ties"), D(
    "En el piso 18 de Miami, unos empleados levantan tarjetas perforadas contra la luz para ver si el agujero está del todo hecho. Afuera, un grupo de asesores republicanos de traje golpea los vidrios y grita que paren. La junta del condado pregunta si alguien los va a proteger.",
    "On the 18th floor in Miami, clerks hold punch cards up to the light to see if the hole went all the way through. Outside, a group of Republican staffers in suits bangs on the glass and shouts for them to stop. The county board asks whether anyone is going to protect them."),
    [O(("Mandar alguaciles federales. Se sigue contando.", "Send federal marshals. The count goes on."), pp(-43) + stab(-0.023) + T(fl=14) + ev(4, "days = 4"), ai(5, *GO), "has_political_power > 43"),
     O(("Que Miami deje de contar.", "Let Miami stop counting."), ev(4, "days = 4"), ai(95))], "GFX_politics_protest", comment="22 November 2000: Miami-Dade.")

m.ev(4, ("Quinientos treinta y siete", "Five Hundred and Thirty-Seven"), D(
    "La secretaria de Estado de Florida, que también dirigió la campaña de Bush en el estado, certifica el resultado un domingo a la noche: gana Bush por 537 votos. En algunas pizzerías entra más gente. Quedan miles de tarjetas que ninguna máquina pudo leer.",
    "Florida's secretary of state, who also co-chaired Bush's campaign in the state, certifies the result on a Sunday night: Bush wins by 537 votes. Some pizza parlours hold more people. There are thousands of cards no machine could read."),
    [O(("Impugnar ante la justicia de Florida.", "Contest it in the Florida courts."), pp(-23) + ev(5, "days = 13"), ai(100)),
     O(("Aceptarlo por el bien del país.", "Accept it for the good of the country."), stab(0.013) + BUSH_TT + CONCEDE, ai(0))], "GFX_USA_event_congress", comment="26 November 2000: the certification.")

m.ev(5, ("Nueve jueces", "Nine Justices"), D(
    "La Corte de Florida ordenó contar a mano las tarjetas de todo el estado. Al día siguiente, la Corte Suprema de Estados Unidos lo frenó por cinco votos a cuatro. El lunes hay audiencia. Nuestro abogado no usa cinturón ni apuntes y quiere saber qué va a defender.",
    "The Florida court ordered a hand count of the cards across the state. The next day the Supreme Court of the United States stopped it, five votes to four. There is a hearing on Monday. Our lawyer wears no belt and carries no notes, and wants to know what he is going to argue."),
    [O(("Una sola regla para todas las tarjetas.", "One single rule for every card."), pp(-37) + T(fl=19) + ev(6, "days = 3"), ai(10, *GO), "has_political_power > 37"),
     O(("Que es un asunto de Florida.", "That it is Florida's business."), T(fl=7) + ev(6, "days = 3"), ai(90))], "GFX_court", comment="9 December 2000: the stay.")

m.ev(6, hidden=True, imm=f"""if = {{ limit = {{ {N('OR = { ' + CF('mdr_fl_gore') + ' ' + CF('mdr_fl_bush') + ' }')} }}
    if = {{ limit = {{ is_ai = yes }}
        if = {{ limit = {{ {AIG} }} mdr_fl_win = yes }} else = {{ mdr_fl_lose = yes }}
    }} else = {{
        set_temp_variable = {{ mdr_fl_roll = random }} multiply_temp_variable = {{ mdr_fl_roll = 100 }}
        if = {{ limit = {{ check_variable = {{ mdr_fl_roll < mdr_fl }} }} mdr_fl_win = yes }} else = {{ mdr_fl_lose = yes }}
    }} }}""", comment="12 December 2000: the ruling. A player's odds are the number on screen; the AI's result was drawn before (mdr_gore_pick).")

m.ev(7, ("Bush contra Gore", "Bush v. Gore"), (
    "Una jueza cambió de idea entre la sopa y el postre, dicen los que saben. La Corte deja contar, con una sola regla y hasta el 18 de diciembre. Los empleados trabajan por turnos, con lupa. Cuando cierran la última caja, Gore gana Florida por 312 votos y, con Florida, la presidencia.",
    "One justice changed her mind between the soup and the dessert, say those who know. The Court lets the count go on, with one rule and until 18 December. The clerks work in shifts, with magnifying glasses. When the last box is closed, Gore has won Florida by 312 votes and, with Florida, the presidency."),
    [O(("Presidente electo Gore.", "President-elect Gore."), "custom_effect_tooltip = mdr_gore_gore_tt " + pop(2, 0.023), YES)], "GFX_al_gore")

m.ev(8, ("Bush contra Gore", "Bush v. Gore"), (
    "Cinco a cuatro. La Corte dice que los condados contaban con reglas distintas, que eso es injusto y que ya no hay tiempo para arreglarlo. El fallo aclara que sirve solamente para este caso. Bush es el presidente electo.",
    "Five to four. The Court says the counties were using different rules, that this is unfair and that there is no time left to fix it. The ruling notes that it applies to this case only. Bush is the president-elect."),
    [O(("Felicitarlo. Esta vez no lo volvemos a llamar.", "Congratulate him. This time we will not call back."), BUSH_TT + stab(0.013), ai(90)),
     O(("Acatarlo y no olvidarlo.", "Comply, and not forget."), BUSH_TT + stab(-0.013) + pop(2, 0.023), ai(10))], "GFX_george_w_bush")

# ================================================================ the first year
LOCK = tidea("mdr_gore_lockbox", 1461) + SET("mdr_gore_locked")
m.ev(10, ("20 de enero", "20 January"), (
    "Llueve en Washington. Gore jura, y a mitad de cuadra hay carteles que dicen que ganó el otro. Su compañero de fórmula dejó una banca en el Senado y el gobernador de Connecticut, republicano, ya la ocupó con uno de los suyos. Hay capital para una sola cosa grande antes del verano.",
    "It is raining in Washington. Gore is sworn in, and halfway down the block there are signs saying the other man won. His running mate left a seat in the Senate, and the Republican governor of Connecticut has already filled it with one of his own. There is capital for one big thing before the summer."),
    [O(("Un republicano al frente del Pentágono.", "A Republican at the Pentagon."), pp(-29) + "remove_ideas = mdr_gore_contested " + SMALL_YES + T(rec=3), ai(40)),
     O(("El clima primero, aunque nadie lo pida.", "The climate first, even if nobody asked."), pop(2, 0.013) + T(votes=5, rec=1), ai(35)),
     O(("El superávit va a la caja con candado.", "The surplus goes in the lockbox."), LOCK + SMALL_NO + T(rec=2), ai(25))], "GFX_al_gore", comment="Inauguration day.")

m.ev(11, ("El memorando de Clarke", "Clarke's Memo"), (
    "Richard Clarke lleva ocho años persiguiendo a Al Qaeda y cinco días con el gobierno nuevo. Pide una reunión de ministros, subrayado y con urgencia. Si va por los canales normales, la reunión será en septiembre.",
    "Richard Clarke has spent eight years chasing Al-Qaeda and five days with the new government. He asks for a cabinet-level meeting, underlined and urgent. Through the usual channels, the meeting will be in September."),
    [O(("Esta semana, y que hable él.", "This week, and let him speak."), pp(-37) + "custom_effect_tooltip = mdr_911_follow_tt hidden_effect = { set_temp_variable = { mdr_911_cost = 0.9 } mdr_911_follow = yes " + SET("mdr_gore_clarke") + "} ", ai(61), "has_political_power > 37"),
     O(("Por los canales normales.", "Through the usual channels."), pp(7), ai(39))], "GFX_USA_event_cia", comment="25 January 2001: one more lead for mdr_911.txt.")

m.ev(12, ("La cuenta del Cole", "The Bill for the Cole"), (
    "En octubre, una lancha con explosivos mató a diecisiete marinos del USS Cole en Adén. El FBI ya lo confirma: fue Al Qaeda. Clinton se fue sin responder. Los campamentos afganos siguen en las fotos del satélite, con más carpas que antes.",
    "In October, a boat packed with explosives killed seventeen sailors of the USS Cole in Aden. The FBI now confirms it: it was Al-Qaeda. Clinton left without answering. The Afghan camps are still in the satellite pictures, with more tents than before."),
    [O(("Misiles sobre los campamentos.", "Missiles on the camps."), pp(-23) + money(-0.013) + aq(-7, 7) + op("TAL", "USA", "bad_30") + op("PAK", "USA", "bad_15") + "add_war_support = 0.013 " + T(rec=3), ai(35)),
     O(("Ponerle un misil al Predator.", "Put a missile on the Predator."), pp(-31) + money(-0.007) + SET("mdr_gore_drone") + "custom_effect_tooltip = mdr_gore_drone_tt " + T(rec=1), ai(45), "has_political_power > 31"),
     O(("Esperar a que termine el juicio.", "Wait until the trial is over."), T(rec=-2), ai(20))], "GFX_uss_cole_bombing", comment="March 2001: the USS Cole.")
m.loc("mdr_gore_drone_tt", "El avión sin piloto podrá disparar: suben las chances de atrapar a Bin Laden.", "The pilotless aircraft will be able to shoot: better odds of getting bin Laden.")

m.ev(13, ("Tres prototipos en Detroit", "Three Prototypes in Detroit"), (
    "Como vicepresidente, Gore puso plata federal para que Detroit hiciera un auto familiar de ochenta millas por galón. Las tres marcas lo hicieron. Ninguna lo piensa vender: las camionetas dejan diez veces más.",
    "As vice-president, Gore put federal money into getting Detroit to build a family car that did eighty miles to the gallon. All three makers built one. None plans to sell it: the pick-ups make ten times more."),
    [O(("Garantizarles la ganancia si lo venden.", "Guarantee their profit if they sell it."), money(-0.04) + tidea("mdr_gore_hybrid", 1826) + T(votes=6, rec=2), ai(55)),
     O(("Obligarlos: cuarenta millas para todos.", "Make them: forty miles for all."), pp(-31) + tidea("mdr_gore_cafe", 1826) + SMALL_NO + T(votes=-4, rec=4), ai(35), "has_political_power > 31"),
     O(("El auto que quiera la gente.", "Whatever car people want."), pp(13) + T(rec=-2), ai(10))], "GFX_USA_auto_industry_crisis", comment="April 2001: the cars of the PNGV programme.")

m.ev(14, ("Los petroleros piden una cita", "The Oilmen Ask for a Meeting"), (
    "Los presidentes de cuatro petroleras esperan en la sala. Traen una carpeta con mapas del golfo de México. En otra oficina, un fiscal que le ganó a las tabacaleras tiene otra carpeta: informes de 1982 en los que las mismas empresas calculaban cuánto iba a subir la temperatura.",
    "The heads of four oil companies are in the waiting room. They have brought a folder with maps of the Gulf of Mexico. In another office, a prosecutor who beat the tobacco companies has another folder: reports from 1982 in which the same companies worked out how much the temperature was going to rise."),
    [O(("Permisos a cambio de silencio.", "Leases in exchange for silence."), tidea("mdr_gore_oil_deal", 1461) + T(votes=11, rec=-4), ai(35)),
     O(("Demandarlos: lo sabían.", "Sue them: they knew."), pp(-37) + SET("mdr_gore_suit") + ev(34, "days = 397 random_days = 60") + T(votes=-7, rec=2) + "custom_effect_tooltip = mdr_gore_suit_tt ", ai(40), "has_political_power > 37"),
     O(("Servirles café y nada más.", "Give them coffee and nothing else."), pp(5), ai(25))], "GFX_oil_refinery", comment="June 2001: the oil companies.")
m.loc("mdr_gore_suit_tt", "El juicio tarda algo más de un año. Ganarlo deja una multa enorme; perderlo, un papelón.", "The case takes a little over a year. Winning brings a huge fine; losing, a red face.")

# ================================================================ Kyoto, carbon and the lawsuit
m.ev(30, ("Una visita con gráficos", "A Visit with Charts"), (
    "El presidente estadounidense mandó a su enviado con doscientas diapositivas. Quiere que China acepte por escrito una meta de emisiones, aunque sea voluntaria, porque su Senado no firma Kioto si nosotros no ponemos nada. A cambio ofrece turbinas y calderas nuevas.",
    "The American president has sent his envoy with two hundred slides. He wants China to accept an emissions target in writing, even a voluntary one, because his Senate will not sign Kyoto if we put nothing in. In exchange he offers turbines and new boilers."),
    [O(("Una meta voluntaria y las turbinas.", "A voluntary target, and the turbines."), f"if = {{ limit = {{ has_idea = mdr_cli_none }} custom_effect_tooltip = mdr_gore_goals_tt {law(2)} }} " + tidea("mdr_gore_turbines", 1461) + both("CHI", "USA", "good_15") + "USA = { country_event = { id = mdr_gore.31 days = 3 } } ", ai(57)),
     O(("Que empiece el que más ensució.", "Let the one who polluted most go first."), pp(19) + "USA = { country_event = { id = mdr_gore.32 days = 3 } } ", ai(43))], "GFX_CHI_event_american_chinese_flag")
m.loc("mdr_gore_goals_tt", "La política climática pasa a §YMetas voluntarias§!.", "The climate policy changes to §YVoluntary Goals§!.")
m.ev(31, ("Pekín pone un número", "Beijing Puts Down a Number"), (
    "Es una meta voluntaria, modesta y con tres notas al pie. Pero está escrita y firmada, y los senadores que decían que China se iba a reír necesitan otro argumento.",
    "It is a voluntary target, a modest one, with three footnotes. But it is written and signed, and the senators who said China would laugh need another argument."),
    [O(("Mandarle una copia a cada senador.", "Send every senator a copy."), T(votes=17, rec=3), YES)], "GFX_CHI_event_american_chinese_flag")
m.ev(32, ("Pekín dice que no", "Beijing Says No"), (
    "La respuesta es larga, amable y se resume en una línea: primero ustedes. El senador por Virginia Occidental la leyó completa en el recinto, con mucho gusto.",
    "The answer is long and courteous and comes down to one line: you first. The senator for West Virginia read all of it on the floor, with great pleasure."),
    [O(("Seguir sin ellos.", "Go on without them."), T(votes=-3), YES)], "GFX_CHI_event_american_chinese_flag")
m.ev(33, ("Los camioneros", "The Truckers"), (
    "El impuesto al carbono subió el gasoil once centavos y hay cuatro mil camiones dando vueltas a Washington a veinte por hora. Tocan bocina toda la noche. El presidente, que inventó buena parte de esta idea, ya no duerme.",
    "The carbon tax put eleven cents on diesel and there are four thousand trucks circling Washington at a crawl. They sound their horns all night. The president, who came up with much of this idea, no longer sleeps."),
    [O(("Devolver todo en un cheque por familia.", "Give it all back as a cheque per family."), money(-0.13) + T(rec=5), ai(50)),
     O(("Aguantar la bocina.", "Put up with the horns."), stab(-0.023) + protest(7) + T(rec=1), ai(35)),
     O(("Bajar el impuesto.", "Drop the tax."), "custom_effect_tooltip = mdr_gore_goals_tt " + law(2) + T(rec=-6), ai(15))], "GFX_politics_protest")
m.ev(34, hidden=True, imm=f"""if = {{ limit = {{ {CF('mdr_gore_suit')} }} clr_country_flag = mdr_gore_suit
    random_list = {{ 47 = {{ {ev(35)} }} 53 = {{ {ev(36)} }} }} }}""")
m.ev(35, ("Los informes de 1982", "The 1982 Reports"), (
    "El jurado tardó cuatro horas. Lo que lo convenció fue un gráfico hecho por los propios petroleros veinte años atrás, que acertó la temperatura de este verano con una décima de error.",
    "The jury took four hours. What convinced them was a chart drawn by the oilmen themselves twenty years ago, which got this summer's temperature right to within a tenth of a degree."),
    [O(("Que la multa pague los techos solares.", "Let the fine pay for the solar roofs."), money(0.31) + T(rec=8, votes=5), YES)], "GFX_punish_white_collar_crime")
m.ev(36, ("Absueltos", "Acquitted"), (
    "La jueza dijo que calcular el clima no es delito y que callarse, tampoco. Los abogados de las petroleras festejaron en el restaurante de al lado. Mandaron una botella a la Casa Blanca.",
    "The judge said working out the climate is no crime, and neither is keeping quiet about it. The oil companies' lawyers celebrated in the restaurant next door. They sent a bottle to the White House."),
    [O(("Devolver la botella.", "Send the bottle back."), T(rec=-7, votes=-3), YES)], "GFX_court")
m.ev(38, ("Sesenta y siete", "Sixty-Seven"), (
    "En 1997 el Senado votó contra la idea de Kioto por noventa y cinco a cero. Hoy la secretaria lee los nombres despacio y el número 67 es de un republicano de Maine que no mira a nadie. Gore baja a la cafetería del Congreso y paga una ronda.",
    "In 1997 the Senate voted against the idea of Kyoto by ninety-five to nil. Today the clerk reads the names slowly and number 67 is a Republican from Maine who looks at no one. Gore goes down to the Congress cafeteria and buys a round."),
    [O(("Ratificado.", "Ratified."), pop(2, 0.017) + T(rec=11), YES)], "GFX_united_states_capitol")
m.ev(39, ("No alcanzó", "Not Enough"), (
    "El Senado rechazó Kioto. Varios que habían prometido el voto por teléfono estaban en el baño. Dentro de un año se puede intentar otra vez, si alguien se anima a llamar.",
    "The Senate rejected Kyoto. Several who had promised their vote over the telephone were in the washroom. It can be tried again in a year, if anyone dares to ring."),
    [O(("Anotar los nombres.", "Write down the names."), T(rec=-9, votes=-6), YES)], "GFX_united_states_capitol")

# ================================================================ after 11 September
m.loc("mdr_gore_noirq_tt", "§YNo habrá invasión de Irak§! (se cierran sus decisiones; se puede reconsiderar desde la categoría de Gore).", "§YThere will be no invasion of Iraq§! (its decisions close; it can be reconsidered from Gore's category).")
m.loc("mdr_gore_noafg_tt", "§YNo habrá invasión de Afganistán§! mientras dure esta orden.", "§YThere will be no invasion of Afghanistan§! while this order stands.")
m.loc("mdr_gore_hawk_tt", "Afganistán primero. Irak queda §Yabierto§! para 2003.", "Afghanistan first. Iraq stays §Yopen§! for 2003.")
NOIRQ = SET("mdr_gore_no_iraq") + "custom_effect_tooltip = mdr_gore_noirq_tt "
ALLIES = "ENG FRA GER CAN SPR ITA".split()
m.ev(40, ("Camp David", "Camp David"), (
    "Cuatro días después, el gabinete se encierra en una cabaña con mapas y café malo. Todavía sale humo en Manhattan. El Pentágono trae tres planes, y uno de ellos incluye un país que no tuvo nada que ver. El presidente pide que le repitan esa parte.",
    "Four days later, the cabinet shuts itself in a cabin with maps and bad coffee. Smoke is still rising in Manhattan. The Pentagon brings three plans, and one of them includes a country that had nothing to do with it. The president asks to hear that part again."),
    [O(("Afganistán, y nada más que Afganistán.", "Afghanistan, and nothing but Afghanistan."), SET("mdr_gore_war") + NOIRQ + tidea("mdr_gore_limited", 1096) + "".join(op(x, "USA", "good_15") for x in ALLIES) + T(rec=3) + ev(41, "days = 20"), ai(57)),
     O(("Sin invasión: comandos, drones y jueces.", "No invasion: commandos, drones and judges."), SET("mdr_gore_no_afg") + "custom_effect_tooltip = mdr_gore_noafg_tt " + NOIRQ + tidea("mdr_gore_raids", 730) + money(-0.03) + pop(2, -0.023) + T(rec=-5) + ev(43, "days = 97 random_days = 40"), ai(19)),
     O(("Una guerra contra el terror, donde sea.", "A war on terror, wherever it leads."), SET("mdr_gore_war", "mdr_gore_hawk") + "add_war_support = 0.07 custom_effect_tooltip = mdr_gore_hawk_tt " + T(rec=5) + ev(41, "days = 20"), ai(24))], "GFX_USA_War_On_Terrorism", comment="The answer to 11 September.")
CANWAR = f"country_exists = TAL NOT = {{ has_war_with = TAL }} NOT = {{ {CF('USA_wot_enduring_freedom')} }} NOT = {{ has_global_flag = mdr_hul_ok_tal }}"
m.ev(41, ("La primera noche", "The First Night"), (
    "Los hombres de la CIA ya están en el valle del Panjshir con tres millones de dólares en valijas y un mapa ruso. La Alianza del Norte espera los aviones. El Talibán no entregó a nadie.",
    "The CIA's men are already in the Panjshir valley with three million dollars in suitcases and a Russian map. The Northern Alliance is waiting for the planes. The Taliban have handed over no one."),
    [O(("Que despeguen.", "Let them take off."), SET("USA_wot_enduring_freedom") + "declare_war_on = { target = TAL type = topple_government } hidden_effect = { news_event = { id = wotnews.7 hours = 6 } } ", YES),
     O(("Todavía no. Primero la ONU.", "Not yet. The UN first."), pp(17), ai(0))], "GFX_operation_enduring_freedom", trigger=CANWAR)
ROLL = "set_temp_variable = {{ mdr_gore_c = {} }} if = {{ limit = {{ has_country_flag = mdr_gore_drone }} add_to_temp_variable = {{ mdr_gore_c = 14 }} }} mdr_gore_hunt = yes "
m.loc("mdr_gore_hunt_hi", "Probabilidad de atraparlo: §Y57%§! (71% con el Predator armado).", "Chance of getting him: §Y57%§! (71% with the armed Predator).")
m.loc("mdr_gore_hunt_lo", "Probabilidad de atraparlo: §Y13%§! (27% con el Predator armado).", "Chance of getting him: §Y13%§! (27% with the armed Predator).")
m.ev(42, ("Tora Bora", "Tora Bora"), (
    "Bin Laden está en unas cuevas a pocas horas de Pakistán. Lo oyeron por radio pidiéndoles perdón a los suyos. La montaña tiene decenas de senderos y los milicianos afganos que la rodean bajan a cenar a sus casas. El oficial que está ahí pide ochocientos rangers.",
    "Bin Laden is in some caves a few hours from Pakistan. He was heard on the radio asking his men to forgive him. The mountain has dozens of trails, and the Afghan militiamen who surround it go home for supper. The officer on the spot is asking for eight hundred Rangers."),
    [O(("Mandar a los rangers.", "Send the Rangers."), pp(-31) + "add_manpower = -113 custom_effect_tooltip = mdr_gore_hunt_hi hidden_effect = { " + ROLL.format(57) + "} ", ai(80)),
     O(("Con los afganos alcanza.", "The Afghans will do."), "custom_effect_tooltip = mdr_gore_hunt_lo hidden_effect = { " + ROLL.format(13) + "} ", ai(20))], "GFX_bin_laden", trigger=N(COP), comment="December 2001.")
m.ev(43, hidden=True, imm=f"""if = {{ limit = {{ {CF('mdr_gore_no_afg')} {N(COP)} }}
    set_temp_variable = {{ mdr_gore_c = 31 }}
    if = {{ limit = {{ {CF('mdr_gore_drone')} }} add_to_temp_variable = {{ mdr_gore_c = 17 }} }}
    if = {{ limit = {{ {CF('mdr_gore_clarke')} }} add_to_temp_variable = {{ mdr_gore_c = 9 }} }}
    set_temp_variable = {{ mdr_gore_r = random }} multiply_temp_variable = {{ mdr_gore_r = 100 }}
    if = {{ limit = {{ check_variable = {{ mdr_gore_r < mdr_gore_c }} }} country_event = {{ id = wot.21 hours = 3 }} add_to_variable = {{ mdr_gore_rec = 13 }} clamp_variable = {{ var = mdr_gore_rec min = 0 max = 100 }} }}
    else = {{ {ev(44)} }} }}""", comment="How the raids went.")
m.ev(44, ("Carpas vacías", "Empty Tents"), (
    "Tres operaciones en tres meses: un depósito de mantas, una boda que por suerte alguien reconoció a tiempo y una cueva con el té todavía caliente. La oposición lleva la cuenta en un cartel frente al Congreso.",
    "Three operations in three months: a store of blankets, a wedding that luckily someone recognised in time, and a cave with the tea still warm. The opposition keeps the tally on a board outside Congress."),
    [O(("Seguir buscando.", "Keep looking."), "hidden_effect = { bin_laden_relocate_hideout = yes } " + aq(-5, 7) + T(rec=-3), ai(60)),
     O(("Basta. Vamos a entrar.", "Enough. We are going in."), "clr_country_flag = mdr_gore_no_afg remove_ideas = mdr_gore_raids " + SET("mdr_gore_war") + T(rec=-1) + ev(41, "days = 17"), ai(40), "country_exists = TAL")], "GFX_bin_laden")
m.ev(45, ("El día que no pasó nada", "The Day Nothing Happened"), (
    "El FBI detuvo a diecinueve hombres con pasajes para el mismo martes. Los aviones salieron con demora y aterrizaron. En el Senado, un republicano pregunta por qué se gastó tanto en perseguir estudiantes de aviación. Nadie sabe bien qué contestarle.",
    "The FBI arrested nineteen men with tickets for the same Tuesday. The planes left late and landed. In the Senate, a Republican asks why so much was spent chasing flying students. Nobody quite knows what to answer."),
    [O(("Mostrar todas las pruebas.", "Show all the evidence."), pop(2, 0.037) + aq(0, -11) + T(rec=11), ai(60)),
     O(("Callarse y seguir escuchando.", "Say nothing and keep listening."), "hidden_effect = { " + intel(17) + "} " + aq(-11, 0) + pop(2, -0.013) + T(rec=4), ai(40))], "GFX_fbi", comment="The plot was stopped (mdr_911.txt).")

EAST = "JAP KOR PHI AST TAI".split()
m.loc("mdr_gore_kabul_tt", "Afganistán recibe el espíritu §YPlan para Kabul§! y la insurgencia pierde fuerza.", "Afghanistan gets the spirit §YA Plan for Kabul§! and the insurgency loses strength.")
m.loc("mdr_gore_openirq_tt", "Se abren otra vez las decisiones sobre Irak. La IA lo invade en marzo de 2003.", "The decisions on Iraq open again. The AI invades in March 2003.")
OPENIRQ = "clr_country_flag = mdr_gore_no_iraq " + SET("mdr_gore_hawk") + "custom_effect_tooltip = mdr_gore_openirq_tt "
m.ev(50, ("Hacia dónde mirar", "Where to Look"), (
    "Sobre el escritorio hay cuatro carpetas. Una dice que Kabul se va a perder si nadie asfalta una ruta. Otra trae fotos de astilleros chinos. La tercera recuerda que quince de los diecinueve eran saudíes. La cuarta es sobre Irak y es la más gruesa, aunque tiene mucho margen.",
    "There are four folders on the desk. One says Kabul will be lost if nobody paves a road. Another has pictures of Chinese shipyards. The third recalls that fifteen of the nineteen were Saudis. The fourth is about Iraq and is the thickest, though it has very wide margins."),
    [O(("Terminar lo de Kabul.", "Finish the job in Kabul."), money(-0.07) + "custom_effect_tooltip = mdr_gore_kabul_tt hidden_effect = { AFG = { add_timed_idea = { idea = mdr_gore_marshall days = 1096 } set_temp_variable = { taliban_strength_decrease = 11 } decrease_taliban_strength = yes } " + influence("USA", "AFG", 7) + " } " + T(rec=6), ai(37),
       f"{CF('USA_wot_enduring_freedom')} country_exists = AFG"),
     O(("El Pacífico: contener a China.", "The Pacific: contain China."), pp(-29) + tidea("mdr_gore_pacific", 1461) + "".join(op(x, "USA", "good_15") for x in EAST) + both("CHI", "USA", "bad_30") + "if = { limit = { country_exists = CHI } CHI = { country_event = { id = mdr_gore.51 days = 5 } } } " + T(rec=2), ai(29)),
     O(("Dejar de depender de Riad.", "Stop depending on Riyadh."), pp(-23) + tidea("mdr_gore_gulf", 1461) + both("SAU", "USA", "bad_30") + "if = { limit = { country_exists = SAU } SAU = { country_event = { id = mdr_gore.52 days = 5 } } } " + T(rec=3, votes=4), ai(23)),
     O(("La carpeta gruesa: Irak.", "The thick folder: Iraq."), OPENIRQ + "add_war_support = 0.03 " + stab(-0.023) + T(rec=-6), ai(11), f"{CF('USA_wot_attack_occurred')} {CF('mdr_gore_no_iraq')} country_exists = IRQ {SADDAM}")],
    "GFX_USA_generic", comment="March 2002: what comes after.")
m.ev(51, ("Un portaaviones de más", "One Carrier Too Many"), (
    "Los estadounidenses mandan otro portaaviones a Japón y submarinos a Guam. Dicen que no es por nadie en particular. En la comisión militar, un almirante propone comprarle uno usado a Ucrania y decir que es para hacer un casino.",
    "The Americans are sending another carrier to Japan and submarines to Guam. They say it is about no one in particular. In the military commission, an admiral suggests buying a used one from Ukraine and saying it is for a casino."),
    [O(("Un casino, entonces.", "A casino, then."), money(-0.07) + tidea("mdr_gore_fleet", 1461), ai(50)),
     O(("Ofrecerles hablar del clima.", "Offer to talk about the climate."), both("CHI", "USA", "good_15") + "if = { limit = { USA = { has_country_flag = mdr_gore_president } } USA = { add_to_variable = { mdr_gore_votes = 5 } } } custom_effect_tooltip = mdr_gore_chi_votes_tt ", ai(20)),
     O(("Esconder la fuerza y esperar.", "Hide our strength and wait."), stab(0.013), ai(30))], "GFX_CHI_event_american_chinese_flag")
m.loc("mdr_gore_chi_votes_tt", "Suma 5 votos en el Senado estadounidense para Kioto.", "Adds 5 votes for Kyoto in the US Senate.")
m.ev(52, ("Veintiocho páginas", "Twenty-Eight Pages"), (
    "Washington publicó veintiocho páginas que hablan de transferencias, de una mezquita en California y de un funcionario nuestro. El embajador, que jugaba al tenis con medio gobierno estadounidense, dice que ya nadie le reserva la cancha.",
    "Washington has published twenty-eight pages that speak of transfers, a mosque in California and one of our officials. The ambassador, who used to play tennis with half the American government, says nobody books the court for him any more."),
    [O(("Cerrar las fundaciones que hagan falta.", "Close as many charities as it takes."), stab(-0.027) + aq(-7, 5) + both("SAU", "USA", "good_15"), ai(55)),
     O(("Sacar la plata de Nueva York.", "Pull the money out of New York."), pp(23) + "if = { limit = { country_exists = USA } USA = { " + money(-0.05) + "} } " + op("SAU", "USA", "bad_15"), ai(45))], "GFX_oil_refinery")

# ================================================================ other turns of the presidency
m.ev(60, ("El escudo", "The Shield"), (
    "El Pentágono quiere interceptores en Alaska y el tratado ABM de 1972 no lo permite. Falla uno de cada dos ensayos. En Moscú ya avisaron que, si se rompe este tratado, van a leer los otros con más atención.",
    "The Pentagon wants interceptors in Alaska and the 1972 ABM Treaty does not allow it. One test in two fails. Moscow has already warned that, if this treaty is broken, it will read the others more closely."),
    [O(("Cumplir el tratado.", "Keep the treaty."), op("SOV", "USA", "good_15") + SMALL_NO + T(rec=1), ai(35)),
     O(("Negociarlo de nuevo con Rusia.", "Renegotiate it with Russia."), pp(-41) + "if = { limit = { country_exists = SOV } SOV = { country_event = { id = mdr_gore.61 days = 5 } } } ", ai(50), "has_political_power > 41"),
     O(("Retirarse.", "Withdraw."), "custom_effect_tooltip = mdr_gore_abm_tt hidden_effect = { set_temp_variable = { mdr_treaty_id = 5 } mdr_treaty_leave = yes } " + SMALL_YES, ai(15))], "GFX_russian_reset", comment="June 2002: the ABM Treaty (called by mdr_treaties.txt instead of the withdrawal).")
m.loc("mdr_gore_abm_tt", "Estados Unidos deja el tratado ABM.", "The United States leaves the ABM Treaty.")
m.ev(61, ("Diez interceptores", "Ten Interceptors"), (
    "Gore propone cambiar una línea del tratado: diez interceptores en Alaska, con inspectores nuestros adentro. Nuestros generales dicen que es una trampa. Los contadores dicen que es más barato que contestarles.",
    "Gore proposes changing one line of the treaty: ten interceptors in Alaska, with our inspectors inside. Our generals say it is a trap. Our accountants say it is cheaper than answering them."),
    [O(("Firmar la línea.", "Sign the line."), pp(31) + both("SOV", "USA", "good_30") + "custom_effect_tooltip = mdr_gore_line_tt hidden_effect = { if = { limit = { USA = { has_country_flag = mdr_gore_president } } USA = { add_to_variable = { mdr_gore_rec = 4 } } } add_threat = -1 } ", ai(60)),
     O(("El tratado no se toca.", "The treaty is not to be touched."), pp(11), ai(40))], "GFX_russian_reset")
m.loc("mdr_gore_line_tt", "El tratado ABM sigue vigente con una línea nueva y baja la tensión mundial.", "The ABM Treaty stays in force with one new line, and world tension falls.")
m.ev(62, ("Elecciones de mitad de mandato", "The Midterms"), (
    "Se renueva el Congreso y al partido del presidente casi siempre le va mal. Hay que elegir de qué hablar. Los candidatos de Ohio piden, por favor, que no sea del deshielo.",
    "Congress is up for election, and the president's party nearly always does badly. It is time to choose what to talk about. The candidates in Ohio ask, please, for it not to be melting ice."),
    [O(("Del clima.", "The climate."), "custom_effect_tooltip = mdr_gore_mid_cli hidden_effect = { if = { limit = { check_variable = { mdr_gore_votes > 50 } } " + MED_YES + "add_to_variable = { mdr_gore_votes = 6 } } else = { " + SMALL_NO + "add_to_variable = { mdr_gore_votes = -4 } } } ", ai(30, "check_variable = { mdr_gore_votes > 50 } factor = 3")),
     O(("De la seguridad.", "Security."), f"custom_effect_tooltip = mdr_gore_mid_sec hidden_effect = {{ if = {{ limit = {{ OR = {{ {COP} {CF('USA_wot_plot_disrupted')} }} }} {MED_YES} }} else = {{ {SMALL_NO} }} }} ", ai(30, f"OR = {{ {COP} {CF('USA_wot_plot_disrupted')} }} factor = 3")),
     O(("Del precio de los remedios.", "The price of medicine."), pp(-23) + SMALL_YES, ai(40))], "GFX_election_rally", comment="November 2002.")
m.loc("mdr_gore_mid_cli", "Con más de 50 votos para Kioto en el Senado, el Congreso nos apoya más y sumamos 6. Si no, perdemos apoyo y 4 votos.", "With more than 50 Senate votes for Kyoto, Congress backs us more and we gain 6. If not, we lose support and 4 votes.")
m.loc("mdr_gore_mid_sec", "Si Bin Laden cayó o el complot se frenó, el Congreso nos apoya más. Si no, menos.", "If bin Laden has fallen or the plot was stopped, Congress backs us more. If not, less.")
m.ev(64, ("Cuatro años más", "Four More Years"), (
    "Esta vez Gore ganó de noche, sin abogados y sin lupas. Florida cerró a las nueve. El presidente dio el discurso en Nashville, donde hace cuatro años había perdido en su propio barrio.",
    "This time Gore won at night, with no lawyers and no magnifying glasses. Florida was called at nine. The president gave his speech in Nashville, where four years ago he had lost his own neighbourhood."),
    [O(("Un segundo mandato verde.", "A green second term."), money(-0.09) + tidea("mdr_gore_clean", 1461) + T(votes=9, rec=2), ai(55)),
     O(("Cerrar las cuentas y las guerras.", "Balance the books and end the wars."), LOCK + stab(0.027) + T(rec=2), ai(45))], "GFX_al_gore", comment="Gore wins in 2004.")
m.ev(70, ("El inquilino nuevo", "The New Tenant"), (
    "Gore dejó la calefacción baja y paneles solares en el techo de la Casa Blanca. El presidente nuevo tiene que decidir qué hace con las leyes del clima. Los paneles, dice el jardinero, andan muy bien.",
    "Gore left the heating low and solar panels on the roof of the White House. The new president has to decide what to do with the climate laws. The panels, says the gardener, work very well."),
    [O(("Dejar todo como está.", "Leave it all as it is."), pp(13), ai(59)),
     O(("Desarmarlo.", "Take it apart."), "custom_effect_tooltip = mdr_gore_undo_tt hidden_effect = { if = { limit = { OR = { has_idea = mdr_cli_tax has_idea = mdr_cli_neutral } } " + law(2) + "} if = { limit = { has_country_flag = mdr_treaty_11 } set_temp_variable = { mdr_treaty_id = 11 } mdr_treaty_leave = yes } if = { limit = { has_idea = mdr_gore_clean } remove_ideas = mdr_gore_clean } } " + pop(1, 0.013), ai(41))], "GFX_united_states_capitol")
m.loc("mdr_gore_undo_tt", "Termina el impuesto al carbono, Estados Unidos sale de Kioto y se cierra el fondo de energía limpia.", "The carbon tax ends, the United States leaves Kyoto and the clean energy trust closes.")

# hidden: after each vote on this road
m.ev(90, hidden=True, imm="mdr_gore_after_vote = yes", comment="Two and seven weeks after each vote on this road.")

# ================================================================ news
NW = "base = 100"
def headline(n, t, d, a, pic): m.ev(n, t, d, [O(a, "", NW)], pic, news=True)
headline(20, ("Bush, presidente electo", "Bush Is President-Elect"), ("Treinta y seis días después de votar, Estados Unidos tiene presidente. George W. Bush gana Florida por 537 votos y la elección con medio millón de votos menos que su rival. Al Gore pide a los suyos que lo acepten.", "Thirty-six days after voting, the United States has a president. George W. Bush wins Florida by 537 votes and the election with half a million fewer votes than his rival. Al Gore asks his supporters to accept it."), ("Quinientos treinta y siete.", "Five hundred and thirty-seven."), "GFX_news_george_w_bush")
headline(21, ("Gore, presidente electo", "Gore Is President-Elect"), ("Florida terminó de contar a mano y dio vuelta la elección: Al Gore gana por 312 votos entre seis millones. Bush felicitó al ganador desde su rancho. En Tallahassee, los empleados del recuento piden que no les muestren una tarjeta perforada nunca más.", "Florida finished its hand count and turned the election round: Al Gore wins by 312 votes out of six million. Bush congratulated the winner from his ranch. In Tallahassee, the counting clerks ask never to be shown a punch card again."), ("Trescientos doce.", "Three hundred and twelve."), "GFX_news_us_flag")
headline(22, ("Estados Unidos ratifica Kioto", "The United States Ratifies Kyoto"), ("El país que más contamina entra en el Protocolo de Kioto. El Senado lo aprobó con los 67 votos justos. En Tokio, Bruselas y Canberra revisan discursos escritos para el resultado contrario.", "The world's largest polluter joins the Kyoto Protocol. The Senate passed it with 67 votes, not one to spare. In Tokyo, Brussels and Canberra they are rewriting speeches prepared for the opposite result."), ("Un planeta apenas más fresco.", "A slightly cooler planet."), "GFX_news_us_flag")
headline(23, ("El Senado rechaza Kioto", "The Senate Rejects Kyoto"), ("El presidente Gore hizo del clima la causa de su vida y el Senado le dijo que no. El protocolo sigue sin Estados Unidos.", "President Gore made the climate the cause of his life and the Senate told him no. The protocol goes on without the United States."), ("Habrá que esperar.", "It will have to wait."), "GFX_news_us_flag")
headline(24, ("Un comisionado de Texas", "A Commissioner from Texas"), ("George W. Bush es desde hoy el comisionado de las Grandes Ligas de béisbol, el trabajo que siempre dijo que quería. Prometió un campeonato justo y contar bien las carreras.", "As of today George W. Bush is commissioner of Major League Baseball, the job he always said he wanted. He promised a fair championship and an accurate count of the runs."), ("Cada uno en lo suyo.", "Each to his own."), "GFX_news_george_w_bush")
m.write_events("mdr_gore_events")

# ================================================================ decisions
DEC = []
OK = f"NOT = {{ has_active_mission = bankruptcy_incoming_collapse }}"
def dec(k, icon, cost, es, en, des, den, eff, will, vis="", avail="", again=None, days=None):
    m.used.add(icon); i = f"mdr_gore_{k}"
    m.loc(i, es, en); m.loc(i + "_desc", des, den)
    DEC.append(f"{i} = {{ icon = {icon} cost = {cost} " + ("fire_only_once = yes " if again is None else f"days_re_enable = {again} ") + (f"days_remove = {days} " if days else "")
               + (f"visible = {{ {vis} }} " if vis else "") + f"available = {{ {OK} {avail} }} complete_effect = {{ log = \"[GetDateText]: [Root.GetName]: Decision {i}\" {eff} }} ai_will_do = {{ {will} }} }}")
BROKE = "factor = 0 check_variable = { interest_rate > 11 }"
KY = "has_global_flag = mdr_kyoto_open NOT = { has_country_flag = mdr_treaty_11 }"
dec("d_fund", "GFX_decision_generic_solar", 43, "Fondo de energía limpia", "Clean Energy Trust", "Plata del superávit para techos solares, molinos y edificios que no pierdan calor. Los estados del viento, que votan republicano, hacen cola.",
    "Surplus money for solar roofs, turbines and buildings that keep their heat. The windy states, which vote Republican, are queueing up.", money(-0.11) + tidea("mdr_gore_clean", 1461) + T(votes=7, rec=3), ai(60, BROKE))
dec("d_coal", "GFX_decision_generic_welfare", 37, "Un fondo para los mineros del carbón", "A Fund for the Coal Miners", "Jubilaciones, cursos y una fábrica en cada condado que cierre su mina. El senador por Virginia Occidental lleva cuarenta años esperando que alguien le pregunte.",
    "Pensions, training and a factory in every county that closes its mine. The senator for West Virginia has waited forty years for someone to ask him.", money(-0.07) + T(votes=13, rec=2), ai(55, BROKE), KY)
dec("d_china", "GFX_decision_generic_china", 53, "Pedirle una meta a Pekín", "Ask Beijing for a Target", "El Senado no firma nada que no obligue también a China. Un enviado, doscientas diapositivas y una oferta de turbinas.",
    "The Senate will sign nothing that does not bind China too. One envoy, two hundred slides and an offer of turbines.", "custom_effect_tooltip = mdr_gore_china_tt CHI = { country_event = { id = mdr_gore.30 days = 5 } }", ai(50), KY + " country_exists = CHI")
m.loc("mdr_gore_china_tt", "China contesta en unos días. Si acepta: §G+17§! votos para Kioto.", "China answers within days. If it accepts: §G+17§! votes for Kyoto.")
dec("d_vote", "GFX_decision_usa_congress", 67, "Kioto al recinto", "Kyoto to the Floor", "Hacen falta 67 votos de 100. Si no están, el Senado lo rechaza delante de todo el mundo y hay que esperar un año.",
    "It takes 67 votes out of 100. If they are not there, the Senate rejects it in front of the whole world and it is a year's wait.", "custom_effect_tooltip = mdr_gore_vote_tt hidden_effect = { mdr_gore_senate = yes }",
    "base = 0 modifier = { add = 200 check_variable = { mdr_gore_votes > 66 } }", KY, "date > 2001.6.1", 365)
m.loc("mdr_gore_vote_tt", "Votos hoy: §Y[?mdr_gore_votes|0]§! de §Y67§!. Con 67 o más, Estados Unidos entra en el Protocolo de Kioto. Con menos, el balance y los votos caen.", "Votes today: §Y[?mdr_gore_votes|0]§! of §Y67§!. With 67 or more, the United States joins the Kyoto Protocol. With fewer, the record and the votes fall.")
dec("d_tax", "GFX_decision_generic_factory", 97, "Impuesto al carbono", "A Carbon Tax", "En 1993 un impuesto parecido le costó el Congreso al partido. Gore lo escribió entonces y lo sacó hoy del mismo cajón.",
    "In 1993 a similar tax cost the party the Congress. Gore wrote it then, and has taken it out of the same drawer today.", "custom_effect_tooltip = mdr_gore_tax_tt mdr_gore_tax_on = yes " + SMALL_NO + pop(2, -0.017) + protest(5) + T(rec=-5) + ev(33, "days = 57 random_days = 20"),
    ai(20, "factor = 0 check_variable = { mdr_gore_rec < 50 }", "factor = 2 has_country_flag = mdr_treaty_11"), "OR = { has_idea = mdr_cli_none has_idea = mdr_cli_goals }", "date > 2001.4.1")
m.loc("mdr_gore_tax_tt", "La política climática pasa a §YImpuesto al carbono§!: menos contaminación y más recaudación. En unas semanas contestan los camioneros.", "The climate policy changes to §YCarbon Tax§!: less pollution and more revenue. The truckers will answer in a few weeks.")
dec("d_lock", "GFX_decision_generic_fundraising", 47, "La caja con candado", "The Lockbox", "El superávit de las jubilaciones paga deuda y no se usa para otra cosa. Bajan los intereses; suben los pedidos para abrirla.",
    "The pension surplus pays debt and is used for nothing else. Interest falls; requests to open it rise.", LOCK + SMALL_NO + T(rec=3), ai(35), N(CF("mdr_gore_locked")))
dec("d_levees", "GFX_decision_generic_construction", 31, "Los diques de Nueva Orleans", "The New Orleans Levees", "Los ingenieros militares piden la plata desde 1965. Con un huracán grande, dicen, el agua entra por la avenida London y no sale en un mes.",
    "The army engineers have been asking for the money since 1965. With a big hurricane, they say, the water comes in at London Avenue and does not leave for a month.", money(-0.03) + SET("mdr_gore_levees") + "custom_effect_tooltip = mdr_gore_levees_tt " + T(rec=1), ai(30, BROKE), "date < 2004.9.1")
m.loc("mdr_gore_levees_tt", "Un huracán en Luisiana hará mucho menos daño desde 2005.", "A hurricane in Louisiana will do far less damage from 2005.")
dec("d_iraq", "GFX_decision_iraq", 113, "Reabrir la carpeta de Irak", "Reopen the Iraq Folder", "El vicepresidente Lieberman insiste desde hace meses. Los generales recuerdan que ya hay una guerra.",
    "Vice-President Lieberman has been insisting for months. The generals recall that there is already a war.", OPENIRQ + stab(-0.017) + T(rec=-9), "base = 1 modifier = { factor = 0 has_war = yes }", f"{CF('mdr_gore_no_iraq')} {CF('USA_wot_attack_occurred')} country_exists = IRQ {SADDAM}", "date > 2002.9.1")
m.loc("mdr_gore_category", "La presidencia de Al Gore", "The Presidency of Al Gore")
m.loc("mdr_gore_category_desc", "Balance de la presidencia: §Y[?mdr_gore_rec|0]§! de 100. Con más de 47 ayuda en la elección de 2004; con menos, la complica.\\nVotos en el Senado para Kioto: §Y[?mdr_gore_votes|0]§! de los §Y67§! que hacen falta.\\n\\nSuman votos los mineros, China, Detroit y hasta los petroleros. Ninguno trabaja gratis.",
      "Record of the presidency: §Y[?mdr_gore_rec|0]§! out of 100. Above 47 it helps in the 2004 election; below, it hurts.\\nSenate votes for Kyoto: §Y[?mdr_gore_votes|0]§! of the §Y67§! needed.\\n\\nThe miners, China, Detroit and even the oilmen can add votes. None of them works for free.")
m.write("common/decisions/mdr_gore_decisions.txt", "mdr_gore_category = { " + " ".join(DEC) + " }")
m.write("common/decisions/categories/mdr_gore_categories.txt", f"mdr_gore_category = {{ icon = GFX_decision_category_usa_congress priority = 151 allowed = {{ original_tag = USA }} visible = {{ {CF('mdr_gore_president')} }} }}")

# ================================================================ effects
def once(k, a, b, cond, eff): return f"if = {{ limit = {{ {N(CF('mdr_gore_x_' + k))} date > {a} date < {b} {cond} }} {SET('mdr_gore_x_' + k)} {eff} }}\n"
FLOW = "has_government = democratic check_variable = { ruling_party = 2 } is_subject = no NOT = { has_country_flag = collapsed_nation }"
ALT = "USA_ai_alt_path = yes NOT = { has_global_flag = USA_DEMOCRATS_FOCUS_PATH } NOT = { has_global_flag = USA_REPUBLICANS_FOCUS_PATH }"
# b = 0: Millennium Dawn's leader lists set the temp variable b and then skip every later call in the same execution, which left a random leader.
office = lambda i: f"set_temp_variable = {{ b = 0 }} set_temp_variable = {{ change_leader_temp = 0 }} set_temp_variable = {{ rul_party_temp = {i} }} set_temp_variable = {{ disable_elections = 0 }} change_ruling_party_effect = yes "
force = lambda i: f"if = {{ limit = {{ NOT = {{ has_global_flag = mdr_gore_test }} }} set_temp_variable = {{ mdr_target_party = {i} }} mdr_election_force = yes }} "
eff = f"""
# Which winner this AI game gets, drawn once in September 2000. A player with the United States never reads it.
mdr_gore_pick = {{
    if = {{ limit = {{ OR = {{ has_game_rule = {{ rule = mdr_rule_usa_2000 option = gore }} has_global_flag = USA_DEMOCRATS_FOCUS_PATH }} }} set_global_flag = mdr_gore_ai }}
    else_if = {{ limit = {{ OR = {{ has_global_flag = USA_REPUBLICANS_FOCUS_PATH has_global_flag = USA_HISTORICAL_FOCUS_PATH has_game_rule = {{ rule = mdr_rule_usa_2000 option = bush }} }} }} clr_global_flag = mdr_gore_ai }}
    else_if = {{ limit = {{ has_game_rule = {{ rule = mdr_rule_usa_2000 option = random }} }} random = {{ chance = 50 set_global_flag = mdr_gore_ai }} }}
    else_if = {{ limit = {{ {DYN} }} random = {{ chance = 43 set_global_flag = mdr_gore_ai }} }}
    log = "[GetDateText]: MDR FLORIDA: sorteo de la IA hecho"
}}
mdr_fl_win = {{ {SET('mdr_fl_gore')} log = "[GetDateText]: MDR FLORIDA: gana Gore" {ev(7)} {news(21)} }}
mdr_fl_lose = {{ {SET('mdr_fl_bush')} log = "[GetDateText]: MDR FLORIDA: gana Bush" {ev(8)} {news(20)} }}
# 20 January 2001.
mdr_gore_bush_office = {{
    {SET('mdr_fl_done')}
    {force(1)} {office(1)}
    hidden_effect = {{ recalculate_party = yes }}
    log = "[GetDateText]: MDR FLORIDA: asume [This.GetLeader]"
}}
mdr_gore_take_office = {{
    {SET('mdr_fl_done', 'mdr_gore_path', 'mdr_gore_president')}
    {force(2)} {office(2)}
    hidden_effect = {{ recalculate_party = yes }}
    set_variable = {{ mdr_gore_rec = 41 }} set_variable = {{ mdr_gore_votes = 31 }}
    {tidea('mdr_gore_contested', 730)}
    mdr_gore_ai_focus = yes
    if = {{ limit = {{ NOT = {{ has_global_flag = mdr_gore_test }} }} {ev(10, 'hours = 3')} }}
    log = "[GetDateText]: MDR FLORIDA: asume [This.GetLeader]"
}}
# Millennium Dawn's branches of each party for the AI follow these two flags: they go with whoever governs.
mdr_gore_ai_focus = {{ if = {{ limit = {{ is_ai = yes }}
    clr_global_flag = USA_HISTORICAL_FOCUS_PATH clr_global_flag = USA_DEMOCRATS_FOCUS_PATH clr_global_flag = USA_REPUBLICANS_FOCUS_PATH
    if = {{ limit = {{ check_variable = {{ ruling_party = 1 }} }} set_global_flag = USA_REPUBLICANS_FOCUS_PATH }} else = {{ set_global_flag = USA_DEMOCRATS_FOCUS_PATH }} }} }}
mdr_gore_mccain = {{
    kill_country_leader = yes
    create_country_leader = {{ name = "John McCain" picture = "john_mccain.dds" ideology = conservatism traits = {{ western_conservatism military_career career_politician }} }}
    set_variable = {{ conservatism_leader = 2 }}
}}
# After a vote: the Republican who beats Gore is McCain, not the Bush who already lost.
mdr_gore_after_vote = {{ if = {{ limit = {{ {CF('mdr_gore_path')} NOT = {{ {CF('elections_in_progress')} }} }}
    if = {{ limit = {{ date < 2009.1.1 has_country_leader = {{ name = "George W. Bush" ruling_only = yes }} }} mdr_gore_mccain = yes }}
    mdr_gore_ai_focus = yes
    if = {{ limit = {{ {CF('mdr_gore_president')} {GORE} date > 2004.11.1 {N(CF('mdr_gore_second'))} }} {SET('mdr_gore_second')} {ev(64, 'days = 2')} }} }} }}
mdr_gore_tax_on = {{ {law(3)} }}
mdr_gore_senate = {{
    if = {{ limit = {{ check_variable = {{ mdr_gore_votes > 66 }} }}
        set_temp_variable = {{ mdr_treaty_id = 11 }} mdr_treaty_join = yes
        every_other_country = {{ limit = {{ has_country_flag = mdr_treaty_11 }} add_opinion_modifier = {{ target = PREV modifier = mdr_gore_good_15 }} }}
        # Australia stayed out because the United States did.
        if = {{ limit = {{ country_exists = AST AST = {{ is_ai = yes NOT = {{ has_country_flag = mdr_treaty_11 }} }} NOT = {{ has_global_flag = mdr_gore_test }} }} AST = {{ set_temp_variable = {{ mdr_treaty_id = 11 }} mdr_treaty_join = yes }} }}
        if = {{ limit = {{ NOT = {{ has_global_flag = mdr_gore_test }} }} {ev(38)} {news(22)} }}
    }} else = {{ if = {{ limit = {{ NOT = {{ has_global_flag = mdr_gore_test }} }} {ev(39)} {news(23)} }} }}
}}
# Input: temp variable mdr_gore_c (chance out of 100). wot.21 and wot.20 are Millennium Dawn's own events: caught, escaped.
mdr_gore_hunt = {{
    set_temp_variable = {{ mdr_gore_r = random }} multiply_temp_variable = {{ mdr_gore_r = 100 }}
    if = {{ limit = {{ check_variable = {{ mdr_gore_r < mdr_gore_c }} }} country_event = {{ id = wot.21 days = 3 }} add_to_variable = {{ mdr_gore_rec = 13 }} clamp_variable = {{ var = mdr_gore_rec min = 0 max = 100 }} }}
    else = {{ country_event = {{ id = wot.20 days = 3 }} }}
}}
# Votes after 2000 on this road, for the AI (called by mdr_ai_election_target). 2004 is decided by the record; later, two terms and the other party.
mdr_gore_election_target = {{
    if = {{ limit = {{ date < 2005.1.1 }}
        set_temp_variable = {{ mdr_target_party = 1 }}
        if = {{ limit = {{ {CF('mdr_gore_president')} check_variable = {{ mdr_gore_rec > 47 }} }} set_temp_variable = {{ mdr_target_party = 2 }} }}
    }} else = {{
        set_temp_variable = {{ mdr_target_party = ruling_party }}
        if = {{ limit = {{ OR = {{ check_variable = {{ current_term > 1 }} NOT = {{ OR = {{ check_variable = {{ ruling_party = 1 }} check_variable = {{ ruling_party = 2 }} }} }} }} }}
            if = {{ limit = {{ check_variable = {{ ruling_party = 1 }} }} set_temp_variable = {{ mdr_target_party = 2 }} }} else = {{ set_temp_variable = {{ mdr_target_party = 1 }} }} }}
    }}
}}
# United States, weekly (2000 start).
mdr_gore_weekly = {{
    if = {{ limit = {{ {N(CF('mdr_fl_started'))} date < 2000.12.1 }}
        # Millennium Dawn does not count this vote: Florida does. Checked every week until the day.
        if = {{ limit = {{ date > 2000.9.1 date < 2000.11.5 }}
            if = {{ limit = {{ {FLOW} NOT = {{ AND = {{ is_ai = yes {ALT} }} }} }} {SET('generic_election_killswitch', 'mdr_fl_on')} }}
            else_if = {{ limit = {{ {CF('mdr_fl_on')} }} clr_country_flag = mdr_fl_on clr_country_flag = generic_election_killswitch }}
            {once('pick', '2000.9.1', '2000.11.5', '', 'mdr_gore_pick = yes')}
            {once('camp', '2000.10.14', '2000.11.5', CF('mdr_fl_on'), 'set_variable = { mdr_fl = 11 } if = { limit = { has_completed_focus = USA_focus_helping_al_gore_in_the_coming_election } add_to_variable = { mdr_fl = 9 } } ' + ev(1))}
        }}
    }}
    if = {{ limit = {{ {CF('mdr_gore_president')} }}
        # Out of office: a lost vote, or anything else.
        if = {{ limit = {{ NOT = {{ {GORE} }} }}
            clr_country_flag = mdr_gore_president
            if = {{ limit = {{ check_variable = {{ ruling_party = 1 }} }} {ev(70, 'days = 71')} }}
        }} else = {{
            {once('11', '2001.1.24', '2001.4.1', '', ev(11))}
            {once('12', '2001.3.8', '2001.8.1', '', ev(12))}
            {once('13', '2001.4.19', '2001.12.1', '', ev(13))}
            {once('14', '2001.6.7', '2002.1.1', '', ev(14))}
            {once('42', '2001.12.1', '2002.7.1', CF('USA_wot_enduring_freedom') + ' ' + N(COP), ev(42))}
            {once('50', '2002.3.7', '2002.12.1', N(CF('mdr_gore_hawk')), ev(50))}
            {once('71', '2002.3.28', '2002.7.1', 'country_exists = USA', news(24))}
            {once('62', '2002.10.17', '2003.1.1', '', ev(62))}
        }}
    }}
}}
# United States, daily: only what has to happen on its day.
mdr_gore_daily = {{
    if = {{ limit = {{ {CF('mdr_fl_started')} {N(CF('mdr_fl_done'))} date > 2001.1.19 }}
        if = {{ limit = {{ {CF('mdr_fl_gore')} has_government = democratic }} mdr_gore_take_office = yes }}
        else_if = {{ limit = {{ has_government = democratic }} mdr_gore_bush_office = yes }}
        else = {{ {SET('mdr_fl_done')} }}
    }}
    if = {{ limit = {{ {CF('mdr_gore_president')} {N(CF('mdr_gore_answered'))} }}
        if = {{ limit = {{ {CF('USA_wot_plot_disrupted')} }} {SET('mdr_gore_answered')} {ev(45, 'days = 6')} }}
        else_if = {{ limit = {{ {CF('USA_wot_attack_occurred')} }} {SET('mdr_gore_answered')} {ev(40, 'days = 4')} }}
    }}
}}
"""
m.write("common/scripted_effects/mdr_gore.txt", eff, "# The election of 2000 and the presidency of Al Gore. What each variable means: herramientas/make_gore.py.\n")
m.write("common/on_actions/mdr_gore_on_actions.txt", f"""on_actions = {{
    on_weekly_USA = {{ effect = {{ if = {{ limit = {{ NOT = {{ mdr_start_2020 = yes }} OR = {{ {CF('mdr_gore_president')} AND = {{ date > 2000.9.1 date < 2000.12.1 }} }} }} mdr_gore_weekly = yes }} }} }}
    on_daily_USA = {{ effect = {{ if = {{ limit = {{ OR = {{ AND = {{ {CF('mdr_fl_started')} {N(CF('mdr_fl_done'))} }} AND = {{ {CF('mdr_gore_president')} {N(CF('mdr_gore_answered'))} }} }} }} mdr_gore_daily = yes }} }} }}
    on_new_term_election = {{ effect = {{ if = {{ limit = {{ original_tag = USA NOT = {{ mdr_start_2020 = yes }} }}
        if = {{ limit = {{ {CF('mdr_fl_on')} {N(CF('mdr_fl_started'))} date < 2001.1.1 }} {SET('mdr_fl_started')} {ev(2, 'days = 3')} }}
        if = {{ limit = {{ {CF('mdr_gore_path')} }}
            # The record weighs in the vote of 2004: up to 12 points either way.
            if = {{ limit = {{ {CF('mdr_gore_president')} date < 2005.1.1 date > 2004.1.1 }}
                set_temp_variable = {{ mdr_gore_p = {{ value = mdr_gore_rec subtract = 47 multiply = 0.0023 }} }}
                set_temp_variable = {{ party_index = 2 }} set_temp_variable = {{ party_popularity_increase = mdr_gore_p }} set_temp_variable = {{ temp_outlook_increase = 0 }} change_relative_party_popularity = yes }}
            {ev(90, 'days = 17')} {ev(90, 'days = 48')} }}
    }} }} }}
}}""")
m.write("common/scripted_triggers/mdr_gore_triggers.txt", f"""
# A Democrat governs in a game where Gore won: what Bush or Trump did on that date does not happen by itself.
mdr_gore_dem_now = {{ {CF('mdr_gore_path')} check_variable = {{ ruling_party = 2 }} }}""")
m.write("common/opinion_modifiers/mdr_gore_opinion_modifiers.txt", "opinion_modifiers = { " + " ".join(f"mdr_gore_{k}_{abs(v)} = {{ value = {v} decay = 0.17 }}" for k, v in (("good", 15), ("good", 30), ("bad", -15), ("bad", -30))) + " }")
for k, v in (("good", 15), ("good", 30), ("bad", 15), ("bad", 30)): m.loc(f"mdr_gore_{k}_{v}", "La presidencia de Al Gore", "The Presidency of Al Gore")
m.write_ideas("mdr_gore_ideas")

# ================================================================ game rule
m.write("common/game_rules/mdr_gore_rules.txt", """mdr_rule_usa_2000 = { name = "MDR_RULE_USA_2000" group = "MDR_RULES_PATHS"
    default = { name = events text = "MDR_RULE_USA_2000_EVENTS" desc = "MDR_RULE_USA_2000_EVENTS_DESC" }
    """ + " ".join(f'option = {{ name = {k} text = "MDR_RULE_USA_2000_{k.upper()}" desc = "MDR_RULE_USA_2000_{k.upper()}_DESC" allow_achievements = yes }}' for k in ("bush", "gore", "random")) + " }")
m.loc("MDR_RULE_USA_2000", "Estados Unidos: la elección de 2000", "United States: the Election of 2000")
m.loc("MDR_RULE_USA_2000_EVENTS", "Según la regla Mundo", "According to the World rule")
m.loc("MDR_RULE_USA_2000_EVENTS_DESC", "Con el mundo histórico gana Bush; con el dinámico, Gore gana 43 de cada 100. Solo cuenta con Estados Unidos en manos de la IA.", "In a historical world Bush wins; in a dynamic one Gore wins 43 games in 100. Only counts with an AI United States.")
m.loc("MDR_RULE_USA_2000_BUSH", "George W. Bush", "George W. Bush")
m.loc("MDR_RULE_USA_2000_BUSH_DESC", "Cinco jueces, 537 votos y la historia que ya conocemos.", "Five justices, 537 votes and the history we already know.")
m.loc("MDR_RULE_USA_2000_GORE", "Al Gore", "Al Gore")
m.loc("MDR_RULE_USA_2000_GORE_DESC", "Florida se cuenta entera. La IA gobierna con el clima, Kioto y otra respuesta al 11 de septiembre.", "Florida is counted in full. The AI governs with the climate, Kyoto and a different answer to 11 September.")
m.loc("MDR_RULE_USA_2000_RANDOM", "Al azar", "Random")
m.loc("MDR_RULE_USA_2000_RANDOM_DESC", "Una moneda al aire. En Florida no fue muy distinto.", "A coin in the air. In Florida it was not so different.")
m.check_sprites(("GFX_decision_category_usa_congress",))
m.write_loc("mdr_gore")

# ================================================================ diagnosis: day 300 of the 2000 start, everything undone the same day
ok = lambda s: f'log = "MDR DIAG OK Gore: {s} [GetDateText]"'
bad = lambda s: f'log = "MDR DIAG FALLA Gore: {s} [GetDateText]"'
def test(c, s): return f"if = {{ limit = {{ {c} }} {ok(s)} }} else = {{ {bad(s)} add_to_variable = {{ global.mdr_gore_bad = 1 }} }}\n"
def target(rec, want): return f"set_variable = {{ mdr_gore_rec = {rec} }} mdr_ai_election_target = yes " + test(f"check_variable = {{ mdr_target_party = {want} }}", f"voto de 2004 con balance {rec}: gana el partido {want} ([?mdr_target_party|0])")
CLR = " ".join(f"clr_country_flag = {f}" for f in ("mdr_fl_done", "mdr_gore_path", "mdr_gore_president", "mdr_treaty_11", "mdr_kyoto_cost"))
m.write("common/scripted_effects/mdr_diag_gore.txt", f"""
# Automatic test of the election of 2000 (make_gore.py): both presidents take office, the treaty, the tax and the vote of 2004, and Clinton comes back.
mdr_diag_gore = {{
    set_variable = {{ global.mdr_gore_bad = 0 }}
    if = {{ limit = {{ check_variable = {{ ruling_party = 2 }} has_country_leader = {{ name = "Bill Clinton" ruling_only = yes }} {N(CF('mdr_fl_started'))} }}
        set_global_flag = mdr_gore_test
        if = {{ limit = {{ has_global_flag = USA_HISTORICAL_FOCUS_PATH }} set_global_flag = mdr_gore_test_hist }}
        if = {{ limit = {{ has_global_flag = USA_DEMOCRATS_FOCUS_PATH }} set_global_flag = mdr_gore_test_dem }}
        if = {{ limit = {{ has_global_flag = USA_REPUBLICANS_FOCUS_PATH }} set_global_flag = mdr_gore_test_rep }}
        {test("OR = { has_country_flag = mdr_fl_on date < 2000.9.9 NOT = { " + FLOW + " } USA_ai_alt_path = yes }", "el voto de 2000 queda en manos de Florida")}
        mdr_gore_take_office = yes
        {test(GORE + " check_variable = { ruling_party = 2 } has_idea = mdr_gore_contested", "asume Al Gore ([This.GetLeader], partido [?ruling_party|0])")}
        {target(71, 2)} {target(23, 1)}
        set_variable = {{ mdr_gore_votes = 55 }} mdr_gore_senate = yes
        {test("NOT = { has_country_flag = mdr_treaty_11 }", "con 55 votos el Senado rechaza Kioto")}
        set_variable = {{ mdr_gore_votes = 71 }} mdr_gore_senate = yes
        {test("has_country_flag = mdr_treaty_11", "con 71 votos Estados Unidos entra en Kioto")}
        set_variable = {{ mdr_gore_cli = mdr_cli_level }}
        mdr_gore_tax_on = yes
        {test("has_idea = mdr_cli_tax", "el impuesto al carbono cambia la ley climatica")}
        set_temp_variable = {{ mdr_strat_target = mdr_gore_cli }} if = {{ limit = {{ NOT = {{ check_variable = {{ mdr_gore_cli > 0 }} }} }} set_temp_variable = {{ mdr_strat_target = 1 }} }} mdr_cli_set = yes
        remove_ideas = mdr_gore_contested
        mdr_gore_bush_office = yes
        {test('has_country_leader = { name = "George W. Bush" ruling_only = yes } check_variable = { ruling_party = 1 }', "asume George W. Bush ([This.GetLeader], partido [?ruling_party|0])")}
        mdr_gore_mccain = yes
        {test('has_country_leader = { name = "John McCain" ruling_only = yes }', "a Gore lo reemplaza McCain ([This.GetLeader])")}
        # Everything back.
        {office(2)}
        kill_country_leader = yes
        create_country_leader = {{ name = "Bill Clinton" picture = "bill_clinton.dds" ideology = liberalism traits = {{ western_liberalism career_politician captain_of_industry }} }}
        add_to_array = {{ gov_coalition_array = 3 }} add_to_array = {{ gov_coalition_array = 18 }}
        clear_variable = liberalism_leader clear_variable = conservatism_leader set_variable = {{ current_term = 2 }}
        clear_variable = mdr_gore_rec clear_variable = mdr_gore_votes clear_variable = mdr_gore_cli
        {CLR} mdr_treaties_recalc = yes recalculate_party = yes
        clr_global_flag = USA_HISTORICAL_FOCUS_PATH clr_global_flag = USA_DEMOCRATS_FOCUS_PATH clr_global_flag = USA_REPUBLICANS_FOCUS_PATH
        if = {{ limit = {{ has_global_flag = mdr_gore_test_hist }} set_global_flag = USA_HISTORICAL_FOCUS_PATH clr_global_flag = mdr_gore_test_hist }}
        if = {{ limit = {{ has_global_flag = mdr_gore_test_dem }} set_global_flag = USA_DEMOCRATS_FOCUS_PATH clr_global_flag = mdr_gore_test_dem }}
        if = {{ limit = {{ has_global_flag = mdr_gore_test_rep }} set_global_flag = USA_REPUBLICANS_FOCUS_PATH clr_global_flag = mdr_gore_test_rep }}
        clr_global_flag = mdr_gore_test
        {test('has_country_leader = { name = "Bill Clinton" ruling_only = yes } check_variable = { ruling_party = 2 }', "Clinton vuelve y todo queda como estaba")}
    }} else = {{ log = "MDR DIAG INFO Gore: Clinton no gobierna, prueba salteada [GetDateText]" }}
    log = "MDR DIAG GORE FIN: [?global.mdr_gore_bad|0] fallas [GetDateText]"
}}
# With the diagnosis on and the game left running: who took office, and whether the answer to 11 September was respected.
mdr_diag_gore_seen = {{
    if = {{ limit = {{ {N(CF('mdr_gore_seen_1'))} date > 2001.2.1 date < 2001.6.1 }} {SET('mdr_gore_seen_1')}
        if = {{ limit = {{ is_ai = yes {N('has_global_flag = mdr_gore_ai')} {CF('mdr_fl_started')} }} {test('has_country_leader = { name = "George W. Bush" ruling_only = yes }', "en 2001 gobierna Bush, como en la historia ([This.GetLeader])")} }}
        else_if = {{ limit = {{ is_ai = yes {AIG} {CF('mdr_fl_started')} }} {test(GORE, "en 2001 gobierna Gore ([This.GetLeader])")} }} }}
    if = {{ limit = {{ {N(CF('mdr_gore_seen_2'))} date > 2003.6.1 date < 2004.1.1 is_ai = yes {CF('mdr_gore_no_iraq')} }} {SET('mdr_gore_seen_2')}
        {test("NOT = { has_war_with = IRQ } NOT = { has_country_flag = USA_wot_iraqi_freedom }", "Gore no invadio Irak")} }}
}}
""")
m.write("common/on_actions/mdr_diag_gore_on_actions.txt", f"""on_actions = {{ on_daily_USA = {{ effect = {{ if = {{ limit = {{ mdr_diag_on = yes NOT = {{ mdr_start_2020 = yes }} check_variable = {{ global.mdr_diag_days = 300 }} }} mdr_diag_gore = yes }} }} }}
    on_monthly_USA = {{ effect = {{ if = {{ limit = {{ mdr_diag_on = yes NOT = {{ mdr_start_2020 = yes }} date > 2001.2.1 date < 2004.1.1 }} mdr_diag_gore_seen = yes }} }} }} }}""")
print(len(DEC), "decisiones,", len(m.events), "eventos,", len(m.ideas), "espiritus,", len(m.es), "textos por idioma")
