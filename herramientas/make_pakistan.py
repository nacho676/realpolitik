"""Pakistan focus tree (Realpolitik): helpers, layout and generator.

Writes:
  common/national_focus/mdr_pakistan.txt
  localisation/{spanish,english}/mdr_pakistan_focus_l_*.yml
  common/ideas/mdr_pakistan_ideas_gen.txt and localisation/*/mdr_pakistan_ideas_gen_l_*.yml (spirits from idea_def)
The tree itself lives in herramientas/pak_ramas/*.py (one file per branch), run in this namespace.
Hand-written parts: common/scripted_effects/mdr_pakistan.txt, events/mdr_pakistan_events.txt,
common/ideas/mdr_pakistan_ideas.txt, common/on_actions/mdr_pakistan_on_actions.txt.
Icons are Millennium Dawn sprites (interface/goals*.gfx); the script checks every name exists.

Run from the mod folder:  python herramientas/make_pakistan.py
"""
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"

# States of Pakistan in Millennium Dawn
BAL, PBAL, KPK, FATA, AJK, GB, NPUN, SIND, CPUN, SPUN, TRIB, MALA = 416, 417, 418, 419, 420, 421, 422, 426, 563, 573, 594, 1171
KASHMIR_IN = 427  # Jammu and Kashmir (India)
# MD party slots in Pakistan
P_PPP, P_PMLN, P_PTI, P_PMLQ, P_JI, P_JUI, P_MQM, P_ANP = 3, 6, 20, 22, 12, 21, 2, 5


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
def flag(f_): return f"set_country_flag = {f_}"
def corr_down(): return "decrease_corruption = yes"
def corr_up(): return "increase_corruption = yes"
def growth(): return "increase_economic_growth = yes"
def claim(s): return f"add_state_claim = {s}"
def ev(i, days=None): return f"country_event = {{ id = {i}" + (f" days = {days}" if days else "") + " }"
def fx(name): return f"{name} = yes"
def tb(name, cat, bonus=0.5, uses=1):
    return f"add_tech_bonus = {{ name = {name} bonus = {bonus} uses = {uses} category = CAT_{cat} }}"
def thr(n): return f"add_threat = {n}"
def treaty(i): return f"set_temp_variable = {{ mdr_treaty_id = {i} }}\n\t\t\tmdr_treaty_join = yes"
def res(kind, n, state): return f"add_resource = {{ type = {kind} amount = {n} state = {state} }}"


def money(b):
    return f"set_temp_variable = {{ treasury_change = {b} }}\n\t\t\tmodify_treasury_effect = yes"


def party(idx, v):
    return (f"set_temp_variable = {{ party_index = {idx} }}\n\t\t\tset_temp_variable = {{ party_popularity_increase = {v} }}\n"
            f"\t\t\tset_temp_variable = {{ temp_outlook_increase = {v} }}\n\t\t\tchange_relative_party_popularity = yes")


def build(state, btype, lvl=1):
    grant = {"mdr_rare_earth_complex": "mdr_rare_grant_tech = yes ", "mdr_uranium_mine": "mdr_uranium_grant_tech = yes "}.get(btype, "")
    return f"{state} = {{ {grant}add_building_construction = {{ type = {btype} level = {lvl} instant_build = yes }} }}"


def opin(tag, mod):
    return f"if = {{ limit = {{ country_exists = {tag} }} {tag} = {{ add_opinion_modifier = {{ target = ROOT modifier = {mod} }} }} }}"


def wargoal(state):
    return (f"if = {{ limit = {{ {state} = {{ NOT = {{ is_owned_by = ROOT }} }} }}\n"
            f"\t\t\t\t{state} = {{ owner = {{ save_event_target_as = mdr_pak_target }} }}\n"
            f"\t\t\t\tcreate_wargoal = {{ type = take_state_focus target = event_target:mdr_pak_target generator = {{ {state} }} }}\n"
            "\t\t\t}")


# ---------- the tree ----------
F = []
IDEAS = []
SHORTCUTS = []


def idea_def(iid, picture, mods, es, en, des, den):
    IDEAS.append(dict(id=iid, picture=picture, mods=mods, es=es, en=en, des=des, den=den))


def shortcut(key, target, es, en):
    SHORTCUTS.append((key, f"mdr_pak_{target}", es, en))


def aim(base, *mods):
    """ai_will_do with conditional factors: aim(10, (2, 'has_government = democratic'), (0, 'mdr_ai_hist_war_blocked = yes'))."""
    return (base, mods)


def f(fid, pre, icon, filt, eff, es, en, des, den, mutex=(), avail=None, ai=10, cost=10):
    F.append(dict(id=f"mdr_pak_{fid}", pre=[[f"mdr_pak_{p}" for p in g] for g in pre],
                  mutex=[f"mdr_pak_{m}" for m in mutex], cost=cost, icon=icon, filt=filt, eff=eff, avail=avail,
                  ai=ai, es=es, en=en, des=des, den=den, branch=fid[0]))


POL, ECO, DIP, MIL, STA, INT = ("FOCUS_FILTER_POLITICAL", "FOCUS_FILTER_ECONOMY", "FOCUS_FILTER_DIPLOMACY",
                                "FOCUS_FILTER_ARMY_XP", "FOCUS_FILTER_STABILITY", "FOCUS_FILTER_INTERNAL_AFFAIRS")
COR = "FOCUS_FILTER_CORRUPTION"
FOR, EXP, MLAW = "FOCUS_FILTER_FOREIGN_POLICY", "FOCUS_FILTER_EXPENDITURE", "FOCUS_FILTER_MILITARY_LAWS"
ARM, NAV, AIR = "FOCUS_FILTER_ARMY", "FOCUS_FILTER_NAVY", "FOCUS_FILTER_AIR_XP"
IND, RES, RSC, ENV = "FOCUS_FILTER_INDUSTRY", "FOCUS_FILTER_RESEARCH", "FOCUS_FILTER_RESOURCE", "FOCUS_FILTER_ENVIRONMENT"
HEAD = "FOCUS_FILTER_HEAD_OF_STATE"

# The AI follows history: ahistorical paths are closed to it before 2030 (mdr_ai_hist_war_blocked, mdr_triggers.txt).
NOAI = (0, "mdr_ai_hist_war_blocked = yes")


# ---------- events and extra localisation ----------
EVENTS = []     # written to events/mdr_pakistan_events.txt and localisation/*/mdr_pakistan_l_*.yml
LOC_EXTRA = []  # (key, es, en): opinion modifiers and other hand-written keys


def loc(key, es, en):
    LOC_EXTRA.append((key, es, en))


def event(num, pic, es_t, en_t, es_d, en_d, options, news=False, hidden=False, trigger_only=True):
    """options: list of dict(es=, en=, eff=[...], ai=number or (base, mods))."""
    EVENTS.append(dict(num=num, pic=pic, es_t=es_t, en_t=en_t, es_d=es_d, en_d=en_d, options=options, news=news))


def gen_events():
    out = ["# Generated by herramientas/make_pakistan.py (event). Do not edit by hand.", "add_namespace = mdr_pak", ""]
    for e in EVENTS:
        kind = "news_event" if e["news"] else "country_event"
        out += [f"{kind} = {{", f"	id = mdr_pak.{e['num']}", f"	title = mdr_pak.{e['num']}.t", f"	desc = mdr_pak.{e['num']}.d",
                f"	picture = {e['pic']}", "	is_triggered_only = yes"]
        if e["news"]:
            out.append("	major = yes")
        out.append("")
        for i, o in enumerate(e["options"]):
            out += ["	option = {", f"		name = mdr_pak.{e['num']}.{'abcdef'[i]}",
                    f"		log = \"[GetDateText]: [This.GetName]: mdr_pak.{e['num']}.{'abcdef'[i]} executed\""]
            out += ["		" + x for x in o.get("eff", [])]
            ai = o.get("ai", 1)
            if isinstance(ai, tuple):
                out.append("		ai_chance = {")
                out.append(f"			base = {ai[0]}")
                for m in ai[1]:
                    out.append(f"			modifier = {{ {m} }}")
                out.append("		}")
            else:
                out.append(f"		ai_chance = {{ base = {ai} }}")
            out += ["	}"]
        out += ["}", ""]
    return "\n".join(out)


def gen_events_loc(lang):
    es = lang == "spanish"
    out = [f"l_{lang}:"]
    for e in EVENTS:
        n = e["num"]
        out.append(f' mdr_pak.{n}.t: "{(e["es_t"] if es else e["en_t"]).replace(chr(34), chr(39))}"')
        out.append(f' mdr_pak.{n}.d: "{(e["es_d"] if es else e["en_d"]).replace(chr(34), chr(39))}"')
        for i, o in enumerate(e["options"]):
            out.append(f' mdr_pak.{n}.{"abcdef"[i]}: "{(o["es"] if es else o["en"]).replace(chr(34), chr(39))}"')
    for k, a, b in LOC_EXTRA:
        out.append(f' {k}: "{(a if es else b).replace(chr(34), chr(39))}"')
    return "\n".join(out) + "\n"


# ---------- layout ----------
BANDS = [["P", "N"], ["K", "A"], ["C", "B"], ["M", "I"], ["E", "D"]]
BAND_GAP = 2
BRANCH_GAP = 3


def layout():
    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    from layout_compacto import compact_layout
    return compact_layout(F, BANDS)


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
    band_ids, band_w = [], []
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
    for bi, fid in band_ids:
        px, py = pos[fid]
        pos[fid] = (px + (max_x - band_w[bi]) // 2, py)
    return pos, max_x


def gen_tree(icons):
    pos, max_x = layout()
    out = ["# Generated by herramientas/make_pakistan.py. Do not edit by hand.",
           "focus_tree = {", "\tid = mdr_pakistan_focus",
           "\tshared_focus = mdr_demo_root # Realpolitik: hidden demography branch (common/national_focus/mdr_demography.txt)",
           "\tcountry = {", "\t\tbase = 0", "\t\tmodifier = { add = 10 original_tag = PAK }", "\t}",
           "\tdefault = no", "\treset_on_civilwar = no",
           "\tinitial_show_position = { focus = mdr_pak_P1 }",
           "\tcontinuous_focus_position = { x = 50 y = 2300 }", ""]
    for key, target, _es, _en in SHORTCUTS:
        out += ["\tshortcut = {", f"\t\tname = mdr_pak_sc_{key}", f"\t\ttarget = {target}", "\t\tscroll_wheel_factor = 0.80", "\t}"]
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
    out = [f"l_{lang}:", ' mdr_pakistan_focus: "Pakistán"' if es else ' mdr_pakistan_focus: "Pakistan"']
    for key, _t, ses, sen in SHORTCUTS:
        out.append(f' mdr_pak_sc_{key}: "{(ses if es else sen).replace(chr(34), chr(39))}"')
    for x in F:
        name = (x["es"] if es else x["en"]).replace('"', "'")
        desc = (x["des"] if es else x["den"]).replace('"', "'")
        out += [f' {x["id"]}: "{name}"', f' {x["id"]}_desc: "{desc}"']
    return "\n".join(out) + "\n"


def gen_ideas():
    out = ["# Generated by herramientas/make_pakistan.py (idea_def). Do not edit by hand.", "ideas = {", "\tcountry = {"]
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
    for p in sorted((ROOT / "herramientas/pak_ramas").glob("*.py")):
        exec(compile(p.read_text(encoding="utf-8"), str(p), "exec"), globals())


def own_ideas():
    """Idea ids defined by hand in common/ideas/mdr_pakistan_ideas.txt."""
    t = (ROOT / "common/ideas/mdr_pakistan_ideas.txt").read_text(encoding="utf-8") if (ROOT / "common/ideas/mdr_pakistan_ideas.txt").exists() else ""
    return set(re.findall(r"^\t\t(mdr_pak_[a-z0-9_]+) = \{", t, re.M))


# Substitute icons for the 4th and later use of one icon, by topic (all names are checked against MD).
ICON_POOLS = {
    "eco": ["focus_generic_steel_mill", "focus_generic_aluminum", "focus_generic_africa_factory", "Generic_Socialist_Industry",
            "focus_generic_currency_reforms", "Generic_Train", "focus_generic_central_planning", "Generic_Digital_Agriculture"],
    "pol": ["Generic_Conservatism", "Generic_Liberalism", "Generic_State_Socialism", "Generic_Workers_Democracy", "focus_generic_court",
            "focus_generic_conference", "Generic_Political_Purge", "Generic_Liberty_Calling"],
    "mil": ["Generic_Mortar", "Generic_Volunteer_Corps", "Generic_Partisan", "Generic_Morale_Bonus_Focus", "Generic_Sun_Tzu",
            "focus_generic_camel_corps", "focus_generic_buy_guns"],
    "dip": ["Generic_Outside_Aid", "focus_generic_arms_trade", "focus_generic_armed_neutrality", "Generic_Naval_Treaty", "focus_generic_conference"],
    "int": ["Generic_Espionage02", "Generic_Espionage04", "Generic_Spy_Sabotage", "Generic_Female_Commander", "Generic_Female_Spies", "Generic_Woman"],
}


def dedupe_icons(icons, limit=3):
    use = Counter()
    for x in F:
        use[x["icon"]] += 1
    seen = Counter()
    for x in F:
        ic = x["icon"]
        seen[ic] += 1
        if seen[ic] <= limit:
            continue
        flt = " ".join(x["filt"])
        key = ("eco" if ("ECONOMY" in flt or "INDUSTRY" in flt or "RESOURCE" in flt or "RESEARCH" in flt or "ENVIRONMENT" in flt) else
               "mil" if ("ARMY" in flt or "NAVY" in flt or "AIR" in flt) else
               "dip" if "DIPLOMACY" in flt or "FOREIGN" in flt else
               "pol" if "POLITICAL" in flt else "int")
        for cand in ICON_POOLS[key] + ICON_POOLS["pol"] + ICON_POOLS["int"]:
            if cand in icons and use[cand] < limit:
                use[ic] -= 1
                use[cand] += 1
                seen[cand] += 1
                x["icon"] = cand
                break


def main():
    load_branches()
    gfx = "".join(p.read_text(encoding="utf-8", errors="replace") for p in (MD / "interface").glob("goals*.gfx"))
    icons = set(re.findall(r'name\s*=\s*"([^"]+)"', gfx))
    dedupe_icons(icons)
    tree, missing, max_x = gen_tree(icons)
    if missing:
        raise SystemExit(f"Icons missing in Millennium Dawn: {missing}")
    ids = [x["id"] for x in F]
    assert len(ids) == len(set(ids)), "duplicate focus id: " + str([k for k, v in Counter(ids).items() if v > 1])
    known = set(ids)
    for x in F:
        for g in x["pre"]:
            for p in g:
                assert p in known, (x["id"], p)
        for m in x["mutex"]:
            assert m in known, (x["id"], m)
    for _k, t, _a, _b in SHORTCUTS:
        assert t in known, t
    # spirit pictures and spirits used by focuses must exist
    ig = "".join(p.read_text(encoding="utf-8", errors="replace") for p in (MD / "interface").glob("*.gfx"))
    ig += "".join(p.read_text(encoding="utf-8", errors="replace") for p in (ROOT / "interface").glob("*.gfx"))
    ipics = set(re.findall(r'name\s*=\s*"GFX_idea_([^"]+)"', ig))
    badpic = [(i["id"], i["picture"]) for i in IDEAS if i["picture"] not in ipics]
    if badpic:
        raise SystemExit(f"Idea pictures missing: {badpic}")
    defined = {i["id"] for i in IDEAS} | own_ideas()
    used = set()
    for x in F:
        for e in x["eff"]:
            used |= set(re.findall(r"(mdr_pak_[a-z0-9_]+)", e)) & {n for n in re.findall(r"(?:add_ideas = |idea = |remove_ideas = |add_idea = |remove_idea = |has_idea = )(mdr_pak_[a-z0-9_]+)", e)}
    unknown = sorted(used - defined)
    if unknown:
        print("WARNING spirits used but not defined:", unknown)
    gfxall = set(re.findall(r'name\s*=\s*"(GFX_[^"]+)"', ig))
    badev = [(e["num"], e["pic"]) for e in EVENTS if e["pic"] not in gfxall]
    if badev:
        raise SystemExit(f"Event pictures missing: {badev}")
    evdef = {f"mdr_pak.{e['num']}" for e in EVENTS}
    effdef = set(re.findall(r"^(mdr_pak_[a-z0-9_]+) = \{", (ROOT / "common/scripted_effects/mdr_pakistan.txt").read_text(encoding="utf-8"), re.M)) if (ROOT / "common/scripted_effects/mdr_pakistan.txt").exists() else set()
    for x in F:
        for e in x["eff"]:
            for m in re.findall(r"id = (mdr_pak\.\d+)", e):
                if m not in evdef:
                    print("WARNING event not defined:", m, "in", x["id"])
            for m in re.findall(r"^(mdr_pak_[a-z0-9_]+) = yes", e, re.M):
                if m not in effdef:
                    print("WARNING scripted effect not defined:", m, "in", x["id"])
    (ROOT / "common/national_focus/mdr_pakistan.txt").write_text(__import__("focus_layout").repack(tree, "mdr_pakistan_focus", 64), encoding="utf-8", newline="\n")
    for lang in ("spanish", "english"):
        (ROOT / f"localisation/{lang}/mdr_pakistan_focus_l_{lang}.yml").write_text(gen_loc(lang), encoding="utf-8-sig", newline="\n")
    (ROOT / "common/ideas/mdr_pakistan_ideas_gen.txt").write_text(gen_ideas(), encoding="utf-8", newline="\n")
    for lang in ("spanish", "english"):
        (ROOT / f"localisation/{lang}/mdr_pakistan_ideas_gen_l_{lang}.yml").write_text(gen_ideas_loc(lang), encoding="utf-8-sig", newline="\n")
    (ROOT / "events/mdr_pakistan_events.txt").write_text(gen_events(), encoding="utf-8", newline="\n")
    for lang in ("spanish", "english"):
        (ROOT / f"localisation/{lang}/mdr_pakistan_l_{lang}.yml").write_text(gen_events_loc(lang), encoding="utf-8-sig", newline="\n")
    rep = [(k, v) for k, v in Counter(x["icon"] for x in F).items() if v > 3]
    if rep:
        print("icons used more than 3 times:", rep)
    print(f"{len(F)} focuses, tree width {max_x}, {len(IDEAS)} spirits, {len(SHORTCUTS)} guides")


if __name__ == "__main__":
    main()
