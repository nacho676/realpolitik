"""Layout of the Argentina tree: each branch on its own, layered, with few crossings.

Rows are the longest path from the root. An edge that skips rows gets invisible nodes, so no line runs over a focus.
The order of each row is searched (barycentre sweeps from several random starts, then swaps) to minimise crossings and
to keep mutually exclusive focuses side by side. Columns come from isotonic regression around parents and children.
"""
import hashlib
import json
import random
import tempfile
from bisect import bisect_right
from pathlib import Path

GAP, MUTEX_GAP, CLIQUE_GAP = 2, 5, 3


def pav(want, gaps):
    off = [0]
    for g in gaps:
        off.append(off[-1] + g)
    blocks = []
    for d, o in zip(want, off):
        blocks.append([d - o, 1])
        while len(blocks) > 1 and blocks[-2][0] / blocks[-2][1] > blocks[-1][0] / blocks[-1][1]:
            s, c = blocks.pop()
            blocks[-1][0] += s
            blocks[-1][1] += c
    out = []
    for s, c in blocks:
        out += [s / c] * c
    return [v + o for v, o in zip(out, off)]


def _place(items, seed, tries, long_w):
    by = {x["id"]: x for x in items}
    par = {n: sorted({p for g in x["pre"] for p in g if p in by}) for n, x in by.items()}
    kid = {n: [] for n in by}
    for c, ps in par.items():
        for p in ps:
            kid[p].append(c)
    dep = {}

    def d(n):
        if n not in dep:
            dep[n] = 1 + max((d(p) for p in par[n]), default=-1)
        return dep[n]
    for n in by:
        d(n)
    mut = {n: {m for m in by[n]["mutex"] if m in by} for n in by}
    # exclusive focuses share a row; a focus with slack hangs right above its children
    for _ in range(8):
        for n in by:
            for m_ in mut[n]:
                if dep[m_] < dep[n] and all(dep[c] > dep[n] for c in kid[m_]):
                    dep[m_] = dep[n]
        for n in sorted(by, key=lambda q: -dep[q]):
            if kid[n]:
                lo = min(dep[c] for c in kid[n]) - 1
                if lo > dep[n] and not mut[n]:
                    dep[n] = lo
        for n in by:
            for p in par[n]:
                if dep[n] <= dep[p]:
                    dep[n] = dep[p] + 1
    rows = [[] for _ in range(max(dep.values()) + 1)]
    for n in by:
        rows[dep[n]].append(n)
    up, dn, dummy = {n: [] for n in by}, {n: [] for n in by}, set()
    for c in by:
        for p in par[c]:
            a = p
            for r in range(dep[p] + 1, dep[c]):
                q = f"~{p}~{c}~{r}"
                dummy.add(q)
                rows[r].append(q)
                up[q], dn[q] = [a], []
                dn[a].append(q)
                a = q
            up[c].append(a)
            dn[a].append(c)
    best, best_cost = None, 1e9
    rnd = random.Random(seed)

    def crossings(a, b):
        """Inversions between two rows, counted with a sorted list."""
        pb = {n: i for i, n in enumerate(b)}
        seen, t = [], 0
        for n in a:
            for v in sorted([pb[c] for c in dn[n]]):
                k = bisect_right(seen, v)
                t += len(seen) - k
                seen.insert(k, v)
        return t

    def apart(row):
        ix = {n: i for i, n in enumerate(row)}
        t = 0
        for n in row:
            for q in mut.get(n, ()):
                if q in ix and ix[q] > ix[n]:
                    t += sum(1 for k in row[ix[n] + 1:ix[q]] if k not in mut[n])
        return t

    def cost(o):
        return 10 * sum(crossings(a, b) for a, b in zip(o, o[1:])) + 14 * sum(apart(r) for r in o)

    def local(o, r):
        """The part of cost() that a swap inside row r can change."""
        return (10 * ((crossings(o[r - 1], o[r]) if r else 0) + (crossings(o[r], o[r + 1]) if r + 1 < len(o) else 0))
                + 14 * apart(o[r]))
    for t in range(tries):
        o = [r[:] for r in rows]
        if t:
            for r in o:
                rnd.shuffle(r)
        for s in range(14):
            seq = range(1, len(o)) if s % 2 == 0 else range(len(o) - 2, -1, -1)
            for r in seq:
                ref = {n: i for i, n in enumerate(o[r - 1] if s % 2 == 0 else o[r + 1])}
                src = up if s % 2 == 0 else dn
                old = {n: i for i, n in enumerate(o[r])}
                key = {}
                for n in o[r]:
                    v = [ref[q] for q in src[n] if q in ref]
                    key[n] = sum(v) / len(v) if v else old[n]
                for n in o[r]:  # a clique moves together
                    grp = [q for q in mut.get(n, ()) if q in old]
                    if grp:
                        key[n] = sum(key[q] for q in grp + [n]) / (len(grp) + 1)
                o[r].sort(key=lambda n: (key[n], old[n]))
        c = cost(o)
        improved = True
        while improved:
            improved = False
            for r in range(len(o)):
                for i in range(len(o[r]) - 1):
                    for j in range(i + 1, min(i + 4, len(o[r]))):
                        was = local(o, r)
                        o[r][i], o[r][j] = o[r][j], o[r][i]
                        c2 = c - was + local(o, r)
                        if c2 < c:
                            c, improved = c2, True
                        else:
                            o[r][i], o[r][j] = o[r][j], o[r][i]
        if c < best_cost:
            best, best_cost = [r[:] for r in o], c
        if c == 0:
            break

    def gap(a, b):
        if b in mut.get(a, ()):
            return MUTEX_GAP if len(mut[a]) == 1 else CLIQUE_GAP
        if a in dummy and b in dummy:
            return 1
        return GAP
    xs = {}
    for r in best:
        for i, n in enumerate(r):
            xs[n] = i * GAP
    for s in range(90):
        seq = best if s % 2 == 0 else best[::-1]
        for r in seq:
            want = []
            for n in r:
                v = []
                for q in up[n] + dn[n]:  # long lines want to be straight from end to end
                    v += [xs[q]] * (long_w if (n in dummy or q in dummy) else 1)
                want.append(sum(v) / len(v) if v else xs[n])
            for n, v in zip(r, pav(want, [gap(a, b) for a, b in zip(r, r[1:])])):
                xs[n] = v
    # integer columns that keep every gap
    out = {}
    for r in best:
        last = None
        for i, n in enumerate(r):
            x = round(xs[n])
            if last is not None:
                x = max(x, last + gap(r[i - 1], n))
            xs[n] = last = x
    lo = min(xs[n] for n in by)
    for n in by:
        out[n] = (int(xs[n] - lo), dep[n])
    nc = sum(crossings(a, b) for a, b in zip(best, best[1:]))
    # lines that would run over a focus, whichever end the vertical stretch hangs from
    over = 0
    for c in by:
        for p in par[c]:
            for q in by:
                if dep[p] < dep[q] < dep[c]:
                    over += abs(out[q][0] - out[p][0]) < 1
                    over += abs(out[q][0] - out[c][0]) < 1
    return out, nc, sum(apart(r) for r in best), over


def _key(items):
    return hashlib.md5((Path(__file__).read_text(encoding="utf-8") + json.dumps(items, sort_keys=True)).encode()).hexdigest()


def one(items):
    """Placement of a branch; a branch that did not change is read from a cache in the temporary folder."""
    f = Path(tempfile.gettempdir()) / "mdr_layout_cache" / (_key(items) + ".json")
    if f.exists():
        p, *rest = json.loads(f.read_text(encoding="utf-8"))
        return ({n: tuple(v) for n, v in p.items()}, *rest)
    o = _search(items)
    f.parent.mkdir(exist_ok=True)
    f.write_text(json.dumps(o), encoding="utf-8")
    return o


def _search(items):
    """Best of several placements: fewest lines over a focus, then crossings, then width."""
    best = None
    for seed in range(9):
        for long_w in (1, 3, 9):
            o = _place(items, seed, 9, long_w)
            k = (o[3] * 7 + o[1] + 3 * o[2] + max(v[0] for v in o[0].values()) / 2,)
            if best is None or k < best[0]:
                best = (k, o)
    return best[1]


def layout(F, order, width=74, gap=3):
    """Branches side by side on shelves, in reading order."""
    from concurrent.futures import ProcessPoolExecutor
    pos, cx, cy, rowh, report = {}, 0, 0, 0, []
    groups = [(br, [dict(id=x["id"], pre=x["pre"], mutex=x["mutex"]) for x in F if x["branch"] == br]) for br in order]
    with ProcessPoolExecutor(max_workers=4) as ex:
        placed = list(ex.map(one, [g[1] for g in groups]))
    for (br, items), (p, nc, ap, over) in zip(groups, placed):
        w, h = max(v[0] for v in p.values()) + 1, max(v[1] for v in p.values()) + 1
        if cx and cx + w > width:
            cx, cy, rowh = 0, cy + rowh + 2, 0
        for n, (x, y) in p.items():
            pos[n] = (x + cx, y + cy)
        report.append((br, len(items), w, h, nc, ap, over))
        cx += w + gap
        rowh = max(rowh, h)
    return pos, max(v[0] for v in pos.values()), report
