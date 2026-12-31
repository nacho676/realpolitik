"""Third countries in the crisis that follows a rejected ultimatum. Writes (do not edit by hand): common/scripted_effects/mdr_posture.txt,
common/scripted_triggers/mdr_posture_triggers.txt, common/ideas/mdr_posture_ideas.txt, common/opinion_modifiers/mdr_posture_opinions.txt,
common/on_actions/mdr_posture_on_actions.txt, common/decisions/mdr_posture_decisions.txt and its category, events/mdr_posture_events.txt and mdr_posture_l_*.yml.
Run from the mod folder: python herramientas/make_posture.py, then anotar_eventos.py and make_diag_opciones.py.

When the target says no (mdr_uld_reject in mdr_ult_demand.txt) its neighbours, those who guarantee it and the big powers choose: stay out, back it,
condemn the threat, put their own army on alert or side with whoever threatens. Every player concerned is asked, and up to six AI countries.
First the target decides how it stands the threat: tone down, mobilise or appeal abroad (which makes the others likelier to speak up).
While the crisis lasts, decisions let a third country go further (back the target, press whoever threatens) or take its support back.
Nine days later the players on both sides are told the count. If the war comes while the crisis lasts (187 days), those who promised support
are asked to keep their word: weapons, money or excuses. Nobody is dragged into the war: joining is still the game's own business.
Between two AIs, before 2030 and with the historical rule, a refusal is only a quarrel (mdr_uld_reject) and nothing of this happens.
Countries with a crisis open: global.mdr_pst_list. Variables of the target: mdr_pst_from (who threatens), mdr_pst_n_back, _n_blame, _n_alert, _n_side. Flag of the target: mdr_pst_live.
Flags of a third country: mdr_pst_back@<target>, mdr_pst_blame@<target>, mdr_pst_side@<target>, mdr_pst_press@<target>.
"""
from mdr_gen import O, Mod, money

m = Mod("mdr_pst", "make_posture.py")
DAYS = 187
T, S = "event_target:mdr_pst_t", "event_target:mdr_pst_s"

m.write("common/scripted_triggers/mdr_posture_triggers.txt", f"""
# Scope: a third country. Event targets mdr_pst_t (threatened) and mdr_pst_s (who threatens). Whoever was asked for protection (mdr_uld.6) already has its own event.
mdr_pst_third = {{
    exists = yes
    has_capitulated = no
    has_civil_war = no
    NOT = {{ tag = {T} }}
    NOT = {{ tag = {S} }}
    NOT = {{ has_war_with = {T} }}
    NOT = {{ has_war_with = {S} }}
    NOT = {{ is_subject_of = {S} }}
    NOT = {{ is_subject_of = {T} }}
    NOT = {{ has_idea = non_state_actor }}
    NOT = {{ has_country_flag = mdr_pst_asked }}
    NOT = {{ has_country_flag = mdr_aft_scripted }}
    OR = {{
        is_neighbor_of = {T}
        has_guaranteed = {T}
        is_in_faction_with = {T}
        mdr_ult_is_power = yes
    }}
}}
# ROOT: a third country, FROM: the target of a crisis still open. For the decisions.
mdr_pst_can_act = {{
    is_subject = no
    has_capitulated = no
    FROM = {{
        exists = yes
        NOT = {{ tag = ROOT }}
        has_country_flag = mdr_pst_live
        NOT = {{ has_war_with = ROOT }}
        NOT = {{ is_subject_of = ROOT }}
        var:mdr_pst_from = {{ exists = yes NOT = {{ tag = ROOT }} NOT = {{ has_war_with = ROOT }} NOT = {{ ROOT = {{ is_subject_of = PREV }} }} }}
    }}
    NOT = {{ has_country_flag = mdr_pst_side@FROM }}
    OR = {{ is_neighbor_of = FROM has_guaranteed = FROM is_in_faction_with = FROM mdr_ult_is_power = yes has_country_flag = mdr_pst_back@FROM has_country_flag = mdr_pst_blame@FROM }}
}}
# ROOT: a third country, FROM: the target. Whoever threatens it is no friend of ours.
mdr_pst_foe = {{ FROM = {{ var:mdr_pst_from = {{ has_opinion = {{ target = ROOT value < -17 }} }} }} }}
mdr_pst_pal = {{ FROM = {{ var:mdr_pst_from = {{ OR = {{ has_opinion = {{ target = ROOT value > 37 }} is_in_faction_with = ROOT }} }} }} }}
# Between two AIs the historical rule keeps the world quiet.
mdr_pst_quiet = {{ FROM = {{ is_ai = yes var:mdr_pst_from = {{ is_ai = yes }} }} has_game_rule = {{ rule = mdr_rule_world_events option = historical }} }}
""")

m.write("common/scripted_effects/mdr_posture.txt", f"""
# Scope: the target of an ultimatum it has just rejected (ROOT of the option). Event target mdr_uld_s: the sender. From mdr_uld_reject.
mdr_pst_open = {{
    save_event_target_as = mdr_pst_t
    event_target:mdr_uld_s = {{ save_event_target_as = mdr_pst_s }}
    set_country_flag = {{ flag = mdr_pst_live days = {DAYS} value = 1 }}
    set_variable = {{ mdr_pst_from = {S}.id }}
    set_variable = {{ mdr_pst_n_back = 0 }}
    set_variable = {{ mdr_pst_n_blame = 0 }}
    set_variable = {{ mdr_pst_n_alert = 0 }}
    set_variable = {{ mdr_pst_n_side = 0 }}
    if = {{ limit = {{ NOT = {{ is_in_array = {{ global.mdr_pst_list = THIS }} }} }} add_to_array = {{ global.mdr_pst_list = THIS }} }}
    # First the threatened country; the others answer two or three days later.
    country_event = {{ id = mdr_pst.4 hours = 1 }}
    every_other_country = {{
        limit = {{ is_ai = no mdr_pst_third = yes }}
        mdr_pst_ask = yes
    }}
    every_other_country = {{
        random_select_amount = 6
        limit = {{ is_ai = yes mdr_pst_third = yes }}
        mdr_pst_ask = yes
    }}
    # The count, for the players on either side.
    country_event = {{ id = mdr_pst.2 days = 9 }}
    {S} = {{ country_event = {{ id = mdr_pst.2 days = 9 }} }}
}}
# Scope: the third country. One crisis at a time.
mdr_pst_ask = {{
    set_country_flag = {{ flag = mdr_pst_asked days = 23 value = 1 }}
    country_event = {{ id = mdr_pst.1 days = 2 random_hours = 31 }}
}}
# From on_declare_war: ROOT attacks FROM.
mdr_pst_on_war = {{
    if = {{
        limit = {{ FROM = {{ has_country_flag = mdr_pst_live check_variable = {{ mdr_pst_from = ROOT.id }} }} }}
        save_event_target_as = mdr_pst_s
        FROM = {{
            save_event_target_as = mdr_pst_t
            clr_country_flag = mdr_pst_live
        }}
        every_other_country = {{
            limit = {{ has_country_flag = mdr_pst_back@FROM NOT = {{ has_war_with = ROOT }} NOT = {{ has_war_with = FROM }} }}
            clr_country_flag = mdr_pst_back@FROM
            country_event = {{ id = mdr_pst.3 days = 2 }}
        }}
    }}
}}
""", "# Third countries after a rejected ultimatum. Design in the generator.\n")
m.write("common/on_actions/mdr_posture_on_actions.txt", "on_actions = { on_declare_war = { effect = { mdr_pst_on_war = yes } } on_monthly = { effect = { if = { limit = { is_in_array = { global.mdr_pst_list = THIS } NOT = { has_country_flag = mdr_pst_live } } remove_from_array = { global.mdr_pst_list = THIS } } } } }")
m.write("common/opinion_modifiers/mdr_posture_opinions.txt", """opinion_modifiers = {
    mdr_pst_stood_by_us = { value = 19 decay = 0.37 }
    mdr_pst_took_their_side = { value = -14 decay = 0.31 }
    mdr_pst_condemned_us = { value = -9 decay = 0.43 }
    mdr_pst_kept_word = { value = 31 decay = 0.29 }
    mdr_pst_broke_word = { value = -27 decay = 0.29 }
    mdr_pst_pressed_us = { value = -21 decay = 0.31 }
    mdr_pst_calmer = { value = 11 decay = 0.23 }
}""")
for k, es, en in (("mdr_pst_stood_by_us", "Nos apoyó ante la amenaza", "Stood by Us under Threat"), ("mdr_pst_took_their_side", "Se puso del otro lado", "Took the Other Side"),
                  ("mdr_pst_condemned_us", "Condenó nuestro ultimátum", "Condemned Our Ultimatum"), ("mdr_pst_kept_word", "Cumplió su palabra", "Kept Its Word"),
                  ("mdr_pst_pressed_us", "Nos presiona con sanciones", "Presses Us with Sanctions"), ("mdr_pst_calmer", "Bajó el tono", "Toned It Down"),
                  ("mdr_pst_broke_word", "Prometió ayuda y no llegó", "Promised Help That Never Came")):
    m.loc(k, es, en)

m.idea("mdr_pst_backed", "international_treaty", {"army_core_defence_factor": 0.031, "war_support_factor": 0.023}, "No estamos solos", "Not Alone",
       "Otros gobiernos dijeron en público que están de nuestro lado. Falta ver qué hacen si empieza.", "Other governments have said in public that they are on our side. What they do if it begins remains to be seen.")
m.idea("mdr_pst_alert", "generic_war_economy", {"army_core_defence_factor": 0.043, "land_reinforce_rate": 0.013, "consumer_goods_factor": 0.011, "political_power_factor": -0.029}, "Alerta en la frontera", "Border Alert",
       "Se suspendieron las licencias y hay blindados tapados con redes a la vista de la ruta. Nadie sabe hasta dónde llega una guerra ajena.", "Leave has been cancelled, and there are armoured vehicles under nets within sight of the road. Nobody knows how far someone else's war will reach.")

m.idea("mdr_pst_mobilised", "generic_war_economy", {"army_core_defence_factor": 0.047, "conscription_factor": 0.07, "training_time_army_factor": -0.09, "consumer_goods_factor": 0.019, "stability_factor": -0.013}, "Movilización", "Mobilisation",
       "Los reservistas dejaron el trabajo, hay sacos de arena en los ministerios y la bolsa cerró hasta nuevo aviso.", "Reservists have left their jobs, there are sandbags at the ministries and the stock exchange is closed until further notice.")
m.idea("mdr_pst_pressed", "mdr_sys_reserves_frozen", {"resource_export_multiplier_modifier": -0.09, "political_power_factor": -0.067, "return_on_investment_modifier": -0.023}, "Presión por el ultimátum", "Pressure over the Ultimatum",
       "Otros gobiernos frenan contratos y visas hasta que retire la amenaza.", "Other governments are holding up contracts and visas until the threat is withdrawn.")

HISTAI = f"modifier = {{ factor = 0.3 {T} = {{ is_ai = yes }} {S} = {{ is_ai = yes }} has_game_rule = {{ rule = mdr_rule_world_events option = historical }} }}"
count = lambda n: f"{T} = {{ add_to_variable = {{ mdr_pst_n_{n} = 1 }} }}"
likes = lambda who, v: f"has_opinion = {{ target = {who} value > {v} }}"
hates = lambda who, v: f"has_opinion = {{ target = {who} value < {v} }}"
m.ev(1, ("[mdr_pst_s.GetName] amenaza a [mdr_pst_t.GetName]", "[mdr_pst_s.GetName] Threatens [mdr_pst_t.GetName]"),
     ("El ultimátum fue rechazado y las embajadas llaman sin parar. Los dos quieren saber de qué lado estamos. Contestar tiene un costo y no contestar también se nota.",
      "The ultimatum has been rejected and the embassies keep calling. Both want to know whose side we are on. Answering has a cost, and not answering is noticed too."),
     [O(("No es asunto nuestro.", "It is none of our business."), "", f"base = 37 modifier = {{ add = 23 has_war = yes }} modifier = {{ add = 13 has_stability < 0.37 }}"),
      O(("Apoyar a [mdr_pst_t.GetName].", "Back [mdr_pst_t.GetName]."),
        f"add_political_power = -17 {T} = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_stood_by_us }} }} {S} = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_took_their_side }} }} "
        f"hidden_effect = {{ {count('back')} set_country_flag = {{ flag = mdr_pst_back@FROM days = {DAYS} value = 1 }} {T} = {{ if = {{ limit = {{ NOT = {{ has_idea = mdr_pst_backed }} }} add_timed_idea = {{ idea = mdr_pst_backed days = {DAYS} }} }} }} }}",
        f"base = 7 modifier = {{ add = 31 OR = {{ is_in_faction_with = {T} has_guaranteed = {T} }} }} modifier = {{ add = 17 {likes(T, 37)} }} modifier = {{ add = 13 {hates(S, -37)} }} modifier = {{ factor = 0.2 {likes(S, 37)} }} modifier = {{ factor = 0.4 {S} = {{ strength_ratio = {{ tag = ROOT ratio > 2.7 }} }} }} modifier = {{ add = 9 {T} = {{ has_country_flag = mdr_pst_appeal }} }} {HISTAI}",
        tt=("Su ejército defiende mejor mientras dure la crisis. Si hay guerra, nos van a pedir que cumplamos.", "Its army defends better while the crisis lasts. If there is a war, we will be asked to keep our word.")),
      O(("Condenar la amenaza.", "Condemn the threat."), f"add_political_power = -7 {S} = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_condemned_us }} add_political_power = -9 }} hidden_effect = {{ {count('blame')} set_country_flag = {{ flag = mdr_pst_blame@FROM days = {DAYS} value = 1 }} }}",
        f"base = 19 modifier = {{ add = 13 has_elections = yes }} modifier = {{ add = 17 {T} = {{ has_country_flag = mdr_pst_appeal }} }} modifier = {{ factor = 0.2 {likes(S, 37)} }}"),
      O(("Poner al ejército en alerta.", "Put the army on alert."), f"add_timed_idea = {{ idea = mdr_pst_alert days = 127 }} hidden_effect = {{ {count('alert')} }}",
        f"base = 11 modifier = {{ add = 23 is_neighbor_of = {S} NOT = {{ {likes(S, 17)} }} }} modifier = {{ factor = 0.3 NOT = {{ is_neighbor_of = {S} }} }}", f"OR = {{ is_neighbor_of = {T} is_neighbor_of = {S} }} NOT = {{ has_idea = mdr_pst_alert }}"),
      O(("Ponernos del lado de [mdr_pst_s.GetName].", "Side with [mdr_pst_s.GetName]."),
        f"add_political_power = -11 {S} = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_stood_by_us }} add_war_support = 0.007 }} {T} = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_took_their_side }} add_war_support = -0.011 }} hidden_effect = {{ {count('side')} set_country_flag = {{ flag = mdr_pst_side@FROM days = {DAYS} value = 1 }} }}",
        f"base = 3 modifier = {{ add = 29 OR = {{ is_in_faction_with = {S} {likes(S, 57)} }} }} modifier = {{ add = 11 {hates(T, -37)} }} modifier = {{ factor = 0 OR = {{ is_in_faction_with = {T} has_guaranteed = {T} {likes(T, 37)} }} }} {HISTAI}",
        f"NOT = {{ has_guaranteed = {T} }} NOT = {{ is_in_faction_with = {T} }}")],
     "GFX_politics_demands", trigger=f"NOT = {{ has_war_with = {T} }} NOT = {{ has_war_with = {S} }} {T} = {{ exists = yes has_country_flag = mdr_pst_live }} {S} = {{ exists = yes }}",
     comment="A third country, FROM the target. The first option is what silence means.")

COUNT = " ".join(f"set_variable = {{ mdr_pst_s_{n} = mdr_t_{n} }}" for n in ("back", "blame", "alert", "side"))
READ = " ".join(f"set_temp_variable = {{ mdr_t_{n} = mdr_pst_n_{n} }}" for n in ("back", "blame", "alert", "side"))
m.ev(2, ("Quién dijo qué", "Who Said What"),
     ("Pasaron nueve días desde que [mdr_pst_t.GetNameDef] rechazó el ultimátum de [mdr_pst_s.GetNameDef]. Este es el recuento de la cancillería:\\n\\nApoyan a [mdr_pst_t.GetNameDef]: §Y[?mdr_pst_s_back|0]§!\\nCondenan la amenaza: §Y[?mdr_pst_s_blame|0]§!\\nPusieron su ejército en alerta: §Y[?mdr_pst_s_alert|0]§!\\nApoyan a [mdr_pst_s.GetNameDef]: §Y[?mdr_pst_s_side|0]§!",
      "Nine days have passed since [mdr_pst_t.GetNameDef] rejected the ultimatum of [mdr_pst_s.GetNameDef]. This is the count of the foreign ministry:\\n\\nBack [mdr_pst_t.GetNameDef]: §Y[?mdr_pst_s_back|0]§!\\nCondemn the threat: §Y[?mdr_pst_s_blame|0]§!\\nPut their army on alert: §Y[?mdr_pst_s_alert|0]§!\\nBack [mdr_pst_s.GetNameDef]: §Y[?mdr_pst_s_side|0]§!"),
     [O(("Tomamos nota.", "We take note."), ai="base = 100")], "GFX_politics_talks", imm=f"hidden_effect = {{ {T} = {{ {READ} }} {COUNT} }}",
     trigger=f"is_ai = no {T} = {{ has_country_flag = mdr_pst_live }}", comment="Players only, on either side: the count.")

ARMS = "infantry_weapons_type"
m.ev(3, ("La palabra dada", "Our Word"), ("[mdr_pst_s.GetNameDefCap] cumplió su amenaza. Dijimos en público que íbamos a estar con [mdr_pst_t.GetNameDef], y su embajador vino a preguntar qué quisimos decir.",
      "[mdr_pst_s.GetNameDefCap] has carried out its threat. We said in public that we would stand by [mdr_pst_t.GetNameDef], and its ambassador has come to ask what we meant."),
     [O(("Fue un apoyo moral.", "It was moral support."), f"add_political_power = -13 add_stability = -0.011 {T} = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_broke_word }} }}", "base = 13"),
      O(("Mandar armas.", "Send weapons."), f"send_equipment = {{ equipment = {ARMS} amount = 2700 target = {T} }} {T} = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_kept_word }} add_war_support = 0.013 }} {S} = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_took_their_side }} }}",
        f"base = 31 modifier = {{ factor = 0.2 NOT = {{ has_equipment = {{ {ARMS} > 9100 }} }} }}", f"has_equipment = {{ {ARMS} > 2699 }}"),
      O(("Mandar dinero.", "Send money."), f"hidden_effect = {{ set_temp_variable = {{ mdr_t_m = gdp_total }} multiply_temp_variable = {{ mdr_t_m = 0.7 }} divide_temp_variable = {{ mdr_t_m = 1000 }} "
        f"set_temp_variable = {{ mdr_t_neg = mdr_t_m }} multiply_temp_variable = {{ mdr_t_neg = -1 }} {money('mdr_t_neg')} {T} = {{ {money('mdr_t_m')} }} }} "
        f"{T} = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_kept_word }} }}",
        "base = 23", "mdr_aid_solvent = yes set_temp_variable = { mdr_t_c = gdp_total } multiply_temp_variable = { mdr_t_c = 0.0011 } check_variable = { treasury > mdr_t_c }", tt=("Un 0,07% de nuestro PIB.", "0.07% of our GDP."))],
     "GFX_politics_negotiations", trigger=f"{T} = {{ exists = yes has_war_with = {S} }}", comment="Whoever promised support, two days into the war.")
m.ev(4, ("Después del no", "After the No"), ("Rechazamos el ultimátum de [mdr_pst_s.GetNameDef]. En la calle cantan el himno y en los supermercados falta agua embotellada. El gabinete quiere saber qué se hace esta noche.",
      "We have rejected the ultimatum of [mdr_pst_s.GetNameDef]. In the streets they are singing the anthem, and the supermarkets are out of bottled water. The cabinet wants to know what is to be done tonight."),
     [O(("Seguir como un día cualquiera.", "Carry on as on any other day."), "add_stability = 0.007", f"base = 13 modifier = {{ add = 31 {S} = {{ strength_ratio = {{ tag = ROOT ratio < 0.77 }} }} }}"),
      O(("Movilizar a los reservistas.", "Call up the reservists."), f"add_political_power = -13 add_timed_idea = {{ idea = mdr_pst_mobilised days = {DAYS} }}", f"base = 27 modifier = {{ add = 19 is_neighbor_of = {S} }} modifier = {{ factor = 0.3 has_war = yes }}"),
      O(("Pedir ayuda a todo el que atienda.", "Call everyone who will pick up the phone."), f"add_political_power = -29 add_war_support = -0.007 hidden_effect = {{ set_country_flag = {{ flag = mdr_pst_appeal days = {DAYS} value = 1 }} }}",
        f"base = 21 modifier = {{ add = 23 {S} = {{ strength_ratio = {{ tag = ROOT ratio > 1.7 }} }} }}", tt=("Es más probable que los vecinos, los garantes y las potencias nos apoyen o condenen la amenaza.", "Neighbours, guarantors and powers are likelier to back us or to condemn the threat.")),
      O(("Bajar el tono en público.", "Tone it down in public."), f"add_war_support = -0.019 {S} = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_calmer }} }}", "base = 9 modifier = { add = 17 has_stability < 0.31 }")],
     "GFX_politics_demands", trigger=f"NOT = {{ has_war_with = {S} }}", comment="The threatened country itself, before anybody else speaks.")
m.write_events("mdr_posture_events")

# ================================================================ decisions of a third country while the crisis lasts

def dec(k, icon, cost, nm, ds, vis, tt, body, ai):
    m.used.add(icon)
    m.loc(k, *nm); m.loc(k + "_desc", *ds); m.loc(k + "_tt", *tt)
    return f"""{k} = {{ icon = {icon} cost = {cost} days_re_enable = {DAYS} target_array = global.mdr_pst_list
        target_root_trigger = {{ check_variable = {{ global.mdr_pst_list^num > 0 }} }}
        target_trigger = {{ mdr_pst_can_act = yes {vis} }}
        available = {{ has_civil_war = no }}
        complete_effect = {{ log = "[GetDateText]: [Root.GetName]: Decision {k} on [From.GetName]" custom_effect_tooltip = {k}_tt hidden_effect = {{ {body} }} }}
        ai_will_do = {{ {ai} }} }} """


UNBLAME = "if = { limit = { has_country_flag = mdr_pst_blame@FROM } clr_country_flag = mdr_pst_blame@FROM FROM = { add_to_variable = { mdr_pst_n_blame = -1 } } } "
d = "mdr_crisis_category = { "
d += dec("mdr_pst_dec_back", "GFX_decision_generic_civil_support", 29, ("Ponerse del lado de [FROM.GetName]", "Take the Side of [FROM.GetName]"),
         ("Condenar ya no alcanza. Decirlo en público obliga: si empieza la guerra, nos lo van a recordar.", "Condemning is no longer enough. Saying it in public is binding: if war begins, we will be reminded of it."),
         "NOT = { has_country_flag = mdr_pst_back@FROM }",
         ("Su ejército defiende mejor mientras dure la crisis y mejora la relación. Si hay guerra, nos van a pedir que cumplamos.", "Its army defends better while the crisis lasts, and relations improve. If there is a war, we will be asked to keep our word."),
         f"set_country_flag = {{ flag = mdr_pst_back@FROM days = {DAYS} value = 1 }} {UNBLAME} FROM = {{ add_to_variable = {{ mdr_pst_n_back = 1 }} add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_stood_by_us }} "
         f"if = {{ limit = {{ NOT = {{ has_idea = mdr_pst_backed }} }} add_timed_idea = {{ idea = mdr_pst_backed days = {DAYS} }} }} set_temp_variable = {{ mdr_t_s = mdr_pst_from }} }} var:mdr_t_s = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_took_their_side }} }}",
         "base = 1 modifier = { add = 3 OR = { has_guaranteed = FROM is_in_faction_with = FROM } } modifier = { add = 2 mdr_pst_foe = yes } modifier = { factor = 0 mdr_pst_pal = yes } modifier = { factor = 0.2 NOT = { has_opinion = { target = FROM value > 17 } } } modifier = { factor = 0.1 mdr_pst_quiet = yes }")
d += dec("mdr_pst_dec_press", "GFX_decision_generic_police_action", 47, ("Presionar a quien amenaza a [FROM.GetName]", "Press Whoever Threatens [FROM.GetName]"),
         ("Contratos que se demoran, visas que no salen, puertos que revisan cada contenedor. No es un embargo, pero se nota.", "Contracts that drag on, visas that never arrive, ports that inspect every container. It is not an embargo, but it is felt."),
         "OR = { has_country_flag = mdr_pst_back@FROM has_country_flag = mdr_pst_blame@FROM } NOT = { has_country_flag = mdr_pst_press@FROM }",
         ("Quien amenaza pierde exportaciones (−9%), inversión y poder político mientras dure la crisis, y empeora nuestra relación. A nosotros nos cuesta 0,7% de estabilidad.", "Whoever threatens loses exports (−9%), investment and political power while the crisis lasts, and our relations get worse. It costs us 0.7% stability."),
         f"add_stability = -0.007 set_country_flag = {{ flag = mdr_pst_press@FROM days = {DAYS} value = 1 }} FROM = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_stood_by_us }} set_temp_variable = {{ mdr_t_s = mdr_pst_from }} }} "
         f"var:mdr_t_s = {{ add_opinion_modifier = {{ target = ROOT modifier = mdr_pst_pressed_us }} if = {{ limit = {{ NOT = {{ has_idea = mdr_pst_pressed }} }} add_timed_idea = {{ idea = mdr_pst_pressed days = 151 }} }} }}",
         "base = 1 modifier = { add = 3 mdr_pst_foe = yes } modifier = { add = 1 has_elections = yes } modifier = { factor = 0 OR = { mdr_pst_pal = yes has_stability < 0.37 has_political_power < 97 } } modifier = { factor = 0.1 mdr_pst_quiet = yes }")
d += dec("mdr_pst_dec_leave", "GFX_decision_generic_welfare", 13, ("Retirar el apoyo a [FROM.GetName]", "Withdraw Support for [FROM.GetName]"),
         ("Un comunicado de tres líneas, un viernes a la noche.", "A three-line statement, on a Friday night."),
         "has_country_flag = mdr_pst_back@FROM",
         ("Nadie nos va a pedir ayuda si hay guerra, pero no lo van a olvidar.", "Nobody will ask us for help if there is a war, but they will not forget it."),
         "clr_country_flag = mdr_pst_back@FROM FROM = { add_to_variable = { mdr_pst_n_back = -1 } add_opinion_modifier = { target = ROOT modifier = mdr_pst_broke_word } }",
         "base = 1 modifier = { factor = 0 NOT = { OR = { has_defensive_war = yes has_stability < 0.23 has_opinion = { target = FROM value < -23 } } } }")
m.write("common/decisions/mdr_posture_decisions.txt", d + "}")
m.write("common/decisions/categories/mdr_posture_categories.txt", "mdr_crisis_category = { icon = GFX_decision_category_generic_foreign_policy priority = 133 visible = { check_variable = { global.mdr_pst_list^num > 0 } } }")
m.loc("mdr_crisis_category", "Crisis en curso", "Ongoing Crises")
m.loc("mdr_crisis_category_desc", "Alguien amenazó a otro país y la respuesta fue que no. Mientras dure la crisis se puede ir más lejos, o volver atrás.", "Someone has threatened another country, and the answer was no. While the crisis lasts you can go further, or go back.")
m.write_ideas("mdr_posture_ideas")
m.write_loc("mdr_posture")
m.check_sprites()
print("posture: ok")
