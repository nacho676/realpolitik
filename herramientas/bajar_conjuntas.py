"""Moves the shared branches of Millennium Dawn that would sit on top of our branches of the generic tree (make_generico.py, PLACE).

Copies five files of Millennium Dawn with one more `offset` in their first focus, only for the generic tree; the script stops if that focus changed.
Millennium Dawn's own offsets add up with ours (the Gulf branch already has +5 rows for Jordan, Yemen and Morocco).
    python herramientas/bajar_conjuntas.py      (actualizar_arboles.ps1 calls it; run it after every Millennium Dawn update)"""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC, DST = ROOT.parent / "Millennium-Dawn-2.0.3/common/national_focus", ROOT / "common/national_focus"
# file: first focus, its x and y in Millennium Dawn, columns and rows to add
MOVE = {
    "06_AfricanUnion_shared.txt": ("AFRICAN_UNION_shared_focus", 4, 9, 0, 11),
    "06_MERCOSUR_shared.txt": ("BRA_americas_unity", 0, 8, 0, 12),
    "gulf_shared.txt": ("GCC_the_gcc", 32, 9, 0, 5),
    "06_czehcoslavakia_shared.txt": ("CZE_SLO_open_political_court", 57, 20, 15, 0),      # Slovakia: right of everything, it also covered demography
    "03_benelux_shared.txt": ("BNL_benelux_union_treaty", 60, 0, 7, 0),                   # Belgium and Luxembourg: the same
}


def main():
    for name, (focus, x, y, dx, dy) in MOVE.items():
        raw = (SRC / name).read_bytes()
        t = raw.decode("utf-8")
        a = t.index(f"\tid = {focus}\n")
        old = f"\tx = {x}\n\ty = {y}\n"
        b = t.index(old, a) + len(old)
        assert "relative_position_id" not in t[a:b] and "\n}" not in t[a:b], (name, "its first focus changed")
        line = f"\toffset = {{ x = {dx} y = {dy} trigger = {{ has_focus_tree = generic_focus }} }} # Realpolitik: clear of our branches (bajar_conjuntas.py)\n"
        (DST / name).write_bytes((t[:b] + line + t[b:]).encode("utf-8"))
        print(f"{name}: {focus} +{dx} columns, +{dy} rows; Millennium Dawn's file {hashlib.md5(raw).hexdigest()}")


if __name__ == "__main__":
    main()
