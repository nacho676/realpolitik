#!/usr/bin/env python3
"""Gives the transport helicopter its own automatic base hulls in production, like the tank and large-plane roles.

MD makes the transport helicopter hull (heavy_tank_amphibious_chassis) with a duplicate_archetypes entry of
heavy_tank_chassis plus a for_each `variant_name`, and only the attack helicopter hull (heavy_tank_chassis_N, with an
explicit derived_variant_name) shows up as a base hull. Here the transport hull is written out by hand, as a copy of our
MD_tank_chassis.txt heavy_tank_chassis block and its hulls 0..7, each hull with an explicit derived_variant_name; and
common/units/equipment/MD_x_tank_chassis.txt (the copy that make_tank_role_chassis.py writes) loses that duplicate entry.
Hull stats, research and costs are not touched: transport_helicopter_1..7 keep their archetype name and parents.
The engine modules do change (patch_engines): +2.4% speed per generation and a more reliable piston engine.
Run it AFTER make_tank_role_chassis.py, and again after every Millennium Dawn update.

Usage: python herramientas/make_heli_role_chassis.py [path to Millennium-Dawn folder]
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(HERE)
MD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(MOD), "Millennium-Dawn-2.0.3")
EQ = os.path.join("common", "units", "equipment")
CHASSIS = os.path.join(MOD, EQ, "MD_tank_chassis.txt")
X_OUT = os.path.join(MOD, EQ, "MD_x_tank_chassis.txt")
OUT = os.path.join(MOD, EQ, "MD_tank_chassis_heli_roles.txt")  # loads after MD_tank_chassis.txt, before MD_x_tank_chassis.txt
DB_SRC = os.path.join(MD, "gfx", "interface", "equipmentdesigner", "graphic_db", "00_helicopter_icons.txt")
DB_OUT = os.path.join(MOD, "gfx", "interface", "equipmentdesigner", "graphic_db", "zz_mdr_heli_hulls.txt")

ROLE = "heavy_tank_amphibious_chassis"  # transport helicopter (name kept: MD's units and AI templates use it)
BASE = "heavy_tank_chassis"  # attack helicopter hulls, left as MD has them
TAGS = "armor amphibious"
GENS = range(8)
# Layout categories are listed in the hull's helicopter_body_layout slot (MD leaves it empty and lets the chassis modules add them,
# which can not be told apart per hull). The chassis modules lose their layout list, each hull lists its own.
ATTACK_LAYOUTS = ["light_gunship_layout", "gunship_layout"]
TRANSPORT_LAYOUTS = ["transport_layout", "gunship_transport_layout", "heavy_transport_layout"]
# [^{}]*: never past this slot's own list (an empty list used to swallow the next slot, chassis_type_slot, on hulls 4 to 7)


# Transport hulls also list the core slots themselves (the same lists as the medium chassis module), so engine, armor, nose gun
# and mast are never empty even if the chassis module is not what feeds them; the attack hulls keep MD's behaviour.
TRANSPORT_CORE = {
    "nose_gun_type_slot": ["helicopter_light_nose_gun", "helicopter_medium_nose_gun", "helicopter_heavy_nose_gun"],
    "engine_type_slot": ["helicopter_turbine_engine_type", "helicopter_piston_engine_type", "helicopter_coaxial_engine_type",
                         "helicopter_hover_engine_type", "helicopter_twin_engine_type"],
    "armor_type_slot": ["helicopter_armor_type_light", "helicopter_armor_type"],
    "top_mount_type_slot": ["helicopter_mast_mounted_camera", "helicopter_mast_mounted_radar"],
}


def set_slot(text, slot, cats):
    """Replace the category list of a hull slot (any comments inside the old list go with it)."""
    # [^{}]* keeps the match inside this slot's own list (empty lists and comments included)
    rx = re.compile(r"(\b%s = \{\n\t+required = (?:yes|no)\n\t+allowed_module_categories = \{)([^{}]*)(\}\n\t+\})" % slot)
    body = "\n" + "\n".join("\t\t\t\t\t" + c for c in cats) + "\n\t\t\t\t"
    return rx.sub(lambda m: m.group(1) + body + m.group(3), text)


def set_layouts(text, cats):
    return set_slot(text, "helicopter_body_layout", cats)


def block(text, name):
    m = re.search(r"^\t%s = \{\n" % re.escape(name), text, re.M)
    if not m:
        raise SystemExit("missing block " + name)
    end = text.index("\n\t}\n", m.end()) + 4
    return text[m.start():end]


# hull N -> sprite of the transport helicopter of the closest earlier year (MD's own GFX_transport_helicopter_N_medium textures)
ICON_TEX = ["UH-1D", "UH-1D", "CV-22B", "SB-1_A1", "HX-20", "CH-94", "CH-94", "Caesar_A1"]
ICONS = os.path.join(MOD, "interface", "zz_mdr_heli_role_icons.gfx")  # zz_: loads after MD's sprite files
MODULES = os.path.join(MOD, EQ, "modules", "MD_helicopter_modules.txt")
MD_MODULES = os.path.join(MD, EQ, "modules", "MD_helicopter_modules.txt")
ENGINE_SPEED_PER_GEN = 0.024
PISTON_RELIABILITY = -0.13  # MD: -0.2
JAP_SRC = os.path.join(MD, "interface", "equipmentdesigner", "tanks", "tank_chassis_heavy_tank_amphibious_jap.gui")
JAP_OUT = os.path.join(MOD, "interface", "equipmentdesigner", "tanks", "tank_chassis_heavy_tank_amphibious_jap.gui")


def write_icons():
    g = ["spriteTypes = {"]
    for n, tex in enumerate(ICON_TEX):
        g += ["\tspriteType = {", '\t\tname = "GFX_%s_%d_medium"' % (ROLE, n),
              '\t\ttexturefile = "gfx/interface/technologies/USA/HELI/%s.dds"' % tex, "\t}"]
    g.append("}")
    with open(ICONS, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(g) + "\n")


def patch_modules():
    """Attack layouts refuse amphibious (transport) designs; the armed-transport layout leaves the medium chassis.
    Transport layouts already need amphibious in MD, so an attack hull can not take them. Idempotent."""
    t = open(MODULES, encoding="utf-8-sig").read()
    for layout in ("gunship_layout", "light_gunship_layout"):
        m = re.search(r"^\t%s = \{\n.*?\n\t\}\n" % layout, t, re.M | re.S)
        if not m:
            raise SystemExit("missing layout " + layout)
        blk = m.group(0)
        if "forbid_equipment_type" not in blk:
            nb = blk.replace("\t\tsfx = sfx_ui_sd_module_engine\n", "\t\tsfx = sfx_ui_sd_module_engine\n\n\t\t# transport helicopters (amphibious) can not mount attack layouts\n\t\tforbid_equipment_type = {\n\t\t\tamphibious\n\t\t}\n", 1)
            if nb == blk:
                raise SystemExit("sfx line not found in " + layout)
            t = t.replace(blk, nb, 1)
    # the light and medium chassis no longer add layouts (the hulls list them, see ATTACK_LAYOUTS / TRANSPORT_LAYOUTS)
    for chassis in ("helicopter_light_chassis", "helicopter_medium_chassis"):
        m = re.search(r"^\t%s = \{\n.*?\n\t\}\n" % chassis, t, re.M | re.S)
        if not m:
            raise SystemExit("missing chassis " + chassis)
        nb = re.sub(r"^\t\t\thelicopter_body_layout = \{[^}]*\}\n", "", m.group(0), flags=re.M)
        t = t.replace(m.group(0), nb, 1)
    with open(MODULES, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)


def patch_engines():
    """Every helicopter engine gets +2.4% speed per generation over MD's value (gen 1 unchanged), and the cheap piston
    engine loses less reliability. Both are computed from MD's file, never from ours, so running it again adds nothing."""
    md = open(MD_MODULES, encoding="utf-8-sig").read()
    t = open(MODULES, encoding="utf-8-sig").read()
    rx = re.compile(r"^\t(helicopter_(?:module_)?(turbine|piston|coaxial|twin|hover)_engine_gen(\d))\s*=\s*\{.*?^\t\}", re.M | re.S)
    speed = re.compile(r"(\bmaximum_speed\s*=\s*)(-?[\d.]+)")
    reliability = re.compile(r"(\breliability\s*=\s*)(-?[\d.]+)")
    ours = {m.group(1): m.group(0) for m in rx.finditer(t)}
    done = 0
    for m in rx.finditer(md):
        name, kind, gen = m.group(1), m.group(2), int(m.group(3))
        values = speed.findall(m.group(0))
        if name not in ours or len(values) != 1:
            raise SystemExit("unexpected engine module " + name)
        value = round(float(values[0][1]) * (1 + ENGINE_SPEED_PER_GEN * (gen - 1)), 1)
        new, n = speed.subn(lambda s: s.group(1) + "%g" % value, ours[name])
        if kind == "piston":
            new, r = reliability.subn(lambda s: s.group(1) + str(PISTON_RELIABILITY), new)
            n = min(n, r)
        if n != 1:
            raise SystemExit("stat not found in " + name)
        t = t.replace(ours[name], new, 1)
        done += 1
    if done != len(ours) or not done:
        raise SystemExit("engine modules do not match MD's")
    with open(MODULES, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)
    return done


def copy_sov_blueprint():
    """MD has no blueprint window for the Russian transport helicopter (heavy_tank_amphibious_chassis_sov): the designer then
    falls back to a tank. Copy of the attack helicopter one (heavy_tank_chassis_sov) under the missing name."""
    src = os.path.join(MD, "interface", "equipmentdesigner", "tanks", "tank_chassis_heavy_tank_sov.gui")
    out = os.path.join(MOD, "interface", "equipmentdesigner", "tanks", "tank_chassis_heavy_tank_amphibious_sov.gui")
    t = open(src, encoding="utf-8-sig").read()
    if "equipment_designer_heavy_tank_chassis_sov" not in t:
        raise SystemExit("unexpected window name in " + src)
    t = t.replace("equipment_designer_heavy_tank_chassis_sov", "equipment_designer_heavy_tank_amphibious_chassis_sov")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)


def copy_jap_blueprint():
    """MD's Japanese transport helicopter blueprint window draws a tank (GFX_TC_heavy_tank_chassis_jap)."""
    t = open(JAP_SRC, encoding="utf-8-sig").read()
    t = t.replace("GFX_TC_heavy_tank_chassis_jap", "GFX_TC_attack_helicopter_airframe")
    os.makedirs(os.path.dirname(JAP_OUT), exist_ok=True)
    with open(JAP_OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)


def main():
    text = open(CHASSIS, encoding="utf-8-sig").read()
    text = set_layouts(text, ATTACK_LAYOUTS)  # attack hulls (archetype and hulls 1..7) list their own layouts
    with open(CHASSIS, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    ttext = set_layouts(text, TRANSPORT_LAYOUTS)
    for slot, cats in TRANSPORT_CORE.items():
        ttext = set_slot(ttext, slot, cats)
    arch = block(ttext, BASE)
    kids = [block(ttext, "%s_%d" % (BASE, g)) for g in GENS]
    out = ["# Generated by herramientas/make_heli_role_chassis.py. Do not edit by hand.",
           "# Transport helicopter hulls written out like the attack helicopter hulls so they get automatic base hulls in production.",
           "equipments = {"]
    a = arch.replace("\t%s = {" % BASE, "\t%s = {" % ROLE, 1)
    a = re.sub(r"type = armor\b", "type = { %s }" % TAGS, a, count=1)
    # production list and research tooltip draw the hull's picture (GFX_<picture>_medium): a transport helicopter, not the tank one
    a = a.replace("picture = archetype_modern_tank_equipment", "picture = %s_3" % ROLE, 1)
    out.append(a.rstrip("\n"))
    out.append("")
    for g, k in enumerate(kids):
        b = k.replace("\t%s_%d = {" % (BASE, g), "\t%s_%d = {" % (ROLE, g), 1)
        b = re.sub(r"derived_variant_name = \w+", "derived_variant_name = %s_%d" % (ROLE.replace("chassis", "equipment"), g), b, count=1)
        b = re.sub(r"archetype = %s\b" % BASE, "archetype = %s" % ROLE, b, count=1)
        b = re.sub(r"parent = %s_(\d+)" % BASE, lambda m: "parent = %s_%s" % (ROLE, m.group(1)), b, count=1)
        b = b.replace("\t\tarchetype = %s\n" % ROLE, "\t\tarchetype = %s\n\t\tpicture = %s_%d\n" % (ROLE, ROLE, g), 1)
        # abbreviations must stay unique
        b = re.sub(r'abbreviation = "ahh(\d)"', r'abbreviation = "ath\1"', b, count=1)
        out.append(b.rstrip("\n"))
        out.append("")
    out.append("}")
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")

    x = open(X_OUT, encoding="utf-8-sig").read()
    m = re.search(r"\t#[^\n]*\n\t%s = \{\n.*?\n\t\}\n" % ROLE, x, re.S)
    if m:
        x = x[:m.start()] + x[m.end():]
        with open(X_OUT, "w", encoding="utf-8", newline="\n") as f:
            f.write(x)
    elif ROLE + " = {" in x:
        raise SystemExit("duplicate entry found but not matched")

    # designer/tooltip pools: MD's own transport pools, also under the derived base-hull name and (heavier) the hull name
    t = open(DB_SRC, encoding="utf-8-sig").read()
    pools = {}
    for g in GENS:
        mm = re.search(r"^\t%s_%d = \{\n" % (ROLE, g), t, re.M)
        if mm:
            e = t.index("\n\t}\n", mm.end()) + 3
            pools[g] = t[mm.end():e - 2]
    d = ["default = {"]
    for g, src in sorted(pools.items()):
        heavy = src.replace("pool = {", "pool = {\n\t\t\tweight = 50", 1)
        d += ["\t%s_%d = {" % (ROLE, g), heavy.rstrip("\n"), "\t}"]
    d.append("}")
    os.makedirs(os.path.dirname(DB_OUT), exist_ok=True)
    with open(DB_OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(d) + "\n")
    write_icons()
    patch_modules()
    print("engines patched:", patch_engines())
    copy_jap_blueprint()
    copy_sov_blueprint()
    print("wrote", OUT, DB_OUT, "and updated", X_OUT, "pools:", sorted(pools))


main()
