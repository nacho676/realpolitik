"""Writes herramientas/mnc_iconos_prompts.md: one ChatGPT prompt per sheet of company icons (16 per sheet, 4x4),
in the same order that mnc_iconos_desde_png.py cuts them. Run: python herramientas/mnc_iconos_prompts.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_mnc import COMPANIES

# id -> (motif, brand colours). Scenes, not logos.
M = {
 "exxonmobil": ("offshore oil platform at sea", "red and blue"), "shell": ("coastal refinery with a yellow shell-shaped tank", "yellow and red"),
 "bp": ("wellhead pumping at sunrise", "green and yellow"), "total": ("oil tanker at a terminal", "red, blue and white"),
 "chevron": ("refinery towers with a flare", "blue and red"), "eni": ("gas pipeline compressor station with a flame", "yellow and black"),
 "repsol": ("fuel storage tanks", "orange and red"), "lukoil": ("Siberian oil derricks in snow", "red and white"),
 "bhp": ("open-pit iron ore mine with trucks", "orange and grey"), "riotinto": ("red desert mine with a haul truck", "red and grey"),
 "angloamerican": ("gold mine headframe tower", "gold and dark blue"), "glencore": ("ore piles loaded on a bulk carrier", "green and grey"),
 "freeport": ("terraced copper pit mine", "copper and brown"), "cogema": ("yellow drums of uranium yellowcake", "yellow and blue"),
 "cameco": ("uranium mill in a forest", "green and yellow"), "cargill": ("grain silos and a combine", "green and gold"),
 "nestle": ("coffee beans and a cocoa pod", "brown and red"), "unilever": ("soap bars, tea box and detergent bottle", "blue and white"),
 "cocacola": ("glass bottles on a crate", "red and white"), "toyota": ("car assembly line with a red hatchback", "red and silver"),
 "volkswagen": ("blue compact car on a conveyor", "blue and white"), "gm": ("pickup truck at a plant", "blue and grey"),
 "siemens": ("gas turbine and power grid", "teal and grey"), "walmart": ("big-box store with a shopping cart", "blue and yellow"),
 "intel": ("silicon wafer and a processor chip", "blue and silver"), "samsung": ("smartphone, memory chip and fab", "blue and white"),
 "foxconn": ("huge electronics assembly hall", "orange and grey"), "nokia": ("classic blue handset and a cell tower", "blue and white"),
 "petrochina": ("pipeline and refinery with a red flag", "red and yellow"), "gazprom": ("gas pipeline with a blue flame", "blue and white"),
 "aramco": ("desert oil plant at dusk", "teal and sand"), "petrobras": ("deep-sea platform off a green coast", "green and yellow"),
 "equinor": ("North Sea platform in rough water", "red and blue"), "rosatom": ("nuclear plant cooling towers", "blue and white"),
 "kazatomprom": ("steppe uranium mine with a drilling rig", "blue and gold"), "northern_re": ("rare earth magnets and grey ore", "red and silver"),
 "lynas": ("rare earth processing plant", "orange and grey"), "albemarle": ("lithium brine pools in the desert", "turquoise and white"),
 "sqm": ("salt flat with lithium and nitrate piles", "white and blue"), "adm": ("soybean and corn silos with a river barge", "green and brown"),
 "syngenta": ("seed packets, crop field and sprayer", "green and blue"), "tata": ("steel mill and a small car", "blue and grey"),
 "byd": ("electric car and battery pack", "red and silver"), "catl": ("battery cell factory with cells stacked", "blue and grey"),
 "tesla": ("electric sedan at a charging station", "red and black"), "boeing": ("airliner in a hangar", "blue and white"),
 "airbus": ("airliner on a final assembly line", "blue and white"), "huawei": ("telecom tower and a smartphone", "red and black"),
 "microsoft": ("server racks and a four-pane window", "multicolour"), "apple": ("laptop and a phone on a clean desk", "silver and white"),
 "google": ("data centre with a search magnifier", "multicolour"), "meta": ("headset and a network of linked nodes", "blue and white"),
 "amazon": ("warehouse with parcels and a delivery van", "orange and dark blue"), "tsmc": ("semiconductor fab cleanroom with wafers", "red and grey"),
 "asml": ("lithography machine in a cleanroom", "blue and white"), "maersk": ("container ship stacked with blue boxes", "light blue and white"),
 "cosco": ("container terminal with gantry cranes", "blue and red"), "pfizer": ("blue pill bottle and syringe", "blue and white"),
 "astrazeneca": ("pharma lab flasks and tablets", "purple and gold"), "moderna": ("vaccine vials in a cold box", "red and white"),
 "sinovac": ("vaccine vials on a production line", "red and white"),
}
STYLE = ("Isometric 3D game illustration, soft volume and shading like a strategy-game icon, one object cluster per tile, "
         "transparent background, no text, no letters, no real logos, no glossy highlights, each tile separated by clear empty space, "
         "all tiles the same size on a 4x4 grid.")
out = ["# Company icons for the multinationals (ChatGPT)", "",
       "Style: " + STYLE, "",
       "Send one prompt per sheet; save as `mnc_hoja_1.png`, `mnc_hoja_2.png`... Then run "
       "`python herramientas/mnc_iconos_desde_png.py hoja1.png hoja2.png ...`.", ""]
ids = [c[0] for c in COMPANIES]
for n in range(0, len(ids), 16):
    chunk = ids[n:n + 16]
    out += [f"## Sheet {n // 16 + 1} ({len(chunk)} tiles, left to right, top to bottom)", ""]
    for i, cid in enumerate(chunk, 1):
        mo, col = M[cid]
        out.append(f"{i}. `{cid}`: {mo}; colours {col}.")
    out += ["", "Prompt: " + STYLE + " Tiles in order: " + "; ".join(f"{i}) {M[c][0]} ({M[c][1]})" for i, c in enumerate(chunk, 1)) + ".", ""]
Path(__file__).with_name("mnc_iconos_prompts.md").write_text("\n".join(out), encoding="utf-8")
print(len(ids), "companies,", -(-len(ids) // 16), "sheets")
