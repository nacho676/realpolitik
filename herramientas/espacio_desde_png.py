# Cuts the 3 ChatGPT sheets (herramientas/space_png/A,B,C.png) into the 76 space-tech icons (64x64 DDS).
# Order = columns of the tab by y: A = col 0 + col 3, B = col 6 + col 9, C = col 12 + col 15. Run from the mod folder.
import re, struct, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
src = open('herramientas/make_space_tech_icons.py', encoding='utf-8').read()
NAMES = eval(re.search(r"NAMES = (\[.*?\])", src).group(1))
tech = open('common/technologies/mdr_space.txt', encoding='utf-8').read()
pos = {m.group(1)[7:]: (int(m.group(2)), int(m.group(3))) for m in re.finditer(r'\n\t(mdr_sp_\w+) = \{.*?position = \{ x = (\d+) y = (\d+)', tech, re.S)}
def col_names(cols):
    out = []
    for c in cols: out += sorted([n for n in NAMES if pos[n][0] == c], key=lambda n: pos[n][1])
    return out
SHEETS = {'A': ((0, 3), 26, 6), 'B': ((6, 9), 25, 6), 'C': ((12, 15), 25, 6)}
def dds(img, path):
    px = np.array(img)[..., [2, 1, 0, 3]].tobytes()
    hd = b'DDS ' + struct.pack('<7I', 124, 0x100F, 64, 64, 256, 0, 0) + b'\0' * 44
    hd += struct.pack('<2I4s5I', 32, 0x41, b'\0\0\0\0', 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack('<5I', 0x1000, 0, 0, 0, 0)
    open(path, 'wb').write(hd + px)
ROWS = {'A': (7, 6, 7, 6), 'B': (7, 7, 6, 5), 'C': (6, 6, 7, 6)}
def split(dens, parts, lo, hi):
    """parts-1 cut positions at the emptiest places near the equal split."""
    cuts = []
    w = (hi - lo) / parts
    for k in range(1, parts):
        c = int(lo + k * w); r = int(w * 0.28)
        seg = dens[c - r:c + r]; cuts.append(c - r + int(np.argmin(seg)))
    return [lo] + cuts + [hi]
for key, (cols, n, dil) in SHEETS.items():
    names = col_names(cols); assert len(names) == n
    a = np.array(Image.open(f'herramientas/space_png/{key}.png').convert('RGBA'))
    a[..., 3] = np.where(a[..., 3] < 90, 0, a[..., 3])
    al = (a[..., 3] > 0).astype(float)
    H, W = al.shape
    ys = split(ndi.uniform_filter1d(al.sum(1), 15), len(ROWS[key]), 0, H)
    k = 0
    for r, cnt in enumerate(ROWS[key]):
        band = al[ys[r]:ys[r + 1]]
        xs = split(ndi.uniform_filter1d(band.sum(0), 15), cnt, 0, W)
        for i in range(cnt):
            name = names[k]; k += 1
            y0, y1, x0, x1 = ys[r], ys[r + 1], xs[i], xs[i + 1]
            sub = a[y0:y1, x0:x1].copy()
            # keep only the largest-ish connected mass (drops neighbours' fringes), merged with near pieces
            lab, cc = ndi.label(ndi.binary_dilation(sub[..., 3] > 0, iterations=10))
            if cc > 1:
                sz = ndi.sum(sub[..., 3] > 0, lab, range(1, cc + 1)); keep = 1 + int(np.argmax(sz))
                sub[..., 3] = np.where(lab == keep, sub[..., 3], 0)
            c = Image.fromarray(sub); bb = c.getbbox(); c = c.crop(bb); kk = max(c.size)
            q = Image.new('RGBA', (kk, kk)); q.alpha_composite(c, ((kk - c.width) // 2, (kk - c.height) // 2))
            q = q.resize((60, 60), Image.LANCZOS)
            rgb = q.convert('RGB').filter(ImageFilter.UnsharpMask(radius=0.8, percent=70, threshold=2))
            q = Image.merge('RGBA', (*rgb.split(), q.getchannel('A')))
            o = Image.new('RGBA', (64, 64)); o.alpha_composite(q, (2, 2))
            dds(o, f'gfx/interface/mdr/space/tech_{name}.dds')
            o.resize((192, 192), Image.NEAREST).save(f'herramientas/space_png/prev_{name}.png')
    print(key, 'ok', k)
