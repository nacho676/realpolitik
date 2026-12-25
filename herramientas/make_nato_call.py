"""Articulo 5 con zona real y decision de cada miembro. Genera mdr_art5* (no editar a mano). Correr desde la carpeta del mod.

Millennium Dawn (MD_NATO_on_actions.txt) mete a todos los miembros en la guerra en el acto, sea donde sea. Nuestra copia (actualizar_decisiones.py)
llama a mdr_art5_call en su lugar. Nada corre por dia: solo al declararse una guerra a un miembro o al caer un estado de la zona.
Zona (articulo 6): Europa, Norteamerica, Turquia, Canarias y Madeira. Malvinas, Guayana, Hawai o Guam quedan afuera.
"""
import re
from mdr_gen import MD, ROOT, O, Mod, influence, money

m = Mod("mdr_art5", "make_nato_call.py")
V, A = "event_target:mdr_art5_victim", "event_target:mdr_art5_aggressor"
NEAR = f"any_neighbor_country = {{ OR = {{ tag = {A} tag = {V} is_subject_of = {A} }} }}"
LOG = lambda x: f'log = "[GetDateText]: [This.GetName]: MDR ART5 {x} [mdr_art5_victim.GetName] contra [mdr_art5_aggressor.GetName]"'

m.write("common/scripted_triggers/mdr_art5.txt", f"""
# State scope: the area of Article 6.
mdr_art5_zone_state = {{
    OR = {{ is_on_continent = europe is_on_continent = north_america is_core_of = TUR state = 95 state = 98 }}
}}
# Scope the aggressor, with mdr_art5_victim saved: can this war reach the area? Its capital is in it, or it borders the victim there.
mdr_art5_in_zone = {{
    OR = {{
        original_tag = CUB
        capital_scope = {{ mdr_art5_zone_state = yes }}
        any_owned_state = {{ any_neighbor_state = {{ is_owned_by = event_target:mdr_art5_victim mdr_art5_zone_state = yes }} }}
    }}
}}
""")

m.write("common/scripted_effects/mdr_art5.txt", f"""
# ROOT the aggressor (not a member), FROM the member attacked, or a subject of one. From MD_NATO_on_actions.txt.
mdr_art5_call = {{
    save_event_target_as = mdr_art5_aggressor
    FROM = {{ save_event_target_as = mdr_art5_victim }}
    if = {{ limit = {{ mdr_art5_in_zone = yes }} mdr_art5_invoke = yes }}
    else = {{
        for_each_scope_loop = {{ array = global.nato_members
            if = {{ limit = {{ mdr_art5_can_answer = yes }} country_event = {{ id = mdr_art5.2 hours = 8 random_hours = 40 }} }} }}
        news_event = {{ id = mdr_art5.4 hours = 6 }}
    }}
}}
# Same scopes. Once per aggressor and victim.
mdr_art5_invoke = {{
    if = {{ limit = {{ NOT = {{ FROM = {{ has_country_flag = mdr_art5_called@ROOT }} }} }}
        FROM = {{ set_country_flag = {{ flag = mdr_art5_called@ROOT days = 700 value = 1 }} }}
        for_each_scope_loop = {{ array = global.nato_members
            if = {{ limit = {{ mdr_art5_can_answer = yes }} country_event = {{ id = mdr_art5.1 hours = 5 random_hours = 31 }} }} }}
        news_event = {{ id = mdr_art5.3 hours = 4 }}
    }}
}}
# A state changed hands: ROOT the new controller, FROM the old one, FROM.FROM the state. A far war reaches the area.
mdr_art5_breach = {{
    save_event_target_as = mdr_art5_aggressor
    FROM = {{ save_event_target_as = mdr_art5_victim }}
    mdr_art5_invoke = yes
}}
# Member scope: it chose to fight. The brake goes, so the game's own AI also brings it in against whoever helps the aggressor.
mdr_art5_join = {{
    set_country_flag = {{ flag = mdr_art5_joined days = 700 value = 1 }}
    if = {{ limit = {{ has_idea = mdr_art5_own_choice }} remove_ideas = mdr_art5_own_choice }}
}}
# Any scope, at the start and once a week: only the members carry the hidden idea.
mdr_art5_sync = {{
    every_country = {{ limit = {{ has_country_flag = mdr_art5_joined has_war = no }} clr_country_flag = mdr_art5_joined }}
    every_country = {{ limit = {{ has_idea = NATO_member NOT = {{ has_idea = mdr_art5_own_choice }} NOT = {{ has_country_flag = mdr_art5_joined }} }} add_ideas = mdr_art5_own_choice }}
    every_country = {{ limit = {{ has_idea = mdr_art5_own_choice NOT = {{ has_idea = NATO_member }} }} remove_ideas = mdr_art5_own_choice }}
}}
# Member scope. Rifles and money for the country attacked.
mdr_art5_arms = {{
    set_temp_variable = {{ mdr_art5_money = gdp_total }}
    multiply_temp_variable = {{ mdr_art5_money = 1.7 }}
    divide_temp_variable = {{ mdr_art5_money = 1000 }}
    clamp_temp_variable = {{ var = mdr_art5_money min = 0.02 max = 23 }}
    set_temp_variable = {{ treasury_change = mdr_art5_money }}
    multiply_temp_variable = {{ treasury_change = -1 }}
    modify_treasury_effect = yes
    {V} = {{ set_temp_variable = {{ treasury_change = mdr_art5_money }} modify_treasury_effect = yes }}
    if = {{ limit = {{ has_equipment = {{ infantry_weapons_type > 3100 }} }} send_equipment = {{ type = infantry_weapons_type amount = 1700 target = {V} }} }}
}}
mdr_art5_sanction = {{
    add_opinion_modifier = {{ target = {A} modifier = harsh_sanctions }}
    {A} = {{ add_opinion_modifier = {{ target = PREV modifier = usa_fp_diplomatic_protest }} }}
    if = {{ limit = {{ {A} = {{ NOT = {{ has_idea = mdr_art5_sanctioned }} }} }} {A} = {{ add_timed_idea = {{ idea = mdr_art5_sanctioned days = 365 }} }} }}
}}
""")
t = (ROOT / "common/scripted_triggers/mdr_art5.txt")
t.write_text(t.read_text(encoding="utf-8") + """
# Member scope, inside mdr_art5_call.
mdr_art5_can_answer = {
	has_idea = NATO_member
	is_subject = no
	NOT = { tag = event_target:mdr_art5_victim }
	NOT = { has_country_flag = collapsed_nation }
	NOT = { has_war_with = event_target:mdr_art5_aggressor }
}
""", encoding="utf-8", newline="\n")

m.idea("mdr_art5_sanctioned", "embargo", {"min_export": 0.13, "consumer_goods_factor": 0.04, "political_power_factor": -0.09},
       "Sanciones de la Alianza", "Alliance Sanctions", "Bancos cerrados, piezas que no llegan y puertos que piden más papeles que de costumbre.", "Closed banks, parts that do not arrive and ports that ask for more papers than usual.")

BLOCKS = f"{V} = {{ has_war_with = {A} }}"
JOIN = f"mdr_art5_join = yes add_to_war = {{ targeted_alliance = {V} enemy = {A} hostility_reason = NATO_collective_defense_agreement }} country_event = {{ id = mdr_art5.5 hours = 2 }} {LOG('entra en la guerra por')}"
friend = f"modifier = {{ factor = 0.57 NOT = {{ has_opinion = {{ target = {V} value > -1 }} }} }}"
likes_a = f"has_opinion = {{ target = {A} value > 31 }}"
m.ev(1, ("Un ataque contra todos", "An Attack against All"),
     ("[mdr_art5_aggressor.GetNameDefCap] atacó a [mdr_art5_victim.GetNameDef] dentro de la zona del tratado. El Consejo del Atlántico Norte invoca el Artículo 5. El texto no obliga a la guerra: cada aliado toma «las medidas que juzgue necesarias». Los demás embajadores están esperando la nuestra.",
      "[mdr_art5_aggressor.GetNameDefCap] has attacked [mdr_art5_victim.GetNameDef] inside the treaty area. The North Atlantic Council invokes Article 5. The text does not oblige anyone to go to war: each ally takes 'such action as it deems necessary'. The other ambassadors are waiting for ours."),
     [O(("Entrar en la guerra.", "Enter the war."), JOIN, f"""base = 100
         modifier = {{ factor = 3.1 {NEAR} }}
         modifier = {{ factor = 2.7 is_faction_leader = yes }}
         {friend}
         modifier = {{ factor = 0.43 {likes_a} }}
         modifier = {{ factor = 0.47 check_variable = {{ mdr_wex > 13 }} }}
         modifier = {{ factor = 0.53 has_war = yes }}
         modifier = {{ factor = 0.61 NOT = {{ has_war_support > 0.23 }} }}
         modifier = {{ factor = 0.71 NOT = {{ num_divisions > 3 }} }}"""),
      O(("Mandar armas y dinero.", "Send weapons and money."), f"mdr_art5_arms = yes mdr_art5_sanction = yes {V} = {{ add_opinion_modifier = {{ target = PREV modifier = gratitude }} }} {LOG('manda armas a')}", "base = 23"),
      O(("Sancionar al agresor.", "Sanction the aggressor."), f"mdr_art5_sanction = yes {LOG('sanciona por')}", f"base = 7 modifier = {{ factor = 0.3 {likes_a} }}"),
      O(("Una condena por escrito.", "A written condemnation."), f"add_political_power = 15 {V} = {{ add_opinion_modifier = {{ target = PREV modifier = betrayed_our_cause }} }} {LOG('solo condena por')}", f"base = 2 modifier = {{ factor = 9 {likes_a} }}")],
     "GFX_world_nato_article", trigger=f"{BLOCKS} NOT = {{ has_war_with = {A} }}")
m.ev(2, ("Fuera de la zona del tratado", "Outside the Treaty Area"),
     ("[mdr_art5_aggressor.GetNameDefCap] y [mdr_art5_victim.GetNameDef] están en guerra lejos del Atlántico Norte. El Artículo 6 no cubre esos territorios y nadie puede exigir nada. Igual, un aliado nos está mirando.",
      "[mdr_art5_aggressor.GetNameDefCap] and [mdr_art5_victim.GetNameDef] are at war far from the North Atlantic. Article 6 does not cover those territories and nobody can demand anything. Still, an ally is looking at us."),
     [O(("Es asunto de ellos.", "It is their affair."), LOG("queda neutral en la guerra de"), "base = 57"),
      O(("Sancionar al agresor.", "Sanction the aggressor."), f"mdr_art5_sanction = yes {LOG('sanciona por')}", f"base = 17 modifier = {{ factor = 2.3 has_opinion = {{ target = {V} value > 41 }} }} modifier = {{ factor = 0.2 {likes_a} }}"),
      O(("Mandar armas y dinero.", "Send weapons and money."), f"mdr_art5_arms = yes {V} = {{ add_opinion_modifier = {{ target = PREV modifier = gratitude }} }} {LOG('manda armas a')}", f"base = 5 modifier = {{ factor = 3.3 has_opinion = {{ target = {V} value > 41 }} }} modifier = {{ factor = 0.1 {likes_a} }}"),
      O(("Pelear a su lado de todos modos.", "Fight beside them anyway."), JOIN, "base = 0")],
     "GFX_news_nato", trigger=f"{BLOCKS} NOT = {{ has_war_with = {A} }}")
m.ev(3, ("Se invoca el Artículo 5", "Article 5 Invoked"),
     ("Después del ataque de [mdr_art5_aggressor.GetNameDef] a [mdr_art5_victim.GetNameDef], la Alianza se reúne de urgencia. Hasta ahora esto pasó una sola vez, el 12 de septiembre de 2001. En las próximas horas cada capital dirá si manda soldados, armas o palabras.",
      "After the attack by [mdr_art5_aggressor.GetNameDef] on [mdr_art5_victim.GetNameDef], the Alliance meets in emergency session. This had happened only once, on 12 September 2001. In the next few hours each capital will say whether it sends soldiers, weapons or words."),
     [O(("Contener la respiración.", "Hold our breath."), ai="base = 1")], "GFX_news_nato", news=True)
m.ev(4, ("La Alianza mira desde lejos", "The Alliance Watches from Afar"),
     ("[mdr_art5_victim.GetNameDefCap] está en guerra con [mdr_art5_aggressor.GetNameDef], pero no en el Atlántico Norte. La OTAN recuerda que su tratado termina en el trópico de Cáncer. Cada aliado decide por su cuenta.",
      "[mdr_art5_victim.GetNameDefCap] is at war with [mdr_art5_aggressor.GetNameDef], but not in the North Atlantic. NATO recalls that its treaty ends at the Tropic of Cancer. Each ally decides on its own."),
     [O(("Tomamos nota.", "We take note."), ai="base = 1")], "GFX_news_nato", news=True)

# add_to_war did nothing in the game of 24 December 2026 (ten members said yes and none was at war days later): this one makes sure.
m.ev(5, hidden=True, trigger=f"{BLOCKS} NOT = {{ has_war_with = {A} }} NOT = {{ has_non_aggression_pact_with = {A} }}",
     imm=f"declare_war_on = {{ target = {A} type = topple_government }} {LOG('entra (declaracion directa) por')}",
     comment="Member that chose to fight and is still not in the war two hours later.")

m.write("common/on_actions/mdr_art5_on_actions.txt", """on_actions = {
    # A member loses a state of the treaty area in a war that had begun outside it.
    on_state_control_changed = { effect = {
        if = { limit = { has_war_with = FROM NOT = { has_idea = NATO_member }
                NOT = { has_global_flag = GAME_RULE_nato_disabled }
                FROM = { has_idea = NATO_member NOT = { has_country_flag = mdr_art5_called@ROOT } }
                FROM.FROM = { is_owned_by = FROM mdr_art5_zone_state = yes } }
            FROM = { if = { limit = { has_defensive_war_with = ROOT } ROOT = { mdr_art5_breach = yes } } }
        }
    } }
}""")
# The game's own AI walks into every war of an ally at 3:00, whatever the faction rule says (the Falklands included): members only decide by event.
m.ideas.append("mdr_art5_own_choice = { picture = embargo allowed = { always = no } modifier = { ai_join_ally_desire_factor = -10000 ai_call_ally_desire_factor = -10000 } }")
m.write_ideas("mdr_art5_ideas")
p = ROOT / "common/ideas/mdr_art5_ideas.txt"; s = p.read_text(encoding="utf-8"); i = s.index("\t\tmdr_art5_own_choice"); j = s.rindex("\t}\n}")
p.write_text(s[:i].rstrip() + "\n\t}\n\thidden_ideas = {\n" + s[i:j] + "\t}\n}\n", encoding="utf-8", newline="\n")
m.loc("mdr_art5_own_choice", "Cada aliado decide", "Each Ally Decides")
m.write_events("mdr_art5_events"); m.write_loc("mdr_art5"); m.check_sprites(["GFX_idea_embargo"])
print(len(m.events), "eventos")
