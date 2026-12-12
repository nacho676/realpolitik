# Draws the Orbital Fire Control Relay icon (satellite + beam on a dark panel) as DDS.
import os
from PIL import Image, ImageDraw
W, H = 64, 64
S = 4
im = Image.new("RGBA", (W*S, H*S), (28, 38, 52, 255))
d = ImageDraw.Draw(im)
for y in range(H*S):
    c = int(28 + 30*y/(H*S)); d.line([(0, y), (W*S, y)], fill=(c, c+10, c+24, 255))
for x, y in [(8,10),(50,8),(20,26),(56,30),(12,44),(40,16)]:
    d.ellipse([x*S-3, y*S-3, x*S+3, y*S+3], fill=(220, 230, 255, 255))
# satellite body and solar panels
d.rectangle([22*S, 12*S, 34*S, 22*S], fill=(190, 195, 205, 255), outline=(60, 70, 85, 255), width=S)
d.rectangle([8*S, 14*S, 21*S, 20*S], fill=(40, 90, 170, 255), outline=(150, 190, 240, 255), width=S//2)
d.rectangle([35*S, 14*S, 48*S, 20*S], fill=(40, 90, 170, 255), outline=(150, 190, 240, 255), width=S//2)
d.ellipse([26*S, 22*S, 30*S, 26*S], fill=(230, 80, 50, 255))
# fire beam down to ground target
d.polygon([(27*S, 26*S), (31*S, 26*S), (40*S, 52*S), (34*S, 52*S)], fill=(255, 170, 60, 200))
d.polygon([(28*S, 26*S), (30*S, 26*S), (37*S, 52*S), (36*S, 52*S)], fill=(255, 240, 180, 255))
# ground and impact
d.rectangle([0, 54*S, W*S, H*S], fill=(60, 52, 44, 255))
d.ellipse([30*S, 50*S, 44*S, 57*S], fill=(255, 120, 40, 255))
d.ellipse([34*S, 52*S, 40*S, 56*S], fill=(255, 235, 150, 255))
im = im.resize((W, H), Image.LANCZOS)
# MD equipment icons are 144x68: center the art on a matching panel
panel = Image.new("RGBA", (144, 68), (28, 38, 52, 255))
panel.paste(im, (40, 2))
im = panel
out = os.path.join(os.path.dirname(__file__), "..", "gfx", "interface", "mdr", "equipment")
os.makedirs(out, exist_ok=True)
im.save(os.path.join(out, "mdr_space_artillery_equipment_1.dds"), format="DDS")
print("ok")
