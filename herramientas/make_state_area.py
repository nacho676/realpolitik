#!/usr/bin/env python3
"""Superficie real (km2) de cada estado del juego.

Reparte el area real de cada pais (2000) entre sus estados segun los pixeles de sus provincias en
map/provinces.bmp. Asi el total de cada pais es el real y las proporciones internas salen del mapa.
Escribe common/scripted_effects/mdr_state_area_data.txt (una linea por estado, se carga una vez al empezar).

Uso: python herramientas/make_state_area.py [--report]
Correr despues de cambiar el mapa o los estados (por ejemplo, tras construir_mapa.py instalar).
"""
import os, re, sys, glob
import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(HERE)
MD = os.path.join(os.path.dirname(MOD), "Millennium-Dawn-2.0.3")
OUT = os.path.join(MOD, "common", "scripted_effects", "mdr_state_area_data.txt")

# Pais real al que pertenece cada etiqueta (las que no estan aqui son su propio pais).
GROUP = {
    "TAL": "AFG", "ACE": "IND", "NKR": "AZE", "ABK": "GEO", "SOO": "GEO", "NCY": "CYP", "PMR": "MLV",
    "SHN": "BRM", "KAC": "BRM", "KAR": "BRM", "WAA": "BRM", "MLC": "DRC", "RCD": "DRC", "UNI": "AGL",
    "SNA": "SOM", "PUN": "SOM", "SML": "SOM", "JUB": "SOM", "SWS": "SOM", "AIA": "SOM", "HEZ": "LEB",
    "HAM": "PAL", "TML": "SRI", "NPM": "NEP", "SHA": "MOR", "LUR": "LIB", "AFR": "SIE", "KUR": "IRQ",
    "IEK": "IRQ", "PUK": "IRQ", "CHE": "SOV",
}

# Area total real (km2) por pais, con sus regiones separatistas dentro (datos de 2000, cifras redondeadas a la fuente).
AREA = {
    "AFG": 652867, "ALB": 28748, "ALG": 2381741, "ADO": 468, "AGL": 1246700, "ANT": 442, "ARG": 2780400,
    "ARM": 29743, "AST": 7692024, "AUS": 83871, "AZE": 86600, "BAH": 13943, "BHR": 765, "BAN": 147570,
    "BAR": 430, "BLR": 207600, "BEL": 30689, "BLZ": 22966, "BEN": 114763, "BHU": 38394, "BOL": 1098581,
    "BOS": 51209, "BOT": 581730, "BRA": 8515767, "BRU": 5765, "BUL": 110994, "BFA": 272967, "BUR": 27834,
    "CBD": 181035, "CAM": 475440, "CAN": 9984670, "VER": 4033, "CAR": 622984, "CHA": 1284000, "CHL": 756102,
    "CHI": 9595827, "COL": 1141748, "COM": 1861, "CNG": 342000, "DRC": 2344858, "COS": 51100, "CDI": 322463,
    "CRO": 56594, "CUB": 109884, "CYP": 9251, "CZE": 78867, "DEN": 43094, "DJI": 23200, "DMI": 751,
    "DOM": 48671, "ECU": 283561, "EGY": 1002450, "ELS": 21041, "EGU": 28051, "ERI": 117600, "EST": 45227,
    "ETH": 1104300, "FAO": 1393, "FIJ": 18274, "FIN": 338455, "FRA": 643801, "GAB": 267668, "GAM": 11295,
    "GEO": 69700, "GER": 357022, "GAH": 238535, "GRE": 131957, "GRN": 2166086, "GRA": 344, "GUA": 108889,
    "GUB": 36125, "GUI": 245857, "GUY": 214969, "HAI": 27750, "HON": 112492, "HKG": 1104, "HLS": 1,
    "HUN": 93028, "ICE": 103000, "RAJ": 3287263, "IND": 1904569, "PER": 1648195, "IRQ": 438317,
    "IRE": 70273, "ISR": 22072, "ITA": 301340, "JAM": 10991, "JAP": 377975, "JOR": 89342, "KAZ": 2724900,
    "KEN": 580367, "KIR": 811, "KOR": 100210, "NKO": 120538, "KOS": 10887, "KUW": 17818, "KYR": 199951,
    "LAO": 236800, "LAT": 64589, "LEB": 10452, "LES": 30355, "LIB": 111369, "LBA": 1759540, "LIC": 160,
    "LIT": 65300, "LUX": 2586, "MAC": 30, "FYR": 25713, "MAD": 587041, "MLW": 118484, "MAY": 330803,
    "MLD": 298, "MAL": 1240192, "MLT": 316, "MAR": 181, "MAU": 1030700, "MRT": 2040, "MEX": 1964375,
    "MIC": 702, "MLV": 33846, "MNC": 2, "MON": 1564116, "MNT": 13812, "MOR": 712550, "MOZ": 801590,
    "BRM": 676578, "NAM": 825615, "NAU": 21, "NEP": 147181, "HOL": 41865, "NZL": 268021, "NIC": 130373,
    "NGR": 1267000, "NIG": 923768, "NRY": 385207, "OMA": 309500, "PAK": 881913, "PAL": 6020, "PAN": 75417,
    "PAP": 462840, "PAR": 406752, "PRU": 1285216, "PHI": 300000, "POL": 312696, "POR": 92212, "QAT": 11586,
    "ROM": 238397, "SOV": 17098246, "RWA": 26338, "SAM": 2842, "SAO": 964, "SAU": 2149690, "SEN": 196722,
    "SEY": 459, "SIE": 71740, "SIN": 719, "SLO": 49035, "SLV": 20273, "SOL": 28896, "SOM": 637657,
    "SAF": 1221037, "SSU": 644329, "SPR": 505990, "SRI": 65610, "STK": 261, "STL": 539, "STV": 389,
    "SUD": 1217155, "SUR": 163820, "SWA": 17364, "SWE": 450295, "SWI": 41284, "SYR": 185180, "TAI": 36193,
    "TAJ": 143100, "TNZ": 945087, "SIA": 513120, "TOG": 56785, "TON": 747, "TRI": 5130, "TUN": 163610,
    "TUR": 783562, "TRK": 488100, "TUL": 26, "UGA": 241550, "UKR": 603550, "UAE": 83600, "ENG": 243610,
    "USA": 9833517, "URG": 176215, "UZB": 447400, "VAN": 12189, "VEN": 916445, "VIE": 331212, "YEM": 527968,
    "ZAM": 752612, "ZIM": 390757, "SER": 77474, "PAU": 459, "SMA": 61,
}

# Estados con superficie propia: (km2, restar del pais). Se restan los que ya cuentan dentro del area real del pais.
OVERRIDE = {
    1251: (61022, True),    # Svalbard (Noruega la incluye)
    1252: (16134, True),    # Tierra de Francisco Jose
    1253: (37000, True),    # Severnaya Zemlya
    1255: (38400, True),    # Islas de Nueva Siberia
    1256: (7600, True),     # Isla Wrangel
    1269: (3903, False),    # Georgias del Sur (el area del Reino Unido no las cuenta)
    1270: (7567, False),    # Kerguelen y Crozet (el area de Francia no las cuenta)
}

# Antartida (sin dueno): superficie aproximada de cada sector hasta el polo, incluyendo barreras de hielo (suma ~14,5 millones de km2).
ANTARCTIC_AREA = {
    1271: 1000000,  # Tierra de Coats
    1272: 1230000,  # Peninsula Antartica
    1273: 1250000,  # Tierra de O'Higgins
    1274: 1620000,  # Tierra de Marie Byrd
    1275: 450000,   # Dependencia de Ross
    1276: 2700000,  # Tierra de la Reina Maud
    1277: 2500000,  # Tierras de Enderby y Mac. Robertson
    1278: 2200000,  # Tierra de Wilkes
    1279: 432000,   # Tierra Adelia
    1280: 1100000,  # Tierras de Jorge V y Oates
}
ANTARCTIC = list(ANTARCTIC_AREA)


def read_states(classic=False):
    files = {}
    # Mapa completo: estados de MD con los nuestros encima. Mapa de MD (map=off): solo los de MD.
    dirs = (os.path.join(MD, "history", "states"),) if classic else (os.path.join(MD, "history", "states"), os.path.join(MOD, "history", "states"))
    for d in dirs:
        for f in glob.glob(os.path.join(d, "*.txt")):
            files[int(re.match(r"(\d+)", os.path.basename(f)).group(1))] = f
    states = {}
    for sid, f in files.items():
        t = open(f, encoding="utf-8", errors="ignore").read()
        t = re.sub(r"#[^\n]*", "", t)
        # Cuerpo de history = { ... } con profundidad de llaves
        m = re.search(r"\bhistory\s*=\s*\{", t)
        owner = None
        if m:
            i, depth, start = m.end(), 1, m.end()
            while depth and i < len(t):
                depth += (t[i] == "{") - (t[i] == "}")
                i += 1
            body = t[start:i - 1]
            # solo el nivel 1 y los bloques con fecha hasta el inicio (2000.1.1)
            lvl, buf, top = 0, "", []
            blocks = []
            j = 0
            cur = ""
            for ch in body:
                if ch == "{":
                    if lvl == 0:
                        head = cur.strip().split("\n")[-1].strip()
                        blocks.append(head)
                        cur = ""
                    lvl += 1
                    if lvl > 1:
                        cur += ch
                elif ch == "}":
                    lvl -= 1
                    if lvl > 0:
                        cur += ch
                    else:
                        blocks[-1] = (blocks[-1], cur)
                        cur = ""
                else:
                    if lvl == 0:
                        top.append(ch)
                    else:
                        cur += ch
            toptxt = "".join(top)
            mo = re.search(r"\bowner\s*=\s*([A-Za-z0-9_]+)", toptxt)
            if mo:
                owner = mo.group(1)
            for b in blocks:
                if not isinstance(b, tuple):
                    continue
                head, content = b
                md_ = re.match(r"(\d+)\.(\d+)\.(\d+)", head.replace("=", "").strip())
                if md_ and (int(md_.group(1)), int(md_.group(2)), int(md_.group(3))) <= (2000, 1, 1):
                    mo2 = re.search(r"\bowner\s*=\s*([A-Za-z0-9_]+)", content)
                    if mo2:
                        owner = mo2.group(1)
        pm = re.search(r"\bprovinces\s*=\s*\{([^}]*)\}", t)
        provs = [int(x) for x in pm.group(1).split()] if pm else []
        states[sid] = {"owner": owner, "provs": provs}
    return states


def pixel_counts(classic=False):
    base = MD if classic else MOD
    defs = {}
    for l in open(os.path.join(base, "map", "definition.csv"), encoding="utf-8", errors="ignore"):
        p = l.strip().split(";")
        if len(p) >= 5 and p[0].isdigit():
            defs[(int(p[1]), int(p[2]), int(p[3]))] = int(p[0])
    im = np.array(Image.open(os.path.join(base, "map", "provinces.bmp")).convert("RGB"))
    h, w, _ = im.shape
    key = (im[:, :, 0].astype(np.int64) << 16) | (im[:, :, 1].astype(np.int64) << 8) | im[:, :, 2].astype(np.int64)
    cnt, xmin, xmax = {}, {}, {}
    ukeys, inv, counts = np.unique(key, return_inverse=True, return_counts=True)
    for k, c in zip(ukeys, counts):
        rgb = (int(k >> 16) & 255, int(k >> 8) & 255, int(k) & 255)
        if rgb in defs:
            cnt[defs[rgb]] = int(c)
    # ancho en columnas de cada provincia (para la Antartida)
    cols = np.arange(w)[None, :].repeat(h, axis=0)
    for k in ukeys:
        pass
    return cnt, key, w, h, defs


def main():
    # Dos tablas: la del mapa completo (Artico y Antartida, map=on) y la del mapa de MD (map=off, sin esos estados).
    # El juego elige una al empezar segun mdr_map_full (mdr_state_area.txt).
    for classic in (False, True):
        build(classic)


def build(classic):
    report = "--report" in sys.argv
    states = read_states(classic)
    cnt, key, w, h, defs = pixel_counts(classic)
    rgb_of = {v: k for k, v in defs.items()}
    name = "mdr_state_area_data_classic" if classic else "mdr_state_area_data"
    out = os.path.join(os.path.dirname(OUT), name + ".txt")
    antarctic = [] if classic else ANTARCTIC
    override = {} if classic else OVERRIDE

    area = {}
    if not classic:
        area.update(ANTARCTIC_AREA)
        for sid, (a, _) in OVERRIDE.items():
            area[sid] = a

    # Resto: reparto por pixeles dentro de cada pais real
    groups = {}
    unknown = {}
    for sid, s in states.items():
        if sid in area:
            continue
        tag = s["owner"]
        g = GROUP.get(tag, tag)
        if g not in AREA:
            unknown.setdefault(tag, []).append(sid)
            continue
        groups.setdefault(g, []).append(sid)
    for g, sids in groups.items():
        total = AREA[g]
        for sid, (a, sub) in override.items():
            if sub and states[sid]["owner"] is not None and GROUP.get(states[sid]["owner"], states[sid]["owner"]) == g:
                total -= a
        px = {sid: sum(cnt.get(p, 0) for p in states[sid]["provs"]) for sid in sids}
        tp = sum(px.values()) or 1
        for sid in sids:
            area[sid] = total * px[sid] / tp
    # Dueños sin dato: km2 por pixel medio de los demas (el mapa no es regular, es una estimacion)
    if unknown:
        tot_a = sum(area[s] for s in area if s not in antarctic)
        tot_p = sum(sum(cnt.get(p, 0) for p in states[s]["provs"]) for s in area if s not in antarctic)
        kpp = tot_a / tot_p
        for tag, sids in unknown.items():
            for sid in sids:
                area[sid] = kpp * sum(cnt.get(p, 0) for p in states[sid]["provs"])

    for sid in states:
        if sid not in area:
            area[sid] = 0
    # Un valor positivo en cada estado (los estados sin tierra no existen, pero asi no queda en 0)
    ids = sorted(states)
    if report or unknown:
        if unknown:
            print("SIN DATO:", {t: len(v) for t, v in unknown.items()}, {t: v[:6] for t, v in unknown.items()})
        print("[%s] estados:" % name, len(ids), "total km2:", round(sum(area.values())))
        tops = sorted(area.items(), key=lambda x: -x[1])[:15]
        print("mayores:", [(i, round(a)) for i, a in tops])
        small = [(i, round(a, 1)) for i, a in sorted(area.items(), key=lambda x: x[1])[:15]]
        print("menores:", small)
        if antarctic:
            print("antartida:", {s: round(area[s]) for s in antarctic})

    lines = ["# Generated by herramientas/make_state_area.py. Do not edit by hand.",
             "# Real area of every state: mdr_area_k in thousands of km2 (3 decimals = exact km2), mdr_area_m in millions, mdr_area_km2 whole km2. Loaded once at game start.",
             "%s = {" % name]
    for sid in ids:
        k = round(area[sid]) / 1000.0
        if k <= 0:
            k = 0.001
        # k: thousands of km2; m: millions (text of the big ones); km2: whole km2 (only up to 2 million, the variable limit)
        km2 = round(area[sid]) if round(area[sid]) <= 2000000 else 0
        lines.append("\t%d = { set_variable = { mdr_area_k = %.3f } set_variable = { mdr_area_m = %.3f } set_variable = { mdr_area_km2 = %d } }" % (sid, k, k / 1000.0, km2))
    lines.append("}")
    if not report:
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines) + "\n")
        print("escrito", out, len(ids), "estados")


if __name__ == "__main__":
    main()
