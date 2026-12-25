"""Header and footer art of the six regional organisations, one scene each (org_base.py, art). Drawn here, no outside pictures.

scene(name, width, height, top) returns an RGBA image. The title plate hides the middle of the header, the emblem goes on its left and the buttons of the window
on its right, so the scenes keep their detail low and near the ends. To see them all: python herramientas/org_fondos.py salida.png
"""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

S = 4


def sky(w, h, stops):
    """Vertical gradient; stops = [(0..1, (r, g, b)), ...]."""
    t = np.linspace(0, 1, h)
    a = np.stack([np.interp(t, [p for p, _ in stops], [c[k] for _, c in stops]) for k in range(3)], 1)
    a = np.repeat(a[:, None, :], w, 1)
    return Image.fromarray(np.dstack([a, np.full((h, w), 255)]).astype(np.uint8), "RGBA")


def ridge(rng, w, base, amp, rough, step=6):
    """Outline of hills: sum of waves, as a list of points."""
    ph = rng.uniform(0, 6.28, 5)
    return [(x, base - amp * sum(math.sin(x / (w * rough) * (k + 1) * 1.7 + ph[k]) / (k + 1.3) for k in range(5))) for x in range(0, w + step, step)]


def fill(d, pts, w, h, c):
    d.polygon([(0, h)] + pts + [(w, h)], fill=c)


def glow(im, x, y, r, c, a):
    g = Image.new("RGBA", im.size, (*c, 0))
    ImageDraw.Draw(g).ellipse([x - r, y - r, x + r, y + r], fill=(*c, a))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * 0.45)))


def ua(w, h, top, rng):
    """Savanna at dusk: sun, hills and acacias."""
    im = sky(w, h, [(0, (52, 26, 30)), (0.45, (132, 58, 26)), (0.8, (206, 122, 40)), (1, (150, 84, 30))])
    for x in ((0.9,) if top else (0.5,)):
        glow(im, w * x, h * 0.62, h * 0.55, (255, 190, 80), 120)
    d = ImageDraw.Draw(im)
    for x in ((0.9,) if top else (0.5,)):
        d.ellipse([w * x - h * .24, h * .38, w * x + h * .24, h * .86], fill=(250, 200, 104, 255))
    fill(d, ridge(rng, w, h * .74, h * .05, .16), w, h, (104, 52, 26, 255))
    fill(d, ridge(rng, w, h * .86, h * .03, .1), w, h, (46, 26, 18, 255))

    def acacia(x, s):
        c, y = (24, 15, 12, 255), h * .9
        d.line([(x, y), (x + s * .04, y - s * .55)], fill=c, width=int(s * .07))
        for dx, dy in ((-.38, -.8), (-.12, -.86), (.2, -.86), (.42, -.78)):
            d.line([(x + s * .03, y - s * .45), (x + s * dx, y + s * dy)], fill=c, width=max(2, int(s * .035)))
        for dx, dy, rx in ((-.36, -.82, .3), (.02, -.93, .36), (.38, -.8, .28)):
            d.ellipse([x + s * (dx - rx), y + s * (dy - .075), x + s * (dx + rx), y + s * (dy + .07)], fill=c)
    for x, s in ((.02, .7), (.185, .62), (.83, .74), (.975, .6)) if top else ((.07, .8), (.21, .55), (.36, .66), (.66, .72), (.81, .5), (.93, .82)):
        acacia(w * x, h * s)
    return im


def ccg(w, h, top, rng):
    """Gulf: skyline of towers behind the dunes, at night."""
    im = sky(w, h, [(0, (22, 20, 40)), (0.5, (84, 52, 44)), (0.85, (190, 126, 62)), (1, (170, 110, 54))])
    d = ImageDraw.Draw(im)
    c = (52, 34, 36, 255)

    def tower(x, tw, th, kind):
        b, t = h * .84, h * .84 - h * th
        if kind == 0:       # needle in steps
            for k in range(5):
                q = tw * (1 - k * .19)
                d.rectangle([x - q / 2, b - (b - t) * (k + 1) / 5.6, x + q / 2, b], fill=c)
            d.line([(x, t - h * .06), (x, b)], fill=c, width=5)
        elif kind == 1:     # with an opening at the top
            d.polygon([(x - tw / 2, b), (x - tw * .42, t), (x + tw * .42, t), (x + tw / 2, b)], fill=c)
            d.polygon([(x - tw * .24, t + h * .05), (x + tw * .24, t + h * .05), (x, t + h * .2)], fill=(150, 98, 56, 255))
        elif kind == 2:     # sail
            d.polygon([(x - tw * .3, b), (x - tw * .3, t)] + [(x - tw * .3 + tw * math.sin(a * math.pi / 20), t + (b - t) * a / 10) for a in range(11)], fill=c)
        elif kind == 3:     # water towers of Kuwait
            d.polygon([(x - tw * .09, b), (x, t), (x + tw * .09, b)], fill=c)
            d.ellipse([x - tw * .4, b - (b - t) * .72, x + tw * .4, b - (b - t) * .72 + tw * .8], fill=c)
        else:
            d.rectangle([x - tw / 2, t, x + tw / 2, b], fill=c)
        if kind in (1, 4):
            for yy in range(int(t + h * .24), int(b - h * .06), 13):
                for xx in range(int(x - tw * .28), int(x + tw * .3), 11):
                    if rng.random() < .45:
                        d.rectangle([xx, yy, xx + 3, yy + 5], fill=(236, 190, 106, 255))
    zone = ((.0, .21), (.81, 1.0)) if top else ((.02, .98),)
    for a, b in zone:
        x, k = a, int(rng.integers(0, 5))
        while x < b:
            tw = {0: .02, 1: .022, 2: .024, 3: .026, 4: .015}[k % 5]
            tower(w * x, w * tw, {0: .74, 1: .58, 2: .5, 3: .5, 4: .3 + .16 * rng.random()}[k % 5], k % 5)
            x += tw * .75 + .013 + .012 * rng.random()
            k += 1 if k % 5 != 4 or rng.random() < .5 else 0
    fill(d, ridge(rng, w, h * .8, h * .06, .2), w, h, (146, 96, 48, 255))
    fill(d, ridge(rng, w, h * .9, h * .05, .13), w, h, (92, 58, 30, 255))
    return im


def ocs(w, h, top, rng):
    """Silk Road: snowed ranges and a caravan."""
    im = sky(w, h, [(0, (16, 40, 66)), (0.6, (62, 116, 142)), (1, (150, 176, 176))])
    d = ImageDraw.Draw(im)
    for base, amp, n, rock, snow in ((.62, .44, 17, (44, 78, 102), (206, 222, 230)), (.84, .4, 13, (26, 52, 74), (166, 190, 204))):
        xs = np.linspace(-.04, 1.04, n) * w + rng.uniform(-.02, .02, n) * w
        for x in xs:
            hh, r = h * amp * rng.uniform(.65, 1.15), w / n * rng.uniform(.75, 1.0)
            y = h * base - hh
            d.polygon([(x - r, h), (x - r * .5, y + hh * .62), (x, y), (x + r * .55, y + hh * .58), (x + r, h)], fill=(*rock, 255))
            d.polygon([(x, y), (x + r * .55, y + hh * .58), (x + r, h), (x + r * .2, h), (x + r * .1, y + hh * .5)], fill=(*[int(v * .78) for v in rock], 255))
            d.polygon([(x - r * .3, y + hh * .38), (x, y), (x + r * .32, y + hh * .34), (x + r * .14, y + hh * .28), (x + r * .02, y + hh * .44), (x - r * .12, y + hh * .29)], fill=(*snow, 255))
    fill(d, ridge(rng, w, h * .9, h * .025, .12), w, h, (30, 34, 34, 255))

    def camel(x, s):
        c, y = (14, 17, 18, 255), h * .91
        d.ellipse([x - s * .5, y - s * .78, x + s * .5, y - s * .36], fill=c)
        for q in (-.2, .2):
            d.ellipse([x + s * (q - .18), y - s * 1.02, x + s * (q + .18), y - s * .5], fill=c)
        d.line([(x + s * .42, y - s * .6), (x + s * .66, y - s * .62), (x + s * .76, y - s * 1.06), (x + s * .96, y - s * 1.02)], fill=c, width=max(3, int(s * .13)), joint="curve")
        for q in (-.38, -.24, .24, .38):
            d.line([(x + s * q, y - s * .5), (x + s * q, y + s * .05)], fill=c, width=max(2, int(s * .075)))
    for x in ((.845, .885, .925, .965) if top else (.3, .35, .4, .45, .5)):
        camel(w * x, h * (.2 if top else .24))
    return im


def asean(w, h, top, rng):
    """Bay of limestone islands with a junk, at sunrise."""
    im = sky(w, h, [(0, (20, 36, 88)), (0.4, (70, 74, 132)), (0.68, (214, 142, 104)), (0.7, (62, 82, 134)), (1, (20, 40, 88))])
    hz = h * .69
    for x in ((.88,) if top else (.5,)):
        glow(im, w * x, hz - h * .1, h * .36, (255, 206, 130), 130)
    d = ImageDraw.Draw(im)
    for x in ((.88,) if top else (.5,)):
        d.pieslice([w * x - h * .17, hz - h * .24, w * x + h * .17, hz + h * .1], 180, 360, fill=(255, 220, 150, 255))
        d.rectangle([w * x - h * .17, hz - h * .07, w * x + h * .17, hz], fill=(255, 220, 150, 255))
    d.rectangle([0, hz, w, h], fill=(38, 62, 116, 255))
    for _ in range(w // 14):
        x, y = rng.uniform(0, w), rng.uniform(hz + 4, h)
        near = min(abs(x - w * q) for q in ((.88,) if top else (.5,))) < h * .4
        d.line([(x, y), (x + rng.uniform(12, 46), y)], fill=(236, 186, 130, 255) if near else (68, 98, 154, 255), width=2)

    def karst(x, ww, hh, c):
        p = [(x - ww * .5, hz + 3), (x - ww * .47, hz - hh * .5), (x - ww * .36, hz - hh * .82), (x - ww * .16, hz - hh), (x + ww * .08, hz - hh * .93), (x + ww * .3, hz - hh * .7), (x + ww * .42, hz - hh * .42), (x + ww * .52, hz + 3)]
        d.polygon(p, fill=c)
        d.polygon([(a, hz + 3 + (hz + 3 - b) * .42) for a, b in p], fill=(26, 46, 92, 255))
    spots = (.02, .07, .125, .19, .8, .985) if top else (.04, .1, .17, .25, .34, .66, .74, .83, .9, .97)
    for k, x in enumerate(spots):
        karst(w * x, w * rng.uniform(.03, .05), h * rng.uniform(.3, .56), (44, 62, 104, 255) if k % 2 else (24, 40, 72, 255))
    for x in ((.925,) if top else (.43,)):       # the junk
        X, s, c = w * x, h * .36, (22, 26, 48, 255)
        d.polygon([(X - s * .55, hz + s * .06), (X + s * .6, hz), (X + s * .42, hz + s * .28), (X - s * .4, hz + s * .28)], fill=c)
        for q, k in ((-.24, .82), (.2, 1.05)):
            d.polygon([(X + s * q, hz + s * .02), (X + s * (q - .02), hz - s * k), (X + s * (q + .3), hz - s * k * .72), (X + s * (q + .34), hz - s * .06)], fill=(150, 56, 44, 255))
    return im


def liga_arabe(w, h, top, rng):
    """Tilework of eight-pointed stars."""
    im = sky(w, h, [(0, (14, 62, 44)), (1, (10, 44, 34))])
    d = ImageDraw.Draw(im)
    u = 27 * S
    gold, dark, lite = (188, 158, 88, 255), (8, 32, 26, 255), (28, 100, 72, 255)
    oy = (h % u) / 2 - u / 2
    for r in range(-1, int(h / u) + 3):
        for q in range(-1, int(w / u) + 3):
            x, y = q * u + (w % u) / 2, oy + r * u
            star = lambda R: [(x + R * (1 if k % 2 == 0 else .765) * math.cos(k * math.pi / 8), y + R * (1 if k % 2 == 0 else .765) * math.sin(k * math.pi / 8)) for k in range(16)]
            d.polygon(star(u * .5), fill=lite, outline=gold, width=5)
            d.polygon(star(u * .31), fill=dark, outline=gold, width=4)
            d.ellipse([x - u * .09, y - u * .09, x + u * .09, y + u * .09], fill=gold)
            a, b = x + u / 2, y + u / 2          # the cross left between four stars
            d.line([(a - u * .17, b), (a + u * .17, b)], fill=gold, width=4)
            d.line([(a, b - u * .17), (a, b + u * .17)], fill=gold, width=4)
    return im


def brics(w, h, top, rng):
    """Skyline of the five founders: Rio, Moscow, Agra, Beijing and Cape Town."""
    im = sky(w, h, [(0, (12, 24, 48)), (0.6, (28, 78, 100)), (1, (96, 140, 132))])
    d = ImageDraw.Draw(im)
    b, c = h * .88, (12, 26, 36, 255)

    def rio(x, s):
        d.polygon([(x - s * .75, b), (x - s * .5, b - s * .3), (x - s * .2, b - s * .72), (x, b - s * .78), (x + s * .2, b - s * .66), (x + s * .5, b - s * .24), (x + s * .8, b)], fill=c)
        d.rectangle([x - s * .035, b - s * 1.12, x + s * .035, b - s * .74], fill=c)
        d.rectangle([x - s * .19, b - s * 1.03, x + s * .19, b - s * .97], fill=c)
        d.ellipse([x - s * .035, b - s * 1.19, x + s * .035, b - s * 1.1], fill=c)
        d.pieslice([x + s * .55, b - s * .62, x + s * 1.15, b + s * .62], 180, 360, fill=c)

    def onion(x, y, r):
        d.ellipse([x - r, y - r * 1.5, x + r, y + r * .3], fill=c)
        d.polygon([(x - r * .72, y - r * 1.1), (x, y - r * 2.5), (x + r * .72, y - r * 1.1)], fill=c)
        d.line([(x, y - r * 3), (x, y - r * 2)], fill=c, width=3)

    def moscow(x, s):
        d.rectangle([x - s * .5, b - s * .3, x + s * .5, b], fill=c)
        d.rectangle([x - s * .14, b - s * .56, x + s * .14, b], fill=c)
        for q, k, r in ((-.42, .42, .1), (-.2, .56, .11), (.2, .56, .11), (.42, .42, .1)):
            d.rectangle([x + s * (q - .075), b - s * k, x + s * (q + .075), b], fill=c)
            onion(x + s * q, b - s * k, s * r)
        d.polygon([(x - s * .12, b - s * .5), (x, b - s * 1.05), (x + s * .12, b - s * .5)], fill=c)
        onion(x, b - s * .98, s * .055)

    def agra(x, s):
        d.rectangle([x - s * .42, b - s * .42, x + s * .42, b], fill=c)
        d.rectangle([x - s * .8, b - s * .07, x + s * .8, b], fill=c)
        onion(x, b - s * .52, s * .2)
        for q in (-.3, .3):
            onion(x + s * q, b - s * .44, s * .075)
        for q in (-.72, .72):
            d.rectangle([x + s * (q - .028), b - s * .72, x + s * (q + .028), b], fill=c)
            onion(x + s * q, b - s * .72, s * .042)
        d.pieslice([x - s * .11, b - s * .33, x + s * .11, b + s * .05], 180, 360, fill=(52, 96, 108, 255))
        d.rectangle([x - s * .11, b - s * .14, x + s * .11, b - s * .07], fill=(52, 96, 108, 255))

    def beijing(x, s):
        for k, (r, y) in enumerate(((.46, .24), (.36, .52), (.26, .8))):
            d.rectangle([x - s * r * .72, b - s * y, x + s * r * .72, b], fill=c)
            d.polygon([(x - s * r * 1.12, b - s * (y - .03)), (x - s * r * .72, b - s * (y + .08)), (x - s * r * .2, b - s * (y + .17)), (x + s * r * .2, b - s * (y + .17)), (x + s * r * .72, b - s * (y + .08)), (x + s * r * 1.12, b - s * (y - .03))], fill=c)
        d.line([(x, b - s * 1.14), (x, b - s * .9)], fill=c, width=5)

    def cape(x, s):
        d.polygon([(x - s * 1.25, b), (x - s * .98, b - s * .3), (x - s * .78, b - s * .62), (x - s * .1, b - s * .6), (x + s * .5, b - s * .64), (x + s * .62, b - s * .36), (x + s * .78, b - s * .3), (x + s * .94, b - s * .56), (x + s * 1.2, b - s * .1), (x + s * 1.35, b)], fill=c)
    fill(d, ridge(rng, w, h * .76, h * .04, .14), w, h, (30, 70, 84, 255))
    if top:
        for f, x, s in ((moscow, .045, .6), (rio, .165, .56), (agra, .85, .62), (beijing, .925, .6), (cape, 1.0, .5)):
            f(w * x, h * s)
    else:
        for f, x, s in ((rio, .1, .7), (moscow, .29, .74), (agra, .49, .78), (beijing, .68, .72), (cape, .87, .7)):
            f(w * x, h * s)
    d.rectangle([0, b, w, h], fill=c)
    if not top:                                  # one thread for each founder
        for k, col in enumerate(((66, 128, 196), (226, 128, 46), (196, 48, 44), (232, 190, 62), (58, 146, 84))):
            d.rectangle([0, h - (5 - k) * 5, w, h - (4 - k) * 5], fill=(*[int(v * .7) for v in col], 255))
    return im


def scene(name, w, h, top):
    im = globals()[name](w * S, h * S, top, np.random.default_rng(11)).resize((w, h), Image.LANCZOS)
    a = np.array(im).astype(float)
    a[:, :, :3] *= (0.74 if top else 0.58) * (0.72 if name == "liga_arabe" else 1)         # behind texts and buttons: as quiet as the European one
    # fine grain, so it does not look flat next to Millennium Dawn's metal
    a[:, :, :3] += np.random.default_rng(3).normal(0, 2.6, a.shape[:2])[:, :, None]
    a[:, :, 3] = 255
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


if __name__ == "__main__":
    import sys
    names = ("brics", "ua", "ccg", "ocs", "asean", "liga_arabe")
    out = Image.new("RGB", (623, len(names) * 140))
    for i, n in enumerate(names):
        out.paste(scene(n, 623, 77, True).convert("RGB"), (0, i * 140))
        out.paste(scene(n, 623, 53, False).convert("RGB"), (0, i * 140 + 80))
    out.resize((1246, len(names) * 280)).save(sys.argv[1])
