"""Buildings of "MD_Realismo (solo para nacho)" (called by hacer_version_nacho.py).

Five Realpolitik buildings: recycling plant, regional university, electric arc furnace, data center, smart grid center
(state; the electric arc furnace is shared) . No provincial building. Plus the energy use and the workers of
Millennium Dawn's own buildings, which MD leaves free.
"""
import re


def run(h):
    rd, wr, cp, top_blocks, once = h["rd"], h["wr"], h["cp"], h["top_blocks"], h["once"]
    SRC, MD = h["SRC"], h["MD"]

    # ------------------------------------------------------------ building definitions
    NEW = ("mdr_recycling_plant", "mdr_regional_university", "mdr_electric_arc_furnace", "mdr_data_center",
           "mdr_smart_grid_center")
    bld = top_blocks(rd(SRC / "common/buildings/mdr_buildings.txt"), 1)
    for n in ("mdr_data_center", "mdr_smart_grid_center"):   # state buildings, not shared slots
        assert "shares_slots = yes" in bld[n]
        bld[n] = bld[n].replace("shares_slots = yes", "shares_slots = no")
    body = "buildings = {\n"
    for n in NEW:
        body += bld[n] + "\n\n"
    body = body.replace("Recovers steel and light metals from scrap and lowers the state's pollution (mdr_pollution in mdr_climate.txt).",
                        "Recovers steel and light metals from scrap.")
    body += "}\n"
    wr("common/buildings/mdr_buildings.txt", body)
    cp("interface/countrystateview.gfx")
    cp("gfx/interface/buildings/building_icon_strip.dds")
    cp("gfx/interface/buildings/building_icon_without_bg_strip.dds")

    # MD's own buildings: energy use and workers (MD leaves most of them free). Without the food and rare earth systems.
    t = rd(SRC / "common/buildings/00_buildings.txt")
    t = once(t, "\t\t\t# Realpolitik agro-industrial district: processing the harvest on site cuts losses of the state's cropland wheat.\n\t\t\tstate_resources_wheat_factor = 0.03\n", "", "wheat")
    t = once(t, "\t\t\t\t# Realpolitik: rare earths (common/resources/mdr_resources.txt).\n\t\t\t\tcountry_resource_cost_rare_earths = 1\n", "", "rare earths")
    wr("common/buildings/00_buildings.txt", t)
    mods = top_blocks(rd(SRC / "common/modifier_definitions/mdr_modifier_definitions.txt"))
    wr("common/modifier_definitions/mdr_modifier_definitions.txt", mods["mdr_province_workers_k"] + "\n")

    tokens = ["mdr_province_workers_k", "stronghold_network"]
    for n in NEW:
        tokens += [n, "production_speed_%s_factor" % n]
    wr("common/synchronized_dynamic_tokens/mdr_tokens.txt", "\n".join(tokens) + "\n")

    # ------------------------------------------------------------ AI
    ai = top_blocks(rd(SRC / "common/ai_strategy/mdr_buildings_ai.txt"))
    rec = ai["mdr_ai_build_recycling"].replace(
        "any_owned_state = {\n\t\t\tis_controlled_by = ROOT\n\t\t\tcheck_variable = { mdr_pollution > 25 }\n\t\t}",
        "OR = {\n\t\t\tcheck_variable = { resource@steel < 1 }\n\t\t\tcheck_variable = { resource@aluminium < 1 }\n\t\t}")
    assert "mdr_pollution" not in rec
    wr("common/ai_strategy/mdr_buildings_ai.txt",
       "# When the AI builds the Realpolitik buildings (common/buildings/mdr_buildings.txt).\n\n"
       "# Recycling when steel or light metals run short.\n" + rec + "\n\n" + ai["mdr_ai_build_university"] + "\n\n" +
       ai["mdr_ai_build_arc_furnace"] + "\n\n" + ai["mdr_ai_build_data_center"] + "\n\n" + ai["mdr_ai_build_smart_grid"] + "\n")

    # ------------------------------------------------------------ dynamic modifier
    dm = rd(SRC / "common/dynamic_modifiers/mdr_dynamic_modifiers.txt")
    wr("common/dynamic_modifiers/mdr_dynamic_modifiers.txt", """# Treaties: effects of the arms and climate treaties a country belongs to (mdr_treaties_recalc).
mdr_treaties_modifier = {
	icon = GFX_idea_generic_diplomatic_treaty
	nuclear_reactor_fuel_production_factor = mdr_tr_reactor
	nuclear_production_factor = mdr_tr_nukes
	political_power_factor = mdr_tr_pp
	army_defence_factor = mdr_tr_defence
	army_attack_factor = mdr_tr_attack
	productivity_growth_modifier = mdr_tr_productivity
	receiving_investment_cost_modifier = mdr_tr_investment
}

# Universities and smart grids (mdr_buildings_weekly).
mdr_buildings_modifier = {
	icon = GFX_idea_generic_research
	research_speed_factor = mdr_bld_research
	energy_use = mdr_bld_energy
}
""")

    # ------------------------------------------------------------ effects
    wr("common/scripted_effects/mdr_buildings.txt", """# Realpolitik buildings of this version: recycling plant, regional university, electric arc furnace, data center and smart grid
# center, plus the workers of Millennium Dawn's own buildings (energy use is in the building files).
# The money effects run inside Millennium Dawn's economy update (common/scripted_effects/00_money_system.txt) and share one
# worker pool: workers (millions), GDP and taxes (billions) per level below.
#                       workers  GDP    tax
# recycling plant       0.0062   0.47   0.049   (plus the resource sector's GDP for its steel and light metals)
# regional university   0.0118   0.97   0.1
# electric arc furnace  0.009    3.9    0.41    (plus the resource sector's GDP for its steel)
# data center           0.0093   23.5   1.27
# smart grid center     0.0041   0.78   0.081

# Inside the hidden_effect of Millennium Dawn's building count, with its controlled_states_collection.
# Recounted once every 30 days (and the first time): it walks every state of the country, which is the heaviest part of this version.
mdr_buildings_totals = {
	if = { limit = { OR = { NOT = { has_country_flag = mdr_bld_fresh } NOT = { has_variable = mdr_support_workers_k } } }
		set_country_flag = { flag = mdr_bld_fresh days = 30 value = 1 }
		set_variable = { mdr_recycling_total = { value = 0 every_collection = { named_collection = controlled_states_collection add = building_level@mdr_recycling_plant } } }
		set_variable = { mdr_university_total = { value = 0 every_collection = { named_collection = controlled_states_collection add = building_level@mdr_regional_university } } }
		set_variable = { mdr_arc_furnace_total = { value = 0 every_collection = { named_collection = controlled_states_collection add = building_level@mdr_electric_arc_furnace } } }
		set_variable = { mdr_data_center_total = { value = 0 every_collection = { named_collection = controlled_states_collection add = building_level@mdr_data_center } } }
		set_variable = { mdr_smart_grid_total = { value = 0 every_collection = { named_collection = controlled_states_collection add = building_level@mdr_smart_grid_center } } }
		# State buildings of Millennium Dawn that need few people: thousands of workers per level, kept in thousands because the game keeps three decimals.
		set_variable = {
			mdr_support_workers_k = {
				value = 0
				every_collection = {
					named_collection = controlled_states_collection
					add = { value = building_level@infrastructure multiply = 0.1 }
					add = { value = building_level@air_base multiply = 0.2 }
					add = { value = building_level@radar_station multiply = 0.15 }
					add = { value = building_level@anti_air_building multiply = 0.2 }
					add = { value = building_level@fuel_silo multiply = 0.4 }
					add = { value = building_level@rocket_site multiply = 0.3 }
					add = { value = building_level@enrichment_facility multiply = 2.2 }
					add = { value = building_level@stronghold_network multiply = 0.5 }
				}
			}
		}
	}
}

# After the agriculture employment block: temp variables workforce_total and worker_requirement_gdp_multiplier.
mdr_buildings_employment = {
	set_temp_variable = {
		max_workers_in_mdr_buildings = {
			value = 0
			add = { value = mdr_recycling_total multiply = 0.0062 }
			add = { value = mdr_university_total multiply = 0.0118 }
			add = { value = mdr_arc_furnace_total multiply = 0.009 }
			add = { value = mdr_data_center_total multiply = 0.0093 }
			add = { value = mdr_smart_grid_total multiply = 0.0041 }
			add = { value = mdr_support_workers_k divide = 1000 }
			add = { value = modifier@mdr_province_workers_k divide = 1000 }
			multiply = worker_requirement_gdp_multiplier
			multiply = {
				value = 1
				add = modifier@buildings_worker_requirement_modifier
				clamp = { min = 0.10 max = 999999 }
			}
		}
	}
	if = { limit = { check_variable = { max_workers_in_mdr_buildings < 0.0001 } }
		set_variable = { mdr_buildings_manpower_fulfillment = 1 }
		set_variable = { workers_in_mdr_buildings = 0 }
	}
	else = {
		set_variable = {
			workers_in_mdr_buildings = {
				value = max_workers_in_mdr_buildings
				clamp = { min = 0 max = workforce_total }
			}
		}
		set_variable = {
			mdr_buildings_manpower_fulfillment = {
				value = workers_in_mdr_buildings
				divide = { value = max_workers_in_mdr_buildings clamp = { min = 0.001 max = 999999 } }
			}
		}
		subtract_from_temp_variable = { workforce_total = workers_in_mdr_buildings }
	}
}

# Output: temp variable gdp_from_mdr_buildings, added to gdp_total.
mdr_buildings_gdp = {
	set_temp_variable = {
		gdp_from_mdr_buildings = {
			value = 0
			add = { value = mdr_recycling_total multiply = 0.47 }
			add = { value = mdr_university_total multiply = 0.97 }
			add = { value = mdr_arc_furnace_total multiply = 3.9 }
			add = { value = mdr_data_center_total multiply = 23.5 }
			add = { value = mdr_smart_grid_total multiply = 0.78 }
			multiply = mdr_buildings_manpower_fulfillment
		}
	}
	set_variable = { mdr_buildings_gdp = gdp_from_mdr_buildings }
}

# Output: variable mdr_buildings_tax, added to corporate_tax.
mdr_buildings_tax = {
	set_variable = {
		mdr_buildings_tax = {
			value = 0
			add = { value = mdr_recycling_total multiply = 0.049 }
			add = { value = mdr_university_total multiply = 0.1 }
			add = { value = mdr_arc_furnace_total multiply = 0.41 }
			add = { value = mdr_data_center_total multiply = 1.27 }
			add = { value = mdr_smart_grid_total multiply = 0.081 }
			multiply = mdr_buildings_manpower_fulfillment
			multiply = unified_building_multiplier
			clamp = { min = 0 max = 100000000 }
		}
	}
}

# Country scope, once a month for everybody. Capped national bonuses of universities and smart grids,
# applied by the dynamic modifier mdr_buildings_modifier.
mdr_buildings_weekly = {
	set_temp_variable = { mdr_univ_n = 0 }
	set_temp_variable = { mdr_grid_saving = 0 }
	every_controlled_state = {
		add_to_temp_variable = { mdr_univ_n = building_level@mdr_regional_university }
		# Smart grid: 15% of what the state's buildings use (Millennium Dawn's base figures), at most 1.25 GW.
		if = { limit = { check_variable = { building_level@mdr_smart_grid_center > 0 } }
			set_temp_variable = {
				mdr_grid_state = {
					value = 0
					add = { value = building_level@industrial_complex multiply = 0.5 }
					add = { value = building_level@arms_factory multiply = 0.5 }
					add = { value = building_level@dockyard multiply = 0.5 }
					add = { value = building_level@offices multiply = 0.25 }
					add = { value = building_level@agriculture_district multiply = 0.1 }
					add = { value = building_level@microchip_plant multiply = 0.75 }
					add = { value = building_level@composite_plant multiply = 0.8 }
					add = { value = building_level@synthetic_refinery multiply = 0.2 }
					add = { value = building_level@mdr_electric_arc_furnace multiply = 1.35 }
					add = { value = building_level@mdr_data_center multiply = 1.6 }
					add = { value = building_level@mdr_recycling_plant multiply = 0.09 }
					add = { value = building_level@mdr_regional_university multiply = 0.05 }
					multiply = 0.15
					clamp = { min = 0 max = 1.25 }
				}
			}
			add_to_temp_variable = { mdr_grid_saving = mdr_grid_state }
		}
	}
	# Universities: +0.4% research each, up to +4%.
	clamp_temp_variable = { var = mdr_univ_n max = 10 }
	set_variable = { mdr_bld_research = mdr_univ_n }
	multiply_variable = { mdr_bld_research = 0.004 }
	set_variable = { mdr_bld_energy = mdr_grid_saving }
	multiply_variable = { mdr_bld_energy = -1 }
	# Only shown while one of these buildings gives something.
	if = {
		limit = {
			OR = {
				check_variable = { mdr_univ_n > 0 }
				check_variable = { mdr_grid_saving > 0 }
			}
		}
		if = { limit = { NOT = { has_dynamic_modifier = { modifier = mdr_buildings_modifier } } }
			add_dynamic_modifier = { modifier = mdr_buildings_modifier }
		}
	}
	else_if = { limit = { has_dynamic_modifier = { modifier = mdr_buildings_modifier } }
		remove_dynamic_modifier = { modifier = mdr_buildings_modifier }
	}
}
""")

    # ------------------------------------------------------------ Millennium Dawn's money system with the hooks
    t = rd(MD / "common/scripted_effects/00_money_system.txt")
    t = once(t, "\n\t# Microchip Plants\n\tset_variable = {\n\t\tmicrochip_plant_tax = {",
             "\n\tmdr_buildings_tax = yes # Realpolitik buildings (mdr_buildings.txt)\n\n\t# Microchip Plants\n\tset_variable = {\n\t\tmicrochip_plant_tax = {",
             "tax hook")
    t = once(t, "\t\t\tadd = agriculture_district_tax\n\t\t\tadd = civil_fac_tax\n",
             "\t\t\tadd = agriculture_district_tax\n\t\t\tadd = mdr_buildings_tax\n\t\t\tadd = civil_fac_tax\n", "corporate tax")
    t = once(t, "\t\t\t\t\tadd = building_level@agriculture_district\n\t\t\t\t}\n\t\t\t}\n\t\t}\n",
             "\t\t\t\t\tadd = building_level@agriculture_district\n\t\t\t\t}\n\t\t\t}\n\t\t}\n\t\tmdr_buildings_totals = yes # Realpolitik buildings (mdr_buildings.txt)\n",
             "totals hook")
    t = once(t, "\t\tsubtract_from_temp_variable = { workforce_total = workers_in_agriculture_district }\n\t}\n",
             "\t\tsubtract_from_temp_variable = { workforce_total = workers_in_agriculture_district }\n\t}\n\n\t# Realpolitik buildings: one worker pool for all of them (mdr_buildings.txt).\n\tmdr_buildings_employment = yes\n",
             "employment hook")
    t = once(t, "\t\t\tmultiply = agriculture_district_manpower_fulfillment\n\t\t}\n\t}\n\tset_temp_variable = {\n\t\tgdp_from_microchip_plant = {",
             "\t\t\tmultiply = agriculture_district_manpower_fulfillment\n\t\t}\n\t}\n\tmdr_buildings_gdp = yes # Realpolitik buildings\n\tset_temp_variable = {\n\t\tgdp_from_microchip_plant = {",
             "gdp hook")
    t = once(t, "\t\t\tadd = gdp_from_agriculture_district\n\t\t\tadd = gdp_from_microchip_plant\n\t\t\tadd = gdp_from_composite_plant\n\t\t\tadd = gdp_from_synthetic_refinery\n",
             "\t\t\tadd = gdp_from_agriculture_district\n\t\t\tadd = gdp_from_mdr_buildings\n\t\t\tadd = gdp_from_microchip_plant\n\t\t\tadd = gdp_from_composite_plant\n\t\t\tadd = gdp_from_synthetic_refinery\n",
             "gdp total")
    # Rail terminals: 15,000 workers per level in MD, 500 here (thousands, divided below because the game keeps three decimals).
    t = once(t, "\tset_temp_variable = { workers_per_rail_terminal = 0.015 }\n",
             "\tset_temp_variable = { workers_per_rail_terminal = 0.5 } # Realpolitik: thousands of workers (MD: 0.015 millions)\n", "rail workers")
    T = chr(9)
    head = (T*3 + "max_workers_in_rail_terminals = {" + chr(10) + T*4 + "value = rail_terminal_total" + chr(10) + T*4 + "multiply = workers_per_rail_terminal" + chr(10)
            + T*4 + "multiply = {" + chr(10) + T*5 + "value = 1" + chr(10) + T*5 + "add = modifier@buildings_worker_requirement_modifier" + chr(10)
            + T*5 + "add = modifier@infrastructure_workforce_requirement_modifier" + chr(10) + T*5 + "clamp = { min = 0.10 max = @math_expressions_max }" + chr(10)
            + T*4 + "}" + chr(10))
    t = once(t, head, head + T*4 + "divide = 1000 # Realpolitik" + chr(10) + T*4 + "clamp = { min = 0.001 max = @math_expressions_max } # Realpolitik: one level still counts" + chr(10),
             "rail workers divide")
    wr("common/scripted_effects/00_money_system.txt", t)

    # ------------------------------------------------------------ construction screen: MD's list plus labels for the new buildings
    # Each category of MD's list grows by rows of four. State buildings: MD has 11 (3 rows), the enrichment facility
    # (nuclear technology) takes slot 12 and ours follow: 4 rows, so everything below moves 65 px. Shared buildings: 8 of
    # MD, then stronghold network (only with stronghold_building_1), energy and industrial infrastructure, and ours: 4 rows,
    # everything below moves 65 px more. Special project facilities (below) get the campus in a second row.
    t = rd(MD / "interface/countryconstructionsview.gui")
    for nm in ("stronghold_network_speed", "energy_infrastructure_speed", "industrial_infrastructure_speed"):
        pat = re.compile(r'\t\tinstantTextBoxType = \{\n\t\t\tname = "%s"\n.*?\n\t\t\}\n\n?' % nm, re.S)
        t, n = pat.subn("", t, count=1)
        assert n == 1, nm

    def moved(m):
        y = int(m.group(2))
        y += 65 if y >= 250 else 0
        return f"{m.group(1)}{y} }}"

    t = re.sub(r'(name = "\w+_speed"\s*position = \{ x = \d+ y = )(\d+) \}', moved, t)
    wr("interface/countryconstructionsview.gui", t)

    def label(name, x, y, mod):
        return (f'\t\tinstantTextBoxType = {{ name = "{name}" position = {{ x = {x} y = {y} }} font = "cg_16b" '
                f'text = "[?modifier@production_speed_{mod}_factor|%0=+]" maxWidth = 50 maxHeight = 20 format = center alwaystransparent = yes }}\n')

    def shared(k):
        return 55 * (k % 4), 315 + 65 * (k // 4)

    L = []  # (name, x, y, modifier)
    for suffix, base in (("", 11), ("_nuclear", 12)):   # state buildings, without / with nuclear technology
        for k, (nm, mod) in enumerate((("mdr_recycling_plant", "mdr_recycling_plant"), ("mdr_regional_university", "mdr_regional_university"),
                                       ("mdr_data_center", "mdr_data_center"), ("mdr_smart_grid_center", "mdr_smart_grid_center"))):
            L.append((nm.replace("mdr_", "mdr_", 1) + "_speed" + suffix, 55 * ((base + k) % 4), 65 * ((base + k) // 4), mod))
    # shared buildings, without / with stronghold_building_1
    order = [("energy_infrastructure", "energy_infrastructure"), ("industrial_infrastructure", "industrial_infrastructure"),
             ("mdr_electric_arc_furnace", "mdr_electric_arc_furnace")]
    for i, (n, mod) in enumerate(order):
        x, y = shared(8 + i)
        pre = "" if n.startswith("mdr_") else "mdr_"
        L.append((f"{pre}{n}_speed", x, y, mod))
        x, y = shared(9 + i)
        L.append((f"{pre}{n}_speed_stronghold", x, y, mod))
    x, y = shared(8)
    L.append(("mdr_stronghold_network_speed_stronghold", x, y, "stronghold_network"))
    gui = ("guiTypes = {\n\t# Construction speed labels of the new buildings, laid out like Millennium Dawn's building_construction_speeds.\n"
           "\tcontainerWindowType = {\n\t\tname = \"mdr_construction_speeds\"\n\t\tposition = { x = 465 y = 145 }\n\t\tmargin = { left = -5 }\n\n")
    gui += "".join(label(*a) for a in L) + "\t}\n}\n"
    wr("interface/mdr_nacho.gui", gui)

    trig = ""
    for n, _x, _y, _m in L:
        if n.endswith("_nuclear_"):
            continue
    names = {a[0] for a in L}
    for n in sorted(names):
        base = n[:-len("_speed_stronghold")] if n.endswith("_speed_stronghold") else n[:-len("_speed_nuclear")] if n.endswith("_speed_nuclear") else n[:-len("_speed")]
        if n.endswith("_speed_nuclear"):
            cond = "has_tech = nuclear_technology"
        elif n.endswith("_speed_stronghold"):
            cond = "has_tech = stronghold_building_1"
        elif base in ("mdr_recycling_plant", "mdr_regional_university", "mdr_data_center", "mdr_smart_grid_center"):
            cond = "NOT = { has_tech = nuclear_technology }"
        else:
            cond = "NOT = { has_tech = stronghold_building_1 }"
        trig += f"\t\t\t{n}_visible = {{ {cond} }}\n"
    wr("common/scripted_guis/mdr_scripted_guis.txt", """scripted_gui = {
	mdr_construction_speeds = {
		window_name = "mdr_construction_speeds"
		context_type = player_context
		parent_window_name = "countryconstructionsview"

		triggers = {
""" + trig + """		}

		ai_enabled = { always = no }
	}
}
""")
