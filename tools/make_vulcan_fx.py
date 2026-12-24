"""Vu no rocket napalm cua Vulcan (Latin Union), tu ve, mau svafx.pal: ltvhx.
Loe sang ngan, xang chay tat ra thanh vong luoi lua sat dat, qua lua cuon len roi tan thanh khoi den. Nho gon vi mot loat co tam qua no canh nhau.
Chay: python3 tools/make_vulcan_fx.py assets/latin
"""
import sys
import numpy as np
from make_chrono_tank_fx import Ink
from make_orbital_fx import ease, shp
from make_tesla_fx import noise, smoke

def burst(N=20, seed=77):
    W, H = 92, 88; o = []; g = np.random.default_rng(seed); by = 24; T = [(j * 6.2832 / 11 + g.uniform(-.2, .2), g.uniform(.6, 1.12), g.uniform(.7, 1.2)) for j in range(11)]
    for t in range(N):
        k = Ink(W, H); q = t / (N - 1); e = ease(min(1, q * 3.2)); n = noise(k, seed, .8, 19 * q); m = np.full_like(k.a, -9.); L = max(0, 1 - q / .88)
        for a, r, s in T:                                                    # xang tat ra, luoi lua dung len
            x, y, h = 25 * e * r * np.cos(a), by + 25 * e * r * np.sin(a) * .5, (6 + 15 * np.sin(np.pi * min(1, .12 + q))) * s; z = (y - k.y) / h
            m = np.maximum(m, 1 - np.hypot((k.x - x - 2.4 * np.sin(5 * z + a + 6 * q) * np.clip(z, 0, 1)) / (6 * s * np.clip(1.1 - .7 * z, .2, 1.1)), np.clip(abs(z - .22) - .1, 0, 9) / .66))
        up = 30 * ease(min(1, q * 1.5)); R = 9 + 8 * e                          # qua lua cuon len
        for a, r, s in T[::2]: m = np.maximum(m, 1.1 - 1.15 * q - np.hypot(k.x - R * .5 * r * np.cos(a), (k.y - by + 6 + up * .8 - R * .32 * np.sin(a)) * 1.05) / (R * .74 * s))
        m = np.maximum(m, 1 - np.hypot(k.x / (6.5 - 3 * q), (k.y - by + up * .42) / (8 + up * .4)) - .5 * q)
        v = np.clip(m * 1.8 + .2 - .5 * q + (n - .5) * (1.3 + 1.6 * q), 0, 1); k.a = v * np.clip(.1 + .78 * L + (n - .5) * 1.4 + .16 * np.clip((k.y - by + 16) / 26, 0, 1), .15, 1.25) * (L > 0)
        if t < 4: k.a = np.maximum(k.a, np.clip(1.25 - np.hypot(k.x, (k.y - by + 5 + 3 * t) * 1.15) / (11, 17, 17, 13)[t] + (n - .5) * .5, 0, 1)**.8 * (1.7, 1.6, 1.25, .95)[t])
        E = k.out(.25); f = smoke(k, [(R * .6 * np.cos(a) * r, by - 8 - up * 1.02 + R * .3 * np.sin(a), 7.5 * s * (.8 + .5 * q)) for a, r, s in T[::2]] + [(14 * np.cos(a) * r, by - 6 - 12 * q, 5.5 * s) for a, r, s in T[1::3]] + [(0, by - 10 - up * 1.05, 10 * (.7 + .5 * q))], seed + 9, .75, 13 * q, .1 + 1.0 * max(0, q - .34)) if q > .15 else E * 0
        o.append(np.where(E > 0, E, np.where(f > 0, 33 + (f.astype(int) - 33) * 7 // 10, 0)).astype(np.uint8))
    return o

if __name__ == '__main__': F = burst(); shp(sys.argv[1] + '/ltvhx.shp', F); print('ltvhx', len(F), F[0].shape)
