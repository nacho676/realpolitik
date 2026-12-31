"""Shared tools to restructure the generated national trees (same method as arg_ramas/95_estructura.py).

A structure file (herramientas/<pais>_ramas/97_estructura.py, runs last) starts with
    import arbol_comun; arbol_comun.install(globals(), "mon", "MON")
and then says how the focuses connect. Ids are written without the mdr_xxx_ prefix.
    R(id, pre="A|B & C", ...)   rewires a focus: "|" are alternatives, "&" joins (every group is needed)
    N(id, pre, icon, ...)       new focus
    mx(a, b, ...)               mutually exclusive among themselves (ids may be defined later)
    drop(id, into)              removes a repeated focus; whoever needed it now needs `into`
    tt(key, trigger, es, en)    condition explained in words;  note(key, es, en, effect) same for effects
finish() (called by the generator before writing) resolves the exclusions, turns prerequisites on another branch into
`available` (no line crosses the tree) and checks that every focus can be reached.
"""
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLK = "mdr_ai_hist_war_blocked = yes"  # AI before 2030


def install(g, pfx, tag):
    P = f"mdr_{pfx}_"
    F, idea_def, aim = g["F"], g["idea_def"], g["aim"]
    TEXTS = g.setdefault("TEXTS", {})
    for x in F:
        x.setdefault("bypass", None)
    BY = {x["id"][len(P):]: x for x in F}
    pending = []

    def _pre(s):
        return [[P + p.strip() for p in grp.split("|")] for grp in s.split("&")] if s else []

    def txt(key, es, en):
        assert TEXTS.get(key, (es, en)) == (es, en), key
        TEXTS[key] = (es, en)

    def tt(key, trig, es, en):
        txt(f"{P}tt_{key}", es, en)
        return f"custom_trigger_tooltip = {{ tooltip = {P}tt_{key} {trig} }}"

    def note(key, es, en, hidden):
        txt(f"{P}tt_{key}", es, en)
        return f"custom_effect_tooltip = {P}tt_{key}\n\t\t\thidden_effect = {{ {hidden} }}"

    def done(*ids):
        s = " ".join(f"has_completed_focus = {P}{i}" for i in ids)
        return s if len(ids) == 1 else f"OR = {{ {s} }}"

    def mx(*ids):
        pending.append(ids)

    def drop(i, into=None):
        x = BY.pop(i)
        F.remove(x)
        for y in F:
            y["mutex"] = [m for m in y["mutex"] if m != x["id"]]
            y["pre"] = [g2 for g2 in ([p for p in ((P + into if (into and p == x["id"]) else p) for p in grp) if p != x["id"]]
                                      for grp in y["pre"]) if g2]
            y["pre"] = [list(dict.fromkeys(grp)) for grp in y["pre"]]
            if y["avail"] and x["id"] in y["avail"]:
                assert into, (y["id"], "available names a dropped focus", i)
                y["avail"] = re.sub(rf"\b{x['id']}\b", P + into, y["avail"])

    def R(i, pre=None, avail=None, add=(), ai=None, mutex=(), **kw):
        x = BY[i]
        if pre is not None:
            x["pre"] = _pre(pre)
        if avail is not None:
            x["avail"] = avail
        if ai is not None:
            x["ai"] = ai
        x["eff"] = list(kw.pop("eff", x["eff"])) + list(add)
        for k, v in kw.items():
            assert k in ("es", "en", "des", "den", "icon", "cost", "bypass", "filt"), k
            x[k] = v
        if mutex:
            mx(i, *mutex)

    def N(i, pre, icon, filt, eff, es, en, des, den, avail=None, ai=10, mutex=(), cost=10, bypass=None):
        assert i not in BY, "focus already exists: " + i
        g["f"](fid=i, pre=[], cost=cost, icon=icon, filt=filt, eff=list(eff), es=es, en=en, des=des, den=den, avail=avail, ai=ai)
        F[-1]["bypass"] = bypass
        BY[i] = F[-1]
        BY[i]["pre"] = _pre(pre)
        if mutex:
            mx(i, *mutex)

    def fire(n, days=0, to=None, ns=None):
        """country_event of the tree's own events (namespace mdr_<pfx>x), for us or for another country."""
        e = f"country_event = {{ id = {ns or 'mdr_' + pfx + 'x'}.{n}" + (f" days = {days}" if days else "") + " }"
        return f"if = {{ limit = {{ country_exists = {to} }} {to} = {{ {e} }} }}" if to else e

    def infl(who, target, pct):
        """`who` gains pct influence over `target` (tags)."""
        return (f"if = {{ limit = {{ country_exists = {who} country_exists = {target} }} set_temp_variable = {{ percent_change = {pct} }} "
                f"set_temp_variable = {{ tag_index = {who}.id }} set_temp_variable = {{ influence_target = {target}.id }} change_influence_percentage = yes }}")

    crisis = "OR = { has_idea = recession has_idea = depression has_active_mission = bankruptcy_incoming_collapse check_variable = { treasury < 0 } check_variable = { interest_rate > 13 } }"
    g.update(BY=BY, R=R, N=N, mx=mx, drop=drop, tt=tt, note=note, done=done, txt=txt, fire=fire, infl=infl, BLK=BLK,
             ALT=aim(1, (0, BLK)),
             CRISIS=tt("crisis", crisis, "Estamos en crisis: recesión, depresión, tesoro en rojo o una tasa de interés mayor a 13%.",
                       "We are in crisis: recession, depression, a treasury in the red or an interest rate above 13%."),
             DEBT=tt("debt", "check_variable = { debt_ratio > 0.57 }", "La deuda supera el 57% del PIB.", "Debt is above 57% of GDP."),
             CALM=tt("calm", "NOT = { has_idea = recession } NOT = { has_idea = depression } check_variable = { treasury > 0 }",
                     "La economía no está en recesión y el tesoro tiene fondos.", "The economy is not in recession and the treasury has funds."),
             BADLY=tt("shaken", "OR = { has_stability < 0.43 has_war = yes }", "La estabilidad es menor a 43% o estamos en guerra.",
                      "Stability is below 43% or we are at war."))
    g["_tree"] = dict(P=P, pending=pending, BY=BY, tag=tag)


# Look-alikes for the icons the trees repeat most: from the 4th use on, the least used alternative takes over.
ALIKE = {
    "Generic_Public_Works": ["focus_generic_public_works", "focus_generic_improve_roads", "generic_office_construct", "GENERIC_public_works", "focus_generic_industry_investment", "Brasilia_City"],
    "Generic_Policeman": ["generic_counter_insurgency_icon", "HK_police_department", "focus_generic_national_security", "MEX_Reform_police_training", "Ministry_of_internal_affairs_soo"],
    "Generic_Religious_Unity": ["Church_icon", "Second_church_icon", "focus_generic_conference", "Generic_Outside_Aid"],
    "Generic_Loadsamoney": ["generic_bank", "generic_banks", "focus_generic_financial_agreement", "focus_generic_stockpile_currency", "better_money"],
    "Generic_Ripping_Papers": ["Generic_Tear_Paper", "focus_generic_court", "Generic_Enough"],
    "Generic_Enough": ["Generic_Tear_Paper", "Danger_Focus_Alt2", "Generic_Barricade"],
    "Generic_Factionalism": ["Generic_Pawns", "Generic_Conservatism", "internal_faction"],
    "Generic_Maritime": ["generic_convoy", "generic_ship1", "generic_ship2", "focus_generic_merchant_fleet"],
    "Generic_Corporatism": ["focus_generic_industrialists", "Generic_Market_Socialism", "focus_generic_industrial_experts"],
    "Generic_Working_Class_Family": ["focus_generic_childcare", "focus_generic_welfare", "generic_housing"],
    "Generic_Red_Cross": ["generic_hospital", "generic_healthcare", "focus_generic_field_hostpital", "generic_hospital2"],
    "Generic_Command_Power": ["generic_drill", "Generic_Infantry_Training", "army_planning"],
    "Generic_Pyramid": ["focus_generic_conference", "Focus_Dice_Roll"],
    "Generic_Railroads": ["focus_generic_railroad", "Generic_Train", "amtrak"],
    "Generic_Woman": ["Generic_Woman2", "Generic_Working_Women", "focus_generic_women_in_military"],
    "Election_graphics": ["Election", "focus_generic_election", "elections_01", "election3"],
    "focus_generic_election": ["Election", "Election_graphics", "elections_01", "election3"],
    "focus_generic_commission": ["generic_government", "focus_generic_court", "focus_generic_improve_the_administration", "generic_mail"],
    "focus_generic_conference": ["focus_generic_league_of_nations", "Generic_Naval_Treaty", "Generic_Secret_Meeting", "accept_treaty"],
    "construct_factory": ["generic_factory", "focus_generic_mass_production", "generic_machinery", "focus_generic_industry_investment"],
    "ExpandTrade": ["generic_convoy", "Trade_with_the_east", "focus_generic_financial_agreement"],
    "economic_community": ["focus_generic_monetary_union", "ExpandTrade", "asian_bank"],
    "integrated_economies": ["focus_generic_monetary_union", "economic_community", "asian_investment"],
    "MEX_Allign_the_government": ["generic_government", "MEX_Mexican_government", "MEX_Federal_government_of_Mexico", "MEX_Begin_major_state_reforms", "MEX_The_three_powers"],
    "MEX_Reform_police_training": ["HK_police_department", "generic_counter_insurgency_icon", "focus_generic_national_security", "police", "arm_police_guard", "arm_police_bureau"],
    "Generic_Intelligence_Gathering": ["Generic_Espionage02", "Generic_Espionage04", "Generic_Disguise", "Intelligence_Comitee_Beret", "intelligence_exchange"],
    "Generic_Secret_Meeting": ["accept_treaty", "Generic_East_Vs_West", "Compromise_military_iran", "USA_diplomatic_corps", "aggressive_diplomacy"],
    "MEX_The_Mexican_army": ["army_marching", "Generic_Infantry_Training", "army_reform", "army_recruting", "MEX_Form_a_territorial_army"],
    "focus_generic_education": ["better_education", "Cambridge_Uni", "CHI_school", "book2", "book4", "blr_free_education"],
    "focus_generic_democratic_europe": ["american_partnerships", "USA_diplomatic_corps", "alliance", "association_agreement"],
    "Generic_Barricade": ["FRA_riot", "2012_protests", "algeria_riots", "algeria_protests", "Farmers_strike"],
    "MEX_Economic_reform": ["american_dream", "economic_growth", "BRA_economic_growth", "ExpandTrade"],
    "MEX_Erradicate_the_cartels": ["anti_mafia", "MEX_Destroy_the_carteles_unidos", "Generic_Transport_Helicopter"],
    "Focus_Dice_Roll": ["Focus_Roll_the_Dice", "Garcia_MArquez_election", "Generic_Pawns"],
    "MEX_Purge_corrupt_judges": ["alg_judge", "focus_generic_court", "icc_justice_court"],
    "MEX_Defy_the_constitution": ["algeria_president", "alg_dostor", "MEX_The_three_powers"],
    "MEX_Defend_the_constitution": ["Focus_Parliament_Constitution", "adopt_the_peoples_constitution", "alg_dostor"],
    "MEX_War_on_corruption": ["anti_corruption", "BRA_seize_corruption", "BLR_Anti_Corruption", "ARM_anti_corr"],
    "judiciary_reform": ["alg_judge", "focus_generic_court"],
    "MEX_Industrialize_the_north": ["generic_factory", "generic_machinery", "focus_generic_mass_production"],
    "MEX_Social_investments": ["focus_generic_welfare", "MEX_Socialism_in_rural_areas", "generic_housing", "focus_generic_low_cost_housing"],
    "economic_it": ["generic_office_construct", "free_internet", "focus_generic_industrial_experts"],
    "free_internet": ["Internet_party", "generic_mail"],
    "general_strike": ["Farmers_strike", "Generic_Barricade", "Focus_Socialist_Worker"],
    "Generic_African_Soldier": ["Generic_Infantry_Training", "generic_drill", "Generic_Soldier_Aiming"],
    "Generic_Political_Killing": ["Generic_Execution", "Skull_Focus"],
    "TAI_kmt": ["focus_CHI_dang_guo", "CHI_chinese_republic", "focus_CHI_restore_the_old_republic", "focus_PRC_restore_the_old_republic"],
    "TAI_dpp": ["DPP", "focus_CHI_enforce_virtues", "focus_generic_freedom_council", "Generic_Liberalism"],
    "mobilization_plan": ["Generic_Volunteer_Corps", "focus_generic_full_social_mobilization", "army_recruting"],
    "air_defense": ["sov_air_missile_defence", "Generic_CIWS"],
    "Generic_Tear_Paper": ["refuse_treaty", "refuse_treaty2", "Generic_Enough"],
    "TAI_forces": ["TAI_ground_forces", "TAI_soldier", "Generic_Soldiers_Defense"],
    "focus_DEN_national_unity": ["Generic_Morale_Bonus_Focus", "alliance", "Generic_Volunteer_Corps"],
}


def _icons(F, icons, keep=3):
    """Spread the most repeated icons over look-alikes that Millennium Dawn has."""
    n = Counter(x["icon"] for x in F)
    seen = Counter()
    for x in F:
        i = x["icon"]
        seen[i] += 1
        if n[i] > keep and seen[i] > keep:
            alt = [a for a in ALIKE.get(i, ()) if a in icons]
            if alt:
                best = min(alt, key=lambda a: n[a])
                if n[best] < n[i]:
                    n[i] -= 1
                    n[best] += 1
                    seen[i] -= 1
                    x["icon"] = best


def reach(F):
    """Focuses that cannot be completed: a join asks for two exclusive roads, or a requirement never comes."""
    by = {x["id"]: x for x in F}
    mut = {i: set(x["mutex"]) for i, x in by.items()}
    memo, busy = {}, set()

    def ok(s):
        return not any(mut[a] & s for a in s)

    def ways(i):
        if i in memo:
            return memo[i]
        if i in busy:
            return []
        busy.add(i)
        x = by[i]
        groups = [list(p) for p in x["pre"]]
        av = re.sub(r"NOT = \{[^{}]*\}", "", x["avail"] or "")
        for m in re.finditer(r"OR = \{((?:\s*has_completed_focus = \S+)+)\s*\}", av):
            groups.append(re.findall(r"has_completed_focus = (\S+)", m.group(1)))
        av2 = re.sub(r"OR = \{[^{}]*\}", "", av)
        groups += [[p] for p in re.findall(r"has_completed_focus = (\S+)", av2)]
        sets = [frozenset([i])]
        for grp in groups:
            nxt = set()
            for s in sets:
                for p in grp:
                    for w in ways(p) if p in by else [frozenset()]:
                        u = s | w
                        if ok(u):
                            nxt.add(u)
            sets = sorted(nxt, key=lambda u: (len(u), sorted(u)))
            # keep some variety: the shortest ones and one per different choice
            keep, sig = [], set()
            for u in sets:
                k = frozenset(q for q in u if mut[q])
                if k not in sig:
                    sig.add(k)
                    keep.append(u)
                if len(keep) >= 60:
                    break
            sets = keep
        busy.discard(i)
        memo[i] = sets
        return sets
    return [i for i in by if not ways(i)]


def finish(g, order, icons):
    t = g["_tree"]
    F, P, BY = g["F"], t["P"], t["BY"]
    sys.setrecursionlimit(5000)
    for ids in t["pending"]:
        for a in ids:
            BY[a]["mutex"] = sorted(set(BY[a]["mutex"]) | {P + b for b in ids if b != a})
    by = {x["id"]: x for x in F}
    assert len(by) == len(F), "duplicate focus id"
    err = []
    for x in F:
        x["pre"] = [list(dict.fromkeys(grp)) for grp in x["pre"]]
        for p in [p for grp in x["pre"] for p in grp] + list(x["mutex"]):
            if p not in by:
                err.append((x["id"], "unknown focus", p))
        for m in x["mutex"]:
            if m in by and x["id"] not in by[m]["mutex"]:
                by[m]["mutex"] = sorted(set(by[m]["mutex"]) | {x["id"]})
        for p in re.findall(r"has_completed_focus = (" + P + r"\w+)", " ".join([x["avail"] or "", *x["eff"], str(x["ai"]), x["bypass"] or ""])):
            if p not in by:
                err.append((x["id"], "names a focus that does not exist", p))
    if err:
        raise SystemExit(err)
    moved = 0
    for x in F:
        keep = []
        for grp in x["pre"]:
            if all(by[p]["branch"] != x["branch"] for p in grp):
                s = " ".join(f"has_completed_focus = {p}" for p in grp)
                x["avail"] = ((x["avail"] + " ") if x["avail"] else "") + (s if len(grp) == 1 else f"OR = {{ {s} }}")
                moved += 1
            else:
                bad = [p for p in grp if by[p]["branch"] != x["branch"]]
                assert not bad, (x["id"], "alternative on another branch", bad)
                keep.append(grp)
        x["pre"] = keep
    roots = Counter(x["branch"] for x in F if not x["pre"])
    extra = [x["id"] for x in F if not x["pre"] and roots[x["branch"]] > 1]
    assert not extra, ("branches with several roots", extra)
    assert set(roots) == set(order), (sorted(roots), order)
    lost = reach(F)
    assert not lost, ("unreachable", lost)
    for x in F:
        b = x["ai"][0] if isinstance(x["ai"], tuple) else x["ai"]
        assert b > 0, ("ai_will_do base 0", x["id"])
    for k in ("es", "en"):
        dup = [n for n, c in Counter(x[k] for x in F).items() if c > 1]
        if dup:
            print("repeated names", k, dup)
    _icons(F, icons)
    # focuses named by events, decisions and effects of the mod must still exist
    names = {}
    for d in ("common/scripted_effects", "common/scripted_triggers", "common/decisions", "common/on_actions", "common/scripted_guis", "events", "common/ideas", "common/ai_strategy"):
        for p in (ROOT / d).glob("mdr_*.txt"):
            if p.name.startswith("mdr_diag"):
                continue      # generated from the trees, after them
            for f_ in re.findall(rf"(?:has_completed_focus|focus|complete_national_focus|unlock_national_focus) = ({P}\w+)", p.read_text(encoding="utf-8-sig")):
                if f_ not in by:
                    names.setdefault(f_, set()).add(p.name)
    if names:
        raise SystemExit(f"focuses named elsewhere that no longer exist: {names}")
    joins = sum(len(x["pre"]) > 1 for x in F)
    alts = sum(any(len(q) > 1 for q in x["pre"]) for x in F)
    kids = {p for x in F for q in x["pre"] for p in q}
    print(f"{len(F)} focuses, {joins} joins, {alts} with alternatives, {sum(bool(x['mutex']) for x in F)} exclusive, "
          f"{sum(bool(x['avail']) for x in F)} with conditions, {len(F) - len(kids)} ends, {moved} links between branches")
    rep = [(k, v) for k, v in Counter(x["icon"] for x in F).most_common(8) if v > 3]
    print("icons used more than 3 times:", rep)


def own_icon(fid, md_icon):
    """Our own picture (enfoques_desde_png.py) when there is one, else the Millennium Dawn icon."""
    name = "mdr_goal_" + fid[len("mdr_"):]
    return name if (ROOT / f"gfx/interface/goals/mdr/{name}.dds").exists() else md_icon


def layout(F, order):
    sys.path.insert(0, str(Path(__file__).parent))
    import arg_layout
    pos, max_x, report = arg_layout.layout(F, order)
    for br, n, w, h, nc, ap, over in report:
        print(f"  {br}: {n} focuses, {w} x {h}, {nc} crossings, {ap} exclusive pairs apart, {over} lines over a focus")
    return pos, max_x


def text_lines(g, es):
    return [f' {k}: "{v[0 if es else 1]}"' for k, v in g.get("TEXTS", {}).items()]


# ---------- small pieces for the event files ----------
def op(tag, mod):
    """`tag` changes its opinion of us (ROOT)."""
    return f"if = {{ limit = {{ country_exists = {tag} }} {tag} = {{ add_opinion_modifier = {{ target = ROOT modifier = {mod} }} }} }}"


def hist(good=90, bad=10):
    """ai_chance of the option history chose / did not choose (before 2030)."""
    return f"base = {good}", f"base = {bad} modifier = {{ factor = 0 {BLK} }}"
