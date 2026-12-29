"""Resumen de las pruebas de la 1.2.8: una linea por tema, con lo que fallo. Lo corre revisar_logs.pl (y se puede correr solo).

Junta las lineas "MDR DIAG OK / FALLA" de game.log y, de los guardados automaticos del inicio de 2000, dos cosas que un script no puede contar:
que ningun pais complete varios enfoques en cadena y que las cumbres lejanas hayan quedado agendadas.
    python herramientas/revisar_128.py [carpeta de logs]
"""
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGS = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("MDR_LOGS", ROOT / "../../logs"))
FORCED = set("ARG MON PAK MEX TAI SAF VIE PHI COL".split())   # the diagnostics completes their focuses by force

# (name, start, regex of the lines that belong to it, when it is run)
TOPICS = [
    ("Enfoques que caen en cadena", "2000", None, "dos guardados mensuales seguidos"),
    ("Yugoslavia conserva el nombre", "2000", r"128 Yugoslavia:", "dia 10"),
    ("Barra de municion y comida", "2000", r"128 Barra:", "dia 26"),
    ("Ultimatum de un jugador", "2000", r"128 Ultimatum:|Prueba: el (ultimatum aceptado|rechazo a un jugador)", "dia 24 y dias 147 a 159"),
    ("Desinformacion y defensa", "2000", r"(OK|FALLA) Desinformacion", "dias 60 y 76"),
    ("Gobernantes de los arboles", "2000", r"128 Gobernantes:", "dia 236"),
    ("Florida y Gore", "2000", r"(OK|FALLA) Gore", "dia 300"),
    ("Cumbres (incluye Quebec)", "2000", r"(OK|FALLA) Cumbre", "dias 170 y 186"),
    ("Cumbres lejanas agendadas", "2000", None, "un guardado automatico"),
    ("Nucleo a 1.000", "2000", r"128 Nucleo:", "dia 20"),
    ("Capital de Europa", "2000", r"128 Capital:", "dia 22"),
    ("Europa sin Estados Unidos", "2000", r"(OK|FALLA) Rumbo de EE\. UU\.", "dia 40"),
    ("Contagio de deuda", "2000", r"(OK|FALLA) Contagio", "dia 172"),
    ("Burbuja puntocom", "2000", r"(OK|FALLA|AVISO) Puntocom", "dia 299"),
    ("Enfoques genericos ya hechos", "2020", r"128 Generico:", "dia 5"),
    ("Ahorro de San Marino", "2020", r"128 San Marino:", "dia 60"),
    ("Osetia del Sur", "2020", r"128 Osetia:", "dia 60"),
]


def read(path):
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def clean(line):
    return re.sub(r"^(\[[^\]]*\])+:?\s*", "", line.strip())


def texts(lines):
    """The text of the top bar in each state, as the game wrote it."""
    bad = []
    for l in lines:
        m = re.search(r"128 Texto (\w+) (\w+): ?(.*)$", l)
        if not m:
            continue
        # The game writes the colour code of § as the control character 0x11 in game.log.
        what, case, text = m[1], m[2], re.sub("[§\ufffd\x11].|[§\x11!]", "", m[3]).strip()
        want = {"lleno": r"^(Lleno|Full)$", "vacio": r"^0$", "hambre": r"^\d+d$"}.get(case)
        if case in ("subiendo", "bajando"):
            want = r"\d"
        if not text or "MDR_" in text or "[" in text or (want and not re.search(want, text)):
            bad.append(f"texto de {what} {case}: '{text}'")
    return bad


def parse_save(path):
    """(date, {tag: completed focuses}, pending events of the USA)."""
    done, pending, cur, fld, inside, date = {}, set(), None, None, False, None
    with open(path, encoding="utf-8", errors="replace") as h:
        for l in h:
            if date is None and l.startswith('date="'):
                date = tuple(int(x) for x in l.split('"')[1].split(".")[:3])
            if l.startswith("countries={"):
                inside = True
                continue
            if not inside:
                continue
            if re.match(r"[a-z_]+=\{", l):   # the next section of the save (the braces inside countries are not always indented)
                break
            if l.startswith("\t") and l[1] != "\t":
                m = re.match(r"\t([A-Z][A-Z0-9]{2})=\{", l)
                if m:
                    cur, fld = m[1], None
                continue
            if l.startswith("\t\t") and l[2] != "\t":
                fld = l.strip().split("=")[0]
                continue
            if fld == "focus" and 'completed="' in l:
                done.setdefault(cur, set()).add(l.split('"')[1])
            elif fld == "delayed_event" and cur == "USA" and l.startswith('\t\t\tevent="'):
                pending.add(l.split('"')[1])
    return date, done, pending


def instant():
    """Focuses Millennium Dawn gives a cost under one week (Italy's opening chain is cost 0.1): they fall together by design."""
    found = set()
    for p in (ROOT / "common/national_focus").glob("*.txt"):
        for block in re.split(r"(?m)^[ \t]*(?:focus|shared_focus) *= *\{", read(p))[1:]:
            i, c = re.search(r"(?m)^\s*id *= *(\w+)", block), re.search(r"(?m)^\s*cost *= *([\d.]+)", block)
            if i and c and float(c[1]) < 1:
                found.add(i[1])
    return found


def saves():
    """Automatic saves of the 2000 start written during the last session."""
    log = LOGS / "game.log"
    folder = LOGS / "../save games"
    if not log.exists():
        return []
    since = log.stat().st_mtime - 12 * 3600
    found = []
    for p in folder.glob("autosave*.hoi4"):
        with open(p, "rb") as h:
            head = h.read(4000)
        if p.stat().st_mtime >= since and head.startswith(b"HOI4txt") and re.search(rb'\ndate="2000\.', head):
            found.append(p)
    return sorted((parse_save(p) for p in found), key=lambda s: s[0])


def main():
    lines = [l for l in read(LOGS / "game.log").split("\n") if "MDR" in l or " executed" in l]
    # Not any "MDR 2020 ": the war events also run in the 2000 start and log "MDR 2020 SUCESO". These checks only run in 2020.
    start = "2020" if any(re.search(r"MDR 2020 (FOTO|MUNDO|POL|FAC|TEC|ECO|EJE|MAR|PAS|ESP)\b|MDR 2020 FIN", l) for l in lines) else "2000"
    sv = saves() if start == "2000" else []
    extra = {}

    # Chains: from one monthly save to the next a country finishes one or two focuses, not a handful.
    chain, pairs, quick = [], 0, instant()
    for (d0, a, _), (d1, b, _) in zip(sv, sv[1:]):
        if (d1[0] * 12 + d1[1]) - (d0[0] * 12 + d0[1]) != 1:
            continue
        pairs += 1
        for tag, now in b.items():
            new = sorted(f for f in now - a.get(tag, set()) - quick if not f.startswith("mdr_demo"))
            if tag not in FORCED and len(new) >= 4:
                chain.append(f"{tag} completo {len(new)} en un mes (hasta {d1[1]}/{d1[0]}): {' '.join(new[:8])}")
    if pairs:
        extra["Enfoques que caen en cadena"] = (pairs, chain)

    if sv:
        date, _, pending = sv[-1]
        ran = {m[1] for l in lines for m in [re.search(r": (mdr_sum\.\d+) executed", l)] if m}
        lost = [f"mdr_sum.{n}0 no quedo agendada" for n in range(1, 23) if f"mdr_sum.{n}0" not in ran | pending]
        extra["Cumbres lejanas agendadas"] = (22 - len(lost), lost)

    out, short = [f"== Pruebas de la 1.2.8 (inicio de {start})"], []
    for name, st, rx, when in TOPICS:
        if st != start:
            continue
        if rx is None:
            good, bad = extra.get(name, (0, []))
        else:
            mine = [l for l in lines if re.search(rx, l)]
            good = len({clean(l) for l in mine if " OK " in l})
            bad = sorted({clean(l) for l in mine if " FALLA " in l})
            if name == "Barra de municion y comida":
                bad += texts(lines)
        state = "FALLA" if bad else "BIEN" if good else "NO CORRIO"
        out.append(f"  {state:<9} {name}: {good} bien, {len(bad)} fallas" + ("" if good or bad else f" ({when})"))
        short.append(out[-1])
        out += [f"              {b[:220]}" for b in bad[:12]]
    out.append(f"  Los del inicio de {'2000' if start == '2020' else '2020'} no se miran en esta partida.")
    sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(out))


main()
