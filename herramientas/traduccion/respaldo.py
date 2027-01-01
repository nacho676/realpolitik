"""English fallback for the other languages of Millennium Dawn: python herramientas/traduccion/respaldo.py

HOI4 shows the raw key when a language lacks a text, so every language gets our English files. Safe to run again: it adds new keys,
drops removed ones, updates the English of the untranslated ones, never overwrites a translation and reports the translations whose
English changed (tanda.py hands them out again). Run it after changing English texts and after updating Millennium Dawn.
replace/ files that are copies of MD's (buildings) start from MD's file of that language and only change the keys we changed.
"""
import json
import os
import sys
from pathlib import Path

import mdr_loc as L

GAME = Path(os.environ.get("HOI4_DIR", "C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV"))


def all_values(folder):
    out = {}
    for p in sorted(folder.glob("**/*.yml")):
        out.update(L.values(p))
    return out


def build(lang, rel, en_lines, en, md_en, md_lang, md_en_file, snap):
    """Writes localisation/<lang>/<rel>. Returns (new keys, stale translations)."""
    target = L.path(lang, rel)
    old = L.values(target)
    done_file = L.done_path(lang, rel)
    done = L.read_json(done_file, {})
    md_copy = L.md_path(lang, rel)
    new, stale, result, state = 0, 0, {}, {}

    if md_copy.exists():
        managed = {k for k, v in en.items() if md_en_file.get(k) != v}
    else:
        # Keys that only the MD translation has (not MD's English): leave MD's text alone
        managed = {k for k in en if not (k in md_lang and k not in md_en)}

    for k in managed:
        e = en[k]
        now = L.h(e)
        cur = old.get(k)
        new += cur is None
        if cur is not None and k in done:
            result[k], state[k] = cur, done[k]
            stale += done[k].split(":")[-1] != now
        elif cur is not None and cur != e and L.h(cur) != snap.get(k):
            result[k], state[k] = cur, now  # translated by hand
        elif md_en.get(k) == e and md_lang.get(k) not in (None, e):
            result[k], state[k] = md_lang[k], "md:" + now  # MD already translates this very text
        else:
            result[k] = e
            if not L.needs_translation(e):
                state[k] = now

    if md_copy.exists():
        lines = L.read_lines(md_copy)
        seen = set()
        for i, line in enumerate(lines):
            m = L.parse_line(line)
            if m and m.group(2) in result:
                lines[i] = L.set_value(line, result[m.group(2)])
                seen.add(m.group(2))
        missing = [k for k in en if k in result and k not in seen]
        if missing:
            if lines and not lines[-1].endswith("\n"):
                lines[-1] += "\n"
            lines.append(" # Realpolitik\n")
            lines += [f' {k}: "{result[k]}"\n' for k in missing]
    else:
        lines = []
        for line in en_lines:
            m = L.parse_line(line)
            if L.HEADER.match(line):
                line = line.replace("l_english:", f"l_{lang}:", 1)
            elif m:
                if m.group(2) not in result:
                    continue
                line = L.set_value(line, result[m.group(2)])
            lines.append(line)
    L.write_lines(target, lines)
    if state != done:
        L.write_json(done_file, state)
    return new, stale


def memory(lang, ours):
    """Exact translations of our English texts found in the game or in MD (two words or more, codes intact)."""
    found = {}
    for root in (GAME / "localisation", L.MDLOC):
        if not (root / lang).is_dir():
            continue
        en, other = all_values(root / "english"), all_values(root / lang)
        for k, v in en.items():
            t = other.get(k)
            if t and t != v and v in ours and " " in L.strip_codes(v).strip() and not L.check(v, t, lang):
                found[v] = t
    L.write_json(L.STATE / f"memoria_{lang}.json", found)
    return len(found)


def main():
    L.utf8_console()
    if not L.MDLOC.is_dir():
        sys.exit(f"ERROR: Millennium Dawn not found: {L.MDLOC}")
    files = L.english_files()
    english = {rel: L.read_lines(L.path("english", rel)) for rel in files}
    values = {rel: L.values(L.path("english", rel)) for rel in files}
    snap_file = L.STATE / "ingles.json"
    snap = L.read_json(snap_file, {})
    md_en = all_values(L.MDLOC / "english")

    for lang in L.FALLBACK:
        with L.lock(lang):
            md_lang = all_values(L.MDLOC / lang)
            new = stale = 0
            for rel in files:
                if L.is_names(rel):
                    lines = [l.replace("l_english:", f"l_{lang}:", 1) if L.HEADER.match(l) else l for l in english[rel]]
                    L.write_lines(L.path(lang, rel), lines)
                    continue
                n, s = build(lang, rel, english[rel], values[rel], md_en, md_lang, L.values(L.md_path("english", rel)), snap.get(rel, {}))
                new, stale = new + n, stale + s
            # Files of ours whose English file no longer exists
            for p in list((L.LOC / lang).glob("mdr_*.yml")) + list((L.LOC / lang / "replace").glob("mdr_*.yml")):
                sub = "replace/" if p.parent.name == "replace" else ""
                if sub + p.name[: -len(f"_l_{lang}.yml")] not in files + list(L.GENERATED):
                    print(f"  WARNING: {p.relative_to(L.ROOT)} has no English file any more; delete it")
            print(f"{lang}: {len(files)} files, {new} new keys, {stale} translations with changed English")

    L.write_json(snap_file, {rel: {k: L.h(v) for k, v in values[rel].items()} for rel in files if not L.is_names(rel)})
    ours = {v for rel in files if not L.is_names(rel) for v in values[rel].values()}
    for lang in L.TARGETS:
        print(f"memory {lang}: {memory(lang, ours)} texts already translated by the game or MD")


if __name__ == "__main__":
    main()
