"""Pone un PNG (ícono de uranio de ChatGPT) en la tira de recursos (cuadro 9) y en mdr_uranium_64.dds.
Uso: python herramientas/make_uranium_resource_icon.py <png> [uranio|granos|tierras_raras]
  uranio: cuadro 9 de la tira y mdr_uranium_64.dds; granos: cuadro 10; tierras_raras: cuadro 11 de la tira.
"""
import sys
from PIL import Image

src = Image.open(sys.argv[1]).convert("RGBA")
what = sys.argv[2] if len(sys.argv) > 2 else "uranio"

def fit(size, pad):
    inner = size - 2 * pad
    im = src.resize((inner, inner), Image.LANCZOS)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(im, (pad, pad))
    return out

def write_pixels(path, img, x0=0):
    # DDS sin compresion BGRA de 32 bits y sin mipmaps (128 bytes de cabecera)
    data = bytearray(open(path, "rb").read())
    w = int.from_bytes(data[16:20], "little")
    h = int.from_bytes(data[12:16], "little")
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = img.getpixel((x, y))
            i = 128 + (y * w + x0 + x) * 4
            data[i:i + 4] = bytes((b, g, r, a))
    open(path, "wb").write(data)

if what == "uranio":
    write_pixels("gfx/interface/resources_strip.dds", fit(27, 1), x0=8 * 27)
    write_pixels("gfx/interface/mdr/mdr_uranium_64.dds", fit(64, 2))
elif what == "granos":
    write_pixels("gfx/interface/resources_strip.dds", fit(27, 1), x0=9 * 27)
else:
    write_pixels("gfx/interface/resources_strip.dds", fit(27, 1), x0=10 * 27)
print("listo")
