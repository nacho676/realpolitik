# Copies the history of the countries that start with rare earth or uranium mines from Millennium Dawn and adds the completed
# laboratories project(s), as MD does for microchips (a script cannot complete a project without a popup). Run after each MD update.
# The copies keep MD's text byte for byte; only the project lines are inserted after the first complete_special_project of the 2000.1.1 block (or the block header).
import glob, os, re, sys
MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(MOD), "Millennium-Dawn-2.0.3")
RARE = "\tcomplete_special_project = sp:sp_mdr_rare_earth_labs"
URAN = "\tcomplete_special_project = sp:sp_mdr_uranium_labs"
TAGS = {"RAJ": (1, 1), "MAY": (1, 0), "CHI": (1, 1), "SOV": (1, 1), "USA": (1, 1), "BRA": (1, 1), "SRI": (1, 0), "SIA": (1, 0),
        "VIE": (1, 0), "KAZ": (1, 1), "AST": (1, 1), "CAN": (1, 1), "NGR": (0, 1), "NAM": (0, 1), "UZB": (0, 1), "SAF": (1, 1),
        "UKR": (0, 1), "CZE": (0, 1), "ROM": (0, 1), "PAK": (0, 1)}
for tag, (rare, uran) in TAGS.items():
    src = glob.glob(os.path.join(MD, "history", "countries", tag + " - *.txt"))[0]
    raw = open(src, "rb").read()
    text = raw.decode("utf-8-sig") if raw[:3] == b"\xef\xbb\xbf" else raw.decode("utf-8")
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.split(nl)
    add = ([RARE] if rare else []) + ([URAN] if uran else [])
    i = next((k for k, l in enumerate(lines) if re.match(r"^\tcomplete_special_project", l)), None)
    if i is None:
        i = next(k for k, l in enumerate(lines) if re.match(r"^2000\.1\.1\s*=\s*\{", l))
    lines[i + 1:i + 1] = add
    out = os.path.join(MOD, "history", "countries", os.path.basename(src))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "wb").write((b"\xef\xbb\xbf" if raw[:3] == b"\xef\xbb\xbf" else b"") + nl.join(lines).encode("utf-8"))
    print(tag, os.path.basename(src), "line", i + 1)
