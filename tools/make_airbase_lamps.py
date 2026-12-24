"""Den chay doc duong bang cua Airbase Xo Viet: lop rieng ngsapb_b, 15 khung sang duoi nhau theo huong cat canh (dong bac) roi 15 khung khi hu hai.
Vi tri den lay tu LAMP trong tools/orbital_uplink/airbase.js. Chay: python3 tools/make_airbase_lamps.py <unit.pal> <thu muc dump cua airbase>
"""
import json, os, re, subprocess, sys
import numpy as np
from vanilla_grade import load, save
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); OUT = os.path.join(ROOT, 'assets', 'soviet', 'ngsapb'); N = 15

def main(unit, dump):
    P = np.frombuffer(open(unit, 'rb').read(), np.uint8).reshape(256, 3).astype(float) * 255 / 63; i = json.load(open(dump + '/info.json')); ok = np.array([*range(32, 80), *range(96, 204)]); near = lambda c: ok[((P[ok] - c)**2).sum(1).argmin()]
    Z = 3.8; Y = np.arange(-98, 99, 14); X = [float(v) for v in subprocess.check_output(['node', '-e', "let L=require('./tools/orbital_uplink/airbase.js').LAMP;console.log('@',L[0][0],L[1][0],L.length)"], cwd=ROOT, text=True).split('@')[1].split()[:2]]
    C = [near(c) for c in ((255, 240, 190), (250, 186, 92), (176, 104, 44), (104, 66, 36))]; f = np.zeros((4 * N, i['T'], i['W']), np.uint8); r = np.random.default_rng(5); chet = r.random((2, N)) < .5
    for k in range(N):
        for s, x in enumerate(X):
            for j, y in enumerate(Y):
                d = (k - (N - 1 - j)) % N; a = C[d] if d < 3 else C[3]; px = int(round(i['W'] / 2 + i['CX'] + (x - y) * .7071)); py = int(round(i['T'] / 2 + i['CY'] + (x + y) * .35355 - Z))
                q = np.s_[py - 1:py + (1 if d < 3 else 0), px - 1:px + 1]; f[k][q] = a
                if not chet[s, j]: f[N + k][q] = C[1] if (k // 4 + j) % 3 == 0 else C[3]
    save(OUT + '_b.shp', f); print('ngsapb_b', f.shape, 'den', len(Y) * 2)

if __name__ == '__main__': main(*sys.argv[1:3])
