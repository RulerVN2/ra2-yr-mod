"""Hieu ung cua Liquidator, bang mau svlqfx.pal 1..31 (xanh la vang, mau cua phong xa; khac xanh dien cua Tesla va cam cua napalm).
svlqh cho tia trung: chop nho, vai giot ban ra, hoi phong xa boc len tu vet nhiem; svlqd phat xa khi trien khai: hai vong mong lan sat dat.
Chay: python3 tools/make_liquidator_fx.py assets/soviet
"""
import sys
import numpy as np
from make_chrono_tank_fx import Ink
from make_orbital_fx import ease, shp

def palette():
    K = ((0, (96, 146, 40)), (.3, (120, 190, 40)), (.6, (164, 236, 48)), (.82, (212, 255, 84)), (1, (252, 255, 224))); x = np.linspace(0, 1, 31); P = np.zeros((256, 3)); P[1:32] = np.stack([np.interp(x, [k for k, _ in K], [c[i] for _, c in K]) for i in range(3)], 1); P[0] = (0, 0, 255)
    return (P / 4).clip(0, 63).astype(np.uint8).tobytes()

def hit():
    g = np.random.default_rng(5); D = [(i * 6.283 / 8 + g.uniform(-.3, .3), g.uniform(9, 17), g.uniform(5, 11)) for i in range(8)]; W = [(g.uniform(-9, 9), g.uniform(-3, 5), g.uniform(0, 9), g.uniform(3.4, 5.4), g.uniform(-1, 1)) for _ in range(9)]; o = []
    for t in range(24):
        k = Ink(64, 64); C = 10; q = t / 6
        if q < 1: k.blob((0, C - 5), 13 * (1 - q)**.6 + 1, 1.4 * (1 - q)); k.ring((0, C), 4 + 13 * ease(q), 2 + 6.5 * ease(q), 1.5, .9 * (1 - q))
        if t < 11:
            u = t / 11
            for a, r, h in D: k.blob((r * ease(u * 1.2) * np.cos(a), C + r * ease(u * 1.2) * np.sin(a) * .5 - 4 * h * u * (1 - u)), 2.1 * (1 - .4 * u), 1.15 * (1 - u * .8))
        for x, y, b, r, s in W:
            u = (t - b) / 14
            if 0 < u < 1: k.blob((x + 3 * s * np.sin(3 * u + x), C + y - 25 * u), r * (.7 + .8 * u), .62 * np.sin(np.pi * u)**.8)
        o.append(k.out())
    return o

def field():
    g = np.random.default_rng(9); M = [(g.uniform(0, 6.283), g.uniform(.2, .95), g.uniform(0, 10)) for _ in range(90)]; o = []
    for t in range(26):
        k = Ink(400, 220)
        for d in (0, 5):
            u = (t - d) / 18
            if 0 <= u < 1: r = 12 + 172 * ease(u); k.ring((0, 0), r, r * .5, 4.6 - 2.6 * u, 1.05 * (1 - u)**.7)
        for a, r, b in M:
            u = (t - b) / 13
            if 0 < u < 1: k.blob((180 * r * np.cos(a), 90 * r * np.sin(a) - 12 * u), 2.6, 1.1 * np.sin(np.pi * u))
        if t < 6: k.blob((0, 0), 20 * (1 - t / 6), 1.3 * (1 - t / 6), .5)
        o.append(k.out())
    return o

if __name__ == '__main__':
    open(sys.argv[1] + '/svlqfx.pal', 'wb').write(palette())
    for n, f in (('svlqh', hit), ('svlqd', field)): F = f(); shp(f'{sys.argv[1]}/{n}.shp', F); print(n, len(F), F[0].shape)
