"""Hieu ung cua Prism Gunship, bang mau euprfx.pal 1..31 (xanh bang, dung chung voi Prism Trooper va Chrono Tank).
eupgmz chop o dau hai ray; eupght cho trung: manh pha le vo ra tren mot vong dep sat dat; eupgsc man khuc xa: buc tuong tam giac mo ra quanh xe roi tat; eupgsi dau tinh tren don vi dang duoc che.
Goi goc dung no va ngoi sao 120 diem anh phu kin don vi; o day gon lai nhu cac vu khi khac (docs/LASER.md).
Chay: python3 tools/make_prism_gunship_fx.py assets/allied
"""
import sys
import numpy as np
from make_chrono_tank_fx import Ink, shard
from make_orbital_fx import ease, shp

def muzzle():
    o = []
    for t in range(7):
        q = t / 6; k = Ink(56, 56); k.blob((0, 0), 7.5 * (1 - q)**.8 + 1, 1.35 * (1 - q * .8))
        for j in range(6): a = j * np.pi / 3 + .26; L = (17 if j % 3 == 0 else 11) * (.55 + .45 * ease(q * 2)) * (1 - q * .5); k.line((0, 0), (L * np.cos(a), L * np.sin(a) * .85), 2.2 * (1 - q * .7), 1.05 * (1 - q), .1)
        o.append(k.out())
    return o

def hit():
    g = np.random.default_rng(21); S = [(i * 6.283 / 9 + g.uniform(-.2, .2), g.uniform(.7, 1.15), g.uniform(8, 14)) for i in range(9)]; M = [(g.uniform(0, 6.283), g.uniform(16, 32)) for _ in range(14)]; o = []
    for t in range(13):
        q = t / 12; k = Ink(92, 72); k.blob((0, 0), 17 * (1 - q)**.7 + .5, 1.35 * (1 - q)**1.1, .7); r = 8 + 27 * ease(q * 1.15); k.ring((0, 0), r, r * .5, 2.4 * (1 - q) + .6, .8 * (1 - q)**1.2)
        for a, s, L in S: r = 3 + 21 * s * ease(q * 1.25); shard(k, (r * np.cos(a), r * np.sin(a) * .55 - 9 * np.sin(np.pi * min(1, q * 1.1)) + 4 * q), a - .35 * np.cos(a), L * (1 - .72 * q), 2.7 * (1 - .4 * q), 1.08 - .85 * q)
        for a, r in M: k.blob((r * ease(q * 1.3) * np.cos(a), r * ease(q * 1.3) * np.sin(a) * .55 - 10 * q * (1 - q) * 3), 1.6, 1.05 * (1 - q))
        o.append(k.out())
    return o

RX, RY, N = 170, 85, 18                                                 # 4 o, cung ti le voi Chrono Overdrive
def screen():
    g = np.random.default_rng(8); lit = g.uniform(0, 1, (N, 2)); o = []
    for t in range(18):
        op = ease(min(1, (t + 1) / 6)); fade = np.clip((18 - t) / 6, 0, 1); k = Ink(420, 300); C = 24; H = 30 * ease(min(1, max(0, t - 1) / 6))
        lo = [(RX * op * np.cos(a), C + RY * op * np.sin(a)) for a in np.arange(N) * 2 * np.pi / N]; hi = [(RX * op * .90 * np.cos(a), C + RY * op * .90 * np.sin(a) - H) for a in (np.arange(N) + .5) * 2 * np.pi / N]
        for i in range(N):
            j = (i + 1) % N; back = .62 if lo[i][1] < C else 1.; gl = lambda u: .30 + .34 * max(0, np.sin(6.283 * (u + t / 9)))**3
            if t > 0: k.poly([lo[i], lo[j], hi[i]], gl(lit[i, 0]) * fade * back); k.poly([hi[i], hi[j], lo[j]], gl(lit[i, 1]) * .8 * fade * back)
            for a, b, w, v in ((lo[i], lo[j], 1.8, 1.), (lo[i], hi[i], 1.2, .8), (hi[i], lo[j], 1.2, .8), (hi[i], hi[j], 1.2, .9)): k.line(a, b, w, v * fade * back)
        if t < 5: k.blob((0, C), 26 * (1 - t / 5), 1.2 * (1 - t / 5), .5)
        o.append(k.out(.17))
    return o

def icon():
    k = Ink(96, 48); x, y = -35.5, -1.5; T = [(x + 7 * np.cos(a), y + 6.4 * np.sin(a) + 1) for a in np.radians((-90, 30, 150))]
    k.poly(T, .42)
    for i in range(3): k.line(T[i], T[(i + 1) % 3], 1.5, 1.05)
    k.line((x - 11, y + 3), (x - 3, y + .5), 1.4, 1.)
    for d in (-2.6, 1, 4.6): k.line((x + 3, y + .5), (x + 11, y + d), 1.2, .95, .7)
    return [k.out(.3)]

if __name__ == '__main__':
    for n, f in (('eupgmz', muzzle), ('eupght', hit), ('eupgsc', screen), ('eupgsi', icon)): F = f(); shp(f'{sys.argv[1]}/{n}.shp', F); print(n, len(F), F[0].shape)
