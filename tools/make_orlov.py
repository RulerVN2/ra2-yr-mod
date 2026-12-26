"""Hero Eastern Bastion: Commissar Orlov (eborl), ban 161. Dung lai theo mau cua chu mod: mu ke-pi co vanh mau phe va sao vang, mat na thep hai mat xanh, ao khoac si quan boc giap,
giap vai to vien vang, hai binh dong vi sau lung, dai lien phong xa nong sang xanh co trong dan. Don phu: giong bao sung xuong dat, hai binh xa phong xa ra quanh nguoi.
Cao 34 diem anh nhu Valen. Khung hinh, xuong va thu tu khung dung chung make_heroes.py (EUHeroSeq).
Chay: python3 tools/make_orlov.py <palette.json> <thu_muc_ra> [draft]
      python3 tools/make_orlov.py cameo <thu_muc_ra>              cameo tam, cho tranh cua chu mod
"""
import sys
from multiprocessing import Pool
import numpy as np
from make_orbital_fx import shp
import make_heroes as H, make_commandos as C, make_infantry as M, make_us_troops as T, make_ashigaru as A
from make_infantry import V, unit, rx, ry, rz, ik, Fig, N2

U, lerp, SEQ, N = C.U, H.lerp, H.SEQ, H.N; TO = 1.09; GY = H.GY
C.MAT.update(cot=(134, 142, 100), cot2=(102, 110, 80), cot3=(156, 160, 122), pla=(150, 156, 148), pla2=(112, 118, 112), chop=(116, 126, 94), gld=(214, 168, 64), rad=(120, 252, 90), rad2=(74, 186, 62), mas=(64, 68, 70), glo=(74, 68, 60), bot=(72, 66, 60))
VAI = {'cot', 'cot2'}

def cannon(f, p, d, flash=0):
    """dai lien phong xa: hop khoa nong to, ao nong xe ranh lo loi xanh, trong dan dong vi, tay xach tren"""
    g, c, bx = C.tool(f, p, d, 1.34)
    bx((-3.0, 0, -.1), (1.0, .55, .9), 'gm'); bx((-4.1, 0, -.3), (.35, .6, 1.3), 'frm'); bx((0, 0, 0), (2.3, .95, 1.15), 'pla2', .2); bx((.2, 0, 1.2), (1.7, .5, .25), 'gm3'); c((-1.0, 0, 2.2), (1.2, 0, 2.2), .38, 'gm2'); c((-1.0, 0, 1.3), (-1.0, 0, 2.2), .3, 'gm2'); c((1.2, 0, 1.3), (1.2, 0, 2.2), .3, 'gm2')
    c((2.4, 0, .1), (8.6, 0, .1), .95, 'rad'); [c((x, 0, .1), (x + .5, 0, .1), 1.12, 'gm2') for x in (2.4, 5.2)]; c((8.3, 0, .1), (9.5, 0, .1), 1.2, 'gm3'); c((9.5, 0, .1), (9.7, 0, .1), .75, 'frm')
    c((.8, -1.0, -2.0), (.8, 1.0, -2.0), 1.75, 'gm'); c((.8, -1.25, -2.0), (.8, 1.25, -2.0), 1.15, 'rad'); c((.8, -1.4, -2.0), (.8, 1.4, -2.0), .5, 'frm'); bx((-1.4, 0, -1.4), (.4, .45, .8), 'frm')
    if flash: c((10.4, 0, .1), (12.0, 0, .1), 1.25, 'rad', .4)
    return {1: g(-1.4, 0, -1.3), 0: g(3.6, 0, -1.0)}

def orlov(P):
    f = Fig(); f.u = 'eborl'; cp, bx = f.cap, f.box; hip = V(P.get('hx', 0), 0, P['hip']); hot = P.get('hot', 0); F = [V(*q) for q in P['feet']]
    for i, s in ((0, 1), (1, -1)):                                      # ung cao boc thep, goi mau phe, vat ao khoac chay theo dui
        h = hip + V(0, 2.1 * s, 0); ft = F[i] * V(1, 1.12, 1); ank = ft + V(0, 0, 1.6); kn, an = ik(h, ank, 6.6, 6.6, P.get('pole', V(1, .14 * s, .15))); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0]); q = lambda t: h * (1 - t) + kn * t
        cp(h, kn, 2.0, 'cot2', 1.8); cp(kn + d * .6, an, 1.85, 'bot', 1.75); cp(kn + d * 1.8 + fw * .9, kn + d * 4.4 + fw * 1.0, 1.25, 'pla'); cp(kn + fw * .9 - d * .6, kn + fw * .9 + d * .6, 1.65, 'team', 1.5)
        t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); cp(an - V(0, 0, .4), an + unit(t) * 2.4 - V(0, 0, .5), 1.55, 'bot', 1.3)
        o = V(-.9, .9 * s, 0); cp(q(.05) + o, q(.98) + o * 1.5 + V(-.7, .3 * s, -.6), 2.15, 'cot', 2.0); cp(q(.98) + o * 1.5 + V(-.7, .3 * s, -.7), q(1.) + o * 1.5 + V(-.7, .3 * s, -.9), 2.1, 'team'); bx(q(.42) + V(.3, 2.35 * s, 0), (1.3, .5, 1.6), 'pla2', .3)
    k0 = (F[0] + F[1]) / 2; b = hip + unit(k0 + V(-2.6, 0, 1.5) - hip) * 7.2; cp(hip + V(-1.6, 0, 0), b + V(-1.2, 0, 0), 2.2, 'cot', 2.3)                                             # vat sau
    cp(hip + V(0, -1.4, .3), hip + V(0, 1.4, .3), 2.6, 'cot2')
    f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip
    cp((0, 0, 1.3), (0, 0, 1.7), 2.95, 'glo'); bx((2.75, 0, 1.5), (.4, .9, .8), 'gld', .15); cp((0, 0, 2.6), (0, 0, 7.2), 2.75, 'cot', 3.4)
    bx((.5, 0, 6.7), (2.9, 3.2, 2.5), 'pla2', .9); bx((3.1, 0, 7.0), (.6, 2.0, 1.6), 'pla', .35); cp((3.5, 0, 7.0), (3.9, 0, 7.0), 1.15, 'gm2'); cp((4.0, 0, 7.0), (4.15, 0, 7.0), .72 + .2 * hot, 'rad')                                                        # giap nguc, loi phan ung
    for t in np.linspace(0, 1, 6): cp(V(3.5, -2.5, 9.0) * (1 - t) + V(3.0, 2.6, 3.2) * t if not .2 < t < .75 else V(3.3, 2.0, 4.2), V(3.4, -2.4, 8.9) * (1 - t) + V(2.95, 2.55, 3.3) * t if not .2 < t < .75 else V(3.3, 2.0, 4.3), .55, 'team')
    for y in (-1, 1): bx((2.6, 1.55 * y, 9.3), (.5, .9, .5), 'team', .2)                                                                                                                 # ve ao mau phe
    for z, m in ((8.7, 'gld'), (8.0, 'team')): cp((3.55, -1.75, z), (3.6, -1.75, z), .5, m)
    bx((-3.3, 0, 6.2), (1.0, 3.0, 2.8), 'pla2', .4)                                                                                                                                       # hai binh dong vi trong khung thep
    for y in (-1.95, 1.95):
        cp((-4.9, y, 2.8), (-4.9, y, 10.2), 1.35, 'rad' if hot else 'rad2'); cp((-5.35, y, 3.4), (-5.35, y, 9.6), 1.1, 'rad'); [cp((-4.9, y, z), (-4.9, y, z + .5), 1.72, 'gm2') for z in (2.4, 5.9, 9.9)]
        cp((-4.9, y, 10.9), (-4.9, y, 11.6), 1.2, 'team', .8); cp((-4.6, y, 11.4), (-2.4, y * 1.2, 9.6), .45, 'hos')
        if hot: cp((-4.9, y, 12.2), (-5.4, y * 1.3, 14.0 + hot), .9, 'rad', .3)
    bx((-5.0, 0, 6.2), (.5, .5, 2.6), 'gm', .1)
    nk = f.at((0, 0, 9.4)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4)
    cp((0, 0, -.2), (0, 0, 1.2), 2.2, 'cot3', 1.8); cp((.1, 0, 2.8), (-.1, 0, 3.8), 2.25, 'pla', 2.2); bx((1.9, 0, 1.9), (.75, 1.35, 1.1), 'mas', .4); cp((2.3, 0, 1.4), (3.2, 0, 1.1), .85, 'mas', .7)                                                       # mat na thep, bau loc
    for y in (-.95, .95): cp((2.05, y, 3.35), (2.35, y, 3.35), .72, 'rad'); cp((-.1, 2.3 * y, 2.9), (-.1, 2.45 * y, 2.9), .85, 'gm3')
    cp((-.1, 0, 5.0), (-.1, 0, 5.5), 2.75, 'team'); bx((2.7, 0, 4.7), (1.2, 2.0, .45), 'frm', .3, ry(.30))                                                                                    # mu ke-pi: vanh mau phe, luoi trai den, chop loe vat len truoc
    f.b.append((f.at((.1, 0, 7.6)), np.array((3.3, 3.5, 1.15)), f.M @ ry(-.20), 1.1, 'chop'))
    cp((2.5, 0, 6.5), (2.7, 0, 6.6), 1.0, 'gld')
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):
        sh = f.at((0, 4.2 * s, 8.4)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 4.9, 4.9, V(-.25, .6 * s, -1)); q = lambda t: sh * (1 - t) + el * t; w = lambda t: el * (1 - t) + h2 * t; r = dict(raw=True); o = V(0, .6 * s, .5)
        cp(sh, el, 1.85, 'cot', 1.65, **r); cp(el, h2, 1.55, 'cot', 1.3, **r); cp(w(.84), h2 + unit(h2 - el) * .5, 1.35, 'glo', **r)
        cp(sh + o + V(0, 0, .9), q(.28) + o, 2.75, 'team', 2.45, **r); cp(q(.42) + o, q(.5) + o, 2.5, 'gld', **r); cp(sh + o + V(0, .3 * s, 2.0), sh + o + V(0, .5 * s, 2.1), 1.9, 'pla', **r); cp(w(.2), w(.68), 1.75, 'pla2', 1.55, **r); cp(w(.70), w(.76), 1.7, 'team', **r)
    if P.get('extra'): P['extra'](f)
    return f

goc = C.man; C.man = lambda u, P: orlov(P) if u == 'eborl' else goc(u, P)
C.GUN['eborl'] = cannon; C.CL['eborl'] = ('cot', 'cot2', 'cot3')

def pose(n, k):
    if n in ('deploy', 'deployed', 'depfire', 'undeploy'):              # nhac sung len, giong bao sung xuong dat, binh xa hoi xanh
        e = {'deploy': U((k - 3) / 2) if k > 3 else 0., 'deployed': 1., 'depfire': 1., 'undeploy': U(1 - (k + 1) / 6)}[n]; up = {'deploy': U(k / 3) * (1 - e)}.get(n, 0.); hot = (1. if n != 'deploy' or k >= 5 else 0) if n != 'undeploy' else 0
        a = min(1., max(e, up)); W = C.gun('eborl', lerp(C.G0, (5.6, -.6, 5.6 - 3.2 * e + 5.5 * up), a), lerp(C.D0, (.10, .05, 1.0), a))
        P = dict(hip=13.5 - 2.6 * e + .3 * up, hx=.3 * e, feet=[C.mix((2.7, 3.1, 0), (3.2, 4.4, 0), a), C.mix((-2.9, -2.9, 0), (-3.4, -4.2, 0), a)], lean=.08 + .20 * e - .14 * up, nod=.10 * e - .15 * up, hands=N2, hot=hot, wpn=W); return C.man('eborl', P), 4
    if n == 'cheer': h = np.sin(np.pi * k / 7); return C.man('eborl', dict(hip=13.5, feet=M.WIDE, lean=.08 - .1 * h, hands=[V(1, 6, 19 + 10 * h) if h > .3 else None, None], nod=-.12 * h, hot=0, wpn=C.gun('eborl', C.G0, C.D0))), 4
    if n == 'idle2': e = U(min(k, 13 - k) / 4); return C.man('eborl', dict(hip=13.5, feet=M.WIDE, lean=.08, hands=[lerp((5, 1, 16.5), (3.2, 1.2, 26.6), e) if e > .05 else None, None], nod=.12 * e, wpn=C.gun('eborl', C.mix(C.G0, (3.4, -2.6, 4.0), e), C.mix(C.D0, (1, -.1, -.5), e)))), 4                                              # chinh lai luoi trai
    return None

def job(z, to=TO):
    n, (b, _) = next((n, r) for n, r in SEQ.items() if r[0] <= z < sum(r)); j = z - b; k = j if n in ('die1', 'die2') else 0; M.sdf = A.sdf; f, d = pose(n, j) or C.compose('eborl', C.seq('pafag')[0][n][0] + j)
    f.c = [(a * to, b_ * to, r * to, r2 * to if r2 is not None else None, m) for a, b_, r, r2, m in f.c]; f.b = [(c * to, h * to, R, rd * to, m) for c, h, R, rd, m in f.b]
    q, _ = T.render_fig(f, d, GY, max(0, k - 16) * 4)
    if n == 'drop': q[q == 12] = 0
    return np.concatenate([q, np.zeros((2 * GY - 64, 64), np.uint8)])

def tuong():
    """tuong ban than cho cameo: ti le nguoi that hon linh trong game. x ra truoc, y sang trai cua Orlov, z len; goc o giua mat"""
    f = Fig(); r = dict(raw=True); cp = lambda a, b, q, m, q2=None: f.cap(V(*a), V(*b), q, m, q2, raw=True); bx = lambda c, h, m, rd=.2, R=np.eye(3): f.b.append((V(*c), np.array(h, float), R, rd, m)); non = lambda a, b, q, m, q2: f.c.append((V(*a), V(*b), q, q2, 'hat_' + m))
    T = V(-.22, 0, 1.); T /= np.linalg.norm(T); c = V(-.35, 0, 1.55); s = lambda k: tuple(c + T * k)                                    # truc mu nga ve sau
    non(s(0), s(.95), 2.33, 'bang', 2.36); non(s(.0), s(.16), 2.42, 'vien', 2.42); non(s(.95), s(1.1), 2.46, 'vien', 2.46); non(s(1.05), s(2.2), 2.35, 'vai', 3.25); non(s(2.2), s(2.5), 3.25, 'vai', 3.05); non(s(2.12), s(2.26), 3.33, 'bang', 3.33); non(s(2.5), s(2.72), 3.05, 'vai', 2.2)
    bx((2.35, 0, 1.18), (1.05, 1.75, .13), 'den', .12, ry(.42)); bx((2.12, 0, 2.28), (.16, .62, .62), 'gld', .1, rx(np.pi / 4) @ ry(0)); bx((2.16, 0, 2.28), (.16, .60, .60), 'gld', .1); bx((2.33, 0, 2.28), (.1, .26, .26), 'do', .08)
    cp((-.3, 0, .9), (-.2, 0, -.6), 2.05, 'da', 1.95); bx((1.05, 0, .55), (.85, 1.55, .62), 'thep', .35); bx((1.0, 0, -.75), (.95, 1.35, 1.0), 'thep2', .5); bx((1.95, 0, -.1), (.35, .32, .95), 'thep', .2)                                         # mat na: tran, ham, song mui
    for y in (-1, 1):
        bx((1.86, .82 * y, .42), (.16, .62, .34), 'den', .1, rx(-.16 * y)); bx((1.99, .82 * y, .42), (.12, .46, .17), 'sang', .08, rx(-.16 * y)); cp((1.5, 1.15 * y, -1.05), (2.35, 1.55 * y, -1.25), .52, 'den', .52); cp((2.35, 1.55 * y, -1.25), (2.5, 1.62 * y, -1.29), .60, 'thep', .60)
        cp((-.1, 2.05 * y, .1), (-.1, 2.3 * y, .1), .62, 'thep2'); cp((1.4, 1.5 * y, -.2), (-.4, 2.1 * y, .0), .16, 'da2'); [cp((1.93, .22 * y * j, -1.62 + .0 * j), (1.98, .22 * y * j, -1.02), .07, 'den') for j in (1, 3)]
    for y in (-1, 1):                                                   # co ao khoac dung, phu hieu do, ve ao
        bx((.55, 1.75 * y, -2.75), (1.5, .34, 1.0), 'vai2', .28, rz(.42 * y) @ rx(.34 * y)); bx((1.85, 1.35 * y, -2.75), (.2, .42, .62), 'do', .12, rz(.42 * y) @ rx(.34 * y)); bx((2.35, 1.35 * y, -4.7), (.35, .72, 1.75), 'vai2', .25, rx(.30 * y))
    bx((-.6, 0, -6.6), (2.5, 3.9, 3.4), 'vai', 1.5); cp((-.6, 3.2, -4.2), (-.6, 5.0, -4.9), 1.55, 'vai', 1.6); cp((-.6, -3.2, -4.2), (-.6, -5.0, -4.9), 1.55, 'vai', 1.6)
    cp((2.05, 0, -6.4), (2.35, 0, -6.4), 1.28, 'thep2'); cp((2.95, 0, -6.4), (3.1, 0, -6.4), .72, 'sang'); [bx((2.75, 1.05 * np.cos(q), -6.4 + 1.05 * np.sin(q)), (.6, .16, .3), 'thep', .1, rx(-q)) for q in np.arange(0, 6.2, np.pi / 3)]                     # loi phan ung co ngam thep
    for i in range(12): z = i / 11; cp((2.35 + .5 * np.sin(np.pi * z), 2.9 - 5.2 * z, -4.0 - 4.6 * z), (2.35 + .5 * np.sin(np.pi * z), 2.7 - 5.2 * z, -4.2 - 4.6 * z), .30, 'da2')
    for y in (-1, 1):                                                   # giap vai thep nhieu lop, vach do, cau vai vang
        R = rx(-.42 * y); cp((-.6, 5.0 * y, -4.7), (-.6, 5.5 * y, -6.0), 2.05, 'thep2', 1.95); bx((-.5, 4.6 * y, -3.15), (1.7, 1.75, .34), 'thep', .3, R); bx((-.5, 5.7 * y, -3.95), (1.8, .95, .32), 'do', .28, rx(-.95 * y)); bx((-.5, 3.2 * y, -2.75), (1.25, .28, .30), 'gld', .15, R)
        for x in (-1.4, .5): cp((x, 4.6 * y, -2.75), (x, 4.6 * y, -2.7), .2, 'da2')
        cp((-3.0, 3.1 * y, -6.0), (-3.0, 3.1 * y, .1), 1.02, 'thep2'); cp((-2.85, 3.0 * y, -2.3), (-2.85, 3.0 * y, -.4), 1.0, 'sang'); [non((-3.0, 3.1 * y, z), (-3.0, 3.1 * y, z + .36), 1.2, 'thep', 1.2) for z in (-2.5, -1.4, -.3)]; cp((-3.0, 3.1 * y, .9), (-3.0, 3.1 * y, 1.3), .55, 'do'); cp((-3.0, 3.1 * y, 1.0), (-1.6, 1.9 * y, -2.2), .2, 'da2')
        cp((-.6, 5.6 * y, -6.2), (1.0, 5.2 * y, -9.2), 1.5, 'vai', 1.35)
    d = unit(V(.55, .80, .30)); R = np.stack([d, unit(np.cross(V(0, 0, 1), d)), np.cross(d, unit(np.cross(V(0, 0, 1), d)))], 1); o = V(4.3, .4, -7.7); g = lambda *q: o + R @ V(*q)                                                                        # sung cam cheo truoc nguc duoi
    bx(g(-1.6, 0, 0), (2.2, .75, .85), 'thep2', .2, R); bx(g(-1.5, 0, .95), (1.7, .35, .2), 'den', .1, R); cp(g(.4, 0, 0), g(5.6, 0, 0), .56, 'sang'); [non(g(x, 0, 0), g(x + .5, 0, 0), .84, 'thep2', .84) for x in (.6, 1.8, 3.0, 4.2)]; [cp(g(.4, .72 * np.cos(q), .72 * np.sin(q)), g(5.0, .72 * np.cos(q), .72 * np.sin(q)), .13, 'da2') for q in np.arange(0, 6, np.pi / 3)]
    cp(g(5.0, 0, 0), g(6.0, 0, 0), .86, 'thep2', .86); cp(g(6.7, 0, 0), g(6.75, 0, 0), .5, 'den'); bx(g(.1, 0, .1), (.35, .5, .55), 'da', .2, R); cp(g(2.2, -.2, -.75), g(2.9, .1, -.7), .62, 'da')
    return f

def chan_dung(out, f, MAU, ten_file, nhan, goc=-27, cao=-2.55, rong=19.6, sang=('sang',), quang=(26, 84, 20), chay=(104, 240, 80)):
    """cameo tam (cho tranh cua chu mod): tuong ban than dung khoi, nen tuyet xam chung cua phe Xo Viet, khong co hieu ung ban"""
    from make_hero_cameo import finish
    from make_cameos import tundra
    from make_infantry_cameo import GREY
    from PIL import Image, ImageFilter
    W, H = 480, 384; a, e = np.radians(goc), np.radians(3); fw = -V(np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)); rt = unit(np.cross(fw, V(0, 0, 1))); up = np.cross(rt, fw)
    xs, ys = np.meshgrid((np.arange(W) + .5 - W / 2) / W, (H / 2 - np.arange(H) - .5) / W); o = V(0, .0, cao) + (xs.ravel()[:, None] * rt + ys.ravel()[:, None] * up) * rong - fw * 30; P = (f.c, f.b); n = len(o); t = np.zeros(n); live = np.arange(n); hit = np.full(n, -1); sdf = A.sdf
    for _ in range(80):
        d, i = sdf(P, o[live] + t[live, None] * fw); g = d < .012; hit[live[g]] = i[g]; t[live] += d; live = live[~g & (t[live] < 60)]
    h = np.nonzero(hit >= 0)[0]; p = o[h] + t[h, None] * fw; N3 = np.stack([sdf(P, p + .03 * v)[0] - sdf(P, p - .03 * v)[0] for v in np.eye(3)], 1); N3 /= np.linalg.norm(N3, axis=1)[:, None] + 1e-9; ten = [q[-1] for q in P[0]] + [q[-1] for q in P[1]]; m = np.array([ten[i] for i in hit[h]]); base = np.array([MAU[q] for q in m], float)
    sun = unit(rt * -.75 + up * .8 - fw * .5); s = np.zeros(len(h), bool); q = p + N3 * .08; k = np.full(len(h), .06)
    for _ in range(26): d = sdf(P, q + sun * k[:, None])[0]; s |= d < .012; k += np.maximum(d, .04)
    ao = np.clip(sdf(P, p + N3 * .9)[0] / .9, 0, 1) * .5 + np.clip(sdf(P, p + N3 * .25)[0] / .25, 0, 1) * .5; dif = np.clip(N3 @ sun, 0, 1) * ~s; kim = np.isin(m, ('thep', 'thep2', 'hat_thep', 'hat_thep2', 'gld')); long_ = np.char.startswith(m, 'long'); den = np.isin(m, ('den', 'da', 'da2')); sp = np.clip(N3 @ unit(sun - fw), 0, 1); rim = np.clip(1 + N3 @ fw, 0, 1)**3 * np.clip(N3 @ rt * .8 + .5, 0, 1)
    ban = np.clip(M.noise(p * 1.3) * .5 + .5 * M.noise(p[:, [2, 0, 1]] * 3.1), -2, 2); soi = np.sin(p @ V(31, 23, 37)) * np.sin(p @ V(-27, 33, 19)); base = base * (1 + .10 * ban + np.where(long_, .30, np.where(kim | den, .0, .07)) * soi)[:, None]; mon = kim & (ban > 1.05); base[mon] *= .66                                    # vai soi, thep co vet mon
    col = base * (dif[:, None] * V(1.45, 1.36, 1.2) + ((.42 + .24 * N3[:, 2]) * ao)[:, None] * V(.82, .92, 1.08)) + (sp**np.where(kim, 30, np.where(den, 14, 8)) * ~s * np.where(kim, 170, np.where(den, 70, 12)))[:, None] * V(1, .97, .9) + (rim * ao * 80)[:, None] * V(.8, .95, 1.1); r = np.isin(m, sang); col[r] = (np.array([chay if q == 'sang' else MAU[q] for q in m[r]], float).reshape(-1, 3)) * (.55 + .55 * np.clip(-N3[r] @ fw, 0, 1))[:, None]
    im = np.array(Image.fromarray(tundra(71, 25).astype(np.uint8)).resize((W, H), Image.LANCZOS), float); mk = np.zeros(n); mk[h] = 1; mk = mk.reshape(H, W); b = lambda z, w: np.array(Image.fromarray((z * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(w)), float)[..., None] / 255; im *= 1 - .45 * b(mk, 16)
    L = np.zeros((n, 3)); L[h] = col; im = np.where(mk[..., None] > 0, L.reshape(H, W, 3), im * (1 - .5 * b(mk, 1))); gl = np.zeros(n); gl[h[r]] = 1; im += b(gl.reshape(H, W), 8) * V(*quang)
    Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(f'{out}/{ten_file}_lon.png')
    for q in (False, True): finish(im, nhan, f"{out}/{ten_file}{'el' if q else 'ic'}.pcx", q, **GREY)

def cameo(out):
    MAU = {'hat_bang': (128, 26, 24), 'hat_vien': (92, 78, 48), 'hat_vai': (86, 88, 62), 'vai': (80, 82, 58), 'vai2': (66, 68, 50), 'do': (150, 32, 28), 'gld': (206, 156, 58), 'thep': (124, 130, 132), 'thep2': (72, 78, 82), 'den': (30, 31, 35), 'da': (44, 41, 40), 'da2': (62, 50, 40), 'sang': (110, 246, 84)}; MAU |= {'hat_thep': MAU['thep'], 'hat_thep2': MAU['thep2']}
    chan_dung(out, tuong(), MAU, 'eborl', 'ORLOV')

if __name__ == '__main__':
    if sys.argv[1] == 'cameo': cameo(sys.argv[2]); sys.exit()
    M.setup(sys.argv[1]); M.Y1 = 54; M.MAT.update(C.MAT); M.OK = np.append(M.OK, (2, 9, 15, 237, 238)); T.VAI.update(C.VAI | VAI); nh = 'draft' in sys.argv; S = SEQ
    L = [*range(8), *range(26, 32), *(S['fire'][0] + 6 * d + 2 for d in range(8)), S['idle2'][0] + 6, S['cheer'][0] + 3, S['die1'][0] + 8, S['die2'][0] + 6, S['die1'][0] + 15, S['drop'][0], *range(S['deploy'][0], S['deploy'][0] + 11), S['undeploy'][0] + 2, S['idle1'][0] + 4, S['idle1'][0] + 9] if nh else range(N)
    with Pool() as p: R = dict(zip(L, p.map(job, L, 4)))
    F = [R.get(i, R[0]) for i in range(N)]; shp(f'{sys.argv[2]}/eborl.shp', F + [b * 0 for b in F]); print('eborl', 2 * N)
    if nh: np.save(f'{sys.argv[2]}/eborl.npy', np.stack([R[i] for i in L]))
