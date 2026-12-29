"""Corre los validadores que trae Millennium Dawn (tools/validation) sobre nuestro mod y muestra solo lo que agregamos nosotros.

Arma dos copias en la carpeta temporal (MD solo, y MD con nuestros archivos encima), corre cada validador en las dos y resta. No escribe nada en la
carpeta de MD. Escribe herramientas/informe_validadores.md. Uso: python herramientas/validar_con_md.py [validador ...]   (sin nombres: los utiles)
"""
import collections, json, os, re, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"
W = Path(tempfile.gettempdir()) / "mdr_validar"
USEFUL = "ai_equipment building_guards characters decisions dlc_guards dynamic_modifier_guards events focus_tree history ideas localisation math_expressions modifiers on_actions oob_units scripted_gui scripted_params bonus_names".split()
# Estilo de MD, avisos sin efecto en el juego o falsos positivos ya revisados (24 de diciembre de 2026).
QUIET = ("Long-form event calls", "pp-malus", "idea-quality", "call-shares-line", "missing-event-picture", "duplicate-sprite", "Decisions in categories without allowed", "Decisions with `allowed` redundant",
         "identical-influence-params", "Invalid localization_key", "event-option-log", "decision-log", "missing-decision-log", "missing-can-staff-guard", "Duplicated localisation keys", "unguarded-damage", "unguarded-remove-building",
         "Decisions with target_root_trigger/target_trigger but no targets", "Decisions using FROM without a target", "DEAD_HANDLER", "script-unwritten-variable", "duplicate-event-ref", "missing-cross-country-tooltip", "unused-idea",
         "History files with missing technology prerequisites", "History files granting DLC-gated")   # las tecnologias con efecto las entrega mdr_2020_tech.txt al empezar
# Avisos ya revisados de un solo archivo. En las ramas del arbol generico la plata es un % del PIB, que el validador no sabe si suma o resta: las que gastan
# llevan el freno de quiebra y las que cobran, un peso mayor (gen_tree de make_generico.py).
REVIEWED = {("missing-bankruptcy-guard-scripted", "mdr_generico.txt")}
PARTS = ("common", "events", "history", "interface", "localisation/english", "resources/documentation", "tools", "portraits")


STAMP = str(max((MD / x).stat().st_mtime for x in ("Changelog.txt", "descriptor.mod", "common/on_actions/00_on_actions.txt") if (MD / x).exists()))


def sync():
    """La copia y los resultados de MD solo se rehacen si MD cambio."""
    fresh = (W / "stamp").exists() and (W / "stamp").read_text() == STAMP
    shutil.rmtree(W / "ours" if fresh else W, ignore_errors=True)
    def cp(a): shutil.copytree(*a, dirs_exist_ok=True)
    with ThreadPoolExecutor(6) as ex: list(ex.map(cp, [(MD / p, W / k / p) for k in (("ours",) if fresh else ("base", "ours")) for p in PARTS if (MD / p).exists()]))
    for k in ("base", "ours"):
        for f in ("validation_config.json", "descriptor.mod", "pyproject.toml"):
            if (MD / f).exists(): shutil.copy(MD / f, W / k / f)
    for p in PARTS[:5]: cp((ROOT / p, W / "ours" / p))
    (W / "stamp").write_text(STAMP)


def run(job):
    k, n = job; out = W / f"{k}_{n}.txt"
    if k == "base" and out.with_suffix(".json").exists(): return None
    for x in (out, out.with_suffix(".json")): x.unlink(missing_ok=True)
    env = dict(os.environ, MD_MAX_WORKERS="3" if n == "decisions" else "1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    try: subprocess.run([sys.executable, f"tools/validation/validate_{n}.py", "--path", ".", "--no-color", "--no-cache", "--output", str(out)], cwd=W / k, env=env, capture_output=True, timeout=540)
    except subprocess.TimeoutExpired: return n
    return None


def issues(p):
    try: d = json.loads(p.with_suffix(".json").read_text(encoding="utf-8"))
    except (OSError, ValueError): return []
    return d if isinstance(d, list) else d.get("issues", [])


def main():
    names = sys.argv[1:] or USEFUL; t0 = time.time(); sync()
    with ThreadPoolExecutor(3) as ex: late = {x for x in ex.map(run, [(k, n) for n in names for k in ("ours", "base")]) if x}
    key = lambda x: (str(x.get("category")), str(x.get("file")).replace("\\", "/"), re.sub(r"\d+", "N", str(x.get("message"))))
    L, tot = ["# Validadores de Millennium Dawn sobre Realpolitik", "", "Solo lo que agrega nuestro mod. Generado por `herramientas/validar_con_md.py`.", ""], 0
    for n in names:
        if n in late: L += [f"## {n}", "", "No termino en 9 minutos.", ""]; continue
        base = collections.Counter(key(x) for x in issues(W / f"base_{n}.txt")); new = collections.defaultdict(list)
        for x in issues(W / f"ours_{n}.txt"):
            if base[key(x)] > 0: base[key(x)] -= 1
            elif (str(x.get("category")), Path(str(x.get("file"))).name) in REVIEWED: continue
            elif not str(x.get("category")).startswith(QUIET): new[str(x.get("category"))].append(x)
        if not new: continue
        L += [f"## {n}", ""]
        for c, v in new.items():
            tot += len(v); L += [f"**{c[:120]}** ({len(v)}, {v[0].get('severity')})", ""] + [f"- {x.get('file') or ''}:{x.get('line') or ''} {str(x.get('message'))[:260]}" for x in v[:40]] + [""]
    (ROOT / "herramientas/informe_validadores.md").write_text("\n".join(L), encoding="utf-8", newline="\n")
    print(f"{tot} avisos nuestros en {len(names)} validadores, {time.time() - t0:.0f} s: herramientas/informe_validadores.md" + (f"; sin terminar: {', '.join(sorted(late))}" if late else ""))


if __name__ == "__main__": main()
