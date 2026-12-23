"""Luong lua cua sung phun lua Xo Viet (Firebrand, sau nay ca xe), hinh tu ve, mau svafx.pal tru svfjt:
svfjt, svfjg  hat lua bay o dau luong (bo binh, xe), bang mau don vi
svfpf  cum lua keo theo hat lua: nho va trang o nong, lon dan va nga cam, cuoi cung thanh khoi mong
svfpg  nhu svfpf nhung to hon 1,4 lan, cho xe Morzh
svfhx  lua trum len cho trung: lan sat dat roi liem len, khoi den nhe
Chay: python3 tools/make_flame_fx.py <palette.json> assets/soviet
"""
import json, sys
import numpy as np
from make_chrono_tank_fx import Ink
from make_orbital_fx import ease, shp
from make_tesla_fx import noise, smoke

def puff(N=13, seed=5, z=1.):
    """moi khung mot hinh rieng: cac cum noi nhau trong luong lech tuoi mot khung nen khong lap hoa van"""
    W = H = int(44 * z); o = []
    for t in range(N):
        g = np.random.default_rng(seed * 100 + t); C = [(d * np.cos(a), d * np.sin(a), g.uniform(.7, 1.05)) for a, d in zip(g.uniform(0, 6.28) + np.arange(5) * 1.257 + g.uniform(-.4, .4, 5), g.uniform(.35, .9, 5))] + [(0, 0, 1.05)]
        k = Ink(W, H); q = t / (N - 1); R = (2.4 + 8.6 * ease(q)**.9) * z; up = -6 * q * q; m = np.full_like(k.a, -9.)
        for x, y, r in C: m = np.maximum(m, 1 - np.hypot(k.x - x * R * .62, (k.y - up - y * R * .50) * 1.08) / (R * .60 * r))
        n = noise(k, seed + 7 * t, .55, 0); v = np.clip(m * 1.7 + .28 - .62 * q + (n - .5) * (1. + 2.2 * q), 0, 1)
        k.a = v * np.clip((1.2 - .84 * q) * (.42 + .72 * np.clip(m, 0, 1)) + (n - .5) * 1.1, .14, 1.2); E = k.out(.24)
        if q > .5: f = smoke(k, [(x * R * .7, up - 3 + y * R * .5, R * .5 * r) for x, y, r in C[:4]], seed + 3 * t, .5, 0, .2 + .9 * (q - .5) / .5); E = np.where(E > 0, E, np.where(f > 0, 33 + (f.astype(int) - 33) * 6 // 10, 0))
        o.append(E.astype(np.uint8))
    return o

def lick(N=15, seed=21):
    W, H = 60, 60; o = []; g = np.random.default_rng(seed); by = 5; T = [(j * 6.2832 / 9 + g.uniform(-.2, .2), g.uniform(.6, 1.1), g.uniform(.7, 1.15)) for j in range(9)]
    for t in range(N):
        k = Ink(W, H); q = t / (N - 1); e = ease(min(1, q * 2.8)); n = noise(k, seed, .62, 17 * q); m = np.full_like(k.a, -9.)
        for a, r, s in T:                                                    # luoi lua lan ra theo mat dat roi dung len
            x, y, h = 14 * e * r * np.cos(a), by + 14 * e * r * np.sin(a) * .5, (6 + 14 * np.sin(np.pi * min(1, .15 + q))) * s; z = (y - k.y) / h
            m = np.maximum(m, 1 - np.hypot((k.x - x - 2 * np.sin(5 * z + a + 6 * q) * np.clip(z, 0, 1)) / (4.8 * s * np.clip(1.1 - .7 * z, .2, 1.1)), np.clip(abs(z - .22) - .1, 0, 9) / .66))
        m = np.maximum(m, 1.05 - np.hypot(k.x / 10, (k.y - by + 4) / 9) * (1 + q)); L = max(0, 1 - q / .9)
        v = np.clip(m * 1.8 + .22 - .55 * q + (n - .5) * (1.3 + 1.5 * q), 0, 1); k.a = v * np.clip(.12 + .72 * L + (n - .5) * 1.3 + .2 * np.clip((k.y - by + 14) / 24, 0, 1), .15, 1.2) * (L > 0); E = k.out(.25)
        f = smoke(k, [(8 * np.cos(a) * r, by - 6 - 24 * q * r, 6.5 * s) for a, r, s in T[::2]], seed + 9, .6, 12 * q, .12 + .95 * max(0, q - .3)) if q > .2 else E * 0
        o.append(np.where(E > 0, E, np.where(f > 0, 33 + (f.astype(int) - 33) * 6 // 10, 0)).astype(np.uint8))
    return o

if __name__ == '__main__':
    P = np.array(json.load(open(sys.argv[1]))['pal'], float); ok = [i for i in range(1, 240) if not 16 <= i < 32]; pick = lambda c: ok[int(np.argmin(((P[ok] - c)**2).sum(1)))]
    y, x = np.mgrid[0:9, 0:9] - 4.; r = np.hypot(x, y); j = np.zeros((9, 9), np.uint8); j[r < 3.4] = pick((240, 110, 30)); j[r < 2.5] = pick((255, 190, 70)); j[r < 1.5] = pick((255, 246, 190))
    for n, F in (('svfjt', [j]), ('svfjg', [j]), ('svfpf', puff()), ('svfpg', puff(14, 11, 1.4)), ('svfhx', lick())): shp(f'{sys.argv[2]}/{n}.shp', F); print(n, len(F), F[0].shape)
