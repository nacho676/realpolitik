"""Draws a generated focus tree to a PNG (positions, prerequisite and exclusion lines) to check it without the game.
Run: python herramientas/vista_arbol.py common/national_focus/mdr_argentina.txt spanish out.png [branch letter]
"""
import re
import sys
from PIL import Image, ImageDraw, ImageFont

src, lang, out = sys.argv[1:4]
only = sys.argv[4] if len(sys.argv) > 4 else None
t = open(src, encoding="utf-8").read()
name = re.sub(r".*/(mdr_\w+)\.txt$", r"\1", src.replace("\\", "/"))
loc = dict(re.findall(r'^ (\S+?):\d* "(.*)"$', open(f"localisation/{lang}/{name}_focus_l_{lang}.yml", encoding="utf-8-sig").read(), re.M))
foc = {}
if "\nshared_focus = {" in t:      # branches of the generic tree (mdr_generico.txt): same blocks, one tab less, measured from their root
    t = re.sub(r"(?m)^", "\t", t).replace("\tshared_focus = {", "\tfocus = {")
for b in re.findall(r"^\tfocus = \{\n(.*?)^\t\}", t, re.S | re.M):
    g = lambda k: re.search(rf"^\t\t{k} = (\S+)", b, re.M).group(1)
    rel = re.search(r"^\t\trelative_position_id = (\S+)", b, re.M)
    rx, ry = (foc[rel[1]]["x"], foc[rel[1]]["y"]) if rel else (0, 0)
    foc[g("id")] = dict(x=int(g("x")) + rx, y=int(g("y")) + ry, pre=[re.findall(r"focus = (\S+)", p) for p in re.findall(r"^\t\tprerequisite = \{(.*?)\}", b, re.M)],
                        mx=re.findall(r"focus = (\S+)", (re.search(r"^\t\tmutually_exclusive = \{(.*?)\}", b, re.M) or [0, ""])[1]))
if only:
    foc = {k: v for k, v in foc.items() if re.search(rf"_{only}\d", k)}
x0, y0 = min(f["x"] for f in foc.values()), min(f["y"] for f in foc.values())
CX, CY = 62, 92
W, H = (max(f["x"] for f in foc.values()) - x0 + 3) * CX, (max(f["y"] for f in foc.values()) - y0 + 1) * CY + 30
im = Image.new("RGB", (W, H), (32, 34, 36))
d = ImageDraw.Draw(im)
font = ImageFont.truetype("arial.ttf", 12)
P = {k: ((f["x"] - x0) * CX + 70, (f["y"] - y0) * CY + 34) for k, f in foc.items()}
hit = 0
for k, f in foc.items():
    x, y = P[k]
    for g in f["pre"]:
        for p in g:
            if p not in P:
                continue
            a, b = P[p]
            col = (222, 176, 72) if len(g) > 1 else ((120, 190, 235) if len(f["pre"]) > 1 else (165, 168, 170))
            m = y - CY // 2 + 4
            d.line([(a, b), (a, m), (x, m), (x, y)], fill=col, width=2)
            hit += sum(1 for q, (u, v) in P.items() if abs(u - a) < 50 and b < v < y)
    for q in f["mx"]:
        if q in P and q > k and P[q][1] == y:
            d.line([(x, y + 3), (P[q][0], y + 3)], fill=(215, 60, 50), width=3)
for k, (x, y) in P.items():
    d.rectangle([x - 55, y - 20, x + 55, y + 20], fill=(58, 66, 60), outline=(150, 150, 130))
    words, line, lines = loc.get(k, k).split(), "", []
    for w in words:
        if d.textlength(line + " " + w, font=font) > 106:
            lines.append(line)
            line = w
        else:
            line = (line + " " + w).strip()
    lines.append(line)
    for i, s in enumerate(lines[:3]):
        d.text((x - 53, y - 19 + 13 * i), s, font=font, fill=(236, 232, 215))
im.save(out)
print(len(foc), "focuses;", W, "x", H, "; vertical lines over a focus:", hit)
