"""A copy of Millennium Dawn's map narrowed to the width of ours, which construir_mapa.py builds on.

The game limits the size of the map, so the rows the poles need come from the width: MD's 5632 columns become 4864
(about one in seven goes) and no row changes. Bitmaps keep the same source column everywhere, so provinces, heights
and terrain stay in step; rivers keep whatever either column had, so they do not break; positions move with their
column and go back into their own province if that column went. MD's folder is only read."""
import os
import re
import shutil

import numpy as np
from PIL import Image
from scipy.ndimage import find_objects

from bajar_america import clean_rivers, repair

SRC_W = 5632
FULL = ['provinces', 'heightmap', 'terrain', 'cities']      # one pixel per map pixel
HALF = ['trees', 'world_normal']
COLORMAPS = ['colormap_rgb_cityemissivemask_a', 'colormap_water_0']
# (file, x field, z field, province field or None)
COORDS = [('unitstacks.txt', 2, 4), ('buildings.txt', 2, 4), ('weatherpositions.txt', 1, 3)]


def columns(src, dst):
    """For every destination column, the source column it takes."""
    return np.minimum(((np.arange(dst) + 0.5) * src / dst).astype(int), src - 1)


def key_of(rgb):
    a = rgb.astype(np.int64)
    return (a[..., 0] << 16) | (a[..., 1] << 8) | a[..., 2]


def save_like(src_im, a, path):
    im = Image.fromarray(a, 'RGB' if a.ndim == 3 else 'P')
    if src_im.mode == 'P':
        im.putpalette(src_im.getpalette())
    im.save(path)


def narrow(md, out, width):
    """Writes the narrowed MD into `out` (emptied first) and returns (out, report lines)."""
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(os.path.join(out, 'map', 'terrain'))
    for parts in (('history', 'states'), ('map', 'strategicregions'), ('common', 'terrain')):
        shutil.copytree(os.path.join(md, *parts), os.path.join(out, *parts))
    vp = os.path.join('localisation', 'english', 'victory_points_l_english.yml')
    os.makedirs(os.path.dirname(os.path.join(out, vp)))
    shutil.copy2(os.path.join(md, vp), os.path.join(out, vp))
    shutil.copy2(os.path.join(md, 'map', 'definition.csv'), os.path.join(out, 'map', 'definition.csv'))
    src = lambda n: os.path.join(md, 'map', n)
    dst = lambda n: os.path.join(out, 'map', n)
    cols, hcols = columns(SRC_W, width), columns(SRC_W // 2, width // 2)

    prov_im = Image.open(src('provinces.bmp'))
    prov = np.asarray(prov_im.convert('RGB'))
    src_key = key_of(prov)
    key = src_key[:, cols].copy()
    from construir_mapa import remove_x_crossings
    with open(src('definition.csv'), 'rb') as f, open(src('adjacencies.csv'), 'rb') as g:
        restored, drowned = repair(key, src_key, lambda r, c: (r, int(np.argmin(np.abs(cols - c)))), f.read(), g.read(),
                                   remove_x_crossings)
    rgb = np.stack([(key >> 16) & 255, (key >> 8) & 255, key & 255], -1).astype(np.uint8)
    Image.fromarray(rgb, 'RGB').save(dst('provinces.bmp'))
    for name in FULL[1:]:
        im = Image.open(src(name + '.bmp'))
        a = np.asarray(im)[:, cols].copy()
        if name == 'heightmap':
            a[drowned] = np.minimum(a[drowned], 89)
        if name == 'terrain':
            a[drowned] = 15
        save_like(im, a, dst(name + '.bmp'))
    for name in HALF:
        im = Image.open(src(name + '.bmp'))
        a = np.asarray(im.convert('RGB') if name == 'world_normal' else im)
        save_like(im, a[:, hcols], dst(name + '.bmp'))

    # rivers: indices below 254 are river pixels (the low ones are sources and joins); the smallest of the covered
    # columns wins, so a river never loses a step
    rv_im = Image.open(src('rivers.bmp'))
    rv = np.asarray(rv_im)
    narrow_rv = rv[:, cols].copy()
    narrow_rv[narrow_rv < 254] = 255             # land: the loop below puts each river pixel in one column only
    edges = (np.arange(width + 1) * SRC_W) // width
    for j in range(width):
        best = rv[:, edges[j]:edges[j + 1]].min(1)
        river = best < 254
        narrow_rv[river, j] = best[river]
    save_like(rv_im, clean_rivers(narrow_rv), dst('rivers.bmp'))

    for name in COLORMAPS:
        with open(os.path.join(md, 'map', 'terrain', name + '.dds'), 'rb') as f:
            b = f.read()
        h, w = int.from_bytes(b[12:16], 'little'), int.from_bytes(b[16:20], 'little')
        a = np.frombuffer(b, np.uint8, offset=128).reshape(h, w, 4)[:, columns(w, width // 2)]
        head = bytearray(b[:128])
        head[16:20] = (width // 2).to_bytes(4, 'little')
        if int.from_bytes(head[20:24], 'little') == w * 4:
            head[20:24] = (width // 2 * 4).to_bytes(4, 'little')
        with open(os.path.join(out, 'map', 'terrain', name + '.dds'), 'wb') as f:
            f.write(bytes(head) + np.ascontiguousarray(a).tobytes())

    # positions: x moves with its column; if that left it in another province, the nearest pixel of its own
    H = src_key.shape[0]
    u, inv = np.unique(key, return_inverse=True)
    index = inv.reshape(key.shape) + 1
    boxes = find_objects(index)
    number = {int(k): i for i, k in enumerate(u)}
    scale = width / SRC_W
    moved = 0

    def place(x, z):
        nonlocal moved
        c, r = int(x) % SRC_W, H - 1 - int(z)            # as the game reads them: decimals cut
        nx = x * scale
        if not 0 <= r < H:
            return nx, z
        want = int(src_key[r, c])
        nc = int(round(nx, 2)) % width
        if int(key[r, nc]) == want:
            return nx, z
        sl = boxes[number[want]]
        rr, cc = np.nonzero(key[sl] == want)
        rr, cc = rr + sl[0].start, cc + sl[1].start
        i = int(np.argmin((rr - r) ** 2 + (cc - nx) ** 2))
        moved += 1
        return float(cc[i]) + 0.5, float(H - 1 - rr[i]) + 0.5

    def number_like(text, value):
        dec = len(text.split('.')[1]) if '.' in text else 0
        return '%.*f' % (dec, value)

    def lines(name, change):
        with open(src(name), 'rb') as f:
            data = f.read()
        nl = b'\r\n' if b'\r\n' in data[:2000] else b'\n'
        with open(dst(name), 'wb') as f:
            f.write(nl.join(change(l) for l in data.split(nl)))

    for name, xf, zf in COORDS:
        def change(raw, xf=xf, zf=zf):
            p = raw.decode('utf-8').split(';')
            if len(p) > zf:
                x, z = place(float(p[xf]), float(p[zf]))
                p[xf], p[zf] = number_like(p[xf], x), number_like(p[zf], z)
            return ';'.join(p).encode('utf-8')
        lines(name, change)

    def crossing(raw):
        p = raw.decode('latin-1').split(';')
        if len(p) > 7 and p[0].lstrip('-').isdigit():
            for i in (4, 6):
                if p[i] not in ('-1', ''):
                    p[i] = number_like(p[i], float(p[i]) * scale)
        return ';'.join(p).encode('latin-1')
    lines('adjacencies.csv', crossing)

    with open(src('ambient_object.txt'), 'rb') as f:
        text = f.read().decode('latin-1')
    text = re.sub(r'(position=\{\s*)([-\d.]+)', lambda m: m.group(1) + number_like(m.group(2), float(m.group(2)) * scale),
                  text)
    with open(dst('ambient_object.txt'), 'wb') as f:
        f.write(text.encode('latin-1'))

    rep = ['MD angostado de %d a %d columnas: %d provincias chicas repuestas, %d posiciones devueltas a su provincia.'
           % (SRC_W, width, restored, moved)]
    return out, rep
