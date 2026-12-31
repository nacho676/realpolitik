"""Draws the 24x24 map mode button icons of our map modes: sanctions, war exhaustion, debt, radiation, guarantees, subjects, air bases and air defence.

Same format as the other own map mode icons (make_hdi_icons.py): 24x24 uncompressed ARGB8888 DDS, normal and selected (light blue glow).
Run: python herramientas/make_mapmode_icons.py [--vista FILE.png]
"""
import struct
import sys
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "gfx" / "interface" / "mapmode"
S = 8  # supersampling
K = (30, 30, 30, 255)
W = (235, 235, 235, 255)


def box(*a):
    return tuple(int(x * S) for x in a)


def sanctions(d):       # a coin behind a prohibition sign
    d.ellipse(box(5, 5, 19, 19), fill=(226, 178, 58, 255), outline=K, width=S // 3)
    d.line(box(12, 8, 12, 16), fill=K, width=S)
    d.arc(box(9.5, 8.5, 14.5, 12.3), 90, 330, fill=K, width=S)
    d.arc(box(9.5, 11.7, 14.5, 15.5), 270, 150, fill=K, width=S)
    d.ellipse(box(2, 2, 22, 22), outline=(200, 40, 30, 255), width=int(S * 2.4))
    d.line(box(5.2, 5.2, 18.8, 18.8), fill=(200, 40, 30, 255), width=int(S * 2.2))


def wex(d):             # a white flag at half mast over a helmet
    d.line(box(7, 2, 7, 16), fill=K, width=int(S * 1.4))
    d.polygon([p for x, y in ((7.6, 4), (20, 6), (15.5, 8.5), (20, 11), (7.6, 12)) for p in ((int(x * S), int(y * S)),)], fill=W, outline=K)
    d.pieslice(box(3, 13, 17, 27), 180, 360, fill=(96, 122, 66, 255), outline=K, width=S // 3)
    d.rectangle(box(1.5, 19.6, 18.5, 21.6), fill=(74, 96, 50, 255), outline=K, width=S // 3)


def debt(d):            # a bank with a falling line
    d.polygon([box(2, 9), box(12, 2.5), box(22, 9)], fill=W, outline=K)
    for x in (4.5, 10.5, 16.5):
        d.rectangle(box(x, 10, x + 3, 18), fill=W, outline=K, width=S // 3)
    d.rectangle(box(2, 18.5, 22, 21.5), fill=W, outline=K, width=S // 3)
    pts = [box(3, 7), box(9, 12), box(13, 10.5), box(20, 18.5)]
    d.line(pts, fill=K, width=int(S * 3.2), joint="curve")
    d.line(pts, fill=(214, 45, 32, 255), width=int(S * 2), joint="curve")
    d.polygon([box(22.3, 21), box(16.6, 19.4), box(21, 14.8)], fill=(214, 45, 32, 255), outline=K)


def radiation(d):       # the trefoil
    d.ellipse(box(2, 2, 22, 22), fill=(243, 205, 38, 255), outline=K, width=int(S * .8))
    for a in (30, 150, 270):
        d.pieslice(box(4.2, 4.2, 19.8, 19.8), a - 30, a + 30, fill=K)
    d.ellipse(box(8.9, 8.9, 15.1, 15.1), fill=(243, 205, 38, 255))
    d.ellipse(box(10.4, 10.4, 13.6, 13.6), fill=K)


def guarantees(d):      # a shield with a tick
    d.polygon([box(12, 1.5), box(21, 5), box(20, 14), box(12, 22.5), box(4, 14), box(3, 5)], fill=(64, 120, 200, 255), outline=K, width=S // 2)
    d.line([box(7.5, 11), box(11, 15), box(17, 7.5)], fill=W, width=int(S * 2.4), joint="curve")


def subjects(d):        # one flag above two smaller ones, joined
    d.line([box(12, 11), box(12, 14), box(5.5, 14), box(5.5, 17)], fill=W, width=S)
    d.line([box(12, 14), box(18.5, 14), box(18.5, 17)], fill=W, width=S)
    d.rectangle(box(6, 2.5, 18, 11), fill=(226, 178, 58, 255), outline=K, width=S // 2)
    for x in (2, 15):
        d.rectangle(box(x, 16.5, x + 7, 21.5), fill=(150, 160, 165, 255), outline=K, width=S // 2)


def air_bases(d):       # an aircraft over a runway
    d.polygon([box(1.5, 22.5), box(8, 13), box(16, 13), box(22.5, 22.5)], fill=(105, 112, 116, 255), outline=K)
    d.line(box(12, 14.5, 12, 22), fill=W, width=S)
    d.polygon([box(*p) for p in ((12, .5), (13.6, 4), (13.6, 6), (22, 11), (22, 12.8), (13.6, 10.6), (13.2, 14.4), (15.8, 16.4), (15.8, 17.6), (12, 16.6), (8.2, 17.6), (8.2, 16.4), (10.8, 14.4), (10.4, 10.6), (2, 12.8), (2, 11), (10.4, 6), (10.4, 4))], fill=W, outline=K)


def anti_air(d):        # two missiles on a launcher
    for x in (6.5, 13.5):
        d.polygon([box(x, 14.5), box(x, 4.5), box(x + 2, 1), box(x + 4, 4.5), box(x + 4, 14.5)], fill=W, outline=K)
        d.rectangle(box(x, 9, x + 4, 11), fill=(200, 45, 35, 255))
    d.polygon([box(3, 15), box(21, 15), box(19, 19), box(5, 19)], fill=(96, 122, 66, 255), outline=K)
    for x in (4.5, 10, 15.5):
        d.ellipse(box(x, 18.3, x + 4, 22.3), fill=(60, 60, 60, 255), outline=K)


def draw(art, selected):
    im = Image.new("RGBA", (24 * S, 24 * S), (0, 0, 0, 0))
    art(ImageDraw.Draw(im))
    if selected:        # a little smaller, inside the glow
        glow = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(glow)
        for r in range(12 * S, 0, -2):
            d.ellipse((12 * S - r, 12 * S - r, 12 * S + r, 12 * S + r), fill=(120, 200, 245, int(235 * (1 - r / (12 * S)) ** .45)))
        small = im.resize((20 * S, 20 * S), Image.LANCZOS)
        glow.alpha_composite(small, (2 * S, 2 * S))
        im = glow
    return im.resize((24, 24), Image.LANCZOS)


def write_dds(im, path):
    raw = im.tobytes()
    px = b"".join(struct.pack("BBBB", raw[i + 2], raw[i + 1], raw[i], raw[i + 3]) for i in range(0, len(raw), 4))
    hdr = b"DDS " + struct.pack("<7I", 124, 0x100F, 24, 24, 24 * 4, 0, 0) + b"\0" * 44
    hdr += struct.pack("<8I", 32, 0x41, 0, 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000)
    hdr += struct.pack("<5I", 0x1000, 0, 0, 0, 0)
    assert len(hdr) == 128
    path.write_bytes(hdr + px)


sheet = Image.new("RGBA", (24 * 16, 24), (52, 58, 60, 255))
for n, art in enumerate((sanctions, wex, debt, radiation, guarantees, subjects, air_bases, anti_air)):
    for j, sel in enumerate((False, True)):
        im = draw(art, sel)
        write_dds(im, OUT / f"mdr_{art.__name__}_map_mode_{'selected' if sel else 'deselected'}.dds")
        sheet.alpha_composite(im, (24 * (2 * n + j), 0))
if "--vista" in sys.argv:
    sheet.resize((24 * 16 * 5, 120), Image.NEAREST).save(sys.argv[sys.argv.index("--vista") + 1])
print("16 icons")
