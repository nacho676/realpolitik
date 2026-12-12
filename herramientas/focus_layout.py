"""Repack the branches of a generated focus tree into a more compact grid (positions only).

Branches (ids grouped by their leading capitals) are moved as rectangles, shelf-packed left to right
in their original reading order, wrapping at width W. Only top-level x/y of focus blocks change.
Also rewrites the demography offset of the tree (right of its last column).
"""
import re, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent

def _blocks(text):
    """Yield (start, end) spans of top-level `focus = { ... }` blocks (1 tab indent)."""
    for m in re.finditer(r'^\tfocus = \{\n', text, re.M):
        i = m.end(); d = 1
        while d:
            c = text[i]
            d += (c == '{') - (c == '}')
            i += 1
        yield m.start(), i

def repack(text, tree_id, width, gap=2):
    spans = list(_blocks(text)); items = []
    for s, e in spans:
        b = text[s:e]
        fid = re.search(r'^\t\tid = (\S+)', b, re.M).group(1)
        x = int(re.search(r'^\t\tx = (-?\d+)', b, re.M).group(1))
        y = int(re.search(r'^\t\ty = (-?\d+)', b, re.M).group(1)) if False else int(re.search(r'^\t\ty = (-?\d+)', b, re.M).group(1))
        assert 'relative_position_id' not in b, fid
        m = re.match(r'mdr_\w+?_([A-Z]+)\d', fid); items.append([s, e, fid, x, y, m.group(1) if m else '?'])
    names = {it[5] for it in items}
    for it in items:
        if len(it[5]) > 1 and it[5][0] in names: it[5] = it[5][0]
    bb = {}
    for s, e, fid, x, y, g in items:
        b = bb.setdefault(g, [x, y, x + 1, y + 1])
        b[0] = min(b[0], x); b[1] = min(b[1], y); b[2] = max(b[2], x + 1); b[3] = max(b[3], y + 1)
    order = sorted(bb, key=lambda g: (bb[g][1] // 6, bb[g][0]))
    cx = cy = rowh = 0; shift = {}; maxx = 0
    for g in order:
        w = bb[g][2] - bb[g][0]; h = bb[g][3] - bb[g][1]
        if cx and cx + w > width: cx = 0; cy += rowh + gap; rowh = 0
        shift[g] = (cx - bb[g][0], cy - bb[g][1]); cx += w + gap; rowh = max(rowh, h); maxx = max(maxx, cx - gap)
    out = []; last = 0
    for s, e, fid, x, y, g in items:
        b = text[s:e]; dx, dy = shift[g]
        b = re.sub(r'^(\t\tx = )-?\d+', lambda m: f'{m.group(1)}{x + dx}', b, count=1, flags=re.M)
        b = re.sub(r'^(\t\ty = )-?\d+', lambda m: f'{m.group(1)}{y + dy}', b, count=1, flags=re.M)
        out.append(text[last:s]); out.append(b); last = e
    out.append(text[last:])
    _set_offset(tree_id, maxx + 2)
    return ''.join(out)

def _set_offset(tree_id, x):
    p = ROOT / 'common/national_focus/mdr_demography.txt'
    t = p.read_text(encoding='utf-8')
    t2 = re.sub(r'(offset = \{ x = )\d+( y = 0 trigger = \{ has_focus_tree = %s \})' % re.escape(tree_id), rf'\g<1>{x}\2', t)
    if t2 != t: p.write_text(t2, encoding='utf-8', newline='\n')
