"""Hieu ung cho Missile Command cua Pacific Coalition (docs/PACIFIC.md), hinh tu ve het:
pafx.pal   1..63 bang (xanh tham -> trang), 64..126 lua (do tham -> trang vang), 127..189 khoi (xam toi -> sang)
palch / palcc  sau dan / mot dan cryo roi gian phong, bay theo huong ong (len phia tren ben phai man hinh)
parnm      vong ngam cua Rocket Rain, moi nhip tha mot dan;  parka, parkb  mot dan roi tu troi xuong, cham dat o khung cuoi;  parht  rocket no
pacst      Cryo Strike: vong ngam xanh chum lai, dau dan cryo roi xuong;  pacbu  no bang;  pacfd, pacfs  mat dat dong bang (ban kinh 2 va 2,5 o), tan o cuoi
pabmm / pabmh  bui bang o dau phat va cho trung cua tia Cryo
pagmz      khoi o mieng sung phong luu cua Hwarang
paice      bong tuyet nho ben phai don vi dang bi lanh (khong trum len than);  pachl  hoi bang khi dan cryo trung;  pafrz  linh chet cong thanh khoi bang roi vo
pacmb      ten lua Cryo cua Black Eagle no
Chay: python3 tools/make_pacific_fx.py assets/pacific
"""
import sys
import numpy as np
from make_orbital_fx import ease, grid, shp
from make_strazh_fx import BAYER, khung

TAU = 2 * np.pi; SX, SY = 42.43, 21.21
def palette():
    x = np.linspace(0, 1, 63); P = np.zeros((256, 3)); P[0] = (0, 0, 252)
    for o, st, t in ((1, ((18, 44, 92), (44, 118, 190), (128, 208, 244), (244, 254, 255)), (0, .35, .7, 1)), (64, ((70, 12, 6), (196, 60, 14), (255, 168, 52), (255, 250, 214)), (0, .35, .7, 1)), (127, ((36, 37, 40), (92, 93, 97), (158, 160, 164), (226, 229, 232)), (0, .35, .7, 1))): P[o:o + 63] = np.stack([np.interp(x, t, [s[i] for s in st]) for i in range(3)], 1)
    return P
BANG, LUA, KHOI = 1, 64, 127; muc = lambda o, v: (o + np.round(np.clip(v, 0, 1) * 62)).astype(np.uint8)
def bay(W, H): return np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W]

def hat(f, x, y, D, cx, cy, r, o, sang, dac=1.):
    """mot cum khoi tron: sang tu tren trai, mep tan bang hat"""
    u, v = (x - cx) / r, (y - cy) / (r * .86); d = 1 - u * u - v * v; m = (d > 0) & (np.clip(d * 1.6, 0, 1) * dac > D); f[m] = muc(o, sang * (.62 + .30 * (-.5 * u - .7 * v) + .16 * np.clip(d, 0, 1)))[m]

def dan(f, x, y, px, py, ux, uy, L, R, cryo, lua=1., no=None):
    """than dan thon nhin nghieng: (px,py) la mui, (ux,uy) huong bay tren man hinh"""
    s = (px - x) * ux + (py - y) * uy; n = (x - px) * -uy + (y - py) * ux; w = R * np.clip(np.interp(s, [0, L * .26, L], [.25, 1, 1]), 0, 1); m = (s >= 0) & (s <= L) & (abs(n) <= w); lt = .70 - .30 * n / np.maximum(w, .1) * np.sign(ux + .01)
    f[m] = muc(KHOI, lt)[m]; q = m & (s < L * .24); f[q] = (muc(BANG, lt + .2) if cryo else muc(LUA, lt - .32))[q]; q = m & (abs(s - L * .5) < L * .07); f[q] = (muc(BANG, lt + .1) if cryo else muc(KHOI, lt - .5))[q]
    q = (s > L * .74) & (s <= L + 1) & (abs(n) <= R * 1 + (s - L * .74) * .55) & ~m; f[q] = muc(KHOI, np.full(x.shape, .22))[q]
    t = (s - L) / (L * 1.1 * lua); q = (t > 0) & (t < 1) & (abs(n) < R * (1.05 - t)); f[q] = muc(BANG if cryo else LUA, 1.05 - .75 * t)[q]

def phong(n=6, cryo=False, N=46, W=460, H=380):
    """goc (0,0) = mieng gian phong. Dan tang toc, khoi o lai roi tan"""
    x, y = grid(W, H); D = np.random.default_rng(4).random((H, W)) * .85; g = np.random.default_rng(11); a = np.radians(39); ux, uy = np.cos(a), -np.sin(a); x0, y0 = -110, 80; Z = [(k * 5, (k % 3 - 1) * 5.4 * .72, (k // 3) * -7 + (k % 3 - 1) * 5.0) for k in range(n)] if n > 1 else [(0, 0, 0)]; out = []
    P = [(b + t, i, 3 + 9.5 * t + .85 * t * t, *g.uniform(-1, 1, 3)) for i, (b, _, _) in enumerate(Z) for t in np.arange(0, 17, .28)]
    for k in range(N):
        f = np.zeros((H, W), np.uint8)
        for b, i, s, r1, r2, r3 in P:                                       # khoi doc duong bay
            q = (k - b) / (17 + 4 * r3)
            if 0 < q < 1: ox, oy = Z[i][1:]; hat(f, x, y, D, x0 + ox + ux * s + r1 * 2.4 + 5 * q, y0 + oy + uy * s + r2 * 2 - 9 * q, 3 + 8.5 * ease(q) + min(s, 80) * .02, BANG if cryo and r1 > -.2 else KHOI, .95 - .35 * q, 1.15 * (1 - q))
        for i, (b, ox, oy) in enumerate(Z):
            t = k - b
            if 0 <= t < 3: hat(f, x, y, D, x0 + ox, y0 + oy, 11 - 2 * t, BANG if cryo else LUA, 1.1 - .2 * t, 1)
            if 0 <= t < 17: s = 3 + 9.5 * t + .85 * t * t; dan(f, x, y, x0 + ox + ux * (s + 20), y0 + oy + uy * (s + 20), ux, uy, 20, 2.7, cryo, 1.1)
        out.append(f)
    return out

def ngam(R=3., N=80):
    """vong do dut doan chum lai quanh vung roi, giu suot luc dan roi, tat dan"""
    W, H = 340, 172; x, y = grid(W, H); r = np.hypot(x / SX, y / SY); g = np.hypot(x / SX**2, y / SY**2) / np.maximum(r, .01); th = np.arctan2(y * 2, x); out = []
    for k in range(N):
        f = np.zeros((H, W), np.uint8); t = ease(k / 9); q = R * (1.24 - .24 * t); a = (th + .02 * k) % (TAU / 8); f[(abs(r - q) < .8 * g) & (a < TAU / 8 * .62)] = 106; b = np.minimum(th % (TAU / 4), TAU / 4 - th % (TAU / 4)); f[(b * r < .05) & (abs(r - q) < .32)] = 92
        if k > N - 8: f[(x.astype(int) + y.astype(int) + k) % (k - N + 9) != 0] = 0
        out.append(f)
    return out

def roi(huong, cryo=False, N=15, W=210, H=350, cy=150, buoc=19., L=26, R=3.1):
    """dan roi nghieng ve (0, cy): khung cuoi mui cham dat; khoi mong keo sau"""
    x, y = grid(W, H); y = y - cy; D = np.random.default_rng(5 + (huong > 0)).random((H, W)) * .9; g = np.random.default_rng(2); vx, vy = huong * .26, 1.; l = np.hypot(vx, vy); vx, vy = vx / l, vy / l; J = g.uniform(-1, 1, (80, 2)); out = []
    for k in range(N):
        f = np.zeros((H, W), np.uint8); s = (N - 1 - k) * buoc
        for j in range(15):
            d = s + L + 5 + j * 7.; m = int(d / 7) % 80
            if -vy * d > -300: hat(f, x, y, D, -vx * d + J[m, 0] * 1.3, -vy * d + J[m, 1], 2.2 + j * .22, BANG if cryo else KHOI, .92 - .03 * j, 1 - j / 15)
        dan(f, x, y, -vx * s, -vy * s, vx, vy, L, R, cryo, .8); f[:3] = 0; out.append(f)
    return out

def cryo(R=2., N=45):
    """vong ngam xanh (30 khung) chum lai, 15 khung cuoi dau dan roi xuong"""
    F = roi(1, True, 15, 340, 430, 135, 19., 34, 4.4); W, H = 340, 430; x, y = grid(W, H); y = y - 135; r = np.hypot(x / SX, y / SY); g = np.hypot(x / SX**2, y / SY**2) / np.maximum(r, .01); th = np.arctan2(y * 2, x); out = []
    for k in range(N):
        f = np.zeros((H, W), np.uint8); t = ease(k / 26); q = R * (1.4 - .4 * t); f[abs(r - q) < .75 * g] = 44
        for j in range(6):                                                 # sau canh bong tuyet quay cham
            a = (th - .5 * (1 - t) + j * TAU / 6 + TAU / 12) % TAU - TAU / 12; m = (abs(a) < 1) & (r < q); u, v = r * np.cos(a), r * np.sin(a); e = .035; f[m & (abs(v) < e) & (u > q * .30)] = 54
            for c in (.55, .75): f[m & (abs(abs(v) - (u - q * c)) < e * 1.3) & (u > q * c) & (u < q * (c + .13))] = 48
        if k >= N - 15: q = F[k - N + 15]; f = np.where(q > 0, q, f)
        out.append(f)
    return out

def tinh_the(f, x, y, cx, cy, w, h, nghieng, o=BANG, k=1.):
    """mot tinh the bang nhon: ba mat sang, vua, toi"""
    v = (cy - y) / h; m0 = (v >= 0) & (v <= 1); c = cx + nghieng * v * h; u = (x - c) / (w * np.interp(v, [0, .25, 1], [.72, 1, .06])); m = m0 & (abs(u) <= 1); lt = np.where(u < -.25, .98, np.where(u < .3, .68, .40)) * k - .10 * (1 - v); f[m] = muc(o, lt)[m]; e = m0 & (abs(u) > 1) & (abs(x - c) < w * np.interp(v, [0, .25, 1], [.72, 1, .06]) + 1); f[e] = 6

def no_bang(R=2., N=26, co=1.):
    """co: co cum suong va chop trang, ban nho cho ten lua Black Eagle"""
    W, H = int(R * 130), int(R * 118); cy = H / 2 - R * SY - 10 if co == 1 else 6; x, y = grid(W, H); y = y - cy; r = np.hypot(x / SX, y / SY); g = np.hypot(x / SX**2, y / SY**2) / np.maximum(r, .01); D = np.random.default_rng(8).random((H, W)); G = np.random.default_rng(21); A = [(i * 2.39996, ((i + .5) / 26)**.5, G.uniform(.7, 1.25), G.uniform(-.2, .2)) for i in range(26)]; out = []
    for k in range(N):
        t = k / (N - 1); f = np.zeros((H, W), np.uint8); q = (R + .25) * ease(t * 1.7); v = np.clip(1 - abs(r - q) / (.05 + .22 * (1 - t)), 0, 1) * (1 - t)**.7; m = v > .30 + .5 * D; f[m] = muc(BANG, .5 + .5 * v)[m]
        for a, s, z, w in sorted(A, key=lambda p: p[1] * np.sin(p[0])):       # suong toe thap ra moi phia
            c = R * s * ease(t * 2); hat(f, x, y, D * .95, SX * c * np.cos(a) * 1.02, SY * c * np.sin(a) - 7 * z * ease(t * 1.4), (6 + 11 * ease(t * 1.6)) * z * co, BANG, 1.05 - .45 * t, .95 * (1 - t)**1.1)
        for i in range(22):                                                  # manh bang vang
            a, s, h = i * 2.39996 + .4, 13 + 23 * ((i * 7) % 11) / 11, 10 + 27 * ((i * 5) % 7) / 7; X = SX * R * .85 * ease(t * 1.5) * np.cos(a) * s / 36; Y = SY * R * .85 * ease(t * 1.5) * np.sin(a) * s / 36 - h * 4 * t * (1 - t) * 1.5
            if t < .8: m = abs(x - X) + abs(y - Y) * .8 < 2.6 * (1 - t * .6); f[m] = 60 if i % 3 else 50
        if k < 5: hat(f, x, y, D * .5, 0, -6, (34 - 5 * k) * co, BANG, 1.25, 1)
        f[:1] = f[-1:] = 0; f[:, :1] = f[:, -1:] = 0; out.append(f)
    return out

def dong(R=2., N=60):
    """mat dat phu bang: mang bang ran nut, tinh the moc o ria. Moi khung 3 khung hinh game: 180 = 12 giay. Giua vung khong moc gi cao de khong che don vi"""
    W, H = int(R * 2 * SX + 34), int(R * 2 * SY + 44); cy = 10; x, y = grid(W, H); y = y - cy; r = np.hypot(x / SX, y / SY); th = np.arctan2(y * 2, x); D = np.random.default_rng(12).random((H, W)); B = bay(W, H); G = np.random.default_rng(int(R * 10)); K = G.uniform(-R, R, (int(26 * R), 2)); out = []
    u, v = x / SX, y / SY; d = np.sort(np.hypot(u[..., None] - K[:, 0], v[..., None] - K[:, 1]), -1); nut = d[..., 1] - d[..., 0]; o = np.argmin(np.hypot(u[..., None] - K[:, 0], v[..., None] - K[:, 1]), -1); lt = G.uniform(.38, .66, len(K))[o]
    mep = R * (.90 + .05 * np.sin(5 * th + 1) + .045 * np.sin(11 * th + 2) + .03 * np.sin(19 * th)); n = int(13 * R); T = sorted([(i * TAU / n + G.uniform(-.08, .08), R * G.uniform(.80, .97), G.uniform(.7, 1.3), G.uniform(-.35, .35)) for i in range(n)], key=lambda p: p[1] * np.sin(p[0]))
    for k in range(N):
        g = ease(k / 4) if k < 4 else 1; tan = np.clip((k - (N - 16)) / 15, 0, 1); f = np.zeros((H, W), np.uint8); e = r / (mep * g + 1e-6); m = (e < 1) & (np.clip((1 - e) * 5, 0, 1) * (1 - tan)**.8 * .80 > B * .98); c = lt + .10 * (D - .5) + .10 * (e > .8); f[m] = muc(BANG, c)[m]
        q = m & (nut < .045); f[q] = muc(BANG, np.full(x.shape, .93))[q]; q = m & (nut > .045) & (nut < .085); f[q] = muc(BANG, lt - .2)[q]
        for a, s, z, ng in T:
            h = 15 * z * ease(k / 6) * (1 - tan)**.7 * (1 if np.sin(a) < .3 else .72)
            if h > 2: tinh_the(f, x, y, SX * s * np.cos(a), SY * s * np.sin(a) + 2, 3.1 * z, h, ng); tinh_the(f, x, y, SX * s * np.cos(a) + 4.2 * z, SY * s * np.sin(a) + 3, 2.2 * z, h * .58, ng + .3)
        f[:1] = f[-1:] = 0; f[:, :1] = f[:, -1:] = 0; out.append(f)
    return out

def tuyet():
    """bong tuyet 11 x 11: ba truc, nhanh nho, vien toi"""
    n = 13; f = np.zeros((n, n), int); c = n // 2
    for i in range(-4, 5): f[c + i, c] = 2
    for i in range(-4, 5):
        if abs(i): f[c + round(i * .5), c + i] = 2
        f[c - round(i * .5), c + i] = 2
    for s in (-1, 1):
        for e in (-1, 1): f[c + s * 3, c + e] = 1
        f[c + s * 3, c + s * 3] = 1; f[c - s * 3, c + s * 3] = 1; f[c, c + s * 3] = 1
    f[c, c] = 3; r = f.copy()
    for a in (-1, 0, 1):
        for b in (-1, 0, 1): r = np.where((r == 0) & (np.roll(f, (a, b), (0, 1)) > 0), 9, r)
    return [khung([''.join({0: '.', 9: 'o', 1: 'a', 2: 'b', 3: 'c'}[v] for v in l) for l in r], {'o': 5, 'a': 40, 'b': 56, 'c': 63})]

def hoi(N=16, W=96, H=80):
    x, y = grid(W, H); D = np.random.default_rng(6).random((H, W)); A = [(i * 2.39996, ((i + .5) / 11)**.5, .7 + .5 * ((i * 5) % 7) / 7) for i in range(11)]; out = []
    for k in range(N):
        t = k / (N - 1); f = np.zeros((H, W), np.uint8)
        for a, s, z in A: c = 25 * s * ease(t * 1.6); hat(f, x, y, D, c * np.cos(a), c * np.sin(a) * .55 - 9 * t * z, (4 + 7.5 * ease(t * 1.7)) * z, BANG, 1.05 - .5 * t, 1.05 * (1 - t)**1.1)
        for i in range(7): a = i * TAU / 7 + .3; X, Y = 30 * ease(t * 1.4) * np.cos(a), 15 * ease(t * 1.4) * np.sin(a) - 34 * t * (1 - t); m = abs(x - X) + abs(y - Y) < 2.2 * (1 - t); f[m] = 60
        out.append(f)
    return out

def bui(N, r0, dan, sang, W=48, H=40):
    """nhum bui bang nho cho tia Cryo: tia ban lien tuc nen phai nho va tat nhanh"""
    x, y = grid(W, H); D = np.random.default_rng(16).random((H, W)); A = [(i * 2.39996, ((i + .5) / 7)**.5, .7 + .5 * ((i * 5) % 7) / 7) for i in range(7)]; out = []
    for k in range(N):
        t = k / N; f = np.zeros((H, W), np.uint8)
        for a, s, z in A: c = dan * s * ease(t * 1.7 + .15); hat(f, x, y, D, c * np.cos(a), c * np.sin(a) * .6 - 3 * t, (r0 * (.6 + .8 * ease(t * 1.6))) * z, BANG, sang - .5 * t, 1.05 * (1 - t))
        if t < .5: m = (abs(x) < 3 - 5 * t) & (abs(y) < 1) | (abs(y) < 3 - 5 * t) & (abs(x) < 1); f[m] = 63
        out.append(f)
    return out

def no_dat(N=20, W=110, H=110, cy=22):
    """rocket cham dat: chop lua, cum khoi cuon len, dat da van"""
    x, y = grid(W, H); y = y - cy; D = np.random.default_rng(33).random((H, W)); g = np.random.default_rng(34); A = [(i * 2.39996, ((i + .5) / 12)**.5, *g.uniform(.7, 1.3, 2)) for i in range(12)]; out = []
    for k in range(N):
        t = k / (N - 1); f = np.zeros((H, W), np.uint8)
        for a, s, z, v in A:                                                # khoi: cot giua cao, chan loe ngang
            c = 24 * s * ease(t * 2.2 + .12); cao = (1.25 - s) * 46 * v * ease(t * 1.3); hat(f, x, y, D, c * np.cos(a), c * np.sin(a) * .5 - cao, (6 + 8 * ease(t * 1.8)) * z, KHOI, .72 - .30 * t, 1.2 * (1 - t)**1.0)
        if k < 9:
            q = k / 9
            for a, s, z, v in A[:8]: c = 15 * s * ease(q * 2 + .2); hat(f, x, y, D, c * np.cos(a), c * np.sin(a) * .5 - 16 * q * v, (9 - 5 * q) * z, LUA, 1.15 - .8 * q, 1.35 * (1 - q) + .1)
        for i in range(12):
            a, h, s = i * 2.39996 + .7, 14 + 26 * ((i * 5) % 7) / 7, 18 + 20 * ((i * 3) % 5) / 5
            if .04 < t < .7: q = t / .7; m = abs(x - s * q * np.cos(a)) + abs(y - s * .5 * q * np.sin(a) + h * 4 * q * (1 - q)) < 1.9 - q; f[m] = KHOI + 8
        out.append(f)
    return out

def linh(N=34, W=70, H=70):
    """khoi bang cao bang linh (28 diem anh), trong co bong nguoi mo; dung 20 khung roi vo vun"""
    x, y = grid(W, H); D = np.random.default_rng(9).random((H, W)); M = [(i * 2.39996, .4 + .6 * ((i * 5) % 9) / 9, 4 + (i * 11) % 23, 1.6 + ((i * 3) % 5) * .45) for i in range(20)]; out = []
    for k in range(N):
        f = np.zeros((H, W), np.uint8)
        if k < 20:
            g = ease((k + 2) / 5); h = 27 * g; tinh_the(f, x, y, -4.6, 9, 3.6, h * .62, -.12); tinh_the(f, x, y, 5.2, 10, 3.8, h * .7, .10)
            v = (9.5 - y) / max(h, 1); w = np.interp(v, [0, .1, .6, .84, 1], [6, 6.8, 6.4, 4.6, 1.8]); u = x / w; m = (v >= 0) & (v <= 1) & (abs(u) <= 1); f[m] = muc(BANG, np.where(u < -.4, .94, np.where(u < .5, .70, .46)))[m]
            b = m & (((np.hypot(x, (y + 11)) < 2.7)) | ((abs(x) < 3.2) & (y > -8) & (y < 1)) | ((abs(abs(x) - 1.7) < 1.1) & (y >= 1) & (y < 8))) & (k > 1); f[b] = muc(BANG, .24 + .16 * (x < 0))[b]; f[m & (abs(u + .42) < .09)] = 62; e = (v >= -.03) & (v <= 1.03) & (abs(x) > w) & (abs(x) < w + 1); f[e & (f == 0)] = 6
            if k > 15: q = m & (abs(np.sin(x * .9 + y * .55) * 3 + (y + 4) * .5) < .6); f[q] = 63
        else:
            t = (k - 20) / (N - 21)
            for a, s, z, w in M: X, Y = 17 * s * ease(t * 1.5) * np.cos(a), 9 + 8 * s * ease(t * 1.5) * np.sin(a) - z * (1 - min(1, t * 1.8)**2); m = abs(x - X) + abs(y - Y) * 1.2 < w * 1.5; m &= D > (t - .55) * 2.2; f[m] = muc(BANG, .55 + .4 * ((x < X) & (y < Y + 1)))[m]
            if t < .5: hat(f, x, y, D, 0, 1, 12 + 9 * t, BANG, .9, .55 * (1 - 2 * t))
        out.append(f)
    return out

def phut(N=7, W=40, H=34):
    """sung phong luu cua Hwarang: dom lua ngan o mieng nong roi mot cum khoi nho boc len"""
    x, y = grid(W, H); D = np.random.default_rng(31).random((H, W)); out = []
    for k in range(N):
        t = k / N; f = np.zeros((H, W), np.uint8)
        for a, r in ((.4, 1.), (2.6, .8), (4.4, .9)): c = 3.4 * ease(t * 1.5); hat(f, x, y, D, c * np.cos(a) + 1.2 * t, c * np.sin(a) * .6 - 5 * t, (1.8 + 2.4 * ease(t * 1.4)) * r, KHOI, .95 - .3 * t, 1.1 * (1 - t))
        if k < 2: m = np.hypot(x, y) < 2.6 - k; f[m] = muc(LUA, 1.02 - .22 * np.hypot(x, y))[m]
        out.append(f)
    return out

if __name__ == '__main__':
    o = sys.argv[1]; chi = set(sys.argv[2:]); open(f'{o}/pafx.pal', 'wb').write((palette() / 255 * 63).round().astype(np.uint8).tobytes())
    for n, fn in (('palch', lambda: phong(6)), ('palcc', lambda: phong(1, True)), ('parnm', ngam), ('parka', lambda: roi(1)), ('parkb', lambda: roi(-1)), ('pacst', cryo), ('pacsu', lambda: cryo(2.5)), ('pacbu', no_bang), ('pacbs', lambda: no_bang(2.5)), ('pacmb', lambda: no_bang(.8, 20, .55)), ('pacfd', dong), ('pacfs', lambda: dong(2.5)), ('paice', tuyet), ('pachl', hoi), ('pafrz', linh), ('parht', no_dat), ('pabmm', lambda: bui(6, 2.6, 4, 1.15)), ('pabmh', lambda: bui(9, 3.6, 10, 1.1)), ('pagmz', phut)):
        if not chi or n in chi: shp(f'{o}/{n}.shp', fn())
