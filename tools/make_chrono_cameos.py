"""Hai tranh cameo cua Chrono Warshop, kieu Mental Omega: vat that, nhieu chat lieu, tong thep lanh it bao hoa. Hinh tu dung.
rewind: dong ho qua quyt bac, mat kinh vo dang tu ghep lai, lo banh rang dong. overdrive: Arbalest lao qua con bao dien, keo bong mo thoi gian.
Goi tu tools/make_cameos.py (ten rewind, overdrive).
"""
import numpy as np
from PIL import Image, ImageDraw
from make_chrono_fx import ROMAN, stroke

def rewind(C, pal):
    S, W, H, V3 = C.S, C.W, C.H, C.V3; x, y = C.xx / S, C.yy / S; rng = np.random.default_rng(12)
    img = C.scene(48, (10, 20, 30), (70, 112, 122), (16, 26, 32), 12, cloud=(.5, (128, 172, 172), .75)); n1, n2 = C.noise((H, W), 3, 9, 9), C.noise((H, W), 4, 30, 30)
    a0 = np.arctan2(y - 18, x - 27); r0 = np.hypot(x - 27, y - 18); C.add(img, np.clip(1 - abs(((a0 * 3 + r0 * .22 + n1 * 2.4) % 2.1) - 1) / .22, 0, 1) * np.clip((r0 - 14) / 12, 0, 1) * .5, (110, 190, 190))      # xoay thoi gian phia sau
    # he truc mat dong ho: elip nghieng
    rot, sq = np.radians(-16), .84; cx, cy, R = 26., 21., 19.; dx, dy = x - cx, y - cy; u = (dx * np.cos(rot) + dy * np.sin(rot)) / R; v = (-dx * np.sin(rot) + dy * np.cos(rot)) / (R * sq); r = np.hypot(u, v); th = np.arctan2(v, u)
    to = lambda a, b: ((cx + (a * R * np.cos(rot) - b * R * sq * np.sin(rot))) * S, (cy + (a * R * np.sin(rot) + b * R * sq * np.cos(rot))) * S)
    env = lambda q: np.interp(q, (-1, -.45, -.12, .05, .35, .7, 1), (.10, .22, .60, .28, .62, 1.0, .80))         # phan chieu kieu crom
    metal = lambda q, lo, hi: V3(*lo) + (V3(*hi) - V3(*lo)) * np.clip(q, 0, 1.15)[..., None]
    m = C.soft(((np.hypot((x - cx - 1.6), (y - cy - 2.2) / .9) < R * 1.04)).astype(np.float32), 20); img *= (1 - .7 * m)[..., None]
    # nut va quai o goc tren trai
    for t0, w, l, h in ((-2.18, .10, .24, .9), (-2.18, .16, .14, 1.)):
        s = np.cos(th - t0) > 0; d = abs(np.sin(th - t0)) * r; k = s * (d < w) * (r > 1.) * (r < 1. + l); img = C.mix(img, (0, 0, 0), k * .0); img = img * (1 - k[..., None]) + metal(env(-d / w * np.sign(np.sin(th - t0)) * .9), (22, 30, 36), (222, 236, 238)) * k[..., None]
    # vanh: hai go noi
    rim = (r < 1.0) & (r > .82); q = (r - .91) / .09; ny = np.sin(th) * q; nx = np.cos(th) * q; tone = env(np.clip(-ny * .9 - nx * .45 + .15 * np.sin(5 * th), -1, 1)) * np.where(abs(q + .25) < .10, .35, 1); img = np.where(rim[..., None], metal(tone, (20, 28, 36), (232, 242, 244)), img)
    # long may lo ra: nen toi va banh rang dong
    inner = r < .82; mech = metal(.35 + .25 * n2, (16, 18, 22), (92, 92, 92))
    for gx, gy, gr, nt, br in ((.34, -.26, .38, 13, 1), (.02, -.62, .20, 9, 0), (.62, .22, .22, 9, 0)):
        d = np.hypot(u - gx, v - gy); a = np.arctan2(v - gy, u - gx); e = gr * (1 + .10 * np.sign(np.sin(a * nt))); body = (d < e) & ~((d > gr * .32) & (d < gr * .74) & (abs(np.sin(a * 2.5)) > .34)); lo, hi = ((58, 36, 16), (226, 178, 104)) if br else ((36, 42, 48), (196, 206, 210)); sh = C.soft((np.hypot(u - gx - .04, v - gy - .05) < e).astype(np.float32), 5); mech *= (1 - .6 * sh)[..., None]; mech = np.where(body[..., None], metal(env(np.clip(np.sin(a * 2 + 1) * .5 + (gr - d) / gr * .4 - .1, -1, 1)) * .95, lo, hi), mech)
    img = np.where(inner[..., None], mech, img)
    # mat so: men bac, chu so La Ma, vach phut
    o = Image.new('L', (W, H)); d = ImageDraw.Draw(o); L = lambda p, q, w: d.line([to(*p), to(*q)], fill=255, width=int(w * S))
    for i in range(12): a = i * np.pi / 6; L((.80 * np.cos(a), .80 * np.sin(a)), (.74 * np.cos(a), .74 * np.sin(a)), .7)
    for i, s in enumerate(ROMAN):
        a = i * np.pi / 6 - np.pi / 2; rx, ry, tx, ty = np.cos(a), np.sin(a), -np.sin(a), np.cos(a); P = lambda p: (rx * (.70 - .26 * p[1]) + tx * p[0] * .235, ry * (.70 - .26 * p[1]) + ty * p[0] * .235)
        for p, q in stroke(s) if i % 3 == 0 else [((0, -.1), (0, .75))]: L(P(p), P(q), .95 if i % 3 == 0 else 1.15)      # chi XII, III, VI, IX la so; con lai la vach, de con doc duoc o 60 x 48
    ink = np.array(o, np.float32) / 255; face = metal(.60 + .20 * n1 + .10 * n2 - .30 * (u * .5 + v * .6) - .25 * np.clip((r - .6) / .22, 0, 1), (46, 72, 80), (196, 218, 212)); face *= np.where(abs(r - .40) < .010, .6, 1)[..., None]; face = face * (1 - ink * .9)[..., None] + V3(16, 26, 34) * (ink * .9)[..., None]
    edge = .06 * np.sin(th * 9 + 1) + .05 * np.sin(th * 23) + .10 * (n1 - .5); hole = (u * .80 - v * .60 > .06 + edge * 1.4) & (r < .82); keep = inner & ~hole; lip = np.clip(C.soft(hole.astype(np.float32), 5) * 2, 0, 1) * keep; img = np.where(keep[..., None], face, img); C.add(img, lip * 1., (90, 170, 160))
    # vet nut toa ra tu mep vo
    o = Image.new('L', (W, H)); d = ImageDraw.Draw(o)
    for i in range(5):
        p = np.array((.02, .02)) + rng.normal(0, .06, 2); a = rng.uniform(1.4, 4.6); pts = [to(*p)]
        for j in range(5): a += rng.normal(0, .45); p = p + .14 * np.array((np.cos(a), np.sin(a))); pts.append(to(*p)) if np.hypot(*p) < .8 else None
        d.line(pts, fill=255, width=2, joint='curve')
    k = np.array(o, np.float32) / 255 * keep; img = img * (1 - k * .75)[..., None]; C.add(img, np.roll(k, (2, 2), (0, 1)) * keep * .7, (150, 210, 200))
    # kim la lieu
    for a, l, w in ((-2.35, .72, .062), (2.62, .46, .085)):
        c, s = np.cos(a), np.sin(a); tri = lambda ox, oy: [(p + ox * S, q + oy * S) for p, q in (to(-.12 * c, -.12 * s), to(.5 * l * c - w * s, .5 * l * s + w * c), to(l * c, l * s), to(.5 * l * c + w * s, .5 * l * s - w * c))]
        for off, col, al in (((.7, .9), (0, 0, 0), .5), ((0, 0), (22, 34, 48), 1)):
            o = Image.new('L', (W, H)); ImageDraw.Draw(o).polygon(tri(*off), fill=255); z = C.soft(np.array(o, np.float32) / 255, 4 if al < 1 else 1) * al; img = C.mix(img, col, z)
        o = Image.new('L', (W, H)); q = tri(0, 0); ImageDraw.Draw(o).polygon([q[0], q[1], q[2]], fill=255); img = C.mix(img, (96, 128, 146), np.array(o, np.float32) / 255 * .8)
    hub = r < .055; img = np.where(hub[..., None], metal(env(-(u + v) * 14), (60, 40, 20), (255, 224, 160)), img)
    # manh vo dang bay nguoc ve: dai bay vong len goc phai, manh gan to va ro, manh xa nho va mo
    C.add(img, C.soft(hole.astype(np.float32), 40) * .55, (60, 150, 140))
    for i in range(20):
        t = (i / 19)**.8; a = -1.0 + .80 * (1 - t) + rng.normal(0, .24); rad = .66 + .95 * (1 - t) + rng.normal(0, .05); z = (3.2 * t + 1.3) * rng.uniform(.7, 1.15); px, py = to(rad * np.cos(a), rad * np.sin(a)); ro = rng.uniform(0, 6.3); ns = rng.integers(3, 6); f = rng.uniform(.45, 1.)
        pts = [(px + z * S * np.cos(ro + j * 6.283 / ns) * rng.uniform(.6, 1.1), py + z * S * .8 * np.sin(ro + j * 6.283 / ns) * rng.uniform(.6, 1.1)) for j in range(ns)]; o = Image.new('L', (W, H)); ImageDraw.Draw(o).polygon([(p + .7 * S, q + .9 * S) for p, q in pts], fill=255); img *= (1 - .45 * C.soft(np.array(o, np.float32) / 255, 5))[..., None]
        o = Image.new('L', (W, H)); ImageDraw.Draw(o).polygon(pts, fill=255); k = np.array(o, np.float32) / 255; g = np.clip(f + .25 * (n2 - .5) + (y - py / S) * -.10, .15, 1.1); img = img * (1 - k[..., None]) + metal(g, (36, 70, 78), (206, 232, 224)) * k[..., None]
        o = Image.new('L', (W, H)); ImageDraw.Draw(o).line(pts[:3], fill=255, width=4); k = np.array(o, np.float32) / 255; img = C.mix(img, (246, 255, 250), k * .85); b = pts[0]; w = np.array((np.cos(a + 1.2), np.sin(a + 1.2) * .8)) * 5 * S * (1 - t * .6); o = Image.new('L', (W, H)); ImageDraw.Draw(o).line([b, (b[0] + w[0], b[1] + w[1])], fill=255, width=3); C.add(img, C.soft(np.array(o, np.float32) / 255, 3) * .5, (90, 180, 170))
    glare = np.exp(-((u * .7 + v * .75 + .42) / .07)**2) * (r < .82) * keep; C.add(img, glare * .35, (190, 220, 216)); return img

def overdrive(C, pal):
    S, W, H, V3 = C.S, C.W, C.H, C.V3; x, y = C.xx / S, C.yy / S; rng = np.random.default_rng(6); ref = [None]
    # xe quay mat sang trai: bong mo keo ve ben phai
    A, a = C.render(pal, C.m_arbalest(), np.zeros((H, W, 3), np.float32), 38, 14, 44, 25.5, 24, sunx=-.8, shade=0, tone=.70, steel=.66, rim=(120, 150, 190), key=(1.20, 1.14, 1.02), sky=(.46, .52, .64), team=(40, 78, 168), paintc=(.96, 1., 1.05), matte=True); lum = A @ V3(.3, .59, .11)
    img = C.scene(20, (16, 24, 38), (92, 112, 138), (50, 56, 66), 31, cloud=(.45, (150, 176, 208), .8), far=('hill', (34, 46, 74), 8, 4)); n1 = C.noise((H, W), 5, 5, 26); C.add(img, np.clip(n1 - .5, 0, 1) * np.clip((x - 8) / 30, 0, 1) * (y > 6) * 1.6, (96, 122, 160))          # gio cuon ngang
    for i in range(54): px, py, l, w = rng.uniform(-4, 62), rng.uniform(2, 38), rng.uniform(8, 30), rng.uniform(.12, .42); f = rng.random() < .3; C.add(img, np.exp(-((y - py) / w)**2) * np.clip((px + l - x) / l, 0, 1) * (x > px) * .75, (196, 156, 92) if f else (84, 114, 152))
    for dx, k in ((21, .30), (14, .46), (7, .66)):
        m = np.roll(a, dx * S, 1); m[:, :dx * S] = 0; q = np.roll(lum, dx * S, 1); e = np.clip(C.soft(m, 4) * 2 - m * 2, 0, 1) + 0; m2 = m * k * np.clip((62 - x) / 14, .2, 1); img = img * (1 - m2[..., None]) + (V3(74, 118, 172) * np.clip(.35 + q / 130, 0, 1.5)[..., None]) * m2[..., None]; C.add(img, np.clip(e, 0, 1) * k * .9, (104, 146, 196))
    C.add(img, np.exp(-((x - 18) / 17)**2 - ((y - 31) / 5)**2) * .8, (200, 164, 96)); img = img * (1 - a[..., None]) + A / np.maximum(a, .25)[..., None] * a[..., None] * .98
    edge = np.clip(C.soft(a, 6) * 2 - a * 2, 0, 1); C.add(img, edge * .55, (236, 200, 128)); C.add(img, C.soft(a, 22) * (1 - a) * .45, (100, 136, 184))
    def bolt(p, q, w, seed, fork=2):
        g = np.random.default_rng(seed); n = 11; pts = np.linspace(p, q, n) + np.r_[[[0, 0]], g.normal(0, 1.25, (n - 2, 2)), [[0, 0]]]; o = Image.new('L', (W, H)); d = ImageDraw.Draw(o); d.line([tuple(t * S) for t in pts], fill=255, width=int(w * S), joint='curve')
        for j in g.choice(np.arange(2, n - 3), fork, False): z = pts[j]; e = z + g.normal(0, 3.4, 2) + (np.array(q) - p) * .12; d.line([tuple(z * S), tuple((z + e) / 2 * S + g.normal(0, 5, 2)), tuple(e * S)], fill=200, width=max(2, int(w * .55 * S)))
        k = np.array(o, np.float32) / 255; C.add(img, C.soft(k, 14) * 1.2, (64, 104, 164)); C.add(img, C.soft(k, 5) * .8, (150, 170, 200)); img[:] = C.mix(img, (255, 248, 226), C.soft(k, 1.5))
    for j, (p, q, w) in enumerate((((20, 13), (9, 1), .62), ((31, 11), (54, 4), .6), ((8, 34), (36, 36), .7))): bolt(p, q, w, 20 + j)
    return img
