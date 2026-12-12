"""Draws the 24x24 map mode button icons of the HDI map mode (red-yellow-green bars and a person).

Same format as the other own map mode icons (mdr_pollution_map_mode_*.dds): 24x24 uncompressed ARGB8888 DDS.
Run: python herramientas/make_hdi_icons.py
"""
import struct
from pathlib import Path
from PIL import Image, ImageDraw

MOD = Path(__file__).resolve().parent.parent
OUT = MOD / "gfx" / "interface" / "mapmode"
S = 8  # supersampling


def draw(selected):
    im = Image.new("RGBA", (24 * S, 24 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if selected:  # soft light-blue glow like the other selected icons
        for r in range(12, 0, -1):
            a = int(120 * (1 - r / 12))
            d.ellipse((12 * S - r * S, 12 * S - r * S, 12 * S + r * S, 12 * S + r * S), fill=(120, 200, 245, a))
    base = 22
    bars = [(2, 8, (200, 40, 30)), (7, 12, (240, 190, 40)), (12, 16, (150, 200, 50)), (17, 20, (40, 160, 70))]
    for i, (x0, h, c) in enumerate(bars):
        x = 2 + i * 5
        d.rectangle((x * S, (base - h) * S, (x + 3) * S - 1, base * S), fill=c + (255,), outline=(30, 30, 30, 255), width=S // 4)
    # person on top of the tallest bar
    d.ellipse((16 * S, 0, 20 * S, 4 * S), fill=(235, 235, 235, 255), outline=(30, 30, 30, 255), width=S // 4)
    d.polygon([(15 * S, 8 * S), (21 * S, 8 * S), (20 * S, 4.6 * S), (16 * S, 4.6 * S)], fill=(235, 235, 235, 255), outline=(30, 30, 30, 255))
    return im.resize((24, 24), Image.LANCZOS)


def write_dds(im, path):
    px = b"".join(struct.pack("BBBB", b, g, r, a) for r, g, b, a in im.get_flattened_data())
    hdr = b"DDS " + struct.pack("<7I", 124, 0x100F, 24, 24, 24 * 4, 0, 0) + b"\0" * 44
    hdr += struct.pack("<8I", 32, 0x41, 0, 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000)
    hdr += struct.pack("<5I", 0x1000, 0, 0, 0, 0)
    assert len(hdr) == 128
    path.write_bytes(hdr + px)


for sel in (False, True):
    write_dds(draw(sel), OUT / f"mdr_hdi_map_mode_{'selected' if sel else 'deselected'}.dds")
print("ok")
