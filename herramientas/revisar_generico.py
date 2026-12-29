"""Walks the generic tree as the AI would, without the game: every country of generico_caminos.py from 2000 and from 2020, always the focus with most weight.
Checks that nobody is left without a focus before the branches are over, that each fork is taken once and on the road, and that dated things come near their year.
    python herramientas/revisar_generico.py [TAG]      (a few seconds; with a tag it lists its road)"""
import sys

import make_generico as G
import generico_caminos as C

G.load_branches()
G.arbol_comun.finish(G.__dict__, G.ORDER, set())
R = C.Roads(G.F)
R.triggers()
COST = {i: x["cost"] * 7 / 365 for i, x in R.by.items()}
ONLY = sys.argv[1] if len(sys.argv) > 1 else None


def walk(tag, start, end):
    done, when, d, idle = set(R.done(tag)) if start > 2019 else set(), {}, start, 0
    own = C.parse_cache()[tag][1]
    while d < end:
        best = None
        for i in R.by:
            if i in done or (R.mut[i] and i not in R.pick[tag]) or not all(any(p in done for p in g) for g in R.pre[i]):
                continue
            y = own.get(i, 0)
            if y > 2000 and d < y:
                continue
            now = R.year[tag].get(i)
            w = 7.3 if now and d >= (now if own.get(i) else now - 2) else 1
            if best is None or w > best[0]:
                best = (w, i)
        if best is None:
            if any(y > d for i, y in R.year[tag].items() if i not in done):
                d += 0.1
                idle += 0.1
                continue
            break
        d += COST[best[1]] * 1.9      # the rest of the time goes to Millennium Dawn's own branches
        done.add(best[1])
        when[best[1]] = d
    return done, when, idle, d


bad, late, n = [], [], 0
for tag in ([ONLY] if ONLY else R.kind):
    for start, end in ((2000, 2045), (2020.63, 2060)):
        done, when, idle, d = walk(tag, start, end)
        for g in R.groups:
            if len(set(g) & done) > 1:
                bad.append((tag, start, "two roads of a fork", set(g) & done))
        want = {i for i in R.by if (i in R.pick[tag] or not R.mut[i]) and i not in done}
        # what stays undone must hang from a road the country did not take
        for i in want:
            if all(any(p in done for p in g) for g in R.pre[i]):
                bad.append((tag, start, "could go on and stopped", i))
        own = C.parse_cache()[tag][1]
        late += [(round(t - own[i], 1), tag, i) for i, t in when.items() if start == 2000 and own.get(i, 0) > 2000]
        n += 1
        if ONLY:
            print(start, "hechos al empezar:", len(R.done(tag)) if start > 2019 else 0, "\n  ", "  ".join(f"{i}:{t:.1f}" for i, t in sorted(when.items(), key=lambda q: q[1])))
late.sort()
print(f"{n} recorridos; {len(bad)} fallas; atraso de los enfoques con fecha (inicio de 2000): mediana {late[len(late) // 2][0] if late else 0} anios, "
      f"{sum(a > 3 for a, *_ in late)} de {len(late)} con mas de 3 anios")
for b in bad[:30]:
    print("  ", b)
if not ONLY:
    G.sys.stdout.flush()
