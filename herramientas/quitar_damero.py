"""Remove a checkerboard background baked into an RGB png -> RGBA. Usage: quitar_damero.py in.png out.png"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
src, dst = sys.argv[1:3]
im = Image.open(src).convert('RGB')
a = np.array(im).astype(int)
mx, mn = a.max(2), a.min(2)
neutral = ((mx - mn) <= 6) & (a.mean(2) >= 185)
lab, n = ndi.label(neutral)
bg = np.zeros_like(neutral)
border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
bg |= np.isin(lab, list(border))
# enclosed pockets: remove only the ones that look like a checkerboard (both light and mid-light tones)
for i in range(1, n + 1):
    if i in border:
        continue
    m = lab == i
    if m.sum() < 40:
        continue
    v = a[m].mean(1)
    if (v > 245).mean() > 0.2 and ((v > 185) & (v < 232)).mean() > 0.2:
        bg |= m
bg = ndi.binary_dilation(bg, iterations=1)
fg = ~bg
fg = ndi.binary_opening(fg, iterations=1)
lab2, n2 = ndi.label(fg)
if n2:
    sizes = ndi.sum(fg, lab2, range(1, n2 + 1))
    fg = np.isin(lab2, [i + 1 for i, s in enumerate(sizes) if s > 150])
out = np.dstack([a.astype(np.uint8), (fg * 255).astype(np.uint8)])
Image.fromarray(out, 'RGBA').save(dst)
print('opaque', round(fg.mean(), 3))
