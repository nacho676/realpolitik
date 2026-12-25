"""Crop free-licensed photos into 156x210 DXT1 leader portraits (MD format).

Usage: python herramientas/retratos_2020.py <spec.json>
spec: list of {"src": photo, "out": path under gfx/leaders, "face": [centre x, centre y, width] in source px,
"zoom": crop height in face sizes (default 2.5), "cy": face centre height (default 0.45)}
Only crop, resize, mild levels and the soft dark edge MD portraits have. Overwrites only jobs marked "redo".
"""
import json
import os
import sys

from PIL import Image, ImageChops, ImageDraw, ImageOps

W, H = 156, 210


def crop(img, face, zoom, cy):
    fx, fy, size = face
    ch = min(size * zoom, img.height, img.width * H / W)
    cw = ch * W / H
    left = min(max(fx - cw / 2, 0), img.width - cw)
    top = min(max(fy - ch * cy, 0), img.height - ch)
    return img.resize((W, H), Image.LANCZOS, box=(left, top, left + cw, top + ch)), ch


def finish(img):
    # retratos_degradado.png: brightness ceiling measured on 1113 MD portraits (dark oval corners, drawn in the pictures themselves).
    img = ImageOps.autocontrast(img, cutoff=0, preserve_tone=True)
    fade = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "retratos_degradado.png")).convert("L")
    img = ImageChops.multiply(img, Image.merge("RGB", (fade,) * 3))
    ImageDraw.Draw(img).rectangle((0, 0, W - 1, H - 1), outline=(10, 10, 10))
    return img


def main(spec_path):
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gfx", "leaders")
    for job in json.load(open(spec_path, encoding="utf-8")):
        out = os.path.join(root, job["out"])
        if os.path.exists(out) and not job.get("redo"):
            print("exists", job["out"])
            continue
        img = ImageOps.exif_transpose(Image.open(job["src"])).convert("RGB")
        face = job["face"]
        portrait, ch = crop(img, face, job.get("zoom", 2.5), job.get("cy", 0.45))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        finish(portrait).convert("RGBA").save(out, pixel_format="DXT1")
        print("ok", job["out"], "lowres %d" % ch if ch < H else "")


if __name__ == "__main__":
    main(sys.argv[1])
