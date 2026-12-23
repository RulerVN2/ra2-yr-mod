"""Vu no cua ba xe cam tu phe Xo Viet (docs/SOVIET.md), hinh tu ve:
svdmx   Demolition Truck: qua lua lon, vong bui lan sat dat, khoi nau; mau svafx.pal
svwhx   Warhead Carrier: nam hat nhan nho, loi vang xanh, vong xung kich lan sat dat; mau svwfx.pal
svbrx   Blast Runner: lua xang phut rong va thap, khoi den; mau svafx.pal
svbrf   vet xang chay tren mat dat, lap lai, mau svafx.pal
svwfx.pal  cung cach xep voi svafx.pal: 1..31 xanh la sam, vang chanh, trang; 33..63 khoi xam xanh
Chay: python3 tools/make_demo_fx.py assets/soviet
"""
import sys
from multiprocessing import Pool
import numpy as np
from make_apoc_fx import blast
from make_chrono_tank_fx import Ink
from make_orbital_fx import ease, shp
from make_tesla_fx import noise, smoke

def nuke(part=slice(None), N=34, seed=83):
    W, H = 300, 320; o = []; g = np.random.default_rng(seed); by = 90; TAU = 6.2832
    R = [(j * TAU / 40 + g.uniform(-.08, .08), g.uniform(.86, 1.1), g.uniform(.7, 1.3)) for j in range(40)]; CAP = [(j * TAU / 11 + g.uniform(-.2, .2), g.uniform(.8, 1.15)) for j in range(11)]; TOP = [(g.uniform(-.75, .75), g.uniform(-.9, .1), g.uniform(.8, 1.1)) for _ in range(9)]
    for t in range(N)[part]:
        k = Ink(W, H); q = t / (N - 1); C = []; up = ease(min(1, q * 1.5)); h = 122 * up; cr = 20 + 32 * up; cy = by - 14 - h                                                                          # h: cao cua mu nam
        if t:
            x = 22 + 98 * ease(min(1, q * 1.9))
            for a, r, s in R: C.append((x * r * np.cos(a), by + x * r * np.sin(a) * .46 - 5 * q, 15 * s * (.6 + .55 * up) * max(0, 1 - 1.5 * q)**.45 if q < .64 else 0))
        if t > 2:
            for i in range(9): u = i / 8; C.append((np.sin(i * 2.1 + 5 * q) * 3, by - 4 - (h + 6) * u, (15 + 13 * (1 - u)**3 + 7 * max(0, u - .6)) * (.6 + .5 * up)))        # than nam: chan loe, giua thon
            for a, s in CAP: C.append((cr * .78 * np.cos(a), cy + cr * .30 * np.sin(a) + 3, cr * .43 * s))
            for x, y, s in TOP: C.append((x * cr * .62, cy - cr * .22 + y * cr * .28, cr * .5 * s))
        C = [c for c in C if c[2] > 1]; f = smoke(k, C, seed, 1.7, 26 * q, 1.35 * max(0, q - .52)**1.1) if C else np.zeros((H, W), np.uint8)
        n = noise(k, seed + 40, 1.4, 30 * q)
        if t < 5: k.a = np.maximum(k.a, np.clip(1.25 - np.hypot(k.x, (k.y - by + 10 + 8 * t) * 1.1) / (26, 42, 46, 42, 34)[t] + (n - .5) * .5, 0, 1)**.8 * (1.8, 1.8, 1.6, 1.3, 1.05)[t]); k.a = np.maximum(k.a, np.clip(1 - np.hypot(k.x, (k.y - by) * 2.1) / (46, 72, 84, 88, 84)[t], 0, 1)**1.3 * (1.5, 1.3, 1., .7, .4)[t])
        if t > 2:                                                            # lua cuon trong mu va trong than, nguoi dan
            z = max(0, 1 - (t - 3) / 17)
            k.a = np.maximum(k.a, np.clip(1.15 - np.hypot(k.x / (cr * .8), (k.y - cy - cr * .34) / (cr * .30)) + (n - .5) * 1.3, 0, 1) * 1.35 * z**1.1)      # bung mu nam hat sang
            k.a = np.maximum(k.a, np.clip((n - .60 + .20 * z) * 4.2, 0, 1) * np.clip(1.2 - np.hypot(k.x / cr, (k.y - cy - cr * .12) / (cr * .62)), 0, 1) * 1.5 * z**.8)
            k.a = np.maximum(k.a, np.clip((n - .56 + .16 * z) * 4, 0, 1) * (abs(k.x) < 12 + 7 * n) * (k.y > cy) * (k.y < by) * 1.05 * z)
        if 1 <= t < 11: x = 22 + 122 * ease((t - 1) / 10); k.ring((0, by - 2), x, x * .46, 3.4 - .2 * t, 1.25 * (1 - (t - 1) / 10)**.8)                                                                # vong xung kich
        E = k.out(.25); o.append(np.where(E > 0, E, f))
    return o

def napalm(N=22, seed=17):
    """lua xang: khong co qua cau tron, phut thanh nhieu luoi xoe ngang, cuon khoi den o ngon"""
    W, H = 196, 150; o = []; g = np.random.default_rng(seed); by = 34
    J = [(j * 6.2832 / 15 + g.uniform(-.16, .16), g.uniform(.6, 1.1), g.uniform(.7, 1.2)) for j in range(15)]; P = [(g.uniform(-1, 1), g.uniform(-.5, .4), g.uniform(.7, 1.1), g.uniform(0, .5)) for _ in range(15)]
    for t in range(N):
        k = Ink(W, H); q = t / (N - 1); e = ease(min(1, q * 2.6)); C = []
        for x, y, r, d in P:
            a = np.clip((q - .16) / .84, 0, 1)
            if t > 1: C.append((x * (14 + 46 * e), by + y * 22 - 14 - 58 * a * (.6 + .5 * r), 18 * r * (.4 + .6 * e) * (1 - .4 * np.clip((a - .3 - d * .4) / .5, 0, 1))))
        f = smoke(k, C, seed, 1.15, 22 * q, 1.2 * max(0, q - .3)**1.1) if C else np.zeros((H, W), np.uint8); f = np.where(f > 33, 33 + ((f.astype(int) - 33) * .62).astype(np.uint8), f)                      # khoi dau: den
        n = noise(k, seed + 40, 1.05, 26 * q); L = max(0, 1 - q / .72)
        if L:
            m = np.full_like(k.a, -9.)
            for a, r, s in J: d = 62 * e * r; x, y = d * np.cos(a), by + d * np.sin(a) * .5; m = np.maximum(m, 1 - np.hypot((k.x - x) / (15 * s), (k.y - y + 9 * s * e) / (19 * s)) * (1 + .5 * q)); m = np.maximum(m, 1 - np.hypot((k.x - x * .5) / 17, (k.y - (by + (y - by) * .5) + 14 * e) / 20))
            m = np.maximum(m, 1.1 - np.hypot(k.x / 26, (k.y - by + 14) / 26) * (1 + .9 * q)); v = np.clip(m * 1.9 + .35 - .5 * q + (n - .5) * (1.6 + 2.2 * q), 0, 1); k.a = np.maximum(k.a, v * np.clip(.30 + .55 * L + (n - .5) * 1.9 + .22 * np.clip((k.y - by + 26) / 40, 0, 1), .16, 1.15) * (.62 + .5 * L))
            if t < 4: k.a = np.maximum(k.a, np.clip(1.2 - np.hypot(k.x, k.y - by + 10) / (24, 32, 28, 20)[t] + (n - .5) * .8, 0, 1) * (1.7, 1.6, 1.2, .9)[t])
        E = k.out(.27); o.append(np.where(E > 0, E, f))
    return o

def fire(N=16, seed=29):
    """luoi lua thap tren vung xang, lap kin: hai lop nhieu troi len, mo cheo nhau dung mot vong"""
    W, H = 72, 56; o = []; g = np.random.default_rng(seed); T = [(x, g.uniform(-4, 4), g.uniform(.65, 1.15), g.uniform(0, 6.28), g.integers(1, 3)) for x in np.linspace(-23, 23, 8)]; by = 13
    for t in range(N):
        k = Ink(W, H); u = t / N; n = (1 - u) * noise(k, seed, .62, 22 * u) + u * noise(k, seed, .62, 22 * (u - 1)); n = np.clip((n - .5) * (1 + .5 * np.sin(np.pi * u)) + .5, 0, 1); m = np.clip(1 - np.hypot(k.x / 29, (k.y - by) / 9), 0, 1) * 1.1
        for x, y, s, p, c in T:
            h = (23 + 5 * np.sin(6.2832 * u * c + p)) * s * (1 - (x / 34)**2); q = (by + y - k.y) / h; m = np.maximum(m, np.clip(1 - np.hypot((k.x - x - 3 * np.sin(6.2832 * u * c + p + 2.6 * q) * np.clip(q, 0, 1)) / (6.6 * s * np.clip(1.1 - .75 * q, .2, 1.1)), np.clip(abs(q - .28) - .1, 0, 9) / .62), 0, 1) * 1.15)
        k.a = np.clip(m * 1.25 + (n - .54) * 1.5, 0, 1) * (m > .04) * np.clip(.62 + .5 * (k.y - by + 14) / 22, .3, .92); o.append(k.out(.2))
    return o

def palette():
    pal = np.zeros((256, 3)); v = np.linspace(0, 1, 31); K = np.array([(26, 62, 12), (88, 140, 22), (196, 208, 48), (250, 244, 140), (255, 255, 236)], float); Q = np.array([(30, 34, 28), (92, 100, 80), (186, 188, 160)], float)
    for c in range(3): pal[1:32, c] = np.interp(v, [0, .24, .52, .78, 1], K[:, c]); pal[33:64, c] = np.interp(v, [0, .5, 1], Q[:, c])
    return (pal / 4).astype(np.uint8).tobytes()

def job(a): return a[0], a[1](*a[2])

if __name__ == '__main__':
    open(sys.argv[1] + '/svwfx.pal', 'wb').write(palette()); J = [('svwhx', nuke, (slice(i, 34, 6),)) for i in range(6)] + [('svdmx', blast, (2.8, 27, 53, 1.05, 18)), ('svbrx', napalm, ()), ('svbrf', fire, ())]; G = {}
    with Pool(4) as p:                                                       # nam hat nhan nang nhat: chia sau phan chay song song roi xep lai
        for n, F in p.imap(job, J, 1): G.setdefault(n, []).append(F)
    for n, P in G.items(): F = [P[i % len(P)][i // len(P)] for i in range(sum(map(len, P)))]; shp(f'{sys.argv[1]}/{n}.shp', F); print(n, len(F), F[0].shape)
