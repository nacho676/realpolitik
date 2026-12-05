"""Tank designer fix of "MD_Realismo (solo para nacho)" (called by hacer_version_nacho.py).

Millennium Dawn ships a drawing of its own for many countries (sprites `GFX_TC_*_<tag>` and `GFX_TM_*_<tag>`), but the
designer windows of those countries point at the generic one (a Russian-looking T-90 for almost everybody), and the
countries MD lists as "using German graphics" have no window at all. Here:
1. each MD window of a country uses that country's own sprites when they exist;
2. the countries MD lists under another country's graphics get a window cloned from it (no new art);
3. the super heavy windows MD named wrong (repeated names) get the name of their file.
No drawing is added: only MD's own art is connected.
"""
import re

FAMILIES = [("tank_chassis_medium_tank", "medium_tank_chassis"),
            ("tank_chassis_medium_tank_destroyer", "medium_tank_destroyer_chassis"),
            ("tank_chassis_medium_tank_artillery", "medium_tank_artillery_chassis"),
            ("tank_chassis_medium_tank_rocket", "medium_tank_rocket_chassis"),
            ("tank_chassis_medium_tank_aa", "medium_tank_aa_chassis"),
            ("tank_chassis_medium_tank_flame", "medium_tank_flame_chassis"),
            ("tank_chassis_medium_tank_amphibious", "medium_tank_amphibious_chassis")]
# Listed by MD in the header of its medium tank files as using German graphics
GER_GROUP = ["spr", "por", "den", "hol", "swi", "cze", "slo", "aus", "fin", "swe", "nry", "tur", "gre", "can", "hun",
             "bel", "chl", "kor", "tai"]
EXTRA = {  # chassis -> {tag: source tag}
    "medium_tank_chassis": dict([("uae", "fra"), ("saf", "eng")] + [(t, "ger") for t in GER_GROUP]),
    "medium_tank_destroyer_chassis": {"uae": "fra"},
    "medium_tank_artillery_chassis": {t: "ger" for t in GER_GROUP},
    "medium_tank_rocket_chassis": {t: "ger" for t in GER_GROUP},
}


def window_block(text, name):
    """The `containerWindowType = { ... }` block whose name is `name`, as (start, end)."""
    i = text.index('name = "%s"' % name)
    s = text.rindex("containerWindowType = {", 0, i)
    d, j = 0, s
    while True:
        c = text[j]
        if c == "{":
            d += 1
        elif c == "}":
            d -= 1
            if d == 0:
                return s, j + 1
        j += 1


def run(h):
    rd, wr, SRC, MD = h["rd"], h["wr"], h["SRC"], h["MD"]
    sprites = set()
    for f in (MD / "interface").rglob("*.gfx"):
        sprites.update(re.findall(r'name\s*=\s*"(GFX_[A-Za-z0-9_@]+)"', f.read_text(encoding="utf-8-sig", errors="ignore")))
    all_names = set()
    for f in (MD / "interface").rglob("*.gui"):
        all_names.update(re.findall(r'name\s*=\s*"(equipment_designer_[a-z_]+)"', f.read_text(encoding="utf-8-sig", errors="ignore")))

    D = "interface/equipmentdesigner/tanks/"
    fixed = {}   # (prefix, tag) -> text
    n_files = n_sprites = 0
    for prefix, chassis in FAMILIES:
        for f in sorted((MD / D).glob(prefix + "_*.gui")):
            m = re.fullmatch(re.escape(prefix) + r"_([a-z]{3})\.gui", f.name)
            if not m:
                continue
            tag = m.group(1)
            t = rd(f)
            changed = 0
            for s in sorted(set(re.findall(r'"(GFX_T[CM]_[A-Za-z0-9_]+)"', t))):
                if s.endswith("_" + tag):
                    continue
                if s + "_" + tag in sprites:
                    t = t.replace('"%s"' % s, '"%s_%s"' % (s, tag))
                    changed += 1
            fixed[(prefix, tag)] = t
            if changed:
                wr(D + f.name, t)
                n_files += 1
                n_sprites += changed

    # Countries MD lists under another country's graphics: a window cloned from the source country's
    shared = []
    for prefix, chassis in FAMILIES:
        for tag, src in EXTRA.get(chassis, {}).items():
            name = "equipment_designer_%s_%s" % (chassis, tag)
            if name in all_names or (prefix, src) not in fixed:
                continue
            t = fixed[(prefix, src)]
            a, b = window_block(t, "equipment_designer_%s_%s" % (chassis, src))
            shared.append(t[a:b].replace('name = "equipment_designer_%s_%s"' % (chassis, src), 'name = "%s"' % name, 1))
    wr(D + "mdr_tank_chassis_shared.gui",
       "# Windows for the countries Millennium Dawn lists as using another country's tank drawing (they had none): a copy of that\n"
       "# country's window (Realpolitik, nacho version).\nguiTypes = {\n" + "\n".join("\t" + s.replace("\n", "\n\t") for s in shared) + "\n}\n")

    # Super heavy windows named after the wrong file (MD repeats the same name in three files)
    n_renamed = 0
    for f in sorted((MD / D).glob("tank_chassis_super_heavy_tank_*.gui")):
        m = re.fullmatch(r"tank_chassis_super_heavy_tank_(artillery|destroyer)(?:_([a-z]{3}))?\.gui", f.name)
        if not m:
            continue
        role, tag = m.groups()
        want = "equipment_designer_super_heavy_tank_%s_chassis%s" % (role, "_" + tag if tag else "")
        t = rd(f)
        have = re.search(r'containerWindowType\s*=\s*\{\s*name\s*=\s*"([^"]+)"', t).group(1)
        if have != want:
            wr(D + f.name, t.replace('name = "%s"' % have, 'name = "%s"' % want, 1))
            n_renamed += 1
    print("designer: %d files with country sprites (%d sprites), %d cloned windows, %d renamed" % (n_files, n_sprites, len(shared), n_renamed))
