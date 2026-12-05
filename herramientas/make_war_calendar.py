"""Historical wars of the AI (Realpolitik): war table and generator.

Until CUTOFF the AI only starts wars between pairs that really fought one (2000 to 2026). Everything is done through the
AI's own strategies (ai_strategy), never by forcing a declaration, so it stays Ironman-safe:
  * a push (declare_war, conquer, antagonize, prepare_for_war) on the real attacker, from three months before the real date
    (the AI justifies its own war goal in that time) until the war ends;
  * a block (declare_war and conquer at -4000) on every other pair the focus trees can justify, plus every listed pair outside its window;
  * a national spirit for the real loser (and a small one for the winner), only while both sides are at war and the real
    dates have not passed (applied by mdr_hist_wars_weekly).
After CUTOFF nothing of this is enabled and Millennium Dawn's AI decides alone.

Writes:
  common/ai_strategy/mdr_hist_wars_ai.txt
  common/scripted_effects/mdr_hist_wars_gen.txt    mdr_hist_wars_roles (who is loser / winner this week)
  common/scripted_triggers/mdr_hist_wars_gen.txt   mdr_hist_wars_on
  localisation/{spanish,english}/mdr_hist_wars_gen_l_*.yml   war names (used by the log and the report)
Rules live in common/scripted_effects/mdr_hist_wars.txt.

Run from the mod folder:  python herramientas/make_war_calendar.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"

FRONT_WARS = {"crimea", "ukraine22"}   # wars that also get front_control / front_unit_request strategies
CUTOFF = (2028, 1)     # first month the AI is free again
GAME_START = (2000, 1)
LEAD_MONTHS = 3        # the AI starts working on the war this long before the real date

# id, Spanish name, English name, start, end (None = open), attackers, defenders, winner ("A", "D" or None),
# mutual (both directions), helpers of the attackers' side, helpers of the defenders' side.
# The helpers only get the spirit (they join through alliances; the mod never adds them to a war).
W = []


def war(id, es, en, start, end, atk, dfn, winner=None, mutual=False, atk_help=(), dfn_help=()):
    W.append(dict(id=id, es=es, en=en, start=start, end=end, atk=list(atk), dfn=list(dfn), winner=winner,
                  mutual=mutual, atk_help=list(atk_help), dfn_help=list(dfn_help)))


war("eth_eri", "Guerra Etiopía-Eritrea", "Ethiopia-Eritrea War", (1998, 5), (2000, 12), ["ERI"], ["ETH"], "D")
war("kisangani", "Guerra de Kisangani", "Kisangani War", (2000, 6), (2000, 7), ["RWA", "UGA"], ["UGA", "RWA"], None)
war("congo2", "Segunda guerra del Congo", "Second Congo War", (1998, 8), (2001, 3), ["RWA", "UGA"], ["DRC"], "D",
    atk_help=["RCD", "MLC"], dfn_help=["AGL", "ZIM", "NAM"])
war("afghanistan", "Invasión de Afganistán", "Invasion of Afghanistan", (2001, 10), (2002, 12),
    ["USA", "ENG", "AST", "CAN", "GER", "FRA"], ["TAL"], "A")
war("iraq", "Invasión de Irak", "Invasion of Iraq", (2003, 3), (2003, 12), ["USA", "ENG", "AST", "POL"], ["IRQ"], "A")
war("chad_sudan", "Guerra Chad-Sudán", "Chad-Sudan War", (2005, 1), (2010, 2), ["CHA", "SUD"], ["SUD", "CHA"], None)
war("lebanon06", "Guerra del Líbano de 2006", "2006 Lebanon War", (2006, 7), (2006, 9), ["ISR"], ["LEB"], None)
war("somalia06", "Intervención etíope en Somalia", "Ethiopian intervention in Somalia", (2006, 12), (2009, 1), ["ETH"], ["SOM"], None)
war("georgia", "Guerra de Georgia", "Russo-Georgian War", (2008, 8), (2008, 9), ["SOV"], ["GEO"], "A")
war("siam_khm", "Conflicto Tailandia-Camboya", "Thailand-Cambodia conflict", (2008, 7), (2011, 7), ["SIA", "CBD"], ["CBD", "SIA"], None)
war("yeonpyeong", "Bombardeo de Yeonpyeong", "Yeonpyeong shelling", (2010, 11), (2010, 12), ["NKO"], ["KOR"], None)
war("libya11", "Intervención en Libia", "Intervention in Libya", (2011, 3), (2011, 10),
    ["FRA", "ENG", "USA", "ITA", "CAN", "DEN", "NRY", "BEL", "SPR", "QAT", "UAE"], ["LBA"], "A")
war("kenya_somalia", "Operación Linda Nchi", "Operation Linda Nchi", (2011, 10), (2012, 6), ["KEN"], ["SOM"], None)
war("heglig", "Crisis de Heglig", "Heglig crisis", (2012, 3), (2012, 5), ["SSU"], ["SUD"], None)
war("crimea", "Anexión de Crimea y Donbás", "Annexation of Crimea and Donbas", (2014, 2), (2015, 2), ["SOV"], ["UKR"], "A")
war("karabakh16", "Guerra de abril en Karabaj", "April War in Karabakh", (2016, 4), (2016, 5), ["AZE", "ARM"], ["ARM", "AZE"], None)
war("balakot", "Crisis de Balakot", "Balakot crisis", (2019, 2), (2019, 3), ["IND", "PAK"], ["PAK", "IND"], None)
war("galwan", "Choque de Galwan", "Galwan clash", (2020, 6), (2020, 8), ["CHI", "IND"], ["IND", "CHI"], None)
war("karabakh20", "Guerra de Nagorno-Karabaj de 2020", "2020 Nagorno-Karabakh War", (2020, 9), (2020, 12), ["AZE"], ["ARM"], "A")
war("kyr_taj21", "Conflicto Kirguistán-Tayikistán de 2021", "2021 Kyrgyzstan-Tajikistan conflict", (2021, 4), (2021, 6), ["KYR", "TAJ"], ["TAJ", "KYR"], None)
war("ukraine22", "Invasión de Ucrania", "Invasion of Ukraine", (2022, 2), None, ["SOV"], ["UKR"], None)
war("kyr_taj22", "Conflicto Kirguistán-Tayikistán de 2022", "2022 Kyrgyzstan-Tajikistan conflict", (2022, 9), (2022, 11), ["KYR", "TAJ"], ["TAJ", "KYR"], None)
war("karabakh23", "Ofensiva de Azerbaiyán en Karabaj", "Azerbaijani offensive in Karabakh", (2023, 9), (2023, 12), ["AZE"], ["ARM"], "A")
war("iran_pak24", "Ataques Irán-Pakistán", "Iran-Pakistan strikes", (2024, 1), (2024, 2), ["PER", "PAK"], ["PAK", "PER"], None)
war("israel_iran24", "Intercambio Israel-Irán de 2024", "2024 Israel-Iran exchange", (2024, 4), (2024, 11), ["ISR", "PER"], ["PER", "ISR"], None)
war("lebanon24", "Guerra del Líbano de 2024", "2024 Lebanon War", (2024, 9), (2025, 1), ["ISR"], ["LEB"], None)
war("syria24", "Israel en Siria", "Israel in Syria", (2024, 12), (2025, 3), ["ISR"], ["SYR"], None)
war("rwa_drc25", "Ofensiva del M23", "M23 offensive", (2025, 1), None, ["RWA"], ["DRC"], None)
war("sindoor", "Operación Sindoor", "Operation Sindoor", (2025, 5), (2025, 6), ["IND", "PAK"], ["PAK", "IND"], None)
war("twelve_day", "Guerra de los 12 días", "Twelve-Day War", (2025, 6), (2025, 7), ["ISR", "USA"], ["PER"], None)
war("siam_khm25", "Conflicto Tailandia-Camboya de 2025", "2025 Thailand-Cambodia conflict", (2025, 7), (2026, 1), ["SIA", "CBD"], ["CBD", "SIA"], None)
war("qatar25", "Ataque israelí en Doha", "Israeli strike on Doha", (2025, 9), (2025, 10), ["ISR"], ["QAT"], None)
war("afg_pak25", "Conflicto Afganistán-Pakistán", "Afghanistan-Pakistan conflict", (2025, 10), (2025, 12), ["PAK", "AFG"], ["AFG", "PAK"], None)


def mi(ym):
    return ym[0] * 12 + ym[1] - 1


def ym(m):
    return (m // 12, m % 12 + 1)


def dt(m):
    y, mo = ym(m)
    return f"{y}.{mo}.1"


def load_tags():
    tags = set()
    for base in (MD, ROOT):
        d = base / "common" / "country_tags"
        if d.is_dir():
            for f in d.glob("*.txt"):
                for line in f.read_text(encoding="utf-8-sig", errors="ignore").splitlines():
                    m = re.match(r"\s*([A-Z][A-Z0-9]{2})\s*=\s*\"", line)
                    if m:
                        tags.add(m.group(1))
    return tags


TAGS = load_tags()
if not TAGS:
    sys.exit("no tags found (is Millennium-Dawn-2.0.3 next to this mod?)")


def check_tags():
    bad = set()
    for w in W:
        for t in w["atk"] + w["dfn"] + w["atk_help"] + w["dfn_help"]:
            if t not in TAGS:
                bad.add(t)
    if bad:
        print("WARNING tags not in country_tags (skipped in triggers):", sorted(bad))
    return bad


BAD = check_tags()


def tag_trigger(t):
    # Rebel factions are real tags too; the original_tag of a released or renamed country is what we want otherwise.
    return f"original_tag = {t}"


def pair_windows():
    """(attacker, target) -> sorted list of (first month, last month) in which the AI is allowed and pushed."""
    out = {}
    for w in W:
        s = mi(w["start"])
        e = mi(w["end"]) if w["end"] else mi(CUTOFF)
        pairs = {(a, d) for a in w["atk"] for d in w["dfn"] if a != d}
        if w["mutual"]:
            pairs |= {(d, a) for (a, d) in pairs}
        for p in pairs:
            if p[0] in BAD or p[1] in BAD:
                continue
            out.setdefault(p, []).append((s - LEAD_MONTHS, e))
    for p in out:
        out[p].sort()
    return out


WINDOWS = pair_windows()


def focus_pairs():
    """Pairs (tag in the tree's header -> literal target) that a focus tree can justify or declare a war on."""
    pairs = set()
    folder = ROOT / "common" / "national_focus"
    for f in folder.glob("*.txt"):
        text = f.read_text(encoding="utf-8-sig", errors="ignore")
        chunks = re.split(r"(?m)^focus_tree\s*=\s*\{", text)[1:]
        for chunk in chunks:
            head = chunk.split("focus = {", 1)[0]
            tags = set(re.findall(r"\btag\s*=\s*([A-Z][A-Z0-9]{2})\b", head))
            if not tags:
                continue
            for m in re.finditer(r"(?:create_wargoal|declare_war_on)\s*=\s*\{[^{}]*?target\s*=\s*\"?([A-Z][A-Z0-9]{2})\"?", chunk, re.S):
                t = m.group(1)
                for a in tags:
                    if a != t and a in TAGS and t in TAGS:
                        pairs.add((a, t))
    return pairs


def complement(wins, lo, hi):
    """Months in [lo, hi) not covered by the windows."""
    out, cur = [], lo
    for (s, e) in wins:
        if s > cur:
            out.append((cur, min(s, hi)))
        cur = max(cur, e)
        if cur >= hi:
            break
    if cur < hi:
        out.append((cur, hi))
    return [(a, b) for (a, b) in out if b > a]


def build_ai():
    lo, hi = mi(GAME_START), mi(CUTOFF)
    fp = focus_pairs()
    blocks = {}   # attacker -> list of (target, from month or None, to month or None)
    for (a, t) in sorted(fp):
        wins = WINDOWS.get((a, t))
        if wins:
            continue
        blocks.setdefault(a, []).append((t, None, None))
    for (a, t), wins in sorted(WINDOWS.items()):
        for (s, e) in complement(wins, lo, hi):
            blocks.setdefault(a, []).append((t, s, e))
    lines = ["# Generated by herramientas/make_war_calendar.py. Do not edit by hand.",
             "# Until " + dt(mi(CUTOFF)) + " the AI only starts historical wars (rule MDR_RULE_AI_WARS). The mod never declares a war itself.", ""]
    n = 0
    for a in sorted(blocks):
        # one strategy per attacker and per time window, so a single scope covers all its targets
        groups = {}
        for (t, s, e) in blocks[a]:
            groups.setdefault((s, e), []).append(t)
        for (s, e), targets in sorted(groups.items(), key=lambda x: (x[0][0] or -1, x[0][1] or -1)):
            n += 1
            lines.append(f"mdr_hist_block_{a}_{n} = {{")
            lines.append(f"\tallowed = {{ original_tag = {a} }}")
            lines.append("\tenable = {")
            lines.append("\t\tis_ai = yes")
            lines.append("\t\tmdr_hist_wars_on = yes")
            lines.append(f"\t\tdate < {dt(e) if e is not None else dt(hi)}")
            if s is not None and s > lo:
                lines.append(f"\t\tdate > {dt(s)}")
            lines.append("\t}")
            lines.append("\tabort_when_not_enabled = yes")
            lines.append("")
            for t in sorted(set(targets)):
                lines.append(f"\tai_strategy = {{ type = declare_war id = \"{t}\" value = -4000 }}")
                lines.append(f"\tai_strategy = {{ type = conquer id = \"{t}\" value = -4000 }}")
            lines.append("}")
            lines.append("")
    pushes = 0
    for (a, t), wins in sorted(WINDOWS.items()):
        for (s, e) in wins:
            if e <= mi(GAME_START) or s + LEAD_MONTHS <= mi(GAME_START):
                continue   # wars already running at the start are set up by Millennium Dawn's own history files
            pushes += 1
            lines.append(f"mdr_hist_push_{a}_{t}_{ym(s + LEAD_MONTHS)[0]}_{pushes} = {{")
            lines.append(f"\tallowed = {{ original_tag = {a} }}")
            lines.append("\tenable = {")
            lines.append("\t\tis_ai = yes")
            lines.append("\t\tmdr_hist_wars_on = yes")
            lines.append(f"\t\tdate > {dt(s)}")
            lines.append(f"\t\tdate < {dt(e)}")
            lines.append(f"\t\tNOT = {{ has_war_with = {t} }}")
            lines.append("\t}")
            lines.append("\tabort_when_not_enabled = yes")
            lines.append("")
            lines.append(f"\tai_strategy = {{ type = declare_war id = \"{t}\" value = 170 }}")
            lines.append(f"\tai_strategy = {{ type = conquer id = \"{t}\" value = 121 }}")
            lines.append(f"\tai_strategy = {{ type = antagonize id = \"{t}\" value = 83 }}")
            lines.append(f"\tai_strategy = {{ type = prepare_for_war id = \"{t}\" value = 61 }}")
            lines.append("}")
            lines.append("")
    # Land front for the wars the audit found empty: both sides send divisions to the front against each other while the war
    # runs (front_control + front_unit_request); the result is never forced (careful execution, no rush).
    fronts = 0
    for w in W:
        if w["id"] not in FRONT_WARS:
            continue
        s, e = mi(w["start"]), (mi(w["end"]) if w["end"] else mi(CUTOFF))
        for a in w["atk"]:
            for t in w["dfn"]:
                for (x, y) in ((a, t), (t, a)):
                    if x in BAD or y in BAD:
                        continue
                    fronts += 1
                    lines.append(f"mdr_hist_front_{x}_{y}_{w['id']} = {{")
                    lines.append(f"	allowed = {{ original_tag = {x} }}")
                    lines.append("	enable = {")
                    lines.append("		is_ai = yes")
                    lines.append("		mdr_hist_wars_on = yes")
                    lines.append(f"		date > {dt(s)}")
                    lines.append(f"		date < {dt(e)}")
                    lines.append(f"		has_war_with = {y}")
                    lines.append("	}")
                    lines.append("	abort_when_not_enabled = yes")
                    lines.append("")
                    lines.append("	ai_strategy = {")
                    lines.append("		type = front_control")
                    lines.append(f"		country_trigger = {{ tag = {y} }}")
                    lines.append("		ordertype = front")
                    lines.append("		execute_order = yes")
                    lines.append("		execution_type = careful")
                    lines.append("	}")
                    lines.append(f"	ai_strategy = {{ type = front_unit_request tag = {y} value = 110 }}")
                    lines.append("}")
                    lines.append("")
    print(f"front strategies={fronts}")
    (ROOT / "common" / "ai_strategy" / "mdr_hist_wars_ai.txt").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return n, pushes, len(fp)


def side_trigger(tags):
    tags = [t for t in tags if t not in BAD]
    if not tags:
        return None
    return "OR = { " + " ".join(tag_trigger(t) for t in sorted(set(tags))) + " }"


def build_roles():
    L = ["# Generated by herramientas/make_war_calendar.py. Do not edit by hand.",
         "# Sets the temporary variable hw_role for the country in scope: 1 = historical loser, 2 = historical winner, 0 = none.",
         "mdr_hist_wars_roles = {",
         "\tset_temp_variable = { hw_role = 0 }"]
    for w in W:
        if not w["winner"]:
            continue
        a_side = w["atk"] + w["atk_help"]
        d_side = w["dfn"] + w["dfn_help"]
        win, lose = (a_side, d_side) if w["winner"] == "A" else (d_side, a_side)
        if w["winner"] == "A":
            pass
        s = mi(w["start"])
        e = mi(w["end"]) if w["end"] else mi(CUTOFF)
        ts_lose, ts_win = side_trigger(lose), side_trigger(win)
        if not ts_lose or not ts_win:
            continue
        for role, mine, theirs in ((1, ts_lose, ts_win), (2, ts_win, ts_lose)):
            L.append(f"\t# {w['en']}: {'loser' if role == 1 else 'winner'}")
            L.append("\tif = {")
            L.append("\t\tlimit = {")
            L.append("\t\t\tcheck_variable = { hw_role = 0 }")
            L.append("\t\t\tis_ai = yes")
            L.append(f"\t\t\tdate > {dt(s)}")
            L.append(f"\t\t\tdate < {dt(e)}")
            L.append(f"\t\t\t{mine}")
            L.append(f"\t\t\tany_enemy_country = {{ {theirs} }}")
            L.append("\t\t}")
            L.append(f"\t\tset_temp_variable = {{ hw_role = {role} }}")
            L.append("\t}")
    L.append("}")
    (ROOT / "common" / "scripted_effects" / "mdr_hist_wars_gen.txt").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


def build_trigger():
    t = ["# Generated by herramientas/make_war_calendar.py. Do not edit by hand.",
         "mdr_hist_wars_on = { NOT = { has_game_rule = { rule = mdr_rule_ai_wars option = free } } }", "",
         "# Scope = the country that declared, FROM = the target. True when this pair really fought a war at this date (used by mdr_hist_war_guard).",
         "mdr_hist_pair_allowed = {", "	OR = {"]
    for (a_, d_), wins in sorted(WINDOWS.items()):
        for (s_, e_) in wins:
            t.append(f"		AND = {{ original_tag = {a_} FROM = {{ original_tag = {d_} }} date > {dt(s_)} date < {dt(e_ + 1)} }}")
    t += ["		always = no", "	}", "}", ""]
    # Scope = the enemy, ROOT = the country running the weekly sweep. The pair is in the calendar and its last window ended 2 months ago.
    t += ["# Scope = the enemy, ROOT = our country (mdr_hist_war_sweep). The pair is in the calendar and its last real window is over.",
          "mdr_hist_pair_expired = {", "	OR = {"]
    for (a_, d_), wins in sorted(WINDOWS.items()):
        last = max(e_ for (s_, e_) in wins)
        t.append(f"		AND = {{ original_tag = {d_} ROOT = {{ original_tag = {a_} }} date > {dt(last + 2)} }}")
        t.append(f"		AND = {{ original_tag = {a_} ROOT = {{ original_tag = {d_} }} date > {dt(last + 2)} }}")
    t += ["		always = no", "	}", "}", ""]
    (ROOT / "common" / "scripted_triggers" / "mdr_hist_wars_gen.txt").write_text("\n".join(t), encoding="utf-8", newline="\n")


def build_loc():
    for lang, key in (("spanish", "es"), ("english", "en")):
        lines = [f"l_{lang}:"]
        for w in W:
            lines.append(f' MDR_HISTWAR_{w["id"].upper()}: "{w[key]}"')
        p = ROOT / "localisation" / lang / f"mdr_hist_wars_gen_l_{lang}.yml"
        p.write_text("﻿" + "\n".join(lines) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    n, pushes, fp = build_ai()
    build_roles()
    build_trigger()
    build_loc()
    print(f"wars={len(W)} pairs={len(WINDOWS)} focus pairs={fp} block strategies={n} push strategies={pushes}")
