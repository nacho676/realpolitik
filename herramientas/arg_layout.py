"""Layout of the eight national trees: each branch on its own, layered, with few crossings.

Format measured on the trees of Millennium Dawn and the base game: focuses 2 columns apart (exclusive ones too), a parent
1 or 2 columns from its children, the main branches side by side from the top row, short ones under them.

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

GAP, MUTEX_GAP, CLIQUE_GAP = 2, 2, 2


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


def _stagger(by, par, kid, mut, dep, cap):
    """Rows wider than `cap` focuses: whole sub-branches start some rows lower, as the wide fans of MD do."""
    def unit(n):
        s, todo = set(), [n]
        while todo:
            q = todo.pop()
            if q not in s:
                s.add(q)
                todo += kid[q] + list(mut[q])
        return s
    units = {frozenset(unit(n)) for n in by}
    units = sorted((u for u in units if all(par[n] for n in u)), key=lambda u: (len(u), sorted(u)))

    def cost(e):
        rows = {}
        for n in by:
            rows[e[n]] = rows.get(e[n], 0) + 1
            for r in range(min((e[p] for p in par[n]), default=e[n]) + 1, e[n]):
                rows[r] = rows.get(r, 0) + 0.5
        long = sum(e[n] - e[p] - 1 for n in by for p in par[n])
        return 3 * sum(max(0, v - cap) ** 2 for v in rows.values()) + long + 2 * max(rows)
    c = cost(dep)
    while True:
        best = None
        for u in units:
            for s in (1, 2, 3, 4, 5):
                e = {n: d + s * (n in u) for n, d in dep.items()}
                k = cost(e)
                if k < c - 1e-9 and (best is None or k < best[0]):
                    best = (k, e)
        if not best:
            return
        c = best[0]
        dep.update(best[1])


def _place(items, seed, tries, long_w, cap=None):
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
    if cap:
        _stagger(by, par, kid, mut, dep, cap)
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
    o = _search(items, (9, 11, 14))
    f.parent.mkdir(exist_ok=True)
    f.write_text(json.dumps(o), encoding="utf-8")
    return o


def _search(items, caps=(None,)):
    """Best of several placements: fewest lines over a focus, then crossings, then width and length of the lines."""
    best = None
    for cap in caps:
        for seed in range(9):
            for long_w in (1, 3, 9):
                o = _place(items, seed, 9, long_w, cap)
                k = (o[3] * 7 + o[1] + 3 * o[2] + max(v[0] for v in o[0].values()) / 2,)
                if cap:
                    k = (k[0] + 9 * _reach(items, o[0]),)
                if best is None or k < best[0]:
                    best = (k, o)
    return best[1]


def _reach(items, p):
    """Mean columns between a focus and its parents (1.0 to 2.3 in the trees of MD)."""
    d = [abs(p[q][0] - p[x["id"]][0]) for x in items for g in x["pre"] for q in g if q in p]
    return sum(d) / max(1, len(d))


def layout(F, order, gap=3, vgap=2):
    """Branches from left to right in reading order; one that fits under a neighbour goes there."""
    from concurrent.futures import ProcessPoolExecutor
    pos, report = {}, []
    groups = [(br, [dict(id=x["id"], pre=x["pre"], mutex=x["mutex"]) for x in F if x["branch"] == br]) for br in order]
    with ProcessPoolExecutor(max_workers=4) as ex:
        placed = dict(zip(order, ex.map(one, [g[1] for g in groups])))
    size = {br: (max(v[0] for v in o[0].values()) + 1, max(v[1] for v in o[0].values()) + 1) for br, o in placed.items()}
    top = max(26, *(h for _w, h in size.values())) + 1      # MD's trees are 14 to 30 rows high
    at = _pack(order, size, top, gap, vgap)
    for br, items in groups:
        p, nc, ap, over = placed[br]
        for n, (x, y) in p.items():
            pos[n] = (x + at[br][0], y + at[br][1])
        report.append((br, len(items), *size[br], nc, ap, over))
    return pos, max(v[0] for v in pos.values()), report


def _pack(order, size, top, gap, vgap):
    """Columns of one or more stacked branches: the narrowest total width, then the least shuffling of the order."""
    from functools import lru_cache
    n = len(order)

    @lru_cache(None)
    def best(left):
        if not left:
            return 0, ()
        out = None
        first, rest = left[0], left[1:]
        for m in range(1 << len(rest)):
            col = (first,) + tuple(b for i, b in enumerate(rest) if m >> i & 1)
            if len(col) > 3 or sum(size[b][1] for b in col) + vgap * (len(col) - 1) > top:
                continue
            w, c = best(tuple(b for b in rest if b not in col))
            w += max(size[b][0] for b in col) + gap + sum(order.index(b) - order.index(a) - 1 for a, b in zip(col, col[1:]))
            if out is None or w < out[0]:
                out = (w, (col,) + c)
        return out
    at, x = {}, 0
    for col in best(tuple(order))[1]:
        w, y = max(size[b][0] for b in col), 0
        for b in sorted(col, key=lambda b: -size[b][1]):
            at[b] = (x + (w - size[b][0]) // 2, y)
            y += size[b][1] + vgap
        x += w + gap
    return at
