"""Dung sprite bo binh My (Ranger, Tank Hunter, Mortarman, Combat Medic) tu hinh khoi 3D don gian.
Chay: python3 tools/make_infantry.py <palette.json> <thu_muc_ra> [usrngr|usthnt|usmtr|usmed ...]
palette.json: {"pal": [[r,g,b] x 256]} (unittem.pal). Thu tu khung giu theo UST1Seq / USMortarSeq.
"""
import json, struct, sys
from multiprocessing import Pool
import numpy as np

SS, X0, X1, Y0, Y1 = 4, 4, 60, 0, 48
V = lambda *a: np.array(a, float)
unit = lambda v: v / (np.linalg.norm(v) + 1e-9)
def rx(a): c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(a): c, s = np.cos(a), np.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])   # + = nga truoc
def rz(a): c, s = np.cos(a), np.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])

MAT = dict(skin=(222, 164, 126), black=(38, 38, 44), gun=(66, 66, 74), steel=(150, 150, 158), boot=(74, 58, 42), glove=(46, 46, 50),
           coyote=(176, 146, 98), coyote2=(134, 108, 70), pouch=(120, 112, 74), lens=(120, 210, 235), white=(235, 235, 235), red=(205, 40, 36),
           yellow=(250, 200, 60), orange=(238, 128, 36), dusk=(112, 106, 98), flash=(255, 235, 120), smoke=(170, 168, 160), brass=(205, 165, 75),
           slate=(106, 112, 132), slate2=(84, 90, 110), slate3=(120, 126, 144), olive=(96, 104, 62), tube=(132, 142, 88), team=(255, 0, 255), team2=(150, 0, 150))
CAMO = dict(mc=[(142, 140, 92), (74, 90, 46), (98, 70, 42), (206, 192, 146)], ds=[(200, 172, 116), (158, 126, 78), (222, 200, 150), (124, 104, 68)])

class Fig:
    def __init__(s): s.c = []; s.b = []; s.M = np.eye(3); s.o = V(0, 0, 0)
    def at(s, p): return s.M @ np.asarray(p, float) + s.o
    def cap(s, a, b, r, m, r2=None, raw=False):
        f = (lambda p: np.asarray(p, float)) if raw else s.at
        s.c.append((f(a), f(b), r, r if r2 is None else r2, m))
    def box(s, c, h, m, rd=.35, R=None, raw=False):
        s.b.append((np.asarray(c, float) if raw else s.at(c), np.asarray(h, float), (np.eye(3) if raw else s.M) @ (np.eye(3) if R is None else R), rd, m))

def ik(a, b, l1, l2, pole):
    d = b - a; L = min(np.linalg.norm(d), l1 + l2 - .05); u = unit(d); x = (l1 * l1 - l2 * l2 + L * L) / (2 * L)
    p = unit(pole - u * (pole @ u)); return a + u * x + p * np.sqrt(max(l1 * l1 - x * x, 0)), a + u * L

KIT = dict(usrngr=dict(cloth='mc', vest='coyote', vest2='coyote2'), usthnt=dict(cloth='slate', vest='slate2', vest2='black'), usmtr=dict(cloth='ds', vest='pouch', vest2='olive'),
           usmed=dict(cloth='slate', vest='slate2', vest2='black'))

def soldier(u, P):
    """P: hip, lean, feet[(x,y,z)x2], hands[2], look, wpn, ..."""
    f = Fig(); f.reds = u == 'usmed'; k = KIT[u]; cl, vs, v2 = k['cloth'], k['vest'], k['vest2']
    hip = V(P.get('hx', 0), 0, P['hip'])
    for i, s in ((0, 1), (1, -1)):                                      # chan: 0 trai (+y), 1 phai
        h = hip + V(0, 1.9 * s, 0); ft = V(*P['feet'][i]); ank = ft + V(0, 0, 1.6)
        kn, an = ik(h, ank, 6.6, 6.6, P.get('pole', V(1, .12 * s, .15)))
        f.cap(h, kn, 2.05, cl, 1.7); f.cap(kn, an, 1.6, cl, 1.25)
        t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); f.cap(an - V(0, 0, .5), an + unit(t) * 2.1 - V(0, 0, .6), 1.25, 'boot', 1.05)
        d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0]); f.cap(kn + fw * .9 - d * .7, kn + fw * .9 + d * 1.1, 1.6, 'team', 1.45)      # goi mau phe, nhu GGI goc
        if i: f.box(h * .6 + kn * .4 + V(0, -1.9, 0), (1.1, .7, 1.7), 'black' if u != 'usmtr' else 'coyote2')
    f.cap(hip + V(0, -1.2, .3), hip + V(0, 1.2, .3), 2.35, cl)
    f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip
    f.cap((0, 0, 1.3), (0, 0, 1.7), 2.85, v2)                            # that lung
    f.cap((0, 0, 3), (0, 0, 7.6), 2.7, cl, 3.1)
    f.box((.2, 0, 6.2), (2.75, 2.95, 3.0), vs, .8)                       # ao giap
    for y in (-1.95, 0, 1.95):                                          # tui dan
        f.box((3.25, y, 4.6), (.75, .72, 1.35), 'black' if u == 'usrngr' else v2 if u in ('usthnt', 'usmed') else 'olive', .25)
        if u == 'usrngr': f.box((3.45, y, 4.0), (.8, .8, .85), 'pouch', .25)
        if u == 'usmtr': f.box((3.6, y, 5.7), (.5, .5, .35), 'brass', .2)
    f.box((3.05, 1.1, 7.9), (.4, .95, .55), 'white', .1); f.box((3.15, .75, 7.9), (.42, .5, .55), 'red', .1)
    f.box((2.2, 2.7, 7.6), (.7, .55, 1.0), 'black', .2); f.cap((1.6, 2.9, 8), (1.0, 3.1, 13.2), .3, 'black')   # bo dam
    if u == 'usrngr':
        f.box((-3.4, 0, 6), (1.2, 2.3, 2.5), 'coyote2', .6); f.box((-4.6, 0, 6.4), (.35, 2.1, 2.0), 'team', .2)
    elif u == 'usthnt':
        f.box((-3.5, 0, 5.4), (1.3, 2.4, 2.5), 'slate2', .5)
        for y in (-1.2, 1.2): f.cap((-3.9, y, 4.5), (-3.9, y, 9.4), .95, 'olive'); f.cap((-3.9, y, 9.4), (-3.9, y, 10.8), .95, 'yellow', .35)
        f.box((-4.9, 0, 5.2), (.3, 2.2, 1.5), 'team', .2)
    elif u == 'usmed':                                                  # ba lo cuu thuong: tam trang dau thap do, cang cuon tren noc
        f.box((-4.0, 0, 6.2), (1.7, 2.9, 3.3), 'slate2', .6); f.box((-5.85, 0, 6.2), (.4, 2.75, 2.75), 'white', .25)
        f.box((-6.3, 0, 6.2), (.3, .8, 2.1), 'red', .1); f.box((-6.3, 0, 6.2), (.3, 2.1, .8), 'red', .1)
        f.cap((-4.0, -3.0, 10.4), (-4.0, 3.0, 10.4), 1.1, 'slate3')
        for y in (-2, 2): f.cap((-4.0, y - .2, 10.4), (-4.0, y + .2, 10.4), 1.3, 'team')
    else:
        f.box((-4.2, 0, 5.8), (1.9, 2.9, 3.5), 'coyote2', .7); f.box((-6.0, 0, 4.7), (.5, 2.1, 1.3), 'pouch', .3); f.box((-6.1, 0, 7.4), (.35, 2.6, 1.4), 'team', .2)
        f.cap((-4.2, -2.9, 9.8), (-4.2, 2.9, 9.8), 1.05, 'olive')
        for y in (-3.5, 3.5): f.cap((-4, y, 3.6), (-4, y, 6.6), .85, 'brass', .6)
    # dau
    nk = f.at((0, 0, 9.4)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4)
    f.cap((0, 0, 0), (0, 0, 1.6), 1.3, 'skin'); f.cap((.35, 0, 2.6), (.35, 0, 3.4), 2.05, 'skin')
    if u == 'usmtr':
        f.cap((0, 0, 4.0), (0, 0, 5.2), 2.35, 'ds', 1.9); f.box((0, 0, 3.95), (3.6, 3.4, .28), 'ds', .28); f.cap((0, 0, 4.6), (0, 0, 4.7), 2.5, 'olive')
        f.box((2.1, 0, 3.1), (.45, 1.6, .5), 'black', .2)
    else:
        hm = 'coyote' if u == 'usrngr' else 'slate3'
        if u == 'usmed':                                                # vong trang va dau thap do tren dinh mu: nhin tu tren xuong la thay
            f.box((-.3, 0, 6.35), (2.3, 2.3, .5), 'white', .45); f.box((-.3, 0, 6.8), (.62, 1.9, .3), 'red', .08); f.box((-.3, 0, 6.8), (1.9, .62, .3), 'red', .08)
        f.cap((-.15, 0, 3.9), (-.25, 0, 4.5), 2.65, hm); f.box((1.7, 0, 4.3), (1.1, 2.2, .35), hm, .3)
        f.box((2.15, 0, 3.2), (.5, 1.75, .62), 'black' if u == 'usrngr' else 'lens', .25)
        if u == 'usrngr':
            f.box((2.3, 0, 5.3), (.5, .5, .6), 'gun', .2)                  # gia kinh nhin dem
            for y in (-.85, .85): f.cap((2.7, y, 4.9), (3.5, y, 4.8), .62, 'gun'); f.cap((3.7, y, 4.8), (3.9, y, 4.8), .5, 'lens')
            f.cap((-.15, 0, 3.55), (-.15, 0, 3.75), 2.85, 'team')
        elif u == 'usmed': f.cap((-.15, 0, 3.55), (-.15, 0, 3.75), 2.85, 'team')
        else:
            f.cap((.35, 0, 2.0), (.35, 0, 2.3), 2.1, 'black'); f.box((-.4, 0, 6.9), (2.2, .8, .5), 'team', .2)
    for y in (-2.45, 2.45): f.cap((0, y, 3.0), (0, y * 1.13, 3.0), 1.05, 'black')
    f.cap((.8, 2.5, 2.4), (2.6, 1.2, 1.5), .28, 'black')
    f.M, f.o = M0, hip
    # vu khi: to do than nguoi (chua nghieng), goc tai hong
    W = P['wpn'](f, P) if P.get('wpn') else {}
    hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):
        sh = f.at((0, 3.6 * s, 8.4)); hd = np.asarray(hands[i], float)
        el, h2 = ik(sh, hd, 4.9, 4.9, V(-.25, .55 * s, -1))
        f.cap(sh, el, 1.55, cl, 1.25, raw=True); mid = el * .55 + h2 * .45
        f.cap(el, mid, 1.2, cl if u != 'usmtr' else 'skin', 1.05, raw=True); f.cap(mid, h2, 1.0, 'skin', .9, raw=True); f.cap(h2, h2 + unit(h2 - el) * .5, 1.1, 'glove', raw=True)
        if u == 'usmed':                                                # bang tay trang, cham do
            w0, w1 = sh * .12 + el * .88, el * .82 + h2 * .18; f.cap(w0, w1, 1.95, 'white', 1.8, raw=True); m = (w0 + w1) / 2 + V(0, 1.75 * s, .1); f.cap(m - V(0, 0, .45), m + V(0, 0, .45), .62, 'red', raw=True)
        q = sh * .25 + el * .75; f.cap(sh + V(0, .3 * s, .3), q + V(0, .3 * s, 0), 2.15, 'team', 1.7, raw=True)
    return f

def frame_of(d, up=V(0, 0, 1)):
    x = unit(d); y = unit(np.cross(up, x)); return np.stack([x, y, np.cross(x, y)], 1)

CL = 1.18                                                                 # co sung cua Ranger: chia ra khoi nguoi cho ro dang
def carbine(p, d):
    def w(f, P):
        R = frame_of(V(*d)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']); g = lambda *q: R @ (V(*q) * CL) + o
        def bx(c, h, m): f.box(g(*c), np.array(h) * V(CL, 1.08, CL), m, .15, raw=True); f.b[-1] = (*f.b[-1][:2], R, *f.b[-1][3:])
        f.cap(g(-4.6, 0, -.3), g(-1.6, 0, 0), .62, 'black', raw=True); bx((-4.9, 0, -.6), (.5, .45, 1.1), 'black')
        bx((0, 0, 0), (1.9, .6, .85), 'gun'); f.cap(g(1.8, 0, .1), g(5, 0, .1), .72, 'coyote2', raw=True)
        f.cap(g(5, 0, .1), g(6.6, 0, .1), .42, 'gun', raw=True); f.cap(g(6.6, 0, .1), g(9, 0, .1), .66, 'black', raw=True)
        bx((.9, 0, -1.7), (.6, .4, 1.3), 'black'); bx((.5, 0, 1.4), (.9, .5, .5), 'gun')
        if P.get('flash'): f.cap(g(9.6, 0, .1), g(12.2, 0, .1), 1.25, 'flash', .3, raw=True)
        return {1: g(-1.1, 0, -1.2), 0: g(3.7, 0, -.7)}
    return w

GL = 1.35                                                                 # co ong phong: du to de nhan ra o co game
def launcher(p, d):
    def w(f, P):
        R = frame_of(V(*d)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']) + V(0, -.35, .45); g = lambda *q: R @ (V(*q) * GL) + o; h = lambda *q: R @ V(*q) + o
        c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * GL, m, None if r2 is None else r2 * GL, raw=True)
        c((-6, 0, 0), (5.2, 0, 0), 1.12, 'tube'); c((-7, 0, 0), (-6.2, 0, 0), 1.45, 'gun', 1.15); c((-3.0, 0, 0), (-1.4, 0, 0), 1.28, 'team')
        c((5.4, 0, 0), (6.8, 0, 0), 1.5, 'gun'); c((7.3, 0, 0), (7.8, 0, 0), .85, 'black'); c((3.4, 0, 0), (3.9, 0, 0), 1.28, 'yellow')
        c((1, .2, 1.4), (2.6, .2, 1.4), .6, 'black'); c((1.2, 0, -1.2), (1.0, 0, -1.8), .4, 'black')
        if P.get('flash'): c((8.6, 0, 0), (10.8, 0, 0), 1.5, 'flash', .4); c((-8, 0, 0), (-11, 0, 0), 1.0, 'smoke', 1.9)
        return {1: h(1.0, 0, -2.3), 0: h(4.6, .3, -1.6)}
    return w

def medkit(f, c, a=0., open_=0):
    """tui cuu thuong do, dau thap trang; c la tam tui"""
    R = rz(a); g = lambda *q: R @ V(*q) + np.asarray(c, float)
    def bx(q, h, m, rd=.15): f.box(g(*q), h, m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R, *f.b[-1][3:])
    bx((0, 0, 0), (2.7, 1.25, 1.75), 'red', .4)
    for s in (1, -1): bx((0, 1.3 * s, 0), (.5, .2, 1.25), 'white'); bx((0, 1.3 * s, 0), (1.35, .2, .45), 'white')
    if open_:                                                           # nap mo, bang gac va lo thuoc ben trong
        bx((0, -1.9, 2.6), (2.6, .35, 1.5), 'red', .3); bx((0, -1.5, 2.6), (.9, .2, .35), 'white'); bx((-1.1, .1, 1.9), (.9, .8, .4), 'white'); bx((.9, .1, 1.9), (.7, .6, .5), 'lens')
    else: f.cap(g(-.9, 0, 2.3), g(.9, 0, 2.3), .38, 'black', raw=True)

PL = 1.15                                                                  # co sung luc: phong nhe cho khoi mat hinh
def pistol(p, d, kit=None):
    def w(f, P):
        R = frame_of(V(*d)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']); g = lambda *q: R @ (V(*q) * PL) + o
        def bx(c, h, m): f.box(g(*c), np.array(h) * PL, m, .15, raw=True); f.b[-1] = (*f.b[-1][:2], R, *f.b[-1][3:])
        bx((1.0, 0, .55), (1.75, .52, .6), 'gun'); bx((-.1, 0, -.7), (.6, .42, 1.1), 'black')
        if P.get('flash'): f.cap(g(3.6, 0, .6), g(6.0, 0, .6), 1.25, 'flash', .3, raw=True)
        h = {1: g(-.1, -.1, -.6), 0: g(.3, .7, -.8)}
        if kit is not None:
            c = V(*kit) + V(P.get('hx', 0), 0, 0); medkit(f, c, kit_turn(P))
            if P.get('carry', 1): h[0] = c + V(0, 0, 2.5)
        return h
    return w
def kit_turn(P): return .12 * P.get('swing', 0)

def mortar(f, tip=0, smoke=0, flash=0):
    a, b = V(6, 0, 1), V(10.4, 0, 15.2)
    if tip: a, b = V(6, 0, 1), V(6 + 14 * np.sin(.3 + tip), 0, 1 + 14 * np.cos(.3 + tip))
    u = unit(b - a); q = lambda t: a + u * t; c = lambda *z, **k: f.cap(*z, raw=True, **k)
    f.box(V(5.6, 0, .5), (2.7, 2.7, .45), 'gun', .3, raw=True)
    c(q(0), q(14.2), 1.25, 'olive'); c(q(8.2), q(9.4), 1.5, 'team'); c(q(13), q(14.4), 1.5, 'gun'); c(q(14.7), q(15.1), .85, 'black'); c(q(1), q(2), 1.55, 'gun')
    for s in (1, -1):
        e = V(13.6, 4.6 * s, .4) if not tip else V(12, 4.6 * s, .4)
        c(q(9), e, .55, 'steel'); c(e, e + V(.5, 0, 0), .8, 'gun')
    c(q(4.5) + V(0, 1.6, 0), q(6.2) + V(0, 1.6, 0), .6, 'black')
    if flash: c(q(16), q(19), 1.3, 'flash', r2=2.0)
    if smoke: c(q(16 + smoke), q(18 + smoke * 1.6), 1.3, 'smoke', r2=2.1)
    return q

# ---------- tu the ----------
STAND = [(.9, 2.2, 0), (-1.1, -2.2, 0)]; WIDE = [(2.7, 3.1, 0), (-2.9, -2.9, 0)]                     # WIDE: Ranger dung dang chan, san sang ban
# Dang chay do theo linh goc (GGI, Boris, Virus): 6 khung moi huong. Moi chan: cham dat phia truoc, than vuot qua, dap,
# nhac got, hat chan ra sau, rut ve truoc. Ban chan tru lui deu 4,5 px moi khung nen khong truot tren dat.
FOOT = [(6.6, 0, 0), (2.1, 0, 0), (-2.4, 0, 0), (-7.2, .5, -.7), (-9.6, 2.7, -1.3), (-1.6, 3.2, -.6)]      # (truoc sau, cao, mui giay chuc)
BOB, LEAN = (0, -.7, -1.7), .40
def gait(k, L=1., w=1.7, lean=LEAN):
    q = [FOOT[(k + 3 * i) % 6] for i in (0, 1)]
    return dict(feet=[(q[i][0] * L, w * s, q[i][1]) for i, s in ((0, 1), (1, -1))], toe=[(1, .1 * s, q[i][2]) for i, s in ((0, 1), (1, -1))],
                hip=12.8 + BOB[k % 3], hx=-.4, lean=lean, nod=-.25, twist=.13 * np.cos(np.pi * k / 3))

READY = carbine((4.6, -1.3, 5.6), (1, .26, -.24)); RUN = carbine((6.2, -.8, 5.2), (1, .30, -.22)); AIM = carbine((5.2, -1.7, 9.9), (1, .06, 0)); RECO = carbine((4.5, -1.7, 10.2), (1, .06, .1))
SHOU = launcher((1.2, -3.6, 11.2), (1, 0, .07)); SHOF = launcher((1.4, -3.6, 11.3), (1, 0, 0)); SHOR = launcher((.5, -3.6, 11.6), (1, 0, .12))
KIT0 = (.4, 5.6, 10.6); PREST = pistol((3.0, -4.6, -1.0), (1, .15, -.75), KIT0); HIPK = (-.6, 4.3, 14.6)      # tui xach tay trai; khi ban thi treo ben hong
PAIM = pistol((8.0, -.6, 8.6), (1, .02, 0), HIPK); PREC = pistol((7.2, -.6, 9.3), (1, .02, .22), HIPK); PLOW = pistol((6.4, -1.4, 5.4), (1, .1, -.35), HIPK)
N2 = [None, None]

def kneel(**k):
    P = dict(hip=8.6, hx=-1.5, feet=[(3.6, 2.6, 0), (-6.2, -2.0, .4)], toe=[(1, .1, 0), (.5, 0, -1)], lean=.12, hands=[V(5.4, 2.2, 8), V(5.2, -2.2, 9)]); P.update(k); return P

def compose(u, i):
    """tra ve (Fig, huong 0-7)"""
    if u == 'usmed': return medic(i)
    gun = u == 'usrngr'; rest = READY if gun else SHOU
    if u != 'usmtr':
        if i < 8: return soldier(u, dict(hip=13.5 if gun else 14.2, feet=WIDE if gun else STAND, lean=.1 if gun else 0, hands=N2, wpn=rest)), i
        if i < 56: return soldier(u, dict(gait((i - 8) % 6, lean=LEAN if gun else .30), hands=N2, wpn=RUN if gun else SHOU)), (i - 8) // 6
        i += 16                                                          # cac khung sau giu cach danh so cu (di bo 8 khung)
        if i < 120:
            k = (i - 72) % 6; W = [rest, AIM, AIM, RECO, AIM, AIM] if gun else [SHOU, SHOF, SHOF, SHOR, SHOF, SHOF]
            return soldier(u, dict(hip=13.2, feet=[(3.2, 2.4, 0), (-3.4, -2.4, 0)], lean=[.05, .12, .12, .02, .08, .1][k], hands=N2, wpn=W[k], flash=k == 2)), (i - 72) // 6
        if i < 132:
            k = i - 120; a = np.sin(np.pi * k / 11); P = dict(hip=13.5 if gun else 14.2, feet=WIDE if gun else STAND, lean=.1 if gun else 0, hands=N2, wpn=rest, look=.75 * np.sin(2 * np.pi * k / 12), nod=.1 * a)
            if gun and 3 <= k <= 8: P['hands'] = [V(1.8, 3.6, 27), None]
            return soldier(u, P), 4
        if i < 144: return die(u, i - 132, lambda a: soldier(u, dict(hip=14.2 - 3.5 * a, feet=STAND, lean=.35 * a, hands=N2, wpn=rest))), 4
        k = i - 144; h = np.sin(np.pi * k / 7)
        W = carbine((2.4, -3.4, 5 + 11 * h), (1 - .7 * h, .42 * (1 - h), -.42 + 1.4 * h)) if gun else launcher((1.2 + 1.5 * h, -3.6, 11.2 + 4 * h), (1 - .4 * h, 0, .07 + h))
        return soldier(u, dict(hip=13.5 if gun else 14.2, feet=WIDE if gun else STAND, hands=[V(1, 5, 19 + 11 * h) if gun and h > .3 else None, None], wpn=W)), 4
    def slung(f, P):                                                     # vac ong coi sau lung
        f.cap((-3.6, 4.2, 2.6), (-3.0, -3.6, 14.2), 1.2, 'olive'); f.cap((-3.05, -3.0, 13.3), (-2.95, -4.2, 15), 1.45, 'gun'); f.cap((-3.25, -.6, 9.6), (-3.2, -1.3, 10.7), 1.4, 'team')
        f.cap((-5.6, -3.6, 3), (-5.6, -3.2, 10.5), .55, 'steel'); return {}
    def gunner(**k):
        t = {q: k.pop(q) for q in ('tip', 'smoke', 'flash') if q in k}; rd = k.pop('round', None); f = soldier(u, kneel(**k)); q = mortar(f, **t)
        if rd is not None: f.cap(rd - V(0, 0, 1.2), rd + V(0, 0, .8), .85, 'brass', .5, raw=True); f.cap(rd - V(0, 0, 2), rd - V(0, 0, 1.4), .55, 'gun', raw=True)
        return f
    if i < 8: return gunner(), i
    if i < 56:
        k = (i - 8) % 6; a = np.pi * k / 3
        return soldier(u, dict(gait(k, .95), hands=[V(4.5 - 4 * np.cos(a), 4.2, 16 - 1.5 * np.cos(a)), V(4.5 + 4 * np.cos(a), -4.2, 16 + 1.5 * np.cos(a))], wpn=slung)), (i - 8) // 6
    i += 16
    if i < 200:
        k = (i - 72) % 16; D = {}
        if 2 <= k <= 4: z = (0, 0, 0, 4, 8)[k]; r = V(5.5 + k * .8, 1.2, 9.5 + z); D = dict(hands=[r, V(5.2, -2.2, 9)], round=r + V(0, 0, 1.4), hip=8.6 + .5 * (k - 1), lean=.15)
        elif 5 <= k <= 7: r = V(10.4, .6, 19.4 - .9 * (k - 5)); D = dict(hands=[r, V(7.4, -1.2, 8)], round=r + V(.3, -.4, .3), hip=10.4, lean=.3)
        elif 8 <= k <= 13:
            s = min(1, (k - 7) / 2) if k < 12 else .5; D = dict(hands=[V(1.2, 3.4, 17 - 1.5 * s), V(1.2, -3.4, 17 - 1.5 * s)], hip=8.6 - 1.2 * s, lean=.12 + .3 * s, nod=.35 * s)
            if k == 10: D['flash'] = 1
            if k > 10: D['smoke'] = (k - 10) * 1.3
        return gunner(**D), (i - 72) // 16
    if i < 212:
        k = i - 200; D = dict(look=.8 * np.sin(2 * np.pi * k / 12))
        if 3 <= k <= 8: D['hands'] = [V(5.4, 2.2, 8), V(2.4, -2.6, 20.6)]      # che mat nhin xa
        return gunner(**D), 4
    if i < 224:
        k = i - 212; f = die(u, k, lambda a: soldier(u, kneel(lean=.12 + .3 * a, hip=8.6 - 1.5 * a)), low=True); mortar(f, tip=min(1.2, .2 * k) if k > 1 else 0); return f, 4
    k = i - 224; h = np.sin(np.pi * k / 7); return gunner(hands=[V(5.4, 2.2, 8), V(1 - h, -4.5, 12 + 13 * h)], hip=8.6 + .8 * h), 4

def medic(i):
    u = 'usmed'; st = lambda **k: soldier(u, dict(dict(hip=14.2, feet=STAND, hands=N2, wpn=PREST), **k))
    if i < 8: return st(), i
    if i < 56:                                                           # chay: tay trai xach tui, tay phai cam sung, danh tay nguoc chan
        k = (i - 8) % 6; a = np.cos(np.pi * k / 3)
        return soldier(u, dict(gait(k, lean=.34), hands=N2, swing=a, wpn=pistol((3.4 + 3.4 * a, -4.4, -.2 + 1.2 * abs(a)), (1, .2, -.35), (.8 - 2.6 * a, 5.5, 9.9 + BOB[k % 3])))), (i - 8) // 6
    if i < 104:
        k = (i - 56) % 6; W = [PLOW, PAIM, PAIM, PREC, PAIM, PLOW][k]
        return soldier(u, dict(hip=13.3, feet=[(3.0, 2.4, 0), (-3.2, -2.4, 0)], lean=[.08, .14, .14, .04, .1, .1][k], hands=N2, wpn=W, carry=0, flash=k == 2)), (i - 56) // 6
    if i < 128:                                                          # quy xuong, mo tui, lam viec, dung day
        k = i - 104; a = np.clip(min(k, 23 - k) / 5, 0, 1); a = a * a * (3 - 2 * a); w = np.sin(k * 1.15) * (a > .95); q = lambda x, y: V(*x) * (1 - a) + V(*y) * a
        def kit(f, P): medkit(f, q(KIT0, (8.6, .4, 1.9)), 1.2 * a, a > .95); return {}
        P = dict(hip=14.2 - 6.0 * a, hx=-1.8 * a, feet=[tuple(q(STAND[0], (3.4, 2.8, 0))), tuple(q(STAND[1], (-6.4, -2.0, .4)))], toe=[(1, .1, 0), (1 - .5 * a, 0, -a)], lean=.55 * a, nod=.3 * a,
                 hands=[q((.4, 5.6, 13.1), (7.4 + .8 * w, 1.8, 5.6 + 1.0 * w)), q((2.4, -4.8, 12.6), (7.4 - .8 * w, -1.2, 5.6 - 1.0 * w))], wpn=kit)
        return soldier(u, P), 3
    if i < 140:                                                          # nhin quanh, giu bo dam goi yeu cau tai thuong
        k = i - 128; h = np.clip(min(k, 11 - k) / 3, 0, 1); f = st(look=.7 * np.sin(2 * np.pi * k / 12), hands=[None, V(3.0, -4.7, 12.9) * (1 - h) + V(3.4, 1.0, 22.6) * h] if h else N2, wpn=(lambda f, P: (medkit(f, KIT0), {0: V(*KIT0) + V(0, 0, 2.5)})[1]) if h else PREST); return f, 4
    k = i - 140; h = np.sin(np.pi * k / 7); return st(hands=[None, V(3, -4.6, 13) * (1 - h) + V(1, -5, 31) * h], wpn=lambda f, P: (medkit(f, KIT0), {0: V(*KIT0) + V(0, 0, 2.5)})[1]), 4

def die(u, k, mk, low=False):
    f = mk(min(1, k / 3)); a = np.clip((k - 2) / 6, 0, 1) ** 1.6 * 1.45; R = rx(a); lift = 3.0 * np.sin(a) ** 2; sh = V(0, 13 * np.sin(a) * (.5 if low else 1), lift)
    f.c = [(R @ p + sh, R @ q + sh, r, r2, m) for p, q, r, r2, m in f.c]; f.b = [(R @ c + sh, h, R @ Q, rd, m) for c, h, Q, rd, m in f.b]; return f

# ---------- chet: 20 khung trung dan + 20 khung bi no hat vang, noi sau cac khung cu ----------
ND = 20
def move(f, R, piv, pos):
    """quay ca nguoi quanh piv, dat piv vao pos, nang len neu lun dat"""
    g = lambda p: R @ (p - piv) + pos
    f.c = [(g(a), g(b), r, q, m) for a, b, r, q, m in f.c]; f.b = [(g(c), h, R @ Q, rd, m) for c, h, Q, rd, m in f.b]
    low = min([min(a[2] - r, b[2] - q) for a, b, r, q, m in f.c] + [c[2] - np.abs(Q[2]) @ h for c, h, Q, rd, m in f.b]); up = V(0, 0, max(0, -low))
    f.c = [(a + up, b + up, r, q, m) for a, b, r, q, m in f.c]; f.b = [(c + up, h, Q, rd, m) for c, h, Q, rd, m in f.b]; return f

def gun_at(u, f, p, d):
    if u == 'usmtr': return
    if u == 'usmed': medkit(f, V(-p[0] * .8, -p[1] * .8, max(1.8, p[2] * .8 + .7)), 2.2 * p[1] / 9)
    (carbine if u == 'usrngr' else pistol if u == 'usmed' else launcher)(tuple(p), tuple(d))(f, dict(hip=0))

def burst(f, c, k, s=1.):
    """chop no 5 khung roi khoi"""
    c = np.asarray(c, float)
    if k < 5:
        for j in range(6): a = j * 1.05 + k; q = c + V(np.cos(a), np.sin(a), .5 + .3 * j) * (1.2 + 1.0 * k) * s; f.cap(q, q + V(0, 0, 1), (3.5 - .25 * k) * s, 'flash' if (k + j % 2) < 3 else 'orange', raw=True)
    elif k < 10:
        for j in range(3): q = c + V(j * 3 - 3, 0, 5 + 1.7 * (k - 4) + j); f.cap(q, q + V(0, 0, 1), 3.2 - .45 * (k - 5), 'dusk', raw=True)

def death(u, k, blast):
    hold = lambda a, b: float(np.clip((k - a) / (b - a), 0, 1)); mort = u == 'usmtr'
    if not blast and not mort:
        jolt = [0, .3, .1, .36, .15][k] if k < 5 else .1; b = hold(4, 9); fwd = u in ('usthnt', 'usmed'); a = hold(6, 12) ** 1.7
        W = (READY if u == 'usrngr' else PREST if u == 'usmed' else SHOU) if k < 5 else None                 # ngua ra (Ranger) hoac guc toi (Tank Hunter)
        hd = N2 if W else [V(2 + 2 * b, 5 + 3.5 * a, 20 - 3 * b + 4 * a), V(1.5, -5 - 3 * a, 19 - 4 * b + 5 * a)]
        P = dict(hip=14.2 - (5.2 if fwd else 3.6) * b * (1 - .75 * a), feet=[(.9 + 1.2 * b, 2.2 + a, 0), (-1.1 - (2.6 if fwd else 0) * b, -2.2 - a, 0)], lean=(.35 * b if fwd else -jolt - .12 * b) * (1 - a), hands=hd, nod=(.5 if fwd else -.3) * b, look=.5 * a, wpn=W)
        f = soldier(u, P); bounce = 1.1 * abs(np.sin(np.pi * hold(12, 15))) if 12 < k < 15 else 0
        f = move(f, ry((1.5 if fwd else -1.5) * a), V(0, 0, 0), V(-3 * a if fwd else 4 * a, 0, bounce)) if a else f
        if not W: g = hold(5, 10); gun_at(u, f, (4 + 2 * g, -4 - 9 * g, 18 * (1 - g * g) + 1.1), unit(V(1, .5 - 1.6 * g, -.4 * (1 - g))))
        return f, 3 if fwd else 5
    if not blast:                                                                 # Mortarman: guc xuong ben cot coi
        b, a = hold(1, 6), hold(5, 11) ** 1.6
        f = soldier(u, kneel(hip=8.6 - 2 * b, lean=.12 + .55 * b * (1 - a), nod=.5 * b, look=.4 * a, hands=[V(5.4, 2.2 + 3 * a, 8), V(3, -3 - 4 * a, 8 + 2 * a)]))
        if a: f = move(f, rx(1.42 * a), V(0, 0, 0), V(-2 * a, 6 * a, 0))
        mortar(f, tip=min(1.25, max(0, k - 7) * .3)); return f, 3
    T = 11; s = min(k / T, 1); z = 7.5 * 4 * s * (1 - s); b2 = 2.6 * np.sin(np.pi * hold(T, T + 4)) if T < k < T + 4 else 0; fl = np.sin(k * 1.25) * (1 - s)
    dirx = {'usrngr': -1, 'usthnt': 1, 'usmtr': -1, 'usmed': -1}[u]; ang = dirx * (1.5 if u != 'usthnt' else 1.5) * s ** .8 + dirx * .5 * np.sin(np.pi * s)
    P = dict(hip=13.4, feet=[(3.5 * (1 - s) + 1.5 + 2 * fl, 3 + 1.5 * s, 1.6 * (1 - s)), (-3 * (1 - s) - .8 - 2 * fl, -3 - 1.5 * s, 1.2 * (1 - s))], lean=-.2 * dirx * (1 - s), hands=[V(1 + 2 * fl, 8.2, 24 - 2 * s + 2 * fl), V(1 - 2 * fl, -8.2, 22 + 2 * s - 2 * fl)], look=.5 * s)
    f = move(soldier(u, P), rz(.5 * s) @ ry(ang), V(0, 0, 13.4), V(9 * dirx * s, 0, 13.4 * (1 - s) + 2.6 * s + z + b2))
    g = min(1, k / 14); gun_at(u, f, (7 * g + 2, 12 * g * (1 if u == 'usrngr' else -1), 18 * (1 - g) + 60 * g * (1 - g) * .5 + 1.2), unit(V(np.cos(k * .9 * (g < 1) + .6), np.sin(k * .9 * (g < 1) + .6), .7 * np.sin(k) * (g < 1))))
    if mort: mortar(f, tip=min(1.25, .16 * k) if k else 0)
    burst(f, (3 * -dirx if not mort else 5, 0, 3), k, 1.25 if mort else 1.); return f, 3 if u != 'usthnt' else 5

def any_frame(u, i):
    n = COUNT[u] - 2 * ND; return compose(u, i) if i < n else death(u, (i - n) % ND, i - n >= ND)

# ---------- render ----------
EL = np.radians(30); FW = V(0, np.cos(EL), -np.sin(EL)); UP = V(0, np.sin(EL), np.cos(EL)); RT = V(1, 0, 0)
LIGHT = unit(V(-.55, -.5, 1.0))

def sdf(prims, p):
    best = np.full(len(p), 1e9); idx = np.zeros(len(p), int); n = 0
    for a, b, r, r2, _ in prims[0]:
        ab = b - a; t = np.clip(((p - a) @ ab) / (ab @ ab + 1e-9), 0, 1); d = np.linalg.norm(p - a - t[:, None] * ab, axis=1) - (r + (r2 - r) * t)
        m = d < best; best[m] = d[m]; idx[m] = n; n += 1
    for c, h, R, rd, _ in prims[1]:
        q = np.abs((p - c) @ R) - (h - rd); d = np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - rd
        m = d < best; best[m] = d[m]; idx[m] = n; n += 1
    return best, idx

def noise(p):
    q = p * .62; return np.sin(q[:, 0] * 1.7 + 1.3 * np.sin(q[:, 2] * 1.1 + 2)) + np.sin(q[:, 1] * 1.9 + q[:, 2] * 1.3 + 1) + np.sin(q[:, 2] * 2.1 - q[:, 0] * 1.1 + q[:, 1])

def render(u, i, gy):
    n = COUNT[u] - 2 * ND; k = (i - n) % ND if i >= n else 0; return render_fig(*any_frame(u, i), gy, max(0, k - ND + 4) * 4)

def render_fig(f, d, gy, fade=0):
    if getattr(f, 'reds', 0): MAT['red'] = (235, 22, 20)
    else: MAT['red'] = (205, 40, 36)
    Rz = rz(np.pi / 2 + d * np.pi / 4); inv = Rz.T
    P = ([(Rz @ a, Rz @ b, r, r2, m) for a, b, r, r2, m in f.c], [(Rz @ c, h, Rz @ R, rd, m) for c, h, R, rd, m in f.b])
    mats = [q[-1] for q in P[0]] + [q[-1] for q in P[1]]
    W, H = (X1 - X0) * SS, (Y1 - Y0) * SS; xs = (np.arange(W) + .5) / SS + X0 - 32; ys = gy - ((np.arange(H) + .5) / SS + Y0)
    sx, sy = np.meshgrid(xs, ys); o = sx.ravel()[:, None] * RT + sy.ravel()[:, None] * UP - FW * 45; n = len(o); t = np.zeros(n); live = np.arange(n); hit = np.full(n, -1)
    for _ in range(48):
        ds, ix = sdf(P, o[live] + t[live, None] * FW); g = ds < .04; hit[live[g]] = ix[g]; t[live] += ds; live = live[~g & (t[live] < 90)]
        if not len(live): break
    h = np.nonzero(hit >= 0)[0]; p = o[h] + t[h, None] * FW; e = .06; g = np.stack([sdf(P, p + e * v)[0] - sdf(P, p - e * v)[0] for v in np.eye(3)], 1); g /= np.linalg.norm(g, axis=1)[:, None] + 1e-9
    ao = np.clip(sdf(P, p + g * 1.3)[0] / 1.3, 0, 1); L = .50 + .62 * np.clip(g @ LIGHT, 0, 1) + .10 * g[:, 2]; L *= .62 + .38 * ao
    col = np.zeros((n, 3)); tm = np.zeros(n); base = np.zeros((len(h), 3)); nz = noise(p @ Rz)
    for j, m in enumerate(mats):
        s = hit[h] == j
        if not s.any(): continue
        if m in CAMO:
            c = np.array(CAMO[m], float); k = np.where(nz[s] > 1.05, 1, np.where(nz[s] < -1.15, 2, np.where(np.abs(nz[s] - .1) < .16, 3, 0))); base[s] = c[k]
        else: base[s] = MAT[m]
        if m in ('flash', 'smoke', 'lens'): L[s] = 1.05
    if hasattr(f, 'tint'): base = f.tint(p @ Rz, base)
    team = np.array([mats[j].startswith('team') for j in hit[h]]); col[h] = base * np.minimum(L, 1.25)[:, None]; tm[h] = team; Ls = np.zeros(n); Ls[h] = L
    A = lambda v: v.reshape(H // SS, SS, W // SS, SS, *v.shape[1:]).swapaxes(1, 2).reshape(H // SS, W // SS, SS * SS, *v.shape[1:])
    cov = A((hit >= 0).astype(float)); C = A(col); T = A(tm); D = A(np.where(hit >= 0, t, 0.)); LL = A(Ls)
    c = cov.sum(2); mask = c >= SS * SS * .45; cc = np.maximum(c, 1); wt = cov * (1 - T); rgb = (C * wt[..., None]).sum(2) / np.maximum(wt.sum(2), 1)[..., None]; tf = T.sum(2) / cc; dep = np.where(mask, D.sum(2) / cc, 1e3); lit = (LL * T).sum(2) / np.maximum(T.sum(2), 1)
    pad = np.pad(dep, 1, constant_values=1e3); nb = np.minimum.reduce([pad[1:-1, 2:], pad[1:-1, :-2], pad[2:, 1:-1], pad[:-2, 1:-1]]); edge = np.where(mask & (dep - nb > 2.2), .66, 1.)
    # tang tuong phan
    rgb = 255 * (np.clip(rgb, 0, 255) / 255) ** 1.32 * np.where(edge < 1, .55, 1.)[..., None]; rgb = np.clip((rgb - 60) * 1.18 + 62, 0, 255)      # tong tram, toi sau nhu sprite goc
    out = np.zeros((64, 64), np.uint8); sub = np.zeros(mask.shape, np.uint8); y, x = np.nonzero(mask)
    ok = np.append(OK, (200, 201, 202)) if getattr(f, 'reds', 0) else OK; sub[y, x] = ok[((rgb[y, x][:, None] - PAL[ok][None])**2 @ V(.3, .5, .2)).argmin(1)]
    q = mask & (tf > .5); sub[q] = (16 + np.clip(np.round((1.22 - lit[q] * edge[q]) * 16), 0, 14)).astype(np.uint8); out[Y0:Y1, X0:X1] = sub
    # bong
    sd = np.zeros((64 * 2, 64 * 2), bool); z = p[:, 2]; wx = p[:, 0] + z * .17; wy = p[:, 1] + z * .17
    px = ((wx + 32) * 2).astype(int); py = ((gy - wy * .5) * 2).astype(int); k = (px >= 0) & (px < 128) & (py >= 0) & (py < 128); sd[py[k], px[k]] = 1
    sh = (sd.reshape(64, 2, 64, 2).sum((1, 3)) >= 1); q = np.pad(sh, 1); c = q[1:-1, :-2] & q[1:-1, 2:] | q[:-2, 1:-1] & q[2:, 1:-1]; sh = (sh | c).astype(np.uint8); out[(out == 0) & (sh > 0)] = 12; sh[:] = 0        # bong den ve lien than, giong moi bo binh goc
    if fade: cut = B4[np.mgrid[:64, :64][0] % 4, np.mgrid[:64, :64][1] % 4] < fade; out[cut] = 0; sh[cut] = 0       # tan dan
    return out, sh

def write_shp(path, frames):
    n = len(frames); head = struct.pack('<4H', 0, 64, 64, n); off = 8 + 24 * n; tab = b''; data = b''
    for f in frames:
        ys, xs = np.nonzero(f)
        if not len(ys): tab += struct.pack('<4H4I', 0, 0, 0, 0, 0, 0, 0, 0); continue
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; b = b''
        for r in f[y0:y1, x0:x1]:
            l = bytearray(); i = 0
            while i < len(r):
                if r[i]: l.append(int(r[i])); i += 1
                else:
                    j = i
                    while j < len(r) and not r[j]: j += 1
                    l += bytes([0, j - i]); i = j
            b += struct.pack('<H', len(l) + 2) + bytes(l)
        data += b'\0' * (-(off + len(data)) % 8); tab += struct.pack('<4H4I', x0, y0, x1 - x0, y1 - y0, 3, 0, 0, off + len(data)); data += b
    open(path, 'wb').write(head + tab + data)

def job(a): return render(*a)
def setup(pj):
    global PAL, OK
    PAL = np.array(json.load(open(pj))['pal'], float); OK = np.array([i for i in range(32, 200) if not 192 <= i < 200] + [6])
B4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])
COUNT = dict(usrngr=176, usthnt=176, usmtr=256, usmed=188); GROUND = dict(usrngr=32, usthnt=32, usmtr=33, usmed=32)
if __name__ == '__main__':
    setup(sys.argv[1])
    for u in sys.argv[3:] or COUNT:
        with Pool() as pool: r = pool.map(job, [(u, i, GROUND[u]) for i in range(COUNT[u])], 4)
        a = [x for x, _ in r]; j = a[0].copy(); j[j == 12] = 0; a.append(j)                 # khung cuoi: dang nhay du, khong bong duoi chan
        write_shp(f'{sys.argv[2]}/{u}.shp', a + [b * 0 for b in a]); print(u, 2 * len(a), 'khung')
