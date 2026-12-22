"""Cameo Linebacker. Chay: python3 tools/make_linebacker_cameo.py <data.json> <xe.png> <thu_muc_ra>"""
import json, sys
import numpy as np
from PIL import Image
from make_orbital_cameos import cloudy, finish, glow, paste, xx, yy

dj, c, o = sys.argv[1:4]; cam = {int(k): v for k, v in json.load(open(dj))['cam'].items() if int(k) > 0}; ks = np.array(list(cam)); cs = np.array([cam[k] for k in ks], float); R = lambda n: open(f'assets/usa_t2/{n}.shp', 'rb').read()
a = cloudy((58, 74, 116), (226, 164, 122), 14, 40); g = np.clip((yy - 29) / 1.5, 0, 1)[..., None]; a = a * (1 - g) + cloudy((116, 92, 70), (60, 48, 42), 9, 40) * g     # hoang hon
a *= 1 - .6 * np.exp(-.5 * (((xx - 25) / 17)**2 + ((yy - 37) / 3)**2))[..., None]
def streak(x0, y0, x1, y1, col, s):
    global a
    dx, dy = x1 - x0, y1 - y0; L = np.hypot(dx, dy); t = ((xx - x0) * dx + (yy - y0) * dy) / L**2; d = ((xx - x0) * dy - (yy - y0) * dx) / L; glow(a, np.exp(-.5 * (d / s)**2) * (t > 0) * (t < 1) * (.35 + .65 * t), col, 1.0)
a = paste(a, Image.open(c), 1, 1.5, 46)
for x0, y0, x1, y1 in ((47, 11.4, 58, 5.2), (37.5, 17.6, 57, 7.0)): streak(x0, y0, x1, y1, (255, 214, 96), .75)                       # vet dan
streak(31, 9.5, 44, 1.5, (236, 236, 240), 1.0); glow(a, np.exp(-.5 * (((xx - 44.6) / 1.2)**2 + ((yy - 1.6) / 1.1)**2)), (255, 250, 220), 1.0)     # ten lua va khoi
bx, by = 56, 5; glow(a, np.exp(-.5 * (((xx - bx) / 3.4)**2 + ((yy - by) / 2.8)**2)), (255, 150, 60), 1.0); glow(a, np.exp(-.5 * (((xx - bx) / 1.3)**2 + ((yy - by) / 1.1)**2)), (255, 244, 210), 1.0)      # no tren khong
finish(a, ['LINEBACKER'], ks, cs, R('uapcic')[:32], f'{o}/ulbkic.shp')
x, e, n = (bytearray(q) for q in (R('uapcic')[32:], R('uapcel')[32:], open(f'{o}/ulbkic.shp', 'rb').read())); [n.__setitem__(32 + i, e[i]) for i in range(len(x)) if x[i] != e[i]]; open(f'{o}/ulbkel.shp', 'wb').write(n)
