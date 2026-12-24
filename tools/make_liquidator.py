"""Liquidator (svliq): ban nang cap cua Desolator, chi Eastern Bastion co (docs/SOVIET.md).
Giu dang cua Desolator: vac may phat phong xa tren vai phai, khi trien khai thi quy xuong cam may xuong dat. Rieng: do bao ho than, tap de chi va giap vai sang mau, mat na hai mat kinh xanh, lo phong xa sau lung co cua so sang.
Chay: python3 tools/make_liquidator.py <palette.json> <thu_muc_ra> [draft]
Khung: dung 0, chay 8 (6x8), ban 56 (8x8), nhin quanh 120 (14), do phong xa 134 (14), an mung 148 (8), chet 156 va 176 (20), nhay du 196, trien khai 197 (15), phat xa 212 (7), da trien khai 219, thu may 220 (8).
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_soviet_troops as T
from make_soviet_troops import M, V, unit, rx, ry, rz, ik, frame_of, Fig, gait, N2, STAND, BRACE

M.MAT.update(coal=(70, 72, 82), coal2=(44, 44, 50), lead=(196, 198, 206), lead2=(124, 126, 136), lime=(84, 252, 84), lime2=(112, 196, 52), lcore=(252, 252, 112), gm=(84, 86, 100)); GS = 1.1; NF = 228

def emitter(p, d, hot=0, flash=0):
    """may phat phong xa: than thep, ba vong coil, loi sang, loa thoat o dau; hot 0..1 lam loi sang dan"""
    def w(f, P):
        R = frame_of(V(*d), V(0, 0, 1) if abs(d[2]) < .9 else V(1, 0, 0)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']); g = lambda *q: R @ (V(*q) * GS) + o
        def bx(c, h, m, rd=.15): f.box(g(*c), np.array(h) * GS, m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R, *f.b[-1][3:])
        c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * GS, m, None if r2 is None else r2 * GS, raw=True); lit = 'lcore' if hot > .6 else 'lime'
        c((-5.4, 0, 0), (-4.2, 0, 0), 1.5, 'coal2', 1.75)
        if abs(d[2]) > .95:                                               # ba chan de khi da cam xuong
            for a in (.4, 2.5, 4.6): f.cap(g(-4.0, 0, 0), tuple(g(-6.2, 0, 0) + V(4.2 * np.cos(a), 4.2 * np.sin(a), 0)), .6, 'lead2', raw=True)
        bx((-1.6, 0, 0), (2.7, 1.5, 1.55), 'gm', .5); bx((-1.8, 0, 1.6), (1.6, .8, .5), 'team', .2); bx((-1.6, 1.5, 0), (1.3, .3, .7), lit, .15); bx((-1.6, -1.5, 0), (1.3, .3, .7), lit, .15)
        c((1.2, 0, 0), (7.4, 0, 0), 1.5, lit)
        for x in (1.5, 4.5): c((x - .2, 0, 0), (x + .2, 0, 0), 1.8, 'gm')
        for y in (-1.5, 1.5): c((1.2, y, -.8), (7.2, y, -.8), .45, 'coal2')
        c((7.3, 0, 0), (8.6, 0, 0), 1.6, 'lead2', 2.0); c((9.2, 0, 0), (9.6, 0, 0), 1.45, lit)
        if flash: c((9.8, 0, 0), (11.6, 0, 0), 1.9 * flash, 'lcore', 1.1 * flash); c((11.4, 0, 0), (13.6, 0, 0), 1.1 * flash, 'lime', .3)
        if not P.get('nohose'):
            a, b = g(-4.6, 0, -.6), f.at((-4.6, -1.6, 8.6)); m = (a + b) / 2 + V(-1.6, -.6, -1.2); f.cap(tuple(a), tuple(m), .55, 'coal2', raw=True); f.cap(tuple(m), tuple(b), .55, 'coal2', raw=True)
        return {1: g(1.0, .2, -1.9), 0: g(4.4, .6, -1.6)} if d[2] < .7 else {1: g(-1.4, -1.6, 0), 0: g(.4, 1.6, 0)}
    return w

def liq(P):
    f = Fig(); f.glow = 1; hot = P.get('hot', 0); hip = V(P.get('hx', 0), 0, P['hip']); lit = 'lcore' if hot > .6 else 'lime'
    for i, s in ((0, 1), (1, -1)):                                      # chan: do cao su, ong chi, giay nang
        h = hip + V(0, 2.1 * s, 0); ft = V(*P['feet'][i]); ank = ft + V(0, 0, 1.8); kn, an = ik(h, ank, 6.7, 6.7, P.get('pole', V(1, .12 * s, .15))); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0])
        f.cap(h, kn, 2.15, 'coal', 1.8); f.cap(kn, an, 1.75, 'coal'); f.cap(kn + d * 2.0 + fw * .3, an - d * .4, 1.75, 'lead', 2.05); f.cap(kn + d * 3.6, kn + d * 3.9, 2.0, 'coal2')
        f.cap(kn + fw * 1.0 - d * .6, kn + fw * 1.0 + d * .8, 1.6, 'team', 1.45); t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); f.cap(an - V(0, 0, .5), an + unit(t) * 2.4 - V(0, 0, .6), 1.7, 'coal2', 1.4)
    f.cap(hip + V(0, -1.4, .3), hip + V(0, 1.4, .3), 2.4, 'coal'); f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip; cp = f.cap
    if P['hip'] > 11: f.box((2.0, 0, -1.6), (.55, 1.9, 2.5), 'lead', .4); f.box((2.45, 0, -2.6), (.3, 1.9, .55), 'team', .15)       # vat tap de chi, soc mau phe
    cp((0, 0, 3), (0, 0, 5.6), 2.8, 'coal', 3.1); cp((0, -.5, 1.4), (0, .5, 1.4), 2.95, 'coal2'); f.box((2.95, 0, 1.4), (.4, 1.0, .8), 'lead2', .2)
    f.box((1.2, 0, 6.6), (2.4, 2.9, 2.7), 'lead', .9); f.box((3.5, 0, 7.4), (.35, 1.9, .75), 'team', .2); f.box((3.5, 0, 5.3), (.3, .8, .7), 'coal2', .2); f.box((-1.4, 0, 6.8), (1.7, 3.1, 2.6), 'coal', .8)
    f.box((-4.4, 0, 6.2), (1.7, 2.7, 3.3), 'lead2', .6); f.box((-6.1, 0, 5.6), (.35, 1.5, 1.7), lit, .3); f.box((-6.0, 0, 8.4), (.35, 1.9, .6), 'team', .2); f.box((-4.4, 0, 9.7), (1.2, 2.0, .4), 'coal2', .2)   # lo phong xa
    for y in (-2.9, 2.9): cp((-4.5, y, 3.8), (-4.5, y, 8.4), .85, 'lead')
    nk = f.at((0, 0, 9.9)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4); f.cap((0, 0, 0), (0, 0, 1.6), 2.3, 'coal', 2.2)
    f.cap((-.1, 0, 3.0), (-.3, 0, 4.2), 2.65, 'lead', 2.4); f.box((-.3, 0, 6.3), (1.9, .55, .5), 'team', .2); f.box((1.7, 0, 2.6), (1.0, 1.9, 1.3), 'coal2', .5)                                   # mu trum, dai mau phe tren dinh, mat na
    for y in (-1.0, 1.0): f.cap((2.55, y, 3.1), (2.85, y, 3.1), .85, lit)
    f.cap((2.4, 0, 1.3), (3.4, 0, .9), 1.0, 'lead2', 1.1); f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):
        sh = f.at((0, 4.1 * s, 8.4)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 5.0, 5.0, V(-.25, .6 * s, -1)); q = lambda t: el * (1 - t) + h2 * t; o = V(0, .55 * s, .4)
        cp(sh, el, 1.75, 'coal', 1.5, raw=True); cp(el, q(.75), 1.55, 'coal', 1.4, raw=True); cp(q(.35), q(.7), 1.75, 'lead', raw=True); cp(q(.85), h2 + unit(h2 - el) * .5, 1.45, 'coal2', raw=True)
        cp(sh + o, sh * .62 + el * .38 + o, 2.35, 'team', 2.0, raw=True); cp(sh * .55 + el * .45 + o * .7, sh * .5 + el * .5 + o * .7, 2.15, 'lead', raw=True)
    return f

U = lambda a: (lambda a: a * a * (3 - 2 * a))(float(np.clip(a, 0, 1))); mix = lambda x, y, a: tuple(V(*x) * (1 - a) + V(*y) * a)
SP, SD = (.6, -4.9, 11.6), (1, .04, .02); PP, PD = (7.4, -1.2, .4), (.0, .0, 1.)                       # tren vai; cam xuong dat, dau phat huong len
KN = dict(feet=[(3.6, 2.9, 0), (-3.6, -2.7, 0)], toe=[(1, .15, 0), (1, -.1, -.6)], hip=8.0, lean=.12)
def plant(a, hot=0, flash=0, sink=0):
    """a: 0 dang dung vac may, 1 da quy va cam may xuong"""
    d = U((a - .15) / .7); k = U(a / .8); hip = 13.9 * (1 - k) + KN['hip'] * k; an = 1.62 * d; ax = (np.cos(an) * 1 , .04 * (1 - d), np.sin(an))
    p = mix(SP, (10.2, 1.2, 0), d); p = (p[0] + 2.2 * np.sin(np.pi * d), p[1], (SP[2] + 13.9) * (1 - d) + (7.4 - sink) * d - hip)                                # chuoi may cham dat khi cam xong
    w = emitter(p, ax, hot, flash)
    return liq(dict(hip=hip, feet=[mix(STAND[i], KN['feet'][i], k) for i in (0, 1)], toe=[mix((1, .15 * s, 0), KN['toe'][i], k) for i, s in ((0, 1), (1, -1))], lean=.05 + .15 * k + .1 * np.sin(np.pi * d), nod=.25 * k, hands=N2, wpn=w, hot=hot))

def compose(i):
    HOLD = emitter(SP, SD); st = lambda **k: liq(dict(dict(hip=13.9, feet=STAND, lean=.05, hands=N2, wpn=HOLD), **k))
    M.soldier = lambda _, P: liq(dict(P, nohose=1)); M.SHOU = HOLD; M.STAND = STAND; M.gun_at = lambda _, f, p, d: emitter(tuple(V(*p) + V(0, 0, 1.4)), tuple(d))(f, dict(hip=0, nohose=1))
    if i < 8: return st(), i
    if i < 56: k = (i - 8) % 6; return liq(dict(gait(k, .86, 2.0, .20), hands=N2, wpn=emitter((.4, -4.9, 11.4), (1, .05, .06)))), (i - 8) // 6
    if i < 120:                                                         # nap ba nhip, phat, giat lui
        k = (i - 56) % 8; h = (.2, .5, .8, 1, .8, .5, .2, 0)[k]; rc = (0, 0, 0, .6, 1, .6, .25, 0)[k]; b = (.5, 1, 1, 1, 1, 1, .8, .4)[k]
        return liq(dict(hip=13.9 - .9 * b, feet=[mix(STAND[j], BRACE[j], b) for j in (0, 1)], lean=.05 + .05 * b - .10 * rc, nod=.05 * b, hands=N2, wpn=emitter((SP[0] + .5 - 1.3 * rc, SP[1], SP[2] + .3 * rc), (1, .03, -.03 + .07 * rc), h, (0, 0, 0, 1.1, .6, 0, 0, 0)[k]), hot=h)), (i - 56) // 8
    if i < 134: k = i - 120; return st(look=.75 * np.sin(2 * np.pi * k / 14), nod=.08 * np.sin(np.pi * k / 13)), 4
    if i < 148:                                                         # lay may do phong xa bang tay trai, quet qua lai
        k = i - 134; a = U(min(k, 13 - k) / 4); sw = np.sin(2 * np.pi * k / 7) * 1.8 * a; h = V(5.4 * a + 4.4 * (1 - a), 3.4 + sw, 13.9 + 9.6 * (1 - a) + 4.4 * a); f = st(nod=.32 * a, look=.12 * sw, hands=[h, None])
        if a > .4: f.box(h + V(1.4, 0, .2), (1.3, 1.0, .8), 'coal2', .2, raw=True); f.box(h + V(1.5, 0, 1.1), (.8, .6, .25), 'lime' if k % 3 else 'lcore', .1, raw=True); f.cap(h + V(2.6, 0, 0), h + V(5.0, .2 * sw, -1.6), .45, 'lead', raw=True)
        return f, 4
    if i < 156: k = i - 148; h = np.sin(np.pi * k / 7); return st(hands=[V(1, 5.4, 18 + 11 * h) if h > .3 else None, None], wpn=emitter(SP, unit(V(1, .04, .02 + .7 * h)), h), nod=-.15 * h), 4
    if i < 196: k = i - 156; return M.death('usthnt', k % 20, k >= 20)
    if i < 197: return st(), 4
    if i < 212: k = i - 197; return plant(min(1, k / 12), hot=max(0, (k - 11) / 4)), 2
    if i < 219: k = i - 212; h = (1, 1, 1, .8, .6, .5, .4)[k]; return plant(1, h, (.7, 1.2, 1, .5, 0, 0, 0)[k]), 2
    if i < 220: return plant(1, .4), 2
    return plant(1 - (i - 219) / 9), 2

def job(i):
    k = (i - 156) % 20 if 156 <= i < 196 else 0; f, d = compose(i); q, _ = M.render_fig(f, d, 33, max(0, k - 16) * 4)
    if i == 196: q[q == 12] = 0
    return q

DRAFT = [*range(8), *range(26, 32), *range(80, 88), 141, 152, 166, 188, *range(197, 212, 2), *range(212, 220), 223]
if __name__ == '__main__':
    M.setup(sys.argv[1]); M.OK = np.append(M.OK, (4, 15, 254)); L = DRAFT if 'draft' in sys.argv else range(NF)
    with Pool() as p: D = dict(zip(L, p.map(job, L, 4)))
    F = [D.get(i, D[0]) for i in range(NF)]; M.write_shp(f'{sys.argv[2]}/svliq.shp', F + [b * 0 for b in F]); print('svliq', len(F))
