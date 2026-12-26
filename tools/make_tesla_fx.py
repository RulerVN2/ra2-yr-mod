"""Hieu ung dan Tesla cua Rhino Tank. Hoc cach lam cua Mental Omega (hinh tu ve): KHONG co tia set noi hai xe. Lua nong va duong dan y het phat thuong,
chi cho trung doi thanh chop dien xanh co vai tia ngan, roi khoi xam tan di nhu cu no dan phao binh thuong.
svtht cho trung; svthte ban tinh nhue, to hon; svtst vai tia lua nho nhay tren ke dang choang.
svgzm chop o qua cau cua Tesla Groza khi phong dien; svgzh cho trung cua no: chop va tia bo lan sat dat, it khoi, khong no nhu dan phao. svvth ban nho cho Volt Trooper.
svtco qua cau dien bay cua Tesla Cannon (svbrp ban nho cho dai bac tay cua Boris), svtcm chop dau nong, svtch cho trung (chop to, tia bo lan 2 o, khoi thua).
Bang mau svtfx.pal: 1..31 cham, xanh dien, trang; 33..63 khoi xam tu toi den sang.
Chay: python3 tools/make_tesla_fx.py assets/soviet
"""
import sys
import numpy as np
from make_chrono_tank_fx import Ink, K
from make_orbital_fx import ease, shp

def arc(k, g, a, b, w, v, bend=.22, n=7, fork=.5):
    """tia dien gay khuc tu a den b, vien toi loi sang, thinh thoang re nhanh"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; m = np.array((-d[1], d[0])); t = np.linspace(0, 1, n); o = g.uniform(-bend, bend, n) * np.sin(np.pi * t)**.5; P = a + d * t[:, None] + m * o[:, None]
    for i in range(n - 1):
        f = 1 - .35 * t[i]; k.line(P[i], P[i + 1], w * 2.6 * f, v * .42); k.line(P[i], P[i + 1], w * f, v)
        if 0 < i < n - 2 and g.random() < fork / 2: q = P[i] + d * .22 + m * g.uniform(-.3, .3); k.line(P[i], q, w * 1.6, v * .4); k.line(P[i], q, w * .6, v * .8, v * .4)

def noise(k, seed, z, dy=0.):
    """nhieu bon tang muot, 0..1, troi len theo dy"""
    o = np.zeros_like(k.a); A = 0
    for n, (c, a) in enumerate(((9., 1.), (4.6, .6), (2.4, .36), (1.3, .2))):
        g = np.random.default_rng(seed + n).random((64, 64)); x, y = k.x / c / z + 32, (k.y + dy) / c / z + 32; i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x - i, y - j; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v); G = lambda b, d: g[(j + d) % 64, (i + b) % 64]
        o += a * ((G(0, 0) * (1 - u) + G(1, 0) * u) * (1 - v) + (G(0, 1) * (1 - u) + G(1, 1) * u) * v); A += a
    return o / A

def smoke(k, C, seed, z, dy, tear):
    """khoi: truong mat do = cum cau + nhieu, xe dan theo tear; do bong theo do doc, sang tu tren trai. Tra ve lop mau 33..63"""
    d = np.full_like(k.a, -9.)
    for x, y, r in C: d = np.maximum(d, 1 - np.hypot(k.x - x, (k.y - y) * 1.1) / r)
    n = noise(k, seed, z, dy); m = d + (n - .5) * 1.7 - tear; h = np.clip(m, 0, .8)**.5; gy, gx = np.gradient(h); lit = np.clip(.40 + (n - .45) * .9 + (gx * .55 + gy * .8) * 5.5 * z, .02, 1) * (.72 + .28 * np.clip(m * 2.2, 0, 1))
    B = lambda a: a.reshape(k.H, K, k.W, K).mean((1, 3)); q = (m > .08).astype(float); f = B(q); g = B(lit * q) / np.maximum(f, 1e-6)
    return np.where(f > .5, 33 + np.clip(np.round(g * 30), 0, 30), 0).astype(np.uint8)

def hit(z=1., N=15, seed=7):
    """khung 0..4 chop dien, tia ngan bat ra roi tat; tu khung 2 khoi bung, boc len, rach dan"""
    W, H = int(76 * z) // 2 * 2, int(84 * z) // 2 * 2; o = []; g0 = np.random.default_rng(seed); P = [(g0.uniform(-1, 1), g0.uniform(-1, 1), g0.uniform(.65, 1.1), g0.uniform(.75, 1.1), g0.uniform(0, .5)) for _ in range(11)]
    for t in range(N):
        k = Ink(W, H); q = t / (N - 1); C = []
        for x, y, r, b, d in P:
            a = np.clip((q - .1) / .9, 0, 1); e = ease(min(1, q * 2.4)); R = 10.5 * z * r * (.5 + .55 * e) * (1 - .35 * np.clip((a - .3 - d * .4) / .5, 0, 1))
            if t >= 1 and R > 1: C.append(((x * (4 + 8 * e) + 2.5 * a) * z, (y * (3 + 4 * e) - 15 * a * (.7 + .5 * r)) * z, R))
        f = smoke(k, C, seed, z, 9 * z * q, 1.15 * max(0, q - .22)**1.15) if C else np.zeros((H, W), np.uint8); g = np.random.default_rng(seed * 10 + t)
        if t < 7:
            u = t / 6; th = np.arctan2(k.y, k.x); w = sum(g.uniform(.4, 1) * np.cos(m * th + g.uniform(0, 6.283)) for m in (3, 5, 7, 11, 13)); rr = (16, 11, 9, 7, 5, 4, 3)[t] * z * (1 + .085 * w); k.a = np.maximum(k.a, (1.75, 1.6, 1.3, 1.1, .9, .7, .5)[t] * np.clip(1 - np.hypot(k.x, k.y / .9) / rr, 0, 1)**.8)
            for j in range((9, 7, 6, 4, 3, 2, 1)[t]):
                a = j * 2.4 + g.uniform(-.4, .4) + t; r = g.uniform(12, 19) * z * (1 - .2 * u); s = .15 + .45 * u; arc(k, g, (r * s * np.cos(a), r * s * np.sin(a) * .8), (r * np.cos(a), r * np.sin(a) * .8), .95, 1.25 - .5 * u, .34, 5, .3)
        for j in range(5):                                               # manh lua dien vang ra, roi xuong
            a = j * 1.257 + seed; e = ease(min(1, q * 2.2)); X, Y = 21 * z * e * np.cos(a), 12 * z * e * np.sin(a) + 26 * z * q * q - 5 * z * np.sin(min(1, q * 2.5) * np.pi)
            if 1 <= t < 8: k.blob((X, Y), 1.5, 1.4 * (1 - q * 1.5))
        E = k.out(.25); o.append(np.where(E > 0, E, f))
    return o

def stun(N=8):
    """vai tia lua dien nho, moi khung hai ba cho, doi cho lien tuc quanh mui va than xe"""
    o = []
    for t in range(N):
        g = np.random.default_rng(230 + t); k = Ink(56, 48)
        for j in range(3 if t % 2 else 2):
            a = 6.283 * (j / 3 + t * .37) + g.uniform(-.4, .4); c = np.array((17 * np.cos(a), 9 * np.sin(a) - 4)); b = g.uniform(0, 6.283); L = g.uniform(5, 9); d = np.array((np.cos(b), np.sin(b) * .8)) * L / 2; arc(k, g, c - d, c + d, .9, 1.25, .45, 5, .5)
        o.append(k.out(.3))
    return o

def corona(N=6, z=1.):
    """phong dien o qua cau: loi trang nho dan, tia ngan toa quanh roi tat"""
    o = []
    for t in range(N):
        g = np.random.default_rng(610 + t); k = Ink(int(40 * z) // 2 * 2, int(40 * z) // 2 * 2); u = t / (N - 1); k.blob((0, 0), (6.4 - 3.8 * u) * z, 1.8 - 1.0 * u)
        for j in range(((6, 6, 5, 4, 3, 2) if N == 6 else (8, 8, 7, 6, 4, 3, 2))[t]): a = j * 6.283 / 6 + t * .7 + g.uniform(-.35, .35); r = g.uniform(9, 14) * (1 - .25 * u) * z; arc(k, g, (2.4 * z * np.cos(a), 2.4 * z * np.sin(a)), (r * np.cos(a), r * np.sin(a)), 1.05, 1.4 - .55 * u, .3, 5, .4)
        o.append(k.out(.26))
    return o

def orb(N=8, z=1.):
    """qua cau dien dang bay: loi trang tron dac, quang xanh gon, ba tia ngan bam quanh doi cho moi khung"""
    o = []
    for t in range(N):
        g = np.random.default_rng(870 + t); k = Ink(int(32 * z), int(32 * z)); d = np.hypot(k.x, k.y) / z; k.a = np.maximum(k.a, np.clip(1.55 - d / 5.6, 0, 1.3)); k.a = np.maximum(k.a, .42 * np.clip(1 - (d - 5) / 3.2, 0, 1))
        for j in range(3): a = 6.283 * (j / 3 + t * .19) + g.uniform(-.4, .4); b = a + g.uniform(.7, 1.3); r = g.uniform(9.5, 12.5); arc(k, g, (6 * z * np.cos(a), 6 * z * np.sin(a)), (r * z * np.cos(b), r * z * np.sin(b)), .9, 1.1, .3, 5, .3)
        o.append(k.out(.26))
    return o

def ground(z=1., N=11, seed=31):
    """set danh xuong: chop dep, 7 tia ngoan ngoeo bo sat dat ra xa (mat dat nghieng nen dep mot nua), vai tan khoi mong bay len"""
    W, H = int(84 * z) // 2 * 2, int(64 * z) // 2 * 2; o = []; g0 = np.random.default_rng(seed); A = [(j * 6.283 / 7 + g0.uniform(-.3, .3), g0.uniform(24, 36) * z) for j in range(7)]
    for t in range(N):
        g = np.random.default_rng(seed * 7 + t); k = Ink(W, H); q = t / (N - 1); C = [((np.cos(a) * r * .24) * (1 + q), np.sin(a) * r * .13 - 15 * z * q, (6.6 + 5 * q) * z * (1 - .3 * q)) for a, r in A] if t > 1 else []
        f = smoke(k, C, seed, z, 7 * z * q, .95 * max(0, q - .2)**1.1) if C else np.zeros((H, W), np.uint8)
        if t < 8:
            u = t / 7; w = sum(g.uniform(.4, 1) * np.cos(m * np.arctan2(k.y, k.x) + g.uniform(0, 6.283)) for m in (3, 5, 7, 11)); R = (13, 12, 9, 7, 5, 4, 3, 2)[t] * z * (1 + .09 * w); k.a = np.maximum(k.a, (1.8, 1.6, 1.3, 1.1, .9, .7, .6, .5)[t] * np.clip(1 - np.hypot(k.x, k.y / .75) / R, 0, 1)**.8)
            for a, r in A[:(7, 7, 7, 6, 5, 3, 2, 1)[t]]: s, e = r * max(0, u * 1.2 - .25), r * min(1, .45 + u * 1.1); arc(k, g, (s * np.cos(a), s * np.sin(a) * .5), (e * np.cos(a), e * np.sin(a) * .5), 1.05, 1.35 - .6 * u, .2, 6, .45)
        E = k.out(.26); o.append(np.where(E > 0, E, f))
    return o

if __name__ == '__main__':
    for n, F in (('svgzm', corona()), ('svgzh', ground(1.3)), ('svgzhe', ground(1.65, 12, 43)), ('svvth', ground(.8, 9, 57)), ('svtht', hit()), ('svthte', hit(1.4, 17, 11)), ('svtst', stun()), ('svtco', orb()), ('svbrp', orb(z=.625)), ('svtcm', corona(7, 1.7)), ('svtch', ground(2.05, 14, 77))): shp(f'{sys.argv[1]}/{n}.shp', F)
    v = np.linspace(0, 1, 31)[:, None]; pal = np.zeros((256, 3)); lo, mid, hi = np.array([(26, 34, 130), (84, 132, 255), (240, 248, 255)], float)
    pal[1:32] = np.where(v < .55, lo + (mid - lo) * v / .55, mid + (hi - mid) * (v - .55) / .45); pal[33:64] = np.array((44, 44, 52.)) + (np.array((206, 206, 212.)) - (44, 44, 52)) * v
    open(sys.argv[1] + '/svtfx.pal', 'wb').write((pal / 4).astype(np.uint8).tobytes())
