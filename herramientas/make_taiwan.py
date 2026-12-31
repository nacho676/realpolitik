"""Taiwan focus tree (Realpolitik): focus table and generator.

Writes:
  common/national_focus/mdr_taiwan.txt
  localisation/{spanish,english}/mdr_taiwan_focus_l_*.yml
  common/ideas/mdr_taiwan_ideas_gen.txt and localisation/*/mdr_taiwan_ideas_gen_l_*.yml (spirits from idea_def)
The bulk of the tree lives in herramientas/twn_ramas/*.py (one file per branch), run in this namespace.
Hand-written parts: events/mdr_taiwan_events.txt, common/scripted_effects/mdr_taiwan.txt,
common/opinion_modifiers/mdr_taiwan_opinions.txt.
Icons are Millennium Dawn sprites (interface/goals*.gfx); the script checks every name exists.

Run from the mod folder:  python herramientas/make_taiwan.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"

# Island states (Taipei, Kaohsiung, Hualien, Hsinchu, Taichung, Tainan, Penghu)
TPE, KHH, HUA, HSZ, TXG, TNN, PEN = 598, 599, 600, 1155, 1156, 1157, 1158
CHI_CAPITAL = 547
# MD party slots in Taiwan: KMT (conservatism), DPP (liberalism), PFP (neutral conservatism), TSU/NP-like slot 18
P_KMT, P_DPP, P_PFP, P_TSU = 1, 2, 14, 18
BLUE = "check_variable = { ruling_party = 1 }"   # KMT governs
GREEN = "check_variable = { ruling_party = 2 }"  # DPP governs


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
def flag(f): return f"set_country_flag = {f}"
def corr_down(): return "decrease_corruption = yes"
def corr_up(): return "increase_corruption = yes"
def growth(): return "increase_economic_growth = yes"
def claim(s): return f"add_state_claim = {s}"
def tech(cat, bonus=0.15, uses=1, name="mdr_twn_tech_bonus"):
    return f"add_tech_bonus = {{ name = {name} bonus = {bonus} uses = {uses} category = {cat} }}"
def ev(i, days=None):
    return f"country_event = {{ id = mdr_twn.{i}" + (f" days = {days}" if days else "") + " }"


def money(b):
    return f"set_temp_variable = {{ treasury_change = {b} }}\n\t\t\tmodify_treasury_effect = yes"


def party(idx, v):
    return (f"set_temp_variable = {{ party_index = {idx} }}\n\t\t\tset_temp_variable = {{ party_popularity_increase = {v} }}\n"
            f"\t\t\tset_temp_variable = {{ temp_outlook_increase = {v} }}\n\t\t\tchange_relative_party_popularity = yes")


def build(state, btype, lvl=1):
    return (f"{state} = {{ add_building_construction = {{ type = {btype} level = {lvl} instant_build = yes }} }}")


def opin(tag, mod):
    return f"if = {{ limit = {{ country_exists = {tag} }} {tag} = {{ add_opinion_modifier = {{ target = ROOT modifier = {mod} }} }} }}"


def pop(tag, v):
    """Our opinion modifier is applied from the other country towards us."""
    return opin(tag, f"mdr_twn_rel_neg_{abs(v)}" if v < 0 else f"mdr_twn_rel_{v}")


# ---------- the tree ----------
# (id, prerequisites [AND of OR-groups], exclusive, cost, icon, filters, effects, available, ai, es, en, desc_es, desc_en)
F = []
IDEAS = []      # spirits made by idea_def, written to mdr_taiwan_ideas_gen.txt
SHORTCUTS = []  # (key, target focus id, es, en): the guide buttons at the bottom left of the tree


def idea_def(iid, picture, mods, es, en, des, den):
    IDEAS.append(dict(id=iid, picture=picture, mods=mods, es=es, en=en, des=des, den=den))


def shortcut(key, target, es, en):
    SHORTCUTS.append((key, f"mdr_twn_{target}", es, en))


def aim(base, *mods):
    """ai_will_do with conditional factors: aim(10, (2, 'has_government = democratic'), (0.3, 'is_in_war = yes'))."""
    return (base, mods)


# An AI Taiwan never takes ahistorical paths before 2030 (a human may): add HB to the mods of such a focus.
HB = (0, "mdr_ai_hist_war_blocked = yes")


def f(fid, pre, cost, icon, filt, eff, es, en, des, den, mutex=(), avail=None, ai=10, bypass=None):
    F.append(dict(id=f"mdr_twn_{fid}", pre=[[f"mdr_twn_{p}" for p in g] for g in pre],
                  mutex=[f"mdr_twn_{m}" for m in mutex], cost=cost, icon=icon, filt=filt, eff=eff, avail=avail,
                  ai=ai, es=es, en=en, des=des, den=den, bypass=bypass, branch=fid[0]))


POL, ECO, DIP, MIL, STA, INT = ("FOCUS_FILTER_POLITICAL", "FOCUS_FILTER_ECONOMY", "FOCUS_FILTER_DIPLOMACY",
                                "FOCUS_FILTER_ARMY_XP", "FOCUS_FILTER_STABILITY", "FOCUS_FILTER_INTERNAL_AFFAIRS")
COR = "FOCUS_FILTER_CORRUPTION"
FOR, EXP, MLAW = "FOCUS_FILTER_FOREIGN_POLICY", "FOCUS_FILTER_EXPENDITURE", "FOCUS_FILTER_MILITARY_LAWS"
ARM, NAV, AIR = "FOCUS_FILTER_ARMY", "FOCUS_FILTER_NAVY", "FOCUS_FILTER_AIR_XP"
IND, RES, RSC, ENV = "FOCUS_FILTER_INDUSTRY", "FOCUS_FILTER_RESEARCH", "FOCUS_FILTER_RESOURCE", "FOCUS_FILTER_ENVIRONMENT"


# Order of the branches in the tree (layout: arbol_comun.layout)
ORDER = ["P", "K", "X", "D", "M", "R", "C", "E", "S", "I"]


def gen_tree(icons):
    import arbol_comun
    arbol_comun.finish(globals(), ORDER, icons)
    __import__("gobiernos").apply(F, "TAI")   # who governs after each focus (herramientas/gobiernos.py)
    pos, max_x = arbol_comun.layout(F, ORDER)
    out = ["# Generated by herramientas/make_taiwan.py. Do not edit by hand.",
           "focus_tree = {", "\tid = mdr_taiwan_focus",
           "\tshared_focus = mdr_demo_root # Realpolitik: hidden demography branch (common/national_focus/mdr_demography.txt)",
           "\tcountry = {", "\t\tbase = 0", "\t\tmodifier = { add = 10 original_tag = TAI }", "\t}",
           "\tdefault = no", "\treset_on_civilwar = no",
           "\tinitial_show_position = { focus = mdr_twn_P0 }",
           f"\tcontinuous_focus_position = {{ x = 50 y = 1700 }}", ""]
    for key, target, _es, _en in SHORTCUTS:
        out += ["\tshortcut = {", f"\t\tname = mdr_twn_sc_{key}", f"\t\ttarget = {target}", "\t\tscroll_wheel_factor = 0.80", "\t}"]
    if SHORTCUTS:
        out.append("")
    missing = []
    for x in F:
        if x["icon"] not in icons:
            missing.append((x["id"], x["icon"]))
        px, py = pos[x["id"]]
        out += ["\tfocus = {", f"\t\tid = {x['id']}", f"\t\ticon = {arbol_comun.own_icon(x['id'], x['icon'])}", f"\t\tx = {px}", f"\t\ty = {py}",
                f"\t\tcost = {x['cost']}"]
        for g in x["pre"]:
            out.append("\t\tprerequisite = { " + " ".join(f"focus = {p}" for p in g) + " }")
        if x["mutex"]:
            out.append("\t\tmutually_exclusive = { " + " ".join(f"focus = {m}" for m in x["mutex"]) + " }")
        if x["avail"]:
            out.append(f"\t\tavailable = {{ {x['avail']} }}")
        if x["bypass"]:
            out.append(f"\t\tbypass = {{ {x['bypass']} }}")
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
                out.append(f"\t\t\tmodifier = {{ {fac if isinstance(fac, str) else f'factor = {fac}'} {trig} }}")
            out.append("\t\t}")
        else:
            out.append(f"\t\tai_will_do = {{ base = {x['ai']} }}")
        out += ["\t}", ""]
    out += ["}", ""]
    return "\n".join(out), missing, max_x


def gen_loc(lang):
    es = lang == "spanish"
    out = [f"l_{lang}:", f' mdr_taiwan_focus: "{"Taiwán" if es else "Taiwan"}"']
    for key, _t, ses, sen in SHORTCUTS:
        out.append(f' mdr_twn_sc_{key}: "{(ses if es else sen).replace(chr(34), chr(39))}"')
    for x in F:
        name = (x["es"] if es else x["en"]).replace('"', "'")
        desc = (x["des"] if es else x["den"]).replace('"', "'")
        out += [f' {x["id"]}: "{name}"', f' {x["id"]}_desc: "{desc}"']
    out += __import__("arbol_comun").text_lines(globals(), es)
    return "\n".join(out) + "\n"


def gen_ideas():
    out = ["# Generated by herramientas/make_taiwan.py (idea_def). Do not edit by hand.", "ideas = {", "\tcountry = {"]
    for i in IDEAS:
        out += [f"\t\t{i['id']} = {{", f"\t\t\tpicture = {i['picture']}", "\t\t\tallowed = { always = no }",
                "\t\t\tallowed_civil_war = { always = yes }", "\t\t\tmodifier = {"]
        out += [f"\t\t\t\t{k} = {v}" for k, v in i["mods"].items() if k != "research_bonus"]
        out.append("\t\t\t}")
        if "research_bonus" in i["mods"]:
            out.append("\t\t\tresearch_bonus = {")
            out += [f"\t\t\t\t{k} = {v}" for k, v in i["mods"]["research_bonus"].items()]
            out.append("\t\t\t}")
        out.append("\t\t}")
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
    """Run every herramientas/twn_ramas/*.py in this namespace (they call f(), idea_def(), shortcut())."""
    for p in sorted((ROOT / "herramientas/twn_ramas").glob("*.py")):
        exec(compile(p.read_text(encoding="utf-8"), str(p), "exec"), globals())


def main():
    load_branches()
    gfx = "".join(p.read_text(encoding="utf-8", errors="replace") for p in (MD / "interface").glob("goals*.gfx"))
    icons = set(re.findall(r'name\s*=\s*"([^"]+)"', gfx))
    tree, missing, max_x = gen_tree(icons)
    if missing:
        raise SystemExit("Icons missing in Millennium Dawn: " + ", ".join(f"{a}:{b}" for a, b in missing))
    ipics = set(re.findall(r'name\s*=\s*"GFX_idea_([^"]+)"', "".join(p.read_text(encoding="utf-8", errors="replace") for p in (MD / "interface").glob("*ideas*.gfx"))))
    bad = sorted({(i["id"], i["picture"]) for i in IDEAS if i["picture"] not in ipics})
    if bad:
        raise SystemExit("Idea pictures missing in Millennium Dawn: " + ", ".join(f"{a}:{b}" for a, b in bad))
    ids = [x["id"] for x in F]
    assert len(ids) == len(set(ids)), "duplicate focus id"
    known = set(ids)
    for x in F:
        for g in x["pre"]:
            for p in g:
                assert p in known, (x["id"], p)
        for m in x["mutex"]:
            assert m in known, (x["id"], m)
    (ROOT / "common/national_focus/mdr_taiwan.txt").write_text(tree, encoding="utf-8", newline="\n")
    for lang in ("spanish", "english"):
        (ROOT / f"localisation/{lang}/mdr_taiwan_focus_l_{lang}.yml").write_text(gen_loc(lang), encoding="utf-8-sig", newline="\n")
    (ROOT / "common/ideas/mdr_taiwan_ideas_gen.txt").write_text(gen_ideas(), encoding="utf-8", newline="\n")
    for lang in ("spanish", "english"):
        (ROOT / f"localisation/{lang}/mdr_taiwan_ideas_gen_l_{lang}.yml").write_text(gen_ideas_loc(lang), encoding="utf-8-sig", newline="\n")
    for _k, t, _a, _b in SHORTCUTS:
        assert t in known, t
    from collections import Counter
    rep = [(k, v) for k, v in Counter(x["icon"] for x in F).items() if v > 3]
    if rep:
        print("icons used more than 3 times:", rep)
    import taiwan_eventos
    taiwan_eventos.write()
    __import__("focus_layout")._set_offset("mdr_taiwan_focus", int(max_x) + 4)
    print(f"{len(F)} focuses, tree width {max_x}, {len(IDEAS)} spirits, {len(SHORTCUTS)} guides")
    __import__("caminos_ia").events()


if __name__ == "__main__":
    main()
