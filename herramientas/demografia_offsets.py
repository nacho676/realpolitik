"""Place the hidden demography branch inside the box of every focus tree (writes the offset block of mdr_demography.txt).

HOI4 sizes the scroll area of a tree from every position its focuses can take. The shared demography root has one
offset per tree, and the widest Millennium Dawn trees are ~280 columns wide, so a tree with its branch on the far
right (or the engine adding all offsets together) scrolls far into empty space. Rule: a tree up to LIMIT columns wide
gets the branch right of its last column (as before); a wider tree gets it below its last row, at the left edge.
Run after actualizar_arboles.ps1 and after any generator of a national tree.
"""
import re, pathlib, sys
from bajar_conjuntas import MOVE

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOC = ROOT / "common/national_focus"
LIMIT = 70

def tokens(t):
    out = re.findall(r'"[^"\n]*"|#[^\n]*|\{|\}|=|[^\s{}=#"]+', t)
    return [x for x in out if not x.startswith('#')]

POINTS = {}   # tree id -> {focus id: (x, y)}, filled by scan (used by panel_continuo.py)
SHARED = {}   # id -> {'x','y','rel'} of every top-level shared_focus = { } block

def scan_shared(text):
    tk = tokens(text); i = 0
    while i + 2 < len(tk):
        if tk[i] == 'shared_focus' and tk[i+1] == '=' and tk[i+2] == '{':
            k = i + 3; dd = 1; f = {'x': 0.0, 'y': 0.0, 'rel': None, 'id': None}
            while dd:
                u = tk[k]
                if u == '{': dd += 1
                elif u == '}': dd -= 1
                elif dd == 1 and tk[k+1] == '=':
                    if u in ('x', 'y'):
                        try: f[u] = float(tk[k+2])
                        except ValueError: pass
                    elif u == 'id': f['id'] = tk[k+2]
                    elif u == 'relative_position_id': f['rel'] = tk[k+2]
                k += 1
            if f['id']: SHARED[f['id']] = f
            i = k
        i += 1

def scan(text):
    """Return {tree_id: (maxx, maxy)} for each focus_tree in text, absolute positions with relative_position_id."""
    tk = tokens(text); res = {}; i = 0
    while i + 2 < len(tk):
        if tk[i] == 'focus_tree' and tk[i+1] == '=' and tk[i+2] == '{':
            j = i + 3; d = 1; tid = None; foc = {}; refs = []
            while j < len(tk) and d:
                t = tk[j]
                if t == '{': d += 1
                elif t == '}': d -= 1
                elif d == 1 and t == 'id' and tk[j+1] == '=' and tid is None: tid = tk[j+2]
                elif d == 1 and t == 'shared_focus' and tk[j+1] == '=' and tk[j+2] != '{': refs.append(tk[j+2])
                elif d == 1 and t == 'focus' and tk[j+1] == '=' and tk[j+2] == '{':
                    k = j + 3; dd = 1; f = {'x': 0.0, 'y': 0.0, 'rel': None, 'id': None}
                    while dd:
                        u = tk[k]
                        if u == '{': dd += 1
                        elif u == '}': dd -= 1
                        elif dd == 1 and tk[k+1] == '=' :
                            if u in ('x', 'y'):
                                try: f[u] = float(tk[k+2])
                                except ValueError: pass
                            elif u == 'id': f['id'] = tk[k+2]
                            elif u == 'relative_position_id': f['rel'] = tk[k+2]
                        k += 1
                    if f['id']: foc[f['id']] = f
                    j = k - 1
                j += 1
            memo = {}
            def ab(i_):
                chain = []; c = i_
                while c in foc and c not in memo and len(chain) < 5000:
                    chain.append(c); c = foc[c]['rel']
                bx, by = memo.get(c, (0.0, 0.0)) if c not in foc or c in memo else (0.0, 0.0)
                for n_ in reversed(chain):
                    bx += foc[n_]['x']; by += foc[n_]['y']; memo[n_] = (bx, by)
                return memo[i_]
            pts = [ab(k) for k in foc]
            named = dict(zip(foc, pts))
            def root(i_, n=0):
                while SHARED.get(i_, {}).get('rel') in SHARED and n < 60: i_ = SHARED[i_]['rel']; n += 1
                return i_
            def sab(i_, n=0):
                f = SHARED[i_]; x, y = f['x'], f['y']
                if f['rel'] in SHARED and n < 60:
                    px, py = sab(f['rel'], n + 1); x += px; y += py
                return x, y
            live = {r for r in refs if r != 'mdr_demo_root'}
            # our branches of the generic tree (mdr_generico.txt) sit under Millennium Dawn's own focuses, left of the demography branch: they do not push it
            pts += [sab(k) for k in SHARED if k != 'mdr_demo_root' and root(k) in live and not k.startswith(('mdr_demo', 'mdr_gen_'))]
            named.update({k: sab(k) for k in SHARED if k != 'mdr_demo_root' and root(k) in live and not k.startswith('mdr_demo')})
            if tid and pts: POINTS[tid] = named; res[tid] = (max(p[0] for p in pts), max(p[1] for p in pts))
            i = j
        i += 1
    return res

def main():
    trees = {}
    for f in sorted(FOC.glob('*.txt')):
        # the copies of bajar_conjuntas.py are measured by nobody, as before they were copied: they only matter to a few countries
        if f.name != 'mdr_demography.txt' and f.name not in MOVE: scan_shared(f.read_text(encoding='utf-8', errors='replace'))
    for f in sorted(FOC.glob('*.txt')):
        if f.name == 'mdr_demography.txt': continue
        t = f.read_text(encoding='utf-8', errors='replace')
        if 'shared_focus = mdr_demo_root' in t: trees.update(scan(t))
    lines = []; right = below = 0
    for tid in sorted(trees):
        mx, my = trees[tid]
        if mx + 4 <= LIMIT: x, y = int(mx) + 4, 0; right += 1
        else: x, y = 2, int(my) + 3; below += 1
        lines.append(f"\t\toffset = {{ x = {x} y = {y} trigger = {{ has_focus_tree = {tid} }} }}")
    p = FOC / 'mdr_demography.txt'; s = p.read_text(encoding='utf-8')
    s2 = re.sub(r'(?s)(\t\t# BEGIN offsets\n).*?(\t\t# END offsets)', lambda m: m.group(1) + "\n".join(lines) + "\n" + m.group(2), s)
    # drop offset lines written elsewhere for the same trees (generators used to add them outside the block)
    head, blk, tail = re.split(r'(?s)(\t\t# BEGIN offsets\n.*?\t\t# END offsets)', s2)
    tail = re.sub(r'\t\toffset = \{ x = -?\d+ y = -?\d+ trigger = \{ has_focus_tree = (\w+) \} \}\n', lambda m: '' if m.group(1) in trees else m.group(0), tail)
    s2 = head + blk + tail
    if s2 != s: p.write_text(s2, encoding='utf-8', newline='\n')
    print(f"{len(trees)} trees: {right} branch on the right, {below} below; max offset x {max(int(l.split('x = ')[1].split()[0]) for l in lines)}")

if __name__ == '__main__':
    main()
