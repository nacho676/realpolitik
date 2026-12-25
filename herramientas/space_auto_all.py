# Plan "All" for Millennium Dawn's satellite Program Automation (the panel of the Automation Settings and of the
# launch screen). MD's plans are one manifest of four slots per flight, and when the rocket cannot lift it the heaviest
# slots are dropped, so COMSAT and SPYSAT are never ordered on a weak rocket. "All" orders every family with a researched
# generation at the same time (the focus family through the normal orders, the others as extra batches) and flies one
# family per rotation, taking the next in turn that has stock for a full flight. MD already launches on its own every week
# while Program Automation is on; this only adds the plan.
# Writes: common/scripted_effects/00_space_automation_effects.txt (copy of MD's with the plan), common/scripted_localisation/
# mdr_space_auto_all_loc.txt, localisation/*/mdr_space_auto_all_l_*.yml and the two keys of localisation/*/replace/mdr_replace_*.
# Run from the mod folder: python herramientas/space_auto_all.py (after every MD update, see COMPATIBILIDAD.md).
import re

MD = "../Millennium-Dawn-2.0.3/"
SRC = MD + "common/scripted_effects/00_space_automation_effects.txt"
OUT = "common/scripted_effects/00_space_automation_effects.txt"


def sub(text, old, new, count=1):
    assert text.count(old) == count, (text.count(old), old[:60])
    return text.replace(old, new)


def patch(t):
    # 1. Plan 9 picks its family.
    t = sub(t, "\telse = {\n\t\tspace_auto_preset_slots = yes\n\t}\n}\n\nspace_auto_newest_id",
            "\telse_if = {\n\t\tlimit = { check_variable = { var_space_auto_preset = 9 } }\n\t\tmdr_space_auto_all_source = yes\n\t}\n\telse = {\n\t\tspace_auto_preset_slots = yes\n\t}\n}\n\nspace_auto_newest_id")
    # 2. The other families get their own batches too.
    t = sub(t, "\t\t\tspace_auto_start_sat_batch = yes\n\t\t}\n\t\tadd_to_temp_variable = { temp_order = 1 }\n\t}\n}\n\nspace_auto_start_olv_batch",
            "\t\t\tspace_auto_start_sat_batch = yes\n\t\t}\n\t\tadd_to_temp_variable = { temp_order = 1 }\n\t}\n"
            "\tif = {\n\t\tlimit = { check_variable = { var_space_auto_preset = 9 } }\n\t\tmdr_space_auto_all_extra_orders = yes\n\t}\n}\n\nspace_auto_start_olv_batch")
    # 3. After a flight, the next family is up.
    t, n = re.subn(r"^(\s*)(set_country_flag = \{ flag = space_auto_launched_today value = 1 days = 1 \})\n", r"\1\2\n\1mdr_space_auto_all_advance = yes\n", t, flags=re.M)
    assert n == 1, n
    # 3b. 2020 start: satellites have a fixed price (1.5 billion ordered by North Korea, whose GDP is 42), so an AI only commits a share of its GDP.
    t = sub(t, "\tset_variable = { var_space_auto_est_cost = 0 }\n\tset_temp_variable = { temp_e = 0 }\n",
            "\tif = {\n\t\tlimit = { is_ai = yes mdr_start_2020 = yes }\n"
            "\t\tset_temp_variable = { mdr_sat_roof = { value = gdp_total multiply = 0.013 subtract = temp_committed clamp = { min = 0 max = @space_math_max } } }\n"
            "\t\tif = {\n\t\t\tlimit = { check_variable = { var_space_auto_budget > mdr_sat_roof } }\n\t\t\tset_variable = { var_space_auto_budget = mdr_sat_roof }\n\t\t}\n\t}\n\n"
            "\tset_variable = { var_space_auto_est_cost = 0 }\n\tset_temp_variable = { temp_e = 0 }\n")
    # 4. The plan goes between Balanced and Custom in the cycle.
    start = t.index("space_auto_cycle_preset = {")
    cycle = '''space_auto_cycle_preset = {
	if = {
		limit = { check_variable = { var_space_auto_preset = 7 } }
		set_variable = { var_space_auto_preset = 9 }
	}
	else_if = {
		limit = { check_variable = { var_space_auto_preset = 9 } }
		set_variable = { var_space_auto_preset = 8 }
		if = {
			limit = { check_variable = { space_auto_manifest_array^num = 0 } }
			set_variable = { var_space_auto_preset = 0 }
		}
	}
	else_if = {
		limit = { check_variable = { var_space_auto_preset = 8 } }
		set_variable = { var_space_auto_preset = 0 }
	}
	else = {
		add_to_variable = { var_space_auto_preset = 1 }
	}
	space_auto_preview = yes
}

space_auto_cycle_preset_back = {
	if = {
		limit = { check_variable = { var_space_auto_preset = 0 } }
		set_variable = { var_space_auto_preset = 8 }
		if = {
			limit = { check_variable = { space_auto_manifest_array^num = 0 } }
			set_variable = { var_space_auto_preset = 9 }
		}
	}
	else_if = {
		limit = { check_variable = { var_space_auto_preset = 8 } }
		set_variable = { var_space_auto_preset = 9 }
	}
	else_if = {
		limit = { check_variable = { var_space_auto_preset = 9 } }
		set_variable = { var_space_auto_preset = 7 }
	}
	else = {
		subtract_from_variable = { var_space_auto_preset = 1 }
	}
	space_auto_preview = yes
}
'''
    rest = t[start:]
    end = rest.index("space_auto_preview = yes\n}\n", rest.index("space_auto_cycle_preset_back")) + len("space_auto_preview = yes\n}\n")
    t = t[:start] + cycle + rest[end:]
    t = t.rstrip("\n") + "\n\n" + NEW
    return t


NEW = '''# Realpolitik: plan "All" (herramientas/space_auto_all.py). Picks the family to fly: from the pointer on, the first one with a
# researched generation, room in orbit and stock for a full flight; if none has stock, the first with room (so it gets built).
mdr_space_auto_all_source = {
	set_temp_variable = { mdr_all_pick = 99 }
	set_temp_variable = { mdr_all_pass = 0 }
	while_loop_effect = {
		limit = {
			check_variable = { mdr_all_pass < 2 }
			check_variable = { mdr_all_pick = 99 }
		}
		set_temp_variable = { mdr_all_try = 0 }
		set_temp_variable = { mdr_all_f = var_space_auto_all_next }
		while_loop_effect = {
			limit = {
				check_variable = { mdr_all_try < 3 }
				check_variable = { mdr_all_pick = 99 }
			}
			if = {
				limit = {
					check_variable = { space_auto_newest_array^mdr_all_f > 0 }
					check_variable = { space_auto_short_array^mdr_all_f > 0 }
				}
				set_temp_variable = { temp_fam = mdr_all_f }
				space_auto_newest_id = yes
				set_temp_variable = { mdr_all_ready = 1 }
				if = {
					limit = { check_variable = { mdr_all_pass = 0 } }
					set_temp_variable = { mdr_all_need = { value = var_space_auto_flights multiply = 4 } }
					if = {
						limit = { check_variable = { missile_inventory_array^temp_newest_id < mdr_all_need } }
						set_temp_variable = { mdr_all_ready = 0 }
					}
				}
				if = {
					limit = { check_variable = { mdr_all_ready = 1 } }
					set_temp_variable = { mdr_all_pick = mdr_all_f }
				}
			}
			add_to_temp_variable = { mdr_all_f = 1 }
			if = {
				limit = { check_variable = { mdr_all_f > 2 } }
				set_temp_variable = { mdr_all_f = 0 }
			}
			add_to_temp_variable = { mdr_all_try = 1 }
		}
		add_to_temp_variable = { mdr_all_pass = 1 }
	}
	if = {
		limit = { check_variable = { mdr_all_pick < 3 } }
		set_temp_variable = { temp_fam = mdr_all_pick }
		space_auto_push_slot = yes
		space_auto_push_slot = yes
		space_auto_push_slot = yes
		space_auto_push_slot = yes
		set_variable = { var_space_auto_focus = mdr_all_pick }
	}
}

# Extra batches for the families that are not the one flying now: up to four a flight of the rotation, never beyond what is short in orbit.
mdr_space_auto_all_extra_orders = {
	set_temp_variable = { mdr_all_x = 0 }
	while_loop_effect = {
		limit = { check_variable = { mdr_all_x < 3 } }
		if = {
			limit = {
				check_variable = { space_auto_newest_array^mdr_all_x > 0 }
				check_variable = { space_auto_short_array^mdr_all_x > 0 }
				NOT = { check_variable = { var_space_auto_focus = mdr_all_x } }
			}
			set_temp_variable = { temp_fam = mdr_all_x }
			space_auto_newest_id = yes
			set_temp_variable = { temp_pid = temp_newest_id }
			space_auto_classify = yes
			set_temp_variable = { temp_need = { value = var_space_auto_flights multiply = 4 } }
			if = {
				limit = { check_variable = { temp_need > space_auto_short_array^mdr_all_x } }
				set_temp_variable = { temp_need = space_auto_short_array^mdr_all_x }
			}
			subtract_from_temp_variable = { temp_need = missile_inventory_array^temp_pid }
			if = {
				limit = { check_variable = { temp_need > 0 } }
				space_auto_start_sat_batch = yes
			}
		}
		add_to_temp_variable = { mdr_all_x = 1 }
	}
}

# After a launch of plan "All", the next family is up.
mdr_space_auto_all_advance = {
	if = {
		limit = {
			check_variable = { var_space_auto_preset = 9 }
			check_variable = { var_space_auto_focus < 3 }
		}
		set_variable = { var_space_auto_all_next = var_space_auto_focus }
		add_to_variable = { var_space_auto_all_next = 1 }
		if = {
			limit = { check_variable = { var_space_auto_all_next > 2 } }
			set_variable = { var_space_auto_all_next = 0 }
		}
	}
}
'''


def effects():
    t = open(SRC, encoding="utf-8-sig").read()
    t = t.replace("\r\n", "\n")
    with open(OUT, "wb") as f:
        f.write(patch(t).encode("utf-8"))


NAMES = {1: "space_auto_preset_1", 2: "space_auto_preset_2", 3: "space_auto_preset_3", 4: "space_auto_preset_4", 5: "space_auto_preset_5", 6: "space_auto_preset_6", 7: "space_auto_preset_7", 8: "space_auto_preset_8", 9: "mdr_space_auto_preset_9"}


def loc():
    d = "# Generated by herramientas/space_auto_all.py. Same texts as MD's space_auto_preset_name_loc and space_auto_preset_desc_loc plus plan 9.\n"
    d += "defined_text = {\n\tname = mdr_space_auto_preset_name_loc\n"
    for i, k in NAMES.items():
        d += f"\ttext = {{\n\t\ttrigger = {{ check_variable = {{ var_space_auto_preset = {i} }} }}\n\t\tlocalization_key = {k}\n\t}}\n"
    d += "\ttext = {\n\t\tlocalization_key = space_auto_preset_0\n\t}\n}\n\ndefined_text = {\n\tname = mdr_space_auto_preset_desc_loc\n"
    for i, k in NAMES.items():
        d += f"\ttext = {{\n\t\ttrigger = {{ check_variable = {{ var_space_auto_preset = {i} }} }}\n\t\tlocalization_key = {k}_desc\n\t}}\n"
    for n, k in ((0, "gnss"), (1, "com"), (2, "spy")):
        d += f"\ttext = {{\n\t\ttrigger = {{ check_variable = {{ var_space_auto_focus = {n} }} }}\n\t\tlocalization_key = space_auto_preset_0_desc_{k}\n\t}}\n"
    d += "\ttext = {\n\t\tlocalization_key = space_auto_preset_0_desc\n\t}\n}\n"
    d += "\ndefined_text = {\n\tname = mdr_space_auto_manifest_loc\n"
    d += "\ttext = {\n\t\ttrigger = { check_variable = { var_space_auto_slots_used = 0 } }\n\t\tlocalization_key = space_auto_manifest_none\n\t}\n"
    d += "\ttext = {\n\t\ttrigger = { check_variable = { var_space_auto_preset = 9 } }\n\t\tlocalization_key = mdr_space_auto_manifest_all\n\t}\n"
    d += "\ttext = {\n\t\tlocalization_key = space_auto_manifest_summary\n\t}\n}\n"
    with open("common/scripted_localisation/mdr_space_auto_all_loc.txt", "wb") as f:
        f.write(d.encode("utf-8"))
    own = {
        "spanish": {
            "mdr_space_auto_preset_9": "§YTodos§!",
            "mdr_space_auto_preset_9_desc": "Produce todos los tipos a la vez y lanza un tipo por vuelo, en turno.",
            "mdr_space_auto_manifest_all": "§gEste vuelo:§! OLV[?var_space_auto_olv_tier|C0] con [?var_space_auto_cnt_gnss|C0]x GNSS, [?var_space_auto_cnt_com|C0]x COMSAT, [?var_space_auto_cnt_spy|C0]x SPYSAT. §gUn tipo por vuelo, en turno.§!",
        },
        "english": {
            "mdr_space_auto_preset_9": "§YAll§!",
            "mdr_space_auto_preset_9_desc": "Builds every type at the same time and flies one type per launch, in turn.",
            "mdr_space_auto_manifest_all": "§gThis flight:§! OLV[?var_space_auto_olv_tier|C0] with [?var_space_auto_cnt_gnss|C0]x GNSS, [?var_space_auto_cnt_com|C0]x COMSAT, [?var_space_auto_cnt_spy|C0]x SPYSAT. §gOne type per flight, in turn.§!",
        },
    }
    keys = {
        "spanish": {
            "SPACE_AUTO_PRESET": "§gPlan:§! [mdr_space_auto_preset_name_loc]",
            "SPACE_AUTO_PRESET_DESC": "[mdr_space_auto_preset_desc_loc]",
            "SPACE_AUTO_MANIFEST": "[mdr_space_auto_manifest_loc]",
        },
        "english": {
            "SPACE_AUTO_PRESET": "§gPlan:§! [mdr_space_auto_preset_name_loc]",
            "SPACE_AUTO_PRESET_DESC": "[mdr_space_auto_preset_desc_loc]",
            "SPACE_AUTO_MANIFEST": "[mdr_space_auto_manifest_loc]",
        },
    }
    for lang in ("spanish", "english"):
        y = f"l_{lang}:\n" + "".join(f' {k}: "{v}"\n' for k, v in own[lang].items())
        with open(f"localisation/{lang}/mdr_space_auto_all_l_{lang}.yml", "wb") as f:
            f.write(b"\xef\xbb\xbf" + y.encode("utf-8"))
        # Overriding MD's two keys: ours go in replace/ (MD's own files load before it).
        path = f"localisation/{lang}/replace/mdr_space_auto_all_replace_l_{lang}.yml"
        y = f"l_{lang}:\n" + "".join(f' {k}: "{v}"\n' for k, v in keys[lang].items())
        with open(path, "wb") as f:
            f.write(b"\xef\xbb\xbf" + y.encode("utf-8"))


if __name__ == "__main__":
    effects()
    loc()
    print("ok")
