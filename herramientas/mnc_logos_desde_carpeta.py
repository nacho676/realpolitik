"""Converts real company logos (PNG/JPG/WebP you download yourself) into the tab/decision icons.
Put files named <id>.png (ids = first column of make_mnc.COMPANIES, e.g. exxonmobil.png) in herramientas/mnc_logos/.
Each logo is fitted into a 64x64 tile on a dark rounded plate so any logo stays readable.
usage: python herramientas/mnc_logos_desde_carpeta.py   then   python herramientas/make_mnc.py && python herramientas/make_mnc_tab.py
Real logos are trademarks: fine for a private/local mod, think twice before publishing them."""
import sys, struct
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_mnc import COMPANIES

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "herramientas/mnc_logos"
SIZE = 64


def dds(img, path):
    w, h = img.size
    px = np.array(img)[..., [2, 1, 0, 3]].tobytes()
    hd = b'DDS ' + struct.pack('<7I', 124, 0x100F, h, w, w * 4, 0, 0) + b'\0' * 44
    hd += struct.pack('<2I4s5I', 32, 0x41, b'\0\0\0\0', 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack('<5I', 0x1000, 0, 0, 0, 0)
    path.write_bytes(hd + px)


SRC.mkdir(exist_ok=True)
(ROOT / "gfx/interface/mdr/mnc").mkdir(parents=True, exist_ok=True)
done = []
for cid, *_ in COMPANIES:
    f = next((x for e in ("png", "jpg", "jpeg", "webp") for x in [SRC / f"{cid}.{e}"] if x.exists()), None)
    if not f:
        continue
    im = Image.open(f).convert("RGBA")
    bb = im.getbbox()
    im = im.crop(bb)
    sc = min((SIZE - 14) / im.width, (SIZE - 14) / im.height)
    im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.LANCZOS)
    plate = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    d = ImageDraw.Draw(plate)
    d.rounded_rectangle((1, 1, SIZE - 2, SIZE - 2), 8, fill=(238, 238, 232, 255), outline=(60, 60, 60, 255), width=2)
    plate.alpha_composite(im, ((SIZE - im.width) // 2, (SIZE - im.height) // 2))
    dds(plate, ROOT / f"gfx/interface/mdr/mnc/mdr_mnc_{cid}.dds")
    done.append(cid)
lines = ['spriteTypes = {']
for cid, *_ in COMPANIES:
    if (ROOT / f"gfx/interface/mdr/mnc/mdr_mnc_{cid}.dds").exists():
        lines.append(f'\tspriteType = {{ name = "GFX_decision_mdr_mnc_{cid}" textureFile = "gfx/interface/mdr/mnc/mdr_mnc_{cid}.dds" }}')
lines.append('}')
(ROOT / "interface/mdr_mnc_icons.gfx").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(len(done), "logos converted;", len(COMPANIES) - len(done), "companies without art")
