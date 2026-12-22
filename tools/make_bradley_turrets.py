"""Cac thap cua Bradley theo he IFV: 1 sung may, 2 can sua chua, 3 cong nghe cao, 4 be ten lua nang.
Thap 0 (usbrdtur) la mau goc, khong dung toi. In ra diem ban (FLH) de chep vao artmod.ini.
Chay: python3 tools/make_bradley_turrets.py <normals.json> <assets/usa_t1>
"""
import json, shutil, sys
import numpy as np
from polish_abrams import load, save

nj, d = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])[:244]; head, L = load(f'{d}/usbrdtur.vxl'); tail = L[0][0]; CY = 7
G = np.mgrid[0:44, 0:33, 0:26].astype(float); X, Y, Z = G[0], G[1] - 9 - CY, G[2]             # Y tinh tu truc thap
LT, MD, DK, GR, BK, TM = 91, 93, 95, 55, 60, 20

class Tur:
    def __init__(s): s.c = np.zeros(X.shape, int)
    def put(s, m, c): s.c[m] = c
    def box(s, a, b, c): s.put((X >= a[0]) & (X <= b[0]) & (Y >= a[1]) & (Y <= b[1]) & (Z >= a[2]) & (Z <= b[2]), c)
    def cap(s, a, b, r, c, r2=None):
        a, b = np.array(a, float), np.array(b, float); v = b - a; t = np.clip(((X - a[0]) * v[0] + (Y - a[1]) * v[1] + (Z - a[2]) * v[2]) / max(v @ v, 1e-6), 0, 1); R = r + ((r if r2 is None else r2) - r) * t
        s.put((X - a[0] - t * v[0]) ** 2 + (Y - a[1] - t * v[1]) ** 2 + (Z - a[2] - t * v[2]) ** 2 <= R * R, c)
    def tube(s, x0, x1, y, z, r, c, rise=0):
        s.put((X >= x0) & (X <= x1) & ((Y - y) ** 2 + (Z - z - (X - x0) * rise) ** 2 <= r * r), c)
    def base(s, h=5):
        for z in range(h + 1):
            w = 6.4 - .45 * z; f = 19 - .9 * z; b = 4 + .35 * z; m = (Z == z) & (np.abs(Y) <= w) & (X >= b) & (X <= f) & (X + np.abs(Y) <= f + 3.2) & (X - np.abs(Y) >= b - 4.5)
            s.put(m, 53 if z == 0 else MD if z < h else LT)
        s.put((s.c > 0) & (X >= 7) & (X <= 9) & (Z >= 1) & (np.abs(Y) > 3), TM)                  # vach mau phe
        s.box((3, -4, 1), (5, 4, 3), GR); s.box((3, -4, 2), (3, 4, 2), BK)                         # gio do phia sau
    def save(s, name, up=0):
        if up: s.c = np.roll(s.c, up, 2); s.put((s.c == 0) & (Z < up) & ((X - 11) ** 2 + Y ** 2 <= 34), 54)      # nang thap len, them vanh xoay
        o = s.c > 0; q = np.pad(o, 2).astype(float); inner = np.ones(o.shape, bool); g = np.zeros((3,) + o.shape)
        for ax in range(3):
            for k in (-2, -1, 1, 2):
                r = np.roll(q, -k, ax)[2:-2, 2:-2, 2:-2]; g[ax] -= r * np.sign(k)
                if abs(k) == 1: inner &= r > 0
        V = {}
        for x, y, z in zip(*np.where(o & ~inner)):
            n = g[:, x, y, z] + (0, 0, .15); n = n / (np.linalg.norm(n) or 1); V[int(x), int(y) - 9, int(z)] = [int(s.c[x, y, z]), int(np.argmax(nn @ n))]
        save(f'{d}/{name}.vxl', head, [(tail, V)]); shutil.copy(f'{d}/usbrdtur.hva', f'{d}/{name}.hva'); a = np.array(list(V)); print(name, len(V), a.min(0), a.max(0))

def flh(x, y, z): return f'{round((-14.92 + (x + .5) * .988) * 6.034)},{round(y * .961 * 6.034)},{round((17.75 + (z + .5) * .951) * 6.034)}'

# 1: phao tu dong
t = Tur(); t.base()
t.box((15, -2, 1), (20, 2, 6), DK); t.box((16, -2, 6), (19, 2, 6), MD); t.tube(20, 25, 0, 3.5, 2.0, GR); t.tube(25, 34, 0, 3.5, 1.2, 57); t.tube(32, 34, 0, 3.5, 1.8, BK)
for x in (22, 24): t.tube(x, x, 0, 3.5, 2.0, 59)
for s in (-1, 1): t.box((9, min(5 * s, 8 * s), 1), (15, max(5 * s, 8 * s), 4), GR); t.box((9, min(5 * s, 8 * s), 4), (15, max(5 * s, 8 * s), 4), 53); t.box((11, 8 * s, 2), (13, 8 * s, 2), 182)    # hop dan
t.cap((9, -2.5, 6), (9, -2.5, 6), 2.3, GR); t.box((12, 2, 6), (14, 4, 8), DK); t.box((14, 2, 7), (14, 4, 7), 196)                                   # nap thap, kinh ngam
t.save('usbrdtur1', 3); print('sung', flh(34, 0, 6.5))
# 2: can sua chua
t = Tur(); t.base(4)
t.cap((8, 0, 4), (8, 0, 7), 3.2, GR); t.cap((8, 0, 8), (16, 0, 15), 1.9, 182); t.cap((16, 0, 15), (28, 0, 9), 1.5, 182)
t.put((t.c == 182) & (((X + Z * .4) // 2.5) % 2 == 0), BK); t.cap((16, -1.5, 15), (16, 1.5, 15), 2.2, DK); t.cap((8, -2.5, 7.5), (8, 2.5, 7.5), 2.0, DK)
t.cap((10, 0, 7), (15, 0, 12), .9, 54); t.box((27, -2, 7), (29, 2, 9), GR); t.box((29, -2, 5), (31, -2, 8), 57); t.box((29, 2, 5), (31, 2, 8), 57); t.cap((30, 0, 7), (30, 0, 7), .9, 196)   # mo kep, dau han
for s in (-1, 1): t.box((11, min(3 * s, 6 * s), 4), (16, max(3 * s, 6 * s), 6), MD); t.box((11, min(3 * s, 6 * s), 6), (16, max(3 * s, 6 * s), 6), LT); t.box((13, 6 * s, 5), (14, 6 * s, 5), 182)
t.save('usbrdtur2'); print('sua', flh(30, 0, 7))
# 3: cong nghe cao
t = Tur(); t.base()
t.cap((12, 0, 5), (12, 0, 6), 4.2, MD); t.tube(14, 26, 0, 7, 2.4, 192)
for x, r in ((14, 3.9), (18, 3.7), (22, 3.5)): t.tube(x, x + 1, 0, 7, r, DK if x % 2 else GR)
t.tube(26, 28, 0, 7, 3.2, LT); t.tube(28, 28, 0, 7, 2.2, 192); t.tube(29, 29, 0, 7, 1.3, 38)
for s in (-1, 1): t.cap((7, 4.2 * s, 6), (13, 4.2 * s, 6), 1.9, GR); t.tube(9, 9, 4.2 * s, 6, 2.0, 193); t.tube(11, 11, 4.2 * s, 6, 2.0, 193); t.cap((14, 3.4 * s, 6), (17, 2 * s, 7), .8, 57)        # tu dien va day dan
t.box((8, -1, 9), (13, 1, 10), DK); t.box((9, 0, 11), (12, 0, 11), 193)
t.save('usbrdtur3', 3); print('cn cao', flh(29, 0, 10))
# 4: be ten lua nang
t = Tur(); t.base(4); t.box((9, -3, 4), (15, 3, 8), GR); t.box((12, -2, 8), (16, 2, 10), DK); t.box((16, -1, 9), (16, 1, 9), 196)
for s in (-1, 1):
    for z in range(4, 14):
        for x in range(8, 25):
            zz = z + (x - 8) // 6; e = z in (4, 13); y0, y1 = sorted((3.6 * s, 10.4 * s)); m = (X == x) & (Z == zz) & (Y >= y0 + e) & (Y <= y1 - e); t.put(m, TM if 11 <= x <= 13 and z > 5 else LT if z == 13 else BK if x in (8, 24) else DK if x in (18, 9) else MD)
    for y in (5.2, 8.8):
        for z in (6.2, 10.8): t.put((X >= 24) & (X <= 24) & ((Y - y * s) ** 2 + (Z - z - 2) ** 2 <= 2.2), 200); t.put((X == 25) & ((Y - y * s) ** 2 + (Z - z - 2) ** 2 <= .8), 202)
t.save('usbrdtur4'); print('ten lua', flh(25, 7, 10.5))
