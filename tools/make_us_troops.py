"""Ranger, Tank Hunter, Mortarman (usrngr, usthnt, usmtr): dung lai theo tranh cameo cua chu mod (tools/cameo_src/ranger, hunter, mortar.jpg).
Dang, nhip chay, thu tu khung va diem ban giu nguyen cua make_infantry.py; thay nguoi, sung va cach to:
Ranger       mu ran ri gac kinh tren tran, de lo mat, dai deo va tui dan, giay den, M4 co tay xach
Tank Hunter  mu xam co vach mau phe doc giua, kinh bao ho, khan co, giap vai mau phe, ong phong mieng bat giac vong vang, kinh ngam, dan du phong sau lung
Mortarman    mu sat M1, ao vai ran xan tay, tui da, coi thep sam
Cach to (hoc tu do sprite cua Mental Omega): moi diem anh lay MOT vat lieu chinh thay vi tron deu, hai manh chong nhau co vien toi, vai co nep, mau phe chi o mang nho nhung co bong ro.
Ha sung (ban 154): Ranger quy trong vong bao cat, Tank Hunter sau vong tam chan thep gap; 84 khung noi sau khung nhay du, xem UST1Seq trong artmod.ini.
Chay: python3 tools/make_us_troops.py <palette.json> <thu_muc_ra> [draft] [usrngr|usthnt|usmtr ...]
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_infantry as M
from make_infantry import V, unit, rx, ry, rz, ik, frame_of, Fig

M.MAT.update(face=(230, 176, 136), arm=(192, 148, 118), btc=(116, 94, 64), hair=(70, 50, 36), bt=(64, 56, 52), sole=(30, 28, 30), glv=(58, 58, 66), web=(134, 112, 72), web2=(168, 144, 96), pch=(108, 100, 62), gm=(62, 64, 74), gm2=(92, 96, 110), gm3=(128, 134, 150), mag=(48, 48, 56),
             sl=(128, 135, 156), sl2=(92, 98, 120), sl3=(150, 156, 178), vst=(78, 83, 102), scf=(62, 66, 82), gls=(96, 140, 176), frm=(34, 34, 40), tub=(116, 128, 84), tub2=(86, 94, 62), tub3=(136, 148, 118), yel=(226, 180, 62), tip=(230, 176, 60),
             tan=(196, 170, 116), tan2=(158, 132, 84), tan3=(120, 96, 60), m1=(112, 118, 70), m12=(78, 82, 48), lea=(128, 80, 46), brs=(224, 180, 84), mst=(92, 96, 108), mst2=(56, 58, 68), mst3=(136, 142, 158), pad=(82, 80, 72))
M.CAMO.update(mc2=[(144, 148, 92), (96, 110, 58), (116, 94, 60), (170, 162, 110)], hc=[(168, 146, 98), (146, 124, 80), (124, 104, 66), (176, 154, 106)], ds2=[(176, 156, 112), (140, 118, 78), (116, 104, 68), (198, 182, 142)])
VAI = {'mc2', 'hc', 'ds2', 'sl', 'sl2', 'tan', 'scf'}                       # vai: co nep gap
KIT = dict(usrngr=dict(cl='mc2', vs='web', bd='web2'), usthnt=dict(cl='sl', vs='vst', bd='sl2'), usmtr=dict(cl='ds2', vs='ds2', bd='lea'))

def soldier(u, P):
    f = Fig(); f.u = u; k = KIT[u]; cl, vs, bd = k['cl'], k['vs'], k['bd']; hip = V(P.get('hx', 0), 0, P['hip']); cp = f.cap
    for i, s in ((0, 1), (1, -1)):                                      # chan: quan phong o goi, ung den cao, op goi
        h = hip + V(0, 1.9 * s, 0); ft = V(*P['feet'][i]); ank = ft + V(0, 0, 1.6); kn, an = ik(h, ank, 6.6, 6.6, P.get('pole', V(1, .12 * s, .15))); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0])
        cp(h, kn, 2.1, cl, 1.65); cp(kn, kn + d * 3.0, 1.65, cl, 1.75); bt = 'btc' if u == 'usrngr' else 'bt'; cp(kn + d * 3.0, an, 1.45, bt, 1.3); t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); cp(an - V(0, 0, .5), an + unit(t) * 2.3 - V(0, 0, .6), 1.35, bt, 1.1)
        if u != 'usmtr': cp(kn + fw * 1.0 - d * .8, kn + fw * 1.0 + d * 1.0, 1.35, 'pad' if u == 'usrngr' else 'team', 1.2)
        q = h * .55 + kn * .45 + V(0, 1.9 * s, 0)                          # tui dui / bao sung
        f.box(q, (1.2, .6, 1.5), ('lea' if u == 'usmtr' else 'bt') if i else ('web' if u == 'usrngr' else cl), .3)
    cp(hip + V(0, -1.2, .3), hip + V(0, 1.2, .3), 2.35, cl); f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip
    cp((0, 0, 1.5), (0, 0, 1.6), 2.8, 'bt' if u != 'usmtr' else 'lea'); cp((0, 0, 3), (0, 0, 7.4), 2.55, cl, 3.0)
    if u == 'usrngr':                                                    # dai deo chu H, hang tui dan duoi nguc, bo dam
        f.box((.1, 0, 6.0), (2.6, 2.6, 2.7), 'web', .8)
        for y in (-1.75, 1.75): cp((2.6, y, 5.6), (1.2, y * 1.15, 9.3), .6, 'web2'); cp((-2.5, y, 5.6), (-1.0, y * 1.15, 9.3), .55, 'web2')
        for y in (-2.0, 0, 2.0): f.box((3.1, y, 4.0), (.75, .8, 1.3), 'pch', .2); f.box((3.5, y, 4.9), (.5, .75, .35), 'frm', .1)
        f.box((-3.3, 0, 6.2), (1.2, 2.2, 2.4), 'web', .5); f.box((-4.5, 0, 6.8), (.4, 1.9, 1.5), 'team', .2); cp((-3.7, -2.1, 3.1), (-3.7, 2.1, 3.1), 1.05, 'hc')                       # ba lo gon, chan cuon ran ri
        f.box((.9, 3.0, 7.2), (.6, .5, 1.2), 'frm', .15); cp((.6, 3.1, 8.2), (.2, 3.3, 12.4), .3, 'frm')
    elif u == 'usthnt':                                                  # ao giap sam nhieu dai, bo dam, ba qua dan du phong
        f.box((.1, 0, 6.0), (2.7, 2.8, 2.9), 'vst', .8)
        for y in (-1.7, 1.7): cp((2.75, y, 5.8), (1.2, y * 1.15, 9.4), .5, 'sl2')
        for y in (-1.8, .2): f.box((3.2, y, 4.3), (.65, .85, 1.3), 'sl2', .2); f.box((3.6, y, 5.1), (.35, .8, .25), 'gm2', .1)
        f.box((-3.2, 0, 5.4), (1.2, 2.6, 2.6), 'vst', .5); f.box((-4.3, 0, 4.6), (.4, 2.2, 1.0), 'team', .2)
        for y in (-1.75, 0, 1.75): cp((-3.9, y, 4.6), (-3.9, y, 9.6), .85, 'tub'); cp((-3.9, y, 7.7), (-3.9, y, 8.1), 1.0, 'yel'); cp((-3.9, y, 9.6), (-3.9, y, 11.6), .85, 'tub2', .25)
        cp((0, 0, 9.0), (0, 0, 9.8), 2.0, 'scf', 1.8); f.box((1.8, 0, 8.7), (.7, 1.4, .7), 'scf', .4)
    else:                                                                # ao vai mo co, day deo cheo, hai tui da truoc nguc, ba lo vai co cuon bat
        for y in (-1.9, 1.9): cp((2.4, y, 5.4), (1.1, y * 1.12, 9.2), .55, 'lea'); f.box((3.0, y, 5.1), (.8, 1.0, 1.35), 'lea', .3); f.box((3.55, y, 5.9), (.4, 1.0, .5), 'tan3', .2); f.box((3.8, y, 5.4), (.25, .3, .3), 'brs', .1)
        cp((1.3, 0, 8.6), (1.9, 0, 7.8), 1.0, 'face', .6)
        f.box((-3.9, 0, 5.8), (1.7, 2.6, 3.2), 'web', .7); f.box((-5.6, 0, 6.6), (.4, 2.0, 1.6), 'team', .2); f.box((-5.4, 0, 3.6), (.5, 1.8, .9), 'lea', .3); cp((-3.9, -2.9, 9.4), (-3.9, 2.9, 9.4), 1.05, 'tan')
        for y in (-1.6, 1.6): cp((-3.9, y - .2, 9.4), (-3.9, y + .2, 9.4), 1.25, 'lea')
        for y in (-3.3, 3.3): cp((-3.7, y, 3.4), (-3.7, y, 6.0), .85, 'brs', .7); cp((-3.7, y, 6.0), (-3.7, y, 7.0), .7, 'mst2', .3)
    # dau
    nk = f.at((0, 0, 9.4)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4); bx = f.box
    cp((0, 0, -.2), (0, 0, 1.6), 1.25, 'face'); cp((.45, 0, 2.2), (.45, 0, 3.2), 1.95, 'face')
    if u == 'usrngr':
        cp((-.25, 0, 4.0), (-.4, 0, 4.7), 2.6, 'hc', 2.3); bx((1.8, 0, 4.15), (.9, 2.1, .32), 'hc', .25); cp((-.35, 0, 3.05), (-.35, 0, 3.06), 2.62, 'team')
        bx((1.75, 0, 5.3), (.55, 1.8, .6), 'frm', .3); bx((2.1, 0, 5.4), (.35, 1.3, .3), 'gls', .15)                       # kinh gac tren tran
        bx((2.35, 0, 3.0), (.25, 1.3, .25), 'hair', .1)
        for y in (-1.95, 1.95): cp((.7, y, 3.4), (1.0, y * .55, .95), .35, 'web')                                                   # quai mu
    elif u == 'usthnt':
        cp((-.15, 0, 4.0), (-.3, 0, 4.6), 2.65, 'sl3', 2.35); bx((1.8, 0, 4.1), (.9, 2.1, .32), 'sl2', .25); cp((-.15, 0, 3.7), (-.15, 0, 3.75), 2.75, 'sl2')
        for a in np.linspace(-.85, 1.15, 7): cp((-.3 - 2.65 * np.sin(a) * .98, 0, 4.5 + 2.5 * np.cos(a)), (-.3 - 2.65 * np.sin(a) * .98, 0, 4.55 + 2.5 * np.cos(a)), .85, 'team')                 # vach mau phe doc giua mu
        bx((2.1, 0, 3.05), (.5, 1.75, .68), 'frm', .25); bx((2.4, 0, 3.1), (.35, 1.2, .38), 'gls', .15); cp((.6, 2.2, 2.2), (2.3, 1.0, 1.4), .28, 'frm')
        for y in (-2.35, 2.35): cp((0, y, 2.9), (0, y * 1.1, 2.9), .95, 'frm')
    else:
        cp((-.2, 0, 4.0), (-.3, 0, 4.9), 2.75, 'm1', 2.3); cp((-.05, 0, 3.75), (-.05, 0, 3.8), 3.0, 'm12'); cp((-.3, 0, 3.0), (-.3, 0, 3.02), 2.75, 'team'); bx((2.0, 0, 3.85), (.95, 2.0, .26), 'm12', .25)                                    # mu M1 co vanh
        cp((-.25, 0, 2.6), (-.25, 0, 3.0), 2.0, 'hair'); bx((2.35, 0, 3.0), (.25, 1.3, .25), 'hair', .1)
        for y in (-1.95, 1.95): cp((.6, y, 3.4), (1.0, y * .55, .95), .35, 'lea')
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):
        sh = f.at((0, 3.5 * s, 8.3)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 4.9, 4.9, V(-.25, .55 * s, -1)); q = lambda t: sh * (1 - t) + el * t; w = lambda t: el * (1 - t) + h2 * t; r = dict(raw=True); o = V(0, .35 * s, .25)
        cp(sh, el, 1.6, cl, 1.35, **r)
        if u == 'usmtr': cp(q(.78), q(1.), 1.6, 'tan2', 1.55, **r); cp(el, w(.88), 1.15, 'arm', .95, **r); cp(w(.9), h2 + unit(h2 - el) * .5, 1.1, 'arm', **r)                               # tay ao xan
        else: cp(el, w(.72), 1.35, cl, 1.1, **r); cp(w(.7), w(.8), 1.2, 'bt', **r); cp(w(.86), h2 + unit(h2 - el) * .5, 1.12, 'glv', **r)
        if u == 'usthnt': cp(sh + o + V(0, .2 * s, .5), q(.5) + o, 2.05, 'team', 1.75, **r); cp(q(.86), q(1.), 1.6, 'sl2', 1.5, **r)                                                   # giap vai va op khuyu
        elif u == 'usrngr': cp(sh + V(0, 0, .5), sh + o * .6, 1.75, 'web', **r); cp(q(.1) + o, q(.84) + o, 1.95, 'team', 1.62, **r)
        else: cp(sh, sh + o * .8, 1.9, 'ds2', **r); cp(q(.12) + o, q(.72) + o, 1.95, 'team', 1.65, **r)
    return f

def _gun(p, d, k, P): R = frame_of(V(*d)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']); return R, (lambda *q: R @ (V(*q) * k) + o)
def carbine(p, d):
    """M4: bang xep, tay xach, op nong co ranh, bang dan cong, loa che lua. Dai bang ban cu nen diem ban giu nguyen"""
    def w(f, P):
        k = M.CL; R, g = _gun(p, d, k, P); c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * k, m, None if r2 is None else r2 * k, raw=True)
        def bx(q, h, m, rd=.12): f.box(g(*q), np.array(h) * V(k, 1.08, k), m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R, *f.b[-1][3:])
        c((-4.4, 0, .1), (-1.6, 0, .25), .5, 'gm2'); bx((-4.6, 0, -.45), (.75, .45, 1.15), 'gm'); bx((0, 0, 0), (1.9, .6, .8), 'gm'); bx((0, 0, .75), (1.7, .5, .22), 'gm3')
        bx((.1, 0, 1.75), (1.25, .35, .25), 'gm3'); bx((-1.0, 0, 1.3), (.25, .35, .4), 'gm'); bx((1.15, 0, 1.3), (.25, .35, .4), 'gm')                                                      # tay xach
        c((1.9, 0, .1), (5.0, 0, .1), .82, 'gm'); c((2.0, 0, .62), (4.9, 0, .62), .42, 'gm2'); c((5, 0, .1), (8.4, 0, .1), .42, 'gm2'); bx((5.5, 0, .9), (.25, .3, .75), 'gm'); c((8.2, 0, .1), (9.0, 0, .1), .62, 'mag')
        bx((.95, 0, -1.7), (.62, .42, 1.35), 'mag'); bx((-1.1, 0, -1.2), (.4, .4, .8), 'mag')
        if P.get('flash'): c((9.6, 0, .1), (12.2, 0, .1), 1.05, 'flash', .25)
        return {1: g(-1.1, 0, -1.2), 0: g(3.7, 0, -.7)}
    return w

GL = 1.5                                                                   # MO: ong cua Guardian GI dai 27 px, ban cu cua ta 23 px
def launcher(p, d):
    """ong phong vac vai: mieng bat giac loe to long den, vong vang, vong mau phe, kinh ngam ben trai, bao vai va loa phut sau"""
    def w(f, P):
        k = GL; R = frame_of(V(*d)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']) + V(0, -.35, .45); g = lambda *q: R @ (V(*q) * k) + o; h = lambda *q: R @ V(*q) + o
        c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * k, m, None if r2 is None else r2 * k, raw=True)
        def bx(q, e, m, a=0., rd=.12): f.box(g(*q), np.array(e) * k, m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R @ rx(a), *f.b[-1][3:])
        c((-6, 0, 0), (5.2, 0, 0), 1.08, 'tub'); c((-5.6, 0, .62), (5.0, 0, .62), .56, 'tub3'); c((-7.0, 0, 0), (-6.1, 0, 0), 1.5, 'gm', 1.1); c((-7.5, 0, 0), (-7.2, 0, 0), .95, 'frm')
        c((-3.0, 0, 0), (-1.6, 0, 0), 1.26, 'team'); c((3.7, 0, 0), (4.0, 0, 0), 1.2, 'yel'); c((-5.0, 0, 0), (-4.7, 0, 0), 1.24, 'tub2')
        for a in (0, np.pi / 4): bx((6.0, 0, 0), (.85, 1.52, .63 * 1.52), 'gm', a, .1); bx((6.0, 0, 0), (.85, .63 * 1.52, 1.52), 'gm', a, .1)                                             # vanh bat giac
        for a in (0, np.pi / 4): bx((6.75, 0, 0), (.22, 1.5, .62 * 1.5), 'tub', a, .08); bx((6.75, 0, 0), (.22, .62 * 1.5, 1.5), 'tub', a, .08)
        c((6.5, 0, 0), (7.15, 0, 0), 1.02, 'sole')
        bx((1.6, .55, 1.45), (.35, .3, .5), 'gm'); c((.6, .6, 2.05), (2.7, .6, 2.05), .52, 'gm'); c((2.8, .6, 2.05), (2.95, .6, 2.05), .42, 'gls'); bx((1.0, 0, -1.4), (.35, .35, .6), 'gm'); bx((3.0, .2, -1.35), (.35, .35, .55), 'gm')
        if P.get('flash'): c((8.4, 0, 0), (10.6, 0, 0), 1.2, 'flash', .25); c((-8, 0, 0), (-9.6, 0, .1), .7, 'smoke', 1.35); c((-9.8, .5, .7), (-10.4, .5, .9), 1.0, 'smoke', .8); c((-10.2, -.5, -.4), (-11.4, -.4, .1), .9, 'smoke', .35)
        return {1: h(1.0, 0, -2.3), 0: h(4.6, .3, -1.6)}
    return w

def mortar(f, tip=0, smoke=0, flash=0):
    """coi thep sam: vet sang doc nong, vanh mieng, hai chan chong co oc chinh, ban de tron"""
    a, b = V(6, 0, 1), V(10.4, 0, 15.2)
    if tip: a, b = V(6, 0, 1), V(6 + 14 * np.sin(.3 + tip), 0, 1 + 14 * np.cos(.3 + tip))
    u = unit(b - a); q = lambda t: a + u * t; c = lambda *z, **k: f.cap(*z, raw=True, **k); n = unit(np.cross(u, V(0, 1, 0))); n = n if n[2] > 0 else -n
    c(V(5.6, 0, .35), V(5.6, 0, .45), 2.6, 'mst2'); c(V(5.6, 0, .9), V(5.6, 0, 1.0), 1.7, 'mst'); c(q(0), q(14.2), 1.2, 'mst'); c(q(2.5) + n * .6 + V(0, .3, 0), q(13.4) + n * .6 + V(0, .3, 0), .55, 'mst3')
    c(q(8.4), q(9.5), 1.5, 'team'); c(q(13.2), q(14.3), 1.5, 'mst2'); c(q(14.4), q(14.7), 1.42, 'mst3'); c(q(14.7), q(15.1), .85, 'sole'); c(q(1), q(2), 1.5, 'mst2'); c(q(5.2), q(5.6), 1.42, 'mst2')
    for s in (1, -1): e = V(13.6 if not tip else 12, 4.6 * s, .4); c(q(9), e, .5, 'mst3'); c(e, e + V(.5, 0, 0), .8, 'mst2')
    e = (q(9) + V(13.6 if not tip else 12, 0, .4)) / 2; c(e + V(0, -2.2, 0), e + V(0, 2.2, 0), .4, 'mst')
    c(q(6.2) + V(0, 1.6, 0), q(7.6) + V(0, 1.6, 0), .65, 'frm')
    if flash: c(q(16), q(19), 1.3, 'flash', r2=2.0)
    if smoke: c(q(16 + smoke), q(18 + smoke * 1.6), 1.3, 'smoke', r2=2.1)
    return q

# ---------- to ----------
def render_fig(f, d, gy, fade=0):
    M.MAT['red'] = (205, 40, 36); SS, X0, X1, Y0, Y1 = M.SS, M.X0, M.X1, M.Y0, M.Y1; RT, UP, FW, LIGHT = M.RT, M.UP, M.FW, unit(V(-.62, -.42, 1.0)); Rz = rz(np.pi / 2 + d * np.pi / 4)
    P = ([(Rz @ a, Rz @ b, r, r2, m) for a, b, r, r2, m in f.c], [(Rz @ c, h, Rz @ R, rd, m) for c, h, R, rd, m in f.b]); mats = [q[-1] for q in P[0]] + [q[-1] for q in P[1]]; name = sorted(set(mats)); mid = np.array([name.index(m) for m in mats])
    W, H = (X1 - X0) * SS, (Y1 - Y0) * SS; xs = (np.arange(W) + .5) / SS + X0 - 32; ys = gy - ((np.arange(H) + .5) / SS + Y0); sx, sy = np.meshgrid(xs, ys); o = sx.ravel()[:, None] * RT + sy.ravel()[:, None] * UP - FW * 45; n = len(o); t = np.zeros(n); live = np.arange(n); hit = np.full(n, -1)
    for _ in range(48):
        ds, ix = M.sdf(P, o[live] + t[live, None] * FW); g = ds < .04; hit[live[g]] = ix[g]; t[live] += ds; live = live[~g & (t[live] < 90)]
        if not len(live): break
    h = np.nonzero(hit >= 0)[0]; p = o[h] + t[h, None] * FW; e = .06; g = np.stack([M.sdf(P, p + e * v)[0] - M.sdf(P, p - e * v)[0] for v in np.eye(3)], 1); g /= np.linalg.norm(g, axis=1)[:, None] + 1e-9
    ao = np.clip(M.sdf(P, p + g * 1.3)[0] / 1.3, 0, 1); L = .48 + .76 * np.clip(g @ LIGHT, 0, 1) + .12 * g[:, 2]; L *= .52 + .48 * ao; nz = M.noise(p @ Rz); base = np.zeros((len(h), 3)); w = p @ Rz; nep = np.sin(w[:, 2] * 2.3 + 1.6 * np.sin(w[:, 1] * 1.1) + w[:, 0] * .9)
    for j, m in enumerate(name):
        s = mid[hit[h]] == j
        if m in M.CAMO: c = np.array(M.CAMO[m], float); base[s] = c[np.where(nz[s] > .8, 1, np.where(nz[s] < -1.1, 2, np.where(np.abs(nz[s] + .1) < .12, 3, 0)))]
        else: base[s] = M.MAT[m]
        if m in VAI: L[s] *= 1 + .13 * nep[s]
        if m in ('flash', 'smoke', 'gls'): L[s] = 1.05
    col = np.zeros((n, 3)); col[h] = base; Ls = np.zeros(n); Ls[h] = L; mm = np.full(n, -1); mm[h] = mid[hit[h]]; A = lambda v: v.reshape(H // SS, SS, W // SS, SS, *v.shape[1:]).swapaxes(1, 2).reshape(H // SS, W // SS, SS * SS, *v.shape[1:]); I, C, D, LL = A(mm), A(col), A(np.where(hit >= 0, t, 0.)), A(Ls)
    # vat lieu chinh cua moi diem anh; chi tiet nho (kinh, vong vang, mep sang, mau phe) duoc uu tien
    K = np.stack([(I == j).sum(2) * (1.6 if m in ('brs', 'sole') else 1.3 if m in ('team', 'web2', 'gls') else 1.5 if m == 'face' else 1.) for j, m in enumerate(name)], 2); c = (I >= 0).sum(2); mask = c >= SS * SS * .45; dom = K.argmax(2); wt = (I == dom[..., None]) * 1.; ws = np.maximum(wt.sum(2), 1)
    # mau nen lay theo so dong trong o (khong tron cac mang ran ri), roi moi nhan do sang
    rgb = (C * wt[..., None]).sum(2) / ws[..., None]; lit = (LL * wt).sum(2) / ws; dep = np.where(mask, (D * wt).sum(2) / ws, 1e3)
    for a in range(mask.shape[0]):
        for b in np.nonzero(mask[a])[0]:
            q = C[a, b][wt[a, b] > 0]
            if name[dom[a, b]] in M.CAMO: u, k = np.unique(q, axis=0, return_counts=True); rgb[a, b] = u[k.argmax()]
    pad = np.pad(dep, 1, constant_values=1e3); nb = np.minimum.reduce([pad[1:-1, 2:], pad[1:-1, :-2], pad[2:, 1:-1], pad[:-2, 1:-1]]); go = dep - nb; edge = np.where(go > 2.0, .60, np.where(go > 1.0, .84, 1.))                         # vien toi noi manh sau bi manh truoc che
    trong = np.pad(~mask, 1, constant_values=True); ria = mask & (trong[:-2, 1:-1] | trong[1:-1, :-2]) & (edge == 1); lit = lit * edge * np.where(ria, 1.12, 1.); team = np.array([m.startswith('team') for m in name])
    v = np.clip(rgb * np.minimum(lit, 1.28)[..., None], 0, 255); v = 255 * (v / 255) ** 1.25; v = np.clip((v - 60) * 1.2 + 62, 0, 255); out = np.zeros((64, 64), np.uint8); sub = np.zeros(mask.shape, np.uint8); y, x = np.nonzero(mask)
    sub[y, x] = M.OK[((v[y, x][:, None] - M.PAL[M.OK][None])**2 @ V(.3, .5, .2)).argmin(1)]; q = mask & team[dom]; sub[q] = (16 + np.clip(np.round((1.24 - lit[q]) * 17), 1, 14)).astype(np.uint8); out[Y0:Y1, X0:X1] = sub
    sd = np.zeros((128, 128), bool); z = p[:, 2]; wx = p[:, 0] + z * .17; wy = p[:, 1] + z * .17; px = ((wx + 32) * 2).astype(int); py = ((gy - wy * .5) * 2).astype(int); k = (px >= 0) & (px < 128) & (py >= 0) & (py < 128); sd[py[k], px[k]] = 1
    sh = sd.reshape(64, 2, 64, 2).sum((1, 3)) >= 1; q = np.pad(sh, 1); c = q[1:-1, :-2] & q[1:-1, 2:] | q[:-2, 1:-1] & q[2:, 1:-1]; sh = (sh | c).astype(np.uint8); out[(out == 0) & (sh > 0)] = 12
    if fade: out[M.B4[np.mgrid[:64, :64][0] % 4, np.mgrid[:64, :64][1] % 4] < fade] = 0
    return out, sh * 0

# ---------- ha sung (Ranger, Tank Hunter): vong che dung yen theo dat, chi linh xoay ----------
M.MAT.update(sb=(150, 130, 98), sb2=(124, 106, 78), sb3=(136, 122, 86), sbd=(58, 48, 34), pl=(104, 112, 134), pl2=(80, 87, 108), pl3=(140, 148, 170), rim=(58, 62, 76))
def vong(f, u, d, n=99):
    """n: so mon da xep xong. Ranger: hai lop 9 bao; Tank Hunter: 8 tam thep nghieng, moi tam co go va chan chong"""
    B = rz(np.pi / 2 + d * np.pi / 4).T; W = lambda *q: B @ V(*q)
    if u == 'usrngr':
        for t in range(min(n, 21)):
            l, j = divmod(t, 7); a = (j + .5 * l) * 2 * np.pi / 7 + 1.9; R, z, w, h = ((10.4, 1.9, 3.3, 2.1), (9.6, 4.9, 3.0, 1.95), (8.8, 7.6, 2.7, 1.7))[l]; c = V(np.cos(a), np.sin(a), 0); q = V(-np.sin(a), np.cos(a), 0); m = ('sb', 'sb2', 'sb3')[(j * 2 + l) % 3]
            for e in (1, -1): f.cap(B @ (c * R + V(0, 0, z)), B @ (c * (R - .35) + q * w * e + V(0, 0, z - .2)), h, m, h * .62, raw=True)
            b = a + np.pi / 7; f.cap(B @ (V(np.cos(b), np.sin(b), 0) * (R - 1.1) + V(0, 0, z - .4)), B @ (V(np.cos(b), np.sin(b), 0) * (R - 1.1) + V(0, 0, z + .4)), 1.5, 'sbd', raw=True)   # khe toi giua hai bao
    else:
        for j in range(min(n, 8)):
            a = (j + .5) * np.pi / 4 + 1.6; Q = B @ rz(a) @ ry(-.22); g = lambda *q: Q @ V(*q) + W(9.3 * np.cos(a), 9.3 * np.sin(a), 0)
            def bx(q, h, m, rd=.15): f.box(g(*q), h, m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], Q, *f.b[-1][3:])
            bx((0, 0, 4.2), (.75, 3.75, 4.2), 'pl' if j % 2 else 'pl2', .3); bx((.1, 0, 8.3), (.85, 3.5, .45), 'pl3'); bx((.75, 0, .7), (.4, 3.6, .5), 'rim'); bx((.8, 0, 6.6), (.25, 3.0, .75), 'team' if j % 2 else 'pl3')
            f.cap(g(0, 3.8, .6), g(0, 3.8, 8.2), .6, 'rim', raw=True)
    return f

SAU = 84                                                                   # Deploy 12, Deployed 8x1, DeployedFire 8x6, Undeploy 8x2
def ha_sung(u, j):
    gun = u == 'usrngr'; rest, aim, rec = (M.AIM, M.AIM, M.RECO) if gun else (M.SHOF, M.SHOF, M.SHOR); low = M.READY if gun else M.SHOU
    def quy(a, w, **k):                                                    # a: 0 dung, 1 quy han
        g = lambda x, y: tuple(np.array(x) * (1 - a) + np.array(y) * a); A, B = (M.WIDE if gun else M.STAND), [(3.4, 2.7, 0), (-5.6, -2.1, .4)]
        return soldier(u, dict(dict(hip=(13.5 if gun else 14.2) * (1 - a) + (6.6 if gun else 7.4) * a, hx=-1.6 * a, feet=[g(A[0], B[0]), g(A[1], B[1])], toe=[(1, .1, 0), (1 - .5 * a, 0, -a)], lean=.12 + (.16 if gun else .06) * a, hands=M.N2, wpn=w), **k))
    if j < 12:
        n = 0 if j < 3 else (j - 2) * (3 if gun else 1.15); b = np.sin(np.pi * np.clip((j - 2) / 8, 0, 1)); return vong(quy(min(1, (j + 1) / 3.), low if j < 10 else aim, lean=.12 + .3 * b, nod=.35 * b), u, 3, int(np.ceil(n)) if j < 10 else 99), 3
    j -= 12
    if j < 8: return vong(quy(1, rest), u, j), j
    j -= 8
    if j < 48: k = j % 6; return vong(quy(1, [aim, aim, aim, rec, aim, rest][k], lean=np.array([.12, .14, .14, .06, .1, .12])[k] + (.16 if gun else .06), flash=k == 2), u, j // 6), j // 6
    j -= 48; return quy((.75, .3)[j % 2], low), j // 2
def ve_ha_sung(a): return render_fig(*ha_sung(a[0], a[1]), M.GROUND[a[0]])[0]

goc = M.compose
def compose(u, i):
    """dong tac an mung (khung 128 den 135): gio sung thap hon ban cu mot chut de dau nong khong bi cat o mep tren"""
    if u == 'usmtr' or not 128 <= i < 136: return goc(u, i)
    h = np.sin(np.pi * (i - 128) / 7); gun = u == 'usrngr'; W = carbine((2.4, -3.4, 5 + 9.4 * h), (1 - .7 * h, .42 * (1 - h), -.42 + 1.4 * h)) if gun else launcher((1.2 + 1.5 * h, -3.6, 11.2 + 2.4 * h), (1 - .4 * h, 0, .07 + .8 * h))
    return soldier(u, dict(hip=13.5 if gun else 14.2, feet=M.WIDE if gun else M.STAND, hands=[V(1, 5, 19 + 11 * h) if gun and h > .3 else None, None], wpn=W)), 4

def cai(pj):
    """thay nguoi, sung va cach to vao make_infantry: cac tu the, nhip chay, chet dung lai nguyen"""
    M.setup(pj); M.soldier, M.carbine, M.launcher, M.mortar, M.render_fig, M.compose = soldier, carbine, launcher, mortar, render_fig, compose
    M.READY = carbine((4.6, -1.3, 5.6), (1, .26, -.24)); M.RUN = carbine((6.2, -.8, 5.2), (1, .30, -.22)); M.AIM = carbine((5.2, -1.7, 9.9), (1, .06, 0)); M.RECO = carbine((4.5, -1.7, 10.2), (1, .06, .1))
    M.SHOU = launcher((1.2, -3.6, 11.2), (1, 0, .07)); M.SHOF = launcher((1.4, -3.6, 11.3), (1, 0, 0)); M.SHOR = launcher((.5, -3.6, 11.6), (1, 0, .12))

DRAFT = [0, 1, 3, 4, 5, 6, 7, 20, 32, 34, 58, 59, 75, 78]
if __name__ == '__main__':
    cai(sys.argv[1]); nhap = 'draft' in sys.argv
    for u in [a for a in sys.argv[3:] if a != 'draft'] or ('usrngr', 'usthnt', 'usmtr'):
        n = M.COUNT[u]; I = [i for i in DRAFT if i < n] if nhap else range(n)
        with Pool() as p: r = dict(zip(I, p.map(M.job, [(u, i, M.GROUND[u]) for i in I], 4)))
        a = [r.get(i, r[0])[0] for i in range(n)]; j = a[0].copy(); j[j == 12] = 0; a.append(j)                 # khung cuoi: dang nhay du, khong bong duoi chan
        if u != 'usmtr':
            J = [0, 3, 5, 7, 9, 11, *range(12, 20), 22, 34, 46, 58, 70, 71] if nhap else range(SAU)
            with Pool() as p: r = dict(zip(J, p.map(ve_ha_sung, [(u, j) for j in J], 4)))
            a += [r.get(j, r[12]) for j in range(SAU)]
        M.write_shp(f'{sys.argv[2]}/{u}.shp', a + [b * 0 for b in a]); print(u, 2 * len(a), 'khung')
