"""Bombardier (svbmb): bo binh phao nang co khien cua Eastern Bastion (docs/SOVIET.md). Mau goc va tranh cameo cua tac gia mod.
Giu tu mau goc: mu o liu sao do, ao xam, giap vai thep vien mau phe, phao khong giat vac vai. Them tu tranh: khien thep xe khe chu U, nong co loa ham giat chia qua khien, dan dong deo cheo nguoi.
Chay: python3 tools/make_bombardier.py <palette.json> <thu_muc_ra> [draft]
Khung (nhu SVTroopSeq): dung 0, chay 8 (6x8), ban 56 (8x8), nhin quanh 120 (14), chong khien nap dan 134 (14), an mung 148 (8), chet 156 va 176 (20), nhay du 196.
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_soviet_troops as T
from make_soviet_troops import M, V, unit, rx, ry, rz, ik, frame_of, Fig, gait, N2

M.MAT.update(coatb=(92, 96, 108), coatb2=(60, 62, 72), plt=(196, 198, 204), plt2=(128, 130, 138), pad=(150, 152, 160), rim=(84, 84, 92), gunm=(100, 104, 118), gunm2=(52, 54, 62), brk=(186, 188, 196), helm=(122, 128, 78), helm2=(90, 96, 56), lea=(112, 72, 40), brs=(232, 178, 74), face=(236, 180, 140), bt=(52, 46, 44), blast1=(252, 244, 190), blast2=(246, 172, 60), puff=(176, 172, 164))
GS = 1.08; NF = 197

def cannon(p, d, flash=0, back=0, shell=0):
    """phao khong giat: ong lon gac qua vai, khoa nong, nong co loa ham giat chia qua khien; khien hai sung chu U, tam thep mau phe dinh cheo"""
    def w(f, P):
        R = frame_of(V(*d), V(0, 0, 1) if abs(d[2]) < .9 else V(1, 0, 0)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']); g = lambda *q: R @ (V(*q) * GS) + o
        def bx(c, h, m, rd=.15, a=0.): Q = R @ rx(a); f.box(g(*c), np.array(h) * GS, m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], Q, *f.b[-1][3:])
        c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * GS, m, None if r2 is None else r2 * GS, raw=True)
        c((-7.6, 0, .7), (-.6, 0, .2), 1.5, 'gunm'); c((-8.8, 0, .8), (-7.8, 0, .7), 1.95, 'gunm2', 1.6); c((-4.4, 0, .5), (-3.6, 0, .45), 1.75, 'team')                     # ong sau vai, vanh loe
        bx((.4, 0, 0), (1.7, 1.25, 1.35), 'gunm2', .3); c((-2.6, .3, 2.7), (2.0, .3, 2.5), .6, 'gunm2'); c((2.2, .3, 2.5), (2.7, .3, 2.5), .75, 'plt2'); bx((.2, 0, -1.9), (.55, .5, 1.0), 'lea')
        c((1.8, 0, 0), (7.6, 0, 0), 1.0, 'gunm'); c((7.4, 0, 0), (10.6, 0, 0), 1.45, 'brk'); c((11.2, 0, 0), (11.7, 0, 0), .95, 'bt')                                      # nong, loa ham giat
        for x in (8.2, 9.5): c((x - .05, 0, 0), (x + .05, 0, 0), 1.6, 'gunm2')
        X = 5.6                                                         # khien: than duoi, hai sung, tam dinh
        bx((X, .7, -3.4), (.55, 4.3, 3.6), 'plt', .3); bx((X, .7, -7.3), (.5, 3.1, 1.0), 'plt', .3); bx((X + .1, -2.7, 3.0), (.55, 1.25, 3.6), 'plt', .3); bx((X + .1, 4.0, 3.0), (.55, 1.25, 3.6), 'plt', .3)
        bx((X - .25, .7, -3.6), (.45, 4.75, 4.0), 'rim', .4); bx((X - .25, -2.75, 3.0), (.4, 1.6, 3.9), 'rim', .4); bx((X - .25, 4.05, 3.0), (.4, 1.6, 3.9), 'rim', .4)
        bx((X + .55, -1.6, -2.9), (.25, .95, 2.1), 'team', .1, .62); bx((X + .55, 3.0, -4.0), (.25, .95, 2.4), 'team', .1, -.62); bx((X + .6, 4.0, 4.6), (.25, .7, 1.3), 'team', .1)
        bx((X - 1.2, .7, -1.5), (.9, .4, 1.6), 'gunm2', .15)
        if flash: c((11.4, 0, 0), (13.4, 0, .1), 1.7 * flash, 'blast1', 1.4 * flash); c((13.2, 0, .1), (15.4, 0, .3), 1.5 * flash, 'blast2', .4)
        if back: k = back; c((-9.8 - 1.2 * k, 0, 1.0), (-11.6 - 1.9 * k, .3, 1.4 + .5 * k), 1.1 + .35 * k, 'blast2' if k < 1.5 else 'puff', 1.5 + .5 * k)                      # khoi phut nguoc cua phao khong giat
        if shell: c((-1.0 - 2.6 * (1 - shell), 1.7, 1.6), (.8 - 2.6 * (1 - shell), 1.7, 1.6), .7, 'brs', .45)
        return {1: g(.0, -.1, -1.8), 0: g(3.4, 1.5, -1.0)}
    return w

def man(P):
    f = Fig(); f.glow = 1; hip = V(P.get('hx', 0), 0, P['hip'])
    for i, s in ((0, 1), (1, -1)):                                      # chan: ung cao, op goi thep
        h = hip + V(0, 2.1 * s, 0); ft = V(*P['feet'][i]); ank = ft + V(0, 0, 1.8); kn, an = ik(h, ank, 6.7, 6.7, P.get('pole', V(1, .12 * s, .15))); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0])
        f.cap(h, kn, 2.2, 'coatb', 1.85); f.cap(kn, an, 1.75, 'coatb2'); f.cap(kn + d * 2.4, an - d * .1, 1.9, 'bt', 1.8); f.cap(kn + d * 2.3, kn + d * 2.5, 2.05, 'lea'); f.cap(kn + fw * 1.05 - d * .9, kn + fw * 1.05 + d * 1.2, 1.65, 'plt2', 1.45); f.cap(kn + fw * 1.5 - d * .1, kn + fw * 1.5 + d * .1, 1.5, 'team')
        t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); f.cap(an - V(0, 0, .5), an + unit(t) * 2.4 - V(0, 0, .6), 1.6, 'bt', 1.35)
    f.cap(hip + V(0, -1.4, .3), hip + V(0, 1.4, .3), 2.45, 'coatb'); f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip; cp = f.cap
    if P['hip'] > 11:                                                   # vat ao
        for y in (-1.6, 1.6): cp((-.3, y, .8), (-.7, y * 1.5, -3.0), 2.3, 'coatb', 2.4)
    cp((0, 0, 3), (0, 0, 5.6), 2.85, 'coatb', 3.2); cp((0, -.5, 1.5), (0, .5, 1.5), 3.0, 'lea'); f.box((3.0, 0, 1.5), (.35, .8, .7), 'brs', .15)
    for y in (-2.9, 2.9): f.box((.2, y * 1.08, .4), (1.3, .7, 1.3), 'lea', .25)                                                                                                # tui da hai ben hong
    f.box((.9, 0, 6.9), (2.6, 3.1, 2.6), 'coatb', .9); f.box((-1.2, 0, 6.8), (1.8, 3.2, 2.7), 'coatb2', .8)
    for u in np.linspace(0, 1, 5): f.box((3.45 - .3 * abs(u - .5), -2.2 + 4.6 * u, 8.6 - 5.2 * u), (.55, .62, .8), 'brs' if int(u * 4) % 2 == 0 else 'lea', .2)                 # day dan dong
    f.box((-3.6, 0, 5.4), (1.3, 2.5, 2.4), 'lea', .5); cp((-4.2, -2.4, 8.4), (-4.2, 2.4, 8.4), 1.15, 'helm2'); f.box((-5.0, 0, 5.2), (.3, 1.7, 1.2), 'team', .15)              # ba lo da, chan cuon
    for y in (-1.3, 1.3): cp((-4.9, y, 7.2), (-4.9, y, 8.9), .75, 'brs', .5)
    cp((.1, 0, 9.4), (.1, 0, 9.9), 2.4, 'plt2', 2.2)                     # co thep
    nk = f.at((0, 0, 9.9)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4)
    f.cap((0, 0, 0), (0, 0, 1.4), 1.5, 'face'); f.cap((.35, 0, 2.2), (.35, 0, 3.2), 2.1, 'face'); f.box((2.1, 0, 3.35), (.4, 1.4, .3), 'bt', .1)
    for y in (-2.0, 2.0): f.cap((.3, y, 1.2), (.1, y * 1.12, 3.4), .45, 'lea')
    f.cap((-.2, 0, 4.4), (-.35, 0, 5.1), 2.85, 'helm', 2.45); f.cap((-.1, 0, 4.0), (-.1, 0, 4.1), 3.15, 'helm2'); f.box((2.45, 0, 5.3), (.45, .8, .8), 'team', .15); f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):                                      # tay: giap vai ba lop, gang da, op cang tay thep
        sh = f.at((0, 4.3 * s, 8.3)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 5.0, 5.0, V(-.25, .6 * s, -1)); q = lambda t: el * (1 - t) + h2 * t; o = V(0, .6 * s, .5)
        cp(sh, el, 1.8, 'coatb', 1.55, raw=True); cp(el, q(.7), 1.55, 'coatb', 1.4, raw=True); cp(q(.3), q(.72), 1.75, 'plt2', raw=True); cp(q(.85), h2 + unit(h2 - el) * .5, 1.35, 'lea', raw=True)
        cp(sh + o * .8 + V(0, 0, .2), sh * .7 + el * .3 + o * .8, 2.15, 'pad', 2.1, raw=True); cp(sh * .58 + el * .42 + o * .8, sh * .5 + el * .5 + o * .8, 2.3, 'team', raw=True); cp(sh + o + V(0, .3 * s, 1.5), sh + o + V(0, .3 * s, 1.6), 1.0, 'team', raw=True)
    return f

U = lambda a: (lambda a: a * a * (3 - 2 * a))(float(np.clip(a, 0, 1))); mix = lambda x, y, a: tuple(V(*x) * (1 - a) + V(*y) * a)
STAND = [(2.4, 2.9, 0), (-2.4, -2.9, 0)]; BRACE = [(4.4, 3.1, 0), (-5.0, -3.0, 0)]
SP, SD = (1.6, -3.3, 7.2), (1, .10, -.04)                               # vac san: khien che nguc, mat nhin qua khe
def compose(i):
    HOLD = cannon(SP, SD); st = lambda **k: man(dict(dict(hip=13.7, feet=STAND, lean=.05, hands=N2, wpn=HOLD), **k))
    M.soldier = lambda _, P: man(P); M.SHOU = HOLD; M.STAND = STAND; M.gun_at = lambda _, f, p, d: cannon(tuple(V(*p) + V(0, 0, 1.6)), tuple(d))(f, dict(hip=0))
    if i < 8: return st(), i
    if i < 56: k = (i - 8) % 6; P = gait(k, .74, 2.2, .14); return man(dict(P, hip=P['hip'] + .4, hands=N2, wpn=cannon((SP[0], SP[1], SP[2] + .35 * np.cos(2 * np.pi * k / 3)), (1, .12, -.08)))), (i - 8) // 6
    if i < 120:                                                         # ha thap nguoi sau khien, ban o nhip 3, giat lui, khoi phut ra sau
        k = (i - 56) % 8; b = (.55, 1, 1, 1, 1, .9, .6, .3)[k]; rc = (0, 0, 0, .8, 1, .5, .2, 0)[k]
        return man(dict(hip=13.7 - 2.6 * b, feet=[mix(STAND[j], BRACE[j], b) for j in (0, 1)], lean=.05 + .10 * b - .13 * rc, nod=.06 * b, hands=N2, wpn=cannon((SP[0] + .3 * b - 2.0 * rc, SP[1], SP[2] + .5 * b + .3 * rc), (1, .08 * (1 - b) + .02, -.03 + .08 * rc), back=(0, 0, 0, 1, 1.8, 2.5, 0, 0)[k]))), (i - 56) // 8
    if i < 134: k = i - 120; return st(look=.8 * np.sin(2 * np.pi * k / 14), nod=.08 * np.sin(np.pi * k / 13)), 4
    if i < 148:                                                         # quy mot goi, chong khien xuong dat, day vien dan dong vao khoa nong
        k = i - 134; a = U(min(k, 13 - k) / 4); z = U((k - 4) / 4); hip = 13.7 - 5.0 * a; w = cannon((SP[0] + 1.6 * a, SP[1] + .6 * a, (SP[2] + 13.7) * (1 - a) + 9.6 * a - hip), (1, .10, -.04 + .02 * a), shell=z if 4 <= k <= 8 else 0)
        h = V(1.4 - 2.6 * (1 - z), 1.2, 12.4) if a > .95 else None; return man(dict(hip=hip, feet=[mix(STAND[0], (4.6, 3.0, 0), a), mix(STAND[1], (-4.2, -2.8, 0), a)], toe=[(1, .15, 0), mix((1, -.15, 0), (1, -.1, -.7), a)], lean=.05 + .10 * a, nod=.22 * a, hands=[h, None], wpn=w)), 4
    if i < 156: k = i - 148; h = np.sin(np.pi * k / 7); return st(hands=[V(1.5, 5.6, 18 + 12 * h) if h > .3 else None, None], nod=-.14 * h, lean=.05 - .06 * h), 4
    if i < 196: k = i - 156; return M.death('usthnt', k % 20, k >= 20)
    return st(), 4

def job(i):
    k = (i - 156) % 20 if 156 <= i < 196 else 0; f, d = compose(i); q, _ = M.render_fig(f, d, 33, max(0, k - 16) * 4)
    if i == 196: q[q == 12] = 0
    return q

DRAFT = [*range(8), *range(26, 32), *range(80, 88), *range(88, 96, 3), 134, 137, 140, 142, 152, 160, 164, 172, 180, 188]
if __name__ == '__main__':
    M.setup(sys.argv[1]); M.OK = np.append(M.OK, (4, 15)); L = DRAFT if 'draft' in sys.argv else range(NF)
    with Pool() as p: D = dict(zip(L, p.map(job, L, 4)))
    F = [D.get(i, D[0]) for i in range(NF)]; M.write_shp(f'{sys.argv[2]}/svbmb.shp', F + [b * 0 for b in F]); print('svbmb', len(F))
