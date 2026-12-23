"""Hieu ung rieng cua Apocalypse (docs/SOVIET.md), hinh tu ve:
svaf / svax   lua dau nong 8 huong, thuong va tinh nhue; cung cach ve voi make_muzzle.py, to hon mot bac
svaph/svaphe  cho trung phao: qua lua, vong bui tat ngang mat dat, manh vo keo khoi, cot khoi boc len
svapm         cho trung ten lua: cung kieu, nho va nhanh hon
svafx.pal     1..31 do tham, cam, vang, trang; 33..63 khoi nau xam toi den sang
Chay: python3 tools/make_apoc_fx.py assets/soviet
"""
import sys
import numpy as np
import make_muzzle as M
from make_chrono_tank_fx import Ink
from make_orbital_fx import ease, shp
from make_tesla_fx import noise, smoke
from make_wrecks import write_shp

SIZE = {'svaf': (44, 9.6, .84, 53), 'svax': (50, 11., .92, 71)}; W = 152

def muzzle(out):
    M.W, M.SIZE = W, SIZE; M.yy, M.xx = np.mgrid[0:W, 0:W] + .5 - W / 2
    for z in SIZE:
        for k, n in enumerate(M.DIRS): write_shp(f'{out}/{z}_{n}.shp', [M.frame(z, k, i) for i in range(M.N)])

def blast(z, N, seed, ring=1., bits=8):
    W, H = int(96 * z) // 2 * 2, int(104 * z) // 2 * 2; o = []; g0 = np.random.default_rng(seed); by = 7 * z                              # by: mat dat nam thap hon tam khung
    P = [(g0.uniform(-1, 1), g0.uniform(-1, .6), g0.uniform(.7, 1.15), g0.uniform(0, .5)) for _ in range(12)]; Q = [(j * 6.283 / 30 + g0.uniform(-.12, .12), g0.uniform(.72, 1.14), g0.uniform(.6, 1.35)) for j in range(30)]; D = [(g0.uniform(0, 6.283), g0.uniform(18, 33), g0.uniform(17, 34)) for _ in range(bits)]
    for t in range(N):
        k = Ink(W, H); q = t / (N - 1); e = ease(min(1, q * 2.2)); C = []
        if t:
            for a, r, s in Q: x = 29 * z * e * r * ring; C.append((x * np.cos(a), by + x * np.sin(a) * .5 - 4 * z * q, 7.6 * z * s * (.5 + .6 * e) * max(0, 1 - 1.75 * q)**.6 if q < .57 else 0))                               # vong bui
            for x, y, r, d in P: a = np.clip((q - .08) / .92, 0, 1); C.append((x * (6 + 8 * e) * z + 3 * a * z, by - 5 * z + (y * (4 + 5 * e) - 31 * a * (.6 + .5 * r)) * z, 11.5 * z * r * (.5 + .55 * e) * (1 - .4 * np.clip((a - .35 - d * .4) / .5, 0, 1))))
        bitsxy = [(np.cos(a) * r * z * u, by + np.sin(a) * r * z * .5 * u - (h * 3.2 * u - h * 3.4 * u * u) * z) for a, r, h in D for u in (min(1, q * 1.9),)]
        if 1 <= t and q < .55: C += [(x * v, by + (y - by) * v, 2.6 * z * (1 - q)) for x, y in bitsxy for v in (.78, .92)]
        C = [c for c in C if c[2] > 1]; f = smoke(k, C, seed, z, 10 * z * q, 1.1 * max(0, q - .25)**1.1) if C else np.zeros((H, W), np.uint8)
        hot = 9 if N > 14 else 6
        if t < hot:                                                       # lua: chop trang, qua lua cuon len roi do dan va bi khoi nuot
            u = t / hot; n = noise(k, seed + 40, z * .8, 12 * z * q); R = np.interp(t, [0, 1, 2, 4, hot], [14, 21, 21, 17, 9]) * z; cy = by - (5 + 17 * u) * z; d = np.hypot(k.x, (k.y - cy) * 1.05) / R; k.a = np.maximum(k.a, np.clip(1.25 - d + (n - .5) * (.4 + 1.5 * u), 0, 1)**.75 * (1.75, 1.7, 1.4, 1.2, 1., .84, .68, .52, .4)[t])
            if t < 4: k.a = np.maximum(k.a, np.clip(1 - np.hypot(k.x, (k.y - by) * 2) / ((24, 33, 36, 34)[t] * z), 0, 1)**1.2 * (1.5, 1.2, .8, .4)[t])                                                          # loe sat dat
        for (x, y) in bitsxy:
            if 1 <= t and q < .6: k.blob((x, y), 1.9 * z**.5, 1.5 * (1 - q * 1.3))
        E = k.out(.27); o.append(np.where(E > 0, E, f))
    return o

def palette():
    pal = np.zeros((256, 3)); v = np.linspace(0, 1, 31); S = [0, .22, .5, .75, 1]; K = np.array([(96, 18, 8), (206, 62, 14), (255, 146, 34), (255, 222, 110), (255, 252, 232)], float)
    for c in range(3): pal[1:32, c] = np.interp(v, S, K[:, c]); pal[33:64, c] = np.interp(v, [0, 1], [(34, 30, 28)[c], (188, 176, 160)[c]])
    return (pal / 4).astype(np.uint8).tobytes()

if __name__ == '__main__':
    o = sys.argv[1]; muzzle(o); open(o + '/svafx.pal', 'wb').write(palette())
    for n, a in (('svaph', (1.15, 20, 5)), ('svaphe', (1.4, 22, 9)), ('svapm', (.62, 13, 15, .9, 5))): F = blast(*a); shp(f'{o}/{n}.shp', F); print(n, len(F), F[0].shape)
