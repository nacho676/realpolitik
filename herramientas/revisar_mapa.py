"""Checks the installed map against what crashed the game or could, without opening it (about a minute):

    python herramientas/revisar_mapa.py

Size, provinces without pixels, state or strategic region, coasts without sea, ports that do not face their sea, rivers
with loops and crossings. MD's own map gives the numbers to compare with."""
import collections
import csv
import glob
import os
import re
import sys

import numpy as np
from PIL import Image
from scipy.ndimage import find_objects, label

from bajar_america import zero_line

MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(MOD, '..', 'Millennium-Dawn-2.0.3')


def blocks(folders):
    """id -> the provinces of its file; ours win over MD's of the same name."""
    files = {os.path.basename(f): f for d in folders for f in glob.glob(d + '/*.txt')}
    out = {}
    for f in files.values():
        with open(f, encoding='utf-8', errors='ignore') as g:
            t = re.sub('#.*', '', g.read())
        m = re.search(r'provinces\s*=\s*\{([^}]*)', t)
        out[int(re.search(r'\bid\s*=\s*(\d+)', t)[1])] = [int(p) for p in m[1].split()] if m else []
    return out


def check(name, folder, roots):
    rows = {}
    with open(folder + '/definition.csv', encoding='latin1') as f:
        for x in csv.reader(f, delimiter=';'):
            if len(x) > 7 and x[0].isdigit() and x[0] != '0':
                rows[int(x[0])] = x
    color = {(int(x[1]) << 16) | (int(x[2]) << 8) | int(x[3]): p for p, x in rows.items()}
    a = np.array(Image.open(folder + '/provinces.bmp').convert('RGB'), np.int64)
    a = (a[..., 0] << 16) | (a[..., 1] << 8) | a[..., 2]
    u, inv = np.unique(a, return_inverse=True)
    ids = np.array([color.get(int(c), 0) for c in u])[inv].reshape(a.shape)
    h, w = ids.shape
    size = np.bincount(ids.ravel(), minlength=max(rows) + 1)
    touch = collections.defaultdict(set)
    for p, q in ((ids[:, :-1], ids[:, 1:]), (ids[:-1], ids[1:]), (ids[:, -1:], ids[:, :1])):
        m = p != q
        for i, j in set(zip(p[m].tolist(), q[m].tolist())):
            touch[i].add(j)
            touch[j].add(i)
    sea = {p for p, x in rows.items() if x[4] == 'sea'}
    states = collections.Counter(p for v in blocks([r + '/history/states' for r in roots]).values() for p in v)
    regions = blocks([r + '/map/strategicregions' for r in roots])
    in_region = collections.Counter(p for v in regions.values() for p in v)
    split = []
    for i, v in regions.items():
        if v and set(v) <= sea:
            left, n = set(v), 0
            while left:
                todo, n = [left.pop()], n + 1
                while todo:
                    for q in touch[todo.pop()] & left:
                        left.discard(q)
                        todo.append(q)
            if n > 1:
                split.append(i)
    bad = {
        'ancho o alto no múltiplo de 256': [s for s in (w, h) if s % 256],
        'no entra en los 50 MB de terreno': [w * h * 4] if w * h * 4 > (50 << 20) - (64 << 10) else [],
        'provincias sin píxeles': [p for p in rows if not size[p]],
        'colores sin definir': [int(c) for c in u if int(c) not in color],
        'tierra sin un único estado': [p for p, x in rows.items() if x[4] == 'land' and states[p] != 1],
        'mar dentro de un estado': [p for p in sea if states[p]],
        'sin una única región estratégica': [p for p in rows if in_region[p] != 1],
        'costa sin mar': [p for p, x in rows.items() if x[4] == 'land'
                                                             and x[5] == 'true' and not touch[p] & sea],
        'región de mar partida': split,
        'cruces de cuatro provincias': [int(((ids[:-1, :-1] != ids[:-1, 1:]) & (ids[:-1, :-1] != ids[1:, :-1]) &
                                              (ids[:-1, :-1] != ids[1:, 1:]) & (ids[:-1, 1:] != ids[1:, :-1]) &
                                              (ids[:-1, 1:] != ids[1:, 1:]) & (ids[1:, :-1] != ids[1:, 1:])).sum())],
    }
    bad['cruces de cuatro provincias'] = [n for n in bad['cruces de cuatro provincias'] if n]
    # the game cuts the decimals of a position; every land province by the sea needs a port facing one of its seas
    wet = {p for p, x in rows.items() if x[4] == 'land' and touch[p] & sea}
    boxes = {p: (s[1].start, h - s[0].stop, s[1].stop - s[1].start, s[0].stop - s[0].start)
             for p, s in enumerate(find_objects(ids), 1) if s}
    bad['región que divide por cero (se cierra al cargar)'] = [i for i, v in regions.items()
                                                               if zero_line([boxes[p] for p in v if p in boxes])]
    ports, facing = 0, set()
    with open(folder + '/buildings.txt', encoding='utf-8-sig') as f:
        for line in f:
            p = line.strip().split(';')
            if len(p) > 6 and p[1] == 'naval_base_spawn':
                q = int(ids[h - 1 - int(float(p[4])), int(float(p[2])) % w])
                if int(p[6]) in touch[q] & sea:
                    facing.add(q)
                else:
                    ports += 1
    bad['costa sin puerto (se cierra al entrar a la partida)'] = sorted(wet - facing)
    stacks = 0
    with open(folder + '/unitstacks.txt', encoding='utf-8-sig') as f:
        for line in f:
            p = line.split(';')
            if len(p) > 4:
                stacks += int(ids[h - 1 - int(float(p[4])), int(float(p[2])) % w]) != int(p[0])
    river = np.array(Image.open(folder + '/rivers.bmp')) < 254
    parts, n = label(river)
    loops = int((river[:, 1:] & river[:, :-1]).sum() + (river[1:] & river[:-1]).sum() - river.sum() + n)
    print('%s: %d x %d, %d provincias, puertos que no dan a su mar %d, tropas fuera de su provincia %d, vueltas en ríos %d, provincias de menos de 8 píxeles %d'
          % (name, w, h, len(rows), ports, stacks, loops, sum(1 for p in rows if 0 < size[p] < 8)))
    errors = {k: v for k, v in bad.items() if v}
    for k, v in errors.items():
        print('  ERROR %s: %d %s' % (k, len(v), v[:12]))
    return errors


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    check('MD', MD + '/map', [MD])
    failed = check('Realpolitik', MOD + '/map', [MD, MOD])
    print('El mapa tiene errores.' if failed else 'Mapa sin errores.')
    sys.exit(1 if failed else 0)
