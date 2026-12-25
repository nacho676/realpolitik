"""MERCOSUR law list drawn like Millennium Dawn's "European Union Law List" (used by make_mercosur.py).

Millennium Dawn's button is a web_link to a PNG, shown by the game's own browser window. Ours works the same way: this script only
draws the picture (docs/leyes_mercosur_es.png and _en.png), which has to be online in the repository (LINK in make_mercosur.py).
Positions and lines come from the law table (mercosur_data.py); the drawing itself is shared with the other organisations (org_mapa.py).
"""
import math
from pathlib import Path

import org_mapa
from mercosur_data import LAWS

CAT = {  # pastel, colour name and what it is, in the words of the original legend
    "INS": ((204, 222, 238), ("Azul", "Blue"), ("Instituciones del MERCOSUR", "Institutions of MERCOSUR")),
    "INF": ((206, 192, 214), ("Violeta", "Purple"), ("Energía e infra- estructura", "Energy and infra- structure")),
    "COM": ((186, 217, 186), ("Verde", "Green"), ("Leyes comerciales", "Trade Laws")),
    "DEF": ((238, 190, 184), ("Rojo", "Red"), ("Políticas de defensa", "Defense Policies")),
    "FIN": ((242, 231, 184), ("Amarillo", "Yellow"), ("Moneda y finanzas", "Money and Finance")),
    "CIU": ((240, 212, 176), ("Naranja", "Orange"), ("Ciudadanía y sociedad", "Citizenship and Society")),
}
NOTE = (("Lista de leyes del MERCOSUR",
         ["El diagrama muestra todas las leyes posibles del MERCOSUR: hacia dónde llevan y cuáles hay que aprobar antes de poder proponerlas.",
          "Línea entera: hace falta. Línea cortada: alcanza con una de las que llegan así. Borde rojo: no convive con otra ley. Se proponen en la pestaña Consejo."]),
        ("MERCOSUR Law List",
         ["The diagram represents all of MERCOSUR's possible laws. It shows what they flow into and what laws must be passed before they can be proposed.",
          "Solid line: required. Dashed line: any one of those arriving like this is enough. Red border: cannot coexist with another law. Propose them in the Council tab."]))
# The bloc's emblem: four stars of the Southern Cross over a green horizon (also used by make_mercosur.py).
STARS = [(0.455, 0.175), (0.36, 0.285), (0.565, 0.245), (0.49, 0.48)]


def flag(fw, fh):
    from PIL import Image, ImageDraw, ImageFont
    S = 8
    fl = Image.new("RGBA", (fw * S, fh * S), (250, 251, 252, 255))
    fd = ImageDraw.Draw(fl)
    for sx, sy in STARS:
        cx, cy, r = (0.5 + (sx - 0.465)) * fw * S, (0.03 + sy * 1.0) * fh * S, 0.066 * fh * S * 1.15
        fd.polygon([(cx + (r if k % 2 == 0 else r * 0.3) * math.cos(math.pi / 4 * k - math.pi / 2), cy + (r if k % 2 == 0 else r * 0.3) * math.sin(math.pi / 4 * k - math.pi / 2)) for k in range(8)], fill=(28, 62, 142))
    R = 2.1 * fw * S
    fd.arc([fw * S * 0.62 - R, 0.60 * fh * S, fw * S * 0.62 + R, 0.60 * fh * S + 2 * R], 180, 360, fill=(36, 150, 66), width=int(0.028 * fh * S))
    fd.text((fw * S / 2, 0.83 * fh * S), "MERCOSUR", font=ImageFont.truetype("arial.ttf", 20 * S), fill=(28, 62, 142), anchor="mm")
    return fl


MAP = org_mapa.build(LAWS, CAT, NOTE, Path(__file__).with_suffix(".json"), flag)
draw, CROSSINGS = MAP.draw, MAP.CROSSINGS

if __name__ == "__main__":
    print("crossings", CROSSINGS)
