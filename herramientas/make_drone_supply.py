#!/usr/bin/env python3
"""Drone research of 2005, 2025 and 2045 also lowers supply use.

Writes common/technologies/infantry.txt as a copy of Millennium Dawn's file that only adds one
supply_consumption_factor line to land_drone_equipment_tech_2, _4 and _6. Always built from MD's file, so it can be
run again. Run it after every Millennium Dawn update.

Usage: python herramientas/make_drone_supply.py [path to Millennium-Dawn folder]
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(HERE)
MD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(MOD), "Millennium-Dawn-2.0.3")
FILE = os.path.join("common", "technologies", "infantry.txt")
BONUS = {
    "land_drone_equipment_tech_2": "-0.013",  # 2005
    "land_drone_equipment_4": "-0.017",  # 2025
    "land_drone_equipment_6": "-0.023",  # 2045
}

with open(os.path.join(MD, FILE), encoding="utf-8-sig", newline="") as f:
    text = f.read()
nl = "\r\n" if "\r\n" in text else "\n"
for tech, value in BONUS.items():
    blocks = list(re.finditer(r"^\t%s = \{.*?^\t\}" % tech, text, re.M | re.S))
    if len(blocks) != 1 or "supply_consumption_factor" in blocks[0].group(0):
        sys.exit("unexpected block " + tech)
    block, n = re.subn(r"^\t\tresearch_cost\b", lambda m: "\t\tsupply_consumption_factor = %s%s%s" % (value, nl, m.group(0)),
                       blocks[0].group(0), count=1, flags=re.M)
    if n != 1:
        sys.exit("no research_cost in " + tech)
    text = text[:blocks[0].start()] + block + text[blocks[0].end():]
with open(os.path.join(MOD, FILE), "w", encoding="utf-8", newline="") as f:
    f.write(text)
print("wrote", FILE, "with", len(BONUS), "bonuses")
