# Cuts the 2-drawing sheet (herramientas/proyectos_png/proyectos.png: left = rare earth labs, right = uranium mining)
# into 206x106 DDS for the special-project icons and writes interface/mdr_projects.gfx. Run from the mod folder.
import struct, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
a = np.array(Image.open('herramientas/proyectos_png/proyectos.png').convert('RGBA'))
a[..., 3] = np.where(a[..., 3] < 90, 0, a[..., 3])
col = ndi.uniform_filter1d((a[..., 3] > 0).sum(0).astype(float), 25)
mid = a.shape[1] // 2; cut = mid - 200 + int(np.argmin(col[mid - 200:mid + 200]))
def dds(img, path):
    w, h = img.size
    px = np.array(img)[..., [2, 1, 0, 3]].tobytes()
    hd = b'DDS ' + struct.pack('<7I', 124, 0x100F, h, w, w * 4, 0, 0) + b'\0' * 44
    hd += struct.pack('<2I4s5I', 32, 0x41, b'\0\0\0\0', 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack('<5I', 0x1000, 0, 0, 0, 0)
    open(path, 'wb').write(hd + px)
lines = ['spriteTypes = {']
for name, part in (('rare_earth_labs', a[:, :cut]), ('uranium_labs', a[:, cut:])):
    c = Image.fromarray(part); c = c.crop(c.getbbox())
    s = min(202 / c.width, 102 / c.height)
    c = c.resize((round(c.width * s), round(c.height * s)), Image.LANCZOS)
    rgb = c.convert('RGB').filter(ImageFilter.UnsharpMask(radius=0.8, percent=60, threshold=2))
    c = Image.merge('RGBA', (*rgb.split(), c.getchannel('A')))
    o = Image.new('RGBA', (206, 106)); o.alpha_composite(c, ((206 - c.width) // 2, (106 - c.height) // 2))
    dds(o, f'gfx/interface/special_project/project_icons/mdr/sp_mdr_{name}.dds')
    bg = Image.new('RGBA', (206, 106), (40, 40, 44, 255)); bg.alpha_composite(o)
    bg.resize((412, 212), Image.NEAREST).save(f'herramientas/proyectos_png/prev_{name}.png')
    lines.append(f'\tspriteType = {{ name = "GFX_sp_mdr_{name}" texturefile = "gfx/interface/special_project/project_icons/mdr/sp_mdr_{name}.dds" }}')
lines.append('}')
open('interface/mdr_projects.gfx', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('ok', cut)
