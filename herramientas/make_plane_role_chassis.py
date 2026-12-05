#!/usr/bin/env python3
"""Gives the three large-airframe roles (AWACS, air transport, maritime patrol) their own automatic base hulls.

MD builds them with duplicate_archetypes in MD_x_plane_airframes.txt. Here they are written out by hand, as copies of
our MD_plane_airframes.txt large_plane_airframe block and its hulls 0..6, each hull with an explicit
derived_variant_name and its own picture, and common/units/equipment/MD_x_plane_airframes.txt (copy of MD's) loses
those three duplicate entries. Same method as make_tank_role_chassis.py. Gunship, CAS, fighters and interceptors are untouched (the strategic bomber hull keeps its gunship pieces).
Run again after every Millennium Dawn update (after refreshing MD_plane_airframes.txt).

Usage: python herramientas/make_plane_role_chassis.py [path to Millennium-Dawn folder]
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(HERE)
MD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(MOD), "Millennium-Dawn-2.0.3")
EQ = os.path.join("common", "units", "equipment")
AIRFRAMES = os.path.join(MOD, EQ, "MD_plane_airframes.txt")
X_SRC = os.path.join(MD, EQ, "MD_x_plane_airframes.txt")
X_OUT = os.path.join(MOD, EQ, "MD_x_plane_airframes.txt")
OUT = os.path.join(MOD, EQ, "MD_plane_airframes_roles.txt")

# role archetype -> (type, icon frame, stats set by MD's for_each, short name for derived variants)
ROLES = {
    "large_plane_maritime_patrol_airframe": ("naval_bomber", 11, {"air_superiority": 0.25, "naval_strike_attack": 3}, "maritime_patrol"),
    "large_plane_awacs_airframe": ("scout_plane", 10, {"air_superiority": 5, "air_bombing": 0}, "awacs"),
    "large_plane_air_transport_airframe": ("suicide", 12, {"air_superiority": 0, "air_bombing": 0}, "air_transport"),
}
BASE = "large_plane_airframe"
# main weapon slot categories per role: the role comes from its hull, so a hull only takes its own module
MAIN_CATS = {
    "large_plane_maritime_patrol_airframe": ["plane_heavy_nav_weapons"],
    "large_plane_awacs_airframe": ["plane_awacs_module"],
    "large_plane_air_transport_airframe": ["plane_heavy_modules"],
}
# the generic large hull (strategic bomber, keeps its gunship pieces) loses those three, so an AWACS radar etc. needs the role hull
GENERIC_DROP = ("plane_heavy_modules", "plane_heavy_nav_weapons", "plane_awacs_module")
# Every module that adds an equipment type (add_equipment_type) changes the design type when it sits in ANY slot, so the
# auxiliary slots of a role hull take only its own module category, and recon/TGP (adds scout_plane) is dropped for the
# non-AWACS roles. Otherwise a bomb bay or a transport bay turned an AWACS design into a bomber, etc.
AUX_OWN = {
    # bomb bay and multipurpose hardpoints too: MD's own Tu-142 design carries a bomb bay in an auxiliary slot
    "large_plane_maritime_patrol_airframe": ["plane_heavy_nav_weapons", "plane_bomb_bay"],
    "large_plane_awacs_airframe": [],
    "large_plane_air_transport_airframe": ["plane_heavy_modules"],
}
SPECIAL_DROP = {
    "large_plane_maritime_patrol_airframe": ("plane_recon_tgp_systems",),
    "large_plane_awacs_airframe": (),
    "large_plane_air_transport_airframe": ("plane_recon_tgp_systems",),
}
TECH_SRC = os.path.join(MD, "common", "technologies", "BBA_aircraft.txt")
TECH_OUT = os.path.join(MOD, "common", "technologies", "BBA_aircraft.txt")


def main_slot_span(b):
    m = re.search(r"fixed_main_weapon_slot = \{\n.*?allowed_module_categories = \{\n(.*?)\n\t+\}", b, re.S)
    return m.start(1), m.end(1)


SLOT = r"(\t\t\t(?:fixed_gun_slot|fixed_auxiliary_weapon_slot_\d|special_slot_type_\d) = \{\n\t+required = \w+\n\t+allowed_module_categories = \{\n)(.*?)(\n\t+\})"
MD_AIRFRAMES = os.path.join(MD, EQ, "MD_plane_airframes.txt")


def md_block(name):
    t = open(MD_AIRFRAMES, encoding="utf-8-sig").read()
    return block(t, name)


def restore_slots(b, src):
    """The type of a design comes from its main weapon slot (type_override), so only that slot is locked per role:
    gun, auxiliary and special slots keep MD's own categories (premade MD designs, e.g. a Tu-160 with CAS hardpoints, stay valid)."""
    own = {}
    for m in re.finditer(r"\t\t\t(\w+) = \{\n\t+required = \w+\n\t+allowed_module_categories = \{\n(.*?)\n\t+\}", src, re.S):
        own[m.group(1)] = m.group(2)

    def sub(m):
        name = re.match(r"\t\t\t(\w+)", m.group(1)).group(1)
        return m.group(1) + own.get(name, m.group(2)) + m.group(3)

    return re.sub(SLOT, sub, b, flags=re.S)


def restrict_slots(b, role, src=None):
    def lines(cats):
        return "\n".join("\t\t\t\t\t" + c for c in cats)

    head = r"(\t\t\t%s = \{\n\t+required = \w+\n\t+allowed_module_categories = \{\n)(.*?)(\n\t+\})"
    b = re.sub(head % "fixed_main_weapon_slot", lambda m: m.group(1) + lines(MAIN_CATS[role]) + m.group(3), b, count=1, flags=re.S)
    if src:
        b = restore_slots(b, src)
    return b


def block(text, name):
    m = re.search(r"^\t%s = \{\n" % re.escape(name), text, re.M)
    if not m:
        raise SystemExit("missing block " + name)
    end = text.index("\n\t}\n", m.end()) + 4
    return text[m.start():end]


def set_stat(b, stat, value, anchor):
    """Set a top-level stat of a block, replacing it or adding it after the anchor line."""
    pat = re.compile(r"^\t\t%s = [^\n]*$" % stat, re.M)
    line = "\t\t%s = %s" % (stat, value)
    if pat.search(b):
        return pat.sub(line, b, count=1)
    return re.sub(r"^(\t\t%s[^\n]*)$" % anchor, lambda m: m.group(1) + "\n" + line, b, count=1, flags=re.M)


LOC_ES = {"large_plane_maritime_patrol_airframe": "Aviones de patrulla naval", "large_plane_awacs_airframe": "AWACS",
          "large_plane_air_transport_airframe": "Aviones de carga pesada"}
LOC_EN = {"large_plane_maritime_patrol_airframe": "Maritime Patrol Aircraft", "large_plane_awacs_airframe": "AWACS",
          "large_plane_air_transport_airframe": "Heavy Lift Aircraft"}
ORD_ES = ["", "3ra", "4ta", "5ta", "6ta", "7ma", "8va"]
ORD_EN = ["", "3rd", "4th", "5th", "6th", "7th", "8th"]


def scope_blocks(t):
    """Yield (scope, body) of every top-level scope (default, continent or tag) of a graphic_db file."""
    for m in re.finditer(r"^(\w+) = \{\n", t, re.M):
        e = t.find("\n}", m.end())
        yield m.group(1), t[m.end():e + 1 if e >= 0 else len(t)]


# Preferred production icon per role and generation (MD's own textures): military-looking, with a visible radar disc
PREFER = {
    "large_plane_awacs_airframe": {0: "SOV/AIR/Tu-126", 1: "SOV/AIR/Tu-126", 2: "USA/AIR/E-3A", 3: "USA/AIR/E-3A",
                                   4: "CHI/AIR/KJ-2000"},
    "large_plane_maritime_patrol_airframe": {0: "SOV/AIR/Il-38", 1: "SOV/AIR/Il-38", 2: "USA/AIR/P-3C", 3: "USA/AIR/P-3C",
                                             4: "SOV/AIR/Tu-142"},
}


def write_db_and_loc():
    """Production rows and the designer name the derived hull (large_plane_<role>_equipment_N), which MD never keyed:
    copy MD's icon/3D pools of each role hull under that name, in every scope, and give it a generic name."""
    dbdir = os.path.join(MD, "gfx", "interface", "equipmentdesigner", "graphic_db")
    scopes = {}
    icons = {}
    for fn in sorted(os.listdir(dbdir)):
        if "plane" not in fn or not fn.endswith(".txt"):
            continue
        t = open(os.path.join(dbdir, fn), encoding="utf-8-sig").read()
        for scope, body in scope_blocks(t):
            for km in re.finditer(r"^\t(large_plane_(?:awacs|air_transport|maritime_patrol)_airframe_\d) = \{\n", body, re.M):
                e = body.index("\n\t}\n", km.end()) + 3
                hull = km.group(1)
                role, n = hull.rsplit("_", 1)
                name = "large_plane_%s_equipment_%s" % (ROLES[role][3], n)
                if scope == "default":
                    icons.setdefault(hull, []).extend(re.findall(r'"(gfx/interface/technologies/[^"]+\.dds)"', body[km.end():e]))
                scopes.setdefault(scope, []).append("\t%s = {\n%s\n\t}" % (name, body[km.end():e - 2].rstrip("\n")))
                # same pools under the hull's own name, heavier than MD's, so the research tooltip picks them too
                heavy = body[km.end():e - 2].rstrip("\n").replace("pool = {", "pool = {\n\t\t\tweight = 50")
                scopes.setdefault(scope, []).append("\t%s = {\n%s\n\t}" % (hull, heavy))
    out = []
    for scope, blocks in scopes.items():
        out += ["%s = {" % scope] + blocks + ["}"]
    path = os.path.join(MOD, "gfx", "interface", "equipmentdesigner", "graphic_db", "zz_mdr_plane_role_hulls.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    # the hull's own sprite (GFX_<hull>_medium), one per generation, from MD's own textures of that hull
    g = ["spriteTypes = {"]
    for role in ROLES:
        for n in range(7):
            tex = [t for t in (icons.get("%s_%d" % (role, n)) or icons.get("%s_1" % role, [])) if os.path.exists(os.path.join(MD, t))]
            pref = PREFER.get(role, {}).get(n)
            if pref and os.path.exists(os.path.join(MD, "gfx/interface/technologies", pref + ".dds")):
                tex = ["gfx/interface/technologies/%s.dds" % pref]
            if tex:
                g += ["	spriteType = {", '		name = "GFX_%s_%d_medium"' % (role, n), '		texturefile = "%s"' % tex[0], "	}"]
    g.append("}")
    # "zz_" so it loads after MD's mdult_air_bba.gfx, which defines the same sprite names (the last one loaded wins)
    old = os.path.join(MOD, "interface", "mdr_plane_role_icons.gfx")
    if os.path.exists(old):
        os.remove(old)
    with open(os.path.join(MOD, "interface", "zz_mdr_plane_role_icons.gfx"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(g) + "\n")
    for lang, names, ords, fmt in (("spanish", LOC_ES, ORD_ES, "{o} Generación de {n}"), ("english", LOC_EN, ORD_EN, "{o} Gen {n}")):
        lines = ["l_%s:" % lang]
        for role, (_, _, _, short) in ROLES.items():
            for n in range(1, 7):
                lines.append(' large_plane_%s_equipment_%d: "%s"' % (short, n, fmt.format(o=ords[n], n=names[role])))
        with open(os.path.join(MOD, "localisation", lang, "mdr_plane_roles_l_%s.yml" % lang), "w", encoding="utf-8-sig", newline="\n") as f:
            f.write("\n".join(lines) + "\n")


def main():
    text = open(AIRFRAMES, encoding="utf-8-sig").read()
    arch = block(text, BASE)
    kids = [block(text, "%s_%d" % (BASE, g)) for g in range(7)]
    out = ["# Generated by herramientas/make_plane_role_chassis.py. Do not edit by hand.",
           "# AWACS, air transport and maritime patrol hulls written out so each gets an automatic base hull.",
           "equipments = {"]
    for role, (typ, frame, stats, short) in ROLES.items():
        a = arch.replace("\t%s = {" % BASE, "\t%s = {" % role, 1)
        a = a.replace("picture = archetype_strat_bomber_equipment", "picture = %s_3" % role, 1)
        a = re.sub(r"^\t\ttype = strategic_bomber$", "\t\ttype = %s" % typ, a, count=1, flags=re.M)
        a = re.sub(r"air_map_icon_frame = \d+", "air_map_icon_frame = %d" % frame, a, count=1)
        a = re.sub(r"interface_overview_category_index = \d+", "interface_overview_category_index = 7", a, count=1)
        for st, v in stats.items():
            a = set_stat(a, st, v, "reliability")
        i, j = main_slot_span(a)
        a = a[:i] + "\n".join("\t\t\t\t\t" + c for c in MAIN_CATS[role]) + a[j:]
        a = restrict_slots(a, role, md_block(BASE))
        out.append(a.rstrip("\n"))
        out.append("")
        for g, k in enumerate(kids):
            b = k.replace("\t%s_%d = {" % (BASE, g), "\t%s_%d = {" % (role, g), 1)
            if g:
                b = re.sub(r"derived_variant_name = \w+", "derived_variant_name = large_plane_%s_equipment_%d" % (short, g), b, count=1)
            b = re.sub(r"archetype = %s\b" % BASE, "archetype = %s\n\t\tpicture = %s_%d" % (role, role, g), b, count=1)
            b = re.sub(r"parent = %s_(\d+)" % BASE, lambda m: "parent = %s_%s" % (role, m.group(1)), b, count=1)
            for st, v in stats.items():
                b = set_stat(b, st, v, "archetype")
            b = restrict_slots(b, role, md_block("%s_%d" % (BASE, g))) if "module_slots = {" in b else b
            out.append(b.rstrip("\n"))
            out.append("")
    out.append("}")
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")

    # generic large hull (archetype AND its hulls 0..6, which carry their own slots): main slot loses the role-only
    # modules and the auxiliary slots lose every other role's weapon category (idempotent)
    for name in [BASE] + ["%s_%d" % (BASE, g) for g in range(7)]:
        g = re.search(r"^\t%s = \{\n" % name, text, re.M)
        gend = text.index("\n\t}\n", g.end())
        gb = text[g.start():gend]
        if "module_slots = {" in gb:
            # main slot = MD's own list minus the three role-only categories (gunship pieces stay)
            mi, mj = main_slot_span(md_block(name))
            keep = [ln for ln in md_block(name)[mi:mj].split("\n") if ln.strip() not in GENERIC_DROP]
            i, j = main_slot_span(gb)
            gb = gb[:i] + "\n".join(keep) + gb[j:]
            gb = restore_slots(gb, md_block(name))
            text = text[:g.start()] + gb + text[gend:]
    with open(AIRFRAMES, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # techs unlock the role hulls together with the generic one
    t = open(TECH_SRC, encoding="utf-8-sig").read()

    def add(m):
        n = m.group(1)
        return "enable_equipments = { large_plane_airframe_%s %s }" % (n, " ".join("%s_%s" % (r, n) for r in ROLES))

    t, cnt = re.subn(r"enable_equipments = \{ large_plane_airframe_(\d) \}", add, t)
    if cnt != 6:
        raise SystemExit("expected 6 large airframe techs, found %d" % cnt)
    with open(TECH_OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)

    x = open(X_SRC, encoding="utf-8-sig").read()
    for role in ROLES:
        m = re.search(r"\t#[^\n]*\n\t%s = \{\n.*?\n\t\}\n" % role, x, re.S)
        if not m:
            raise SystemExit("missing duplicate entry " + role)
        x = x[:m.start()] + x[m.end():]
    with open(X_OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(x)
    write_db_and_loc()
    print("wrote", OUT, "and", X_OUT)


main()
