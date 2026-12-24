"""Nam cameo chieu ho tro cua Eastern Bastion (ban 116). Nen troi xam trang chung cua phe Xo Viet, khong ve lua ban.
Goi qua tools/make_cameos.py: eftrain, reinforce, nukedrones, minibots, enchant
"""
import numpy as np
from make_russia_cameos import ve, day_du, DU

V = lambda q, s, p, c: q.polygon([(a * s, b * s) for a, b in p], fill=c)
O = lambda q, s, x, y, a, b, c: q.ellipse([(x - a) * s, (y - b) * s, (x + a) * s, (y + b) * s], fill=c)

def eftrain(M, pal):
    """mu sat linh va dong tien co mui ten xuong: linh re hon"""
    img = M.tundra()
    def f(q, s):
        # mu sat: vom, vanh, sao, quai
        O(q, s, 23, 20.5, 17.2, 16.2, (22, 26, 20, 255)); O(q, s, 23, 20.8, 16, 15.2, (84, 92, 66, 255)); O(q, s, 20.6, 16.6, 11.4, 9, (108, 118, 84, 255)); O(q, s, 17.8, 13.4, 5.8, 3.8, (150, 160, 122, 255))
        V(q, s, [(3.6, 24), (42.4, 24), (45.4, 30.6), (.6, 30.6)], (22, 26, 20, 255)); V(q, s, [(5, 25), (41, 25), (43.2, 29.4), (2.8, 29.4)], (96, 104, 74, 255)); V(q, s, [(5, 25), (41, 25), (41.6, 26.2), (4.4, 26.2)], (142, 152, 114, 255)); V(q, s, [(7, 30.6), (39, 30.6), (35, 37.4), (11, 37.4)], (24, 26, 24, 255))
        P = [(23 + r * np.sin(np.pi * i / 5), 17 - r * np.cos(np.pi * i / 5)) for i, r in enumerate((6.6, 2.7) * 5)]; V(q, s, [(23 + (a - 23) * 1.22, 17 + (b - 17) * 1.22) for a, b in P], (60, 10, 8, 255)); V(q, s, P, (206, 30, 24, 255))
        # dong tien
        O(q, s, 46, 20, 11.6, 11.6, (52, 34, 6, 255)); O(q, s, 46, 20, 10.6, 10.6, (236, 190, 72, 255)); O(q, s, 46, 20, 8.6, 8.6, (176, 124, 30, 255)); O(q, s, 45.4, 19.4, 8, 8, (214, 164, 52, 255))
        A = [(43.6, 12.6), (48.4, 12.6), (48.4, 20), (52.4, 20), (46, 27.6), (39.6, 20), (43.6, 20)]; V(q, s, [(46 + (a - 46) * 1.18, 20 + (b - 20) * 1.14) for a, b in A], (28, 50, 12, 255)); V(q, s, A, (96, 214, 58, 255)); V(q, s, [(43.6, 12.6), (45.2, 12.6), (45.2, 24), (39.6, 20), (43.6, 20)], (176, 246, 120, 255))
    M.halo(img, (46 * M.S, 20 * M.S), 10, (90, 70, 20), .4); ve(M, img, f); return img

def reinforce(M, pal):
    """Strazh sau tam khien thep"""
    img = M.render(pal, M.m_strazh(), M.tundra(), 34, 17, 44, 23, 25, sunx=-.8, team=(206, 26, 22), key=M.KEY, tone=.84)[:, ::-1]
    def f(q, s):
        S = lambda d: [(18.5 + (x - 18.5) * d, 21 + (y - 21) * d) for x, y in ((18.5, 7), (24, 10), (31, 10.6), (30.4, 22), (26.6, 30), (18.5, 36), (10.4, 30), (6.6, 22), (6, 10.6), (13, 10))]
        for d, c in ((1.08, (16, 20, 30, 255)), (1., (196, 206, 220, 255)), (.88, (58, 70, 92, 255)), (.80, (112, 126, 150, 255))): V(q, s, S(d), c)
        V(q, s, [(18.5, 9.8), *[p for p in S(.80) if p[0] < 18.5][::-1], (18.5, 33)], (150, 164, 186, 255))
        for a, b in ((11.2, 13.6), (25.8, 13.6), (18.5, 30.4), (10.8, 22), (26.2, 22)): O(q, s, a, b, 1.05, 1.05, (34, 40, 54, 255)); O(q, s, a - .25, b - .25, .6, .6, (220, 228, 238, 255))
        V(q, s, [(18.5, 13), (24.4, 20), (20.8, 20), (20.8, 27), (16.2, 27), (16.2, 20), (12.6, 20)], (24, 30, 44, 255)); V(q, s, [(18.5, 14.4), (22.2, 19), (19.8, 19), (19.8, 26), (17.2, 26), (17.2, 19), (14.8, 19)], (92, 170, 255, 255))
    ve(M, img, f); return img

def m_drone(M):
    def f(_):
        import make_nuclear_drone as N; C, q, z = N.drone(); C[C == 173] = 4; C[(C > 173) & (C < 176)] = 171; return [(C, q, z)]
    return M.m_allied(f)

def nukedrones(M, pal):
    """hai drone dang bay nghieng qua khung hinh"""
    kw = dict(sunx=-.8, shade=0, team=(206, 26, 22), key=M.KEY, tone=.84); v = m_drone(M); bg = M.render(pal, v, M.tundra(), 40, 34, 24, 47, 9.5, **kw); return M.render(pal, v, bg, 40, 34, 45, 25, 24, **kw)

def nhen(q, s, x, y, k, d=1):
    """robot nhen tam chan nhin cheo tu truoc: bung dong vi sang xanh phia sau, than mau phe, hai mat; d=-1 quay phai"""
    P = lambda *p: [((x + d * a * k) * s, (y + b * k) * s) for a, b in p]; D, T, A = (24, 28, 36, 255), (96, 106, 122, 255), (184, 194, 208, 255)
    def bau(a, b, c, e, col): u, v = P((a, b))[0]; q.ellipse([u - c * k * s, v - e * k * s, u + c * k * s, v + e * k * s], fill=col)
    def chan(g, e, h, sau):
        p = P(g, e, h); q.line(p, fill=D, width=int(1.75 * k * s), joint='curve'); q.line(p, fill=(70, 78, 92, 255) if sau else T, width=int(.95 * k * s), joint='curve'); b = P(e)[0]; r = .8 * k * s; q.ellipse([b[0] - r, b[1] - r, b[0] + r, b[1] + r], fill=D); r *= .55; q.ellipse([b[0] - r, b[1] - r, b[0] + r, b[1] + r], fill=A)
        if not sau: q.line(P((e[0] - .2, e[1] + .4), (h[0] - .2, h[1] - .6)), fill=A, width=max(1, int(.34 * k * s)))
    for g, e, h in (((1, -1.5), (3.4, -8.2), (6.4, -2.2)), ((3.4, -2), (8, -9), (12.2, -1.6)), ((5, -2), (11.6, -7.8), (16.4, .6)), ((-1, -.6), (-5.4, -7.4), (-9.6, -1.4))): chan(g, e, h, True)
    bau(6.4, -4.2, 6.5, 5.5, D); bau(6.4, -4.4, 5.8, 4.8, (40, 118, 26, 255)); bau(5.9, -5., 4.6, 3.6, (92, 214, 52, 255)); bau(5.2, -5.8, 2.5, 1.7, (206, 255, 150, 255))
    for a in (3.6, 6.6, 9.4): q.line(P((a - .5, -8.6 + abs(a - 6.6) * .35), (a + .5, -4.4), (a - .3, .2 - abs(a - 6.6) * .3)), fill=D, width=int(.8 * k * s), joint='curve')
    bau(-1.4, -.8, 4.2, 3.5, D); bau(-1.4, -1., 3.6, 2.9, (170, 24, 20, 255)); bau(-1.7, -2., 2.4, 1.3, (232, 70, 54, 255)); bau(-3.8, .8, 2.3, 1.9, D)
    for a in (-5., -3.): bau(a, .5, .85, .85, (90, 220, 50, 255)); bau(a - .15, .3, .4, .4, (240, 255, 200, 255))
    for g, e, h in (((-3, .2), (-8.8, -4.6), (-13, 5.4)), ((-1.6, 1.2), (-5.4, -1.6), (-7.6, 9.2)), ((.6, 1.4), (4, -.6), (3.4, 10)), ((2.4, .8), (9.4, -2.2), (12.4, 7.4))): chan(g, e, h, False)
    for z in (-.8, .8): q.line(P((-4 + z, 2), (-4.6 + z * 1.4, 4.2)), fill=A, width=int(.6 * k * s))

def minibots(M, pal):
    img = M.tundra(); J = ((52, 5, 5.2, 5),); ve(M, img, lambda q, s: day_du(q, s, J)); img = M.drops(img, [(*j, 0) for j in J], DU); ve(M, img, lambda q, s: (nhen(q, s, 51.5, 17.6, .46), nhen(q, s, 11.5, 18.6, .56, -1), nhen(q, s, 28, 27, 1.18))); return img

def enchant(M, pal):
    """dau phong xa sang ruc va mui ten chi len"""
    img = M.tundra(); c = (25., 19.5); M.halo(img, (c[0] * M.S, c[1] * M.S), 17, (30, 120, 14), .75)
    def f(q, s):
        for d, co in ((17.4, (14, 30, 8, 255)), (16.2, (186, 226, 40, 255)), (14.6, (34, 44, 18, 255)), (13.8, (222, 238, 60, 255))): O(q, s, *c, d, d, co)
        for i in range(3): a = -30 + 120 * i; q.pieslice([(c[0] - 12.2) * s, (c[1] - 12.2) * s, (c[0] + 12.2) * s, (c[1] + 12.2) * s], a - 30 + 60, a + 30 + 60, fill=(24, 30, 14, 255))
        O(q, s, *c, 4.2, 4.2, (222, 238, 60, 255)); O(q, s, *c, 2.7, 2.7, (24, 30, 14, 255))
        A = [(49, 4), (56.5, 13), (52.2, 13), (52.2, 31), (45.8, 31), (45.8, 13), (41.5, 13)]
        for d, co in ((1.10, (10, 40, 8, 255)), (1., (70, 200, 40, 255)), (.80, (150, 246, 104, 255))): V(q, s, [(49 + (a - 49) * d, 17.5 + (b - 17.5) * d) for a, b in A], co)
    ve(M, img, f); return img
