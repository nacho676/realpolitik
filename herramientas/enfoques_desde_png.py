"""Cuts the focus icon sheets (herramientas/enfoques_png/<country>_1..4.png, 5 x 5 on magenta) into the
100 x 88 goal icons of the eight national trees and our branches of the generic one (generico_1..6.png) and writes interface/mdr_focus_icons.gfx (sprite + shine).

    python herramientas/enfoques_desde_png.py [--vista CARPETA] [--hojas CARPETA]

The order of each table in notas_iconos_enfoques.md is the order of the sheets (row by row).
FIX and SKIP say where a sheet does not follow it. --vista writes a true size control image per country,
--hojas a copy of every sheet with its numbers and ids, to check it against the list.
After replacing a sheet, run this again; then the generators (guia/herramientas.md) if an icon is new.
"""
import re
import struct
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "herramientas/enfoques_png"
OUT = ROOT / "gfx/interface/goals/mdr"
GFX = ROOT / "interface/mdr_focus_icons.gfx"

# (country, sheet) -> {position on the sheet (1-25): number it really is in that sheet's block (1-25)}
FIX = {}
# numbers of the table (1-100) whose drawing is missing or wrong: they keep the Millennium Dawn icon
SKIP = {}
# extra.png: drawings redone one by one, row by row; they replace that number of the country's sheets
EXTRA = [("argentina", 38), ("argentina", 73), ("argentina", 80), ("argentina", 82), ("argentina", 94),
         ("taiwan", 26), ("sudafrica", 42), ("vietnam", 39), ("filipinas", 95), ("mongolia", 24),
         ("mongolia", 25), ("sudafrica", 84), ("taiwan", 4), ("taiwan", 9), ("taiwan", 33),
         ("filipinas", 84), ("filipinas", 59)]


def tables():
    """{country: [(id, name, idea)]} in the order of the notes."""
    res, cur = {}, None
    for line in (ROOT / "herramientas/notas_iconos_enfoques.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            m = re.match(r"## .*\(`mdr_(\w+)\.txt`\)", line)
            cur = m.group(1) if m else None
        elif cur and re.match(r"\|\s*\d+\s*\|", line):
            c = [x.strip() for x in line.strip("|").split("|")]
            res.setdefault(cur, []).append((c[1].strip("`"), c[2], c[5]))
            assert int(c[0]) == len(res[cur]), (cur, c[0])
    return res


def cut(path, count=25):
    """The icons of a sheet (5 per row), row by row, as RGBA images with the magenta removed."""
    a = np.array(Image.open(path).convert("RGB")).astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    spill = np.minimum(r, b) - g
    bg = (spill > 130) & (r > 180) & (b > 180)
    lab, n = ndi.label(~bg, structure=np.ones((3, 3)))
    size = np.bincount(lab.ravel(), minlength=n + 1)
    main = [i for i in range(1, n + 1) if size[i] > 3000]
    assert len(main) == count, f"{path.name}: {len(main)} icons instead of {count} (two touching, or one in pieces)"
    # loose pieces (sparks, a detached flag) go to the nearest icon; specks are dropped
    dist, near = ndi.distance_transform_edt(~np.isin(lab, main), return_indices=True)
    owner = np.where(np.isin(lab, main), lab, 0)
    for i in range(1, n + 1):
        if i in main or size[i] < 12:
            continue
        m = lab == i
        k = np.argmin(dist[m])
        if dist[m][k] < 30:
            y, x = near[0][m][k], near[1][m][k]
            owner[m] = lab[y, x]

    # soft edge: in the 3 px next to the background, the magenta share becomes transparency and leaves the colour
    edge = ndi.binary_dilation(bg, iterations=3) & ~bg
    share = np.where(edge, np.clip(spill / 250.0, 0, 1), 0.0)
    alpha = np.where(bg, 0.0, np.clip((1 - share) * 1.15, 0, 1))
    rgb = a.astype(float)
    for c, key in ((0, 250.0), (1, 2.0), (2, 252.0)):
        rgb[..., c] = (rgb[..., c] - share * key) / np.maximum(1 - share, 0.2)
    rgb = np.clip(rgb, 0, 255)
    extra = np.where(edge, np.clip(np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1] - 20, 0, None), 0)
    rgb[..., 0] -= extra
    rgb[..., 2] -= extra
    # the soft shadow ChatGPT paints over the magenta is dark purple and wider than 3 px: it becomes a grey, thinner shadow
    near_bg = ndi.binary_dilation(bg, iterations=9) & ~bg
    low, high = np.minimum(r, b), np.maximum(r, b)
    purple = near_bg & (spill > 18) & (np.abs(r - b) < 70) & (g < low * 0.72) & (high < 215)
    drop = np.where(purple, np.clip(np.minimum(rgb[..., 0], rgb[..., 2]) - rgb[..., 1] - 6, 0, None), 0)
    rgb[..., 0] -= drop
    rgb[..., 2] -= drop
    alpha = np.where(purple, alpha * np.clip(1 - drop / 170.0, 0.15, 1), alpha)

    boxes = ndi.find_objects(owner)
    items = [(i, boxes[i - 1]) for i in main]
    items.sort(key=lambda t: t[1][0].start + t[1][0].stop)
    res = []
    for row in range(0, count, 5):
        for i, sl in sorted(items[row:row + 5], key=lambda t: t[1][1].start + t[1][1].stop):
            al = np.where(owner[sl] == i, alpha[sl], 0)
            res.append(Image.fromarray(np.dstack([rgb[sl], al * 255]).round().astype(np.uint8), "RGBA"))
    return res


def icon(c):
    c = c.crop(c.getchannel("A").point(lambda v: 255 if v > 24 else 0).getbbox())
    sc = min(96 / c.width, 86 / c.height)
    c = c.convert("RGBa").resize((max(1, round(c.width * sc)), max(1, round(c.height * sc))), Image.LANCZOS).convert("RGBA")
    al = c.getchannel("A")
    c = c.filter(ImageFilter.UnsharpMask(radius=0.7, percent=55, threshold=2))
    c.putalpha(al)
    o = Image.new("RGBA", (100, 88))
    o.alpha_composite(c, ((100 - c.width) // 2, (88 - c.height) // 2))
    return o


def dds(img, path):
    w, h = img.size
    hd = b"DDS " + struct.pack("<7I", 124, 0x100F, h, w, w * 4, 0, 0) + b"\0" * 44
    hd += struct.pack("<2I4s5I", 32, 0x41, b"\0\0\0\0", 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack("<5I", 0x1000, 0, 0, 0, 0)
    data = hd + np.array(img)[..., [2, 1, 0, 3]].tobytes()
    if not path.exists() or path.read_bytes() != data:
        path.write_bytes(data)


def sprites(name):
    tex = f"gfx/interface/goals/mdr/{name}.dds"
    anim = "".join(f"""		animation = {{
			animationmaskfile = "{tex}"
			animationtexturefile = "gfx/interface/goals/shine_overlay.dds"
			animationrotation = {rot}
			animationlooping = no
			animationtime = 0.75
			animationdelay = 0
			animationblendmode = "add"
			animationtype = "scrolling"
			animationrotationoffset = {{ x = 0.0 y = 0.0 }}
			animationtexturescale = {{ x = 1.0 y = 1.0 }}
		}}
""" for rot in ("-90.0", "90.0"))
    return (f'\tspriteType = {{\n\t\tname = "{name}"\n\t\ttexturefile = "{tex}"\n\t}}\n'
            f'\tspriteType = {{\n\t\tname = "{name}_shine"\n\t\ttexturefile = "{tex}"\n'
            f'\t\teffectfile = "gfx/FX/buttonstate.lua"\n{anim}\t\tlegacy_lazy_load = no\n\t}}\n')


def vista(folder, country, done, rows):
    """Icons at true size over a dark background like the focus screen; empty cell = keeps the old one."""
    im = Image.new("RGB", (10 * 108 + 8, -(-len(rows) // 10) * 104 + 8), (38, 41, 44))
    d = ImageDraw.Draw(im)
    for n in range(len(rows)):
        x, y = 8 + n % 10 * 108, 8 + n // 10 * 104
        if n + 1 in done:
            im.paste(done[n + 1], (x, y), done[n + 1])
        d.text((x, y + 90), str(n + 1), fill=(200, 200, 200))
    im.save(folder / f"vista_{country}.png")


def main():
    arg = lambda k: Path(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else None
    vdir, hdir = arg("--vista"), arg("--hojas")
    OUT.mkdir(parents=True, exist_ok=True)
    out = ["# generated by herramientas/enfoques_desde_png.py", "spriteTypes = {"]
    total = 0
    extra = dict(zip(EXTRA, cut(SRC / "extra.png", len(EXTRA)))) if (SRC / "extra.png").exists() else {}
    for country, rows in tables().items():
        assert len(rows) == 100 or country == "generico", (country, len(rows))
        tree = (ROOT / f"common/national_focus/mdr_{country}.txt").read_text(encoding="utf-8-sig")
        ids = set(re.findall(r"^\s*id = (\S+)", tree, re.M))
        for fid, _, _ in rows:
            if fid not in ids:
                print("WARNING: not in its tree any more:", fid)
        done = {}
        for s in range(-(-len(rows) // 25)):
            path = SRC / f"{country}_{s + 1}.png"
            if not path.exists():
                print("WARNING: sheet missing:", path.name)
                continue
            count = min(25, len(rows) - s * 25)      # the last sheet of the generic tree is not full
            cells = cut(path, count)
            fix = FIX.get((country, s + 1), {})
            places = [fix.get(p + 1, p + 1) for p in range(count)]
            used = [places[p] for p in range(count) if s * 25 + places[p] not in SKIP.get(country, ())]
            assert len(used) == len(set(used)), (country, s + 1, "FIX puts two drawings on one number")
            for p, c in enumerate(cells):
                n = s * 25 + places[p]
                if n not in SKIP.get(country, ()):
                    done[n] = icon(c)
            if hdir:
                sheet = Image.open(path).convert("RGB")
                d = ImageDraw.Draw(sheet)
                for p in range(count):
                    x, y = p % 5 * 250 + 6, p // 5 * 250 + 4
                    t = f"{s * 25 + p + 1} {rows[s * 25 + p][1]}"
                    d.rectangle([x, y, x + 240, y + 15], fill=(0, 0, 0))
                    d.text((x + 3, y + 2), t.encode("latin-1", "replace").decode("latin-1")[:40], fill=(255, 255, 255))
                sheet.save(hdir / f"{country}_{s + 1}.png")
        done.update({n: icon(c) for (k, n), c in extra.items() if k == country})
        for n, img in sorted(done.items()):
            name = "mdr_goal_" + rows[n - 1][0][len("mdr_"):]
            dds(img, OUT / f"{name}.dds")
            out.append(sprites(name).rstrip("\n"))
        for n in range(1, len(rows) + 1):
            f = OUT / f"mdr_goal_{rows[n - 1][0][len('mdr_'):]}.dds"
            if n not in done and f.exists():
                f.unlink()  # skipped now: the generator goes back to the Millennium Dawn icon
        print(f"{country}: {len(done)} icons")
        total += len(done)
        if vdir:
            vista(vdir, country, done, rows)
    out.append("}")
    GFX.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print("total", total)


if __name__ == "__main__":
    main()
