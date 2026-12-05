"""Splits the two ChatGPT logo sheets (6 columns, left to right, top to bottom) into herramientas/mnc_logos/<id>.png
for the companies that still have no logo, in make_mnc.COMPANIES order (first 24 on sheet 1, the rest on sheet 2).
usage: python herramientas/mnc_hojas_logos.py hoja1.png hoja2.png [--list]   then run mnc_logos_desde_carpeta.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_mnc import COMPANIES

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "herramientas/mnc_logos"
OUT.mkdir(exist_ok=True)
missing = [c[0] for c in COMPANIES if not (OUT / f"{c[0]}.png").exists()]
if "--list" in sys.argv:
    print(len(missing)); print(", ".join(missing)); sys.exit()
half = (len(missing) + 1) // 2
k = 0
for src, names in zip([a for a in sys.argv[1:] if not a.startswith("--")], (missing[:half], missing[half:])):
    img = Image.open(src).convert("RGB")
    a = np.array(img).astype(int)
    white = a.min(-1) > 232
    dark = ndi.binary_closing(a.max(-1) < 90, iterations=3)  # the plate outline
    lab, n = ndi.label(ndi.binary_fill_holes(dark))
    sizes = ndi.sum(np.ones_like(lab), lab, range(1, n + 1))
    big = [i + 1 for i, z in enumerate(sizes) if z > 0.4 * max(sizes)]
    boxes = []
    for i in big:
        sl = ndi.find_objects((lab == i).astype(int))[0]
        boxes.append((sl[0].start, sl[0].stop, sl[1].start, sl[1].stop))
    boxes.sort(key=lambda b: (b[0] + b[1]) / 2)
    order = []
    for r in range(0, len(boxes), 6):
        order += sorted(boxes[r:r + 6], key=lambda b: b[2])
    order = order[:len(names)]  # an unused last cell is ignored
    assert len(order) == len(names), f"{src}: found {len(boxes)} plates, expected {len(names)}"
    a = np.dstack([np.array(img), np.full(a.shape[:2], 255, np.uint8)])
    a[..., 3] = np.where(white, 0, 255)  # plate white -> transparent, logo stays
    for name, (y0, y1, x0, x1) in zip(names, order):
        m = 16  # skip the plate outline
        t = Image.fromarray(a[y0 + m:y1 - m, x0 + m:x1 - m].astype(np.uint8))
        t.save(OUT / f"{name}.png")
    k += len(names)
print("saved", k)
