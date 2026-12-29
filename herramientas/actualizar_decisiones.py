"""Re-copies the Millennium Dawn decision files that Realpolitik limits for the AI and adds the limits again.

Run it after each Millennium Dawn update (and after changing a trigger name here):
    python herramientas/actualizar_decisiones.py

Every limit goes at the END of an `ai_will_do` block as `modifier = { factor = 0 <trigger> = yes }`, so a human is never
affected (ai_will_do only matters to the AI) and the AI's own weights are untouched when the trigger is false.
Files and the decisions they touch:
  common/decisions/formable_nation_decisions.txt   every ai_will_do        mdr_formable_ai_blocked   (mdr_formables.txt)
  common/decisions/Yugoslavia.txt                  yugo_form_federation      mdr_formable_ai_blocked
  common/decisions/EU_voting_decisions.txt         EU_apply_for_membership  mdr_eu_ai_blocked         (mdr_eu.txt)
                                                   EU_join_the_euro_decision mdr_euro_ai_blocked
  common/decisions/NATO.txt                        leave_NATO               mdr_nato_stay_ai          (mdr_factions.txt)
  common/decisions/SubjectsOfRussia.txt            SUB_subject_annex        mdr_ai_blr_sov_blocked    (mdr_triggers.txt)
  common/decisions/05_SWI_decisions.txt            SWI_populists_take_the_country, SWI_rally_the_populists
  common/decisions/Bosnia.txt                      BOS_srpska_declares_independence, BOS_croats_declare_independence:
                                                   missions (no ai_will_do), so `NOT = { mdr_formable_ai_blocked = yes }` goes into their `activation`
  common/decisions/Country Flag Decisions.txt      the decisions that rename a country are hidden while it carries a Yugoslav name (player and AI)
The copy keeps Millennium Dawn's line endings (CRLF). The script refuses to write if a decision it expects is missing.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"

# file -> list of (decision name or None for all, trigger, comment)
PLAN = {
    "common/decisions/formable_nation_decisions.txt": [
        (None, "mdr_formable_ai_blocked", "Realpolitik: the AI forms no fictional nation before 2030 (mdr_formables.txt)"),
    ],
    "common/decisions/Yugoslavia.txt": [
        ("yugo_form_federation", "mdr_formable_ai_blocked", "Realpolitik: the AI does not restore Yugoslavia before 2030 (mdr_formables.txt)"),
    ],
    "common/decisions/EU_voting_decisions.txt": [
        ("EU_apply_for_membership", "mdr_eu_ai_blocked", "Realpolitik: the AI joins the EU on its real date only (mdr_eu.txt)"),
        ("EU_join_the_euro_decision", "mdr_euro_ai_blocked", "Realpolitik: the AI adopts the euro on its real date only (mdr_eu.txt)"),
    ],
    "common/decisions/05_SWI_decisions.txt": [
        ("SWI_populists_take_the_country", "mdr_formable_ai_blocked", "Realpolitik: the AI does not hand the Federal Council to one party by decree before 2030"),
        ("SWI_rally_the_populists", "mdr_formable_ai_blocked", "Realpolitik: same reason"),
    ],
    "common/decisions/SubjectsOfRussia.txt": [
        ("SUB_subject_annex", "mdr_ai_blr_sov_blocked", "Realpolitik: the AI annexes no subject of Russia before 2035, South Ossetia included (mdr_triggers.txt)"),
    ],
    "common/decisions/NATO.txt": [
        ("leave_NATO", "mdr_nato_stay_ai", "Realpolitik: a real AI member never leaves NATO before 2030 (mdr_factions.txt)"),
    ],
}


# missions fire by themselves, so the AI is stopped in `activation` (file -> decision names)
ACTIVATION = {
    "common/decisions/Bosnia.txt": ["BOS_srpska_declares_independence", "BOS_croats_declare_independence"],
}


# Conditions added at the start of `visible`, for players and AI alike (file -> decision -> line).
# A restored Yugoslavia has no flag variant of its own, so any of these renamed it back (SER_flag_change to "Serbia", for free).
_NOT_YUG = "NOT = { has_cosmetic_tag = yugoslavia_restored }"
VISIBLE = {
    "common/decisions/Country Flag Decisions.txt": {
        "Reset_flag": _NOT_YUG,
        "Autocracy_flag": _NOT_YUG,
        "Special_flag": _NOT_YUG,
        "More_Special_flag": _NOT_YUG,
        "Rebel_flag": _NOT_YUG,
        "Special_Rebel_flag": _NOT_YUG,
        # also the Federal Republic (2000), the State Union (2003) and the focus that keeps Yugoslavia alive
        "SER_flag_change": "NOT = { OR = { has_cosmetic_tag = yugoslavia_restored has_cosmetic_tag = SER_FRY "
                           "has_cosmetic_tag = SER_MNT has_cosmetic_tag = SER_YUG_communism } }",
    },
    # The answer Al Gore gives to 11 September closes the invasions he ruled out (make_gore.py).
    "common/decisions/War on Terror.txt": {
        "usa_operation_enduring_freedom": "NOT = { has_country_flag = mdr_gore_no_afg }",
        **{f"usa_{d}": "NOT = { has_country_flag = mdr_gore_no_iraq }" for d in ("petition_invasion_of_iraq", "run_war_support_campaign_against_iraq", "operation_iraqi_freedom")},
    },
}

# Exact text changes (file -> list of (old, new, times)). LF text; the file keeps its own line endings.
TEXT = {
    # Iraq wrote its constitution in 2005: in the 2020 start the focus is already done and the four drafts would open at once.
    "common/decisions/Iraq.txt": [
        ("activation = { has_completed_focus = IRQ_the_constitution", "activation = { NOT = { mdr_start_2020 = yes } has_completed_focus = IRQ_the_constitution", None),
    ],
    # The first European election of the 2020 start is that of 9 June 2024.
    "common/scripted_effects/99_eu_scripted_effects.txt": [
        ("\t\t\t\tcountry_event = { id = EUelection.1 days = 1625 }\n",
         "\t\t\t\tif = { limit = { mdr_start_2020 = yes } country_event = { id = EUelection.1 days = 1392 } } # Realpolitik: 9 June 2024\n"
         "\t\t\t\telse = { country_event = { id = EUelection.1 days = 1625 } }\n", 1),
    ],
    # Article 5: each member decides, and only a war that reaches the treaty area counts (herramientas/make_nato_call.py).
    "common/on_actions/MD_NATO_on_actions.txt": [
        ("""\t\t\t\t\tfor_each_scope_loop = {
\t\t\t\t\t\tarray = global.nato_members
\t\t\t\t\t\tif = {
\t\t\t\t\t\t\tlimit = {
\t\t\t\t\t\t\t\thas_idea = NATO_member
\t\t\t\t\t\t\t\tis_subject = no
\t\t\t\t\t\t\t\tNOT = { has_country_flag = collapsed_nation }
\t\t\t\t\t\t\t\tNOT = { has_war_with = ROOT }
\t\t\t\t\t\t\t}
\t\t\t\t\t\t\tadd_to_war = {
\t\t\t\t\t\t\t\ttargeted_alliance = FROM
\t\t\t\t\t\t\t\tenemy = ROOT
\t\t\t\t\t\t\t\thostility_reason = NATO_collective_defense_agreement
\t\t\t\t\t\t\t}
\t\t\t\t\t\t}
\t\t\t\t\t}
""", "\t\t\t\t\tmdr_art5_call = yes # Realpolitik\n", 1),
    ],
    # Votes on the crises of the mod (make_un_votes.py): our types (41 to 46, 31 to 34) go first in the queue and to our own chain of events.
    "common/scripted_effects/01_international_systems_effects.txt": [
        ("\t\tadd_to_array = { global.sc_vote_type_tracker = sc_new_vote_type }\n\t\tadd_to_array = { global.sc_vote_nation_tracker = sc_new_vote_nation }\n",
         "\t\t# Realpolitik: ours go first\n\t\tif = {\n\t\t\tlimit = { mdr_un_sc_new = yes }\n"
         "\t\t\tadd_to_array = { array = global.sc_vote_type_tracker value = sc_new_vote_type index = 0 }\n\t\t\tadd_to_array = { array = global.sc_vote_nation_tracker value = sc_new_vote_nation index = 0 }\n"
         "\t\t} else = {\n\t\t\tadd_to_array = { global.sc_vote_type_tracker = sc_new_vote_type }\n\t\t\tadd_to_array = { global.sc_vote_nation_tracker = sc_new_vote_nation }\n\t\t}\n", 1),
        ("\t\t\t\t\tcheck_variable = { ga_new_vote_type = 22 }\n", "\t\t\t\t\tcheck_variable = { ga_new_vote_type = 22 }\n\t\t\t\t\tmdr_un_ga_new = yes # Realpolitik\n", 1),
        ("\t\t} else = {\n\t\t\tvar:global.current_sc_vote_nation = {\n\t\t\t\thidden_effect = {\n\t\t\t\t\tcountry_event = UNSC.100\n",
         "\t\t} else_if = {\n\t\t\tlimit = { mdr_un_sc_ours = yes }\n\t\t\thidden_effect = { mdr_un_sc_start = yes } # Realpolitik\n"
         "\t\t} else = {\n\t\t\tvar:global.current_sc_vote_nation = {\n\t\t\t\thidden_effect = {\n\t\t\t\t\tcountry_event = UNSC.100\n", 1),
        ("\t\t} else = {\n\t\t\tvar:global.current_ga_vote_nation = {\n\t\t\t\thidden_effect = {\n\t\t\t\t\tcountry_event = UN.100\n",
         "\t\t} else_if = {\n\t\t\tlimit = { mdr_un_ga_ours = yes }\n\t\t\thidden_effect = { mdr_un_ga_start = yes } # Realpolitik\n"
         "\t\t} else = {\n\t\t\tvar:global.current_ga_vote_nation = {\n\t\t\t\thidden_effect = {\n\t\t\t\t\tcountry_event = UN.100\n", 1),
        ("\t\t} else = {\n\t\t\tvar:global.current_sc_vote_nation = {\n\t\t\t\tcountry_event = UNSC.100\n",
         "\t\t} else_if = {\n\t\t\tlimit = { mdr_un_sc_ours = yes }\n\t\t\tmdr_un_sc_start = yes # Realpolitik\n"
         "\t\t} else = {\n\t\t\tvar:global.current_sc_vote_nation = {\n\t\t\t\tcountry_event = UNSC.100\n", 1),
        ("\t\t} else = {\n\t\t\tvar:global.current_ga_vote_nation = {\n\t\t\t\tcountry_event = UN.100\n",
         "\t\t} else_if = {\n\t\t\tlimit = { mdr_un_ga_ours = yes }\n\t\t\tmdr_un_ga_start = yes # Realpolitik\n"
         "\t\t} else = {\n\t\t\tvar:global.current_ga_vote_nation = {\n\t\t\t\tcountry_event = UN.100\n", 1),
        ("un_check_for_next_queued_vote = {\n",
         "un_check_for_next_queued_vote = {\n\t# Realpolitik: closes a vote of ours that got stuck; one that waits does not sit out the cooldown.\n\tmdr_un_guard = yes\n"
         "\tif = {\n\t\tlimit = { mdr_un_sc_waiting = yes }\n\t\tclr_global_flag = un_sc_vote_cooldown\n\t}\n", 1),
        ("\t\t\t\tis_in_array = { global.ga_vote_type_tracker = 22 }\n", "\t\t\t\tis_in_array = { global.ga_vote_type_tracker = 22 }\n\t\t\t\tmdr_un_ga_waiting = yes # Realpolitik\n", 1),
        ("security_council_vote_finished = {\n", "security_council_vote_finished = {\n\tmdr_un_sc_result = yes # Realpolitik\n", 1),
        ("general_assembly_vote_finished = {\n", "general_assembly_vote_finished = {\n\tmdr_un_ga_result = yes # Realpolitik\n", 1),
        ("\t\t\t\tNOT = { check_variable = { global.current_sc_vote_type = 5 } }\n", "\t\t\t\tNOT = { check_variable = { global.current_sc_vote_type = 5 } }\n\t\t\t\tNOT = { mdr_un_sc_ours = yes } # Realpolitik: own news\n", 1),
        ("\t\telse = {\n\t\t\tvar:global.current_sc_vote_nation = {\n\t\t\t\tnews_event = UNSC.12\n",
         "\t\telse_if = {\n\t\t\tlimit = { NOT = { mdr_un_sc_ours = yes } } # Realpolitik: own news\n\t\t\tvar:global.current_sc_vote_nation = {\n\t\t\t\tnews_event = UNSC.12\n", 1),
        ("un_abort_ga_vote = {\n", "un_abort_ga_vote = {\n\tmdr_un_ga_aborted = yes # Realpolitik\n", 1),
        ("un_abort_sc_vote = {\n", "un_abort_sc_vote = {\n\tmdr_un_sc_aborted = yes # Realpolitik\n", 1),
    ],
    # AI countries sold each lot of old weapons for a flat 30 billion, whatever their size (North Korea made 580 billion in four months).
    "common/scripted_effects/99_weapon_dump_effects.txt": [
        ("set_temp_variable = { treasury_change = 30 }", "mdr_weapon_dump_price = yes # Realpolitik", None),
        ("# Author(s): Crocomoth\n", "# Author(s): Crocomoth\n# Realpolitik: 0.43 % of GDP per lot, between 0.01 and 30 billion.\n"
         "mdr_weapon_dump_price = {\n\tset_temp_variable = { treasury_change = gdp_total }\n\tmultiply_temp_variable = { treasury_change = 4.3 }\n"
         "\tdivide_temp_variable = { treasury_change = 1000 }\n\tclamp_temp_variable = { var = treasury_change min = 0.01 max = 30 }\n}\n\n", 1),
    ],
}


def match_brace(t, i):
    """Index of the } that closes the { at t[i]; comments (#) are skipped."""
    depth = 0
    n = len(t)
    while i < n:
        c = t[i]
        if c == "#":
            while i < n and t[i] != "\n":
                i += 1
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError("unbalanced braces")


def add_modifier(t, start, end, trigger, comment, nl):
    """Returns t[start:end] with the modifier added at the end of every ai_will_do block in it, and the count."""
    out = []
    pos = start
    count = 0
    for m in re.finditer(r"ai_will_do\s*=\s*\{", t[start:end]):
        a = start + m.end() - 1
        if a < pos:
            continue
        b = match_brace(t, a)
        body = t[a:b]
        out.append(t[pos:b])
        if "\n" in body:
            ls = t.rfind("\n", 0, start + m.start()) + 1
            ind = re.match(r"[ \t]*", t[ls:]).group(0)
            # b sits after the closing line indentation: remove it, then write the block and the indentation again
            tail = "".join(out)
            if tail.endswith(ind):
                out = [tail[: len(tail) - len(ind)]]
            out.append(f"{ind}\t# {comment}{nl}{ind}\tmodifier = {{ factor = 0 {trigger} = yes }}{nl}{ind}")
        else:
            out.append(f" modifier = {{ factor = 0 {trigger} = yes }} ")
        pos = b
        count += 1
    out.append(t[pos:end])
    return "".join(out), count


def patch(text, plan):
    nl = "\r\n" if "\r\n" in text else "\n"
    total = 0
    for name, trigger, comment in plan:
        if name is None:
            text, c = add_modifier(text, 0, len(text), trigger, comment, nl)
        else:
            m = re.search(r"(?m)^\t" + re.escape(name) + r"\s*=\s*\{", text)
            if not m:
                sys.exit(f"decision {name} not found")
            a = m.end() - 1
            b = match_brace(text, a)
            seg, c = add_modifier(text, a, b + 1, trigger, comment, nl)
            text = text[:a] + seg + text[b + 1:]
        if c == 0:
            sys.exit(f"no ai_will_do changed for {name}")
        total += c
    return text, total


def patch_activation(text, names):
    nl = "\r\n" if "\r\n" in text else "\n"
    for name in names:
        m = re.search(r"(?m)^\t" + re.escape(name) + r"\s*=\s*\{", text)
        if not m:
            sys.exit(f"decision {name} not found")
        b = match_brace(text, m.end() - 1)
        seg = text[m.end() - 1:b + 1]
        a = re.search(r"activation\s*=\s*\{[ \t]*\r?\n", seg)
        if not a:
            sys.exit(f"{name} has no multi-line activation")
        ins = f"\t\t\t# Realpolitik: the AI does not break Bosnia up before 2030 (mdr_formables.txt){nl}\t\t\tNOT = {{ mdr_formable_ai_blocked = yes }}{nl}"
        seg = seg[:a.end()] + ins + seg[a.end():]
        text = text[:m.end() - 1] + seg + text[b + 1:]
    return text


def patch_visible(text, lines):
    nl = "\r\n" if "\r\n" in text else "\n"
    for name, line in lines.items():
        m = re.search(r"(?m)^\t" + re.escape(name) + r"\s*=\s*\{", text)
        if not m:
            sys.exit(f"decision {name} not found")
        b = match_brace(text, m.end() - 1)
        seg = text[m.end() - 1:b + 1]
        v = re.search(r"visible\s*=\s*\{[ \t]*\r?\n", seg)
        if not v:
            sys.exit(f"{name} has no multi-line visible")
        ins = f"\t\t\t# Realpolitik{': a Yugoslav name is kept' if 'yugoslavia' in line else ': Gore ruled it out (make_gore.py)'}{nl}\t\t\t{line}{nl}"
        text = text[:m.end() - 1] + seg[:v.end()] + ins + seg[v.end():] + text[b + 1:]
    return text


def main():
    for rel, lines in VISIBLE.items():
        data = (MD / rel).read_bytes()
        (ROOT / rel).write_bytes(patch_visible(data.decode("utf-8"), lines).encode("utf-8"))
        print(f"{rel}: {len(lines)} visible changed, MD5 of MD's file {hashlib.md5(data).hexdigest()}")
    for rel, changes in TEXT.items():
        data = (MD / rel).read_bytes()
        text = data.decode("utf-8-sig")
        crlf = "\r\n" in text
        text = text.replace("\r\n", "\n")
        for old, new, times in changes:
            n = text.count(old)
            if n == 0 or (times and n != times):
                sys.exit(f"{rel}: '{old[:50]}' found {n} times")
            text = text.replace(old, new)
        (ROOT / rel).write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))
        print(f"{rel}: text changed, MD5 of MD's file {hashlib.md5(data).hexdigest()}")
    for rel, names in ACTIVATION.items():
        data = (MD / rel).read_bytes()
        new = patch_activation(data.decode("utf-8"), names)
        (ROOT / rel).write_bytes(new.encode("utf-8"))
        print(f"{rel}: {len(names)} activations changed, MD5 of MD's file {hashlib.md5(data).hexdigest()}")
    for rel, plan in PLAN.items():
        src = MD / rel
        data = src.read_bytes()
        text = data.decode("utf-8")
        new, n = patch(text, plan)
        dst = ROOT / rel
        dst.write_bytes(new.encode("utf-8"))
        print(f"{rel}: {n} ai_will_do changed, MD5 of MD's file {hashlib.md5(data).hexdigest()}")


if __name__ == "__main__":
    main()
