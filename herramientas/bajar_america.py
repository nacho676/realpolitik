"""Gives the finished map its proportions, moving each place up or down.

MD draws North America much further north than Europe, and Africa stretched to the south: everything up to the pole had to
fit in the same few rows. construir_mapa.py builds on a canvas DROP rows taller, with those rows at the top; here every
column loses DROP rows. In Europe and Asia they are the empty ones at the top. The Americas move down (160 rows in Alaska,
about 80 in Patagonia) and southern Africa up (about 120). How much, by column and row, is `move` in
artico/datos/proporciones.npz: measured province by province and coast by coast, on a grid every 32 pixels."""
import os
import re

import numpy as np
from scipy.ndimage import binary_dilation, distance_transform_edt, find_objects, gaussian_filter, map_coordinates
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

W, H = 4864, 2048
GRID_W = 5120         # the grids of proporciones.npz count columns on a map this wide
DROP = 168
PROPORTIONS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'artico', 'datos', 'proporciones.npz')


def shift(north, total):
    """Rows each pixel of the canvas moves down (total, W). `move` counts rows from 256 at MD's north edge."""
    d = np.load(PROPORTIONS)
    row = np.clip(np.arange(total) - north + 256, d['move_y'][0], d['move_y'][-1]).astype(np.float32)
    at = np.meshgrid((row - d['move_y'][0]) / 32, np.arange(W, dtype=np.float32) * (GRID_W / W) / 32, indexing='ij')
    s = map_coordinates(d['move'].astype(np.float32), at, order=1, mode='nearest')
    return gaussian_filter(s, (8, 8), mode=('nearest', 'wrap'))


def to_canvas(s, x, row):
    """Canvas rows of places given by column and row on the final map."""
    row = np.asarray(row, float) + DROP
    r = row.copy()
    for _ in range(40):
        r = row - map_coordinates(s, [r, np.asarray(x, float) % W], order=1, mode='nearest')
    return r


def pairs_of(key):
    """Every pair of values that touch, as sorted (a, b)."""
    out = []
    for a, b in ((key, np.roll(key, -1, 1)), (key[:-1], key[1:])):
        d = a != b
        p, q = a[d], b[d]
        out.append(np.unique(np.minimum(p, q) * (1 << 24) + np.maximum(p, q)))
    return np.unique(np.concatenate(out))


def tidy(key, is_land, src):
    """Pixels with no neighbour of their own province (src has none) go to the neighbour of their kind they touch most."""
    h, w = key.shape
    small = np.unique(key, return_counts=True)
    small = small[0][small[1] < 12]
    for _ in range(4):
        near = [(np.arange(h)[:, None] + a, (np.arange(w)[None] + b) % w) for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1))]
        near = [(np.clip(r, 0, h - 1), c) for r, c in near]
        same = sum(((key[n] == key) & ((n[0] != np.arange(h)[:, None]) | (n[1] != np.arange(w)[None]))).astype(int) for n in near)
        rr, cc = np.nonzero((same == 0) & ~np.isin(key, small))
        if not len(rr):
            return
        for r, c in zip(rr.tolist(), cc.tolist()):
            around = [(r + a, (c + b) % w) for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1)) if 0 <= r + a < h]
            kind = [int(key[q]) for q in around if is_land[q] == is_land[r, c]]
            if kind:
                key[r, c] = max(set(kind), key=kind.count)
            else:
                q = around[0]
                key[r, c], is_land[r, c] = key[q], is_land[q]


def crumbs(key, land_keys):
    """Specks of MD's edge provinces left far inside another one (a few pixels of Nunavut in Greenland) go to the
    province around them. Only near the poles, where the new land meets MD's edge. Returns how many."""
    gone = 0
    for rows in (slice(0, 480), slice(2000, key.shape[0])):
        part = key[rows]
        h, w = part.shape
        n = np.arange(h * w).reshape(h, w)
        side, down = part[:, 1:] == part[:, :-1], part[1:] == part[:-1]
        a = np.concatenate([n[:, 1:][side], n[1:][down]])
        b = np.concatenate([n[:, :-1][side], n[:-1][down]])
        piece = connected_components(coo_matrix((np.ones(len(a), bool), (a, b)), shape=(h * w, h * w)), False)[1].reshape(h, w)
        size = np.bincount(piece.ravel())
        whole = dict(zip(*[v.tolist() for v in np.unique(key, return_counts=True)]))
        small = (size[piece] < 40) & np.isin(part, land_keys)
        small[[0, -1]] = small[:, [0, -1]] = False
        order = np.argwhere(small)
        for i in np.unique(piece[small]).tolist():
            spot = order[piece[small] == i]
            mine = int(part[tuple(spot[0])])
            if len(spot) != size[i] or whole[mine] < 5 * size[i]:
                continue
            around = {int(part[r + y, c + x]) for r, c in spot for y, x in ((-1, 0), (1, 0), (0, -1), (0, 1))} - {mine}
            if len(around) == 1 and np.isin(list(around), land_keys).all():
                part[spot[:, 0], spot[:, 1]] = around.pop()
                gone += 1
    return gone


def clean_rivers(rv):
    """Rivers one pixel wide and without loops, which the game does not draw: small holes that squeezing the map closed are
    filled, and then every pixel that is not needed to keep a river in one piece goes. Sources and joins (0 to 2) stay."""
    from scipy.ndimage import label
    rv = rv.copy()
    river = rv < 254
    holes, _ = label(~river, structure=np.ones((3, 3)))
    size = np.bincount(holes.ravel())
    fill = ~river & (size[holes] <= 12)
    if fill.any():
        i = distance_transform_edt(~river, return_indices=True)[1]
        v = rv[i[0], i[1]]
        rv[fill] = np.where(v[fill] < 3, 3, v[fill])
    P = np.pad(rv, 1, constant_values=255).astype(int)
    ring = ((-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1))
    for _ in range(12):
        gone = 0
        for r, c in np.argwhere((P >= 3) & (P < 254)).tolist():
            on = [bool(P[r + a, c + b] < 254) for a, b in ring]
            if on[0] + on[2] + on[4] + on[6] < 2:
                continue
            # 4-connected runs around the pixel that hold a side neighbour: one means the rest stays joined without it
            runs = sum(on[k] and not (on[k - 1] and on[k - 2]) for k in (0, 2, 4, 6))
            if all(on) or runs != 1:
                continue
            P[r, c] = 255
            gone += 1
        if not gone:
            break
    out = P[1:-1, 1:-1]
    return np.where((out == 255) & (rv < 254), 255, np.where(out < 254, out, rv)).astype(np.uint8)


def zero_line(boxes):
    """True if the game divides by zero with this strategic region while loading: it draws a line from the middle of the
    region to the mean of its provinces' middles, unless that point is inside one of them. boxes: (x, y, width, height)
    of each province, y from the bottom."""
    if not boxes:
        return False
    x0, x1 = min(b[0] for b in boxes), max(b[0] + b[2] for b in boxes)
    x = sum(b[0] + b[2] // 2 for b in boxes) // len(boxes)
    y = sum(b[1] + b[3] // 2 for b in boxes) // len(boxes)
    inside = any(b[0] <= x <= b[0] + b[2] and b[1] <= y <= b[1] + b[3] for b in boxes)
    return not inside and abs(x - (x0 + (x1 - x0) // 2)) <= 1


def split_up(pairs, group):
    """The connected pieces of a group of provinces."""
    near = {k: [] for k in group}
    for a, b in pairs:
        if a in near and b in near:
            near[a].append(b)
            near[b].append(a)
    left, out = set(near), []
    while left:
        todo, piece = [left.pop()], set()
        while todo:
            k = todo.pop()
            piece.add(k)
            for q in near[k]:
                if q in left:
                    left.discard(q)
                    todo.append(q)
        out.append(piece)
    return sorted(out, key=len, reverse=True)


def channel(key, here, there, a, drowned):
    """Province a reaches from its pixel `here` up to the pixel next to `there`."""
    (r, c), (r1, c1) = here, there
    while abs(r - r1) + abs(c - c1) > 1:
        if abs(r - r1) >= abs(c - c1):
            r += np.sign(r1 - r)
        else:
            c += np.sign(c1 - c)
        key[r, c] = a
        drowned[r, c] = True


def landlocked(key, coastal, land_keys):
    """Coastal provinces (definition.csv) that touch no sea: the game looks for their sea and crashes entering a match."""
    pairs = pairs_of(key)
    a, b = pairs >> 24, pairs & 0xffffff
    la, lb = np.isin(a, land_keys), np.isin(b, land_keys)
    wet = np.concatenate([a[la & ~lb], b[lb & ~la]])
    return np.setdiff1d(np.intersect1d(coastal, np.unique(key)), wet).tolist()


def open_coasts(key, src, coastal, land_keys, cross):
    """Gives every landlocked coastal province back a way to the nearest sea it touched. Returns the pixels that became
    sea."""
    drowned = np.zeros(key.shape, bool)
    had = pairs_of(src)
    for _ in range(5):
        shut = landlocked(key, coastal, land_keys)
        if not shut:
            break
        for k in shut:
            near = np.concatenate([had[(had >> 24) == k] & 0xffffff, had[(had & 0xffffff) == k] >> 24])
            near = near[~np.isin(near, land_keys)]
            p, best = np.argwhere(key == k), None
            for a in near.tolist():
                q = np.argwhere(key == a)
                if len(q):
                    d, i = cKDTree(p).query(q)
                    if best is None or d.min() < best[0]:
                        best = (d.min(), q[d.argmin()], p[i[d.argmin()]], a)
            if best:
                channel(key, best[1], best[2], best[3], drowned)
        cross(key, np.isin(key, land_keys), np.ones(key.shape, bool))
    return drowned


def rejoin(key, src, regions, cross, land_keys):
    """Sea regions that came apart because a channel closed: the two provinces that touched there get a way through again.
    Returns the pixels that became sea."""
    decode = lambda c: [(int(v) >> 24, int(v) & 0xffffff) for v in c]
    had = decode(pairs_of(src))
    drowned = np.zeros(key.shape, bool)
    for _ in range(4):
        has = decode(pairs_of(key))
        broken = False
        for group in regions:
            pieces = split_up(has, group)
            if len(pieces) <= len(split_up(had, group)):
                continue
            broken = True
            for piece in pieces[1:]:
                best = None
                for a, b in had:
                    if (a in piece) != (b in piece) and a in group and b in group:
                        p, q = np.argwhere(key == a), np.argwhere(key == b)
                        d, i = cKDTree(q).query(p)
                        if best is None or d.min() < best[0]:
                            best = (d.min(), p[d.argmin()], q[i[d.argmin()]], a)
                channel(key, best[1], best[2], best[3], drowned)
        if not broken:
            break
        cross(key, np.isin(key, land_keys), np.ones(key.shape, bool))
    return drowned


def closed_straits(key, src, number, adjacencies):
    """Sea crossings (adjacencies.csv) whose two ends touch in key and did not in src."""
    had, has = pairs_of(src), pairs_of(key)
    out = []
    for line in adjacencies.decode('latin-1').splitlines():
        p = line.split(';')
        if len(p) > 2 and p[0].isdigit() and p[2] == 'sea':
            a, b = sorted((number[int(p[0])], number[int(p[1])]))
            code = a * (1 << 24) + b
            if np.isin(code, has) and not np.isin(code, had):
                out.append((a, b))
    return out


def repair(key, src, nearest, definition, adjacencies, cross):
    """After dropping rows or columns of the province map `src`: lost provinces come back, four-way corners go, tiny
    provinces grow and straits that closed open again. nearest(r, c) is where a pixel of src is now. Changes `key` and
    returns (provinces restored, pixels that became sea)."""
    kind, number, coastal = {}, {}, []
    for line in definition.decode('latin-1').splitlines():
        p = line.split(';')
        if len(p) > 7 and p[0].isdigit():
            k = (int(p[1]) << 16) | (int(p[2]) << 8) | int(p[3])
            kind[k], number[int(p[0])] = p[4], k
            if p[4] == 'land' and p[5] == 'true':
                coastal.append(k)
    land_keys = np.array([k for k, t in kind.items() if t != 'sea'])
    before = np.unique(src)
    lost = np.setdiff1d(before, np.unique(key))
    for k in lost.tolist():
        for r, c in zip(*np.nonzero(src == k)):
            key[nearest(r, c)] = k
    every = np.ones(key.shape, bool)
    cross(key, np.isin(key, land_keys), every)
    is_land = np.isin(key, land_keys)
    keys, counts = np.unique(key, return_counts=True)
    for k in keys[counts < 8].tolist():
        for _ in range(4):
            m = key == k
            if m.sum() >= 8:
                break
            rr, cc = np.nonzero(binary_dilation(m) & ~m & (is_land == is_land[m][0]))
            for r, c in list(zip(rr, cc))[:8 - int(m.sum())]:
                key[r, c] = k
    cross(key, np.isin(key, land_keys), every)
    tidy(key, is_land, src)
    cross(key, np.isin(key, land_keys), every)
    # last, because the steps above can close them again
    drowned = np.zeros(key.shape, bool)
    for turn in range(6):
        shut = closed_straits(key, src, number, adjacencies)
        if not shut:
            break
        sea = distance_transform_edt(np.isin(key, land_keys), return_indices=True)[1]
        for a, b in shut:
            # the bigger province gives the pixels; the other one next, if that made a four-way corner and came back
            if ((key == a).sum() < (key == b).sum()) == (turn % 2 == 0):
                a, b = b, a
            cut = binary_dilation(key == b) & (key == a)
            key[cut] = key[sea[0][cut], sea[1][cut]]
            drowned |= cut
        cross(key, np.isin(key, land_keys), every)
    coastal = np.setdiff1d(coastal, landlocked(src, coastal, land_keys))
    drowned |= open_coasts(key, src, coastal, land_keys, cross)
    if landlocked(key, coastal, land_keys):
        raise SystemExit('Provincias costeras sin mar: el juego se cierra al entrar a la partida.')
    gone = np.setdiff1d(before, np.unique(key))
    if len(gone):
        raise SystemExit('Al ajustar el mapa se perdieron provincias: %s' % gone[:10])
    if closed_straits(key, src, number, adjacencies):
        raise SystemExit('Quedó cerrado un estrecho al ajustar el mapa.')
    return len(lost), drowned


# Columns a place moves sideways on the final map, by column before (across) and final row (down). Squeezing MD's map left
# every country about 14% narrower, enough for the game to write names like France's or Germany's upright: South America,
# Europe and part of Africa get their width back from the Atlantic and the Pacific.
WIDE_COLS = [950, 1330, 1760, 1954, 2095, 2240, 2290, 2400, 2560, 2900, 3060]
WIDE = {
    180:  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    300:  [0, 0, 0, 0, -12, -25, -35, -58, -53, 0, 0],
    450:  [0, 0, 0, 0, -12, -25, -35, -60, -53, 0, 0],
    570:  [0, 0, 0, -32, -58, -83, -95, -78, -53, 0, 0],
    1080: [0, 0, 0, -32, -58, -83, -95, -78, -53, 0, 0],
    1230: [0, 0, 0, 0, -52, -80, -86, -68, -44, -10, 0],
    1360: [0, -19, 11, 25, -30, -72, -78, -62, -40, -9, 0],  # wide enough for Algeria's name to lie flat
    1500: [0, -40, 24, 53, 5, -43, -42, -36, -27, -9, 0],
    2000: [0, -40, 24, 53, 5, -43, -42, -36, -27, -9, 0],
    2200: [0, -40, 24, 53, 5, 0, 0, 0, 0, 0, 0],
    2330: [0, -40, 24, 53, 5, 0, 0, 0, 0, 0, 0],
    2400: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
}


# The same for Iran, India, Japan (to the east, from the Pacific) and Australia (to both sides). Siberia and New Zealand
# stay; China and South-East Asia only move over.
EAST_COLS = [2960, 3230, 3700, 3990, 4080, 4180, 4340, 4460, 4680, 4864]
EAST = {
    420:  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    980:  [0, 42, 112, 112, 112, 112, 136, 105, 48, 0],
    1130: [0, 42, 112, 112, 112, 112, 136, 105, 48, 0],
    1280: [0, 42, 108, 86, 76, 56, 50, 42, 20, 0],
    1560: [0, 38, 92, 74, 64, 50, 44, 38, 15, 0],
    1720: [0, 15, 45, 20, 20, 22, 26, 28, 12, 0],
    1860: [0, 0, 0, -30, -18, -4, 18, 32, 0, 0],
    2260: [0, 0, 0, -30, -18, -4, 18, 32, 0, 0],
    2340: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
}


def between(c, row, cols, rows):
    table = np.array(list(rows.values()), float)
    x = np.interp(c, cols, np.arange(len(cols)))
    y = np.interp(row, list(rows), np.arange(len(rows)))
    x, y = np.broadcast_arrays(x, y)
    x0, y0 = np.minimum(x.astype(int), len(cols) - 2), np.minimum(y.astype(int), len(rows) - 2)
    u, v = x - x0, y - y0
    return ((table[y0, x0] * (1 - u) + table[y0, x0 + 1] * u) * (1 - v)
            + (table[y0 + 1, x0] * (1 - u) + table[y0 + 1, x0 + 1] * u) * v)


def widen(c, row):
    return between(c, row, WIDE_COLS, WIDE) + between(c, row, EAST_COLS, EAST)


def places(key, src, forward):
    """A function (x, z), z counted from the bottom, of src -> the same place on `key`, back inside its own province if it
    fell outside. The game cuts the decimals of a position to find its pixel; rounding them put 640 ports in the
    province next door and it crashed entering a match."""
    u, inv = np.unique(key, return_inverse=True)
    boxes = find_objects(inv.reshape(key.shape) + 1)
    index = {int(k): i for i, k in enumerate(u)}
    h0, h1, w = src.shape[0], key.shape[0], key.shape[1]

    def place(x, z):
        want = int(src[h0 - 1 - int(z), int(x) % w])
        r, c = forward(h0 - 0.5 - z, x - 0.5)
        nx, nz = round(c + 0.5, 2), round(h1 - 0.5 - r, 2)
        if 0 <= nz < h1 and 0 <= nx < w and int(key[h1 - 1 - int(nz), int(nx)]) == want:
            return nx, nz
        sl = boxes[index[want]]
        rr, cc = np.nonzero(key[sl] == want)
        rr, cc = rr + sl[0].start, cc + sl[1].start
        i = int(np.argmin((rr - r) ** 2 + (cc - c) ** 2))
        return float(cc[i]) + 0.5, float(h1 - 1 - rr[i]) + 0.5
    return place


def like(text, value):
    return '%.*f' % (len(text.split('.')[1]) if '.' in text else 0, value)


def move_rivers(rv, go_r, go_c, final):
    """River pixels one by one, joined again where neighbours moved by different amounts."""
    out = np.full((final, W), 254, np.uint8)
    river = rv < 254

    def put(r, c, v):
        ok = (r >= 0) & (r < final) & (c >= 0) & (c < W)
        np.minimum.at(out, (r[ok], c[ok]), v[ok])
    rr, cc = np.nonzero(river)
    put(go_r[rr, cc], go_c[rr, cc], rv[rr, cc])
    for dr, dc in ((0, 1), (1, 0)):
        rr, cc = np.nonzero(river[:rv.shape[0] - dr, :W - dc] & river[dr:, dc:])
        r0, c0, r1, c1 = go_r[rr, cc], go_c[rr, cc], go_r[rr + dr, cc + dc], go_c[rr + dr, cc + dc]
        v = np.maximum(np.maximum(rv[rr, cc], rv[rr + dr, cc + dc]), 3)
        for k in range(1, int(np.abs(c1 - c0).max(initial=0)) + 1):
            m = np.abs(c1 - c0) >= k
            put(r0[m], c0[m] + np.sign(c1[m] - c0[m]) * k, v[m])
        for k in range(1, int(np.abs(r1 - r0).max(initial=0)) + 1):
            m = np.abs(r1 - r0) >= k
            put(r0[m] + np.sign(r1[m] - r0[m]) * k, c1[m], v[m])
    return out


def apply(wr, north, south, cross, rep, regions=()):
    """Takes construir_mapa's Writer, with the canvas already checked, to the final map: images and positions."""
    total = north + H + south
    final = total - DROP
    s = shift(north, total)
    fwd = np.arange(total, dtype=np.float32)[:, None] - DROP + s
    if np.diff(fwd, axis=0).min() < 0.4:
        raise SystemExit('El movimiento del mapa se pliega.')
    back = np.empty((final, W), np.float32)
    out_rows = np.arange(final)
    for c in range(W):
        back[:, c] = np.interp(out_rows, fwd[:, c], np.arange(total))
    # sideways after that: for every final pixel, the canvas column and then its row
    side = np.empty((final, W), np.float32)
    every = np.arange(W)
    for r in range(final):
        side[r] = np.interp(every, every + widen(every, r), every)
    back = map_coordinates(back, [np.broadcast_to(out_rows[:, None], side.shape), side], order=1, mode='nearest')
    near = np.clip(np.round(back).astype(int), 0, total - 1)
    cols = np.clip(np.round(side).astype(int), 0, W - 1)
    go_r = np.round(fwd).astype(int)
    go_c = np.round(every[None, :] + widen(np.broadcast_to(every[None, :], fwd.shape), fwd)).astype(int)

    im = wr.images
    prov = im['provinces'].astype(np.int64)
    src = (prov[..., 0] << 16) | (prov[..., 1] << 8) | prov[..., 2]
    key = src[near, cols].copy()
    steps = np.arange(total)

    def forward(r, c):
        row = float(np.interp(r, steps, fwd[:, int(round(c)) % W]))
        return row, c + float(widen(c, row))
    spot = lambda r, c: (min(max(int(go_r[r, c]), 0), final - 1), min(max(int(go_c[r, c]), 0), W - 1))
    restored, drowned = repair(key, src, spot, wr.files['map/definition.csv'], wr.files['map/adjacencies.csv'], cross)
    land_keys = [(int(p[1]) << 16) | (int(p[2]) << 8) | int(p[3]) for p in
                 (l.split(';') for l in wr.files['map/definition.csv'].decode('latin-1').splitlines())
                 if len(p) > 7 and p[0].isdigit() and p[4] != 'sea']
    specks = crumbs(key, land_keys)
    if specks:
        rep.append('  Motas de provincia limpiadas cerca de los polos: %d.' % specks)
    opened = rejoin(key, src, regions, cross, land_keys)
    drowned |= opened
    im['provinces'] = np.stack([(key >> 16) & 255, (key >> 8) & 255, key & 255], -1).astype(np.uint8)
    rivers = move_rivers(im['rivers'], go_r, go_c, final)
    base = im['rivers'][near, cols]
    im['rivers'] = np.where(rivers < 254, rivers, np.where(base < 254, 255, base)).astype(np.uint8)
    for name in ('heightmap', 'terrain', 'cities'):
        im[name] = im[name][near, cols].copy()
    im['heightmap'][drowned] = np.minimum(im['heightmap'][drowned], 89)
    im['terrain'][drowned] = 15
    im['rivers'][drowned] = 254
    im['rivers'] = clean_rivers(im['rivers'])
    half = back.reshape(final // 2, 2, W // 2, 2).mean((1, 3)) / 2 - 0.25
    hc = side.reshape(final // 2, 2, W // 2, 2).mean((1, 3)) / 2 - 0.25
    im['trees'] = im['trees'][np.clip(np.round(half).astype(int), 0, total // 2 - 1),
                              np.clip(np.round(hc).astype(int), 0, W // 2 - 1)]
    for name in [n for n, a in im.items() if a.ndim == 3 and a.shape[:2] == (total // 2, W // 2)]:
        im[name] = np.stack([map_coordinates(im[name][..., k].astype(np.float32), [half, hc], order=1, mode='nearest')
                             for k in range(im[name].shape[2])], -1).round().astype(np.uint8)

    place = places(key, src, forward)

    def row_line(xf, zf):
        def change(raw):
            p = raw.decode('utf-8').split(';')
            if len(p) > zf:
                x, z = place(float(p[xf]), float(p[zf]))
                p[xf], p[zf] = like(p[xf], x), like(p[zf], z)
            return ';'.join(p).encode('utf-8')
        return change

    def crossing(raw):
        p = raw.decode('latin-1').split(';')
        if len(p) > 7 and p[0].lstrip('-').isdigit():
            for x, y in ((4, 5), (6, 7)):
                if p[x] not in ('-1', '') and p[y] not in ('-1', ''):
                    r, c = forward(total - 1 - float(p[y]), float(p[x]))
                    p[x], p[y] = like(p[x], c), like(p[y], final - 1 - r)
        return ';'.join(p).encode('latin-1')
    for name, change in (('unitstacks.txt', row_line(2, 4)), ('buildings.txt', row_line(2, 4)),
                         ('weatherpositions.txt', row_line(1, 3)), ('adjacencies.csv', crossing)):
        data = wr.files['map/' + name]
        nl = b'\r\n' if b'\r\n' in data[:2000] else b'\n'
        wr.files['map/' + name] = nl.join(change(l) for l in data.split(nl))

    def ambient(m):
        x, z = float(m.group(2)), float(m.group(4))
        if z >= total:
            z -= DROP                                     # the frames past the top edge
        elif z >= 0:
            r, c = forward(total - 1 - z, min(max(x, 0), W - 1))
            z, x = final - 1 - r, x + c - min(max(x, 0), W - 1)
        return m.group(1) + like(m.group(2), x) + m.group(3) + like(m.group(4), z)
    text = wr.files['map/ambient_object.txt'].decode('latin-1')
    text = re.sub(r'(position=\{\s*)([-\d.]+)(\s+[-\d.]+\s+)([-\d.]+)', ambient, text)
    wr.files['map/ambient_object.txt'] = text.encode('latin-1')
    rep.append('Proporciones (América baja hasta %d filas, África sube): %d provincias repuestas, %d píxeles de estrecho reabiertos. '
               'Mapa final: %d x %d.' % (s.max(), restored, int(drowned.sum()), W, final))
    return key, src
