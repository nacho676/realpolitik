"""Colours MD's ship and aircraft icons by type: python herramientas/make_unit_colors.py [--preview out.png]

Always reads the originals from the Millennium Dawn folder and writes the recoloured copy at the same path in this mod,
so it can be run again after an MD update. Nothing here comes from other icon mods.
"""
import struct
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"
SHIPS_SMALL = "gfx/interface/counters/ships_small"
SHIPS_BIG = "gfx/interface/navalcombat/ships"
AIR_SMALL = "gfx/interface/counters/air_small"
AIR_WINGS = "gfx/interface/navalcombat/airwings"
MAP_STRIP = "gfx/interface/strategicair/wing_types_map.dds"
DARK = (12, 12, 14)

# Warm = big ships, cool = escorts, purple = submarines
SHIPS = {
    "Nuclear_carrier": (255, 209, 92),
    "carrier": (214, 160, 66),
    "LHA": (226, 128, 74),
    "LPD": (186, 138, 104),
    "battleship": (204, 72, 96),
    "battlecruiser": (222, 100, 140),
    "nuclear_cruiser": (255, 142, 150),
    "cruiser": (232, 92, 92),
    "destroyer": (86, 160, 248),
    "stealth_destroyer": (86, 160, 248),
    "frigate": (72, 210, 218),
    "heavy_frigate": (72, 210, 218),
    "corvette": (88, 212, 156),
    "patrolboat": (170, 216, 90),
    "patrol_boat": (170, 216, 90),
    "attack_submarine": (176, 134, 246),
    "missile_submarine": (228, 106, 208),
    "transport": (204, 178, 134),
    "convoy": (204, 178, 134),
}

# Blue family = fighters, green/orange = attack, red = bombers
AIR = {
    "fighter": (86, 160, 248),
    "interceptor": (72, 210, 218),
    "mr_fighter": (130, 138, 255),
    "cv_multirole": (88, 212, 156),
    "cas": (170, 216, 90),
    "strike_fighter": (244, 154, 60),
    "attack_helicopter": (210, 190, 86),
    "strat_bomber": (232, 92, 108),
    "nav_plane": (176, 134, 246),
    "transport_plane": (204, 178, 134),
    "uav": (228, 106, 208),
}

# wing_types_map: one pair of frames per type; the number is air_map_icon_frame in MD's equipment.
# Types MD does not use (7, 13, 14, 16-20, 24) are left as they are.
MAP_TYPES = {
    1: AIR["fighter"],
    2: AIR["cas"],
    3: (255, 100, 84),          # carrier suicide drone
    4: AIR["strike_fighter"],
    5: AIR["nav_plane"],
    6: (242, 130, 130),         # medium airframe
    8: AIR["mr_fighter"],       # medium fighter
    9: (255, 124, 70),          # ballistic missile
    10: (124, 206, 232),        # AWACS, scout, patrol
    11: AIR["strat_bomber"],    # large airframe
    12: AIR["transport_plane"],
    15: (255, 100, 84),         # suicide drone
    21: (242, 194, 78),         # guided missile
    22: (150, 222, 196),        # SAM
    23: (224, 236, 72),         # nuclear missile
}


def shade(colour, y, height):
    """Lighter on top, darker at the bottom, so the shape keeps some volume."""
    t = y / max(height - 1, 1)
    if t < 0.5:
        k = (0.5 - t) * 0.5
        return tuple(c + (255 - c) * k for c in colour)
    k = 1 - (t - 0.5) * 0.36
    return tuple(c * k for c in colour)


def mix(a, b, t):
    return tuple(int(round(x + (y - x) * t)) for x, y in zip(a, b))


def label_box(im):
    """Box of the type letters (DDG, SSK...) in the small ship icons: it is the only thing touching the top row."""
    xs = [x for x in range(im.width) for y in (0, 1) if im.getpixel((x, y))[3] > 40]
    return (min(xs), max(xs) + 1, 7) if xs else None


def ship_small(im, colour, inverted):
    out, box = im.copy(), label_box(im)
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = im.getpixel((x, y))
            if not a or (box and box[0] <= x < box[1] and y < box[2]):
                continue
            light = (r + g + b) / 765
            if inverted:   # dark hull inside a light glow: the hull takes a deep tone
                base = shade(tuple(c * 0.68 for c in colour), y, im.height)
                out.putpixel((x, y), mix(base, (r, g, b), light) + (a,))
            else:
                out.putpixel((x, y), mix(DARK, shade(colour, y, im.height), light) + (a,))
    return out


def silhouette(im, colour):
    """Black shape with a light glow (air icons): colour the shape and darken the glow."""
    out = im.copy()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = im.getpixel((x, y))
            if a:
                out.putpixel((x, y), mix(shade(colour, y, im.height), DARK, (r + g + b) / 765) + (a,))
    return out


def ship_big(im, colour):
    """Grey painted ship of the naval battle window: tint by brightness; pure white letters stay white."""
    out = im.copy()
    pixels = (im.getpixel((x, y)) for y in range(im.height) for x in range(im.width))
    hull = sorted((r + g + b) / 3 for r, g, b, a in pixels if a > 200 and 12 < (r + g + b) / 3 < 200)
    # Some hulls (submarines) are painted almost black: each one is scaled to its own light tones
    ref = min(hull[int(len(hull) * 0.75)], 150)
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = im.getpixel((x, y))
            light = (r + g + b) / 3
            if not a or light >= 236:
                continue
            k = light / ref
            tone = mix((0, 0, 0), colour, k) if k <= 1 else mix(colour, (255, 255, 255), min((k - 1) * 0.55, 0.7))
            out.putpixel((x, y), tone + (a,))
    return out


def white(im, colour):
    """White shape with a dark outline."""
    out = im.copy()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = im.getpixel((x, y))
            if a:
                out.putpixel((x, y), mix(DARK, shade(colour, y, im.height), (r + g + b) / 765) + (a,))
    return out


def map_strip(im):
    out = im.copy()
    for number, colour in MAP_TYPES.items():
        left = (number - 1) * 60
        for x in range(left, left + 60):
            for y in range(im.height):
                r, g, b, a = im.getpixel((x, y))
                if a:
                    out.putpixel((x, y), mix(DARK, shade(colour, y, im.height), (r + g + b) / 765) + (a,))
    return out


def jobs():
    """(path written in the mod, source path in MD, recolouring function)"""
    for name, colour in SHIPS.items():
        for suffix in ("", "_inverted"):
            rel = f"{SHIPS_SMALL}/onmap_{name}{suffix}.dds"
            if (MD / rel).exists():
                yield rel, rel, lambda im, c=colour, inv=bool(suffix): ship_small(im, c, inv)
        rel = f"{SHIPS_BIG}/{name}.dds"
        if (MD / rel).exists():
            yield rel, rel, lambda im, c=colour: ship_big(im, c)
    for name, colour in AIR.items():
        # MD only draws the dark small versions (naval battle losses); the white ones have no sprite
        rel = f"{AIR_SMALL}/onmap_{name}_inverted.dds"
        if (MD / rel).exists():
            yield rel, rel, lambda im, c=colour: silhouette(im, c)
        else:   # MD lacks the dark strategic bomber (the game's looks unlike the rest): tint MD's white one
            yield rel, f"{AIR_SMALL}/onmap_{name}.dds", lambda im, c=colour: white(im, c)
        rel = f"{AIR_WINGS}/{name}.dds"
        yield rel, rel, lambda im, c=colour: silhouette(im, c)
    yield MAP_STRIP, MAP_STRIP, map_strip


def save_dds(im, path):
    """Uncompressed 32-bit BGRA, like the originals."""
    head = struct.pack("<4s7I44x8I5I", b"DDS ", 124, 0x100F, im.height, im.width, im.width * 4, 0, 0,
                       32, 0x41, 0, 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000,
                       0x1000, 0, 0, 0, 0)
    r, g, b, a = im.split()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(head + Image.merge("RGBA", (b, g, r, a)).tobytes())


def preview(pairs, out, zoom):
    """Before and after on a dark background; zoom 1 is the size the game draws."""
    col = max(im.width for _, im, _ in pairs) * zoom
    row = max(max(im.height for _, im, _ in pairs) * zoom, 14) + 4
    sheet = Image.new("RGBA", (170 + col * 2 + 24, row * len(pairs) + 18), (48, 50, 52, 255))
    draw = ImageDraw.Draw(sheet)
    draw.text((170, 2), "antes", fill="white")
    draw.text((182 + col, 2), "despues", fill="white")
    for i, (name, before, after) in enumerate(pairs):
        y = 18 + i * row
        draw.text((4, y), name, fill="white")
        for x, im in ((170, before), (182 + col, after)):
            sheet.alpha_composite(im.resize((im.width * zoom, im.height * zoom), Image.NEAREST), (x, y))
    sheet.save(out)


def main():
    if not MD.is_dir():
        sys.exit(f"ERROR: {MD} not found")
    done = []
    for rel, source, paint in jobs():
        before = Image.open(MD / source).convert("RGBA")
        after = paint(before)
        save_dds(after, ROOT / rel)
        done.append((rel, before, after))
    print(f"{len(done)} images written")
    if "--preview" in sys.argv:
        base = Path(sys.argv[sys.argv.index("--preview") + 1])
        groups = {
            "barcos": lambda r: r.startswith(SHIPS_SMALL) and "_inverted" not in r,
            "barcos_oscuros": lambda r: r.startswith(SHIPS_SMALL) and "_inverted" in r,
            "combate": lambda r: r.startswith((SHIPS_BIG, AIR_WINGS)),
            "aviones_chicos": lambda r: r.startswith(AIR_SMALL),
        }
        for group, wanted in groups.items():
            rows = [(Path(r).stem, b, a) for r, b, a in done if wanted(r)]
            for zoom in (1, 3):
                preview(rows, base.with_name(f"{base.stem}_{group}_x{zoom}.png"), zoom)
        strip = next((b, a) for r, b, a in done if r == MAP_STRIP)
        frames = [(f"tipo {n}", strip[0].crop(((n - 1) * 60, 0, n * 60, 12)), strip[1].crop(((n - 1) * 60, 0, n * 60, 12)))
                  for n in MAP_TYPES]
        for zoom in (1, 3):
            preview(frames, base.with_name(f"{base.stem}_mapa_aereo_x{zoom}.png"), zoom)


if __name__ == "__main__":
    main()
