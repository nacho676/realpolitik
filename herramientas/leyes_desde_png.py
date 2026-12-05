# Cuts the law-icon sheet into 60x68 idea pictures (DDS BGRA) and writes interface/mdr_laws.gfx.
# usage: python herramientas/leyes_desde_png.py <sheet.png> <prefix_list>  (rows 5,4,4; any 2nd arg = set 2: rows 4,4,5)
import sys, struct, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
SRC = sys.argv[1]
ROWS = [('media',5),('assembly',4),('ngo',4)] if len(sys.argv)<3 else [('union',4),('spy',4),('retire',5)]
GFX = 'interface/mdr_laws.gfx' if len(sys.argv)<3 else 'interface/mdr_laws2.gfx'
im = Image.open(SRC).convert('RGBA'); a = np.array(im)
a[...,3] = np.where(a[...,3] < 90, 0, a[...,3])
lab = ndi.label(ndi.binary_dilation(a[...,3] > 0, iterations=6))[0]
objs = [(s, ndi.find_objects(lab)[i]) for i, s in enumerate(ndi.sum(a[...,3] > 0, lab, range(1, lab.max()+1)))]
objs = [(s, sl) for s, sl in objs if s > 4000]
assert len(objs) == 13, len(objs)
boxes = sorted([(sl[0].start, sl[0].stop, sl[1].start, sl[1].stop) for s, sl in objs])
rows, k = [], 0
for name, n in ROWS:
    r = sorted(boxes[k:k+n], key=lambda b: b[2]); k += n; rows.append((name, r))
def dds(img, path):
    w, h = img.size
    px = np.array(img)[..., [2,1,0,3]].tobytes()
    hd = b'DDS ' + struct.pack('<7I', 124, 0x100F, h, w, w*4, 0, 0) + b'\0'*44
    hd += struct.pack('<2I4s5I', 32, 0x41, b'\0\0\0\0', 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack('<5I', 0x1000, 0,0,0,0)
    open(path, 'wb').write(hd + px)
lines = ['spriteTypes = {']
for name, r in rows:
    for i, (y0, y1, x0, x1) in enumerate(r, 1):
        c = Image.fromarray(a[y0:y1, x0:x1])
        bb = c.getbbox(); c = c.crop(bb)
        sc = min(58 / c.width, 66 / c.height)
        c = c.resize((max(1, round(c.width*sc)), max(1, round(c.height*sc))), Image.LANCZOS)
        c = c.filter(ImageFilter.UnsharpMask(radius=0.8, percent=60, threshold=2))
        o = Image.new('RGBA', (60, 68)); o.alpha_composite(c, ((60-c.width)//2, (68-c.height)//2))
        o.resize((240, 272), Image.NEAREST).save(f'herramientas/leyes_png/{name}_{i}_x4.png')
        dds(o, f'gfx/interface/ideas/mdr/mdr_law_{name}_{i}.dds')
        lines.append(f'\tspriteType = {{ name = "GFX_idea_mdr_law_{name}_{i}" textureFile = "gfx/interface/ideas/mdr/mdr_law_{name}_{i}.dds" }}')
lines.append('}')
open(GFX, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('ok')
