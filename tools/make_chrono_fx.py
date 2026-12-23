"""Vong luc giac dich chuyen cua Chrono Warshop: mot vong mong loang ra dung vung 3x3 o roi tat, vai soi sang dung.
Chay: python3 tools/make_chrono_fx.py assets/allied      (bang mau dung chung euprfx.pal, 1..31 tu toi den sang)
"""
import sys
import numpy as np
from make_orbital_fx import ease, shp

def pulse(N=14, W=200, H=200, cy=100):
    y, x = np.mgrid[0:H, 0:W] + .5; x -= W / 2; y -= cy; u, v = x / 42.43, y / 21.21; g = np.random.default_rng(3); rays = [(a * 1.25 * np.cos(t), a * 1.25 * np.sin(t), k) for a, t, k in zip(g.uniform(.2, 1, 11), g.uniform(0, 6.28, 11), g.uniform(.6, 1.2, 11))]; o = []
    hexd = lambda r: np.maximum(abs(v), abs(u) * .866 + abs(v) * .5) / .866 - r
    for k in range(N):
        t = k / (N - 1); a = 1 - max(0, (t - .55) / .45); q = np.zeros((H, W))
        for r, s in ((.45 + 1.1 * ease(t * 1.7), 1.), ((.25 + .75 * ease(t * 1.7)), .55)): q = np.maximum(q, s * a * np.exp(-(hexd(r) / (.030 + .02 * (abs(v) > abs(u) * .5)))**2))
        for ru, rv, s in rays:                                                               # soi sang moc tu dat, rut len roi mat
            h = 62 * s; top = h * ease(t * 2.2); bot = h * ease(max(0, t * 1.9 - .55)); z = rv * 21.21 - y; q = np.maximum(q, (abs(x - ru * 42.43) < .6) * (z > bot) * (z < top) * a * (.35 + .55 * z / h))
        o.append(np.where(q > .14, 1 + np.clip(q, 0, 1) * 30, 0).astype(np.uint8))
    return o

if __name__ == '__main__': shp(sys.argv[1] + '/eucwfx.shp', pulse())
