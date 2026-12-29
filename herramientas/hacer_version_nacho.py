"""Builds "MD_Realismo (solo para nacho)": a small submod with only some of Realpolitik's pieces.

Run from anywhere: python herramientas/hacer_version_nacho.py
It rebuilds the folder next to MD_Realismo from scratch (the folder is generated, never edit it by hand) and
writes the launcher file MD_Realismo_nacho.mod. Never touches Millennium Dawn.

Pieces: Closed Economy at 0% (MD's law), the big Arctic/Antarctic map and its look (country colours, borders by zoom),
coloured icons, society and information laws, treaties tab, GDP graph fix, automatic import, three buildings
(recycling plant, regional university, electric arc furnace) and the equipment designer fixes.
"""
import re
import shutil
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
MD = SRC.parent / "Millennium-Dawn-2.0.3"
NAME = "MD_Realismo (solo para nacho)"
DEST = SRC.parent / NAME
LAUNCHER = SRC.parent / "MD_Realismo_nacho.mod"
BOM = "﻿"

assert DEST.name == NAME and DEST != SRC and MD.is_dir()


def rd(p):
    return Path(p).read_text(encoding="utf-8-sig")


def wr(rel, text, bom=False):
    p = DEST / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write((BOM if bom else "") + text)


def cp(rel, src_root=SRC):
    s = Path(src_root) / rel
    d = DEST / rel
    d.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(s, d)


def strip_comment(line):
    out, q = [], False
    for c in line:
        if c == '"':
            q = not q
        if c == "#" and not q:
            break
        out.append(c)
    return "".join(out)


def top_blocks(text, depth=0):
    """Named blocks `name = {` found at the given brace depth, with the comment lines above them."""
    res, lines, d, i = {}, text.split("\n"), 0, 0
    while i < len(lines):
        code = strip_comment(lines[i])
        m = re.match(r"^\s*([A-Za-z0-9_]+)\s*=\s*\{", code)
        if m and d == depth:
            j, dd = i, d
            while True:
                c = strip_comment(lines[j])
                dd += c.count("{") - c.count("}")
                if dd == d:
                    break
                j += 1
            k = i
            while k > 0 and lines[k - 1].lstrip().startswith("#"):
                k -= 1
            res[m.group(1)] = "\n".join(lines[k:j + 1])
            i = j + 1
            continue
        d += code.count("{") - code.count("}")
        i += 1
    return res


def once(text, old, new, what):
    n = text.count(old)
    if n != 1:
        sys.exit(f"ERROR: anchor for {what} found {n} times")
    return text.replace(old, new)


if DEST.exists():
    shutil.rmtree(DEST)
DEST.mkdir()

# ---------------------------------------------------------------- descriptor
wr("descriptor.mod", '''version="0.1.0"
tags={
	"Gameplay"
	"Balance"
}
name="Millennium Dawn: Realpolitik (solo para nacho)"
supported_version="1.20.*"
dependencies={
	"Millennium Dawn: Developer Version"
	"Millennium Dawn: A Modern Day Mod"
}
''')
LAUNCHER.write_text(f'''version="0.1.0"
tags={{
	"Gameplay"
	"Balance"
}}
name="Millennium Dawn: Realpolitik (solo para nacho)"
dependencies={{
	"Millennium Dawn: Developer Version"
	"Millennium Dawn: A Modern Day Mod"
}}
supported_version="1.20.*"
path="mod/{DEST.name}"
''', encoding="utf-8", newline="\n")

# ---------------------------------------------------------------- 1. Closed Economy at 0%
t = rd(MD / "common/ideas/AA_law_economics.txt")
m = re.search(r"\n\t\tmd_closed_economy = \{.*?\n\t\t\}\n", t, re.S)
blk = m.group(0)
assert blk.count("min_export = 0.10") == 1
t = t.replace(blk, blk.replace("min_export = 0.10", "min_export = 0 # Realpolitik (nacho): was 0.10"))
wr("common/ideas/AA_law_economics.txt", t)
wr("localisation/spanish/replace/mdr_nacho_replace_l_spanish.yml", """l_spanish:
 md_closed_economy_desc: "Una economía cerrada está aislada del mundo. No vende nada de sus recursos al mercado (0%) y el país depende exclusivamente de sí mismo tanto como puede."
""", bom=True)
wr("localisation/english/replace/mdr_nacho_replace_l_english.yml", """l_english:
 md_closed_economy_desc: "A closed economy is shut from the world. It puts none of its resources on the market (0%) and the country relies purely on itself as much as it can."
""", bom=True)

# ---------------------------------------------------------------- 2. Map, colours and borders
for line in (SRC / "herramientas/artico/instalado.txt").read_text(encoding="utf-8").split("\n"):
    line = line.strip()
    if line and not line.startswith("localisation/"):
        cp(line)
cp("interface/mdr_arctic.gfx")
# Shaders: the base game's, with only the country colours, the border width by zoom, lakes and rivers (no globe).
BASE = next(Path(x) for x in ("C:/Users/nacho/Downloads/Hearts-of-Iron-IV-AnkerGames/Hearts of Iron IV",
                              "C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV") if (Path(x) / "gfx/FX/pdxmap.shader").is_file())
def fxrd(rel):
    return (BASE / "gfx/FX" / rel).read_text(encoding="utf-8-sig")
def fxwr(rel, s):
    p = DEST / "gfx/FX" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s, encoding="utf-8", newline=chr(10))
N, T = chr(10), chr(9)
c = rd(SRC / "gfx/FX/constants.fxh").split(N)
i = next(k for k, l in enumerate(c) if "GLOBE (Realpolitik)" in l) - 1
j = max(k for k, l in enumerate(c) if "MDR_GLOBE" in l)
assert c[i].startswith("// ---") and c[j + 1].strip() == "]]", (c[i], c[j + 1])
fxwr("constants.fxh", N.join(c[:i] + c[j + 1:]))
s = fxrd("standardfuncsgfx.fxh")
s = once(s, "float vFullWidth = 5.25f / 255.0f;//lerp( 5.25f, 0.01f, FX_Alpha.r ) / 255.f;",
         "float vFullWidth = lerp( GB_OUTLINE_WIDTH_NEAR, GB_OUTLINE_WIDTH_FAR, saturate( cam_distance( GB_CAM_MIN, GB_CAM_MAX ) ) ); // Realpolitik: was 5.25f / 255.0f", "border width")
s = once(s, "vCh = lerp( vCh, vGBDist.rgb, max( vMaxGradient, vThick )* vStrength);",
         "// Realpolitik: tint the terrain with the country color, keeping its light and shade (GB_RELIEF)" + N + T*2 +
         "float vTerrainLight = dot( vInit, float3( 0.299f, 0.587f, 0.114f ) );" + N + T*2 +
         "float3 vTint = vGBDist.rgb * lerp( 1.0f, clamp( vTerrainLight / GB_RELIEF_MID, 0.63f, 1.31f ), GB_RELIEF );" + N + T*2 +
         "vCh = lerp( vCh, vTint, max( vMaxGradient, vThick )* vStrength);", "terrain tint")
s = once(s, "// Make the outline edge darker" + N + T*2 + "vCh = lerp( vCh, vCh * .5, vThick );" + N + N + T*2 + "return max( vMaxGradient, vThick ) * FX_Alpha.g;", "// Make the outline edge darker" + N + T*2 + "vCh = lerp( vCh, vCh * GB_OUTLINE_DARKEN, vThick ); // Realpolitik: was .5" + N + N + T*2 + "return max( vMaxGradient, vThick ) * FX_Alpha.g;", "outline darken")
fxwr("standardfuncsgfx.fxh", s)
r = rd(SRC / "gfx/FX/river.shader").split(N)
r = [l for l in r if "Realpolitik: globe" not in l]
fxwr("river.shader", N.join(r))
s = fxrd("pdxmap.shader")
anchor = [l for l in s.split(N) if "gradient_border_apply( diffuse.rgb, normal, Input.uv2, GradientBorderChannel1" in l]
assert len(anchor) == 1
lake = (T*3 + "// Realpolitik: lakes are painted in the colormap with the fixed sea color (blue well above red), land never is. They get" + N +
        T*3 + "// water color over the country fill, as in Cold War Iron Curtain." + N +
        T*3 + "float vLake = saturate( ( TerrainColor.b - TerrainColor.r - LAKE_BLUE_FROM ) * 12.0f );" + N +
        T*3 + "diffuse.rgb = lerp( diffuse.rgb, LAKE_COLOR, vLake * LAKE_KEEP_WATER ); // painted as water, like the sea around")
fxwr("pdxmap.shader", s.replace(anchor[0], anchor[0] + N + lake))
# Water: Millennium Dawn's own pdxwater.shader with the lake fix (lakes keep their water instead of the country color), no globe.
w = rd(SRC / "gfx/FX/pdxwater.shader").split(N)
k = next(i for i, l in enumerate(w) if "MdrGlobeBend() >= MDR_GLOBE_WATER_FADE" in l)
assert "float4( 2.0f, 2.0f, 2.0f, 1.0f )" in w[k + 1]
del w[k:k + 2]
k = next(i for i, l in enumerate(w) if "MdrGlobeWaterLeft()" in l)
w[k] = T*3 + "return float4( vOut, 1.0f - waterShore );"
fxwr("pdxwater.shader", N.join(w))
cp("gfx/maparrows/maparrows.txt")
wr("common/defines/zz_mdr_defines.lua", """-- Loads after Millennium Dawn's MD_defines.lua (alphabetical order), so these values win.
-- Country colors and borders like Cold War Iron Curtain: a little more saturated, firmer borders, thinner center gradient.
NDefines.NGraphics.COUNTRY_COLOR_SATURATION_MODIFIER = 0.7 -- vanilla 0.6
NDefines.NGraphics.COUNTRY_COLOR_BRIGHTNESS_MODIFIER = 0.8 -- vanilla 0.8
NDefines.NGraphics.BORDER_WIDTH = 1.75 -- Millennium Dawn: 1.0
NDefines.NGraphics.GRADIENT_BORDERS_COUNTRY_CENTER_THICKNESS = 1.0 -- Millennium Dawn: 0

-- Map readability. City names and small victory points stay visible further out (Millennium Dawn: {180, 420, 1000}).
NDefines.NGraphics.VICTORY_POINT_MAP_ICON_TEXT_CUTOFF = {260, 560, 1150}
NDefines.NGraphics.VICTORY_POINT_MAP_ICON_TEXT_CUTOFF_MAX = 1150.0 -- vanilla 800
NDefines.NGraphics.VICTORY_POINT_MAP_ICON_DOT_CUTOFF_MAX = 1300.0 -- vanilla 1000
NDefines.NGraphics.AIRBASE_ICON_DISTANCE_CUTOFF = 1200 -- vanilla 900
NDefines.NGraphics.NAVALBASE_ICON_DISTANCE_CUTOFF = 1200 -- Millennium Dawn 900
-- Stronger counter colors in the allegiance color mode.
NDefines.NGraphics.COUNTER_MODE_ALLEGIANCE_OURS = { 0.24, 0.84, 0.34, 1.0 }
NDefines.NGraphics.COUNTER_MODE_ALLEGIANCE_ALLIED = { 0.22, 0.6, 1.0, 1.0 }
NDefines.NGraphics.COUNTER_MODE_ALLEGIANCE_ENEMY = { 1.0, 0.22, 0.22, 1.0 }

-- Command limits and naval production lines (Millennium Dawn: 24 / 20 / 4 and 15 / 5 / 5 / 5 dockyards per line).
NDefines.NMilitary.CORPS_COMMANDER_DIVISIONS_CAP = 76 -- Millennium Dawn: 24
NDefines.NMilitary.FIELD_MARSHAL_DIVISIONS_CAP = 76 -- Millennium Dawn: 20
NDefines.NMilitary.FIELD_MARSHAL_ARMIES_CAP = 10 -- Millennium Dawn: 4
NDefines.NProduction.CONVOY_MAX_NAV_FACTORIES_PER_LINE = 50 -- Millennium Dawn: 15
NDefines.NProduction.DEFAULT_MAX_NAV_FACTORIES_PER_LINE = 30 -- Millennium Dawn: 5
NDefines.NProduction.CAPITAL_SHIP_MAX_NAV_FACTORIES_PER_LINE = 25 -- Millennium Dawn: 5 (carriers, battleships)
NDefines.NProduction.FLOATING_HARBOR_MAX_NAV_FACTORIES_PER_LINE = 30 -- vanilla 5

-- Building slots of a state: 10 columns by 10 rows in the state view (Millennium Dawn: 80, 10 by 8).
NDefines.NBuildings.MAX_SHARED_SLOTS = 100

-- The equipment designers have one more resource box (see interface/*designer*.gui).
NDefines.NProduction.MAX_EQUIPMENT_RESOURCES_NEED = 5 -- Millennium Dawn: 4
""")

# ---------------------------------------------------------------- 3. Coloured icons
for f in (SRC / "gfx/interface/topbar/toolbar").glob("*_button.dds"):
    cp(f"gfx/interface/topbar/toolbar/{f.name}")
for rel in ("mapmode_buttons_selected_small.dds", "mapmode_buttons_deselected_small.dds"):
    cp(f"gfx/interface/mapmode/{rel}")
for f in (SRC / "gfx/interface/mapmode/md_map_modes").glob("*.dds"):
    cp(f"gfx/interface/mapmode/md_map_modes/{f.name}")

# ---------------------------------------------------------------- 4. Society and information laws
cp("common/ideas/mdr_media_law.txt")
t = rd(SRC / "common/ideas/mdr_civil_laws.txt")
t = t.replace("OR = { has_idea = mdr_aging_2 has_idea = mdr_aging_3 }", "always = yes # nacho: no demography system here")
wr("common/ideas/mdr_civil_laws.txt", t)
cp("common/idea_tags/00_idea.txt")
cp("interface/countrypoliticsview.gui")
cp("gfx/interface/mdr/mdr_idea_categories.dds")
cp("common/scripted_effects/mdr_civil_laws.txt")
cp("common/scripted_effects/mdr_society.txt")
cp("events/mdr_society_events.txt")

# ---------------------------------------------------------------- 5. Treaties tab
cp("common/scripted_effects/mdr_treaties.txt")
cp("common/scripted_guis/mdr_treaties_gui.txt")
cp("common/decisions/mdr_treaties_decisions.txt")
cp("events/mdr_treaty_events.txt")
cp("interface/mdr_treaties.gui")
cp("gfx/interface/mdr/mdr_treaties_tab_off.dds")
cp("gfx/interface/mdr/mdr_treaties_tab_on.dds")
cats = top_blocks(rd(SRC / "common/decisions/categories/mdr_categories.txt"))
wr("common/decisions/categories/mdr_categories.txt", cats["mdr_treaties_category"].replace(
    "has_game_rule = {\n\t\t\trule = mdr_rule_diagnostics\n\t\t\toption = yes\n\t\t}", "always = no"
) + "\n")
trg = top_blocks(rd(SRC / "common/scripted_triggers/mdr_triggers.txt"))
wr("common/scripted_triggers/mdr_triggers.txt",
   trg["mdr_is_cfe_party"] + "\n\n" + trg["mdr_treaties_tab_open"] +
   "\n\nmdr_society_on = { always = yes }\n")
opn = top_blocks(rd(SRC / "common/opinion_modifiers/mdr_opinion_modifiers.txt"), 1)
wr("common/opinion_modifiers/mdr_opinion_modifiers.txt",
   "opinion_modifiers = {\n" + opn["mdr_left_arms_treaty"] + "\n" + opn["mdr_left_climate_treaty"] +
   "\n\tmdr_show_trial = {\n\t\tvalue = -20\n\t\tdecay = 0.5\n\t}\n}\n")

# ---------------------------------------------------------------- 6. GDP graph fix
t = rd(SRC / "common/scripted_effects/mdr_real_economy.txt")
fx = top_blocks(t)
wr("common/scripted_effects/mdr_gdp_fix.txt",
   "# Realpolitik (nacho): the GDP graph is rebuilt the moment it is opened, so it shows right from the first click.\n" +
   fx["mdr_gdp_graph_heal"] + "\n\n" + fx["mdr_gdp_scale_heal"] + "\n")
cp("common/scripted_guis/01_gdp_scripted_guis.txt")

# ---------------------------------------------------------------- 7. Automatic import (MD's trade screen + our block)
md_t = rd(MD / "interface/countrytradeview.gui")
my_t = rd(SRC / "interface/countrytradeview.gui")
a = '\t\tcheckBoxType = {\n\t\t\tname = "auto_import_checkbox"'
b = '\t\tcontainerWindowType = {\n\t\t\tname = "resources"'
i1, i2 = md_t.index(a), md_t.index(b)
j1 = my_t.index("\t\t# Realpolitik: automatic import, compact")
j2 = my_t.index(b)
md_t = md_t[:i1] + my_t[j1:j2] + md_t[i2:]
md_t = once(md_t, '\t\t\tname = "country_filters"\n\t\t\tposition = { x = 86 y = 335 }',
            '\t\t\tname = "country_filters"\n\t\t\tposition = { x = 196 y = 335 }', "filters x")
wr("interface/countrytradeview.gui", md_t)
for lang, ext in (("english", "english"), ("spanish", "spanish")):
    cp(f"localisation/{lang}/mdr_autoimport_l_{ext}.yml")

# ---------------------------------------------------------------- 8. Buildings (herramientas/nacho_edificios.py)
sys.path.insert(0, str(Path(__file__).resolve().parent))
H = dict(rd=rd, wr=wr, cp=cp, top_blocks=top_blocks, once=once, SRC=SRC, MD=MD, DEST=DEST)
import nacho_edificios
import nacho_disenio
import nacho_generales
nacho_edificios.run(H)

# ---------------------------------------------------------------- 10. State view: 10 x 10 building slots (two more rows)
t = rd(MD / "interface/countrystateview.gui")
N, T = chr(10), chr(9)
t = once(t, "position = { x=-416 y=-715}" + N + T*2 + "show_position = { x=-6 y =-715 }", "position = { x=-416 y=-771}" + N + T*2 + "show_position = { x=-6 y =-771 }", "state view position")
t = once(t, "size = { width=456 height=710 }", "size = { width=456 height=766 }", "state view size")
old = T*4 + 'name = "shared_slot_building_bg"' + N + T*4 + "position = { x = 8 y = 320 }" + N + T*4 + "size = { width = 440 height = 244 }"
t = once(t, old, old.replace("height = 244", "height = 300"), "slots box")
t = once(t, "position = { x = 14 y = 560 }", "position = { x = 14 y = 616 }", "province window")
wr("interface/countrystateview.gui", t)

# ---------------------------------------------------------------- 11. Naval production lines: background with room for the dockyards
t = rd(MD / "interface/countryproductionlineview.gui")
assert t.count("GFX_naval_production_item_bg_strip") == 3
wr("interface/countryproductionlineview.gui", t.replace("GFX_naval_production_item_bg_strip", "GFX_mdr_naval_production_item_bg_strip"))
cp("gfx/interface/mdr/mdr_naval_production_item_slots_strip.dds")
wr("interface/mdr_nacho_naval.gfx", """spriteTypes = {
	# Naval production line background: 10 frames, all with 3 rows of dockyard slots, since the lines take 25 to 50 dockyards
	# (zz_mdr_defines.lua) and the engine picks the frame by the line maximum.
	spriteType = {
		name = "GFX_mdr_naval_production_item_bg_strip"
		textureFile = "gfx/interface/mdr/mdr_naval_production_item_slots_strip.dds"
		effectFile = "gfx/FX/buttonstate_nodowneffect.lua"
		noOfFrames = 10
	}
}
""")

# ---------------------------------------------------------------- 9. Equipment designer fixes
for rel in ("interface/tank_designer_view.gui", "interface/plane_designer_view.gui", "interface/equipmentdesignerview.gui",
            "gfx/interface/equipmentdesigner/tanks/resources_bg.dds",
            "localisation/spanish/replace/replaced_from_vanilla_modifiers_l_spanish.yml"):
    cp(rel)

wr("interface/mdr_nacho.gfx", """spriteTypes = {
	# Politics view category icons: frames 1-6 from Millennium Dawn, 7 Politics, 8 Society and Information, 9 Defense Companies.
	spriteType = {
		name = "GFX_mdr_idea_categories"
		textureFile = "gfx/interface/mdr/mdr_idea_categories.dds"
		noOfFrames = 9
	}

	# Treaties tab of Millennium Dawn's International Systems window (interface/mdr_treaties.gui).
	spriteType = {
		name = "GFX_mdr_treaties_tab_off"
		textureFile = "gfx/interface/mdr/mdr_treaties_tab_off.dds"
	}

	spriteType = {
		name = "GFX_mdr_treaties_tab_on"
		textureFile = "gfx/interface/mdr/mdr_treaties_tab_on.dds"
	}
}
""")

nacho_disenio.run(H)
nacho_generales.run(H)

# ---------------------------------------------------------------- core: init, schedule, media law
core = rd(SRC / "common/scripted_effects/mdr_00_core.txt")
core_b = top_blocks(core)
wr("common/scripted_effects/mdr_00_core.txt", """# Realpolitik (nacho): start-up and schedule of the small version.
mdr_init_constants = {
	set_variable = { global.mdr_version = 1 }
	set_variable = { global.mdr_media_init = 1 }
	set_global_flag = mdr_core_init
	log = "[GetDateText]: MDR (nacho) core initialized, version [?global.mdr_version]"
}

# Once per week for the whole world.
mdr_weekly_global = {
	mdr_treaties_historical = yes
	# Kyoto opens with the game, Paris on 12 December 2015. Here they are only treaties (no climate system in this version).
	if = { limit = { NOT = { has_global_flag = mdr_kyoto_open } } set_global_flag = mdr_kyoto_open }
	if = { limit = { date > 2015.12.11 NOT = { has_global_flag = mdr_paris_open } } set_global_flag = mdr_paris_open }
}

""" + core_b["mdr_refresh_md_guis"] + "\n\n" + """# Runs once per country at game start (or on its first weekly tick for later tags).
mdr_country_init = {
	mdr_media_start_level = yes
	mdr_civil_laws_start = yes
	mdr_treaties_start = yes
	set_country_flag = mdr_country_init
	log = "[GetDateText]: [Root.GetName]: MDR country init, media level [?mdr_media_level]"
}

""" + core_b["mdr_media_set_level"] + "\n\n" + core_b["mdr_media_start_level"] + "\n\n" + core_b["mdr_media_realign"] + "\n")

wr("common/on_actions/mdr_on_actions.txt", """on_actions = {
	# on_startup has no scope of its own: scripted effects need a country, so the world-level setup runs inside one.
	on_startup = {
		effect = {
			random_country = {
				if = { limit = { NOT = { has_global_flag = mdr_core_init } }
					mdr_init_constants = yes
				}
				# Marks the historical treaty events dated before the start as done, so a later start date does not fire them all at once.
				set_temp_variable = { mdr_dis_mute = 1 }
				mdr_treaties_historical = yes
				set_temp_variable = { mdr_dis_mute = 0 }
			}
			every_country = {
				limit = { NOT = { has_country_flag = mdr_country_init } }
				mdr_country_init = yes
			}
			random_country = {
				mdr_refresh_md_guis = yes
				mdr_gdp_graph_heal = yes
			}
		}
	}

	# Players only: redraw Millennium Dawn's panels every day, so they never stay on raw text after loading a game.
	on_daily = {
		effect = {
			if = { limit = { is_ai = no }
				mdr_gdp_graph_heal = yes
				mdr_gdp_scale_heal = yes
				mdr_treaties_gui_daily = yes
				mdr_pow_slots_update = yes
			}
		}
	}

	# Fallback for saves started before the submod was enabled and for tags created later (civil wars, releases).
	on_weekly = {
		effect = {
			if = { limit = { NOT = { has_global_flag = mdr_core_init } }
				mdr_init_constants = yes
			}
			if = { limit = { NOT = { has_country_flag = mdr_country_init } }
				mdr_country_init = yes
			}
			mdr_media_realign = yes
			mdr_civil_laws_weekly = yes
			# Redraws Millennium Dawn's panels (they show raw text after loading a save until their counters change): weekly, players only.
			if = { limit = { is_ai = no } mdr_refresh_md_guis = yes }
			mdr_pow_weekly = yes

			# World-level checks, once per week for the whole game.
			if = { limit = { NOT = { has_global_flag = mdr_weekly_global } }
				set_global_flag = { flag = mdr_weekly_global days = 6 value = 1 }
				mdr_weekly_global = yes
			}
		}
	}

	# ROOT is the new controller, FROM the old one, FROM.FROM the state. A fallen capital or any state of some weight can bring in one
	# of the enemy's generals in the middle of the war (Realpolitik: 25% and over 1,200 thousand people; here 40% and over 400).
	on_state_control_changed = {
		effect = {
			if = {
				limit = {
					has_war_with = FROM
					FROM.FROM = {
						is_owned_by = FROM
						OR = {
							is_capital = yes
							check_variable = { state_population_k > 400 }
						}
					}
				}
				random = {
					chance = 40
					FROM = { mdr_pow_take_one = yes }
				}
			}
		}
	}

	# ROOT annexes FROM, which still has its generals when this fires.
	on_annex = {
		effect = {
			FROM = { mdr_pow_take_annexation = yes }
		}
	}

	# ROOT capitulated to FROM.
	on_capitulation = {
		effect = {
			set_country_flag = { flag = mdr_pow_lost_war days = 60 value = 1 }
			FROM = { country_event = { id = mdr_prisoners.2 } }
		}
	}

	# ROOT is the general, FROM the country that beat his division. Millennium Dawn's 00_on_actions.txt replaces the base game's, which
	# captured him here, so captured generals only exist with this.
	on_deployed_leader_defeated = {
		effect = {
			mdr_pow_take_in_battle = yes
		}
	}

	on_monthly = {
		effect = {
			mdr_treaties_monthly = yes
			# Universities and smart grids: once a month for everybody.
			mdr_buildings_weekly = yes
		}
	}
}
""")

wr("LEEME.md", """# Millennium Dawn: Realpolitik (solo para nacho)

Versión chica de Realpolitik con solo algunas piezas. Se activa en el lanzador con Millennium Dawn.
**No activarla junto con "Millennium Dawn: Realpolitik"**: comparten nombres (`mdr_`) y se pisan.
La carpeta se genera sola: `python herramientas/hacer_version_nacho.py` desde MD_Realismo. No editarla a mano.

1. Ley Economía Cerrada de MD: vende 0% de los recursos al mercado (antes 10%).
2. Mapa grande: Ártico (Rusia, norte de Canadá, Alaska, Groenlandia) y Antártida; colores de país y frontera que cambia con el zoom (el globo queda apagado).
3. Íconos de colores: botones de la barra superior y modos de mapa.
4. Leyes de Sociedad e Información: ley de medios, leyes civiles y edad de jubilación.
5. Pestaña de tratados internacionales (Kioto y París quedan como tratados sin efecto de clima).
6. Gráfico del PIB arreglado desde el primer clic.
7. Importación automática de la pantalla de comercio.
8. Edificios: planta de reciclaje, universidad regional, acería eléctrica, centro de datos y red inteligente (estatales), ninguno provincial. Además los edificios de MD gastan energía y trabajadores, como en Realpolitik.
9. Diseñador de tanques: cada país usa su propio dibujo de MD (antes casi todos usaban el ruso), los países que MD lista bajo otro tienen ventana, más la casilla extra de recursos y rótulos más cortos.
10. Traducción de MD al español (la tuya).
""")

# ---------------------------------------------------------------- Spanish translation of Millennium Dawn (the user's own)
for src in sorted((SRC / "localisation/spanish").rglob("*.yml")):
    if src.name.startswith("mdr_"):
        continue
    rel = str(src.relative_to(SRC)).replace("\\", "/")
    if not (DEST / rel).exists():
        cp(rel)

# MIO catalog and its organizations' traits, in Spanish (Millennium Dawn's Spanish file for them is still English)
wr("localisation/spanish/replace/mdr_nacho_mio_l_spanish.yml", rd(SRC / "herramientas/nacho_mio_es.yml"), bom=True)

for src in sorted((SRC / "localisation/english/replace").glob("replaced_from_*.yml")):
    cp(str(src.relative_to(SRC)).replace("\\", "/"))

# ---------------------------------------------------------------- localisation: only the keys these files use
TXT_EXT = (".txt", ".gui", ".gfx", ".lua", ".fxh")
tokens = set()
for p in DEST.rglob("*"):
    if p.is_file() and p.suffix in TXT_EXT:
        tokens.update(re.findall(r"[A-Za-z0-9_.\-']+", p.read_text(encoding="utf-8", errors="ignore")))

key_re = re.compile(r"^\s*([A-Za-z0-9_.\-']+):\d*\s+\"(.*)\"\s*(#.*)?$")
SUFFIX = re.compile(r"(_desc|_delayed|_tt|_title|_name|\.t|\.d|\.a|\.b|\.c|\.e|_effect|_ttdesc)$")


def keep(key):
    k = key
    while True:
        if k in tokens:
            return True
        n = SUFFIX.sub("", k)
        if n == k:
            return False
        k = n


def filter_loc(first):
    for lang in ("spanish", "english"):
        for src in sorted((SRC / f"localisation/{lang}").rglob("mdr_*.yml")):
            rel = str(src.relative_to(SRC)).replace("\\", "/")
            if src.name.startswith(("mdr_prisoners",)):
                continue
            if "mdr_arctic_map" in rel:
                if first:
                    cp(rel)
                continue
            lines = rd(src).split(chr(10))
            out = [lines[0]]
            for ln in lines[1:]:
                m = key_re.match(ln)
                if m and keep(m.group(1)):
                    out.append(ln)
                    if first:
                        tokens.update(re.findall(r"[$]([A-Za-z0-9_.\-']+)[$]", m.group(2)))
            if len(out) > 1:
                wr(rel, chr(10).join(out) + chr(10), bom=True)


filter_loc(True)
filter_loc(False)  # second pass picks up keys referenced with $KEY$ by the first one

# Translations of Millennium Dawn texts that MD leaves in English (COVID, welcome, designer cost labels, tooltips): the same lines as
# Realpolitik's replace file, without what belongs to systems this version lacks and without the Closed Economy rename.
DROP = ("md_closed_economy", "ADDITIONAL_EXPENSES_TOOLTIP", "PRODUCTION_MATERIALS_URANIUM", "VERSION_MD")
VERSIONS = {"spanish": [("VERSION_MD", "Millennium Dawn v2.0.3 DEV\\n§YRealpolitik (solo para nacho) v0.1.0 activado§!"),
                        ("VERSION_MD_LOADING", "Versión: v2.0.3 DEV · Realpolitik (solo para nacho) v0.1.0")],
            "english": [("VERSION_MD", "Millennium Dawn v2.0.3 DEV\\n§YRealpolitik (nacho only) v0.1.0 enabled§!"),
                        ("VERSION_MD_LOADING", "Version: v2.0.3 DEV · Realpolitik (nacho only) v0.1.0")]}
for lang in ("spanish", "english"):
    src = rd(SRC / f"localisation/{lang}/replace/mdr_replace_l_{lang}.yml").split(chr(10))
    keep = [l for l in src[1:] if not l.strip().startswith(DROP)]
    out = [src[0]] + [" %s: \"%s\"" % kv for kv in VERSIONS[lang]] + keep
    wr(f"localisation/{lang}/replace/mdr_replace_l_{lang}.yml", chr(10).join(out), bom=True)

# The treaties panel text talks about climate; this version has no climate system.
for lang, cut in (("spanish", (" Los climáticos bajan las emisiones y cuestan dinero a los países ricos.", "\\nCalentamiento global: §R+[?global.mdr_warming|2] °C§!")),
                  ("english", (" Climate treaties cut emissions and cost rich countries money.", "\\nGlobal warming: §R+[?global.mdr_warming|2] °C§!"))):
    f = DEST / f"localisation/{lang}/mdr_phase7_l_{lang}.yml"
    s = f.read_text(encoding="utf-8")
    for c in cut:
        assert c in s, c
        s = s.replace(c, "")
    f.write_text(s, encoding="utf-8", newline=chr(10))

print("built", DEST)
