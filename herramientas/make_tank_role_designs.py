#!/usr/bin/env python3
"""Builds common/scripted_effects/mdr_tank_designs.txt.

Millennium Dawn's unified designer only lists the main battle tank hull in production; the other roles
(light tank, IFV, APC, SPG, SPAA, MLRS) show up only after the player saves a design. This script reads
Millennium Dawn's own generic AI designs (common/ai_equipment/generic_tank.txt) and writes one starter
design per role and hull generation, created for players when the matching tech (mbt_tech, mbt_tech_1...)
is known. Run again after every Millennium Dawn update.

Usage: python herramientas/make_tank_role_designs.py [path to Millennium-Dawn folder]
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(HERE)
MD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(MOD), "Millennium-Dawn-2.0.3")
SRC = os.path.join(MD, "common", "ai_equipment", "generic_tank.txt")
OUT = os.path.join(MOD, "common", "scripted_effects", "mdr_tank_designs.txt")

# generic AI block -> role key used in the chassis name (medium_tank_<role>_chassis_N)
ROLES = {
    "generic_light_tanks": "destroyer",
    "generic_ifv": "flame",
    "generic_apc": "amphibious",
    "generic_artillery": "artillery",
    "generic_aa": "aa",
    "generic_mlrs": "rocket",
}
MAX_GEN = 4  # MD's generic designs stop at chassis 4
# False: empty hulls, like the MBT base hull (with True the game lists them as already saved designs).
WITH_MODULES = False
# A hull with no pieces counts as a main battle tank, so the game flags it as unable to do its role (light tank,
# SPAA...): the role comes from its pieces. Each hull gets only the piece that defines its role.
# Required modules (engine, battle station, ammo) must match the armament, or the game fills them with chassis
# defaults that clash with it ("Invalid module setup"); they come from MD's own AI design of that role.
ROLE_SLOTS = ("main_armament_slot", "engine_type_slot", "special_type_slot_4", "ammunition_load_slot")
# Same defaults as the MBT hull (torsion bar suspension, welded turret, manual loader), valid for every role.
MBT_DEFAULTS = [("suspension_type_slot", "tank_torsion_bar_suspension_medium"),
                ("turret_type_slot", "tank_base_tank_turret"),
                ("reload_type_slot", "manual_loading")]
# create_equipment_variant takes a literal name, not a localisation key.
NAMES = {"destroyer": "Light Tank", "flame": "IFV", "amphibious": "APC",
         "artillery": "SPG", "aa": "SPAA", "rocket": "MLRS"}

NAME_RE = re.compile(r"\s*(?:#[^\n]*\n\s*)*([A-Za-z0-9_]+)\s*=\s*\{")
SLOT_RE = re.compile(r"\s*([A-Za-z0-9_]+)\s*=\s*")
WORD_RE = re.compile(r"[A-Za-z0-9_]+")


def block_at(text, start):
    """Text between the brace that opens at `start` and its match."""
    depth = 0
    for i in range(start, len(text)):
        c = text[i]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1:i]
    raise ValueError("unbalanced braces")


def load_catalogue():
    """Module names, and category -> modules in file order (earliest generation first)."""
    names, cats = set(), {}
    mdir = os.path.join(MD, "common", "units", "equipment", "modules")
    for fn in sorted(os.listdir(mdir)):
        if not fn.endswith(".txt"):
            continue
        txt = open(os.path.join(mdir, fn), encoding="utf-8-sig").read()
        for em in re.finditer(r"equipment_modules = \{", txt):
            body = block_at(txt, em.end() - 1)
            pos = 0
            while True:
                m = NAME_RE.match(body, pos)
                if not m:
                    break
                inner = block_at(body, m.end() - 1)
                pos = m.end() + len(inner) + 1
                names.add(m.group(1))
                c = re.search(r"\bcategory = (\w+)", inner)
                if c:
                    cats.setdefault(c.group(1), []).append(m.group(1))
    return names, cats


def parse_modules(body):
    """Slot -> module. `empty` slots are dropped; any_of lists take their last (lowest) entry."""
    mods = []
    pos = 0
    while pos < len(body):
        m = SLOT_RE.match(body, pos)
        if not m:
            break
        slot = m.group(1)
        pos = m.end()
        if body[pos] == "{":
            inner = block_at(body, pos)
            pos += len(inner) + 2
            ao = re.search(r"any_of\s*=\s*\{([^}]*)\}", inner)
            choice = ao.group(1).split()[-1] if ao else None
        else:
            m2 = WORD_RE.match(body, pos)
            choice = m2.group(0)
            pos = m2.end()
        if choice and choice != "empty":
            mods.append((slot, choice))
    return mods


def main():
    text = open(SRC, encoding="utf-8-sig").read()
    names, cats = load_catalogue()
    unresolved = set()
    designs = {}  # (role, gen) -> (type, modules)
    for key, role in ROLES.items():
        m = re.search(r"^%s = \{" % key, text, re.M)
        if not m:
            raise SystemExit("missing block " + key)
        body = block_at(text, m.end() - 1)
        for tv in re.finditer(r"target_variant = \{", body):
            tvb = block_at(body, tv.end() - 1)
            t = re.search(r"type = (medium_tank_\w+_chassis_(\d+))", tvb)
            if not t:
                continue
            gen = int(t.group(2))
            if gen > MAX_GEN or (role, gen) in designs:
                continue
            mm = re.search(r"modules = \{", tvb)
            mods = []
            for slot, val in parse_modules(block_at(tvb, mm.end() - 1)):
                if val not in names:
                    if val in cats:
                        val = cats[val][0]
                    else:
                        unresolved.add(val)
                mods.append((slot, val))
            designs[(role, gen)] = (t.group(1), mods)

    out = ["# Generated by herramientas/make_tank_role_designs.py. Do not edit by hand.",
           "# Starter design of every tank role and hull generation, for players (production only lists the MBT hull).",
           "mdr_tank_role_designs = {"]
    order = list(ROLES.values())
    for (role, gen) in sorted(designs, key=lambda k: (k[1], order.index(k[0]))):
        chassis, mods = designs[(role, gen)]
        tech = "mbt_tech" if gen == 0 else "mbt_tech_%d" % gen
        flag = "mdr_trd_%s_%d" % (role, gen)
        out.append("\tif = {")
        out.append("\t\tlimit = { has_tech = %s NOT = { has_country_flag = %s } }" % (tech, flag))
        keep = [(s_, m_) for s_, m_ in mods if WITH_MODULES or s_ in ROLE_SLOTS]
        have = {s_ for s_, _ in keep}
        keep += [(s_, m_) for s_, m_ in MBT_DEFAULTS if s_ not in have]
        if role == "aa":
            keep.append(("secondary_armament_slot", "empty"))  # default SAM launcher needs a SAM main gun
        # older hulls are born obsolete so the production list shows only the newest generation
        nxt = "mbt_tech_%d" % (gen + 1)
        for obs in ((True, False) if gen < MAX_GEN else (False,)):
            if gen < MAX_GEN:
                out.append("		if = {")
                out.append("			limit = { has_tech = %s }" % nxt if obs else "			limit = { NOT = { has_tech = %s } }" % nxt)
            else:
                out.append("		if = {")
                out.append("			limit = { always = yes }")
            out.append("			create_equipment_variant = {")
            out.append('				name = "Base %s %d"' % (NAMES[role], gen + 1))
            out.append("				type = %s" % chassis)
            if obs:
                out.append("				obsolete = yes")
            out.append("				modules = {")
            for slot, mod in keep:
                out.append("					%s = %s" % (slot, mod))
            out.append("				}")
            out.append("			}")
            out.append("		}")
        out.append("\t\tset_country_flag = %s" % flag)
        out.append('\t\tlog = "[GetDateText]: [Root.GetName]: MDR tank design medium_tank_%s_equipment_%d"' % (role, gen))
        out.append("\t}")
    out.append("}")
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("designs:", len(designs), "->", OUT)
    print("unresolved modules:", sorted(unresolved))
    for r in order:
        print(" ", r, sorted(g for (rr, g) in designs if rr == r))


main()
