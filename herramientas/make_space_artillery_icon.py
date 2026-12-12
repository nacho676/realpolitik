# Converts the ChatGPT art (herramientas/arte/space_artillery_equipment_1.png) to the 144x68 equipment icon DDS.
import os
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
src = Image.open(os.path.join(here, "arte", "space_artillery_equipment_1.png")).convert("RGBA")
W, H = 144, 68
# center-crop to the 144:68 ratio without distortion, then resample
tw = min(src.width, round(src.height * W / H))
th = round(tw * H / W)
x, y = (src.width - tw) // 2, (src.height - th) // 2
im = src.crop((x, y, x + tw, y + th)).resize((W, H), Image.LANCZOS)
out = os.path.join(here, "..", "gfx", "interface", "mdr", "equipment")
os.makedirs(out, exist_ok=True)
im.save(os.path.join(out, "mdr_space_artillery_equipment_1.dds"), format="DDS")
print("ok", src.size)
