"""Replace focus icon names in herramientas/vnm_ramas/*.py: python herramientas/vnm_fixicons.py old=new old2=new2 ..."""
import sys, re
from pathlib import Path
m = dict(a.split("=", 1) for a in sys.argv[1:])
for p in Path(__file__).resolve().parent.joinpath("vnm_ramas").glob("*.py"):
    t = p.read_text(encoding="utf-8"); o = t
    for a, b in m.items():
        t = re.sub(r'(f\("[A-Za-z0-9]+", \[\[?[^\n]*?\], [0-9]+, )"' + re.escape(a) + '"', lambda x: x.group(1) + '"' + b + '"', t)
    if t != o:
        p.write_text(t, encoding="utf-8", newline="\n")
