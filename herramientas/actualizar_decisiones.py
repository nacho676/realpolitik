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
  common/decisions/Bosnia.txt                      BOS_srpska_declares_independence, BOS_croats_declare_independence:
                                                   missions (no ai_will_do), so `NOT = { mdr_formable_ai_blocked = yes }` goes into their `activation`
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
    "common/decisions/NATO.txt": [
        ("leave_NATO", "mdr_nato_stay_ai", "Realpolitik: a real AI member never leaves NATO before 2030 (mdr_factions.txt)"),
    ],
}


# missions fire by themselves, so the AI is stopped in `activation` (file -> decision names)
ACTIVATION = {
    "common/decisions/Bosnia.txt": ["BOS_srpska_declares_independence", "BOS_croats_declare_independence"],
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


def main():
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
