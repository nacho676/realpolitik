"""Paises a los que les llegan demasiados eventos juntos, sacado de game.log (el reporte de MD, event_load.py, solo ve el calendario de MD).
Uso: python herramientas/eventos_seguidos.py [game.log] [--dias 30] [--desde AAAA.M.D] [--hasta AAAA.M.D]
Cuenta opciones elegidas («xxx.N.a executed»). En el inicio de 2000 con diagnostico hay eventos forzados: usar --hasta 2000.6.1."""
import argparse, collections, datetime, re
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("log", nargs="?", default=str(Path(__file__).resolve().parents[3] / "logs/game.log"))
ap.add_argument("--dias", type=int, default=30); ap.add_argument("--desde", default="1.1.1"); ap.add_argument("--hasta", default="9999.1.1")
a = ap.parse_args()
day = lambda s: datetime.date(*map(int, s.split("."))).toordinal()
lo, hi = day(a.desde), day(a.hasta); E = collections.defaultdict(set)
RX = re.compile(r"\[(\d+\.\d+\.\d+)\.\d+\]:.*?\d{4}: ?([^:]+): ?([A-Za-z_]\w*\.\d+)\.\w+ executed")
for l in open(a.log, encoding="utf-8", errors="ignore"):
    m = RX.search(l)
    if m and lo <= day(m[1]) <= hi: E[m[2].strip()].add((day(m[1]), m[3]))
rows = []
for c, ev in E.items():
    ev = sorted(ev); best = max(([x for x in ev if d <= x[0] < d + a.dias] for d, _ in ev), key=len)
    rows.append((len(best), len(ev), c, best))
rows.sort(key=lambda r: (-r[0], r[2])); allv = [e for r in rows for e in E[r[2]]]
print(f"{len(rows)} paises, {len(allv)} eventos, {sum(e[1].startswith('mdr_') for e in allv)} nuestros. Peor tramo de {a.dias} dias de cada pais:")
for n, t, c, b in rows[:15]:
    ours = sum(x[1].startswith("mdr_") for x in b)
    print(f"{c[:26]:26} {n:3} juntos ({ours} nuestros) desde {datetime.date.fromordinal(b[0][0])}, {t} en total: " + " ".join(f"{k}x{v}" if v > 1 else k for k, v in collections.Counter(x[1] for x in b).most_common(12)))
rep = collections.Counter(e[1] for e in allv if e[1].startswith("mdr_"))
print("Nuestros mas repetidos:", ", ".join(f"{k} {v}" for k, v in rep.most_common(12)))
