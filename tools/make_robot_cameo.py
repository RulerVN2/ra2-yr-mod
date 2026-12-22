"""Cameo Robot Tank cua My. Chay: python3 tools/make_robot_cameo.py <data.json> <xe.png> <thu_muc_ra>"""
import json, sys
import numpy as np
from PIL import Image
from make_orbital_cameos import cloudy, finish, glow, paste, xx, yy

dj, c, o = sys.argv[1:4]; cam = {int(k): v for k, v in json.load(open(dj))['cam'].items() if int(k) > 0}; ks = np.array(list(cam)); cs = np.array([cam[k] for k in ks], float)
a = cloudy((104, 84, 78), (232, 184, 122), 31, 40); g = np.clip((yy - 25) / 1.5, 0, 1)[..., None]; a = a * (1 - g) + cloudy((128, 104, 76), (70, 56, 44), 7, 40) * g          # bai bay be tong luc sang som
s = np.exp(-.5 * (((xx - 28) / 18)**2 + ((yy - 37) / 3.4)**2)); a *= 1 - .6 * s[..., None]; glow(a, s * .5, (40, 110, 200), 1.5)                                  # bong va anh day lo lung
finish(paste(a, Image.open(c), 7, 0.5, 47), ['ROBOT TANK'], ks, cs, open('assets/usa_t2/uapcic.shp', 'rb').read()[:32], f'{o}/urobic.shp')
