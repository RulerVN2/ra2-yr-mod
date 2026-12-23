"""Dung hai bo binh rieng cua phe Xo Viet, mo khoa tu Commissariat (docs/SOVIET.md):
svvolt  Volt Trooper (Nga): giap thep day, hai cuon Tesla sau vai, thuong Tesla hai tay co vong dong va qua cau phong dien
svbrand Firebrand (Latin Union): ao choang chong chay, mat na phong doc, hai binh nhien lieu, sung phun lua co moi lua luon chay
Chay: python3 tools/make_soviet_troops.py <palette.json> <thu_muc_ra> [draft]
Khung: dung 0, chay 8 (6x8), ban 56 (8x8), nhin quanh 120 (14), dong tac rieng 134 (14), an mung 148 (8), chet 156 va 176 (20), nhay du 196.
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_infantry as M
from make_infantry import V, unit, rx, ry, rz, ik, frame_of, Fig, gait

M.MAT.update(steel1=(116, 118, 122), steel2=(74, 76, 82), suit=(48, 46, 46), brass1=(206, 160, 66), brass2=(140, 100, 40), arc=(84, 252, 252), arc2=(0, 176, 176), core=(252, 252, 252), cer=(150, 142, 124),
             coat=(150, 136, 92), coat2=(86, 84, 72), strap=(92, 58, 34), tank=(176, 176, 170), tank2=(92, 92, 92), hot=(255, 176, 48), hot2=(236, 96, 24), eye=(236, 178, 70))
GS = 1.12

def lance(p, d, hot=0, flash=0):
    """thuong Tesla: than vuong, ba dia su, vong dong, qua cau dien o dau"""
    def w(f, P):
        R = frame_of(V(*d)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']); g = lambda *q: R @ (V(*q) * GS) + o
        def bx(c, h, m, rd=.15): f.box(g(*c), np.array(h) * GS, m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R, *f.b[-1][3:])
        c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * GS, m, None if r2 is None else r2 * GS, raw=True)
        bx((-3.6, 0, -.3), (1.2, .8, 1.5), 'steel2', .3); bx((-.2, 0, 0), (2.6, 1.15, 1.45), 'steel1', .3); bx((-.2, 0, 1.5), (1.5, .6, .35), 'brass1')
        bx((.6, 0, -2.0), (.8, .7, 1.0), 'suit'); c((2.2, 0, 0), (8.6, 0, 0), .8, 'steel2')
        for x in (3.2, 5.4, 7.6): c((x - .1, 0, 0), (x + .1, 0, 0), 1.8 - .12 * (x - 3), 'arc2' if hot and x > 4 else 'cer')
        for x in (4.3, 6.5): c((x - .1, 0, 0), (x + .1, 0, 0), 1.05, 'steel2')
        c((9.6, 0, 0), (9.7, 0, 0), 1.45 + .35 * flash, 'core' if hot else 'arc'); c((8.5, 0, 0), (8.8, 0, 0), 1.1, 'brass1')
        if flash: c((10.8, 0, .2), (12.4, 0, -.2), 1.1, 'core', .4); c((10.4, .9, 1.0), (11.6, 1.6, 1.9), .6, 'arc', .25); c((10.4, -.9, -1.0), (11.6, -1.6, -1.7), .6, 'arc', .25)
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

def trooper(kind, P):
    f = Fig(); f.glow = 1; hot = P.get('hot', 0); volt = kind == 'svvolt'; hip = V(P.get('hx', 0), 0, P['hip'])
    cl, a1, a2 = ('suit', 'steel1', 'steel2') if volt else ('coat', 'coat2', 'strap')
    for i, s in ((0, 1), (1, -1)):
        h = hip + V(0, 2.1 * s, 0); ft = V(*P['feet'][i]); ank = ft + V(0, 0, 1.8); kn, an = ik(h, ank, 6.7, 6.7, P.get('pole', V(1, .12 * s, .15)))
        d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0]); q = lambda t: h * (1 - t) + kn * t; f.cap(h, kn, 2.15, cl, 1.75)
        if volt:                                                        # dui, ong chan boc thep, giay de tu
            f.cap(q(.15) + fw * .5 + V(0, .5 * s, 0), q(.75) + fw * .5 + V(0, .4 * s, 0), 2.25, a1, 1.95); f.cap(kn + d * 1.4 + fw * .3, an - d * .2, 1.95, a1, 2.25); f.cap(an - d * 1.0, an - d * .8, 2.4, 'steel2')
        else:                                                           # ong quan phong, xa cap da
            f.cap(kn, an - d * 1.2, 1.8, cl, 1.7); f.cap(kn + d * 2.8, an, 1.75, 'strap', 1.55)
        f.cap(kn + fw * 1.0 - d * .6, kn + fw * 1.0 + d * .9, 1.6, 'team', 1.4)
        t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); f.cap(an - V(0, 0, .5), an + unit(t) * 2.4 - V(0, 0, .6), 1.6 if volt else 1.35, a2 if volt else 'suit', 1.4 if volt else 1.15)
    f.cap(hip + V(0, -1.4, .3), hip + V(0, 1.4, .3), 2.4, cl)
    f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip; cp = lambda a, b, r, m, r2=None: f.cap(a, b, r, m, r2)
    f.cap((0, 0, 3), (0, 0, 5.6), 2.8, cl, 3.1)
    if volt:
        f.cap((0, -.5, 1.4), (0, .5, 1.4), 2.95, 'brass2'); f.box((2.9, 0, 1.4), (.5, 1.2, .9), 'steel1', .2)
        f.box((1.1, 0, 7.0), (2.6, 3.4, 2.5), 'steel1', 1.0); f.box((3.55, 0, 7.6), (.35, .95, .95), 'arc' if hot else 'arc2', .3); f.box((1.6, 0, 4.0), (1.7, 2.2, .8), 'steel2', .4)
        f.box((-1.5, 0, 6.9), (1.7, 3.3, 2.6), 'steel2', .7); f.cap((.2, 0, 9.4), (.2, 0, 10.0), 3.0, 'team', 2.6)                                 # co giap mau phe
        f.box((-4.4, 0, 6.2), (1.6, 3.0, 2.9), 'steel2', .5); f.box((-6.0, 0, 6.0), (.35, 2.0, 1.5), 'team', .2)
        for y in (-2.5, 2.5):                                           # hai cuon Tesla: loi su, vong dong, cau dien
            t = lambda u: (-4.4 - .10 * u, y * (1 + .035 * u), 8.6 + u); cp(t(0), t(5.2), .75, 'cer')
            for u in (.6, 2.2, 3.8): cp(t(u), t(u + .3), 1.5 - .12 * u, 'brass1')
            cp(t(6.0), t(6.1), 1.35, 'core' if hot else 'arc')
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
    if volt:                                                            # mu thep kin, khe nhin xanh, gan do
        f.cap((0, 0, 2.3), (-.1, 0, 3.8), 2.55, 'steel1', 2.6); f.box((1.9, 0, 1.6), (1.1, 1.5, 1.1), 'steel2', .4); f.box((2.05, 0, 3.4), (.85, 2.0, .55), 'arc', .2)
        f.box((1.9, 0, 4.5), (1.0, 2.2, .45), 'steel2', .2); f.box((-.2, 0, 6.2), (2.2, .6, .6), 'team', .25)
        for y in (-2.5, 2.5): f.cap((-.1, y, 2.9), (-.1, y * 1.1, 2.9), 1.05, 'brass1')
    else:                                                               # mu sat, mat na hai mat kinh, hop loc
        f.cap((0, 0, 2.2), (0, 0, 3.2), 2.3, 'strap'); f.cap((-.2, 0, 4.0), (-.2, 0, 4.7), 2.65, 'coat2', 2.35); f.cap((-.1, 0, 3.75), (-.1, 0, 3.85), 2.95, 'coat2'); f.box((2.35, 0, 4.9), (.35, .6, .6), 'team', .15)
        for y in (-1.05, 1.05): f.cap((1.9, y, 2.75), (2.4, y, 2.75), .85, 'eye')
        f.cap((2.0, 0, 1.2), (3.1, 0, .7), 1.05, 'tank2'); f.cap((3.1, 0, .7), (3.3, 0, .6), 1.15, 'tank')
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):
        sh = f.at((0, 4.2 * s, 8.4)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 5.0, 5.0, V(-.25, .6 * s, -1)); f.cap(sh, el, 1.75, cl, 1.5, raw=True); q = lambda t: el * (1 - t) + h2 * t; o = V(0, .55 * s, .4)
        f.cap(q(0), q(.75), 1.8 if volt else 1.45, a1 if volt else cl, 1.75 if volt else 1.4, raw=True); f.cap(q(.8), h2 + unit(h2 - el) * .5, 1.25, a2 if volt else 'strap', raw=True)
        if volt: f.cap(q(.45), q(.52), 2.0, 'brass1', raw=True); f.cap(sh + o + V(0, 0, .4), sh * .6 + el * .4 + o, 2.6, 'team', 2.25, raw=True); f.cap(sh + o + V(0, .1 * s, 1.6), sh + o + V(0, .6 * s, 1.6), 1.95, 'steel1', raw=True)
        else: f.cap(sh + o * .6, sh * .55 + el * .45 + o * .6, 2.0, 'coat', 1.75, raw=True); f.cap(sh * .5 + el * .5, sh * .3 + el * .7, 1.85, 'team', raw=True)
    return f

N2 = [None, None]; STAND = [(1.9, 2.8, 0), (-2.0, -2.8, 0)]; BRACE = [(3.8, 2.8, 0), (-4.0, -2.8, 0)]
def compose(u, i):
    G = lance if u == 'svvolt' else torch; T = lambda P: trooper(u, P); HOLD = G((4.4, -1.6, 4.6), (1, .30, -.30)); RUN = G((4.8, -1.0, 4.6), (1, .36, -.16)); st = lambda **k: T(dict(dict(hip=13.9, feet=STAND, lean=.06, hands=N2, wpn=HOLD), **k))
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
    M.setup(sys.argv[1]); M.OK = np.append(M.OK, (2, 9, 15)); dr = len(sys.argv) > 3; J = [(u, i) for u in ('svvolt', 'svbrand') for i in range(197) if not dr or i in DRAFT]
    with Pool() as p: A = p.map(job, J, 4)
    for u in ('svvolt', 'svbrand'):
        D = {i: a for (v, i), a in zip(J, A) if v == u}; F = [D.get(i, D[0]) for i in range(197)]; M.write_shp(f'{sys.argv[2]}/{u}.shp', F + [b * 0 for b in F]); print(u, len(F))
