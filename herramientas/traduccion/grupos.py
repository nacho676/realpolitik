"""Size of each translation group: python herramientas/traduccion/grupos.py  (also writes REPARTO.md and ENCARGOS.md)

"Tokens" are a rough estimate of what a translator session reads and writes per language (different texts only, no session overhead).
The groups are defined in mdr_loc.GROUPS; every English file except the design names is in exactly one.
"""
import math

import mdr_loc as L
import tanda

# tokens written per English character; reading the batch is 0.27 (English with codes)
OUT = {"ru": 0.50, "zh": 0.42, "fr": 0.34}
READ = 0.27
ORDER = list("ibedhfgca") + list(L.COUNTRIES)  # what a player sees first, trees last
BATCHES_PER_SESSION = 15
LANGS = {"ru": "ruso", "zh": "chino simplificado", "fr": "francés"}


def main():
    L.utf8_console()
    groups = L.group_files()
    rows, files_text, seen_all = [], [], []
    total = [0] * 8
    for g, rels in groups.items():
        keys = words = 0
        texts = {}
        detail = []
        for rel in rels:
            v = L.values(L.path("english", rel))
            md = L.values(L.md_path("english", rel))
            v = {k: x for k, x in v.items() if md.get(k) != x and L.in_group(g, k)}
            keys += len(v)
            words += sum(len(L.strip_codes(x).split()) for x in v.values())
            texts.update({x: None for x in v.values() if L.needs_translation(x)})
            detail.append(f"{rel.replace('mdr_', '')} {len(v)}")
            if g != "desc":
                seen_all.append(rel)
        texts = L.representatives(texts)
        chars = sum(map(len, texts))
        toks = [round(chars * (READ + o) / 1000) for o in OUT.values()]
        row = [keys, words, len(texts), chars] + toks + [max(math.ceil(chars / 4000), math.ceil(len(texts) / 60))]
        total = [a + b for a, b in zip(total, row)]
        rows.append((g, L.GROUPS[g][0], row))
        files_text.append(f"- **{g}** ({len(rels)}): " + ", ".join(detail))
    expected = [f for f in L.english_files() if not L.is_names(f)]
    assert sorted(seen_all) == sorted(expected), "gaps or repeated files"

    out = ["# Reparto de la traducción (generado por grupos.py)", "",
           "| Grupo | Qué | Líneas | Palabras | Textos distintos | Caracteres | ru k-tok | zh k-tok | fr k-tok | Tandas |",
           "|---|---|--:|--:|--:|--:|--:|--:|--:|--:|"]
    out += [f"| {g} | {name} | " + " | ".join(str(x) for x in row) + " |" for g, name, row in rows]
    out.append("| **total** | | " + " | ".join(str(x) for x in total) + " |")
    out += ["", "Nombres de diseño (`mdr_design_names_*`): copiados tal cual, no se traducen.", "",
            "## Archivos de cada grupo (claves)", ""] + files_text
    L.atomic_write(L.HERE / "REPARTO.md", "\n".join(out) + "\n", "utf-8")
    print("\n".join(out[2:3 + len(rows) + 2]))

    batches = {g: row[-1] for g, _, row in rows}
    names = {g: name for g, name, _ in rows}
    orders = ["# Encargos (generado por grupos.py)", "",
              "Modelo: Claude Haiku 5.5, esfuerzo bajo. Una sesión nueva por encargo, abierta en la carpeta del mod; repetir el mismo "
              "encargo en sesiones nuevas hasta que diga TERMINADO. Hasta 3 a la vez, sin repetir idioma y grupo. Orden sugerido: el de abajo.",
              "Solo salen los grupos con textos pendientes. Las descripciones de enfoques (grupo desc) quedan para más adelante.", ""]
    for g in ORDER:
        todo = [(code, lang) for code, lang in LANGS.items() if tanda.pending(tanda.load(L.SHORT[code], g))]
        if not todo:
            continue
        orders.append(f"## Grupo {g}: {names[g]} (unas {math.ceil(batches[g] / BATCHES_PER_SESSION)} sesiones por idioma)")
        for code, lang in todo:
            orders += ["", "```", f"Traducí al {lang} el grupo {g} del mod. Leé herramientas/traduccion/INSTRUCCIONES.md y "
                       f"herramientas/traduccion/glosario_{code}.md (nada más) y seguí las instrucciones: idioma {code}, grupo {g}.", "```"]
        orders.append("")
    L.atomic_write(L.HERE / "ENCARGOS.md", "\n".join(orders), "utf-8")


if __name__ == "__main__":
    main()
