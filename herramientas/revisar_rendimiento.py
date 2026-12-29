"""Lee las partidas del diagnostico de rendimiento y ordena los sistemas del mas al menos pesado.

Toma las carpetas que guardo medir_rendimiento.ps1 (Hearts of Iron IV/rendimiento_realpolitik) y, si hay, los registros actuales del juego.
Uso: python herramientas/revisar_rendimiento.py [carpeta ...]     Escribe herramientas/informe_rendimiento.md
"""
import collections, json, re, sys
from datetime import date
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
USER = ROOT.parent.parent
STAMP = re.compile(r"\[(\d+):(\d+):(\d+)\]\[(\d+)\.(\d+)\.(\d+)\.(\d+)\]: ?(.*)")
PERIOD = {"dia": 1, "sem": 7, "mes": 30.4}
MD_PERIOD = {"ingame_update_setup": 7, "microchip_update": 7}
LABEL = {"todo_lo_nuestro": "Todo lo de Realpolitik que se puede apagar", "pasada_semanal": "Pasada semanal", "calendario_diario": "Calendario diario", "estrategias_ia": "Estrategias de IA", "ventanas": "Ventanas propias",
         "decisiones": "Decisiones propias", "calendario_de_md": "Calendario general de MD (para comparar)"}


class Session:
    def __init__(self, d):
        self.dir = d; self.kind = None; self.days = {}; self.blocks = {}; self.bench = []; self.counts = collections.defaultdict(dict); self.end = False; self.warn = False
        prev = None; wrap = 0; cur = None; run = None
        for l in open(d / "game.log", encoding="utf-8", errors="replace"):
            if "MDR PERF" not in l: continue
            m = STAMP.match(l)
            if not m: continue
            h, mi, s, Y, M, D, _ = map(int, m.groups()[:7]); t = h * 3600 + mi * 60 + s + wrap
            if prev is not None and t < prev - 3600: wrap += 86400; t += 86400
            prev = t; w = m[8].split("MDR PERF", 1)[1].split()
            if w[0] == "DIA":
                n = int(float(w[1]))
                if n == 1 and self.days: self.__dict__.update(days={}, blocks={}, bench=[], counts=collections.defaultdict(dict), end=False); cur = None   # se empezo otra partida: vale la ultima
                self.days[n] = (t, date(Y, M, D)); self.last = n
            elif w[0] == "INICIO": self.kind = w[1]
            elif w[0] == "AVISO": self.warn = True
            elif w[0] == "CUENTA":
                if cur is not None:
                    for x in w[1:]: a, b = x.split("="); self.counts[cur][int(a)] = float(b)
            elif w[0] == "TRAMO": cur = int(w[1]); self.blocks[cur] = (self.last, w[2])
            elif w[0] == "MEDICION": self.stop = self.last; cur = None
            elif w[0] == "A": run = [w[1], w[2], int(w[3]), w[4], t, t, 0]; self.bench.append(run)
            elif w[0] == "Z" and run: run[5] = t; run[6] += 1
            elif w[0] == "FIN": self.end = True

    def secs(self): return {n: (self.days[n + 1][0] - self.days[n][0], self.days[n][1]) for n in self.days if n + 1 in self.days}


def treatments(s):
    """Minimos cuadrados: segundos por dia = base + tendencia + dia 1 del mes + efecto de cada tramo."""
    sec = s.secs(); rows = []; stop = getattr(s, "stop", max(s.days)); size = 14
    for i, (start, name) in s.blocks.items():
        for n in range(start + 1, min(start + size, stop)):   # el primer dia del tramo todavia mezcla los dos estados
            if n in sec: rows.append((n, sec[n][0], sec[n][1].day == 1, name, i))
    if len(rows) < 40: return None
    med = float(np.median([r[1] for r in rows])); kept = [r for r in rows if r[1] <= (12 if r[2] else 4) * max(med, 1)]
    names = [x for x in LABEL if any(r[3] == x for r in kept)]; x = np.array([r[0] for r in kept], float); x = (x - x.mean()) / max(x.std(), 1)
    A = np.column_stack([np.ones(len(kept)), x, x * x, [r[2] for r in kept]] + [[r[3] == n for r in kept] for n in names]).astype(float); y = np.array([r[1] for r in kept], float)
    beta, *_ = np.linalg.lstsq(A, y, rcond=None); res = y - A @ beta
    # Error por tramo entero, no por dia: los dias vecinos se parecen.
    inv = np.linalg.pinv(A.T @ A); meat = np.zeros_like(inv)
    for b in {r[4] for r in kept}:
        k = np.array([r[4] == b for r in kept]); g = A[k].T @ res[k]; meat += np.outer(g, g)
    nb = len({r[4] for r in kept}); se = np.sqrt(np.maximum(np.diag(inv @ meat @ inv), 0) * nb / max(nb - A.shape[1], 1)); floor = np.sqrt(np.maximum(np.diag(inv), 0) * res.var())
    se = np.maximum(se, floor); ctrl = [r[1] for r in kept if r[3] == "control"]; base = float(np.mean(ctrl)); eff = [(n, -beta[4 + j], 2 * se[4 + j], sum(r[3] == n for r in kept)) for j, n in enumerate(names)]
    return base, float(beta[3]), eff, len(rows) - len(kept)


def bench(s, base):
    empty = [b[5] - b[4] for b in s.bench if b[0] == "vacio" and b[6]]; zero = float(np.mean(empty)) if empty else 0; out = []
    for name, cad, k, who, a, z, n in s.bench:
        if name in ("vacio", "calibracion") or not n: continue
        one = max(z - a - zero, 0) / k; per = PERIOD.get(cad) or MD_PERIOD.get(name, 1); out.append((one / per / base, name, cad, who, k, z - a, one, 1.5 / k / per / base))
    return sorted(out, reverse=True), next(((b[5] - b[4] - zero) for b in s.bench if b[0] == "calibracion" and b[6]), None)


def memory(d):
    f = d / "memoria.csv"
    if not f.exists(): return None
    rows = [list(map(float, l.split(",")[1:])) for l in f.read_text(encoding="ascii", errors="replace").splitlines()[1:] if re.match(r"\d+:\d+:\d+(,[\d.]+){4}$", l)]
    if len(rows) < 3: return None
    a = np.array(rows); return a[:, 0].max(), a[:, 1].max(), a[:, 2].max(), a[:, 3].min(), a[len(a) // 3, 1], a[-1, 1]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    dirs = [Path(x) for x in sys.argv[1:]] or sorted((USER / "rendimiento_realpolitik").glob("*")) + [USER / "logs"]
    out = ["# Informe de rendimiento", "", "Generado por `herramientas/revisar_rendimiento.py`.", ""]; best = {}; mem = []; seen = set()
    for d in dirs:
        if not (d / "game.log").exists(): continue
        if (m := memory(d)): mem.append((d, m))
        s = Session(d)
        if not s.days: continue
        key = (s.kind, tuple(s.days.values())[:50])
        if key in seen: continue
        seen.add(key); old = best.get(s.kind)
        if old is None or len(s.days) >= len(old.days): best[s.kind] = s
    s, md = best.get("realpolitik"), best.get("md")
    if not s: raise SystemExit("No hay ninguna partida con el mod 'Realpolitik: diagnostico de rendimiento' (falta 'MDR PERF INICIO' en game.log).")
    names = json.loads((next(p for p in (s.dir / "sistemas.json", ROOT.parent / "Realpolitik_Rendimiento/sistemas.json") if p.exists())).read_text(encoding="utf-8")); size = names["tramo"]
    out += [f"Partida: `{s.dir.name}`, {len(s.days)} dias. " + ("Llego al final." if s.end else "**No llego al final:** lo que falta no esta medido.")]
    if s.warn: out.append("**Atencion:** el modo diagnostico normal estaba activado; repetir la partida con esa regla en Desactivado.")
    r = treatments(s); sec = s.secs()
    base = r[0] if r else float(np.mean([v[0] for v in sec.values()]))
    out += ["", f"Un dia de juego tarda {base:.2f} segundos de media en los tramos de control: {60 / base:.1f} dias por minuto."]
    if r:
        out += [f"El primer dia del mes tarda {r[1]:+.1f} segundos mas que los otros (pasada mensual y autoguardado). Pausas descartadas: {r[3]} dias.", "", "## Tramos: cuanto se gana al apagar cada bloque", "",
                "| Bloque apagado | Segundos por dia que ahorra | Margen | Parte del dia | Dias por minuto sin el | Se nota |", "|---|---|---|---|---|---|"]
        for n, e, m, _ in sorted(r[2], key=lambda v: -v[1]): out.append(f"| {LABEL[n]} | {e:.2f} | ±{m:.2f} | {100 * e / base:.0f}% | {60 / max(base - e, 0.1):.1f} | {'si' if e > m else 'no, dentro del ruido'} |")
    if md:
        lo, hi = names["arranque"] + 1, max(md.days) - 1; a = [v[0] for n, v in md.secs().items() if lo <= n <= hi]
        ctl = {n for i, (st, t) in s.blocks.items() if t == "control" for n in range(st + 1, st + size)}; b = [v[0] for n, v in sec.items() if n in ctl and lo <= n <= hi]
        if a and b:
            tr = lambda v: float(np.mean([x for x in v if x <= 4 * max(np.median(v), 1)])); x, y = tr(a), tr(b)
            out += ["", "## Contra Millennium Dawn solo", "", f"En las mismas fechas: MD solo {x:.2f} segundos por dia ({60 / x:.1f} dias por minuto), con Realpolitik {y:.2f} ({60 / y:.1f}). Diferencia: {100 * (y / x - 1):+.0f}%."]
            if r and (tot := next((e for n, e, _, _ in r[2] if n == "todo_lo_nuestro"), None)) is not None: out.append(f"De esa diferencia, lo que se puede apagar explica {tot:.2f} s; el resto ({y - x - tot:+.2f} s) es de lo que no se apaga: enfoques, mapa, ideas y edificios.")
    if s.bench:
        rows, cal = bench(s, base)
        out += ["", "## Medicion directa: sistemas del mas al menos pesado", "", "Cada uno se repitio muchas veces en un dia. **Parte del dia** es lo que pesa en la partida normal; **Tiron** es lo que dura una pasada de todo el mundo, si cae de una vez."
                + (f" Calibracion: {cal / (900 * 225) * 1e6:.2f} millonesimas de segundo por instruccion simple." if cal else ""), "",
                "| Sistema | Cuando | Quien | Parte del dia | Tiron (ms) | Repeticiones | Segundos medidos |", "|---|---|---|---|---|---|---|"]
        for share, n, cad, who, k, t, one, err in rows: out.append(f"| `{n}` | {cad} | {who} | {f'{100 * share:.2f}%' if share > err else f'menos de {100 * err:.2f}%'} | {1000 * one:.0f} | {k} | {t:.0f} |")
        big = [x for x in rows if x[2] != "md"]; out += ["", f"Sumados, los nuestros: {100 * sum(x[0] for x in big):.1f}% del dia."]
    if s.counts:
        out += ["", "## Cuantas veces corre cada sistema", "", "Llamadas por semana en los tramos de control. Para lo semanal, es la cantidad de paises.", "", "| Sistema | Cadencia | Llamadas por semana |", "|---|---|---|"]
        ctl = [c for i, c in s.counts.items() if s.blocks[i][1] == "control"]; rows = []
        for i, n, cad in names["sistemas"]:
            v = [c[i] for c in ctl if i in c]
            if v and sum(v): rows.append((sum(v) / len(v) / size * 7, n, cad))
        out += [f"| `{n}` | {cad} | {v:.1f} |" for v, n, cad in sorted(rows, reverse=True)]
    if mem:
        out += ["", "## Memoria", "", "| Partida | En uso, maximo | Reservada, maximo | De video, maximo | Libre en el equipo, minimo | Reservada al tercio y al final |", "|---|---|---|---|---|---|"]
        for d, (a, b, c, f, x, y) in mem: k = "Realpolitik" if s.dir == d else "MD solo" if md and md.dir == d else ""; out.append(f"| {d.name} {k} | {a / 1024:.1f} GB | {b / 1024:.1f} GB | {c / 1024:.1f} GB | {f / 1024:.1f} GB | {x / 1024:.1f} y {y / 1024:.1f} GB |")
    err = s.dir / "error.log"
    if err.exists():
        bad = [l.strip()[:200] for l in err.read_text(encoding="utf-8", errors="replace").splitlines() if "mdr_pf" in l]
        if bad: out += ["", f"## Errores del propio diagnostico: {len(bad)}", ""] + [f"- {x}" for x in bad[:15]]
    (ROOT / "herramientas/informe_rendimiento.md").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); print("\n".join(out[:60])); print("\nEscrito herramientas/informe_rendimiento.md")


if __name__ == "__main__": main()
