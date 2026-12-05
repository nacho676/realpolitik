# Cuts the two system-spirit sheets (21 + 20 icons) into 60x68 idea pictures (DDS BGRA), writes interface/mdr_ideas_sys.gfx
# and points each idea's `picture =` at it.  usage: python herramientas/ideas_desde_png.py <sheet1.png> <sheet2.png>
import sys, re, glob, struct, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
S1 = ('fuel_subsidies fuel_subsidy_protests capital_controls_1 capital_controls_2 capital_controls_3 devaluation_shock price_freeze_1 '
      'price_freeze_2 price_freeze_3 price_release fund_relief fund_trust reserves_frozen recruitment_crisis mobilization '
      'industrial_subsidies ammo_shortage_1 ammo_shortage_2 ammo_shortage_3 ammo_focus_idea mnc_expropriation_risk').split()
S2 = ('aging_1 aging_2 aging_3 demo_pact_idea demographic_bonus disaster_moderate disaster_severe disaster_catastrophe disaster_nuclear '
      'disaster_coverup alert_ammo alert_food alert_unrest alert_strait alert_uranium alert_rare_earths strait_route_blocked '
      'strait_supply_shock panama_drought space_esa').split()
HIDDEN = {n for n in S2 if n.startswith('alert_')}   # hidden ideas: no picture is shown, art is only cut
def dds(img, path):
    w, h = img.size
    px = np.array(img)[..., [2,1,0,3]].tobytes()
    hd = b'DDS ' + struct.pack('<7I', 124, 0x100F, h, w, w*4, 0, 0) + b'\0'*44
    hd += struct.pack('<2I4s5I', 32, 0x41, b'\0\0\0\0', 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack('<5I', 0x1000, 0,0,0,0)
    open(path, 'wb').write(hd + px)
lines = ['spriteTypes = {']; done = []
for src, names, rows in ((sys.argv[1], S1, (7,7,7)), (sys.argv[2], S2, (7,7,6))):
    a = np.array(Image.open(src).convert('RGBA')); a[..., 3] = np.where(a[..., 3] < 90, 0, a[..., 3])
    lab, n = ndi.label(ndi.binary_dilation(a[..., 3] > 0, iterations=6)); assert n == len(names), n
    boxes = [(sl[0].start, sl[0].stop, sl[1].start, sl[1].stop) for sl in ndi.find_objects(lab)]
    boxes.sort(key=lambda b: (b[0]+b[1])/2); k = 0; ordered = []
    for r in rows: ordered += sorted(boxes[k:k+r], key=lambda b: b[2]); k += r
    for name, (y0, y1, x0, x1) in zip(names, ordered):
        c = Image.fromarray(a[y0:y1, x0:x1]); c = c.crop(c.getbbox())
        sc = min(58 / c.width, 66 / c.height)
        c = c.resize((max(1, round(c.width*sc)), max(1, round(c.height*sc))), Image.LANCZOS)
        c = c.filter(ImageFilter.UnsharpMask(radius=0.8, percent=60, threshold=2))
        o = Image.new('RGBA', (60, 68)); o.alpha_composite(c, ((60-c.width)//2, (68-c.height)//2))
        o.resize((240, 272), Image.NEAREST).save(f'herramientas/ideas_png/{name}_x4.png')
        dds(o, f'gfx/interface/ideas/mdr/mdr_sys_{name}.dds')
        lines.append(f'\tspriteType = {{ name = "GFX_idea_mdr_sys_{name}" textureFile = "gfx/interface/ideas/mdr/mdr_sys_{name}.dds" }}')
        done.append(name)
lines.append('}')
open('interface/mdr_ideas_sys.gfx', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
# point each idea at its picture
for f in glob.glob('common/ideas/mdr_*.txt'):
    t = open(f, encoding='utf-8').read(); o = t
    for name in done:
        if name in HIDDEN: continue
        t = re.sub(r'(\t\tmdr_' + name + r' = \{[^\n]*\n(?:(?!\n\t\t[a-z]).)*?picture = )\S+', r'\1mdr_sys_' + name, t, count=1, flags=re.S)
    if t != o: open(f, 'w', encoding='utf-8', newline='').write(t); print('editado', f)
print('ok', len(done))
