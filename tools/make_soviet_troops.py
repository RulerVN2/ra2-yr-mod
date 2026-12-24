"""Dung ba bo binh rieng cua phe Xo Viet, mo khoa tu Commissariat (docs/SOVIET.md):
svvolt  Volt Trooper (Nga): mu tron mau phe co khe nhin sang, giap nguc va giay thep sang tren do lot o liu, hai cuon Tesla ngan sau vai, cap dien vong tu may phat sang thuong Tesla hai chau
svflmt  Flame Trooper (Nga va Eastern Bastion): ao choang chong chay, mat na phong doc, mu sat, hai binh nhien lieu sang, sung phun lua dai
svbrand Firebrand (Latin Union): du kich mu noi mau phe, tay tran, khan che mat, mot thung napalm tron tren lung, sung phun lua ngan co hop nhien lieu
Chay: python3 tools/make_soviet_troops.py <palette.json> <thu_muc_ra> [draft] [ten ...]
Khung: dung 0, chay 8 (6x8), ban 56 (8x8), nhin quanh 120 (14), dong tac rieng 134 (14), an mung 148 (8), chet 156 va 176 (20), nhay du 196.
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_infantry as M
from make_infantry import V, unit, rx, ry, rz, ik, frame_of, Fig, gait

M.MAT.update(steel1=(172, 172, 178), steel2=(110, 110, 118), boot=(220, 222, 230), suit=(48, 46, 46), oliv=(128, 122, 74), volt1=(190, 190, 255), volt2=(130, 134, 250), dark=(62, 62, 70),
             jgl=(116, 124, 78), jgl2=(150, 150, 104), skn=(240, 188, 148), nap=(226, 142, 44), nap2=(150, 84, 30), blk=(58, 54, 52), brass1=(206, 160, 66), brass2=(140, 100, 40), arc=(84, 252, 252), arc2=(0, 176, 176), core=(252, 252, 252), cer=(150, 142, 124),
             coat=(150, 136, 92), coat2=(86, 84, 72), strap=(92, 58, 34), tank=(226, 226, 220), tank2=(92, 92, 92), hot=(255, 176, 48), hot2=(236, 96, 24), eye=(236, 178, 70))
GS = 1.12

def lance(p, d, hot=0, flash=0):
    """thuong Tesla: bao thep, hai dia su, hai chau dong dien chia ra truoc, cap dien vong ve may phat sau lung"""
    def w(f, P):
        R = frame_of(V(*d)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']); g = lambda *q: R @ (V(*q) * GS) + o
        def bx(c, h, m, rd=.15): f.box(g(*c), np.array(h) * GS, m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R, *f.b[-1][3:])
        c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * GS, m, None if r2 is None else r2 * GS, raw=True)
        bx((-3.4, 0, -.3), (1.3, .8, 1.4), 'dark', .3); bx((-.2, 0, 0), (2.5, 1.2, 1.45), 'dark', .3); bx((-.2, 0, 1.6), (1.6, .7, .45), 'brass1'); bx((.6, 0, -2.0), (.8, .7, 1.0), 'dark'); c((2.2, 0, 0), (5.6, 0, 0), .85, 'dark')
        for x in (3.2, 5.2): c((x - .1, 0, 0), (x + .1, 0, 0), 1.65, 'volt2' if hot else 'brass1')
        for z in (-1.0, 1.0): c((5.6, 0, z), (10.4, 0, z * .9), .75, 'volt1' if not hot else 'core')
        c((6.4, 0, 0), (9.4, 0, 0), .5, 'core' if hot else 'volt2')
        if flash:                                                       # chum tia sao o dau thuong
            c((10.8, 0, 0), (12.0, 0, 0), 1.7, 'core', 1.1)
            for y, z, l in ((0, 0, 7), (.9, .5, 4.6), (-.9, .6, 4.4), (.3, -1, 4.2), (-.2, 1.1, 4.4)): c((11.2, y, z), (11.2 + l, y * 3.4, z * 3.4), .75, 'volt1' if l < 6 else 'core', .15)
        a, b = g(-2.6, 0, .6), f.at((-4.6, -3.0, 4.4)); m = (a + b) / 2 + V(-1.6, -4.2, -2.2)                      # cap dien: ba doan cong, vong thap ben hong
        n1, n2 = (a * .72 + b * .28) * .4 + m * .6, (a * .28 + b * .72) * .4 + m * .6
        for u, v in ((a, n1), (n1, n2), (n2, b)): f.cap(tuple(u), tuple(v), .7, 'dark', raw=True)
        return {1: g(-1.0, 0, -1.5), 0: g(3.2, .5, -1.7)}
    return w

def torch(p, d, hot=0, flash=0):
    """sung phun lua: hai ong, tay cam go, vo tan nhiet dau nong, moi lua; ong dan mem noi ve binh sau lung"""
    def w(f, P):
        R = frame_of(V(*d)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']); g = lambda *q: R @ (V(*q) * GS) + o
        def bx(c, h, m, rd=.15): f.box(g(*c), np.array(h) * GS, m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R, *f.b[-1][3:])
        c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * GS, m, None if r2 is None else r2 * GS, raw=True)
        bx((-2.6, 0, -.5), (1.5, .7, 1.1), 'strap', .3); bx((0, 0, 0), (1.7, .95, 1.2), 'tank2', .25); bx((.3, 0, -1.9), (.7, .65, 1.0), 'strap')
        c((1.4, 0, .55), (9.0, 0, .55), .72, 'tank'); c((1.4, 0, -.85), (7.6, 0, -.85), .5, 'brass1'); bx((3.4, 0, -1.5), (1.1, .75, .7), 'strap', .3)
        c((7.6, 0, .55), (10.6, 0, .55), 1.25, 'tank2', 1.45)
        for x in (8.4, 9.5): c((x - .1, 0, .55), (x + .1, 0, .55), 1.55, 'steel1')
        c((10.9, 0, -.5), (11.5, 0, -.1), .62, 'hot', .3)
        if flash: c((11.2, 0, .6), (13.6, 0, .8), 1.5, 'core', 1.0); c((13.2, 0, .8), (15.4, 0, 1.4), 1.9, 'hot', .8); c((12.6, 0, .2), (14.8, .5, -.4), 1.2, 'hot2', .5)
        a, b = g(-1.2, 0, .9), V(-4.2, -2.2, P['hip'] + 3.2); m = (a + b) / 2 + V(-.5, -2.6, -1.2)              # ong dan: hai doan cong
        f.cap(tuple(a), tuple(m), .5, 'suit', raw=True); f.cap(tuple(m), tuple(b), .5, 'suit', raw=True)
        return {1: g(-.6, 0, -1.4), 0: g(3.4, .5, -1.8)}
    return w

def burner(p, d, hot=0, flash=0):
    """sung phun napalm ngan: hop nhien lieu tron duoi than, long thep dau nong, moi lua lon"""
    def w(f, P):
        R = frame_of(V(*d)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']); g = lambda *q: R @ (V(*q) * GS) + o
        def bx(c, h, m, rd=.15): f.box(g(*c), np.array(h) * GS, m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R, *f.b[-1][3:])
        c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * GS, m, None if r2 is None else r2 * GS, raw=True)
        bx((-.6, 0, 0), (2.4, .95, 1.1), 'blk', .3); bx((-1.6, 0, -1.8), (.6, .6, 1.0), 'strap'); c((1.8, -.9, -1.5), (1.8, .9, -1.5), 1.5, 'nap')
        c((1.6, 0, .3), (6.4, 0, .3), .85, 'tank'); c((6.2, 0, .3), (8.0, 0, .3), 1.35, 'blk', 1.6); c((8.1, 0, .3), (8.2, 0, .3), 1.75, 'steel2'); c((8.6, 0, .2), (9.4, 0, .6), .85, 'hot', .35)
        if flash: c((9.0, 0, .3), (11.8, 0, .5), 1.7, 'core', 1.3); c((11.4, 0, .5), (14.4, 0, 1.5), 2.3, 'hot', .8); c((10.6, 0, 0), (13.6, .8, -.6), 1.5, 'hot2', .5)
        a, b = g(-1.4, 0, .6), f.at((-4.0, -2.2, 4.4)); m = (a + b) / 2 + V(-.6, -2.4, -1.4); f.cap(tuple(a), tuple(m), .55, 'blk', raw=True); f.cap(tuple(m), tuple(b), .55, 'blk', raw=True)
        return {1: g(-1.4, 0, -1.4), 0: g(2.6, .9, -1.2)}
    return w

def trooper(kind, P):
    f = Fig(); f.glow = 1; hot = P.get('hot', 0); volt = kind == 'svvolt'; lat = kind == 'svbrand'; hip = V(P.get('hx', 0), 0, P['hip'])
    cl, a1, a2 = ('oliv', 'steel1', 'steel2') if volt else ('jgl', 'jgl2', 'blk') if lat else ('coat', 'coat2', 'strap')
    for i, s in ((0, 1), (1, -1)):
        h = hip + V(0, 2.1 * s, 0); ft = V(*P['feet'][i]); ank = ft + V(0, 0, 1.8); kn, an = ik(h, ank, 6.7, 6.7, P.get('pole', V(1, .12 * s, .15)))
        d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0]); q = lambda t: h * (1 - t) + kn * t; f.cap(h, kn, 2.15, cl, 1.75)
        if volt:                                                        # dui, ong chan boc thep, giay de tu
            f.cap(kn, an, 1.75, cl); f.cap(kn + d * 2.2 + fw * .3, an - d * .2, 1.8, 'boot', 2.15); f.cap(kn + d * 1.9, kn + d * 2.1, 1.95, a2)
        elif lat:                                                       # ong quan nhet vao giay cao co
            f.cap(kn, an - d * 2.4, 1.85, cl, 1.95); f.cap(an - d * 2.0, an, 1.7, 'blk', 1.55)
        else:                                                           # ong quan phong, xa cap da
            f.cap(kn, an - d * 1.2, 1.8, cl, 1.7); f.cap(kn + d * 2.8, an, 1.75, 'strap', 1.55)
        f.cap(kn + fw * 1.0 - d * .6, kn + fw * 1.0 + d * .9, 1.6, a2 if volt else 'jgl2' if lat else 'team', 1.4)
        t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); f.cap(an - V(0, 0, .5), an + unit(t) * 2.4 - V(0, 0, .6), 1.75 if volt else 1.35, 'boot' if volt else 'suit', 1.4 if volt else 1.15)
    f.cap(hip + V(0, -1.4, .3), hip + V(0, 1.4, .3), 2.4, cl)
    f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip; cp = lambda a, b, r, m, r2=None: f.cap(a, b, r, m, r2)
    f.cap((0, 0, 3), (0, 0, 5.6), 2.8, cl, 3.1)
    if volt:
        f.cap((0, -.5, 1.4), (0, .5, 1.4), 2.95, 'dark'); f.box((2.9, 0, 1.4), (.5, 1.1, .9), 'brass1', .2)
        f.box((1.1, 0, 7.2), (2.5, 3.2, 2.3), 'steel1', 1.0); f.box((3.45, 0, 7.4), (.35, .9, .9), 'core' if hot else 'volt1', .3); f.box((1.5, 0, 4.2), (1.7, 2.3, .9), 'steel2', .4)
        f.box((-1.5, 0, 6.9), (1.7, 3.2, 2.6), 'steel2', .7)
        f.box((-4.3, 0, 5.8), (1.5, 2.8, 2.7), 'steel1', .5); f.box((-5.8, 0, 5.8), (.35, 1.7, 1.5), 'team', .2); f.box((-4.3, 0, 8.6), (1.2, 2.4, .4), 'dark', .2)
        for y in (-2.3, 2.3):                                           # hai cuon Tesla ngan: loi su, hai vong dong, cau dien
            t = lambda u: (-4.3 - .10 * u, y * (1 + .05 * u), 8.6 + u); cp(t(0), t(3.4), .7, 'dark')
            for u in (.7, 2.2): cp(t(u), t(u + .3), 1.4 - .1 * u, 'brass1')
            cp(t(3.9), t(4.0), 1.3, 'core' if hot else 'volt1')
    elif lat:
        f.cap((0, -.4, 1.6), (0, .4, 1.6), 2.9, 'blk'); f.box((2.9, 0, 1.6), (.4, .9, .8), 'brass1', .2)
        f.box((.5, 0, 6.4), (2.4, 2.9, 2.9), 'jgl2', .9)                                                                   # ao ghi le, day dan cheo
        for u in np.linspace(0, 1, 6): f.box((3.0 - .2 * abs(u - .5), -2.4 + 4.8 * u, 8.6 - 5.4 * u), (.5, .55, .6), 'brass1', .15)
        f.box((2.6, 2.2, 3.4), (.7, 1.0, .9), 'strap', .2); f.box((2.4, -2.4, 3.3), (.7, .9, .9), 'strap', .2)
        cp((-4.6, 0, 4.4), (-4.7, 0, 8.4), 2.75, 'nap'); cp((-4.6, 0, 6.0), (-4.65, 0, 6.8), 2.95, 'team'); cp((-4.8, 0, 11.0), (-4.8, 0, 11.7), .8, 'blk'); f.box((-2.4, 0, 6.2), (.6, 2.6, 2.4), 'strap', .2)
        f.cap((.3, 0, 9.4), (.5, 0, 10.1), 2.5, 'team', 2.0); f.cap((-1.6, 1.0, 9.6), (-3.0, 2.6, 7.4), .9, 'team', .6)     # khan mau phe, hai duoi bay sau vai
    else:
        for y in (-1.4, 1.4): f.cap((.1, y, .9), (-.1, y * 1.5, -3.2), 2.35, 'coat', 2.5)                       # vat ao choang
        f.cap((0, -.4, 1.6), (0, .4, 1.6), 2.95, 'strap'); f.box((2.95, 0, 1.6), (.4, .9, .8), 'brass1', .2)
        f.box((.9, 0, 6.6), (2.5, 3.0, 2.8), 'coat', .9); f.box((-1.2, 0, 6.6), (1.7, 3.1, 2.7), 'coat', .8)
        for y in (-1.9, 1.9): f.box((3.25, y, 6.8), (.35, .55, 2.7), 'strap', .15)
        f.box((3.4, 0, 5.4), (.35, 1.2, .9), 'coat2', .2); f.cap((.2, 0, 9.3), (.2, 0, 9.9), 2.7, 'team', 2.3)
        for y in (-1.65, 1.65):                                         # hai binh nhien lieu, dai mau phe
            cp((-4.6, y, 3.4), (-4.8, y, 10.2), 1.75, 'tank'); cp((-4.7, y, 6.4), (-4.7, y, 7.6), 1.95, 'team'); cp((-4.8, y, 11.6), (-4.8, y, 12.4), .55, 'brass1')
        cp((-4.8, -1.6, 12.4), (-4.8, 1.6, 12.4), .5, 'brass1'); f.box((-3.2, 0, 6.4), (.5, 2.8, 2.6), 'strap', .2)
    nk = f.at((0, 0, 9.9)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4)
    f.cap((0, 0, 0), (0, 0, 1.4), 1.5, cl)
    if volt:                                                            # mu tron mau phe, vanh thep, khe nhin sang
        f.cap((-.1, 0, 3.2), (-.2, 0, 4.4), 2.75, 'team', 2.45); f.box((1.7, 0, 1.4), (1.1, 1.5, 1.0), 'steel1', .4); f.box((2.1, 0, 3.2), (.85, 2.0, .7), 'volt1' if not hot else 'core', .25); f.box((1.7, 0, 4.5), (1.1, 2.0, .4), 'steel1', .2)
        for y in (-2.5, 2.5): f.cap((-.1, y, 2.9), (-.1, y * 1.12, 2.9), 1.05, 'steel1')
        f.box((-1.4, 0, 5.8), (1.4, .4, .7), 'steel2', .2)
    elif lat:                                                           # mat tran tren khan che mieng, mu noi mau phe lech mot ben
        f.cap((0, 0, 2.2), (0, 0, 3.4), 2.15, 'skn'); f.cap((.35, 0, 1.3), (.35, 0, 1.6), 2.1, 'team'); f.cap((-.5, 0, 2.6), (-.5, 0, 3.4), 2.2, 'blk'); f.box((2.0, 0, 3.0), (.35, 1.4, .4), 'blk', .1)
        f.cap((-.2, .2, 4.6), (-.4, -.8, 4.9), 2.45, 'team', 2.1); f.cap((-.1, 0, 4.0), (-.1, 0, 4.1), 2.5, 'blk'); f.box((2.1, .9, 5.0), (.3, .5, .5), 'brass1', .1)
    else:                                                               # mu sat, mat na hai mat kinh, hop loc
        f.cap((0, 0, 2.2), (0, 0, 3.2), 2.3, 'strap'); f.cap((-.2, 0, 4.0), (-.2, 0, 4.7), 2.65, 'coat2', 2.35); f.cap((-.1, 0, 3.75), (-.1, 0, 3.85), 2.95, 'coat2'); f.box((2.35, 0, 4.9), (.35, .6, .6), 'team', .15)
        for y in (-1.05, 1.05): f.cap((1.9, y, 2.75), (2.4, y, 2.75), .85, 'eye')
        f.cap((2.0, 0, 1.2), (3.1, 0, .7), 1.05, 'tank2'); f.cap((3.1, 0, .7), (3.3, 0, .6), 1.15, 'tank')
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):
        sh = f.at((0, (3.9 if lat else 4.2) * s, 8.4)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 5.0, 5.0, V(-.25, .6 * s, -1)); f.cap(sh, el, 1.75, cl, 1.5, raw=True); q = lambda t: el * (1 - t) + h2 * t; o = V(0, .55 * s, .4)
        f.cap(q(0), q(.75), 1.75 if volt else 1.45, cl if volt else 'skn' if lat else cl, 1.6 if volt else 1.3, raw=True); f.cap(q(.8), h2 + unit(h2 - el) * .5, 1.75 if volt else 1.3, 'boot' if volt else 'blk' if lat else 'strap', raw=True)
        if volt: f.cap(sh + o + V(0, 0, .3), sh * .6 + el * .4 + o, 2.45, 'steel1', 2.05, raw=True); f.cap(sh * .45 + el * .55 + o * .5, sh * .4 + el * .6 + o * .5, 2.05, 'team', raw=True)
        elif lat: f.cap(sh + o * .3, sh * .6 + el * .4 + o * .3, 1.8, 'jgl', 1.65, raw=True); f.cap(sh * .35 + el * .65, sh * .3 + el * .7, 1.75, 'team', raw=True)
        else: f.cap(sh + o * .6, sh * .55 + el * .45 + o * .6, 2.0, 'coat', 1.75, raw=True); f.cap(sh * .5 + el * .5, sh * .3 + el * .7, 1.85, 'team', raw=True)
    return f

N2 = [None, None]; STAND = [(1.9, 2.8, 0), (-2.0, -2.8, 0)]; BRACE = [(3.8, 2.8, 0), (-4.0, -2.8, 0)]
def compose(u, i):
    G = dict(svvolt=lance, svflmt=torch, svbrand=burner)[u]; T = lambda P: trooper(u, P); HOLD = G((4.4, -1.6, 4.6), (1, .30, -.30)); RUN = G((4.8, -1.0, 4.6), (1, .36, -.16)); st = lambda **k: T(dict(dict(hip=13.9, feet=STAND, lean=.06, hands=N2, wpn=HOLD), **k))
    M.soldier = lambda _, P: T(P); M.READY = HOLD; M.STAND = STAND; M.gun_at = lambda _, f, p, d: G(tuple(V(*p) + V(0, 0, 1.2)), tuple(d))(f, dict(hip=0))
    if i < 8: return st(), i
    if i < 56: k = (i - 8) % 6; return T(dict(gait(k, .90, 1.9, .30), hands=N2, wpn=RUN)), (i - 8) // 6
    if i < 120:
        k = (i - 56) % 8; up = (.6, 1, 1, 1, 1, 1, .8, .4)[k]
        if u == 'svvolt':                                               # nap dien, phong, giat lui
            rc = (0, 0, 0, .5, 1, .5, .2, 0)[k]; w = G((4.4 + .4 * up - 1.2 * rc, -1.6, 4.6 + 2.6 * up + .3 * rc), (1, .30 * (1 - up) + .05, -.30 * (1 - up) + .05 * rc), hot=k in (2, 3, 4), flash=k == 3)
            return T(dict(hip=13.1, feet=BRACE, lean=.06 + .06 * up - .10 * rc, hands=N2, wpn=w, hot=k in (2, 3))), (i - 56) // 8
        sw = (0, -.08, -.04, .05, .10, .04, 0, 0)[k]                    # phun: ghi ngang hong, quet nhe
        return T(dict(hip=12.7, feet=BRACE, lean=.12 * up, twist=sw, hands=N2, wpn=G((4.8, -1.8, 4.6 + 1.0 * up), (1, .30 * (1 - up) + sw, -.30 * (1 - up) + .04 * up), flash=2 <= k <= 5))), (i - 56) // 8
    if i < 134: k = i - 120; return st(look=.8 * np.sin(2 * np.pi * k / 14), nod=.08 * np.sin(np.pi * k / 13)), 4
    if i < 148:                                                         # Volt: giong thuong dung dung, cuon dien nhay; Firebrand: nghieng sung xem moi lua
        k = i - 134; a = float(np.clip(min(k, 13 - k) / 4, 0, 1)); a = a * a * (3 - 2 * a); e = lambda x, y: tuple(V(*x) * (1 - a) + V(*y) * a)
        if u == 'svvolt': return st(wpn=G(e((4.4, -1.6, 4.6), (4.2, -3.4, 5.4)), e((1, .30, -.30), (.16, -.05, 1)), hot=a > .95 and k % 2), hot=a > .95 and k % 2, nod=-.12 * a), 4
        return st(wpn=G(e((4.4, -1.6, 4.6), (4.4, -2.0, 6.0)), e((1, .30, -.30), (.55, .55, .62)), flash=k == 7), nod=.22 * a, look=.2 * a), 4
    if i < 156: k = i - 148; h = np.sin(np.pi * k / 7); return st(wpn=G((4.4 - 1.6 * h, -1.6 - 1.6 * h, 4.6 + 7.5 * h), (1 - .75 * h, .30 * (1 - h), -.30 + 1.3 * h), hot=h > .8, flash=u != 'svvolt' and 2 < k < 5), hands=[V(1, 5.4, 18 + 11 * h) if h > .3 else None, None]), 4
    if i < 196: k = i - 156; return M.death('usrngr', k % 20, k >= 20)
    return st(), 4

def job(a):
    u, i = a; k = (i - 156) % 20 if 156 <= i < 196 else 0; f, d = compose(u, i); q, _ = M.render_fig(f, d, 33, max(0, k - 16) * 4)
    if i == 196: q[q == 12] = 0
    return q

DRAFT = [*range(8), *range(26, 32), *range(80, 88), 59, 107, 141, 152, 166, 188]
if __name__ == '__main__':
    M.setup(sys.argv[1]); M.OK = np.append(M.OK, (15, 192, 193, 251, 252)); dr = 'draft' in sys.argv; UN = [u for u in ('svvolt', 'svflmt', 'svbrand') if u in sys.argv or not any(x.startswith('sv') for x in sys.argv[3:])]; J = [(u, i) for u in UN for i in range(197) if not dr or i in DRAFT]
    with Pool() as p: A = p.map(job, J, 4)
    for u in UN:
        D = {i: a for (v, i), a in zip(J, A) if v == u}; F = [D.get(i, D[0]) for i in range(197)]; M.write_shp(f'{sys.argv[2]}/{u}.shp', F + [b * 0 for b in F]); print(u, len(F))
