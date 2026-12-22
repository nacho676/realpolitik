# Icons of the extraction buildings and their deposit markers, made only from existing art: the resource icon of the game
# (gfx/interface/resources_strip.dds), the mine entrance of the uranium mine (herramientas/bld_png/ammo_1.png, without its
# radiation badge and with the ore recolored) and Millennium Dawn's pumpjack for the oil well. Writes frames 58..65 of both
# building strips, widening them if needed (noOfFrames in interface/countrystateview.gfx must match).
# Run from the mod folder: python herramientas/make_extraction_icons.py [preview.png]
import os
import struct
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

BG = 'gfx/interface/buildings/building_icon_strip.dds'
NOBG = 'gfx/interface/buildings/building_icon_without_bg_strip.dds'
RES = 'gfx/interface/resources_strip.dds'
MINE = 'herramientas/bld_png/ammo_1.png'
PUMP = '../Millennium-Dawn-2.0.3/gfx/interface/buildings/historical_buildings/large/oilfield_target_icon.dds'
FRAMES = 65
BIG = 8  # working scale: the art is composed at 38 px x 8 and reduced once

# frame of the resources strip (common/resources: icon_frame) and the color of its ore in the cart
RESOURCE = {'oil': (1, None), 'aluminium': (2, (214, 220, 228)), 'tungsten': (4, (148, 156, 170)), 'iron': (5, (112, 156, 204))}


def resource(name):
    strip = Image.open(RES).convert('RGBA')
    w = strip.width // 11
    i = RESOURCE[name][0] - 1
    im = strip.crop((i * w, 0, (i + 1) * w, strip.height))
    return im.crop(im.getbbox())


def fit(im, box):
    k = box / max(im.size)
    return im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)


def halo(im, px):
    """Dark outline around a piece so it reads on top of the art."""
    pad = Image.new('RGBA', (im.width + px * 2, im.height + px * 2), (0, 0, 0, 0))
    pad.alpha_composite(im, (px, px))
    a = pad.getchannel('A').filter(ImageFilter.MaxFilter(px * 2 + 1))
    out = Image.new('RGBA', pad.size, (12, 12, 14, 0))
    out.putalpha(a)
    out.alpha_composite(pad)
    return out


def mine(ore):
    art = Image.open(MINE).convert('RGBA')
    a = np.array(art).astype(float)
    k = art.width / 256.0
    yy, xx = np.mgrid[0:art.height, 0:art.width]
    # radiation badge out: the whole upper right of the mountain is the mirrored upper left (the art is centered)
    top = (xx > art.width // 2) & (yy < 146 * k)
    a[top] = a[:, ::-1][top]
    # the yellow ore of the cart takes the color of the resource, keeping its shading
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    yellow = (r > 150) & (g > 110) & (b < 110) & (g > r * 0.68) & (yy > 146 * k) & (xx > 100 * k)
    lum = (r * 0.45 + g * 0.55) / 215.0
    for c in range(3):
        a[..., c][yellow] = np.clip(ore[c] * lum[yellow], 0, 255)
    return Image.fromarray(a.astype(np.uint8), 'RGBA').resize((38 * BIG, 38 * BIG), Image.LANCZOS)


def building(name):
    canvas = Image.new('RGBA', (38 * BIG, 38 * BIG), (0, 0, 0, 0))
    if name == 'oil':
        pump = Image.open(PUMP).convert('RGBA').crop((0, 0, 64, 64))
        pump = fit(pump.crop(pump.getbbox()), 34 * BIG)
        canvas.alpha_composite(halo(pump, BIG // 2), (0, 38 * BIG - pump.height - BIG * 2))
    else:
        canvas.alpha_composite(mine(RESOURCE[name][1]))
    icon = halo(fit(resource(name), 21 * BIG), BIG)
    canvas.alpha_composite(icon, (38 * BIG - icon.width, 0))
    return canvas


def deposit(name):
    canvas = Image.new('RGBA', (38 * BIG, 38 * BIG), (0, 0, 0, 0))
    icon = halo(fit(resource(name), 32 * BIG), BIG)
    canvas.alpha_composite(icon, ((canvas.width - icon.width) // 2, (canvas.height - icon.height) // 2))
    return canvas


ICONS = {58: lambda: building('iron'), 59: lambda: building('oil'), 60: lambda: building('aluminium'),
         61: lambda: building('tungsten'), 62: lambda: deposit('iron'), 63: lambda: deposit('oil'),
         64: lambda: deposit('aluminium'), 65: lambda: deposit('tungsten')}


def small(im):
    out = im.resize((38, 38), Image.LANCZOS)
    rgb = out.convert('RGB').filter(ImageFilter.UnsharpMask(radius=0.7, percent=70, threshold=2))
    return Image.merge('RGBA', (*rgb.split(), out.getchannel('A')))


def load(path):
    data = open(path, 'rb').read()
    h, w = struct.unpack('<II', data[12:20])
    assert data[:4] == b'DDS ' and len(data) == 128 + w * h * 4, path + ': not the expected uncompressed DDS'
    return data[:128], Image.frombytes('RGBA', (w, h), data[128:], 'raw', 'BGRA')


def save(path, header, im):
    head = bytearray(header)
    head[16:20] = struct.pack('<I', im.width)
    head[20:24] = struct.pack('<I', im.width * 4)
    open(path, 'wb').write(bytes(head) + im.tobytes('raw', 'BGRA'))


def main():
    assert os.path.exists(PUMP), 'Millennium Dawn is needed next to this mod for the pumpjack art'
    head_bg, strip_bg = load(BG)
    head_no, strip_no = load(NOBG)
    tile = strip_bg.crop((20 * 46, 0, 21 * 46, 46))  # empty dark frame of Millennium Dawn
    icons = {f: small(draw()) for f, draw in ICONS.items()}
    for path, head, strip, with_bg in ((BG, head_bg, strip_bg, True), (NOBG, head_no, strip_no, False)):
        wide = Image.new('RGBA', (max(strip.width, FRAMES * 46), 46), (0, 0, 0, 0))
        wide.paste(strip, (0, 0))
        for frame, icon in icons.items():
            cell = tile.copy() if with_bg else Image.new('RGBA', (46, 46), (0, 0, 0, 0))
            cell.alpha_composite(icon, (4, 4))
            wide.paste(cell, ((frame - 1) * 46, 0))
        save(path, head, wide)
    if len(sys.argv) > 1:
        # top: enlarged; bottom: the real size in the game
        sheet = Image.new('RGBA', (4 * 200, 2 * 200 + 4 * 46 // 2), (52, 54, 58, 255))
        _, final = load(BG)
        for i, frame in enumerate(ICONS):
            cell = final.crop(((frame - 1) * 46, 0, frame * 46, 46))
            sheet.alpha_composite(cell.resize((184, 184), Image.LANCZOS), (i % 4 * 200 + 8, i // 4 * 200 + 8))
            sheet.alpha_composite(cell, (i * 50 + 8, 408))
        sheet.save(sys.argv[1])
    print('listo')


if __name__ == '__main__':
    main()
