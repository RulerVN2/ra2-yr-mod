"""Cameo Skyhammer. Chay: python3 tools/make_skyhammer_cameo.py <data.json> <xe.png> <drone.png> <thu_muc_ra>"""
import json, sys
import numpy as np
from PIL import Image
from make_orbital_cameos import cloudy, finish, glow, paste, xx, yy

dj, c, d, o = sys.argv[1:5]; cam = {int(k): v for k, v in json.load(open(dj))['cam'].items() if int(k) > 0}; ks = np.array(list(cam)); cs = np.array([cam[k] for k in ks], float); R = lambda n: open(f'assets/usa_t2/{n}.shp', 'rb').read()
a = cloudy((112, 74, 74), (238, 172, 112), 5, 38); g = np.clip((yy - 27) / 1.5, 0, 1)[..., None]; a = a * (1 - g) + cloudy((120, 94, 68), (62, 48, 40), 9, 40) * g
a *= 1 - .6 * np.exp(-.5 * (((xx - 24) / 17)**2 + ((yy - 36) / 3)**2))[..., None]; a = paste(a, Image.open(c), 1, 13, 41)
t = np.clip((xx - 25) / 17, 0, 1); q = np.exp(-.5 * ((yy - (19.5 - 8.5 * t)) / 1.0)**2) * t * (xx < 43); glow(a, q, (90, 225, 255), 1.0); a = paste(a, Image.open(d), 35, 1, 24)
finish(a, ['SKYHAMMER'], ks, cs, R('uapcic')[:32], f'{o}/uskyic.shp')
x, e, n = (bytearray(q) for q in (R('uapcic')[32:], R('uapcel')[32:], open(f'{o}/uskyic.shp', 'rb').read())); [n.__setitem__(32 + i, e[i]) for i in range(len(x)) if x[i] != e[i]]; open(f'{o}/uskyel.shp', 'wb').write(n)
