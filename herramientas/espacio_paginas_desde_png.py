# Turns the ChatGPT art of the other pages of the space menu (herramientas/space_png/paginas/<page>.png, no text) into one
# sprite per page: only the main area, over the frame of the Summary skin (side bar, title bar and bottom bar stay the Summary's,
# so the buttons of the frame fit every page). Each page picture is moved and stretched so that its side bar edge, its right
# edge and its side bar top and bottom fall where the Summary's are (ANCHORS: side bar right x, main right x, side bar top y and
# bottom y, measured in the art).
# Run from the mod folder: python herramientas/espacio_paginas_desde_png.py
import struct
from PIL import Image

W, H = 1100, 838
# Summary skin (edited art, 1437 x 1095) and its anchors.
REF = (234, 1415, 99, 983)
# Main area of the window in the 1100 x 838 skin (CONTENT_X, CONTENT_Y of make_space_gui.py) and its size.
MAIN = (192, 77, 894, 697)
ANCHORS = {
    "goals": (254, 1352, 112, 956),
    "agency": (254, 1352, 112, 956),
    "finance": (254, 1352, 112, 955),
    "solar": (225, 1404, 108, 970),
    "colony": (225, 1404, 107, 968),
    "projects": (225, 1406, 107, 969),
    "guide": (226, 1403, 106, 969),
}


def warp(page, a):
    sr, mr, y0, y1 = a
    k = (mr - sr) / (REF[1] - REF[0])
    ky = (y1 - y0) / (REF[3] - REF[2])
    return page.transform((1437, 1095), Image.AFFINE, (k, 0, sr - k * REF[0], 0, ky, y0 - ky * REF[2]), Image.BICUBIC)


def save_dds(img, path):
    r, g, b, al = img.split()
    data = Image.merge("RGBA", (b, g, r, al)).tobytes()
    w, h = img.size
    head = struct.pack("<4s7I", b"DDS ", 124, 0x100F, h, w, w * 4, 0, 1) + bytes(44)
    head += struct.pack("<2I4s5I", 32, 0x41, bytes(4), 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000)
    head += struct.pack("<5I", 0x1000, 0, 0, 0, 0)
    with open(path, "wb") as f:
        f.write(head + data)


def build(name, base):
    page = Image.open(f"herramientas/space_png/paginas/{name}.png").convert("RGBA")
    w = warp(page, ANCHORS[name]).resize((W, H), Image.LANCZOS)
    out = base.copy()
    # Frame parts that stay the Summary's: title bar (y < 92), side bar (x < 246) and bottom bar (y > 992), in art pixels.
    box = (round(246 * W / 1437), round(92 * H / 1095), round(1419 * W / 1437), round(992 * H / 1095))
    out.paste(w.crop(box), box[:2])
    mx, my, mw, mh = MAIN
    sprite = out.crop((mx, my, mx + mw, my + mh))
    save(sprite, name)
    return sprite


def save(sprite, name):
    save_dds(sprite, f"gfx/interface/mdr/space/icons/page_{name}.dds")
    sprite.save(f"herramientas/space_png/paginas/{name}_sprite.png")


# Rows per category of Projects (CATS_P) and of Decisions (CATS_D), as in space_program.PROJECTS and MISSIONS.
ROWS = {"p": [6, 6, 6, 6, 6], "d": [7, 6, 6, 6, 6, 5]}
ROW_PITCH, BAR_PITCH = 54, 40


def projects(src, kind, k):
    # The art shows one open category with five rows and four shut ones. Here the open bar, its rows (as many as it has)
    # and the shut bars are cut from it and stacked again, so any category and row count fits.
    n, cats = ROWS[kind][k - 1], len(ROWS[kind])
    bg = src.getpixel((500, 640))
    out = Image.new("RGBA", src.size, bg)
    out.paste(src.crop((0, 0, 894, 44)), (0, 0))
    out.paste(src.crop((0, 46, 894, 97)), (0, 46))
    y = 100
    for _ in range(n):
        out.paste(src.crop((0, 101, 894, 101 + ROW_PITCH)), (0, y))
        y += ROW_PITCH
    y += 4
    for _ in range(cats - 1):
        out.paste(src.crop((0, 416, 894, 416 + BAR_PITCH)), (0, y))
        y += BAR_PITCH
    out.paste(src.crop((0, 682, 894, 697)), (0, 682))
    save(out, f"{kind}{k}")


def colony(src):
    # Top: the two tabs (Moon and Mars). The two middle panels of the art are not used: the big one moves up under the tabs.
    bg = src.getpixel((500, 640))
    out = Image.new("RGBA", src.size, bg)
    out.paste(src.crop((0, 0, 894, 140)), (0, 0))
    out.paste(src.crop((0, 350, 894, 690)), (0, 148))
    out.paste(src.crop((0, 682, 894, 697)), (0, 682))
    save(out, "colony")
    # No colony yet: only the big panel, from the top.
    out = Image.new("RGBA", src.size, bg)
    out.paste(src.crop((0, 350, 894, 690)), (0, 0))
    out.paste(src.crop((0, 682, 894, 697)), (0, 682))
    save(out, "colony_none")


if __name__ == "__main__":
    base = Image.open("herramientas/space_png/fondo_resumen_editado.png").convert("RGBA")
    for name in ANCHORS:
        sp = build(name, base)
        print("page_" + name + ".dds")
        if name == "projects":
            for kind in ROWS:
                for k in range(1, len(ROWS[kind]) + 1):
                    projects(sp, kind, k)
        if name == "colony":
            colony(sp)
