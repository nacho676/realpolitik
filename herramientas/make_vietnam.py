"""Vietnam focus tree (Realpolitik): focus table and generator.

Writes:
  common/national_focus/mdr_vietnam.txt
  localisation/{spanish,english}/mdr_vietnam_focus_l_*.yml
  common/ideas/mdr_vietnam_ideas_gen.txt and localisation/*/mdr_vietnam_ideas_gen_l_*.yml (spirits from idea_def)
The bulk of the tree lives in herramientas/vnm_ramas/*.py (one file per branch), run in this namespace.
Ideas, events and scripted parts are hand-written: common/ideas/mdr_vietnam_ideas.txt,
events/mdr_vietnam_events.txt, common/scripted_effects/mdr_vietnam.txt.
Icons are Millennium Dawn sprites (interface/goals*.gfx); the script checks every name exists.

Run from the mod folder:  python herramientas/make_vietnam.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"

# Vietnam states in MD: 518 Mekong Delta, 519 Southern Vietnam (Saigon), 520 Highlands, 521 Central, 522 Red River Delta (Hanoi),
# 523 Northern, 524 Northeast, 801 Western Spratlys. Cambodia 511-514, Laos 515-517.
MEK, SGN, HIG, CEN, HAN, NOR, NEA, SPR = 518, 519, 520, 521, 522, 523, 524, 801
# MD party slots in Vietnam: 19 reformist CPV (ruling in 2000), 4 hardline CPV, 5 Fatherland Front, 2 liberals, 3 exiled democrats,
# 6 VNQDD (Western autocracy), 22 People's Armed Forces (red junta)
P_REF, P_HARD, P_FRONT, P_LIB, P_DEM, P_JUNTA = 19, 4, 5, 2, 3, 22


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
def food(n): return f"if = {{ limit = {{ has_variable = mdr_food_stock }} add_to_variable = {{ mdr_food_stock = {n} }} }}"
def res(state, kind, n): return f"add_resource = {{ type = {kind} amount = {n} state = {state} }}"
def mnc(cid): return f"mdr_vnm_mnc_{cid} = yes"
def fx(name): return f"{name} = yes"
NL = "\n\t\t\t"


def civil(kind, lvl):
    """Set a Realpolitik civil law (assembly, ngo, union, surveillance) to level 1-4; the weekly realign caps it without elections."""
    return NL.join([f"set_temp_variable = {{ mdr_civil_target = {lvl} }}", f"mdr_{kind}_set = yes"])


def media(lvl):
    return NL.join([f"set_temp_variable = {{ mdr_media_target = {lvl} }}", "mdr_media_set_level = yes"])


def media_step(d):
    return NL.join(["if = { limit = { has_variable = mdr_media_level }",
                    "\tset_temp_variable = { mdr_media_target = mdr_media_level }",
                    f"\tadd_to_temp_variable = {{ mdr_media_target = {d} }}",
                    "\tclamp_temp_variable = { var = mdr_media_target min = 1 max = 5 }",
                    "\tmdr_media_set_level = yes", "}"])


def ruling(idx, elections):
    return NL.join([f"set_temp_variable = {{ rul_party_temp = {idx} }}",
                    f"set_temp_variable = {{ disable_elections = {0 if elections else 1} }}", "change_ruling_party_effect = yes"])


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


def wargoal(state):
    return (f"if = {{ limit = {{ {state} = {{ NOT = {{ is_owned_by = ROOT }} }} }}\n"
            f"\t\t\t\t{state} = {{ owner = {{ save_event_target_as = mdr_vnm_target }} }}\n"
            f"\t\t\t\tcreate_wargoal = {{ type = take_state_focus target = event_target:mdr_vnm_target generator = {{ {state} }} }}\n"
            "\t\t\t}")


def join_offer(state):
    # A small owner that is not Russia or China gets an offer to join instead of a war goal.
    return (f"if = {{ limit = {{ {state} = {{ NOT = {{ is_owned_by = ROOT }} owner = {{ NOT = {{ original_tag = SOV original_tag = CHI }} }} }} }}\n"
            f"\t\t\t\t{state} = {{ owner = {{ country_event = {{ id = mdr_mon.3 days = 3 }} }} }}\n"
            f"\t\t\t}}\n\t\t\telse = {{\n\t\t\t\t{wargoal(state)}\n\t\t\t}}")


# ---------- the tree ----------
# (id, prerequisites [AND of OR-groups], exclusive, cost, icon, filters, effects, available, ai, es, en, desc_es, desc_en)
F = []
IDEAS = []      # spirits made by idea_def, written to mdr_vietnam_ideas_gen.txt
SHORTCUTS = []  # (key, target focus id, es, en): the guide buttons at the bottom left of the tree


def idea_def(iid, picture, mods, es, en, des, den):
    IDEAS.append(dict(id=iid, picture=picture, mods=mods, es=es, en=en, des=des, den=den))


def shortcut(key, target, es, en):
    SHORTCUTS.append((key, f"mdr_vnm_{target}", es, en))


def aim(base, *mods):
    """ai_will_do with conditional factors: aim(10, (2, 'has_government = democratic'), (0.3, 'is_in_war = yes'))."""
    return (base, mods)


def f(fid, pre, cost, icon, filt, eff, es, en, des, den, mutex=(), avail=None, ai=10, bypass=None):
    F.append(dict(id=f"mdr_vnm_{fid}", pre=[[f"mdr_vnm_{p}" for p in g] for g in pre],
                  mutex=[f"mdr_vnm_{m}" for m in mutex], cost=cost, icon=icon, filt=filt, eff=eff, avail=avail,
                  ai=ai, es=es, en=en, des=des, den=den, bypass=bypass, branch=fid[0]))


POL, ECO, DIP, MIL, STA, INT = ("FOCUS_FILTER_POLITICAL", "FOCUS_FILTER_ECONOMY", "FOCUS_FILTER_DIPLOMACY",
                                "FOCUS_FILTER_ARMY_XP", "FOCUS_FILTER_STABILITY", "FOCUS_FILTER_INTERNAL_AFFAIRS")
COR = "FOCUS_FILTER_CORRUPTION"
FOR, EXP, MLAW = "FOCUS_FILTER_FOREIGN_POLICY", "FOCUS_FILTER_EXPENDITURE", "FOCUS_FILTER_MILITARY_LAWS"
ARM, NAV, AIR = "FOCUS_FILTER_ARMY", "FOCUS_FILTER_NAVY", "FOCUS_FILTER_AIR_XP"
IND, RES, RSC, ENV = "FOCUS_FILTER_INDUSTRY", "FOCUS_FILTER_RESEARCH", "FOCUS_FILTER_RESOURCE", "FOCUS_FILTER_ENVIRONMENT"


# ---------- layout ----------
# Branches are stacked in bands (rows of branches). Inside a branch every focus hangs under its deepest parent of the
# same branch, children centred under the parent, so subtrees never overlap.
BANDS = [["P", "E"], ["A", "D"], ["S", "R", "M"], ["I"]]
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
    out = ["# Generated by herramientas/make_vietnam.py. Do not edit by hand.",
           "focus_tree = {", "\tid = mdr_vietnam_focus",
           "\tshared_focus = mdr_demo_root # Realpolitik: hidden demography branch (common/national_focus/mdr_demography.txt)",
           "\tcountry = {", "\t\tbase = 0", "\t\tmodifier = { add = 10 original_tag = VIE }", "\t}",
           "\tdefault = no", "\treset_on_civilwar = no",
           "\tinitial_show_position = { focus = mdr_vnm_P1 }",
           f"\tcontinuous_focus_position = {{ x = 50 y = 1700 }}", ""]
    for key, target, _es, _en in SHORTCUTS:
        out += ["\tshortcut = {", f"\t\tname = mdr_vnm_sc_{key}", f"\t\ttarget = {target}", "\t\tscroll_wheel_factor = 0.80", "\t}"]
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
    out = [f"l_{lang}:", f' mdr_vietnam_focus: "{"Vietnam" if es else "Vietnam"}"']
    for key, _t, ses, sen in SHORTCUTS:
        out.append(f' mdr_vnm_sc_{key}: "{(ses if es else sen).replace(chr(34), chr(39))}"')
    for x in F:
        name = (x["es"] if es else x["en"]).replace('"', "'")
        desc = (x["des"] if es else x["den"]).replace('"', "'")
        out += [f' {x["id"]}: "{name}"', f' {x["id"]}_desc: "{desc}"']
    return "\n".join(out) + "\n"


def gen_ideas():
    out = ["# Generated by herramientas/make_vietnam.py (idea_def). Do not edit by hand.", "ideas = {", "\tcountry = {"]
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


MNC = (("samsung", 4), ("intel", 4), ("toyota", 3), ("foxconn", 4))  # multinationals a focus can raise in Vietnam (mdr_mnc.txt)


def gen_mnc():
    out = ["# Generated by herramientas/make_vietnam.py. Do not edit by hand.",
           "# A focus brings (or raises by one level) a multinational in Vietnam; the monthly loop of mdr_mnc.txt does the rest.", ""]
    for cid, cap in MNC:
        out += [f"mdr_vnm_mnc_{cid} = {{",
                f"	if = {{ limit = {{ NOT = {{ check_variable = {{ mdr_mnc_{cid} > 0 }} }} }}",
                f"		set_variable = {{ mdr_mnc_{cid} = 1 }}",
                f"		set_variable = {{ mdr_mnc_{cid}_frz = 0 }}",
                f"		if = {{ limit = {{ NOT = {{ is_in_array = {{ array = global.mdr_mnc_{cid}_h value = THIS }} }} }}",
                f"			add_to_array = {{ global.mdr_mnc_{cid}_h = THIS }}", "		}", "	}",
                f"	else_if = {{ limit = {{ check_variable = {{ mdr_mnc_{cid} < {cap} }} }}",
                f"		add_to_variable = {{ mdr_mnc_{cid} = 1 }}", "	}", "}", ""]
    return chr(10).join(out)


def load_branches():
    """Run every herramientas/vnm_ramas/*.py in this namespace (they call f(), idea_def(), shortcut())."""
    for p in sorted((ROOT / "herramientas/vnm_ramas").glob("*.py")):
        exec(compile(p.read_text(encoding="utf-8"), str(p), "exec"), globals())


def main():
    load_branches()
    import sys
    sys.path.insert(0, str(Path(__file__).parent))
    import vnm_eventos
    bad = vnm_eventos.check_pictures(MD)
    if bad:
        raise SystemExit(f"Event pictures missing: {bad}")
    vnm_eventos.write()
    gfx = "".join(p.read_text(encoding="utf-8", errors="replace") for p in (MD / "interface").glob("goals*.gfx"))
    icons = set(re.findall(r'name\s*=\s*"([^"]+)"', gfx))
    pics = set()
    for base in (MD / "interface", ROOT / "interface"):
        for g in base.glob("*.gfx"):
            pics |= set(re.findall(r'name\s*=\s*"GFX_idea_([^"]+)"', g.read_text(encoding="utf-8", errors="replace")))
    tree, missing, max_x = gen_tree(icons)
    badpics = sorted({i["picture"] for i in IDEAS if pics and i["picture"] not in pics})
    if badpics:
        raise SystemExit(f"Idea pictures missing: {badpics}")
    if missing:
        raise SystemExit(f"Icons missing in Millennium Dawn: {missing}")
    ids = [x["id"] for x in F]
    assert len(ids) == len(set(ids)), "duplicate focus id"
    known = set(ids)
    for x in F:
        for g in x["pre"]:
            for p in g:
                assert p in known, (x["id"], p)
        for m in x["mutex"]:
            assert m in known, (x["id"], m)
    (ROOT / "common/national_focus/mdr_vietnam.txt").write_text(tree, encoding="utf-8", newline="\n")
    (ROOT / "common/scripted_effects/mdr_vietnam_gen.txt").write_text(gen_mnc(), encoding="utf-8", newline=chr(10))
    for lang in ("spanish", "english"):
        (ROOT / f"localisation/{lang}/mdr_vietnam_focus_l_{lang}.yml").write_text(gen_loc(lang), encoding="utf-8-sig", newline="\n")
    (ROOT / "common/ideas/mdr_vietnam_ideas_gen.txt").write_text(gen_ideas(), encoding="utf-8", newline="\n")
    for lang in ("spanish", "english"):
        (ROOT / f"localisation/{lang}/mdr_vietnam_ideas_gen_l_{lang}.yml").write_text(gen_ideas_loc(lang), encoding="utf-8-sig", newline="\n")
    for _k, t, _a, _b in SHORTCUTS:
        assert t in known, t
    from collections import Counter
    rep = [(k, v) for k, v in Counter(x["icon"] for x in F).items() if v > 3]
    if rep:
        print("icons used more than 3 times:", rep)
    print(f"{len(F)} focuses, tree width {max_x}, {len(IDEAS)} spirits, {len(SHORTCUTS)} guides")


if __name__ == "__main__":
    main()
