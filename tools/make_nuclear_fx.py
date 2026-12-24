"""Hieu ung cua Nuclear Converter (Eastern Bastion):
ebnbx  vu no hat nhan nho cua Bombardier: cung ho voi vu no cua Svarog nhung bang nua co, mau svwfx.pal
eblqa  hoi phong xa sat dat quanh chan Liquidator: mot vong mong va vai hat bay len, ve duoi lop don vi nen khong trum len nguoi; mau svlqfx.pal
Chay: python3 tools/make_nuclear_fx.py assets/ebloc
"""
import sys
import numpy as np
from make_chrono_tank_fx import Ink
from make_orbital_fx import ease, shp
from make_svarog_fx import burst

def aura(N=24):
    g = np.random.default_rng(17); TAU = 6.2832; M = [(i * TAU / 26 + g.uniform(-.1, .1), g.uniform(.5, 1.12), g.uniform(0, 11), g.uniform(5, 12), g.uniform(1.7, 2.7)) for i in range(26)]; o = []
    for t in range(N):
        k = Ink(124, 76); C = 6; u = t / 15
        if u < 1: r = 15 + 34 * ease(u); k.ring((0, C), r, r * .5, 1.5, .62 * (1 - u)**.8)
        for a, r, b, h, w in M:
            v = (t - b) / 12
            if 0 < v < 1: k.blob((46 * r * np.cos(a), C + 23 * r * np.sin(a) - h * v), w, 1.05 * np.sin(np.pi * v)**.8)
        o.append(k.out())
    return o

if __name__ == '__main__':
    for n, F in (('ebnbx', burst(N=18, seed=44, Z=.5)), ('eblqa', aura())): shp(f'{sys.argv[1]}/{n}.shp', F); print(n, len(F), F[0].shape)
