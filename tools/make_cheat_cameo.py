"""Nut cheat tien va dien. Chay: python3 tools/make_cheat_cameo.py <file.pcx>"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from make_orbital_cameos import H, W, Z, cloudy, glow, power, xx, yy

a = cloudy((18, 44, 40), (30, 74, 58), 6, 26); glow(a, np.exp(-.5 * (((xx - 42) / 7)**2 + ((yy - 18) / 11)**2)), (110, 140, 30), 1.5)
o = Image.new('RGBA', (W, H)); q = ImageDraw.Draw(o)
for x, n in ((9, 4), (19, 7), (29, 3)):                                          # ba chong xu vang
    for i in range(n):
        y = 34 - i * 3; q.ellipse([(x - 5.4) * Z, (y - 1) * Z, (x + 5.4) * Z, (y + 3.6) * Z], fill=(120, 78, 10, 255)); q.ellipse([(x - 5.4) * Z, (y - 2.2) * Z, (x + 5.4) * Z, (y + 2.2) * Z], fill=(240, 188, 52, 255)); q.ellipse([(x - 3.4) * Z, (y - 1.2) * Z, (x + 3.4) * Z, (y + 1.2) * Z], fill=(255, 226, 120, 255))
P = [(47, 3), (36, 20), (42.5, 20), (38, 35), (52, 15.5), (45, 15.5), (51, 3)]; q.polygon([((x + .9) * Z, (y + .9) * Z) for x, y in P], fill=(20, 26, 10, 255)); q.polygon([(x * Z, y * Z) for x, y in P], fill=(255, 244, 120, 255))
b = Image.fromarray(a.clip(0, 255).astype(np.uint8)); b.paste(o, (0, 0), o); power(np.array(b, float), 'CHEAT', sys.argv[1])
