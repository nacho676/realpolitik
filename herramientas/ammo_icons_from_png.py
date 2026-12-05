# Ammunition research icons (mdr_ammo_tech_1..12) from PNG scenes (e.g. made with ChatGPT), with the Roman numeral added here.
# The numeral is drawn by make_ammo_icons.numeral(), the same one the hand-drawn icons use, so ChatGPT must NOT draw it.
#   cut a sheet into files:  python herramientas/ammo_icons_from_png.py cut <sheet.png> <first_number> [cols rows]   (default 3 1; row by row)
#   cut-rows <sheet.png> <first_number> <icons per row, e.g. 5,5,2>: rows with different counts
#   cut-auto <sheet.png> <first_number>: icons not on a grid (each separate blob is one icon, row by row)
#   add --set uranium|rare|rareside for the 5 uranium mining icons (default: ammo, 12 icons)
#   build the DDS files:                 python herramientas/ammo_icons_from_png.py build [out_dir] [preview.png] [--plain]
# Scenes live in herramientas/ammo_png/ammo_<n>.png (transparent background). A missing number keeps the DDS it already has.
import os
import sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import make_ammo_icons as M

SETS = {'ammo': ('herramientas/ammo_png', 'mdr_ammo_tech_', 12), 'uranium': ('herramientas/uranium_png', 'mdr_uranium_tech_', 5),
        'rare': ('herramientas/rare_png', 'mdr_rare_main_', 12),
        'fert': ('herramientas/fert_png', 'mdr_fertilizers_', 10),
    'adapt': ('herramientas/adapt_png', 'mdr_adapt_tech_', 7),
    'clean': ('herramientas/clean_png', 'mdr_clean_tech_', 10),
    'bld': ('herramientas/bld_png', 'mdr_bld_', 14),
    'rareside': ('herramientas/rareside_png', 'mdr_rare_side_', 12)}
NAME = sys.argv[sys.argv.index('--set') + 1] if '--set' in sys.argv else 'ammo'
SRC, PREFIX, COUNT = SETS[NAME]
OUT = 'gfx/interface/technologies/mdr/'


def md_backdrop(seed):
    """Dark olive plate with a soft light and grain, so the icon sits like the photo icons of Millennium Dawn."""
    y, x = np.mgrid[0:64, 0:64] / 63.0
    base = np.array([46, 50, 40])[None, None, :] * (1 - ((x - .5) ** 2 + (y - .5) ** 2))[..., None]
    base = base + np.array([30, 28, 16])[None, None, :] * np.exp(-(((x - .3) ** 2 + (y - .25) ** 2) / 0.12))[..., None]
    base = base + np.random.default_rng(seed).normal(0, 5, (64, 64, 1))
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert('RGBA')

def md_look(scene, seed):
    """scene: 60x60 RGBA. Returns a 64x64 icon: duller colour, darker, grain, drop shadow on a dark plate."""
    c = scene.resize((58, 58), Image.LANCZOS)
    rgb = ImageEnhance.Color(c.convert('RGB')).enhance(SAT)
    rgb = ImageEnhance.Contrast(ImageEnhance.Brightness(rgb).enhance(BRI)).enhance(1.12)
    arr = np.array(rgb).astype(float) + np.random.default_rng(seed + 100).normal(0, 4, (58, 58, 1))
    c2 = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert('RGBA')
    c2.putalpha(c.getchannel('A'))
    a = Image.new('L', (64, 64), 0)
    a.paste(c.getchannel('A'), (4, 5))
    shadow = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
    shadow.putalpha(a.filter(ImageFilter.GaussianBlur(2)).point(lambda v: int(v * 0.7)))
    out = md_backdrop(seed)
    out.alpha_composite(shadow)
    out.alpha_composite(c2, (3, 3))
    return out

SAT, BRI = 0.62, 0.82
LOOK = '--plain' not in sys.argv   # --plain: the scene as drawn, transparent, no dark plate (for realistic MD-style scenes)

def trim_square(im):
    bb = im.getchannel('A').point(lambda a: 255 if a > 20 else 0).getbbox()
    c = im.crop(bb)
    s = max(c.size)
    q = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    q.paste(c, ((s - c.width) // 2, (s - c.height) // 2))
    return q

def split_points(alpha, n, axis):
    """Cut positions between n cells along axis (0 = columns, 1 = rows), at the emptiest line near each ideal cut."""
    prof = (alpha > 20).sum(axis=0 if axis == 0 else 1)
    size = len(prof)
    cuts = [0]
    for k in range(1, n):
        c = k * size // n
        r = size // n // 3
        lo, hi = c - r, c + r
        cuts.append(lo + int(prof[lo:hi].argmin()))
    return cuts + [size]

def cut(path, first, cols=3, rows=1):
    """Cut a sheet of cols x rows scenes (row by row) into ammo_<first>, ammo_<first+1>..."""
    os.makedirs(SRC, exist_ok=True)
    im = Image.open(path).convert('RGBA')
    a = np.array(im.getchannel('A'))
    xs = split_points(a, cols, 0)
    k = first
    # rows are cut per column strip, so a tall icon in one column does not shift the others
    cells = {}
    for c in range(cols):
        strip = a[:, xs[c]:xs[c + 1]]
        ys = split_points(strip, rows, 1)
        for r in range(rows):
            cells[(r, c)] = im.crop((xs[c], ys[r], xs[c + 1], ys[r + 1]))
    for r in range(rows):
        for c in range(cols):
            trim_square(cells[(r, c)]).save(f'{SRC}/ammo_{k}.png')
            k += 1
    print(f'cut -> ammo_{first}..ammo_{k - 1}')


def cut_rows(path, first, counts):
    """Cut a sheet laid out in rows with a different number of icons per row, e.g. counts = [5, 5, 2]."""
    os.makedirs(SRC, exist_ok=True)
    im = Image.open(path).convert('RGBA')
    a = np.array(im.getchannel('A'))
    ys = split_points(a, len(counts), 1)
    k = first
    for r, n in enumerate(counts):
        strip = a[ys[r]:ys[r + 1]]
        # every row uses the slots of the fullest row (a short last row fills the first slots)
        xs = split_points(strip, max(counts), 0)
        for c in range(n):
            cell = im.crop((xs[c], ys[r], xs[c + 1], ys[r + 1]))
            trim_square(cell).save(f'{SRC}/ammo_{k}.png')
            k += 1
    print(f'cut-rows -> ammo_{first}..ammo_{k - 1}')


def cut_auto(path, first):
    """Cut a sheet whose icons are not on a clean grid: every blob of opaque pixels is one icon, read row by row."""
    from scipy import ndimage as ndi
    os.makedirs(SRC, exist_ok=True)
    im = Image.open(path).convert('RGBA')
    a = np.array(im.getchannel('A')) > 20
    lab, n = ndi.label(ndi.binary_dilation(a, iterations=12))
    lab = np.where(a, lab, 0)
    areas = ndi.sum(a, lab, range(1, n + 1))
    big = [i for i in range(1, n + 1) if areas[i - 1] > 0.3 * np.median(areas)]
    # loose fragments (a drone, a drop) join the nearest big icon
    keep = np.isin(lab, big)
    idx = ndi.distance_transform_edt(~keep, return_distances=False, return_indices=True)
    lab = np.where(a, lab[idx[0], idx[1]], 0)
    objs = []
    for i in big:
        sl = ndi.find_objects((lab == i).astype(int))[0]
        ys, xs = sl
        objs.append(((ys.start + ys.stop) / 2, (xs.start + xs.stop) / 2, i, sl))
    rows = sorted(objs, key=lambda o: o[0])
    ordered, cur = [], [rows[0]]
    for o in rows[1:]:
        if o[0] - cur[-1][0] > im.height * 0.12:
            ordered += sorted(cur, key=lambda t: t[1]); cur = []
        cur.append(o)
    ordered += sorted(cur, key=lambda t: t[1])
    for k, (_, _, i, sl) in enumerate(ordered, first):
        cell = np.array(im)[sl].copy()
        cell[lab[sl] != i, 3] = 0
        trim_square(Image.fromarray(cell, 'RGBA')).save(f'{SRC}/ammo_{k}.png')
    print(f'cut-auto -> ammo_{first}..ammo_{first + len(ordered) - 1} ({len(ordered)} icons)')

def build(out=OUT, preview=None):
    os.makedirs(out, exist_ok=True)
    sheet = Image.new('RGBA', (COUNT * 70 + 6, 76), (52, 58, 52, 255))
    for i in range(COUNT):
        p = f'{SRC}/ammo_{i + 1}.png'
        if not os.path.exists(p):
            continue
        scene = trim_square(Image.open(p).convert('RGBA')).resize((60, 60), Image.LANCZOS)
        if LOOK:
            big = md_look(scene, i)
        else:
            big = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
            big.alpha_composite(scene, (2, 1))
        big = big.resize((M.W, M.W), Image.LANCZOS)
        big.alpha_composite(M.numeral(M.ROMAN[i]))
        icon = big.resize((M.N, M.N), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=0.8, percent=(40 if LOOK else 80), threshold=0))
        M.save_dds(icon, f'{out}{PREFIX}{i + 1}.dds')
        sheet.alpha_composite(icon, (6 + i * 70, 6))
        print('written', i + 1)
    if preview:
        sheet.save(preview)

if __name__ == '__main__':
    if sys.argv[1] == 'cut-rows':
        cut_rows(sys.argv[2], int(sys.argv[3]), [int(v) for v in sys.argv[4].split(',')])
    elif sys.argv[1] == 'cut-auto':
        cut_auto(sys.argv[2], int(sys.argv[3]))
    elif sys.argv[1] == 'cut':
        cut(sys.argv[2], int(sys.argv[3]), *(int(v) for v in sys.argv[4:6] if v.isdigit()))
    else:
        rest = [a for i, a in enumerate(sys.argv[2:], 2) if a not in ('--plain', '--set') and sys.argv[i - 1] != '--set']
        build(*rest[:2])
