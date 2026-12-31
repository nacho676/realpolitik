"""Hands out the next batch to translate and writes the translation into the .yml files. Run from the mod folder.

  python herramientas/traduccion/tanda.py dar ru a          next batch of group a in Russian (ru, zh, fr)
  python herramientas/traduccion/tanda.py poner ru a        reads the answer (lines N|text) from stdin, or from a file given after
  python herramientas/traduccion/tanda.py estado [ru]       progress per group

Each batch holds different English texts only; a text repeated in the group (or repeated with other variables) is translated once and
written to every key that has it. Nothing is written
while the batch has errors: the good lines are kept and only the wrong or missing ones have to be sent again.
"""
import re
import sys
from pathlib import Path

import mdr_loc as L

MAX_CHARS, MAX_ITEMS = 4000, 60
ANSWER = re.compile(r"^\s*(\d+)\s*(!?)\s*\|(.*)$")


def load(lang, group):
    """[(rel, key, english, done-state or None)] of the keys of a group that the tools manage, in file order."""
    out = []
    for rel in L.group_files()[group]:
        en = L.values(L.path("english", rel))
        target = L.values(L.path(lang, rel))
        if not target:
            sys.exit(f"ERROR: falta {L.path(lang, rel).relative_to(L.ROOT)}. Correr respaldo.py.")
        done = L.read_json(L.done_path(lang, rel), {})
        md_en = L.values(L.md_path("english", rel))
        for k, v in en.items():
            if k in target and md_en.get(k) != v and L.in_group(group, k):
                out.append((rel, k, v, done.get(k)))
    return out


def pending(items):
    return [i for i in items if i[3] is None or i[3].split(":")[-1] != L.h(i[2])]


def apply(lang, items, translations):
    """Writes {english: translation} into the files of the given items. Call with the lock held."""
    by_file = {}
    for rel, key, en, _ in items:
        if en in translations:
            by_file.setdefault(rel, {})[key] = en
    count = 0
    for rel, keys in by_file.items():
        current = L.values(L.path("english", rel))
        target = L.path(lang, rel)
        lines = L.read_lines(target)
        done = L.read_json(L.done_path(lang, rel), {})
        for i, line in enumerate(lines):
            m = L.parse_line(line)
            if not m:
                continue
            key = m.group(2)
            if key in keys and current.get(key) == keys[key]:
                lines[i] = L.set_value(line, translations[keys[key]])
                done[key] = L.h(keys[key])
                count += 1
        L.write_lines(target, lines)
        L.write_json(L.done_path(lang, rel), done)
    return count


def known(lang):
    """{english: translation} already in this language: finished keys of any group, plus the game and MD memory."""
    memory = L.read_json(L.STATE / f"memoria_{lang}.json", {})
    for rels in L.group_files().values():
        for rel in rels:
            done = L.read_json(L.done_path(lang, rel), {})
            if not done:
                continue
            en, tr = L.values(L.path("english", rel)), L.values(L.path(lang, rel))
            for k, state in done.items():
                if k in en and k in tr and state == L.h(en[k]) and tr[k] != en[k]:
                    memory[en[k]] = tr[k]
    return memory


def batch_file(lang, group):
    return L.STATE / f"tanda_{L.ABBR[lang]}_{group}.json"


def show(lang, group, batch, left_texts, left_chars):
    g = L.ABBR[lang]
    print(f"TANDA {g} {group}: {len(batch['items'])} textos. Quedan {left_texts} textos ({left_chars} caracteres) del grupo.")
    last = None
    for n, item in enumerate(batch["items"], 1):
        if str(n) in batch["ok"]:
            continue
        if item["file"] != last:
            last = item["file"]
            print(f"## {last}")
        print(f"{n}|{item['en']}")
    print(f"Responder con (Bash):\npython herramientas/traduccion/tanda.py poner {g} {group} <<'FIN'\n1|...\nFIN")


def give(lang, group):
    with L.lock(lang):
        todo = pending(load(lang, group))
        memory = known(lang)
        reuse = L.expand(memory, [en for _, _, en, _ in todo])
        codes_only = {en: en for _, _, en, _ in todo if not L.needs_translation(en)}
        if reuse or codes_only:
            n = apply(lang, todo, {**reuse, **codes_only})
            print(f"({n} textos completados solos: ya traducidos o sin palabras)")
            todo = pending(load(lang, group))
    where = {}
    for rel, key, en, _ in todo:
        where.setdefault(en, rel)
    unique = {en: where[en] for en in L.representatives(where)}
    path = batch_file(lang, group)
    batch = L.read_json(path, None)
    if not batch or not all(i["en"] in where for i in batch["items"]):
        items, size = [], 0
        for en, rel in unique.items():
            if items and (size + len(en) > MAX_CHARS or len(items) >= MAX_ITEMS):
                break
            items.append({"en": en, "file": rel})
            size += len(en)
        batch = {"items": items, "ok": {}}
        if items:
            L.write_json(path, batch)
    if not batch["items"]:
        path.unlink(missing_ok=True)
        print(f"GRUPO {group} TERMINADO en {lang}. Validar: python herramientas/traduccion/validar.py {L.ABBR[lang]} {group}")
        return
    show(lang, group, batch, len(unique), sum(map(len, unique)))


def put(lang, group, source):
    path = batch_file(lang, group)
    batch = L.read_json(path, None)
    if not batch:
        sys.exit(f"ERROR: no hay tanda abierta. Correr: tanda.py dar {L.ABBR[lang]} {group}")
    raw = Path(source).read_bytes() if source else sys.stdin.buffer.read()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        sys.exit("ERROR: la respuesta no está en UTF-8. Mandarla con la herramienta Bash (no PowerShell).")
    items = batch["items"]
    errors, got = [], {}
    for line in text.splitlines():
        m = ANSWER.match(line)
        if not m:
            if line.strip() and not line.startswith(("#", "```", "FIN")):
                errors.append(f"línea sin número, ignorada: {line.strip()[:60]}")
            continue
        n, force, tr = int(m.group(1)), m.group(2) == "!", m.group(3)
        if not 1 <= n <= len(items):
            errors.append(f"{n}: no existe en esta tanda")
            continue
        en = items[n - 1]["en"]
        if tr.strip() == "=":
            got[n] = en
            continue
        tr = L.fit_spaces(en, tr)
        bad = L.check(en, tr, lang, skip_numbers=force)
        if bad:
            errors.append(f"{n}: " + "; ".join(bad))
        else:
            got[n] = tr
    stray = [e for e in errors if e.startswith("línea sin número")]
    batch["ok"].update({str(n): tr for n, tr in got.items()})
    missing = [n for n in range(1, len(items) + 1) if str(n) not in batch["ok"]]
    if missing or len(errors) > len(stray):
        L.write_json(path, batch)
        print("TANDA RECHAZADA, no se escribió nada en los .yml. Volver a mandar SOLO estas líneas:")
        for e in errors:
            print("  " + e)
        absent = [n for n in missing if not any(e.startswith(f"{n}:") for e in errors)]
        if absent:
            print(f"  faltan {len(absent)}: {' '.join(map(str, absent))}")
        # Texts are repeated only when few are left; after a longer list the session already has them above
        if len(missing) <= 15:
            for n in missing:
                print(f"{n}|{items[n - 1]['en']}")
        else:
            print(f"(para volver a ver los textos: tanda.py dar {L.ABBR[lang]} {group})")
        sys.exit(1)
    translations = {items[int(n) - 1]["en"]: tr for n, tr in batch["ok"].items()}
    with L.lock(lang):
        todo = pending(load(lang, group))
        count = apply(lang, todo, L.expand(translations, [i[2] for i in todo]))
    path.unlink()
    print(f"OK: {len(items)} textos, {count} claves escritas. Siguiente: python herramientas/traduccion/tanda.py dar {L.ABBR[lang]} {group}")


def progress(langs):
    for lang in langs:
        print(f"{lang}:")
        for g in L.group_files():
            items = load(lang, g)
            left = pending(items)
            chars = sum(map(len, {i[2] for i in left}))
            share = 100 * (len(items) - len(left)) / len(items) if items else 100
            print(f"  {g:9s}  {share:5.1f}%  quedan {len(left):6d} claves, {chars:7d} caracteres  {L.GROUPS[g][0]}")


def main():
    L.utf8_console()
    args = sys.argv[1:]
    if args and args[0] == "estado":
        progress([L.SHORT.get(a, a) for a in args[1:]] or L.TARGETS)
        return
    if len(args) < 3 or args[0] not in ("dar", "poner"):
        sys.exit(__doc__)
    lang, group = L.SHORT.get(args[1], args[1]), args[2].lower()
    if lang not in L.TARGETS or group not in L.GROUPS:
        sys.exit(f"ERROR: idioma ru, zh o fr; grupo {' '.join(L.GROUPS)}")
    if args[0] == "dar":
        give(lang, group)
    else:
        put(lang, group, args[3] if len(args) > 3 else None)


if __name__ == "__main__":
    main()
