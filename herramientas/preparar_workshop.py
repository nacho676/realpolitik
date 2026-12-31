"""Builds a clean copy of the mod to upload to Steam Workshop: python herramientas/preparar_workshop.py [destination]

Default destination: mod/Realpolitik_Workshop plus mod/Realpolitik_Workshop.mod. Only what is listed here is copied.
It only replaces a folder it made itself, and keeps the remote_file_id that the launcher writes after the first upload.
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEST = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT.parent / "Realpolitik_Workshop"
LAUNCHER = DEST.parent / (DEST.name + ".mod")
MARK = ".built_by_preparar_workshop"

FOLDERS = ["common", "events", "gfx", "history", "interface", "localisation", "map", "music"]
FILES = ["descriptor.mod", "thumbnail.png", "SETTINGS.txt", "SETTINGS_APPLY.bat", "CREDITOS_MUSICA.txt", "herramientas/settings_apply.ps1"]
# Epic Graphics textures (another author, no permission): same as .gitignore
BANNED = ["map/terrain/border_country_0.dds", "map/terrain/citylights_rgb_snowmask_a_*.dds"]
JUNK = shutil.ignore_patterns("__pycache__", "*.pyc", "*.log", "*.bak", "*.orig", "*.psd", "desktop.ini", "Thumbs.db")

stash = ROOT / "herramientas" / "map_stash"
if stash.exists() and any(p.is_file() for p in stash.rglob("*")):
    sys.exit("ERROR: herramientas/map_stash has files (map=off). Set map=on, run SETTINGS_APPLY.bat and try again.")
settings = (ROOT / "SETTINGS.txt").read_text(encoding="utf-8-sig")
for name, value in (("globe", "on"), ("map", "on"), ("performance", "off")):
    if not re.search(rf"(?m)^{name}={value}\b", settings):
        print(f"WARNING: SETTINGS.txt does not say {name}={value}; subscribers would get your setting.")

# remote_file_id: from the last upload (staging) or from the repository's descriptor
item = None
for f in (DEST / "descriptor.mod", LAUNCHER, ROOT / "descriptor.mod"):
    if f.exists() and (m := re.search(r'(?m)^remote_file_id\s*=\s*"(\d+)"', f.read_text(encoding="utf-8"))):
        item = m.group(1)
        break

if DEST == ROOT or DEST in ROOT.parents or ROOT in DEST.parents:
    sys.exit("ERROR: the destination cannot be the mod folder, inside it or above it.")
if DEST.exists():
    if not (DEST / MARK).exists() and any(DEST.iterdir()):
        sys.exit(f"ERROR: {DEST} exists and was not made by this script.")
    shutil.rmtree(DEST)
DEST.mkdir(parents=True)
(DEST / MARK).write_text("Rebuilt from scratch by herramientas/preparar_workshop.py\n", encoding="utf-8")

for d in FOLDERS:
    shutil.copytree(ROOT / d, DEST / d, ignore=JUNK)
for f in FILES:
    (DEST / f).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / f, DEST / f)
for pattern in BANNED:
    for p in DEST.glob(pattern):
        p.unlink()

desc = (ROOT / "descriptor.mod").read_text(encoding="utf-8")
desc = re.sub(r'(?m)^(path|remote_file_id)\s*=.*\n?', "", desc).rstrip("\n") + "\n"
if item:
    desc += f'remote_file_id="{item}"\n'
(DEST / "descriptor.mod").write_text(desc, encoding="utf-8", newline="\n")
LAUNCHER.write_text(desc + f'path="mod/{DEST.name}"\n', encoding="utf-8", newline="\n")

files = [p for p in DEST.rglob("*") if p.is_file()]
print(f"{DEST}: {len(files)} files, {sum(p.stat().st_size for p in files) / 1e6:.0f} MB")
print(f"Launcher file: {LAUNCHER}" + (f" (Workshop item {item})" if item else ""))
