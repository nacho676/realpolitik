# Compact focus-tree layout shared by make_mongolia / make_taiwan / make_sudafrica / make_filipinas.
# Goal: short prerequisite lines like the USA and Russia trees (dx mean ~1.5-2, dy = 1).
# Steps per band of branches: (1) depth = longest path, then pull ancestors down where they have slack (no long vertical
# lines); (2) order every row by barycenter sweeps (fewer crossings); (3) x from the mean of parents and children, then
# isotonic regression (pool adjacent violators) so rows keep a minimum gap of MIN_GAP with the least displacement.

MIN_GAP = 2        # a focus box is two grid units wide
BAND_GAP = 2       # empty rows between bands
BRANCH_PAD = 0     # extra columns between branches of one band (0 = fully packed)
SWEEPS = 14


MUTEX_GAP = 5      # exclusive focuses sit apart so the red line between them reads clearly


def _pav(desired, gaps):
    """Minimise sum (x_i - d_i)^2 with x_{i+1} - x_i >= gaps[i] (gaps has len(desired)-1 items)."""
    off = [0]
    for g in gaps:
        off.append(off[-1] + g)
    y = [d - o for d, o in zip(desired, off)]
    blocks = []  # [sum, count]
    for v in y:
        blocks.append([v, 1])
        while len(blocks) > 1 and blocks[-2][0] / blocks[-2][1] > blocks[-1][0] / blocks[-1][1]:
            s, c = blocks.pop()
            blocks[-1][0] += s
            blocks[-1][1] += c
    out = []
    for s, c in blocks:
        out += [s / c] * c
    return [v + o for v, o in zip(out, off)]


def compact_layout(F, BANDS):
    by = {x["id"]: x for x in F}
    band_of = {b: i for i, band in enumerate(BANDS) for b in band}
    border = {b: i for i, band in enumerate(BANDS) for b in band}
    flat = [b for band in BANDS for b in band]
    border = {b: i for i, b in enumerate(flat)}

    mutex = {x["id"]: set(x.get("mutex") or []) for x in F}
    parents = {x["id"]: [p for g in x["pre"] for p in g
                         if p in by and band_of[by[p]["branch"]] == band_of[x["branch"]]] for x in F}
    kids = {x["id"]: [] for x in F}
    for c, ps in parents.items():
        for p in ps:
            kids[p].append(c)

    depth = {}

    def d(n):
        if n not in depth:
            depth[n] = 0 if not parents[n] else 1 + max(d(p) for p in parents[n])
        return depth[n]

    for x in F:
        d(x["id"])
    # pull nodes down toward their earliest child (only when that keeps every edge >= 1)
    order = sorted(by, key=lambda n: -depth[n])
    for _ in range(3):
        for n in order:
            if kids[n]:
                depth[n] = max(depth[n], min(depth[c] for c in kids[n]) - 1)

    pos, y0, max_x = {}, 0, 0
    band_w, band_ids = [], []
    for bi, band in enumerate(BANDS):
        ids = [x["id"] for x in F if band_of[x["branch"]] == bi]
        if not ids:
            band_w.append(0)
            continue
        base = min(depth[n] for n in ids)
        rows = {}
        for n in ids:
            rows.setdefault(depth[n] - base, []).append(n)
        h = max(rows) + 1
        # initial order: branch, then declaration order
        idx = {x["id"]: i for i, x in enumerate(F)}
        for r in rows.values():
            r.sort(key=lambda n: (border[by[n]["branch"]], idx[n]))
        xs = {}
        for r in rows.values():
            for i, n in enumerate(r):
                xs[n] = i * MIN_GAP
        for it in range(SWEEPS):
            down = it % 2 == 0
            rr = range(h) if down else range(h - 1, -1, -1)
            for r in rr:
                row = rows.get(r, [])
                if not row:
                    continue
                key = {}
                for n in row:
                    nb = parents[n] if down else kids[n]
                    nb = [m for m in nb if m in xs]
                    # use both sides for the position, one side for the order
                    key[n] = sum(xs[m] for m in nb) / len(nb) if nb else xs[n]
                grp = {n: min([idx[n]] + [idx[m] for m in mutex[n] if m in idx]) for n in row}
                row.sort(key=lambda n: (key[n], grp[n], border[by[n]["branch"]], idx[n]))
                want = []
                for n in row:
                    pk = [xs[m] for m in parents[n]]
                    ck = [xs[m] for m in kids[n]]
                    vals = pk + ck
                    want.append(sum(vals) / len(vals) if vals else xs[n])
                gaps = [MUTEX_GAP if (b in mutex.get(a, ()) or a in mutex.get(b, ())) else MIN_GAP
                        for a, b in zip(row, row[1:])]
                new = _pav(want, gaps)
                for n, v in zip(row, new):
                    xs[n] = v
        # final pass: tight pack from the left
        lo = min(xs.values())
        for n in ids:
            pos[n] = (int(round(xs[n] - lo)), y0 + depth[n] - base)
            band_ids.append((bi, n))
        band_w.append(max(xs[n] - lo for n in ids))
        max_x = max(max_x, band_w[-1])
        y0 += h + BAND_GAP
    for bi, n in band_ids:  # centre every band
        px, py = pos[n]
        pos[n] = (px + int((max_x - band_w[bi]) // 2), py)
    return pos, int(max_x)
