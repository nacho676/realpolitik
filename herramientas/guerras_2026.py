"""Guerras y campañas de 2021 a 2026 que faltaban. No corre sola: la ejecuta make_2020_after.py, en su mismo espacio (usa step, m.ev, hold...).

Dos clases:
- war_step: guerra de verdad en el mapa. La declara el agresor real, los dos bandos llevan el espiritu "Guerra limitada" (casi no se avanza, porque en
  la realidad las fronteras no cambiaron), sus frentes quedan quietos entre IA, y en la fecha real hay paz blanca y tregua.
- sin guerra del motor: golpes de un dia, bombardeos y cambios de gobierno, con danos, muertos, opiniones y noticia.
BOTH: sucesos que tambien corren en la partida que empieza en 2000 (desde agosto de 2020, si el mundo sigue pareciendose). ONLY_2000: solo en esa.
"""
LATIN_F, PERSIAN = "gfx/leaders/generic_politicians/latin_female_003.dds", "gfx/leaders/PER/MDR_Mojtaba_Khamenei.dds"
BOTH = set("ukr_l ukr_k ukr_h ukr_a ukr_d ukr_p kar kar_t kar2 eth1 eth2 eth3 gaz1 gaz2 gaz3 ukr_dr ukr_w ukr_dem ukr1 ukr2 ukr_b ukr3 sud sud2 psa".split())
ONLY_2000 = set()
HOLDS, WARS26 = [], []

m.idea("mdr_aft_limited", "generic_war_economy", {"army_attack_factor": -0.71, "army_speed_factor": -0.37, "army_core_defence_factor": 0.43, "surrender_limit": 0.41, "war_support_factor": 0.04},
       "Guerra limitada", "Limited War", "Aviones, misiles y drones. Nadie quiere cruzar la frontera con tanques, y todos saben que alguien va a llamar para pedir un alto el fuego.",
       "Aircraft, missiles and drones. Nobody wants to cross the border with tanks, and everyone knows that somebody will call to ask for a ceasefire.")
m.idea("mdr_aft_goma", "resistance", {"stability_factor": -0.11, "army_org_factor": -0.13, "production_speed_buildings_factor": -0.07, "local_resources_factor": -0.09},
       "Goma en manos del M23", "Goma in M23 Hands", "Los rebeldes, con soldados ruandeses detrás, cobran impuestos en Goma y Bukavu. El coltán sale por la frontera de siempre.",
       "The rebels, with Rwandan soldiers behind them, collect taxes in Goma and Bukavu. The coltan leaves over the usual border.")
m.idea("mdr_aft_hou_strikes", "resistance", {"stability_factor": -0.05, "production_speed_buildings_factor": -0.14, "army_org_factor": -0.05},
       "Bajo los bombardeos", "Under the Bombs", "Radares, depósitos y puertos arden cada pocas noches. Los misiles siguen saliendo.", "Radars, depots and ports burn every few nights. The missiles keep flying.")


def dmg(state, infra=0.7, ind=0.0, dead=0):
    return (f"{state} = {{ " + (f"add_manpower = -{dead} " if dead else "") + (f"damage_building = {{ type = infrastructure damage = {infra} }} " if infra else "")
            + (f"damage_building = {{ type = industrial_complex damage = {ind} }} " if ind else "") + "} ")


def ai2(*t): return " ".join(f"{x} = {{ is_ai = yes }}" for x in t)


# A flag with the tag written by hand is mdr_aft_railUKR, without the at sign: the game turns mdr_aft_rail@ROOT into that name, and mdr_aft_rail@UKR never matches it.
def rail(a, b, days, idea="mdr_aft_limited", idea_days=None, both=True):
    """AI against AI, the war cannot be decided before its date: the AI is ordered not to advance, and if it does its push
    breaks and the other side counterattacks (mdr_aft_rail_taken), neither side asks for peace by itself, and both carry an idea that holds the front."""
    tid = f"add_timed_idea = {{ idea = {idea} days = {idea_days or days} }}" if idea else ""
    f = lambda x, y, i: f"{x} = {{ set_country_flag = {{ flag = mdr_aft_rail{y} days = {days} value = 1 }} set_country_flag = {{ flag = mdr_aft_scripted days = {days} value = 1 }} " + (f"if = {{ limit = {{ NOT = {{ has_idea = {idea} }} }} {tid} }} " if i else "") + "} "
    return f"if = {{ limit = {{ country_exists = {a} country_exists = {b} {ai2(a, b)} }} {f(a, b, tid)}{f(b, a, tid and both)} }} "


def begin(a, b, days, wargoal="puppet_wargoal_focus", allies=()):
    """a attacks b. Guarantees of the AI over b are withdrawn first, so that nobody else is dragged in."""
    s = (f"every_country = {{ limit = {{ is_ai = yes has_guaranteed = {b} }} diplomatic_relation = {{ country = {b} relation = guarantee active = no }} }} "
         f"{a} = {{ set_country_flag = {{ flag = mdr_ult_hit days = 60 value = 1 }} declare_war_on = {{ target = {b} type = {wargoal} }} }} " + rail(a, b, days))
    for x in allies:
        s += (f"if = {{ limit = {{ country_exists = {x} {x} = {{ NOT = {{ has_war_with = {b} }} }} }} {x} = {{ set_country_flag = {{ flag = mdr_ult_hit days = 60 value = 1 }} "
              f"add_to_war = {{ targeted_alliance = {a} enemy = {b} }} }} }} " + rail(x, b, days))
    return s


def peace(b, truce):
    """Everybody at war with b stops, and nobody keeps the limited war spirit."""
    return (f"every_country = {{ limit = {{ has_war_with = {b} }} white_peace = {b} set_truce = {{ target = {b} days = {truce} }} if = {{ limit = {{ has_idea = mdr_aft_limited }} remove_ideas = mdr_aft_limited }} }} "
            f"{b} = {{ if = {{ limit = {{ has_idea = mdr_aft_limited }} remove_ideas = mdr_aft_limited }} }} ")


def war_step(i, date, end, title, a, b, n, who, t, d, yes, nay, pic, start, stop, conds=(), allies=(), truce=300, headline=None, endnews=None):
    """Event n to `who` on `date`; the war ends by itself on `end`."""
    days = (dt.date(*map(int, end.split("."))) - dt.date(*map(int, date.split(".")))).days + 4
    global effects
    effects += f"\n# {title}\nmdr_aft_{i}_on = {{ {begin(a, b, days, allies=allies)} {start} {ok(i)} }}\nmdr_aft_{i}_off = {{ {peace(b, truce)} {stop} {ok(i + '_t')} }}"
    m.ev(n + 30, ("Piden un alto el fuego", "They Ask for a Ceasefire"), ("Los mediadores tienen un texto listo. Cada uno se queda con su territorio y las armas callan por un tiempo. El Estado Mayor quiere saber si seguimos.",
         "The mediators have a text ready. Each side keeps its territory and the guns fall silent for a while. The General Staff wants to know whether we go on."),
         [O(("Aceptar el alto el fuego.", "Accept the ceasefire."), f"mdr_aft_{i}_off = yes", YES), O(("La guerra sigue.", "The war goes on."), f"add_war_support = 0.03 {no(i + '_t')}", NO)], "GFX_peace_plan_signing")
    m.ev(n, t, d, [O(yes, f"mdr_aft_{i}_on = yes", YES), O(nay, f"add_political_power = 40 add_stability = -0.02 {no(i)}", NO)], pic)
    c = ex(a, b) + [nowar(a, b), quiet(a), quiet(b), (f"{a} y {b} independientes", f"{a} = {{ is_subject = no }} {b} = {{ is_subject = no }}")] + list(conds)
    step(i, date, title, c, fire(who, n) + (" " + news(add_news(*headline), 14) if headline else ""), f"{a} = {{ has_war_with = {b} }}" if days > 26 else "always = yes", who, "guerra del motor, limitada y con fin en su fecha")
    step(i + "_t", end, title + ": alto el fuego", [("empezó la guerra", has(i))], f"if = {{ limit = {{ {ai2(a, b, *allies)} }} mdr_aft_{i}_off = yes }} " + "".join(f"else_if = {{ limit = {{ {x} = {{ is_ai = no }} }} {fire(x, n + 30)} }} " for x in (a, b, *allies)) + (" " + news(add_news(*endnews), 8) if endnews else ""), f"NOT = {{ {a} = {{ has_war_with = {b} }} }}", "automático", "paz blanca y tregua")
    BOTH.update({i, i + "_t"}); HOLDS.append((a, b, end, date)); HOLDS.extend((x, b, end, date) for x in allies); WARS26.append((i, a, b, date, end, list(allies)))


def plain_step(i, date, title, conds, eff, ver, who, headline=None, both=True, uses="sin guerra del motor: daños, muertos, opiniones y noticia"):
    step(i, date, title, conds, eff + (" " + news(add_news(*headline), 10) if headline else ""), ver, who, uses)
    if both: BOTH.add(i)


def auto(i, body):
    global effects
    effects += f"\nmdr_aft_{i}_go = {{ {body} {ok(i)} }}"
    return f"mdr_aft_{i}_go = yes"


# ---------------------------------------------------------------- Yemen: the war of 2015 stops
plain_step("yem", "2022.4.2", "Yemen: la tregua", ex("YEM", "HOU") + [war("YEM", "HOU")],
    auto("yem", "if = { limit = { country_exists = HOU } " + peace("HOU", 1500) + " HOU = { add_stability = 0.05 } } YEM = { add_stability = 0.05 }"), "NOT = { YEM = { has_war_with = HOU } }", "automático",
    (("La tregua de Ramadán", "The Ramadan Truce"), ("Después de siete años y de unos 377.000 muertos, las partes aceptan parar dos meses. Vuelve a salir un avión comercial de Saná. La tregua vence en octubre y nadie la renueva, pero nadie vuelve a la guerra de antes.",
     "After seven years and some 377,000 deaths, the parties agree to stop for two months. A commercial flight leaves Sanaa again. The truce expires in October and nobody renews it, but nobody goes back to the old war."), "GFX_yemen_civilwar"), both=False, uses="paz blanca y tregua")

# ---------------------------------------------------------------- Caucasus and Central Asia: two days of shells in September 2022 (allies of the same pact: no engine war)
plain_step("arm2", "2022.9.13", "Azerbaiyán bombardea Armenia", ex("AZE", "ARM") + [nowar("AZE", "ARM")],
    auto("arm2", dmg(1035, .7, 0, 131) + dmg(1034, .6, 0, 76) + "AZE = { add_manpower = -80 } ARM = { add_stability = -0.03 " + influence("SOV", "ARM", -5.3) + " } " + op("ARM", "AZE", "border_tensions") + op("ARM", "SOV", "betrayed_our_cause")), "always = yes", "automático",
    (("Jermuk", "Jermuk"), ("Pasada la medianoche, la artillería azerí golpea por primera vez ciudades de la propia Armenia. Ereván invoca el tratado con Moscú y recibe una misión de observadores. En dos días mueren casi trescientos soldados.",
     "After midnight, Azerbaijani artillery hits towns inside Armenia itself for the first time. Yerevan invokes its treaty with Moscow and receives an observer mission. Almost three hundred soldiers die in two days."), "GFX_armenian_artillery"))
plain_step("kyt", "2022.9.16", "Kirguistán y Tayikistán: Batken", ex("KYR", "TAJ") + [nowar("KYR", "TAJ")],
    auto("kyt", dmg(1170, 1.1, .3, 63) + dmg(723, .5, 0, 74) + "KYR = { add_stability = -0.02 add_war_support = 0.05 } TAJ = { add_war_support = 0.03 } " + both("KYR", "TAJ", "border_tensions")), "always = yes", "automático",
    (("La frontera de Batken", "The Batken Border"), ("Tanques y drones por un camino, un canal y unas casas que ningún mapa soviético dejó claras. Más de cien muertos y 136.000 evacuados entre dos aliados de Moscú, el mismo día en que sus presidentes se sacan una foto en Samarcanda.",
     "Tanks and drones over a road, a canal and some houses that no Soviet map ever made clear. More than a hundred dead and 136,000 evacuated between two allies of Moscow, on the same day their presidents pose for a photograph in Samarkand."), "GFX_kyrgyz_soldiers"))

# ---------------------------------------------------------------- 2024: the Red Sea and Iran's first shots
plain_step("irp", "2024.1.16", "Irán y Pakistán se bombardean", ex("PER", "PAK") + [nowar("PER", "PAK")],
    auto("irp", dmg(416, .3, 0, 2) + dmg(401, .3, 0, 9) + both("PER", "PAK", "border_tensions")), "always = yes", "automático",
    (("Dos días en Baluchistán", "Two Days in Balochistan"), ("Irán lanza misiles contra un grupo armado dentro de Pakistán. Cuarenta y ocho horas después Pakistán hace lo mismo dentro de Irán. A la semana, los dos embajadores están de vuelta en su puesto.",
     "Iran fires missiles at an armed group inside Pakistan. Forty-eight hours later Pakistan does the same inside Iran. Within a week both ambassadors are back at their posts."), "GFX_missiles_on_road"))
plain_step("hst1", "2024.1.12", "Bombardeos sobre los hutíes", ex("USA", "HOU") + [nowar("USA", "HOU")],
    auto("hst1", dmg(195, .7, .3, 40) + "HOU = { add_timed_idea = { idea = mdr_aft_hou_strikes days = 370 } add_war_support = 0.07 } " + op("HOU", "USA", "hostile_status")), "always = yes", "automático",
    (("Guardián de la Prosperidad", "Prosperity Guardian"), ("Desde noviembre los hutíes disparan contra los barcos que pasan por el mar Rojo. Aviones estadounidenses y británicos golpean sesenta blancos en Yemen. Al día siguiente sale otro misil.",
     "Since November the Houthis have been firing at ships crossing the Red Sea. American and British aircraft hit sixty targets in Yemen. The next day another missile is launched."), "GFX_american_intervention_yemen"), both=False)
plain_step("irn1", "2024.4.13", "Irán dispara contra Israel", ex("PER", "ISR") + [nowar("PER", "ISR"), ("hay guerra en Gaza", "OR = { " + has("gaz2") + " " + has("gaz3") + " }")],
    auto("irn1", dmg(206, .2, 0, 1) + both("PER", "ISR", "hostile_status") + "PER = { add_war_support = 0.04 } ISR = { add_war_support = 0.05 }"), "always = yes", "automático",
    (("Trescientos drones y misiles", "Three Hundred Drones and Missiles"), ("Israel mató a siete oficiales iraníes en Damasco. Irán responde por primera vez desde su propio territorio. Casi todo cae antes de llegar, derribado también por jordanos, británicos y estadounidenses. En octubre lo vuelve a hacer con doscientos misiles.",
     "Israel killed seven Iranian officers in Damascus. Iran answers for the first time from its own soil. Almost everything is shot down before it arrives, also by Jordanians, Britons and Americans. In October it does it again with two hundred missiles."), "GFX_news_missilesOnRoad"))

# ---------------------------------------------------------------- Lebanon 2024 and 2026
OUT = "if = { limit = { country_exists = HEZ HEZ = { is_in_faction = yes is_faction_leader = no } } HEZ = { leave_faction = yes } } "
QASSEM = "HEZ = { if = { limit = { is_ai = yes } " + leader("Naim Qassem", "gfx/leaders/generic_politicians/middleeast_007.dds", "Vilayat_e_Faqih", "emerging_Vilayat_e_Faqih cleric") + " } } "
HEZC = [("Hezbolá tiene el sur", "HEZ = { owns_state = 201 }")]
effects += f"\n# Hezbollah fights outside the Axis: otherwise Iran and Syria would be called into the war.\nmdr_aft_hez_out = {{ {OUT} }}"
war_step("heb1", "2024.10.1", "2024.11.27", "Líbano: Flechas del Norte", "ISR", "HEZ", 200, "ISR",
    ("Flechas del Norte", "Northern Arrows"), ("Primero estallaron miles de buscapersonas en los bolsillos. Después, ochenta bombas sobre un sótano de Beirut mataron a Nasralá. Sesenta mil israelíes del norte siguen sin poder volver a su casa. Las divisiones están listas para cruzar.",
     "First, thousands of pagers exploded in people's pockets. Then eighty bombs on a Beirut basement killed Nasrallah. Sixty thousand Israelis from the north still cannot go home. The divisions are ready to cross."),
    ("Entrar en el sur del Líbano.", "Enter southern Lebanon."), ("Con lo hecho alcanza.", "What has been done is enough."), "GFX_israeli_soldier_lebanon",
    "mdr_aft_hez_out = yes " + QASSEM + dmg(201, 1.7, .9, 2700) + "if = { limit = { country_exists = LEB } " + dmg(202, .7, .5, 900) + " LEB = { add_stability = -0.07 } } HEZ = { add_stability = -0.17 }", "",
    conds=HEZC + [("hubo 7 de octubre", has("gaz2"))], truce=430,
    headline=(("La tercera guerra del Líbano", "The Third Lebanon War"), ("Los tanques israelíes cruzan la Línea Azul. Un millón de libaneses huye hacia el norte. Hezbolá perdió a sus jefes, sus radios y buena parte de sus misiles en dos semanas.",
     "Israeli tanks cross the Blue Line. A million Lebanese flee north. Hezbollah has lost its leaders, its radios and much of its missile force in two weeks."), "GFX_israeli_lebanese_conflict"),
    endnews=(("Sesenta días para retirarse", "Sixty Days to Withdraw"), ("Alto el fuego en el Líbano. El Ejército libanés tiene que ocupar el sur y Hezbolá, irse al otro lado del Litani. Israel se queda en cinco colinas. Esa misma noche, en Siria, unos rebeldes avanzan hacia Alepo.",
     "Ceasefire in Lebanon. The Lebanese Army is to occupy the south and Hezbollah is to move beyond the Litani. Israel stays on five hills. That same night, in Syria, rebels advance towards Aleppo."), "GFX_un_soldier_lebanon"))

# ---------------------------------------------------------------- Congo
plain_step("m23", "2025.1.27", "Congo: el M23 toma Goma", ex("DRC", "RWA") + [quiet("DRC"), nowar("DRC", "RWA"), ("Goma es congoleña", "DRC = { owns_state = 309 }")],
    auto("m23", dmg(309, 1.3, .7, 2900) + dmg(308, .9, .4, 700) + "DRC = { add_ideas = mdr_aft_goma add_stability = -0.06 } RWA = { add_political_power = 40 add_manpower = -300 } " + both("DRC", "RWA", "hostile_status")
         + "".join(op(x, "RWA", "usa_fp_diplomatic_protest") for x in "USA GER BEL ENG".split())), "DRC = { has_idea = mdr_aft_goma }", "automático",
    (("Goma cae en una noche", "Goma Falls in a Night"), ("Dos millones de personas despiertan con otros soldados en la calle. Los cascos azules están encerrados en su base y los mercenarios rumanos se rinden en la frontera ruandesa. En febrero cae Bukavu.",
     "Two million people wake up to different soldiers in the street. The UN peacekeepers are shut inside their base and the Romanian mercenaries surrender at the Rwandan border. In February Bukavu falls."), "GFX_DRC_congo_soldiers"))
plain_step("m23_t", "2025.12.4", "Congo y Ruanda firman en Washington", ex("DRC", "RWA", "USA") + [("el M23 tiene Goma", "DRC = { has_idea = mdr_aft_goma }")],
    auto("m23_t", both("DRC", "RWA", "eased_border_tensions") + "DRC = { add_stability = 0.02 " + influence("USA", "DRC", 4.3) + " } USA = { add_political_power = 25 }"), "always = yes", "automático",
    (("Un acuerdo sin los que disparan", "A Deal without the Shooters"), ("Los dos presidentes firman la paz en Washington y casi no se miran. El M23 no está invitado. Seis días después toma Uvira, y a la semana dice que se va.",
     "The two presidents sign the peace in Washington and barely look at each other. The M23 is not invited. Six days later it takes Uvira, and a week after that it says it is leaving."), "GFX_african_treaty"))

plain_step("hst2", "2025.3.15", "EE. UU. bombardea Yemen", ex("USA", "HOU") + [nowar("USA", "HOU")],
    auto("hst2", dmg(195, 1.1, .7, 230) + dmg(951, .7, 0, 60) + "HOU = { add_timed_idea = { idea = mdr_aft_hou_strikes days = 53 } }"), "always = yes", "automático",
    (("Jinete Rudo", "Rough Rider"), ("Cincuenta y dos días de bombardeos, más de mil blancos y dos cazas perdidos por la borda de un portaaviones. En mayo Omán anuncia un trato: los hutíes no tiran contra barcos estadounidenses. Contra Israel, sí.",
     "Fifty-two days of bombing, more than a thousand targets and two fighters lost over the side of a carrier. In May Oman announces a deal: the Houthis will not fire on American ships. On Israel, they will."), "GFX_united_states_navy"), both=False)

# ---------------------------------------------------------------- India and Pakistan, May 2025
war_step("ind", "2025.5.7", "2025.5.10", "India y Pakistán: cuatro días de mayo", "RAJ", "PAK", 201, "RAJ",
    ("Operación Sindoor", "Operation Sindoor"), ("En Pahalgam, unos hombres preguntaron la religión a los turistas y mataron a veintiséis. Nueva Delhi culpa a Pakistán. Los aviones tienen nueve blancos, algunos en el Punyab. Del otro lado hay unas 170 ojivas.",
     "In Pahalgam, gunmen asked the tourists their religion and killed twenty-six. New Delhi blames Pakistan. The aircraft have nine targets, some of them in Punjab. On the other side there are about 170 warheads."),
    ("Despegar.", "Take off."), ("Cortar el agua del Indo, y nada más.", "Cut off the Indus waters, and nothing else."), "GFX_indian_soldiers1",
    dmg(422, .7, .2, 40) + dmg(420, .5, 0, 31) + both("RAJ", "PAK", "hostile_status"), "RAJ = { add_political_power = 25 } PAK = { add_stability = 0.05 add_war_support = 0.05 } " + op("PAK", "USA", "gratitude"), truce=700,
    headline=(("Cazas sobre Cachemira", "Fighters over Kashmir"), ("Más de cien aviones se disparan misiles sin cruzar la frontera, en el combate aéreo más grande en décadas. Pakistán dice que derribó cinco. India no lo confirma.",
     "More than a hundred aircraft fire missiles at each other without crossing the border, in the largest air battle in decades. Pakistan says it shot down five. India does not confirm it."), "GFX_CHI_event_china_pakistan_flag"))

# ---------------------------------------------------------------- Twelve days, June 2025
SIGNED = ("Irán no firmó el acuerdo de 2025", "NOT = { has_global_flag = mdr_hul_ok_per }")      # make_ultimatos_historicos.py
war_step("irn2", "2025.6.13", "2025.6.24", "Israel e Irán: doce días", "ISR", "PER", 202, "ISR",
    ("Un pueblo como un león", "Rising Lion"), ("Hay drones escondidos cerca de Teherán desde hace meses. Doscientos aviones están cargados. En la lista hay plantas de enriquecimiento, generales que duermen en su casa y catorce científicos.",
     "Drones have been hidden near Tehran for months. Two hundred aircraft are loaded. On the list there are enrichment plants, generals asleep at home and fourteen scientists."),
    ("Esta noche.", "Tonight."), ("Dejar que Washington negocie.", "Let Washington negotiate."), "GFX_drone_strike_isr",
    "mdr_aft_hez_out = yes " + dmg(405, 1.1, .6, 700) + dmg(976, .7, .5, 190) + dmg(204, .5, .2, 28) + "PER = { add_stability = -0.05 add_war_support = 0.13 }",
    "976 = { damage_building = { type = enrichment_facility damage = 3.7 } } 1144 = { damage_building = { type = enrichment_facility damage = 3.7 } } " + both("PER", "USA", "hostile_status"), truce=230, conds=[SIGNED],
    headline=(("Doce días", "Twelve Days"), ("Israel bombardea Irán y los misiles iraníes caen sobre Tel Aviv y Haifa. El 22 de junio, siete bombarderos estadounidenses sueltan bombas de catorce toneladas sobre Fordo. Irán avisa antes de contestar contra una base en Catar.",
     "Israel bombs Iran and Iranian missiles fall on Tel Aviv and Haifa. On 22 June, seven American bombers drop fourteen-tonne bombs on Fordow. Iran gives warning before answering against a base in Qatar."), "GFX_retaliatory_strike"))

# ---------------------------------------------------------------- Thailand and Cambodia, July and December 2025
war_step("tha1", "2025.7.24", "2025.7.28", "Tailandia y Camboya: cinco días", "SIA", "CBD", 203, "SIA",
    ("El templo de Ta Muen Thom", "The Temple of Ta Muen Thom"), ("Una mina le arrancó la pierna a otro soldado. A la mañana hubo tiros junto al templo y cohetes camboyanos sobre una gasolinera. La Fuerza Aérea pide permiso para usar los F-16.",
     "A mine tore off another soldier's leg. In the morning there were shots by the temple and Cambodian rockets on a petrol station. The Air Force asks for permission to use the F-16s."),
    ("Autorizado.", "Authorised."), ("Cerrar los pasos y llamar a Kuala Lumpur.", "Close the crossings and call Kuala Lumpur."), "GFX_politics_demands",
    dmg(512, .7, .1, 21) + dmg(506, .4, 0, 22) + both("SIA", "CBD", "hostile_status"), "", truce=120,
    headline=(("Artillería entre templos", "Artillery among the Temples"), ("Trescientas mil personas huyen de la frontera entre Tailandia y Camboya. Pelean por unos santuarios jemeres del siglo XI. Malasia ofrece una mesa y Washington amenaza con los aranceles.",
     "Three hundred thousand people flee the border between Thailand and Cambodia. They are fighting over Khmer shrines from the eleventh century. Malaysia offers a table and Washington threatens tariffs."), "GFX_news_generic_soldiers"))
war_step("tha2", "2025.12.8", "2025.12.27", "Tailandia y Camboya: veinte días", "SIA", "CBD", 204, "SIA",
    ("Otra vez la frontera", "The Border Again"), ("El acuerdo de Kuala Lumpur duró seis semanas. Hubo otra mina y otro muerto. Esta vez los generales quieren tomar las colinas antes de volver a hablar.",
     "The Kuala Lumpur agreement lasted six weeks. There was another mine and another death. This time the generals want to take the hills before talking again."),
    ("Tomar las colinas.", "Take the hills."), ("Respetar lo firmado.", "Honour what was signed."), "GFX_politics_demands",
    dmg(512, 1.1, .4, 37) + dmg(511, .5, .2, 18) + dmg(506, .4, 0, 26), "", conds=[("hubo combates en julio", has("tha1"))], truce=400,
    endnews=(("Alto el fuego al mediodía", "Ceasefire at Noon"), ("Veinte días, más de cien muertos y casi un millón de desplazados. Cada ejército se queda donde está. Tailandia devolverá a dieciocho soldados presos si hay tres días de silencio.",
     "Twenty days, more than a hundred dead and almost a million displaced. Each army stays where it is. Thailand will return eighteen captured soldiers if there are three days of silence."), "GFX_news_generic_soldiers"))

# ---------------------------------------------------------------- Pakistan and the Taliban, October 2025 and February 2026
for T, suf in (("TAL", ""), ("AFG", "k")):
    war_step("afp1" + suf, "2025.10.11", "2025.10.19", "Pakistán y Afganistán: ocho días" + (" (inicio de 2000)" if suf else ""), "PAK", T, 205 if not suf else 215, "PAK",
        ("La línea Durand arde", "The Durand Line Burns"), ("Once soldados murieron en una emboscada del TTP, que se refugia del otro lado. Hubo explosiones en Kabul. Anoche los talibanes atacaron nuestros puestos a lo largo de toda la frontera.",
         "Eleven soldiers died in an ambush by the TTP, which shelters on the other side. There were explosions in Kabul. Last night the Taliban attacked our posts along the entire border."),
        ("Bombardear Kandahar y Kabul.", "Bomb Kandahar and Kabul."), ("Cerrar Torjam y esperar.", "Close Torkham and wait."), "GFX_taliban_attack_military",
        dmg(414, .5, .2, 40) + dmg(419, .4, 0, 23) + both("PAK", T, "hostile_status"), "", conds=[("gobiernan los talibanes", f"{T} = {{ check_variable = {{ ruling_party = 11 }} }}")], truce=125,
        headline=None if suf else (("La línea Durand", "The Durand Line"), ("Pakistán y el gobierno que ayudó a volver al poder se bombardean durante una semana. Catar y Turquía consiguen un alto el fuego que ninguno de los dos cree.",
         "Pakistan and the government it helped back to power bomb each other for a week. Qatar and Turkey obtain a ceasefire that neither side believes in."), "GFX_news_afghanistan_pakistan"))
    war_step("afp2" + suf, "2026.2.26", "2026.4.7", "Pakistán y Afganistán: guerra abierta" + (" (inicio de 2000)" if suf else ""), "PAK", T, 206 if not suf else 216, "PAK",
        ("Guerra abierta", "Open War"), ("Los talibanes lanzaron una ofensiva sobre varios puestos a la vez. El ministro de Defensa ya usó las dos palabras en público. El Estado Mayor quiere golpear Kabul todas las noches hasta que entreguen al TTP.",
         "The Taliban launched an offensive on several posts at once. The defence minister has already used the two words in public. The General Staff wants to strike Kabul every night until they hand over the TTP."),
        ("Que sea guerra abierta.", "Open war it is."), ("Mandar otra delegación a Estambul.", "Send another delegation to Istanbul."), "GFX_taliban_attack_military",
        dmg(414, .9, .5, 310) + dmg(418, .6, .1, 90) + dmg(419, .5, 0, 60), "", conds=[("hubo combates en octubre", has("afp1" + suf))], truce=200,
        headline=None if suf else (("Kabul bajo las bombas", "Kabul under the Bombs"), ("Pakistán declara la guerra abierta a los talibanes. Los aviones golpean Kabul, Kandahar y Paktia. China invita a las dos partes a Urumqi.",
         "Pakistan declares open war on the Taliban. Its aircraft strike Kabul, Kandahar and Paktia. China invites both sides to Urumqi."), "GFX_news_afghanistan_pakistan"))
    if suf: ONLY_2000.update({"afp1k", "afp1k_t", "afp2k", "afp2k_t"})

# ---------------------------------------------------------------- Venezuela, 3 January 2026
effects += f"""
mdr_aft_ven_go = {{
    {dmg(875, .7, .1, 83)}
    VEN = {{ {leader('Delcy Rodríguez', LATIN_F, 'anarchist_communism', 'emerging_anarchist_communism')} add_stability = -0.09 {influence('USA', 'VEN', 17.3)} }}
    USA = {{ add_political_power = 40 }}
    {''.join(f"if = {{ limit = {{ country_exists = {x} }} {op(x, 'USA', 'usa_fp_diplomatic_protest')} }} " for x in 'CUB SOV CHI BRA COL MEX PER'.split())}
    news_event = {{ id = department_of_state.98 hours = 6 }}
    {ok('ven')}
}}"""
m.ev(207, ("Resolución Absoluta", "Absolute Resolve"), ("Hay quince mil soldados en el Caribe y meses de lanchas hundidas. La inteligencia sabe en qué habitación duerme Maduro. Ciento cincuenta aviones pueden dejar Caracas a oscuras durante dos horas y media.",
     "There are fifteen thousand troops in the Caribbean, and months of sunken speedboats behind them. Intelligence knows which room Maduro sleeps in. A hundred and fifty aircraft can leave Caracas in the dark for two and a half hours."),
     [O(("Traerlo a Nueva York.", "Bring him to New York."), "mdr_aft_ven_go = yes", YES, tt=("Cae Maduro. El chavismo sigue en el gobierno con su vicepresidenta. No hay guerra.", "Maduro falls. Chavismo stays in government under his vice president. There is no war.")),
      O(("Seguir con el bloqueo.", "Keep up the blockade."), f"add_political_power = -30 {no('ven')}", NO)], "GFX_venez_carac")
step("ven", "2026.1.3", "EE. UU. captura a Maduro", ex("USA", "VEN") + [nowar("USA", "VEN"), ("gobierna Maduro", 'VEN = { is_ai = yes has_country_leader = { name = "Nicolás Maduro" ruling_only = yes } }')], fire("USA", 207),
     'VEN = { has_country_leader = { name = "Delcy Rodríguez" ruling_only = yes } }', "USA", "evento propio con la noticia de MD (`department_of_state.98`); sin guerra ni anexión")
BOTH.add("ven")

# ---------------------------------------------------------------- North-east Syria, January 2026
effects += f"""
mdr_aft_roj_go = {{
    SYR = {{ annex_country = {{ target = ROJ transfer_troops = yes }} add_stability = 0.05 }}
    if = {{ limit = {{ country_exists = TUR }} {op('TUR', 'SYR', 'diplomatic_support')} }}
    {ok('roj')}
}}"""
m.ev(208, ("El noreste", "The North-East"), ("El acuerdo de marzo con los kurdos nunca se cumplió. En dos semanas el Ejército entró en Raqa y en los campos de petróleo de Deir ez Zor. El general Mazlum ofrece integrar a sus hombres.",
     "The March agreement with the Kurds was never carried out. In two weeks the Army entered Raqqa and the oil fields of Deir ez-Zor. General Mazloum offers to integrate his men."),
     [O(("Integrar sus fuerzas al Ejército.", "Integrate their forces into the Army."), "mdr_aft_roj_go = yes", YES), O(("Respetar su autonomía.", "Respect their autonomy."), f"add_stability = 0.02 {both('SYR', 'ROJ', 'eased_border_tensions')} {no('roj')}", NO)], "GFX_syrian_arab_army")
step("roj", "2026.1.18", "Siria integra el noreste kurdo", ex("SYR", "ROJ") + [("cayó Assad", has("ass2")), ("sigue el gobierno nuevo", "SYR = { check_variable = { ruling_party = 12 } is_subject = no }"), ("el noreste lo lleva la IA", "ROJ = { is_ai = yes is_subject = no }")], fire("SYR", 208),
     "NOT = { country_exists = ROJ }", "SYR", "evento propio; anexa ROJ con sus tropas")

# ---------------------------------------------------------------- Iran 2026
MOJ = "PER = { if = { limit = { is_ai = yes } " + leader("Mojtaba Khamenei", PERSIAN, "Vilayat_e_Faqih", "emerging_Vilayat_e_Faqih cleric stubborn anti_zionist") + " } } "
war_step("irn3", "2026.2.28", "2026.4.8", "Irán: la guerra de 2026", "ISR", "PER", 209, "USA",
    ("Furia Épica", "Epic Fury"), ("Dos días de conversaciones en Ginebra no dieron nada. Israel quiere empezar esta noche y tiene la dirección del líder supremo. Dos portaaviones están en posición. Los aliados del Golfo piden que no se use su espacio aéreo.",
     "Two days of talks in Geneva came to nothing. Israel wants to begin tonight and has the supreme leader's address. Two carriers are in position. The Gulf allies ask that their airspace not be used."),
    ("Empezar, junto con Israel.", "Begin, together with Israel."), ("Una ronda más en Ginebra.", "One more round in Geneva."), "GFX_iranian_american_flag",
    MOJ + dmg(405, 2.3, 1.3, 1900) + dmg(976, 1.3, .9, 600) + dmg(978, 1.1, .5, 400) + dmg(1144, .9, .3, 210) + dmg(204, .7, .3, 31)
    + "".join(f"if = {{ limit = {{ country_exists = {t} }} {dmg(s, .5, .3, 9)} {op(t, 'PER', 'hostile_status')} }} " for t, s in (("UAE", 179), ("QAT", 181), ("KUW", 172)))
    + "PER = { add_stability = -0.13 add_war_support = 0.17 if = { limit = { NOT = { has_global_flag = mdr_strait_7_closed } } set_temp_variable = { mdr_strait_id = 7 } mdr_strait_close = yes } }",
    "USA = { add_political_power = -40 } PER = { add_stability = 0.04 }", allies=("USA",), conds=ex("USA") + [nowar("USA", "PER"), quiet("USA"), ("Israel lo lleva la IA", "ISR = { is_ai = yes }"), SIGNED], truce=720,
    headline=(("Muere Alí Jamenei", "Ali Khamenei Is Dead"), ("La primera noche de bombardeos mata al hombre que gobernó Irán durante treinta y seis años. Irán dispara contra Israel y contra bases en Catar, Kuwait y los Emiratos, y cierra Ormuz. Su hijo Moytabá lo reemplaza.",
     "The first night of bombing kills the man who ruled Iran for thirty-six years. Iran fires on Israel and on bases in Qatar, Kuwait and the Emirates, and closes Hormuz. His son Mojtaba replaces him."), "GFX_khamenei_speaking"),
    endnews=(("Cuarenta días", "Forty Days"), ("Pakistán consigue un alto el fuego de dos semanas que después nadie fija y nadie rompe del todo. En junio firman un memorando de catorce puntos. En julio vuelven los bombardeos por los ataques a los barcos.",
     "Pakistan obtains a two-week ceasefire that afterwards nobody defines and nobody quite breaks. In June they sign a fourteen-point memorandum. In July the bombing returns over attacks on ships."), "GFX_iran_reopens_strait"))
plain_step("irn4", "2026.7.8", "EE. UU. vuelve a bombardear Irán", ex("USA", "PER") + [("hubo guerra en febrero", has("irn3")), nowar("USA", "PER")],
    auto("irn4", dmg(978, .9, .4, 130) + dmg(1146, .5, .2, 40) + "PER = { add_stability = -0.03 }"), "always = yes", "automático",
    (("Ciento setenta blancos en dos días", "A Hundred and Seventy Targets in Two Days"), ("Después de varios ataques a barcos, Washington da por terminado el alto el fuego y golpea la costa iraní de Ormuz. El memorando vence en agosto sin acuerdo. En noviembre el presidente dice que la guerra «militarmente terminó».",
     "After several attacks on ships, Washington declares the ceasefire over and strikes the Iranian coast of Hormuz. The memorandum lapses in August without a deal. In November the president says the war is 'militarily over'."), "GFX_united_states_navy"))

war_step("heb2", "2026.3.2", "2026.4.16", "Líbano: la guerra de 2026", "ISR", "HEZ", 210, "ISR",
    ("Misiles desde el Líbano", "Missiles from Lebanon"), ("Hezbolá tardó dos días en decidirse y disparó por Jamenei. El norte vuelve a los refugios. El Estado Mayor propone ocupar una franja al sur del Litani y no irse.",
     "Hezbollah took two days to decide and fired for Khamenei. The north is back in the shelters. The General Staff proposes to occupy a strip south of the Litani and stay."),
    ("Terminar lo que quedó de 2024.", "Finish what was left from 2024."), ("Una sola guerra a la vez.", "One war at a time."), "GFX_israeli_soldier_lebanon",
    "mdr_aft_hez_out = yes " + dmg(201, 1.9, .9, 1700) + "if = { limit = { country_exists = LEB } " + dmg(202, .9, .6, 500) + " LEB = { add_stability = -0.09 } } HEZ = { add_stability = -0.11 }", "",
    conds=HEZC + [("hay guerra con Irán", has("irn3"))], truce=300,
    endnews=(("Diez días de tregua", "A Ten-Day Truce"), ("Israel y el gobierno libanés acuerdan parar. Hezbolá no firmó nada. La tregua se rompe y se vuelve a firmar en junio.", "Israel and the Lebanese government agree to stop. Hezbollah has signed nothing. The truce breaks and is signed again in June."), "GFX_un_soldier_lebanon"))

# ---------------------------------------------------------------- Tigray again
m.ev(211, ("Se acabó Pretoria", "Pretoria Is Over"), ("Hubo choques desde enero. Ahora las fuerzas de Tigray están en Afar y en Amhara, y Adís Abeba acusa a Eritrea de armarlas. El Ejército puede volver a entrar.",
     "There have been clashes since January. Now Tigrayan forces are in Afar and Amhara, and Addis Ababa accuses Eritrea of arming them. The Army can go in again."),
     [O(("Volver a Tigray.", "Back into Tigray."), f"add_ideas = mdr_aft_eth_war {dmg(231, .9, .4, 5300)} {dmg(1019, .4, 0, 700)} if = {{ limit = {{ country_exists = ERI }} {both('ERI', 'ETH', 'no_diplomatic_ties')} }} {ok('eth4')}", YES),
      O(("Salvar el acuerdo.", "Save the agreement."), f"add_political_power = -70 {no('eth4')}", NO)], "GFX_african_rebels")
step("eth4", "2026.9.22", "Etiopía: vuelve la guerra a Tigray", ex("ETH") + [quiet("ETH"), ("hubo paz de Pretoria", has("eth3")), ("Tigray es etíope", "ETH = { owns_state = 231 }")], fire("ETH", 211), "ETH = { has_idea = mdr_aft_eth_war }", "ETH", "espíritu de la guerra de 2020; en la realidad seguía abierta en octubre de 2026")
BOTH.add("eth4")

# ---------------------------------------------------------------- only in the game that starts in 2000: what the 2020 map already has
effects += f"""
# 2000 start only. Hamas takes Gaza (June 2007): from then on it answers to nobody.
mdr_aft_ham07 = {{
    if = {{ limit = {{ country_exists = HAM country_exists = PAL HAM = {{ is_subject_of = PAL }} }} PAL = {{ set_autonomy = {{ target = HAM autonomy_state = autonomy_free }} }} }}
}}
# 2000 start only. The Taliban had been absorbed by Afghanistan: they come back as its government.
mdr_aft_kab2k_go = {{
    AFG = {{ if = {{ limit = {{ is_subject = yes }} OVERLORD = {{ set_autonomy = {{ target = AFG autonomy_state = autonomy_free }} }} }}
        {govern(11)} {leader('Hibatullah Akhundzada', 'gfx/leaders/TAL/Hibatullah_Akhundzada.dds', 'Caliphate', 'salafist_Caliphate cleric')} {pop(11, 0.57)}
        set_cosmetic_tag = MDR_TALIBAN add_ideas = mdr_aft_tal_isolation }}
    if = {{ limit = {{ country_exists = USA }} USA = {{ add_stability = -0.04 }} }}
    {ok('kab2k')}
}}"""
m.ev(212, ("El palacio vacío", "The Empty Palace"), ("Los estadounidenses se van y las guarniciones se rinden por teléfono. Los talibanes están en las puertas de Kabul. Hay un helicóptero en el jardín.", "The Americans are leaving and the garrisons are surrendering by phone. The Taliban are at the gates of Kabul. There is a helicopter in the garden."),
     [O(("Subir al helicóptero.", "Board the helicopter."), "mdr_aft_kab2k_go = yes", YES, tt=("Los talibanes toman el gobierno. El país sigue.", "The Taliban take over the government. The country goes on.")), O(("Defender Kabul.", "Defend Kabul."), f"add_war_support = 0.11 add_stability = -0.07 {no('kab2k')}", NO)], "GFX_afghan_peace_failure")
step("kab2k", "2021.8.15", "Caída de Kabul (inicio de 2000)", ex("AFG") + [("no hay otro gobierno talibán", "NOT = { country_exists = TAL }"), ("no gobiernan ya los talibanes", "AFG = { NOT = { check_variable = { ruling_party = 11 } } has_war = no }")], fire("AFG", 212) + " " + news(add_news(("La caída de Kabul", "The Fall of Kabul"),
     ("Veinte años después, los talibanes vuelven a sentarse en el palacio. Un puente aéreo saca a 120.000 personas en dos semanas.", "Twenty years later, the Taliban sit in the palace again. An airlift takes out 120,000 people in two weeks."), "GFX_news_kabul_airlift"), 30), "AFG = { check_variable = { ruling_party = 11 } }", "AFG", "cambio de gobierno: en esa partida Afganistán absorbió a los talibanes en 2002")
step("ass2k", "2024.12.8", "Caída de Assad (inicio de 2000)", ex("SYR") + [("no hay Tahrir al-Sham", "NOT = { country_exists = NUS }"), ("gobierna el Baaz", "SYR = { check_variable = { ruling_party = 7 } is_subject = no }")], fire("SYR", 92) + " " + ok("ass2k"), "SYR = { check_variable = { ruling_party = 12 } }", "SYR", "el mismo final que en 2020, sin la ofensiva")
ONLY_2000.update({"kab2k", "ass2k"})

# ================================================================ no war of the calendar ends before its date
m.idea("mdr_aft_stalemate", "generic_war_economy", {"army_attack_factor": -0.57, "army_speed_factor": -0.23, "army_core_defence_factor": 0.37, "surrender_limit": 0.41},
       "Frente estancado", "Stalled Front", "Hace años que la línea se mueve unos kilómetros y vuelve. Nadie tiene fuerza para ganar ni ganas de firmar.", "For years the line has moved a few kilometres and come back. Nobody has the strength to win or the wish to sign.")
m.idea("mdr_aft_attrition", "generic_war_economy", {"army_attack_factor": -0.43, "army_speed_factor": -0.23, "army_core_defence_factor": 0.23, "surrender_limit": 0.41},
       "Guerra de desgaste", "War of Attrition", "Trincheras, minas y un cielo lleno de drones. Se avanza una hilera de árboles por semana.", "Trenches, mines and a sky full of drones. The advance is one tree line a week.")
m.idea("mdr_aft_sov_long", "generic_war_economy", {"surrender_limit": 0.41, "conscription_factor": 0.09, "industrial_capacity_factory": 0.07},
       "Economía de la operación especial", "Special Operation Economy", "Las fábricas trabajan tres turnos y los contratos para ir al frente pagan más que cinco años de sueldo en provincia.", "The factories work three shifts, and a contract for the front pays more than five years' wages in the provinces.")


def between(a, b): return (dt.date(*map(int, b.split("."))) - dt.date(*map(int, a.split(".")))).days


# Wars already being fought on 17 August 2020: (side, side, end of the rail, end of the idea that holds the front).
START_WARS = [("AFG", "TAL", "2021.8.14", "2021.5.1"), ("LBA", "HOR", "2020.10.25", None), ("YEM", "HOU", "2022.4.4", None), ("SAU", "HOU", "2022.4.4", None), ("SOM", "AIA", "2027.12.31", None), ("PUN", "AIA", "2027.12.31", None)]
start_rails = "".join(rail(a, b, between("2020.8.17", e), "mdr_aft_stalemate", between("2020.8.17", i) if i else None) for a, b, e, i in START_WARS)
effects = effects.replace("mdr_aft_kar_war = {\n", "mdr_aft_kar_war = {\n    " + rail("AZE", "NKR", 46, None) + rail("AZE", "ARM", 46, None) + "\n", 1)
effects = effects.replace("mdr_aft_gaza23 = {\n", "mdr_aft_gaza23 = {\n    " + rail("ISR", "HAM", between("2023.10.7", "2025.10.12")) + "\n", 1)
assert effects.count("mdr_aft_railNKR") and effects.count("mdr_aft_railHAM")

# ---------------------------------------------------------------- Ukraine: fast start, retreat, attrition, ceasefire in January 2027
KEEP = (694, 1030, 1076, 1085)          # Zaporizhzhia, Donetsk oblast, Luhansk oblast, Kherson: what Russia mostly holds. A state cannot be split.
END = "2027.1.15"
UAI = ("lo llevan las IA", ai2("SOV", "UKR"))
UKR_STATES = (333, 335, 693, 694, 695, 696, 697, 698, 699, 700, 701, 1030, 1075, 1076, 1085, 1086, 1087, 1088, 1089, 1090, 1091, 1110, 1111, 1247, 1248, 1249, 1250)
KYIV = (525, 3542, 3494, 16512, 11557, 6497, 9465, 504, 16504, 16507, 9543)       # the city and its south and east: the columns stop in the northern suburbs
effects += f"""
# UKR scope, once a day while Russia (AI) is at war with it (AI): the line it does not cross. It looks at provinces, so it acts on the first day and not once a
# whole region has fallen. Russia loses its push for five days, Ukraine holds better, and the ground comes back by fighting.
mdr_aft_ukr_line = {{
    if = {{ limit = {{ mdr_aft_ukr_crossed = yes }}
        if = {{ limit = {{ NOT = {{ has_idea = mdr_aft_ukr_hold }} }} add_timed_idea = {{ idea = mdr_aft_ukr_hold days = 5 }} }}
        SOV = {{ if = {{ limit = {{ NOT = {{ has_idea = mdr_aft_ukr_spent }} }} add_timed_idea = {{ idea = mdr_aft_ukr_spent days = 5 }}
            if = {{ limit = {{ mdr_diag_on = yes }} log = "[GetDateText]: MDR 2020 SUCESO|frente_frenado|por provincia|[ROOT.GetTag]" }} }} }}
    }}
}}
# No stage moves the front by script (asked by the user): each one changes the orders of the two armies (mdr_aft_sov_leave, mdr_aft_ukr_free...) and their spirits.
# Ukraine by stages (AI against AI). Outside the list of each stage (mdr_aft_ukr_may_hold) the advance breaks and Ukraine counterattacks.
mdr_aft_ukr_rails = {{
    {rail("SOV", "UKR", between("2022.2.24", END) + 3, None)}
    SOV = {{ add_timed_idea = {{ idea = mdr_aft_sov_long days = {between("2022.2.24", END) + 5} }} }}
}}
mdr_aft_ukr_kyiv = {{
    UKR = {{ add_war_support = 0.07 }} SOV = {{ add_stability = -0.03 }}
    {ok('ukr_k')}
}}
mdr_aft_ukr_south = {{ {ok('ukr_l')} }}
mdr_aft_ukr_kharkiv = {{ UKR = {{ add_war_support = 0.05 }} SOV = {{ add_stability = -0.04 add_manpower = 300000 }} {ok('ukr_h')} }}
mdr_aft_ukr_trench = {{
    SOV = {{ add_timed_idea = {{ idea = mdr_aft_attrition days = {between("2022.11.12", END) + 5} }} }}
    UKR = {{ add_timed_idea = {{ idea = mdr_aft_attrition days = {between("2022.11.12", END) + 5} }} }}
    {ok('ukr_a')}
}}
mdr_aft_ukr_donbas = {{ {ok('ukr_d')} }}
# Each side keeps what its troops hold that day. Ukraine keeps its cores: it is a ceasefire, not a recognition.
mdr_aft_ukr_peace = {{
    # Before the peace gives everything back to its owner. Donetsk and Luhansk, the two republics, join Russia as they did in 2022.
    every_state = {{ limit = {{ NOT = {{ is_owned_by = SOV }} OR = {{ state = 693 state = 1075 is_owned_by = UKR }} CONTROLLER = {{ OR = {{ tag = SOV is_subject_of = SOV }} }} }} set_state_flag = mdr_aft_ukr_held }}
    every_country = {{ limit = {{ has_war_with = UKR }} white_peace = UKR set_truce = {{ target = UKR days = 1460 }} }}
    SOV = {{
        {''.join(f"if = {{ limit = {{ {s} = {{ has_state_flag = mdr_aft_ukr_held }} }} transfer_state = {s} }} " for s in UKR_STATES)}
        {''.join(f"if = {{ limit = {{ {s} = {{ is_owned_by = SOV }} }} {s} = {{ add_core_of = SOV }} }} " for s in (693, 1075) + KEEP)}
        every_owned_state = {{ limit = {{ has_state_flag = mdr_aft_ukr_held }} clr_state_flag = mdr_aft_ukr_held }}
        {''.join(f"if = {{ limit = {{ has_idea = {x} }} remove_ideas = {x} }} " for x in ("mdr_aft_attrition", "mdr_aft_sov_long", "SOV_slow_advance_idea"))}
        add_stability = 0.05 add_war_support = -0.11
    }}
    UKR = {{
        {''.join(f"if = {{ limit = {{ has_idea = {x} }} remove_ideas = {x} }} " for x in ("mdr_aft_attrition", "mdr_aft_ukr_resolve"))}
        add_stability = -0.05 add_war_support = -0.09
    }}
    {ok('ukr_p')}
}}
# Every 30 days, from the aid event: if something ended the war before its date, it starts again.
mdr_aft_ukr_resume = {{
    if = {{ limit = {{ date < 2027.1.5 {ai2("SOV", "UKR")} NOT = {{ {has('ukr_p')} }} NOT = {{ SOV = {{ has_war_with = UKR }} }} UKR = {{ is_subject = no has_capitulated = no }} SOV = {{ has_civil_war = no has_capitulated = no }} }}
        SOV = {{ set_country_flag = {{ flag = mdr_ult_hit days = 60 value = 1 }} declare_war_on = {{ target = UKR type = take_state_focus generator = {{ 694 1030 1076 1085 }} }} }}
        if = {{ limit = {{ mdr_diag_on = yes }} {'log = "[GetDateText]: MDR 2020 SUC FALLA: ukr, la guerra de Ucrania se habia cortado antes de tiempo y vuelve a empezar"'} }}
    }}
}}"""
DECL = "    if = { limit = { NOT = { has_war_with = UKR } } declare_war_on = { target = UKR"
assert effects.count(DECL) == 1
effects = effects.replace(DECL, "    mdr_aft_ukr_rails = yes\n" + DECL, 1)
W = [war("SOV", "UKR"), ("empezó en febrero", has("ukr2")), UAI]
UK = ex("SOV", "UKR") + W
plain_step("ukr_k", "2022.4.6", "Ucrania: Rusia deja el norte", UK, "mdr_aft_ukr_kyiv = yes", "always = yes", "automático",
    (("La columna se da vuelta", "The Column Turns Back"), ("Rusia retira sus tropas de Kiev, Chernígov y Sumy «como gesto de buena voluntad». Detrás quedan blindados quemados y, en Bucha, cuerpos en la calle. La guerra se muda al este.",
     "Russia withdraws its troops from Kyiv, Chernihiv and Sumy 'as a goodwill gesture'. Behind them remain burnt-out armour and, in Bucha, bodies in the street. The war moves east."), "GFX_news_generic_soldiers"), uses="órdenes a los dos ejércitos; ningún estado cambia de manos por script")
plain_step("ukr_l", "2022.7.4", "Ucrania: Lugansk, Jersón y Zaporiyia bajo control ruso", UK, "mdr_aft_ukr_south = yes", "always = yes", "automático", uses="órdenes a los dos ejércitos; ningún estado cambia de manos por script")
plain_step("ukr_h", "2022.9.12", "Ucrania recupera Járkov", UK, "mdr_aft_ukr_kharkiv = yes", "always = yes", "automático",
    (("Seis días en Járkov", "Six Days in Kharkiv"), ("Ucrania rompe el frente donde nadie lo esperaba y recupera Izium. Los rusos dejan tanques con el motor en marcha. Moscú llama a trescientos mil reservistas.",
     "Ukraine breaks the front where nobody expected it and retakes Izium. The Russians leave tanks with their engines running. Moscow calls up three hundred thousand reservists."), "GFX_UKR_zelenskyy"), uses="órdenes a los dos ejércitos; ningún estado cambia de manos por script")
plain_step("ukr_a", "2022.11.12", "Ucrania: guerra de desgaste", UK, "mdr_aft_ukr_trench = yes", "SOV = { has_idea = mdr_aft_attrition }", "automático", uses="espíritu para los dos bandos; solo entre IA")
plain_step("ukr_d", "2025.12.1", "Ucrania: Rusia toma casi todo Donetsk", UK, "mdr_aft_ukr_donbas = yes", "always = yes", "automático", uses="órdenes a los dos ejércitos; ningún estado cambia de manos por script")
T = ("La línea de contacto", "The Line of Contact")
m.ev(213, T, ("Casi cinco años. Las treguas de las fiestas aguantaron más de lo que se esperaba y hay un texto de una sola página: cada ejército se queda donde está. Los generales dicen que el verano próximo sería igual que el anterior.",
     "Almost five years. The holiday truces held longer than expected, and there is a text of a single page: each army stays where it is. The generals say next summer would be the same as the last."),
     [O(("Congelar el frente.", "Freeze the front."), hid(fire("UKR", 214, 6)), YES, tt=("Rusia se queda con Donetsk, Lugansk, Zaporiyia y Jersón. El resto es de Ucrania.", "Russia keeps Donetsk, Luhansk, Zaporizhzhia and Kherson. The rest is Ukraine's.")),
      O(("Hasta el Dniéper.", "To the Dnieper."), f"add_war_support = 0.04 add_stability = -0.05 {no('ukr_p')}", NO)], "GFX_peace_plan_signing")
m.ev(214, T, ("El papel no dice que esas tierras sean rusas. Dice que se deja de disparar. A cambio hay garantías, dinero y la vuelta de los prisioneros. Nadie en la sala aplaude.",
     "The paper does not say those lands are Russian. It says the shooting stops. In exchange there are guarantees, money and the return of the prisoners. Nobody in the room applauds."),
     [O(("Firmar el alto el fuego.", "Sign the ceasefire."), "mdr_aft_ukr_peace = yes", YES, tt=("Cada uno se queda con las regiones que controla ese día, sin reconocerlo. Los reclamos siguen.", "Each side keeps the regions it controls that day, without recognising it. The claims remain.")),
      O(("Sin esas tierras, no.", "Not without those lands."), f"add_war_support = 0.07 add_stability = -0.04 {no('ukr_p')}", NO)], "GFX_UKR_zelenskyy")
step("ukr_p", END, "Ucrania: alto el fuego", ex("SOV", "UKR") + [war("SOV", "UKR"), ("empezó en febrero de 2022", has("ukr2"))], fire("SOV", 213) + " " + news(add_news(("Se callan los cañones", "The Guns Fall Silent"),
     ("Rusia y Ucrania dejan de disparar sobre una línea de más de mil kilómetros. Nadie reconoce la frontera nueva. En los dos lados la gente cuenta a los que faltan.", "Russia and Ukraine stop firing along a line of more than a thousand kilometres. Nobody recognises the new border. On both sides people count the missing."), "GFX_news_generic_soldiers"), 40),
     "NOT = { SOV = { has_war_with = UKR } }", "SOV y UKR", "paz blanca y traspaso de estados. Fecha y texto inventados: en diciembre de 2026 la guerra seguía")
MAYHOLD = """
# State scope: Ukrainian states that Russia may hold at this date (AI against AI). Kyiv never.
mdr_aft_ukr_may_hold = {
    OR = { state = 694 state = 1030 state = 1076 state = 1085
        AND = { date < 2022.3.30 state = 1249 }
        AND = { date < 2022.4.3 state = 697 }
        AND = { date < 2022.4.6 state = 1088 }
        AND = { date < 2022.11.11 state = 1086 }
        AND = { date < 2022.9.12 state = 696 }
    }
}
# State scope: Ukrainian ground, or part of it, that Russia should not hold.
mdr_aft_ukr_lost = { is_owned_by = UKR NOT = { mdr_aft_ukr_may_hold = yes } NOT = { AND = { state = 698 date < 2022.3.30 } } NOT = { is_fully_controlled_by = UKR } }
# UKR scope: Russia has a foothold where it never got, or its columns are around Kyiv.
mdr_aft_ukr_crossed = {
    OR = {
        any_owned_state = { NOT = { state = 698 } NOT = { mdr_aft_ukr_may_hold = yes } NOT = { is_fully_controlled_by = UKR } }
        AND = { date < 2022.3.30 SOV = { OR = { KYIVPROV } } }
        AND = { date > 2022.3.29 698 = { NOT = { is_fully_controlled_by = UKR } } }
    }
}
# State scope: what the winner of a war of the calendar may keep holding before its end.
mdr_aft_may_hold = {
    OR = {
        has_state_flag = mdr_aft_first_line
        AND = { is_owned_by = UKR is_controlled_by = SOV }        # it has its own line, by provinces: mdr_aft_ukr_line
        AND = { is_owned_by = NKR is_controlled_by = AZE OR = { state = 1036 state = 1037 } }
    }
}
"""
MAYHOLD = MAYHOLD.replace("KYIVPROV", " ".join(f"controls_province = {p}" for p in KYIV))
SOV_AI = f"""
# No landing in Odesa, and the all-out push lasts nine days: after that the careful order of mdr_front_ukraine.txt is the one in force.
mdr_aft_sov_noinv = {{ allowed = {{ original_tag = SOV }} enable = {{ is_ai = yes has_global_flag = mdr_aft_start {HIST} date > 2021.6.1 UKR = {{ is_ai = yes }} }} abort_when_not_enabled = yes
    ai_strategy = {{ type = invade id = UKR value = -1000 }}
    ai_strategy = {{ type = front_control country_trigger = {{ tag = UKR }} priority = 970 ordertype = invasion execute_order = no execution_type = careful }} }}
# Transnistria is a Russian subject and enters the war with it: in reality nobody fired from there nor at it.
mdr_aft_pmr_quiet = {{ allowed = {{ original_tag = PMR }} enable = {{ is_ai = yes has_war_with = UKR SOV = {{ is_ai = yes has_country_flag = mdr_aft_railUKR }} }} abort_when_not_enabled = yes
    ai_strategy = {{ type = front_control country_trigger = {{ tag = UKR }} priority = 970 ordertype = front execute_order = no execution_type = careful }} }}
mdr_aft_ukr_pmr = {{ allowed = {{ original_tag = UKR }} enable = {{ is_ai = yes has_war_with = PMR has_country_flag = mdr_aft_railSOV }} abort_when_not_enabled = yes
    ai_strategy = {{ type = front_control country_trigger = {{ tag = PMR }} priority = 970 ordertype = front execute_order = no execution_type = careful }} }}
# North of the country from 30 March 2022, and whatever is beyond the line: the troops go, nobody hands the ground over. Ukraine sends its own there and advances.
mdr_aft_sov_leave = {{ allowed = {{ original_tag = SOV }} enable = {{ is_ai = yes has_war_with = UKR has_country_flag = mdr_aft_railUKR UKR = {{ any_owned_state = {{ mdr_aft_ukr_lost = yes }} }} }} abort_when_not_enabled = yes
    ai_strategy = {{ type = front_unit_request state_trigger = {{ mdr_aft_ukr_lost = yes }} value = -87 }}
    ai_strategy = {{ type = front_control state_trigger = {{ is_owned_by = UKR NOT = {{ mdr_aft_ukr_may_hold = yes }} NOT = {{ AND = {{ state = 698 date < 2022.3.30 }} }} }} ratio = 0.19 priority = 960 ordertype = front execute_order = no execution_type = careful }} }}
mdr_aft_ukr_free = {{ allowed = {{ original_tag = UKR }} enable = {{ is_ai = yes has_war_with = SOV has_country_flag = mdr_aft_railSOV any_owned_state = {{ mdr_aft_ukr_lost = yes }} }} abort_when_not_enabled = yes
    ai_strategy = {{ type = front_unit_request state_trigger = {{ mdr_aft_ukr_lost = yes }} value = 160 }}
    ai_strategy = {{ type = force_concentration_target_weight state_trigger = {{ mdr_aft_ukr_lost = yes }} value = 230 }}
    ai_strategy = {{ type = front_control state_trigger = {{ mdr_aft_ukr_lost = yes }} ratio = 0.09 priority = 955 ordertype = front execute_order = yes execution_type = balanced }} }}
# The southern front, that starts in Crimea: Kherson and Zaporizhzhia.
mdr_aft_sov_south = {{ allowed = {{ original_tag = SOV }} enable = {{ is_ai = yes has_war_with = UKR has_country_flag = mdr_aft_railUKR date < 2022.7.5 OR = {{ 1085 = {{ is_controlled_by = UKR }} 694 = {{ is_controlled_by = UKR }} }} }} abort_when_not_enabled = yes
    ai_strategy = {{ type = front_unit_request state = 1085 state = 694 value = 170 }}
    ai_strategy = {{ type = force_concentration_target_weight state = 1085 state = 694 value = 190 }}
    ai_strategy = {{ type = front_control state = 1085 state = 694 ratio = 0.47 priority = 965 ordertype = front execute_order = yes execution_type = balanced }} }}
mdr_aft_sov_rush = {{ allowed = {{ original_tag = SOV }} enable = {{ is_ai = yes has_global_flag = mdr_aft_start {HIST} date > 2022.2.20 date < 2022.3.5 has_war_with = UKR NOT = {{ has_idea = mdr_aft_ukr_spent }} }} abort_when_not_enabled = yes
    ai_strategy = {{ type = front_control country_trigger = {{ tag = UKR }} priority = 900 ordertype = front execute_order = yes execution_type = balanced }} }}
mdr_aft_sov_pace = {{ allowed = {{ original_tag = SOV }} enable = {{ is_ai = yes has_idea = mdr_aft_attrition has_war_with = UKR }} abort_when_not_enabled = yes
    ai_strategy = {{ type = front_unit_request tag = UKR value = -47 }} }}
"""

RAIL_LOG = lambda how, what="frente_frenado": 'if = { limit = { mdr_diag_on = yes } ROOT = { log = "[GetDateText]: MDR 2020 SUCESO|' + what + '|' + how + '|[ROOT.GetTag]" } }'
m.idea("mdr_aft_overreach", "generic_war_economy", {"army_attack_factor": -0.83, "army_speed_factor": -0.43, "army_org_regain": -0.31, "army_defence_factor": -0.27},
       "Avance sin apoyo", "Overextended Advance", "Las columnas llegaron más lejos de lo que nadie había planeado. Falta combustible, falta gente y del otro lado están juntando reservas.",
       "The columns went further than anyone had planned. There is not enough fuel, not enough men, and the other side is gathering reserves.")
m.idea("mdr_aft_ukr_spent", "generic_war_economy", {"army_attack_factor": -0.47, "army_speed_factor": -0.31, "army_defence_factor": -0.23, "army_org_regain": -0.19},
       "Columnas atascadas", "Stalled Columns", "Los camiones quedaron en fila en la ruta, sin combustible y a la vista de todos. Los mandos piden acortar el frente.", "The trucks are stuck in a line on the road, out of fuel and in plain sight. The commanders ask to shorten the front.")
m.idea("mdr_aft_last_stand", "resistance", {"surrender_limit": 1.7, "army_core_defence_factor": 0.43, "army_org_regain": 0.27},
       "No hay adónde retroceder", "Nowhere Left to Retreat", "El gobierno sigue en la capital, o cerca, y no piensa firmar.", "The government is still in the capital, or near it, and does not intend to sign.")
m.idea("mdr_aft_ukr_hold", "resistance", {"army_attack_factor": 0.33, "army_core_defence_factor": 0.37, "army_org_regain": 0.23, "surrender_limit": 0.37},
       "Ni un paso más", "Not One Step Further", "Los vecinos cavan zanjas, los tractores remolcan tanques y todo el que tiene un arma sale a la ruta.", "Neighbours dig trenches, tractors tow tanks, and everyone with a weapon is out on the road.")
m.idea("mdr_aft_counter", "resistance", {"army_attack_factor": 0.93, "army_speed_factor": 0.27, "army_org_regain": 0.31, "army_core_defence_factor": 0.23, "surrender_limit": 0.37},
       "Contraataque", "Counterattack", "Todo lo que tiene ruedas va hacia el frente. Hay que recuperar pueblo por pueblo.", "Everything with wheels is heading to the front. It has to be retaken village by village.")
effects += """
# ROOT has gone further than its war of the calendar allows (on_state_control_changed). No state changes hands by script: the attacker loses its push, the AI
# halts it (mdr_aft_over_*) and the owner counterattacks (mdr_aft_back_*), so the ground comes back by fighting, province by province.
mdr_aft_rail_taken = {
    every_controlled_state = {
        limit = { NOT = { is_owned_by = ROOT } NOT = { mdr_aft_may_hold = yes } OWNER = { is_ai = yes has_country_flag = mdr_aft_rail@ROOT has_war_with = ROOT } }
        OWNER = { if = { limit = { NOT = { has_idea = mdr_aft_counter } } add_timed_idea = { idea = mdr_aft_counter days = 17 } } }
        ROOT = { if = { limit = { NOT = { has_idea = mdr_aft_overreach } } add_timed_idea = { idea = mdr_aft_overreach days = 17 } """ + RAIL_LOG("al_caer") + """ } }
    }
}
# ROOT the owner: once a day, only for the handful of AI countries that carry the flag (mdr_week_pass.txt).
mdr_aft_rail_owned = {
    every_owned_state = {
        limit = { NOT = { is_controlled_by = ROOT } NOT = { mdr_aft_may_hold = yes } CONTROLLER = { is_ai = yes has_country_flag = mdr_aft_rail@ROOT has_war_with = ROOT } }
        ROOT = { set_country_flag = { flag = mdr_aft_lost_ground days = 1 value = 1 } if = { limit = { NOT = { has_idea = mdr_aft_counter } } add_timed_idea = { idea = mdr_aft_counter days = 17 } } }
        CONTROLLER = { if = { limit = { NOT = { has_idea = mdr_aft_overreach } } add_timed_idea = { idea = mdr_aft_overreach days = 17 } """ + RAIL_LOG("respaldo") + """ } }
    }
    # About to surrender before its date: it does not sign. No ground changes hands.
    if = { limit = { surrender_progress > 0.67 NOT = { has_idea = mdr_aft_last_stand } } add_timed_idea = { idea = mdr_aft_last_stand days = 61 } }
    if = { limit = { tag = UKR has_country_flag = mdr_aft_railSOV SOV = { is_ai = yes has_war_with = UKR } } mdr_aft_ukr_line = yes }
    if = { limit = { has_idea = mdr_aft_counter NOT = { has_country_flag = mdr_aft_lost_ground } } remove_ideas = mdr_aft_counter }
}"""
# What is already occupied on the first day is the line of that day, not an advance.
start_rails = "every_state = { limit = { NOT = { is_controlled_by = OWNER } } set_state_flag = mdr_aft_first_line } " + start_rails

# AI orders, tied to the flag of each war, so they work in both starts and also in the forced wars of the diagnostic.
RAIL_PAIRS = sorted(set(re.findall(r"(?:^|[\s{])([A-Z]{3}) = \{ set_country_flag = \{ flag = mdr_aft_rail(\w{3})\b", effects + start_rails)))
OPEN = {("AZE", "NKR"), ("SOV", "UKR"), ("UKR", "SOV"), ("AFG", "TAL"), ("TAL", "AFG")}      # these do move: see their own strategies
def order(k, a, b, enable, go, prio, how="careful"):
    return (f"mdr_aft_{k}_{a}_{b} = {{ allowed = {{ original_tag = {a} }} enable = {{ is_ai = yes has_war_with = {b} {b} = {{ is_ai = yes }} has_country_flag = mdr_aft_rail{b} {enable} }} abort_when_not_enabled = yes "
            f"ai_strategy = {{ type = front_control country_trigger = {{ tag = {b} }} priority = {prio} ordertype = front execute_order = {go} execution_type = {how} }} }}\n")
for a, b in RAIL_PAIRS:
    if (a, b) not in OPEN: SOV_AI += order("quiet", a, b, "", "no", 900)
    SOV_AI += order("over", a, b, "has_idea = mdr_aft_overreach", "no", 960) + order("back", a, b, f"has_idea = mdr_aft_counter {b} = {{ has_idea = mdr_aft_overreach }}", "yes", 950, "balanced")
# Azerbaijan stops once it has what it got in reality; Russia, once it has the south and Luhansk (Donetsk goes on by attrition until 2025).
SOV_AI += order("goal", "AZE", "NKR", "1036 = { is_controlled_by = AZE } 1037 = { is_controlled_by = AZE }", "no", 940)
SOV_AI += order("goal", "SOV", "UKR", "date > 2022.4.6 " + " ".join(f"{s} = {{ is_controlled_by = SOV }}" for s in KEEP), "no", 940)

# Games saved before 25 December 2026 carry the flags with the at sign, that nothing could read. Once, in the wars still being fought.
effects += "\nmdr_aft_rail_rename = {\n" + "".join(f"    if = {{ limit = {{ country_exists = {a} {a} = {{ has_country_flag = mdr_aft_rail@{b} has_war_with = {b} }} }} {a} = {{ clr_country_flag = mdr_aft_rail@{b} set_country_flag = {{ flag = mdr_aft_rail{b} days = 1970 value = 1 }} }} }}\n" for a, b in RAIL_PAIRS) + "}"




# ---------------------------------------------------------------- Iran without Raisi (May and July 2024) and the Riyadh pact (September 2025). Last on purpose: the numbers of the news stay the same.
# Millennium Dawn keeps Raisi until its election of March 2025, with him as a candidate: make_scenario_2020.py skips that election once ours was held.
ISLREP = ("sigue la república islámica con presidente", "PER = { has_government = communism NOT = { has_country_flag = PER_presidency_abolished } NOT = { has_country_flag = PER_turn_off_IR_stuff } }")
m.ev(217, ("Niebla en Varzaqán", "Fog over Varzaqan"), ("El presidente volvía de inaugurar una represa en la frontera con Azerbaiyán. De tres helicópteros aterrizaron dos. Los equipos de rescate tardaron quince horas en encontrar el tercero, en una ladera quemada. La Constitución da cincuenta días para elegir a otro.",
     "The president was on his way back from opening a dam on the border with Azerbaijan. Of three helicopters, two landed. Rescue teams took fifteen hours to find the third, on a burnt hillside. The Constitution gives fifty days to elect another."),
     [O(("Cinco días de luto.", "Five days of mourning."), f"add_stability = -0.023 add_political_power = -17 {ok('rai')} " + hid("if = { limit = { has_idea = PER_raisi_idea } remove_ideas = PER_raisi_idea }"), YES, tt=("Ebrahim Raisi deja de ser presidente. Habrá elecciones el 5 de julio.", "Ebrahim Raisi is no longer president. There will be an election on 5 July."))], "GFX_chairman_of_iran")
plain_step("rai", "2024.5.19", "Muere el presidente Raisi", ex("PER") + [quiet("PER"), ISLREP, ("Raisi es el presidente", "PER = { has_idea = PER_raisi_idea }")], fire("PER", 217), "PER = { NOT = { has_idea = PER_raisi_idea } }", "PER",
    (("El tercer helicóptero", "The Third Helicopter"), ("Ebrahim Raisi, presidente de Irán, murió con su canciller y otras seis personas al chocar contra una montaña en medio de la niebla. Volaban en un aparato estadounidense de los años setenta, sin repuestos por las sanciones.",
     "Ebrahim Raisi, the president of Iran, died with his foreign minister and six other people when they hit a mountain in the fog. They were flying in an American machine from the seventies, without spare parts because of the sanctions."), "GFX_soldiers_helicopter"), uses="evento propio; quita `PER_raisi_idea` de MD")
m.idea("mdr_aft_jalili", "resistance", {"stability_factor": -0.027, "political_power_factor": 0.043, "drift_defence_factor": 0.07, "return_on_investment_modifier": -0.013},
       "Presidencia de Jalili", "Jalili Presidency", "El antiguo negociador nuclear cree que las sanciones se aguantan y que conversar con Washington es perder el tiempo.",
       "The former nuclear negotiator believes that sanctions can be endured and that talking to Washington is a waste of time.")
def per_president(party, rest): return hid(f"set_temp_variable = {{ rul_party_temp = {party} }} change_ruling_party_effect = yes PER_scripted_effect_finish_election = yes add_to_variable = {{ iranian_president_change = 1 }} {rest}")
m.ev(218, ("Segunda vuelta", "Second Round"), ("En la primera vuelta fue a votar el cuarenta por ciento, menos que nunca. Quedan dos: un cirujano que quiere volver a hablar con Occidente y aflojar con el velo, y el negociador que durante años dijo que no a todo.",
     "In the first round forty per cent turned out, fewer than ever. Two are left: a surgeon who wants to talk to the West again and ease off on the veil, and the negotiator who for years said no to everything."),
     [O(("Masud Pezeshkian.", "Masoud Pezeshkian."), f"add_stability = 0.027 {ok('pez')} " + per_president(8, "set_country_flag = PER_president_pezeshkian add_ideas = PER_pezeshkian_idea"), YES, tt=("Los moderados llegan a la presidencia. El líder supremo no cambia.", "The moderates take the presidency. The supreme leader does not change.")),
      O(("Said Jalili.", "Saeed Jalili."), f"add_war_support = 0.029 {no('pez')} " + per_president(9, "add_timed_idea = { idea = mdr_aft_jalili days = 1460 }"), NO, tt=("Los principalistas conservan la presidencia. El líder supremo no cambia.", "The principlists keep the presidency. The supreme leader does not change."))], "GFX_election")
plain_step("pez", "2024.7.5", "Irán elige a Pezeshkian", ex("PER") + [quiet("PER"), ISLREP, ("murió Raisi", has("rai"))], fire("PER", 218), "PER = { has_idea = PER_pezeshkian_idea }", "PER",
    (("Un cirujano en Teherán", "A Surgeon in Tehran"), ("Masud Pezeshkian gana la presidencia de Irán con el 54% de los votos. Promete negociar el fin de las sanciones. Las decisiones que importan las sigue tomando otro.",
     "Masoud Pezeshkian wins the Iranian presidency with 54% of the vote. He promises to negotiate an end to the sanctions. The decisions that matter are still taken by someone else."), "GFX_iranian_republic_world"), uses="evento propio con los efectos de MD para sus presidentes (`PER_scripted_effect_finish_election`, `PER_pezeshkian_idea`)")

m.idea("mdr_aft_riyadh_pact", "international_treaty", {"army_core_defence_factor": 0.031, "war_support_factor": 0.019, "political_power_factor": -0.013},
       "Pacto de Riad", "Riyadh Pact", "Arabia Saudita y Pakistán firmaron que un ataque contra uno es un ataque contra los dos. Sobre las armas nucleares, el texto no dice nada y los ministros se contradicen.",
       "Saudi Arabia and Pakistan signed that an attack on one is an attack on both. About nuclear weapons the text says nothing, and the ministers contradict each other.")
effects += f"""
mdr_aft_riyadh_go = {{
    SAU = {{ if = {{ limit = {{ NOT = {{ has_guaranteed = PAK }} }} give_guarantee = PAK }} add_ideas = mdr_aft_riyadh_pact {influence('SAU', 'PAK', 2.3)} }}
    PAK = {{ if = {{ limit = {{ NOT = {{ has_guaranteed = SAU }} }} give_guarantee = SAU }} add_ideas = mdr_aft_riyadh_pact }}
    {both('SAU', 'PAK', 'diplomatic_support')}
    if = {{ limit = {{ country_exists = RAJ }} {op('RAJ', 'SAU', 'usa_fp_diplomatic_protest')} }}
    {ok('rpk')}
}}"""
m.ev(219, ("Una firma en Riad", "A Signature in Riyadh"), ("Hace una semana Israel bombardeó Doha, con una base estadounidense a treinta kilómetros. El acuerdo entre Arabia Saudita y Pakistán llevaba años en un cajón: soldados y experiencia de un lado, dinero del otro. Una sola frase es nueva: un ataque contra uno es un ataque contra los dos.",
     "A week ago Israel bombed Doha, with an American base thirty kilometres away. The agreement between Saudi Arabia and Pakistan had been in a drawer for years: soldiers and experience on one side, money on the other. Only one sentence is new: an attack on one is an attack on both."),
     [O(("Firmar.", "Sign."), "add_political_power = -29 mdr_aft_riyadh_go = yes", YES, tt=("Los dos países se garantizan la independencia.", "The two countries guarantee each other's independence.")),
      O(("Seguir como hasta ahora, sin papeles.", "Carry on as before, with no papers."), f"add_political_power = 19 {no('rpk')}", NO)], "GFX_treaty")
plain_step("rpk", "2025.9.17", "Pacto de defensa saudí-pakistaní", ex("SAU", "PAK") + [nowar("SAU", "PAK"), quiet("SAU"), quiet("PAK"), ("ninguno es súbdito", "SAU = { is_subject = no } PAK = { is_subject = no }"), ("no son ya aliados", "NOT = { SAU = { is_in_faction_with = PAK } }")],
    f"if = {{ limit = {{ SAU = {{ is_ai = yes }} PAK = {{ is_ai = no }} }} {fire('PAK', 219)} }} else = {{ {fire('SAU', 219)} }}", "SAU = { has_idea = mdr_aft_riyadh_pact }", "SAU",
    (("Un ataque contra uno", "An Attack on One"), ("Mohamed bin Salmán y Shehbaz Sharif firman un pacto de defensa mutua. Es la primera vez que un país árabe se cubre con uno que tiene la bomba. India dice que estudiará las consecuencias.",
     "Mohammed bin Salman and Shehbaz Sharif sign a mutual defence pact. It is the first time an Arab country has taken cover behind one that has the bomb. India says it will study the implications."), "GFX_news_bin_Salman"), uses="garantías mutuas, espíritu propio y opinión de India")
