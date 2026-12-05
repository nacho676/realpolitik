"""Rehace 4 de las 6 alertas (munición, comida, uranio, tierras raras) con el arte nuevo, en gris con el '!' rojo de MD.
Uso (desde la carpeta del mod): python herramientas/alertas_desde_png.py"""
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

SRC = {
    'ammo': 'herramientas/ammo_png/ammo_4.png',
    'food': 'herramientas/uranio_referencia/candidatos/granos_2.png',
    'uranium': 'herramientas/uranio_referencia/candidatos/uranio_1.png',
    'rare_earths': 'herramientas/uranio_referencia/candidatos/tierras_raras_1.png',
}
D = 'gfx/interface/alerts/mdr/alert_%s.dds'
BOX = (7, 6, 32, 36)  # x0, y0, x1, y1 donde va el icono (el '!' queda a la derecha)

def save_dds(path, img):
    data = bytearray(open(path, 'rb').read())
    w = int.from_bytes(data[16:20], 'little')
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = img.getpixel((x, y))
            i = 128 + (y * w + x) * 4
            data[i:i + 4] = bytes((b, g, r, a))
    open(path, 'wb').write(data)

base = np.array(Image.open(D % 'ammo').convert('RGBA'))
x0, y0, x1, y1 = BOX
for y in range(y0, y1):  # borra el icono con el degradado del fondo (columna 6, libre de dibujo)
    base[y, x0:x1] = base[y, 6]
for name, src in SRC.items():
    ic = Image.open(src).convert('RGBA')
    bb = ic.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
    ic = ic.crop(bb)
    w, h = x1 - x0, y1 - y0
    s = min(w / ic.width, h / ic.height)
    ic = ic.resize((max(1, round(ic.width * s)), max(1, round(ic.height * s))), Image.LANCZOS)
    rgb = ImageEnhance.Color(ic.convert('RGB')).enhance(0.18)          # casi gris como las de MD
    rgb = ImageEnhance.Brightness(rgb).enhance(1.12).filter(ImageFilter.UnsharpMask(0.6, 70, 2))
    ic = Image.merge('RGBA', (*rgb.split(), ic.getchannel('A')))
    out = Image.fromarray(base.copy(), 'RGBA')
    out.alpha_composite(ic, (x0 + (w - ic.width) // 2, y0 + (h - ic.height) // 2))
    save_dds(D % name, out)
print('listo')
