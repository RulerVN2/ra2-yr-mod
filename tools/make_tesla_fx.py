"""Hieu ung dan Tesla cua Rhino Tank, ve rieng, gon nhe: svtmz chop dau nong, svtht cho trung no thanh tia dien, svtst dien chay quanh ke dang choang.
Bang mau svtfx.pal 1..31: cham, xanh dien, trang; dam va tim hon mau thoi gian (euprfx.pal) cua Chau Au de khong lan hai phe.
Chay: python3 tools/make_tesla_fx.py assets/soviet
"""
import sys
import numpy as np
from make_chrono_tank_fx import Ink
from make_orbital_fx import ease, shp

def arc(k, g, a, b, w, v, bend=.22, n=7, fork=.5):
    """tia dien gay khuc tu a den b, vien toi loi sang, thinh thoang re nhanh"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; m = np.array((-d[1], d[0])); t = np.linspace(0, 1, n); o = g.uniform(-bend, bend, n) * np.sin(np.pi * t)**.5; P = a + d * t[:, None] + m * o[:, None]
    for i in range(n - 1):
        f = 1 - .35 * t[i]; k.line(P[i], P[i + 1], w * 2.6 * f, v * .42); k.line(P[i], P[i + 1], w * f, v)
        if 0 < i < n - 2 and g.random() < fork / 2: q = P[i] + d * .22 + m * g.uniform(-.3, .3); k.line(P[i], q, w * 1.6, v * .4); k.line(P[i], q, w * .6, v * .8, v * .4)

def muzzle(N=7):
    o = []
    for t in range(N):
        q = t / (N - 1); g = np.random.default_rng(40 + t); k = Ink(56, 56); k.blob((0, 0), 11 * (1 - q)**.7 + 1, 1.35 * (1 - q * .8))
        for j in range(6 - t // 2): a = g.uniform(0, 6.283); r = g.uniform(9, 20) * (1 - .3 * q); arc(k, g, (0, 0), (r * np.cos(a), r * np.sin(a) * .8), 1.1, 1.1 * (1 - q * .7), .3, 5)
        o.append(k.out())
    return o

def hit(N=10):
    o = []
    for t in range(N):
        q = t / (N - 1); g = np.random.default_rng(80 + t); k = Ink(76, 68); k.blob((0, 0), 15 * (1 - q)**.8 + .5, 1.4 * (1 - q)); k.ring((0, 5), 5 + 24 * ease(q), 2.5 + 12 * ease(q), 1.5, .8 * (1 - q)**1.3)
        for j in range(max(2, 8 - t)): a = (j + g.uniform(-.3, .3)) * 6.283 / max(2, 8 - t); r = (10 + 18 * ease(min(1, q * 1.8))) * g.uniform(.7, 1.1); s = .25 + .5 * q; arc(k, g, (r * s * np.cos(a), r * s * np.sin(a) * .7), (r * np.cos(a), r * np.sin(a) * .7 + 2 * q), 1.2 * (1 - .4 * q), 1.15 * (1 - q * .75), .3, 6)
        o.append(k.out())
    return o

def stun(N=8):
    """dien bo quanh than xe: moi khung ba tia ngan om theo mat elip, doi cho lien tuc"""
    o = []
    for t in range(N):
        g = np.random.default_rng(130 + t); k = Ink(72, 60)
        for j in range(3):
            a = 6.283 * (j / 3 + t * .19) + g.uniform(-.3, .3); L = g.uniform(.8, 1.4); P = lambda x: (24 * np.cos(x), 12.5 * np.sin(x) - 5); arc(k, g, P(a), P(a + L), 1.15, 1.15, .3, 7, .8); k.blob(P(a + L), 3.2, 1.2)
        x = g.uniform(-14, 14); arc(k, g, (x, -16), (x + g.uniform(-9, 9), 2), 1., .95, .3, 6)
        o.append(k.out())
    return o

if __name__ == '__main__':
    for n, f in (('svtmz', muzzle), ('svtht', hit), ('svtst', stun)): shp(f'{sys.argv[1]}/{n}.shp', f())
    v = np.linspace(0, 1, 31)[:, None]; pal = np.zeros((256, 3)); lo, mid, hi = np.array([(26, 24, 120), (84, 112, 255), (240, 246, 255)], float)
    pal[1:32] = np.where(v < .55, lo + (mid - lo) * v / .55, mid + (hi - mid) * (v - .55) / .45); open(sys.argv[1] + '/svtfx.pal', 'wb').write((pal / 4).astype(np.uint8).tobytes())
