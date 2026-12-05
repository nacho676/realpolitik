"""Captured generals of "MD_Realismo (solo para nacho)" (called by hacer_version_nacho.py).

Stage 1 copies the whole system as it is in Realpolitik (it hides the game's own captured generals button, which works badly,
and replaces it with ours: same look, other function). Stage 2 changes it: generals are also taken in the middle of a war (a
weekly chance one at a time while we hold enemy territory, a better chance when a state falls), and the country that loses
one gets a notification (mdr_prisoners.6).
"""
import re

FILES = [
    "common/scripted_effects/mdr_prisoners.txt",
    "common/scripted_effects/mdr_prisoners_slots.txt",
    "common/scripted_effects/mdr_prisoners_faces.txt",
    "events/mdr_prisoner_events.txt",
    "common/scripted_guis/mdr_prisoners_gui.txt",
    "common/scripted_localisation/mdr_prisoners_rank_loc.txt",
    "common/unit_leader/mdr_traits.txt",
    "interface/mdr_prisoners.gui",
    "interface/mdr_prisoner_faces.gfx",
    "interface/countryofficercorpview.gui",
    "localisation/english/mdr_prisoners_l_english.yml",
    "localisation/english/mdr_prisoners_rows_l_english.yml",
    "localisation/spanish/mdr_prisoners_l_spanish.yml",
    "localisation/spanish/mdr_prisoners_rows_l_spanish.yml",
]


def run(h):
    rd, wr, cp, once, SRC = h["rd"], h["wr"], h["cp"], h["once"], h["SRC"]
    for f in FILES:
        cp(f)

    # ------------------------------------------------------------ stage 2: changes
    t = rd(SRC / "common/scripted_effects/mdr_prisoners.txt")

    # The victim is told (a human player only), in the batch capture...
    t = once(t, """		ROOT = { country_event = { id = mdr_prisoners.4 } }
	}
}
""", """		ROOT = { country_event = { id = mdr_prisoners.4 } }
	}
	# The country that loses them is told too.
	if = { limit = { check_variable = { mdr_pow_taken > 0 } is_ai = no } mdr_pow_notify_victim = yes }
}

# Origin scope (the country that lost generals), ROOT the captor. Input: temp mdr_pow_taken.
mdr_pow_notify_victim = {
	set_variable = { global.mdr_pow_news_n = mdr_pow_taken }
	set_variable = { global.mdr_pow_news_by = ROOT.id }
	country_event = { id = mdr_prisoners.6 }
}
""", "victim notice")

    # ...and in a battle.
    t = once(t, """				set_temp_variable = { mdr_pow_origin = THIS.id }
				add_to_variable = { mdr_pow_lost = 1 }
				if = { limit = { has_government = PREV } set_temp_variable = { mdr_pow_opp = 0 } }
""", """				set_temp_variable = { mdr_pow_origin = THIS.id }
				add_to_variable = { mdr_pow_lost = 1 }
				if = { limit = { has_government = PREV } set_temp_variable = { mdr_pow_opp = 0 } }
				# Realpolitik (nacho): both sides are told at once.
				set_variable = { global.mdr_pow_news_n = 1 }
				set_variable = { global.mdr_pow_news_from = THIS.id }
				set_variable = { global.mdr_pow_news_by = PREV.id }
				if = { limit = { is_ai = no } country_event = { id = mdr_prisoners.6 } }
				if = { limit = { PREV = { is_ai = no } } PREV = { country_event = { id = mdr_prisoners.4 } } }
""", "battle notice")

    # A state falls: better chance, smaller states count.
    t = t  # (the chance and the size are in the on_action, see hacer_version_nacho.py)

    # Mid-war capture, one at a time.
    t = once(t, """# Country scope, weekly. A country at peace starts its next war with a clean count.
mdr_pow_weekly = {
""", """# Origin scope, ROOT the captor. One general, as long as the war has not taken more than half the table.
mdr_pow_take_one = {
	mdr_pow_table = yes
	set_temp_variable = { mdr_pow_cap = mdr_pow_table }
	add_to_temp_variable = { mdr_pow_cap = 1 }
	divide_temp_variable = { mdr_pow_cap = 2 }
	round_temp_variable = mdr_pow_cap
	if = { limit = { check_variable = { mdr_pow_lost < mdr_pow_cap } }
		set_temp_variable = { mdr_pow_max = mdr_pow_lost }
		add_to_temp_variable = { mdr_pow_max = 1 }
		mdr_pow_take = yes
	}
}

# Country scope, weekly, at war. While we hold a state of an enemy there is a 13% chance a week of catching one of his generals.
mdr_pow_war_weekly = {
	random_enemy_country = {
		limit = { ROOT = { any_controlled_state = { is_owned_by = PREV.PREV } } }
		random = {
			chance = 13
			mdr_pow_take_one = yes
		}
	}
}

# Country scope, weekly. A country at peace starts its next war with a clean count.
mdr_pow_weekly = {
	if = { limit = { has_war = yes } mdr_pow_war_weekly = yes }
""", "weekly war capture")
    wr("common/scripted_effects/mdr_prisoners.txt", t)

    ev = rd(SRC / "events/mdr_prisoner_events.txt")
    ev += """
# Realpolitik (nacho): enemy forces captured some of our generals. ROOT is the country that lost them (mdr_pow_notify_victim).
country_event = {
	id = mdr_prisoners.6
	title = mdr_prisoners.6.t
	desc = mdr_prisoners.6.d
	picture = GFX_treaty_rejected
	is_triggered_only = yes

	option = {
		name = mdr_prisoners.6.a
		log = "[GetDateText]: [This.GetName]: mdr_prisoners.6.a executed"
		ai_chance = { base = 1 }
	}
}
"""
    wr("events/mdr_prisoner_events.txt", ev)

    for lang, lines in (("spanish", [
            ("mdr_prisoners.6.t", "Nos capturaron generales"),
            ("mdr_prisoners.6.d", "[?global.mdr_pow_news_by.GetName] capturó a [?global.mdr_pow_news_n|0] de nuestros oficiales superiores. Dejan nuestras filas y quedan prisioneros hasta el final de la guerra."),
            ("mdr_prisoners.6.a", "Un golpe duro")]),
            ("english", [
            ("mdr_prisoners.6.t", "Generals Captured"),
            ("mdr_prisoners.6.d", "[?global.mdr_pow_news_by.GetName] captured [?global.mdr_pow_news_n|0] of our senior officers. They leave our ranks and are held prisoner until the war ends."),
            ("mdr_prisoners.6.a", "A heavy blow")])):
        rel = f"localisation/{lang}/mdr_prisoners_l_{lang}.yml"
        s = rd(SRC / rel).rstrip("\n") + "\n" + "".join(' %s: "%s"\n' % kv for kv in lines)
        wr(rel, s, bom=True)
