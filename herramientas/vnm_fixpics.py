"""Replace idea picture names in herramientas/vnm_ramas/*.py: python herramientas/vnm_fixpics.py old=new ..."""
import sys
from pathlib import Path
m = dict(a.split("=", 1) for a in sys.argv[1:])
for p in Path(__file__).resolve().parent.joinpath("vnm_ramas").glob("*.py"):
    L = p.read_text(encoding="utf-8").split("\n"); ch = False
    for i, l in enumerate(L):
        if l.startswith("idea_def("):
            for a, b in m.items():
                if f', "{a}",' in l:
                    L[i] = l = l.replace(f', "{a}",', f', "{b}",'); ch = True
    if ch:
        p.write_text("\n".join(L), encoding="utf-8", newline="\n")
