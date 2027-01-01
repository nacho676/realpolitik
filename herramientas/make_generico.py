"""New branches of Millennium Dawn's generic focus tree (Realpolitik): generator.

The generic tree (generic_focus, common/national_focus/00_generic.txt) is what every country without its own tree gets. Our copy
of that file only gains the lines that name the branches (see actualizar_arboles.ps1); the branches are shared focuses of ours, so a
Millennium Dawn update does not touch them.

Writes:
  common/national_focus/mdr_generico.txt                 the branches (shared_focus)
  common/ideas/mdr_generico_ideas_gen.txt                spirits
  common/opinion_modifiers/mdr_generico_opinion_modifiers.txt
  events/mdr_generico_ramas_events.txt                   later consequences (generico_eventos.py)
  localisation/{spanish,english}/mdr_generico_*_l_*.yml
  common/national_focus/00_generic.txt                   only the block of references, if it is missing or old
The focuses live in herramientas/gen_ramas/*.py, one file per branch, run in this namespace with the helpers of arbol_comun.py.
Everything has to make sense for Luxembourg and for Chad: money is a share of GDP, never a fixed price, and what depends on the
country (coast, deposits, debt, war, government) goes in `available` and in the AI weights.

Run from the mod folder:  python herramientas/make_generico.py     (then the usual order after changing a tree, see CLAUDE.md)
"""
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"
PFX = "mdr_gen_"
# Top left corner of each branch: the free places under Millennium Dawn's own tree (columns -13 to 51, rows 0 to 10). What sits below row 18 for some
# countries (African Union, MERCOSUR, Gulf) is pushed down by bajar_conjuntas.py; the EU branch starts at column 3, row 18.
PLACE = {"W": (-14, 5), "T": (-14, 9), "D": (-14, 14), "M": (0, 9), "H": (16, 12), "E": (32, 10), "C": (37, 7), "F": (37, 13), "S": (47, 7)}
NUDGE = {"H10": -1, "H11": -1}         # columns moved by hand, where a line would run over a focus
ORDER = ["W", "T", "D", "M", "H", "E", "C", "F", "S"]
IN_ENV = {"F16", "F17", "F18", "F19", "F20", "F21", "F23"}      # branch E (environment): it keeps the ids it had when it was part of food

F, IDEAS, SHORTCUTS, TEXTS = [], [], [], {}


# ---------- effects ----------
def pp(n): return f"add_political_power = {n}"
def stab(v): return f"add_stability = {v}"
def ws(v): return f"add_war_support = {v}"
# Lesser spirits last some years (days): only the great choices stay for good, or a country would end up with forty of them.
TIMED = dict(frontera=1790, genericos=2510, titulos=1870, cascos=2230, cartel=1910, pesca=1870, bosque=2510, cumplidor=1830, compras=2190, de_afuera=1910, remesas=2050,
             red_publica=1870, operadoras=1870, escudo=2230, parque=2190, satelite=2470, mediador=1830, sin_limosnas=1870, donantes=1910, donante=1830, papeles=1790, diaspora=2150,
             cielos=1830, patrimonio=2230, festival=1910, escuelas_dep=2190, cine=2110, canal=2110, elefante=1830, sin_peces=1830, vacunas=2570, prevision=2570, silos=2470)


def idea(i): return tidea(i, TIMED[i]) if i in TIMED else f"add_ideas = {PFX}{i}"
def tidea(i, d): return f"add_timed_idea = {{ idea = {PFX}{i} days = {d} }}"
def rmidea(i): return f"if = {{ limit = {{ has_idea = {PFX}{i} }} remove_ideas = {PFX}{i} }}"
def upg(a, b): return f"if = {{ limit = {{ has_idea = {PFX}{a} }} swap_ideas = {{ remove_idea = {PFX}{a} add_idea = {PFX}{b} }} }}"
def exp(n): return f"army_experience = {n}"
def flag(x): return f"set_country_flag = {PFX}{x}"
def corr_down(): return "decrease_corruption = yes"
def corr_up(): return "increase_corruption = yes"
def growth(): return "increase_economic_growth = yes"
def pop(ideo, v): return f"add_popularity = {{ ideology = {ideo} popularity = {v} }}"


def money(p):
    """Treasury, in % of GDP (negative: spends)."""
    return f"set_temp_variable = {{ treasury_change = {{ value = gdp_total multiply = {f'{p / 100:.5f}'.rstrip('0')} }} }} modify_treasury_effect = yes"


def debt(p):
    """Debt, in % of GDP."""
    return f"set_temp_variable = {{ debt_change = {{ value = gdp_total multiply = {f'{p / 100:.5f}'.rstrip('0')} }} }} modify_debt_effect = yes"


def fac(name, n):
    """Opinion of one of Millennium Dawn's internal factions (does nothing where it does not exist)."""
    return f"set_temp_variable = {{ temp_opinion = {n} }} change_{name}_opinion = yes"


def gov(v):
    """Popularity of the party in office."""
    return ("set_temp_variable = { party_index = ruling_party } " f"set_temp_variable = {{ party_popularity_increase = {v} }} "
            f"set_temp_variable = {{ temp_outlook_increase = {v} }} change_relative_party_popularity = yes")


def home(n):
    """Domestic independence against foreign influence."""
    return f"set_temp_variable = {{ percent_change = {n} }} change_domestic_influence_percentage = yes"


def sway(tag, n):
    """`tag` gains n% influence over us."""
    return (f"if = {{ limit = {{ country_exists = {tag} NOT = {{ tag = {tag} }} }} set_temp_variable = {{ percent_change = {n} }} "
            f"set_temp_variable = {{ tag_index = {tag}.id }} set_temp_variable = {{ influence_target = THIS.id }} change_influence_percentage = yes }}")


OPINIONS = {"good_15": 15, "good_30": 30, "bad_15": -15, "bad_30": -30}


def opin(tag, m):
    assert m in OPINIONS
    return f"if = {{ limit = {{ country_exists = {tag} NOT = {{ tag = {tag} }} }} {tag} = {{ add_opinion_modifier = {{ target = ROOT modifier = {PFX}{m} }} }} }}"


def near(m):
    assert m in OPINIONS
    return f"every_neighbor_country = {{ add_opinion_modifier = {{ target = ROOT modifier = {PFX}{m} }} }}"


def works(*kinds):
    """Millennium Dawn's own building effects, with our price (money) instead of its fixed one."""
    return "set_temp_variable = { skip_payment = 1 } " + " ".join(f"one_random_{k} = yes" for k in kinds)


SHARED = {"mdr_electric_arc_furnace", "mdr_data_center", "mdr_smart_grid_center"}   # shares_slots = yes in common/buildings/mdr_buildings.txt


def build(btype, cond="", lvl=1, grant=""):
    """A building of ours in one state that meets cond."""
    locked = " include_locked = yes" if btype in SHARED else ""   # the game rejects it on buildings that do not use shared slots
    return (f"random_owned_controlled_state = {{ limit = {{ {cond} free_building_slots = {{ building = {btype} size > 0{locked} }} }} "
            f"{grant} add_building_construction = {{ type = {btype} level = {lvl} instant_build = yes }} }}")


def bonus(cat, b=0.33, uses=1):
    return f"add_tech_bonus = {{ name = @ID@ bonus = {b} uses = {uses} category = {cat} }}"


STRAT = {"war": "civil prep partial economy total", "res": "free royalties mixed state", "inv": "open approval partner banned",
         "agr": "market subsidy reserve selfsuf", "cli": "none goals tax neutral", "arm": "banned allies license free"}


def law(kind, n):
    """Strategic law (Economy and Security): sets the level, if it is not already there."""
    lv = f"mdr_{kind}_{STRAT[kind].split()[n - 1]}"
    return f"if = {{ limit = {{ NOT = {{ has_idea = {lv} }} }} set_temp_variable = {{ mdr_strat_target = {n} }} mdr_{kind}_set = yes }}"


CIVIL = {"assembly": "mdr_assembly_free mdr_assembly_regulated mdr_assembly_restricted mdr_assembly_banned", "ngo": "mdr_ngo_free mdr_ngo_registered mdr_ngo_foreign_agents mdr_ngo_banned",
         "union": "mdr_unions_free mdr_unions_regulated mdr_unions_state mdr_unions_banned",
         "surveillance": "mdr_privacy_protected mdr_surveillance_judicial mdr_surveillance_mass mdr_surveillance_total"}


def civil(kind, n):
    lv = CIVIL[kind].split()[n - 1]
    return f"if = {{ limit = {{ NOT = {{ has_idea = {lv} }} }} set_temp_variable = {{ mdr_civil_target = {n} }} mdr_{kind}_set = yes }}"


def media(step):
    """One step of the media law: +1 tighter, -1 freer."""
    return (f"if = {{ limit = {{ has_variable = mdr_media_level }} set_temp_variable = {{ mdr_media_target = mdr_media_level }} add_to_temp_variable = {{ mdr_media_target = {step} }} "
            "clamp_temp_variable = { var = mdr_media_target min = 1 max = 5 } mdr_media_set_level = yes }")


def _meter(key, var, n, es, en):
    s = f"+{n}" if n > 0 else str(n)
    col = "R" if n > 0 else "G"
    return note(f"{key}_{'up' if n > 0 else 'dn'}{abs(n)}", f"{es}: §{col}{s}§!", f"{en}: §{col}{s}§!",
                f"if = {{ limit = {{ has_variable = {var} }} add_to_variable = {{ {var} = {n} }} clamp_variable = {{ var = {var} min = 0 max = 100 }} }}")


def unrest(n): return _meter("unrest", "mdr_unrest_hidden", n, "Descontento oculto", "Hidden unrest")
def protest(n): return _meter("protest", "protest_strength", n, "Fuerza de las protestas", "Protest strength")


# ---------- the tree ----------
def idea_def(iid, picture, mods, es, en, des, den):
    IDEAS.append(dict(id=PFX + iid, picture=picture, mods=mods, es=es, en=en, des=des, den=den))


def shortcut(key, target, es, en):
    SHORTCUTS.append((key, PFX + target, es, en))


def aim(base, *mods):
    return (base, mods)


def f(fid, pre, icon, filt, eff, es, en, des, den, cost=None, mutex=(), avail=None, ai=1, bypass=None):
    F.append(dict(id=PFX + fid, pre=[[PFX + p for p in g] for g in pre], mutex=[PFX + m for m in mutex], cost=7 if cost in (None, 10) else cost, icon=icon, filt=filt,
                  eff=[e.replace("@ID@", PFX + fid) for e in eff], avail=avail, ai=ai, es=es, en=en, des=des, den=den, bypass=bypass, branch="E" if fid in IN_ENV else fid[0]))


POL, ECO, IND, DIP, FOR = "FOCUS_FILTER_POLITICAL", "FOCUS_FILTER_ECONOMY", "FOCUS_FILTER_INDUSTRY", "FOCUS_FILTER_DIPLOMACY", "FOCUS_FILTER_FOREIGN_POLICY"
STA, INT, COR, EXP = "FOCUS_FILTER_STABILITY", "FOCUS_FILTER_INTERNAL_AFFAIRS", "FOCUS_FILTER_CORRUPTION", "FOCUS_FILTER_EXPENDITURE"
RES, RSC, ENV, FCT = "FOCUS_FILTER_RESEARCH", "FOCUS_FILTER_RESOURCE", "FOCUS_FILTER_ENVIRONMENT", "FOCUS_FILTER_INTERNAL_FACTION"
ARM = "FOCUS_FILTER_ARMY_XP"

# What the AI looks at
VOTES, NOVOTES = "has_elections = yes", "has_elections = no"
LEFT = "has_government = communism"
WEST = "has_government = democratic"
POOR, MID, RICH = "check_variable = { gdp_per_capita < 7 }", "check_variable = { gdp_per_capita > 13 }", "check_variable = { gdp_per_capita > 23 }"
SHAKY, FIRM = "has_stability < 0.41", "has_stability > 0.57"
WAR = "has_war = yes"
BROKE = "OR = { check_variable = { interest_rate > 9 } check_variable = { treasury < 0 } }"
INDEBTED = "check_variable = { debt_ratio > 0.73 }"
CLEAN, CROOKED = "OR = { has_idea = corruption_level_01 has_idea = corruption_level_02 has_idea = corruption_level_03 }", "OR = { has_idea = corruption_level_07 has_idea = corruption_level_08 has_idea = corruption_level_09 has_idea = corruption_level_10 }"
HUNGRY = "check_variable = { mdr_food_self_sufficiency < 73 }"

import arbol_comun  # noqa: E402
arbol_comun.install(globals(), "gen", "GEN")


def fire(n, days):
    """A later consequence: the event is not announced by name, only that something will come of it."""
    txt(f"{PFX}tt_later", "§YTraerá consecuencias más adelante.§!", "§YThis will have consequences later on.§!")
    return f"custom_effect_tooltip = {PFX}tt_later\n\t\thidden_effect = {{ country_event = {{ id = mdr_genx.{n} days = {days} random_days = {max(days // 7, 5)} }} }}"


def gen(*ids):
    """Any of these focuses of Millennium Dawn's generic tree."""
    s = " ".join(f"has_completed_focus = GENERIC_{i}" for i in ids)
    return s if len(ids) == 1 else f"OR = {{ {s} }}"


COAST = tt("coast", "controls_a_coastal_state = yes", "Tenemos costa.", "We have a coast.")
PEACE = "has_war = no"


def deposit(*kinds):
    s = " ".join(f"mdr_{k}_deposit > 0" for k in kinds)
    return f"any_owned_state = {{ {s if len(kinds) == 1 else 'OR = { ' + s + ' }'} }}"


def load_branches():
    for p in sorted((ROOT / "herramientas/gen_ramas").glob("*.py")):
        exec(compile(p.read_text(encoding="utf-8"), str(p), "exec"), globals())


# ---------- output ----------
def spends(x):
    return sum(-float(v) for v in re.findall(r"treasury_change = \{ value = gdp_total multiply = (-?[\d.]+)", " ".join(x["eff"])))


def gen_tree(pos, roads):
    out = ["# Generated by herramientas/make_generico.py. Do not edit by hand.", "# Our branches of the generic tree (generic_focus): 00_generic.txt names the first focus of each.", ""]
    root = {x["branch"]: x["id"] for x in F if not x["pre"]}
    for x in sorted(F, key=lambda x: (ORDER.index(x["branch"]), pos[x["id"]][1], pos[x["id"]][0])):
        r = root[x["branch"]]
        px, py = pos[x["id"]]
        out += ["shared_focus = {", f"\tid = {x['id']}", f"\ticon = {arbol_comun.own_icon(x['id'], x['icon'])}"]
        if x["id"] == r:
            out += [f"\tx = {px}", f"\ty = {py}"]
        else:
            out += [f"\tx = {px - pos[r][0]}", f"\ty = {py - pos[r][1]}", f"\trelative_position_id = {r}"]
        out.append(f"\tcost = {x['cost']}")
        for g in x["pre"]:
            out.append("\tprerequisite = { " + " ".join(f"focus = {p}" for p in g) + " }")
        if x["mutex"]:
            out.append("\tmutually_exclusive = { " + " ".join(f"focus = {m}" for m in x["mutex"]) + " }")
        out.append("\tsearch_filters = { " + " ".join(x["filt"]) + " }")
        if x["avail"]:
            out.append(f"\tavailable = {{ {x['avail']} }}")
        if x.get("bypass"):
            out.append(f"\tbypass = {{ {x['bypass']} }}")
        out += ["\tcompletion_reward = {", f"\t\tlog = \"[GetDateText]: [Root.GetName]: Focus {x['id']}\""]
        # history marks as done what a country did before August 2020 (generico_caminos.py): no reward while that flag is on
        out += ["\t\tif = {", f"\t\t\tlimit = {{ NOT = {{ has_country_flag = {PFX}loading }} }}"] + ["\t\t\t" + e.replace("\n", "\n\t") for e in x["eff"]] + ["\t\t}"]
        out.append("\t}")
        base, mods = x["ai"] if isinstance(x["ai"], tuple) else (x["ai"], ())
        out += ["\tai_will_do = {", f"\t\tbase = {base}"]
        out += [f"\t\tmodifier = {{ factor = {k} {t} }}" for k, t in mods]
        i = x["id"][len(PFX):]
        if x["mutex"]:
            out.append(f"\t\tmodifier = {{ factor = 0 NOT = {{ {PFX}road_{i} = yes }} }}")
        if i in roads.has_early:
            out.append(f"\t\tmodifier = {{ factor = 0 {PFX}early_{i} = yes }}")
        if i in roads.has_now:
            out.append(f"\t\tmodifier = {{ factor = 7.3 {PFX}now_{i} = yes }}")
        if spends(x) > 0.0019:
            out.append(f"\t\tmodifier = {{ factor = 0.3 {BROKE} }}")
        if spends(x) > 0:
            out.append("\t\tmodifier = { factor = 0 has_active_mission = bankruptcy_incoming_collapse }")
        elif spends(x) < 0:      # it brings money in: what a country about to go bankrupt looks for
            out.append("\t\tmodifier = { factor = 1.9 has_active_mission = bankruptcy_incoming_collapse }")
        out += ["\t}", "}", ""]
    return "\n".join(out)


def q(s):
    assert '"' not in s, s
    return s


def gen_loc(es):
    out = [f"l_{'spanish' if es else 'english'}:"]
    for key, _t, a, b in SHORTCUTS:
        out.append(f' {PFX}sc_{key}: "{q(a if es else b)}"')
    for x in F:
        out += [f' {x["id"]}: "{q(x["es"] if es else x["en"])}"', f' {x["id"]}_desc: "{q(x["des"] if es else x["den"])}"']
    for m, v in OPINIONS.items():
        a, b = {"good_15": ("Buen gesto", "A Good Gesture"), "good_30": ("Favor recordado", "A Favour Remembered"), "bad_15": ("Mal gesto", "A Bad Gesture"), "bad_30": ("Ofensa recordada", "An Offence Remembered")}[m]
        out.append(f' {PFX}{m}: "{a if es else b}"')
    out += arbol_comun.text_lines(globals(), es)
    return "\n".join(out) + "\n"


def gen_ideas():
    out = ["# Generated by herramientas/make_generico.py (idea_def). Do not edit by hand.", "ideas = {", "\tcountry = {"]
    for i in IDEAS:
        out += [f"\t\t{i['id']} = {{", f"\t\t\tpicture = {i['picture']}", "\t\t\tallowed = { always = no }", "\t\t\tallowed_civil_war = { always = yes }", "\t\t\tmodifier = {"]
        out += [f"\t\t\t\t{k} = {v}" for k, v in i["mods"].items()]
        out += ["\t\t\t}", "\t\t}"]
    return "\n".join(out + ["\t}", "}", ""])


# The forks of Millennium Dawn's own generic tree: which option the AI takes. One is true in every fork; `not` names the ones before it.
def _fork(*opts):
    """Options in order: the first whose condition holds is the road; the last one needs none."""
    out, prev = {}, []
    for i, cond in opts:
        nots = f"NOT = {{ OR = {{ {' '.join(prev)} }} }} " if prev else ""
        out[i] = (nots + cond or "always = yes", i)
        prev.append(f"AND = {{ {cond} }}")
    return out


MD_ROADS = {
    **_fork(("the_west", "has_government = democratic"), ("eastern_emergence", "has_government = communism"), ("the_nationalist_rise", "has_government = nationalist"),
            ("the_salafist_rise", "has_government = fascism has_idea = sunni"), ("non_aligned", "")),
    **_fork(("decentralization", "has_elections = yes NOT = { has_stability < 0.41 }"), ("centralization", "")),
    **_fork(("interventionism", "OR = { has_idea = NATO_member is_in_faction = yes has_government = nationalist has_government = fascism }"), ("neutrality", "")),
    **_fork(("improved_worker_productivity", "check_variable = { gdp_per_capita > 13 }"), ("the_manpower_solution", "")),
    **_fork(("emphasize_autarkic_measures", "has_elections = no NOT = { has_government = democratic }"), ("reaching_to_the_global_market", "")),
    **_fork(("commercialized_agriculture_investments", "OR = { mdr_gen_road_F4 = yes check_variable = { gdp_per_capita > 13 } }"), ("subsistence_agriculture_investments", "")),
    **_fork(("fossil_powerplant", "OR = { any_owned_state = { mdr_oil_deposit > 0 } mdr_gen_road_F18 = yes }"), ("renewable_retooling", "")),
    **_fork(("reinforced_electric_grid", "OR = { mdr_gen_road_F17 = yes has_war = yes }"), ("high_capacity_electric_grid", "")),
    **_fork(("build_churches", "OR = { has_idea = the_priesthood has_idea = the_ulema has_idea = the_clergy } check_variable = { gdp_per_capita < 23 }"), ("emphasize_separation_of_church_and_state", "")),
    **_fork(("secret_weapons_program", "has_elections = no gdp_total_greater_than_200 = yes has_nuclear_reactors = yes"), ("domestic_naval_research", "any_owned_state = { is_coastal = yes } num_of_naval_factories > 4"),
            ("domestic_aircraft_research", "check_variable = { gdp_per_capita > 23 }"), ("domestic_vehicle_research", "")),
    **_fork(("aircraft_carriers", "has_at_least_major_power_status = yes"), ("light_helicopter_operators", "")),
    **_fork(("specialized_mechanized_battalions", "check_variable = { gdp_per_capita > 23 }"), ("rangers_and_light_infantry", "")),
}
ROAD_NOTE = "# Realpolitik: AI road (make_generico.py)"


def ai_roads(t):
    """The AI of our copy of the generic tree takes one option in each fork of Millennium Dawn, never by chance."""
    t = re.sub(r"(?m)^[^\n]*" + re.escape(ROAD_NOTE) + r"\n", "", t)
    forks = {x.strip() for x in re.findall(r"id = GENERIC_(\w+)(?:(?!\n\tfocus = ).)*?mutually_exclusive", t, re.S)}
    assert forks == set(MD_ROADS), ("forks of the generic tree changed", forks ^ set(MD_ROADS))
    for i in MD_ROADS:
        a = t.index(f"\t\tid = GENERIC_{i}\n")
        b = t.index("ai_will_do = {", a)
        assert "\n\tfocus = {" not in t[a:b], i
        line = f"\t\t\tmodifier = {{ factor = 0 NOT = {{ {PFX}road_{i} = yes }} }} {ROAD_NOTE}\n"
        m = re.compile(r"ai_will_do = \{ (base = \d+) \}").match(t, b)
        if m:
            t = t[:b] + f"ai_will_do = {{\n\t\t\t{m[1]}\n{line}\t\t}}" + t[m.end():]
        else:
            e = t.index("\n", t.index("base = ", b)) + 1
            t = t[:e] + line + t[e:]
    return t


def references():
    """The block of 00_generic.txt that names our branches and their buttons. actualizar_arboles.ps1 adds the same text."""
    roots = {x["branch"]: x["id"] for x in F if not x["pre"]}
    out = ["\t# Realpolitik: our branches (mdr_generico.txt, herramientas/make_generico.py)"]
    out += [f"\tshared_focus = {roots[b]}" for b in ORDER]
    for key, t, _a, _b in SHORTCUTS:
        out += ["\tshortcut = {", f"\t\tname = {PFX}sc_{key}", f"\t\ttarget = {t}", "\t\tscroll_wheel_factor = 0.80", "\t}"]
    return "\n".join(out + ["\t# Realpolitik: end of our branches", ""])


def hook():
    blk = references()
    (ROOT / "herramientas/gen_ramas/referencias.txt").write_text(blk, encoding="utf-8", newline="\n")
    p = ROOT / "common/national_focus/00_generic.txt"
    raw = p.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    t = re.sub(r"(?s)\t# Realpolitik: our branches.*?\t# Realpolitik: end of our branches\n", "", raw.replace("\r\n", "\n"))
    anchor = "\tshared_focus = BNL_benelux_union_treaty\n"
    assert t.count(anchor) == 1, "00_generic.txt: the line of the Benelux tree is not there once"
    new = ai_roads(t.replace(anchor, anchor + blk)).replace("\n", nl)
    if new != raw:
        p.write_bytes(new.encode("utf-8"))


def place():
    """Every branch in its corner (PLACE), as tight as Millennium Dawn's: two columns between focuses, also between exclusive ones."""
    import arg_layout
    was = arg_layout.GAP, arg_layout.MUTEX_GAP, arg_layout.CLIQUE_GAP
    arg_layout.GAP = arg_layout.MUTEX_GAP = arg_layout.CLIQUE_GAP = 2
    pos, cut = {}, lambda i: i[len(PFX):]
    for b, (x0, y0) in PLACE.items():
        items = [dict(id=cut(x["id"]), pre=[[cut(p) for p in g] for g in x["pre"]], mutex=[cut(m) for m in x["mutex"]]) for x in F if x["branch"] == b]
        p, crossings, _apart, over = arg_layout._search(items)
        for i, (x, y) in p.items():
            pos[PFX + i] = (x + x0 + NUDGE.get(i, 0), y + y0)
        print(f"  {b}: {len(items)} focuses, {max(v[0] for v in p.values()) + 1} x {max(v[1] for v in p.values()) + 1}, {crossings} crossings, {over} lines over a focus")
    arg_layout.GAP, arg_layout.MUTEX_GAP, arg_layout.CLIQUE_GAP = was
    # nothing on top of anything, Millennium Dawn's focuses included
    md, spot = (ROOT / "common/national_focus/00_generic.txt").read_text(encoding="utf-8"), dict(pos)
    for m in re.finditer(r"(?s)\n\tfocus = \{(.*?)\n\t\}", md):
        g = lambda k: re.search(rf"\n\t\t{k} = (\S+)", m[1])
        a = spot[g("relative_position_id")[1]] if g("relative_position_id") else (0, 0)
        spot[g("id")[1]] = (float(g("x")[1]) + a[0], float(g("y")[1]) + a[1])
    assert len(spot) == len(pos) + 158, ("the generic tree of Millennium Dawn changed: check PLACE", len(spot) - len(pos))
    rows = {}
    for i, (x, y) in spot.items():
        rows.setdefault(y, []).append((x, i))
    for l in rows.values():
        l.sort()
        close = [(a[1], b[1]) for a, b in zip(l, l[1:]) if b[0] - a[0] < 2 and (a[1] in pos or b[1] in pos)]
        assert not close, ("focuses on top of each other: check PLACE", close)
    return pos


def main():
    load_branches()
    gfx = "".join(p.read_text(encoding="utf-8", errors="replace") for p in (MD / "interface").glob("goals*.gfx"))
    icons = set(re.findall(r'name\s*=\s*"([^"]+)"', gfx))
    miss = sorted({(x["id"], x["icon"]) for x in F if x["icon"] not in icons})
    assert not miss, ("icons missing in Millennium Dawn", miss)
    ig = "".join(p.read_text(encoding="utf-8", errors="replace") for p in (MD / "interface").glob("*.gfx"))
    pics = set(re.findall(r'name\s*=\s*"GFX_idea_([^"]+)"', ig))
    miss = sorted({(i["id"], i["picture"]) for i in IDEAS if i["picture"] not in pics})
    assert not miss, ("idea pictures missing in Millennium Dawn", miss)
    dup = [k for k, v in Counter(i["id"] for i in IDEAS).items() if v > 1]
    assert not dup, dup
    arbol_comun.finish(globals(), ORDER, icons)
    import generico_eventos
    fired = generico_eventos.write(globals())
    text = " ".join(" ".join(x["eff"]) for x in F)
    used = set(re.findall(r"\b" + PFX + r"([a-z]\w*)", text + fired))
    known = {i["id"][len(PFX):] for i in IDEAS}
    asked = set(re.findall(r"(?:idea|add_ideas|remove_ideas|remove_idea|add_idea) = " + PFX + r"(\w+)", text + fired))
    assert asked <= known, ("spirits not defined", asked - known)
    assert known <= used, ("spirits nobody gives", known - used)
    import generico_caminos
    roads = generico_caminos.Roads(F)
    triggers = roads.triggers()
    pos = place()
    w = lambda rel, s, bom=False: (ROOT / rel).write_text(s, encoding="utf-8-sig" if bom else "utf-8", newline="\n")
    w("common/national_focus/mdr_generico.txt", gen_tree(pos, roads))
    w("common/ideas/mdr_generico_ideas_gen.txt", gen_ideas())
    w("common/opinion_modifiers/mdr_generico_opinion_modifiers.txt", "# Generated by herramientas/make_generico.py. Do not edit by hand.\nopinion_modifiers = {\n"
      + "".join(f"\t{PFX}{k} = {{\n\t\tvalue = {v}\n\t\tdecay = 0.17\n\t}}\n" for k, v in OPINIONS.items()) + "}\n")
    for lang in ("spanish", "english"):
        es = lang == "spanish"
        w(f"localisation/{lang}/mdr_generico_focus_l_{lang}.yml", gen_loc(es), True)
        w(f"localisation/{lang}/mdr_generico_ideas_gen_l_{lang}.yml", f"l_{lang}:\n" + "".join(
            f' {i["id"]}: "{q(i["es" if es else "en"])}"\n {i["id"]}_desc: "{q(i["des" if es else "den"])}"\n' for i in IDEAS), True)
    w("common/scripted_triggers/mdr_generico_triggers.txt", triggers + "\n" + "\n".join(f"{PFX}road_{i} = {{ {c} }}" for i, (c, _x) in MD_ROADS.items()) + "\n")
    hook()
    print(f"{len(F)} focuses, columns {min(v[0] for v in pos.values())} to {max(v[0] for v in pos.values())}, rows to {max(v[1] for v in pos.values())}, {len(IDEAS)} spirits")


if __name__ == "__main__":
    if "--gancho" in sys.argv:      # only our lines of 00_generic.txt (references and AI roads): actualizar_arboles.ps1, after copying it again
        load_branches()
        hook()
    else:
        main()
