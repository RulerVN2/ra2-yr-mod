"""Cameo cua Armory.
Chay: python3 tools/make_armory_art.py <data.json> <ggarmy.shp> <cameo_mau_dau_file.shp> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_orbital_cameos import yy, cloudy, paste, finish, sprite

def building(P, shp):
    a = cloudy((44, 84, 150), (176, 200, 222), 3, 60); g = yy > 26; a[g] = (np.array((126, 116, 78)) * (1.05 - .5 * ((yy - 26) / 22))[..., None])[g]; a[g] += np.random.default_rng(2).normal(0, 5, (int(g.sum()), 1))
    return paste(a, sprite(P, shp).crop((68, 78, 198, 176)), 0, 0, 60) * 1.06

if __name__ == '__main__':
    dj, shp, h, o = sys.argv[1:5]; J = json.load(open(dj)); P = np.array(J['pal'], float); cam = {int(k): c for k, c in J['cam'].items() if int(k) > 0}; ks = np.array(list(cam)); cs = np.array([cam[k] for k in ks], float)
    finish(building(P, shp), ['ARMORY'], ks, cs, open(h, 'rb').read()[:32], f'{o}/usarmic.shp')
