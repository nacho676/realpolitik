"""Builds a clean copy of the mod to upload to Steam Workshop: python herramientas/preparar_workshop.py [destination]

Default destination: mod/Realpolitik_Workshop plus mod/Realpolitik_Workshop.mod. Only what is listed here is copied.
Next to it goes the optional "No Globe" add-on, Realpolitik_No_Globe (sources in herramientas/no_globe). Its constants.fxh
comes from this repository every time, so upload both together. --no-globe builds only the add-on.
It only replaces a folder it made itself, and keeps the remote_file_id that the launcher writes after the first upload.
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ONLY_ADDON = "--no-globe" in sys.argv
args = [a for a in sys.argv[1:] if a != "--no-globe"]
DEST = Path(args[0]).resolve() if args else ROOT.parent / "Realpolitik_Workshop"
ADDON, ADDON_SRC = DEST.parent / "Realpolitik_No_Globe", ROOT / "herramientas" / "no_globe"
MARK = ".built_by_preparar_workshop"

FOLDERS = ["common", "events", "gfx", "history", "interface", "localisation", "map", "music"]
FILES = ["descriptor.mod", "thumbnail.png", "SETTINGS.txt", "SETTINGS_APPLY.bat", "CREDITOS_MUSICA.txt", "herramientas/settings_apply.ps1"]
# Epic Graphics textures (another author, no permission): same as .gitignore
BANNED = ["map/terrain/border_country_0.dds", "map/terrain/citylights_rgb_snowmask_a_*.dds"]
JUNK = shutil.ignore_patterns("__pycache__", "*.pyc", "*.log", "*.bak", "*.orig", "*.psd", "desktop.ini", "Thumbs.db")



def start(dest, source):
    """Empties a folder this script made and returns its Workshop id: from the last upload or from the source descriptor."""
    if dest == ROOT or dest in ROOT.parents or ROOT in dest.parents:
        sys.exit("ERROR: the destination cannot be the mod folder, inside it or above it.")
    item = None
    for f in (dest / "descriptor.mod", dest.parent / (dest.name + ".mod"), source):
        if f.exists() and (m := re.search(r'(?m)^remote_file_id\s*=\s*"(\d+)"', f.read_text(encoding="utf-8"))):
            item = m.group(1)
            break
    if dest.exists():
        if not (dest / MARK).exists() and any(dest.iterdir()):
            sys.exit(f"ERROR: {dest} exists and was not made by this script.")
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    (dest / MARK).write_text("Rebuilt from scratch by herramientas/preparar_workshop.py\n", encoding="utf-8")
    return item


def finish(dest, desc, item):
    """Writes descriptor.mod and the launcher's .mod file."""
    desc = re.sub(r'(?m)^(path|remote_file_id)\s*=.*\n?', "", desc).rstrip("\n") + "\n"
    if item:
        desc += f'remote_file_id="{item}"\n'
    launcher = dest.parent / (dest.name + ".mod")
    (dest / "descriptor.mod").write_text(desc, encoding="utf-8", newline="\n")
    launcher.write_text(desc + f'path="mod/{dest.name}"\n', encoding="utf-8", newline="\n")
    files = [p for p in dest.rglob("*") if p.is_file()]
    print(f"{dest}: {len(files)} files, {sum(p.stat().st_size for p in files) / 1e6:.1f} MB")
    print(f"Launcher file: {launcher}" + (f" (Workshop item {item})" if item else " (not uploaded yet)"))


def build_main():
    stash = ROOT / "herramientas" / "map_stash"
    if stash.exists() and any(p.is_file() for p in stash.rglob("*")):
        sys.exit("ERROR: herramientas/map_stash has files (map=off). Set map=on, run SETTINGS_APPLY.bat and try again.")
    item = start(DEST, ROOT / "descriptor.mod")
    for d in FOLDERS:
        shutil.copytree(ROOT / d, DEST / d, ignore=JUNK)
    for f in FILES:
        (DEST / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / f, DEST / f)
    for pattern in BANNED:
        for p in DEST.glob(pattern):
            p.unlink()
    finish(DEST, (ROOT / "descriptor.mod").read_text(encoding="utf-8"), item)


def build_addon():
    version = re.search(r'(?m)^version="([^"]+)"', (ROOT / "descriptor.mod").read_text(encoding="utf-8")).group(1)
    fxh = (ROOT / "gfx" / "FX" / "constants.fxh").read_bytes()
    fxh, n = re.subn(rb"(static const float MDR_GLOBE_ON = )[01]\.0f;", rb"\g<1>0.0f;", fxh)
    if n != 1:
        sys.exit("ERROR: MDR_GLOBE_ON not found once in gfx/FX/constants.fxh.")
    item = start(ADDON, ADDON_SRC / "descriptor.mod")
    (ADDON / "gfx" / "FX").mkdir(parents=True)
    (ADDON / "gfx" / "FX" / "constants.fxh").write_bytes(fxh)
    (ADDON / "common" / "defines").mkdir(parents=True)
    shutil.copy2(ADDON_SRC / "zzz_mdr_no_globe.lua", ADDON / "common" / "defines")
    shutil.copy2(ADDON_SRC / "thumbnail.png", ADDON)
    readme = (ADDON_SRC / "README.txt").read_text(encoding="utf-8").replace("{VERSION}", version)
    (ADDON / "README.txt").write_text(readme, encoding="utf-8", newline="\r\n")
    finish(ADDON, (ADDON_SRC / "descriptor.mod").read_text(encoding="utf-8").replace("{VERSION}", version), item)


settings = (ROOT / "SETTINGS.txt").read_text(encoding="utf-8-sig")
for name, value in (("globe", "on"), ("map", "on"), ("performance", "off")):
    if not re.search(rf"(?m)^{name}={value}\b", settings):
        print(f"WARNING: SETTINGS.txt does not say {name}={value}; subscribers would get your setting.")
if not ONLY_ADDON:
    build_main()
build_addon()
