"""Hieu ung cua sau don vi ban 144, tu ve bang bo cong cu khoi lua cua mod:
soviet/svspg  luu dan Spetsnaz: chop ngan, vong bui thap                         svafx.pal
ebloc/ebrsm   chop dau nong sung san phong xa cua Rad Breacher                    svwfx.pal
ebloc/ebatx   dau dan hat nhan cua Atomgrad: nho hon Svarog (Svarog: ebsgx)       svwfx.pal
ebloc/ebata   dan phong khong cua Atomgrad no tren troi: vong tron deu, khong cot khoi  svwfx.pal
ebloc/ebatm   ten lua cua Atomgrad (voxel), than xam toi, dai xanh phong xa
latin/ltchx   dan napalm cua Caldera: qua lua lon, xang tat ra thanh vong         svafx.pal
latin/ltcsh   qua dan do nong cua Caldera (1 khung, bang mau don vi)
latin/ltrsh   dan sung phong cua Comandante Reyes, cung mau, nho bang nua (ban 164)
allied/eubwi  bieu tuong khien nho tren don vi duoc Bulwark che (mot hinh, hai nhip sang)  euchfx.pal
allied/eubwp  khung trong, chi de giu nhip phat song cua Bulwark
soviet/svspn  qua luu dan dang bay (1 khung, bang mau don vi)
pacific/pasls vet kiem cua Samurai, luoi liem manh dan, vai dom sang                pafx.pal
Chay: python3 tools/make_ban144_fx.py <normals.json> assets
"""
import json, struct, sys
from multiprocessing import Pool
import numpy as np
from make_apoc_fx import blast
from make_chrono_tank_fx import Ink
from make_f22 import shell as vo
from make_missiles import V, missile
from make_orbital_fx import ease, shp, stamp
from make_svarog_fx import burst, shell
from make_tesla_fx import noise, smoke
from polish_abrams import load, save

def buck():
    """sung hoa cai: chop xanh vang toe ra, tan thanh hat trong 6 khung"""
    g = np.random.default_rng(9); P = [(g.uniform(0, 6.283), g.uniform(.6, 1.2)) for _ in range(9)]; o = []
    for t in range(6):
        k = Ink(34, 34); q = t / 5; k.blob((0, 0), 7.5 * (1 - .6 * q), 1.5 * (1 - q)**.8 + .05)
        for a, r in P: s = 3 + 10 * r * ease(q); d = np.array((np.cos(a), np.sin(a) * .8)); k.line(d * s * .55, d * s, 1.2, .15, 1.15 * (1 - q)); k.blob(d * s, 1.4, 1.1 * (1 - q))
        o.append(k.out(.22))
    return o

def airburst(N=17, seed=61, W=112, H=104):
    """no tren khong: cau sang, vong manh lan deu, khoi vang xanh ra roi tan"""
    g = np.random.default_rng(seed); P = [(j * 6.2832 / 11 + g.uniform(-.2, .2), g.uniform(.55, 1.05), g.uniform(.75, 1.15)) for j in range(11)]; o = []
    for t in range(N):
        k = Ink(W, H); q = t / (N - 1); e = ease(min(1, q * 1.9)); C = [(26 * e * r * np.cos(a), 23 * e * r * np.sin(a) - 4 * q, 13 * s * (.55 + .5 * e)) for a, r, s in P] + [(0, -3 * q, 15 * e)] if t else []
        f = smoke(k, [c for c in C if c[2] > 1], seed, 1.05, 10 * q, 1.4 * max(0, q - .25)**1.05) if C else np.zeros((H, W), np.uint8); n = noise(k, seed + 9, .9, 12 * q); r = np.hypot(k.x, k.y)
        if t < 5: k.a = np.maximum(k.a, np.clip(1.25 - r / (13, 22, 23, 19, 14)[t] + (n - .5) * .5, 0, 1)**.8 * (1.8, 1.7, 1.4, 1.1, .85)[t])
        if t: z = max(0, 1 - q * 1.5); k.a = np.maximum(k.a, np.clip(1.1 - r / (27 * e + 2) + (n - .5) * 1.5, 0, 1) * 1.3 * z**1.1)
        if 1 <= t < 8: u = (t - 1) / 7; R = 10 + 38 * ease(u); k.ring((0, 0), R, R * .92, 2. - .16 * t, 1.1 * (1 - u)**.8)
        E = k.out(.25); o.append(np.where(E > 0, E, f))
    return o

def napalm(part=slice(None), N=26, seed=88):
    """W x H 176 x 150: chop, xang bat ra 13 tia roi thanh vong luoi lua, qua lua cuon len hoa khoi den"""
    W, H = 176, 150; o = []; g = np.random.default_rng(seed); by = 30; T = [(j * 6.2832 / 15 + g.uniform(-.18, .18), g.uniform(.6, 1.1), g.uniform(.75, 1.25)) for j in range(15)]
    for t in range(N)[part]:
        k = Ink(W, H); q = t / (N - 1); e = ease(min(1, q * 2.8)); n = noise(k, seed, 1.25, 30 * q); m = np.full_like(k.a, -9.); L = max(0, 1 - q / .9)
        for a, r, s in T:
            x, y, h = 52 * e * r * np.cos(a), by + 52 * e * r * np.sin(a) * .5, (9 + 24 * np.sin(np.pi * min(1, .12 + q))) * s; z = (y - k.y) / h
            m = np.maximum(m, 1 - np.hypot((k.x - x - 4 * np.sin(5 * z + a + 6 * q) * np.clip(z, 0, 1)) / (10.5 * s * np.clip(1.1 - .7 * z, .2, 1.1)), np.clip(abs(z - .22) - .1, 0, 9) / .66))
        up = 52 * ease(min(1, q * 1.5)); R = 15 + 15 * e
        for a, r, s in T[::2]: m = np.maximum(m, 1.1 - 1.15 * q - np.hypot(k.x - R * .55 * r * np.cos(a), (k.y - by + 10 + up * .8 - R * .34 * np.sin(a)) * 1.05) / (R * .74 * s))
        m = np.maximum(m, 1 - np.hypot(k.x / (11 - 5 * q), (k.y - by + up * .42) / (14 + up * .4)) - .5 * q)
        v = np.clip(m * 1.8 + .2 - .5 * q + (n - .5) * (1.4 + 1.6 * q), 0, 1); k.a = v * np.clip(.1 + .8 * L + (n - .5) * 1.5 + .16 * np.clip((k.y - by + 26) / 44, 0, 1), .15, 1.25) * (L > 0)
        if t < 5: k.a = np.maximum(k.a, np.clip(1.25 - np.hypot(k.x, (k.y - by + 7 + 4 * t) * 1.12) / (18, 30, 32, 27, 20)[t] + (n - .5) * .5, 0, 1)**.8 * (1.7, 1.65, 1.35, 1.1, .9)[t])
        if 1 <= t < 8: u = (t - 1) / 7; r = 16 + 58 * ease(u); k.ring((0, by), r, r * .48, 2.2 - .18 * t, .95 * (1 - u)**.8)
        E = k.out(.25); f = smoke(k, [(R * .62 * np.cos(a) * r, by - 14 - up * 1.02 + R * .32 * np.sin(a), 13 * s * (.8 + .5 * q)) for a, r, s in T[::2]] + [(28 * np.cos(a) * r, by - 8 - 20 * q, 9 * s) for a, r, s in T[1::3]] + [(0, by - 16 - up * 1.05, 17 * (.8 + .4 * q))], seed + 5, 1.3, 26 * q, .25 + 1.2 * max(0, q - .35)) if t > 1 else np.zeros((H, W), np.uint8)
        o.append(np.where(E > 0, E, np.where(f > 0, 33 + (f.astype(int) - 33) * 7 // 10, 0)).astype(np.uint8))
    return o

def slash(N=8, W=60, H=56):
    """luoi liem quet cheo tu tren trai xuong duoi phai: dau sang, duoi mo; het nhat thi vai dom bay ra"""
    g = np.random.default_rng(4); S = [(g.uniform(-.6, 1.), g.uniform(4, 12)) for _ in range(7)]; o = []
    for t in range(N):
        k = Ink(W, H); q = t / (N - 1); x, y = k.x + 8, k.y - 3; r = np.hypot(x, y * 1.12); a = np.arctan2(y * 1.12, x); hi = -2.3 + 3.2 * ease(min(1, (t + 1) / 4)); lo = -2.4 + 3.1 * ease(max(0, t - 2) / 4.2); u = np.clip((a - lo) / max(hi - lo, .05), 0, 1)
        w = 5.2 * np.sin(np.pi * np.clip(u * .82 + .12, 0, 1)) * (1 - .55 * q); d = abs(r - 23) / np.maximum(w / 2, .1); k.a = np.where((a > lo) & (a < hi) & (d < 1), np.clip(1.35 - .75 * d, .2, 1.4) * (.35 + .75 * u) * (1 - .45 * q), 0)
        for b, s in S:
            if 2 <= t: e = (t - 2) / 5; c = np.array((23 * np.cos(b) - 8, 23 * np.sin(b) / 1.12 + 3)); k.blob(c + np.array((np.cos(b), np.sin(b))) * s * e, 1.5, 1.3 * (1 - e))
        v = k.out(.2).astype(int); o.append(np.where(v > 0, np.clip(8 + v * 9 // 5, 1, 63), 0).astype(np.uint8))       # pafx: 8 lam dam .. 63 trang
    return o

KHIEN = ['.111111111.', '12222222221', '12333333321', '12344444321', '12344444321', '12344444321', '12334443321', '.123444321.', '.123343321.', '..1233321..', '...12321...', '....121....', '.....1.....']
def shield_icon(N=16, W=48, H=96):
    """khien nho o goc tren trai don vi, nam cao hon thanh mau; vien toi, canh sang, nhip tho cham; khong phu len than don vi"""
    o = []
    for t in range(N): v = .5 + .5 * np.cos(6.2832 * t / N); o.append(stamp(KHIEN, W, H, 3, 6, {'1': 2, '2': int(44 + 14 * v), '3': int(14 + 4 * v), '4': int(24 + 12 * v)}).astype(np.uint8))
    return o

def field(N=30, W=8, H=8):
    """khung trong cho hoat anh phat song cua Bulwark: khong ve vong nao tren dat, don vi duoc che tu mang bieu tuong khien"""
    return [np.zeros((H, W), np.uint8)] * N

def nade():
    y, x = np.mgrid[0:6, 0:6] - 2.5; r = np.hypot(x, y); return [np.where(r < 1.6, 55, np.where(r < 2.9, 60, 0)).astype(np.uint8)]

def shell_nho():
    """dan napalm cua Reyes: cung mau voi dan Caldera, nho bang nua"""
    y, x = np.mgrid[0:8, 0:8] - 3.5; r = np.hypot(x, y); g = np.zeros((8, 8), np.uint8)
    for R, c in ((3.6, 189), (2.9, 185), (2.1, 181), (1.2, 176)): g[r < R] = c
    return [g]

def rocket(nj, out):
    C = missile(15.4, 1.75, 3.1, 57, 60, 62, 59, True); x = np.arange(C.shape[0]) / V; r = np.hypot(*np.meshgrid(np.arange(-7, 8) / V, np.arange(-7, 8) / V, indexing='ij')); b = (abs(x - 5.6) < .9)[:, None, None] & (r < 1.9)[None]; C[b & (C > 0)] = 174
    head, L = load('assets/usa_t1/usbdgtur.vxl'); t0 = L[0][0]; h = open('assets/usa_t1/usbdgtur.hva', 'rb').read(); d = np.array(C.shape); size = d / V; mn = -size / 2
    save(out + '.vxl', head, [(t0[:64] + struct.pack('<6f', *mn, *(mn + size)) + bytes([int(q) for q in d]) + t0[91:], vo(C, np.array(json.load(open(nj))['nn'])))]); open(out + '.hva', 'wb').write(h[:16] + struct.pack('<2I', 1, 1) + h[24:40] + struct.pack('<12f', 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0))

def job(i): return napalm(slice(i, 26, 4)) if i < 4 else burst(slice(i - 4, 26, 4), 26, 57, .78)

if __name__ == '__main__':
    nj, A = sys.argv[1:3]
    with Pool(4) as p: P = p.map(job, range(8))
    mix = lambda Q: [Q[i % 4][i // 4] for i in range(26)]
    for n, F in (('soviet/svspg', blast(.5, 14, 43, 1.1, 8)), ('ebloc/ebrsm', buck()), ('ebloc/ebatx', mix(P[4:])), ('ebloc/ebata', airburst()), ('latin/ltchx', mix(P[:4])), ('latin/ltcsh', [shell()]), ('latin/ltrsh', shell_nho()), ('pacific/pasls', slash()), ('allied/eubwi', shield_icon()), ('allied/eubwp', field()), ('soviet/svspn', nade())): shp(f'{A}/{n}.shp', F); print(n, len(F), F[0].shape)
    rocket(nj, A + '/ebloc/ebatm')
