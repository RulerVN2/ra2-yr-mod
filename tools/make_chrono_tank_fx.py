"""Hieu ung cua Chrono Tank. Hoc cach lam cua Mental Omega (hinh tu ve): tia manh, chop dau nong nho, chop trung nho, khong phu nen.
euchmz chop dau nong; euchht cho trung: manh bang vo ra; euchfz bang bam quanh chan ke dang dong cung (lap); eucher muc tieu bi rut khoi thoi gian: vong sap vao trong (euchei: ban nho cho linh);
euchhl song hoi mau quanh xe (3 o); euchhs dom sang bay len tu quan duoc hoi mau (khong dung dau cong).
Bang mau: euprfx.pal 1..31 (xanh bang) cho dong bang va xoa so; euchfx.pal 1..31 (ngoc bac, nhu Chrono Rewind) cho hoi mau.
Chay: python3 tools/make_chrono_tank_fx.py assets/allied
"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from make_orbital_fx import ease, shp

K = 4
class Ink:
    def __init__(s, W, H): s.W, s.H = W, H; s.a = np.zeros((H * K, W * K)); s.y, s.x = (np.mgrid[0:H * K, 0:W * K] + .5) / K; s.x -= W / 2; s.y -= H / 2
    def poly(s, pts, v):
        im = Image.new('L', (s.W * K, s.H * K)); ImageDraw.Draw(im).polygon([((x + s.W / 2) * K, (y + s.H / 2) * K) for x, y in pts], fill=255); s.a = np.maximum(s.a, np.array(im) / 255. * v)
    def line(s, a, b, w, v0, v1=None):
        a, b = np.array(a, float), np.array(b, float); d = b - a; L = d @ d + 1e-9; t = np.clip(((s.x - a[0]) * d[0] + (s.y - a[1]) * d[1]) / L, 0, 1); q = np.hypot(s.x - a[0] - t * d[0], s.y - a[1] - t * d[1]); v1 = v0 if v1 is None else v1; s.a = np.maximum(s.a, np.clip(w / 2 - q + .5, 0, 1) * (v0 + (v1 - v0) * t))
    def blob(s, c, r, v, f=1.): q = np.hypot(s.x - c[0], (s.y - c[1]) / f) / r; s.a = np.maximum(s.a, v * np.clip(1 - q, 0, 1)**.8)
    def ring(s, c, rx, ry, w, v): q = np.hypot((s.x - c[0]) / rx, (s.y - c[1]) / ry); g = np.hypot((s.x - c[0]) / rx**2, (s.y - c[1]) / ry**2) / np.maximum(q, .01); s.a = np.maximum(s.a, np.clip(w / 2 - abs(q - 1) / np.maximum(g, .01) + .4, 0, 1) * v)
    def comet(s, c, rx, ry, w, v, a0, n=2, L=2.2):
        """vong gom n vet sao choi: dau sang, duoi mo"""
        q = np.hypot((s.x - c[0]) / rx, (s.y - c[1]) / ry); g = np.hypot((s.x - c[0]) / rx**2, (s.y - c[1]) / ry**2) / np.maximum(q, .01); th = (a0 - np.arctan2((s.y - c[1]) / ry, (s.x - c[0]) / rx)) % (6.2832 / n); tail = np.clip(1 - th / L, 0, 1); s.a = np.maximum(s.a, np.clip(w * (.45 + .55 * tail) / 2 - abs(q - 1) / np.maximum(g, .01) + .4, 0, 1) * v * tail**.8 * (tail > 0))
    def out(s, cut=.2): q = s.a.reshape(s.H, K, s.W, K).mean((1, 3)); return np.where(q > cut, 1 + np.clip((q - cut) / (1 - cut), 0, 1) * 30, 0).astype(np.uint8)

def shard(k, c, a, L, w, v):
    """manh pha le: thoi dai hai mat sang toi"""
    d = np.array((np.cos(a), np.sin(a))); n = np.array((-d[1], d[0])); c = np.array(c, float); m = c + d * L * .38
    k.poly([c, m + n * w, c + d * L], v); k.poly([c, m - n * w, c + d * L], v * .6)

def muzzle():
    o = []
    for t in range(6):
        k = Ink(40, 40); q = t / 5; k.blob((0, 0), 6.5 * (1 - q * .7), 1.25 * (1 - q * .6)); k.ring((0, 0), 3 + 8 * ease(q), 3 + 8 * ease(q), 1.3, .75 * (1 - q)); o.append(k.out())
    return o

def hit():
    g = np.random.default_rng(5); S = [(i * 6.283 / 7 + g.uniform(-.25, .25), g.uniform(.75, 1.2), g.uniform(5, 9)) for i in range(7)]; M = [(g.uniform(0, 6.283), g.uniform(8, 17)) for _ in range(9)]; o = []
    for t in range(10):
        q = t / 9; k = Ink(52, 48); k.blob((0, 0), 9 * (1 - q)**.7 + .5, 1.3 * (1 - q))
        for a, s, L in S: r = 2 + 13 * s * ease(q * 1.2); shard(k, (r * np.cos(a), r * np.sin(a) * .75 + 5 * q * q), a, L * (1 - .7 * q), 1.8 * (1 - .4 * q), 1.05 - .8 * q)
        for a, r in M: k.blob((r * ease(q * 1.3) * np.cos(a), r * ease(q * 1.3) * np.sin(a) * .7 + 7 * q * q), 1.5, 1.1 * (1 - q))
        o.append(k.out())
    return o

def frost(N=16):
    """vanh bang quanh chan, anh sang chay vong; vi tri dung yen de trong nhu bi khoa lai"""
    g = np.random.default_rng(9); S = [(i * 6.283 / 11 + g.uniform(-.16, .16), g.uniform(8, 15), g.uniform(2.4, 3.4), g.uniform(-.2, .2)) for i in range(11)]; o = []
    for t in range(N):
        k = Ink(68, 60)
        for a, L, w, l in S:
            x, y = 26 * np.cos(a), 13 * np.sin(a); s = max(0, np.cos(a - t * 6.283 / N))**6
            if y < -5: L *= .5; w *= .7
            shard(k, (x, y + 2), -np.pi / 2 + l + .25 * np.cos(a), L, w, .74 + .42 * s); shard(k, (x + 3.2, y + 3), -np.pi / 2 + l + .45, L * .6, w * .8, .62 + .4 * s)
        o.append(k.out())
    return o

def erase(N=18):
    """rut khoi thoi gian: ba vong ngang sap vao truc giua, bui bi hut vao, cot sang khep lai thanh diem"""
    g = np.random.default_rng(3); M = [(g.uniform(0, 6.283), g.uniform(22, 44), g.uniform(-34, 8), g.uniform(0, .3)) for _ in range(34)]; o = []
    for t in range(N):
        q = t / (N - 1); k = Ink(104, 100); C = 0
        for z, d in ((0, 0), (-15, .07), (-30, .14)):
            p = np.clip((q - d) / .55, 0, 1); r = 34 * (1 - ease(p)) + 1.5
            if p < 1: k.comet((0, C + z * (1 - .5 * p)), r, r * .5, 3, .8 + .35 * p, 7 * p + z)
        sh = np.clip(1 - q / .5, 0, 1); k.blob((0, C - 11), 4 + 24 * sh, 1.0 * sh**.5, .72)                 # bong muc tieu con lai, teo dan
        for a, r, z, d in M:
            p = np.clip((q - d) / .5, 0, 1)
            if 0 < p < 1:
                P = lambda e: (r * (1 - e)**1.2 * np.cos(a + 2.6 * e), C - 14 + (z + 14) * (1 - e) + r * .5 * (1 - e)**1.2 * np.sin(a + 2.6 * e)); e = ease(p) ; k.line(P(max(0, e - .12)), P(e), 1.4, .25, .95)
        p = np.clip((q - .3) / .32, 0, 1); f = np.clip((q - .62) / .38, 0, 1); h = 30 * p * (1 - ease(f)); k.blob((0, C - 14), max(1, 5 + 7 * p * (1 - f)), 1.3 * p * (1 - f)); k.line((0, C - 14 - h), (0, C - 14 + h * .5), 2.4 * (1 - f) + .3, 1.1 * p * (1 - f * .7))
        if f > 0: k.ring((0, C), 30 * ease(f), 15 * ease(f), 1.2, .8 * (1 - f))
        o.append(k.out())
    return o

def small():
    """ban cho bo binh chet vi tia: cung hinh, bang nua"""
    return [(lambda q: np.where((q > 0).reshape(50, 2, 52, 2).mean((1, 3)) >= .5, q.reshape(50, 2, 52, 2).max((1, 3)), 0).astype(np.uint8))(f) for f in erase()]

def wave(N=16, R=3.):
    """song mong loang ra 3 o: mep truoc sang, sau lung tan thanh soi nhu mat nuoc; ngoc bac"""
    from make_chrono_fx import field
    f, h = field(21), field(22); o = []; g = np.random.default_rng(8); M = [(g.uniform(0, 6.283), g.uniform(.3, 1)) for _ in range(26)]
    for t in range(N):
        q = t / (N - 1); k = Ink(276, 152); r = R * ease(q * 1.25) + .15; v = 1 - np.clip((q - .45) / .55, 0, 1); u, w = k.x / 42.43, k.y / 21.21; d = np.hypot(u, w); e = r - d + .035 * f(u, w)
        k.a = np.maximum(np.clip(1 - abs(e) / .075, 0, 1) * .95 * v, np.where(e > 0, np.clip(1 - e / 1.1, 0, 1)**1.4 * np.clip(1 - abs(h(u * 1.4, w * 1.4)) / .34, 0, 1) * .8 * v, 0))
        for a, s in M: x, y = r * s * 42.43 * np.cos(a), r * s * 21.21 * np.sin(a); k.line((x, y - 16 * q), (x, y - 16 * q - 5), 1.4, .9 * v, .25 * v)
        o.append(k.out())
    return o

def mend(N=14):
    """dom sang xoay nhe bay len tu don vi"""
    o = []; S = [(i * 6.283 / 7, i % 3 * .1) for i in range(7)]
    for t in range(N):
        k = Ink(52, 64); q = t / (N - 1)
        for a, d in S:
            p = np.clip((q - d) / .75, 0, 1)
            if 0 < p < 1: P = lambda e: (17 * np.cos(a + 1.8 * e) * (1 - .35 * e), 4 + 8 * np.sin(a + 1.8 * e) - 32 * e); v = np.sin(p * np.pi)**.6; k.line(P(max(0, p - .16)), P(p), 1.9, .2, 1. * v); k.blob(P(p), 2.8, 1.3 * v)
        o.append(k.out())
    return o

if __name__ == '__main__':
    for n, f in (('euchmz', muzzle), ('euchht', hit), ('euchfz', frost), ('eucher', erase), ('euchei', small), ('euchhl', wave), ('euchhs', mend)): F = f(); shp(f'{sys.argv[1]}/{n}.shp', F); print(n, len(F), F[0].shape)
