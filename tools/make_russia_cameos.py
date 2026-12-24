"""Nam cameo chieu ho tro cua Nga (ban 115). Nen troi xam trang chung cua phe Xo Viet, khong ve lua ban.
Goi qua tools/make_cameos.py: grid, overload, tankdrop, terrordrop, elitetrain
"""
import numpy as np
from PIL import Image, ImageDraw

def ve(M, img, fn, k=3):
    """ve hinh vector o do phan giai gap k roi thu nho; toa do tinh bang pixel cameo"""
    o = Image.new('RGBA', (M.W * k, M.H * k)); q = ImageDraw.Draw(o); s = M.S * k; fn(q, s); a = np.array(o.resize((M.W, M.H), Image.LANCZOS), np.float32); m = a[..., 3:] / 255; img[:] = img * (1 - m) + a[..., :3] * m

def tia(M, img, a, b, w, sd, n=8, k=.16):
    """day dien gay khuc: quang xanh, loi trang"""
    S = M.S; g = np.random.default_rng(sd); a, b = np.array(a, float) * S, np.array(b, float) * S; d = b - a; m = np.array((-d[1], d[0])); t = np.linspace(0, 1, n); o = g.uniform(-k, k, n) * np.sin(np.pi * t)**.5; P = a + d * t[:, None] + m * o[:, None]
    for col, r, e in (((40, 92, 235), 2.8, .7), ((150, 200, 255), 1.3, 1.), ((255, 255, 255), .6, 1.)):
        for i in range(n - 1): img[:] = M.mix(img, col, M.line(P[i], P[i + 1], w * r)[0] * e)

def cot(q, s, x, y0, y1, r, c, h):
    """cot dien cao the dang gian: hai chan, thanh cheo, ba xa ngang"""
    L = lambda p, w, col=c: q.line([(a * s, b * s) for a, b in p], fill=col, width=max(1, int(w * s))); n = 6; f = lambda t: r * (1 - .80 * t)
    for z in (-1, 1): L([(x + z * r, y1), (x + z * f(1), y0)], .85)
    for i in range(n):
        a, b = i / n, (i + 1) / n; ya, yb = y1 + (y0 - y1) * a, y1 + (y0 - y1) * b; L([(x - f(a), ya), (x + f(b), yb)], .5, h); L([(x + f(a), ya), (x - f(b), yb)], .5); L([(x - f(b), yb), (x + f(b), yb)], .5)
    for t, w in ((.62, 1.5), (.78, 1.25), (.93, .9)): y = y1 + (y0 - y1) * t; L([(x - r * w, y), (x + r * w, y)], .8); L([(x - r * w, y), (x, y - r * .3)], .45, h); L([(x + r * w, y), (x, y - r * .3)], .45); [q.ellipse([(x + z * r * w - .55) * s, (y + .1) * s, (x + z * r * w + .55) * s, (y + 1.7) * s], fill=(196, 74, 52, 255)) for z in (-1, 1)]

def grid(M, pal):
    img = M.tundra(); D, B = (54, 60, 72, 255), (98, 108, 124, 255); ve(M, img, lambda q, s: (cot(q, s, 51, 12, 33, 3.2, (112, 120, 134, 255), (146, 154, 168, 255)), cot(q, s, 9, 9, 34, 4., (96, 104, 118, 255), (134, 142, 156, 255))))
    for (a, b), (c, d), sd in (((12.6, 13), (47.6, 15.5), 3), ((3, 15), (18, 11), 5)): tia(M, img, (a, b), (c, d), .30, sd, 9, .05)
    ve(M, img, lambda q, s: cot(q, s, 30, 3, 38, 7.2, D, B)); M.halo(img, (30 * M.S, 12 * M.S), 9, (40, 90, 210), .55)
    for z, sd in ((-1, 7), (1, 9)): tia(M, img, (30 + z * 10.6, 17.8), (30 + z * 30, 10.5), .55, sd, 7, .12)
    tia(M, img, (19.6, 17.8), (40.4, 17.8), .5, 21, 9, .10); return img

def overload(M, pal):
    img = M.render(pal, M.m_groza(), M.tundra(), 38, 15, 47, 25, 24.5, sunx=-.8, team=(206, 26, 22), key=M.KEY, tone=.81)
    M.halo(img, (49 * M.S, 17 * M.S), 9, (40, 90, 220), .5)
    P = ((49, 4), (56.5, 13), (52.2, 13), (52.2, 31), (45.8, 31), (45.8, 13), (41.5, 13)); g = lambda d: [(49 + (x - 49) * d, 17.5 + (y - 17.5) * d) for x, y in P]
    def mui(q, s): [q.polygon([(x * s, y * s) for x, y in g(d)], fill=c) for d, c in ((1.10, (10, 18, 52, 255)), (1.0, (54, 122, 246, 255)), (.80, (112, 172, 255, 255)))]; q.polygon([(x * s, y * s) for x, y in ((50.6, 13.6), (46.6, 21.6), (49.2, 21.6), (47.4, 29), (51.6, 19.6), (48.9, 19.6))], fill=(248, 252, 255, 255))
    ve(M, img, mui); return img

DU = ((178, 44, 36), (222, 214, 196))
def tankdrop(M, pal):
    J = ((8, 6, 5, 5, 0), (18, 7, 9, 5, 0), (43, 7, 9, 5, 0), (30, 7.5, 11, 7, 0)); bg = M.drops(M.tundra(), J, DU)
    def day(im, pj):                                                                                        # day du mac xuong bon goc noc xe, ve sau cung cho ro
        ve(M, im, lambda q, s: [q.line([(a * s, 9.6 * s), (b * s, c * s)], fill=(58, 60, 70, 255), width=int(.36 * s)) for a, b, c in ((12, 25, 21.5), (18, 25, 21.5), (24, 25.5, 21.2), (27, 33, 20), (33, 33.5, 20), (38, 37, 21), (44, 37, 21), (50, 37.5, 21.2))])
    return M.render(pal, M.m_rhino(), bg, 38, 13, 41, 31, 28.5, sunx=-.8, team=(206, 26, 22), key=M.KEY, shade=0, tone=.84, over=day)

def day_du(q, s, js, mau=(58, 60, 70, 255)):
    """day du sam mau: day trang san co chim vao troi tuyet"""
    for x, y, r, n in js:
        for i in range(n + 1): q.line([((x - r + 2 * r * i / n) * s, (y + .4) * s), (x * s, (y + 2 * r) * s)], fill=mau, width=max(1, int(.32 * s)))

def nhen(q, s, x, y, k):
    """robot nhen thep: bon chan gap khuc, than tron, mat do"""
    P = lambda *p: [((x + a * k) * s, (y + b * k) * s) for a, b in p]; D, T, A = (26, 30, 38, 255), (92, 102, 118, 255), (172, 184, 200, 255)
    for z in (-1, 1):
        for (a, b), (c, d) in (((5.2, -5.6), (8.4, 3.8)), ((7.6, -3.4), (12.6, 4.6))):
            p = P((z * 1.6, -.6), (z * a, b), (z * c, d)); q.line(p, fill=D, width=int(2.1 * k * s), joint='curve'); q.line(p, fill=T, width=int(1.2 * k * s), joint='curve'); q.line(P((z * 1.6, -1.), (z * a, b - .35)), fill=A, width=max(1, int(.45 * k * s)))
            j = P((z * a, b))[0]; r = .95 * k * s; q.ellipse([j[0] - r, j[1] - r, j[0] + r, j[1] + r], fill=D); r *= .55; q.ellipse([j[0] - r, j[1] - r, j[0] + r, j[1] + r], fill=A)
    E = lambda a, b, c, d, col: q.ellipse([*P((a - c, b - d))[0], *P((a + c, b + d))[0]], fill=col)
    E(0, -.6, 4.3, 3.5, D); E(0, -.9, 3.7, 2.9, T); E(-.7, -2, 2.2, 1.1, A); E(0, .3, 2.5, 1.7, D); E(0, .3, 1.5, 1.1, (214, 30, 22, 255)); E(-.3, 0, .6, .45, (255, 170, 140, 255))
    for z in (-1, 1): q.line(P((z * 1.3, 2.1), (z * 2., 4.2), (z * .7, 5.4)), fill=D, width=int(1.1 * k * s), joint='curve'); q.line(P((z * 1.3, 2.1), (z * 2., 4.2), (z * .7, 5.4)), fill=A, width=max(1, int(.45 * k * s)))

def terrordrop(M, pal):
    J = ((48, 6, 6.4, 5), (22, 7, 12.5, 7)); img = M.tundra(); ve(M, img, lambda q, s: day_du(q, s, J)); img = M.drops(img, [(*q, 0) for q in J], DU); ve(M, img, lambda q, s: (nhen(q, s, 48, 19.5, .72), nhen(q, s, 22, 29.5, 1.38))); return img

def elitetrain(M, pal):
    img = M.tundra(); c = (30., 17.)
    def ve_(q, s):
        P = lambda p: [(a * s, b * s) for a, b in p]
        for z in (-1, 1):                                                                                   # canh nguyet que hai ben
            for i in range(8): t = np.radians(118 - i * 21); a, b = 30 + z * 17.2 * np.cos(t - 1.57 + 1.57) * 1., 19 + 15.4 * np.sin(t); u = np.array((z * -np.sin(t), np.cos(t))) * -1; n = np.array((-u[1], u[0])); q.polygon(P([(a - u[0] * 1, b - u[1] * 1), (a + n[0] * 1.5 + u[0] * 2, b + n[1] * 1.5 + u[1] * 2), (a + u[0] * 5, b + u[1] * 5), (a - n[0] * 1.5 + u[0] * 2, b - n[1] * 1.5 + u[1] * 2)]), fill=(126, 98, 34, 255), outline=(48, 34, 10, 255))
        for d, co in ((13.2, (40, 10, 10, 255)), (12.3, (232, 190, 84, 255)), (11.1, (150, 22, 20, 255))): q.ellipse([(c[0] - d) * s, (c[1] - d) * s, (c[0] + d) * s, (c[1] + d) * s], fill=co)
        R = [(c[0] + r * np.sin(np.pi * i / 5), c[1] + .4 - r * np.cos(np.pi * i / 5)) for i, r in enumerate((10.2, 4.1) * 5)]
        for i in range(10): q.polygon(P([c, R[i], R[(i + 1) % 10]]), fill=(255, 226, 130, 255) if i in (0, 9, 2, 8, 6) and i % 2 == 0 or i == 9 else (206, 152, 48, 255))
        for j in range(3): y = 30.5 + j * 2.6; q.line(P([(23.5, y), (30, y + 3.4), (36.5, y)]), fill=(44, 26, 4, 255), width=int(2.6 * s), joint='curve'); q.line(P([(23.9, y), (30, y + 3.2), (36.1, y)]), fill=(255, 206, 60, 255), width=int(1.4 * s), joint='curve')
    ve(M, img, ve_); return img
