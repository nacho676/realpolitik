"""Keeps our event pictures at the size each event window expects.

A country event has room for 217 x 163, a news event for 397 x 153. A wider picture covers the options.
This table is the one place that says what to use instead; anotar_eventos.py applies it after every
regeneration, so the generators can keep naming the sprite they mean.

  python imagenes_eventos.py              fix events/mdr_*.txt
  python imagenes_eventos.py --imagenes   also rebuild the cropped pictures (needs Pillow, MD and the game)
  python imagenes_eventos.py --revisar    only report pictures with a wrong size (revisar_mod.pl calls it)
"""
import glob
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT.parent / "Millennium-Dawn-2.0.3"
GAME = next((Path(p) for p in (r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV",
                               r"C:\Program Files\Steam\steamapps\common\Hearts of Iron IV",
                               r"D:\SteamLibrary\steamapps\common\Hearts of Iron IV") if Path(p).is_dir()), None)

# width min, width max, height max
LIMITS = {"country_event": (150, 230, 180), "news_event": (380, 410, 170)}

# wide or tiny sprite -> Millennium Dawn picture of the right size
SWAP = {
    "coup_success": "turkeycoup", "afghan_peace_failure": "taliban_uprising", "news_nato": "NATO_picture",
    "african_meeting_news": "african_meeting", "UN_emergency_meeting_event": "UN_gen_assembly",
    "UN_emergency_meeting": "UN_gen_assembly", "world_nato_article": "USA_nato_flags",
    "nato_summit_2": "USA_nato_flags", "generic_labor_crowd": "great_recession_protests",
    "ENG_riot": "polizei_riot", "USA_War_On_Terrorism": "afghanistan_war",
    "news_damascus_spring": "syria_damascus_spring", "putin_scandal": "vladimir_putin",
    "ivory_coast_football": "generic_football", "event_news_earthquake": "bam_earthquake",
    "event_news_binladen": "bin_laden",
}
# one event at a time: (event id) -> picture
BY_EVENT = {"mdr_mon.3": "treaty", "mdr_mon.17": "vladimir_putin",
            # they came out with the "REJECTED" stamp, and nobody rejects anything
            "mdr_mon.21": "politics_negotiations", "mdr_bal.14": "court", "mdr_military.1": "banking_crisis",
            "mdr_prisoners.3": "report_event_Justice_Collaborator", "mdr_prisoners.4": "generic_soldiers"}
# no good picture of the right size: ours is cut from the wide one. value: horizontal focus (0..1), None = keep it whole
CROP = {
    "army_coup_event": .5, "transnistria_russian_peacekeepers": .5, "WIP_libya_generic_country_event": .5,
    "WIP_libyan_national_army_country_event": .5, "news_fsa_and_al_nusra": .62, "argentinian_flag": .62,
    "news_press_conference": .55, "space_debris": .35, "election_2000_bush_gore": .42, "al_gore": .56,
    "oil_refinery": .5, "united_states_capitol": .5, "operation_enduring_freedom": .68, "russian_reset": .6,
    "america_and_iraq": .5, "AfghanNewsEventRefugeesBack": .45,
    "SIN_y2018_wm_trump_kim_summit_in_singapore": None,
}
# news events keep their wide pictures, except these
NEWS_CROP = {"america_and_iraq": .5}
# news that asked for a country picture (217 x 163, it came out small and to one side) and have a good wide one
NEWS_EVENT = {
    "mdr_aft.111": "BLR_protest_1", "mdr_aft.119": "news_trade_agreement", "mdr_aft.122": "russia_crimea_news",
    "mdr_aft.127": "news_missilesOnRoad", "mdr_aft.135": "fighter_shot_down", "mdr_disasters.11": "event_news_earthquake",
    "mdr_disasters.12": "great_east_japan_earthquake_news", "mdr_disasters.15": "black_saturday_1",
    "mdr_disasters.18": "fukushima_nuclear_disaster_news", "mdr_straits.2": "evergreen_free",
    "mdr_straits.3": "evergreen", "mdr_straits.6": "evergreen", "mdr_shocks.2": "news_refinery_industry",
    "mdr_hul.83": "event_news_CUB_nato_training", "mdr_hul.84": "news_us_cuba",
    "mdr_hul.93": "miguel_diaz_canel", "mdr_hul.94": "miguel_diaz_canel",
    # these had a blurred card (NEWS_WIDE) and have a wide picture that fits well enough
    "mdr_aft.116": "news_SAU_YEM_Missile", "mdr_aft.125": "ukraine_2s22_bohdana_finished",
    "mdr_aft.126": "news_generic_soldiers", "mdr_aft.131": "lebanon_civil_war", "mdr_aft.132": "great_african_war",
    "mdr_aft.133": "EAF_event_signing", "mdr_aft.136": "USA_syria_missile_strike",
    "mdr_aft.141": "ayatollah_dictatorship_world", "mdr_aft.144": "UN_event_global_2",
    "mdr_aft.147": "news_ukraine_civil_war", "mdr_climate.1": "AST_canberra_fires",
    "mdr_climate.2": "BRA_amazon_devastated_news", "mdr_disasters.14": "great_east_japan_earthquake_news",
    "mdr_disasters.16": "AST_canberra_fires", "mdr_disasters.17": "news_rocket_explosion",
    "mdr_disasters.19": "nigeria_ambazonia_withdraw", "mdr_hul.43": "africans_marching",
    "mdr_hul.44": "african_meeting_news", "mdr_hul.53": "news_central_african_civil_war",
    "mdr_hul.54": "african_meeting_news", "mdr_hul.63": "iran_flag", "mdr_hul.64": "news_nuclear_plant",
    "mdr_hul.73": "venezuelan_civil_war", "mdr_hul.74": "venezuela_heli_attack", "mdr_shocks.1": "aramco_fire_night",
    "mdr_shocks.3": "world_food_programme_afghan_news", "mdr_straits.5": "iran_closes_strait",
    "mdr_treaties.4": "UN_emergency_meeting",
}
# no wide picture fits (hurricane, Panama drought, falling grain prices, Mongol empire): the country picture in the
# middle of a wide card, over its own blurred copy
NEWS_WIDE = "BRA_event_cyclone_catarina amazon_rainforest_drought grain_deal mali_celebration".split()


def news_picture(name, event_id):
    if event_id in NEWS_EVENT:
        return "GFX_" + NEWS_EVENT[event_id]
    if name in NEWS_CROP or name in NEWS_WIDE:
        return "GFX_mdr_news_" + name
    return None


def country_picture(name, event_id):
    if event_id in BY_EVENT:
        return "GFX_" + BY_EVENT[event_id]
    if name in SWAP:
        return "GFX_" + SWAP[name]
    if name in CROP:
        return "GFX_mdr_ev_" + name
    return None


def blocks(text):
    """(kind, start, end) of every top-level event: from its first line to the next one, so one-line events work too."""
    starts = list(re.finditer(r"^(country_event|news_event)[ \t]*=[ \t]*\{", text, re.M))
    ends = [m.start() for m in starts[1:]] + [len(text)]
    return [(m[1], m.start(), end) for m, end in zip(starts, ends)]


def fix():
    changed = 0
    for path in sorted((ROOT / "events").glob("mdr_*.txt")):
        raw = path.read_bytes()
        text = raw.decode("utf-8-sig")

        def block(kind, body):
            eid = re.search(r"\bid\s*=\s*([\w.]+)", body)
            eid = eid[1] if eid else ""

            def picture(p):
                nonlocal changed
                name = p[2]
                if kind == "country_event":
                    new = country_picture(name, eid)
                else:
                    new = news_picture(name, eid)
                if not new or new == "GFX_" + name:
                    return p[0]
                changed += 1
                return p[1] + new

            return re.sub(r"(\bpicture\s*=\s*)GFX_(\w+)", picture, body)

        parts, last = [], 0
        for kind, start, end in blocks(text):
            parts += [text[last:start], block(kind, text[start:end])]
            last = end
        new_text = "".join(parts) + text[last:]
        if new_text != text:
            bom = b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b""
            path.write_bytes(bom + new_text.encode("utf-8"))
    print(f"imagenes_eventos: {changed} pictures changed")


def sprites():
    found = {}
    for root in (GAME, MD, ROOT):
        if not root:
            continue
        for f in glob.glob(glob.escape(str(root / "interface")) + "/**/*.gfx", recursive=True):
            text = re.sub(r"#.*", "", Path(f).read_text(encoding="utf-8-sig", errors="replace"))
            for block in re.findall(r"\{([^{}]*)\}", text):
                name = re.search(r'\bname\s*=\s*"?([\w.\-]+)', block, re.I)
                tex = re.search(r'\btexturefile\s*=\s*"?([^"\n\r}]+)', block, re.I)
                if name and tex:
                    found[name[1]] = tex[1].strip()
    return found


def texture(path):
    for root in (ROOT, MD, GAME):
        if root:
            for q in (root / path, (root / path).with_suffix(".dds")):
                if q.is_file():
                    return q
    return None


def size(path):
    head = path.read_bytes()[:24]
    if head[:4] == b"DDS ":
        h, w = struct.unpack("<II", head[12:20])
    elif head[:4] == b"\x89PNG":
        w, h = struct.unpack(">II", head[16:24])
    else:
        w, h = struct.unpack("<HH", head[12:16])
    return w, h


def review():
    if not GAME or not MD.is_dir():
        return
    table = sprites()
    for path in sorted((ROOT / "events").glob("mdr_*.txt")):
        text = re.sub(r"#.*", "", path.read_text(encoding="utf-8-sig"))
        for kind, start, end in blocks(text):
            body = text[start:end]
            low, wide, high = LIMITS[kind]
            eid = re.search(r"\bid\s*=\s*([\w.]+)", body)
            for name in re.findall(r"\bpicture\s*=\s*(GFX_[\w.\-]+)", body):
                file = name in table and texture(table[name])
                if file:
                    w, h = size(file)
                    if not (low <= w <= wide and h <= high):
                        print(f"{path.name} {eid[1] if eid else '?'}: {name} {w}x{h} ({kind} allows {wide}x{high})")


def images():
    from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps
    table = sprites()
    folder = ROOT / "gfx/event_pictures/mdr_event"
    folder.mkdir(parents=True, exist_ok=True)
    rows = []

    def source(name):
        return Image.open(texture(table["GFX_" + name])).convert("RGBA")

    for name, focus in CROP.items():
        # same frame as the Millennium Dawn country pictures: black card, 180 x 150 photo
        out = Image.new("RGBA", (217, 163), (0, 0, 0, 0))
        ImageDraw.Draw(out).rectangle((11, 0, 205, 162), fill=(0, 0, 0, 255))
        if focus is None:
            photo = ImageOps.contain(source(name), (180, 150), Image.LANCZOS)
        else:
            photo = ImageOps.fit(source(name), (180, 150), Image.LANCZOS, centering=(focus, .5))
        out.alpha_composite(photo, (19 + (180 - photo.width) // 2, 7 + (150 - photo.height) // 2))
        out.save(folder / f"ev_{name}.dds")
        rows.append((f"GFX_mdr_ev_{name}", f"ev_{name}.dds"))
    for name, focus in NEWS_CROP.items():
        ImageOps.fit(source(name), (397, 153), Image.LANCZOS, centering=(focus, .4)).save(folder / f"news_{name}.dds")
        rows.append((f"GFX_mdr_news_{name}", f"news_{name}.dds"))
    for name in NEWS_WIDE:
        photo = source(name).crop((19, 7, 199, 157))
        solid = Image.new("RGBA", photo.size, (40, 40, 40, 255))
        solid.alpha_composite(photo)
        out = ImageOps.fit(solid, (397, 153), Image.LANCZOS).filter(ImageFilter.GaussianBlur(9))
        out = ImageEnhance.Brightness(out).enhance(.6)
        ImageDraw.Draw(out).rectangle((105, 0, 290, 152), fill=(0, 0, 0, 255))
        out.alpha_composite(photo if photo.getextrema()[3][0] == 255 else solid, (108, 1))
        out.save(folder / f"news_{name}.dds")
        rows.append((f"GFX_mdr_news_{name}", f"news_{name}.dds"))
    gfx = "# Generated by herramientas/imagenes_eventos.py. Cropped from Millennium Dawn pictures.\nspriteTypes = {\n"
    gfx += "".join(f'\tspriteType = {{ name = "{n}" texturefile = "gfx/event_pictures/mdr_event/{f}" }}\n' for n, f in rows)
    (ROOT / "interface/mdr_event_pictures.gfx").write_text(gfx + "}\n", encoding="utf-8", newline="\n")
    print(len(rows), "pictures built")


if __name__ == "__main__":
    if "--revisar" in sys.argv:
        review()
    else:
        if "--imagenes" in sys.argv:
            images()
        fix()
