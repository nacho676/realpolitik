"""Inicio del 17 de agosto de 2020: sucesos posteriores (de Mali 2020 a la caida de Assad) y diplomacia inicial.

Escribe (no editar a mano): common/scripted_effects/mdr_2020_after.txt y mdr_2020_diplomacy.txt, common/scripted_triggers/mdr_2020_after.txt,
common/on_actions/mdr_2020_after_on_actions.txt, common/decisions/mdr_2020_after_decisions.txt y su categoria, common/ideas/mdr_2020_after_ideas.txt,
common/ai_strategy/mdr_2020_after.txt, events/mdr_2020_after_events.txt y mdr_2020_after_l_*.yml. Notas y tabla: herramientas/notas_2020_sucesos.md
Correr desde la carpeta del mod:  python herramientas/make_2020_after.py
Se detiene si falta una imagen, un retrato, un estado, una etiqueta, una idea o un modificador de opinion.

Como funciona: mdr_2020_after_daily (una vez por dia, desde Estados Unidos) recorre STEPS. En su fecha, con la regla de acontecimientos
historicos y si se cumplen sus condiciones, manda un evento a quien decide. La IA elige siempre lo que paso; un jugador elige.
Marcas globales por suceso: mdr_aft_s_ (llego la fecha), _x_ (salteado), _ok_ (paso), _no_ (se eligio otro camino), _c_ (ya revisado).
"""
import datetime as dt
import glob
import re

from mdr_gen import DYN, HIST, MD, ROOT, O, Mod, influence, money

m = Mod("mdr_aft", "make_2020_after.py")
YES, NO = "base = 100", "base = 0"
STEPS = []


def ok(i): return f"set_global_flag = mdr_aft_ok_{i}"
NOS = set()     # events with another path to choose
def no(i): NOS.add(i); return f"set_global_flag = mdr_aft_no_{i}"
def has(i): return f"has_global_flag = mdr_aft_ok_{i}"
def fire(tag, n, hours=2): return f"{tag} = {{ country_event = {{ id = mdr_aft.{n} hours = {hours} }} }}"
def news(n, hours=8): return f"news_event = {{ id = mdr_aft.{n} hours = {hours} }}"
def hid(x): return f"hidden_effect = {{ {x} }}"
def op(src, dst, mod): return f"{src} = {{ add_opinion_modifier = {{ target = {dst} modifier = {mod} }} }} "
def both(a, b, mod): return op(a, b, mod) + op(b, a, mod)
def ex(*t): return [(f"existe {x}", f"country_exists = {x}") for x in t]
def nowar(a, b): return (f"{a} y {b} en paz", f"NOT = {{ {a} = {{ has_war_with = {b} }} }}")
def war(a, b): return (f"{a} y {b} en guerra", f"{a} = {{ has_war_with = {b} }}")
def quiet(t): return (f"{t} sin guerra civil ni capitulacion", f"{t} = {{ has_civil_war = no has_capitulated = no }}")


def step(i, date, title, conds, effect, verify, who, uses):
    STEPS.append(dict(i=i, date=date, title=title, conds=conds, eff=effect, ver=verify, who=who, uses=uses))


def pop(idx, val): return f"set_temp_variable = {{ party_index = {idx} }} set_temp_variable = {{ party_popularity_increase = {val} }} set_temp_variable = {{ temp_outlook_increase = {val} }} change_relative_party_popularity = yes"
def govern(idx, elections=False): return ("" if elections else "set_temp_variable = { disable_elections = 1 } ") + f"set_temp_variable = {{ rul_party_temp = {idx} }} change_ruling_party_effect = yes"
def leader(name, pic, ideo, traits): return f'kill_country_leader = yes create_country_leader = {{ name = "{name}" picture = "{pic}" ideology = {ideo} traits = {{ {traits} }} }}'


N = [100]          # news ids


def add_news(t, d, pic):
    N[0] += 1
    m.ev(N[0], t, d, [O(("Tomamos nota.", "We take note."), ai="base = 1")], pic, news=True)
    return N[0]


# ================================================================ ideas (picture without GFX_idea_)
m.idea("mdr_aft_junta_sanctions", "embargo", {"stability_factor": -0.07, "min_export": 0.11, "political_power_factor": -0.09},
       "Sanciones a la junta", "Sanctions on the Junta",
       "Los vecinos cerraron las fronteras y congelaron las cuentas del Estado en el banco central regional.", "The neighbours closed their borders and froze the state's accounts at the regional central bank.")
m.idea("mdr_aft_brm_spring", "guerrilla_warfare_spirit", {"stability_factor": -0.19, "army_org_factor": -0.09, "production_speed_buildings_factor": -0.13, "conscription_factor": -0.17},
       "Revolución de Primavera", "Spring Revolution",
       "Médicos, ferroviarios y maestros dejaron de trabajar para la junta. En los pueblos se arman fuerzas de defensa popular.", "Doctors, railwaymen and teachers stopped working for the junta. In the villages, people's defence forces are taking up arms.")
m.idea("mdr_aft_eth_war", "resistance", {"stability_factor": -0.09, "army_org_factor": -0.06, "consumer_goods_factor": 0.04, "production_speed_buildings_factor": -0.07},
       "Guerra en Tigray", "War in Tigray",
       "El gobierno federal y el partido que mandó en Etiopía durante 27 años pelean por el norte. No entran periodistas ni camiones de comida.", "The federal government and the party that ran Ethiopia for 27 years are fighting over the north. No journalists and no food trucks get in.")
m.idea("mdr_aft_eth_war2", "resistance2", {"stability_factor": -0.16, "army_org_factor": -0.11, "consumer_goods_factor": 0.07, "production_speed_buildings_factor": -0.13},
       "Tigray contraataca", "Tigray Strikes Back",
       "Mekelle cambió de manos y el frente baja hacia la capital. El gobierno pide a los vecinos de Adís Abeba que registren sus armas.", "Mekelle changed hands and the front is moving down towards the capital. The government is asking the people of Addis Ababa to register their weapons.")
m.idea("mdr_aft_sud_war", "recovering_from_the_civil_war", {"stability_factor": -0.23, "army_org_factor": -0.14, "production_speed_buildings_factor": -0.31, "consumer_goods_factor": 0.09},
       "Guerra de los dos generales", "War of the Two Generals",
       "El Ejército y las Fuerzas de Apoyo Rápido, socios en el golpe, se disputan Jartum casa por casa.", "The Army and the Rapid Support Forces, partners in the coup, are fighting for Khartoum house by house.")
m.idea("mdr_aft_aze_drones", "generic_war_economy", {"army_attack_factor": 0.19, "army_org_factor": 0.08, "supply_consumption_factor": -0.07},
       "Drones sobre las trincheras", "Drones over the Trenches",
       "Aparatos turcos e israelíes buscan tanques y baterías antiaéreas de los años ochenta, y los encuentran.", "Turkish and Israeli aircraft are looking for tanks and air defences from the 1980s, and finding them.")
m.idea("mdr_aft_nkr_trenches", "ETH_peacekeeping_forces", {"army_core_defence_factor": 0.83, "army_org_factor": 0.31, "army_org_regain": 0.27, "surrender_limit": 0.31},
       "La línea Ohanyan", "The Ohanyan Line",
       "Treinta años de trincheras, minas y túneles en la montaña. Aguantan la infantería; no están hechas para lo que viene del cielo.", "Thirty years of trenches, mines and tunnels in the mountains. They hold against infantry; they were not built for what comes from the sky.")
m.idea("mdr_aft_nkr_peacekeepers", "ETH_peacekeeping_forces", {"stability_factor": 0.07, "army_core_defence_factor": 0.09},
       "Fuerzas de paz rusas", "Russian Peacekeepers",
       "1.960 soldados rusos cuidan el corredor de Lachín. El acuerdo dura cinco años.", "1,960 Russian soldiers watch over the Lachin corridor. The agreement lasts five years.")
m.idea("mdr_aft_afg_abandoned", "AFG_insurgency_idea", {"army_org_factor": -0.23, "army_morale_factor": -0.19, "army_core_defence_factor": -0.17, "stability_factor": -0.13},
       "Los mecánicos se fueron", "The Mechanics Have Left",
       "Sin contratistas extranjeros no vuelan los helicópteros, y sin helicópteros no llegan la munición ni la paga a los puestos aislados.", "Without foreign contractors the helicopters do not fly, and without helicopters neither ammunition nor pay reaches the outposts.")
m.idea("mdr_aft_afg_stays", "counter_insurgency_spirit", {"army_org_factor": 0.09, "army_core_defence_factor": 0.13, "stability_factor": 0.04},
       "Se quedan", "They Are Staying", "Washington rompió el acuerdo de Doha: 2.500 soldados y los aviones de Bagram siguen en Afganistán.", "Washington broke the Doha agreement: 2,500 soldiers and the aircraft at Bagram remain in Afghanistan.")
m.idea("mdr_aft_tal_isolation", "intervention_isolation", {"min_export": 0.13, "consumer_goods_factor": 0.06, "political_power_factor": -0.11},
       "Emirato sin reconocer", "Unrecognised Emirate",
       "Las reservas del banco central, unos 7.000 millones, están congeladas en Nueva York. Las niñas mayores de doce años no vuelven a clase.", "The central bank's reserves, about 7 billion, are frozen in New York. Girls over twelve do not go back to school.")
m.idea("mdr_aft_ukr_resolve", "ukr_great_ukraine", {"army_core_defence_factor": 0.17, "army_org_regain": 0.11, "conscription_factor": 0.23, "stability_factor": 0.14, "war_support_factor": 0.19, "surrender_limit": 0.41},
       "Necesito munición, no un taxi", "I Need Ammunition, Not a Ride",
       "El presidente se quedó en Kiev. Hay fila en las oficinas de reclutamiento y los tractores remolcan blindados abandonados.", "The president stayed in Kyiv. There are queues at the recruitment offices, and tractors are towing away abandoned armour.")
m.idea("mdr_aft_blr_crackdown", "generic_protest", {"stability_factor": -0.06, "political_power_factor": -0.05, "police_cost_multiplier_modifier": 0.10},
       "Las marchas de los domingos", "The Sunday Marches",
       "Cada domingo sale la bandera blanca, roja y blanca. Cada domingo se llenan las celdas de Okrestina.", "Every Sunday the white-red-white flag comes out. Every Sunday the cells of Okrestina fill up.")
m.idea("mdr_aft_hts_offensive", "guerrilla_warfare_spirit", {"army_attack_factor": 0.37, "army_org_factor": 0.21, "army_speed_factor": 0.23},
       "Disuasión de la Agresión", "Deterrence of Aggression", "Años de entrenamiento, drones caseros y una orden de no saquear.", "Years of training, home-made drones and an order not to loot.")
m.idea("mdr_aft_syr_hollow", "AFG_insurgency_idea", {"army_org_factor": -0.31, "army_morale_factor": -0.29, "army_core_defence_factor": -0.23, "stability_factor": -0.17},
       "Un ejército hueco", "A Hollow Army", "Un soldado cobra menos de 20 dólares al mes. Rusia mira a Ucrania, Hezbolá entierra a sus jefes y nadie sale a defender Alepo.", "A soldier earns less than 20 dollars a month. Russia is looking at Ukraine, Hezbollah is burying its commanders and nobody comes out to defend Aleppo.")

# ================================================================ coups: one table, one event each
G = "gfx/leaders/generic_politicians/"
MIL = "nationalist_Nat_Autocracy military_career"
COUPS = [
    # id, tag, date, event, leader, portrait, sanctions, need earlier coup, keep, (t es,en), (d es,en), (a), (b)
    ("mal1", "MAL", "2020.8.18", 1, "Bah Ndaw", G + "black_014.dds", True, "NOT = { MAL = { check_variable = { ruling_party = 22 } } }", "Mali en manos de civiles",
     ("Motín en Kati", "Mutiny at Kati"),
     ("A la mañana hubo tiros en el cuartel de Kati, el mismo donde empezó el golpe de 2012. A la tarde una columna de camionetas entró en Bamako entre aplausos y se llevó al presidente Keïta. A medianoche, con barbijo, renunció por televisión: «No quiero que se derrame sangre para mantenerme en el poder».",
      "Shots were heard in the morning at Kati barracks, where the 2012 coup began. In the afternoon a column of pickups drove into Bamako to applause and took President Keïta away. At midnight, wearing a face mask, he resigned on television: 'I do not want blood to be spilled to keep me in power'.")),
    ("mal2", "MAL", "2021.5.24", 2, "Assimi Goïta", G + "black_027.dds", True, has("mal1") + " MAL = { check_variable = { ruling_party = 22 } }", "la junta de 2020 sigue",
     ("Un golpe dentro del golpe", "A Coup within the Coup"),
     ("El presidente de la transición cambió dos ministros sin avisar. Los dos eran coroneles. Esa noche el vicepresidente, el coronel Goïta, mandó buscar al presidente y al primer ministro y los llevó a Kati.",
      "The transitional president replaced two ministers without warning. Both were colonels. That night the vice president, Colonel Goïta, sent for the president and the prime minister and had them taken to Kati.")),
    ("gui", "GUI", "2021.9.5", 3, "Mamady Doumbouya", "Mamady_Doumbouya.dds", True, "NOT = { GUI = { check_variable = { ruling_party = 22 } } }", "Guinea en manos de civiles",
     ("Las fuerzas especiales en Conakri", "Special Forces in Conakry"),
     ("Alpha Condé cambió la Constitución para tener un tercer mandato. La unidad de élite que creó para cuidarse acaba de sentarlo en un sofá, descalzo y con la camisa abierta, y se sacó una foto con él.",
      "Alpha Condé changed the constitution to win a third term. The elite unit he created to protect himself has just sat him on a sofa, barefoot and with his shirt open, and taken a picture with him.")),
    ("bfa1", "BFA", "2022.1.24", 4, "Paul-Henri Sandaogo Damiba", G + "black_009.dds", True, "NOT = { BFA = { check_variable = { ruling_party = 22 } } }", "Burkina en manos de civiles",
     ("Motín en Uagadugú", "Mutiny in Ouagadougou"),
     ("En noviembre murieron 53 gendarmes en Inata. Llevaban dos semanas sin recibir comida y cazaban para vivir. Los cuarteles no lo perdonaron: el presidente Kaboré está detenido y un teniente coronel lee el comunicado.",
      "In November 53 gendarmes died at Inata. They had received no food for two weeks and were hunting to survive. The barracks did not forgive it: President Kaboré is under arrest and a lieutenant colonel is reading the statement.")),
    ("bfa2", "BFA", "2022.9.30", 5, "Ibrahim Traoré", G + "black_033.dds", False, has("bfa1") + " BFA = { check_variable = { ruling_party = 22 } }", "la junta de enero sigue",
     ("El capitán", "The Captain"),
     ("Ocho meses después del primer golpe la guerra va peor. Un capitán de 34 años entra en la capital con sus hombres. En la calle aparecen banderas rusas y alguien prende fuego frente a la embajada de Francia.",
      "Eight months after the first coup, the war is going worse. A 34-year-old captain enters the capital with his men. Russian flags appear in the streets and someone starts a fire outside the French embassy.")),
    ("ngr", "NGR", "2023.7.26", 6, "Abdourahamane Tiani", G + "black_020.dds", True, "NOT = { NGR = { check_variable = { ruling_party = 22 } } }", "Níger en manos de civiles",
     ("La guardia cierra las puertas", "The Guard Locks the Gates"),
     ("El jefe de la guardia presidencial se enteró de que lo iban a reemplazar. Esta mañana cerró el palacio con el presidente Bazoum adentro. El Ejército pensó en atacar y prefirió no hacerlo. Los vecinos amenazan con una intervención.",
      "The head of the presidential guard learned that he was going to be replaced. This morning he locked the palace with President Bazoum inside. The Army considered an attack and decided against it. The neighbours are threatening to intervene.")),
    ("gab", "GAB", "2023.8.30", 7, "Brice Oligui Nguema", G + "black_041.dds", False, "NOT = { GAB = { check_variable = { ruling_party = 22 } } }", "Gabón en manos de civiles",
     ("Cincuenta y seis años", "Fifty-Six Years"),
     ("Pasadas las tres de la mañana la televisión anunció que Ali Bongo había ganado otra vez. Minutos después, en el mismo canal, doce oficiales anularon la elección y disolvieron la República. La familia gobernaba desde 1967. Desde su casa, Bongo pide a sus amigos del mundo que «hagan ruido».",
      "Shortly after three in the morning television announced that Ali Bongo had won again. Minutes later, on the same channel, twelve officers annulled the election and dissolved the Republic. The family had ruled since 1967. From his house, Bongo asks his friends around the world to 'make noise'.")),
]
effects = ""
for i, t, date, n, who, pic, sanc, need, why, ti, de in COUPS:
    s = "add_timed_idea = { idea = mdr_aft_junta_sanctions days = 710 }" if sanc else ""
    effects += f"""
mdr_aft_coup_{i} = {{
    {govern(22)} {leader(who, pic, 'Nat_Autocracy', MIL)} {pop(22, 0.29)}
    add_stability = -0.07 {s}
    {ok(i)}
}}"""
    m.ev(n, ti, de, [
        O(("Los uniformados toman el poder.", "The men in uniform take power."), f"mdr_aft_coup_{i} = yes", YES),
        O(("Llamar a las unidades leales.", "Call in the loyal units."), "add_political_power = -73 " + hid(f"random_list = {{ 39 = {{ add_stability = -0.06 add_war_support = 0.03 {no(i)} }} 61 = {{ add_stability = -0.09 mdr_aft_coup_{i} = yes country_event = {{ id = mdr_aft.9 hours = 14 }} }} }}"), NO,
          tt=("Cuatro de cada diez veces el golpe fracasa.", "Four times out of ten the coup fails."))], "GFX_malian_coup" if t == "MAL" else "GFX_african_guard")
    nn = add_news(ti, de, "GFX_news_SAO_coup")
    step(i, date, f"{t}: {ti[0]}", ex(t) + [quiet(t), (f"{t} independiente", f"{t} = {{ is_subject = no }}"), (why, need)], fire(t, n) + " " + news(nn, 20),
         f"{t} = {{ check_variable = {{ ruling_party = 22 }} }}", t, "evento propio; cambio de gobierno con `change_ruling_party_effect` de MD (casillero 22); retrato " + ("de MD" if "generic" not in pic else "genérico de MD"))
m.ev(9, ("Nadie vino", "Nobody Came"), ("Las unidades leales tardaron demasiado, o no eran tan leales. Los golpistas ya leen el comunicado por televisión.", "The loyal units took too long, or were not so loyal. The plotters are already reading their statement on television."),
     [O(("Fin de la transmisión.", "End of transmission."), ai=YES)], "GFX_coup_success")

# Sudan 2021 and 2023
effects += f"""
mdr_aft_coup_sud = {{
    {govern(22)} {leader('Abdel Fattah al-Burhan', 'Abdel_Fattah_al_Burhan.dds', 'Nat_Autocracy', MIL)} {pop(22, 0.21)}
    add_stability = -0.08 add_timed_idea = {{ idea = mdr_aft_junta_sanctions days = 710 }} {ok('sud')}
}}"""
de = ("Los militares y los civiles gobernaban juntos desde la caída de Bashir. En noviembre les tocaba presidir a los civiles. Antes del amanecer los soldados fueron a buscar al primer ministro Hamdok; no hay internet y miles de personas levantan barricadas en Jartum.",
      "Soldiers and civilians had governed together since the fall of Bashir. In November it was the civilians' turn to preside. Before dawn, soldiers came for Prime Minister Hamdok; there is no internet and thousands of people are building barricades in Khartoum.")
ti = ("El turno de los civiles", "The Civilians' Turn")
m.ev(10, ti, de, [O(("Disolver el Consejo Soberano.", "Dissolve the Sovereign Council."), "mdr_aft_coup_sud = yes", YES),
                  O(("Entregar la presidencia, como se firmó.", "Hand over the presidency, as signed."), f"add_stability = 0.06 add_political_power = -90 {pop(18, 0.13)} {no('sud')}", NO)], "GFX_african_demonstration")
step("sud", "2021.10.25", "SUD: golpe de octubre", ex("SUD") + [quiet("SUD"), ("la junta gobierna con los civiles", "SUD = { check_variable = { ruling_party = 22 } }")], fire("SUD", 10) + " " + news(add_news(ti, de, "GFX_news_sudan_civil_war"), 20),
     "SUD = { check_variable = { ruling_party = 22 } check_variable = { gov_coalition_array^num = 0 } }", "SUD", "evento propio; la junta de MD queda sin socios civiles")
de = ("Un general quería sumar a las Fuerzas de Apoyo Rápido al Ejército en dos años. El otro, su jefe, quería diez. Hoy se tirotean en el aeropuerto de Jartum, con los pasajeros tirados en el piso de la terminal.",
      "One general wanted to merge the Rapid Support Forces into the Army in two years. The other, their commander, wanted ten. Today they are shooting at each other at Khartoum airport, with the passengers lying on the terminal floor.")
ti = ("Dos generales", "Two Generals")
m.ev(11, ti, de, [O(("Bombardear sus cuarteles.", "Bomb their barracks."), f"add_ideas = mdr_aft_sud_war {ok('sud2')} " + hid("add_manpower = -9000"), YES),
                  O(("Darle los diez años que pide.", "Give him the ten years he wants."), f"add_political_power = -130 add_stability = -0.04 {no('sud2')}", NO)], "GFX_africa_technical")
step("sud2", "2023.4.15", "SUD: Ejército contra Fuerzas de Apoyo Rápido", ex("SUD") + [quiet("SUD"), ("hubo golpe en 2021 y la junta sigue", has("sud") + " SUD = { check_variable = { ruling_party = 22 } }")], fire("SUD", 11) + " " + news(add_news(ti, de, "GFX_news_sudan_civil_war"), 20),
     "SUD = { has_idea = mdr_aft_sud_war }", "SUD", "espíritu propio, sin guerra civil del motor")

# Burma
effects += f"""
mdr_aft_coup_brm = {{
    {govern(22)} {leader('Min Aung Hlaing', 'Min_Aung_Hlaing.dds', 'Nat_Autocracy', MIL)} {pop(22, 0.23)}
    add_stability = -0.11 add_ideas = mdr_aft_brm_spring {ok('brm')}
    {hid(''.join(f"if = {{ limit = {{ country_exists = {x} }} {x} = {{ add_opinion_modifier = {{ target = BRM modifier = harsh_sanctions }} }} }} " for x in 'USA ENG CAN GER FRA'.split()))}
}}"""
de = ("El Parlamento elegido en noviembre iba a jurar hoy. A las tres de la mañana los soldados fueron por Aung San Suu Kyi. Frente al Parlamento, una profesora de gimnasia graba su clase y no nota la columna de blindados que pasa detrás.",
      "The parliament elected in November was to be sworn in today. At three in the morning soldiers came for Aung San Suu Kyi. Outside parliament a fitness teacher films her class and does not notice the column of armoured vehicles passing behind her.")
ti = ("Naipyidó, tres de la mañana", "Naypyidaw, Three in the Morning")
m.ev(12, ti, de, [O(("El Tatmadaw se hace cargo.", "The Tatmadaw takes over."), "mdr_aft_coup_brm = yes", YES),
                  O(("Que la policía detenga a los generales.", "Have the police arrest the generals."), "add_political_power = -110 " + hid(f"random_list = {{ 31 = {{ add_stability = -0.09 {no('brm')} }} 69 = {{ add_stability = -0.05 mdr_aft_coup_brm = yes country_event = {{ id = mdr_aft.9 hours = 14 }} }} }}"), NO,
                    tt=("Tres de cada diez veces el golpe fracasa.", "Three times out of ten the coup fails."))], "GFX_army_coup_event")
step("brm", "2021.2.1", "BRM: golpe del Tatmadaw", ex("BRM") + [quiet("BRM"), ("gobierno civil", "BRM = { NOT = { check_variable = { ruling_party = 22 } } }")], fire("BRM", 12) + " " + news(add_news(ti, de, "GFX_news_SAO_coup"), 20),
     "BRM = { check_variable = { ruling_party = 22 } has_idea = mdr_aft_brm_spring }", "BRM", "evento propio; líder y retrato de MD. MD disuelve la LND solo en marzo de 2023 (`Burma.21`)")

# ================================================================ Belarus (events of Millennium Dawn, never reached in this start)
effects += f"""
mdr_aft_blr_streets = {{
    BLR = {{ country_event = {{ id = belarus_another.44 hours = 2 }} add_timed_idea = {{ idea = mdr_aft_blr_crackdown days = 290 }}
        {influence('SOV', 'BLR', 4.3)}
    }}
    {''.join(f"if = {{ limit = {{ country_exists = {x} }} {both(x, 'BLR', 'usa_fp_sanctions_displeasure')} }} " for x in 'USA ENG GER POL LIT LAT EST'.split())}
    {ok('blr')}
}}"""
step("blr", "2020.8.23", "BLR: marchas contra Lukashenko", ex("BLR", "SOV") + [quiet("BLR"), ("gobierna Lukashenko", "BLR = { check_variable = { ruling_party = 6 } }")], "mdr_aft_blr_streets = yes " + news(add_news(
    ("Cien mil en la avenida", "A Hundred Thousand on the Avenue"),
    ("Minsk nunca había visto una marcha así. Al caer la tarde Lukashenko baja de un helicóptero con chaleco antibalas y un fusil sin cargador. Su rival, Sviatlana Tsijanóuskaya, está en Lituania; dice que no tuvo opción.",
     "Minsk had never seen a march like this. At dusk Lukashenko steps out of a helicopter in a bulletproof vest, with a rifle and no magazine. His rival, Sviatlana Tsikhanouskaya, is in Lithuania; she says she had no choice."), "GFX_belarus_2020"), 6),
     "BLR = { OR = { check_variable = { ruling_party = 6 } check_variable = { ruling_party = 2 } } }", "BLR", "evento de MD `belarus_another.44`, que solo salía de un enfoque; la segunda opción entrega el gobierno")
step("blr2", "2021.5.23", "BLR: el vuelo 4978 de Ryanair", ex("BLR", "LIT") + [("gobierna Lukashenko", "BLR = { check_variable = { ruling_party = 6 } }")], f"BLR = {{ country_event = {{ id = belarus_another.26 hours = 2 }} }} {both('LIT', 'BLR', 'usa_fp_major_diplomatic_fallout')} {both('POL', 'BLR', 'usa_fp_major_diplomatic_fallout')} {ok('blr2')}",
     "always = yes", "BLR", "evento de MD `belarus_another.26`")

# ================================================================ Abraham Accords
AB = [("UAE", "2020.9.15"), ("BHR", "2020.9.15"), ("SUD", "2020.10.23"), ("MOR", "2020.12.10")]
effects += f"""
mdr_aft_abraham = {{
    if = {{ limit = {{ has_idea = full_isr_boycotte }} remove_ideas = full_isr_boycotte }}
    if = {{ limit = {{ has_idea = econ_isr_boycotte }} remove_ideas = econ_isr_boycotte }}
    if = {{ limit = {{ has_idea = pol_isr_boycotte }} remove_ideas = pol_isr_boycotte }}
    add_political_power = 61
    add_opinion_modifier = {{ target = ISR modifier = usa_fp_major_alliance_support }} reverse_add_opinion_modifier = {{ target = ISR modifier = usa_fp_major_alliance_support }}
    remove_opinion_modifier = {{ target = ISR modifier = ISR_Arab_Conflict }} ISR = {{ remove_opinion_modifier = {{ target = PREV modifier = ISR_Arab_Conflict }} }}
    if = {{ limit = {{ country_exists = USA }} reverse_add_opinion_modifier = {{ target = USA modifier = usa_fp_strategic_partnership }} }}
    if = {{ limit = {{ country_exists = PAL }} PAL = {{ add_opinion_modifier = {{ target = PREV modifier = betrayed_our_cause }} }} }}
    if = {{ limit = {{ country_exists = PER }} PER = {{ add_opinion_modifier = {{ target = PREV modifier = usa_fp_diplomatic_rejection }} }} }}
    if = {{ limit = {{ original_tag = UAE }} {ok('ab_uae')} }}
    if = {{ limit = {{ original_tag = BHR }} {ok('ab_bhr')} }}
    if = {{ limit = {{ original_tag = SUD }} {ok('ab_sud')} }}
    if = {{ limit = {{ original_tag = MOR }} {ok('ab_mor')} if = {{ limit = {{ country_exists = ALG }} ALG = {{ add_opinion_modifier = {{ target = PREV modifier = no_diplomatic_ties }} }} }} }}
}}"""
m.ev(20, ("Los Acuerdos de Abraham", "The Abraham Accords"),
     ("Washington pone la mesa en el jardín de la Casa Blanca. Israel ofrece embajadas, vuelos directos y tecnología. Los palestinos dicen que es una puñalada. Hay algo para nosotros en la letra chica: aviones, salir de una lista o el reconocimiento de un territorio.",
      "Washington is setting the table on the White House lawn. Israel offers embassies, direct flights and technology. The Palestinians call it a stab in the back. There is something for us in the small print: aircraft, getting off a list or the recognition of a territory."),
     [O(("Firmar.", "Sign."), "mdr_aft_abraham = yes", YES),
      O(("Primero, un Estado palestino.", "First, a Palestinian state."), "add_stability = 0.02 if = { limit = { country_exists = PAL } PAL = { add_opinion_modifier = { target = PREV modifier = diplomatic_support } } } " + " ".join(f"if = {{ limit = {{ original_tag = {t} }} {no('ab_' + t.lower())} }}" for t, _ in AB), NO)], "GFX_abraham_accordseve")
nn = add_news(("Firma en el jardín sur", "Signing on the South Lawn"), ("Israel, los Emiratos y Baréin firman la normalización. Es el primer acuerdo de Israel con un país árabe desde Jordania, en 1994. Mientras hablan, caen cohetes en Ascalón.",
               "Israel, the Emirates and Bahrain sign the normalisation. It is Israel's first agreement with an Arab country since Jordan in 1994. As they speak, rockets land in Ashkelon."), "GFX_abraham_accords_expanded")
for t, d in AB:
    step("ab_" + t.lower(), d, f"Acuerdos de Abraham: {t}", ex("ISR", "USA", t) + [nowar("ISR", t), quiet(t), (f"{t} independiente", f"{t} = {{ is_subject = no }}")], fire(t, 20) + (" " + news(nn, 20) if t == "UAE" else ""),
         f"{t} = {{ NOT = {{ has_idea = full_isr_boycotte }} NOT = {{ has_war_with = ISR }} }}", t, "evento propio con los boicots y la imagen de MD (`israel_economy.153` depende de un enfoque israelí y del azar)")

# ================================================================ Karabakh
KSTATES = "710 1036 1037"
effects += f"""
# Azerbaijan attacks. As in Millennium Dawn's own chain, Artsakh is the one that declares: an attack on it would be a defensive war and call the CSTO.
mdr_aft_kar_war = {{
    AZE = {{ set_country_flag = karabakh_regulated_flag add_timed_idea = {{ idea = mdr_aft_aze_drones days = 44 }} }}
    NKR = {{ add_timed_idea = {{ idea = mdr_aft_nkr_trenches days = 40 }} }}
    ARM = {{ set_country_flag = karabakh_regulated_flag }}
    NKR = {{ set_country_flag = {{ flag = mdr_ult_hit days = 60 value = 1 }} declare_war_on = {{ target = AZE type = puppet_wargoal_focus }} }}
    if = {{ limit = {{ NOT = {{ ARM = {{ has_war_with = AZE }} }} }}
        ARM = {{ set_country_flag = {{ flag = mdr_ult_hit days = 60 value = 1 }} add_to_war = {{ targeted_alliance = NKR enemy = AZE }} }}
    }}
    news_event = {{ id = karabakh_news.3 hours = 4 }}
    {ok('kar')}
}}
# 10 November 2020: Hadrut, Shusha and the seven districts go back; Stepanakert stays with Russian soldiers in it.
mdr_aft_kar_truce = {{
    if = {{ limit = {{ NKR = {{ has_war_with = AZE }} }} NKR = {{ white_peace = AZE set_truce = {{ target = AZE days = 1040 }} }} }}
    if = {{ limit = {{ ARM = {{ has_war_with = AZE }} }} ARM = {{ white_peace = AZE set_truce = {{ target = AZE days = 1040 }} }} }}
    if = {{ limit = {{ 1036 = {{ NOT = {{ is_owned_by = AZE }} }} }} 1036 = {{ transfer_state_to = AZE }} }}
    if = {{ limit = {{ 1037 = {{ NOT = {{ is_owned_by = AZE }} }} }} 1037 = {{ transfer_state_to = AZE }} }}
    # If the front broke before November, Millennium Dawn freed Artsakh from Armenia.
    if = {{ limit = {{ country_exists = NKR country_exists = ARM ARM = {{ is_subject = no }} NKR = {{ is_subject = no }} }} ARM = {{ set_autonomy = {{ target = NKR autonomy_state = autonomy_marz_arm }} }} }}
    1036 = {{ remove_core_of = ARM remove_core_of = NKR }}
    1037 = {{ remove_core_of = ARM remove_core_of = NKR }}
    if = {{ limit = {{ 710 = {{ is_owned_by = NKR }} }} 710 = {{ set_state_controller_to = NKR }} }}
    NKR = {{ add_ideas = mdr_aft_nkr_peacekeepers if = {{ limit = {{ NOT = {{ gives_military_access_to = SOV }} }} give_military_access = SOV }} }}
    ARM = {{ add_stability = -0.13 add_manpower = -3800 }}
    AZE = {{ add_stability = 0.08 add_war_support = 0.04 add_manpower = -2900 }}
    news_event = {{ id = karabakh_news.4 hours = 6 }}
    {ok('kar_t')}
}}
# September 2023: Artsakh lays down its arms and its people leave.
mdr_aft_kar_end = {{
    if = {{ limit = {{ NOT = {{ 710 = {{ is_owned_by = AZE }} }} }} 710 = {{ transfer_state_to = AZE }} }}
    if = {{ limit = {{ country_exists = NKR }} AZE = {{ annex_country = {{ target = NKR transfer_troops = no }} }} }}
    710 = {{ remove_core_of = ARM remove_core_of = NKR add_manpower = -69000 }}
    if = {{ limit = {{ country_exists = ARM }} 709 = {{ add_manpower = 69000 }}
        ARM = {{ add_stability = -0.05 {influence('SOV', 'ARM', -11.7)} add_opinion_modifier = {{ target = SOV modifier = betrayed_our_cause }} }} }}
    AZE = {{ add_stability = 0.05 }}
    {ok('kar2')}
}}"""
m.ev(30, ("Domingo, siete de la mañana", "Sunday, Seven in the Morning"),
     ("El ejército está desplegado a lo largo de toda la línea de contacto. Los drones turcos esperan en pista y Ankara ya dijo de qué lado está. Rusia y los demás miran la pandemia. Treinta años de negociación no devolvieron un solo pueblo.",
      "The army is deployed along the whole line of contact. The Turkish drones are waiting on the runway and Ankara has already said whose side it is on. Russia and the others are watching the pandemic. Thirty years of negotiation have not returned a single village."),
     [O(("Adelante.", "Go ahead."), "mdr_aft_kar_war = yes", YES, tt=("Empieza la guerra con Artsaj y Armenia.", "The war with Artsakh and Armenia begins.")),
      O(("Todavía no.", "Not yet."), f"clr_country_flag = karabakh_regulated_flag add_political_power = 40 {no('kar')}", NO)], "GFX_azerbaijani_artillery")
step("kar", "2020.9.27", "Karabaj: guerra de 44 días", ex("AZE", "ARM", "NKR") + [("Artsaj tiene los tres estados", "NKR = { owns_state = 710 owns_state = 1036 owns_state = 1037 is_subject_of = ARM }"), ("Azerbaiyán sin otra guerra", "AZE = { has_war = no is_subject = no }"), ("Armenia sin otra guerra", "ARM = { has_war = no }")],
     fire("AZE", 30), "AZE = { has_war_with = NKR }", "AZE", "noticia de MD `karabakh_news.3` y el mismo truco (Artsaj declara). La decisión de MD queda bloqueada hasta la fecha con `karabakh_regulated_flag`")
m.ev(31, ("Una llamada a Bakú y otra a Ereván", "One Call to Baku and Another to Yerevan"),
     ("Shusha cayó y Stepanakert se ve desde la montaña. Si nadie hace nada, en una semana no quedará Artsaj. Podemos parar la guerra hoy y mandar soldados a cuidar el corredor de Lachín.",
      "Shusha has fallen and Stepanakert can be seen from the mountain. If nobody acts, in a week there will be no Artsakh. We can stop the war today and send soldiers to watch the Lachin corridor."),
     [O(("Los aviones salen esta noche.", "The planes leave tonight."), hid(fire("AZE", 32, 3)), YES), O(("No es nuestra guerra.", "It is not our war."), f"add_political_power = 30 {no('kar_t')}", NO)], "GFX_transnistria_russian_peacekeepers")
m.ev(32, ("Moscú propone un alto el fuego", "Moscow Proposes a Ceasefire"),
     ("Nos quedamos con lo ganado y Armenia entrega Kelbajar, Agdam y Lachín. A cambio, 1.960 rusos entran en Karabaj por cinco años.", "We keep what we won and Armenia hands over Kalbajar, Aghdam and Lachin. In exchange, 1,960 Russians enter Karabakh for five years."),
     [O(("Firmar.", "Sign."), hid(fire("ARM", 33, 3)), YES), O(("Hasta Stepanakert.", "On to Stepanakert."), f"add_war_support = 0.05 {op('SOV', 'AZE', 'major_breach_of_trust')} {no('kar_t')}", NO)], "GFX_armaze_negot")
m.ev(33, ("La firma más dolorosa", "The Most Painful Signature"),
     ("El Estado Mayor dice que el frente no aguanta más. El primer ministro tiene el texto sobre la mesa. Afuera, una multitud ya busca al presidente del Parlamento.", "The General Staff says the front cannot hold any longer. The prime minister has the text on his desk. Outside, a crowd is already looking for the speaker of parliament."),
     [O(("Firmar.", "Sign."), "mdr_aft_kar_truce = yes", YES), O(("Pelear hasta el final.", "Fight to the end."), f"add_stability = -0.05 add_war_support = 0.07 {no('kar_t')}", NO)], "GFX_armenian_soldiers")
step("kar_t", "2020.11.10", "Karabaj: alto el fuego ruso", ex("AZE", "ARM", "NKR", "SOV") + [("hubo guerra en septiembre", has("kar")), ("Artsaj todavía tiene Stepanakert", "710 = { is_owned_by = NKR }")], fire("SOV", 31),
     "AZE = { has_full_control_of_state = 1036 has_full_control_of_state = 1037 NOT = { has_war_with = NKR } NOT = { has_war_with = ARM } }", "SOV, AZE y ARM", "cadena propia con los estados y la noticia de MD (`karabakh_news.4`). No usa `karabakh.28`: deja una garantía rusa sobre Artsaj que en 2023 metería a Rusia en la guerra")
m.ev(34, ("Actividad antiterrorista local", "Local Anti-Terrorist Activity"),
     ("El corredor lleva nueve meses cortado. En Stepanakert se hace fila por el pan. Los rusos de la base no van a disparar: tienen otra guerra. La operación duraría un día.", "The corridor has been cut for nine months. In Stepanakert people queue for bread. The Russians at the base will not shoot: they have another war. The operation would take one day."),
     [O(("Un día alcanza.", "One day is enough."), hid(fire("ARM", 35, 2)), YES), O(("Ofrecer una autonomía.", "Offer autonomy."), f"add_political_power = 60 {no('kar2')}", NO)], "GFX_azerbaijani_patrol")
m.ev(35, ("Llaman desde Stepanakert", "A Call from Stepanakert"),
     ("Las defensas cayeron en horas. Nos piden que mandemos al Ejército. La última vez costó casi cuatro mil muertos.", "The defences fell within hours. They are asking us to send the Army. Last time it cost almost four thousand lives."),
     [O(("Abrir la frontera a los que lleguen.", "Open the border to those who come."), hid(fire("NKR", 36, 3)), YES),
      O(("Mandar al Ejército.", "Send the Army."), f"add_war_support = 0.09 set_country_flag = {{ flag = mdr_ult_hit days = 60 value = 1 }} declare_war_on = {{ target = AZE type = take_state_focus generator = {{ 710 }} }} {no('kar2')}", NO)], "GFX_armenian_patrol")
m.ev(36, ("Un día de guerra", "One Day of War"),
     ("Doscientos soldados muertos, diez civiles y ninguna ayuda en camino. El gobierno de Artsaj puede entregar las armas hoy y dejar de existir el 1 de enero. La única ruta a Armenia ya está llena de autos con colchones en el techo.",
      "Two hundred soldiers and ten civilians dead, and no help on the way. Artsakh's government can lay down its arms today and cease to exist on 1 January. The only road to Armenia is already full of cars with mattresses on their roofs."),
     [O(("Entregar las armas.", "Lay down our arms."), "mdr_aft_kar_end = yes", YES, tt=("Artsaj deja de existir. Si jugás con Artsaj, la partida termina.", "Artsakh ceases to exist. If you play as Artsakh, the game ends.")),
      O(("Morir acá.", "Die here."), f"add_war_support = 0.21 set_country_flag = {{ flag = mdr_ult_hit days = 60 value = 1 }} declare_war_on = {{ target = AZE type = puppet_wargoal_focus }} {no('kar2')}", NO)], "GFX_dashnak_artsakh_protest")
step("kar2", "2023.9.19", "Karabaj: fin de Artsaj", ex("AZE", "ARM", "NKR") + [("se firmó el alto el fuego de 2020", has("kar_t")), nowar("AZE", "NKR"), nowar("AZE", "ARM"), ("Artsaj tiene Stepanakert", "NKR = { owns_state = 710 }"), ("Azerbaiyán independiente", "AZE = { is_subject = no }")],
     fire("AZE", 34) + " " + news(add_news(("El éxodo", "The Exodus"), ("Azerbaiyán tomó en un día lo que quedaba de Karabaj. En una semana se fueron cien mil armenios, casi todos. En Stepanakert quedaron los perros y unas pocas decenas de ancianos.",
     "Azerbaijan took what was left of Karabakh in a day. Within a week a hundred thousand Armenians left, almost all of them. In Stepanakert only the dogs and a few dozen old people remained."), "GFX_news_generic_soldiers"), 72),
     "710 = { is_owned_by = AZE } NOT = { country_exists = NKR }", "AZE, ARM y NKR", "cadena propia, sin guerra. No usa `karabakh.29` (declara la guerra a un país garantizado por Rusia)")

# ================================================================ Libya
effects += f"""
mdr_aft_lba_truce = {{
    LBA = {{ white_peace = HOR set_truce = {{ target = HOR days = 1290 }} add_stability = 0.05 }}
    HOR = {{ add_stability = 0.05 }}
    {ok('lba')}
}}"""
T = ("Ginebra, cinco más cinco", "Geneva, Five plus Five")
D = ("Cinco oficiales de cada bando llevan días en la misma mesa. El frente no se mueve de Sirte desde junio y el petróleo está parado. El texto pide callar las armas, abrir la ruta de la costa y que los extranjeros se vayan en noventa días. Eso último no lo cree nadie.",
     "Five officers from each side have been at the same table for days. The front has not moved from Sirte since June and the oil is not flowing. The text calls for silencing the guns, opening the coastal road and sending the foreigners home within ninety days. Nobody believes that last part.")
m.ev(40, T, D, [O(("Firmar.", "Sign."), hid(fire("HOR", 41, 3)), YES), O(("Seguir hasta Bengasi.", "Push on to Benghazi."), f"add_war_support = 0.04 {no('lba')}", NO)], "GFX_WIP_libya_generic_country_event")
m.ev(41, T, D, [O(("Firmar.", "Sign."), "mdr_aft_lba_truce = yes", YES), O(("Trípoli o nada.", "Tripoli or nothing."), f"add_war_support = 0.04 {no('lba')}", NO)], "GFX_WIP_libyan_national_army_country_event")
step("lba", "2020.10.23", "Libia: alto el fuego", ex("LBA", "HOR") + [war("LBA", "HOR"), quiet("LBA"), quiet("HOR")], fire("LBA", 40) + " " + news(add_news(T, D, "GFX_news_libyan_civil_war"), 36),
     "NOT = { LBA = { has_war_with = HOR } }", "LBA y HOR", "evento propio, paz blanca y tregua; los dos gobiernos siguen separados")

# ================================================================ Tigray (no tag in Millennium Dawn)
T = ("La base del Comando Norte", "The Northern Command Base")
D = ("De noche, fuerzas de Tigray entraron en los cuarteles federales de Mekelle y se llevaron la artillería. En septiembre habían votado por su cuenta, contra la orden de Adís Abeba. El primer ministro, Nobel de la Paz el año pasado, tiene listos los tanques.",
     "At night, Tigrayan forces entered the federal barracks in Mekelle and took the artillery. In September they had held their own election against orders from Addis Ababa. The prime minister, last year's Nobel Peace laureate, has the tanks ready.")
effects += f"""
mdr_aft_eth_start = {{
    ETH = {{ add_ideas = mdr_aft_eth_war add_war_support = 0.05 }}
    231 = {{ add_manpower = -43000 damage_building = {{ type = infrastructure damage = 1.3 }} damage_building = {{ type = industrial_complex damage = 0.7 }} }}
    if = {{ limit = {{ country_exists = ERI }} {both('ERI', 'ETH', 'military_cooperation')} }}
    {ok('eth1')}
}}
mdr_aft_eth_back = {{
    ETH = {{ if = {{ limit = {{ has_idea = mdr_aft_eth_war }} remove_ideas = mdr_aft_eth_war }} add_ideas = mdr_aft_eth_war2 add_manpower = -21000 }}
    231 = {{ add_manpower = -71000 damage_building = {{ type = infrastructure damage = 1.1 }} }}
    232 = {{ add_manpower = -19000 }}
    {ok('eth2')}
}}
mdr_aft_eth_peace = {{
    if = {{ limit = {{ has_idea = mdr_aft_eth_war }} remove_ideas = mdr_aft_eth_war }}
    if = {{ limit = {{ has_idea = mdr_aft_eth_war2 }} remove_ideas = mdr_aft_eth_war2 }}
    add_stability = 0.09
    231 = {{ add_manpower = -53000 }}
    {ok('eth3')}
}}"""
m.ev(50, T, D, [O(("Restaurar el orden constitucional.", "Restore constitutional order."), "mdr_aft_eth_start = yes", YES), O(("Aceptar la mediación africana.", "Accept African mediation."), f"add_political_power = -80 add_stability = -0.04 {pop(5, -0.05)} {no('eth1')}", NO)], "GFX_african_campaign")
m.ev(51, ("Mekelle cambia de manos", "Mekelle Changes Hands"), ("El Ejército dejó la ciudad de madrugada y la gente tiró fuegos artificiales. El gobierno lo llama «alto el fuego unilateral». Miles de prisioneros desfilan por la calle principal.",
     "The Army left the city before dawn and people set off fireworks. The government calls it a 'unilateral ceasefire'. Thousands of prisoners are marched down the main street."),
     [O(("Movilizar a todos los que puedan pelear.", "Mobilise everyone who can fight."), "mdr_aft_eth_back = yes", YES), O(("Negociar ahora.", "Negotiate now."), f"add_political_power = -100 mdr_aft_eth_peace = yes {no('eth2')}", NO)], "GFX_african_rebels")
m.ev(52, ("Pretoria", "Pretoria"), ("Después de dos años y de cientos de miles de muertos, las dos delegaciones se dan la mano en Sudáfrica. Tigray entrega las armas; el gobierno deja pasar la comida y vuelve a conectar los teléfonos.",
     "After two years and hundreds of thousands of deaths, the two delegations shake hands in South Africa. Tigray hands over its weapons; the government lets the food through and reconnects the phones."),
     [O(("Callar las armas.", "Silence the guns."), "mdr_aft_eth_peace = yes", YES), O(("Terminar el trabajo.", "Finish the job."), f"add_war_support = 0.04 add_stability = -0.05 {no('eth3')}", NO)], "GFX_african_treaty")
step("eth1", "2020.11.4", "Etiopía: guerra de Tigray", ex("ETH") + [quiet("ETH"), ("Tigray es etíope", "ETH = { owns_state = 231 }")], fire("ETH", 50) + " " + news(add_news(T, D, "GFX_news_ethiopian_military"), 20), "ETH = { has_idea = mdr_aft_eth_war }", "ETH", "espíritus propios, daños y muertes en Tigray: MD no tiene una etiqueta para Tigray y una guerra civil del motor puede cambiar la etiqueta del gobierno")
step("eth2", "2021.6.28", "Etiopía: Tigray recupera Mekelle", ex("ETH") + [("sigue la guerra de Tigray", "ETH = { has_idea = mdr_aft_eth_war }")], fire("ETH", 51), "ETH = { has_idea = mdr_aft_eth_war2 }", "ETH", "espíritu propio más duro")
step("eth3", "2022.11.2", "Etiopía: paz de Pretoria", ex("ETH") + [("sigue la guerra de Tigray", "ETH = { OR = { has_idea = mdr_aft_eth_war has_idea = mdr_aft_eth_war2 } }")], fire("ETH", 52), "ETH = { NOT = { has_idea = mdr_aft_eth_war } NOT = { has_idea = mdr_aft_eth_war2 } }", "ETH", "quita los espíritus")

# ================================================================ Gulf thaw, Saudi Arabia and Iran
step("ula", "2021.1.5", "Golfo: fin del bloqueo a Catar (Al Ula)", ex("QAT", "SAU", "UAE", "BHR", "EGY"), "".join(f"QAT = {{ remove_opinion_modifier = {{ target = {x} modifier = no_diplomatic_ties }} }} {x} = {{ remove_opinion_modifier = {{ target = QAT modifier = no_diplomatic_ties }} }} " for x in "SAU UAE BHR EGY".split()) + ok("ula"),
     "always = yes", "automático", "solo opiniones: quita lo que puso la diplomacia inicial")
step("psa", "2023.3.10", "Arabia Saudita e Irán reanudan relaciones", ex("SAU", "PER", "CHI") + [nowar("SAU", "PER")], f"SAU = {{ remove_opinion_modifier = {{ target = PER modifier = no_diplomatic_ties }} }} PER = {{ remove_opinion_modifier = {{ target = SAU modifier = no_diplomatic_ties }} }} {both('SAU', 'PER', 'eased_border_tensions')} {op('SAU', 'CHI', 'usa_fp_diplomatic_cooperation')} {op('PER', 'CHI', 'usa_fp_diplomatic_cooperation')} " + ok("psa"), "NOT = { SAU = { has_war_with = PER } }", "automático", "solo opiniones")

# ================================================================ Gaza
effects += f"""
mdr_aft_gaza21 = {{
    HAM = {{ add_stability = -0.04 add_war_support = 0.05 }}
    209 = {{ add_manpower = -256 damage_building = {{ type = infrastructure damage = 0.9 }} damage_building = {{ type = industrial_complex damage = 0.6 }} }}
    ISR = {{ add_war_support = 0.02 add_political_power = -31 }}
    {''.join(f"if = {{ limit = {{ country_exists = {x} }} {op(x, 'ISR', 'usa_fp_diplomatic_protest')} }} " for x in 'TUR QAT JOR EGY PAK MAY IND'.split())}
    {ok('gaz1')}
}}
# Hamas attacks and Israel declares war. Israel is the attacker of the war so that nobody's guarantee is called; Hamas acts outside the Axis.
mdr_aft_gaza23 = {{
    HAM = {{ if = {{ limit = {{ is_in_faction = yes is_faction_leader = no }} leave_faction = yes }} add_war_support = 0.13 }}
    206 = {{ add_manpower = -1195 }}
    ISR = {{ add_war_support = 0.27 add_stability = -0.05 set_country_flag = {{ flag = mdr_ult_hit days = 60 value = 1 }}
        declare_war_on = {{ target = HAM type = puppet_wargoal_focus }} }}
    {ok('gaz2')}
}}
mdr_aft_gaza25 = {{
    every_country = {{ limit = {{ has_war_with = HAM }} white_peace = HAM set_truce = {{ target = HAM days = 360 }} }}
    209 = {{ add_manpower = -67000 }}
    if = {{ limit = {{ country_exists = PER PER = {{ is_faction_leader = yes has_war = no }} HAM = {{ is_in_faction = no }} }} PER = {{ add_to_faction = HAM }} }}
    {ok('gaz3')}
}}"""
m.ev(60, ("Seis de la tarde", "Six in the Evening"), ("La policía israelí entró en la mezquita de Al Aqsa y hay familias a punto de ser desalojadas en Sheij Yarrah. Dimos un plazo para que se retiren. Vence ahora.", "Israeli police entered the Al-Aqsa mosque and families in Sheikh Jarrah are about to be evicted. We set a deadline for them to withdraw. It expires now."),
     [O(("Disparar sobre Jerusalén.", "Fire on Jerusalem."), hid(fire("ISR", 61, 2)), YES), O(("Dejar pasar la hora.", "Let the hour pass."), f"add_stability = -0.03 {no('gaz1')}", NO)], "GFX_hamas_propaganda")
m.ev(61, ("Guardián de las Murallas", "Guardian of the Walls"), ("Suenan las sirenas en Jerusalén y después en Tel Aviv. En once días caerán más de cuatro mil cohetes. El Estado Mayor ofrece bombardear desde el aire o entrar.", "The sirens sound in Jerusalem and then in Tel Aviv. In eleven days more than four thousand rockets will fall. The General Staff offers to bomb from the air or to go in."),
     [O(("Desde el aire, y después un alto el fuego.", "From the air, and then a ceasefire."), "mdr_aft_gaza21 = yes", YES),
      O(("Entrar en Gaza.", "Go into Gaza."), f"mdr_aft_gaza21 = yes set_country_flag = {{ flag = mdr_ult_hit days = 60 value = 1 }} declare_war_on = {{ target = HAM type = puppet_wargoal_focus }}", NO)], "GFX_rocket_strike_isr_one")
gcond = ex("ISR", "HAM") + [nowar("ISR", "HAM"), ("Hamás tiene Gaza", "HAM = { owns_state = 209 is_subject = no }")]
step("gaz1", "2021.5.10", "Gaza: once días de mayo", gcond, fire("HAM", 60) + " " + news(add_news(("Once días", "Eleven Days"), ("Cohetes sobre Tel Aviv, edificios enteros que caen en Gaza, linchamientos en ciudades mixtas de Israel. Egipto media. Mueren más de 250 palestinos y trece personas en Israel.",
     "Rockets over Tel Aviv, whole buildings coming down in Gaza, lynchings in Israel's mixed cities. Egypt mediates. More than 250 Palestinians and thirteen people in Israel die."), "GFX_rocket_strike_isr_two"), 40), "country_exists = HAM", "HAM e ISR", "evento propio, sin guerra")
m.ev(62, ("Seis y media de la mañana", "Half Past Six in the Morning"), ("Es sábado y es fiesta. Los parapentes están listos, las topadoras frente a la valla y los sensores del otro lado, ciegos. Ni Irán ni Hezbolá saben la hora. Después de esto no hay vuelta atrás para Gaza.",
     "It is Saturday and a holiday. The paragliders are ready, the bulldozers are in front of the fence and the sensors on the other side are blind. Neither Iran nor Hezbollah knows the hour. After this there is no way back for Gaza."),
     [O(("Dar la orden.", "Give the order."), "mdr_aft_gaza23 = yes", YES, tt=("Israel nos declara la guerra. Salimos del Eje de la Resistencia mientras dure.", "Israel declares war on us. We leave the Axis of Resistance while it lasts.")),
      O(("Suspender el plan.", "Call off the plan."), f"add_political_power = 50 add_stability = 0.03 {no('gaz2')}", NO)], "GFX_palestinian_rebel")
step("gaz2", "2023.10.7", "Gaza: 7 de octubre", gcond + [("Israel sin guerra civil ni capitulación", "ISR = { has_civil_war = no has_capitulated = no is_subject = no }")], fire("HAM", 62) + " " + news(add_news(("El día más sangriento", "The Bloodiest Day"),
     ("Hamás rompió la valla de Gaza por treinta lugares y entró en kibutz, cuarteles y un festival de música. Hay unos 1.200 muertos y 251 rehenes. Israel se declara en guerra y corta la luz, el agua y la comida a dos millones de personas.",
      "Hamas broke through the Gaza fence in thirty places and entered kibbutzim, barracks and a music festival. About 1,200 people are dead and 251 are hostages. Israel declares war and cuts off power, water and food to two million people."), "GFX_news_mideast_citycapture"), 20),
     "OR = { ISR = { has_war_with = HAM } NOT = { country_exists = HAM } }", "HAM", "evento propio. El de MD (`israel.152`) solo sale en 2024 si un jugador lleva Israel, y hace atacante a Hamás: eso llamaría a la garantía de EE. UU.")
m.ev(63, ("El plan de los veinte puntos", "The Twenty-Point Plan"), ("Estados Unidos, Egipto, Catar y Turquía cerraron un texto: vuelven los rehenes, salen presos palestinos y el Ejército retrocede a una línea amarilla en el mapa. Lo demás se discutirá después.",
     "The United States, Egypt, Qatar and Turkey have agreed on a text: the hostages return, Palestinian prisoners are released and the Army pulls back to a yellow line on the map. The rest will be discussed later."),
     [O(("Aceptar.", "Accept."), hid(fire("HAM", 64, 3)), YES), O(("Hasta la victoria total.", "Until total victory."), f"add_stability = -0.05 {no('gaz3')}", NO)], "GFX_peace_plan_signing")
m.ev(64, ("El plan de los veinte puntos", "The Twenty-Point Plan"), ("Gaza está en ruinas y hay más de 67.000 muertos. El texto nos pide los rehenes y, más adelante, las armas.", "Gaza is in ruins and more than 67,000 people are dead. The text asks us for the hostages and, later on, the weapons."),
     [O(("Entregar a los rehenes.", "Hand over the hostages."), "mdr_aft_gaza25 = yes", YES), O(("Seguir peleando.", "Keep fighting."), f"add_stability = -0.05 {no('gaz3')}", NO)], "GFX_palestinian_rebel")
step("gaz3", "2025.10.10", "Gaza: alto el fuego", ex("ISR", "HAM") + [("empezó el 7 de octubre", has("gaz2")), war("ISR", "HAM")], fire("ISR", 63), "NOT = { ISR = { has_war_with = HAM } }", "ISR y HAM", "evento propio, paz blanca")

# ================================================================ Kabul
effects += f"""
mdr_aft_usa_leaves = {{
    AFG = {{ add_ideas = mdr_aft_afg_abandoned }}
    TAL = {{ add_war_support = 0.09 }}
    {ok('usa')}
}}
mdr_aft_kabul_falls = {{
    TAL = {{ if = {{ limit = {{ country_exists = AFG }} annex_country = {{ target = AFG transfer_troops = no }} }} add_ideas = mdr_aft_tal_isolation }}
    mdr_aft_kabul_world = yes
}}
mdr_aft_kabul_world = {{
    if = {{ limit = {{ country_exists = USA }} USA = {{ add_stability = -0.04 add_political_power = -47 }} }}
    {''.join(f"if = {{ limit = {{ country_exists = {x} }} {op(x, 'TAL', 'harsh_sanctions')} }} " for x in 'USA ENG GER FRA CAN'.split())}
    {''.join(f"if = {{ limit = {{ country_exists = {x} }} {both(x, 'TAL', 'diplomatic_proximity')} }} " for x in 'PAK CHI SOV PER QAT'.split())}
    {ok('kab')}
}}
# A player who runs Afghanistan can keep fighting from the north-east.
mdr_aft_kabul_north = {{
    AFG = {{ set_capital = {{ state = 411 }} }}
    every_state = {{ limit = {{ is_owned_by = AFG NOT = {{ state = 411 }} NOT = {{ state = 1153 }} }} transfer_state_to = TAL }}
    AFG = {{ if = {{ limit = {{ has_idea = mdr_aft_afg_abandoned }} remove_ideas = mdr_aft_afg_abandoned }}
        {govern(12)} {leader('Ahmad Massoud', 'Ahmad_Massoud.dds', 'Neutral_Muslim_Brotherhood', 'neutrality_Neutral_Muslim_Brotherhood')} add_war_support = 0.31 }}
    TAL = {{ set_capital = {{ state = 414 }} add_ideas = mdr_aft_tal_isolation }}
    mdr_aft_kabul_world = yes
}}"""
m.ev(70, ("La guerra más larga", "The Longest War"), ("El acuerdo de Doha fijaba la salida para mayo. Quedan 2.500 soldados. Los generales piden quedarse; la inteligencia cree que Kabul aguantaría entre uno y dos años. Hay soldados en Afganistán que no habían nacido el 11 de septiembre.",
     "The Doha agreement set the withdrawal for May. 2,500 soldiers remain. The generals want to stay; intelligence believes Kabul would hold for one to two years. There are soldiers in Afghanistan who were not born on 11 September."),
     [O(("Todos en casa antes del 11 de septiembre.", "Everyone home before 11 September."), "mdr_aft_usa_leaves = yes add_political_power = 40", YES),
      O(("Nos quedamos.", "We are staying."), f"add_political_power = -120 add_stability = -0.03 AFG = {{ add_ideas = mdr_aft_afg_stays }} {no('usa')}", NO)], "GFX_USA_afghanistan_end_of_mission")
step("usa", "2021.4.14", "EE. UU. anuncia que deja Afganistán", ex("USA", "AFG", "TAL") + [war("TAL", "AFG"), nowar("USA", "AFG")], fire("USA", 70), "always = yes", "USA", "evento propio; MD no tiene la retirada fuera de su cadena de 2001")
m.ev(71, ("A las puertas de Kabul", "At the Gates of Kabul"), ("Once capitales de provincia cayeron en diez días, casi todas sin pelear. Los nuestros esperan en las afueras. El presidente Ghani busca un helicóptero.", "Eleven provincial capitals fell in ten days, almost all without a fight. Our men are waiting on the outskirts. President Ghani is looking for a helicopter."),
     [O(("Entrar.", "Go in."), hid(fire("AFG", 72, 2)), YES), O(("Esperar un gobierno de transición.", "Wait for a transitional government."), f"add_political_power = 60 {no('kab')}", NO)], "GFX_2taliban_insurgency_start")
m.ev(72, ("El palacio vacío", "The Empty Palace"), ("La guardia deja los puestos. En la embajada estadounidense queman papeles. En el aeropuerto la gente se cuelga del tren de aterrizaje de los aviones.", "The guards are leaving their posts. At the American embassy they are burning papers. At the airport people cling to the landing gear of the planes."),
     [O(("Subir al helicóptero.", "Board the helicopter."), "mdr_aft_kabul_falls = yes", YES, tt=("La República Islámica deja de existir. Si jugás con Afganistán, la partida termina.", "The Islamic Republic ceases to exist. If you play as Afghanistan, the game ends.")),
      O(("Al norte, con Massoud.", "North, with Massoud."), "mdr_aft_kabul_north = yes", NO, trig="is_ai = no", tt=("Quedan Badajshán y Nuristán, con otro gobierno. El resto es de los talibanes.", "Badakhshan and Nuristan remain, under another government. The rest goes to the Taliban.")),
      O(("Defender Kabul calle por calle.", "Defend Kabul street by street."), f"add_war_support = 0.17 409 = {{ transfer_state_to = TAL }} 410 = {{ transfer_state_to = TAL }} 415 = {{ transfer_state_to = TAL }} {no('kab')}", NO, trig="is_ai = no", tt=("Se pierden Jorasán, Bactria y Sistán, pero la República sigue en pie.", "Khorasan, Bactria and Sistan are lost, but the Republic still stands."))], "GFX_afghan_peace_failure")
kab = ex("USA", "AFG", "TAL") + [("EE. UU. se fue", has("usa")), war("TAL", "AFG"), ("AFG no es súbdito", "AFG = { is_subject = no }")]
nkab = add_news(("La caída de Kabul", "The Fall of Kabul"), ("Veinte años, cuatro presidentes estadounidenses y más de 170.000 muertos después, los talibanes se sientan en el escritorio del presidente. Un puente aéreo saca a 120.000 personas en dos semanas.",
     "Twenty years, four American presidents and more than 170,000 deaths later, the Taliban sit at the president's desk. An airlift takes out 120,000 people in two weeks."), "GFX_news_kabul_airlift")
step("kab", "2021.8.15", "Caída de Kabul", kab, fire("TAL", 71) + " " + news(nkab, 30), "414 = { is_owned_by = TAL }", "TAL y AFG", "evento propio; al anexar, `civil_war_cleanup_afghanistan` de MD pone nombre, núcleos, capital y su noticia. MD hace volver a Massoud 6 a 10 meses después (`AFG_events.34`, tiene regla de partida propia)")

# ================================================================ Kazakhstan
m.ev(75, ("Tokáyev pide ayuda", "Tokayev Asks for Help"), ("Empezó por el precio del gas en Zhanaozén. Ahora arde la alcaldía de Almatí y nadie sabe quién manda en los servicios. El presidente invoca el tratado de seguridad colectiva por primera vez en su historia.", "It began with the price of gas in Zhanaozen. Now Almaty's city hall is burning and nobody knows who controls the security services. The president invokes the collective security treaty for the first time in its history."),
     [O(("Mandar paracaidistas, y sacarlos en dos semanas.", "Send paratroopers, and take them out in two weeks."), f"add_command_power = -20 KAZ = {{ add_stability = 0.07 }} {influence('SOV', 'KAZ', 3.7)} {op('KAZ', 'SOV', 'gratitude')} {ok('kaz')}", YES),
      O(("Que lo arregle solo.", "Let him sort it out."), f"KAZ = {{ add_stability = -0.05 }} {no('kaz')}", NO)], "GFX_protests_kazakhstan_2")
step("kaz", "2022.1.6", "Kazajistán: la OTSC en Almatí", ex("SOV", "KAZ") + [("Kazajistán en la OTSC", "KAZ = { has_idea = CSTO_member } SOV = { has_idea = CSTO_member }"), ("gobierna Tokáyev", 'KAZ = { has_country_leader = { name = "Kassym-Jomart Tokayev" ruling_only = yes } }')], fire("SOV", 75), "always = yes", "SOV", "las protestas son de MD (`centralkaz.6`, 2 de enero, sale sola); se agrega la misión rusa")

# ================================================================ Ukraine
effects += f"""
# Scope Russia. Belarus lets the Russian army in for the joint exercises, also if the CSTO is gone.
mdr_aft_blr_access = {{
    if = {{ limit = {{ country_exists = BLR BLR = {{ NOT = {{ gives_military_access_to = SOV }} NOT = {{ has_war_with = SOV }} OR = {{ is_in_faction_with = SOV check_variable = {{ ruling_party = 6 }} }} }} }} BLR = {{ give_military_access = SOV }} }}
}}
# Scope Russia, once Washington refused in writing (mdr_aft.78). With the war goal the AI treats Ukraine as its next war (mdr_aft_sov_border).
mdr_aft_ukr_goal = {{
    mdr_aft_blr_access = yes
    if = {{ limit = {{ NOT = {{ has_wargoal_against = UKR }} }} create_wargoal = {{ type = take_state_focus target = UKR generator = {{ 694 1030 1076 1085 }} expire = 97 }} }}
}}
# Scope Russia. Nobody else enters: AI guarantees over Ukraine are withdrawn first, the CSTO only answers defensive wars and Ukraine is in no faction.
mdr_aft_ukr_war = {{
    every_other_country = {{ limit = {{ is_ai = yes has_guaranteed = UKR }} diplomatic_relation = {{ country = UKR relation = guarantee active = no }} }}
    set_country_flag = {{ flag = mdr_ult_hit days = 365 value = 1 }}
    mdr_aft_blr_access = yes
    if = {{ limit = {{ NOT = {{ has_war_with = UKR }} }} declare_war_on = {{ target = UKR type = take_state_focus generator = {{ 694 1030 1076 1085 }} }} }}
    add_timed_idea = {{ idea = SOV_slow_advance_idea days = 720 }}
    UKR = {{ add_timed_idea = {{ idea = mdr_aft_ukr_resolve days = 1790 }} }}
    for_each_scope_loop = {{ array = global.nato_members if = {{ limit = {{ NOT = {{ tag = SOV }} }} add_opinion_modifier = {{ target = SOV modifier = annexed_ukraine }} }} }}
    {''.join(f"if = {{ limit = {{ country_exists = {x} }} {x} = {{ add_opinion_modifier = {{ target = SOV modifier = annexed_ukraine }} }} }} " for x in 'FIN SWE AUS IRE JAP AST'.split())}
    mdr_aft_ukr_sanctions = yes
    news_event = {{ id = russia_news.11 hours = 4 }}
    country_event = {{ id = mdr_aft.86 days = 30 }}
    {ok('ukr2')}
}}
# Millennium Dawn's own Western sanctions. An AI imposes them; a player gets Millennium Dawn's event and decides.
mdr_aft_ukr_sanctions = {{
    if = {{ limit = {{ NOT = {{ has_country_flag = SOV_western_sanctions }} }}
        set_country_flag = SOV_western_sanctions
        add_dynamic_modifier = {{ modifier = SOV_western_sanctions_modifier }}
        if = {{ limit = {{ has_idea = mdr_2020_sanctions_sectoral }} remove_ideas = mdr_2020_sanctions_sectoral }}
        country_event = {{ id = sov_final_strike.7 days = 15 }}
        {''.join(f'''if = {{ limit = {{ country_exists = {x} }}
            if = {{ limit = {{ {x} = {{ is_ai = yes }} }} SOV_apply_western_sanctions = yes {x} = {{ add_timed_idea = {{ idea = SOV_sanction_backfire_idea_harsh days = 720 }} }} }}
            else = {{ {x} = {{ country_event = {{ id = sov_final_strike.4 days = 1 }} }} }} }}
        ''' for x in 'USA GER FRA ENG'.split())}
    }}
}}
# Scope Russia, every 30 days while the war lasts: AI donors pay, a player never does.
mdr_aft_ukr_aid = {{
    if = {{ limit = {{ country_exists = UKR has_war_with = UKR date < 2028.1.1 }}
        {''.join(f"if = {{ limit = {{ country_exists = {x} {x} = {{ is_ai = yes NOT = {{ has_war_with = UKR }} }} }} {x} = {{ {money(-v)} }} UKR = {{ {money(v)} }} }} " for x, v in [('USA', 1.7), ('GER', 0.7), ('ENG', 0.4), ('POL', 0.3), ('FRA', 0.3), ('CAN', 0.2)])}
    }}
    mdr_aft_ukr_resume = yes
    if = {{ limit = {{ date < 2027.1.5 }} country_event = {{ id = mdr_aft.86 days = 30 }} }}
}}
# Scope Russia. Donetsk and Luhansk join; Zaporizhzhia, Kherson and the rest of the Donbas only if Russia holds them.
mdr_aft_ukr_annex = {{
    {''.join(f'''if = {{ limit = {{ country_exists = {t} {t} = {{ is_subject_of = SOV }} }}
        add_to_variable = {{ treasury = {t}.treasury }} add_to_variable = {{ debt = {t}.debt }}
        annex_country = {{ target = {t} transfer_troops = yes }} }}
    ''' for t in ('DPR', 'LPR'))}
    {''.join(f"{s} = {{ add_core_of = SOV }} " for s in (693, 1075, 694, 1030, 1076, 1085))}
    {''.join(f"if = {{ limit = {{ {s} = {{ is_owned_by = UKR is_controlled_by = SOV }} }} transfer_state = {s} }} " for s in (694, 1030, 1076, 1085))}
    {''.join(f"if = {{ limit = {{ country_exists = {x} }} {op(x, 'SOV', 'major_breach_of_trust')} }} " for x in 'USA ENG GER FRA POL TUR'.split())}
    add_stability = -0.03 add_war_support = 0.04
    {ok('ukr3')}
}}"""
DPRLPR = ("DPR o LPR son súbditos de Rusia", "OR = { DPR = { is_subject_of = SOV } LPR = { is_subject_of = SOV } NOT = { mdr_start_2020 = yes } }")
base = ex("SOV", "UKR") + [("Crimea es rusa", "OR = { SOV = { owns_state = 669 } NOT = { mdr_start_2020 = yes } }"), ("gobierna Rusia Unida", "SOV = { check_variable = { ruling_party = 6 } is_subject = no }"), quiet("SOV"), ("Rusia sin otra guerra", "SOV = { has_war = no }"),
        ("Ucrania fuera de la OTAN, de la OTSC y de Rusia", "UKR = { NOT = { has_idea = NATO_member } NOT = { is_in_faction_with = SOV } is_subject = no }"), DPRLPR]
m.ev(80, ("La reunión del Consejo de Seguridad", "The Security Council Meeting"), ("Uno por uno, los ministros pasan al micrófono a decir que están de acuerdo. El jefe de los espías se traba y el presidente lo corrige con una sonrisa. Hay 190.000 soldados en la frontera de Ucrania.", "One by one, the ministers step up to the microphone to say they agree. The spy chief stumbles and the president corrects him with a smile. There are 190,000 soldiers on Ukraine's border."),
     [O(("Reconocer a Donetsk y Lugansk.", "Recognise Donetsk and Luhansk."), f"add_war_support = 0.05 {op('UKR', 'SOV', 'territorial_integrity_violation')} {ok('ukr1')}", YES), O(("Minsk sigue vivo.", "Minsk is still alive."), f"add_political_power = 50 {op('UKR', 'SOV', 'eased_border_tensions')} {no('ukr1')}", NO)], "GFX_sov_russianspring")
cut = ("nadie freno el camino a la guerra", "NOT = { has_global_flag = mdr_aft_no_ukr2 }")
m.idea("mdr_aft_ukr_neutral", "generic_neutrality", {"stability_factor": -0.07, "political_power_factor": -0.09, "war_support_factor": -0.11}, "Neutralidad firmada", "Signed Neutrality",
       "Un papel dice que el país nunca entrará en la OTAN. Unos lo llaman paz; otros, capitulación. La alianza no lo puede admitir mientras no rompa el acuerdo.", "A piece of paper says the country will never join NATO. Some call it peace, others surrender. The alliance cannot admit it unless it breaks the deal.")
n_deal = add_news(("Ucrania será neutral", "Ukraine Will Be Neutral"), ("No habrá invasión. A cambio, Ucrania renuncia por escrito a entrar en la OTAN. En Moscú lo celebran, en Varsovia y Vilna hablan de rendición, y en Kiev hay gente en la plaza.", "There will be no invasion. In return, Ukraine gives up joining NATO in writing. Moscow celebrates, Warsaw and Vilnius speak of surrender, and in Kyiv there are people in the square."), "GFX_treaty")
# The road of 2021 and 2022, as it was: the drafts to Washington, the written refusal (there Russia gets its war goal), the last demands to Kyiv.
effects += f"""
# Scope Russia: somebody gave in. The war goal is gone and Ukraine stays out of NATO.
mdr_aft_ukr_deal = {{
    if = {{ limit = {{ has_wargoal_against = UKR }} remove_wargoal = {{ type = take_state_focus target = UKR }} }}
    add_political_power = 113 add_stability = 0.06
    UKR = {{ if = {{ limit = {{ NOT = {{ has_idea = mdr_aft_ukr_neutral }} }} add_ideas = mdr_aft_ukr_neutral }} set_country_flag = mdr_aft_ukr_signed }}
    {no('ukr2')} {news(n_deal, 6)}
}}"""
m.ev(76, ("Dos borradores", "Two Drafts"), ("El Ministerio de Exteriores tiene listos dos tratados que nadie negoció. Piden que Ucrania no entre nunca en la OTAN y que la alianza saque sus tropas del este. Se pueden mandar en privado o publicarlos en la página web.", "The Foreign Ministry has two treaties ready that nobody negotiated. They ask that Ukraine never join NATO and that the alliance pull its troops out of the east. They can be sent in private or posted on the website."),
     [O(("Publicarlos y poner fecha.", "Publish them and set a date."), f"add_political_power = -30 {ok('ukr_dr')} " + hid(f"if = {{ limit = {{ country_exists = USA }} {fire('USA', 77, 5)} }}"), YES, tt=("Estados Unidos tiene que contestar. Si se niega, tendremos una justificación de guerra contra Ucrania.", "The United States has to answer. If it refuses, we will have a justification for war against Ukraine.")),
      O(("Dejarlo en manos de los embajadores.", "Leave it to the ambassadors."), f"add_political_power = 40 {op('UKR', 'SOV', 'eased_border_tensions')} {no('ukr_dr')} {no('ukr2')}", NO)], "GFX_vladimir_putin")
m.ev(77, ("Lo que pide Moscú", "What Moscow Wants"), ("Los rusos publicaron el tratado antes de mandarlo. Quieren por escrito que Ucrania nunca sea aliada nuestra, y que la OTAN vuelva a donde estaba en 1997. Hay cien mil soldados del otro lado de la frontera ucraniana.", "The Russians published the treaty before sending it. They want it in writing that Ukraine will never be our ally, and NATO back where it stood in 1997. There are a hundred thousand soldiers on the other side of Ukraine's border."),
     [O(("La puerta de la OTAN sigue abierta.", "NATO's door stays open."), "add_political_power = 30 " + op('UKR', 'USA', 'diplomatic_support'), YES, tt=("Rusia recibirá la negativa por escrito a fines de enero y tendrá su justificación de guerra contra Ucrania.", "Russia will get the written refusal in late January, and with it a justification for war against Ukraine.")),
      O(("Firmar. Ucrania no vale una guerra.", "Sign. Ukraine is not worth a war."), f"add_political_power = -90 add_stability = -0.06 {''.join(f'if = {{ limit = {{ country_exists = {x} }} ' + op(x, 'USA', 'major_breach_of_trust') + '} ' for x in 'UKR POL EST LAT LIT ROM'.split())}" + hid(fire("UKR", 73, 6)), NO, tt=("Le toca a Ucrania aceptar. Si acepta, Rusia no invade y Ucrania no podrá entrar en la OTAN.", "It is up to Ukraine to accept. If it does, Russia does not invade and Ukraine will not be able to join NATO.")),
      O(("De Ucrania no se habla. De misiles, sí.", "Not Ukraine. Missiles, yes."), "add_political_power = -40 add_stability = 0.02 SOV = { add_war_support = -0.04 }", NO, tt=("Rusia tendrá igual su justificación, pero con menos apoyo a la guerra en casa.", "Russia will still get its justification, but with less support for the war at home."))], "GFX_treaty")
m.ev(73, ("Lo firmaron sin nosotros", "They Signed Without Us"), ("El secretario de Estado llamó cuando ya estaba hecho. Estados Unidos acepta que Ucrania nunca entre en la OTAN y pide que Kiev ponga su firma al lado.", "The secretary of state called when it was already done. The United States accepts that Ukraine will never join NATO and asks Kyiv to put its signature next to theirs."),
     [O(("Firmar.", "Sign."), "add_stability = -0.09 add_political_power = -50 " + hid("SOV = { mdr_aft_ukr_deal = yes }"), YES, tt=("Rusia no invade. No podremos entrar en la OTAN mientras valga el acuerdo.", "Russia does not invade. We will not be able to join NATO while the deal stands.")),
      O(("Nada sobre Ucrania sin Ucrania.", "Nothing about Ukraine without Ukraine."), "add_war_support = 0.07 " + op('UKR', 'USA', 'major_breach_of_trust') + hid(fire("SOV", 74, 6)), NO, tt=("Rusia tendrá su justificación de guerra.", "Russia will get its justification for war."))], "GFX_UKR_zelenskyy")
m.ev(74, ("Kiev no firma", "Kyiv Will Not Sign"), ("Washington dijo que sí y Kiev dijo que no. El tratado quedó con dos firmas y un renglón vacío.", "Washington said yes and Kyiv said no. The treaty is left with two signatures and one empty line."),
     [O(("Entonces habrá respuesta militar.", "Then there will be a military answer."), f"mdr_aft_ukr_goal = yes {ok('ukr_w')}", YES), O(("Con la firma de Washington alcanza.", "Washington's signature is enough."), f"add_political_power = 70 {op('UKR', 'SOV', 'eased_border_tensions')} {no('ukr_w')} {no('ukr2')}", NO)], "GFX_treaty_rejected")
n_dr = add_news(("Moscú publica sus exigencias", "Moscow Publishes Its Demands"), ("Rusia pide garantías por escrito de que Ucrania nunca entrará en la OTAN y de que la alianza se retirará del este de Europa. Lo publicó como borrador de tratado, sin haberlo hablado antes con nadie.", "Russia demands written guarantees that Ukraine will never join NATO and that the alliance will pull back from eastern Europe. It published them as a draft treaty, without discussing it with anyone first."), "GFX_news_putin")
step("ukr_dr", "2021.12.17", "Rusia publica sus exigencias a la OTAN", base + [nowar("SOV", "UKR")], fire("SOV", 76) + " " + news(n_dr, 14), "always = yes", "SOV y USA", "evento propio; antes la justificacion se la regalaba un script")
m.ev(78, ("La respuesta por escrito", "The Written Reply"), ("El embajador la entregó en mano y pidió que no se publicara. Son varias páginas amables. Sobre Ucrania y la OTAN, la respuesta es no.", "The ambassador delivered it by hand and asked that it not be published. It is several polite pages. On Ukraine and NATO, the answer is no."),
     [O(("Entonces habrá respuesta militar.", "Then there will be a military answer."), f"mdr_aft_ukr_goal = yes {ok('ukr_w')}", YES), O(("Seguir hablando.", "Keep talking."), f"add_political_power = 60 add_stability = -0.03 {op('UKR', 'SOV', 'eased_border_tensions')} {no('ukr_w')} {no('ukr2')}", NO)], "GFX_treaty_rejected")
n_w = add_news(("Washington dice que no", "Washington Says No"), ("Estados Unidos y la OTAN rechazaron por escrito lo principal de las exigencias rusas. Moscú dice que ignoraron sus preocupaciones, y sus tropas empiezan maniobras en Bielorrusia.", "The United States and NATO rejected in writing the heart of Russia's demands. Moscow says its concerns were ignored, and its troops begin exercises in Belarus."), "GFX_news_nato")
step("ukr_w", "2022.1.26", "Rusia justifica la guerra contra Ucrania", base + [nowar("SOV", "UKR"), cut, ("Rusia todavía no la tiene", "NOT = { has_global_flag = mdr_aft_ok_ukr_w }")], fire("SOV", 78) + " " + news(n_w, 14), "SOV = { has_wargoal_against = UKR }", "SOV", "la negativa de Estados Unidos le da el objetivo de guerra sobre los cuatro estados; acceso a Bielorrusia y maniobras; la IA no la declara antes del 24 de febrero (`mdr_aft_sov_border`)")
m.ev(79, ("Las condiciones de Putin", "Putin's Terms"), ("Las dijo en una conferencia de prensa, sin mandar a nadie: olvidarse de la OTAN, aceptar que Crimea es rusa y entregar las armas que llegaron de Occidente. Los servicios de inteligencia hablan de horas.", "He said them at a press conference, without sending anyone: forget NATO, accept that Crimea is Russian and hand over the weapons that came from the West. The intelligence services speak of hours."),
     [O(("Nuestra tierra no se negocia.", "Our land is not up for negotiation."), f"add_war_support = 0.07 add_stability = 0.03 {ok('ukr_dem')}", YES, tt=("La invasión puede empezar en dos días.", "The invasion may begin in two days.")),
      O(("Firmar la neutralidad.", "Sign neutrality."), "add_stability = -0.13 add_war_support = -0.11 add_political_power = -80 " + hid("SOV = { mdr_aft_ukr_deal = yes }") + " " + no('ukr_dem'), NO, tt=("Rusia no invade. No podremos entrar en la OTAN mientras valga el acuerdo.", "Russia does not invade. We will not be able to join NATO while the deal stands.")),
      O(("Pedir armas a Occidente, ya.", "Ask the West for weapons, now."), f"add_political_power = -60 add_equipment_to_stockpile = {{ type = L_AT_Equipment amount = 1730 }} {ok('ukr_dem')}", NO, tt=("La invasión puede empezar en dos días, pero llegan misiles antitanque.", "The invasion may begin in two days, but anti-tank missiles arrive."))], "GFX_UKR_zelenskyy")
early = [("Rusia sin otra guerra", "SOV = { OR = { has_war = no has_war_with = UKR } }") if c[0] == "Rusia sin otra guerra" else c for c in base]     # if the AI jumped the gun, the rest still runs
step("ukr1", "2022.2.21", "Rusia reconoce a Donetsk y Lugansk", early + [cut, ("Rusia tiene su justificación", has("ukr_w"))], fire("SOV", 80), "always = yes", "SOV", "evento propio; las dos ya son súbditas de Rusia")
step("ukr_dem", "2022.2.22", "Las exigencias finales a Ucrania", early + [cut, ("se reconoció a DPR y LPR", has("ukr1"))], fire("UKR", 79), "always = yes", "UKR", "evento propio: solo un jugador acepta")
m.ev(81, ("Cuatro de la mañana", "Four in the Morning"), ("El discurso ya está grabado. Las columnas esperan en Bélgorod, en Crimea y en Bielorrusia. Los planes dicen que Kiev cae en tres días. Nadie en la mesa se anima a preguntar qué pasa si no.", "The speech is already recorded. The columns are waiting in Belgorod, in Crimea and in Belarus. The plans say Kyiv will fall in three days. Nobody at the table dares to ask what happens if it does not."),
     [O(("Empezar la operación.", "Begin the operation."), "mdr_aft_ukr_war = yes " + hid(fire("UKR", 82, 3)), YES, tt=("Guerra con Ucrania. Sanciones de Occidente. La OTAN no entra.", "War with Ukraine. Western sanctions. NATO does not enter.")),
      O(("Eran maniobras. Volver a los cuarteles.", "They were exercises. Back to barracks."), f"add_stability = -0.04 add_political_power = 70 {op('UKR', 'SOV', 'eased_border_tensions')} {no('ukr2')}", NO)], "GFX_declare_svo")
step("ukr2", "2022.2.24", "Rusia invade Ucrania", early + [("se reconoció a DPR y LPR", has("ukr1")), cut, quiet("UKR")], fire("SOV", 81), "SOV = { has_war_with = UKR } NOT = { SOV = { has_war_with = USA } }", "SOV",
     "evento propio con la noticia, el espíritu y las sanciones de MD (`russia_news.11`, `SOV_slow_advance_idea`, `sov_final_strike.4` y `.7`). El enfoque de MD pide una cadena de 2014 que en este inicio no existe. El frente: `mdr_front_ukraine.txt`")
m.ev(82, ("Explosiones en Kiev", "Explosions in Kyiv"), ("Misiles sobre todo el país, helicópteros sobre Hostómel y una columna que baja desde Bielorrusia. Washington ofrece sacar al presidente.", "Missiles across the whole country, helicopters over Hostomel and a column coming down from Belarus. Washington offers to get the president out."),
     [O(("Necesito munición, no un taxi.", "I need ammunition, not a ride."), "add_political_power = 60 add_war_support = 0.09", YES), O(("Llevar el gobierno a Leópolis.", "Move the government to Lviv."), "add_stability = -0.09 if = { limit = { owns_state = 700 } set_capital = { state = 700 } }", NO)], "GFX_UKR_zelenskyy")
step("ukr_b", "2022.3.9", "Bielorrusos en el frente ucraniano", ex("BLR", "UKR", "SOV") + [war("SOV", "UKR"), ("gobierna Lukashenko", "BLR = { check_variable = { ruling_party = 6 } }")], f"BLR = {{ country_event = {{ id = belarus_ukraine.1 hours = 2 }} }} {ok('ukr_b')}", "always = yes", "BLR", "evento de MD `belarus_ukraine.1`: MD lo revisa el 1 de enero de 2022, antes de la guerra, y no saldría")
m.ev(83, ("Cuatro referendos", "Four Referendums"), ("La votación se hizo casa por casa, con un soldado al lado de la urna. El resultado estaba escrito. En el mapa nuevo hay ciudades que no controlamos.", "Voting was done door to door, with a soldier beside the ballot box. The result had already been written. On the new map there are cities we do not control."),
     [O(("Firmar la incorporación.", "Sign the accession."), "mdr_aft_ukr_annex = yes", YES, tt=("Donetsk y Lugansk pasan a Rusia. De los otros estados, solo los que controlemos enteros; del resto, los reclamos.", "Donetsk and Luhansk join Russia. Of the other states, only those we fully control; over the rest, claims.")),
      O(("Dejarlo para la negociación.", "Leave it for the negotiation."), f"add_political_power = 40 {no('ukr3')}", NO)], "GFX_dpr_referendum")
annex = ex("SOV", "UKR") + [war("SOV", "UKR"), DPRLPR]
step("ukr3", "2022.9.30", "Rusia anexa cuatro regiones", annex + [("invadió en febrero", has("ukr2"))], fire("SOV", 83) + " " + news(add_news(("Aplausos en el Kremlin", "Applause in the Kremlin"), ("Rusia declara suyas Donetsk, Lugansk, Zaporiyia y Jersón. Al día siguiente sus soldados abandonan Limán.",
     "Russia declares Donetsk, Luhansk, Zaporizhzhia and Kherson its own. The next day its soldiers abandon Lyman."), "GFX_country_annexation_of_crimea"), 24), "NOT = { country_exists = DPR } NOT = { country_exists = LPR } 693 = { is_owned_by = SOV }", "SOV", "evento propio con lo mismo que hacen los enfoques de MD de pasaportes y referendos, más los estados que controle")
m.ev(86, hidden=True, imm="mdr_aft_ukr_aid = yes", comment="Russia, every 30 days of war: money for Ukraine from AI donors.")

# ---------------- Finland and Sweden
m.ev(84, ("Mil trescientos kilómetros", "Eight Hundred Miles"), ("Durante décadas la neutralidad fue una política de Estado. En febrero cambió la opinión de la gente en una semana. El embajador tiene dos copias de la misma carta para Bruselas.", "For decades neutrality was a policy of state. In February public opinion changed in a week. The ambassador has two copies of the same letter for Brussels."),
     [O(("Pedir el ingreso en la OTAN.", "Apply to join NATO."), f"add_political_power = -30 add_stability = 0.04 if = {{ limit = {{ country_exists = SOV }} {'reverse_add_opinion_modifier = { target = SOV modifier = usa_fp_major_diplomatic_fallout }'} }} if = {{ limit = {{ original_tag = FIN }} {ok('nat_fin')} }} if = {{ limit = {{ original_tag = SWE }} {ok('nat_swe')} }}", YES),
      O(("Seguir neutrales.", "Stay neutral."), f"add_political_power = 50 if = {{ limit = {{ original_tag = FIN }} {no('nat_fin')} }} if = {{ limit = {{ original_tag = SWE }} {no('nat_swe')} }}", NO)], "GFX_NATO_picture")
for t, d, n in (("FIN", "2023.4.4", "Finlandia"), ("SWE", "2024.3.7", "Suecia")):
    j = t.lower()
    step("nat_" + j, "2022.5.18", f"{n} pide entrar en la OTAN", ex(t, "SOV", "UKR", "USA") + [war("SOV", "UKR"), (f"{t} fuera de la OTAN", f"{t} = {{ NOT = {{ has_idea = NATO_member }} is_subject = no }}")], fire(t, 84), "always = yes", t, "evento propio")
    step("in_" + j, d, f"{n} entra en la OTAN", ex(t, "USA") + [("pidió el ingreso", has("nat_" + j)), ("la OTAN existe", "NATO_currently_exists = yes")], f"{t} = {{ if = {{ limit = {{ is_ai = no NOT = {{ has_idea = NATO_member }} }} NATO_join = yes }} }} {ok('in_' + j)}", f"{t} = {{ has_idea = NATO_member }}", t, "la IA entra sola por `mdr_factions.txt` (`mdr_nato_join_due`, con `NATO_join` de MD); acá solo se cubre al jugador que lo pidió")

# ================================================================ Sahel: France out, Russia in
for i, d, t, c, extra in (("fr_mal", "2022.8.15", "MAL", "mal2", ""), ("fr_bfa", "2023.2.18", "BFA", "bfa2", ""), ("fr_ngr", "2023.12.22", "NGR", "ngr", "")):
    step(i, d, f"Francia deja {t}", ex(t, "FRA", "SOV") + [("gobierna la junta", has(c) + f" {t} = {{ check_variable = {{ ruling_party = 22 }} }}")],
         f"FRA = {{ if = {{ limit = {{ has_military_access_to = {t} }} diplomatic_relation = {{ country = {t} relation = military_access active = no }} }} }} {t} = {{ if = {{ limit = {{ NOT = {{ gives_military_access_to = SOV }} }} give_military_access = SOV }} {influence('FRA', t, -14.3)} {influence('SOV', t, 9.1)} }} {both('FRA', t, 'expelled_forces')} {ok(i)}",
         f"{t} = {{ gives_military_access_to = SOV }}", "automático", "accesos, influencia y opiniones; sin evento")

# ================================================================ Syria
effects += f"""
mdr_aft_syr_offensive = {{
    if = {{ limit = {{ NOT = {{ NUS = {{ has_war_with = SYR }} }} }} NUS = {{ set_country_flag = {{ flag = mdr_ult_hit days = 60 value = 1 }} declare_war_on = {{ target = SYR type = civil_war }} }} }}
    NUS = {{ add_timed_idea = {{ idea = mdr_aft_hts_offensive days = 60 }} }}
    SYR = {{ add_timed_idea = {{ idea = mdr_aft_syr_hollow days = 60 }} }}
    {ok('ass1')}
}}
# Syria keeps its tag with the new government and takes in Idlib and the north. If a player runs Tahrir al-Sham, it is the other way round.
mdr_aft_syr_falls = {{
    set_global_flag = GLOBAL_syrian_civil_war_started
    SYR = {{ if = {{ limit = {{ is_in_faction = yes }} leave_faction = yes }} if = {{ limit = {{ has_idea = faction_resistance_axis_member }} remove_ideas = faction_resistance_axis_member }} }}
    if = {{ limit = {{ NUS = {{ is_ai = no }} SYR = {{ is_ai = yes }} }}
        if = {{ limit = {{ country_exists = FSA FSA = {{ is_ai = yes }} NOT = {{ TUR = {{ is_ai = no }} }} }} NUS = {{ annex_country = {{ target = FSA transfer_troops = yes }} }} }}
        NUS = {{ annex_country = {{ target = SYR transfer_troops = no }} }}
    }}
    else = {{
        SYR = {{
            if = {{ limit = {{ has_idea = mdr_aft_syr_hollow }} remove_ideas = mdr_aft_syr_hollow }}
            {govern(12)} {leader('Ahmed al-Sharaa', 'gfx/leaders/NUS/Abu_Mohammad_Al-Julani.dds', 'Neutral_Muslim_Brotherhood', 'neutrality_Neutral_Muslim_Brotherhood')} {pop(12, 0.37)}
            add_stability = 0.09
            if = {{ limit = {{ country_exists = FSA FSA = {{ is_ai = yes }} NOT = {{ TUR = {{ is_ai = no }} }} }} annex_country = {{ target = FSA transfer_troops = yes }} }}
            if = {{ limit = {{ country_exists = NUS }} annex_country = {{ target = NUS transfer_troops = yes }} }}
            {''.join(f"if = {{ limit = {{ country_exists = {x} }} {both('SYR', x, 'gratitude')} }} " for x in 'TUR QAT SAU'.split())}
            if = {{ limit = {{ country_exists = TUR }} {influence('TUR', 'SYR', 13.7)} }}
            if = {{ limit = {{ country_exists = PER }} remove_opinion_modifier = {{ target = PER modifier = resistance_axis }} PER = {{ remove_opinion_modifier = {{ target = SYR modifier = resistance_axis }} }} {both('SYR', 'PER', 'no_diplomatic_ties')} {influence('PER', 'SYR', -23)} }}
        }}
    }}
    {ok('ass2')}
}}"""
m.ev(90, ("Disuasión de la Agresión", "Deterrence of Aggression"), ("Rusia sacó aviones para Ucrania. Hezbolá firmó hoy una tregua con Israel y está de duelo. En Alepo, los soldados de Assad cobran con un mes de atraso. La orden es avanzar unos kilómetros; nadie habla de Damasco.", "Russia has moved aircraft away for Ukraine. Hezbollah signed a truce with Israel today and is in mourning. In Aleppo, Assad's soldiers are paid a month late. The order is to advance a few kilometres; nobody mentions Damascus."),
     [O(("Avanzar sobre Alepo.", "Advance on Aleppo."), "mdr_aft_syr_offensive = yes", YES), O(("Idlib alcanza.", "Idlib is enough."), f"add_political_power = 50 {no('ass1')}", NO)], "GFX_news_fsa_and_al_nusra")
syr = ex("SYR", "NUS") + [("gobierna Assad", 'SYR = { has_country_leader = { name = "Bashar al-Assad" ruling_only = yes } }'), ("SYR no es súbdito", "SYR = { is_subject = no }")]
step("ass1", "2024.11.27", "Siria: ofensiva sobre Alepo", syr, fire("NUS", 90), "SYR = { has_war_with = NUS }", "NUS", "evento y espíritus propios")
m.ev(91, ("El camino a Damasco", "The Road to Damascus"), ("Alepo cayó en tres días, después Hama, después Homs. Los soldados dejan el uniforme en la ruta. Faltan cincuenta kilómetros.", "Aleppo fell in three days, then Hama, then Homs. Soldiers are leaving their uniforms by the road. Fifty kilometres to go."),
     [O(("Entrar en Damasco.", "Enter Damascus."), hid(fire("SYR", 92, 2)), YES), O(("Parar en Homs y negociar.", "Stop at Homs and negotiate."), f"add_political_power = 80 {no('ass2')}", NO)], "GFX_news_fsa_and_al_nusra")
m.ev(92, ("Un avión en la pista", "A Plane on the Runway"), ("Los rusos ofrecen un asiento a Moscú, esta noche. El primer ministro no contesta. En Sednaya la gente ya está rompiendo las puertas de las celdas.", "The Russians are offering a seat to Moscow, tonight. The prime minister is not answering. At Sednaya people are already breaking down the cell doors."),
     [O(("Subir al avión.", "Board the plane."), "mdr_aft_syr_falls = yes", YES, tt=("Cae la dinastía Assad. Siria sigue, con otro gobierno.", "The Assad dynasty falls. Syria goes on, under another government.")),
      O(("Damasco no se rinde.", "Damascus does not surrender."), f"add_war_support = 0.11 add_stability = -0.13 {no('ass2')}", NO)], "GFX_Assad_parade")
step("ass2", "2024.12.8", "Caída de Assad", syr + [("empezó la ofensiva", has("ass1")), war("SYR", "NUS")], fire("NUS", 91) + " " + news(add_news(("Se fue", "He Is Gone"), ("Once días de ofensiva terminaron con cincuenta y tres años de los Assad. En Damasco la gente se lleva sillas del palacio y busca a sus hijos en los sótanos de Sednaya.", "An eleven-day offensive ended fifty-three years of the Assads. In Damascus people carry chairs out of the palace and look for their children in the basements of Sednaya."), "GFX_news_Syria_civil_war_victory"), 30),
     "OR = { AND = { country_exists = SYR SYR = { check_variable = { ruling_party = 12 } } NOT = { country_exists = NUS } } NOT = { country_exists = SYR } }", "NUS y SYR", "evento propio; la limpieza de núcleos y la noticia final son de MD (`civil_war_cleanup_syria`). El nordeste kurdo sigue aparte")
step("syr_s", "2025.6.30", "Se levantan las sanciones a Siria", ex("SYR") + [("cayó Assad", has("ass2")), ("sigue el gobierno nuevo", "SYR = { check_variable = { ruling_party = 12 } }")], f"SYR = {{ if = {{ limit = {{ has_idea = international_sanctions }} remove_ideas = international_sanctions }} }} {ok('syr_s')}", "SYR = { NOT = { has_idea = international_sanctions } }", "automático", "quita `international_sanctions`")

# ================================================================ wars of 2021 to 2026, and what also runs in the 2000 start
exec(compile((ROOT / "herramientas/guerras_2026.py").read_text(encoding="utf-8"), "guerras_2026.py", "exec"))

# ================================================================ world pass
def shift(d, n):
    y, mo, da = map(int, d.split("."))
    x = dt.date(y, mo, da) + dt.timedelta(n)
    return f"{x.year}.{x.month}.{x.day}"


STEPS.sort(key=lambda s: tuple(map(int, s["date"].split("."))))
# A headline only comes out if the thing really happened (a player may have chosen otherwise).
for s in STEPS:
    for n in re.findall(r"id = mdr_aft\.(1\d\d) ", s["eff"]):
        k = next(j for j, e in enumerate(m.events) if re.search(rf"\bid = mdr_aft\.{n}\n", e))
        m.events[k] = m.events[k].replace("is_triggered_only = yes", f"is_triggered_only = yes\n\ttrigger = {{ {has(s['i'])} }}", 1)
asc = lambda s: s.translate(str.maketrans("áéíóúüñÁÉÍÓÚÑ¿«»", "aeiouunAEIOUN?''")).replace("°", "").encode("ascii", "ignore").decode()
LOG = 'log = "[GetDateText]: MDR 2020 SUC '
days = ""
for s in STEPS:
    i = s["i"]
    c = " ".join(t for _, t in s["conds"])
    why = "".join(f'if = {{ limit = {{ NOT = {{ AND = {{ {t} }} }} }} {LOG}SALTEADO: {i}, no se cumple: {asc(n)}" }} ' for n, t in s["conds"])
    days += f"""
# {s['date']} {asc(s['title'])}
if = {{ limit = {{ NOT = {{ has_global_flag = mdr_aft_s_{i} }} date > {s['date']} {'NOT = { mdr_start_2020 = yes }' if i in ONLY_2000 else '' if i in BOTH else 'mdr_start_2020 = yes'} }}
    set_global_flag = mdr_aft_s_{i}
    if = {{ limit = {{ {c} }} {s['eff']} }}
    else = {{ set_global_flag = mdr_aft_x_{i} {"AZE = { clr_country_flag = karabakh_regulated_flag }" if i == "kar" else ""} if = {{ limit = {{ mdr_diag_on = yes }} {why} }} }}
}}
if = {{ limit = {{ has_global_flag = mdr_aft_s_{i} NOT = {{ has_global_flag = mdr_aft_c_{i} }} date > {shift(s['date'], 20)} }}
    set_global_flag = mdr_aft_c_{i}
    if = {{ limit = {{ mdr_diag_on = yes NOT = {{ has_global_flag = mdr_aft_x_{i} }} }}
        if = {{ limit = {{ has_global_flag = mdr_aft_ok_{i} {s['ver']} }} {LOG}OK: {i}, {asc(s['title'])}" }}
        {f'else_if = {{ limit = {{ has_global_flag = mdr_aft_no_{i} }} {LOG}ELEGIDO: {i}, se tomo otro camino" }}' if i in NOS else ''}
        else = {{ add_to_variable = {{ global.mdr_aft_bad = 1 }} {LOG}FALLA: {i}, {asc(s['title'])}, no quedo como debia" }}
    }}
}}
"""
last = shift(STEPS[-1]["date"], 21)
effects += f"""
# World, once a day (from on_daily_USA), with the historical rule; ends for good after the last event. The 2000 start gets here in August 2020.
mdr_2020_after_daily = {{
    {days}
    if = {{ limit = {{ date > {last} }} set_global_flag = mdr_aft_end mdr_2020_after_fin = yes }}
}}
# Diagnostic: running total, at the start of each year and at the end.
mdr_2020_after_fin = {{
    if = {{ limit = {{ mdr_diag_on = yes }} {LOG}FIN: [?global.mdr_aft_bad] fallas" }}
}}
# Until its date, Millennium Dawn's own Karabakh offensive waits (historical rule only).
mdr_2020_after_start = {{
    set_variable = {{ global.mdr_aft_bad = 0 }}
    if = {{ limit = {{ mdr_start_2020 = yes {HIST} }} {start_rails} }}
    # The focus of 2014 that gives Ukraine this template is already done, and the army of 2020 is loaded after it: Millennium Dawn's four decisions need it.
    if = {{ limit = {{ mdr_start_2020 = yes country_exists = UKR UKR = {{ NOT = {{ has_template = "Natsionalna Hvardiya" }} }} }}
        UKR = {{ division_template = {{ name = "Natsionalna Hvardiya"
            regiments = {{ Militia_Bat = {{ x = 0 y = 0 }} Militia_Bat = {{ x = 0 y = 1 }} Militia_Bat = {{ x = 0 y = 2 }} Militia_Bat = {{ x = 0 y = 3 }} }}
            support = {{ L_Engi_Comp = {{ x = 0 y = 0 }} L_Recce_Comp = {{ x = 0 y = 1 }} }} }} }} }}
    if = {{ limit = {{ {HIST} }}
        if = {{ limit = {{ country_exists = AZE }} AZE = {{ set_country_flag = karabakh_regulated_flag }} }}
        if = {{ limit = {{ country_exists = ARM }} ARM = {{ set_country_flag = karabakh_regulated_flag }} }}
    }}
}}"""
m.write("common/scripted_effects/mdr_2020_after.txt", effects, "# Events after 17 August 2020. Flags per event: mdr_aft_s_ date reached, _x_ skipped, _ok_ happened, _no_ another path, _c_ checked.\n")

# ================================================================ triggers, decisions
C = lambda *k: " ".join(k)
m.write("common/scripted_triggers/mdr_2020_after.txt", f"""
mdr_aft_can_invade_ukr = {{ {' '.join(t for _, t in base)} {nowar('SOV', 'UKR')[1]} }}
mdr_aft_can_annex_ukr = {{ {' '.join(t for _, t in annex)} }}
mdr_aft_can_leave_afg = {{ {' '.join(t for _, t in ex('USA', 'AFG', 'TAL'))} TAL = {{ has_war_with = AFG }} NOT = {{ {has('usa')} }} }}
mdr_aft_can_take_kabul = {{ {' '.join(t for _, t in kab)} }}
mdr_aft_can_attack_assad = {{ {' '.join(t for _, t in syr)} }}
mdr_aft_dynamic = {{ mdr_start_2020 = yes {DYN} }}
""" + MAYHOLD)
DEC = [
    # id, tag, days, cost, visible, available, effect, ai, es/en, desc
    ("mdr_aft_dec_ukr", "SOV", 100, f"mdr_start_2020 = yes date > 2021.10.1 NOT = {{ {has('ukr2')} }}", "mdr_aft_can_invade_ukr = yes", f"set_global_flag = mdr_aft_ok_ukr1 country_event = {{ id = mdr_aft.81 hours = 2 }}",
     "base = 0 modifier = { add = 1 mdr_aft_dynamic = yes strength_ratio = { tag = UKR ratio > 1.7 } has_war_support > 0.4 NOT = { has_opinion = { target = UKR value > 0 } } }",
     ("Operación en Ucrania", "Operation in Ukraine"), ("Reconocer a Donetsk y Lugansk y decidir si se invade Ucrania.", "Recognise Donetsk and Luhansk and decide whether to invade Ukraine.")),
    ("mdr_aft_dec_neu", "UKR", 130, "has_idea = mdr_aft_ukr_neutral", "has_country_flag = { flag = mdr_aft_ukr_signed days > 365 } is_subject = no", "remove_ideas = mdr_aft_ukr_neutral clr_country_flag = mdr_aft_ukr_signed add_war_support = 0.06 if = { limit = { country_exists = SOV } SOV = { mdr_aft_ukr_goal = yes } }",
     "base = 0 modifier = { add = 2 SOV = { OR = { has_civil_war = yes has_capitulated = yes } } } modifier = { add = 2 strength_ratio = { tag = SOV ratio > 1.3 } }",
     ("Romper la neutralidad", "Break Neutrality"), ("Volver a poder entrar en la OTAN. Rusia recibe una justificación de guerra. Se puede desde un año después de firmar.", "Be able to join NATO again. Russia gets a justification for war. Available one year after signing.")),
    ("mdr_aft_dec_ref", "SOV", 60, f"mdr_start_2020 = yes has_war_with = UKR NOT = {{ {has('ukr3')} }}", "mdr_aft_can_annex_ukr = yes OR = { controls_state = 694 controls_state = 1085 controls_state = 1030 controls_state = 1076 }", "country_event = { id = mdr_aft.83 hours = 2 }",
     "base = 0 modifier = { add = 3 mdr_aft_dynamic = yes }", ("Referendos en los territorios ocupados", "Referendums in the Occupied Territories"), ("Incorporar a Rusia lo que se controla.", "Bring what we control into Russia.")),
    ("mdr_aft_dec_usa", "USA", 50, f"mdr_start_2020 = yes date > 2020.12.1 NOT = {{ {has('usa')} }} country_exists = AFG", "mdr_aft_can_leave_afg = yes", "if = { limit = { AFG = { has_idea = mdr_aft_afg_stays } } AFG = { remove_ideas = mdr_aft_afg_stays } } country_event = { id = mdr_aft.70 hours = 2 }",
     "base = 0 modifier = { add = 1 mdr_aft_dynamic = yes date > 2021.4.1 }", ("Dejar Afganistán", "Leave Afghanistan"), ("Cumplir el acuerdo de Doha y retirar los 2.500 soldados que quedan.", "Honour the Doha agreement and withdraw the 2,500 remaining soldiers.")),
    ("mdr_aft_dec_kab", "TAL", 60, "mdr_start_2020 = yes has_war_with = AFG", "mdr_aft_can_take_kabul = yes date > 2021.5.1", "country_event = { id = mdr_aft.71 hours = 2 }",
     "base = 0 modifier = { add = 2 mdr_aft_dynamic = yes }", ("Marchar sobre Kabul", "March on Kabul"), ("Sin aviones extranjeros, las guarniciones se rinden por teléfono.", "Without foreign aircraft, garrisons surrender by phone.")),
    ("mdr_aft_dec_ass", "NUS", 60, "mdr_start_2020 = yes country_exists = SYR", "mdr_aft_can_attack_assad = yes SYR = { OR = { has_stability < 0.37 surrender_progress > 0.31 } } NOT = { has_global_flag = mdr_aft_ok_ass2 }", "mdr_aft_syr_offensive = yes country_event = { id = mdr_aft.91 days = 11 }",
     "base = 0 modifier = { add = 1 mdr_aft_dynamic = yes }", ("Ofensiva final", "Final Offensive"), ("Aprovechar que el régimen está hueco e ir hasta Damasco.", "Take advantage of the hollow regime and go all the way to Damascus.")),
]
m.loc("mdr_2020_after_category", "Después de agosto de 2020", "After August 2020")
m.loc("mdr_2020_after_category_desc", "Lo que la historia hizo en su fecha y todavía se puede decidir. Con la regla de acontecimientos históricos la IA sigue el calendario real y no usa estas decisiones.", "What history did on its date and can still be decided. With the historical events rule the AI follows the real calendar and does not use these decisions.")
dd = "mdr_2020_after_category = { "
for k, tag, cost, vis, av, eff, ai, nm, ds in DEC:
    m.loc(k, *nm); m.loc(k + "_desc", *ds)
    dd += f"""{k} = {{ icon = GFX_decisions_war_campaign_button cost = {cost} days_re_enable = 270 allowed = {{ original_tag = {tag} }} visible = {{ {vis} }} available = {{ {av} }}
        complete_effect = {{ log = "[GetDateText]: [Root.GetName]: Decision {k}" {eff} }} ai_will_do = {{ {ai} }} }} """
m.write("common/decisions/mdr_2020_after_decisions.txt", dd + "}")
m.write("common/decisions/categories/mdr_2020_after_categories.txt", "mdr_2020_after_category = { icon = GFX_decision_category_generic_foreign_policy priority = 131 allowed = { OR = { " + " ".join(f"original_tag = {t}" for t in ("SOV", "USA", "TAL", "NUS", "UKR")) + " } } visible = { OR = { AND = { mdr_start_2020 = yes NOT = { original_tag = UKR } } has_idea = mdr_aft_ukr_neutral } } }")

# ================================================================ AI fronts (historical rule only)
def hold(a, b, until, since="2020.8.1", war_=True):
    return f"""mdr_aft_hold_{a}_{b}{'' if since == '2020.8.1' else '_' + since.replace('.', '_')} = {{ allowed = {{ original_tag = {a} }}
        enable = {{ is_ai = yes has_global_flag = mdr_aft_start {HIST} date > {since} date < {until} has_war_with = {b} NOT = {{ {b} = {{ is_ai = no }} }} }} abort_when_not_enabled = yes
        ai_strategy = {{ type = front_control country_trigger = {{ tag = {b} }} priority = 900 ordertype = front execute_order = no execution_type = careful }} }} """


strat = "".join(hold(a, b, u) + hold(b, a, u) for a, b, u in (("AFG", "TAL", "2021.5.1"),))
strat += SOV_AI
strat += "".join(hold(a, b, u, s) + hold(b, a, u, s) for a, b, u, s in dict.fromkeys(HOLDS))
strat += "".join(f"mdr_aft_noinv_{a}_{b} = {{ allowed = {{ original_tag = {a} }} enable = {{ is_ai = yes has_global_flag = mdr_aft_start has_war_with = {b} has_idea = mdr_aft_limited }} abort_when_not_enabled = yes ai_strategy = {{ type = invade id = {b} value = -700 }} }} " for a, b in dict.fromkeys(p for a, b, _, _ in HOLDS for p in ((a, b), (b, a))))
strat += f"""mdr_aft_tal_push = {{ allowed = {{ original_tag = TAL }} enable = {{ is_ai = yes mdr_start_2020 = yes date > 2021.5.1 {has('usa')} has_war_with = AFG }} abort_when_not_enabled = yes
    ai_strategy = {{ type = front_control country_trigger = {{ tag = AFG }} priority = 900 ordertype = front execute_order = yes execution_type = rush }} }}
mdr_aft_sov_border = {{ allowed = {{ original_tag = SOV }} enable = {{ is_ai = yes has_global_flag = mdr_aft_start {HIST} date > 2021.11.1 date < 2022.3.10 mdr_aft_can_invade_ukr = yes NOT = {{ {no('ukr2').replace('set_global_flag', 'has_global_flag')} }} }} abort_when_not_enabled = yes
    ai_strategy = {{ type = put_unit_buffers ratio = 0.37 order_id = 2201 states = {{ BORDER }} subtract_invasions_from_need = no subtract_fronts_from_need = no }}
    ai_strategy = {{ type = put_unit_buffers ratio = 0.11 order_id = 2202 states = {{ 704 }} subtract_invasions_from_need = no subtract_fronts_from_need = no }}
    ai_strategy = {{ type = prepare_for_war id = UKR value = 180 }} ai_strategy = {{ type = front_unit_request tag = UKR value = 290 }} ai_strategy = {{ type = declare_war id = UKR value = -1000 }} ai_strategy = {{ type = force_build_armies value = 40 }}
    ai_strategy = {{ type = force_concentration_front_factor state = 1076 state = 1030 state = 1085 state = 694 value = 200 }} ai_strategy = {{ type = front_armor_score id = UKR value = 250 }}
    CALM }}
mdr_aft_sov_front = {{ allowed = {{ original_tag = SOV }} enable = {{ is_ai = yes has_global_flag = mdr_aft_start {HIST} has_war_with = UKR UKR = {{ is_ai = yes }} NOT = {{ has_idea = mdr_aft_attrition }} }} abort_when_not_enabled = yes
    ai_strategy = {{ type = front_unit_request tag = UKR value = 190 }} ai_strategy = {{ type = force_concentration_front_factor state = 1076 state = 1030 state = 1085 state = 694 value = 200 }} ai_strategy = {{ type = front_armor_score id = UKR value = 250 }} CALM }}
mdr_aft_ukr_border = {{ allowed = {{ original_tag = UKR }} enable = {{ is_ai = yes mdr_start_2020 = yes {HIST} date > 2022.1.10 date < 2022.6.10 }} abort_when_not_enabled = yes
    ai_strategy = {{ type = put_unit_buffers ratio = 0.27 states = {{ 698 697 695 1087 }} subtract_invasions_from_need = no subtract_fronts_from_need = no }} }}"""

# Real wars with their dates, for the log reader (revisar_2020.py).
(ROOT / "herramientas/guerras_2026.json").write_text(__import__("json").dumps([(f"ini_{a}_{b}", a, b, "2020.8.17", e, []) for a, b, e, _ in START_WARS] + WARS26 + [("kar", "AZE", "NKR", "2020.9.27", "2020.11.10", []), ("kar", "AZE", "ARM", "2020.9.27", "2020.11.10", []), ("gaz2", "ISR", "HAM", "2023.10.7", "2025.10.10", []), ("ukr2", "SOV", "UKR", "2022.2.24", "2027.1.15", [])], indent=0), encoding="utf-8", newline="\n")

# ================================================================ checks against Millennium Dawn
def rd(p): return re.sub(r"#.*", "", open(p, encoding="utf-8-sig", errors="replace").read())


owner, name = {}, {}
for p in sorted(glob.glob(f"{MD}/history/states/*.txt")) + sorted(glob.glob(f"{ROOT}/history/states/*.txt")):
    t = rd(p); q = re.search(r"\bid\s*=\s*(\d+)", t); o = re.findall(r"\bowner\s*=\s*(\w+)", t)
    if q and o: owner[int(q[1])] = o[-1]; name[int(q[1])] = p.replace("\\", "/").split("-", 2)[-1][:-4]
border = [i for i, n in name.items() if owner[i] == "SOV" and re.search(r"Belgorod|Bryansk|Kursk|Voronezh|Rostov|Crimea", n)]
assert len(border) >= 3, border
# The borders with NATO asked for as many divisions as a war front: 80 of 191 were at Pskov, Kaliningrad, Leningrad and Murmansk three weeks before the invasion.
strat = strat.replace("CALM", " ".join(f"ai_strategy = {{ type = front_unit_request tag = {t} value = -71 }}" for t in "EST LAT LIT POL FIN NOR".split()))
strat = strat.replace("BORDER", " ".join(map(str, sorted(border))))
m.write("common/ai_strategy/mdr_2020_after.txt", strat, "# 2020 start: fronts that were frozen stay frozen until their real date (AI against AI), and the build-up before February 2022.\n")

# ================================================================ diplomacy of 17 August 2020
from diplomacia_2020 import ACCESS, ACCESS_OFF, GUARANTEE   # also in the history files, so that the game shows no notice
OP_OFF = [  # both directions
    ("SOV", "UKR", "large_commercial_relations RUS_OIL"), ("PAK", "SOV", "historic_enemies pak_russian_indian_friendship"), ("GER", "PER", "helmut_hofer_injailed"), ("ETH", "ERI", "ERI_Border_Disputes"), ("GRE", "TUR", "earthquake_diplomacy"),
    ("UAE", "ISR", "ISR_Arab_Conflict"), ("ARM", "TUR", "refuse_to_apologize_for_warcrimes"), ("POL", "SOV", "RUS_OIL"), ("SOV", "GEO", "historic_friends"),
]
OP_ON = [  # both directions
    ("SOV", "UKR", "hostile_status"), ("SOV", "GEO", "no_diplomatic_ties"), ("SOV", "POL", "diplomatic_distance"), ("SOV", "EST", "diplomatic_distance"), ("SOV", "LAT", "diplomatic_distance"), ("SOV", "LIT", "diplomatic_distance"),
    ("SOV", "ENG", "usa_fp_major_diplomatic_fallout"), ("SOV", "TUR", "diplomatic_proximity"), ("SOV", "SYR", "military_cooperation"), ("SOV", "HUN", "diplomatic_proximity"), ("SOV", "VEN", "diplomatic_support"), ("SOV", "HOR", "military_cooperation"),
    ("CHI", "RAJ", "border_tensions"), ("CHI", "AST", "diplomatic_distance"), ("CHI", "CAN", "diplomatic_distance"), ("CHI", "SER", "diplomatic_support"), ("CHI", "CBD", "diplomatic_support"), ("CHI", "PER", "diplomatic_proximity"),
    ("USA", "VEN", "no_diplomatic_ties"), ("USA", "SYR", "no_diplomatic_ties"), ("USA", "UKR", "military_aid"), ("USA", "VIE", "diplomatic_proximity"), ("USA", "RAJ", "usa_fp_strategic_partnership"), ("USA", "POL", "usa_fp_strategic_partnership"), ("USA", "KOS", "diplomatic_support"),
    ("SAU", "QAT", "no_diplomatic_ties"), ("UAE", "QAT", "no_diplomatic_ties"), ("BHR", "QAT", "no_diplomatic_ties"), ("EGY", "QAT", "no_diplomatic_ties"), ("SAU", "PER", "no_diplomatic_ties"), ("TUR", "QAT", "military_cooperation"),
    ("TUR", "SYR", "no_diplomatic_ties"), ("TUR", "EGY", "diplomatic_distance"), ("TUR", "ISR", "diplomatic_distance"), ("TUR", "HOR", "diplomatic_distance"), ("TUR", "LBA", "military_cooperation"), ("TUR", "AZE", "military_cooperation"), ("TUR", "SOM", "diplomatic_support"),
    ("EGY", "HOR", "military_cooperation"), ("UAE", "HOR", "military_cooperation"), ("ARM", "AZE", "strategic_rivals"), ("ETH", "ERI", "eased_border_tensions"), ("ETH", "EGY", "border_tensions"), ("RWA", "UGA", "border_tensions"), ("RWA", "BUR", "border_tensions"),
    ("ISR", "GRE", "military_cooperation"), ("ISR", "CYP", "military_cooperation"), ("ISR", "RAJ", "military_cooperation"), ("ISR", "AZE", "military_cooperation"), ("MOR", "ALG", "strategic_rivals"), ("HUN", "UKR", "diplomatic_distance"),
    ("FYR", "GRE", "diplomatic_proximity"), ("PAK", "AFG", "border_tensions"), ("BLR", "UKR", "diplomatic_distance"), ("COL", "VEN", "no_diplomatic_ties"),
]
OP_ON += [(x, "UKR", "diplomatic_support") for x in "CAN ENG LIT EST LAT POL GEO".split()]
ONE_WAY = [(x, "SOV", "annexed_crimea") for x in "USA CAN ENG GER FRA POL SWE EST LAT LIT ROM NRY".split()]
TAIWAN_OLD = "BFA BLZ CHA COS DMI DOM ELS FYR GRA GUA HAI HON MAR MIC MLW NAU NIC PAN PAR PAU SAO SOL STK STL STV SWA TUL"
TAIWAN = "BLZ GUA HAI HON NIC PAR STK STL STV SWA NAU MAR PAU TUL HLS"
TRADE = "USA-CAN USA-MEX USA-AST USA-KOR USA-ISR USA-CHL USA-COL USA-SIN USA-PAN USA-MOR USA-JOR CHI-PAK CHI-CHL CHI-PRU CHI-NZL CHI-AST CHI-KOR CHI-SIN JAP-AST JAP-MEX JAP-RAJ KOR-AST KOR-CHL KOR-VIE SOV-SER SOV-VIE TUR-KOR TUR-GEO TUR-BOS"
# Foreign influence, per cent of the total (the rest is domestic). Estimates; the first one is the one the check looks at.
INFL = """UKR USA14 SOV9 POL8 GER7 ENG5 FRA4 CAN3|BLR SOV41 CHI6 POL4 LIT2 GER2|GEO USA17 SOV9 TUR8 AZE6 GER5 CHI3|MLV SOV17 ROM16 USA7 GER6 FRA3|ARM SOV38 FRA6 PER5 USA4 CHI2|AZE TUR23 SOV14 ISR5 ITA4 PER3
KAZ SOV26 CHI17 USA6 TUR4 HOL3|KYR SOV33 CHI19 KAZ6 TUR4|TAJ SOV31 CHI21 PER4 RAJ2|UZB SOV19 CHI14 TUR5 KAZ4 KOR3|TRK CHI21 SOV8 TUR7 PER4|MON CHI27 SOV16 JAP5 USA4|SER SOV15 GER11 CHI9 HUN4 USA3 TUR2
SYR SOV29 PER27 HEZ6 CHI2|IRQ PER26 USA17 TUR5 SAU3 CHI2|LEB HEZ17 PER12 FRA9 SAU6 USA5|YEM SAU36 UAE13 USA5|HOU PER33|LBA TUR29 ITA8 QAT7 USA3|HOR UAE17 EGY16 SOV14 FRA5 SAU4|AFG USA37 PAK9 RAJ5 PER4 GER3|TAL PAK27 QAT6 PER5 SOV3
PAK CHI29 SAU9 USA8 TUR4 ENG3|SRI CHI23 RAJ14 JAP4 USA3|DJI CHI21 FRA12 USA11 ETH6|VEN CUB17 SOV14 CHI11 PER4|CUB VEN12 CHI6 SOV5 SPR3|LAO CHI28 VIE19 SIA8|CBD CHI35 VIE9 JAP5|BRM CHI24 JAP6 RAJ5 SIN4 SIA3|PHI USA19 CHI10 JAP9
MAL FRA23 ALG4 USA3 CHI2|NGR FRA24 USA7 CHI5 ALG3|BFA FRA22 CDI5 CHI2|CHA FRA26 CHI4 USA3|CAR SOV21 FRA14 RWA6|SUD UAE13 SAU12 EGY11 CHI7 USA4|ETH CHI17 USA8 UAE6|ERI UAE14 CHI9 SAU5 ETH4|SOM TUR14 USA13 ETH10 KEN7 QAT6
ZIM CHI21 SAF14|AGL CHI20 POR8 SOV3|EGY SAU14 USA13 UAE12 SOV5 FRA4 CHI3|QAT USA17 TUR12 PER4|ALB ITA15 USA9 TUR8 GER6|KOS USA24 ALB14 GER10 TUR7|NIC USA6 VEN5 SOV4 CUB3|TAI USA23 JAP10 CHI9|NEP RAJ23 CHI15|BAN RAJ17 CHI13 USA4|MLD RAJ23 CHI8 SAU5"""
infl = {}
for row in INFL.replace("\n", "|").split("|"):
    t, *v = row.split()
    infl[t] = [(x[:3], int(x[3:])) for x in v]
    assert sum(b for _, b in infl[t]) < 71 and infl[t][0][1] == max(b for _, b in infl[t]) and [b for _, b in infl[t]].count(infl[t][0][1]) == 1, t
E = lambda a, b: f"limit = {{ country_exists = {a} country_exists = {b} }}"
acc = "".join(f"if = {{ limit = {{ country_exists = {g} country_exists = {h} NOT = {{ {h} = {{ gives_military_access_to = {g} }} }} }} {h} = {{ give_military_access = {g} }} }} " for g, hs in ACCESS.items() for h in hs.split())
acc += "".join(f"if = {{ limit = {{ country_exists = {g} country_exists = {h} {g} = {{ has_military_access_to = {h} }} }} {g} = {{ diplomatic_relation = {{ country = {h} relation = military_access active = no }} }} }} " for g, h in ACCESS_OFF)
gua = "".join(f"if = {{ limit = {{ country_exists = {a} country_exists = {b} NOT = {{ {a} = {{ has_guaranteed = {b} }} }} }} {a} = {{ give_guarantee = {b} }} }} " for a, bs in GUARANTEE.items() for b in bs.split())
opi = "".join(f"if = {{ {E(a, b)} " + "".join(f"{a} = {{ remove_opinion_modifier = {{ target = {b} modifier = {x} }} }} {b} = {{ remove_opinion_modifier = {{ target = {a} modifier = {x} }} }} " for x in ms.split()) + "} " for a, b, ms in OP_OFF)
opi += "".join(f"if = {{ {E(a, b)} {both(a, b, x)} }} " for a, b, x in OP_ON) + "".join(f"if = {{ {E(a, b)} {op(a, b, x)} }} " for a, b, x in ONE_WAY)
for t in sorted(set(TAIWAN_OLD.split()) - set(TAIWAN.split())):
    opi += f"if = {{ limit = {{ country_exists = {t} }} " + "".join(f"{a} = {{ remove_opinion_modifier = {{ target = {b} modifier = {x} }} }} " for c, x in (("TAI", "recognize_taiwan"), ("CHI", "recognize_taiwan_chi")) for a, b in ((c, t), (t, c))) + "} "
for t in sorted(set(TAIWAN.split()) - set(TAIWAN_OLD.split())):
    opi += f"if = {{ limit = {{ country_exists = {t} }} {both('TAI', t, 'recognize_taiwan')} {both('CHI', t, 'recognize_taiwan_chi')} }} "
tra = "".join(f"if = {{ limit = {{ country_exists = {a} country_exists = {b} NOT = {{ {a} = {{ has_country_flag = trade_agreement{b} }} }} }} "
              f"{a} = {{ set_country_flag = trade_agreement{b} add_to_variable = {{ signed_trade_agreements = 1 }} }} {b} = {{ set_country_flag = trade_agreement{a} add_to_variable = {{ signed_trade_agreements = 1 }} }} "
              f"{both(a, b, 'mutual_trade_agreement')} {both(a, b, 'mutual_trade_opinion')} }} " for a, b in (x.split("-") for x in TRADE.split()))
inf = "".join(f"if = {{ limit = {{ country_exists = {t} }} {t} = {{ init_influence = yes set_variable = {{ domestic_influence_amount = {100 - sum(b for _, b in v)} }} "
              + "".join(f"add_to_array = {{ influence_array = {a}.id }} add_to_array = {{ influence_array_val = {b} }} " for a, b in v) + "recalculate_influence = yes } } " for t, v in infl.items())
BAD = 'add_to_variable = { global.mdr_aft_sec = 1 } ' + LOG + "FALLA: diplomacia, "
def section(title, rows): return f"set_variable = {{ global.mdr_aft_sec = 0 }} {' '.join(rows)} if = {{ limit = {{ check_variable = {{ global.mdr_aft_sec = 0 }} }} {LOG}OK: diplomacia, {title}\" }} add_to_variable = {{ global.mdr_aft_bad = global.mdr_aft_sec }} "
chk = section("accesos militares", [f'if = {{ limit = {{ country_exists = {g} country_exists = {h} NOT = {{ {h} = {{ gives_military_access_to = {g} }} }} }} {BAD}{h} no da acceso a {g}" }}' for g, hs in ACCESS.items() for h in hs.split() if h != "SOO"])      # South Ossetia is a subject: the game gives no access to its overlord
chk += section("garantias", [f'if = {{ limit = {{ country_exists = {b} NOT = {{ {a} = {{ has_guaranteed = {b} }} }} }} {BAD}{a} no garantiza a {b}" }}' for a, bs in GUARANTEE.items() for b in bs.split()] + [f'if = {{ limit = {{ any_country = {{ has_guaranteed = UKR }} }} {BAD}alguien garantiza a Ucrania" }}'])
chk += section("acuerdos comerciales", [f'if = {{ limit = {{ country_exists = {a} country_exists = {b} NOT = {{ {a} = {{ has_country_flag = trade_agreement{b} }} }} }} {BAD}falta el acuerdo {a}-{b}" }}' for a, b in (x.split("-") for x in TRADE.split())])
chk += section("influencia", [f'if = {{ limit = {{ country_exists = {t} {t} = {{ NOT = {{ check_variable = {{ influence_array^0 = {v[0][0]}.id }} }} }} }} {BAD}en {t} no manda {v[0][0]}" }}' for t, v in infl.items()])
m.write("common/scripted_effects/mdr_2020_diplomacy.txt", f"""
mdr_2020_diplomacy = {{
    mdr_2020_diplomacy_access = yes
    mdr_2020_diplomacy_opinions = yes
    mdr_2020_diplomacy_trade = yes
    mdr_2020_diplomacy_influence = yes
}}
# Real bases and missions of 2020, and the ones of 2000 that had closed. Few guarantees, none that can start a chain of wars.
mdr_2020_diplomacy_access = {{ {acc} {gua} }}
mdr_2020_diplomacy_opinions = {{ {opi} }}
# Millennium Dawn's bilateral trade agreement (flag trade_agreementTAG: the game drops the at sign when the tag comes from a scope, as its own scripts write it).
mdr_2020_diplomacy_trade = {{ {tra} }}
# Rewrites the list of influencers (per cent of the total).
mdr_2020_diplomacy_influence = {{ {inf} }}
# Diagnostic rule only, on the second day.
mdr_2020_diplomacy_check = {{ if = {{ limit = {{ mdr_diag_on = yes }} {chk} {LOG}FIN: [?global.mdr_aft_bad] fallas" }} }}
""", "# Diplomacy of 17 August 2020: runs once at the start.\n")

m.write("common/on_actions/mdr_2020_after_on_actions.txt", """on_actions = {
    on_startup = { effect = { random_country = {
        if = { limit = { mdr_start_2020 = yes NOT = { has_global_flag = mdr_aft_start } }
            # Whichever file the game reads first, the map of 2020 is ready before this.
            if = { limit = { NOT = { has_global_flag = mdr_2020_done } } mdr_scenario_2020 = yes }
            set_global_flag = mdr_aft_start
            mdr_2020_diplomacy = yes
            mdr_2020_after_start = yes
        }
    } } }
    # Only when a state changes hands, and only in a war of the calendar between two AIs: it goes back, so that the war lasts until its date.
    on_state_control_changed = { effect = { if = { limit = { is_ai = yes has_country_flag = mdr_aft_scripted } mdr_aft_rail_taken = yes } } }
    on_daily_USA = { effect = {
        # A game that began in 2000 joins the calendar of wars in August 2020.
        if = { limit = { NOT = { mdr_start_2020 = yes } NOT = { has_global_flag = mdr_aft_start } date > 2020.8.17 """ + HIST + """ } set_global_flag = mdr_aft_start mdr_2020_after_start = yes }
        if = { limit = { NOT = { mdr_start_2020 = yes } NOT = { has_global_flag = mdr_aft_ham } date > 2007.6.14 """ + HIST + """ } set_global_flag = mdr_aft_ham mdr_aft_ham07 = yes }
        if = { limit = { has_global_flag = mdr_aft_start NOT = { has_global_flag = mdr_aft_end } }
            if = { limit = { mdr_start_2020 = yes NOT = { has_global_flag = mdr_aft_dip_c } date > 2020.8.18 } set_global_flag = mdr_aft_dip_c mdr_2020_diplomacy_check = yes }
            if = { limit = { NOT = { has_global_flag = mdr_aft_rail_fix } } set_global_flag = mdr_aft_rail_fix mdr_aft_rail_rename = yes }
            if = { limit = { """ + HIST + """ } mdr_2020_after_daily = yes }
            if = { limit = { mdr_diag_on = yes NOT = { has_global_flag = mdr_aft_year } date > 2021.1.25 } set_global_flag = { flag = mdr_aft_year days = 364 value = 1 } mdr_2020_after_fin = yes }
        }
    } }
}""")
m.write_ideas("mdr_2020_after_ideas")
m.write_events("mdr_2020_after_events")
m.write_loc("mdr_2020_after")

# ---------------- everything named has to exist
bad = []
m.check_sprites(["GFX_decisions_war_campaign_button", "GFX_decision_category_generic_foreign_policy"])
tags = {x for p in glob.glob(f"{MD}/common/country_tags/*.txt") for x in re.findall(r"(?m)^\s*(\w{3})\s*=", rd(p))}
alltxt = "".join(rd(ROOT / p) for p in ("common/scripted_effects/mdr_2020_after.txt", "common/scripted_effects/mdr_2020_diplomacy.txt", "events/mdr_2020_after_events.txt", "common/decisions/mdr_2020_after_decisions.txt", "common/scripted_triggers/mdr_2020_after.txt"))
bad += [f"etiqueta {t}" for t in sorted(set(re.findall(r"(?<![\w.\"])([A-Z]{3})(?= =| \}|\.id)", alltxt)) - tags - {"AND", "NOT"})]
bad += [f"estado {s}" for s in {int(x) for x in re.findall(r"(?m)^\s*(\d{2,4}) = \{", alltxt)} if s not in owner]
opm = {x for b in (MD, ROOT) for p in glob.glob(f"{b}/common/opinion_modifiers/*.txt") for x in re.findall(r"(?m)^\s*(\w+)\s*=\s*\{", rd(p))}
bad += [f"opinion {x}" for x in sorted(set(re.findall(r"target = \S+ modifier = (\w+)", alltxt)) - opm)]
idm = {x for b in (MD, ROOT) for p in glob.glob(f"{b}/common/ideas/*.txt") for x in re.findall(r"(?m)^\s*(\w+)\s*=\s*\{", rd(p))}
bad += [f"idea {x}" for x in sorted(set(re.findall(r"(?:has_idea|add_ideas|remove_ideas|idea) = (\w+)", alltxt)) - idm)]
evs = {x for b in (MD, ROOT) for p in glob.glob(f"{b}/events/*.txt") for x in re.findall(r"\bid\s*=\s*([\w]+\.\d+)", rd(p))}
bad += [f"evento {x}" for x in sorted(set(re.findall(r"id = (\w+\.\d+)", alltxt)) - evs)]
for tag, pic in {(c[1], c[5]) for c in COUPS} | {("SUD", "Abdel_Fattah_al_Burhan.dds"), ("BRM", "Min_Aung_Hlaing.dds"), ("AFG", "Ahmad_Massoud.dds"), ("NUS", "Abu_Mohammad_Al-Julani.dds")}:
    if not (MD / (pic if "/" in pic else f"gfx/leaders/{tag}/{pic}")).exists(): bad.append(f"retrato {pic}")
if bad: raise SystemExit("ERROR\n  " + "\n  ".join(bad))

# ---------------- table for the notes
rows = "| Fecha | Suceso | Decide | Qué usa | Condiciones |\n|---|---|---|---|---|\n" + "".join(
    f"| {'/'.join(reversed(s['date'].split('.')))} | {s['title']} (`{s['i']}`) | {s['who']} | {s['uses']} | {'; '.join(n for n, _ in s['conds'])} |\n" for s in STEPS)
p = ROOT / "herramientas/notas_2020_sucesos.md"
if p.exists():
    t = p.read_text(encoding="utf-8")
    p.write_text(re.sub(r"(<!-- tabla -->\n).*?(<!-- fin tabla -->)", lambda k: k[1] + rows + k[2], t, flags=re.S), encoding="utf-8", newline="\n")
print(f"{len(STEPS)} sucesos, {len(m.events)} eventos, {len(infl)} paises con influencia, {sum(len(v.split()) for v in ACCESS.values())} accesos; frontera rusa {sorted(border)}")
