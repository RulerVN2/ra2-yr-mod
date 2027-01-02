"""150 tile dia hinh on doi cua mod (TMP 1x1, phang). Tu ve hoan toan, khong dung diem anh cua game goc hay mod khac.
Nhom tile theo cac bo Mental Omega them vao (ten trong temperatmd.ini cua MO): LAT co kho / dat tran / be tong sam co vien chuyen,
co cao, hoa, dat set, dat soi, be tong nut / phu reu, mang nhua, vach duong, soc canh bao, huy hieu, nap ham, gach vun, van go.

Chay: python3 tools/make_tiles.py <isotem.pal cua game goc> [anh xem truoc.png]
Ghi assets/tiles/*.tem va mod/temperatmod.ini (pack_mod noi vao cuoi temperatmd.ini).
"""
import os, struct, sys
import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'assets', 'tiles')
ROWS = [4 * (k + 1) if k < 15 else 4 * (29 - k) for k in range(29)]           # hinh thoi 60x30: 29 hang, 900 diem
XY = [(30 - w // 2 + i, y) for y, w in enumerate(ROWS) for i in range(w)]
X, Y = (np.array(c, float) for c in zip(*XY))
U = np.clip((X + .5 - 30) / 60 + (Y + .5 - 15) / 30 + .5, 0, .999)           # toa do tren mat dat: u tang ve phia duoi-phai
V = np.clip((Y + .5 - 15) / 30 - (X + .5 - 30) / 60 + .5, 0, .999)           # v tang ve phia duoi-trai
GRASS, TRANG = (164, 170, 82), 13                                            # mau trung binh cua o co goc; loai dat "trong"
ROUGH, PAVE = 14, TRANG                          # be tong nen = loai 13 nhu LAT Pavement goc; 11 (duong) lam game khong dat duoc MCV len do


def noise(n, seed):
    """nhieu muot lap lai theo chu ky 1 o (nen cac mau ghep khit nhau), -1..1, n nut moi canh"""
    g = np.random.default_rng(seed).random((n, n)) * 2 - 1
    x, y = U * n, V * n; i, j = x.astype(int), y.astype(int); a, b = x - i, y - j; a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b)
    p = lambda di, dj: g[(i + di) % n, (j + dj) % n]
    return (p(0, 0) * (1 - a) + p(1, 0) * a) * (1 - b) + (p(0, 1) * (1 - a) + p(1, 1) * a) * b


def hat(seed):
    """hat tung diem"""
    return np.random.default_rng(seed).random(len(X)) * 2 - 1


def ground(color, seed, fine=13, broad=9, tint=(1, 1, .6), base=7):
    """nen dat: mang lon chung cho ca bo (ghep khit), hat mau rieng tung mau"""
    l = noise(5, base) * broad + noise(15, base + 1) * broad * .6 + hat(seed) * fine + noise(11, seed + 1) * broad * .5
    return np.array(color, float) + l[:, None] * np.array(tint)


def put(c, mask, color, jit=0, seed=0):
    c[mask] = np.array(color, float) + (hat(seed + 99)[mask] * jit)[:, None]
    return c


def shade(c, mask, d): c[mask] += d


def edge_soft(): return (U > .07) & (U < .93) & (V > .07) & (V < .93)        # chi tiet giu cach canh o de khong bi cat


def disc(u, v, r): return np.hypot(U - u, (V - v)) < r


def seg(u0, v0, u1, v1, w):
    """doan thang rong w tren mat dat"""
    d = np.array((u1 - u0, v1 - v0)); t = np.clip(((U - u0) * d[0] + (V - v0) * d[1]) / max(d @ d, 1e-9), 0, 1)
    return np.hypot(U - u0 - t * d[0], V - v0 - t * d[1]) < w


def tufts(c, seed, n, color, h):
    """bui co: vai vet doc tren man hinh, ngon sang, chan toi"""
    r = np.random.default_rng(seed)
    for _ in range(n):
        u, v = r.uniform(.12, .88, 2); x, y = 30 + (u - v) * 30, (u + v) * 15; H = r.uniform(*h)
        for k in range(-2, 3):
            lean = k * r.uniform(.1, .5); hh = H * (1 - abs(k) * .18)
            d = y - Y; m = (d >= 0) & (d <= hh) & (np.abs(X - (x + k + lean * d)) < .6)
            c[m] = np.array(color, float) + ((d[m] / max(hh, 1) - .45) * 55)[:, None]
        shade(c, (np.abs(X - x) < 3) & (np.abs(Y - y - 1) < 1), -28)
    return c


def stones(c, seed, n, color, r0, r1):
    """hon da: mat tren sang, bong do xuong phai"""
    r = np.random.default_rng(seed)
    for _ in range(n):
        u, v = r.uniform(.1, .9, 2); s = r.uniform(r0, r1); tone = r.uniform(-18, 14)
        shade(c, disc(u + s * .6, v, s), -32)
        m = disc(u, v, s); put(c, m, np.add(color, tone), 7, seed); shade(c, m & disc(u - s * .35, v - s * .35, s * .7), 24)
    return c


def slab(color, seed, cells=2, gap=-26, fine=6, hi=11, tam=7):
    """nen be tong: cells x cells tam moi o, khe toi co mep sang"""
    c = ground(color, seed, fine, 5, (1, 1, 1), base=31)
    r = np.random.default_rng(seed)
    gu, gv = (U * cells).astype(int), (V * cells).astype(int); c += r.uniform(-tam, tam, (cells, cells))[gu, gv][:, None]
    fu, fv = (U * cells) % 1, (V * cells) % 1; w = .035 * cells
    shade(c, (fu < w) | (fv < w), gap); shade(c, ((fu >= w) & (fu < 2 * w)) | ((fv >= w) & (fv < 2 * w)), hi)
    return c


def crack(c, seed, n=2, d=-48):
    r = np.random.default_rng(seed)
    for _ in range(n):
        u, v = r.uniform(.15, .85, 2); a = r.uniform(0, 6.28)
        for _ in range(r.integers(3, 7)):
            a += r.uniform(-.8, .8); s = r.uniform(.08, .17); u1, v1 = u + s * np.cos(a), v + s * np.sin(a)
            m = seg(u, v, u1, v1, .018) & edge_soft(); shade(c, m, d); u, v = u1, v1
    return c


def clear_mask(bits, seed):
    """phan con la co cua manh vien: bits 1=canh tren-phai, 2=duoi-phai, 4=duoi-trai, 8=tren-trai la co (thu tu LAT cua game)"""
    wob = .22 + noise(6, 51) * .09 + noise(14, 52) * .05 + hat(seed) * .025
    m = np.zeros(len(X), bool)
    for bit, dist in ((1, V), (2, 1 - U), (4, 1 - V), (8, U)):
        if bits & bit: m |= dist < wob
    return m


def lat(color, fine, tint, deco, broad=9):
    """4 mau giua + 16 manh vien (manh 1 = kin, manh 16 = co bao quanh)"""
    base = lambda s: deco(ground(color, s, fine, broad, tint), s)
    out = [base(100 + k) for k in range(4)]
    for bits in range(16):
        c = base(200 + bits); m = clear_mask(bits, 300 + bits); g = ground(GRASS, 400 + bits, 17, 8)
        near = np.zeros(len(X), bool)
        for du, dv in ((.04, 0), (-.04, 0), (0, .04), (0, -.04)):                     # mep dat sat co toi di mot chut
            wob = clear_mask(bits, 300 + bits); x, y = 30 + (U + du - V - dv) * 30, (U + du + V + dv) * 15
            idx = np.array([INDEX.get((int(a), int(b)), i) for i, (a, b) in enumerate(zip(x, y))]); near |= wob[idx]
        shade(c, near & ~m, -14); c[m] = g[m]; out.append(c)
    return out


INDEX = {p: i for i, p in enumerate(XY)}


def dry_grass(c, s):
    """moi mau mot kieu dom rieng, tat dan ve mep o de van ghep khit; bui co thua, moi mau mot so luong"""
    giua = np.clip(np.minimum(np.minimum(U, 1 - U), np.minimum(V, 1 - V)) * 5, 0, 1)
    c += (noise(4, s * 7 + 3) * 11 * giua)[:, None] * np.array((1, .9, .5))
    return tufts(c, s, (1, 3, 0, 2)[s % 4], (180, 156, 88), (2, 5))


def soil(c, s): return stones(c, s, 7, (140, 112, 82), .018, .035)


def dark_pave(c, s):
    p = slab((104, 104, 104), s, 2, -11, 6, 3, 2.5); return crack(p, s, 1, -22) if s % 3 == 0 else p


def tall(k):
    c = ground(GRASS, 500 + k, 17, 8); tufts(c, 600 + k, 13 + k, (112, 140, 52), (5, 10)); return tufts(c, 650 + k, 6, (158, 178, 70), (4, 8))


def flowers(k):
    c = ground(GRASS, 700 + k, 16, 8); tufts(c, 710 + k, 5, (132, 158, 62), (2, 4))
    r = np.random.default_rng(720 + k); col = [(232, 226, 200), (226, 196, 60), (196, 74, 60), (150, 120, 190), (232, 226, 200), (226, 196, 60)][k]
    for _ in range(4):
        u, v = r.uniform(.2, .8, 2)
        for _ in range(r.integers(4, 10)):
            a, b = u + r.normal(0, .06), v + r.normal(0, .06); x, y = 30 + (a - b) * 30, (a + b) * 15
            shade(c, (np.abs(X - x) < 1.2) & (np.abs(Y - y - 1) < .7), -40); put(c, (np.abs(X - x) < 1.1) & (np.abs(Y - y) < .6), col, 10, k)
    return c


def clay(k):
    c = ground((176, 112, 74), 800 + k, 9, 12, (1, .85, .6), base=61); crack(c, 810 + k, 2 + k % 3, -34); return stones(c, 820 + k, 3, (170, 130, 100), .015, .03)


def stony(k):
    c = ground((150, 134, 98), 900 + k, 14, 10, base=71); stones(c, 910 + k, 12 + k * 2, (148, 142, 124), .025, .075); return tufts(c, 920 + k, 2, (130, 150, 62), (2, 4))


def cracked(k):
    c = slab((164, 158, 142), 1000 + k, 1 + k % 2, -30, 7); crack(c, 1010 + k, 2 + k % 4)
    if k >= 4: stones(c, 1020 + k, 5, (160, 154, 138), .02, .045)
    return c


def overgrown(k):
    c = slab((154, 150, 132), 1100 + k, 2, -34, 8); crack(c, 1110 + k, 2)
    m = (noise(5, 1120 + k) + noise(13, 1130 + k) * .5 + hat(1140 + k) * .15 > .22 - k * .03) & edge_soft()
    m |= (((U * 2) % 1 < .11) | ((V * 2) % 1 < .11)) & (noise(9, 1150 + k) > -.2)
    c[m] = ground((118, 140, 56), 1160 + k, 24, 10)[m]; return tufts(c, 1170 + k, 3, (126, 150, 58), (2, 4))


def asphalt_base(s): return ground((82, 82, 84), s, 10, 5, (1, 1, 1), base=81)


def asphalt(k):
    c = asphalt_base(1200 + k); r = np.random.default_rng(1210 + k)
    if k % 5 == 0: crack(c, k, 3, -30)
    elif k % 5 == 1:                                                                 # mieng va
        u, v = r.uniform(.25, .5, 2); shade(c, (U > u) & (U < u + .34) & (V > v) & (V < v + .28), -17); shade(c, seg(u, v, u + .34, v, .02), 20)
    elif k % 5 == 2:                                                                 # vet dau loang
        shade(c, disc(.5, .45, .18) & (noise(9, 1220 + k) > -.35), -26); shade(c, disc(.42, .4, .06), 12)
    elif k % 5 == 3:                                                                 # vet banh xich
        for t in np.arange(.06, 1, .085):
            shade(c, seg(t, .24, t, .36, .018) | seg(t, .64, t, .76, .018), -24)
    else: stones(c, 1230 + k, 8, (112, 110, 106), .012, .028)
    if k >= 5: crack(c, 1240 + k, 1, -24)
    return c


def marking(k):
    c = asphalt_base(1300 + k); W, Yl = (208, 206, 194), (214, 172, 52)
    wear = noise(13, 1310 + k) + hat(1320 + k) * .5 > -.55
    def p(m, col): put(c, m & wear, col, 9, k)
    if k == 0: p(np.abs(V - .5) < .045, W)                                            # vach giua
    elif k == 1: p((np.abs(V - .5) < .045) & ((U % .5) < .3), Yl)                     # vach dut
    elif k == 2: p((np.abs(V - .42) < .032) | (np.abs(V - .58) < .032), Yl)           # vach doi
    elif k == 3: p((U > .36) & (U < .64) & ((V * 5) % 1 < .55), W)                    # vach qua duong
    elif k == 4: p(seg(.2, .5, .72, .5, .055) | seg(.76, .5, .58, .33, .055) | seg(.76, .5, .58, .67, .055), W)   # mui ten
    elif k == 5: p((np.abs(U - .5) < .045) | (np.abs(V - .5) < .045), W)
    elif k == 6:
        p(((np.abs(U - .2) < .035) | (np.abs(U - .8) < .035)) & (V > .18) & (V < .82), W); p((np.abs(V - .2) < .035) & (U > .18) & (U < .82), W)
    else: p(((np.abs(U - V) < .05) | (np.abs(U + V - 1) < .05)) & edge_soft(), Yl)
    return c


def warning(k):
    c = slab((158, 152, 138), 1400 + k, 2, -22); wear = noise(12, 1410 + k) + hat(1420 + k) * .45 > -.6
    band = [V < .22, V > .78, U < .22, U > .78, np.minimum(U, 1 - U) < .16, np.minimum(V, 1 - V) < .16,
            np.minimum(np.minimum(U, 1 - U), np.minimum(V, 1 - V)) < .15, np.abs(V - .5) < .17][k]
    stripe = ((U + V) * 5) % 1 < .5
    put(c, band & stripe & wear, (216, 170, 44), 9, k); put(c, band & ~stripe & wear, (52, 50, 46), 7, k); return c


def logo(k):
    """huy hieu son tren san: moi phe mot hinh rieng"""
    c = slab((150, 146, 132), 1500 + k, 1, -20); R = np.hypot(U - .5, V - .5); A = np.arctan2(V - .5, U - .5)
    sx, sy = (U - V) / 1.0, (U + V - 1)                                              # toa do dung theo man hinh
    wear = noise(12, 1510 + k) + hat(1520 + k) * .45 > -.72
    def p(m, col): put(c, m & wear, col, 8, k)
    p((R > .36) & (R < .42), (58, 56, 52))
    star = lambda n, r1, r2: R < r1 * r2 / (r2 + (r1 - r2) * np.abs(((A + 2.356) / (6.2832 / n)) % 1 - .5) * 2 + 1e-9)
    if k == 0: p(R < .34, (52, 72, 132)); p(star(5, .3, .12), (228, 226, 214))
    elif k == 1: p(R < .34, (214, 178, 60)); p((np.abs(sx) + np.abs(sy) * 1.3 < .36), (52, 72, 132)); p(np.abs(sx) + np.abs(sy) * 1.3 < .16, (228, 226, 214))
    elif k == 2: p(R < .34, (44, 110, 128)); p((np.abs(sy + np.abs(sx) * .8 - .02) < .05) | (np.abs(sy + np.abs(sx) * .8 + .17) < .05), (228, 226, 214))
    elif k == 3: p(R < .34, (168, 46, 38)); p(star(5, .3, .12), (226, 190, 62))
    elif k == 4: p(R < .34, (168, 46, 38)); p(star(8, .3, .14), (226, 190, 62)); p(R < .08, (60, 100, 66))
    else:
        p(R < .34, (64, 100, 66)); p((np.abs(sx) < .24 - np.maximum(sy, 0) * .9) & (sy > -.18), (226, 190, 62)); p((np.abs(sx) < .05) & (np.abs(sy) < .14), (64, 100, 66))
    return c


def hatch(k):
    c = slab((152, 148, 134), 1600 + k, 1, -20); R = np.hypot(U - .5, V - .5)
    box = (np.abs(U - .5) < .27) & (np.abs(V - .5) < .27)
    if k in (0, 3):                                                                  # nap tron
        put(c, R < .3, (78, 76, 72), 6, k); put(c, (R < .25), (116, 112, 102), 7, k)
        for t in np.arange(.31, .72, .09): shade(c, (np.abs((U if k else V) - t) < .018) & (R < .22), -34)
    elif k in (1, 4):                                                                # luoi thong gio
        put(c, box, (58, 58, 56), 5, k)
        for t in np.arange(.27, .76, .095): put(c, seg(t, .25, t, .75, .022) if k == 1 else seg(.25, t, .75, t, .022), (150, 148, 138), 8, k)
    elif k in (2, 5):                                                                # cua ham hai canh
        put(c, box, (112, 106, 88), 8, k); shade(c, np.abs(V - .5) < .022, -55)
        for a in (.3, .7):
            for b in (.3, .7): put(c, disc(a, b, .03), (196, 188, 160))
        if k == 5: put(c, box & (np.abs(V - .5) > .2) & (((U + V) * 7) % 1 < .5), (210, 166, 44), 8, k)
    return c


def rubble(k):
    c = ground((136, 122, 96), 1700 + k, 18, 12, base=91); r = np.random.default_rng(1710 + k)
    for _ in range(10 + k * 2):
        u, v = r.uniform(.12, .88, 2); a = r.uniform(0, 3.14); s = r.uniform(.04, .11)
        d = (np.cos(a) * s, np.sin(a) * s); col = [(166, 92, 66), (160, 154, 138), (106, 100, 90)][r.integers(0, 3)]
        shade(c, seg(u + .04, v, u + .04 + d[0], v + d[1], .033), -38)
        m = seg(u, v, u + d[0], v + d[1], .033); put(c, m, col, 9, k); shade(c, m & seg(u - .018, v - .018, u - .018 + d[0], v - .018 + d[1], .02), 26)
    return stones(c, 1720 + k, 6, (150, 142, 124), .012, .03)


def wood(k):
    r = np.random.default_rng(1800 + k); across = k % 2; a, b = (V, U) if across else (U, V)
    tone = [(146, 108, 70), (146, 108, 70), (122, 90, 62), (122, 90, 62), (156, 130, 94), (156, 130, 94)][k]
    i = (a * 6).astype(int); c = np.array(tone, float) + r.uniform(-16, 16, 6)[i][:, None]
    c += (np.sin(b * 60 + r.uniform(0, 6, 6)[i] + noise(7, 1810 + k) * 5) * 7 + hat(1820 + k) * 7)[:, None]
    shade(c, (a * 6) % 1 < .11, -44); cut = r.uniform(.25, .75, 6)[i]; shade(c, np.abs(b - cut) < .022, -40)
    shade(c, (((a * 6) % 1 - .55) ** 2 < .012) & ((np.abs(b - cut - .07) < .018) | (np.abs(b - cut + .07) < .018)), -50)
    if k >= 4: c = np.where((noise(6, 1830 + k) > .42)[:, None], ground((140, 116, 84), 1840 + k, 14, 8), c)
    return c


def sets():
    """(ten bo, tien to file, loai dat, mau radar thap/cao tinh tu anh, danh sach tile)"""
    nen = []
    for ten, pre, dat, tiles in (('Dry Grass', 'qdry', TRANG, lat((188, 164, 88), 15, (1, 1, .6), dry_grass, 2.5)),
                                 ('Bare Soil', 'qsoil', TRANG, lat((148, 112, 76), 14, (1, .9, .7), soil)),
                                 ('Dark Pavement', 'qdpv', PAVE, lat((104, 104, 104), 6, (1, 1, 1), dark_pave))):
        # hai bo lien nhau: 4 mau kin roi 16 manh vien, de trinh ve ban do tu noi vien (LATGroups cua FA2sp)
        nen += [(f'ROCE {ten}', pre, dat, tiles[:4]), (f'ROCE {ten} Edges', pre + 'e', dat, tiles[4:])]
    return nen + [
            ('ROCE Tall Grass', 'qtall', TRANG, [tall(k) for k in range(6)]),
            ('ROCE Grass Flowers', 'qflow', TRANG, [flowers(k) for k in range(6)]),
            ('ROCE Clay', 'qclay', TRANG, [clay(k) for k in range(6)]),
            ('ROCE Stony Soil', 'qston', ROUGH, [stony(k) for k in range(6)]),
            ('ROCE Cracked Pavement', 'qcrk', PAVE, [cracked(k) for k in range(8)]),
            ('ROCE Overgrown Pavement', 'qovr', PAVE, [overgrown(k) for k in range(8)]),
            ('ROCE Asphalt Bits', 'qasf', PAVE, [asphalt(k) for k in range(10)]),
            ('ROCE Road Markings', 'qmark', PAVE, [marking(k) for k in range(8)]),
            ('ROCE Warning Stripes', 'qwarn', PAVE, [warning(k) for k in range(8)]),
            ('ROCE Faction Logos', 'qlogo', PAVE, [logo(k) for k in range(6)]),
            ('ROCE Hatches', 'qhat', PAVE, [hatch(k) for k in range(6)]),
            ('ROCE Rubble', 'qrub', ROUGH, [rubble(k) for k in range(6)]),
            ('ROCE Wood Planks', 'qwood', TRANG, [wood(k) for k in range(6)])]


def palette(path):
    p = np.frombuffer(open(path, 'rb').read()[:768], np.uint8).reshape(256, 3).astype(float)
    return p * (255 / p.max())


def quantize(c, pal):
    ok = np.array([i for i in range(1, 240) if not 16 <= i < 32 and not (pal[i][0] > 200 and pal[i][1] < 60 and pal[i][2] > 200)])
    d = pal[ok][None] - np.clip(c, 0, 255)[:, None]; g = d.mean(2, keepdims=True)
    return ok[(((d - g) ** 2).sum(2) * 1.5 + (d ** 2).sum(2)).argmin(1)].astype(np.uint8)


def tmp(idx, terrain, radar):
    """TMP mot o 60x30: diem anh + do sau cua o phang (giam dan 29..1 theo hang)"""
    z = b''.join(bytes([29 - y]) * w for y, w in enumerate(ROWS))
    head = struct.pack('<5i4iI3B6B3x', 0, 0, 52 + 1800, 52 + 900, 0, 0, 0, 0, 0, 2, 0, terrain, 0, *radar, *radar)
    return struct.pack('<5I', 1, 1, 60, 30, 20) + head + idx.tobytes() + z


def main(argv):
    pal = palette(argv[0]); os.makedirs(OUT, exist_ok=True)
    ini = ['; tu sinh boi tools/make_tiles.py; pack_mod danh so lai cac bo va noi vao cuoi temperatmd.ini']; anh = []; n = 0
    for k, (ten, pre, terrain, tiles) in enumerate(sets()):
        tong = []
        for i, c in enumerate(tiles):
            idx = quantize(c, pal); rgb = [int(v) for v in pal[idx].mean(0)]; tong.append(pal[idx].mean(0))
            open(os.path.join(OUT, f'{pre}{i + 1:02d}.tem'), 'wb').write(tmp(idx, terrain, rgb)); anh.append((ten, idx)); n += 1
        m = ','.join(str(int(v)) for v in np.mean(tong, 0))
        ini += ['', f'[TileSet{k:04d}]', f'SetName={ten}', f'FileName={pre}', f'TilesInSet={len(tiles)}', f'LowRadarColor={m}', f'HighRadarColor={m}', 'AllowToPlace=yes']
    open(os.path.join(ROOT, 'mod', 'temperatmod.ini'), 'w').write('\n'.join(ini) + '\n')
    print(n, 'tile')
    if len(argv) > 1: preview(anh, pal, argv[1])


def preview(anh, pal, path):
    """moi bo mot hang, tile xep theo hinh thoi tren nen co"""
    from PIL import Image, ImageDraw
    rows = []
    for ten, idx in anh:
        if not rows or rows[-1][0] != ten: rows.append((ten, []))
        rows[-1][1].append(idx)
    im = Image.new('RGB', (20 * 64 + 16, sum(52 for _ in rows) + 8), (40, 40, 40)); y = 4
    for ten, L in rows:
        ImageDraw.Draw(im).text((8, y), f'{ten} ({len(L)})', fill=(230, 230, 230))
        for i, idx in enumerate(L):
            a = np.zeros((30, 60, 4), np.uint8)
            for (x, yy), v in zip(XY, idx): a[yy, x] = (*pal[v].astype(int), 255)
            t = Image.fromarray(a); im.paste(t, (8 + i * 64, y + 15), t)
        y += 52
    im.resize((im.width * 2, im.height * 2), 0).save(path)


if __name__ == '__main__': main(sys.argv[1:])
