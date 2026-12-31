# Millennium Dawn's top bar widened so it reaches the edge on ultrawide and 4K screens (the right-hand panels are anchored
# to the right edge). The button strip is Millennium Dawn's, untouched. Run from the mod folder:
#     python herramientas/make_topbar.py
import struct

import numpy as np
from PIL import Image

SRC = "../Millennium-Dawn-2.0.3/gfx/interface/topbar/background_extended_missiles_officer_coprs.dds"
OUT = "gfx/interface/topbar/mdr_topbar_background.dds"
# The last CAP px hold the end cap; the gap before it is filled with mirrored copies of the plain BLOCK just before it.
CAP, BLOCK, WIDTH = 24, 400, 5760


def save_dds(img, path):  # uncompressed 32-bit BGRA
    w, h = img.size
    head = struct.pack("<4sIIIIIII44x", b"DDS ", 124, 0x100F, h, w, w * 4, 0, 1)
    head += struct.pack("<II4sIIIII", 32, 0x41, b"", 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000)
    head += struct.pack("<IIIII", 0x1000, 0, 0, 0, 0)
    with open(path, "wb") as f:
        f.write(head + img.tobytes("raw", "BGRA"))


def main():
    src = np.array(Image.open(SRC).convert("RGBA"))
    w = src.shape[1]
    plain = src[:, w - CAP - BLOCK:w - CAP]
    parts, left, flipped = [src[:, :w - CAP]], WIDTH - w, False
    while left > 0:
        piece = (plain[:, ::-1] if flipped else plain)[:, :min(BLOCK, left)]
        parts.append(piece)
        left -= piece.shape[1]
        flipped = not flipped
    parts.append(src[:, w - CAP:])
    save_dds(Image.fromarray(np.concatenate(parts, axis=1), "RGBA"), OUT)
    print(OUT, WIDTH, "x", src.shape[0])


if __name__ == "__main__":
    main()
