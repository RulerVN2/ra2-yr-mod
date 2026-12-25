"""Hai hero cua ban 146, dung lai theo tranh cua chu mod (tools/cameo_src/valen, yukino.jpg):
euval  Commander Valen (European Coalition)  giap xuong trang vien mau phe, mu kin mat sang, lo chrono giua nguc, hai cuon chrono xoe sau vai, sung chrono ba vong; don phu: quy, dam tay xuong dat khoa thoi gian
payuk  Yukino (Pacific Coalition)            ao choang trang vien xanh, co dung, giap vai, toc bui cai tram pha le, hai tinh the bay ben vai, lo lung khong cham dat; don phu: giang tay hut bang roi ha xuong
Cao 34 va 33 diem anh, bang hero Mental Omega (Siegfried 34,9; Norio 33,1; linh thuong cua mod 29). Khung hinh 64 x 72, chan o giua khung. Khung va xuong dung chung voi make_commandos.py.
Chay: python3 tools/make_heroes.py <palette.json> <thu_muc_ra> [draft] [euval|payuk]
"""
import sys
from multiprocessing import Pool
import numpy as np
from make_orbital_fx import shp
import make_commandos as C, make_infantry as M, make_us_troops as T, make_ashigaru as A
from make_infantry import V, unit, rx, ry, rz, ik, Fig, gait, N2

UN = ('euval', 'payuk'); TO = dict(euval=1.13, payuk=1.12); GY = 36
LAY = [('ready', 8), ('walk', 48), ('fire', 48), ('idle1', 14), ('idle2', 14), ('cheer', 8), ('die1', 20), ('die2', 20), ('drop', 1), ('deploy', 10), ('deployed', 1), ('depfire', 6), ('undeploy', 6)]
SEQ, N = {}, 0
for k, c in LAY: SEQ[k] = (N, c); N += c
C.MAT.update(vw=(166, 171, 182), vw2=(120, 126, 142), vw3=(206, 212, 222), vd=(54, 58, 74), vd2=(40, 42, 54), coil=(70, 196, 226), cyn=(92, 226, 250),
             sno=(154, 164, 186), sno2=(116, 128, 156), sno3=(188, 196, 212), hatr=(150, 160, 182), hatr2=(96, 110, 144), hair=(40, 38, 58), hair2=(62, 60, 88), skn=(226, 176, 142), trm=(74, 168, 200), nv=(52, 62, 104))
lerp = lambda a, b, t: V(*a) * (1 - t) + V(*b) * t
U = C.U

# ---------- Commander Valen ----------
def lance(f, p, d, flash=0):
    """sung chrono: bang khung ho, than trang, kinh ngam tru, ba buong chrono sang xen vong thep"""
    g, c, bx = C.tool(f, p, d, 1.30)
    bx((-3.6, 0, .5), (1.4, .42, .3), 'gm'); bx((-3.4, 0, -.9), (1.2, .42, .3), 'gm'); bx((-4.8, 0, -.3), (.35, .55, 1.2), 'frm')
    bx((0, 0, .1), (2.5, .85, 1.15), 'vw', .2); bx((-.2, 0, -1.0), (1.9, .6, .4), 'gm'); bx((.4, 0, .3), (.9, .92, .3), 'gls', .1); c((-.8, 0, 2.0), (1.4, 0, 2.0), .5, 'gm2'); c((1.5, 0, 2.0), (1.7, 0, 2.0), .5, 'gls')
    bx((3.4, 0, .1), (1.0, .95, 1.0), 'vw2', .2); bx((4.9, 0, 1.25), (2.6, .4, .28), 'gm2')
    for x in (4.7, 6.2, 7.7): c((x, 0, 0), (x + .5, 0, 0), .92, 'coil'); c((x + .95, 0, 0), (x + 1.05, 0, 0), 1.12, 'gm3')
    c((9.0, 0, 0), (9.3, 0, 0), .8, 'gm'); bx((-1.3, 0, -1.6), (.4, .45, .8), 'frm')
    if flash: c((10.2, 0, 0), (11.6, 0, 0), 1.35, 'gls', .4)
    return {1: g(-1.3, 0, -1.5), 0: g(3.4, 0, -1.0)}

def valen(P):
    f = Fig(); f.u = 'euval'; cp, bx = f.cap, f.box; hip = V(P.get('hx', 0), 0, P['hip']); hot = P.get('hot', 0)
    for i, s in ((0, 1), (1, -1)):                                      # chan giap day
        h = hip + V(0, 2.2 * s, 0); ft = V(*P['feet'][i]) * V(1, 1.18, 1); ank = ft + V(0, 0, 1.6); kn, an = ik(h, ank, 6.6, 6.6, P.get('pole', V(1, .14 * s, .15))); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0]); q = lambda t: h * (1 - t) + kn * t
        cp(h, kn, 2.0, 'vd', 1.7); cp(q(.18) + V(.5, .4 * s, 0), q(.66) + V(.4, .4 * s, 0), 2.25, 'vw', 2.0); cp(kn + fw * .9 - d * .6, kn + fw * .9 + d * .6, 1.75, 'team', 1.6)
        cp(kn + d * 2.1 + fw * .3, an - d * .7 + fw * .3, 2.0, 'vw', 2.15); cp(kn + d * 1.6 + fw * 1.2, kn + d * 4.0 + fw * 1.5, 1.15, 'vw3'); t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); cp(an - V(0, 0, .4), an + unit(t) * 2.5 - V(0, 0, .5), 1.65, 'vw2', 1.35); cp(an - d * .5, an - d * .3, 2.2, 'gm')
    cp(hip + V(0, -1.4, .3), hip + V(0, 1.4, .3), 2.5, 'vd'); bx(hip + V(1.9, 0, .2), (.7, 1.3, 1.2), 'vw2', .3)
    f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip
    cp((0, 0, 2), (0, 0, 7.0), 2.7, 'vd', 3.3); bx((2.2, 0, 3.4), (.8, 2.1, 1.0), 'vw2', .3)
    bx((.3, 0, 7.0), (3.1, 3.5, 2.5), 'vw', 1.0)                                                                                                                                   # nguc trang, hai mang suon mau phe, lo chrono
    for y in (-2.5, 2.5): bx((2.7, y, 5.7), (.9, 1.0, 1.0), 'team', .3)
    bx((2.9, 0, 9.0), (.7, 1.7, .7), 'team', .3); cp((3.2, 0, 6.6), (3.6, 0, 6.6), 1.55, 'gm2'); cp((3.9, 0, 6.6), (4.0, 0, 6.6), 1.05 + .25 * hot, 'gls')
    bx((-3.1, 0, 6.8), (1.2, 2.7, 2.6), 'vw2', .5); bx((-4.4, 0, 6.8), (.35, 1.0, 1.9), 'team', .2)
    for s in (-1, 1):                                                    # hai cuon chrono xoe ra sau vai: thanh sang quan vong thep, tam chan ngoai mau trang
        a, b = V(-3.4, 2.7 * s, 7.2), V(-4.6, 5.6 * s, 16.6); u = unit(b - a); cp(a, a + u * 1.6, 1.35, 'gm2'); cp(a + u * 2.0, b - u * 1.0, 1.15 + .15 * hot, 'gls' if hot else 'cyn')
        for k in range(4): cp(a + u * (2.5 + 1.6 * k), a + u * (2.65 + 1.6 * k), 1.32, 'gm2')
        cp(b - u * .8, b + u * .2, 1.25, 'gm2'); cp(b + u * .5, b + u * 1.8, .7, 'gm3', .2); n = V(-1.5, .5 * s, 0); cp(a + u * 1.0 + n, b + u * .2 + n, .75, 'vw3', .55)
    nk = f.at((0, 0, 9.6)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4); cp((0, 0, -.2), (0, 0, 1.4), 2.3, 'vw2', 1.9)                                                                                  # co dung, mu kin
    cp((-.2, 0, 3.6), (-.3, 0, 4.4), 2.55, 'vw', 2.4); bx((1.5, 0, 2.2), (1.0, 1.35, 1.2), 'vw2', .45); bx((2.4, 0, 1.5), (.45, .75, .65), 'team', .2); bx((2.15, 0, 3.7), (.5, 1.85, .48), 'gls', .15); bx((2.0, 0, 4.7), (.7, 1.9, .35), 'vw3', .15)
    for a in np.linspace(-.7, 1.2, 7): cp((-.3 - 2.55 * np.sin(a), 0, 4.35 + 2.45 * np.cos(a)), (-.3 - 2.55 * np.sin(a), 0, 4.4 + 2.45 * np.cos(a)), .9, 'team')
    for y in (-2.45, 2.45): cp((-.2, y, 3.2), (-.2, y * 1.08, 3.2), 1.0, 'gm3')
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):
        sh = f.at((0, 4.2 * s, 8.5)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 4.9, 4.9, V(-.25, .6 * s, -1)); q = lambda t: sh * (1 - t) + el * t; w = lambda t: el * (1 - t) + h2 * t; r = dict(raw=True); o = V(0, .6 * s, .5)
        cp(sh, el, 1.7, 'vd', 1.5, **r); cp(el, h2, 1.4, 'vd', 1.1, **r); cp(w(.86), h2 + unit(h2 - el) * .5, 1.3, 'gm', **r)
        cp(sh + o + V(0, 0, .8), q(.30) + o, 2.7, 'vw', 2.4, **r); cp(sh + o * 1.5 + V(0, .5 * s, 1.2), sh + o * 1.5 + V(0, .6 * s, .2), 2.25, 'team', **r); cp(q(.44) + o, q(.52) + o, 2.45, 'gm3', **r); cp(q(.66) + o * .6, q(.8) + o * .6, 1.95, 'vw2', **r); cp(w(.12), w(.74), 1.75, 'vw', 1.6, **r); cp(w(.34), w(.5), 1.85, 'team', **r)
    if P.get('extra'): P['extra'](f)
    return f

# ---------- Yukino ----------
def gem(f, p, z=1., t=0.):
    """tinh the bay: hai chop nhon up day"""
    p = V(*p); u = V(.25 * np.sin(t), .3 * np.cos(t), 1.); f.cap(p, p + u * 2.0 * z, 1.0 * z, 'gls', .2, raw=True); f.cap(p, p - u * 2.4 * z, 1.0 * z, 'coil', .15, raw=True)

def yukino(P):
    f = Fig(); f.u = 'payuk'; cp, bx = f.cap, f.box; hip = V(P.get('hx', 0), 0, P['hip']); ft = [V(*q) for q in P['feet']]; sw = P.get('sway', 0)
    hem = (ft[0] + ft[1]) / 2; ax = unit(hem - hip); L = min(12.5, np.linalg.norm(hem - hip)); hem = hip + ax * L; side = V(0, 1, 0); fw = unit(np.cross(side, -ax)); hem = hem - fw * sw
    ax = unit(hem - hip); wst = hip - ax * 1.2; Q = lambda t, a, k=1.0: hip * (1 - t) + hem * t + (fw * np.cos(a) + side * np.sin(a)) * (2.2 + 2.6 * t) * k                  # diem tren mat vay: t 0..1 tu eo xuong gau, a goc quanh nguoi
    cp(hem, wst, 4.7, 'hatr', 2.1); cp(hem + ax * .55, hem, 4.0, 'hatr2', 4.2)                                                                                                       # vay loe day phang, lop trong toi
    for t in np.linspace(.12, .96, 8): cp(Q(t, .10), Q(t, -.10), .62, 'nv'); cp(Q(t, .42), Q(t, .43), .5, 'trm'); cp(Q(t, -.42), Q(t, -.43), .5, 'trm'); cp(Q(t, np.pi + .3), Q(t, np.pi - .3), .75, 'team'); [cp(Q(t, a), Q(t, a + .02), .8, 'team') for a in (1.35, -1.35)]
    for a in np.linspace(0, 2 * np.pi, 22, endpoint=False): cp(Q(.99, a), Q(.99, a + .14), .42, 'trm')
    for i in (0, 1): cp(hem + V(.4, 1.1 * (1 - 2 * i), 0), hem + ax * 1.5 + V(.9, .9 * (1 - 2 * i), 0), .85, 'nv', .6)
    f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip
    cp((0, 0, .9), (0, 0, 1.7), 2.45, 'team'); cp((0, 0, 2.2), (0, 0, 7.0), 2.25, 'sno', 2.75); bx((2.35, 0, 1.4), (.35, .8, .8), 'gls', .15)                                               # dai lung mau phe, khoa pha le
    for s in (-1, 1): cp((2.35, 1.5 * s, 7.2), (2.2, .3 * s, 3.4), .6, 'trm'); cp((-1.4, 1.7 * s, 8.4), (1.0, 2.3 * s, 8.2), .9, 'sno3')
    cp((2.4, 0, 7.6), (2.35, 0, 4.6), .55, 'nv'); bx((-2.5, 0, 5.4), (.45, 1.5, 2.6), 'team', .3)
    for s in (-1, 1): cp((-2.6, 1.3 * s, 3.2), (-4.2 - .5 * sw, 1.9 * s, -4.4), .85, 'team', .55)                                                                                        # hai dai lua sau lung
    nk = f.at((0, 0, 9.0)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4)
    cp((0, 0, -.4), (.1, 0, 1.4), 1.15, 'skn')
    for a in np.linspace(.85, 2 * np.pi - .85, 11): x, y = 2.35 * np.cos(a), 2.35 * np.sin(a); cp((x * .95, y * .95, -.5), (x * 1.18, y * 1.18, 1.7 - .5 * np.cos(a)), .62, 'sno3' if abs(a - np.pi) < 1.7 else 'trm', .5)                               # co ao dung hinh loa
    cp((.35, 0, 2.9), (.3, 0, 3.7), 1.8, 'skn', 1.85); cp((-.5, 0, 3.7), (-.55, 0, 4.1), 2.2, 'hair', 2.05); bx((1.5, 0, 4.75), (.5, 1.45, .4), 'hair', .3); [cp((1.0, 1.75 * s, 4.4), (1.1, 1.85 * s, 1.6), .55, 'hair', .35) for s in (-1, 1)]
    for s in (-1, 1): cp((2.02, .75 * s, 3.35), (2.05, .8 * s, 3.35), .3, 'hair')
    cp((-2.5, .3, 3.6), (-2.9, .3, 3.4), 1.7, 'hair2', 1.6); cp((-2.4, .3, 1.8), (-2.6, .3, 1.0), 1.0, 'hair', .7); cp((-2.2, 1.4, 4.6), (-2.9, 3.2, 5.8), .4, 'gm3'); cp((-2.9, 3.3, 5.9), (-3.1, 4.0, 6.4), .75, 'gls', .3); cp((-1.4, -2.0, 4.6), (-1.6, -2.1, 4.7), .7, 'coil')
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):                                      # tay ao rong dan ve co tay, giap vai trang vien mau phe
        sh = f.at((0, 3.0 * s, 7.9)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 4.7, 4.7, V(-.25, .55 * s, -1)); q = lambda t: sh * (1 - t) + el * t; w = lambda t: el * (1 - t) + h2 * t; r = dict(raw=True); o = V(0, .5 * s, .5)
        cp(sh, el, 1.4, 'sno2', 1.35, **r); cp(el, w(.80), 1.35, 'sno', 2.0, **r); cp(w(.84), w(.88), 2.0, 'trm', **r); cp(w(.95), h2 + unit(h2 - el) * .7, .85, 'skn', **r)
        cp(sh + o + V(0, 0, .5), q(.30) + o * 1.3, 2.0, 'sno3', 1.95, **r); cp(q(.42) + o * 1.3, q(.5) + o * 1.3, 2.1, 'team', **r)
    if P.get('extra'): P['extra'](f)
    for g in P.get('gems', ()): gem(f, *g)
    return f

goc = C.man; C.man = lambda u, P: valen(P) if u == 'euval' else yukino(P) if u == 'payuk' else goc(u, P)
def khong(f, p, d, flash=0): return {0: V(2.6, 4.2, 14.5), 1: V(2.6, -4.2, 14.5)}
C.GUN.update(euval=lance, payuk=khong); C.CL.update(euval=('vd',) * 3, payuk=('sno',) * 3)

def gems(t, r=9.0, z=24.5, b=0., k=1.): return [((r * .45 * np.cos(t + a) - .6, r * np.sin(t + a), z + b * np.sin(2 * (t + a))), k, t + a) for a in (np.pi / 2, -np.pi / 2)]
FLY = [(-.6, 1.2, 3.0), (-.6, -1.2, 3.0)]
def fly(lift=0., **q):
    P = dict(hip=15.6 + lift, feet=[(x, y, z + lift) for x, y, z in FLY], lean=.05, sway=.3, hands=[V(3.4, 4.6, 15.2 + lift), V(3.4, -4.6, 15.2 + lift)], gems=gems(0)); P.update(q); return C.man('payuk', P)

def pose_valen(n, k, i):
    if n in ('deploy', 'deployed', 'depfire', 'undeploy'):              # quy goi phai, nam tay trai nen xuong dat, hai cuon chrono bung sang
        e = {'deploy': U(k / 5), 'deployed': 1., 'depfire': 1., 'undeploy': U(1 - (k + 1) / 6)}[n]; up = np.sin(np.pi * min(1, k / 5)) if n == 'deploy' and k < 5 else 0; hot = 1 if (n == 'deploy' and k >= 5) or n in ('deployed', 'depfire') else 0
        hd = lerp((4.6, 3.2, 16), (6.8, 3.0, 1.6), e) + V(-2 * up, 1.5 * up, 13 * up); W = C.gun('euval', lerp(C.G0, (1.0, -5.2, 6.0), e), lerp(C.D0, (.55, -.2, .8), e))
        P = dict(hip=13.5 - 5.2 * e, hx=-1.0 * e, feet=[C.mix((2.7, 3.1, 0), (4.0, 3.2, 0), e), C.mix((-2.9, -2.9, 0), (-6.2, -2.2, .4), e)], toe=[(1, .1, 0), (1 - .5 * e, 0, -e)], lean=.08 + .42 * e, nod=-.15 * e, hands=N2, hot=hot, wpn=lambda f, P: (W(f, P), {0: hd, 1: W(f, P)[1]})[1])
        return C.man('euval', P), 4
    if n == 'cheer': h = np.sin(np.pi * k / 7); return C.man('euval', dict(hip=13.5, feet=M.WIDE, lean=.08 - .1 * h, hands=[V(1, 6, 19 + 10 * h) if h > .3 else None, None], nod=-.12 * h, hot=int(h > .8), wpn=C.gun('euval', C.G0, C.D0))), 4
    if n == 'idle2': e = U(min(k, 13 - k) / 4); return C.man('euval', dict(hip=13.5, feet=M.WIDE, lean=.08, hands=[V(4.2, .8, 21.0) * e + V(5.0, 1.0, 16.5) * (1 - e) if e > .05 else None, None], nod=.18 * e, look=.2 * e, hot=int(4 <= k <= 9), wpn=C.gun('euval', C.mix(C.G0, (3.4, -2.6, 3.8), e), C.mix(C.D0, (1, -.1, -.55), e)))), 4      # kiem lo chrono tren nguc
    return None

def pose_yuk(n, k, i):
    w = 2 * np.pi * k
    if n in ('ready', 'drop'): return fly(), k if n == 'ready' else 4
    if n == 'walk': j = k % 6; t = np.pi / 3 * j; return fly(.7 * np.sin(t), lean=.30, sway=2.6 + .5 * np.sin(t), nod=-.22, hands=[V(-1.0, 5.6, 15.5 + .5 * np.sin(t)), V(-1.0, -5.6, 15.5 - .5 * np.sin(t))], gems=[((-2.2, 8.4 * s, 23.5 + .8 * np.sin(t + s)), 1., t) for s in (1, -1)]), k // 6
    if n == 'fire':                                                      # hai tay day toi, tinh the lao len truoc ban tay
        j = k % 6; r = (.35, .8, 1, .85, .6, .3)[j]; hd = [lerp((3.4, 4.6, 15.6), (8.6, 1.7, 21.0), r), lerp((3.4, -4.6, 15.6), (8.6, -1.7, 21.0), r)]; ex = (lambda f: f.cap((11.4, 0, 21.6), (12.6, 0, 21.8), 1.5, 'gls', .6, raw=True)) if j in (2, 3) else None
        return fly(.5 * r, lean=.05 + .12 * r, sway=.4 + 1.2 * r, hands=hd, gems=[(lerp((-.6, 9.0 * s, 24.5), (6.0, 5.4 * s, 24.5), r), 1., r) for s in (1, -1)], extra=ex), k // 6
    if n == 'idle1': t = 2 * np.pi * k / 14; return fly(.8 * np.sin(t), look=.5 * np.sin(t), gems=gems(t, 8.6, 24.)), 4                                                        # tinh the bay quanh nguoi mot vong
    if n == 'idle2': e = U(min(k, 13 - k) / 4); return fly(.6 * np.sin(np.pi * k / 7), hands=[V(3.4, 4.6, 15.2), lerp((3.4, -4.6, 15.2), (6.0, -2.4, 19.0), e)], nod=.2 * e, gems=[((-.6, 9.0, 24.5), 1., 0), (lerp((-.6, -9.0, 24.5), (6.8, -2.4, 23.6), e), 1., k * .9 * e)]), 4       # mot tinh the xoay tren ban tay
    if n == 'cheer': h = np.sin(np.pi * k / 7); return fly(1.6 * h, hands=[V(3.4 - 2 * h, 4.6 + h, 15.2 + 11 * h), V(3.4 - 2 * h, -4.6 - h, 15.2 + 11 * h)], nod=-.15 * h, gems=gems(h * 2, 9 - 3 * h, 24.5 + 5 * h)), 4
    if n in ('deploy', 'deployed', 'depfire', 'undeploy'):              # khung 0-4: giang tay nang len, tinh the xoay nhanh; 5-9: hai tay danh xuong
        a = U(k / 4) if n == 'deploy' else 0.; b = {'deploy': U((k - 4) / 2) if k > 4 else 0., 'deployed': 1., 'depfire': 1., 'undeploy': U(1 - (k + 1) / 6)}[n]; a = a * (1 - b)
        hd = [lerp(lerp((3.4, 4.6 * s, 15.2), (1.0, 7.0 * s, 27.0), a), (4.6, 8.0 * s, 13.4), b) for s in (1, -1)]; t = 1.1 * k if n in ('deploy', 'depfire') else 0
        return fly(3.0 * a + .8 * b, hands=hd, lean=.05 - .15 * a + .14 * b, nod=-.25 * a + .2 * b, sway=.3 + .8 * a, gems=gems(t, 9.0 + .8 * a + 1.0 * b, 24.5 + 4.0 * a - 7.0 * b)), 4
    return None

def compose(u, i):
    n, (a, L) = next((n, r) for n, r in SEQ.items() if r[0] <= i < sum(r)); q = (pose_valen if u == 'euval' else pose_yuk)(n, i - a, i)
    return q or C.compose(u, C.seq('pafag')[0][n][0] + i - a)

def job(z):
    u, i = z; n, (b, _) = next((n, r) for n, r in SEQ.items() if r[0] <= i < sum(r)); k = i - b if n in ('die1', 'die2') else 0; M.sdf = A.sdf; f, d = compose(u, i); s = TO[u]
    f.c = [(a * s, b * s, r * s, r2 * s if r2 is not None else None, m) for a, b, r, r2, m in f.c]; f.b = [(c * s, h * s, R, rd * s, m) for c, h, R, rd, m in f.b]
    q, _ = T.render_fig(f, d, GY, max(0, k - 16) * 4)
    if n == 'drop': q[q == 12] = 0
    return np.concatenate([q, np.zeros((2 * GY - 64, 64), np.uint8)])

if __name__ == '__main__':
    M.setup(sys.argv[1]); M.Y1 = 54; M.MAT.update(C.MAT); M.OK = np.append(M.OK, (2, 9, 15, 237, 238)); T.VAI.update({'nv', 'vd'}); nh = 'draft' in sys.argv
    for u in [a for a in sys.argv[3:] if a in UN] or UN:
        S = SEQ; L = [*range(8), *range(26, 32), *(S['fire'][0] + 6 * d + 2 for d in range(8)), S['idle2'][0] + 6, S['cheer'][0] + 3, S['die1'][0] + 8, S['die2'][0] + 6, S['die1'][0] + 15, S['drop'][0], *range(S['deploy'][0], S['deploy'][0] + 11), S['undeploy'][0] + 2, S['idle1'][0] + 4, S['idle1'][0] + 9] if nh else range(N)
        with Pool() as p: R = dict(zip(L, p.map(job, [(u, i) for i in L], 4)))
        F = [R.get(i, R[0]) for i in range(N)]; shp(f'{sys.argv[2]}/{u}.shp', F + [b * 0 for b in F]); print(u, 2 * N, S)
        if nh: np.save(f'{sys.argv[2]}/{u}.npy', np.stack([R[i] for i in L]))
