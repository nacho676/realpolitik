"""Pone los 13 iconos de edificios (herramientas/bld_png/ammo_1..14.png, de ChatGPT) en las dos tiras de edificios.
Uso: python herramientas/edificios_desde_png.py   (desde la carpeta del mod). Los marcos 1-based de cada edificio estan en FRAME."""
import numpy as np
from PIL import Image, ImageFilter

# orden de la hoja -> marco (1-based) de la tira; el dique (3) usa el marco 25 de MD y no se toca
FRAME = {1: 39, 2: 41, 4: 42, 5: 44, 6: 46, 7: 47, 8: 49, 9: 50, 10: 51, 11: 52, 12: 54, 13: 55, 14: 56}
BG = 'gfx/interface/buildings/building_icon_strip.dds'
NOBG = 'gfx/interface/buildings/building_icon_without_bg_strip.dds'
SIZE, OFF = 38, 4
tile_src = Image.open(BG).convert('RGBA')
tile = tile_src.crop((20 * 46, 0, 21 * 46, 46))  # marco vacio de MD (solo el fondo oscuro)

def put(path, img, idx):
    data = bytearray(open(path, 'rb').read())
    w = int.from_bytes(data[16:20], 'little')
    for y in range(46):
        for x in range(46):
            r, g, b, a = img.getpixel((x, y))
            i = 128 + (y * w + idx * 46 + x) * 4
            data[i:i + 4] = bytes((b, g, r, a))
    open(path, 'wb').write(data)

for n, frame in FRAME.items():
    ic = Image.open(f'herramientas/bld_png/ammo_{n}.png').convert('RGBA')
    ic = ic.resize((SIZE * 4, SIZE * 4), Image.LANCZOS).resize((SIZE, SIZE), Image.LANCZOS)
    rgb = ic.convert('RGB').filter(ImageFilter.UnsharpMask(radius=0.7, percent=60, threshold=2))
    ic = Image.merge('RGBA', (*rgb.split(), ic.getchannel('A')))
    nb = Image.new('RGBA', (46, 46), (0, 0, 0, 0)); nb.alpha_composite(ic, (OFF, OFF))
    wb = tile.copy(); wb.alpha_composite(ic, (OFF, OFF))
    put(BG, wb, frame - 1); put(NOBG, nb, frame - 1)
print('listo')
