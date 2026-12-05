# Cuts the "Economy and Security" law-icon sheet into 60x68 idea pictures (DDS BGRA), replacing the placeholders that
# herramientas/make_strategic_laws.py writes. Same method as herramientas/leyes_desde_png.py.
# Sheet: 25 icons on a transparent background, 6 rows: war economy (5), strategic resources (4), foreign investment (4),
# agrarian policy (4), climate policy (4), arms exports (4); each row from left to right, level 1 to the last.
# usage: python herramientas/leyes_estrategicas_desde_png.py <sheet.png> [<category_icon.png>]
#   the optional second image replaces frame 8 (Economy and Security) of the politics-view category strip (40x33 per frame).
import sys, struct, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

SRC = sys.argv[1]
ROWS = [('war', 5), ('res', 4), ('inv', 4), ('agr', 4), ('cli', 4), ('arm', 4)]
im = Image.open(SRC).convert('RGBA')
a = np.array(im)
a[..., 3] = np.where(a[..., 3] < 90, 0, a[..., 3])
lab = ndi.label(ndi.binary_dilation(a[..., 3] > 0, iterations=6))[0]
objs = [(s, ndi.find_objects(lab)[i]) for i, s in enumerate(ndi.sum(a[..., 3] > 0, lab, range(1, lab.max() + 1)))]
objs = [(s, sl) for s, sl in objs if s > 4000]
assert len(objs) == 25, 'expected 25 icons, found %d' % len(objs)
boxes = sorted([(sl[0].start, sl[0].stop, sl[1].start, sl[1].stop) for s, sl in objs])
rows, k = [], 0
for name, n in ROWS:
	r = sorted(boxes[k:k + n], key=lambda b: b[2])
	k += n
	rows.append((name, r))


def dds(img, path):
	w, h = img.size
	px = np.array(img)[..., [2, 1, 0, 3]].tobytes()
	hd = b'DDS ' + struct.pack('<7I', 124, 0x100F, h, w, w * 4, 0, 0) + b'\0' * 44
	hd += struct.pack('<2I4s5I', 32, 0x41, b'\0\0\0\0', 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack('<5I', 0x1000, 0, 0, 0, 0)
	open(path, 'wb').write(hd + px)


for name, r in rows:
	for i, (y0, y1, x0, x1) in enumerate(r, 1):
		c = Image.fromarray(a[y0:y1, x0:x1])
		c = c.crop(c.getbbox())
		sc = min(58 / c.width, 66 / c.height)
		c = c.resize((max(1, round(c.width * sc)), max(1, round(c.height * sc))), Image.LANCZOS)
		c = c.filter(ImageFilter.UnsharpMask(radius=0.8, percent=60, threshold=2))
		o = Image.new('RGBA', (60, 68))
		o.alpha_composite(c, ((60 - c.width) // 2, (68 - c.height) // 2))
		dds(o, f'gfx/interface/ideas/mdr/mdr_law_{name}_{i}.dds')

if len(sys.argv) > 2:
	strip_path = 'gfx/interface/mdr/mdr_idea_categories.dds'
	strip = Image.open(strip_path).convert('RGBA')
	fw, fh = 40, strip.height
	assert strip.width == fw * 10, 'the strip must have 10 frames'
	cat = Image.open(sys.argv[2]).convert('RGBA')
	cat = cat.crop(cat.getbbox())
	sc = min((fw - 2) / cat.width, (fh - 2) / cat.height)
	cat = cat.resize((max(1, round(cat.width * sc)), max(1, round(cat.height * sc))), Image.LANCZOS)
	frame = Image.new('RGBA', (fw, fh))
	frame.alpha_composite(cat, ((fw - cat.width) // 2, (fh - cat.height) // 2))
	strip.paste(Image.new('RGBA', (fw, fh)), (7 * fw, 0))
	strip.alpha_composite(frame, (7 * fw, 0))
	dds(strip, strip_path)
print('ok')
