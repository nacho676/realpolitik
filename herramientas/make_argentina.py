"""Argentina focus tree (Realpolitik): focus table and generator.

Writes:
  common/national_focus/mdr_argentina.txt
  localisation/{spanish,english}/mdr_argentina_focus_l_*.yml
  common/ideas/mdr_argentina_ideas_gen.txt and localisation/*/mdr_argentina_ideas_gen_l_*.yml (spirits from idea_def)
The bulk of the tree lives in herramientas/arg_ramas/*.py (one file per branch), run in this namespace.
Ideas, events and scripted parts are hand-written: common/ideas/mdr_argentina_ideas.txt,
events/mdr_argentina_events.txt, common/scripted_effects/mdr_argentina.txt.
Icons are Millennium Dawn sprites (interface/goals*.gfx); the script checks every name exists.

Run from the mod folder:  python herramientas/make_argentina.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"

# State ids (Millennium Dawn): Cuyo, Noroeste, Mesopotamia, Gran Chaco, Cordoba, Pampas (Buenos Aires), Patagonia, Tierra del Fuego
CUYO, NOA, MESO, CHACO, CORD, PAMPAS, PATA, TDF = 443, 446, 448, 449, 450, 453, 454, 457
FALK, SGEO, COATS, PENIN = 26, 1269, 1271, 1272  # Falklands, South Georgia (1269), Coats Land, Antarctic Peninsula (1271 and 1272: map=on only)
# MD party slots in Argentina (see CLAUDE.md, "IA" point 4, and mdr_ai_elections.txt)
P_AR_PRO, P_FRE, P_UCR, P_LEFT, P_FPV, P_PJ, P_LLA = 1, 2, 3, 5, 6, 13, 16


# ---------- effect helpers (Paradox script snippets) ----------
def pp(n): return f"add_political_power = {n}"
def stab(v): return f"add_stability = {v}"
def ws(v): return f"add_war_support = {v}"
def idea(i): return f"add_ideas = {i}"
def tidea(i, d): return f"add_timed_idea = {{ idea = {i} days = {d} }}"
def swap(a, b): return f"swap_ideas = {{ remove_idea = {a} add_idea = {b} }}"
def rmidea(i): return f"if = {{ limit = {{ has_idea = {i} }} remove_ideas = {i} }}"
def exp(n): return f"army_experience = {n}"
def man(n): return f"add_manpower = {n}"
def flag(f): return f"set_country_flag = {f}"
def corr_down(): return "decrease_corruption = yes"
def corr_up(): return "increase_corruption = yes"
def growth(): return "increase_economic_growth = yes"
def claim(s): return f"add_state_claim = {s}"


def money(b):
    return f"set_temp_variable = {{ treasury_change = {b} }}\n\t\t\tmodify_treasury_effect = yes"


def party(idx, v):
    return (f"set_temp_variable = {{ party_index = {idx} }}\n\t\t\tset_temp_variable = {{ party_popularity_increase = {v} }}\n"
            f"\t\t\tset_temp_variable = {{ temp_outlook_increase = {v} }}\n\t\t\tchange_relative_party_popularity = yes")


def build(state, btype, lvl=1):
    grant = {"mdr_rare_earth_complex": "mdr_rare_grant_tech = yes ", "mdr_uranium_mine": "mdr_uranium_grant_tech = yes "}.get(btype, "")
    return (f"{state} = {{ {grant}add_building_construction = {{ type = {btype} level = {lvl} instant_build = yes }} }}")


def opin(tag, mod):
    return f"if = {{ limit = {{ country_exists = {tag} }} {tag} = {{ add_opinion_modifier = {{ target = ROOT modifier = {mod} }} }} }}"


def civil(kind, n):
    """Realpolitik civil law set to level n (kind: assembly, ngo, union, surveillance); see mdr_civil_laws.txt."""
    return f"set_temp_variable = {{ mdr_civil_target = {n} }}\n\t\t\tmdr_{kind}_set = yes"


def media(n):
    return f"set_temp_variable = {{ mdr_media_target = {n} }}\n\t\t\tmdr_media_set_level = yes"


def retire(n):
    return (f"set_temp_variable = {{ mdr_civil_target = {n} }}\n\t\t\tmdr_retirement_set = yes\n"
            "\t\t\tmdr_retirement_raised = yes")


def crop(state, lvl=1):
    """Cropland where the soil allows it (mdr_arable_land)."""
    return (f"{state} = {{ if = {{ limit = {{ mdr_arable_land > 0 }} "
            f"add_building_construction = {{ type = mdr_cropland level = {lvl} instant_build = yes }} }} }}")


def rp(n):
    """Trigger: the ruling party slot (MD variable ruling_party) is n. The AI follows mdr_ai_elections.txt."""
    return f"check_variable = {{ ruling_party = {n} }}"


BLK = "mdr_ai_hist_war_blocked = yes"  # AI (before 2030): ahistorical paths get factor 0
WINDOW = lambda a, b: f"date > {a} date < {b}"


def wargoal(state):
    return (f"if = {{ limit = {{ {state} = {{ NOT = {{ is_owned_by = ROOT }} }} }}\n"
            f"\t\t\t\t{state} = {{ owner = {{ save_event_target_as = mdr_arg_target }} }}\n"
            f"\t\t\t\tcreate_wargoal = {{ type = take_state_focus target = event_target:mdr_arg_target generator = {{ {state} }} }}\n"
            "\t\t\t}")


def antarctic(body):
    """Antarctic states 1271 and 1272 exist only on the Realpolitik map (mdr_map_full)."""
    return f"if = {{ limit = {{ mdr_map_full = yes }} {body} }}"


# ---------- the tree ----------
# (id, prerequisites [AND of OR-groups], exclusive, cost, icon, filters, effects, available, ai, es, en, desc_es, desc_en)
F = []
IDEAS = []      # spirits made by idea_def, written to mdr_argentina_ideas_gen.txt
SHORTCUTS = []  # (key, target focus id, es, en): the guide buttons at the bottom left of the tree


def idea_def(iid, picture, mods, es, en, des, den):
    IDEAS.append(dict(id=iid, picture=picture, mods=mods, es=es, en=en, des=des, den=den))


def shortcut(key, target, es, en):
    SHORTCUTS.append((key, f"mdr_arg_{target}", es, en))


def aim(base, *mods):
    assert base > 0, "ai_will_do base must never be 0"
    """ai_will_do with conditional factors: aim(10, (2, 'has_government = democratic'), (0.3, 'is_in_war = yes'))."""
    return (base, mods)


def f(fid, pre, cost, icon, filt, eff, es, en, des, den, mutex=(), avail=None, ai=10, bypass=None):
    F.append(dict(id=f"mdr_arg_{fid}", pre=[[f"mdr_arg_{p}" for p in g] for g in pre],
                  mutex=[f"mdr_arg_{m}" for m in mutex], cost=cost, icon=icon, filt=filt, eff=eff, avail=avail,
                  ai=ai, es=es, en=en, des=des, den=den, bypass=bypass, branch=fid[0]))


def h(fid, pre, icon, filt, eff, es, en, des, den, **kw):
    """Focus with the usual cost of 10."""
    f(fid, pre, 10, icon, filt, eff, es, en, des, den, **kw)


POL, ECO, DIP, MIL, STA, INT = ("FOCUS_FILTER_POLITICAL", "FOCUS_FILTER_ECONOMY", "FOCUS_FILTER_DIPLOMACY",
                                "FOCUS_FILTER_ARMY_XP", "FOCUS_FILTER_STABILITY", "FOCUS_FILTER_INTERNAL_AFFAIRS")
COR = "FOCUS_FILTER_CORRUPTION"
FOR, EXP, MLAW = "FOCUS_FILTER_FOREIGN_POLICY", "FOCUS_FILTER_EXPENDITURE", "FOCUS_FILTER_MILITARY_LAWS"
ARM, NAV, AIR = "FOCUS_FILTER_ARMY", "FOCUS_FILTER_NAVY", "FOCUS_FILTER_AIR_XP"
IND, RES, RSC, ENV = "FOCUS_FILTER_INDUSTRY", "FOCUS_FILTER_RESEARCH", "FOCUS_FILTER_RESOURCE", "FOCUS_FILTER_ENVIRONMENT"

# The focuses live in herramientas/arg_ramas/*.py (one file per branch), run in this namespace by load_branches().


# ---------- layout ----------
# Branches are stacked in bands (rows of branches). Inside a branch every focus hangs under its deepest parent of the
# same branch, children centred under the parent, so subtrees never overlap.
BANDS = [["P", "E"], ["A", "N"], ["M", "F", "T"], ["X", "S", "I"]]
ORDER = [b for band in BANDS for b in band]
BAND_GAP = 2
BRANCH_GAP = 3


def layout_old():
    by = {x["id"]: x for x in F}
    band_of = {b: i for i, band in enumerate(BANDS) for b in band}
    depth = {}

    def d(fid):
        if fid in depth:
            return depth[fid]
        fo = by[fid]
        ps = [p for g in fo["pre"] for p in g
              if by[p]["branch"] == fo["branch"] or band_of[by[p]["branch"]] == band_of[fo["branch"]]]
        depth[fid] = 0 if not ps else 1 + max(d(p) for p in ps)
        return depth[fid]

    for x in F:
        d(x["id"])
    pos, y0 = {}, 0
    max_x = 0
    band_ids = []
    band_w = []
    for band in BANDS:
        x0, band_h = 0, 0
        for br in band:
            items = [x for x in F if x["branch"] == br]
            if not items:
                continue
            kids = {x["id"]: [] for x in items}
            roots = []
            for it in items:
                ps = [p for g in it["pre"] for p in g if by[p]["branch"] == br]
                if ps:
                    kids[max(ps, key=lambda p: (depth[p], -items.index(by[p])))].append(it["id"])
                else:
                    roots.append(it["id"])
            width, col = {}, {}

            def w(n):
                width[n] = max(2, sum(w(c) for c in kids[n]))
                return width[n]

            def place(n, left):
                if not kids[n]:
                    col[n] = left + width[n] / 2 - 1
                    return
                cur = left
                for c in kids[n]:
                    place(c, cur)
                    cur += width[c]
                col[n] = (col[kids[n][0]] + col[kids[n][-1]]) / 2

            cur = x0
            for r in roots:
                w(r)
                place(r, cur)
                cur += width[r]
            for it in items:
                pos[it["id"]] = (int(round(col[it["id"]])), y0 + depth[it["id"]])
                band_ids.append((len(band_w), it["id"]))
                band_h = max(band_h, depth[it["id"]] + 1)
            x0 = cur + BRANCH_GAP
        max_x = max(max_x, x0 - BRANCH_GAP)
        band_w.append(x0 - BRANCH_GAP)
        y0 += band_h + BAND_GAP
    for bi, fid in band_ids:  # centre each band
        px, py = pos[fid]
        pos[fid] = (px + (max_x - band_w[bi]) // 2, py)
    return pos, max_x


def layout():
    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    from layout_compacto import compact_layout
    return compact_layout(F, BANDS)


def gen_tree(icons):
    pos, max_x = layout()
    out = ["# Generated by herramientas/make_argentina.py. Do not edit by hand.",
           "focus_tree = {", "\tid = mdr_argentina_focus",
           "\tshared_focus = mdr_demo_root # Realpolitik: hidden demography branch (common/national_focus/mdr_demography.txt)",
           "\tcountry = {", "\t\tbase = 0", "\t\tmodifier = { add = 10 original_tag = ARG }", "\t}",
           "\tdefault = no", "\treset_on_civilwar = no",
           "\tinitial_show_position = { focus = mdr_arg_P1 }",
           f"\tcontinuous_focus_position = {{ x = 50 y = 1700 }}", ""]
    for key, target, _es, _en in SHORTCUTS:
        out += ["\tshortcut = {", f"\t\tname = mdr_arg_sc_{key}", f"\t\ttarget = {target}", "\t\tscroll_wheel_factor = 0.80", "\t}"]
    if SHORTCUTS:
        out.append("")
    missing = []
    for x in F:
        if x["icon"] not in icons:
            missing.append((x["id"], x["icon"]))
        px, py = pos[x["id"]]
        out += ["\tfocus = {", f"\t\tid = {x['id']}", f"\t\ticon = {x['icon']}", f"\t\tx = {px}", f"\t\ty = {py}",
                f"\t\tcost = {x['cost']}"]
        for g in x["pre"]:
            out.append("\t\tprerequisite = { " + " ".join(f"focus = {p}" for p in g) + " }")
        if x["mutex"]:
            out.append("\t\tmutually_exclusive = { " + " ".join(f"focus = {m}" for m in x["mutex"]) + " }")
        if x["avail"]:
            out.append(f"\t\tavailable = {{ {x['avail']} }}")
        out.append("\t\tsearch_filters = { " + " ".join(x["filt"]) + " }")
        out.append("\t\tcompletion_reward = {")
        out.append(f"\t\t\tlog = \"[GetDateText]: [Root.GetName]: Focus {x['id']}\"")
        for e in x["eff"]:
            out.append("\t\t\t" + e)
        out.append("\t\t}")
        if isinstance(x["ai"], tuple):
            base, mods = x["ai"]
            out.append("\t\tai_will_do = {")
            out.append(f"\t\t\tbase = {base}")
            for fac, trig in mods:
                out.append(f"\t\t\tmodifier = {{ factor = {fac} {trig} }}")
            out.append("\t\t}")
        else:
            out.append(f"\t\tai_will_do = {{ base = {x['ai']} }}")
        out += ["\t}", ""]
    out += ["}", ""]
    return "\n".join(out), missing, max_x


def gen_loc(lang):
    es = lang == "spanish"
    out = [f"l_{lang}:", f' mdr_argentina_focus: "{"Mongolia" if es else "Mongolia"}"']
    for key, _t, ses, sen in SHORTCUTS:
        out.append(f' mdr_arg_sc_{key}: "{(ses if es else sen).replace(chr(34), chr(39))}"')
    for x in F:
        name = (x["es"] if es else x["en"]).replace('"', "'")
        desc = (x["des"] if es else x["den"]).replace('"', "'")
        out += [f' {x["id"]}: "{name}"', f' {x["id"]}_desc: "{desc}"']
    return "\n".join(out) + "\n"


def gen_ideas():
    out = ["# Generated by herramientas/make_argentina.py (idea_def). Do not edit by hand.", "ideas = {", "\tcountry = {"]
    for i in IDEAS:
        out += [f"\t\t{i['id']} = {{", f"\t\t\tpicture = {i['picture']}", "\t\t\tallowed = { always = no }",
                "\t\t\tallowed_civil_war = { always = yes }", "\t\t\tmodifier = {"]
        out += [f"\t\t\t\t{k} = {v}" for k, v in i["mods"].items()]
        out += ["\t\t\t}", "\t\t}"]
    out += ["\t}", "}", ""]
    return "\n".join(out)


def gen_ideas_loc(lang):
    es = lang == "spanish"
    out = [f"l_{lang}:"]
    for i in IDEAS:
        out += [f' {i["id"]}: "{(i["es"] if es else i["en"]).replace(chr(34), chr(39))}"',
                f' {i["id"]}_desc: "{(i["des"] if es else i["den"]).replace(chr(34), chr(39))}"']
    return "\n".join(out) + "\n"


def load_branches():
    """Run every herramientas/arg_ramas/*.py in this namespace (they call f(), idea_def(), shortcut())."""
    for p in sorted((ROOT / "herramientas/arg_ramas").glob("*.py")):
        exec(compile(p.read_text(encoding="utf-8"), str(p), "exec"), globals())


def main():
    load_branches()
    gfx = "".join(p.read_text(encoding="utf-8", errors="replace") for p in (MD / "interface").glob("goals*.gfx"))
    icons = set(re.findall(r'name\s*=\s*"([^"]+)"', gfx))
    tree, missing, max_x = gen_tree(icons)
    if missing:
        raise SystemExit(f"Icons missing in Millennium Dawn: {missing}")
    allgfx = "".join(p.read_text(encoding="utf-8", errors="replace") for p in list((MD / "interface").glob("*.gfx")) + list((ROOT / "interface").glob("*.gfx")))
    pics = set(re.findall(r'name\s*=\s*"GFX_idea_([^"]+)"', allgfx))
    badpic = [(i["id"], i["picture"]) for i in IDEAS if i["picture"] not in pics]
    if badpic:
        raise SystemExit(f"Idea pictures missing: {badpic}")
    ids_i = [i["id"] for i in IDEAS]
    assert len(ids_i) == len(set(ids_i)), "duplicate idea id"
    for x in F:
        b = x["ai"][0] if isinstance(x["ai"], tuple) else x["ai"]
        assert b > 0, ("ai_will_do base 0", x["id"])
    ids = [x["id"] for x in F]
    assert len(ids) == len(set(ids)), "duplicate focus id"
    known = set(ids)
    for x in F:
        for g in x["pre"]:
            for p in g:
                assert p in known, (x["id"], p)
        for m in x["mutex"]:
            assert m in known, (x["id"], m)
    (ROOT / "common/national_focus/mdr_argentina.txt").write_text(__import__("focus_layout").repack(tree, "mdr_argentina_focus", 64), encoding="utf-8", newline="\n")
    for lang in ("spanish", "english"):
        (ROOT / f"localisation/{lang}/mdr_argentina_focus_l_{lang}.yml").write_text(gen_loc(lang), encoding="utf-8-sig", newline="\n")
    (ROOT / "common/ideas/mdr_argentina_ideas_gen.txt").write_text(gen_ideas(), encoding="utf-8", newline="\n")
    for lang in ("spanish", "english"):
        (ROOT / f"localisation/{lang}/mdr_argentina_ideas_gen_l_{lang}.yml").write_text(gen_ideas_loc(lang), encoding="utf-8-sig", newline="\n")
    for _k, t, _a, _b in SHORTCUTS:
        assert t in known, t
    from collections import Counter
    rep = [(k, v) for k, v in Counter(x["icon"] for x in F).items() if v > 3]
    if rep:
        print("icons used more than 3 times:", rep)
    print(f"{len(F)} focuses, tree width {max_x}, {len(IDEAS)} spirits, {len(SHORTCUTS)} guides")


if __name__ == "__main__":
    main()
