"""World summits (Realpolitik): 22 real meetings on their real dates. The host picks the tone and pays for it (and may get riots), every
participant answers one event, the answers are weighed and the summit ends with a result that does something concrete.

Writes: events/mdr_summit_events.txt, common/scripted_effects/mdr_summit.txt, common/ideas/mdr_summit_ideas.txt,
common/opinion_modifiers/mdr_summit_opinion_modifiers.txt, common/on_actions/mdr_summit_on_actions.txt,
common/on_actions/mdr_diag_summit_on_actions.txt and the texts.
Run from the mod folder:  python herramientas/make_summits.py          (then anotar_eventos.py and make_diag_opciones.py)

No periodic cost: at the start of a game each summit is scheduled once with a delayed event on the United States.
With the historical rule a listed AI answers what its government answered (`hist` and `but`); Al Gore's United States has its own answer
(`gore`), and a government that is no longer the real kind answers by its own lights. The generator checks that the real answers give the
real result.

Not repeated here: the votes of MERCOSUR, BRICS and the other organisations, the FTAA vote (mdr_alca, Mar del Plata only has its host),
Kyoto and Paris (mdr_treaties), and Millennium Dawn's own events on Genoa (italy_md.60), Bucharest for Ukraine
(ukraine_our_ukraine.10) and the Toronto riots (canada_md_politics.14).
"""
import re

from mdr_gen import DYN, HIST, MD, O, Mod, influence

LEN = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)   # the game has no leap years
PREP = 45
NATO, GLOBAL = "nato", "global"


def day(date):
    y, mo, d = date
    return y * 365 + sum(LEN[:mo - 1]) + d - 1


def money(p):
    """Treasury, in % of GDP (negative: spends)."""
    return f"set_temp_variable = {{ treasury_change = {{ value = gdp_total multiply = {f'{p / 100:.5f}'.rstrip('0')} }} }} modify_treasury_effect = yes"


def debt(p):
    return f"set_temp_variable = {{ debt_change = {{ value = gdp_total multiply = {f'{p / 100:.5f}'.rstrip('0')} }} }} modify_debt_effect = yes"


def idea(k, days):
    return f"add_timed_idea = {{ idea = mdr_sum_{k} days = {days} }}"


def opinion(target, mod):
    """Both ways, between the scope and `target`, when it is not itself."""
    return (f"if = {{ limit = {{ country_exists = {target} NOT = {{ original_tag = {target} }} }} add_opinion_modifier = {{ target = {target} modifier = {mod} }} "
            f"reverse_add_opinion_modifier = {{ target = {target} modifier = {mod} }} }}")


def A(es, en, tes, ten, eff="", v=1, lean=""):
    """A participant's answer: text, tooltip, effects, vote (1 for the ambitious road, 0 halfway, -1 against)."""
    return dict(es=es, en=en, tes=tes, ten=ten, eff=eff, v=v, lean=lean)


G7 = ["USA", "ENG", "FRA", "GER", "ITA", "JAP", "CAN"]
G8 = G7 + ["SOV"]
G20 = G7 + ["SOV", "CHI", "RAJ", "BRA", "MEX", "ARG", "SAF", "SAU", "TUR", "IND", "KOR", "AST"]
NATOM = ["USA", "ENG", "FRA", "GER", "ITA", "CAN", "SPR", "POL", "TUR", "HOL", "DEN", "CZE", "POR"]
AMER = ["USA", "CAN", "MEX", "BRA", "ARG", "CHL", "COL", "PRU", "VEN", "BOL", "URG"]
POOR = ["ETH", "TNZ", "ZAM", "MOZ", "UGA", "SEN", "RWA", "BOL", "HON", "NIC", "MLW", "BEN"]
WEIGHT = {"USA": 3, "CHI": 2, "SOV": 2, "ENG": 2, "FRA": 2, "GER": 2, "JAP": 2, "RAJ": 2}
WEST = ["USA", "CAN", "ENG", "FRA", "GER", "ITA", "SPR", "HOL", "DEN", "CZE", "POR", "JAP", "AST", "KOR"]
PATHS = {"ARG": ("arg", ["alianza", "junta", "menem", "modelo"]), "MEX": ("mex", ["izquierda", "latina", "norte", "pri"]),
         "SAF": ("saf", ["gendarme", "mbeki", "oposicion", "radical"])}

# Spirits: key -> (picture, modifiers, es, en, desc es, desc en)
P, R, X = "productivity_growth_modifier", "research_speed_factor", "resource_export_multiplier_modifier"
IDEAS = {
    "goals": ("internet_icon", {P: 0.023, "stability_factor": 0.011}, "Metas del Milenio", "Millennium Goals", "Escuelas, vacunas y agua: lo prometido se mide.", "Schools, vaccines and water: what was promised is measured."),
    "open_trade": ("economic_road_idea", {X: 0.043, P: 0.019}, "Comercio más abierto", "Freer Trade", "Menos trabas en las aduanas.", "Fewer barriers at customs."),
    "shield": ("economic_road_idea", {"consumer_goods_factor": 0.009, "stability_factor": 0.019}, "Industria protegida", "Sheltered Industry", "Las fábricas de casa respiran; los precios suben.", "Home factories breathe; prices rise."),
    "health": ("internet_icon", {"stability_factor": 0.017}, "Fondo de salud", "Health Fund", "Remedios que antes no llegaban.", "Medicines that did not arrive before."),
    "readiness": ("internet_icon", {"army_org_factor": 0.029}, "Fuerzas de respuesta", "Response Forces", "Brigadas listas para salir en días.", "Brigades ready to leave within days."),
    "rearm": ("internet_icon", {"industrial_capacity_factory": 0.047, "consumer_goods_factor": 0.011}, "Compromiso de gasto militar", "Defence Spending Pledge", "Más plata para los cuarteles, menos para el resto.", "More money for the barracks, less for everything else."),
    "stimulus": ("economic_road_idea", {P: 0.043, "production_speed_buildings_factor": 0.047}, "Estímulo coordinado", "Coordinated Stimulus", "Todos gastan a la vez para que nadie quede atrás.", "Everyone spends at once so that no one is left behind."),
    "austerity": ("economic_road_idea", {"stability_factor": -0.019, "political_power_factor": -0.047}, "Ajuste prometido", "Promised Austerity", "Las cuentas mejoran y la calle protesta.", "The books improve and the street protests."),
    "clean": ("internet_icon", {"mdr_pollution_factor": -0.047, "consumer_goods_factor": 0.007}, "Compromiso climático", "Climate Pledge", "Menos humo, a un precio.", "Less smoke, at a price."),
    "agenda": ("internet_icon", {P: 0.019, R: 0.013}, "Agenda 2030", "2030 Agenda", "Diecisiete objetivos y quince años.", "Seventeen goals and fifteen years."),
    "rules": ("economic_road_idea", {"stability_factor": 0.013, P: 0.011}, "Bancos vigilados", "Watched Banks", "Los bancos guardan más antes de prestar.", "Banks keep more before they lend."),
}

# Every summit: id, date, host, hist (letter the listed AI takes), real (True: the ambitious road won), but (tag -> letter), gore (letter),
# prep (the host's historical tone, a/b/c), riot (chance in %, None: Millennium Dawn tells it or there was none), realriot.
S = []


def summit(n, date, host, who, kind, es, en, des, den, opts, hist, real, but, gore, prep, riot, realriot, ok, bad, on_pass="", on_fail="", cond="", pics=("GFX_political_deal", "GFX_news_press_conference"), extra=None):
    S.append(dict(n=n, date=date, host=host, who=who, kind=kind, es=es, en=en, des=des, den=den, opts=opts, hist=hist, real=real, but=but, gore=gore,
                  prep=prep, riot=riot, realriot=realriot, ok=ok, bad=bad, on_pass=on_pass, on_fail=on_fail, cond=cond, pics=pics, extra=extra))


UN, NAT, TRD, ENV = "GFX_UN_gen_assembly", "GFX_NATO_picture", "GFX_political_deal", "GFX_EUU_environmental_treaty"
NUN, NNAT, NTRD, NPR = "GFX_news_press_conference", "GFX_news_nato", "GFX_news_trade_agreement", "GFX_news_press_conference"

summit(1, (2000, 9, 6), "USA", ["USA", "ENG", "FRA", "GER", "ITA", "JAP", "CAN", "SOV", "CHI", "RAJ", "BRA", "MEX", "ARG", "SAF", "NIG", "EGY", "IND", "ETH", "TNZ"], GLOBAL,
    "Cumbre del Milenio", "Millennium Summit",
    "Casi todos los jefes de Estado del mundo se juntan en Nueva York para fijar metas para 2015: la mitad de la pobreza extrema, escuela primaria para todos, menos muertes de madres y niños. Firmar es fácil. Pagar, no tanto.",
    "Nearly every head of state gathers in New York to set targets for 2015: half the extreme poverty, primary school for all, fewer mothers and children dying. Signing is easy. Paying, less so.",
    [A("Firmar y poner la plata", "Sign and put up the money", "Cuesta §R0,19%§! del PIB y da diez años de Metas del Milenio.", "Costs §R0.19%§! of GDP and gives ten years of Millennium Goals.", f"{idea('goals', 3650)} hidden_effect = {{ {money(-0.19)} }}"),
     A("Firmar la declaración", "Sign the declaration", "Suma §G19§! de poder político.", "Adds §G19§! political power.", "add_political_power = 19", v=1),
     A("Las metas son asunto de cada país", "Targets are each country's business", "Ahorra plata y capital; el resto lo nota.", "Saves money and capital; the others notice.", "add_political_power = 37", v=-1, lean="nationalist")],
    "b", True, {"ENG": "a", "FRA": "a"}, "a", "a", None, False,
    ("Se aprueban las Metas del Milenio", "Millennium Goals adopted", "La Asamblea cierra con ocho objetivos y una fecha: 2015.", "The Assembly closes with eight goals and a date: 2015."),
    ("La cumbre termina sin metas", "Summit ends without targets", "Nueva York se queda en discursos. No habrá objetivos comunes.", "New York ends in speeches. There will be no common goals."),
    on_pass="add_political_power = 13", pics=(UN, NUN))

summit(2, (2001, 4, 20), "CAN", AMER, "",
    "Cumbre de las Américas de Quebec", "Quebec Summit of the Americas",
    "Treinta y cuatro presidentes discuten un área de libre comercio de Alaska a Tierra del Fuego para 2005. Afuera, miles de manifestantes empujan las vallas. Adentro, Venezuela pone reparos.",
    "Thirty-four presidents discuss a free trade area from Alaska to Tierra del Fuego by 2005. Outside, thousands of protesters push at the fences. Inside, Venezuela raises objections.",
    [A("Apoyar el ALCA con fecha", "Back the FTAA with a date", "Acerca a Washington y prepara el sí en 2005.", "Draws closer to Washington and prepares a yes in 2005.", f"set_country_flag = mdr_sum_alca_yes hidden_effect = {{ {opinion('USA', 'mdr_sum_partner')} }}"),
     A("Seguir negociando, sin apuro", "Keep negotiating, no hurry", "Suma §G23§! de poder político.", "Adds §G23§! political power.", "add_political_power = 23", v=0),
     A("Rechazarlo desde ahora", "Reject it now", "La industria de casa respira, Washington toma nota.", "Home industry breathes, Washington takes note.", f"set_country_flag = mdr_sum_alca_no {idea('shield', 1095)} hidden_effect = {{ {opinion('USA', 'mdr_sum_quarrel')} }}", v=-1, lean="communism")],
    "a", True, {"BRA": "b", "ARG": "b", "VEN": "c", "URG": "b"}, "a", "b", 71, True,
    ("Quebec fija fecha para el ALCA", "Quebec sets a date for the FTAA", "Los presidentes prometen tener el acuerdo listo en 2005.", "The presidents promise to have the agreement ready by 2005."),
    ("El ALCA se enfría en Quebec", "The FTAA cools in Quebec", "No hay fecha ni entusiasmo para el área de libre comercio.", "There is neither a date nor enthusiasm for the free trade area."),
    pics=("GFX_handshake_black", NTRD))

summit(3, (2001, 7, 20), "ITA", G8, "",
    "Cumbre del G8 de Génova", "G8 Summit in Genoa",
    "Los ocho se encierran en el centro de una ciudad sitiada. Sobre la mesa: un fondo mundial contra el sida, la tuberculosis y la malaria, y qué hacer con la deuda de los más pobres.",
    "The eight shut themselves inside a besieged city centre. On the table: a global fund against AIDS, tuberculosis and malaria, and what to do about the debt of the poorest.",
    [A("Aportar fuerte al Fondo Mundial", "Give generously to the Global Fund", "Cuesta §R0,11%§! del PIB y da cinco años de Fondo de salud.", "Costs §R0.11%§! of GDP and gives five years of Health Fund.", f"{idea('health', 1825)} hidden_effect = {{ {money(-0.11)} }}"),
     A("Un aporte simbólico", "A token contribution", "Cuesta §R0,03%§! del PIB.", "Costs §R0.03%§! of GDP.", f"add_political_power = 11 hidden_effect = {{ {money(-0.03)} }}", v=1),
     A("Primero nuestras cuentas", "Our own books first", "No se gasta nada.", "Nothing is spent.", "add_political_power = 23", v=-1, lean="nationalist")],
    "a", True, {"SOV": "b"}, "a", "b", None, False,
    ("Nace el Fondo Mundial contra el sida", "A Global Fund against AIDS is born", "Génova deja un fondo para remedios, y un recuerdo amargo en las calles.", "Genoa leaves a fund for medicines, and a bitter memory on the streets."),
    ("Génova no deja nada", "Genoa leaves nothing", "El G8 se despide sin fondo y con la ciudad destrozada.", "The G8 leaves with no fund and a wrecked city."))

summit(4, (2001, 11, 10), "QAT", ["USA", "ENG", "FRA", "GER", "JAP", "CAN", "CHI", "RAJ", "BRA", "ARG", "SAF", "MEX", "EGY", "AST", "QAT"], GLOBAL,
    "Conferencia de la OMC en Doha", "WTO Conference in Doha",
    "Dos meses después de las Torres, los ministros de comercio quieren demostrar que el mundo sigue abierto. Los países en desarrollo piden que esta ronda trate de una vez los subsidios agrícolas de los ricos.",
    "Two months after the Towers, trade ministers want to show that the world is still open. Developing countries demand that this round at last deal with the farm subsidies of the rich.",
    [A("Lanzar una ronda amplia", "Launch a broad round", "Cinco años de comercio más abierto si sale.", "Five years of freer trade if it passes.", "set_country_flag = mdr_sum_doha_in add_political_power = -13"),
     A("Solo si se habla del campo", "Only if farming is on the table", "Se apoya, con condiciones. §G17§! de poder político.", "Supported, with conditions. §G17§! political power.", "set_country_flag = mdr_sum_doha_in add_political_power = 17", v=1),
     A("Bloquear la ronda", "Block the round", "Tres años de industria protegida.", "Three years of sheltered industry.", idea("shield", 1095), v=-1, lean="communism")],
    "a", True, {"RAJ": "b", "BRA": "b", "SAF": "b", "ARG": "b", "EGY": "b"}, "a", "b", None, False,
    ("Se lanza la Ronda de Doha", "The Doha Round is launched", "Ciento cuarenta países acuerdan negociar otra apertura del comercio.", "A hundred and forty countries agree to negotiate another opening of trade."),
    ("Doha fracasa", "Doha fails", "No habrá ronda nueva: cada uno cuida lo suyo.", "There will be no new round: each looks after its own."),
    on_pass=f"if = {{ limit = {{ has_country_flag = mdr_sum_doha_in }} {idea('open_trade', 1825)} }}", pics=(TRD, NTRD))

summit(5, (2002, 11, 21), "CZE", NATOM, NATO,
    "Cumbre de la OTAN en Praga", "NATO Summit in Prague",
    "La alianza invita a siete países del Este y discute cómo pelear lejos de casa: una fuerza de respuesta que salga en días, y capacidades que los europeos no tienen.",
    "The alliance invites seven eastern countries and discusses how to fight far from home: a response force that can leave within days, and capabilities the Europeans lack.",
    [A("Poner brigadas en la fuerza de respuesta", "Commit brigades to the response force", "Cuesta §R0,09%§! del PIB; cinco años de mejor organización.", "Costs §R0.09%§! of GDP; five years of better organisation.", f"{idea('readiness', 1825)} hidden_effect = {{ {money(-0.09)} }}"),
     A("Apoyar sin poner tropas", "Support without troops", "Suma §G19§! de poder político.", "Adds §G19§! political power.", "add_political_power = 19", v=1),
     A("La alianza ya es bastante grande", "The alliance is big enough", "Moscú lo agradece, Washington no.", "Moscow is grateful, Washington is not.", f"add_political_power = 29 hidden_effect = {{ {opinion('SOV', 'mdr_sum_partner')} {opinion('USA', 'mdr_sum_quarrel')} }}", v=-1, lean="nationalist")],
    "a", True, {"TUR": "b", "POR": "b", "CZE": "b"}, "a", "b", 17, False,
    ("Praga abre la puerta al Este", "Prague opens the door to the east", "La OTAN invita a siete países y crea una fuerza de respuesta.", "NATO invites seven countries and creates a response force."),
    ("La OTAN se frena en Praga", "NATO balks in Prague", "No hay fuerza de respuesta: los aliados no quieren ir más lejos.", "There is no response force: the allies will go no further."),
    pics=(NAT, NNAT))

summit(6, (2005, 7, 6), "ENG", G8, "",
    "Cumbre del G8 de Gleneagles", "G8 Summit in Gleneagles",
    "Londres quiere que esta cumbre sea la de África: duplicar la ayuda y borrar la deuda de los países más pobres con los organismos internacionales. En las calles piden que la pobreza pase a la historia.",
    "London wants this to be Africa's summit: double the aid and cancel the debt the poorest countries owe the international lenders. In the streets they ask for poverty to be made history.",
    [A("Perdonar la deuda y duplicar la ayuda", "Cancel the debt and double aid", "Cuesta §R0,17%§! del PIB; los países pobres quedan con mucha menos deuda.", "Costs §R0.17%§! of GDP; the poor countries are left with far less debt.", f"hidden_effect = {{ {money(-0.17)} {influence('THIS', 'ETH', 3)} {influence('THIS', 'TNZ', 3)} }}"),
     A("Perdonar solo parte", "Forgive only part", "Cuesta §R0,06%§! del PIB.", "Costs §R0.06%§! of GDP.", f"add_political_power = 11 hidden_effect = {{ {money(-0.06)} }}", v=0),
     A("Las deudas se pagan", "Debts are to be paid", "Nada de dinero; los banqueros lo aprueban.", "No money; the bankers approve.", "add_political_power = 17 hidden_effect = { set_temp_variable = { temp_opinion = 5 } change_international_bankers_opinion = yes }", v=-1, lean="nationalist")],
    "a", True, {"SOV": "b", "JAP": "b"}, "a", "b", 17, False,
    ("Gleneagles perdona la deuda de los más pobres", "Gleneagles cancels the debt of the poorest", "El G8 borra miles de millones y promete más ayuda para África.", "The G8 wipes out billions and promises more aid to Africa."),
    ("África vuelve a esperar", "Africa waits again", "El G8 no se pone de acuerdo sobre la deuda.", "The G8 fails to agree on debt."),
    extra="debt", pics=(TRD, NUN))

summit(7, (2005, 11, 4), "ARG", [], "",
    "Cumbre de las Américas de Mar del Plata", "Mar del Plata Summit of the Americas", "", "", [],
    "a", True, {}, "a", "a", 83, True, (), (), cond="")

summit(8, (2008, 4, 2), "ROM", NATOM + ["ROM"], NATO,
    "Cumbre de la OTAN en Bucarest", "NATO Summit in Bucharest",
    "Ucrania y Georgia piden el plan de adhesión. Washington empuja; Berlín y París temen la reacción de Rusia. Lo que se decida acá va a pesar durante años.",
    "Ukraine and Georgia ask for a membership plan. Washington pushes; Berlin and Paris fear Russia's reaction. What is decided here will weigh for years.",
    [A("Darles el plan de adhesión ya", "Give them the membership plan now", "Si gana, Ucrania y Georgia pueden pedir el ingreso desde 2010. Rusia se enfurece.", "If it wins, Ukraine and Georgia may apply from 2010. Russia is furious.", f"hidden_effect = {{ {opinion('UKR', 'mdr_sum_partner')} {opinion('GEO', 'mdr_sum_partner')} {opinion('SOV', 'mdr_sum_quarrel')} }}"),
     A("Algún día serán miembros, sin fecha", "They will be members one day, with no date", "La fórmula que no deja contento a nadie. §G13§! de poder político.", "The formula that pleases no one. §G13§! political power.", "add_political_power = 13", v=-1),
     A("Decir que no", "Say no", "Moscú lo agradece.", "Moscow is grateful.", f"add_political_power = 7 hidden_effect = {{ {opinion('SOV', 'mdr_sum_partner')} {opinion('UKR', 'mdr_sum_quarrel')} }}", v=-1, lean="nationalist")],
    "b", False, {"USA": "a", "CAN": "a", "POL": "a", "CZE": "a", "ROM": "a", "DEN": "a"}, "a", "b", 17, False,
    ("Ucrania y Georgia entran en la antesala", "Ukraine and Georgia enter the waiting room", "La OTAN les da el plan de adhesión. Rusia promete responder.", "NATO gives them the membership plan. Russia promises an answer."),
    ("Bucarest promete sin fecha", "Bucharest promises with no date", "Ucrania y Georgia «serán miembros», algún día. No hay plan de adhesión.", "Ukraine and Georgia «will become members», some day. There is no membership plan."),
    on_pass="", extra="bucharest", pics=(NAT, NNAT))

summit(9, (2008, 11, 15), "USA", G20, "",
    "Primera cumbre del G20 en Washington", "First G20 Summit in Washington",
    "Los bancos se caen y el G7 ya no alcanza. Por primera vez los jefes de las veinte economías más grandes se sientan juntos para evitar otra Gran Depresión.",
    "Banks are falling and the G7 is no longer enough. For the first time the leaders of the twenty largest economies sit down together to avoid another Great Depression.",
    [A("Estímulo coordinado", "Coordinated stimulus", "Cuesta §R0,9%§! del PIB; dos años de Estímulo coordinado.", "Costs §R0.9%§! of GDP; two years of Coordinated Stimulus.", f"{idea('stimulus', 730)} hidden_effect = {{ {money(-0.9)} }}"),
     A("Más reglas, sin gastar", "More rules, no spending", "Cinco años de Bancos vigilados.", "Five years of Watched Banks.", idea("rules", 1825), v=1),
     A("Cada uno se salva solo", "Every country for itself", "Tres años de industria protegida.", "Three years of sheltered industry.", idea("shield", 1095), v=-1, lean="nationalist")],
    "a", True, {"GER": "b", "SAU": "b", "IND": "b"}, "a", "a", 17, False,
    ("El G20 se hace cargo de la crisis", "The G20 takes charge of the crisis", "Las grandes economías acuerdan gastar juntas y vigilar a los bancos.", "The large economies agree to spend together and watch the banks."),
    ("El G20 se divide en plena crisis", "The G20 splits in mid-crisis", "Cada gobierno se vuelve a su casa a salvar lo suyo.", "Every government goes home to save its own."),
    on_pass="add_stability = 0.013", pics=(TRD, "GFX_news_2017_Riyadh_Summit"))

summit(10, (2009, 4, 2), "ENG", G20, "",
    "Cumbre del G20 de Londres", "London G20 Summit",
    "El comercio mundial se desploma. Sobre la mesa: un billón para el Fondo Monetario, listas negras de paraísos fiscales y la promesa de no levantar aduanas.",
    "World trade is collapsing. On the table: a trillion for the Monetary Fund, blacklists of tax havens and a promise not to raise tariffs.",
    [A("Capitalizar el Fondo", "Recapitalise the Fund", "Cuesta §R0,23%§! del PIB; más peso en los organismos.", "Costs §R0.23%§! of GDP; more weight in the institutions.", f"add_political_power = 37 hidden_effect = {{ {money(-0.23)} set_temp_variable = {{ temp_opinion = 7 }} change_international_bankers_opinion = yes }}"),
     A("Perseguir los paraísos fiscales", "Go after the tax havens", "Entra el §G0,07%§! del PIB; los mercados se quejan.", "§G0.07%§! of GDP comes in; the markets complain.", f"hidden_effect = {{ {money(0.07)} set_temp_variable = {{ temp_opinion = -5 }} change_wall_street_opinion = yes }}", v=1),
     A("No poner un peso", "Not a penny", "Nada cambia en casa.", "Nothing changes at home.", "add_political_power = 17", v=-1, lean="nationalist")],
    "a", True, {"FRA": "b", "GER": "b", "ARG": "b", "SAU": "a"}, "a", "a", 71, True,
    ("Londres inyecta un billón", "London puts in a trillion", "El G20 refuerza el Fondo Monetario y promete no cerrar las aduanas.", "The G20 reinforces the Monetary Fund and promises not to close its borders to trade."),
    ("Londres promete mucho y firma poco", "London promises much and signs little", "No hay plata nueva para el Fondo.", "There is no new money for the Fund."),
    on_pass="add_stability = 0.009", pics=(TRD, NUN))

summit(11, (2009, 12, 7), "DEN", ["USA", "CHI", "RAJ", "BRA", "SOV", "JAP", "ENG", "FRA", "GER", "CAN", "AST", "SAF", "MEX", "IND", "SAU", "DEN"], GLOBAL,
    "Conferencia del clima de Copenhague", "Copenhagen Climate Conference",
    "Se suponía que de acá saldría el reemplazo de Kioto, obligatorio y para todos. China no quiere que la controlen, Washington no tiene al Senado y los países pobres piden que pague el que ensució primero.",
    "This was supposed to produce Kyoto's successor, binding and for everyone. China does not want to be inspected, Washington does not have the Senate and the poor countries want whoever polluted first to pay.",
    [A("Un tratado obligatorio", "A binding treaty", "Cuesta §R0,13%§! del PIB; diez años de Compromiso climático si sale.", "Costs §R0.13%§! of GDP; ten years of Climate Pledge if it passes.", f"set_country_flag = mdr_sum_cop_in hidden_effect = {{ {money(-0.13)} }}"),
     A("Un acuerdo de buenas intenciones", "An accord of good intentions", "Sin obligaciones. §G19§! de poder político.", "No obligations. §G19§! political power.", "add_political_power = 19", v=-1),
     A("Nada que limite nuestra industria", "Nothing that limits our industry", "Dos años de industria protegida.", "Two years of sheltered industry.", idea("shield", 730), v=-1, lean="nationalist")],
    "b", False, {"ENG": "a", "FRA": "a", "GER": "a", "DEN": "a", "BRA": "a", "CHI": "c", "SAU": "c"}, "a", "b", 53, True,
    ("Copenhague firma un tratado obligatorio", "Copenhagen signs a binding treaty", "Contra todo pronóstico, hay metas con castigo para todos.", "Against all odds, there are enforceable targets for everyone."),
    ("Copenhague se queda en promesas", "Copenhagen ends in promises", "Un papel sin obligaciones, escrito entre pocos a último momento.", "A paper with no obligations, written by a few at the last minute."),
    on_pass=f"if = {{ limit = {{ has_country_flag = mdr_sum_cop_in }} {idea('clean', 3650)} }}", pics=(ENV, NUN))

summit(12, (2010, 6, 26), "CAN", G20, "",
    "Cumbre del G20 de Toronto", "Toronto G20 Summit",
    "Pasado el susto, llegan las facturas. Europa quiere recortar déficits; Washington teme que si todos ajustan a la vez la recuperación se apague.",
    "The scare is over and the bills arrive. Europe wants to cut deficits; Washington fears that if everyone tightens at once the recovery will die.",
    [A("Reducir el déficit a la mitad", "Halve the deficit", "La deuda baja un §G1,3%§! del PIB; tres años de Ajuste prometido.", "Debt falls by §G1.3%§! of GDP; three years of Promised Austerity.", f"{idea('austerity', 1095)} hidden_effect = {{ {debt(-1.3)} }}"),
     A("Ajustar de a poco", "Adjust gradually", "Suma §G19§! de poder político.", "Adds §G19§! political power.", "add_political_power = 19", v=0),
     A("Seguir gastando", "Keep spending", "Cuesta §R0,43%§! del PIB; un año de Estímulo coordinado.", "Costs §R0.43%§! of GDP; a year of Coordinated Stimulus.", f"{idea('stimulus', 365)} hidden_effect = {{ {money(-0.43)} }}", v=-1)],
    "a", True, {"USA": "b", "CHI": "b", "RAJ": "c", "BRA": "c", "ARG": "c", "IND": "b", "TUR": "b"}, "b", "b", None, False,
    ("Toronto elige el ajuste", "Toronto chooses austerity", "Las economías ricas prometen partir sus déficits por la mitad.", "The rich economies promise to halve their deficits."),
    ("Toronto sigue apostando al gasto", "Toronto keeps betting on spending", "No habrá ajuste coordinado.", "There will be no coordinated austerity."), pics=(TRD, NUN))

summit(13, (2010, 11, 19), "POR", NATOM, NATO,
    "Cumbre de la OTAN en Lisboa", "NATO Summit in Lisbon",
    "Un escudo antimisiles para toda Europa y una invitación a Rusia para sumarse. En Kabul, una fecha de salida: 2014.",
    "A missile shield for all of Europe and an invitation to Russia to join it. For Kabul, an exit date: 2014.",
    [A("Escudo, con Rusia invitada", "The shield, with Russia invited", "Cuesta §R0,07%§! del PIB; mejora la relación con Moscú.", "Costs §R0.07%§! of GDP; relations with Moscow improve.", f"{idea('readiness', 1095)} hidden_effect = {{ {money(-0.07)} {opinion('SOV', 'mdr_sum_partner')} }}"),
     A("Escudo sin Rusia", "The shield without Russia", "Cuesta §R0,07%§! del PIB; Moscú protesta.", "Costs §R0.07%§! of GDP; Moscow protests.", f"{idea('readiness', 1095)} hidden_effect = {{ {money(-0.07)} {opinion('SOV', 'mdr_sum_quarrel')} }}", v=1),
     A("No hay plata para escudos", "There is no money for shields", "No se gasta nada.", "Nothing is spent.", "add_political_power = 23", v=-1)],
    "a", True, {"POL": "b", "CZE": "b"}, "a", "b", 17, False,
    ("Lisboa aprueba el escudo antimisiles", "Lisbon approves the missile shield", "La alianza se cubre y fija 2014 para dejar Afganistán.", "The alliance covers itself and sets 2014 to leave Afghanistan."),
    ("No habrá escudo", "There will be no shield", "Los aliados no quieren pagarlo.", "The allies will not pay for it."), pics=(NAT, NNAT))

summit(14, (2014, 9, 4), "ENG", NATOM + ["EST", "LAT", "LIT", "ROM"], NATO,
    "Cumbre de la OTAN en Gales", "NATO Summit in Wales",
    "Después de Crimea la alianza vuelve a mirar al Este. La propuesta: gastar el 2 por ciento del PIB en defensa antes de diez años.",
    "After Crimea the alliance looks east again. The proposal: spend 2 per cent of GDP on defence within ten years.",
    [A("Comprometerse al dos por ciento", "Commit to two per cent", "Diez años de Compromiso de gasto militar.", "Ten years of Defence Spending Pledge.", idea("rearm", 3650)),
     A("Firmar y ver más adelante", "Sign and see later", "Suma §G23§! de poder político; Washington toma nota.", "Adds §G23§! political power; Washington takes note.", "add_political_power = 23", v=1),
     A("Negarse", "Refuse", "Washington no lo olvida.", "Washington does not forget.", f"add_political_power = 31 hidden_effect = {{ {opinion('USA', 'mdr_sum_quarrel')} }}", v=-1)],
    "b", True, {"USA": "a", "ENG": "a", "POL": "a", "EST": "a", "LAT": "a", "LIT": "a", "ROM": "a"}, "a", "b", 17, False,
    ("Los aliados prometen el dos por ciento", "Allies promise two per cent", "Gales deja una meta de gasto con plazo de diez años.", "Wales leaves a spending target with a ten-year deadline."),
    ("Gales no logra la promesa", "Wales fails to get the pledge", "La meta del dos por ciento se queda en el camino.", "The two per cent target falls by the wayside."), pics=(NAT, NNAT))

summit(15, (2015, 9, 25), "USA", ["USA", "ENG", "FRA", "GER", "JAP", "CAN", "CHI", "RAJ", "BRA", "MEX", "SOV", "SAF", "NIG", "EGY", "IND"], GLOBAL,
    "Cumbre de Desarrollo Sostenible", "Sustainable Development Summit",
    "Vencen las Metas del Milenio. Nueva York discute las que siguen: diecisiete objetivos, del hambre al océano, para 2030.",
    "The Millennium Goals expire. New York discusses what comes next: seventeen goals, from hunger to the oceans, for 2030.",
    [A("Adoptar la agenda y financiarla", "Adopt the agenda and fund it", "Cuesta §R0,13%§! del PIB; diez años de Agenda 2030.", "Costs §R0.13%§! of GDP; ten years of 2030 Agenda.", f"{idea('agenda', 3650)} hidden_effect = {{ {money(-0.13)} }}"),
     A("Adoptarla sin plata", "Adopt it without money", "Suma §G19§! de poder político.", "Adds §G19§! political power.", "add_political_power = 19", v=1),
     A("No atarse a una agenda ajena", "Stay out of someone else's agenda", "Suma §G29§! de poder político.", "Adds §G29§! political power.", "add_political_power = 29", v=-1, lean="nationalist")],
    "b", True, {"ENG": "a", "GER": "a", "FRA": "a"}, "a", "a", 7, False,
    ("Se aprueba la Agenda 2030", "The 2030 Agenda is adopted", "Diecisiete objetivos firmados por todos.", "Seventeen goals signed by all."),
    ("No hay agenda para 2030", "No agenda for 2030", "Las metas del Milenio no tienen heredero.", "The Millennium Goals have no heir."), pics=(UN, NUN))

summit(16, (2016, 7, 8), "POL", NATOM + ["EST", "LAT", "LIT", "ROM"], NATO,
    "Cumbre de la OTAN en Varsovia", "NATO Summit in Warsaw",
    "Los bálticos y Polonia piden tropas aliadas en su suelo. Moscú avisa que lo va a tomar como una provocación.",
    "The Baltic states and Poland ask for allied troops on their soil. Moscow warns that it will take it as a provocation.",
    [A("Desplegar batallones en el Este", "Deploy battalions to the east", "Cuesta §R0,06%§! del PIB; Rusia se enoja.", "Costs §R0.06%§! of GDP; Russia is angered.", f"{idea('readiness', 1825)} hidden_effect = {{ {money(-0.06)} {opinion('SOV', 'mdr_sum_quarrel')} }}"),
     A("Ejercicios, pero sin bases", "Exercises, but no bases", "Suma §G17§! de poder político.", "Adds §G17§! political power.", "add_political_power = 17", v=0),
     A("Hablar con Moscú", "Talk to Moscow", "La relación mejora; el Este se siente solo.", "Relations improve; the east feels alone.", f"add_political_power = 11 hidden_effect = {{ {opinion('SOV', 'mdr_sum_partner')} {opinion('POL', 'mdr_sum_quarrel')} }}", v=-1, lean="nationalist")],
    "a", True, {"ITA": "a", "TUR": "b", "POR": "b"}, "a", "b", 23, False,
    ("Tropas aliadas en el Báltico", "Allied troops in the Baltic", "Varsovia manda cuatro batallones al flanco este.", "Warsaw sends four battalions to the eastern flank."),
    ("La OTAN no mueve tropas", "NATO moves no troops", "El Este se queda con los ejercicios.", "The east is left with exercises."), pics=(NAT, NNAT))

summit(17, (2017, 7, 7), "GER", G20, "",
    "Cumbre del G20 de Hamburgo", "Hamburg G20 Summit",
    "Un G20 contra el proteccionismo en una ciudad en llamas. La pregunta es si todavía se puede escribir un comunicado que diga «comercio libre» y «clima».",
    "A G20 against protectionism in a city on fire. The question is whether a communiqué can still be written that says «free trade» and «climate».",
    [A("Defender el comercio abierto y París", "Stand for open trade and Paris", "Cinco años de comercio más abierto si sale.", "Five years of freer trade if it passes.", "set_country_flag = mdr_sum_hh_in add_political_power = -11"),
     A("Un texto que sirva para todos", "A text that suits everyone", "Suma §G19§! de poder político.", "Adds §G19§! political power.", "add_political_power = 19", v=0),
     A("Primero nuestros trabajadores", "Our workers first", "Tres años de industria protegida.", "Three years of sheltered industry.", idea("shield", 1095), v=-1, lean="nationalist")],
    "a", True, {"USA": "c", "SAU": "b", "TUR": "b", "SOV": "b"}, "a", "b", 89, True,
    ("Hamburgo sostiene el libre comercio", "Hamburg upholds free trade", "Con humo en las calles, el comunicado rechaza el proteccionismo.", "With smoke in the streets, the communiqué rejects protectionism."),
    ("Hamburgo se rinde al proteccionismo", "Hamburg gives in to protectionism", "No hay comunicado contra las aduanas.", "There is no communiqué against tariffs."),
    on_pass=f"if = {{ limit = {{ has_country_flag = mdr_sum_hh_in }} {idea('open_trade', 1825)} }}", pics=(TRD, NTRD))

summit(18, (2018, 11, 30), "ARG", G20, "",
    "Cumbre del G20 de Buenos Aires", "Buenos Aires G20 Summit",
    "Washington y Pekín llegan en plena guerra de aranceles. La cena de los dos presidentes puede frenarla o hacerla escalar.",
    "Washington and Beijing arrive in the middle of a tariff war. Their presidents' dinner can stop it or make it worse.",
    [A("Empujar una tregua comercial", "Push for a trade truce", "Cinco años de comercio más abierto si sale.", "Five years of freer trade if it passes.", "set_country_flag = mdr_sum_ba_in add_political_power = -13"),
     A("No meterse en la pelea", "Stay out of the quarrel", "Suma §G23§! de poder político.", "Adds §G23§! political power.", "add_political_power = 23", v=0),
     A("Subir los aranceles", "Raise the tariffs", "Tres años de industria protegida.", "Three years of sheltered industry.", idea("shield", 1095), v=-1, lean="nationalist")],
    "a", True, {"USA": "b", "SOV": "b", "SAU": "b", "RAJ": "b"}, "a", "a", 17, False,
    ("Tregua comercial en Buenos Aires", "Trade truce in Buenos Aires", "Los aranceles quedan en suspenso y hay comunicado.", "Tariffs are put on hold and there is a communiqué."),
    ("La guerra comercial sigue", "The trade war goes on", "Buenos Aires no logra frenar los aranceles.", "Buenos Aires fails to stop the tariffs."),
    on_pass=f"if = {{ limit = {{ has_country_flag = mdr_sum_ba_in }} {idea('open_trade', 1095)} }}", pics=(TRD, NTRD))

summit(19, (2021, 10, 31), "ENG", ["USA", "ENG", "FRA", "GER", "ITA", "JAP", "CAN", "CHI", "RAJ", "SOV", "BRA", "AST", "SAF", "MEX", "IND", "SAU"], GLOBAL,
    "Cumbre del clima de Glasgow", "Glasgow Climate Summit",
    "Seis años después de París, las promesas no alcanzan. Se discute la neutralidad de carbono, recortar el metano y qué decir sobre el carbón.",
    "Six years after Paris the pledges fall short. On the table: carbon neutrality, cutting methane and what to say about coal.",
    [A("Comprometer la neutralidad de carbono", "Pledge carbon neutrality", "Cuesta §R0,19%§! del PIB; diez años de Compromiso climático.", "Costs §R0.19%§! of GDP; ten years of Climate Pledge.", f"{idea('clean', 3650)} hidden_effect = {{ {money(-0.19)} }}"),
     A("Una promesa para más adelante", "A promise for later", "Suma §G13§! de poder político.", "Adds §G13§! political power.", "add_political_power = 13", v=0),
     A("El carbón no se toca", "Coal stays", "Dos años de industria protegida.", "Two years of sheltered industry.", idea("shield", 730), v=-1, lean="nationalist")],
    "a", True, {"CHI": "b", "RAJ": "b", "SOV": "b", "SAU": "b", "AST": "b", "MEX": "b"}, "a", "a", 41, False,
    ("Glasgow pone fecha a la neutralidad", "Glasgow puts a date on neutrality", "Las grandes economías prometen cero neto y menos metano.", "The large economies promise net zero and less methane."),
    ("Glasgow no alcanza", "Glasgow falls short", "Sin fechas ni recortes: el carbón sigue.", "No dates and no cuts: coal stays."), pics=(ENV, NUN))

summit(20, (2022, 6, 29), "SPR", NATOM + ["EST", "LAT", "LIT", "ROM"], NATO,
    "Cumbre de la OTAN en Madrid", "NATO Summit in Madrid",
    "Con la guerra en Ucrania, la alianza escribe un concepto estratégico nuevo: Rusia es la amenaza principal y las fuerzas en alerta se multiplican.",
    "With war in Ukraine, the alliance writes a new strategic concept: Russia is the main threat and forces on alert are multiplied.",
    [A("Multiplicar las fuerzas en alerta", "Multiply the forces on alert", "Cuesta §R0,17%§! del PIB; cinco años de Fuerzas de respuesta.", "Costs §R0.17%§! of GDP; five years of Response Forces.", f"{idea('readiness', 1825)} hidden_effect = {{ {money(-0.17)} {opinion('UKR', 'mdr_sum_partner')} {opinion('SOV', 'mdr_sum_quarrel')} }}"),
     A("Ayudar a Ucrania, sin más", "Help Ukraine and no more", "Cuesta §R0,07%§! del PIB.", "Costs §R0.07%§! of GDP.", f"hidden_effect = {{ {money(-0.07)} {opinion('UKR', 'mdr_sum_partner')} }}", v=1),
     A("Pedir negociaciones", "Call for talks", "Moscú lo agradece; los aliados no.", "Moscow is grateful; the allies are not.", f"add_political_power = 19 hidden_effect = {{ {opinion('SOV', 'mdr_sum_partner')} {opinion('POL', 'mdr_sum_quarrel')} }}", v=-1, lean="nationalist")],
    "a", True, {"TUR": "b", "POR": "b"}, "a", "b", 23, False,
    ("La OTAN se rearma en Madrid", "NATO rearms in Madrid", "Rusia pasa a ser la amenaza principal de la alianza.", "Russia becomes the alliance's main threat."),
    ("Madrid sale dividida", "Madrid ends divided", "No hay refuerzo: los aliados quieren hablar.", "There is no reinforcement: the allies want to talk."),
    cond="SOV = { has_war_with = UKR }", pics=("GFX_nato_summit_2", NNAT))

summit(21, (2022, 11, 15), "IND", G20, "",
    "Cumbre del G20 de Bali", "Bali G20 Summit",
    "Con la mitad de la mesa en contra de Moscú y la otra mitad sin querer elegir, Indonesia busca una declaración sobre la guerra. El grano y la energía esperan.",
    "With half the table against Moscow and the other half unwilling to choose, Indonesia looks for a statement on the war. Grain and energy are waiting.",
    [A("Condenar la guerra", "Condemn the war", "Enfría la relación con Moscú.", "Relations with Moscow cool.", f"add_political_power = 11 hidden_effect = {{ {opinion('SOV', 'mdr_sum_quarrel')} }}"),
     A("«La mayoría condenó»", "«Most members condemned»", "La fórmula de compromiso. §G19§! de poder político.", "The compromise wording. §G19§! political power.", "add_political_power = 19", v=1),
     A("La culpa es de las sanciones", "Blame the sanctions", "Acerca a Moscú y enoja a Washington.", "Closer to Moscow, further from Washington.", f"add_political_power = 13 hidden_effect = {{ {opinion('SOV', 'mdr_sum_partner')} {opinion('USA', 'mdr_sum_quarrel')} }}", v=-1, lean="communism")],
    "a", True, {"CHI": "b", "RAJ": "b", "BRA": "b", "ARG": "b", "MEX": "b", "SAF": "b", "SAU": "b", "IND": "b", "TUR": "b", "SOV": "c"}, "a", "a", 7, False,
    ("Bali condena la guerra a medias", "Bali half condemns the war", "La declaración dice que la mayoría repudia la invasión.", "The statement says that most members deplore the invasion."),
    ("Bali termina sin declaración", "Bali ends with no statement", "La guerra parte la mesa en dos.", "The war splits the table in two."),
    cond="SOV = { has_war_with = UKR }", pics=(TRD, NUN))

summit(22, (2025, 6, 24), "HOL", NATOM + ["EST", "LAT", "LIT", "ROM", "FIN", "SWE"], NATO,
    "Cumbre de la OTAN en La Haya", "NATO Summit in The Hague",
    "Washington exige el 5 por ciento del PIB entre armas e infraestructura. Europa duda entre pagar o quedarse sola.",
    "Washington demands 5 per cent of GDP between arms and infrastructure. Europe hesitates between paying and being left alone.",
    [A("Aceptar el cinco por ciento", "Accept five per cent", "Cuesta §R0,43%§! del PIB; diez años de Compromiso de gasto militar.", "Costs §R0.43%§! of GDP; ten years of Defence Spending Pledge.", f"{idea('rearm', 3650)} hidden_effect = {{ {money(-0.43)} }}"),
     A("Pedir una excepción", "Ask for an exemption", "Suma §G17§! de poder político; Washington se molesta.", "Adds §G17§! political power; Washington is annoyed.", f"add_political_power = 17 hidden_effect = {{ {opinion('USA', 'mdr_sum_quarrel')} }}", v=0),
     A("Rechazarlo", "Reject it", "Washington no lo olvida.", "Washington does not forget.", f"add_political_power = 29 hidden_effect = {{ {opinion('USA', 'mdr_sum_quarrel')} }}", v=-1)],
    "a", True, {"SPR": "b"}, "b", "b", 17, False,
    ("La OTAN promete el cinco por ciento", "NATO promises five per cent", "La Haya fija la mayor meta de gasto desde la Guerra Fría.", "The Hague sets the highest spending target since the Cold War."),
    ("Europa no paga", "Europe will not pay", "La meta de Washington se cae en La Haya.", "Washington's target collapses in The Hague."), pics=("GFX_nato_summit_2", NNAT))

GUEST_EV = 7


def diverged(tag):
    """Trigger for a listed AI whose government is no longer of the kind that answered in reality."""
    out = []
    if tag in WEST:
        out.append("has_government = communism has_government = nationalist")
    if tag in PATHS:
        c, names = PATHS[tag]
        out.append(" ".join(f"has_global_flag = mdr_path_{c}_{p}" for p in names))
    return f"OR = {{ {' '.join(out)} }}" if out else ""


def num(letter):
    return "abc".index(letter) + 1


def check(s):
    """The real answers must give the real result."""
    if not s["opts"]:
        return
    score = sum(WEIGHT.get(t, 1) * s["opts"][num(s["but"].get(t, s["hist"])) - 1]["v"] for t in s["who"])
    assert (score > 0) == s["real"], (s["es"], score)


def tags():
    out = set()
    for f in (MD / "common/country_tags").glob("*.txt"):
        out |= set(re.findall(r"(?m)^\s*(\w{3})\s*=", f.read_text(encoding="utf-8", errors="replace")))
    return out


def main():
    m = Mod("mdr_sum", "make_summits.py")
    known = tags()
    for s in S:
        for t in [s["host"], *s["who"], *s["but"]]:
            assert t in known, (s["es"], t)
    assert all(t in known for t in POOR)
    effects, start, start20, diag_open, diag_check = [], "", "", "", ""

    # The host's riot, shared by every summit.
    m.ev(1, ("Disturbios en la cumbre", "Riots at the Summit"),
         ("Columnas de manifestantes rompen el cerco. Hay vidrieras destrozadas, autos quemados y cientos de detenidos; las cámaras del mundo apuntan a nuestras calles y no a la sala de reuniones.",
          "Columns of protesters break through the cordon. Shop windows are smashed, cars burned and hundreds arrested; the world's cameras are on our streets and not on the meeting room."),
         [O(("Reprimir y despejar", "Clear the streets by force"), "add_stability = -0.019 add_political_power = -19", "base = 41"),
          O(("Contener y negociar con los organizadores", "Contain them and talk to the organisers"), f"add_political_power = -47 hidden_effect = {{ {money(-0.017)} }}", "base = 43"),
          O(("Suspender los actos de calle y aguantar", "Call off the public events and ride it out"), "add_stability = -0.029", "base = 16")],
         pic="GFX_CAN_g20_riots_toronto", comment="Riots, whichever summit")

    for s in S:
        n, host = s["n"], s["host"]
        base = n * 10
        es, en = s["es"], s["en"]
        cond = s["cond"]
        nato = s["kind"] == NATO
        can = f"country_exists = {host} NOT = {{ has_global_flag = mdr_sum_open_{n} }} {cond}" + (f" {host} = {{ has_idea = NATO_member }}" if nato else "")

        # ---- the host, PREP days before ----
        tones = [("Una ciudad abierta y un gran despliegue", "An open city and a great show", -0.043, 29, 1.0,
                  "Cuesta §R0,04%§! del PIB, da §G29§! de poder político; si hay protestas, pueden terminar mal.", "Costs §R0.04%§! of GDP, gives §G29§! political power; if there are protests they can turn ugly."),
                 ("Blindar la ciudad", "Lock the city down", -0.089, 7, 0.37,
                  "Cuesta §R0,09%§! del PIB; mucho menos riesgo de disturbios.", "Costs §R0.09%§! of GDP; far less risk of riots."),
                 ("Austeridad: lo justo y nada más", "Austerity: the bare minimum", -0.017, 0, 0.71,
                  "Cuesta §R0,02%§! del PIB; riesgo intermedio.", "Costs §R0.02%§! of GDP; middling risk.")]
        opts = []
        for i, (tes, ten, cost, pp, f, tt_es, tt_en) in enumerate(tones):
            riot = ""
            if s["riot"] is not None:
                p = max(1, round(s["riot"] * f))
                rnd = f"random_list = {{ {p} = {{ country_event = {{ id = mdr_sum.1 days = {PREP} }} }} {100 - p} = {{ }} }}"
                if "abc"[i] == s["prep"]:
                    det = f"country_event = {{ id = mdr_sum.1 days = {PREP} }}" if s["realriot"] else ""
                    riot = f"if = {{ limit = {{ is_ai = yes has_country_flag = mdr_sum_host_real }} {det} }} else = {{ {rnd} }}"
                else:
                    riot = rnd
            eff = (f"add_political_power = {pp} " if pp else "") + f"hidden_effect = {{ {money(cost)} {riot} clr_country_flag = mdr_sum_host_real }}"
            rule = "add = 1000" if "abc"[i] == s["prep"] else "factor = 0"
            ai = f"base = {(47, 31, 22)[i]} modifier = {{ {rule} has_country_flag = mdr_sum_host_real }}"
            opts.append(O((tes, ten), eff, ai, tt=(tt_es, tt_en)))
        m.ev(base + 5, (f"Anfitriones: {es}", f"Our turn to host: {en}"),
             ("En seis semanas llegan las delegaciones. Hay que decidir qué ciudad vamos a mostrar y cuánto estamos dispuestos a pagar por ella.",
              "In six weeks the delegations arrive. We must decide what kind of city we will show and how much we are willing to pay for it."),
             opts, pic=s["pics"][0], comment=f"{n}. {en}: the host")
        effects.append(f"""mdr_sum_prep_{n} = {{ if = {{ limit = {{ country_exists = {host} }} {host} = {{
            clr_country_flag = mdr_sum_host_real
            if = {{ limit = {{ {HIST} {f'NOT = {{ {diverged(host)} }}' if diverged(host) else ''} }} set_country_flag = mdr_sum_host_real }}
            country_event = {{ id = mdr_sum.{base + 5} }} }} }} }}""")

        # ---- the summit ----
        if s["opts"]:
            answers = []
            for i, o in enumerate(s["opts"]):
                k = i + 1
                vote = f"set_variable = {{ mdr_sum_v_{n} = {o['v']} }}" if s["on_pass"] or s["on_fail"] else ""   # only read by those
                if o["v"]:
                    vote += f" {'add_to' if o['v'] > 0 else 'subtract_from'}_variable = {{ global.mdr_sum_s_{n} = mdr_sum_w_{n} }}"
                lean = f" modifier = {{ factor = 3 has_government = {o['lean']} }}" if o["lean"] else ""
                if o["v"] > 0 and not o["lean"]:
                    lean = " modifier = { factor = 0.3 has_government = nationalist }"
                ai = (f"base = {(43, 37, 20)[i]}{lean} modifier = {{ factor = 0 check_variable = {{ mdr_sum_real_{n} > 0 }} NOT = {{ check_variable = {{ mdr_sum_real_{n} = {k} }} }} }} "
                      f"modifier = {{ add = 1000 check_variable = {{ mdr_sum_real_{n} = {k} }} }}")
                answers.append(O((o["es"], o["en"]), f"{o['eff']} hidden_effect = {{ {vote} }}", ai, tt=(o["tes"], o["ten"])))
            m.ev(base + 1, (es, en), (s["des"], s["den"]), answers, pic=s["pics"][0], comment=f"{n}. {en}: each participant")

            invite = ""
            for t in s["who"]:
                real = f"set_temp_variable = {{ mdr_sum_h = {num(s['but'].get(t, s['hist']))} }}"
                d = diverged(t)
                pick = f"if = {{ limit = {{ {HIST} {f'NOT = {{ {d} }}' if d else ''} }} {real} }}"
                if t == "USA":
                    pick = (f"if = {{ limit = {{ {HIST} has_country_flag = mdr_gore_president }} set_temp_variable = {{ mdr_sum_h = {num(s['gore'])} }} }} "
                            f"else_if = {{ limit = {{ {HIST} {f'NOT = {{ {d} }}'} }} {real} }}")
                eligible = "has_idea = NATO_member" if nato else ""
                if t != host:
                    eligible += f" NOT = {{ has_war_with = {host} }}"
                if t != "USA" and not nato:
                    eligible += " NOT = { AND = { has_war_with = USA } }"
                inner = f"set_temp_variable = {{ mdr_sum_h = 0 }} {pick} mdr_sum_invite_{n} = yes"
                if eligible:
                    inner = f"if = {{ limit = {{ {eligible} }} {inner} }}"
                invite += f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ {inner} }} }} "
            if s["kind"] == GLOBAL:
                listed = " ".join(f"NOT = {{ original_tag = {t} }}" for t in s["who"])
                invite += f"every_country = {{ limit = {{ is_ai = no {listed} }} set_temp_variable = {{ mdr_sum_h = 0 }} mdr_sum_invite_{n} = yes }} "
            weight = f"set_variable = {{ mdr_sum_w_{n} = 1 }} "
            for w in (3, 2):
                who = [t for t in s["who"] if WEIGHT.get(t) == w]
                if who:
                    weight += f"if = {{ limit = {{ OR = {{ {' '.join(f'original_tag = {t}' for t in who)} }} }} set_variable = {{ mdr_sum_w_{n} = {w} }} }} "
            effects.append(f"""mdr_sum_invite_{n} = {{ set_variable = {{ mdr_sum_real_{n} = mdr_sum_h }} {weight}
                add_to_array = {{ global.mdr_sum_l_{n} = THIS.id }} country_event = {{ id = mdr_sum.{base + 1} }} }}""")
            effects.append(f"""mdr_sum_start_{n} = {{ if = {{ limit = {{ {can} }} set_global_flag = mdr_sum_open_{n}
                set_variable = {{ global.mdr_sum_s_{n} = 0 }} clear_array = global.mdr_sum_l_{n} {invite}
                USA = {{ country_event = {{ id = mdr_sum.{base + 2} days = 8 }} }} }} }}""")

            # ---- the result ----
            def apply(eff, extra_cond=""):
                return (f"for_each_scope_loop = {{ array = global.mdr_sum_l_{n} if = {{ limit = {{ has_variable = mdr_sum_v_{n} "
                        f"check_variable = {{ mdr_sum_v_{n} > -1 }} {extra_cond} }} {eff} }} }}")

            passed = apply(s["on_pass"]) if s["on_pass"] else ""
            failed = apply(s["on_fail"]) if s["on_fail"] else ""
            prize = f"{host} = {{ add_political_power = 43 add_stability = 0.013 }} "
            shame = f"{host} = {{ add_political_power = -23 }} "
            if s["extra"] == "debt":
                passed += " " + " ".join(f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ country_event = {{ id = mdr_sum.{base + GUEST_EV} }} }} }}" for t in POOR)
            if s["extra"] == "bucharest":
                passed += f" set_global_flag = mdr_sum_map add_threat = 1.7"
                passed += f" if = {{ limit = {{ country_exists = SOV }} SOV = {{ country_event = {{ id = mdr_sum.{base + GUEST_EV} }} }} }}"
                failed += f" if = {{ limit = {{ country_exists = SOV }} SOV = {{ country_event = {{ id = mdr_sum.{base + GUEST_EV} }} }} }}"
            res = (f"set_global_flag = mdr_sum_done_{n} "
                   f"if = {{ limit = {{ check_variable = {{ global.mdr_sum_s_{n} > 0 }} }} {passed} "
                   f"if = {{ limit = {{ country_exists = {host} }} {prize}}} news_event = {{ id = mdr_sum.{base + 3} days = 1 }} }} "
                   f"else = {{ {failed} if = {{ limit = {{ country_exists = {host} }} {shame}}} news_event = {{ id = mdr_sum.{base + 4} days = 1 }} }} "
                   f"clear_array = global.mdr_sum_l_{n}")
            m.ev(base + 2, hidden=True, imm=res, comment=f"{n}. {en}: the count")
            for k, key, text in ((3, "ok", s["ok"]), (4, "bad", s["bad"])):
                tes, ten, des, den = text
                m.ev(base + k, (tes, ten), (des, den), [O(("Tomamos nota", "Noted"), "", "base = 100")], pic=s["pics"][1], news=True)

        else:   # host only: the vote is somebody else's (the FTAA at Mar del Plata, mdr_alca)
            effects.append(f"mdr_sum_start_{n} = {{ if = {{ limit = {{ {can} }} set_global_flag = mdr_sum_open_{n} set_global_flag = mdr_sum_done_{n} }} }}")

        if s["extra"] == "debt":
            m.ev(base + GUEST_EV, ("Nos perdonan la deuda", "Our Debt Is Forgiven"),
                 ("Los ricos cumplieron: buena parte de lo que debíamos a los organismos internacionales desaparece de los libros.",
                  "The rich have kept their word: much of what we owed the international lenders disappears from the books."),
                 [O(("Que vaya a escuelas y hospitales", "Put it into schools and hospitals"), f"{idea('goals', 1825)} hidden_effect = {{ {debt(-23)} }}", "base = 71",
                    tt=("La deuda baja un §G23%§! del PIB; cinco años de Metas del Milenio.", "Debt falls by §G23%§! of GDP; five years of Millennium Goals.")),
                  O(("Bajar impuestos", "Cut taxes"), f"add_political_power = 61 add_stability = 0.019 hidden_effect = {{ {debt(-23)} }}", "base = 29",
                    tt=("La deuda baja un §G23%§! del PIB.", "Debt falls by §G23%§! of GDP."))],
                 pic="GFX_war_debt_talk")
        if s["extra"] == "bucharest":
            m.ev(base + GUEST_EV, ("Lo que se decidió en Bucarest", "What Was Decided in Bucharest"),
                 ("La OTAN discutió si Ucrania y Georgia entran. Con plan o sin él, la promesa quedó escrita a las puertas de nuestra casa.",
                  "NATO debated whether Ukraine and Georgia should join. With or without a plan, the promise is now written down on our doorstep."),
                 [O(("Es una línea roja: advertirlo en voz alta", "It is a red line: say so out loud"), f"add_political_power = 23 add_war_support = 0.029 hidden_effect = {{ {opinion('UKR', 'mdr_sum_quarrel')} {opinion('GEO', 'mdr_sum_quarrel')} add_threat = 1.3 }}", "base = 83"),
                  O(("Ofrecer gas barato y paciencia", "Offer cheap gas and patience"), f"add_political_power = -31 hidden_effect = {{ {money(-0.13)} {opinion('UKR', 'mdr_sum_partner')} {influence('THIS', 'UKR', 7)} }}", f"base = 17 modifier = {{ factor = 0 {HIST} }}")],
                 pic=NAT, trigger="")

        # ---- calendar ----
        m.ev(base, hidden=True, imm=f"if = {{ limit = {{ {can} }} mdr_sum_prep_{n} = yes USA = {{ country_event = {{ id = mdr_sum.{base + 6} days = {PREP} }} }} }}", comment=f"{n}. {en}")
        m.ev(base + 6, hidden=True, imm=f"mdr_sum_start_{n} = yes")
        d = day(s["date"]) - PREP
        start += f"country_event = {{ id = mdr_sum.{base} days = {d - day((2000, 1, 1))} }} "
        if d > day((2020, 8, 17)):
            start20 += f"country_event = {{ id = mdr_sum.{base} days = {d - day((2020, 8, 17))} }} "
        diag_open += f"mdr_sum_prep_{n} = yes mdr_sum_start_{n} = yes "
        diag_check += (f"if = {{ limit = {{ has_global_flag = mdr_sum_done_{n} }} log = \"MDR DIAG OK Cumbre {n} ({en}){f' [?global.mdr_sum_s_{n}|0]' if s['opts'] else ''}\" }} "
                       f"else_if = {{ limit = {{ has_global_flag = mdr_sum_open_{n} }} log = \"MDR DIAG FALLA Cumbre {n} ({en}) sin cerrar\" }} "
                       # Bucharest asks for Romania in NATO and the two of 2022 for the war in Ukraine: in a test of 2000 they cannot open.
                       f"else_if = {{ limit = {{ NOT = {{ AND = {{ country_exists = {host} {cond}{f' {host} = {{ has_idea = NATO_member }}' if nato else ''} }} }} }} log = \"MDR DIAG INFO Cumbre {n} ({en}) no corresponde en esta fecha\" }} "
                       f"else = {{ log = \"MDR DIAG AVISO Cumbre {n} ({en}) no se abrio\" }} ")

    for s in S:
        check(s)
    m.write_events("mdr_summit_events")
    m.write("common/scripted_effects/mdr_summit.txt", " ".join(effects))

    for k, (pic, mods, es, en, des, den) in IDEAS.items():
        m.idea("mdr_sum_" + k, pic, mods, es, en, des, den)
    m.write_ideas("mdr_summit_ideas")
    for key, value, es, en in (("mdr_sum_partner", 9, "Coincidimos en una cumbre", "Agreed at a summit"), ("mdr_sum_quarrel", -11, "Choque en una cumbre", "Clashed at a summit")):
        m.loc(key, es, en)
    m.write("common/opinion_modifiers/mdr_summit_opinion_modifiers.txt",
            "opinion_modifiers = { mdr_sum_partner = { value = 9 decay = 0.25 } mdr_sum_quarrel = { value = -11 decay = 0.25 } }")

    m.write("common/on_actions/mdr_summit_on_actions.txt",
            f"on_actions = {{ on_startup = {{ effect = {{ random_country = {{ if = {{ limit = {{ NOT = {{ mdr_start_2020 = yes }} }} USA = {{ {start}}} }} "
            f"else = {{ USA = {{ {start20}}} }} }} }} }} }}")
    m.write("common/on_actions/mdr_diag_summit_on_actions.txt",
            f"""on_actions = {{ on_daily_USA = {{ effect = {{
                if = {{ limit = {{ mdr_diag_on = yes NOT = {{ mdr_start_2020 = yes }} check_variable = {{ global.mdr_diag_days = 170 }} }} log = "MDR DIAG PRUEBA Cumbres: se abren las 22" {diag_open}}}
                if = {{ limit = {{ mdr_diag_on = yes NOT = {{ mdr_start_2020 = yes }} check_variable = {{ global.mdr_diag_days = 186 }} }} {diag_check}log = "MDR DIAG CUMBRES FIN [GetDateText]" }} }} }} }}""")
    m.write_loc("mdr_summit")
    m.check_sprites()
    print("summits:", len(S), "events:", len(m.events))


if __name__ == "__main__":
    main()
