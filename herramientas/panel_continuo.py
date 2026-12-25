"""Puts the continuous focus panel of every focus tree where it covers nothing (continuous_focus_position).

The panel is 770 x 380 px and sits inside the tree, so a fixed position ends up on top of focuses as soon as a tree grows.
Measures every tree (focuses, their links and our demography branch) and, where the panel covers something, moves it to the
nearest free place from where the tree opens. Trees whose panel is already clear are not touched. The 2000 and 2020 starts share it.
    python herramientas/panel_continuo.py            corrects and lists
    python herramientas/panel_continuo.py --ver      only lists
Run it after actualizar_arboles.ps1 (it calls it) and after any generator of a national tree.
"""
import re, sys
from multiprocessing import Pool
import numpy as np
import demografia_offsets as D

COL, ROW, W, H = 96, 130, 770, 380      # interface/nationalfocusview.gui: focus_spacing and continuous_focus_window
MID = 130                               # centre of a focus from its grid point (national_focus_center)
LEFT, RIGHT, TOP, BOTTOM = 46, 214, 14, 140   # what one focus takes; measured on a screenshot of Taiwan's tree, 24 December 2026
GAP = 24
VIEW = '--ver' in sys.argv

def boxes(pts, links):
    out = [(x * COL + LEFT, y * ROW + TOP, x * COL + RIGHT, y * ROW + BOTTOM) for x, y in pts.values()]
    for a, b in links:                   # link: down from the parent, then across just above the child
        if a not in pts or b not in pts: continue
        (ax, ay), (bx, by) = pts[a], pts[b]; ax, bx = ax * COL + MID, bx * COL + MID; ay, by = ay * ROW, by * ROW
        out.append((ax - 8, min(ay, by) + 100, ax + 8, max(ay, by) + 20))
        out.append((min(ax, bx) - 8, by + 8, max(ax, bx) + 8, by + 28))
    return out

EMBLEM = (0, 0, 560, 190)               # the wreath drawn at the top left corner

def hit(px, py, bx, gap=0):
    return sum(b[0] < px + W + gap and b[2] > px - gap and b[1] < py + H + gap and b[3] > py - gap for b in bx)

def free_near(bx, sx, sy, step=16):
    """Free position closest to where the tree opens: summed table of the occupied cells."""
    nx = int(max(b[2] for b in bx) // step) + 2; ny = int((max(b[3] for b in bx) + 2 * GAP + H + 200) // step) + 2; nx = max(nx, (W + 2 * GAP) // step + 3)
    g = np.zeros((ny + 1, nx + 1), np.int32)
    for x0, y0, x1, y1 in bx: g[max(0, int(y0 // step)) + 1:max(0, int(y1 // step) + 1) + 1, max(0, int(x0 // step)) + 1:max(0, int(x1 // step) + 1) + 1] = 1
    s = g.cumsum(0).cumsum(1); w = -(-W // step); h = -(-H // step); k = -(-GAP // step); best = None
    for y in range(0, ny - h):
        for x in range(0, nx - w):
            c = abs(x * step + W / 2 - sx) + 1.3 * abs(y * step + H / 2 - sy)
            if best and c >= best[0]: continue
            a, b, e, f = max(0, y - k), min(ny, y + h + k), max(0, x - k), min(nx, x + w + k)
            if s[b, f] - s[a, f] - s[b, e] + s[a, e] == 0: best = (c, x * step, y * step)
    return best[1], best[2]

def link(s):
    out = []
    for c in re.split(r'\bfocus\s*=\s*\{', s)[1:]:
        i = re.search(r'\bid\s*=\s*(\w+)', c[:400])
        if i:
            cur = i[1]
            # "prerequisite = { focus = X }" has no brace after focus, so it stays in the chunk of its own focus
            out += [(p, cur) for q in re.findall(r'\bprerequisite\s*=\s*\{([^}]*)\}', c) for p in re.findall(r'focus\s*=\s*(\w+)', q)]
    return out

def init(sh): D.SHARED.update(sh)
def one(a):
    """One file: [(tree, its part of the file, points, links)]."""
    s = a; D.POINTS.clear(); D.scan(s); return dict(D.POINTS), link(s)

def main():
    files = [f for f in sorted(D.FOC.glob('*.txt')) if f.name != 'mdr_demography.txt']
    text = {f: f.read_bytes().decode('utf-8-sig', 'replace') for f in files}
    for t in text.values(): D.scan_shared(t)
    demo = (D.FOC / 'mdr_demography.txt').read_text(encoding='utf-8')
    off = {m[3]: (int(m[1]), int(m[2])) for m in re.finditer(r'offset = \{ x = (-?\d+) y = (-?\d+) trigger = \{ has_focus_tree = (\w+) \} \}', demo)}
    D.scan_shared(demo); own = {k: v for k, v in D.SHARED.items() if k.startswith('mdr_demo')}
    def demo_at(k, n=0):
        f = own[k]
        if f['rel'] in own and n < 60: px, py = demo_at(f['rel'], n + 1); return px + f['x'], py + f['y']
        return f['x'], f['y']
    with Pool(6, init, (dict(D.SHARED),)) as pool: res = dict(zip(files, pool.map(one, [text[f] for f in files], chunksize=2)))
    every = [l for _, ls in res.values() for l in ls]; dl = link(demo)
    moved = seen = 0; bad = []
    for f in files:
        s = text[f]; heads = list(re.finditer(r'(?m)^focus_tree\s*=\s*\{', s)); P = res[f][0]; new = s
        for n, h in enumerate(heads):
            part = s[h.start():heads[n + 1].start() if n + 1 < len(heads) else len(s)]
            tid = re.search(r'\bid\s*=\s*(\w+)', part)[1]; pos = re.search(r'continuous_focus_position\s*=\s*\{\s*x\s*=\s*(-?\d+)\s*y\s*=\s*(-?\d+)\s*\}', part)
            if tid not in P or not pos: continue
            pts = dict(P[tid]); links = [l for l in every if l[1] in pts]
            if 'mdr_demo_root' in part:
                ox, oy = off.get(tid, (0, 0)); d = {k: demo_at(k) for k in own}; pts.update({k: (x + ox, y + oy) for k, (x, y) in d.items()}); links += [l for l in dl if l[1] in own]
            bx = boxes(pts, links); x0, y0 = int(pos[1]), int(pos[2]); seen += 1; c = hit(x0, y0, boxes(pts, []) if not f.name.startswith('mdr_') else bx, GAP * f.name.startswith('mdr_'))   # Millennium Dawn's own trees: only if a focus is covered, a link is not enough
            if not c: continue
            first = re.search(r'initial_show_position\s*=\s*\{\s*focus\s*=\s*(\w+)', part); sx, sy = pts.get(first[1], (0, 0)) if first else min(pts.values(), key=lambda p: (p[1], p[0]))
            sx, sy = sx * COL, sy * ROW
            x, y = free_near(bx + [EMBLEM], sx, sy)
            assert not hit(x, y, bx), tid
            moved += 1; bad.append(f'{f.name:32} {tid:34} tapaba {c:3}: ({x0}, {y0}) -> ({x}, {y})')
            a = new.index(part[:200]) if new.count(part[:200]) == 1 else h.start(); i = new.index(pos[0], a)
            new = new[:i] + f'continuous_focus_position = {{ x = {x} y = {y} }}' + new[i + len(pos[0]):]
        if new != s and not VIEW: f.write_bytes((b'\xef\xbb\xbf' if f.read_bytes()[:3] == b'\xef\xbb\xbf' else b'') + new.encode('utf-8'))
    print('\n'.join(bad)); print(f'{seen} arboles medidos, {moved} con el panel encima de algo' + ('' if VIEW else ' (corregidos)'))

if __name__ == '__main__': main()
