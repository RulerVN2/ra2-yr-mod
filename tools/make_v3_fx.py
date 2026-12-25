"""Hieu ung rieng cua V3 Launcher (docs/SOVIET.md), hinh tu ve, mau svafx.pal (1..31 lua, 33..63 khoi):
svv3to   roi be: luong lua phut xuong san xe, bui khoi xoe hai ben (Missile.TakeOffAnim, dat o duoi ten lua)
svv3tr   duoi ten lua: loi lua nong roi thanh cuon khoi trang xam no dan (Missile.TrailerAnim)
svv3h    cho trung: lon hon Apocalypse mot bac; svv3he: tinh nhue
svdmh    ten lua Dreadnought cho trung (ban 136), lon hon V3 mot bac; svdme: tinh nhue
Chay: python3 tools/make_v3_fx.py assets/soviet [ten...]
"""
import sys
from multiprocessing import Pool
import numpy as np
from make_apoc_fx import blast
from make_chrono_tank_fx import Ink
from make_orbital_fx import ease, shp
from make_tesla_fx import noise, smoke

def takeoff(N=20, seed=61):
    W, H = 104, 84; o = []; g = np.random.default_rng(seed); by = 10
    Q = [(g.uniform(0, 6.283), g.uniform(.5, 1.1), g.uniform(.7, 1.2), g.uniform(0, .3)) for _ in range(34)]
    for t in range(N):
        k = Ink(W, H); q = t / (N - 1); C = []
        for a, r, s, d in Q:
            u = np.clip((q - d * .5) / (1 - d * .5), 0, 1); e = ease(min(1, u * 1.7)); x = 36 * e * r * (.25 + .75 * (s % .17) / .17)
            if t: C.append((x * np.cos(a), by + x * np.sin(a) * .5 - 11 * u * s, 10.6 * s * (.45 + .7 * e) * (1 - .45 * u)))
        f = smoke(k, C, seed, 1., 9 * q, 1.15 * max(0, q - .42)**1.05) if C else np.zeros((H, W), np.uint8)
        if t < 8:
            n = noise(k, seed + 9, .7, 14 * q); u = t / 8; w = (6, 8, 8.4, 8, 7, 5.6, 4, 2.4)[t]; y = np.clip((k.y + 8) / 20, 0, 1)
            k.a = np.maximum(k.a, np.clip(1.4 - abs(k.x) / (w * (.55 + .9 * y)) + (n - .5) * .9, 0, 1) * (k.y > -10) * (k.y < by + 3) * (1.7 - 1.3 * u))              # cot lua
            k.a = np.maximum(k.a, np.clip(1.15 - np.hypot(k.x, (k.y - by) * 2.1) / (13 + 15 * ease(u)) + (n - .5) * (.5 + u), 0, 1) * (1.6 - 1.45 * u))                  # lua xoe tren san
        E = k.out(.27); o.append(np.where(E > 0, E, f))
    return o

def trail(N=17, seed=23):
    W = H = 34; o = []; g = np.random.default_rng(seed); Q = [(g.uniform(-1, 1), g.uniform(-1, 1), g.uniform(.7, 1.1)) for _ in range(8)]
    for t in range(N):
        k = Ink(W, H); q = t / (N - 1); C = [(x * (1.4 + 4.6 * q), y * (1.4 + 4 * q) - 3 * q, (3.4 + 5 * ease(q)) * s) for x, y, s in Q]; f = smoke(k, C, seed, .62, 5 * q, 1.35 * max(0, q - .18)**1.05) if t > 1 else np.zeros((H, W), np.uint8)
        if t < 5: n = noise(k, seed + 4, .5, 6 * q); k.a = np.maximum(k.a, np.clip(1.3 - np.hypot(k.x, k.y) / (4.6, 5.2, 4.8, 3.8, 2.6)[t] + (n - .5) * .5, 0, 1) * (1.8, 1.6, 1.15, .8, .5)[t])
        E = k.out(.27); o.append(np.where(E > 0, E, f))
    return o

def job(a):
    n, fn, k = a; F = fn(*k); shp(f'{sys.argv[1]}/{n}.shp', F); return n, len(F), F[0].shape

if __name__ == '__main__':
    with Pool(4) as p:
        for r in p.imap(job, [q for q in [('svv3to', takeoff, ()), ('svv3tr', trail, ()), ('svv3h', blast, (1.5, 22, 31, 1., 9)), ('svv3he', blast, (1.85, 25, 47, 1.05, 13)), ('svdmh', blast, (2.05, 26, 53, 1.05, 14)), ('svdme', blast, (2.35, 28, 59, 1.08, 16))] if len(sys.argv) < 3 or q[0] in sys.argv[2:]]): print(*r)
