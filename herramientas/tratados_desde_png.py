"""Corta la hoja de iconos de tratados (4x4, herramientas/tratados_png/hoja.png) y escribe los DDS del panel de tratados.
Celdas 1-12 = tratados, 13 = grupo armas, 14 = grupo clima, 15 = pestana (se compone dentro del marco de MD).
Uso (desde la carpeta del mod): python herramientas/tratados_desde_png.py"""
import numpy as np
from PIL import Image
from scipy import ndimage

SHEET = 'herramientas/tratados_png/hoja.png'
OUT = 'gfx/interface/mdr/treaties/'
TAB = 'gfx/interface/mdr/mdr_treaties_tab_%s.dds'
ICON = 36  # lado en pixeles de cada icono de fila

def write_dds(path, img):
    img = img.convert('RGBA'); w, h = img.size
    hdr = bytearray(128)
    hdr[0:4] = b'DDS '
    for off, v in ((4, 124), (8, 0x100F), (12, h), (16, w), (20, w * 4), (28, 0), (76, 32), (80, 0x41), (88, 32),
                   (92, 0xFF0000), (96, 0xFF00), (100, 0xFF), (104, 0xFF000000), (108, 0x1000)):
        hdr[off:off + 4] = v.to_bytes(4, 'little')
    px = np.array(img)[:, :, [2, 1, 0, 3]]
    open(path, 'wb').write(bytes(hdr) + px.tobytes())

def cut(sheet, k):
    cw, ch = sheet.width // 4, sheet.height // 4
    r, c = divmod(k - 1, 4)
    cell = sheet.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch)).convert('RGB')
    a = np.array(cell).astype(int)
    border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    bg = np.median(border, axis=0)
    near = np.abs(a - bg).sum(axis=2) < 38
    lab, _ = ndimage.label(near)
    edge = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1])
    edge.discard(0)
    back = np.isin(lab, list(edge))
    back = ndimage.binary_dilation(back, iterations=1)  # come el halo del contorno
    alpha = ndimage.gaussian_filter((~back).astype(float), 0.8)
    alpha = np.clip((alpha - 0.2) * 1.6, 0, 1)
    out = np.dstack([a, alpha * 255]).astype('uint8')
    im = Image.fromarray(out, 'RGBA')
    return im.crop(im.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox())

def fit(im, w, h):
    s = min(w / im.width, h / im.height)
    return im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)

sheet = Image.open(SHEET)
names = {i: 'mdr_treaty_icon_%d' % i for i in range(1, 13)}
names[13] = 'mdr_treaty_group_arms'
names[14] = 'mdr_treaty_group_climate'
for k, n in names.items():
    ic = fit(cut(sheet, k), ICON - 2, ICON - 2)
    canvas = Image.new('RGBA', (ICON, ICON), (0, 0, 0, 0))
    canvas.alpha_composite(ic, ((ICON - ic.width) // 2, (ICON - ic.height) // 2))
    write_dds(OUT + n + '.dds', canvas)
    canvas.resize((ICON * 4, ICON * 4), Image.NEAREST).save('herramientas/tratados_png/vista_%s.png' % n)

# Pestana: se vacia el interior negro del marco de MD (queda el marco) y se pone el pergamino con sello
scroll = cut(sheet, 15)
for st in ('off', 'on'):
    base = Image.open(TAB % st).convert('RGBA')
    px = np.array(base)
    inner = (6, 5, 38, 25)
    fill = px[15, 7].copy() if st == 'on' else px[15, 5].copy()
    px[inner[1]:inner[3], inner[0]:inner[2]] = fill
    base = Image.fromarray(px, 'RGBA')
    ic = fit(scroll, inner[2] - inner[0] - 2, inner[3] - inner[1] - 1)
    base.alpha_composite(ic, (inner[0] + (inner[2] - inner[0] - ic.width) // 2, inner[1] + (inner[3] - inner[1] - ic.height) // 2))
    write_dds(TAB % st, base)
    base.resize((44 * 8, 30 * 8), Image.NEAREST).save('herramientas/tratados_png/vista_tab_%s.png' % st)
print('listo')
