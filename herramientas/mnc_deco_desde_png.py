"""Cuts the 3x3 decoration sheet (oil, minerals, food, industry, tech, pharma, handshake, income, nationalize)
into 64x64 DDS in gfx/interface/mdr/mnc/deco/ and writes the sprites GFX_mdr_mnc_deco_1..9 into interface/mdr_mnc_tab.gfx's sibling
interface/mdr_mnc_deco.gfx.   usage: python herramientas/mnc_deco_desde_png.py hoja.png"""
import sys, struct
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parent.parent
SIZE = 64


def dds(img, path):
    w, h = img.size
    px = np.array(img)[..., [2, 1, 0, 3]].tobytes()
    hd = b'DDS ' + struct.pack('<7I', 124, 0x100F, h, w, w * 4, 0, 0) + b'\0' * 44
    hd += struct.pack('<2I4s5I', 32, 0x41, b'\0\0\0\0', 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack('<5I', 0x1000, 0, 0, 0, 0)
    path.write_bytes(hd + px)


a = np.array(Image.open(sys.argv[1]).convert('RGBA'))
a[..., 3] = np.where(a[..., 3] < 90, 0, a[..., 3])
lab, n = ndi.label(ndi.binary_dilation(a[..., 3] > 0, iterations=10))
assert n == 9, f"found {n} tiles, expected 9"
boxes = [(s[0].start, s[0].stop, s[1].start, s[1].stop) for s in ndi.find_objects(lab)]
boxes.sort(key=lambda b: (b[0] + b[1]) / 2)
order = []
for r in range(0, 9, 3):
    order += sorted(boxes[r:r + 3], key=lambda b: b[2])
out = ROOT / "gfx/interface/mdr/mnc/deco"
out.mkdir(parents=True, exist_ok=True)
lines = ["spriteTypes = {"]
for i, (y0, y1, x0, x1) in enumerate(order, 1):
    c = Image.fromarray(a[y0:y1, x0:x1])
    c = c.crop(c.getbbox())
    sc = min((SIZE - 2) / c.width, (SIZE - 2) / c.height)
    c = c.resize((max(1, round(c.width * sc)), max(1, round(c.height * sc))), Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.8, 60, 2))
    o = Image.new('RGBA', (SIZE, SIZE))
    o.alpha_composite(c, ((SIZE - c.width) // 2, (SIZE - c.height) // 2))
    dds(o, out / f"deco_{i}.dds")
    lines.append(f'\tspriteType = {{ name = "GFX_mdr_mnc_deco_{i}" textureFile = "gfx/interface/mdr/mnc/deco/deco_{i}.dds" }}')
lines.append("}")
(ROOT / "interface/mdr_mnc_deco.gfx").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("ok 9")
