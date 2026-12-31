"""Writes the real bright stars into gfx/FX/sky.shader, between its BEGIN and END marks.

    python herramientas/globo_estrellas.py

Table: right ascension (hours), declination (degrees), magnitude, color (b blue, w white, y yellow, o orange, r red).
J2000 positions, rounded. The sky turns with the globe, so a star sits over the column its right ascension names."""
import math
from pathlib import Path

STARS = """
Sirius 6.752 -16.72 -1.46 w|Canopus 6.399 -52.70 -0.74 w|Rigil 14.660 -60.83 -0.27 y|Arcturus 14.261 19.18 -0.05 o
Vega 18.616 38.78 0.03 w|Capella 5.278 46.00 0.08 y|Rigel 5.242 -8.20 0.13 b|Procyon 7.655 5.22 0.34 w
Achernar 1.629 -57.24 0.46 b|Betelgeuse 5.919 7.41 0.50 r|Hadar 14.064 -60.37 0.61 b|Altair 19.846 8.87 0.76 w
Acrux 12.443 -63.10 0.76 b|Aldebaran 4.599 16.51 0.86 o|Antares 16.490 -26.43 0.96 r|Spica 13.420 -11.16 0.97 b
Pollux 7.755 28.03 1.14 o|Fomalhaut 22.961 -29.62 1.16 w|Deneb 20.690 45.28 1.25 w|Mimosa 12.795 -59.69 1.25 b
Regulus 10.140 11.97 1.35 b|Adhara 6.977 -28.97 1.50 b|Castor 7.577 31.89 1.58 w|Gacrux 12.519 -57.11 1.63 r
Shaula 17.560 -37.10 1.63 b|Bellatrix 5.419 6.35 1.64 b|Elnath 5.438 28.61 1.65 b|Miaplacidus 9.220 -69.72 1.69 w
Alnilam 5.604 -1.20 1.69 b|Alnair 22.137 -46.96 1.74 b|Alnitak 5.679 -1.94 1.77 b|Alioth 12.900 55.96 1.77 w
Dubhe 11.062 61.75 1.79 o|Mirfak 3.405 49.86 1.80 y|Wezen 7.140 -26.39 1.84 y|Sargas 17.622 -43.00 1.87 y
Kaus 18.403 -34.38 1.85 b|Avior 8.375 -59.51 1.86 o|Alkaid 13.792 49.31 1.86 b|Menkalinan 5.992 44.95 1.90 w
Atria 16.811 -69.03 1.92 o|Alhena 6.629 16.40 1.92 w|Peacock 20.427 -56.74 1.94 b|Alsephina 8.745 -54.71 1.96 w
Mirzam 6.378 -17.96 1.98 b|Alphard 9.460 -8.66 1.98 o|Polaris 2.530 89.26 1.98 y|Hamal 2.120 23.46 2.00 o
Diphda 0.726 -17.99 2.02 o|Mizar 13.399 54.93 2.04 w|Nunki 18.921 -26.30 2.05 b|Menkent 14.111 -36.37 2.06 o
Mirach 1.162 35.62 2.05 r|Alpheratz 0.140 29.09 2.06 b|Rasalhague 17.582 12.56 2.07 w|Kochab 14.845 74.16 2.08 o
Saiph 5.796 -9.67 2.09 b|Denebola 11.818 14.57 2.13 w|Algol 3.136 40.96 2.12 b|Muhlifain 12.692 -48.96 2.17 w
Aspidiske 9.285 -59.28 2.21 y|Suhail 9.133 -43.43 2.21 o|Alphecca 15.578 26.71 2.23 w|Mintaka 5.533 -0.30 2.23 b
Sadr 20.370 40.26 2.23 y|Eltanin 17.943 51.49 2.23 o|Schedar 0.675 56.54 2.24 o|Naos 8.060 -40.00 2.25 b
Almach 2.065 42.33 2.26 o|Caph 0.153 59.15 2.27 w|Izar 14.750 27.07 2.37 o|Larawag 16.836 -34.29 2.29 o
Dschubba 16.006 -22.62 2.32 b|Merak 11.031 56.38 2.37 w|Ankaa 0.438 -42.31 2.38 o|Girtab 17.708 -39.03 2.41 b
Enif 21.736 9.88 2.39 o|Scheat 23.063 28.08 2.42 r|Sabik 17.173 -15.72 2.43 w|Phecda 11.897 53.69 2.44 w
Aludra 7.402 -29.30 2.45 b|Aljanah 20.770 33.97 2.48 o|Markab 23.079 15.21 2.48 b|Navi 0.945 60.72 2.47 b
Ruchbah 1.430 60.24 2.68 w|Segin 1.907 63.67 3.37 b|Imai 12.252 -58.75 2.79 b|Megrez 12.257 57.03 3.31 w
Algieba 10.333 19.84 2.08 o|Zosma 11.235 20.52 2.56 w|Acrab 16.091 -19.81 2.62 b|Ascella 19.044 -29.88 2.59 w
Alcyone 3.791 24.11 2.87 b|Atlas 3.819 24.05 3.63 b|Electra 3.748 24.11 3.70 b|Albireo 19.512 27.96 3.08 o
Phact 5.661 -34.07 2.65 b|Meissa 5.586 9.93 3.33 b|Arneb 5.545 -17.82 2.58 y|Kraz 12.573 -23.40 2.65 y
"""
TINT = {'b': (0.68, 0.79, 1.0), 'w': (0.93, 0.95, 1.0), 'y': (1.0, 0.93, 0.79), 'o': (1.0, 0.81, 0.59), 'r': (1.0, 0.69, 0.47)}

rows = [r.split() for line in STARS.strip().splitlines() for r in line.split('|')]
groups = {}
for name, ra, dec, mag, color in rows:
    a, d, m = float(ra) * math.pi / 12, math.radians(float(dec)), float(mag)
    assert 0 <= float(ra) < 24 and abs(float(dec)) <= 90, name
    v = (math.sin(a) * math.cos(d), math.sin(d), math.cos(a) * math.cos(d))
    bright = min(3.1, 10 ** (-0.4 * (m - 1.7) * 0.71))          # flatter than the real scale, or only Sirius would show
    line = ('\t\t\t\tvSum += MdrStar( vSky, vPixel, float3( %s ), %.3ff, float3( %s ) ); // %s' % (
        ', '.join('%.6ff' % c for c in v), bright, ', '.join('%.2ff' % c for c in TINT[color]), name))
    for k in range(8):                                          # an eighth of the sky each, in three by its longest axis; one near a limit goes in both
        if all((c > -0.02) if k >> i & 1 else (c < 0.02) for i, c in enumerate(v)):
            for i, c in enumerate(v):
                if abs(c) > max(map(abs, v)) - 0.03:
                    groups.setdefault((k, i), []).append('\t' + line)
out = ['\t\t\tfloat vPart = ( vSky.x > 0.0f ? 1.0f : 0.0f ) + ( vSky.y > 0.0f ? 2.0f : 0.0f ) + ( vSky.z > 0.0f ? 4.0f : 0.0f );']
out += ['\t\t\tfloat3 vLong = abs( vSky );', '\t\t\tfloat vAxis = vLong.x >= max( vLong.y, vLong.z ) ? 0.0f : ( vLong.y >= vLong.z ? 1.0f : 2.0f );']
for k in range(8):                                              # performance: each pixel only looks at its own part, one of 24
    out += ['\t\t\t%sif( vPart < %d.5f )' % ('else ' if k else '', k), '\t\t\t{']
    for i in range(3):
        out += ['\t\t\t\t%sif( vAxis < %d.5f )' % ('else ' if i else '', i), '\t\t\t\t{'] + groups.get((k, i), []) + ['\t\t\t\t}']
    out += ['\t\t\t}']
path = Path(__file__).resolve().parent.parent / 'gfx/FX/sky.shader'
raw = path.read_bytes().decode('utf-8')
nl = '\r\n' if '\r\n' in raw else '\n'
text = raw.replace('\r\n', '\n')
begin, end = '\t\t\t// BEGIN globo_estrellas.py\n', '\t\t\t// END globo_estrellas.py\n'
assert text.count(begin) == 1 and text.count(end) == 1, 'marks not found in sky.shader'
a, b = text.index(begin) + len(begin), text.index(end)
path.write_bytes((text[:a] + '\n'.join(out) + '\n' + text[b:]).replace('\n', nl).encode('utf-8'))
print('%d estrellas en sky.shader; como mucho %d por parte' % (len(rows), max(map(len, groups.values()))))
