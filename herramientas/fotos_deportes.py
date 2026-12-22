"""Turns the approved World Cup and Olympics photos into the event pictures and writes their credits.

Usage: python -I herramientas/fotos_deportes.py <folder with the downloaded news_*.jpg and event_*.jpg> [preview.png]
The list of photos (authors, licences, links) is herramientas/fotos_deportes_lista.md. After this, run make_sports.py.
"""
import re
import struct
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "gfx/event_pictures/mdr_sport"
SIZES = {"news": (397, 153), "event": (217, 163)}
# Where the crop sits vertically (0 top, 0.5 centre, 1 bottom) when the centre would cut the subject.
FOCUS = {"news_par2024": 0.0, "news_tur2006": 0.12, "news_mil2026": 0.05}
# Part of the original to keep (left, top, right, bottom as fractions): leaves a sponsor logo out.
CROP = {"event_cup": (0.0, 0.2, 1.0, 1.0)}
# Events that share another event's photo.
SHARED = {"news_slc2034": "news_slc2002"}


def dds(img, path):
    w, h = img.size
    px = np.array(img.convert("RGBA"))[..., [2, 1, 0, 3]].tobytes()
    head = b"DDS " + struct.pack("<7I", 124, 0x100F, h, w, w * 4, 0, 0) + b"\0" * 44
    head += struct.pack("<2I4s5I", 32, 0x41, b"\0\0\0\0", 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000)
    head += struct.pack("<5I", 0x1000, 0, 0, 0, 0)
    path.write_bytes(head + px)


def credits():
    rows = []
    text = (ROOT / "herramientas/fotos_deportes_lista.md").read_text(encoding="utf-8")
    for line in text.splitlines():
        m = re.match(r"\| (\w+)\.jpg \| (.*?) \| (.*?) \| (.*?) \| .*?\| \[ver\]\((.*?)\) \|", line)
        if m:
            rows.append(m.groups())
    return rows


def main():
    src = Path(sys.argv[1])
    OUT.mkdir(parents=True, exist_ok=True)
    done = []
    for name, _what, _who, _lic, _url in credits():
        kind = name.split("_")[0]
        img = ImageOps.exif_transpose(Image.open(src / f"{name}.jpg")).convert("RGB")
        if name in CROP:
            l, t, r, b = CROP[name]
            img = img.crop((int(img.width * l), int(img.height * t), int(img.width * r), int(img.height * b)))
        small = ImageOps.fit(img, SIZES[kind], Image.LANCZOS, centering=(0.5, FOCUS.get(name, 0.5)))
        dds(small, OUT / f"{name}.dds")
        done.append((name, small))
    for name, other in SHARED.items():
        (OUT / f"{name}.dds").write_bytes((OUT / f"{other}.dds").read_bytes())

    lines = ["Fotos de los Mundiales y Juegos Olímpicos / World Cup and Olympics photos.",
             "Todas recortadas y reducidas respecto del original / All cropped and resized from the original.",
             "CC BY 2.0: https://creativecommons.org/licenses/by/2.0/",
             "CC BY 4.0: https://creativecommons.org/licenses/by/4.0/",
             "CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/",
             "Dominio público (Public Domain Mark): https://creativecommons.org/publicdomain/mark/1.0/", ""]
    for name, what, who, lic, url in credits():
        lines.append(f"{name}.dds | {what} | {who} | {lic} | {url}")
    lines.append("news_slc2034.dds usa la misma foto que news_slc2002.dds / uses the same photo.")
    (OUT / "CREDITOS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    if len(sys.argv) > 2:
        cols = 4
        sheet = Image.new("RGB", (cols * 405, (len(done) + cols - 1) // cols * 178), "white")
        draw = ImageDraw.Draw(sheet)
        for i, (name, small) in enumerate(done):
            x, y = i % cols * 405, i // cols * 178
            sheet.paste(small, (x + 4, y + 2))
            draw.text((x + 4, y + 165), name, fill="black")
        sheet.save(sys.argv[2])
    print(len(done), "pictures,", len(SHARED), "shared")


if __name__ == "__main__":
    main()
