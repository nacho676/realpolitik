"""Election disinformation (Realpolitik): while a country is in campaign, another can help one of its parties with its own media,
account farms or leaked documents. The target answers, two permanent protections exist, and whoever is caught pays for it.

Writes: events/mdr_dsi_events.txt, common/scripted_effects/mdr_dsi.txt, common/scripted_triggers/mdr_dsi_triggers.txt,
common/scripted_localisation/mdr_dsi_loc.txt, common/scripted_diplomatic_actions/mdr_ult_election_action.txt,
common/decisions/mdr_dsi_decisions.txt, common/decisions/categories/mdr_dsi_categories.txt, common/ideas/mdr_dsi_ideas.txt,
common/opinion_modifiers/mdr_dsi_opinion_modifiers.txt, common/on_actions/mdr_dsi_on_actions.txt,
common/on_actions/mdr_diag_dsi_on_actions.txt and the texts.
Run from the mod folder:  python herramientas/make_disinfo.py          (then anotar_eventos.py and make_diag_opciones.py)

No periodic cost: everything hangs from Millennium Dawn's on_new_term_election, which fires once per election.

History. mdr_ai_election_hold (mdr_ai.txt) and mdr_gov_hold_vote (gobiernos.py) hand an AI election to the real winner. Both ask
mdr_dsi_history_check first: when a PLAYER operated and the helped party is ahead in the polls, they step aside and Millennium Dawn
counts the vote as it is. A party that is still behind after the push changes nothing: the operation never turns a big gap around.
Without a player, nothing moves any popularity and history runs as before.
"""
from mdr_gen import HIST, O, Mod

m = Mod("mdr_dsi", "make_disinfo.py")
# A localisation line cannot hold a real line break.
_loc = m.loc
m.loc = lambda k, es, en: _loc(k, es.replace("\n", "\\n"), en.replace("\n", "\\n"))

# Party slots of Millennium Dawn, in order; each has a scripted localisation <name>_L.
PARTIES = ["Western_Autocracy", "conservatism", "liberalism", "socialism", "communist_state", "anarchist_communism", "Conservative",
           "Autocracy", "Mod_Vilayat_e_Faqih", "Vilayat_e_Faqih", "Kingdom", "Caliphate", "Neutral_Muslim_Brotherhood",
           "Neutral_Autocracy", "Neutral_conservatism", "oligarchism", "Neutral_Libertarian", "Neutral_green", "neutral_Social",
           "Neutral_Communism", "Nat_Populism", "Nat_Fascism", "Nat_Autocracy", "Monarchist"]

# Method: (number, push, risk of being caught, political power, share of GDP, es, en)
METHODS = [(1, 0.027, 19, 41, 0.00013, "Prensa propia", "Our own media"),
           (2, 0.043, 37, 61, 0.00029, "Granjas de cuentas", "Account farms"),
           (3, 0.059, 53, 79, 0.00047, "Filtrar documentos", "Leak documents")]
# The target's media law: (idea, factor on the push, added risk). No law: 0.83.
MEDIA = [("mdr_media_free", 0.73, 11), ("mdr_media_regulated", 0.91, 5), ("mdr_media_pressured", 1, 0),
         ("mdr_media_censored", 0.29, -7), ("mdr_media_total_control", 0.11, -11)]

# Known cases, historical rule only: (target, after, before, who, party slot helped, method). The 2020 windows are cut at the start of
# 2020 (17 August): Taiwan had already voted, the United States had not.
CASES = [("UKR", "2004.1.1", "2005.1.1", "SOV", 6, 1),
         ("USA", "2016.1.1", "2017.1.1", "SOV", 1, 3),
         ("FRA", "2017.1.1", "2018.1.1", "SOV", 20, 3),
         ("USA", "2020.8.17", "2021.1.1", "SOV", 1, 2),
         ("TAI", "2019.11.1", "2020.8.1", "CHI", 1, 2),
         ("TAI", "2023.11.1", "2025.1.1", "CHI", 1, 1),
         ("ROM", "2024.1.1", "2025.1.1", "SOV", 20, 2),
         ("MLV", "2024.1.1", "2026.1.1", "SOV", 5, 2),
         ("GEO", "2024.1.1", "2025.1.1", "SOV", 2, 1),
         ("GER", "2025.1.1", "2026.1.1", "SOV", 20, 2)]
# Who may meddle with the dynamic rule.
CAPABLE = ["SOV", "CHI", "USA", "PER", "TUR"]

PIC_DAY, PIC_RALLY, PIC_PRESS = "GFX_election_day", "GFX_election_rally", "GFX_news_press_conference"

# ---------------------------------------------------------------- triggers
m.write("common/scripted_triggers/mdr_dsi_triggers.txt", """
# Current scope: a player. PREV: the country voting. Whether its election is worth telling.
mdr_dsi_matters = {
	OR = {
		is_neighbor_of = PREV
		is_in_faction_with = PREV
		has_war_with = PREV
		has_opinion = { target = PREV value < -37 }
		PREV = { OR = { has_idea = super_power has_idea = great_power } }
	}
}

# Scope: an AI that could meddle. PREV: the country voting (dynamic rule).
mdr_dsi_ai_wants = {
	is_ai = yes
	NOT = { is_in_faction_with = PREV }
	NOT = { is_subject_of = PREV }
	OR = {
		has_opinion = { target = PREV value < -11 }
		is_neighbor_of = PREV
		has_war_with = PREV
	}
}
""")

# ---------------------------------------------------------------- party names
loc = []
for key, var in (("MdrDsiPartyA", "mdr_dsi_ia"), ("MdrDsiPartyB", "mdr_dsi_ib"), ("MdrDsiPartyC", "mdr_dsi_ic"), ("MdrDsiHelped", "mdr_dsi_helped")):
    body = "".join(f'text = {{ trigger = {{ check_variable = {{ {var} = {i} }} }} localization_key = "[{p}_L]" }} ' for i, p in enumerate(PARTIES))
    loc.append(f"defined_text = {{ name = {key} {body}}}")
loc.append("""defined_text = { name = MdrDsiOutcome
	text = { trigger = { check_variable = { ruling_party = mdr_dsi_helped } } localization_key = MDR_DSI_OUT_GOV }
	text = { trigger = { is_in_array = { gov_coalition_array = mdr_dsi_helped } } localization_key = MDR_DSI_OUT_COALITION }
	text = { localization_key = MDR_DSI_OUT_NO } }""")
loc.append("""defined_text = { name = MdrDsiSecret
	text = { trigger = { has_country_flag = mdr_dsi_found } localization_key = MDR_DSI_FOUND }
	text = { localization_key = MDR_DSI_HIDDEN } }""")
m.write("common/scripted_localisation/mdr_dsi_loc.txt", "\n".join(loc))
m.loc("MDR_DSI_OUT_GOV", "El partido que ayudamos, [MdrDsiHelped], §Ggobierna§!.", "The party we helped, [MdrDsiHelped], §Ggoverns§!.")
m.loc("MDR_DSI_OUT_COALITION", "El partido que ayudamos, [MdrDsiHelped], §Yentró en la coalición§! pero no la encabeza.", "The party we helped, [MdrDsiHelped], §Yjoined the coalition§! but does not lead it.")
m.loc("MDR_DSI_OUT_NO", "El partido que ayudamos, [MdrDsiHelped], §Rquedó afuera§!. La distancia era demasiado grande o las alianzas no le alcanzaron.", "The party we helped, [MdrDsiHelped], §Rstayed out§!. The gap was too wide or it could not find partners.")
m.loc("MDR_DSI_FOUND", "§RNos descubrieron.§! El rastro lleva hasta nosotros y la prensa ya lo publicó.", "§RWe were caught.§! The trail leads back to us and the press has printed it.")
m.loc("MDR_DSI_HIDDEN", "§GNadie puede probar nada.§!", "§GNobody can prove anything.§!")

# ---------------------------------------------------------------- effects
media = []
for i, (idea, factor, risk) in enumerate(MEDIA):
    change = (f"multiply_temp_variable = {{ mdr_t_g = {factor} }} " if factor != 1 else "") + (f"add_to_temp_variable = {{ mdr_t_r = {risk} }}" if risk else "")
    media.append(f"{'if' if not i else 'else_if'} = {{ limit = {{ has_idea = {idea} }} {change} }}")
media.append("else = { multiply_temp_variable = { mdr_t_g = 0.83 } }")

numbers = "\n".join(f"{'if' if n == 1 else 'else_if'} = {{ limit = {{ check_variable = {{ mdr_t_m = {n} }} }} set_temp_variable = {{ mdr_t_g = {g} }} set_temp_variable = {{ mdr_t_r = {r} }} }}"
                    for n, g, r, *_ in METHODS[:2])
numbers += f"\nelse = {{ set_temp_variable = {{ mdr_t_g = {METHODS[2][1]} }} set_temp_variable = {{ mdr_t_r = {METHODS[2][2]} }} }}"

preview = "\n".join(f"""set_temp_variable = {{ mdr_t_m = {n} }}
	mdr_dsi_numbers = yes
	set_variable = {{ PREV.mdr_dsi_g{n} = mdr_t_g }}
	set_variable = {{ PREV.mdr_dsi_r{n} = mdr_t_r }}""" for n, *_ in METHODS)

pay = "\n".join(f"""if = {{ limit = {{ check_variable = {{ mdr_dsi_m = {n} }} }}
		add_political_power = -{pp}
		set_temp_variable = {{ treasury_change = {{ value = gdp_total multiply = -{share} }} }}
		modify_treasury_effect = yes
	}}""" for n, _g, _r, pp, share, *_ in METHODS)

cases = []
for target, after, before, who, party, method in CASES:
    cases.append(f"""if = {{ limit = {{ original_tag = {target} date > {after} date < {before} country_exists = {who} {who} = {{ is_ai = yes NOT = {{ is_in_faction_with = PREV }} }} }}
		set_variable = {{ mdr_dsi_case = 1 }}
		{who} = {{ set_variable = {{ mdr_dsi_to = PREV.id }} set_variable = {{ mdr_dsi_party = {party} }} set_variable = {{ mdr_dsi_m = {method} }} mdr_dsi_launch = yes }}
	}}""")

candidates = []
for tag in CAPABLE:
    candidates.append(f"""if = {{ limit = {{ check_variable = {{ mdr_t_done = 0 }} country_exists = {tag} NOT = {{ original_tag = {tag} }} {tag} = {{ mdr_dsi_ai_wants = yes }} }}
			random = {{ chance = 11
				set_temp_variable = {{ mdr_t_done = 1 }}
				{tag} = {{ mdr_dsi_ai_operate = yes }}
			}}
		}}""")

m.write("common/scripted_effects/mdr_dsi.txt", f"""
# Target scope: a campaign starts (on_new_term_election). Whatever was left of the last one goes away.
mdr_dsi_campaign = {{
	clr_country_flag = mdr_dsi_hit
	clr_country_flag = mdr_dsi_player
	clr_country_flag = mdr_dsi_real
	clr_country_flag = mdr_dsi_found
	clr_country_flag = mdr_dsi_resolved
	clear_variable = mdr_dsi_case
	# Ten days to move: the vote is counted on the fourteenth.
	set_country_flag = {{ flag = mdr_dsi_open days = 10 value = 1 }}
	country_event = {{ id = mdr_dsi.10 days = 3 }}
	country_event = {{ id = mdr_dsi.11 days = 9 }}
}}

# Target scope. The polls a player is shown: the ruling party (a), the strongest other (b) and one more (c): the strongest of the
# outlook of temp mdr_t_arp (the helper's ruling party) if it has some weight, else the third strongest.
mdr_dsi_rank = {{
	recalculate_party = yes
	clear_temp_array = mdr_t_pop
	for_loop_effect = {{ start = 0 end = 24 value = mdr_t_i add_to_temp_array = {{ mdr_t_pop = party_pop_array^mdr_t_i }} }}
	set_variable = {{ mdr_dsi_ia = ruling_party }}
	set_variable = {{ mdr_dsi_sa = party_pop_array^ruling_party }}
	set_temp_variable = {{ mdr_t_pop^ruling_party = -1 }}
	find_highest_in_array = {{ array = mdr_t_pop value = mdr_t_v index = mdr_t_x }}
	set_variable = {{ mdr_dsi_ib = mdr_t_x }}
	set_variable = {{ mdr_dsi_sb = mdr_t_v }}
	set_temp_variable = {{ mdr_t_pop^mdr_t_x = -1 }}
	find_highest_in_array = {{ array = mdr_t_pop value = mdr_t_v index = mdr_t_x }}
	set_variable = {{ mdr_dsi_ic = mdr_t_x }}
	set_variable = {{ mdr_dsi_sc = mdr_t_v }}
	set_temp_variable = {{ outlook_party_index = mdr_t_arp }}
	set_outlook_from_party_index = yes
	set_temp_variable = {{ mdr_t_aout = outlook_id }}
	set_temp_variable = {{ mdr_t_best = 0.037 }}
	set_variable = {{ mdr_dsi_match = 0 }}
	for_loop_effect = {{ start = 0 end = 24 value = mdr_t_i
		set_temp_variable = {{ outlook_party_index = mdr_t_i }}
		set_outlook_from_party_index = yes
		if = {{ limit = {{ check_variable = {{ outlook_id = mdr_t_aout }} check_variable = {{ mdr_t_pop^mdr_t_i > mdr_t_best }} NOT = {{ check_variable = {{ mdr_t_i = mdr_dsi_ib }} }} }}
			set_temp_variable = {{ mdr_t_best = mdr_t_pop^mdr_t_i }}
			set_variable = {{ mdr_dsi_ic = mdr_t_i }}
			set_variable = {{ mdr_dsi_sc = mdr_t_best }}
			set_variable = {{ mdr_dsi_match = 1 }}
		}}
	}}
}}

# Target scope. In: temps mdr_t_m (method) and mdr_t_agency (1: the helper has an intelligence agency). Out: temps mdr_t_g (push on
# the party) and mdr_t_r (risk of being caught, %).
mdr_dsi_numbers = {{
	{numbers}
	{chr(10).join(media)}
	if = {{ limit = {{ has_country_flag = mdr_dsi_cyber }} multiply_temp_variable = {{ mdr_t_g = 0.67 }} add_to_temp_variable = {{ mdr_t_r = 17 }} }}
	if = {{ limit = {{ has_country_flag = mdr_dsi_net }} multiply_temp_variable = {{ mdr_t_g = 0.73 }} add_to_temp_variable = {{ mdr_t_r = 7 }} }}
	if = {{ limit = {{ check_variable = {{ mdr_t_agency = 1 }} }} add_to_temp_variable = {{ mdr_t_r = -11 }} }}
	clamp_temp_variable = {{ var = mdr_t_r min = 5 max = 93 }}
}}

# Helper scope (mdr_dsi_to set). Fills what the two windows of a player show.
mdr_dsi_preview = {{
	if = {{ limit = {{ check_variable = {{ mdr_dsi_to > 0 }} }}
		set_temp_variable = {{ mdr_t_arp = ruling_party }}
		set_temp_variable = {{ mdr_t_agency = 0 }}
		if = {{ limit = {{ has_intelligence_agency = yes }} set_temp_variable = {{ mdr_t_agency = 1 }} }}
		var:mdr_dsi_to = {{
			save_event_target_as = mdr_dsi_t
			mdr_dsi_rank = yes
			set_variable = {{ PREV.mdr_dsi_pa = mdr_dsi_ia }}
			set_variable = {{ PREV.mdr_dsi_pb = mdr_dsi_ib }}
			set_variable = {{ PREV.mdr_dsi_pc = mdr_dsi_ic }}
			{preview}
		}}
	}}
}}

# Target scope: add temp mdr_t_q (may be negative) to party temp mdr_t_x.
mdr_dsi_apply = {{
	set_temp_variable = {{ party_index = mdr_t_x }}
	set_temp_variable = {{ party_popularity_increase = mdr_t_q }}
	set_temp_variable = {{ temp_outlook_increase = mdr_t_q }}
	change_relative_party_popularity = yes
}}

# Helper scope: mdr_dsi_to, mdr_dsi_party and mdr_dsi_m set. A player pays here.
mdr_dsi_launch = {{
	if = {{ limit = {{ check_variable = {{ mdr_dsi_to > 0 }} var:mdr_dsi_to = {{ has_country_flag = mdr_dsi_open NOT = {{ has_country_flag = mdr_dsi_hit }} }} }}
		if = {{ limit = {{ is_ai = no }}
			{pay}
		}}
		else = {{ add_political_power = -23 }}
		set_temp_variable = {{ mdr_t_m = mdr_dsi_m }}
		set_temp_variable = {{ mdr_t_who = THIS.id }}
		set_temp_variable = {{ mdr_t_x = mdr_dsi_party }}
		set_temp_variable = {{ mdr_t_agency = 0 }}
		if = {{ limit = {{ has_intelligence_agency = yes }} set_temp_variable = {{ mdr_t_agency = 1 }} }}
		set_temp_variable = {{ mdr_t_human = 0 }}
		if = {{ limit = {{ OR = {{ is_ai = no has_global_flag = mdr_dsi_test }} }} set_temp_variable = {{ mdr_t_human = 1 }} }}
		var:mdr_dsi_to = {{
			set_country_flag = mdr_dsi_hit
			set_variable = {{ mdr_dsi_from = mdr_t_who }}
			set_variable = {{ mdr_dsi_helped = mdr_t_x }}
			mdr_dsi_numbers = yes
			set_variable = {{ mdr_dsi_risk = mdr_t_r }}
			set_variable = {{ mdr_dsi_gain = 0 }}
			# Only when a player is on one side does a poll move: between two AI countries history stays as it was.
			if = {{ limit = {{ check_variable = {{ mdr_t_human = 1 }} }} set_country_flag = mdr_dsi_player }}
			if = {{ limit = {{ OR = {{ is_ai = no check_variable = {{ mdr_t_human = 1 }} }} }}
				set_country_flag = mdr_dsi_real
				set_variable = {{ mdr_dsi_gain = mdr_t_g }}
				set_temp_variable = {{ mdr_t_q = mdr_t_g }}
				mdr_dsi_apply = yes
				log = "[GetDateText]: [This.GetName]: MDR DSI campaign, party [?mdr_dsi_helped] +[?mdr_dsi_gain] risk [?mdr_dsi_risk]"
			}}
			if = {{ limit = {{ is_ai = no }} save_event_target_as = mdr_dsi_t country_event = {{ id = mdr_dsi.5 days = 1 }} }}
			country_event = {{ id = mdr_dsi.12 days = 14 }}
		}}
	}}
}}

# Target scope, 14 days after the operation: whether it comes out, and what it costs.
mdr_dsi_resolve = {{
	if = {{ limit = {{ has_country_flag = mdr_dsi_hit NOT = {{ has_country_flag = mdr_dsi_resolved }} check_variable = {{ mdr_dsi_from > 0 }} }}
		set_country_flag = mdr_dsi_resolved
		save_event_target_as = mdr_dsi_t
		var:mdr_dsi_from = {{ save_event_target_as = mdr_dsi_a }}
		set_temp_variable_to_random = mdr_t_roll
		multiply_temp_variable = {{ mdr_t_roll = 100 }}
		# The known cases all came out.
		if = {{ limit = {{ OR = {{ check_variable = {{ mdr_t_roll < mdr_dsi_risk }} check_variable = {{ mdr_dsi_case = 1 }} }} }}
			set_country_flag = mdr_dsi_found
			log = "[GetDateText]: [This.GetName]: MDR DSI caught"
			if = {{ limit = {{ has_country_flag = mdr_dsi_real }} mdr_dsi_backfire = yes }}
			if = {{ limit = {{ OR = {{ has_country_flag = mdr_dsi_real is_ai = no }} }} country_event = {{ id = mdr_dsi.4 days = 1 }} }}
			else = {{ add_opinion_modifier = {{ target = event_target:mdr_dsi_a modifier = mdr_dsi_protest }} }}
			mdr_dsi_tell = yes
		}}
		if = {{ limit = {{ event_target:mdr_dsi_a = {{ is_ai = no }} }} event_target:mdr_dsi_a = {{ country_event = {{ id = mdr_dsi.3 days = 1 }} }} }}
	}}
}}

# Target scope: the helped party loses one and a half times what it got.
mdr_dsi_backfire = {{
	set_temp_variable = {{ mdr_t_x = mdr_dsi_helped }}
	set_temp_variable = {{ mdr_t_q = {{ value = mdr_dsi_gain multiply = -1.5 }} }}
	set_temp_variable = {{ mdr_t_low = {{ value = party_pop_array^mdr_t_x multiply = -0.6 }} }}
	if = {{ limit = {{ check_variable = {{ mdr_t_q < mdr_t_low }} }} set_temp_variable = {{ mdr_t_q = mdr_t_low }} }}
	if = {{ limit = {{ check_variable = {{ mdr_t_q < 0 }} }} mdr_dsi_apply = yes }}
}}

# Target scope: news for the players who care (neighbours, allies, rivals). Rule "world news".
mdr_dsi_tell = {{
	if = {{ limit = {{ mdr_wn_on = yes }}
		every_country = {{
			limit = {{ is_ai = no NOT = {{ tag = PREV }} NOT = {{ tag = event_target:mdr_dsi_a }} mdr_dsi_matters = yes }}
			country_event = {{ id = mdr_dsi.7 days = 2 }}
		}}
	}}
}}

# Target scope, day 3: warn the players who care, and an AI may meddle with a player's election.
mdr_dsi_day3 = {{
	if = {{ limit = {{ OR = {{ has_country_flag = elections_in_progress AND = {{ is_ai = no NOT = {{ has_country_flag = generic_election_killswitch }} }} }} }}
		save_event_target_as = mdr_dsi_t
		set_temp_variable = {{ mdr_t_arp = ruling_party }}
		mdr_dsi_rank = yes
		if = {{ limit = {{ NOT = {{ has_country_flag = mdr_dsi_hit }} }}
			every_country = {{
				limit = {{ is_ai = no NOT = {{ tag = PREV }} mdr_dsi_matters = yes }}
				country_event = mdr_dsi.6
			}}
		}}
		if = {{ limit = {{ is_ai = no }} mdr_dsi_ai_try = yes }}
	}}
}}

# Target scope, day 9: an AI may meddle with an AI election.
mdr_dsi_day9 = {{
	if = {{ limit = {{ is_ai = yes has_country_flag = elections_in_progress }} mdr_dsi_ai_try = yes }}
}}

# Target scope. Historical rule: only the known cases. Dynamic: a capable power with a reason, now and then.
mdr_dsi_ai_try = {{
	if = {{ limit = {{ NOT = {{ has_country_flag = mdr_dsi_hit }} NOT = {{ has_idea = mdr_media_total_control }} has_elections = yes }}
		if = {{ limit = {{ {HIST} }} mdr_dsi_case_try = yes }}
		else_if = {{ limit = {{ OR = {{ is_ai = no check_variable = {{ gdp_total > 93 }} }} }}
			set_temp_variable = {{ mdr_t_done = 0 }}
			{chr(10).join(candidates)}
		}}
	}}
}}

mdr_dsi_case_try = {{
	{chr(10).join(cases)}
}}

# Helper scope (AI), PREV = the target. It backs the strongest opposition, or a smaller one if only that one shares its outlook.
mdr_dsi_ai_operate = {{
	set_temp_variable = {{ mdr_t_arp = ruling_party }}
	set_variable = {{ mdr_dsi_to = PREV.id }}
	PREV = {{ mdr_dsi_rank = yes }}
	set_variable = {{ mdr_dsi_party = PREV.mdr_dsi_ib }}
	set_temp_variable = {{ outlook_party_index = mdr_t_arp }}
	set_outlook_from_party_index = yes
	set_temp_variable = {{ mdr_t_aout = outlook_id }}
	set_temp_variable = {{ outlook_party_index = PREV.mdr_dsi_ib }}
	set_outlook_from_party_index = yes
	if = {{ limit = {{ PREV = {{ check_variable = {{ mdr_dsi_match = 1 }} }} NOT = {{ check_variable = {{ outlook_id = mdr_t_aout }} }} }}
		set_variable = {{ mdr_dsi_party = PREV.mdr_dsi_ic }}
	}}
	random_list = {{
		27 = {{ set_variable = {{ mdr_dsi_m = 1 }} }}
		47 = {{ set_variable = {{ mdr_dsi_m = 2 }} }}
		26 = {{ set_variable = {{ mdr_dsi_m = 3 }} }}
	}}
	mdr_dsi_launch = yes
}}

# Country scope, before history puts the real winner back (mdr_ai.txt, mdr_gov_gen.txt). Temp mdr_dsi_skip = 1: a player operated
# and the helped party is ahead, so the vote is counted as it stands.
mdr_dsi_history_check = {{
	set_temp_variable = {{ mdr_dsi_skip = 0 }}
	if = {{ limit = {{ has_country_flag = mdr_dsi_player }}
		find_highest_in_array = {{ array = party_pop_array value = mdr_t_top index = mdr_t_topx }}
		if = {{ limit = {{ check_variable = {{ mdr_t_topx = mdr_dsi_helped }} }}
			set_temp_variable = {{ mdr_dsi_skip = 1 }}
			log = "[GetDateText]: [This.GetName]: MDR DSI the helped party leads: the vote is counted as it stands"
		}}
	}}
}}

# Target scope (ROOT), from the defence window: take back part of the push (temp mdr_t_part).
mdr_dsi_undo = {{
	if = {{ limit = {{ has_country_flag = mdr_dsi_real check_variable = {{ mdr_dsi_gain > 0 }} }}
		set_temp_variable = {{ mdr_t_x = mdr_dsi_helped }}
		set_temp_variable = {{ mdr_t_q = {{ value = mdr_dsi_gain multiply = mdr_t_part multiply = -1 }} }}
		add_to_variable = {{ mdr_dsi_gain = mdr_t_q }}
		mdr_dsi_apply = yes
	}}
}}

# From the right-click menu. Scope: the target. ROOT: the player.
mdr_dsi_open_menu = {{
	ROOT = {{
		set_variable = {{ mdr_dsi_to = PREV.id }}
		country_event = {{ id = mdr_dsi.1 }}
	}}
}}
""")

# ---------------------------------------------------------------- right-click action
m.write("common/scripted_diplomatic_actions/mdr_ult_election_action.txt", """
scripted_diplomatic_actions = {
	# ROOT is the player, THIS the target. Named to sit next to the ultimatum button. The AI meddles from mdr_dsi_ai_try.
	mdr_intervene_election = {
		allowed = { always = yes }
		visible = { NOT = { tag = ROOT } ROOT = { is_ai = no } }
		selectable = {
			custom_trigger_tooltip = { tooltip = mdr_dsi_campaign_tt has_country_flag = elections_in_progress }
			custom_trigger_tooltip = { tooltip = mdr_dsi_time_tt has_country_flag = mdr_dsi_open }
			custom_trigger_tooltip = { tooltip = mdr_dsi_once_tt NOT = { has_country_flag = mdr_dsi_hit } }
			custom_trigger_tooltip = { tooltip = mdr_dsi_pp_tt ROOT = { has_political_power > 40 } }
		}
		requires_acceptance = no
		show_acceptance_on_action_button = no
		cost = 0
		icon = 22
		complete_effect = {
			log = "[GetDateText]: [Root.GetName]: diplomatic action complete_effect mdr_intervene_election"
			mdr_dsi_open_menu = yes
		}
		send_description = MDR_INTERVENE_ELECTION_ACTION_DESC
		receive_description = MDR_INTERVENE_ELECTION_ACTION_DESC
		ai_desire = { base = -1 }
	}
}
""")
desc_es = ("Ayudar a un partido en la elección de este país con prensa propia, granjas de cuentas o documentos filtrados. Solo en campaña y una vez "
           "por elección. Empuja unos pocos puntos como mucho: decide una carrera pareja, nunca una con mucha diferencia. Si nos descubren, lo pagamos.")
desc_en = ("Help a party in this country's election with our own media, account farms or leaked documents. Only during a campaign and once per "
           "election. It pushes a few points at most: it decides a close race, never a lopsided one. If we are caught, we pay for it.")
m.loc("MDR_INTERVENE_ELECTION_TITLE", "Intervenir en la elección", "Meddle in the election")
m.loc("MDR_INTERVENE_ELECTION_ACTION_DESC", desc_es, desc_en)
m.loc("MDR_INTERVENE_ELECTION_DESC", desc_es, desc_en)
m.loc("mdr_dsi_campaign_tt", "El país está en campaña electoral (nos avisan cuando empieza la de un país que importa)", "The country is in an election campaign (we are told when one that matters starts)")
m.loc("mdr_dsi_time_tt", "La campaña empezó hace diez días como mucho: después ya no hay tiempo", "The campaign started ten days ago at most: after that there is no time")
m.loc("mdr_dsi_once_tt", "Nadie operó todavía en esta elección", "Nobody has operated in this election yet")
m.loc("mdr_dsi_pp_tt", "Tenemos más de 40 de poder político", "We have more than 40 political power")

# ---------------------------------------------------------------- events
T = "event_target:mdr_dsi_t"
pick = lambda slot: f"hidden_effect = {{ if = {{ limit = {{ check_variable = {{ mdr_dsi_to > 0 }} }} set_variable = {{ mdr_dsi_party = mdr_dsi_p{slot} }} country_event = {{ id = mdr_dsi.2 }} }} }}"

# 1: which party
m.ev(1, ("Intervenir en [mdr_dsi_t.GetNameDef]: ¿a quién ayudamos?", "Meddling in [mdr_dsi_t.GetNameDef]: whom do we help?"),
     ("Las encuestas de hoy:\n§Y[mdr_dsi_t.MdrDsiPartyA]§! (gobierna): [?mdr_dsi_t.mdr_dsi_sa|%0]\n[mdr_dsi_t.MdrDsiPartyB]: [?mdr_dsi_t.mdr_dsi_sb|%0]\n[mdr_dsi_t.MdrDsiPartyC]: [?mdr_dsi_t.mdr_dsi_sc|%0]\n\nNuestro empujón es de unos pocos puntos. Si el partido elegido queda primero, se cuentan los votos tal como están; si sigue detrás, gana quien iba a ganar.",
      "Today's polls:\n§Y[mdr_dsi_t.MdrDsiPartyA]§! (in office): [?mdr_dsi_t.mdr_dsi_sa|%0]\n[mdr_dsi_t.MdrDsiPartyB]: [?mdr_dsi_t.mdr_dsi_sb|%0]\n[mdr_dsi_t.MdrDsiPartyC]: [?mdr_dsi_t.mdr_dsi_sc|%0]\n\nOur push is worth a few points. If the party we pick comes first, the votes are counted as they stand; if it is still behind, whoever was going to win wins."),
     [O(("Mejor no meterse", "Better stay out")),
      O(("Al gobierno: [mdr_dsi_t.MdrDsiPartyA]", "The government: [mdr_dsi_t.MdrDsiPartyA]"), pick("a")),
      O(("A la oposición: [mdr_dsi_t.MdrDsiPartyB]", "The opposition: [mdr_dsi_t.MdrDsiPartyB]"), pick("b")),
      O(("A [mdr_dsi_t.MdrDsiPartyC]", "[mdr_dsi_t.MdrDsiPartyC]"), pick("c"))],
     PIC_DAY, imm="hidden_effect = { mdr_dsi_preview = yes }")

# 2: which method
opts = [O(("No hacer nada", "Do nothing"))]
for n, _g, _r, pp, share, es, en in METHODS:
    cost = f"{share * 100:.3f}"
    tt_es = (f"Cuesta §Y{pp}§! de poder político y §Y{cost.replace('.', ',')}%§! del PIB.\nPuntos que le sumamos, como mucho: §G[?mdr_dsi_g{n}|%1]§!\nRiesgo de que nos descubran: §R[?mdr_dsi_r{n}|0]%§!")
    tt_en = f"Costs §Y{pp}§! political power and §Y{share * 100:.3f}%§! of GDP.\nPoints we add, at most: §G[?mdr_dsi_g{n}|%1]§!\nRisk of being caught: §R[?mdr_dsi_r{n}|0]%§!"
    opts.append(O((es, en), f"hidden_effect = {{ set_variable = {{ mdr_dsi_m = {n} }} mdr_dsi_launch = yes }}",
                  trig=f"has_political_power > {pp - 1}", tt=(tt_es, tt_en)))
m.ev(2, ("¿Cómo lo hacemos?", "How do we do it?"),
     ("Vamos a ayudar a [mdr_dsi_t.GetNameDef] a votar por quien nos conviene. Cuanto más fuerte el método, más fácil es que se sepa. La prensa libre de allá, la ciberdefensa y las leyes sobre redes achican el efecto y suben el riesgo; con los medios controlados casi no entra nada.",
      "We are going to help [mdr_dsi_t.GetNameDef] vote the way that suits us. The stronger the method, the easier it is to find out. A free press, cyber defence and rules on social networks shrink the effect and raise the risk; with controlled media almost nothing gets in."),
     opts, PIC_PRESS, imm="hidden_effect = { mdr_dsi_preview = yes }")

# 3: report to the helper
m.ev(3, ("Resultado en [mdr_dsi_t.GetNameDef]", "Result in [mdr_dsi_t.GetNameDef]"),
     ("Ya se contaron los votos. [mdr_dsi_t.MdrDsiOutcome]\n\n[mdr_dsi_t.MdrDsiSecret]", "The votes have been counted. [mdr_dsi_t.MdrDsiOutcome]\n\n[mdr_dsi_t.MdrDsiSecret]"),
     [O(("Entendido", "Understood"))], PIC_RALLY)

# 4: the target answers
A = "event_target:mdr_dsi_a"
have = f"has_variable = mdr_dsi_from"
both = lambda mod: f"add_opinion_modifier = {{ target = {A} modifier = {mod} }} reverse_add_opinion_modifier = {{ target = {A} modifier = {mod} }}"
m.ev(4, ("[mdr_dsi_a.GetNameDefCap] metió la mano en nuestra elección", "[mdr_dsi_a.GetNameDefCap] meddled in our election"),
     ("Los investigadores siguieron las cuentas, los pagos y los archivos hasta [mdr_dsi_a.GetNameDef]. La campaña que ayudaron pierde apoyo. Falta decidir qué hacemos con ellos.",
      "Investigators followed the accounts, the payments and the files back to [mdr_dsi_a.GetNameDef]. The campaign they helped is losing support. It remains to decide what to do about them."),
     [O(("Protesta formal", "A formal protest"), f"if = {{ limit = {{ {have} }} {both('mdr_dsi_protest')} }}", ai="base = 50"),
      O(("Expulsar diplomáticos", "Expel diplomats"), f"if = {{ limit = {{ {have} }} {both('mdr_dsi_expelled')} {A} = {{ add_political_power = -37 }} }}",
        ai=f"base = 37 modifier = {{ factor = 2 has_opinion = {{ target = {A} value < -19 }} }} modifier = {{ factor = 0.3 is_in_faction_with = {A} }}",
        tt=("Cae la relación y ellos pierden §Y37§! de poder político.", "Relations fall and they lose §Y37§! political power.")),
      O(("Sancionarlos", "Sanction them"), f"if = {{ limit = {{ {have} }} {both('mdr_dsi_sanctioned')} {A} = {{ add_timed_idea = {{ idea = mdr_dsi_sanctions days = 365 }} }} every_country = {{ limit = {{ is_in_faction_with = PREV NOT = {{ tag = {A} }} }} add_opinion_modifier = {{ target = {A} modifier = mdr_dsi_allies }} }} }}",
        trig=f"OR = {{ is_in_faction = yes check_variable = {{ gdp_total > 370 }} }} NOT = {{ is_in_faction_with = {A} }}",
        ai="base = 23 modifier = { factor = 2 has_idea = mdr_media_free }",
        tt=("Un año de sanciones para ellos y nuestros aliados toman nota.", "A year of sanctions for them, and our allies take note."))],
     PIC_PRESS)

# 5: a player defends
undo = lambda part: f"set_temp_variable = {{ mdr_t_part = {part} }} mdr_dsi_undo = yes"
m.ev(5, ("Alguien está metiendo mano en la campaña", "Someone is meddling in the campaign"),
     ("Aparecieron cuentas falsas, portales nuevos y documentos sacados de contexto, todos a favor de §Y[mdr_dsi_t.MdrDsiHelped]§!. Todavía no sabemos quién paga.",
      "Fake accounts, new outlets and documents out of context have appeared, all in favour of §Y[mdr_dsi_t.MdrDsiHelped]§!. We do not know yet who is paying."),
     [O(("Dejarlo pasar", "Let it pass")),
      O(("Desmentir en público", "Set the record straight"), f"set_temp_variable = {{ treasury_change = {{ value = gdp_total multiply = -0.00019 }} }} modify_treasury_effect = yes {undo(0.4)}",
        tt=("Cuesta §Y0,019%§! del PIB y borra cerca de §G40%§! del efecto.", "Costs §Y0.019%§! of GDP and undoes about §G40%§! of the effect.")),
      O(("Obligar a las plataformas a borrarlo", "Force the platforms to take it down"),
        f"add_political_power = -47 if = {{ limit = {{ OR = {{ has_idea = mdr_media_free has_idea = mdr_media_regulated }} }} add_stability = -0.027 }} {undo(0.65)}",
        trig="has_political_power > 46",
        tt=("Borra cerca de §G65%§! del efecto. Con medios libres, además, cuesta estabilidad.", "Undoes about §G65%§! of the effect. With free media it also costs stability.")),
      O(("Buscar quién está detrás", "Find out who is behind it"), "add_political_power = -31 hidden_effect = { add_to_variable = { mdr_dsi_risk = 27 } }",
        trig="has_political_power > 30", tt=("Sube §G27§! puntos la probabilidad de descubrirlos.", "Raises the chance of catching them by §G27§! points."))],
     PIC_DAY, trigger="has_country_flag = mdr_dsi_hit")

# 6: campaign warning
m.ev(6, ("Campaña electoral en [mdr_dsi_t.GetNameDef]", "Election campaign in [mdr_dsi_t.GetNameDef]"),
     ("Se vota en dos semanas. §Y[mdr_dsi_t.MdrDsiPartyA]§! (gobierna) tiene [?mdr_dsi_t.mdr_dsi_sa|%0]; la oposición más fuerte, [mdr_dsi_t.MdrDsiPartyB], [?mdr_dsi_t.mdr_dsi_sb|%0].\n\nEl botón §YIntervenir en la elección§! (clic derecho en el país) sirve durante los primeros diez días.",
      "They vote in two weeks. §Y[mdr_dsi_t.MdrDsiPartyA]§! (in office) polls [?mdr_dsi_t.mdr_dsi_sa|%0]; the strongest opposition, [mdr_dsi_t.MdrDsiPartyB], [?mdr_dsi_t.mdr_dsi_sb|%0].\n\nThe §YMeddle in the election§! button (right-click the country) works for the first ten days."),
     [O(("Tomar nota", "Take note")),
      O(("Ver qué podemos hacer", "See what we can do"), f"hidden_effect = {{ {T} = {{ if = {{ limit = {{ NOT = {{ has_country_flag = mdr_dsi_hit }} }} mdr_dsi_open_menu = yes }} }} }}",
        trig=f"has_political_power > 40 {T} = {{ has_country_flag = mdr_dsi_open NOT = {{ has_country_flag = mdr_dsi_hit }} }}")],
     PIC_RALLY)

# 7: news for third parties
m.ev(7, ("Escándalo electoral en [mdr_dsi_t.GetNameDef]", "Election scandal in [mdr_dsi_t.GetNameDef]"),
     ("Se supo que [mdr_dsi_a.GetNameDef] pagó una campaña de desinformación durante la elección de [mdr_dsi_t.GetNameDef].",
      "It has come out that [mdr_dsi_a.GetNameDef] paid for a disinformation campaign during the election in [mdr_dsi_t.GetNameDef]."),
     [O(("Tomamos nota", "Noted"))], PIC_PRESS)

m.ev(10, hidden=True, imm="mdr_dsi_day3 = yes", comment="Three days into a campaign.")
m.ev(11, hidden=True, imm="mdr_dsi_day9 = yes", comment="Nine days into a campaign.")
m.ev(12, hidden=True, imm="mdr_dsi_resolve = yes", comment="Two weeks after an operation.")
m.write_events("mdr_dsi_events")

# ---------------------------------------------------------------- protections
m.idea("mdr_dsi_cyber_idea", "internet_icon", {"drift_defence_factor": 0.07}, "Ciberdefensa electoral", "Election Cyber Defence",
       "Padrones, partidos y conteo vigilados. Las campañas de desinformación rinden un tercio menos y es más fácil descubrirlas.",
       "Rolls, parties and counting are watched. Disinformation campaigns yield a third less and are easier to trace.")
m.idea("mdr_dsi_net_idea", "internet_icon", {"foreign_subversive_activites": -0.13}, "Redes sociales reguladas", "Regulated Social Networks",
       "Avisos firmados y cuentas verificadas. Las campañas de desinformación rinden un cuarto menos.",
       "Signed adverts and verified accounts. Disinformation campaigns yield a quarter less.")
m.idea("mdr_dsi_sanctions", "economic_road_idea", {"resource_export_multiplier_modifier": -0.07, "political_power_factor": -0.07},
       "Sanciones por injerencia electoral", "Election Meddling Sanctions", "Nos atraparon metiendo mano en una elección ajena.", "We were caught meddling in someone else's election.")
m.write_ideas("mdr_dsi_ideas")

m.write("common/opinion_modifiers/mdr_dsi_opinion_modifiers.txt", """
opinion_modifiers = {
	mdr_dsi_protest = { value = -19 decay = 1 }
	mdr_dsi_expelled = { value = -47 decay = 1 }
	mdr_dsi_sanctioned = { value = -57 decay = 1 }
	mdr_dsi_allies = { value = -11 decay = 1 }
}
""")
for k, es, en in (("mdr_dsi_protest", "Injerencia en una elección", "Meddling in an election"), ("mdr_dsi_expelled", "Diplomáticos expulsados", "Expelled diplomats"),
                  ("mdr_dsi_sanctioned", "Sanciones por injerencia", "Meddling sanctions"), ("mdr_dsi_allies", "Metió mano en la elección de un aliado", "Meddled in an ally's election")):
    m.loc(k, es, en)

m.write("common/decisions/categories/mdr_dsi_categories.txt", """
mdr_dsi_category = {
	icon = GFX_decision_category_generic_political_actions
	priority = 93
	visible = { has_elections = yes }
}
""")
m.loc("mdr_dsi_category", "Seguridad electoral", "Election Security")
m.loc("mdr_dsi_category_desc", "Protecciones permanentes contra las campañas de desinformación extranjeras. La ley de medios también pesa: con prensa libre cuesta más engañar y con medios controlados casi no entra nada.",
      "Permanent protections against foreign disinformation campaigns. The media law matters too: a free press is harder to fool and controlled media let almost nothing in.")


def decision(key, pp, share, flag, extra, es, en, des, den):
    m.loc(key, es, en)
    m.loc(key + "_desc", des, den)
    m.loc(key + "_tt", f"Cuesta además §Y{share * 100:.3f}".replace(".", ",") + "%§! del PIB.", f"Also costs §Y{share * 100:.3f}%§! of GDP.")
    return f"""{key} = {{
		icon = GFX_decision_generic_intelligence_operation
		cost = {pp}
		fire_only_once = yes
		visible = {{ NOT = {{ has_country_flag = {flag} }} }}
		complete_effect = {{
			log = "[GetDateText]: [Root.GetName]: Decision {key}"
			custom_effect_tooltip = {key}_tt
			set_temp_variable = {{ treasury_change = {{ value = gdp_total multiply = -{share} }} }}
			modify_treasury_effect = yes
			set_country_flag = {flag}
			add_ideas = {flag}_idea
			{extra}
		}}
		ai_will_do = {{
			base = 3
			modifier = {{ factor = 9 has_country_flag = mdr_dsi_hit }}
			modifier = {{ factor = 5 {HIST} date > 2017.1.1 has_government = democratic }}
			modifier = {{ factor = 0.2 check_variable = {{ gdp_total < 93 }} }}
			modifier = {{ factor = 0 check_variable = {{ interest_rate > 11 }} }}
		}}
	}}"""


m.write("common/decisions/mdr_dsi_decisions.txt", "mdr_dsi_category = { "
        + decision("mdr_dsi_d_cyber", 61, 0.00037, "mdr_dsi_cyber", "", "Ciberdefensa electoral", "Election cyber defence",
                   "Un equipo que protege padrones, partidos y conteo, y sigue el rastro de las cuentas falsas.", "A team that guards rolls, parties and counting, and tracks fake accounts.")
        + " " + decision("mdr_dsi_d_net", 43, 0.00011, "mdr_dsi_net", "if = { limit = { has_idea = mdr_media_free } add_stability = -0.017 }",
                         "Regular las redes sociales", "Regulate social networks",
                         "Publicidad política con firma y plazos para borrar cuentas falsas. Donde la prensa es libre, hay quien lo llama censura.",
                         "Signed political adverts and deadlines to remove fake accounts. Where the press is free, some call it censorship.")
        + " }")

# ---------------------------------------------------------------- on_actions
m.write("common/on_actions/mdr_dsi_on_actions.txt", """
on_actions = {
	on_new_term_election = {
		effect = { mdr_dsi_campaign = yes }
	}
}
""")

# ---------------------------------------------------------------- diagnostics (2000 start, days 60 and 76)


def check(cond, what):
    return f'if = {{ limit = {{ {cond} }} log = "MDR DIAG OK Desinformacion: {what}" }} else = {{ log = "MDR DIAG FALLA Desinformacion: {what}" }}'


m.write("common/on_actions/mdr_diag_dsi_on_actions.txt", f"""
on_actions = {{
	on_daily_USA = {{
		effect = {{
			if = {{ limit = {{ mdr_diag_on = yes NOT = {{ mdr_start_2020 = yes }} check_variable = {{ global.mdr_diag_days = 60 }} }}
				log = "MDR DIAG PRUEBA Desinformacion: USA opera en CHL como si fuera un jugador y en PRU como IA"
				if = {{ limit = {{ country_exists = CHL country_exists = PRU CHL = {{ is_ai = yes }} PRU = {{ is_ai = yes }} }}
					CHL = {{ mdr_dsi_campaign = yes set_temp_variable = {{ mdr_t_arp = 1 }} mdr_dsi_rank = yes
						set_variable = {{ mdr_dsi_d0 = mdr_dsi_sb }}
						# The protections shrink the push and raise the risk.
						set_temp_variable = {{ mdr_t_m = 2 }} set_temp_variable = {{ mdr_t_agency = 0 }} mdr_dsi_numbers = yes
						set_temp_variable = {{ mdr_t_g0 = mdr_t_g }} set_temp_variable = {{ mdr_t_r0 = mdr_t_r }}
						{check("check_variable = { mdr_t_g > 0 } check_variable = { mdr_t_g < 0.06 } check_variable = { mdr_t_r > 4 } check_variable = { mdr_t_r < 94 }", "empujon y riesgo en rango")}
						set_country_flag = mdr_dsi_cyber set_country_flag = mdr_dsi_net mdr_dsi_numbers = yes
						{check("check_variable = { mdr_t_g < mdr_t_g0 } check_variable = { mdr_t_r > mdr_t_r0 }", "las protecciones achican el empujon y suben el riesgo")}
						clr_country_flag = mdr_dsi_cyber clr_country_flag = mdr_dsi_net
					}}
					set_global_flag = mdr_dsi_test
					set_variable = {{ mdr_dsi_to = CHL.id }} set_variable = {{ mdr_dsi_party = CHL.mdr_dsi_ib }} set_variable = {{ mdr_dsi_m = 3 }}
					mdr_dsi_launch = yes
					clr_global_flag = mdr_dsi_test
					CHL = {{
						set_temp_variable = {{ mdr_t_x = mdr_dsi_helped }}
						set_temp_variable = {{ mdr_t_up = {{ value = party_pop_array^mdr_t_x subtract = mdr_dsi_d0 }} }}
						log = "MDR DIAG INFO Desinformacion: CHL partido [?mdr_dsi_helped] de [?mdr_dsi_d0] subio [?mdr_t_up]"
						{check("has_country_flag = mdr_dsi_player check_variable = { mdr_t_up > 0.002 } check_variable = { mdr_t_up < 0.07 }", "la encuesta del partido ayudado sube unos puntos")}
						# History steps aside only when the helped party leads.
						set_temp_variable = {{ mdr_t_keep = party_pop_array^mdr_t_x }}
						set_variable = {{ party_pop_array^mdr_t_x = 0.97 }}
						mdr_dsi_history_check = yes
						{check("check_variable = { mdr_dsi_skip = 1 }", "si el ayudado va primero, la historia no lo pisa")}
						set_variable = {{ party_pop_array^mdr_t_x = 0.001 }}
						mdr_dsi_history_check = yes
						{check("check_variable = { mdr_dsi_skip = 0 }", "con mucha diferencia la historia sigue")}
						set_variable = {{ party_pop_array^mdr_t_x = mdr_t_keep }}
						set_variable = {{ mdr_dsi_case = 1 }}
					}}
					PRU = {{ mdr_dsi_campaign = yes set_temp_variable = {{ mdr_t_arp = 1 }} mdr_dsi_rank = yes set_variable = {{ mdr_dsi_d0 = mdr_dsi_sb }} }}
					set_variable = {{ mdr_dsi_to = PRU.id }} set_variable = {{ mdr_dsi_party = PRU.mdr_dsi_ib }} set_variable = {{ mdr_dsi_m = 3 }}
					if = {{ limit = {{ is_ai = yes }}
						mdr_dsi_launch = yes
						PRU = {{
							set_temp_variable = {{ mdr_t_x = mdr_dsi_helped }}
							{check("NOT = { has_country_flag = mdr_dsi_player } check_variable = { party_pop_array^mdr_t_x = mdr_dsi_d0 }", "entre dos IA las encuestas no se mueven")}
						}}
					}}
				}}
				else = {{ log = "MDR DIAG AVISO Desinformacion: CHL o PRU no estan libres" }}
			}}
			if = {{ limit = {{ mdr_diag_on = yes NOT = {{ mdr_start_2020 = yes }} check_variable = {{ global.mdr_diag_days = 76 }} }}
				if = {{ limit = {{ country_exists = CHL CHL = {{ has_country_flag = mdr_dsi_hit }} }}
					CHL = {{ {check("has_country_flag = mdr_dsi_resolved has_country_flag = mdr_dsi_found", "la operacion se resolvio y se descubrio")} }}
				}}
				log = "MDR DIAG DESINFORMACION FIN [GetDateText]"
			}}
		}}
	}}
}}
""")

m.write_loc("mdr_dsi")
m.check_sprites(("GFX_decision_category_generic_political_actions", "GFX_decision_generic_intelligence_operation"))
print("mdr_dsi:", len(m.events), "events,", len(m.es), "texts")
