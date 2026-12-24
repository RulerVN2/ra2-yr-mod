"""Hinh cho phao Svarog cua Dong Au, tu ve:
ebsgs  qua dan do nong (1 khung, bang mau don vi)
ebsgt  cum hoi vang xanh keo theo dan, mau svwfx.pal
ebsgx  vu no hat nhan nho: loe sang, vong xung kich lan sat dat, cot khoi lun doi mu; thap va gon hon han nam cua Warhead Carrier (svwhx), mau svwfx.pal
Chay: python3 tools/make_svarog_fx.py assets/ebloc
"""
import sys
from multiprocessing import Pool
import numpy as np
from make_chrono_tank_fx import Ink
from make_flame_fx import puff
from make_orbital_fx import ease, shp
from make_tesla_fx import noise, smoke

def shell():
    y, x = np.mgrid[0:13, 0:13] - 6.; r = np.hypot(x, y); g = np.zeros((13, 13), np.uint8)
    for R, c in ((5.4, 189), (4.6, 187), (3.8, 185), (2.9, 181), (1.9, 176)): g[r < R] = c
    return g

def burst(part=slice(None), N=26, seed=31, Z=1.):
    """Z: ti le khong gian; ban nho cua Bombardier dung Z=.5 (make_nuclear_fx.py)"""
    W, H = (2 * round(v * Z / 2) for v in (190, 170)); o = []; g = np.random.default_rng(seed); by = 46 * Z; TAU = 6.2832
    R = [(j * TAU / 26 + g.uniform(-.1, .1), g.uniform(.84, 1.1), g.uniform(.7, 1.25)) for j in range(26)]; CAP = [(j * TAU / 8 + g.uniform(-.25, .25), g.uniform(.8, 1.15)) for j in range(8)]
    for t in range(N)[part]:
        k = Ink(W, H); q = t / (N - 1); C = []; up = ease(min(1, q * 1.7)); h = 50 * Z * up; cr = (12 + 17 * up) * Z; cy = by - 10 * Z - h; x = (14 + 52 * ease(min(1, q * 2))) * Z
        if t and q < .6: C += [(x * r * np.cos(a), by + x * r * np.sin(a) * .46 - 4 * Z * q, 10 * Z * s * (.6 + .5 * up) * max(0, 1 - 1.6 * q)**.45) for a, r, s in R]
        if t > 1:
            C += [(np.sin(i * 2.1 + 5 * q) * 2 * Z, by - 3 * Z - h * i / 5, (10 + 7 * (1 - i / 5)**2) * Z * (.6 + .5 * up)) for i in range(6)] + [(cr * .72 * np.cos(a), cy + cr * .3 * np.sin(a), cr * .5 * s) for a, s in CAP] + [(0, cy - cr * .2, cr * .62)]
        C = [c for c in C if c[2] > 1]; f = smoke(k, C, seed, 1.35, 24 * q, 1.35 * max(0, q - .45)**1.05) if C else np.zeros((H, W), np.uint8); n = noise(k, seed + 40, 1.1, 28 * q)
        if t < 5: k.a = np.maximum(k.a, np.clip(1.25 - np.hypot(k.x, (k.y - by + (6 + 4 * t) * Z) * 1.1) / Z / (20, 31, 32, 28, 22)[t] + (n - .5) * .5, 0, 1)**.8 * (1.8, 1.8, 1.5, 1.25, 1.)[t])
        if t > 1:
            z = max(0, 1 - (t - 2) / 13); k.a = np.maximum(k.a, np.clip(1.15 - np.hypot(k.x / (cr * .85), (k.y - cy - cr * .3) / (cr * .42)) + (n - .5) * 1.3, 0, 1) * 1.35 * z**1.1)
            k.a = np.maximum(k.a, np.clip((n - .56 + .18 * z) * 4, 0, 1) * (abs(k.x) < (8 + 6 * n) * Z) * (k.y > cy) * (k.y < by) * 1.05 * z)
        if 1 <= t < 9: u = (t - 1) / 8; r = (14 + 66 * ease(u)) * Z; k.ring((0, by - 1), r, r * .46, max(1.2, (2.8 - .2 * t) * Z**.5), 1.2 * (1 - u)**.8)
        E = k.out(.25); o.append(np.where(E > 0, E, f))
    return o

def job(i): return burst(slice(i, 26, 4))

if __name__ == '__main__':
    with Pool(4) as p: P = p.map(job, range(4))
    for n, F in (('ebsgs', [shell()]), ('ebsgt', puff(10, 23, .62)), ('ebsgx', [P[i % 4][i // 4] for i in range(26)])): shp(f'{sys.argv[1]}/{n}.shp', F); print(n, len(F), F[0].shape)
