"""Builds the radio station of Realpolitik (marches and rock) inside this mod.

python herramientas/radio.py              definitions, art, texts and credits (no network)
python herramientas/radio.py --tamanos    also ask each site how big the audio is
python herramientas/radio.py --descargar  download the audio and convert it with ffmpeg (music/*.ogg is not in git)

Sources and licences: herramientas/notas_musica.md
"""
import json, re, shutil, subprocess, sys, time, urllib.parse, urllib.request
from pathlib import Path

MODS = Path(__file__).resolve().parents[2]
MD = MODS / "Millennium-Dawn-2.0.3"
OUT = Path(__file__).resolve().parents[1]
CACHE = MODS / "Realpolitik_Radio_fuentes"   # original downloads, never published
UA = {"User-Agent": "generic-research-client/1.0"}
VOLUME = 0.8

USMC, NAVY, ARMY, FIELD = "U.S. Marine Band", "U.S. Navy Band", "U.S. Army Band", "U.S. Army Field Band"

# key, title, composer, performer, Commons file, {tag: extra weight}
MARCHES = [
    ("stars_stripes", "The Stars and Stripes Forever", "J. P. Sousa", USMC, "Sousa's \"The Stars and Stripes Forever\" - United States Marine Band (2017).ogg", {"USA": 40}),
    ("washington_post", "The Washington Post", "J. P. Sousa", USMC, "Sousa's \"The Washington Post\" - United States Marine Band (2017).ogg", {"USA": 30}),
    ("semper_fidelis", "Semper Fidelis", "J. P. Sousa", USMC, "Sousa's \"Semper Fidelis\" - United States Marine Band (2016).ogg", {"USA": 30}),
    ("thunderer", "The Thunderer", "J. P. Sousa", ARMY, "The Thunderer - U.S. Army Band.ogg", {"USA": 20}),
    ("liberty_bell", "The Liberty Bell", "J. P. Sousa", FIELD, "The Liberty Bell March - U.S. Army Field Band.ogg", {"USA": 20}),
    ("national_emblem", "National Emblem", "E. E. Bagley", ARMY, "National Emblem - U.S. Army Band.ogg", {"USA": 20}),
    ("american_patrol", "American Patrol", "F. W. Meacham", USMC, "American Patrol Meacham United States Marine Band.ogg", {"USA": 20}),
    ("garryowen", "Garryowen", "Traditional", FIELD, "Garryowen - U.S. Army Field Band.ogg", {"USA": 15, "ENG": 15}),
    ("colonel_bogey", "Colonel Bogey", "F. J. Ricketts", NAVY, "Colonel Bogey.ogg", {"ENG": 40}),
    ("british_grenadiers", "The British Grenadiers", "Traditional", "U.S. Army Strings", "British Grenadiers.ogg", {"ENG": 40}),
    ("heart_of_oak", "Heart of Oak", "W. Boyce", "Cecilian Male Quartet, 1915", "Heart of Oak.ogg", {"ENG": 25}),
    ("god_save", "God Save the King", "Traditional", NAVY, "U.S. Navy Band - God Save the King.oga", {"ENG": 15}),
    ("radetzky", "Radetzky-Marsch", "J. Strauss I", USMC, "Radetzky March.ogg", {"AUS": 40}),
    ("double_eagle", "Under the Double Eagle", "J. F. Wagner", NAVY, "\"Under the Double Eagle\", performed by the United States Navy Band.wav", {"AUS": 30}),
    ("alte_kameraden", "Alte Kameraden", "C. Teike", "Anker-Orchester, c. 1910", "Anker-5387-10815.ogg", {"GER": 40}),
    ("deutschlandlied", "Deutschlandlied", "J. Haydn", NAVY, "German national anthem performed by the US Navy Band.ogg", {"GER": 20}),
    ("sambre_meuse", "Le Régiment de Sambre et Meuse", "R. Planquette", "Odeon orchestra, c. 1910", "Odeon-303278.ogg", {"FRA": 40}),
    ("marseillaise", "La Marseillaise", "C. J. Rouget de Lisle", NAVY, "La Marseillaise.ogg", {"FRA": 25}),
    ("marcha_real", "Marcha Real", "Traditional", NAVY, "Marcha Real-Royal March by US Navy Band.ogg", {"SPR": 40}),
    ("canto_italiani", "Il Canto degli Italiani", "M. Novaro", NAVY, "National anthem of Italy - U.S. Navy Band (long version).ogg", {"ITA": 40}),
    ("dni_zhizni", "Dni nashey zhizni", "L. Chernetsky", "Sumy Hussar Regiment orchestra", "Zonophone 14605b (Dni nashey zhizni).ogg", {"SOV": 30}),
    ("russian_anthem", "Gosudarstvenny gimn Rossii", "A. Alexandrov", NAVY, "Russian anthem instrumental.oga", {"SOV": 30}),
    ("volunteers", "March of the Volunteers", "Nie Er", NAVY, "March of the Volunteers instrumental.ogg", {"CHI": 40}),
    ("kimigayo", "Kimigayo", "H. Hayashi", NAVY, "Kimi ga Yo instrumental.ogg", {"JAP": 40}),
    ("san_lorenzo", "Marcha de San Lorenzo", "C. A. Silva", USMC, "San Lorenzo - U.S. Marine Band.ogg", {"ARG": 60}),
    ("himno_argentino", "Himno Nacional Argentino", "B. Parera", NAVY, "Himno Nacional Argentino instrumental.ogg", {"ARG": 20}),
    ("bayamesa", "La Bayamesa", "P. Figueredo", NAVY, "United States Navy Band - La Bayamesa.ogg", {"CUB": 40}),
    ("uchumayo", "El ataque de Uchumayo", "M. Bañón", "Banda Federal de Arequipa, 1917", "Ataque de Uchumayo - Banda Federal de Arequipa (1917).ogg", {"PRU": 40}),
    ("banderas", "Marcha de Banderas", "J. S. Libornio", "Escuela Militar de Chorrillos, 1911", "Marcha de Banderas - Banda de la Escuela Militar de Chorrillos (Columbia 1911).ogg", {"PRU": 40}),
    ("invercargill", "Invercargill", "A. Lithgow", USMC, "Invercargill - U.S. Marine Band.ogg", {"NZL": 30}),
]

# The game fonts do not draw every alphabet in every language (title bar, hoi_20b: Cyrillic only in Russian and Polish;
# Chinese only in Chinese), so titles are Latin and the native script goes only to the language whose fonts have it.
LANGS = ("english", "spanish", "french", "german", "polish", "russian", "braz_por", "japanese", "korean", "simp_chinese")
NATIVE = {
    "russian": {"mdr_r_dni_zhizni": "Дни нашей жизни", "mdr_r_russian_anthem": "Государственный гимн России",
                "mdr_r_volunteers": "Марш добровольцев"},
    "simp_chinese": {"mdr_r_dni_zhizni": "我们生命的日子", "mdr_r_volunteers": "义勇军进行曲"},
}
STATION = "mdr_radio"

LEGIONNAIRE = ("legionnaire", "Legionnaire", "Scott Buckley", "http://www.scottbuckley.com.au/wp-content/audio/sb_legionnaire.mp3",
               "'Legionnaire (Original)' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au")

# Kevin MacLeod, incompetech.com, CC BY 4.0 (licence field of incompetech.com/music/royalty-free/pieces.json)
ROCK = ["Exhilarate", "Metalmania", "Noise Attack", "Cool Hard Facts", "Cool Rock", "Gearhead", "Neolith",
        "Delay Rock", "Hotrock", "Burn The World Waltz", "Ready Aim Fire", "Motherlode", "Summon the Rawk", "Twisted"]


def tracks():
    """(key, title, source, credit, weights)"""
    for key, title, composer, performer, f, w in MARCHES:
        credit = "%s (%s), %s. Public domain. https://commons.wikimedia.org/wiki/File:%s" % (
            title, composer, performer, urllib.parse.quote(f.replace(" ", "_")))
        yield "mdr_r_" + key, title, ("commons", f), credit, w
    key, title, _, url, credit = LEGIONNAIRE
    yield "mdr_r_" + key, title, ("url", url), credit, {}
    for t in ROCK:
        url = "https://incompetech.com/music/royalty-free/mp3-royaltyfree/%s.mp3" % urllib.parse.quote(t)
        credit = "\"%s\" Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 License. http://creativecommons.org/licenses/by/4.0/" % t
        key = "mdr_r_" + re.sub(r"\W+", "_", t.lower())
        yield key, t, ("url", url), credit, {}


def write(rel, text, bom=False):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8-sig" if bom else "utf-8", newline="\n")


def request(url, method="GET"):
    for i in range(5):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA, method=method), timeout=90)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            wait = e.headers.get("Retry-After")
            time.sleep(int(wait) + 2 if wait and wait.isdigit() else 30 * (i + 1))
    raise RuntimeError("too many requests: " + url)


def commons_info(files):
    out = {}
    for i in range(0, len(files), 20):
        q = urllib.parse.urlencode({"action": "query", "format": "json", "formatversion": "2", "prop": "imageinfo",
                                    "iiprop": "url|size", "titles": "|".join("File:" + f for f in files[i:i + 20])})
        for page in json.load(request("https://commons.wikimedia.org/w/api.php?" + q))["query"]["pages"]:
            out[page["title"][5:]] = page["imageinfo"][0]
        time.sleep(2)
    return out


def sources():
    """key -> (url, size in bytes)"""
    info = commons_info([t[2][1] for t in tracks() if t[2][0] == "commons"])
    out = {}
    for key, _, (kind, ref), _, _ in tracks():
        if kind == "commons":
            out[key] = (info[ref]["url"], info[ref]["size"])
        else:
            out[key] = (ref, int(request(ref, "HEAD").headers.get("Content-Length", 0)))
            time.sleep(1)
    return out


def download():
    CACHE.mkdir(exist_ok=True)
    (OUT / "music").mkdir(parents=True, exist_ok=True)
    for key, (url, size) in sources().items():
        raw = CACHE / (key + Path(urllib.parse.urlparse(url).path).suffix.lower())
        if not raw.exists() or raw.stat().st_size != size:
            with request(url) as r, open(raw, "wb") as f:
                shutil.copyfileobj(r, f)
            time.sleep(2)
        ogg = OUT / "music" / (key + ".ogg")
        if not ogg.exists():
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vn", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                            "-ar", "44100", "-ac", "2", "-c:a", "libvorbis", "-q:a", "4", str(ogg)], check=True)
        print(key, "ok", flush=True)


def block(text, name):
    """The containerWindowType of MD's music GUI that carries this name."""
    start = text.rfind("containerWindowType", 0, text.index('name = "%s"' % name))
    depth, i = 0, text.index("{", start)
    while True:
        depth += {"{": 1, "}": -1}.get(text[i], 0)
        i += 1
        if not depth:
            return text[start:i]


def gui():
    src = (MD / "interface" / "music_station_md_soundtrack.gui").read_text(encoding="utf-8-sig")
    parts = []
    for suffix in ("_faceplate", "_stations_entry"):
        b = block(src, "MD_Soundtrack" + suffix).replace('"MD_Soundtrack' + suffix, '"' + STATION + suffix)
        parts.append("\t" + b.replace("GFX_MD_album_art", "GFX_%s_art" % STATION))
    write("interface/mdr_radio.gui", "guiTypes = {\n" + "\n\n".join(parts) + "\n}\n")


def art():
    """Station cover, 152x120 per frame (idle, selected), with the colours and lettering of thumbnail.png."""
    from PIL import Image, ImageDraw, ImageFont
    S, W, H = 4, 152, 120
    gold, pale, dim = (232, 178, 80), (255, 222, 140), (140, 112, 66)
    # background: the gradient of the left edge of the mod's thumbnail
    back = Image.open(OUT / "thumbnail.png").convert("RGBA").crop((6, 0, 7, 500)).resize((W * S, H * S))
    d = ImageDraw.Draw(back)

    def px(*v):
        return [n * S for n in v]

    # globe
    cx, cy, r = 76, 44, 34
    for rx, ry in ((r, r), (r * 0.62, r), (r * 0.24, r), (r, r * 0.4)):
        d.ellipse(px(cx - rx, cy - ry, cx + rx, cy + ry), outline=dim, width=S)
    # two beamed notes, with a dark halo so they stand out from the globe
    for colour, g in (((10, 14, 34), 3), (pale, 0)):
        for x in (67, 91):
            d.ellipse(px(x - 13 - g, 57 - g - (x == 91) * 5, x + 2 + g, 68 + g - (x == 91) * 5), fill=colour)
            d.rectangle(px(x - 2 - g, 26 - g - (x == 91) * 5, x + 2 + g, 63 - (x == 91) * 5), fill=colour)
        d.polygon(px(65 - g, 26 - g, 93 + g, 20 - g, 93 + g, 30 + g, 65 - g, 36 + g), fill=colour)
    font = ImageFont.truetype("arialbd.ttf", 17 * S)
    d.text(px(78, 96), "REALPOLITIK", font=font, fill=(0, 0, 0), anchor="mm")
    d.text(px(76, 94), "REALPOLITIK", font=font, fill=gold, anchor="mm")
    d.line(px(30, 108, 122, 108), fill=gold, width=2 * S)

    sheet = Image.new("RGBA", (W * 2, H))
    for frame, rim in enumerate(((110, 112, 104), (120, 158, 66))):
        img = back.copy()
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((0, 0, W * S - 1, H * S - 1), radius=4 * S, outline=rim, width=3 * S)
        if frame:   # the tick the game draws on a selected station
            d.rounded_rectangle(px(132, 4, 148, 20), radius=2 * S, fill=(24, 30, 20), outline=rim, width=2 * S)
            d.line(px(135, 12, 139, 16, 146, 6), fill=(158, 214, 90), width=3 * S, joint="curve")
        sheet.paste(img.resize((W, H), Image.LANCZOS), (frame * W, 0))
    # round the outer corners like the covers of the game
    mask = Image.new("L", (W * S, H * S), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, W * S - 1, H * S - 1), radius=4 * S, fill=255)
    mask = mask.resize((W, H), Image.LANCZOS)
    for frame in (0, 1):
        sheet.paste((0, 0, 0, 0), (frame * W, 0, (frame + 1) * W, H), mask.point(lambda a: 255 - a))
    path = "gfx/interface/topbar/musicplayer/%s_art.dds" % STATION
    (OUT / path).parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT / path)
    write("interface/mdr_radio.gfx", "spriteTypes = {\n\tspriteType = {\n\t\tname = \"GFX_%s_art\"\n\t\ttexturefile = \"%s\"\n"
          "\t\tnoOfFrames = 2\n\t}\n}\n" % (STATION, path))


def definitions():
    asset, songs = [], []
    for key, title, _, _, weights in tracks():
        title.encode("latin-1")   # every language's fonts draw these
        asset.append('music = {\n\tname = "%s"\n\tfile = "%s.ogg"\n\tvolume = %s\n}\n' % (key, key, VOLUME))
        mods = "".join("\t\tmodifier = {\n\t\t\toriginal_tag = %s\n\t\t\tadd = %d\n\t\t}\n" % kv for kv in weights.items())
        songs.append('music = {\n\tsong = "%s"\n\tchance = {\n\t\tbase = 10\n%s\t}\n}\n' % (key, mods))
    write("music/mdr_radio.asset", "\n".join(asset))
    write("music/%s_songs.txt" % STATION, 'music_station = "%s"\n\n' % STATION + "\n".join(songs))
    for lang in LANGS:
        loc = ['l_%s:' % lang, ' %s_TITLE:0 "Realpolitik"' % STATION]
        loc += [' %s:0 "%s"' % (key, NATIVE.get(lang, {}).get(key, title).replace('"', "'")) for key, title, *_ in tracks()]
        write("localisation/%s/mdr_radio_l_%s.yml" % (lang, lang), "\n".join(loc) + "\n", bom=True)
    credits = ["Realpolitik Radio - music credits / créditos",
               "All tracks were converted to OGG Vorbis and volume-normalised. / Todas las pistas se convirtieron a OGG y se igualó el volumen.",
               "Recordings by U.S. military bands do not imply any endorsement.", ""]
    write("CREDITOS_MUSICA.txt", "\n".join(credits + [t[3] for t in tracks()]) + "\n")


def check():
    missing = [t[0] for t in tracks() if not (OUT / "music" / (t[0] + ".ogg")).exists()]
    if missing:
        print("Audio pending: %d tracks (run with --descargar)." % len(missing))
        return
    size = sum(p.stat().st_size for p in (OUT / "music").glob("*.ogg"))
    print("All %d tracks present, %.0f MB" % (len(list(tracks())), size / 1e6))


if __name__ == "__main__":
    if "--descargar" in sys.argv:
        download()
    definitions()
    gui()
    art()
    check()
    if "--tamanos" in sys.argv:
        s = sources()
        print("%d files, %.0f MB to download" % (len(s), sum(v[1] for v in s.values()) / 1e6))
