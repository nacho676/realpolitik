"""Draws our button for the Semiconductors research tab: python herramientas/make_sci_tab.py

The tab itself belongs to "MD: Semiconductor Industry Expanded" (see COMPATIBILIDAD.md). The button is our own art, on
Millennium Dawn's tab frame: using that mod's sprite would log a missing sprite for players who do not have it.
"""
import struct
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"
OUT = ROOT / "gfx" / "interface" / "mdr" / "mdr_sci_tab.dds"
S = 4  # supersampling


def chip(colour, dark):
    im = Image.new("RGBA", (34 * S, 34 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    box = lambda x0, y0, x1, y1, fill: d.rectangle((x0 * S, y0 * S, x1 * S - 1, y1 * S - 1), fill=fill)
    for p in (10, 16, 22):  # pins
        box(p, 1, p + 3, 33, dark)
        box(1, p, 33, p + 3, dark)
    box(6, 6, 29, 29, colour)
    box(10, 10, 25, 25, dark)
    box(13, 13, 22, 22, colour)
    return im.resize((28, 28), Image.LANCZOS)


tab = Image.open(MD / "gfx/interface/techtree/satellite.dds").convert("RGBA")
w = tab.width // 2
# Two frames side by side: selected (brighter) and not selected, which is drawn a few pixels higher.
for frame, (cy, colour, dark) in enumerate(((27, (150, 100, 175, 255), (92, 58, 112, 255)),
                                            (24, (112, 76, 132, 255), (68, 44, 84, 255)))):
    x0 = frame * w
    # Cover the satellite with a plain piece of the dotted background, below the screws.
    tile = tab.crop((x0 + 13, 26, x0 + 21, 34))
    top, bottom = (11, 46) if frame == 0 else (9, 39)
    area = Image.new("RGBA", (w - 46, bottom - top))
    for x in range(0, area.width, tile.width):
        for y in range(0, area.height, tile.height):
            area.paste(tile, (x, y))
    tab.paste(area, (x0 + 23, top))
    tab.alpha_composite(chip(colour, dark), (x0 + w // 2 - 14, cy - 14))

h, width = tab.height, tab.width
header = struct.pack("<4sIIIIIII44xIIIIIIIIIIIII", b"DDS ", 124, 0x100F, h, width, width * 4, 0, 0,
                     32, 0x41, 0, 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000, 0x1000, 0, 0, 0, 0)
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_bytes(header + tab.tobytes("raw", "BGRA"))
print(OUT)
