"""Hieu ung cua cac hero ban 146, 161 va 164 (docs/EUROPE.md, docs/PACIFIC.md, docs/SOVIET.md). Moi thu nam sat dat hoac la bieu tuong nho, khong trum len don vi.
allied/euvtl.shp    Time Lock cua Valen: mat dong ho ban kinh 3,5 o hien tren dat, kim quet mot vong roi dung khung, tan (euprfx.pal)
allied/euvsl.shp    bieu tuong dong ho nho canh ke dang bi lam cham (pafx.pal)
pacific/payuknv.shp Ice Nova cua Yukino: hai vong tinh the bang moc tu trong ra ngoai toi 3,5 o roi vo (pafx.pal)
ebloc/ebors.shp     Core Surge cua Orlov: vong phong xa lan toi 3,5 o, dau ba canh phong xa sang len tren dat roi tan (svlqfx.pal)
latin/ltreyr.shp    Firestorm Ring cua Reyes: vong luoi lua chay lan tu chan nguoi ra toi 3,5 o, dat chay xem, tan thanh khoi (svafx.pal)
Chay: python3 tools/make_heroes_fx.py assets [ten]
"""
import sys
import numpy as np
from make_orbital_fx import ease, grid, shp
from make_pacific_fx import BANG, SX, SY, TAU, bay, muc, tinh_the
from make_chrono_tank_fx import Ink

def khoa(R=3.5, N=26):
    W, H = 316, 164; o = []; P = lambda a, r: (r * SX * np.sin(a), -r * SY * np.cos(a))
    for t in range(N):
        k = Ink(W, H); g = ease(min(1, (t + 1) / 6)); v = 1 - np.clip((t - 18) / 8, 0, 1); r = R * g; quet = TAU * np.clip((t - 3) / 12, 0, 1)
        k.ring((0, 0), r * SX, r * SY, 2.0, .95 * v); k.ring((0, 0), r * .86 * SX, r * .86 * SY, 1.1, .5 * v)
        for i in range(12):
            a = TAU * i / 12; sang = 1. if a <= quet else .45; k.line(P(a, r * (.70 if i % 3 == 0 else .77)), P(a, r * .84), 2.6 if i % 3 == 0 else 1.6, sang * v)
        if t >= 3:
            for j in range(7): k.line((0, 0), P(quet - .085 * j, r * .66), 1.8 if j == 0 else 2.2, (.98 if j == 0 else .34 - .045 * j) * v * (1 if quet < TAU or j == 0 else 0))                # kim dai keo bong
            k.line((0, 0), P(quet / 12, r * .40), 2.4, .85 * v); k.blob((0, 0), 6, .95 * v, .5)
        o.append(k.out())
    return o

def dongho():
    """bieu tuong 13 x 13 o cung cho voi bong tuyet cua PAICE: vanh tron, hai kim, vien toi"""
    n = 13; y, x = np.mgrid[:n, :n] - 6; r = np.hypot(x, y); f = np.where(abs(r - 4.6) < .62, 40, 0); f[r < 4.0] = 12; f[(x == 0) & (y <= 0) & (y >= -3)] = 60; f[(y == 0) & (x >= 0) & (x <= 2)] = 60; f[(r >= 5.2) & (r < 6.3)] = 4
    F = np.zeros((80, 96), np.uint8); F[25:25 + n, 66:66 + n] = f; return [F]

def nova(R=3.5, N=24):
    W, H = int(R * 2 * SX + 30), int(R * 2 * SY + 60); cy = 18; x, y = grid(W, H); y = y - cy; r = np.hypot(x / SX, y / SY); th = np.arctan2(y * 2, x); D = np.random.default_rng(4).random((H, W)); B = bay(W, H); G = np.random.default_rng(17); o = []
    T = sorted([(i * TAU / n + G.uniform(-.12, .12), s * R * G.uniform(.95, 1.04), z * G.uniform(.75, 1.25), t0) for n, s, z, t0 in ((9, .36, .85, 1), (17, .64, 1.1, 3), (26, .92, 1.35, 5)) for i in range(n)], key=lambda p: p[1] * np.sin(p[0])); K = G.uniform(-R, R, (90, 2)); u, v = x / SX, y / SY; q = np.sort(np.hypot(u[..., None] - K[:, 0], v[..., None] - K[:, 1]), -1); nut = q[..., 1] - q[..., 0]
    for k in range(N):
        f = np.zeros((H, W), np.uint8); q = R * ease((k + 1) / 7); tan = np.clip((k - 12) / 11, 0, 1); mep = q * (1 + .03 * np.sin(9 * th) + .025 * np.sin(17 * th + 1)); e = r / mep
        m = (e < 1) & (((.16 + .55 * e**3) * (1 - tan)) > B * .98); f[m] = muc(BANG, .34 + .30 * e + .10 * (D - .5))[m]; m = (e < 1) & (nut < .035) & (D < 1 - tan) & (e > .25); f[m] = muc(BANG, np.full(x.shape, .74))[m]          # suong muoi va vet ran tren dat
        m = abs(e - 1) < .018 * (1 - tan); f[m & (D < 1.1 - tan)] = 48
        for a, s, z, t0 in T:
            h = 17 * z * ease((k - t0 + 1) / 3) * (1 - tan)**.8 if k >= t0 else 0
            if h > 2: cx, cc = SX * s * np.cos(a), SY * s * np.sin(a); tinh_the(f, x, y, cx, cc + 2, 3.0 * z, h, .28 * np.cos(a), k=.92); tinh_the(f, x, y, cx + 4 * z * (1 if np.cos(a) > 0 else -1), cc + 3, 2.1 * z, h * .55, .5 * np.cos(a), k=.86)
            if k > 14: X, Y = SX * s * np.cos(a) * (1 + .05 * (k - 14)), SY * s * np.sin(a) - 9 * z * np.sin(np.pi * min(1, (k - 14) / 9)); m = abs(x - X) + abs(y - Y) < 1.9 * (1 - tan * .6); f[m] = 50             # manh vo
        f[:1] = f[-1:] = 0; f[:, :1] = f[:, -1:] = 0; o.append(f)
    return o

def loi(R=3.5, N=24):
    """dau ba canh phong xa trai phang tren dat: canh va vong lan ra cung nhau, mep sang, ruot thua bang diem lam tam; dat con am i bui sang o cuoi"""
    W, H = int(R * 2 * SX + 24), int(R * 2 * SY + 16); x, y = grid(W, H); u, v = x / SX, y / SY; r = np.hypot(u, v); a = np.arctan2(v, u); B = bay(W, H); D = np.random.default_rng(8).random((H, W)); o = []
    c = abs((a + np.pi / 2 + np.pi / 3) % (TAU / 3) - np.pi / 3)                                  # goc lech so voi truc canh gan nhat
    for t in range(N):
        g = ease(min(1, (t + 1) / 7)); q = R * g; tan = np.clip((t - 11) / 12, 0, 1); f = np.zeros((H, W)); w = .5 + .5 * np.sin(t * 1.1)
        canh = (c < np.pi / 6) & (r > .30 * q) & (r < .80 * q); mep = np.minimum(np.minimum((np.pi / 6 - c) * r, r - .30 * q), .80 * q - r); f = np.where(canh, .34 + .10 * w, f); f = np.where(canh & (mep < .07), .80, f)
        f = np.where(r < .17 * q, .74, f); f = np.where((r < q) & (r > .84 * q), np.maximum(f, .20 + .5 * ((r / q - .84) / .16)**2), f); f = np.where(abs(r - q) < .045 + .05 * (1 - g), 1., f)
        f = np.where((r < q) & (f == 0) & (D > .965), .5, f); k = f * (1 - tan)**.7
        o.append(np.where(k > .10 + .62 * B * (.55 + .45 * tan) * (f < .75), 1 + np.round(np.clip(k, 0, 1) * 29), 0).astype(np.uint8))
        z = o[-1]; z[:1] = z[-1:] = 0; z[:, :1] = z[:, -1:] = 0
    return o

def vonglua(R=3.5, N=26, seed=41):
    """mep lua chay ra ngoai theo mat dat, luoi lua dung thap de khong che quan; ben trong chi con dat chay xem va vai dom lua sot; cuoi cung la khoi mong"""
    from make_tesla_fx import noise, smoke
    W, H = int(R * 2 * SX + 44) // 2 * 2, int(R * 2 * SY + 76) // 2 * 2; by = 14; o = []; g = np.random.default_rng(seed); n1 = 74; T = [(TAU * (i + g.uniform(-.3, .3)) / n1, g.uniform(.90, 1.05), g.uniform(.6, 1.25), g.uniform(0, 6.28)) for i in range(n1)]; S = [(g.uniform(0, TAU), g.uniform(.2, .8), g.uniform(.55, .9), g.uniform(0, 6.28)) for _ in range(13)]
    for t in range(N):
        k = Ink(W, H); q = t / (N - 1); e = ease(min(1, (t + 1) / 9)); tan = np.clip((t - 12) / 12, 0, 1); n = noise(k, seed, .8, 22 * q); m = np.full_like(k.a, -9.); Z = R * e; r = np.hypot(k.x / SX, (k.y - by) / SY)
        L = [(SX * Z * z * np.cos(a), SY * Z * z * np.sin(a), (8 + 13 * np.sin(np.pi * min(1, .2 + .8 * q))) * s * (1 - .75 * tan), s, f) for a, z, s, f in T] + [(SX * Z * z * np.cos(a), SY * Z * z * np.sin(a), 10 * s * (1 - tan), s * .8, f) for a, z, s, f in S if t > 4]
        for x, y, h, s, f in L:
            if h < 2: continue
            z = (by + y - k.y) / h; w = 8.6 * s * (.5 + .5 * e); m = np.maximum(m, 1 - np.hypot((k.x - x - 2.6 * np.sin(5 * z + f + 9 * q) * np.clip(z, 0, 1)) / (w * np.clip(1.1 - .75 * z, .2, 1.1)), np.clip(abs(z - .22) - .1, 0, 9) / .64) - .55 * tan)
        v = np.clip(m * 1.8 + .22 + (n - .5) * (1.2 + 1.4 * q), 0, 1); nen = np.clip(m, 0, 1); k.a = v * np.clip(.24 + .62 * nen + (n - .5) * 1.1 - .35 * tan, .15, 1.15) * (m > -.3)
        if t < 5: k.a = np.maximum(k.a, np.clip(1.2 - r / (.5 + .34 * t) + (n - .5) * .7, 0, 1) * (1.5, 1.3, 1., .75, .5)[t])                                                       # loe duoi chan
        E = k.out(.25); C = [(SX * Z * z * .94 * np.cos(a), by + SY * Z * z * .94 * np.sin(a) - 10 - 16 * q, 8.5 * s) for a, z, s, f in T[::3]]
        f = smoke(k, C, seed + 9, .75, 14 * q, .1 + .9 * max(0, q - .30)) if q > .25 else E * 0; f = np.where(f > 0, 33 + (f.astype(int) - 33) * 6 // 10, 0)
        xem = (r < Z * .97) & (noise(k, seed + 40, 1.5) + .9 * np.clip(r / max(Z, .1) - .84, -.45, .1) - .3 * tan > .54); z_ = xem.shape[0] // H; f = np.where((f == 0) & xem[z_ // 2::z_, z_ // 2::z_] & (t > 1), 34, f); o.append(np.where(E > 0, E, f).astype(np.uint8)); o[-1][:1] = o[-1][-1:] = 0; o[-1][:, :1] = o[-1][:, -1:] = 0
    return o

FX = {'ebloc/ebors': loi, 'allied/euvtl': khoa, 'allied/euvsl': dongho, 'pacific/payuknv': nova, 'latin/ltreyr': vonglua}
if __name__ == '__main__': [shp(f'{sys.argv[1]}/{n}.shp', FX[n]()) for n in sys.argv[2:] or FX]
