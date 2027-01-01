"""Builds thumbnail.png (Workshop/launcher icon): MD's thumbnail with REALPOLITIK under it, and the one of the No Globe
add-on (herramientas/no_globe/thumbnail.png). Only reads MD's folder."""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
S = 4                      # supersampling
W = H = 500
CY = 372                   # text center line
TEXT, SIZE, TRACK = "REALPOLITIK", 34, 3.2
TOP, BOTTOM = (255, 222, 140), (214, 150, 52)

md = next(p for p in sorted(ROOT.parent.glob("Millennium-Dawn*"), reverse=True) if (p / "thumbnail.png").exists())
base = Image.open(md / "thumbnail.png").convert("RGBA").resize((W, H), Image.LANCZOS)

font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", SIZE * S)
widths = [font.getlength(c) for c in TEXT]
total = sum(widths) + TRACK * S * (len(TEXT) - 1)

mask = Image.new("L", (W * S, H * S), 0)
d = ImageDraw.Draw(mask)
x = (W * S - total) / 2
left, right = x, x + total
for c, w in zip(TEXT, widths):
    d.text((x, CY * S), c, font=font, fill=255, anchor="lm")
    x += w + TRACK * S
# side lines, fading outwards
for x0, x1 in ((left - 14 * S, left - 62 * S), (right + 14 * S, right + 62 * S)):
    n = int(abs(x1 - x0))
    for i in range(n):
        px = x0 + (i if x1 > x0 else -i)
        d.line((px, CY * S - 1.5 * S, px, CY * S + 1.5 * S), fill=int(255 * (1 - 0.8 * i / n)))

cap = font.getbbox("R", anchor="lm")
gold = Image.new("RGBA", mask.size, BOTTOM + (255,))
g = ImageDraw.Draw(gold)
y0, y1 = CY * S + cap[1], CY * S + cap[3]
for y in range(0, H * S):
    t = min(1, max(0, (y - y0) / (y1 - y0)))
    g.line((0, y, W * S, y), fill=tuple(int(a + (b - a) * t) for a, b in zip(TOP, BOTTOM)) + (255,))

shadow = Image.new("RGBA", mask.size, (0, 0, 0, 0))
shadow.paste((0, 0, 0, 200), (2 * S, 2 * S), mask)
layer = Image.alpha_composite(shadow, Image.composite(gold, Image.new("RGBA", mask.size, (0, 0, 0, 0)), mask))
base.alpha_composite(layer.resize((W, H), Image.LANCZOS))


def badge_and_save(text, color, out):
    badge = Image.new("RGBA", mask.size, (0, 0, 0, 0))
    b = ImageDraw.Draw(badge)
    big = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 40 * S)
    half, mid = big.getlength(text) / 2 + 24 * S, 442 * S
    b.rounded_rectangle((W * S / 2 - half, mid - 31 * S, W * S / 2 + half, mid + 31 * S), radius=12 * S,
                        fill=color, outline=(255, 222, 140, 255), width=3 * S)
    b.text((W * S / 2, mid), text, font=big, fill=(255, 255, 255, 255), anchor="mm")
    image = Image.alpha_composite(base, badge.resize((W, H), Image.LANCZOS))
    image.convert("RGB").save(out, optimize=True)
    print(out.name, out.stat().st_size, "bytes")


# Update badge, with the version of descriptor.mod
version = re.search(r'(?m)^version="([^"]+)"', (ROOT / "descriptor.mod").read_text(encoding="utf-8")).group(1)
badge_and_save(f"UPDATE {version}", (192, 36, 44, 255), ROOT / "thumbnail.png")
badge_and_save("NO GLOBE", (38, 74, 120, 255), ROOT / "herramientas" / "no_globe" / "thumbnail.png")
