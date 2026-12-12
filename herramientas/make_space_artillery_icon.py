# Converts the transparent ChatGPT art (herramientas/arte/space_artillery_equipment_1.png) to the 144x68 equipment icon DDS.
import os
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
src = Image.open(os.path.join(here, "arte", "space_artillery_equipment_1.png")).convert("RGBA")
W, H = 144, 68
bbox = src.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
src = src.crop(bbox)
# fit inside the icon without distortion (2px margin), resample premultiplied to avoid dark/white halos
s = min((W - 4) / src.width, (H - 4) / src.height)
nw, nh = max(1, round(src.width * s)), max(1, round(src.height * s))
pm = src.convert("RGBa")
small = pm.resize((nw, nh), Image.LANCZOS).convert("RGBA")
im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
im.paste(small, ((W - nw) // 2, (H - nh) // 2))
out = os.path.join(here, "..", "gfx", "interface", "mdr", "equipment")
os.makedirs(out, exist_ok=True)
im.save(os.path.join(out, "mdr_space_artillery_equipment_1.dds"), format="DDS")
print("ok", src.size, im.size)
