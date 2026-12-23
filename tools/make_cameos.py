"""Ca bo cameo cua mod, cung mot may dung, mot khung, mot kieu chu.
Xe: nan lai tu script goc o do phan giai cao, chieu tia, bong do, net co; moi xe mot canh dung vai tro.
Chay: python3 tools/make_cameos.py <data.json co nn, pal> <thu_muc_ra> [ten,ten,...] [thu_muc_anh_lon]      (bo trong ten: ca bo)
"""
import json, os, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from make_hero_cameo import G as FONT, blur, noise, voxels

S = 8; W, H = 60 * S, 48 * S; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); T1, T2, T3 = 'assets/usa_t1/', 'assets/usa_t2/', 'assets/usa_t3/'
G = dict(FONT, H='1001,1001,1111,1001,1001', Z='1111,0001,0110,1000,1111', W='10001,10001,10101,10101,01010'); V3 = lambda *a: np.array(a, np.float32)
soft = lambda m, r: np.array(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
mix = lambda a, c, m: a * (1 - m[..., None]) + V3(*c) * m[..., None]

# ---------- khoi ----------
class Vol:
    """khoi dac: do dac lam muot, mau, do dac loang (de tinh khuat sang)"""
    def __init__(s, C, org, vox, yaw=0., rnd=1, inset=.25):
        C = np.pad(C, 8); m = (C > 0).astype(np.float32); d = blur(m, rnd); d = blur(d, rnd) if rnd > 1 else d; s.D, s.C, s.vox, s.yaw, s.inset = d, C, vox, yaw, inset
        r = max(3, int(1.3 * vox)); s.F = blur(blur(m, r), r); s.o = np.array(org, np.float32) - 8 / vox; s.n = np.array(C.shape); c, k = np.cos(yaw), np.sin(yaw); s.R = np.array([[c, k, 0], [-k, c, 0], [0, 0, 1]], np.float32)
        i = np.argwhere(m[::4, ::4, ::4] > 0) * 4; s.pts = (i / vox + s.o) @ s.R
    def at(s, A, q):
        i = ((q - s.o) * s.vox).astype(np.int32); np.clip(i, 0, s.n - 1, out=i); return A[i[:, 0], i[:, 1], i[:, 2]]
    def march(s, P, d, far=1e9):
        """khoang cach toi mat khoi, inf neu truot"""
        P = P @ s.R.T; d = d @ s.R.T; d = np.where(abs(d) < 1e-6, 1e-6, d); lo, hi = s.o + 4 / s.vox, s.o + (s.n - 4) / s.vox; a, b = (lo - P) / d, (hi - P) / d; t0 = np.maximum(np.minimum(a, b).max(1), 0); t1 = np.maximum(a, b).min(1); out = np.full(len(P), np.inf, np.float32)
        k = np.nonzero(t0 < t1)[0]; t = t0[k]; h = .8 / s.vox
        while len(k):
            hit = s.at(s.D, P[k] + d[k] * t[:, None]) > .5; out[k[hit]] = t[hit] - h * .5; g = ~hit; k, t = k[g], t[g] + h; g = t < t1[k]; k, t = k[g], t[g]
        return out
    def look(s, p):
        q = p @ s.R.T; e = 1.6 / s.vox; g = np.stack([s.at(s.D, q - e * u) - s.at(s.D, q + e * u) + .6 * (s.at(s.F, q - 2 * e * u) - s.at(s.F, q + 2 * e * u)) for u in np.eye(3, dtype=np.float32)], 1); n = g / (np.linalg.norm(g, axis=1)[:, None] + 1e-6); c = s.at(s.C, q)
        for w in (.5, 1, 1.8, 3): z = c == 0; c = np.where(z, s.at(s.C, q - n * s.inset * w), c)
        return n @ s.R, c
    def occ(s, p): return s.at(s.F, p @ s.R.T) * np.all((p @ s.R.T > s.o) & (p @ s.R.T < s.o + s.n / s.vox), 1)

def dense(res, vox, yaw=0., rnd=1):
    C, fy, z0 = res; f, y = fy; return Vol(C[::-1], (f.min(), y.min(), z0), vox, yaw, rnd, .15)
def coarse(parts, vox=5, rnd=2):
    C, lo, vox = voxels(parts, vox); return [Vol(C, lo - 6 / vox, vox, 0., rnd, .3)]

def m_line(mod, vox, turret, yaw):
    import make_linebacker as L; L.VOX = vox; M = __import__(mod); return [dense(M.body(), vox), dense(turret(M), vox, yaw)]
def m_bulldog(): return m_line('make_bulldog', 6, lambda M: M.turret(), .06)
def m_bradley():
    def t(M): M.VOX = 6; q = M.turrets()[0][1]; return q.C, (q.t if 0 else q.f, q.y), M.Z0
    return m_line('make_bradley', 6, t, .12)
def m_linebacker(): return m_line('make_linebacker', 6, lambda M: M.turret(0), .15)
def m_allied(fn):
    import make_linebacker as L; L.VOX = 6; import make_allied_tanks as M; return [dense(q, 6) for q in fn(M)]
def m_mirage(): return m_allied(lambda M: [M.mirage()])
def m_prism(): return m_allied(lambda M: [M.prism_body(), M.prism_turret(0)])
def m_arbalest(): return m_allied(lambda M: [__import__('make_arbalest').arbalest()])
def m_chrono(): return m_allied(lambda M: [__import__('make_chrono_tank').hull(), __import__('make_chrono_tank').turret()])
def m_medved(): return m_allied(lambda M: [__import__('make_medved').hull(), __import__('make_medved').turret()])
def m_gunship(): return m_allied(lambda M: [__import__('make_prism_gunship').hull(), __import__('make_prism_gunship').turret()])
def m_krechet():
    import make_linebacker as L; L.VOX = 5; import make_krechet as M; C, (f, y), z = M.rotor(); return [dense(M.body(), 5), dense((C, (f + M.MF, y), z + M.MZ), 5)]
def m_flaktrack():
    def f(M): import make_flaktrack as F; C, (x, y), z = F.turret(); return [F.hull(), (C, (x + F.OFF, y), z)]
    return m_allied(f)
def m_groza(): return m_allied(lambda M: [__import__('make_groza').hull(), __import__('make_groza').turret()])
def m_apoc(): return m_allied(lambda M: [(C[:, ::-1], q, z) for C, q, z in (__import__('make_apocalypse').hull(), __import__('make_apocalypse').turret())])      # doi ben y: trong game +y la ben trai xe, khong thi bua liem nguoc
def m_v3(): return m_allied(lambda M: [(C[:, ::-1], q, z) for C, q, z in (__import__('make_v3').launcher(TH=.50, top=58),)])
def m_demo(n): return lambda: m_allied(lambda M: [(C[:, ::-1], q, z) for C, q, z in (getattr(__import__('make_demo_trucks'), n)(),)])
def m_morzh(): return m_allied(lambda M: [__import__('make_morzh').body()])
def m_rhino(): return m_allied(lambda M: [__import__('make_rhino').hull(), __import__('make_rhino').turret()])
def m_humvee():
    import make_humvee as M; M.VOX = 6; r = []
    for (C, o), w in ((M.body(), 0.), (M.turret(), .2)): r.append(Vol(C[::-1], o, 6, w, 1, .15))
    return r
def m_robot(): import make_robot_tank as M; M.VOX = 6; return [dense(M.body(), 6), dense(M.turret(0), 6, .1)]
def m_skyhammer(): import make_skyhammer as M; M.VOX = 6; return [dense(M.truck(1), 6)]
def m_raptor(): return coarse([(T2 + 'usf22.vxl', 0.)])
def m_abrams(): return coarse([(T3 + 'usm1.vxl', 0.), (T3 + 'usm1tur.vxl', .06)], 5, 2)
def m_apache(): return coarse([(T2 + 'usapch.vxl', 0.)], 5, 1)
def m_thunderbird(): return coarse([(T3 + 'usthbd.vxl', 0.)], 4, 1)
def m_stingray(): return coarse([('assets/yuri/yustry.vxl', 0.), ('assets/yuri/yustrytur.vxl', .06)], 5, 2)

# ---------- phong canh ----------
def ridge(hz, amp, seed, base, sharp=5): return hz - base - amp * noise((1, W), seed, sharp, 1)[0]
def scene(hz, top, bot, ground, seed, cloud=(.45, (246, 248, 250), .8), far=None, near=None, glow=None):
    """troi, may, hai lop bong xa va mat dat; moi canh chi vai mang mau lon de doc duoc o 60x48"""
    hz *= S; t = np.clip(yy / max(hz, 1), 0, 1)[..., None]; a = V3(*top) * (1 - t) + V3(*bot) * t
    if glow: x, y, r, c = glow; a = a + V3(*c) * np.exp(-np.hypot(xx - x * S, (yy - y * S) * 1.2) / (r * S))[..., None]
    k, col, am = cloud; n = noise((H, W), seed, 2, 6); a = mix(a, col, np.clip((n - k) * 3.4, 0, 1) * am * (.5 + .5 * t[..., 0]))
    for q in (far, near):
        if q is None: continue
        kind, c, hgt, sd = q
        if kind == 'hill': top_ = ridge(hz, hgt * S, sd, 1 * S)
        elif kind == 'city': r = np.random.default_rng(sd); e = np.sort(r.integers(0, W, 15)); h = r.uniform(.2, 1, 16)**1.3; top_ = hz - hgt * S * h[np.searchsorted(e, np.arange(W))]
        else: x = np.arange(W); r = np.random.default_rng(sd); top_ = np.full(W, 1e9); [np.minimum(top_, hz - h_ * S * np.clip(1 - abs(x - x0) / (h_ * S * .30), 0, 1) - S, out=top_) for x0, h_ in zip(r.uniform(-10, W + 10, 26), r.uniform(.5, 1, 26) * hgt)]
        m = soft((yy > top_) & (yy <= hz + 1), 1.2); a = mix(a, c, m); lit = soft((yy > top_) & (yy < top_ + 7), 2) * m; a += lit[..., None] * 26
    if ground is not None:
        u = np.clip((yy - hz) / (H - hz + 1), 0, 1)[..., None]; e = V3(*ground) * (1.08 - .5 * u) * (.80 + .4 * noise((H, W), seed + 9, 3, 16)[..., None]); g = soft(yy > hz, 1.5)[..., None]; a = a * (1 - g) + e * g
    return a.astype(np.float32)

def streak(seed, ny, nx, slope=0.):
    """on keo dai theo chieu ngang nhu anh chup xe dang chay; slope: do nghieng"""
    r = np.random.default_rng(seed); o = np.zeros((H, W), np.float32)
    for k, am in ((1, .6), (2, .4)):
        q = Image.fromarray(r.uniform(0, 1, (ny * k, nx * k)).astype(np.float32)).resize((W * 2, H * 2), Image.BICUBIC); q = np.array(q); i = (yy + slope * (xx - W / 2) + H / 2).clip(0, 2 * H - 1).astype(int); o += am * q[i, xx.astype(int)]
    return np.clip(o, 0, 1)
def tundra(seed=0, hz=22, run=1.):
    """nen chung cua moi cameo Xo Viet: dong tuyet cong nghiep do tac gia mod ve (tools/cameo_bg/soviet_tundra.png). Cac tham so cu giu lai cho loi goi san co"""
    return np.array(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cameo_bg', 'soviet_tundra.png')).convert('RGB').resize((W, H), Image.LANCZOS), np.float32)

# ---------- hieu ung ----------
def add(img, m, c): img += m[..., None] * V3(*c)
def halo(img, p, r, c, k=1.): add(img, np.exp(-(np.hypot(xx - p[0], yy - p[1]) / (r * S))**2) * k, c)
def line(p, q, w0, w1=None):
    """mat na mot doan thang, be rong doi tu w0 den w1 (pixel cameo)"""
    w1 = w0 if w1 is None else w1; v = np.array(q, float) - p; L = np.hypot(*v) + 1e-6; t = ((xx - p[0]) * v[0] + (yy - p[1]) * v[1]) / L / L; d = abs((xx - p[0]) * v[1] - (yy - p[1]) * v[0]) / L; return np.clip(1.5 - d / (S * (w0 + (w1 - w0) * np.clip(t, 0, 1))) * 1.5 + .25, 0, 1) * ((t > 0) & (t < 1)), t
def muzzle(img, p, d, L, seed=3, glow=.9):
    """lua dau nong: loi trang, luoi vang cam loe ra roi khep"""
    d = np.array(d, float) / np.hypot(*d); u = ((xx - p[0]) * d[0] + (yy - p[1]) * d[1]) / S; v = (-(xx - p[0]) * d[1] + (yy - p[1]) * d[0]) / S; n = noise((H, W), seed, 14, 11) - .5; halo(img, (p[0] + d[0] * L * 3, p[1] + d[1] * L * 3), L * 1.1, (150, 84, 24), glow)
    t = u / L; w = L * .30 * np.sin(np.clip(t, 0, 1)**.55 * np.pi) + .2; r = abs(v) / w + n * 1.3 * t; k = soft((r < 1) & (t > 0) & (t < 1), 3); img[:] = mix(img, (255, 150, 40), k); k = soft((r < .66) & (t > 0) & (t < .84), 3); img[:] = mix(img, (255, 222, 110), k); k = soft((r < .36) & (t > -.02) & (t < .62), 3); img[:] = mix(img, (255, 254, 236), k)
    for s in (-1, 1): m, _ = line(p, (p[0] + (d[0] * .25 - s * d[1]) * L * 3.4, p[1] + (d[1] * .25 + s * d[0]) * L * 3.4), .9, .1); img[:] = mix(img, (255, 214, 120), soft(m, 2))
def smoke(img, p, q, r0, r1, c, seed, dens=1., n=16):
    """vet khoi: chuoi cum tron to dan, sang phia tren"""
    g = np.random.default_rng(seed); p, q = np.array(p, float), np.array(q, float); m = np.zeros((H, W), np.float32); l = np.zeros((H, W), np.float32)
    for t in np.linspace(0, 1, n):
        r = (r0 + (r1 - r0) * t) * S; o = p + (q - p) * t + g.normal(0, .22, 2) * r; k = np.clip(1.25 - np.hypot(xx - o[0], yy - o[1]) / r, 0, 1); k = np.clip(k * 2.4, 0, 1); s = .80 + .32 * np.clip(-(yy - o[1]) / r, -1, 1) + .10 * np.clip(-(xx - o[0]) / r, -1, 1); l = np.where(k > .4, s, l); m = np.maximum(m, k * (1 - .35 * t))
    img[:] = img * (1 - (m * dens)[..., None]) + V3(*c) * np.where(l == 0, .8, l)[..., None] * (m * dens)[..., None]
def rocket(img, p, q, w=1.1, flame=5, band=(52, 100, 206), body=(212, 216, 224)):
    p, q = np.array(p, float), np.array(q, float); d = (q - p) / np.hypot(*(q - p)); e = p - d * flame * S; halo(img, p, 4, (170, 100, 30), .9); m, _ = line(p, e, w * 1.1, .1); img[:] = mix(img, (255, 190, 80), soft(m, 2)); m, _ = line(p, p - d * flame * S * .5, w * .7, .1); img[:] = mix(img, (255, 252, 230), soft(m, 1.5))
    m, t = line(p, q, w, w); img[:] = mix(img, body, m); u = (-(xx - p[0]) * d[1] + (yy - p[1]) * d[0]); img[:] = mix(img, tuple(v * .45 for v in body), m * (u > 1.5)); img[:] = mix(img, band, m * (t > .72)); m, _ = line(q, q + d * 2.2 * S, w, .1); img[:] = mix(img, (236, 238, 244), m)
def tracer(img, p, q, c=(255, 206, 96), w=.38):
    m, t = line(p, q, w, w * .6); add(img, soft(m, 7) * 1.5, tuple(v * .5 for v in c)); img[:] = mix(img, c, soft(m, 1.2)); m, _ = line(p, q, w * .45, w * .2); img[:] = mix(img, (255, 252, 234), soft(m, 1))
def beam(img, p, q, c, w0, w1):
    m, t = line(p, q, w0, w1); add(img, soft(m, 16) * 1.5, tuple(v * .55 for v in c)); add(img, soft(m, 5), tuple(v * .5 for v in c)); img[:] = mix(img, c, soft(m, 2) * .9); m, _ = line(p, q, w0 * .5, w1 * .5); img[:] = mix(img, (255, 255, 255), soft(m, 1.5))
def pine(img, x, y, h, c, a, dark=.6):
    """cay thong; a: do dam"""
    t = (yy - (y - h) * S) / (h * S); k = 4.; sw = ((t * k) % 1) * .45 + .55; w = h * S * .30 * np.clip(t, 0, 1) * sw; m = soft((abs(xx - x * S) < w) & (t > 0) & (t < .92) | (abs(xx - x * S) < h * S * .03) & (t > .9) & (t < 1), 1.2) * a; sh = 1 - (1 - dark) * ((xx - x * S) / (h * S * .3) * .5 + .5).clip(0, 1); img[:] = img * (1 - m[..., None]) + V3(*c) * sh[..., None] * m[..., None]
def dust(img, p, r, c, seed, k=.8): m = np.exp(-(((xx - p[0]) / (r * S))**2 + ((yy - p[1]) / (r * .42 * S))**2)) * (.45 + .9 * noise((H, W), seed, 8, 8)); img[:] = mix(img, c, np.clip(m * k, 0, 1))

# ---------- chup ----------
def paint(a, r=4):
    """net co: loc Kuwahara, giu bien, gop dom vun thanh mang mau"""
    def box(q, dy, dx): c = np.pad(q, ((r + 1, r), (r + 1, r)) + ((0, 0),) * (q.ndim - 2), mode='edge').cumsum(0, dtype=np.float64).cumsum(1); b = (c[r + 1:, r + 1:] - c[:-r - 1, r + 1:] - c[r + 1:, :-r - 1] + c[:-r - 1, :-r - 1]) / (r + 1)**2; return b[dy * r:dy * r + H, dx * r:dx * r + W]
    l = a @ V3(.3, .59, .11); B, Vv = [], []
    for dy in (0, 1):
        for dx in (0, 1): m = box(l, dy, dx); B.append(box(a, dy, dx)); Vv.append(box(l * l, dy, dx) - m * m)
    w = 1 / (np.stack(Vv).clip(0) + 4)**2; w /= w.sum(0); return sum(b * w_[..., None] for b, w_ in zip(B, w)).astype(np.float32)

def render(pal, vols, bg, yaw, el, span, cx, cy, dist=130, sunx=.8, key=(1.32, 1.22, 1.04), sky=(.50, .60, .78), bounce=(.34, .28, .22), rim=(120, 150, 190), lamps=(9, 33), tone=.80, steel=.80, under=None, over=None, shade=.62, team=(44, 92, 214), alt=0., paintc=(.95, .985, 1.10), glass=None, brush=4, matte=False):
    """matte: tra ve them mat na cua xe, de ghep bong mo"""
    yaw, el = np.radians(yaw), np.radians(el); fw = -V3(np.cos(el) * np.cos(yaw), np.cos(el) * np.sin(yaw), np.sin(el)); rt = np.cross(fw, V3(0, 0, 1)); rt /= np.linalg.norm(rt); up = np.cross(rt, fw)
    pts = np.concatenate([v.pts for v in vols]); aim = (pts.max(0) + pts.min(0)) / 2; q = pts - aim; d = dist + q @ fw; X, Y = q @ rt / d, q @ up / d; F = span / np.ptp(X); ox, oy = cx - F * (X.max() + X.min()) / 2, cy + F * (Y.max() + Y.min()) / 2; eye = aim - fw * dist
    def pj(p): r = V3(*p) - eye; z = r @ fw; return (ox + F * (r @ rt) / z) * S, (oy - F * (r @ up) / z) * S
    D = (fw + ((xx.ravel() / S - ox) / F)[:, None] * rt - ((yy.ravel() / S - oy) / F)[:, None] * up).astype(np.float32); D /= np.linalg.norm(D, axis=1)[:, None]; P = np.broadcast_to(eye.astype(np.float32), D.shape)
    t = np.stack([v.march(P, D) for v in vols]); w = t.argmin(0); t = t.min(0); hit = np.isfinite(t); sun = -fw * .42 + up * .92 - rt * sunx; sun /= np.linalg.norm(sun); sun = sun.astype(np.float32); img = bg.copy()
    # bong tren dat
    gd = np.nonzero(~hit & (D[:, 2] < -1e-3))[0]; tg = (-alt - eye[2]) / D[gd, 2]; gp = P[gd] + D[gd] * tg[:, None]; near = tg < dist * 2.2; sh = np.zeros(H * W, np.float32); k = gd[near]; g3 = gp[near]; q = np.zeros(len(k), bool); oc = np.zeros(len(k), np.float32)
    for v in vols: q |= np.isfinite(v.march(g3 + V3(0, 0, .1), np.broadcast_to(sun, g3.shape))); oc = np.maximum(oc, v.occ(g3 + V3(0, 0, 1.)))
    sh[k] = q * shade + (1 - q) * np.clip(oc * 1.5, 0, shade); sh = soft(sh.reshape(H, W), 4)[..., None]; img = img * (1 - sh) + img * V3(.20, .22, .34) * sh
    if under: under(img, pj)
    # xe
    i = np.nonzero(hit)[0]; p = P[i] + D[i] * t[i, None]; n = np.zeros_like(p); c = np.zeros(len(i), np.uint8)
    for a, v in enumerate(vols): m = w[i] == a; n[m], c[m] = v.look(p[m])
    back = (n * D[i]).sum(1) > 0; n[back] *= -1; lit = np.ones(len(i), np.float32); ao = np.zeros(len(i), np.float32)
    for v in vols: lit *= ~np.isfinite(v.march(p + n * .5 + sun * .3, np.broadcast_to(sun, p.shape))); ao = np.maximum(ao, v.occ(p + n * 1.7))
    ao = np.clip(1.16 - 1.25 * ao, .25, 1); base = pal[c].astype(np.float32); gray = base @ V3(.3, .59, .11); T = (c >= 16) & (c < 32); pt = (c >= 80) & (c < 96); st = (c >= 40) & (c < 63) | (c == 0); gl = (c >= 192) & (c < 200); em = np.isin(c, lamps) & (c != 33); wl = (c == 33) & (33 in lamps); am = (c >= 176) & (c < 188)
    base[pt] = (gray[pt, None] * tone + 14) * V3(*paintc); base[st] = (gray[st, None] * steel + 12) * V3(1, .98, .96); base[T] = V3(*team) * (gray[T, None] / 95).clip(.8, 1.12)
    if glass: base[gl] = glass
    dif = np.clip(n @ sun, 0, 1) * lit; s = .5 + .5 * n[:, 2]; hv = sun - fw; hv /= np.linalg.norm(hv); sp = np.clip(n @ hv, 0, 1); col = base * (dif[:, None] * V3(*key) + (s * ao)[:, None] * V3(*sky) + ((1 - s) * ao)[:, None] * V3(*bounce)); col += (sp**22 * lit * np.where(gl, 1.5, np.where(st, .35, .5)) * 120)[:, None] * V3(*key) / 1.2
    r = np.clip(1 + (n * D[i]).sum(1), 0, 1)**2.6 * ao * np.clip(n[:, 2] * .8 + .35, 0, 1); col += r[:, None] * V3(*rim); col[em] = np.where(am[em, None], V3(255, 190, 80), np.where((c[em] == 9)[:, None], V3(96, 226, 255), pal[c[em]] * 1.1 + V3(20, 30, 40))); col[wl] = V3(255, 248, 222)
    L = np.zeros((H * W, 3), np.float32); L[i] = col; L = L.reshape(H, W, 3); M = hit.reshape(H, W); z = np.where(M, t.reshape(H, W), dist * 3)
    # net vien trong: phia sau mot bac sau thi toi di, tach tung khoi
    e = np.zeros((H, W), np.float32)
    for dy, dx in ((3, 0), (-3, 0), (0, 3), (0, -3), (2, 2), (-2, 2), (2, -2), (-2, -2)): e = np.maximum(e, np.clip((z - np.roll(z, (dy, dx), (0, 1)) - 1.6) / 4, 0, 1))
    L *= (1 - .55 * soft(e * M, 1.5))[..., None]; a = soft(M, 1.0); ol = np.clip(soft(M, 5) * 1.6, 0, 1)[..., None]; img = img * (1 - ol * .42); img = img * (1 - a[..., None]) + L * a[..., None]
    g = np.zeros(H * W, np.float32); g[i[em | wl]] = 1; g = g.reshape(H, W); add(img, soft(g, 6) * .8, (50, 130, 190)); img = paint(img, brush)
    if over: over(img, pj)
    return (img, a) if matte else img

def finish(img, s, p, elite=False, arrow=False, band=(12, 15, 24), dark=.80):
    """khung chung: vien kinh mong, dai chu toi dan, chu 5 pixel; PCX 256 mau bang rieng (Ares yeu cau)"""
    a = np.array(Image.fromarray(img.clip(0, 255).astype(np.uint8)).resize((60, 48), Image.LANCZOS).filter(ImageFilter.UnsharpMask(.8, 70, 0)), np.float32); a = ((a - 116) * 1.10 + 116).clip(0, 255)
    for j in range(36, 48): k = np.clip((j - 35.5) / 5, 0, 1); a[j] = a[j] * (1 - dark * k) + V3(*band) * dark * k
    e = V3(222, 234, 248)
    for sl, k in ((np.s_[1:47, 59:60], .42), (np.s_[1:47, 58:59], .16), (np.s_[0:1, 1:59], .42), (np.s_[1:2, 1:59], .14), (np.s_[1:47, 0:1], .26)): a[sl] = a[sl] * (1 - k) + e * k
    y, x = np.mgrid[0:48, 0:60]; a += (np.exp(-np.hypot(x - 2.5, y - 1.5)**2 / 5) * 90)[..., None]
    if elite:
        for y0 in (3, 6, 9):
            for i in range(-4, 5): yk = y0 + (abs(i) + 1) // 2; a[yk + 2, 7 + i] = (30, 20, 0); a[yk, 7 + i] = (255, 230, 60); a[yk + 1, 7 + i] = (255, 200, 0)
    if arrow:
        a[4:16, 45:57] = (214, 224, 234); a[5:15, 46:56] = (14, 22, 34)
        for j, w in enumerate((0, 1, 2, 3)): a[6 + j, 50 - w:52 + w] = 255
        a[10:14, 50:52] = 255
    w = sum(len(G[c].split(',')[0]) + 1 if c != ' ' else 3 for c in s) - 1; assert w <= 58, (s, w); px = (60 - w) // 2; P = []
    for c in s:
        if c == ' ': px += 3; continue
        g = G[c].split(','); P += [(41 + j, px + i, j) for j, l in enumerate(g) for i, b in enumerate(l) if b == '1']; px += len(g[0]) + 1
    for j, i, _ in P: a[j + 1, i] = a[j + 1, min(59, i + 1)] = a[j, min(59, i + 1)] = (6, 7, 12)
    for j, i, r in P: a[j, i] = (255, 252, 246, 232, 214)[r]
    for j, i in ((0, 0), (0, 1), (1, 0), (0, 59), (0, 58), (1, 59), (47, 0), (47, 59), (46, 0), (46, 59), (47, 1), (47, 58)): a[j, i] = 0
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).quantize(255, method=Image.MEDIANCUT, dither=0).save(p)

# ---------- tung don vi ----------
KEY = (1.24, 1.19, 1.12)                                                 # nang nhat cua troi may, cho moi xe Xo Viet
DAY = ((58, 116, 186), (190, 220, 238)); at = lambda p, d, k: (p[0] + d[0] * k * S, p[1] + d[1] * k * S)
def dirn(pj, a, b): p, q = np.array(pj(a)), np.array(pj(b)); d = q - p; return tuple(p), d / np.hypot(*d)

def u_bulldog(pal):
    def fx(im, pj): p, d = dirn(pj, (37.6, 0, 18.2), (50, 0, 18.2)); muzzle(im, p, d, 14)
    return render(pal, m_bulldog(), scene(19, *DAY, (142, 142, 88), 31, far=('hill', (118, 138, 150), 7, 5), near=('tree', (62, 84, 52), 7, 2)), -38, 15, 48, 25, 24, over=fx)
def u_bradley(pal):
    def fx(im, pj): p, d = dirn(pj, (10, -7, 27), (60, -7, 33)); q = at(p, d, 17); smoke(im, at(p, d, -1), q, 1.6, 1.1, (236, 232, 224), 4, .9, 9); rocket(im, q, at(q, d, 6), 1.1, 5)
    return render(pal, m_bradley(), scene(18, (70, 112, 160), (222, 214, 190), (168, 146, 104), 22, far=('hill', (150, 146, 138), 6, 8), near=('city', (128, 116, 100), 9, 6)), -42, 14, 50, 26, 25, over=fx, glass=(30, 46, 84))
def u_humvee(pal):
    def un(im, pj): dust(im, (46 * S, 30 * S), 17, (222, 196, 150), 3, 1.1)
    return render(pal, m_humvee(), scene(18, (62, 122, 190), (226, 220, 196), (204, 170, 116), 47, far=('hill', (190, 160, 122), 11, 13)), 38, 14, 50, 28, 23, sunx=-.8, under=un, glass=(30, 46, 84))
def u_mirage(pal):
    def un(im, pj):
        for x, y, h, a in ((7, 34, 27, .95), (50, 33, 30, .95), (57, 36, 24, .95)): pine(im, x, y, h, (54, 92, 58), a)
    def fx(im, pj):
        for x, y, h, a in ((10, 39, 33, .42),): pine(im, x, y, h, (120, 255, 214), a, .8); halo(im, (x * S, (y - h * .45) * S), 9, (20, 90, 80), .8)
        p, d = dirn(pj, (46, 0, 23.1), (62, 0, 23.1)); muzzle(im, p, d, 11, 6)
    return render(pal, m_mirage(), scene(19, (96, 146, 170), (206, 226, 206), (96, 118, 70), 5, cloud=(.4, (236, 244, 238), .7), far=('hill', (120, 152, 146), 9, 3), near=('tree', (58, 96, 70), 13, 9)), -40, 16, 50, 26, 24, under=un, over=fx, tone=1.02, steel=1.0, key=(1.45, 1.36, 1.14))
def u_prism(pal):
    def fx(im, pj):
        p, d = dirn(pj, (9.6, 0, 34.2), (60, 0, 35.4)); q = at(p, d, 40); beam(im, p, q, (150, 200, 255), 1.0, 1.7)
        for k, c in ((-.22, (255, 120, 120)), (-.11, (255, 226, 120)), (.11, (120, 255, 190)), (.22, (130, 150, 255))): r = at(p, d, 6); e = (d[0] - k * d[1], d[1] + k * d[0]); m, t = line(r, at(r, e, 40), .25, .7); add(im, soft(m * np.clip(t * 3, 0, 1), 2) * .75, c)
        halo(im, p, 5.5, (150, 175, 235), 1.)
    return render(pal, m_prism(), scene(20, (24, 28, 74), (170, 118, 146), (92, 82, 104), 12, cloud=(.42, (214, 150, 160), .6), far=('hill', (84, 76, 118), 8, 4)), -36, 13, 51, 25, 24, key=(1.05, 1.06, 1.24), sky=(.52, .56, .86), over=fx, tone=.86)
def u_abrams(pal):
    def fx(im, pj): p, d = dirn(pj, (50, 0, 22.9), (66, 0, 22.9)); muzzle(im, at(p, d, -.6), d, 13, 8)
    def un(im, pj): dust(im, (44 * S, 29 * S), 17, (226, 190, 140), 6)
    return render(pal, m_abrams(), scene(18, (52, 110, 184), (232, 214, 180), (196, 150, 100), 15, far=('hill', (176, 138, 112), 9, 21)), 42, 13, 50, 34, 23.5, sunx=-.8, under=un, over=fx, tone=.90)
def u_arbalest(pal):
    def fx(im, pj): p, d = dirn(pj, (56, 0, 20.2), (72, 0, 20.2)); muzzle(im, p, d, 14, 8)
    def un(im, pj): dust(im, (40 * S, 33 * S), 15, (196, 182, 160), 6)
    return render(pal, m_arbalest(), scene(18, (70, 84, 128), (246, 196, 140), (104, 110, 84), 27, cloud=(.42, (255, 216, 170), .75), far=('hill', (120, 116, 138), 9, 6), near=('city', (84, 82, 104), 8, 12)), 38, 15, 53, 32, 23.5, sunx=-.8, under=un, over=fx, tone=.92)
def u_chrono(pal):
    def fx(im, pj):
        p, d = dirn(pj, (47, 0, 21.4), (80, 0, 21.4)); beam(im, p, at(p, d, 44), (96, 214, 255), .8, 1.3); halo(im, p, 7, (80, 190, 240), 1.); halo(im, p, 2.4, (230, 250, 255), 1.)
    def un(im, pj): dust(im, (42 * S, 31 * S), 16, (150, 190, 214), 6)
    return render(pal, m_chrono(), scene(19, (18, 34, 66), (92, 150, 178), (74, 84, 100), 21, cloud=(.45, (150, 214, 230), .7), far=('hill', (62, 86, 118), 8, 9), near=('city', (44, 58, 86), 9, 5)), 40, 15, 53, 31, 24, key=(1.06, 1.08, 1.2), sky=(.5, .62, .84), under=un, over=fx, tone=.90)
def m_warminer():
    def f(M): import make_miners as N; C, (x, y), z = N.turret(); return [N.war(), (C, (x + N.OFF, y), z)]
    return m_allied(f)
def u_warminer(pal):
    def fx(im, pj):
        for s in (-1, 1): p, d = dirn(pj, (19.4, 2.1 * s, 32.2), (34, 2.1 * s, 32.2)); muzzle(im, p, d, 6, 4 + s, .2)
    def un(im, pj): dust(im, (40 * S, 35 * S), 19, (196, 197, 200), 6)
    return render(pal, m_warminer(), tundra(37, 16), 34, 17, 47, 31, 22.5, sunx=-.8, team=(206, 26, 22), key=KEY, under=un, over=fx, tone=.84)
def u_chronominer(pal):
    import make_miners as M
    def fx(im, pj):
        for s in (-1, 1): p = pj((-7.6, 8.4 * s, 33.6)); halo(im, p, 5, (80, 190, 240), .7); halo(im, p, 1.7, (230, 250, 255), .8)
    def un(im, pj): dust(im, (40 * S, 34 * S), 18, (150, 190, 214), 6)
    return render(pal, m_allied(lambda _: [M.chrono()]), scene(19, (18, 34, 66), (92, 150, 178), (74, 84, 100), 23, cloud=(.45, (150, 214, 230), .7), far=('hill', (62, 86, 118), 8, 9), near=('city', (44, 58, 86), 9, 5)), 38, 17, 49, 31, 22.5, key=(1.06, 1.08, 1.2), sky=(.5, .62, .84), under=un, over=fx, tone=.90)
def u_rhino(pal):
    def fx(im, pj): p, d = dirn(pj, (52, 0, 21.2), (68, 0, 21.2)); muzzle(im, p, d, 14, 8, .35)
    def un(im, pj): dust(im, (40 * S, 33 * S), 17, (196, 197, 200), 6)
    return render(pal, m_rhino(), tundra(33, 18), 38, 15, 53, 32, 23.5, sunx=-.8, team=(206, 26, 22), key=KEY, under=un, over=fx, tone=0.81)
def u_apoc(pal):
    def fx(im, pj):
        for s, k in ((-1, 1.), (1, .82)): p, d = dirn(pj, (55, 10.8 * s, 28.6), (72, 10.8 * s, 28.6)); muzzle(im, p, d, 13 * k, 8, .35)
    def un(im, pj): dust(im, (40 * S, 35 * S), 19, (196, 197, 200), 6)
    return render(pal, m_apoc(), tundra(47, 18), 37, 21, 49, 33.5, 25, sunx=-.8, team=(206, 26, 22), key=KEY, under=un, over=fx, tone=0.81)
def u_groza(pal):
    def bolt(im, a, b, w, sd):                          # tia set gay khuc: quang xanh, loi trang
        g = np.random.default_rng(sd); a, b = np.array(a, float), np.array(b, float); d = b - a; m = np.array((-d[1], d[0])); n = 7; t = np.linspace(0, 1, n); o = g.uniform(-.17, .17, n) * np.sin(np.pi * t)**.5; P = a + d * t[:, None] + m * o[:, None]
        for col, k, e in (((70, 116, 255), 2.6, .75), ((176, 212, 255), 1.25, 1.), ((255, 255, 255), .6, 1.)):
            for i in range(n - 1): q, _ = line(P[i], P[i + 1], w * k * (1 - .45 * t[i]), w * k * (1 - .45 * t[i + 1])); im[:] = mix(im, col, q * e)
        return P
    def fx(im, pj):
        for s, sd in ((-1, 5), (1, 12)):
            p, d = dirn(pj, (19.8, 15.4 * s, 29.7), (45, 15.4 * s, 31)); halo(im, p, 5.5, (70, 110, 230), .6); halo(im, p, 2, (220, 236, 255), .8); P = bolt(im, p, (2 * S, (13 + 7 * s) * S), 1.35, sd); bolt(im, P[3], P[3] + np.array((-6, 4 * s)) * S, .7, sd + 1)
    def un(im, pj): dust(im, (40 * S, 33 * S), 17, (196, 197, 200), 6)
    return render(pal, m_groza(), tundra(71, 18), 38, 15, 52, 32, 23.8, sunx=-.8, team=(206, 26, 22), key=KEY, under=un, over=fx, tone=0.83)
def u_medved(pal):
    def fx(im, pj):
        for y in (-1.9, 1.9): p, d = dirn(pj, (27, y, 27.4), (52, y, 27.4)); tracer(im, at(p, d, 7), at(p, d, 15))
        p, d = dirn(pj, (27, 0, 27.4), (40, 0, 27.4)); muzzle(im, p, d, 8, 5, .35)
    def un(im, pj): dust(im, (38 * S, 33 * S), 16, (196, 197, 200), 6)
    return render(pal, m_medved(), tundra(48, 18), 38, 15, 52, 31, 23.5, sunx=-.8, team=(206, 26, 22), key=KEY, under=un, over=fx, tone=0.81)
def u_krechet(pal):
    def fx(im, pj):
        p, d = dirn(pj, (12, 17.2, 9), (60, 17.2, 13)); smoke(im, at(p, d, 1), at(p, d, 13), 1.4, .8, (238, 230, 226), 7, .85, 8); rocket(im, at(p, d, 13), at(p, d, 20), 1.15, 5, (206, 30, 24))
    return render(pal, m_krechet(), tundra(58, 34), 40, 14, 57, 30, 21.5, dist=170, sunx=-.8, team=(206, 26, 22), key=KEY, over=fx, shade=0, tone=0.83)
def u_gunship(pal):
    def fx(im, pj):                                      # tia khuc xa bo chuc xuong thanh pho, loi trang, vien xanh bang
        p, d = dirn(pj, (31.6, 0, 25), (80, 0, 14)); beam(im, p, at(p, d, 46), (120, 206, 255), 1.25, 1.35); halo(im, p, 5.5, (90, 180, 250), .9); halo(im, p, 2, (236, 250, 255), 1.)
    return render(pal, m_gunship(), scene(38, (36, 48, 96), (236, 168, 140), (58, 60, 78), 63, cloud=(.45, (244, 206, 196), .75), far=('city', (112, 92, 118), 8, 8), near=('city', (56, 56, 82), 6, 23)), 38, 20, 53, 31, 21, dist=190, sunx=-.8, key=(1.02, .95, .90), sky=(.42, .50, .72), over=fx, shade=0, tone=.80, glass=(40, 70, 130))
def u_flaktrack(pal):
    def fx(im, pj):
        p, d = dirn(pj, (10, 0, 34.4), (30, 0, 43)); muzzle(im, p, d, 9, 5, .35)
        for x, y, r in ((9, 9, 3.4), (17, 5.4, 2.6), (6, 17, 2.2)): halo(im, (x * S, y * S), r * 1.5, (150, 92, 40), .8); smoke(im, (x * S, y * S), (x * S + 6, y * S - 8), r * .8, r, (84, 78, 80), 7 + int(x), .85, 5)      # cum dan flak no tren troi
    def un(im, pj): dust(im, (38 * S, 33 * S), 16, (196, 197, 200), 6)
    return render(pal, m_flaktrack(), tundra(53, 18), 38, 15, 50, 31, 24, sunx=-.8, team=(206, 26, 22), key=KEY, under=un, over=fx, tone=0.82)
def u_v3(pal):
    def fx(im, pj):
        for x, y, x2, y2, k in ((47, 19, 55, 6, .8),):                                                          # mot qua da phong bay cao phia xa
            smoke(im, (x * S, y * S), (x2 * S, y2 * S), 1.7 * k, .8 * k, (240, 226, 214), int(x), .8, 9); d = np.array((x2 - x, y2 - y)) / np.hypot(x2 - x, y2 - y); rocket(im, (x2 * S, y2 * S), at((x2 * S, y2 * S), d, 4.6 * k), 1. * k, 4 * k, (150, 26, 22), (112, 116, 124))
    return render(pal, m_v3(), tundra(72, 17), 64, 13, 49, 27, 22, sunx=-.8, team=(206, 26, 22), key=KEY, over=fx, tone=0.86, steel=.95, dist=150)
def u_demo(pal):
    def un(im, pj): dust(im, (38 * S, 33 * S), 16, (196, 197, 200), 6)
    return render(pal, m_demo('truck')(), tundra(34, 19), 42, 17, 47, 30.5, 22.5, sunx=-.8, team=(206, 26, 22), key=KEY, under=un, tone=0.86, steel=1.05)
def u_warhead(pal):
    def fx(im, pj): x, y = pj((-9.6, 0, 25)); halo(im, (x, y), 9, (60, 110, 24), .55)
    return render(pal, m_demo('carrier')(), tundra(27, 19), 38, 30, 47, 30.5, 22, sunx=-.8, team=(206, 26, 22), key=KEY, over=fx, tone=0.84, steel=1.)
def jet(im, p, d, L, r0, r1, seed):
    """luong lua: cum lua noi nhau to dan, trang o goc, cam roi do o ngon"""
    g = np.random.default_rng(seed); d = np.array(d, float) / np.hypot(*d); n = np.array((-d[1], d[0])); m = np.zeros((H, W), np.float32); h = np.zeros((H, W), np.float32)
    for t in np.linspace(0, 1, 26):
        r = (r0 + (r1 - r0) * t**.8) * S * g.uniform(.8, 1.15); q = np.array(p) + d * L * S * t + n * g.normal(0, .28) * r; k = np.clip(1 - np.hypot(xx - q[0], yy - q[1]) / r, 0, 1); m = np.maximum(m, k); h = np.maximum(h, k * (1.35 - 1.0 * t))
    z = noise((H, W), seed + 5, 15, 11); a = np.clip(m * 3.2 - .3 + (z - .5) * 1.5, 0, 1) * (m > .02); v = np.clip(h * 1.15 + (z - .45) * .9, 0, 1)[..., None]; c = np.where(v < .5, np.array((176, 38, 10)) + (np.array((255, 146, 34)) - np.array((176, 38, 10))) * v * 2, np.array((255, 146, 34)) + (np.array((255, 250, 214)) - np.array((255, 146, 34))) * (v - .5) * 2)
    add(im, soft(a, 60) * .5, (190, 80, 16)); im[:] = mix(im, c, a)
def u_morzh(pal):
    def fx(im, pj):
        for y, s in ((-11.6, 3), (11.6, 8)): p, d = dirn(pj, (41.5, y, 16.2), (68, y, 10.6)); jet(im, p, d, 19, 1., 5.2, s)
    def un(im, pj):                                                          # nuoc ban trang quanh xich khi xe leo len bo
        x, y = xx / S, yy / S; w = noise((H, W), 12, 26, 9); m = np.clip((y - 27) / 3, 0, 1); im[:] = mix(im, (84, 98, 110), m * .8); im[:] = mix(im, (206, 214, 220), m * np.clip((w - .62) * 6, 0, 1) * .8); dust(im, (30 * S, 33.5 * S), 23, (196, 197, 200), 7, 1.1)
    return render(pal, m_morzh(), tundra(54, 27), 34, 17, 70, 34.5, 21, sunx=-.8, team=(206, 26, 22), key=KEY, under=un, over=fx, tone=0.83)
def u_blastrun(pal):
    def un(im, pj): dust(im, (22 * S, 32 * S), 14, (196, 197, 200), 9)
    return render(pal, m_demo('runner')(), tundra(41, 17), 40, 17, 46, 31, 22.5, sunx=-.8, team=(206, 26, 22), key=KEY, under=un, tone=0.86, steel=1.05)
def u_linebacker(pal):
    def fx(im, pj):
        for y in (-11.4, 11.4):
            p, d = dirn(pj, (28, y, 34), (60, y, 46.4))
            for k in (0, 9, 18): tracer(im, at(p, d, k), at(p, d, k + 6))
            halo(im, p, 3, (255, 170, 60), 1.); 
    return render(pal, m_linebacker(), scene(28, (38, 44, 96), (244, 158, 92), (112, 84, 74), 83, cloud=(.44, (255, 190, 140), .7), far=('city', (110, 78, 98), 10, 4), glow=(48, 26, 16, (110, 60, 10))), -34, 9, 45, 24, 24.5, key=(1.35, 1.12, .88), tone=.92)
def u_robot(pal):
    def un(im, pj): halo(im, pj((0, 0, 0)), 15, (30, 120, 170), .7)
    return render(pal, m_robot(), scene(19, (66, 88, 118), (206, 218, 228), (134, 142, 152), 58, cloud=(.4, (226, 232, 238), .8), far=('city', (150, 164, 180), 14, 9), near=('city', (106, 120, 138), 7, 15)), -38, 17, 47, 29, 23, under=un, tone=.88)
def u_skyhammer(pal):
    return render(pal, m_skyhammer(), scene(18, (84, 100, 152), (250, 206, 150), (170, 130, 100), 27, cloud=(.44, (255, 224, 190), .75), far=('hill', (150, 118, 124), 9, 5), glow=(8, 17, 12, (90, 60, 20))), -38, 17, 53, 30, 23.5, tone=.84, glass=(30, 46, 84))
def u_apache(pal):
    def fx(im, pj):
        p, d = dirn(pj, (10, -9, 5), (40, -9, -2)); d = d[0], d[1] + .25; smoke(im, p, at(p, d, 13), 1.3, .9, (250, 226, 200), 7, .85, 8); rocket(im, at(p, d, 13), at(p, d, 18.5), 1., 4)
    return render(pal, m_apache(), scene(33, (64, 58, 116), (255, 176, 104), (70, 58, 62), 66, cloud=(.42, (255, 200, 150), .75), far=('hill', (112, 74, 92), 8, 5), glow=(48, 29, 15, (120, 70, 10))), 38, 8, 55, 32, 20, dist=170, sunx=-.8, shade=0, tone=.98, key=(1.42, 1.2, .96), glass=(28, 40, 78), brush=6)
def u_raptor(pal):
    def un(im, pj):
        for y in (-3.4, 3.4): p, d = dirn(pj, (-26, y, 5), (-60, y, 5)); beam(im, p, at(p, d, 17), (255, 176, 90), 1.4, .2)
    return render(pal, m_raptor(), scene(90, (22, 74, 156), (150, 200, 236), None, 71, cloud=(.50, (250, 252, 255), .95)), -48, 27, 54, 31, 20.5, under=un, shade=0, lamps=(182, 33), tone=.80)
def u_thunderbird(pal):
    def fx(im, pj):                                      # hai qua bom vua roi khoi bung, chuc mui xuong thanh pho luc hoang hon
        for x, y, k in ((22, 29, 1.15), (32, 31.5, 1.)):
            p, q = np.array((x, y)) * S, np.array((x + 2.6 * k, y + 5.6 * k)) * S; d = (q - p) / np.hypot(*(q - p)); n = np.array((-d[1], d[0]))
            for sg in (-1, 1): m, _ = line(p - d * 1.2 * S + n * sg * 1.3 * k * S, p + d * 1.4 * S, .35 * k); im[:] = mix(im, (150, 154, 166), m)
            m, t = line(p, q, 1.15 * k, 1.15 * k); u = (xx - p[0]) * n[0] + (yy - p[1]) * n[1]; im[:] = mix(im, (62, 66, 78), m); im[:] = mix(im, (150, 156, 172), m * (u > .3 * S * k)); im[:] = mix(im, (255, 206, 64), m * (abs(t - .74) < .1)); m, _ = line(q, q + d * 1.9 * k * S, 1.1 * k, .15); im[:] = mix(im, (52, 54, 64), m)
    return render(pal, m_thunderbird(), scene(39, (58, 66, 128), (255, 176, 104), (58, 48, 58), 41, cloud=(.44, (255, 206, 160), .7), far=('city', (150, 92, 92), 9, 8), near=('city', (72, 50, 68), 6, 21), glow=(46, 34, 15, (110, 60, 10))), -34, 38, 57, 30.5, 16.5, dist=230, sunx=.8, shade=0, lamps=(185, 200), steel=.50, key=(1.42, 1.22, 1.0), rim=(196, 176, 170), glass=(96, 150, 220), brush=4)
def u_stingray(pal):
    def fx(im, pj):
        p, d = dirn(pj, (36, 0, 19.6), (60, 0, 19.6)); g = np.random.default_rng(11)
        for k, w in enumerate((.75, .4, .4)):
            q = p
            for t in np.linspace(3, 21, 6): o = g.uniform(1.2, 2.6) * (-1)**int(t) * (1 + k * .5) * S; e = at(p, d, t); e = (e[0] - d[1] * o, e[1] + d[0] * o); m, _ = line(q, e, w, w * .8); add(im, soft(m, 7) * 1.3, (150, 60, 210)); im[:] = mix(im, (246, 222, 255), soft(m, 1)); q = e
        halo(im, p, 5, (190, 110, 255), 1.)
    return render(pal, m_stingray(), scene(19, (44, 22, 66), (170, 96, 150), (92, 76, 88), 12, cloud=(.42, (200, 130, 190), .6), far=('hill', (84, 50, 92), 10, 4)), -38, 15, 50, 26, 24, team=(150, 54, 190), over=fx, key=(1.2, 1.06, 1.14), tone=.86)

# ---------- cong trinh: sprite cua chinh no tren canh ve ----------
def house(pal, shp, bg, w, x, y, glow, live=True, k=3, own=None, im=None, **kw):
    from make_orbital_cameos import sprite
    im = im or sprite(pal, shp, live, k, own, **kw); im = im.crop(im.getbbox()); im = im.resize((int(w * S), int(im.height * w * S / im.width)), Image.LANCZOS); L = Image.new('RGBA', (W, H)); L.paste(im, (int(x * S), int(y * S))); L = np.array(L, np.float32); a = L[..., 3] / 255
    img = bg.copy(); add(img, soft(a, 40) * .55, glow); img = img * (1 - .35 * soft(a, 10)[..., None]); c = L[..., :3] * 1.22 + 8; t = (yy / H)[..., None]; c = c * (1.10 - .22 * t); return img * (1 - a[..., None]) + c * a[..., None]
def b_armory(pal): return house(pal, 'assets/usa_t1/ggarmy.shp', scene(22, *DAY, (150, 142, 108), 6, far=('hill', (124, 142, 154), 8, 5)), 58, 1, -1, (60, 70, 80))
def b_laser(pal): return house(pal, 'assets/usa_t3/gglrtc.shp', scene(24, (16, 24, 64), (92, 112, 170), (70, 78, 104), 9, cloud=(.45, (120, 140, 200), .5), far=('hill', (50, 62, 108), 9, 3)), 58, 1, 0, (40, 110, 190))
def b_warshop(pal): return house(pal, 'assets/allied/ggcwsp.shp', scene(25, (8, 14, 46), (56, 96, 150), (48, 60, 86), 9, cloud=(.45, (100, 140, 196), .5), far=('hill', (32, 52, 94), 9, 3)), 58, 1, 0, (30, 130, 190), own='assets/allied/eucwsp.pal')
def b_shield(pal): return house(pal, 'assets/allied/ggshld.shp', scene(25, (10, 22, 58), (74, 120, 176), (54, 66, 88), 11, cloud=(.45, (130, 170, 214), .6), far=('hill', (40, 62, 104), 9, 3)), 58, 1, 0, (40, 120, 230), own='assets/allied/eushld.pal')
def b_purifier(pal):
    from make_orbital_cameos import sprite
    im = sprite(pal, 'assets/allied/ggpurfbb.shp', False, 0); im.alpha_composite(sprite(pal, 'assets/allied/ggpurf.shp', True, 3, 'assets/allied/gapurf.pal')); im = im.crop((18, 24, 262, 240))
    return house(pal, None, scene(23, (74, 62, 66), (226, 160, 92), (112, 96, 74), 13, cloud=(.45, (250, 206, 150), .7), far=('hill', (112, 84, 78), 8, 5)), 60, 0, -1, (150, 96, 30), im=im)
def p_force(pal):
    """vom khien to ong trum len boong-ke va nha: nha that cua mod nam duoi vom"""
    from make_orbital_cameos import sprite
    from make_shield_fx import dome
    img = house(pal, None, scene(24, (6, 14, 44), (40, 86, 150), (34, 48, 78), 19, cloud=(.45, (90, 140, 200), .5), far=('hill', (22, 44, 86), 9, 5)), 33, 13.5, 6, (20, 80, 170), im=sprite(pal, 'assets/allied/ggshld.shp', True, 9, 'assets/allied/eushld.pal'))
    m, cell, e, z, rim = dome((xx / S - 30) * 6.6, (yy / S - 28.6) * 6.6, 169.7, .86, 3); r = np.random.default_rng(5).random(cell.max() + 1)[cell]; ln = np.exp(-(e / .10)**2) * m; add(img, soft(ln, 6) * (.5 + .5 * rim), (30, 130, 235)); img[:] = mix(img, (96, 180, 255), m * (.05 + .16 * rim + .20 * (r > .86))); img[:] = mix(img, (214, 242, 255), ln * (.45 + .5 * rim))
    d = np.hypot(xx / S - 30, (yy / S - 28.6) * 2); f = np.exp(-((d - 25.7) / .9)**2) * (yy / S > 28); add(img, soft(f, 8), (40, 150, 240)); return mix(img, (226, 246, 255), f * .8)
def b_uplink(pal): return house(pal, 'assets/usa_t2/ggorbt.shp', scene(24, (10, 14, 46), (84, 84, 150), (70, 72, 100), 4, cloud=(.48, (130, 120, 190), .5), far=('hill', (46, 48, 92), 8, 8)), 56, 2, 0, (50, 100, 190))
RED = (206, 24, 18)
def b_sovlab(pal): return house(pal, 'assets/soviet/ngslab.shp', tundra(9, 26, .7), 60, 0, -1, (110, 70, 60), k=1, team=RED)
def b_commissar(pal):
    bg = tundra(14, 27, .7)
    return house(pal, 'assets/soviet/ngscom.shp', bg, 56, 2, -1, (110, 66, 40), k=1, team=RED)
def b_flak(pal):
    from vanilla_grade import load
    from make_orbital_cameos import sprite
    im = sprite(pal, 'assets/soviet/ngsflk.shp', False, 0, team=RED); g = sprite(pal, 'assets/soviet/ngsflt.shp', False, 27, team=RED); im.alpha_composite(g)      # be + thap phao chia len ben phai
    bg = tundra(5, 30, .7); r = np.random.default_rng(4)
    for x, y, q in ((9, 7, 3.4), (18, 14, 2.4), (6, 17, 1.8)):                                          # cum khoi dan phong khong tren troi
        for _ in range(9): a, b = r.normal(0, q * .6, 2); m = np.exp(-(((xx / S - x - a) / q)**2 + ((yy / S - y - b) / q)**2)**1.6); bg = mix(bg, (52, 44, 46), m * .32)
        add(bg, np.exp(-(((xx / S - x) / (q * .32))**2 + ((yy / S - y) / (q * .32))**2)), (200, 110, 40))
    return house(pal, None, bg, 40, 13, 0, (90, 70, 50), im=im)
def b_sentry(pal):
    from make_orbital_cameos import sprite
    im = sprite(pal, 'assets/soviet/ngssnt.shp', False, 0, team=RED); im.alpha_composite(sprite(pal, 'assets/soviet/ngssnl.shp', False, 22, team=RED))
    bg = tundra(10, 27, .7)
    im2 = house(pal, None, bg, 50, 0, 4, (90, 70, 50), im=im)
    for dy in (0, 2.0): p = (45.2 * S, (16.6 + dy * 1.3) * S); q = (59 * S, (20.4 + dy * 1.3) * S); tracer(im2, p, q, (255, 168, 50), .5)
    muzzle(im2, (45 * S, 17.8 * S), (1, .26), 8, 5, .35); return im2
def b_patriot(pal):
    from make_orbital_cameos import sprite
    im = sprite(pal, 'assets/allied/ggptrt.shp', False, 0); im.alpha_composite(sprite(pal, 'assets/allied/ggptrl.shp', False, 21))
    bg = scene(30, (40, 78, 140), (176, 200, 220), (104, 108, 92), 8, cloud=(.45, (226, 234, 242), .6), far=('hill', (96, 118, 140), 8, 6))
    t = (xx / S - 40) * .56 + (yy / S - 14) * .83; d = (xx / S - 40) * .83 - (yy / S - 14) * .56; u = np.clip((d - 0) / 26, 0, 1)             # vet khoi mot qua da phong
    bg = mix(bg, (244, 246, 250), np.exp(-(t / (.5 + 1.5 * (1 - u)))**2) * (d > 0) * (d < 17) * .85); add(bg, np.exp(-((t / 1.1)**2 + ((d - 17) / 1.6)**2)), (255, 190, 90))
    return house(pal, None, bg, 50, 4, 0, (60, 90, 120), im=im)
def b_airhq(pal):
    sky = scene(23, (64, 124, 196), (226, 224, 206), (146, 146, 128), 14, far=('hill', (136, 150, 158), 8, 6)); return house(pal, 'assets/allied/ggafhq.shp', render(pal, m_raptor(), sky, 40, 20, 23, 14, 11, sunx=-.8, shade=0, lamps=(182, 33)), 60, -4, -1, (60, 70, 80))
def canvas(a): return np.array(Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS), np.float32)
def drops(bg, js, cols):
    import make_drop_cameos as D
    a = np.array(Image.fromarray(bg.clip(0, 255).astype(np.uint8)).resize((D.W, D.H), Image.LANCZOS), float)
    for x, y, r, n, man_ in js:
        a, y1 = D.chute(a, x, y, r, [cols[k % 2] for k in range(n)], sag=.62 if man_ else .8)
        if man_: a = D.soldier(a, x, y1 + 1.2 * r / 9, r / 9)
    return canvas(a)
WB, TN = ((238, 241, 246), (46, 98, 196)), ((226, 218, 194), (132, 126, 100))
def b_drop(pal):
    sky = scene(24, (64, 124, 196), (226, 224, 206), (146, 146, 128), 24, far=('hill', (136, 150, 158), 8, 6)); return house(pal, 'assets/allied/ggafdc.shp', drops(sky, ((39, 9, 5, 5, 1), (50, 21, 6, 5, 1)), WB), 33, 1, 2, (60, 70, 80), False)

# ---------- support power ----------
def p_shift(pal):
    """toan linh tan vao cot sang tren vong luc giac: mot tong xanh ngoc, bong nguoi toi"""
    img = scene(24, (6, 14, 40), (30, 84, 132), (22, 40, 66), 17, cloud=(.45, (60, 120, 170), .5), far=('hill', (16, 40, 74), 9, 5)); x, y = xx / S, yy / S; c = (30., 31.)
    col = np.exp(-((x - c[0]) / 11)**4) * (y < 33); add(img, col * (.25 + .5 * y / 33), (40, 150, 205)); add(img, np.exp(-((x - c[0]) / 4.5)**2) * (y < 32), (70, 150, 170))
    for r, k in ((11.5, .7), (17, 1.), (23, .75)):
        u, v = x - c[0], (y - c[1]) / .42; h = np.maximum(abs(v), abs(u) * .866 + abs(v) * .5) - r * .866; m = np.exp(-(h / .75)**2); add(img, soft(m, 7) * k, (20, 140, 210)); img[:] = mix(img, (196, 250, 255), m * k)
    g = np.random.default_rng(5)
    for i in range(46): a, b, l = g.uniform(17, 43), g.uniform(2, 27), g.uniform(1, 5); add(img, np.exp(-((x - a) / .28)**2) * ((y > b) & (y < b + l)), (110, 200, 220))
    def man(px, py, k):
        o = Image.new('L', (W, H)); q = ImageDraw.Draw(o); P = lambda pts: q.polygon([((px + a * k) * S, (py + b * k) * S) for a, b in pts], fill=255)
        q.ellipse([(px - 1.5 * k) * S, (py - 16.4 * k) * S, (px + 1.5 * k) * S, (py - 13 * k) * S], fill=255); P([(-2.9, -12.8), (2.9, -12.8), (2.1, -6.6), (-2.1, -6.6)]); P([(-2.2, -7), (-.1, -7), (-1, 0), (-3, 0)]); P([(.1, -7), (2.2, -7), (3.2, 0), (1.2, 0)]); P([(-3, -12.4), (-1.9, -12), (-2.6, -7.4), (-3.9, -7.8)]); P([(-3.6, -9.2), (6.6, -11.4), (6.7, -10.4), (-3.4, -7.8)])
        m = np.array(o, np.float32) / 255; e = np.clip(soft(m, 5) * 2 - m, 0, 1) * (1 - m); add(img, e, (90, 210, 235)); img[:] = mix(img, (8, 26, 48), m * np.clip((y - py + 17 * k) / (9 * k), .35, 1))
    man(20.5, 31.5, 1.02); man(40., 31.5, 1.02); man(30, 34.5, 1.3); return img
def p_chrono(fn): return lambda pal: getattr(__import__('make_chrono_cameos'), fn)(sys.modules[__name__], pal)
def p_airborne(pal): return drops(scene(44, (36, 92, 168), (176, 210, 232), (96, 112, 84), 4, cloud=(.42, (246, 249, 252), .85), far=('hill', (92, 124, 140), 7, 5)), ((49, 8, 5.4, 5, 1), (10, 13, 6.4, 5, 1), (29, 9, 10.5, 7, 1)), WB)
def p_vehicle(pal):
    sky = scene(44, (126, 110, 128), (250, 206, 146), (120, 96, 76), 12, cloud=(.42, (255, 226, 186), .8), far=('hill', (156, 120, 108), 7, 5)); return render(pal, m_humvee(), drops(sky, ((19, 8, 9, 5, 0), (41, 8, 9, 5, 0), (30, 8.5, 10, 7, 0)), TN), 38, 9, 29, 30, 27.5, sunx=-.8, shade=0, glass=(30, 46, 84), tone=.9)
def p_old(mod, fn, *k): return lambda pal: canvas(getattr(__import__(mod), fn)(*k))

# ---------- bo binh: tranh chan dung cua nguoi choi, chi chinh sang va len khung chung ----------
def man(n):
    def fn(pal):
        import make_infantry_cameo as M
        return np.array(Image.fromarray(M.portrait(n).astype(np.uint8)).resize((W, H), Image.LANCZOS), np.float32)
    return fn

UNITS = {
    'bulldog': ('BULLDOG', T1, 'usbdg', u_bulldog), 'bradley': ('BRADLEY', T1, 'usbrd', u_bradley), 'humvee': ('HUMVEE', T1, 'ushmv', u_humvee), 'mirage': ('MIRAGE TANK', 'assets/allied/', 'acmir', u_mirage), 'prism': ('PRISM TANK', 'assets/allied/', 'acprs', u_prism),
    'chronotank': ('CHRONO TANK', 'assets/allied/', 'euchr', u_chrono),
    'morzh': ('MORZH', 'assets/soviet/', 'svmrz', u_morzh), 'medved': ('MEDVED APC', 'assets/soviet/', 'svmdv', u_medved),
    'gunship': ('PRISM GUNSHIP', 'assets/allied/', 'eupgs', u_gunship), 'krechet': ('KRECHET', 'assets/soviet/', 'svkrc', u_krechet),
    'flaktrack': ('FLAK TRACK', 'assets/soviet/', 'svflt', u_flaktrack),
    'groza': ('TESLA GROZA', 'assets/soviet/', 'svgrz', u_groza),
    'apoc': ('APOCALYPSE', 'assets/soviet/', 'svapx', u_apoc),
    'demo': ('DEMO TRUCK', 'assets/soviet/', 'svdmt', u_demo), 'warhead': ('WARHEAD', 'assets/soviet/', 'svwhc', u_warhead), 'blastrun': ('BLAST RUNNER', 'assets/soviet/', 'svbrn', u_blastrun),
    'v3': ('V3 LAUNCHER', 'assets/soviet/', 'svv3', u_v3), 'sentry': ('SENTRY GUN', 'assets/soviet/', 'svsnt', b_sentry, False),
    'warminer': ('WAR MINER', 'assets/soviet/', 'svhrv', u_warminer), 'chronominer': ('CHRONO MINER', 'assets/allied/', 'alcmn', u_chronominer),
    'rhino': ('RHINO TANK', 'assets/soviet/', 'svrhn', u_rhino),
    'arbalest': ('ARBALEST', 'assets/allied/', 'acarb', u_arbalest),
    'abrams': ('M1 ABRAMS', T3, 'usm1', u_abrams), 'linebacker': ('LINEBACKER', T3, 'uslbk', u_linebacker), 'robot': ('ROBOT TANK', T2, 'usrob', u_robot, False), 'skyhammer': ('SKYHAMMER', T3, 'ussky', u_skyhammer), 'apache': ('APACHE', T2, 'usapc', u_apache), 'raptor': ('F-22 RAPTOR', T2, 'usf22', u_raptor), 'thunderbird': ('THUNDERBIRD', T3, 'usthb', u_thunderbird), 'stingray': ('STINGRAY', 'assets/yuri/', 'yustr', u_stingray),
    'armory': ('ARMORY', T1, 'usarm', b_armory, False), 'laser': ('LASER TECH', T3, 'uslrt', b_laser, False), 'uplink': ('UPLINK', T2, 'usorb', b_uplink, False), 'airhq': ('AIR FORCE', 'assets/allied/', 'gaafh', b_airhq, False), 'drop': ('DROP CONTROL', 'assets/allied/', 'gafdc', b_drop, False, dict(arrow=True)),
    'patriot': ('PATRIOT', 'assets/allied/', 'alptr', b_patriot, False), 'sovlab': ('CITADEL', 'assets/soviet/', 'svlab', b_sovlab, False), 'commissar': ('COMMISSARIAT', 'assets/soviet/', 'svcom', b_commissar, False), 'flak': ('FLAK CANNON', 'assets/soviet/', 'svflk', b_flak, False),
    'shieldcmd': ('SHIELD CMD', 'assets/allied/', 'eushc', b_shield, False), 'purifier': ('ORE PURIFIER', 'assets/allied/', 'alpur', b_purifier, False), 'force': ('FORCE SHIELD', 'assets/allied/', 'eufsh', p_force, False),
    'warshop': ('WARSHOP', 'assets/allied/', 'eucws', b_warshop, False), 'shift': ('CHRONO SHIFT', 'assets/allied/', 'eucsh', p_shift, False), 'rewind': ('REWIND', 'assets/allied/', 'eucrw', p_chrono('rewind'), False), 'overdrive': ('OVERDRIVE', 'assets/allied/', 'eucov', p_chrono('overdrive'), False),
    'ranger': ('RANGER', T1, 'usrng', man('ranger')), 'tanya': ('TANYA', T3, 'ustny', man('tanya')), 'volt': ('VOLT TROOPER', 'assets/soviet/', 'svvlt', man('volt')), 'flame': ('FLAME TROOPER', 'assets/soviet/', 'svflm', man('flame')), 'liquidator': ('LIQUIDATOR', 'assets/soviet/', 'svliq', man('liquidator')), 'firebrand': ('FIREBRAND', 'assets/soviet/', 'svfbr', man('firebrand')), 'hunter': ('TANK HUNTER', T1, 'usthn', man('hunter')), 'mortar': ('MORTARMAN', T1, 'usmtr', man('mortar')), 'medic': ('COMBAT MEDIC', T2, 'uscm', man('medic')), 'peace': ('PEACETROOPER', T3, 'usptr', man('peace')),
    'airborne': ('AIRBORNE', 'assets/allied/', 'usab', p_airborne, False), 'vehdrop': ('VEHICLE DROP', 'assets/allied/', 'usvd', p_vehicle, False), 'scan': ('ORBITAL SCAN', T2, 'ussc', p_old('make_orbital_cameos', 'power_scan'), False), 'mark': ('TARGET MARK', T2, 'usmk', p_old('make_orbital_cameos', 'power_mark'), False),
}

def job(a):
    os.environ['OMP_NUM_THREADS'] = '1'; pal, out, u, hi = a; name, d, f, fn = UNITS[u][:4]; im = fn(pal); o = out or d; os.makedirs(o, exist_ok=True); sv = dict(band=(74, 76, 82), dark=.66) if d.endswith('soviet/') else {}; finish(im, name, f'{o}/{f}ic.pcx', **sv, **(UNITS[u][5] if len(UNITS[u]) > 5 else {}))
    if len(UNITS[u]) < 5 or UNITS[u][4]: finish(im, name, f'{o}/{f}el.pcx', True, **sv)
    if hi: Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(f'{hi}/{u}.png')
    return u
# cameo Xo Viet do tac gia mod lam lai (goi cameo Lien Xo): file trong assets/soviet la ban chuan, khong duoc ve de len
BY_HAND = {'morzh', 'medved', 'krechet', 'flaktrack', 'groza', 'apoc', 'demo', 'warhead', 'blastrun', 'v3', 'sentry', 'rhino', 'sovlab', 'commissar', 'flak', 'volt', 'flame', 'liquidator', 'firebrand'}
if __name__ == '__main__':
    pal = np.array(json.load(open(sys.argv[1]))['pal'], np.float32); out = '' if sys.argv[2] == '-' else sys.argv[2]; w = [q for q in (sys.argv[3] if len(sys.argv) > 3 else '').split(',') if q] or list(UNITS); hi = sys.argv[4] if len(sys.argv) > 4 else None
    if not out and BY_HAND & set(w): print('giu ban ve tay:', *sorted(BY_HAND & set(w)), flush=True); w = [u for u in w if u not in BY_HAND]
    with Pool(4, maxtasksperchild=1) as p:
        for u in p.imap_unordered(job, [(pal, out, u, hi) for u in w]): print(u, flush=True)
