# Turns herramientas/space_png/fondo_resumen.png (ChatGPT art, no text) into the space menu's window background.
# The four dark boxes of the title bar are redrawn here (the art had three narrow ones and a tiny one): the bar is
# repainted from its own empty part and four equal boxes, cut from the first one, are put in. Their x is TOP_X
# of make_space_gui.py.
# Run from the mod folder: python herramientas/espacio_fondo_desde_png.py
import struct
from PIL import Image

W, H = 1100, 838
img = Image.open("herramientas/space_png/fondo_resumen.png").convert("RGBA")

# Empty bar: x 495 to 895 is clean; it is mirrored over 895 to 1362 (rows of the bar only, keeping its gradient).
Y0, Y1 = 14, 70
src = img.crop((495, Y0, 895, Y1))
fill = Image.new("RGBA", (467, Y1 - Y0))
fill.paste(src, (0, 0))
fill.paste(src.transpose(Image.FLIP_LEFT_RIGHT).crop((0, 0, 67, Y1 - Y0)), (400, 0))
box = img.crop((902, 20, 1024, 65))
img.paste(fill, (895, Y0))


def stretch(tpl, w, h, m=10):
    # Nine slices: corners stay, the rest stretches.
    tw, th = tpl.size
    out = Image.new("RGBA", (w, h))
    xs = [(0, m, 0, m), (m, tw - m, m, w - m), (tw - m, tw, w - m, w)]
    ys = [(0, m, 0, m), (m, th - m, m, h - m), (th - m, th, h - m, h)]
    for sx0, sx1, dx0, dx1 in xs:
        for sy0, sy1, dy0, dy1 in ys:
            part = tpl.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), Image.LANCZOS)
            out.paste(part, (dx0, dy0))
    return out


tpl = stretch(box, 150, 52)
for i in range(4):
    img.paste(tpl, (725 + i * 160, 14))

img = img.resize((W, H), Image.LANCZOS)
r, g, b, a = img.split()
data = Image.merge("RGBA", (b, g, r, a)).tobytes()
head = struct.pack("<4s7I", b"DDS ", 124, 0x100F, H, W, W * 4, 0, 1) + bytes(44)
head += struct.pack("<2I4s5I", 32, 0x41, bytes(4), 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000)
head += struct.pack("<5I", 0x1000, 0, 0, 0, 0)
with open("gfx/interface/mdr/space/icons/skin.dds", "wb") as f:
    f.write(head + data)
img.save("herramientas/space_png/fondo_resumen_editado.png")
print("skin.dds", W, H)
