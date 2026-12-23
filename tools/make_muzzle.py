"""Chop lua dau nong phao tang, ve rieng cho 32 huong, bon co: ts (xe nho), tm (phao thuong), th (phao lon, xi hai ben), tx (tinh nhue).
Chop dai khoang mot phan ba than xe, theo ty le cua Mental Omega (docs/TANK_SHOTS.md).
Kem tkshell.shp trong suot: dan phao khong con hinh, chi con lua o mieng nong va no o muc tieu (docs/TANK_SHOTS.md).
Thu tu trong Anim=: 00 la thang len man hinh, moi so sau quay 11,25 do theo chieu kim dong ho. Ares chon theo goc that cua thap phao (hook 6FF2D1).
Nong quay len tren hoac ngang thi lua bat dau dung mep nong, vi phan phia sau bi nong che; quay xuong duoi thi lua trum len mieng nong mot chut.
Mau theo bang mau don vi (AltPalette=yes). Chay: python3 tools/make_muzzle.py <thu_muc_ra>
"""
import struct, sys
from multiprocessing import Pool
import numpy as np
from make_wrecks import write_shp

ND = 32; W = 72; N = 13
SIZE = {'ts': (11.5, 2.5, 0., 11), 'tm': (15.5, 3.1, 0., 11), 'th': (19, 3.7, .3, 23), 'tx': (22.5, 4.3, .36, 37)}      # dai, day, xi hai ben, hat giong
RAMP = np.array([15, 15, 176, 177, 179, 181, 182, 184, 185, 186, 187, 188, 189, 190])           # nong toi nguoi
SMOKE = np.array([41, 43, 46, 49, 53])
yy, xx = (np.mgrid[0:W, 0:W] + .5 - W / 2)

def proj(p): return p[..., 0], p[..., 1] * .5 - p[..., 2] * .866        # x phai, y ve phia nguoi nhin, z len
def field(P, R, A):
    """cong cac cum tron mem"""
    sx, sy = proj(P); f = np.zeros((W, W))
    for x, y, r, a in zip(sx, sy, R, A):
        if r > .4 and a > 0: f += a * np.clip(1 - ((xx - x)**2 + (yy - y)**2) / (r * r), 0, 1)**1.4
    return f

def blot(seed, q=3.2):
    """nhieu cum min 0..1 de khoi tan thanh cum, khong thanh luoi"""
    r = np.random.default_rng(seed); o = np.zeros((W, W))
    for c, a in ((q, 1), (q / 2, .5)):
        n = int(W / c) + 3; g = r.random((n, n)); u, v = (xx + W / 2) / c, (yy + W / 2) / c; i, j = u.astype(int), v.astype(int); u, v = u - i, v - j; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
        o += a * (g[j, i] * (1 - u) * (1 - v) + g[j, i + 1] * u * (1 - v) + g[j + 1, i] * (1 - u) * v + g[j + 1, i + 1] * u * v)
    return np.clip((o / 1.5 - .5) * 1.9 + .5, 0, 1)

def frame(size, k, i):
    L, w, side, seed = SIZE[size]; th = np.radians(-90 + 360 / ND * k); d = np.array([np.cos(th), np.sin(th), 0]); s = np.array([-d[1], d[0], 0]); up = np.array([0, 0, 1.]); r = np.random.default_rng(seed); K = L / 30                    # K: thu cac do doi co dinh theo co lua
    P, R, A = [], [], []; grow = (.55, 1, 1.04, .92, .72, .46, .2)[i] if i < 7 else 0; heat = (1.5, 1.5, 1.2, .95, .74, .55, .38)[i] if i < 7 else 0
    if grow:
        for j in range(20):                                             # loi nong: hep, thang theo nong, truoi dan khoi mieng nong
            u = (j + .5) / 20; q = u * L * .78 * grow + (0, 0, .6, 1.8, 3.4, 5.2, 7.)[i] * K; b = w * (.42 + .9 * u) * (1 - u)**.7 + .5 * K; P.append(d * q); R.append(b * 1.5); A.append(heat * (.36 - .24 * u))
        for ang, ln, wd in ((r.uniform(-.05, .05), 1.12, 1.), (-r.uniform(.2, .3), r.uniform(.72, .9), .8), (r.uniform(.2, .3), r.uniform(.72, .9), .8), (r.uniform(-.14, .14), r.uniform(.85, 1), .7)):
            e = d * np.cos(ang) + s * np.sin(ang); z = r.uniform(-.08, .16)                                                             # bon luoi lua nhon, xoe quanh truc nong
            for j in range(16): u = (j + .5) / 16; q = u * L * ln * grow + (0, 0, .8, 2.2, 4, 6, 8.)[i] * K; P.append(e * q + up * (z * q + .02 * q * i)); R.append(w * wd * (.5 + .8 * u) * (1 - u)**.85 * 1.35 + .6 * K + .15); A.append(heat * (.19 - .06 * u))
        P.append(d * w * .35); R.append(w * (1.15 if i < 3 else .8)); A.append(heat * (.45 if i < 3 else .3))
        if side and i < 5:                                              # loa giam giat: hai luoi xi ngang, hoi nguoc ra sau
            for sg in (-1, 1):
                for j in range(12): u = (j + .5) / 12; P.append(d * (1 - 4.2 * u) + s * sg * u * L * side * grow * .72 + up * r.normal(0, .5) * K); R.append(w * (.72 * (1 - u)**.7 + .1)); A.append(heat * (.26 - .11 * u))
        if i in (1, 2, 3):                                              # tia lua bay
            for j in range(4 if not side else 6): a = r.uniform(-.38, .38); q = L * r.uniform(.8, 1.0) * (1 + .22 * (i - 1)); P.append(d * q * np.cos(a) + s * q * np.sin(a) + up * r.uniform(-2, 4) * K); R.append(1.0); A.append(.85)
    f = field(np.array(P), R, A) if P else np.zeros((W, W)); out = np.zeros((W, W), np.uint8)
    # khoi: lan ra truoc, bay len, tan dan theo cham
    if i > 1:
        t = (i - 2) / 11; r2 = np.random.default_rng(seed + 5); M = 9 if not side else 15; P, R, A = [], [], []
        for j in range(M):
            u = r2.uniform(.05, .95); sg = r2.uniform(-1, 1); wide = side * L * .55 * (r2.random() < .5); P.append(d * (u * L * .85 + 7 * K * t * u) + s * sg * (w * .7 + wide + 4 * K * t) + up * (r2.uniform(0, 2) * K + 11 * K * t * r2.uniform(.6, 1.2))); R.append(w * r2.uniform(.85, 1.25) * (.85 + .75 * t**.6)); A.append(.9)
        g = field(np.array(P), R, A); den = np.clip(g * 2.4, 0, 1) * (1.12 - 1.05 * t); m = (den > blot(seed + k, max(2.6, 5.5 * K)) * .72 + .12 + .3 * t); out[m] = SMOKE[np.clip((3.3 - g * .9 - (yy + 14 * K) * -.06 * (yy < 0) + 1.2 * blot(seed + 7, max(2.4, 4 * K)) - .6).astype(int), 0, 4)][m]
    a, c = d[0], d[1] * .5; h = np.hypot(a, c); l = (xx * a + yy * c) / h; f = np.where((l < -.8 - 3.4 * K * max(0, d[1])) & (abs(yy * a - xx * c) / h < w), 0, f)      # cat phan lua lui sau mep nong
    v = f * (.52 + .34 * blot(seed + 90 + i, 2.2)); m = v > .2; out[m] = RAMP[np.clip(((1.75 - v) / 1.55 * 13.9).astype(int), 0, 13)][m]; return out

def shell(path): open(path, 'wb').write(struct.pack('<4H', 0, 4, 4, 1) + struct.pack('<4HB3x4x4xI', 2, 2, 1, 1, 0, 32) + bytes(8))      # mot diem trong suot

def one(a): o, z, k = a; write_shp(f'{o}/{z}{k:02}.shp', [frame(z, k, i) for i in range(N)])

if __name__ == '__main__':
    o = sys.argv[1]; shell(o + '/tkshell.shp')
    with Pool() as p: p.map(one, [(o, z, k) for z in SIZE for k in range(ND)])
