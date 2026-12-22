"""MERCOSUR law list drawn like Millennium Dawn's "European Union Law List" (used by make_mercosur.py).

Millennium Dawn's button is a web_link to a PNG, shown by the game's own browser window. Ours works the same way: this script only
draws the picture (docs/leyes_mercosur_es.png and _en.png), which has to be online in the repository (LINK in make_mercosur.py).
Positions and lines come from the law table (mercosur_data.py).
"""
import json
import math
import random
from pathlib import Path

import arg_layout
from mercosur_data import LAWS

SX, SY, SW, SH = 0, 0, 1248, 710       # the blue sheet
Z = 2                                  # pixels of the picture per unit
NW, NH = 92, 40                        # box
SKY = (146, 189, 210)
LINE = (62, 84, 98)
CAT = {  # pastel, colour name and what it is, in the words of the original legend
    "INS": ((204, 222, 238), ("Azul", "Blue"), ("Instituciones del MERCOSUR", "Institutions of MERCOSUR")),
    "INF": ((206, 192, 214), ("Violeta", "Purple"), ("Energía e infra- estructura", "Energy and infra- structure")),
    "COM": ((186, 217, 186), ("Verde", "Green"), ("Leyes comerciales", "Trade Laws")),
    "DEF": ((238, 190, 184), ("Rojo", "Red"), ("Políticas de defensa", "Defense Policies")),
    "FIN": ((242, 231, 184), ("Amarillo", "Yellow"), ("Moneda y finanzas", "Money and Finance")),
    "CIU": ((240, 212, 176), ("Naranja", "Orange"), ("Ciudadanía y sociedad", "Citizenship and Society")),
}
NOTE = (("Lista de leyes del MERCOSUR",
         ["El diagrama muestra todas las leyes posibles del MERCOSUR: hacia dónde llevan y cuáles hay que aprobar antes de poder proponerlas.",
          "Línea entera: hace falta. Línea cortada: alcanza con una de las que llegan así. Borde rojo: no convive con otra ley. Se proponen en la pestaña Consejo."]),
        ("MERCOSUR Law List",
         ["The diagram represents all of MERCOSUR's possible laws. It shows what they flow into and what laws must be passed before they can be proposed.",
          "Solid line: required. Dashed line: any one of those arriving like this is enough. Red border: cannot coexist with another law. Propose them in the Council tab."]))
LEGEND = (SX + SW - 150, SY + 14, 138, 30)       # x, y, width, row height
FLAG = (SX + 4, SY + 4, 186, 124)
BOX = (SX + 16, SY + SH - 144, 296, 130)


def _reqs(i):
    return [(r, len(g) > 1) for g in LAWS[i]["req"] for r in g]


ROWS = 8
STEP = (SH - 44 - NH) / (ROWS - 1)


def _span(r):
    """Free stretch of a row (left edge of the first box, left edge of the last): the corners are taken."""
    y = SY + 22 + r * STEP
    lo, hi = SX + 14, SX + SW - 14 - NW
    if y < FLAG[1] + FLAG[3] + 12:
        lo = FLAG[0] + FLAG[2] + 14
    if y < LEGEND[1] + 20 + LEGEND[3] * 6 + 12:
        hi = LEGEND[0] - 14 - NW
    if y + NH > BOX[1] - 12:
        lo = BOX[0] + BOX[2] + 14
    return lo, hi


def _graph(rank):
    """Rows and links with one invisible node per parent on every row its lines cross."""
    rows, up, dn = [[] for _ in range(ROWS)], {}, {}
    for i in LAWS:
        rows[rank[i]].append(i)
        up[i], dn[i] = [], []
    for i in LAWS:
        for r, _ in _reqs(i):
            a = r
            for k in range(rank[r] + 1, rank[i]):
                q = (r, k)
                if q not in up:
                    rows[k].append(q)
                    up[q], dn[q] = [a], []
                    dn[a].append(q)
                a = q
            up[i].append(a)
            dn[a].append(i)
    return rows, up, dn


def _cross(a, b, dn):
    pb = {n: i for i, n in enumerate(b)}
    e = [p for n in a for p in sorted(pb[c] for c in dn[n])]
    return sum(e[i] > e[j] for i in range(len(e)) for j in range(i + 1, len(e)))


def _order(rows, up, dn, start, sweeps=8, polish=False):
    """Order of each row by averages of the neighbours; returns (crossings, rows)."""
    at = dict(start)
    rows = [sorted(r, key=lambda n: at.get(n, 0.5)) for r in rows]
    best = None
    for s in range(sweeps):
        down = s % 2 == 0
        for r in (range(1, ROWS) if down else range(ROWS - 2, -1, -1)):
            ref = rows[r - 1 if down else r + 1]
            px = {n: (i + 0.5) / len(ref) for i, n in enumerate(ref)}
            old = {n: (i + 0.5) / len(rows[r]) for i, n in enumerate(rows[r])}
            src = up if down else dn
            rows[r].sort(key=lambda n: sum(px[q] for q in src[n]) / len(src[n]) if src[n] else old[n])
        c = sum(_cross(x, y, dn) for x, y in zip(rows, rows[1:]))
        if best is None or c < best[0]:
            best = (c, [r[:] for r in rows])
    if polish:
        c, rows = best
        better = True
        while better:
            better = False
            for r in range(ROWS):
                near = lambda: sum(_cross(rows[k], rows[k + 1], dn) for k in (r - 1, r) if 0 <= k < ROWS - 1)
                for i in range(len(rows[r])):
                    for j in range(i + 1, min(i + 5, len(rows[r]))):
                        old = near()
                        rows[r][i], rows[r][j] = rows[r][j], rows[r][i]
                        if near() < old:
                            c += near() - old
                            better = True
                        else:
                            rows[r][i], rows[r][j] = rows[r][j], rows[r][i]
        best = (c, rows)
    return best


def _search():
    """Row of every law and order inside the rows: fewest crossings and shortest lines that fit the free space."""
    kids = {i: [j for j in LAWS if any(r == i for r, _ in _reqs(j))] for i in LAWS}
    dep = {}

    def d(i):
        if i not in dep:
            dep[i] = 1 + max((d(r) for r, _ in _reqs(i)), default=-1)
        return dep[i]
    for i in LAWS:
        d(i)

    def cost(rank, start, **k):
        rows, up, dn = _graph(rank)
        full = 0
        for r, row in enumerate(rows):
            lo, hi = _span(r)
            need = sum(NW + 10 if isinstance(n, int) else 20 for n in row) - NW - 10
            full += max(0, need - (hi - lo)) / 20
        c, o = _order(rows, up, dn, start, **k)
        long_ = sum(1 for q in up if not isinstance(q, int))
        return 5 * c + 1.6 * long_ + 9 * full, o, c, full
    result = None
    for seed in range(5):
        rnd = random.Random(seed)
        rank, start = dict(dep), {i: rnd.random() for i in LAWS}
        cur = cost(rank, start)
        T = 14.0
        for _ in range(2600):
            T *= 0.9985
            nr, ns = dict(rank), dict(start)
            i = rnd.choice(list(LAWS))
            if rnd.random() < 0.65:
                lo = max((nr[r] + 1 for r, _ in _reqs(i)), default=0)
                hi = min((nr[j] - 1 for j in kids[i]), default=ROWS - 1)
                nr[i] = rnd.randint(lo, hi)
            else:
                ns[i] = rnd.random()
            new = cost(nr, ns, sweeps=4)
            if new[0] < cur[0] or rnd.random() < math.exp((cur[0] - new[0]) / T):
                rank, start, cur = nr, ns, new
        fin = cost(rank, start, sweeps=14, polish=True)
        if result is None or fin[0] < result[0]:
            result = (fin[0], rank, fin[1], fin[2], fin[3])
    assert result[4] == 0, "a row does not fit"
    return result[1:4]


def place():
    """{law: (x, y)} of the boxes, [(points, dashed, arrow)] of the lines and the number of crossings.
    The search takes a while: its result is kept in mercosur_mapa.json until the requirements or the sizes change."""
    sig = repr([(i, LAWS[i]["req"]) for i in LAWS]) + repr((ROWS, NW, NH, SW, SH, LEGEND, FLAG, BOX))
    cache = Path(__file__).with_suffix(".json")
    old = json.loads(cache.read_text(encoding="utf-8")) if cache.exists() else {}
    if old.get("sig") != sig:
        rank, rows, nc = _search()
        old = dict(sig=sig, rank={str(k): v for k, v in rank.items()}, rows=rows, crossings=nc)
        cache.write_text(json.dumps(old), encoding="utf-8")
    rank = {int(k): v for k, v in old["rank"].items()}
    rows = [[n if isinstance(n, int) else tuple(n) for n in r] for r in old["rows"]]
    _r, up, dn = _graph(rank)
    real = lambda n: isinstance(n, int)
    pos = {n: (i, r) for r, row in enumerate(rows) for i, n in enumerate(row)}
    X, Y = {}, {}
    gaps = [[NW + 10 if real(a) and real(b) else 14 if not real(a) and not real(b) else NW / 2 + 12 for a, b in zip(row, row[1:])] for row in rows]
    for r, row in enumerate(rows):
        lo, hi = _span(r)
        for k, n in enumerate(row):
            X[n], Y[n] = lo + (hi - lo) * (k + 0.5) / len(row), int(SY + 22 + r * STEP)
    for s in range(160):
        for r in (range(ROWS) if s % 2 == 0 else range(ROWS - 1, -1, -1)):
            row = rows[r]
            if not row:
                continue
            lo, hi = _span(r)
            want = []
            for n in row:
                v = [X[q] for q in up[n] + dn[n] for _ in range(1 if real(n) and real(q) else 3)]
                want.append(sum(v) / len(v) if v else X[n])
            xs = arg_layout.pav(want, gaps[r])
            xs[0] = max(xs[0], lo)
            for k in range(1, len(xs)):
                xs[k] = max(xs[k], xs[k - 1] + gaps[r][k - 1])
            xs[-1] = min(xs[-1], hi)
            for k in range(len(xs) - 2, -1, -1):
                xs[k] = min(xs[k], xs[k + 1] - gaps[r][k])
            for n, v in zip(row, xs):
                X[n] = v
    X = {n: int(round(v + NW / 2)) for n, v in X.items()}
    step, nc = STEP, old["crossings"]
    key = lambda i: i
    chain = {}
    for i in LAWS:
        for r, _ in _reqs(i):
            chain[r, i] = [r] + [(r, k) for k in range(rank[r] + 1, rank[i])] + [i]
    # one lane per parent in the gap under each row; narrower spans nearer the children
    seg = {}
    for (r, i), path in chain.items():
        alt = dict(_reqs(i))[r]
        for a, b in zip(path, path[1:]):
            s = seg.setdefault(a, {})
            s[b] = s.get(b, True) and alt
    lanes, by_row = {}, {}
    for a in seg:
        by_row.setdefault(pos[a][1], []).append(a)
    for r, ps in by_row.items():
        used = []
        for a in sorted(ps, key=lambda n: max([abs(X[c] - X[n]) for c in seg[n]])):
            x0, x1 = min([X[a]] + [X[c] for c in seg[a]]), max([X[a]] + [X[c] for c in seg[a]])
            if x0 == x1:
                lanes[a] = 0
                continue
            k = 0
            while any(k == q and not (x1 + 5 < u0 or x0 - 5 > u1) for q, u0, u1 in used):
                k += 1
            used.append((k, x0, x1))
            lanes[a] = k
        n = max([lanes[a] for a in ps]) + 1
        for a in ps:
            lanes[a] = int(Y[a] + NH + 11 + (step - NH - 27) * (n - lanes[a] - 0.5) / n)
    lines = []
    for a, cs in seg.items():
        y0 = Y[a] + NH
        for c, alt in cs.items():
            y1 = Y[c]
            lines.append(([(X[a], y0), (X[a], lanes[a]), (X[c], lanes[a]), (X[c], y1)], alt, real(c)))
    # the stretch across the row of an invisible node
    for n in pos:
        if not real(n):
            alt = all(seg[n].values())
            lines.append(([(X[n], Y[n]), (X[n], Y[n] + NH)], alt, False))
    return {i: (X[key(i)] - NW // 2, Y[key(i)]) for i in LAWS}, lines, nc


POS, LINES, CROSSINGS = place()


class _Pen:
    """ImageDraw in units: everything is drawn Z times larger so it stays sharp when the browser zooms."""

    def __init__(self, d):
        self.d = d

    def _p(self, xy):
        return [tuple(v * Z for v in q) if isinstance(q, tuple) else q * Z for q in xy]

    def line(self, xy, fill):
        self.d.line(self._p(xy), fill=fill, width=Z)

    def polygon(self, xy, fill):
        self.d.polygon(self._p(xy), fill=fill)

    def rectangle(self, xy, fill=None, outline=None):
        self.d.rectangle(self._p(xy), fill=fill, outline=outline, width=Z)

    def rounded_rectangle(self, xy, rad, fill=None, outline=None):
        self.d.rounded_rectangle(self._p(xy), rad * Z, fill=fill, outline=outline, width=Z)

    def text(self, xy, s, font, fill, anchor="la"):
        self.d.text((xy[0] * Z, xy[1] * Z), s, font=font, fill=fill, anchor=anchor)

    def textlength(self, s, font):
        return self.d.textlength(s, font=font) / Z


def _wrap(d, text, font, w):
    out, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= w or not cur:
            cur = t
        else:
            out.append(cur)
            cur = word
    return out + [cur]


def draw(lang, stars):
    """lang 0 Spanish, 1 English. stars: the emblem's star positions."""
    from PIL import Image, ImageDraw, ImageFont
    F = lambda s, b=False: ImageFont.truetype("arialbd.ttf" if b else "arial.ttf", s * Z)
    im = Image.new("RGB", (SW * Z, SH * Z), SKY)
    d = _Pen(ImageDraw.Draw(im))
    # lines
    for pts, dash, arrow in LINES:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(abs(x1 - x0), abs(y1 - y0))
            if not dash or n == 0:
                d.line([(x0, y0), (x1, y1)], fill=LINE)
                continue
            for s in range(0, n, 7):
                e = min(s + 4, n)
                d.line([(x0 + (x1 - x0) * s // n, y0 + (y1 - y0) * s // n), (x0 + (x1 - x0) * e // n, y0 + (y1 - y0) * e // n)], fill=LINE)
        if arrow:
            x, y = pts[-1]
            d.polygon([(x - 3, y - 6), (x + 3, y - 6), (x, y - 1)], fill=(24, 34, 42))
    # boxes
    for i, (x, y) in POS.items():
        l = LAWS[i]
        d.rectangle([x, y, x + NW - 1, y + NH - 1], fill=CAT[l["cat"]][0], outline=(188, 52, 44) if l["excl"] else (128, 138, 142))
        size = 12
        while True:
            f = F(size)
            ls = _wrap(d, l["short"][lang], f, NW - 8)
            if len(ls) <= 2 and max(d.textlength(t, font=f) for t in ls) <= NW - 6:
                break
            size -= 1
            assert size > 9, ("name does not fit", l["short"][lang])
        for k, t in enumerate(ls):
            d.text((x + NW / 2, y + NH / 2 + (k - (len(ls) - 1) / 2) * (size + 2)), t, font=f, fill=(20, 22, 24), anchor="mm")
    # flag: the bloc's own, four stars over a green horizon
    fx, fy, fw, fh = FLAG
    S = 8
    fl = Image.new("RGBA", (fw * S, fh * S), (250, 251, 252, 255))
    fd = ImageDraw.Draw(fl)
    for sx, sy in stars:
        cx, cy, r = (0.5 + (sx - 0.465)) * fw * S, (0.03 + sy * 1.0) * fh * S, 0.066 * fh * S * 1.15
        fd.polygon([(cx + (r if k % 2 == 0 else r * 0.3) * math.cos(math.pi / 4 * k - math.pi / 2), cy + (r if k % 2 == 0 else r * 0.3) * math.sin(math.pi / 4 * k - math.pi / 2)) for k in range(8)], fill=(28, 62, 142))
    R = 2.1 * fw * S
    fd.arc([fw * S * 0.62 - R, 0.60 * fh * S, fw * S * 0.62 + R, 0.60 * fh * S + 2 * R], 180, 360, fill=(36, 150, 66), width=int(0.028 * fh * S))
    fd.text((fw * S / 2, 0.83 * fh * S), "MERCOSUR", font=ImageFont.truetype("arial.ttf", 20 * S), fill=(28, 62, 142), anchor="mm")
    im.paste(fl.resize((fw * Z, fh * Z), Image.LANCZOS).convert("RGB"), (fx * Z, fy * Z))
    d.rectangle([fx, fy, fx + fw - 1, fy + fh - 1], outline=(150, 160, 170))
    # legend table
    lx, ly, lw, lh = LEGEND
    d.rectangle([lx, ly, lx + lw, ly + 20], fill=(244, 240, 230), outline=(120, 124, 126))
    d.text((lx + lw / 2, ly + 10), ("Leyenda", "Legend")[lang], font=F(14), fill=(20, 22, 24), anchor="mm")
    for k, (c, cname, what) in enumerate(CAT.values()):
        y = ly + 20 + k * lh
        for a, b, t in ((lx, lx + 52, cname[lang]), (lx + 52, lx + lw, what[lang])):
            d.rectangle([a, y, b, y + lh], fill=c, outline=(120, 124, 126))
            f = F(10 if a > lx else 11)
            ls = _wrap(d, t.replace("- ", ""), f, b - a - 4)
            for q, s in enumerate(ls):
                d.text(((a + b) / 2, y + lh / 2 + (q - (len(ls) - 1) / 2) * 12), s, font=f, fill=(20, 22, 24), anchor="mm")
    # note
    bx, by, bw, bh = BOX
    d.rounded_rectangle([bx, by, bx + bw, by + bh], 11, fill=(236, 236, 230), outline=(70, 74, 76))
    title, paras = NOTE[lang]
    d.text((bx + 10, by + 9), title, font=F(15, True), fill=(16, 18, 20))
    y = by + 32
    for p in paras:
        for s in _wrap(d, p, F(11), bw - 18):
            d.text((bx + 10, y), s, font=F(11), fill=(30, 32, 34))
            y += 13
        y += 7
    assert y - 7 <= by + bh, ("note too long", lang, y - by - bh)
    return im


if __name__ == "__main__":
    print("crossings", CROSSINGS)
