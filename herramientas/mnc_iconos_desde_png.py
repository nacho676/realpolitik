"""Cuts ChatGPT sheets (4 per row, 16 per sheet, order of make_mnc.COMPANIES) into 64x64 decision icons
(DDS BGRA) in gfx/interface/mdr/mnc/ and writes interface/mdr_mnc_icons.gfx. Then rerun make_mnc.py: it uses
GFX_decision_mdr_mnc_<id> for every company that has art.
usage: python herramientas/mnc_iconos_desde_png.py hoja1.png [hoja2.png ...]   (SIZE below if the game wants another)"""
import sys, struct
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_mnc import COMPANIES

ROOT = Path(__file__).resolve().parent.parent
SIZE = 64
ids = [c[0] for c in COMPANIES]


def dds(img, path):
    w, h = img.size
    px = np.array(img)[..., [2, 1, 0, 3]].tobytes()
    hd = b'DDS ' + struct.pack('<7I', 124, 0x100F, h, w, w * 4, 0, 0) + b'\0' * 44
    hd += struct.pack('<2I4s5I', 32, 0x41, b'\0\0\0\0', 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack('<5I', 0x1000, 0, 0, 0, 0)
    path.write_bytes(hd + px)


(ROOT / "gfx/interface/mdr/mnc").mkdir(parents=True, exist_ok=True)
k = 0
for src in sys.argv[1:]:
    names = ids[k:k + 16]
    a = np.array(Image.open(src).convert('RGBA'))
    a[..., 3] = np.where(a[..., 3] < 90, 0, a[..., 3])
    lab, n = ndi.label(ndi.binary_dilation(a[..., 3] > 0, iterations=8))
    assert n == len(names), f"{src}: found {n} tiles, expected {len(names)}"
    boxes = [(s[0].start, s[0].stop, s[1].start, s[1].stop) for s in ndi.find_objects(lab)]
    boxes.sort(key=lambda b: (b[0] + b[1]) / 2)
    ordered = []
    for r in range(0, len(boxes), 4):
        ordered += sorted(boxes[r:r + 4], key=lambda b: b[2])
    for name, (y0, y1, x0, x1) in zip(names, ordered):
        c = Image.fromarray(a[y0:y1, x0:x1])
        c = c.crop(c.getbbox())
        sc = min((SIZE - 4) / c.width, (SIZE - 4) / c.height)
        c = c.resize((max(1, round(c.width * sc)), max(1, round(c.height * sc))), Image.LANCZOS)
        c = c.filter(ImageFilter.UnsharpMask(radius=0.8, percent=60, threshold=2))
        o = Image.new('RGBA', (SIZE, SIZE))
        o.alpha_composite(c, ((SIZE - c.width) // 2, (SIZE - c.height) // 2))
        dds(o, ROOT / f"gfx/interface/mdr/mnc/mdr_mnc_{name}.dds")
    k += 16
lines = ['spriteTypes = {']
for cid in ids:
    if (ROOT / f"gfx/interface/mdr/mnc/mdr_mnc_{cid}.dds").exists():
        lines.append(f'\tspriteType = {{ name = "GFX_decision_mdr_mnc_{cid}" textureFile = "gfx/interface/mdr/mnc/mdr_mnc_{cid}.dds" }}')
lines.append('}')
(ROOT / "interface/mdr_mnc_icons.gfx").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("ok", k)
