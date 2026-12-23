"""Hieu ung ba chieu cua Chrono Warshop. Dich chuyen: vong luc giac mong loang ra dung vung 3x3 o.
Hai chieu vung 4 o khac han nhau ve HINH va HUONG: Overdrive la nang luong bung ra ngoai (loi gai, mang dien, vet toc do); Rewind la manh vo xoay nguoc vao trong, ghep thanh dong ho.
Muc chi tiet va tong lanh, it bao hoa hoc theo Mental Omega; hinh tu ve.
Chay: python3 tools/make_chrono_fx.py assets/allied
Dich chuyen dung euprfx.pal (1..31); hai chieu vung dung euchfx.pal: 1..31 ngoc bac, 33..63 xanh thep len vang trang, tu toi den sang.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from make_orbital_fx import ease, grid, shp, stamp

def pulse(N=14, W=200, H=200, cy=100):
    y, x = np.mgrid[0:H, 0:W] + .5; x -= W / 2; y -= cy; u, v = x / 42.43, y / 21.21; g = np.random.default_rng(3); rays = [(a * 1.25 * np.cos(t), a * 1.25 * np.sin(t), k) for a, t, k in zip(g.uniform(.2, 1, 11), g.uniform(0, 6.28, 11), g.uniform(.6, 1.2, 11))]; o = []
    hexd = lambda r: np.maximum(abs(v), abs(u) * .866 + abs(v) * .5) / .866 - r
    for k in range(N):
        t = k / (N - 1); a = 1 - max(0, (t - .55) / .45); q = np.zeros((H, W))
        for r, s in ((.45 + 1.1 * ease(t * 1.7), 1.), ((.25 + .75 * ease(t * 1.7)), .55)): q = np.maximum(q, s * a * np.exp(-(hexd(r) / (.030 + .02 * (abs(v) > abs(u) * .5)))**2))
        for ru, rv, s in rays:                                                               # soi sang moc tu dat, rut len roi mat
            h = 62 * s; top = h * ease(t * 2.2); bot = h * ease(max(0, t * 1.9 - .55)); z = rv * 21.21 - y; q = np.maximum(q, (abs(x - ru * 42.43) < .6) * (z > bot) * (z < top) * a * (.35 + .55 * z / h))
        o.append(np.where(q > .14, 1 + np.clip(q, 0, 1) * 30, 0).astype(np.uint8))
    return o

# ---------- hai chieu vung: ve net gap 3 roi thu nho, nang luong co chi tiet theo loi Mental Omega (bung tu tam, mang dien nut, tat nhanh) ----------
W, H, K, CU, CV = 420, 300, 3, 42.43, 21.21; CX, CY = W / 2, 150.
P3 = lambda u, v, z=0.: ((CX + u * CU) * K, (CY + v * CV - z) * K)                              # toa do dat (o) va do cao (px) -> anh ve
GY, GX = np.mgrid[0:H, 0:W] + .5; GU, GV = (GX - CX) / CU, (GY - CY) / CV; GR = np.hypot(GU, GV); GT = np.arctan2(GV, GU)

def field(seed, n=768):
    """nhieu lien mach, lay mau noi suy bang field(...)(u, v)"""
    rng = np.random.default_rng(seed); f = np.zeros((n, n))
    for o, k in ((8, 1.), (16, .6), (32, .35)): g = np.pad(rng.random((o, o)), (0, 1), mode='wrap'); t = np.arange(n) / n * o; i = t.astype(int); w = t - i; w = w * w * (3 - 2 * w); m = g[i] * (1 - w[:, None]) + g[i + 1] * w[:, None]; f += k * (m[:, i] * (1 - w) + m[:, i + 1] * w)
    f = (f - f.mean()) / f.std()
    return lambda u, v: f[(v * n / 8 % n).astype(int) % n, (u * n / 8 % n).astype(int) % n]

def web(f, g, u, v, w=.10):
    """mang soi dien: duong muc 0 cua hai lop nhieu"""
    return np.maximum(np.clip(1 - abs(f(u, v)) / w, 0, 1), .7 * np.clip(1 - abs(g(u * 1.3, v * 1.3)) / (w * .8), 0, 1))

class Ink:
    """net sang ve o do phan giai gap 3"""
    def __init__(s): s.im = Image.new('L', (W * K, H * K)); s.d = ImageDraw.Draw(s.im)
    def line(s, pts, v, w=3): s.d.line([tuple(p) for p in pts], fill=int(255 * min(1, max(0, v))), width=max(1, int(w)), joint='curve')
    def poly(s, pts, v): s.d.polygon([tuple(p) for p in pts], fill=int(255 * min(1, max(0, v))))
    def dot(s, p, r, v): s.d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=int(255 * min(1, max(0, v))))
    def out(s): return np.array(s.im.resize((W, H), Image.BOX), float) / 255

index = lambda q, base, cut=.22: np.where(q > cut, base + np.clip((q - cut) / (1 - cut), 0, 1) * 30, 0).astype(np.uint8)

def surge(base=33, N=20):
    """Overdrive: loi gai nang luong bung o tam, mang dien nut loang ra 4 o roi rong giua, tia set va vet toc do ban ra ngoai"""
    rng = np.random.default_rng(11); f, g = field(1), field(2); o = []
    spikes = [(rng.uniform(0, 6.283), rng.uniform(.15, 1.) ** .7, rng.uniform(.55, 1.15), rng.uniform(.5, 1)) for _ in range(120)]; streaks = [(rng.uniform(0, 6.283), rng.uniform(0, .35), rng.uniform(.8, 1.7), rng.uniform(0, 16)) for _ in range(58)]; sparks = [(rng.uniform(0, 6.283), rng.uniform(1.4, 4.2), rng.uniform(26, 78)) for _ in range(70)]
    for k in range(N):
        t = k / (N - 1); front = 4.05 * ease(min(1, (k + 1.5) / 11)); q = np.zeros((H, W)); die = np.clip((t - .55) / .45, 0, 1)
        env = np.clip((front - GR) / .18, 0, 1) * np.clip((GR - front + 2.7 - 1.3 * t) / 1.4, 0, 1); m = np.maximum(web(f, g, GU + .25 * t, GV - .2 * t, .24), .8 * web(g, f, GU * 1.9 - .2 * t, GV * 1.9, .26)) * env; q = np.maximum(q, (m - .75 * die) * (.62 + .38 * np.clip(1 - (front - GR) / .7, 0, 1)))
        rim = np.clip(1 - abs(GR - front + .10 * f(GU * 2, GV * 2)) / .055, 0, 1); q = np.maximum(q, rim * (1 - die * 1.3))
        ink = Ink(); L = 1.35 * ease(min(1, (k + 1) / 5)); fade = np.clip(1 - (t - .22) / .3, 0, 1)
        if fade > 0:
            for th, el, l, b in spikes:                                                             # moi gai ba doan, sang o goc va mo dan ra ngon
                r0 = L * .10 + 3.2 * max(0, t - .2); r1 = r0 + L * l * (1 - .35 * el); z = L * 46 * el * l; at = lambda x: P3(np.cos(th) * (r0 + (r1 - r0) * x), np.sin(th) * (r0 + (r1 - r0) * x), z * (.12 + .88 * x))
                for x, y, c, w in ((.62, 1, .46, 3), (.3, .64, .72, 4), (0, .32, 1., 5)): ink.line([at(x), at(y)], c * b * fade, w)
            q = np.maximum(q, np.clip(1.5 - np.hypot(GU, (GV + 5 * L / CV)) / (.50 * L) + .22 * f(GU * 3, GV * 3), 0, 1) * np.clip(1 - (t - .14) / .16, 0, 1))
        br = np.random.default_rng(50 + k // 2)
        if t < .7:                                                                              # tia set bo tren mat dat, doi dang hai khung mot lan
            for i in range(6):
                th = i * 1.047 + br.uniform(-.3, .3); pts = [(front * x * np.cos(th + br.normal(0, .16) * x), front * x * np.sin(th + br.normal(0, .16) * x)) for x in np.linspace(.25, 1, 9)]; ink.line([P3(*p) for p in pts], .95 * (1 - .8 * max(0, t - .4) / .3), 4)
                j = br.integers(3, 7); a, b = pts[j]; e = th + br.choice((-1, 1)) * .8; ink.line([P3(a, b), P3(a + .35 * np.cos(e) + br.normal(0, .06), b + .35 * np.sin(e)), P3(a + .75 * np.cos(e + .3), b + .75 * np.sin(e + .3))], .7 * (1 - t), 3)
        for th, d, l, z in streaks:                                                             # vet toc do, ban thang ra ngoai
            x = np.clip((t - d) / .5, 0, 1); r1 = 4.4 * ease(x); r0 = max(0, r1 - l * (1 - x * .6))
            if 0 < x < 1 and r1 > .8:
                for i in range(4): a, b = r0 + (r1 - r0) * i / 4, r0 + (r1 - r0) * (i + 1) / 4; ink.line([P3(np.cos(th) * a, np.sin(th) * a, z), P3(np.cos(th) * b, np.sin(th) * b, z)], (.3 + .2 * i) * (1.15 - x), 3)
        for th, r, z in sparks:
            x = t * 1.05; ink.dot(P3(np.cos(th) * r * ease(x), np.sin(th) * r * ease(x), max(0, z * 4 * x * (1 - x) * .8)), 2.6 * (1 - .5 * x), 1.1 - .75 * x)
        o.append(index(np.maximum(q, ink.out()), base))
    return o

def stroke(ch):
    """chu so La Ma bang net thang; o vuong rong 1 cao 1"""
    x, r = 0., []
    for c in ch:
        if c == 'I': r += [((x + .1, 0), (x + .1, 1))]; x += .3
        if c == 'V': r += [((x, 0), (x + .32, 1)), ((x + .32, 1), (x + .64, 0))]; x += .8
        if c == 'X': r += [((x, 0), (x + .62, 1)), ((x, 1), (x + .62, 0))]; x += .8
    return [((a - x / 2 + .08, b), (c - x / 2 + .08, d)) for (a, b), (c, d) in r]
ROMAN = 'XII I II III IV V VI VII VIII IX X XI'.split()

def restore(base=1, N=24):
    """Rewind: manh kinh va bui nang luong xoay nguoc vao trong, ghep thanh mat dong ho co so La Ma, kim quay nguoc, loe sang roi tan thanh dom bay len"""
    rng = np.random.default_rng(4); f, g = field(7), field(8); o = []; shards = [(rng.uniform(0, 6.283), rng.choice((3.72, 3.72, 2.5, 1.5, .9)) * rng.uniform(.96, 1.04), rng.uniform(.6, 2.2), rng.uniform(14, 74), rng.uniform(.10, .24), rng.uniform(0, 6.283), rng.uniform(0, .2), rng.integers(3, 6)) for _ in range(84)]; motes = [(rng.uniform(0, 6.283), rng.uniform(.4, 3.9), rng.uniform(20, 70), rng.uniform(0, .25)) for _ in range(60)]
    for k in range(N):
        t = k / (N - 1); build = np.clip((t - .10) / .30, 0, 1); gone = np.clip((t - .74) / .26, 0, 1); flash = np.exp(-((t - .60) / .07)**2); c = 4.
        sw = 1.5 * (1 - ease(t * 1.3)) + 2.2 * t; ca, sa = np.cos(sw * (1.6 - GR * .3)), np.sin(sw * (1.6 - GR * .3)); far = 4.15 - 3.3 * ease(t * 1.25); u, v = GU * ca - GV * sa, GU * sa + GV * ca
        env = np.clip((4.15 - GR) / .25, 0, 1) * np.clip(1 - abs(GR - far) / 1.0, 0, 1) * (1 - np.clip((t - .55) / .2, 0, 1)); q = web(f, g, u, v, .13) * env * .72                      # xoay hut vao tam
        ink = Ink(); lit = (1 - gone) * (.72 + .28 * flash)
        if build > 0 and lit > .02:
            n = 96; shown = int(n * build); ang = lambda i: -np.pi / 2 - i * 2 * np.pi / n                # vach duoc lap day theo chieu nguoc kim
            for r, b, w in ((c, 1., 5), (3.78, .55, 3), (2.52, .6, 3)): ink.line([P3(r * np.cos(ang(i)), r * np.sin(ang(i))) for i in range(shown + 1)], b * lit, w)
            for i in range(0, shown + 1, 2):
                a = ang(i); big = i % 8 == 0; r0, r1 = (3.52, 3.78) if big else (3.66, 3.78); ink.line([P3(r0 * np.cos(a), r0 * np.sin(a)), P3(r1 * np.cos(a), r1 * np.sin(a))], (.95 if big else .5) * lit, 6 if big else 3)
                if big and i < n:
                    h = (12 - i // 8) % 12; rx, ry = np.cos(a), np.sin(a); tx, ty = -ry, rx
                    for (x0, y0), (x1, y1) in stroke(ROMAN[h]): pt = lambda x, y: P3(rx * (3.36 - .62 * y) + tx * x * .62, ry * (3.36 - .62 * y) + ty * x * .62); ink.line([pt(x0, y0), pt(x1, y1)], .9 * lit, 5)
            for i in range(24):                                                                 # banh rang giua mat
                a0, a1 = [(i + e) * 2 * np.pi / 24 - 5 * t for e in (0, .5)]; r = 1.02 if i % 2 else .86; ink.line([P3(r * np.cos(a0), r * np.sin(a0)), P3(r * np.cos(a0 + .262), r * np.sin(a0 + .262)), P3((1.88 - r) * np.cos(a0 + .262), (1.88 - r) * np.sin(a0 + .262))], .8 * lit * build, 3)
            for l, sp, w in ((2.95, 2., .085), (1.95, 1 / 6, .13)):                               # kim la lieu
                a = -np.pi / 2 - sp * 2 * np.pi * ease(np.clip((t - .12) / .6, 0, 1)); d = np.array((np.cos(a), np.sin(a))); e = np.array((-d[1], d[0]))
                for j in range(1, 6):
                    if sp > 1 and t < .7: b = a + .13 * j; ink.line([P3(np.cos(b) * l * .55, np.sin(b) * l * .55), P3(np.cos(b) * l * .98, np.sin(b) * l * .98)], .5 * lit * (1 - j / 6), 4)
                ink.poly([P3(*(-.35 * d)), P3(*(l * .55 * d + w * e)), P3(*(l * d)), P3(*(l * .55 * d - w * e))], lit)
            ink.dot(P3(0, 0), 10, lit)
        for th, r, dr, z, sz, ro, d, ns in shards:                                               # manh vo bay nguoc ve cho cu
            x = ease(np.clip((t - d) / .42, 0, 1)); y = 1 - x
            if x >= 1: continue
            rr = r + dr * y * .55; a = th + 1.5 * y; b = min(1, t * 7) * (.55 + .45 * abs(np.sin(ro + 9 * t))); pts = [P3(rr * np.cos(a) + sz * np.cos(ro + 5 * y + i * 2 * np.pi / ns) * (1 + .5 * (i % 2)), rr * np.sin(a) + sz * np.sin(ro + 5 * y + i * 2 * np.pi / ns), z * y**1.3) for i in range(ns)]
            if max(p[0] for p in pts) < (W - 4) * K and min(p[0] for p in pts) > 4 * K and min(p[1] for p in pts) > 4 * K: ink.poly(pts, b * .62); ink.line(pts[:3], b, 3)
        for th, r, z, d in motes:
            x = np.clip((t - .62 - d * .4) / .30, 0, 1)
            if 0 < x < 1: ink.line([P3(r * np.cos(th), r * np.sin(th), z * x), P3(r * np.cos(th), r * np.sin(th), z * x + 5)], 1 - x * .7, 4)
        q = np.maximum(q, ink.out()); ring = np.clip(1 - abs(GR - 4.0 * ease(np.clip((t - .56) / .2, 0, 1))) / .10, 0, 1) * (.55 < t < .80); o.append(index(np.maximum(q, ring * .8 * (1 - gone)), base))
    return o

BOOST = ['1....2....3...', '11...22...33..', '.11...22...33.', '..11...22...33', '...11...22...3', '..11...22...33', '.11...22...33.', '11...22...33..', '1....2....3...']         # ba mui ten chay toi, sang dan ve phia truoc

def icon(base, rows):
    """1 khung, nam goc tren ben trai don vi de khong che linh"""
    W, H = 48, 96; f = stamp(rows, W, H, 6, 18, {'1': base + 13, '2': base + 21, '3': base + 30}); e = np.pad(f, 1) > 0; rim = (e[:-2, 1:-1] | e[2:, 1:-1] | e[1:-1, :-2] | e[1:-1, 2:]) & (f == 0); f[rim] = base + 3; return f

def palette():
    P = np.zeros((256, 3)); P[0] = (0, 0, 252); ramp = lambda st: np.stack([np.interp(np.linspace(0, 1, 31), (0, .35, .7, 1), [s[i] for s in st]) for i in range(3)], 1)
    P[1:32] = ramp(((44, 84, 92), (88, 146, 150), (158, 216, 202), (240, 255, 250))); P[33:64] = ramp(((58, 86, 128), (118, 158, 204), (234, 214, 172), (255, 252, 238))); return P

if __name__ == '__main__':
    o = sys.argv[1]; shp(o + '/eucwfx.shp', pulse()); shp(o + '/eucrwd.shp', restore()); shp(o + '/eucovd.shp', surge())
    shp(o + '/eucovi.shp', [icon(33, BOOST)])
    open(o + '/euchfx.pal', 'wb').write((palette() / 4).clip(0, 63).astype(np.uint8).tobytes())
