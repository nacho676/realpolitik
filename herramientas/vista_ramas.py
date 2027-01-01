"""Before and after picture of the eight national trees: one colour per branch, its name, the demography branch and the
continuous focus panel. Spanish titles, or English with --en.
Run: python herramientas/vista_ramas.py FOLDER_WITH_THE_OLD_TREES   (copies of common/national_focus/mdr_*.txt)
Writes herramientas/vista_arboles/<tree>_antes_despues.png
With four trees after --en: one single picture, herramientas/vista_arboles/four_trees_before_after.png
"""
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
TREES = dict(filipinas="Filipinas", taiwan="Taiwán", argentina="Argentina", mexico="México", pakistan="Pakistán", mongolia="Mongolia",
             sudafrica="Sudáfrica", vietnam="Vietnam")
CX, CY, BW, BH, MX, TOP = 42, 78, 78, 44, 70, 150
EN = "--en" in sys.argv
LANG = "english" if EN else "spanish"
say = lambda es, en: en if EN else es
TREES_EN = dict(filipinas="Philippines", taiwan="Taiwan", argentina="Argentina", mexico="Mexico", pakistan="Pakistan", mongolia="Mongolia",
                sudafrica="South Africa", vietnam="Vietnam")
PALETTE = [(40, 120, 160), (170, 120, 24), (150, 62, 62), (84, 130, 52), (136, 76, 160), (40, 128, 104), (176, 84, 126), (86, 86, 176), (146, 102, 44), (96, 112, 128)]
GREY = (78, 78, 78)
PRE, ALT, MUT = (165, 170, 175), (222, 176, 72), (225, 62, 50)
fn = lambda s, b=False: ImageFont.truetype("arialbd.ttf" if b else "arial.ttf", s)


def loc(name):
    return dict(re.findall(r'^ (\S+?):\d* "(.*)"', (ROOT / f"localisation/{LANG}/{name}_l_{LANG}.yml").read_text(encoding="utf-8-sig"), re.M))


def blocks(t, key):
    for m in re.finditer(rf"^(\t?){key} = \{{\n(.*?)^\1\}}", t, re.M | re.S):
        b, g = m[2], lambda k, b=m[2]: (re.search(rf"^\t+{k} = (\S+)", b, re.M) or [0, "0"])[1]
        yield g("id"), dict(x=int(g("x")), y=int(g("y")), rel=g("relative_position_id"), pre=[re.findall(r"focus = (\S+)", p) for p in re.findall(r"^\t+prerequisite = \{(.*?)\}", b, re.M | re.S)],
                            mx=re.findall(r"focus = (\S+)", " ".join(re.findall(r"^\t+mutually_exclusive = \{(.*?)\}", b, re.M | re.S))))


def read(folder, tree):
    t = (folder / f"mdr_{tree}.txt").read_text(encoding="utf-8-sig")
    F = dict(blocks(t, "focus"))
    for i, f in F.items():
        f["br"] = re.match(r"mdr_[a-z]+_([A-Z])", i)[1]
    d = (folder / "mdr_demography.txt").read_text(encoding="utf-8-sig")
    D = dict(blocks(d, "shared_focus"))
    ox, oy = map(int, re.search(rf"offset = \{{ x = (-?\d+) y = (-?\d+) trigger = \{{ has_focus_tree = mdr_{tree}_focus ", d).groups())
    assert len(D) > 10
    def at(i):
        f = D[i]
        a, b = at(f["rel"]) if f["rel"] in D else (ox, oy)
        return f["x"] + a, f["y"] + b
    pos = {i: at(i) for i in D}
    for i, (x, y) in pos.items():
        F[i] = dict(D[i], x=x, y=y, br="~")
    names = loc(f"mdr_{tree}_focus")
    cut = {}
    for n, target in re.findall(r"name = (\S+)\n\t\ttarget = (\S+)", t):
        cut.setdefault(target, names[n])
    title = {f["br"]: cut.get(i, names.get(i, i)) for i, f in F.items() if not f["pre"]}
    title["~"] = say("Demografía", "Demography")
    if tree == "filipinas":
        title["S"] = say("Seguridad interna", "Internal security")
    if tree == "mexico":
        title["I"] = say("Sociedad e identidad", "Society and identity")
    names.update({k: v for k, v in loc("mdr_phase2").items() if k in F})
    panel = tuple(int(v) for v in re.search(r"continuous_focus_position = \{ x = (-?\d+) y = (-?\d+)", t).groups())
    return F, title, names, panel


def picture(folder, tree, head):
    F, title, names, (px, py) = read(folder, tree)
    x0 = min(f["x"] for f in F.values())
    own = [f for f in F.values() if f["br"] != "~"]
    cols, rows = max(f["x"] for f in own) - min(f["x"] for f in own) + 1, max(f["y"] for f in own) + 1
    X, Y = lambda x: int((x - x0) * CX + MX), lambda y: int(y * CY + TOP)
    # game units: 96 x 130 px a cell, focus centre 130 px right of its grid point; the panel is 770 x 380
    pan = [X((px - 130) / 96), Y(py / 130) - BH // 2, X((px + 640) / 96), Y((py + 380) / 130) - BH // 2]
    W = max(X(max(f["x"] for f in F.values())) + MX, pan[2] + 30)
    H = max(Y(max(f["y"] for f in F.values())) + 60, pan[3] + 30)
    im = Image.new("RGB", (W, H), (24, 26, 29))
    d = ImageDraw.Draw(im)
    d.text((24, 14), f"{head}: {len(own)} " + say(f"enfoques, {cols} columnas x {rows} filas", f"focuses, {cols} columns x {rows} rows"), font=fn(34, True), fill=(240, 236, 220))
    order = list(dict.fromkeys(f["br"] for f in own))
    col = {b: PALETTE[i % len(PALETTE)] for i, b in enumerate(sorted(order))} | {"~": GREY}
    for b in col:
        q = [f for f in F.values() if f["br"] == b]
        r = [X(min(f["x"] for f in q)) - BW // 2 - 6, Y(min(f["y"] for f in q)) - BH // 2 - 10, X(max(f["x"] for f in q)) + BW // 2 + 6, Y(max(f["y"] for f in q)) + BH // 2 + 8]
        d.rectangle(r, fill=tuple(v // 5 + 18 for v in col[b]), outline=col[b], width=2)
        d.text((r[0] + 2, r[1] - 30), title[b], font=fn(23, True), fill=tuple(min(255, v + 85) for v in col[b]))
    d.rectangle(pan, outline=(200, 200, 120), width=3)
    d.text((pan[0] + 10, pan[1] + 8), say("Panel de enfoques continuos", "Continuous focus panel"), font=fn(17, True), fill=(200, 200, 120))
    for f in F.values():
        for g in f["pre"]:
            for p in g:
                if p in F:
                    u, v, x, y = X(F[p]["x"]), Y(F[p]["y"]), X(f["x"]), Y(f["y"])
                    m = y - BH // 2 - 8
                    d.line([(u, v), (u, m), (x, m), (x, y)], fill=ALT if len(g) > 1 else PRE, width=2)
        for q in f["mx"]:
            if q in F and F[q]["x"] > f["x"] and F[q]["y"] == f["y"]:
                d.line([(X(f["x"]), Y(f["y"])), (X(F[q]["x"]), Y(f["y"]))], fill=MUT, width=6)
    fo = fn(11)
    for i, f in F.items():
        x, y = X(f["x"]), Y(f["y"])
        d.rectangle([x - BW // 2, y - BH // 2, x + BW // 2, y + BH // 2], fill=col[f["br"]], outline=(205, 205, 195))
        ls = [""]
        for w in names.get(i, "Demografía").split():
            t = (ls[-1] + " " + w).strip()
            if ls[-1] and d.textlength(t, font=fo) > BW - 4:
                ls.append(w)
            else:
                ls[-1] = t
        ls = ls[:3]
        for k, s in enumerate(ls):
            d.text((x - d.textlength(s, font=fo) / 2, y - 6.5 * len(ls) + 13 * k), s, font=fo, fill=(250, 248, 238))
    return im


def make(a):
    old, tree = a
    p, q = picture(Path(old), tree, "Antes"), picture(ROOT / "common/national_focus", tree, "Después")
    im = Image.new("RGB", (p.width + q.width + 60, max(p.height, q.height) + 110), (12, 13, 15))
    d = ImageDraw.Draw(im)
    d.text((24, 12), f"Árbol de {TREES[tree]}", font=fn(46, True), fill=(250, 246, 230))
    x = 24
    for t, c in (("requisito", PRE), ("alcanza con uno", ALT), ("excluyentes", MUT)):
        d.line([x, 88, x + 40, 88], fill=c, width=5)
        d.text((x + 50, 76), t, font=fn(22), fill=(220, 220, 210))
        x += 90 + int(d.textlength(t, font=fn(22)))
    im.paste(p, (0, 110))
    im.paste(q, (p.width + 60, 110))
    out = ROOT / f"herramientas/vista_arboles/{tree}_antes_despues.png"
    im.quantize(128, dither=Image.Dither.NONE).save(out, optimize=True)
    return f"{out.name} {im.size} {out.stat().st_size // 1024} KB"


def half(a):
    folder, tree, head = a
    return picture(Path(folder), tree, head)


def four(old, trees):
    """Four trees in a 2 x 2 grid, all at the same scale."""
    gap, top = 90, 350
    with ProcessPoolExecutor(4) as ex:
        im = list(ex.map(half, [(f, t, h) for t in trees for f, h in ((old, "Before"), (str(ROOT / "common/national_focus"), "After"))]))
    pair = [im[i:i + 2] for i in range(0, 8, 2)]
    w = [max(sum(p.width for p in pair[i]) + gap for i in (c, c + 2)) for c in (0, 1)]
    h = [max(p.height for i in (r, r + 1) for p in pair[i]) + top for r in (0, 2)]
    out = Image.new("RGB", (sum(w) + 3 * gap, sum(h) + 3 * gap), (6, 7, 8))
    d = ImageDraw.Draw(out)
    for i, (tree, (p, q)) in enumerate(zip(trees, pair)):
        x, y = gap + (i % 2) * (w[0] + gap), gap + (i // 2) * (h[0] + gap)
        d.text((x, y), TREES_EN[tree], font=fn(140, True), fill=(250, 246, 230))
        d.text((x, y + 180), "Before", font=fn(120, True), fill=(235, 120, 105))
        d.text((x + p.width + gap, y + 180), "After", font=fn(120, True), fill=(125, 215, 140))
        out.paste(p, (x, y + top))
        out.paste(q, (x + p.width + gap, y + top))
    out = out.resize((9000, round(out.height * 9000 / out.width)), Image.LANCZOS)
    f = ROOT / "herramientas/vista_arboles/four_trees_before_after.png"
    out.quantize(200, dither=Image.Dither.NONE).save(f, optimize=True)
    print(f.name, out.size, f.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--en"]
    if len(args) == 5:
        assert EN, "the four-tree picture is only in English"
        four(args[0], args[1:])
    else:
        with ProcessPoolExecutor(4) as ex:
            print(*ex.map(make, [(args[0], t) for t in TREES]), sep="\n")
