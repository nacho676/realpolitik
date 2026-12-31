"""The 24 decisions of the eight countries with a tree of our own (design: herramientas/notas_decisiones_paises.md). Writes (do not edit by hand):
common/decisions/mdr_country_decisions.txt and its categories, common/scripted_effects/mdr_country_decisions.txt,
common/scripted_triggers/mdr_country_decisions.txt, common/ideas/mdr_country_decisions_ideas.txt,
common/opinion_modifiers/mdr_country_decisions_opinions.txt, events/mdr_country_decisions_events.txt and mdr_country_decisions_l_*.yml.
Run from the mod folder: python herramientas/make_country_decisions.py, then anotar_eventos.py, make_diag_opciones.py, make_diag_recientes.py
and herramientas/traduccion/respaldo.py.

Each decision calls its scripted effect mdr_cd_fx_<id>, so the diagnosis (make_diag_recientes.py) runs the same code. Those effects never use
ROOT: in the diagnosis ROOT is another country.
"""
from mdr_gen import HIST, O, Mod, influence, money

m = Mod("mdr_cdec", "make_country_decisions.py")
NEG = "GFX_decision_generic_"

# ---- small pieces
gdp = lambda pct: money(f"{{ value = gdp_total multiply = {pct / 100:.5f} }}")
debt = lambda pct: f"set_temp_variable = {{ debt_change = {{ value = gdp_total multiply = {pct / 100:.5f} }} }} modify_debt_effect = yes"
invest = lambda pct: f"set_temp_variable = {{ int_investment_change = {{ value = gdp_total multiply = {pct / 100:.5f} }} }} modify_international_investment_effect = yes"
opinion = lambda who, n: f"set_temp_variable = {{ mdr_cd_points = {n} }} mdr_cd_{who}_opinion = yes"
popular = lambda n: f"set_temp_variable = {{ party_popularity_increase = {n} }} change_relative_party_popularity = yes"
like = lambda tag, mod: f"if = {{ limit = {{ country_exists = {tag} }} {tag} = {{ add_opinion_modifier = {{ target = PREV modifier = mdr_cd_{mod} }} }} }}"
sway = lambda tag, n: f"if = {{ limit = {{ country_exists = {tag} }} {influence(tag, 'THIS', n)} }}"
idea = lambda i, d: f"add_timed_idea = {{ idea = mdr_cds_{i} days = {d} }}"
command = lambda n: f"add_command_power = -{n}"
calm = lambda n: f"set_temp_variable = {{ mdr_cd_protest = {n} }} mdr_cd_calm_streets = yes"
stab = lambda n: f"add_stability = {n}"
zero = lambda t: f"modifier = {{ factor = 0 {t} }}"
times = lambda n, t: f"modifier = {{ factor = {n} {t} }}"
POOR, WAR, DEBT = "mdr_cd_poor = yes", "has_war = yes", "check_variable = { mdr_debt_risk > 150 }"
VERY_CORRUPT = "OR = { has_idea = corruption_level_09 has_idea = corruption_level_10 }"
CORRUPT = "OR = { has_idea = corruption_level_07 has_idea = corruption_level_08 has_idea = corruption_level_09 has_idea = corruption_level_10 }"
def votes(*months):
    """The nine months before each real election (year, month)."""
    out = []
    for y, mo in months:
        a, b = (y, mo - 9) if mo > 9 else (y - 1, mo + 3)
        out.append(f"AND = {{ date > {a}.{b}.1 date < {y}.{mo}.1 }}")
    return "OR = { " + " ".join(out) + " }"
SAF_VOTES = votes((2004, 4), (2009, 4), (2014, 5), (2019, 5), (2024, 5), (2029, 5))
TAI_VOTES = votes((2004, 3), (2008, 3), (2012, 1), (2016, 1), (2020, 1), (2024, 1), (2028, 1))
PAK_VOTES = votes((2002, 10), (2008, 2), (2013, 5), (2018, 7), (2024, 2), (2029, 2))
PHI_VOTES = votes((2004, 5), (2010, 5), (2016, 5), (2022, 5), (2028, 5))
MONTHS = {}
def months(a, b):
    """Only from month a to month b, with a line that says so."""
    MONTHS[a, b] = 1
    return f"custom_trigger_tooltip = {{ tooltip = mdr_cd_months_{a}_{b}_tt check_variable = {{ global.month > {a - 1} }} check_variable = {{ global.month < {b + 1} }} }}"

DECS, CATS, FX, IDEAS = [], {}, [], []
def spirit(i, pic, mods, es, en, des, den):
    m.idea("mdr_cds_" + i, pic, mods, es, en, des, den)
    IDEAS.append(i)

def dec(tag, i, icon, cost, again, visible, fx, base, ai, es, en, des, den, cp=0, available="", season=False, broke_ok=False, extra="", remove=""):
    """fx: what it does. ai: modifiers. season: it does not wait for the other decisions of the country. broke_ok: it brings money in, so debt does not stop the AI."""
    key = f"mdr_cd_{i}"
    m.loc(key, es, en)
    m.loc(key + "_desc", des, den)
    m.used.add(NEG + icon)
    FX.append((tag, i, fx))
    av = "" if broke_ok else "NOT = { has_active_mission = bankruptcy_incoming_collapse } "
    if cp:
        av += f"command_power > {cp} "
        fx = command(cp) + " "
    else:
        fx = ""
    rem = f"remove_effect = {{ log = \"[GetDateText]: [Root.GetName]: Decision remove {key}\" {remove} }}" if remove else ""
    DECS.append((tag, f"""{key} = {{ icon = {NEG}{icon} cost = {cost} days_re_enable = {again} fixed_random_seed = no
        visible = {{ {visible} }}
        available = {{ {av}{available} }}
        {extra}
        complete_effect = {{ log = "[GetDateText]: [Root.GetName]: Decision {key}" {fx} mdr_cd_fx_{i} = yes
            hidden_effect = {{ set_country_flag = {{ flag = mdr_cd_recent days = 97 value = 1 }} }} }}
        {rem}
        ai_will_do = {{ base = {base} {ai} {'' if broke_ok else zero(DEBT)} {'' if season else zero('has_country_flag = mdr_cd_recent')} }} }}"""))

# ---------------------------------------------------------------- Argentina
dec("ARG", "arg_river", "construction", 29, 1095, "date > 2019.7.1",
    f"{gdp(-0.11)} {idea('arg_river', 180)} {opinion('rural', 4)} {like('PAR', 'helped')} {stab(-0.01)}",
    7, times(3, POOR) + zero(WAR),
    "Dragar el Paraná", "Dredge the Paraná",
    "El río está en su nivel más bajo en unas ocho décadas y los barcos salen de Rosario a media carga. Dragar cuesta, y nadie sabe cuánto va a durar la bajante. Los vecinos de los humedales van a protestar.",
    "The river is at its lowest level in some eight decades and ships leave Rosario half loaded. Dredging costs money, and nobody knows how long the low water will last. The people of the wetlands will protest.")
spirit("arg_river", "generic_trade", dict(resource_export_multiplier_modifier=0.037, agriculture_tax_modifier=0.043),
    "Paraná dragado", "Dredged Paraná",
    "Los barcos vuelven a salir de Rosario con la bodega llena, mientras el canal no se tape otra vez.",
    "Ships leave Rosario with full holds again, for as long as the channel stays clear.")

dec("ARG", "arg_mile", "naval", 0, 730, "date > 2016.3.1 any_owned_state = { is_coastal = yes }",
    f"{gdp(-0.06)} {idea('arg_mile', 365)} {stab(0.013)} {like('CHI', 'fishing')} "
    "random_list = { 73 = { custom_effect_tooltip = mdr_cd_mile_quiet_tt } 27 = { custom_effect_tooltip = mdr_cd_mile_incident_tt hidden_effect = { ARG = { country_event = { id = mdr_cdec.1 days = 23 } } } } }",
    5, times(2, "has_government = nationalist") + zero("OR = { has_idea = mdr_arg_swap_china has_opinion = { target = CHI value > 47 } }"),
    "Patrullar la milla 201", "Patrol Mile 201",
    "Cientos de poteros, casi todos chinos, pescan calamar pegados a la zona económica. En 2016 la Prefectura hundió uno. Mandar los guardacostas sirve, pero puede terminar mal.",
    "Hundreds of squid jiggers, most of them Chinese, fish right along the edge of the economic zone. In 2016 the coast guard sank one. Sending the cutters works, but it can end badly.",
    cp=23, available="has_war = no")
spirit("arg_mile", "navy_strengthened", dict(tax_gain_multiplier_modifier=0.004, resource_export_multiplier_modifier=0.011, experience_gain_navy_factor=0.07),
    "Guardacostas en la milla 201", "Cutters at Mile 201",
    "Más licencias pagas, menos calamar robado y tripulaciones con horas de mar.",
    "More paid licences, less stolen squid and crews with real time at sea.")
m.loc("mdr_cd_mile_quiet_tt", "La patrulla termina sin choques.", "The patrol ends without clashes.")
m.loc("mdr_cd_mile_incident_tt", "Un pesquero chino no obedece y hay que decidir qué hacer con él.", "A Chinese trawler ignores the orders and someone has to decide what to do with it.")
m.ev(1, ("El pesquero que no frena", "The Trawler That Won't Stop"),
    ("Un potero chino apagó las luces y enfila hacia aguas internacionales con las redes llenas. El guardacostas ya disparó al aire. El capitán pide instrucciones: tirar al casco o dejarlo ir.",
     "A Chinese jigger has turned off its lights and is running for international waters with full holds. The cutter has already fired into the air. The captain asks for orders: shoot at the hull or let it go."),
    [O(("Tirar al casco", "Fire at the hull"), f"{stab(0.007)} {popular(0.013)} {like('CHI', 'sunk')} {invest(-0.07)}",
       "base = 37 modifier = { factor = 3 has_government = nationalist } modifier = { factor = 0.3 has_opinion = { target = CHI value > 17 } }"),
     O(("Dejarlo ir", "Let it go"), f"{stab(-0.009)} {popular(-0.011)}", "base = 63")],
    pic="GFX_CHI_event_navy_ship")

dec("ARG", "arg_dengue", "welfare", 17, 330, "date > 2009.1.1",
    f"{gdp(-0.07)} {stab(0.011)} {idea('arg_dengue', 150)}",
    9, zero(POOR),
    "Fumigar contra el dengue", "Spray Against Dengue",
    "Cada verano el mosquito baja un poco más al sur. Las epidemias de 2009, 2016, 2020 y 2024 fueron cada vez peores. Hay que fumigar y descacharrar antes del otoño, y volver a hacerlo el año que viene.",
    "Every summer the mosquito reaches a little further south. The epidemics of 2009, 2016, 2020 and 2024 were each worse than the last. Spraying has to happen before autumn, and again next year.",
    available=months(1, 4), season=True)
spirit("arg_dengue", "health_care", dict(monthly_population=0.017, productivity_growth_modifier=0.0013),
    "Campaña contra el dengue", "Dengue Campaign",
    "Menos patios con agua estancada y menos camas ocupadas en el norte.", "Fewer yards with standing water and fewer hospital beds taken up in the north.")

# ---------------------------------------------------------------- Mongolia
dec("MON", "mon_coal", "arrest", 61, 1825, f"OR = {{ date > 2022.12.1 {CORRUPT} }}",
    f"decrease_corruption = yes {stab(0.027)} {calm(17)} {idea('mon_coal', 270)} {like('CHI', 'coal')} {popular(-0.019)}",
    6, times(4, "has_stability < 0.4") + zero("has_elections = no"),
    "Abrir el expediente del carbón robado", "Open the Stolen Coal File",
    "Millones de toneladas de Tavan Tolgoi cruzaron a China sin figurar en ningún papel. En diciembre de 2022 miles de personas lo reclamaron en la plaza Sukhbaatar, con treinta grados bajo cero. Los nombres del expediente son del partido.",
    "Millions of tonnes from Tavan Tolgoi crossed into China without appearing on any paper. In December 2022 thousands of people filled Sükhbaatar Square over it, at thirty below zero. The names in the file belong to the party.")
spirit("mon_coal", "coal", dict(resource_export_multiplier_modifier=-0.047),
    "Contratos de carbón bajo revisión", "Coal Contracts Under Review",
    "Los camiones esperan en la aduana mientras los fiscales revisan contrato por contrato.", "Trucks wait at customs while prosecutors go through the contracts one by one.")

dec("MON", "mon_fuel", "operation", 0, 330, "date > 2011.4.1",
    f"{gdp(-0.43)} {idea('mon_fuel', 240)} {stab(0.009)} {sway('SOV', 1.7)}",
    8, zero(POOR),
    "Llenar los tanques antes del invierno", "Fill the Tanks Before Winter",
    "Casi todo el combustible llega de Rusia, y en 2011 un corte dejó las estaciones secas. Comprar en otoño sale caro, pero comprar en enero sale peor. Moscú sabe quién necesita a quién.",
    "Almost all the fuel comes from Russia, and in 2011 a cut left the stations dry. Buying in autumn is expensive, but buying in January is worse. Moscow knows who needs whom.",
    available="NOT = { has_war_with = SOV } " + months(8, 10), season=True)
spirit("mon_fuel", "generic_stockpile_fuel", dict(army_fuel_consumption_factor=-0.07, supply_consumption_factor=-0.053),
    "Tanques llenos", "Full Tanks",
    "Hay gasoil para el invierno en Ulán Bator y en los puestos de frontera.", "There is diesel for the winter in Ulaanbaatar and at the border posts.")

dec("MON", "mon_corridor", "china", 31, 730, "date > 2020.9.1 country_exists = CHI",
    f"{gdp(-0.21)} {idea('mon_corridor', 540)} {sway('CHI', 1.9)} {stab(-0.008)}",
    7, times(2, POOR) + zero("has_opinion = { target = CHI value < -20 }"),
    "Corredor verde en Gashuun Sukhait", "Green Corridor at Gashuun Sukhait",
    "China cerró la frontera por el COVID y la fila de camiones de carbón llega al horizonte. Un paso sin contacto, con contenedores que cambian de camión sin que los choferes se crucen, puede moverla. Las reglas las pone Pekín.",
    "China closed the border over COVID and the line of coal trucks reaches the horizon. A contactless crossing, where containers change trucks and the drivers never meet, can get it moving. Beijing sets the rules.",
    available="NOT = { has_war_with = CHI }")
spirit("mon_corridor", "economic_motivated_mining", dict(resource_export_multiplier_modifier=0.053, mdr_pollution_factor=0.017),
    "Corredor verde", "Green Corridor",
    "El carbón vuelve a cruzar, y el polvo de la ruta también.", "Coal is crossing again, and so is the dust from the road.")

# ---------------------------------------------------------------- Pakistan
dec("PAK", "pak_polio", "civil_support", 0, 365, "date > 2012.12.1",
    f"{gdp(-0.03)} {stab(0.012)} {' '.join(like(t, 'health') for t in ('USA', 'ENG', 'JAP', 'GER'))} "
    "random_list = { 67 = { custom_effect_tooltip = mdr_cd_polio_ok_tt } 33 = { custom_effect_tooltip = mdr_cd_polio_attack_tt add_stability = -0.019 add_war_support = -0.013 } }",
    7, zero("has_civil_war = yes"),
    "Vacunar casa por casa contra la polio", "Vaccinate Door to Door Against Polio",
    "Pakistán es uno de los dos países donde la polio nunca se fue. Desde 2012 matan a las vacunadoras y a los policías que las cuidan. Cada campaña sale con escolta.",
    "Pakistan is one of the two countries polio never left. Since 2012 vaccinators and the police who guard them have been murdered. Every campaign goes out with an escort.",
    cp=27)
m.loc("mdr_cd_polio_ok_tt", "La campaña termina sin ataques.", "The campaign ends without attacks.")
m.loc("mdr_cd_polio_attack_tt", "Matan a un equipo de vacunadoras y a su escolta.", "A team of vaccinators and its escort are killed.")

dec("PAK", "pak_hawala", "police_action", 41, 1095, "OR = { date > 2023.9.1 check_variable = { mdr_debt_level > 1 } }",
    f"{gdp(0.37)} {opinion('bankers', 5)} {opinion('business', -6)} "
    "random_list = { 79 = { custom_effect_tooltip = mdr_cd_clean_tt } 21 = { increase_corruption = yes } }",
    5, times(5, POOR) + zero(PAK_VOTES),
    "Allanar las casas de cambio clandestinas", "Raid the Illegal Money Changers",
    "Los dólares salen por el hawala y el azúcar por la frontera afgana. En septiembre de 2023 los militares allanaron las cuevas y la rupia se recuperó en semanas. Los comerciantes no lo olvidan, y la aduana cobra su parte.",
    "Dollars leave through hawala and sugar through the Afghan border. In September 2023 the army raided the dealers and the rupee recovered in weeks. Traders do not forget it, and customs takes its cut.",
    cp=19, broke_ok=True)
m.loc("mdr_cd_clean_tt", "Nadie se queda con un vuelto.", "Nobody pockets the difference.")

dec("PAK", "pak_donors", "fundraising", 57, 1095,
    f"OR = {{ has_country_flag = mdr_disaster_grave AND = {{ {HIST} OR = {{ AND = {{ date > 2010.8.1 date < 2011.8.1 }} AND = {{ date > 2022.9.1 date < 2023.9.1 }} }} }} }}",
    f"{gdp(0.83)} {debt(0.277)} {opinion('unions', -4)} mdr_cd_donor_sway = yes",
    25, zero("mdr_is_under_western_sanctions = yes"),
    "Conferencia de donantes tras el desastre", "Donors' Conference After the Disaster",
    "En Ginebra, en enero de 2023, el mundo prometió miles de millones por las inundaciones. Una parte llega como préstamo, y quien más pone quiere ver reformas.",
    "In Geneva, in January 2023, the world pledged billions after the floods. Part of it comes as loans, and whoever gives the most wants to see reforms.",
    broke_ok=True)

# ---------------------------------------------------------------- Mexico
dec("MEX", "mex_sargassum", "naval", 0, 330, "date > 2015.5.1",
    f"{gdp(-0.05)} {idea('mex_sargassum', 180)}",
    8, zero(f"OR = {{ {WAR} {POOR} }}"),
    "Recoger el sargazo", "Clear the Sargassum",
    "Toneladas de algas pardas tapan las playas de Cancún y Tulum y huelen a huevo podrido. La Marina las junta en el agua antes de que lleguen a la arena, con barcos que no hacen otra cosa todo el verano.",
    "Tonnes of brown seaweed cover the beaches of Cancún and Tulum and smell of rotten eggs. The Navy gathers it at sea before it reaches the sand, with ships that do nothing else all summer.",
    cp=13, available=months(4, 9), season=True)
spirit("mex_sargassum", "tourism", dict(corporate_tax_income_multiplier_modifier=0.013, max_command_power=-7),
    "Playas sin sargazo", "Beaches Free of Sargassum",
    "Los hoteles del Caribe siguen llenos mientras la Marina junta algas.", "The hotels of the Caribbean stay full while the Navy gathers seaweed.")

dec("MEX", "mex_screwworm", "police_action", 33, 730, "date > 2024.11.1",
    f"{gdp(-0.09)} {opinion('rural', 7)} {like('USA', 'helped')} {idea('mex_screwworm', 365)} {like('GUA', 'cattle')} {stab(-0.007)}",
    9, times(2, "country_exists = USA USA = { has_opinion = { target = ROOT value < 17 } }"),
    "Cerco contra el gusano barrenador", "Cordon Against the Screwworm",
    "Estados Unidos cerró la frontera al ganado mexicano por un gusano que se come vivos a los animales. Hacen falta moscas estériles, trampas y retenes en el sur, donde entra ganado de Guatemala sin papeles.",
    "The United States closed its border to Mexican cattle over a worm that eats animals alive. It takes sterile flies, traps and checkpoints in the south, where undocumented cattle come in from Guatemala.")
spirit("mex_screwworm", "farmers", dict(agriculture_tax_modifier=0.037, resource_export_multiplier_modifier=0.009),
    "Ganado con certificado", "Certified Cattle",
    "Los corrales de Chihuahua y Sonora vuelven a mandar becerros al norte.", "The pens of Chihuahua and Sonora are sending calves north again.")

dec("MEX", "mex_monterrey", "construction", 0, 1825, "date > 2022.3.1",
    f"{gdp(-0.23)} {stab(0.023)} {calm(13)} {idea('mex_monterrey', 730)} {idea('mex_dry_fields', 270)} {opinion('rural', -8)}",
    6, times(3, "has_stability < 0.45"),
    "Agua de emergencia para Monterrey", "Emergency Water for Monterrey",
    "Las presas están secas y cinco millones de personas tienen agua unas horas por día. Se puede traer de los distritos de riego y de los pozos de las cerveceras. Los agricultores van a pagar la cuenta.",
    "The reservoirs are dry and five million people get water for a few hours a day. It can be brought from the irrigation districts and the breweries' wells. The farmers will foot the bill.")
spirit("mex_monterrey", "water_conservation", dict(productivity_growth_modifier=0.0021, civilian_factories_productivity=0.013),
    "Agua para Monterrey", "Water for Monterrey",
    "Las fábricas de Nuevo León no paran por falta de agua.", "The factories of Nuevo León do not stop for lack of water.")
spirit("mex_dry_fields", "water_crisis", dict(agriculture_tax_modifier=-0.031, mdr_food_production_factor=-0.023),
    "Riego cedido a la ciudad", "Irrigation Given Up to the City",
    "Mientras se tiende el acueducto, el campo del noreste riega con lo que queda.", "While the pipeline is being laid, the fields of the northeast water with whatever is left.")

# ---------------------------------------------------------------- Taiwan
dec("TAI", "tai_fruit", "taiwan", 0, 730, "date > 2021.3.1 country_exists = CHI CHI = { has_opinion = { target = ROOT value < 0 } }",
    f"{gdp(-0.04)} {opinion('rural', 6)} add_war_support = 0.011 {like('JAP', 'fruit')} {like('CHI', 'defied')} "
    f"if = {{ limit = {{ has_country_flag = mdr_cd_fruit_before }} set_temp_variable = {{ party_index = 1 }} {popular(0.009)} }} hidden_effect = {{ set_country_flag = mdr_cd_fruit_before }}",
    8, zero("OR = { check_variable = { ruling_party < 2 } check_variable = { ruling_party = 13 } has_global_flag = mdr_path_twn_convergencia }"),
    "Comprar la fruta vetada", "Buy the Banned Fruit",
    "Un viernes Pekín dejó de comprar ananás. Después siguieron la chirimoya, el pomelo y el mero. El gobierno compra la cosecha y Japón agota las cajas. Si se repite, más de uno va a preguntar si no conviene llevarse mejor con China.",
    "One Friday Beijing stopped buying pineapples. Custard apples, pomelos and grouper followed. The government buys the harvest and Japan sells out of crates. If it keeps happening, some will ask whether it would be better to get along with China.")

dec("TAI", "tai_spies", "intelligence_operation", 47, 730, "date > 2021.1.1",
    f"{idea('tai_spies', 540)} army_experience = -11 {stab(-0.011)} {like('CHI', 'defied')}",
    6, times(3, "country_exists = CHI CHI = { OR = { has_wargoal_against = ROOT is_justifying_wargoal_against = ROOT } }") + zero("has_global_flag = mdr_path_twn_convergencia"),
    "Cazar espías en los cuarteles", "Hunt Spies in the Barracks",
    "Coroneles retirados, un teniente que firmó que se rendiría, un piloto que ofreció su helicóptero. Los procesados por espiar para China se multiplicaron desde 2021. Investigar a los propios oficiales deja heridas.",
    "Retired colonels, a lieutenant who signed a promise to surrender, a pilot who offered his helicopter. Cases of spying for China have multiplied since 2021. Investigating your own officers leaves scars.",
    cp=31)
spirit("tai_spies", "secret_police", dict(enemy_operative_detection_chance_factor=0.13, planning_speed=0.037),
    "Cuarteles revisados", "Vetted Barracks",
    "Los planes de defensa ya no llegan a Fujian antes que a los batallones.", "Defence plans no longer reach Fujian before they reach the battalions.")

dec("TAI", "tai_power", "electricity", 37, 730, "date > 2022.6.1",
    f"{stab(-0.018)} {gdp(0.31)} {opinion('business', -5)} {idea('tai_power', 365)}",
    4, times(4, "check_variable = { treasury_rate < 0 }") + zero(TAI_VOTES),
    "Subir la luz para salvar a Taipower", "Raise Power Prices to Save Taipower",
    "Taipower vende la luz por debajo de lo que le cuesta el gas y pierde una fortuna cada trimestre. Subir la tarifa la salva. Las fábricas de chips lo pueden pagar; las lavanderías, no tanto.",
    "Taipower sells electricity for less than the gas costs it and loses a fortune every quarter. Raising the price saves it. Chip plants can afford it; laundries, not so much.",
    broke_ok=True)
spirit("tai_power", "electric_bulb", dict(consumer_goods_factor=0.009),
    "Tarifas más altas", "Higher Power Bills",
    "La boleta de la luz sube y con ella un poco de todo lo demás.", "The power bill goes up, and a little of everything else with it.")

# ---------------------------------------------------------------- South Africa
dec("SAF", "saf_diesel", "electricity", 0, 365, "OR = { has_idea = mdr_saf_load_shedding AND = { date > 2014.11.1 has_an_energy_deficit = yes } }",
    f"{gdp(-0.47)} {idea('saf_diesel', 180)} {stab(0.014)}",
    7, times(3, SAF_VOTES) + zero(POOR),
    "Quemar diésel para que no se corte la luz", "Burn Diesel to Keep the Lights On",
    "Eskom tiene turbinas pensadas para una hora de emergencia y las prende todo el día. Es la electricidad más cara del país. No arregla ni una caldera: cuando se acaba el diésel, vuelven los cortes.",
    "Eskom has turbines built for an hour of emergency and runs them all day. It is the most expensive electricity in the country. It does not fix a single boiler: when the diesel runs out, the cuts come back.")
spirit("saf_diesel", "generic_oil", dict(energy_gain_multiplier=0.063, productivity_growth_modifier=0.0033, stability_factor=0.023, mdr_pollution_factor=0.019),
    "Turbinas a diésel encendidas", "Diesel Turbines Running",
    "Compensa casi todo lo que quitan los apagones, mientras haya con qué pagar el diésel.", "It makes up for almost everything the blackouts take away, while there is money for the diesel.")

dec("SAF", "saf_cables", "police_action", 0, 730, "date > 2010.1.1",
    f"{gdp(-0.12)} {idea('saf_cables', 540)} {opinion('business', -3)}",
    7, zero(POOR),
    "Perseguir el robo de cables", "Go After the Cable Thieves",
    "Se llevan el cobre de los trenes, de las subestaciones y de las bombas de agua, y sale por el puerto como chatarra. Hay que cuidar las vías de noche y frenar la exportación de metal usado.",
    "They take the copper from railways, substations and water pumps, and it leaves through the port as scrap. The tracks have to be guarded at night and scrap metal exports held back.",
    cp=21)
spirit("saf_cables", "police_03", dict(industry_repair_factor=0.07, production_speed_infrastructure_factor=0.053, supply_consumption_factor=-0.031, resource_export_multiplier_modifier=-0.017),
    "Vías vigiladas", "Guarded Tracks",
    "Los trenes llegan y la chatarra no sale.", "The trains arrive and the scrap stays in the country.")

dec("SAF", "saf_grey", "political_discourse", 73, 2190, f"OR = {{ date > 2023.2.1 AND = {{ date > 2018.1.1 {CORRUPT} }} }}",
    f"{gdp(-0.04)} {popular(-0.013)}",
    12, zero("has_idea = mdr_saf_state_capture"),
    "Salir de la lista gris del GAFI", "Get Off the FATF Grey List",
    "En febrero de 2023 el GAFI puso a Sudáfrica bajo vigilancia porque casi nadie iba preso por lavar dinero. Salir lleva dos años de expedientes, y algunos apuntan a quienes donan al partido.",
    "In February 2023 the FATF put South Africa under watch because almost nobody went to prison for money laundering. Getting off takes two years of case files, and some point at the party's donors.",
    extra="days_remove = 730 modifier = { political_power_gain = -0.07 }",
    remove=f"mdr_cd_fx_saf_grey_end = yes")
SAF_END = f"decrease_corruption = yes {opinion('bankers', 8)} {invest(0.19)}"

# ---------------------------------------------------------------- Vietnam
dec("VIE", "vie_salt", "construction", 0, 1460, "date > 2016.2.1",
    f"{gdp(-0.19)} {opinion('rural', 6)} {idea('vie_salt', 730)} {idea('vie_shrimp', 365)}",
    8, zero(POOR),
    "Compuertas contra la sal en el Mekong", "Sluice Gates Against Salt in the Mekong",
    "Con el río bajo, el mar entra hasta noventa kilómetros y quema el arroz y los durianes. En 2016 y en 2020 se perdieron cosechas enteras. Las compuertas frenan la sal, y también a los peces y al camarón.",
    "When the river is low the sea comes in as far as ninety kilometres and burns the rice and the durians. In 2016 and 2020 whole harvests were lost. The gates stop the salt, and also the fish and the shrimp.",
    available=months(1, 4), season=True)
spirit("vie_salt", "agricultural_reforms", dict(mdr_food_production_factor=0.037, agricolture_productivity_modifier=0.031),
    "Compuertas del Mekong", "Mekong Sluice Gates",
    "El agua dulce llega a los arrozales de Ben Tre y Soc Trang.", "Fresh water reaches the rice fields of Ben Tre and Soc Trang.")
spirit("vie_shrimp", "generic_economic_decrease", dict(resource_export_multiplier_modifier=-0.023, mdr_fishing_food=-1.3),
    "Camaroneros sin salida al mar", "Shrimp Farmers Cut Off From the Sea",
    "Las esclusas cortan el paso a los peces y los criaderos de camarón tienen que empezar de nuevo.", "The gates block the fish, and the shrimp farms have to start over.")

dec("VIE", "vie_ration", "electricity", 0, 1095, "date > 2023.5.1",
    f"{idea('vie_ration', 120)} {gdp(0.29)} {stab(0.016)} add_political_power = 24 {invest(-0.13)} {opinion('bankers', -4)}",
    4, times(3, "has_an_energy_deficit = yes"),
    "Racionar la luz del norte", "Ration Power in the North",
    "Con los embalses vacíos no alcanza para todos. En junio de 2023 se apagaron los parques industriales de Bac Ninh y Bac Giang, con Samsung y Foxconn adentro. En las casas hubo ventilador; los inversores tomaron nota.",
    "With the reservoirs empty there is not enough for everyone. In June 2023 the industrial parks of Bac Ninh and Bac Giang went dark, with Samsung and Foxconn inside. Homes kept their fans; investors took note.",
    broke_ok=True)
spirit("vie_ration", "factory_strikes", dict(industrial_capacity_factory=-0.043, production_speed_industrial_complex_factor=-0.071, energy_use_multiplier=-0.037),
    "Fábricas por turnos", "Factories on Rotation",
    "Los parques industriales del norte trabajan los días que les toca.", "The industrial parks of the north work on the days they are given.")

dec("VIE", "vie_sign", "speech", 44, 1095, "OR = { date > 2022.6.1 has_completed_focus = mdr_vnm_PB1 }",
    f"{idea('vie_sign', 365)} random_list = {{ 55 = {{ custom_effect_tooltip = mdr_cd_clean_tt }} 45 = {{ increase_corruption = yes }} }}",
    5, zero(VERY_CORRUPT),
    "Que los funcionarios vuelvan a firmar", "Get Officials to Sign Again",
    "Después de tantos arrestos nadie firma nada: ni una licitación, ni una ruta, ni la compra de vendas para un hospital. Prometer que un error de buena fe no lleva a la cárcel destraba las obras. Los de mala fe también escuchan.",
    "After so many arrests nobody signs anything: not a tender, not a road, not bandages for a hospital. Promising that an honest mistake will not mean prison gets things moving. The dishonest are listening too.")
spirit("vie_sign", "public_service_investment_idea", dict(production_speed_buildings_factor=0.047, political_power_factor=0.053),
    "Funcionarios que firman", "Officials Who Sign",
    "Los expedientes salen de los cajones.", "The files are coming out of the drawers.")

# ---------------------------------------------------------------- Philippines
OFW = "LEB LBA SYR IRQ ISR SAU KUW PER".split()
dec("PHI", "phi_ofw", "air", 19, 365, "OR = { " + " ".join(f"{t} = {{ exists = yes has_war = yes }}" for t in OFW) + " }",
    f"{gdp(-0.08)} {stab(0.022)} {popular(0.013)} {idea('phi_ofw', 270)}",
    10, times(2, PHI_VOTES),
    "Vuelos para traer a los OFW", "Flights to Bring the OFWs Home",
    "Millones de filipinos trabajan en casas, barcos y hospitales de Medio Oriente. Cuando estalla una guerra, como en Líbano en 2006 o en Libia en 2011, hay que ir a buscarlos. Vuelven vivos y sin trabajo, y deja de llegar lo que mandaban.",
    "Millions of Filipinos work in the homes, ships and hospitals of the Middle East. When a war breaks out, as in Lebanon in 2006 or Libya in 2011, someone has to go and get them. They come back alive and out of work, and the money they sent stops coming.")
spirit("phi_ofw", "generic_economic_decrease", dict(population_tax_income_multiplier_modifier=-0.017, productivity_growth_modifier=-0.0011),
    "Menos remesas", "Fewer Remittances",
    "Los repatriados buscan otro contrato y las familias viven de lo ahorrado.", "Those who came home are looking for a new contract, and their families live on savings.")

dec("PHI", "phi_swine", "scorched_earth", 23, 1095, "date > 2019.9.1",
    f"{gdp(-0.06)} {idea('phi_swine', 365)} {opinion('rural', -7)}",
    6, times(2, "has_stability < 0.5"),
    "Cerco contra la peste porcina", "Cordon Against Swine Fever",
    "La peste porcina africana mató millones de cerdos y el kilo de carne se fue por las nubes. El cerco obliga a sacrificar todo lo que hay a un kilómetro de cada foco, enfermo o sano. Los criadores de patio lo pierden todo.",
    "African swine fever killed millions of pigs and the price of pork went through the roof. The cordon means slaughtering everything within a kilometre of each outbreak, sick or healthy. Backyard farmers lose it all.")
spirit("phi_swine", "agricultural_investments_idea", dict(mdr_food_production_factor=0.029, consumer_goods_factor=-0.007),
    "Cerco sanitario porcino", "Swine Fever Cordon",
    "Menos focos, y el lechón vuelve de a poco a la mesa.", "Fewer outbreaks, and lechon is slowly returning to the table.")

dec("PHI", "phi_barges", "electricity", 0, 1095, "date > 2010.3.1",
    f"{gdp(-0.34)} {idea('phi_barges', 730)} random_list = {{ 82 = {{ custom_effect_tooltip = mdr_cd_clean_tt }} 18 = {{ increase_corruption = yes }} }}",
    9, zero(POOR),
    "Barcazas eléctricas para las islas", "Power Barges for the Islands",
    "Cuando Mindanao se queda a oscuras, lo más rápido es amarrar una barcaza con generadores y pagar lo que pidan. Quema fueloil y se contrata sin licitación.",
    "When Mindanao goes dark, the quickest fix is to moor a barge full of generators and pay whatever they ask. It burns fuel oil and it is hired without a tender.",
    available="has_an_energy_deficit = yes")
spirit("phi_barges", "electric_grid", dict(energy_gain_multiplier=0.071, mdr_pollution_factor=0.023),
    "Barcazas eléctricas", "Power Barges",
    "Generadores flotantes amarrados en los puertos del sur.", "Floating generators moored in the ports of the south.")

# ---- texts
NAMES = dict(ARG=("Asuntos argentinos", "Argentine Affairs"), MON=("Asuntos mongoles", "Mongolian Affairs"), PAK=("Asuntos paquistaníes", "Pakistani Affairs"),
    MEX=("Asuntos mexicanos", "Mexican Affairs"), TAI=("Asuntos taiwaneses", "Taiwanese Affairs"), SAF=("Asuntos sudafricanos", "South African Affairs"),
    VIE=("Asuntos vietnamitas", "Vietnamese Affairs"), PHI=("Asuntos filipinos", "Philippine Affairs"))
for t, (es, en) in NAMES.items():
    m.loc(f"mdr_cd_{t.lower()}_category", es, en)
    m.loc(f"mdr_cd_{t.lower()}_category_desc", "Problemas que vuelven cada tanto y que ningún enfoque arregla para siempre. Cada decisión tiene su costo y se puede repetir.",
          "Problems that keep coming back and that no focus fixes for good. Each decision has its price and can be repeated.")
ES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
EN = "January February March April May June July August September October November December".split()
for a, b in MONTHS:
    m.loc(f"mdr_cd_months_{a}_{b}_tt", f"Solo de {ES[a - 1]} a {ES[b - 1]}", f"Only from {EN[a - 1]} to {EN[b - 1]}")
m.loc("mdr_cd_calm_tt", "Fuerza de las protestas: §G-[?mdr_cd_protest|0]§!", "Protest strength: §G-[?mdr_cd_protest|0]§!")
m.loc("mdr_cd_donor_tt", "El mayor donante gana §Y2.3%§! de influencia sobre nosotros.", "The largest donor gains §Y2.3%§! influence over us.")
OPINIONS = dict(helped=(13, 0.17, "Resolvió un problema compartido", "Solved a shared problem"), health=(9, 0.17, "Lucha contra la polio", "Fight against polio"),
    fruit=(11, 0.17, "Compramos su fruta", "We buy their fruit"), fishing=(-13, 0.17, "Persigue a nuestros pesqueros", "Chases our fishing boats"),
    sunk=(-27, 0.13, "Hundió un pesquero nuestro", "Sank one of our trawlers"), coal=(-14, 0.17, "Frenó los contratos de carbón", "Held up the coal contracts"),
    cattle=(-11, 0.17, "Frenó nuestro ganado en la frontera", "Stopped our cattle at the border"), defied=(-12, 0.17, "Desafió a Pekín", "Defied Beijing"))
for k, (_, _, es, en) in OPINIONS.items():
    m.loc("mdr_cd_" + k, es, en)

# ---- files
cat = lambda t: f"mdr_cd_{t.lower()}_category"
order = list(NAMES)
assert len(DECS) == 24 and all(sum(t == x for t, _ in DECS) == 3 for x in order)
m.write("common/decisions/categories/mdr_country_categories.txt", " ".join(
    f"{cat(t)} = {{ icon = GFX_decision_category_generic_political_actions priority = 91 allowed = {{ original_tag = {t} }} }}" for t in order))
m.write("common/decisions/mdr_country_decisions.txt", " ".join(f"{cat(t)} = {{ {' '.join(d for x, d in DECS if x == t)} }}" for t in order))
m.write("common/scripted_triggers/mdr_country_decisions.txt", """
# Country scope. Less than 0.7% of its GDP in the treasury. A fixed figure would leave Mongolia always poor.
mdr_cd_poor = {
    set_temp_variable = { mdr_cd_floor = gdp_total }
    multiply_temp_variable = { mdr_cd_floor = 0.007 }
    check_variable = { treasury < mdr_cd_floor }
}""")
def faction(name, *ideas):
    """Opinion of an internal faction. A country without it gets a tenth of a point of stability for each point of opinion."""
    chain = " ".join(f"{'if' if k == 0 else 'else_if'} = {{ limit = {{ has_idea = {i} }} set_temp_variable = {{ temp_opinion = mdr_cd_points }} change_{i}_opinion = yes }}" for k, i in enumerate(ideas))
    return f"mdr_cd_{name}_opinion = {{ {chain} else = {{ mdr_cd_opinion_street = yes }} }}\n"
m.write("common/scripted_effects/mdr_country_decisions.txt",
    "# Input mdr_cd_points. Our countries do not all have the same internal factions: without the one we look for, the street answers.\n"
    + faction("rural", "farmers", "landowners") + faction("business", "small_medium_business_owners") + faction("bankers", "international_bankers") + faction("unions", "labour_unions")
    + """mdr_cd_opinion_street = { set_temp_variable = { mdr_cd_street = mdr_cd_points } multiply_temp_variable = { mdr_cd_street = 0.001 } add_stability = mdr_cd_street }
# Input mdr_cd_protest.
mdr_cd_calm_streets = {
    if = { limit = { check_variable = { protest_strength > 0 } } custom_effect_tooltip = mdr_cd_calm_tt
        hidden_effect = { subtract_from_variable = { protest_strength = mdr_cd_protest } clamp_variable = { var = protest_strength min = 0 max = 100 } } }
}
# The richest of the powers that run aid programmes and are not at war with this country gains influence over it.
mdr_cd_donor_sway = {
    custom_effect_tooltip = mdr_cd_donor_tt
    hidden_effect = {
        set_temp_variable = { mdr_cd_top = 0 }
        set_temp_variable = { mdr_cd_who = 0 }
        every_other_country = { limit = { mdr_is_aid_donor = yes NOT = { has_war_with = PREV } check_variable = { gdp_total > mdr_cd_top } }
            set_temp_variable = { mdr_cd_top = gdp_total } set_temp_variable = { mdr_cd_who = THIS.id } }
        if = { limit = { check_variable = { mdr_cd_top > 0 } }
            set_temp_variable = { percent_change = 2.3 } set_temp_variable = { tag_index = mdr_cd_who } set_temp_variable = { influence_target = THIS.id } change_influence_percentage = yes }
    }
}
""" + "\n".join(f"mdr_cd_fx_{i} = {{ {f} }}" for _, i, f in FX) + f"\nmdr_cd_fx_saf_grey_end = {{ {SAF_END} }}")
m.write_ideas("mdr_country_decisions_ideas")
m.write("common/opinion_modifiers/mdr_country_decisions_opinions.txt",
    "opinion_modifiers = { " + " ".join(f"mdr_cd_{k} = {{ value = {v} decay = {d} }}" for k, (v, d, _, _) in OPINIONS.items()) + " }")
m.write_events("mdr_country_decisions_events")
m.write_loc("mdr_country_decisions")
m.check_sprites(["GFX_decision_category_generic_political_actions"])
print(len(DECS), "decisions,", len(IDEAS), "spirits,", len(m.es), "texts")
