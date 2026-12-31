"""Checks our files in the other languages: python herramientas/traduccion/validar.py [ru|zh|fr|all] [group]

BOM, header, same keys as English, every line readable; for translated texts the codes (§x §!, $..$, [..], £..), \\n, quotes, numbers
and letters of another language; and how much is still in English. Without arguments: all eight languages. Exit code 1 on errors.
A translation that is fine although a check complains (usually a number) was sent with "!" and is only listed as a notice.
"""
import sys

import mdr_loc as L


def check_file(lang, rel, errors, notes, group=None):
    """Returns (translatable keys, keys still in English, stale translations)."""
    target = L.path(lang, rel)
    name = target.relative_to(L.ROOT).as_posix()
    if not target.exists():
        errors.append(f"{name}: falta el archivo (correr respaldo.py)")
        return 0, 0, 0
    if target.read_bytes()[:3] != b"\xef\xbb\xbf":
        errors.append(f"{name}: sin BOM")
    lines = L.read_lines(target)
    head = next((l for l in lines if l.strip() and not l.lstrip().startswith("#")), "")
    if head.strip() != f"l_{lang}:":
        errors.append(f"{name}: cabecera {head.strip()[:30]!r}")
    md_copy = L.md_path(lang, rel)
    md_lines = set(L.read_lines(md_copy)) if md_copy.exists() else set()
    for n, line in enumerate(lines, 1):
        s = line.strip()
        if s and not s.startswith("#") and not L.HEADER.match(line) and not L.parse_line(line) and line not in md_lines:
            errors.append(f"{name}:{n}: línea ilegible: {s[:50]}")
    en, tr = L.values(L.path("english", rel)), L.values(target)
    if md_copy.exists():
        md_en = L.values(L.md_path("english", rel))
        md = L.values(md_copy)
        lost = [k for k in set(md) | set(en) if k not in tr]
        changed = [k for k, v in md.items() if tr.get(k) != v and md_en.get(k) == en.get(k)]
        if changed:
            errors.append(f"{name}: {len(changed)} textos de MD cambiados sin motivo, p. ej. {changed[0]} (correr respaldo.py)")
        keys = [k for k in en if md_en.get(k) != en[k]]
        extra = []
    else:
        md_en, md = None, None
        lost = [k for k in en if k not in tr]
        extra = [k for k in tr if k not in en]
        keys = [k for k in en if k in tr]
    if lost and not L.is_names(rel) and lang == "korean":
        lost = []  # Korean keeps a few keys that only MD's Korean files translate
    if lost:
        errors.append(f"{name}: faltan {len(lost)} claves, p. ej. {lost[0]}")
    if extra:
        errors.append(f"{name}: sobran {len(extra)} claves, p. ej. {extra[0]}")
    if L.is_names(rel):
        diff = [k for k in keys if tr[k] != en[k]]
        if diff:
            errors.append(f"{name}: {len(diff)} nombres de diseño distintos del inglés, p. ej. {diff[0]}")
        return 0, 0, 0
    done = L.read_json(L.done_path(lang, rel), {})
    total = left = stale = 0
    for k in keys:
        if k not in tr or not L.needs_translation(en[k]) or (group and not L.in_group(group, k)):
            continue
        total += 1
        state = done.get(k)
        if state is None:
            left += 1
        elif state.split(":")[-1] != L.h(en[k]):
            stale += 1
        elif not state.startswith("md:") and tr[k] != en[k] and lang in L.TARGETS:
            bad = L.check(en[k], tr[k], lang)
            hard = [b for b in bad if not b.startswith("faltan números")]
            if hard:
                errors.append(f"{name}: {k}: {'; '.join(hard)}")
            elif bad:
                notes.append(f"{name}: {k}: {bad[0]}")
    return total, left, stale


def main():
    L.utf8_console()
    args = sys.argv[1:]
    langs = L.FALLBACK if not args or args[0] == "all" else (L.SHORT.get(args[0], args[0]),)
    groups = L.group_files()
    rels = L.english_files()
    group = args[1].lower() if len(args) > 1 else None
    if group:
        rels = groups[group]
    failed = 0
    for lang in langs:
        errors, notes = [], []
        total = left = stale = 0
        for rel in rels:
            t, e, s = check_file(lang, rel, errors, notes, group)
            total, left, stale = total + t, left + e, stale + s
        failed += len(errors)
        print(f"{lang}: {len(errors)} errores; {total - left - stale} de {total} textos traducidos, {left} en inglés, {stale} desactualizados")
        for e in errors[:30]:
            print("  ERROR " + e)
        if len(errors) > 30:
            print(f"  ... y {len(errors) - 30} más")
        if notes:
            print(f"  avisos de números: {len(notes)}, p. ej. {notes[0]}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
