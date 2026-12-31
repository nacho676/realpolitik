"""Puts the continuous focus panel of every focus tree where it covers nothing (continuous_focus_position).

The panel is 770 x 380 px and sits inside the tree, so a fixed position ends up on top of focuses as soon as a tree grows.
Measures every tree (focuses, their links and our demography branch) and, where the panel covers something, moves it to the
nearest free place from where the tree opens. Trees whose panel is already clear are not touched. The 2000 and 2020 starts share it.
    python herramientas/panel_continuo.py            corrects and lists
    python herramientas/panel_continuo.py --ver      only lists
Run it after actualizar_arboles.ps1 (it calls it) and after any generator of a national tree.
"""
import re, sys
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

def blocks(s, kw):
    """Every `kw = { ... }` block of s (comments already removed)."""
    for m in re.finditer(r'(?<![\w.])' + kw + r'\s*=\s*\{', s):
        d, i = 1, m.end()
        for t in re.finditer(r'[{}]', s[i:]):
            d += 1 if t[0] == '{' else -1
            if not d: yield s[m.start():i + t.end()]; break

def clean(s): return re.sub(r'#[^\n]*', '', s)

def focus(b):
    """One focus block: position, offsets, parents."""
    top, subs, d, last = [], {}, 0, 0
    for t in re.finditer(r'[{}]', b):
        if t[0] == '{':
            if d == 1: top.append(b[last:t.start()]); start = t.start(); key = re.search(r'(\w+)\s*=\s*$', b[:start])
            d += 1
        else:
            d -= 1
            if d == 1: subs.setdefault(key[1] if key else '', []).append(b[start:t.end()]); last = t.end()
    top.append(b[last:]); top = ' '.join(top)
    def num(k, s): m = re.search(r'(?<!\w)' + k + r'\s*=\s*(-?[\d.]+)', s); return float(m[1]) if m else 0.0
    i = re.search(r'(?<!\w)id\s*=\s*"?([\w.]+)', top); rel = re.search(r'relative_position_id\s*=\s*"?([\w.]+)', top)
    return i and i[1], {'x': num('x', top), 'y': num('y', top), 'rel': rel and rel[1], 'branch': 'allow_branch' in subs,
        'ox': sum(num('x', o) for o in subs.get('offset', [])), 'oy': sum(num('y', o) for o in subs.get('offset', [])),
        'pre': [p for q in subs.get('prerequisite', []) for p in re.findall(r'focus\s*=\s*([\w.]+)', q)]}

def place(foc, offsets):
    memo = {}
    def at(k, seen=()):
        if k not in memo:
            f = foc[k]; x, y = f['x'] + f['ox'] * offsets, f['y'] + f['oy'] * offsets
            if f['rel'] in foc and f['rel'] not in seen: px, py = at(f['rel'], seen + (k,)); x += px; y += py
            memo[k] = (x, y)
        return memo[k]
    return {k: at(k) for k in foc}

def hidden(foc):
    """Focuses inside an allow_branch: the game may not be showing them."""
    out = {k for k, f in foc.items() if f['branch']}; more = True
    while more:
        more = False
        for k, f in foc.items():
            if k not in out and f['pre'] and all(p in out for p in f['pre']): out.add(k); more = True
    return out

def measure(part, shared, demo, off):
    """Boxes and links of everything the tree can draw, in the coordinates continuous_focus_position uses."""
    foc = dict(f for f in map(focus, blocks(part, 'focus')) if f[0])
    have = set(re.findall(r'(?:shared|joint)_focus\s*=\s*([\w.]+)', part)) - {'mdr_demo_root'}; more = True
    while more:                        # a shared focus brings everything that hangs from it
        more = False
        for k, f in shared.items():
            if k not in have and any(p in have for p in f['pre']): have.add(k); more = True
    foc.update({k: shared[k] for k in have if k in shared})
    tid = re.search(r'(?<!\w)id\s*=\s*(\w+)', part)[1]
    extra = {}
    if 'mdr_demo_root' in part:
        ox, oy = off.get(tid, (0, 0)); extra = {k: (x + ox, y + oy) for k, (x, y) in place(demo, 0).items()}
    states = [{**place(foc, o), **extra} for o in (0, 1)]           # conditional offsets off and on
    links = [(p, k) for k, f in {**foc, **(demo if extra else {})}.items() for p in f['pre']]
    # With negative columns (or rows) the game pushes the whole tree right (down) so the first one is at 0, but not the panel.
    # Measured on a screenshot of Serbia's tree: -11 columns, panel 1056 px off. Hidden branches may or may not count: both.
    hide = hidden(foc); shifts = set()
    for P in states:
        for group in (P, {k: v for k, v in P.items() if k not in hide}):
            if group: shifts.add((-min(0, min(v[0] for v in group.values())), -min(0, min(v[1] for v in group.values()))))
    moved = [{k: (x + sx, y + sy) for k, (x, y) in P.items()} for P in states for sx, sy in shifts]
    return tid, moved, links

def main():
    files = [f for f in sorted(D.FOC.glob('*.txt')) if f.name != 'mdr_demography.txt' and f.name not in D.MOVE]
    text = {f: f.read_bytes().decode('utf-8-sig', 'replace') for f in files}
    demotext = (D.FOC / 'mdr_demography.txt').read_text(encoding='utf-8')
    off = {m[3]: (int(m[1]), int(m[2])) for m in re.finditer(r'offset = \{ x = (-?\d+) y = (-?\d+) trigger = \{ has_focus_tree = (\w+) \} \}', demotext)}
    demo = dict(f for f in map(focus, blocks(clean(demotext), 'shared_focus')) if f[0])
    shared = dict(f for t in text.values() for kw in ('shared_focus', 'joint_focus') for f in map(focus, blocks(clean(t), kw)) if f[0])
    moved = seen = 0; bad = []
    for f in files:
        s = text[f]; new = s; ours = f.name.startswith('mdr_')
        for part in blocks(s, r'(?m:^)focus_tree'):
            tid, states, links = measure(clean(part), shared, demo, off)
            if not states or not states[0]: continue
            pos = re.search(r'(?m)^[ \t]*(continuous_focus_position\s*=\s*\{\s*x\s*=\s*(-?\d+)\s*y\s*=\s*(-?\d+)\s*\})', part)
            bx = [b for P in states for b in boxes(P, links)]; seen += 1
            if pos:
                x0, y0 = int(pos[2]), int(pos[3])
                # Millennium Dawn's own trees: only if a focus is covered, a link is not enough
                c = hit(x0, y0, bx if ours else [b for P in states for b in boxes(P, [])], GAP * ours)
                if not c: continue
            first = re.search(r'initial_show_position\s*=\s*\{\s*focus\s*=\s*(\w+)', part); P = states[0]
            sx, sy = P[first[1]] if first and first[1] in P else min(P.values(), key=lambda p: (p[1], p[0]))
            x, y = free_near(bx + [EMBLEM], sx * COL, sy * ROW)
            assert not hit(x, y, bx), tid
            line = f'continuous_focus_position = {{ x = {x} y = {y} }}'
            if pos: fixed = part[:pos.start(1)] + line + part[pos.end(1):]
            else:                    # no position of its own: the default one falls wherever it falls
                nl = '\r\n' if '\r\n' in part else '\n'; end = part.rindex('}'); fixed = part[:end] + '\t' + line + ' # Realpolitik' + nl + part[end:]
            moved += 1; bad.append(f'{f.name:32} {tid:34} ' + (f'({x0}, {y0})' if pos else 'sin posicion') + f' -> ({x}, {y})')
            new = new.replace(part, fixed, 1)
        if new != s and not VIEW: f.write_bytes((b'\xef\xbb\xbf' if f.read_bytes()[:3] == b'\xef\xbb\xbf' else b'') + new.encode('utf-8'))
    print('\n'.join(bad)); print(f'{seen} arboles medidos, {moved} con el panel encima de algo' + ('' if VIEW else ' (corregidos)'))

if __name__ == '__main__': main()
