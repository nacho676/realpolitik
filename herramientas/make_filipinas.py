"""Philippines focus tree (Realpolitik): generator.

Writes:
  common/national_focus/mdr_filipinas.txt
  localisation/{spanish,english}/mdr_filipinas_focus_l_*.yml
  common/ideas/mdr_filipinas_ideas_gen.txt and localisation/*/mdr_filipinas_ideas_gen_l_*.yml (spirits from idea_def)
The tree lives in herramientas/phi_ramas/*.py (one file per branch), run in this namespace.
Events and the opinion modifiers are hand-written: events/mdr_filipinas_events.txt,
common/opinion_modifiers/mdr_filipinas_opinion_modifiers.txt.
Icons are Millennium Dawn sprites (interface/goals*.gfx) and idea pictures (GFX_idea_*); the script checks every name exists.
Hooks into MD's own Philippine mechanics (common/scripted_effects/99_PHI_scripted_effects.txt): MILF strength, NPA strength,
corruption strength (milf(), npa(), corr() below). The tree is built the same way as Mongolia's (make_mongolia.py).

Run from the mod folder:  python herramientas/make_filipinas.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"

# MD state ids of the Philippines
MANILA, NLUZON, SLUZON, VISAYAS, MORO, MINDANAO, PALAWAN, SPRATLY = 1230, 735, 736, 737, 738, 739, 740, 802
CORDILLERA, ILOCOS, CLUZON, BICOL, EVIS, WVIS, MINDORO, CARAGA, SOCCSK, NMIN, ZAMB, SULU = 1227, 1228, 1229, 1231, 1232, 1233, 1234, 1235, 1236, 1237, 1238, 1239
# MD party slots in the Philippines (politics view): 0 Federal Party, 1 Lakas-CMD, 2 Liberal, 3 Akbayan, 4 CPP, 5 PDP-Laban, 13 PMP
P_PFP, P_LAKAS, P_LP, P_AKB, P_CPP, P_PDP, P_PMP = 0, 1, 2, 3, 4, 5, 13
PFX = "mdr_phi_"


# ---------- effect helpers (Paradox script snippets) ----------
def pp(n): return f"add_political_power = {n}"
def stab(v): return f"add_stability = {v}"
def ws(v): return f"add_war_support = {v}"
def idea(i): return f"add_ideas = {i}"
def tidea(i, d): return f"add_timed_idea = {{ idea = {i} days = {d} }}"
def swap(a, b): return f"swap_ideas = {{ remove_idea = {a} add_idea = {b} }}"
def rmidea(i): return f"if = {{ limit = {{ has_idea = {i} }} remove_ideas = {i} }}"
def exp(n): return f"army_experience = {n}"
def nexp(n): return f"navy_experience = {n}"
def aexp(n): return f"air_experience = {n}"
def man(n): return f"add_manpower = {n}"
def flag(f_): return f"set_country_flag = {f_}"
def corr_down(): return "decrease_corruption = yes"
def corr_up(): return "increase_corruption = yes"
def growth(): return "increase_economic_growth = yes"
def claim(s): return f"add_state_claim = {s}"
def ev(i, d=1): return f"country_event = {{ id = {i} days = {d} }}"
def pop(ideo, v): return f"add_popularity = {{ ideology = {ideo} popularity = {v} }}"
def mult(var, v): return f"set_temp_variable = {{ {var} = {v} }}"


def milf(n):  # MD: strength of the Moro Islamic Liberation Front, 0-100 (negative n = weaker)
    return f"set_temp_variable = {{ temp_change = {n} }}\n\t\t\tPHI_change_strength_of_milf = yes"


def npa(n):  # MD: strength of the New People's Army, 0-100
    return f"set_temp_variable = {{ temp_change = {n} }}\n\t\t\tPHI_change_strength_of_npa = yes"


def corr(n):  # MD: corruption strength, positive = more corruption (tier changes past 100 or below 0)
    return f"set_temp_variable = {{ temp_change = {n} }}\n\t\t\tPHI_change_the_strength_of_corruption = yes"


def money(b):
    return f"set_temp_variable = {{ treasury_change = {b} }}\n\t\t\tmodify_treasury_effect = yes"


def party(idx, v):
    return (f"set_temp_variable = {{ party_index = {idx} }}\n\t\t\tset_temp_variable = {{ party_popularity_increase = {v} }}\n"
            f"\t\t\tset_temp_variable = {{ temp_outlook_increase = {v} }}\n\t\t\tchange_relative_party_popularity = yes")


def build(state, btype, lvl=1):
    grant = {"mdr_rare_earth_complex": "mdr_rare_grant_tech = yes ", "mdr_uranium_mine": "mdr_uranium_grant_tech = yes "}.get(btype, "")
    return f"{state} = {{ {grant}add_building_construction = {{ type = {btype} level = {lvl} instant_build = yes }} }}"


def res(state, kind, amount):
    return f"add_resource = {{ type = {kind} amount = {amount} state = {state} }}"


def opin(tag, mod):
    return f"if = {{ limit = {{ country_exists = {tag} }} {tag} = {{ add_opinion_modifier = {{ target = ROOT modifier = {mod} }} }} }}"


def wargoal(state, tag="phi"):
    return (f"if = {{ limit = {{ {state} = {{ NOT = {{ is_owned_by = ROOT }} }} }}\n"
            f"\t\t\t\t{state} = {{ owner = {{ save_event_target_as = mdr_phi_target }} }}\n"
            f"\t\t\t\tcreate_wargoal = {{ type = take_state_focus target = event_target:mdr_phi_target generator = {{ {state} }} }}\n"
            "\t\t\t}")


# ---------- the tree ----------
F = []
IDEAS = []      # spirits made by idea_def
SHORTCUTS = []  # (key, target focus id, es, en): the guide buttons at the bottom left of the tree


def idea_def(iid, picture, mods, es, en, des, den):
    IDEAS.append(dict(id=PFX + iid, picture=picture, mods=mods, es=es, en=en, des=des, den=den))


def shortcut(key, target, es, en):
    SHORTCUTS.append((key, PFX + target, es, en))


def aim(base, *mods):
    """ai_will_do with conditional factors: aim(10, (2, 'has_government = democratic'), (0.3, 'is_in_war = yes'))."""
    return (base, mods)


def f(fid, pre, icon, filt, eff, es, en, des, den, cost=None, mutex=(), avail=None, ai=10, bypass=None):
    if cost is None:
        cost = 5 if not pre else 10
    F.append(dict(id=PFX + fid, pre=[[PFX + p for p in g] for g in pre],
                  mutex=[PFX + m for m in mutex], cost=cost, icon=icon, filt=filt, eff=eff, avail=avail,
                  ai=ai, es=es, en=en, des=des, den=den, bypass=bypass, branch=fid[0]))


POL, ECO, DIP, MIL, STA, INT = ("FOCUS_FILTER_POLITICAL", "FOCUS_FILTER_ECONOMY", "FOCUS_FILTER_DIPLOMACY",
                                "FOCUS_FILTER_ARMY_XP", "FOCUS_FILTER_STABILITY", "FOCUS_FILTER_INTERNAL_AFFAIRS")
COR = "FOCUS_FILTER_CORRUPTION"
FOR, EXP, MLAW = "FOCUS_FILTER_FOREIGN_POLICY", "FOCUS_FILTER_EXPENDITURE", "FOCUS_FILTER_MILITARY_LAWS"
ARM, NAV, AIR = "FOCUS_FILTER_ARMY", "FOCUS_FILTER_NAVY", "FOCUS_FILTER_AIR_XP"
IND, RES, RSC, ENV = "FOCUS_FILTER_INDUSTRY", "FOCUS_FILTER_RESEARCH", "FOCUS_FILTER_RESOURCE", "FOCUS_FILTER_ENVIRONMENT"
HIST = "mdr_ai_hist_war_blocked = yes"  # AI cannot take ahistorical paths before 2030 (common/scripted_triggers/mdr_triggers.txt)


# ---------- layout ----------
# Branches are stacked in bands (rows of branches). Inside a branch every focus hangs under its deepest parent of the
# same branch, children centred under the parent, so subtrees never overlap.
BANDS = [["P", "S"], ["C", "X"], ["E", "D"], ["A", "I"]]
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
    out = ["# Generated by herramientas/make_filipinas.py. Do not edit by hand.",
           "focus_tree = {", "\tid = mdr_filipinas_focus",
           "\tshared_focus = mdr_demo_root # Realpolitik: hidden demography branch (common/national_focus/mdr_demography.txt)",
           "\tcountry = {", "\t\tbase = 0", "\t\tmodifier = { add = 10 original_tag = PHI }", "\t}",
           "\tdefault = no", "\treset_on_civilwar = no",
           "\tinitial_show_position = { focus = mdr_phi_P1 }",
           f"\tcontinuous_focus_position = {{ x = 50 y = 1700 }}", ""]
    for key, target, _es, _en in SHORTCUTS:
        out += ["\tshortcut = {", f"\t\tname = mdr_phi_sc_{key}", f"\t\ttarget = {target}", "\t\tscroll_wheel_factor = 0.80", "\t}"]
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
    out = [f"l_{lang}:", f' mdr_filipinas_focus: "{"Filipinas" if es else "Philippines"}"']
    for key, _t, ses, sen in SHORTCUTS:
        out.append(f' mdr_phi_sc_{key}: "{(ses if es else sen).replace(chr(34), chr(39))}"')
    for x in F:
        name = (x["es"] if es else x["en"]).replace('"', "'")
        desc = (x["des"] if es else x["den"]).replace('"', "'")
        out += [f' {x["id"]}: "{name}"', f' {x["id"]}_desc: "{desc}"']
    return "\n".join(out) + "\n"


def gen_ideas():
    out = ["# Generated by herramientas/make_filipinas.py (idea_def). Do not edit by hand.", "ideas = {", "\tcountry = {"]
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
    """Run every herramientas/phi_ramas/*.py in this namespace (they call f(), idea_def(), shortcut())."""
    for p in sorted((ROOT / "herramientas/phi_ramas").glob("*.py")):
        exec(compile(p.read_text(encoding="utf-8"), str(p), "exec"), globals())



POOLS = {
    "POL": ["Generic_Factionalism", "Generic_Conservatism", "Generic_Corporatism", "Generic_Secret_Meeting", "Generic_Tear_Paper", "election2", "election3", "elections4",
            "Election", "focus_generic_freedom_council", "generic_government", "generic_office_construct", "Generic_Cincinnatus", "Generic_Caesar",
            "focus_generic_improve_the_administration", "focus_generic_national_security", "generic_nationalism", "Generic_Pawns", "Generic_Enough", "Generic_Iconoclasts"],
    "ECO": ["economic_another_money", "economic_civil_industry", "economic_roads_new", "economic_blue_print", "economic_un_money", "focus_generic_industrialists",
            "focus_generic_industrial_experts", "focus_generic_mass_production", "focus_generic_full_employment", "focus_generic_financial_agreement",
            "focus_generic_reorient_production", "Generic_Loadsamoney", "generic_bank", "generic_factory", "generic_machinery", "generic_drill", "economic_avia_industry",
            "focus_generic_industry_investment" , "focus_generic_africa_factory", "focus_generic_aluminum"],
    "MIL": ["Generic_Army_Focus_Red02", "Generic_Colonial_Soldier", "Generic_Crouched_Soldier", "Generic_Volunteer_Corps", "Generic_Mortar", "Generic_SPG",
            "Generic_Support_Equipment", "Generic_Refit_Tanks", "Generic_Invasion", "focus_generic_supply_line", "focus_generic_buy_guns", "generic_rifle", "generic_rifle2",
            "Generic_Italian_Army", "Generic_Socialist_Soldier", "Generic_African_Soldier", "Generic_Colonial_Army", "Generic_Female_Commander", "generic_entrenchment", "generic_spartan"],
    "STA": ["Generic_Red_Cross", "generic_housing", "focus_generic_childcare", "focus_generic_welfare", "Generic_Hedonism", "Generic_Piety", "goal_generic_positive_trade_relations",
            "Generic_Woman", "Generic_Woman2", "generic_hospital", "Generic_Major_City", "focus_generic_population_growth", "Generic_Taj_Mahal", "Generic_Crown_Box",
            "focus_generic_low_cost_housing", "generic_tennis", "generic_mail", "Generic_Big_Ben02", "generic_airport_icon", "generic_canadian_flag"],
}


def diversify(limit=3):
    """An icon appears at most `limit` times: later uses move to an unused icon of the same theme."""
    from collections import Counter
    used = Counter(x["icon"] for x in F)
    seen = Counter()
    for x in F:
        seen[x["icon"]] += 1
        if seen[x["icon"]] <= limit:
            continue
        key = "POL" if any(k in x["filt"] for k in (POL, COR)) else "MIL" if any(k in x["filt"] for k in (MIL, ARM, NAV, AIR)) else               "ECO" if any(k in x["filt"] for k in (ECO, IND, RES, RSC, ENV)) else "STA"
        for cand in POOLS[key] + POOLS["STA"] + POOLS["POL"]:
            if used[cand] < limit:
                used[x["icon"]] -= 1
                x["icon"] = cand
                used[cand] += 1
                break


def main():
    load_branches()
    diversify()
    gfx = "".join(p.read_text(encoding="utf-8", errors="replace") for p in (MD / "interface").glob("goals*.gfx"))
    icons = set(re.findall(r'name\s*=\s*"([^"]+)"', gfx))
    tree, missing, max_x = gen_tree(icons)
    if missing:
        raise SystemExit(f"Icons missing in Millennium Dawn: {missing}")
    ig = "".join(p.read_text(encoding="utf-8", errors="replace") for p in (MD / "interface").glob("*.gfx"))
    pics = set(re.findall(r'name\s*=\s*"GFX_idea_([^"]+)"', ig))
    badp = sorted({(i["id"], i["picture"]) for i in IDEAS if i["picture"] not in pics})
    if badp:
        raise SystemExit(f"Idea pictures missing in Millennium Dawn: {badp}")
    dup = [k for k, v in __import__("collections").Counter(i["id"] for i in IDEAS).items() if v > 1]
    assert not dup, dup
    ids = [x["id"] for x in F]
    assert len(ids) == len(set(ids)), "duplicate focus id"
    known = set(ids)
    for x in F:
        for g in x["pre"]:
            for p in g:
                assert p in known, (x["id"], p)
        for m in x["mutex"]:
            assert m in known, (x["id"], m)
    (ROOT / "common/national_focus/mdr_filipinas.txt").write_text(__import__("focus_layout").repack(tree, "mdr_filipinas_focus", 50), encoding="utf-8", newline="\n")
    for lang in ("spanish", "english"):
        (ROOT / f"localisation/{lang}/mdr_filipinas_focus_l_{lang}.yml").write_text(gen_loc(lang), encoding="utf-8-sig", newline="\n")
    (ROOT / "common/ideas/mdr_filipinas_ideas_gen.txt").write_text(gen_ideas(), encoding="utf-8", newline="\n")
    for lang in ("spanish", "english"):
        (ROOT / f"localisation/{lang}/mdr_filipinas_ideas_gen_l_{lang}.yml").write_text(gen_ideas_loc(lang), encoding="utf-8-sig", newline="\n")
    for _k, t, _a, _b in SHORTCUTS:
        assert t in known, t
    from collections import Counter
    rep = [(k, v) for k, v in Counter(x["icon"] for x in F).items() if v > 3]
    if rep:
        print("icons used more than 3 times:", rep)
    print(f"{len(F)} focuses, tree width {max_x}, {len(IDEAS)} spirits, {len(SHORTCUTS)} guides")


if __name__ == "__main__":
    main()
