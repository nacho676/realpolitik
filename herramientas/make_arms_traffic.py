"""Surplus arms traffic (Realpolitik): sell equipment from the stockpile to militias, rebels and failed or sanctioned states.

Writes: common/decisions/mdr_traffic_decisions.txt, common/scripted_effects/mdr_traffic.txt, common/scripted_triggers/mdr_traffic_triggers.txt,
common/ideas/mdr_traffic_ideas.txt, events/mdr_traffic_events.txt and the texts.
The equipment really leaves the stockpile and reaches the buyer (send_equipment). Every shipment adds heat (mdr_tr_heat); weeks later a
hidden event rolls it against the press and the law. The arms export law (mdr_arm_*) decides what can be sold openly; the rest goes
through a broker, who charges, talks and remembers. Scandals reuse mdr_scandals.txt.
Run from the mod folder:  python herramientas/make_arms_traffic.py
"""
from mdr_gen import HIST, O, Mod, influence, money

m = Mod("mdr_tr", "make_arms_traffic.py")
# key: archetype, amount, reserve the seller keeps, price (billions), heat, icon, names and texts
PACK = {
    "rifles": ("infantry_weapons_type", 2300, 5100, 0.37, 9, "GFX_decision_weapon_on_tabel_dont_use_as_goal_icon", "Fusiles y munición", "Rifles and Ammunition",
               "Cajas de madera marcadas «maquinaria textil». La grasa todavía está fresca.", "Wooden crates marked textile machinery. The grease is still fresh."),
    "trucks": ("util_vehicle_type", 190, 430, 0.29, 6, "GFX_decision_cargo_crate", "Camiones y camionetas", "Trucks and Pickups",
               "Vehículos civiles, dice el manifiesto. Los soportes de ametralladora van en otra caja.", "Civilian vehicles, the manifest says. The machine-gun mounts travel in another crate."),
    "missiles": ("L_AT_Equipment", 130, 290, 0.61, 17, "GFX_decision_belarus_weapon_export", "Misiles antitanque", "Anti-Tank Missiles",
                 "Tubos verdes que caben en un baúl. Son los que después aparecen en los videos.", "Green tubes that fit in the boot of a car. They are the ones that later turn up in the videos."),
    "tanks": ("medium_tank_chassis", 31, 90, 0.97, 21, "GFX_decision_arms_industry", "Tanques dados de baja", "Decommissioned Tanks",
              "Ya no sirven para un desfile. Para tomar una capital de provincia, sobran.", "No longer fit for a parade. More than enough to take a provincial capital."),
}
BUY = "FROM"

trig = f"""
# A buyer no arsenal should deal with: a militia, a side in a civil war, a country whose capital is in other hands or a sanctioned state.
mdr_tr_is_buyer = {{
    exists = yes
    NOT = {{ mdr_ult_is_power = yes }}
    OR = {{
        AND = {{ has_idea = non_state_actor has_war = yes }}
        has_civil_war = yes
        AND = {{ has_war = yes has_stability < 0.31 }}
        AND = {{ mdr_is_under_western_sanctions = yes NOT = {{ original_tag = SOV }} }}
    }}
}}
# ROOT the seller, FROM the buyer: is this sale legal under our arms export law (mdr_strategic_laws.txt)?
mdr_tr_is_legal = {{
    NOT = {{ has_idea = mdr_arm_banned }}
    FROM = {{ NOT = {{ mdr_is_under_western_sanctions = yes }} NOT = {{ has_idea = non_state_actor }} }}
    OR = {{ NOT = {{ has_idea = mdr_arm_allies }} FROM = {{ OR = {{ is_in_faction_with = ROOT is_subject_of = ROOT }} }} }}
}}
mdr_tr_can_deal = {{
    NOT = {{ has_war_with = FROM }}
    NOT = {{ has_country_flag = mdr_tr_embargoed }}
    custom_trigger_tooltip = {{ tooltip = mdr_tr_once_tt NOT = {{ has_country_flag = mdr_tr_cd@FROM }} }}
    custom_trigger_tooltip = {{ tooltip = mdr_tr_legal_tt OR = {{ mdr_tr_is_legal = yes has_country_flag = mdr_tr_broker }} }}
}}
# Governments of the AI that would do it: cash-strapped, corrupt or without elections, or with exports open to anyone.
mdr_tr_ai_shady = {{
    OR = {{
        has_idea = corruption_level_07 has_idea = corruption_level_08 has_idea = corruption_level_09 has_idea = corruption_level_10
        AND = {{ has_elections = no check_variable = {{ treasury < 7 }} }}
        AND = {{ has_idea = mdr_arm_free check_variable = {{ treasury < 3 }} }}
        OR = {{ original_tag = UKR original_tag = BLR original_tag = BUL original_tag = NKO original_tag = MLV original_tag = SER }}
    }}
}}
"""
m.write("common/scripted_triggers/mdr_traffic_triggers.txt", trig)

eff = f"""
# World, monthly: the list the decisions point at (mdr_tr_buyers) and the cooling of every seller that has sold.
mdr_tr_monthly_world = {{
    clear_array = global.mdr_tr_buyers
    every_country = {{ limit = {{ mdr_tr_is_buyer = yes }} add_to_array = {{ global.mdr_tr_buyers = THIS }} }}
    for_each_scope_loop = {{ array = global.mdr_tr_sellers
        subtract_from_variable = {{ mdr_tr_heat = 2.3 }}
        if = {{ limit = {{ has_country_flag = mdr_tr_broker }} subtract_from_variable = {{ mdr_tr_heat = 0.9 }} }}
        clamp_variable = {{ var = mdr_tr_heat min = 0 max = 100 }}
    }}
}}

# Seller scope (ROOT), FROM the buyer. Inputs: mdr_tr_price and mdr_tr_h.
mdr_tr_settle = {{
    if = {{ limit = {{ NOT = {{ is_in_array = {{ array = global.mdr_tr_sellers value = THIS }} }} }} add_to_array = {{ global.mdr_tr_sellers = THIS }} }}
    set_country_flag = {{ flag = mdr_tr_cd@FROM days = 210 value = 1 }}
    # Rebels with no treasury pay in what they control; a legal sale is cheaper, a banned one dearer.
    if = {{ limit = {{ has_country_flag = mdr_tr_broker NOT = {{ mdr_tr_is_legal = yes }} }} multiply_temp_variable = {{ mdr_tr_price = 1.37 }} }}
    else_if = {{ limit = {{ has_idea = mdr_arm_free }} multiply_temp_variable = {{ mdr_tr_h = 0.61 }} }}
    else = {{ multiply_temp_variable = {{ mdr_tr_h = 0.79 }} }}
    if = {{ limit = {{ has_idea = mdr_arm_banned }} multiply_temp_variable = {{ mdr_tr_h = 1.43 }} multiply_temp_variable = {{ mdr_tr_price = 1.19 }} }}
    if = {{ limit = {{ FROM = {{ mdr_is_under_western_sanctions = yes }} }} multiply_temp_variable = {{ mdr_tr_h = 1.31 }} }}
    set_temp_variable = {{ treasury_change = mdr_tr_price }}
    modify_treasury_effect = yes
    add_to_variable = {{ mdr_tr_earned = mdr_tr_price }}
    add_to_variable = {{ mdr_tr_heat = mdr_tr_h }}
    clamp_variable = {{ var = mdr_tr_heat min = 0 max = 100 }}
    add_to_variable = {{ mdr_tr_sales = 1 }}
    set_variable = {{ mdr_tr_last = FROM.id }}
    FROM = {{
        if = {{ limit = {{ check_variable = {{ treasury > mdr_tr_price }} }} multiply_temp_variable = {{ treasury_change = -1 }} modify_treasury_effect = yes }}
        add_opinion_modifier = {{ target = ROOT modifier = mdr_tr_supplier }}
        country_event = {{ id = mdr_tr.2 days = 21 }}
        # Whoever is on the other end of those rifles finds out sooner or later.
        every_enemy_country = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_tr_armed_enemy }} }}
    }}
    # Watching time: from six weeks to seven months.
    country_event = {{ id = mdr_tr.1 days = 43 random_days = 170 }}
    # The goods outlive the deal: they come back years later (once).
    if = {{ limit = {{ NOT = {{ has_country_flag = mdr_tr_echo }} check_variable = {{ mdr_tr_sales > 2 }} }} set_country_flag = mdr_tr_echo country_event = {{ id = mdr_tr.20 days = 1100 random_days = 900 }} }}
    if = {{ limit = {{ has_country_flag = mdr_tr_broker NOT = {{ has_country_flag = mdr_tr_broker_ev }} check_variable = {{ mdr_tr_sales > 1 }} }} set_country_flag = mdr_tr_broker_ev country_event = {{ id = mdr_tr.10 days = 260 random_days = 300 }} }}
}}

# Hidden roll: heat against the press. A free press finds twice as much as a controlled one.
mdr_tr_watch = {{
    set_temp_variable = {{ mdr_tr_c = mdr_tr_heat }}
    if = {{ limit = {{ has_idea = mdr_media_total_control }} multiply_temp_variable = {{ mdr_tr_c = 0.31 }} }}
    else_if = {{ limit = {{ has_idea = mdr_media_censored }} multiply_temp_variable = {{ mdr_tr_c = 0.43 }} }}
    else_if = {{ limit = {{ has_idea = mdr_media_pressured }} multiply_temp_variable = {{ mdr_tr_c = 0.67 }} }}
    else = {{ multiply_temp_variable = {{ mdr_tr_c = 0.89 }} }}
    set_temp_variable_to_random = {{ var = mdr_tr_d min = 0 max = 100 }}
    if = {{ limit = {{ NOT = {{ has_country_flag = mdr_tr_caught_cd }} check_variable = {{ mdr_tr_d < mdr_tr_c }} }}
        set_country_flag = {{ flag = mdr_tr_caught_cd days = 540 value = 1 }}
        random_list = {{
            60 = {{ country_event = {{ id = mdr_tr.3 }} }}
            25 = {{ modifier = {{ factor = 0 NOT = {{ has_country_flag = mdr_tr_sea }} }} country_event = {{ id = mdr_tr.5 }} }}
            20 = {{ modifier = {{ factor = 0 NOT = {{ has_country_flag = mdr_tr_sea }} }} country_event = {{ id = mdr_tr.6 }} }}
        }}
    }}
}}

# Seller scope: the price of being found. Small cases cost reputation; serious ones bring an arms embargo.
mdr_tr_exposed = {{
    every_other_country = {{ limit = {{ is_on_un_sec_council = yes NOT = {{ is_in_faction_with = PREV }} }} add_opinion_modifier = {{ target = PREV modifier = mdr_tr_exposed_op }} }}
    save_global_event_target_as = mdr_tr_news_seller
    news_event = {{ id = mdr_tr.7 days = 1 }}
    if = {{ limit = {{ check_variable = {{ mdr_tr_heat > 57 }} }}
        set_country_flag = {{ flag = mdr_tr_embargoed days = 730 value = 1 }}
        add_timed_idea = {{ idea = mdr_tr_embargo days = 730 }}
    }}
    multiply_variable = {{ mdr_tr_heat = 0.41 }}
}}

# Buying side: a militia orders on the grey market. The best stocked willing seller answers; the goods really move.
mdr_tr_order = {{
    save_event_target_as = mdr_tr_client
    set_temp_variable = {{ mdr_tr_found = 0 }}
    random_other_country = {{
        limit = {{ is_ai = yes mdr_tr_ai_shady = yes NOT = {{ has_war_with = PREV }} NOT = {{ has_country_flag = mdr_tr_embargoed }} has_equipment = {{ infantry_weapons_type > 7300 }} NOT = {{ mdr_tr_is_buyer = yes }} }}
        set_temp_variable = {{ mdr_tr_found = 1 }}
        send_equipment = {{ type = infantry_weapons_type amount = 2300 target = event_target:mdr_tr_client }}
        {money(0.37)}
        add_to_variable = {{ mdr_tr_heat = 7 }}
        if = {{ limit = {{ NOT = {{ is_in_array = {{ array = global.mdr_tr_sellers value = THIS }} }} }} add_to_array = {{ global.mdr_tr_sellers = THIS }} }}
        country_event = {{ id = mdr_tr.1 days = 90 random_days = 90 }}
    }}
    if = {{ limit = {{ check_variable = {{ mdr_tr_found = 1 }} }} {money(-0.47)} }}
    else = {{ country_event = {{ id = mdr_tr.12 days = 5 }} }}
}}
"""
m.write("common/scripted_effects/mdr_traffic.txt", eff)

D = []
for k, (typ, n, keep, price, heat, icon, es, en, des, den) in PACK.items():
    m.used.add(icon)
    nm = f"{n:,}"
    m.loc(f"mdr_tr_sell_{k}", f"{es} para [From.GetNameDef]", f"{en} for [From.GetNameDef]")
    p = f"{price:.2f}"
    m.loc(f"mdr_tr_sell_{k}_desc", f"{des}\\n\\nSalen §Y{nm.replace(',', '.')}§! unidades de nuestro depósito y llegan a [From.GetNameDef]. Precio base: §G{p.replace('.', ',')}§! mil millones. Sospecha: §R+{heat}§! antes de leyes y sanciones. Hoy: §Y[?ROOT.mdr_tr_heat|0]§! de 100.",
          f"{den}\\n\\n§Y{nm}§! units leave our stockpile and reach [From.GetNameDef]. Base price: §G{p}§! billion. Suspicion: §R+{heat}§! before laws and sanctions. Today: §Y[?ROOT.mdr_tr_heat|0]§! out of 100.")
    sea = "set_country_flag = { flag = mdr_tr_sea days = 300 value = 1 }" if k in ("tanks", "missiles") else ""
    D.append(f"""mdr_tr_sell_{k} = {{ icon = {icon} cost = 15 fire_only_once = no days_re_enable = 45
        target_array = global.mdr_tr_buyers
        target_root_trigger = {{ is_subject = no has_equipment = {{ {typ} > {n + keep} }} }}
        target_trigger = {{ FROM = {{ exists = yes NOT = {{ tag = ROOT }} NOT = {{ has_war_with = ROOT }} }} }}
        available = {{ mdr_tr_can_deal = yes has_equipment = {{ {typ} > {n + keep} }} }}
        complete_effect = {{ log = "[GetDateText]: [Root.GetName]: Decision mdr_tr_sell_{k} to [From.GetName]"
            send_equipment = {{ type = {typ} amount = {n} target = FROM }}
            custom_effect_tooltip = mdr_tr_sell_tt
            hidden_effect = {{ {sea} set_temp_variable = {{ mdr_tr_price = {price} }} set_temp_variable = {{ mdr_tr_h = {heat} }} mdr_tr_settle = yes }} }}
        ai_will_do = {{ base = 0
            modifier = {{ add = 7 mdr_tr_ai_shady = yes }}
            modifier = {{ add = 5 FROM = {{ has_opinion = {{ target = ROOT value > 30 }} }} has_elections = no }}
            modifier = {{ factor = 2 check_variable = {{ treasury < 1 }} }}
            modifier = {{ factor = 0 check_variable = {{ mdr_tr_heat > 27 }} }}
            modifier = {{ factor = 0 has_war = yes }}
            modifier = {{ factor = 0 has_opinion = {{ target = FROM value < -20 }} }}
            modifier = {{ factor = 0 has_idea = NATO_member }}
            modifier = {{ factor = 0 any_of_scopes = {{ array = global.mdr_tr_buyers has_war_with = FROM has_opinion = {{ target = ROOT value > 50 }} }} }} }} }}""")
NB = "NOT = { has_country_flag = mdr_tr_broker }"
D.append(f"""mdr_tr_broker_on = {{ icon = GFX_decision_nko_hack_bank_button cost = 25 fire_only_once = no days_re_enable = 90
    visible = {{ {NB} is_subject = no NOT = {{ mdr_tr_is_buyer = yes }} }}
    complete_effect = {{ log = "[GetDateText]: [Root.GetName]: Decision mdr_tr_broker_on" custom_effect_tooltip = mdr_tr_broker_tt hidden_effect = {{ set_country_flag = mdr_tr_broker }} }}
    ai_will_do = {{ base = 0 modifier = {{ add = 5 mdr_tr_ai_shady = yes NOT = {{ has_idea = NATO_member }} NOT = {{ has_idea = EU_member }} }} modifier = {{ factor = 0 has_country_flag = mdr_tr_caught_cd }} }} }}""")
D.append(f"""mdr_tr_broker_off = {{ icon = GFX_decision_generic_police_action cost = 15 fire_only_once = no days_re_enable = 90
    visible = {{ has_country_flag = mdr_tr_broker }}
    complete_effect = {{ log = "[GetDateText]: [Root.GetName]: Decision mdr_tr_broker_off" custom_effect_tooltip = mdr_tr_broker_off_tt hidden_effect = {{ clr_country_flag = mdr_tr_broker subtract_from_variable = {{ mdr_tr_heat = 5 }} clamp_variable = {{ var = mdr_tr_heat min = 0 max = 100 }} }} }}
    ai_will_do = {{ base = 0 modifier = {{ add = 9 check_variable = {{ mdr_tr_heat > 43 }} }} }} }}""")
D.append(f"""mdr_tr_clean = {{ icon = GFX_decision_generic_police_action cost = 40 fire_only_once = no days_re_enable = 270
    visible = {{ check_variable = {{ mdr_tr_heat > 11 }} }}
    complete_effect = {{ log = "[GetDateText]: [Root.GetName]: Decision mdr_tr_clean" {money(-0.13)} custom_effect_tooltip = mdr_tr_clean_tt hidden_effect = {{ multiply_variable = {{ mdr_tr_heat = 0.57 }} }} }}
    ai_will_do = {{ base = 0 modifier = {{ add = 9 check_variable = {{ mdr_tr_heat > 37 }} }} }} }}""")
D.append(f"""mdr_tr_buy = {{ icon = GFX_decision_weapon_on_tabel_dont_use_as_goal_icon cost = 20 fire_only_once = no days_re_enable = 120
    visible = {{ mdr_tr_is_buyer = yes }} available = {{ check_variable = {{ treasury > 0.47 }} }}
    complete_effect = {{ log = "[GetDateText]: [Root.GetName]: Decision mdr_tr_buy" custom_effect_tooltip = mdr_tr_buy_tt hidden_effect = {{ mdr_tr_order = yes }} }}
    ai_will_do = {{ base = 0 modifier = {{ add = 15 has_war = yes NOT = {{ has_equipment = {{ infantry_weapons_type > 1900 }} }} }} modifier = {{ factor = 0.3 check_variable = {{ treasury < 1.3 }} }} }} }}""")
m.write("common/decisions/mdr_traffic_decisions.txt", "mdr_traffic_category = { " + " ".join(D) + " }")
for k, es, en in [
    ("mdr_traffic_category", "Excedentes militares", "Military Surplus"),
    ("mdr_traffic_category_desc", "En todo depósito sobra algo, y siempre hay alguien a quien le falta. Milicias, bandos de una guerra civil, Estados sancionados: pagan al contado y no piden garantía.\\n\\nSospecha: §Y[?mdr_tr_heat|0]§! de 100. Ganado hasta hoy: §G[?mdr_tr_earned|2]§! mil millones.\\n\\nCada envío suma sospecha. Una prensa libre encuentra más. Si nos descubren hay escándalo; con más de 57 de sospecha, también embargo por dos años.",
     "Every depot has something to spare, and there is always somebody who lacks it. Militias, sides in a civil war, sanctioned states: they pay cash and ask for no warranty.\\n\\nSuspicion: §Y[?mdr_tr_heat|0]§! out of 100. Earned to date: §G[?mdr_tr_earned|2]§! billion.\\n\\nEvery shipment adds suspicion. A free press finds more. If we are caught there is a scandal; above 57 suspicion, a two-year embargo as well."),
    ("mdr_tr_sell_tt", "El precio y la sospecha cambian con la ley de exportación de armas, el intermediario y las sanciones del comprador. Sus enemigos se van a enterar.", "Price and suspicion depend on the arms export law, the broker and the sanctions on the buyer. Its enemies will find out."),
    ("mdr_tr_once_tt", "No le vendimos nada en los últimos 210 días.", "We have sold it nothing in the last 210 days."),
    ("mdr_tr_legal_tt", "La ley de exportación de armas permite esta venta, o usamos un intermediario.", "The arms export law allows this sale, or we use a broker."),
    ("mdr_tr_broker_on", "Contratar a un intermediario", "Hire a Broker"),
    ("mdr_tr_broker_on_desc", "Tiene cuatro pasaportes, siete empresas y una sola regla: no preguntar para quién es.", "He has four passports, seven companies and one rule: never ask who it is for."),
    ("mdr_tr_broker_tt", "Podremos vender lo que la ley prohíbe, con certificados de un país que no va a recibir nada. Pagan 37% más por lo ilegal.", "We can sell what the law forbids, with certificates from a country that will receive nothing. Illegal goods fetch 37% more."),
    ("mdr_tr_broker_off", "Despedir al intermediario", "Dismiss the Broker"), ("mdr_tr_broker_off_desc", "Se le paga, se le agradece y se cambia el número de teléfono.", "He is paid, he is thanked and the phone number is changed."),
    ("mdr_tr_broker_off_tt", "Solo venderemos lo que permite la ley. La sospecha baja 5 puntos.", "We will only sell what the law allows. Suspicion falls by 5."),
    ("mdr_tr_clean", "Un incendio en el archivo", "A Fire in the Archive"), ("mdr_tr_clean_desc", "Empezó en la letra M, de manifiestos. Los bomberos llegaron tarde porque alguien les dio mal la dirección.", "It started at the letter M, for manifests. The firemen came late because someone gave them the wrong address."),
    ("mdr_tr_clean_tt", "La sospecha baja 43%.", "Suspicion falls by 43%."),
    ("mdr_tr_buy", "Encargar en el mercado gris", "Order on the Grey Market"), ("mdr_tr_buy_desc", "Un número de Odesa, una clave y medio pago por adelantado.", "A number in Odessa, a password and half the money up front."),
    ("mdr_tr_buy_tt", "Pagamos 0,47 mil millones y un vendedor nos manda §Y2.300§! fusiles de su depósito. Si nadie quiere vender, no cobran.", "We pay 0.47 billion and a seller sends §Y2,300§! rifles from its stockpile. If nobody will sell, nobody charges."),
    ("mdr_tr_supplier", "Nos vendió armas cuando nadie quería", "Sold us arms when nobody would"), ("mdr_tr_armed_enemy", "Armó a nuestros enemigos", "Armed our enemies"), ("mdr_tr_exposed_op", "Tráfico de armas descubierto", "Arms trafficking exposed")]:
    m.loc(k, es, en)
m.write("common/opinion_modifiers/mdr_traffic_opinion.txt", "opinion_modifiers = { mdr_tr_supplier = { value = 19 decay = 0.11 } mdr_tr_armed_enemy = { value = -29 decay = 0.09 } mdr_tr_exposed_op = { value = -17 decay = 0.13 } }")

m.idea("mdr_tr_embargo", "nko_un_sanctions", {"resource_export_multiplier_modifier": -0.07, "receiving_investment_cost_modifier": 0.07, "foreign_influence_modifier": -0.05, "production_factory_efficiency_gain_factor": -0.05},
       "Embargo por tráfico de armas", "Embargo for Arms Trafficking", "Nadie nos vende repuestos y en cada aduana abren todas las cajas.", "Nobody sells us spare parts, and at every customs post they open every crate.")

N = "[?mdr_tr_last.GetNameDef]"
m.ev(1, hidden=True, imm="mdr_tr_watch = yes", comment="Weeks after a shipment: does anybody notice?")
m.ev(2, ("Llegaron los cajones", "The Crates Have Arrived"),
     ("Bajaron de noche, en una pista de tierra marcada con latas de querosén. Falta un cajón. El piloto dice que siempre falta uno.",
      "They came down at night, on a dirt strip marked with kerosene cans. One crate is missing. The pilot says one is always missing."),
     [O(("Repartirlos antes de que amanezca", "Hand them out before dawn"), "add_war_support = 0.013", "base = 70"),
      O(("Venderle la mitad a otro", "Sell half of them on"), money(0.17) + " add_war_support = -0.007", "base = 30")], pic="GFX_report_event_Gun_Smuggling_2")
m.ev(3, ("Un número de serie", "A Serial Number"),
     [("has_country_flag = mdr_tr_broker", f"Un periodista fotografió un fusil en manos de un combatiente de {N}. El número corresponde a un lote que, según nuestros papeles, está en un país sin costa que nunca tuvo ejército. El intermediario no atiende.",
       f"A journalist has photographed a rifle in the hands of a fighter from {N}. The number belongs to a batch that, according to our papers, is in a landlocked country that never had an army. The broker is not picking up."),
      ("NOT = { has_country_flag = mdr_tr_broker }", f"Un periodista fotografió un fusil en manos de un combatiente de {N}. El número de serie es nuestro y la fecha de fábrica también. Pregunta si queremos comentar antes del cierre.",
       f"A journalist has photographed a rifle in the hands of a fighter from {N}. The serial number is ours, and so is the factory date. He asks whether we would like to comment before the deadline.")],
     [O(("Admitirlo y procesar a los responsables", "Admit it and prosecute those responsible"), "add_political_power = -47 add_stability = -0.017 hidden_effect = { multiply_variable = { mdr_tr_heat = 0.31 } clr_country_flag = mdr_tr_broker random = { chance = 41 decrease_corruption = yes } }",
        "base = 25 modifier = { factor = 2 has_government = democratic }"),
      O(("Fue un coronel que actuaba solo", "It was a colonel acting alone"), "add_political_power = -17 hidden_effect = { mdr_tr_exposed = yes country_event = { id = mdr_tr.4 days = 300 random_days = 200 } }", "base = 45",
        tt=("El caso se hace público. El coronel tiene buena memoria y un cuaderno.", "The case goes public. The colonel has a good memory and a notebook.")),
      O(("Comprar la foto", "Buy the photo"), money(-0.31) + " hidden_effect = { mdr_scandal_cover_up = yes }", "base = 30 modifier = { factor = 2 OR = { has_idea = mdr_media_censored has_idea = mdr_media_total_control } }",
        tt=("No sale hoy. Puede filtrarse en seis meses como escándalo.", "It does not run today. It may leak in six months as a scandal."))], pic="GFX_report_event_Gun_1")
m.ev(4, ("El cuaderno del coronel", "The Colonel's Notebook"),
     ("Lo condenaron a nueve años y declaró durante cuatro días. Anotaba todo: fechas, matrículas, quién llamaba y de qué oficina. La última hoja tiene un número de teléfono que todos en el gabinete conocen.",
      "He was sentenced to nine years and testified for four days. He wrote everything down: dates, plates, who called and from which office. The last page has a phone number everybody in the cabinet knows."),
     [O(("El ministro presenta la renuncia", "The minister resigns"), "add_political_power = -39 add_stability = -0.013 hidden_effect = { set_temp_variable = { mdr_sc_pop = -0.027 } mdr_scandal_party_hit = yes }", "base = 60"),
      O(("Indultarlo por razones de salud", "Pardon him on health grounds"), "add_political_power = -11 add_stability = -0.023 hidden_effect = { increase_corruption = yes mdr_scandal_cover_up = yes }", "base = 30")], pic="GFX_report_event_Justice_Collaborator")
m.ev(5, ("Azúcar arriba, misiles abajo", "Sugar on Top, Missiles Underneath"),
     ("En una esclusa, un inspector pincha una bolsa de azúcar con una varilla y la varilla suena a metal. Debajo de diez mil toneladas hay dos aviones desarmados y algo con aletas. El capitán dice que no habla ningún idioma.",
      "In a canal lock an inspector pokes a sack of sugar with a rod, and the rod rings like metal. Under ten thousand tonnes lie two dismantled aircraft and something with fins. The captain says he does not speak any language."),
     [O(("Es material obsoleto, iba a repararse", "It is obsolete equipment, sent for repair"), "add_political_power = -29 hidden_effect = { mdr_tr_exposed = yes }", "base = 60"),
      O(("Nunca vimos ese barco", "We have never seen that ship"), "add_political_power = -13 add_stability = -0.013 hidden_effect = { add_to_variable = { mdr_tr_heat = 13 } mdr_tr_exposed = yes }", "base = 30"),
      O(("Pagar la multa y recuperar la carga", "Pay the fine and recover the cargo"), money(-1.1) + " hidden_effect = { multiply_variable = { mdr_tr_heat = 0.71 } }", "base = 20")], pic="GFX_sinking_ship", comment="Inspired by the ship stopped in the Panama Canal in July 2013.")
m.ev(6, ("Piratas con tanques", "Pirates with Tanks"),
     ("Unos muchachos en una lancha abordaron nuestro carguero frente a Somalia. Buscaban un rescate y encontraron treinta tanques. No saben manejarlos, pero sí saben contar: piden el triple.",
      "Some young men in a skiff have boarded our freighter off Somalia. They were after a ransom and found thirty tanks. They cannot drive them, but they can count: they are asking for three times as much."),
     [O(("Pagar en dólares, con paracaídas", "Pay in dollars, by parachute"), money(-0.53) + " hidden_effect = { add_to_variable = { mdr_tr_heat = 5 } }", "base = 60"),
      O(("Mandar comandos", "Send commandos"), "add_political_power = -17 random_list = { 55 = { navy_experience = 13 add_war_support = 0.023 add_political_power = 31 } 45 = { add_stability = -0.023 add_war_support = -0.013 hidden_effect = { mdr_tr_exposed = yes } } }", "base = 30",
        tt=("Sale bien poco más de la mitad de las veces. La otra mitad la filman.", "It works a little more than half the time. The other half gets filmed.")),
      O(("Que se los queden", "Let them keep them"), "add_political_power = -31 if = { limit = { country_exists = SOM } SOM = { add_stability = -0.03 } } hidden_effect = { mdr_tr_exposed = yes }", "base = 10")], pic="GFX_sinking_ship", comment="Inspired by the MV Faina, September 2008.")
m.ev(7, ("Los papeles de los cajones", "The Papers of the Crates"),
     ("Una investigación internacional prueba que armas de [mdr_tr_news_seller.GetNameDef] terminaron en una guerra donde nadie admitía haberlas mandado. Las Naciones Unidas piden explicaciones por escrito.",
      "An international inquiry proves that weapons from [mdr_tr_news_seller.GetNameDef] ended up in a war nobody admitted to supplying. The United Nations has asked for an explanation in writing."),
     [O(("Todos sabían algo", "Everyone knew something"), "", "base = 100")], pic="GFX_news_press_conference", news=True)
m.ev(10, ("El intermediario quiere cenar", "The Broker Wants to Have Dinner"),
     ("Pidió mesa junto a la ventana y habló de sus hijas. Al postre mencionó que una fiscal extranjera le ofrece otra identidad a cambio de sus archivos, y que nosotros ocupamos dos cajones enteros.",
      "He asked for a table by the window and talked about his daughters. Over dessert he mentioned that a foreign prosecutor is offering him a new identity in exchange for his files, and that we fill two whole drawers."),
     [O(("Comprarle los cajones", "Buy the drawers from him"), money(-0.83) + " hidden_effect = { multiply_variable = { mdr_tr_heat = 0.37 } }", "base = 45"),
      O(("Avisarle a la fiscal dónde duerme", "Tell the prosecutor where he sleeps"), "add_political_power = 13 hidden_effect = { clr_country_flag = mdr_tr_broker country_event = { id = mdr_tr.11 days = 120 } } if = { limit = { country_exists = USA NOT = { tag = USA } } USA = { add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } } }", "base = 30",
        tt=("Lo detienen en un hotel. Falta saber qué cuenta.", "He is arrested in a hotel. What he says remains to be seen.")),
      O(("Que la cena sea la última", "Make it his last supper"), "add_political_power = -23 hidden_effect = { clr_country_flag = mdr_tr_broker random_list = { 60 = { multiply_variable = { mdr_tr_heat = 0.23 } } 40 = { country_event = { id = mdr_tr.11 days = 45 } } } }", "base = 15 modifier = { factor = 0 has_government = democratic }",
        tt=("Puede cerrar el tema o abrir el sobre que dejó con su abogado.", "It may close the matter, or open the envelope he left with his lawyer."))], pic="GFX_report_event_Tavolo_Trattative_1")
m.ev(11, ("Dos cajones", "Two Drawers"),
     ("Los archivos del intermediario ya son un expediente. Hay facturas por «juguetes», un certificado firmado por un ministro muerto y una postal nuestra que dice: gracias por todo.",
      "The broker's files are now a case. There are invoices for toys, a certificate signed by a dead minister and a postcard from us that says: thanks for everything."),
     [O(("Contratar al mejor abogado", "Hire the best lawyer"), money(-0.47) + " add_political_power = -23 hidden_effect = { mdr_tr_exposed = yes }", "base = 60"),
      O(("Reconocerlo ante el Parlamento", "Admit it before Parliament"), "add_political_power = -57 add_stability = 0.013 hidden_effect = { multiply_variable = { mdr_tr_heat = 0.19 } decrease_corruption = yes }", "base = 30 modifier = { factor = 2 has_government = democratic }")], pic="GFX_report_event_Justice_Collaborator")
m.ev(12, ("El número de Odesa no contesta", "The Number in Odessa Does Not Answer"),
     ("Nadie quiere vender este mes. Nos devolvieron el adelanto, menos una comisión por la llamada.", "Nobody wants to sell this month. They returned our advance, minus a fee for the call."),
     [O(("Habrá que arreglarse con lo que hay", "We will make do with what we have"), "", "base = 100")], pic="GFX_report_event_Gun_Smuggling_2")
m.ev(20, ("El fusil que volvió", "The Rifle That Came Back"),
     ("Era un control de rutina en la frontera. El muchacho disparó primero; el gendarme tenía veintidós años. El arma salió de nuestro propio depósito hace años, pasó por tres guerras y volvió a casa caminando. En la culata alguien talló un nombre que no sabemos leer.",
      "It was a routine check at the border. The boy fired first; the guard was twenty-two. The weapon left our own depot years ago, went through three wars and walked back home. Someone carved a name on the stock that we cannot read."),
     [O(("Contarle la verdad a la familia", "Tell the family the truth"), "add_stability = -0.031 add_political_power = -29 hidden_effect = { clr_country_flag = mdr_tr_broker multiply_variable = { mdr_tr_heat = 0.31 } decrease_corruption = yes }", "base = 35 modifier = { factor = 2 has_government = democratic }"),
      O(("Decir que era un arma extranjera", "Say it was a foreign weapon"), "add_war_support = 0.013 add_political_power = 7 hidden_effect = { mdr_scandal_cover_up = yes }", "base = 45"),
      O(("Un programa para recomprar armas", "A programme to buy the weapons back"), money(-0.71) + " add_stability = 0.017 hidden_effect = { multiply_variable = { mdr_tr_heat = 0.53 } }", "base = 30")], pic="GFX_report_event_Gun_1", comment="Three to five years after the third sale.")
m.write_events("mdr_traffic_events")
m.write_ideas("mdr_traffic_ideas")
m.write_loc("mdr_traffic")
m.check_sprites()
print(len(D), "decisions,", len(m.events), "events")
