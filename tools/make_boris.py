"""Hero Russia: Boris nua nguoi nua may (svbor), ban 165, theo mau va tranh cua chu mod: dau tran toc den, nua mat trai boc thep co mat dien xanh, giap nguc xam co sao do,
hai cuon Tesla vong dong nho len sau vai, tay phai va chan phai bang thep, sung dien Tesla vong dong. Don phu: ngam sung xem loi dien, gio nam dam.
Cao 34 diem anh, khung hinh va thu tu khung dung chung EBRadSeq (181 khung hinh va 181 khung bong). Cameo la tranh cua chu mod.
Chay: python3 tools/make_boris.py <palette.json> <thu_muc_ra> [draft]
"""
import sys
from multiprocessing import Pool
import numpy as np
from make_orbital_fx import shp
import make_heroes as H, make_commandos as C, make_infantry as M, make_us_troops as T, make_ashigaru as A
from make_infantry import V, unit, rx, ry, rz, ik, Fig, N2

U, lerp = C.U, H.lerp; SEQ, N = C.seq('pafag'); TO = 1.10; GY = H.GY
C.MAT.update(aok=(96, 92, 70), aok2=(76, 74, 58), gia=(130, 136, 118), gia2=(98, 104, 92), toc=(66, 54, 48), rau=(74, 54, 42), dak=(246, 182, 140), thp=(148, 154, 162), thp2=(104, 110, 120), thp3=(186, 192, 200), don=(172, 108, 66), tes=(120, 176, 255), dien=(64, 190, 236), bot3=(66, 60, 54), gld=(214, 168, 64))
VAI = {'aok', 'aok2'}

def sung(f, p, d, flash=0):
    """sung dien Tesla: bang xuong, than thep co ray ngam va bang dan, loi xanh quan bon vong dong, dau nong thep"""
    g, c, bx = C.tool(f, p, d, 1.34)
    bx((-4.2, 0, -.2), (.4, .6, 1.2), 'gm'); bx((-3.0, 0, .2), (1.2, .4, .4), 'gm2'); bx((-.4, 0, .1), (2.2, .8, 1.0), 'thp2', .2); bx((-.2, 0, 1.35), (1.6, .35, .3), 'gm3'); bx((.5, 0, -1.7), (.6, .5, 1.1), 'gm2', .15)
    c((2.4, 0, .1), (7.2, 0, .1), 1.05, 'dien'); [bx((x, 0, .1), (.52, 1.45, 1.45), 'don', .35) for x in (2.2, 4.6, 7.0)]; c((8.2, 0, .1), (8.9, 0, .1), 1.05, 'gm3', .95); c((9.3, 0, .1), (9.5, 0, .1), .7 + .7 * bool(flash), 'gls')
    if flash: c((10.4, 0, .1), (11.8, 0, .1), 1.2, 'gls', .3)
    return {1: g(-1.4, 0, -1.2), 0: g(3.6, 0, -1.2)}

def boris(P):
    f = Fig(); f.u = 'svbor'; cp, bx = f.cap, f.box; hip = V(P.get('hx', 0), 0, P['hip']); F = [V(*q) for q in P['feet']]
    for i, s in ((0, 1), (1, -1)):
        h = hip + V(0, 2.0 * s, 0); ft = F[i] * V(1, 1.08, 1); ank = ft + V(0, 0, 1.6); kn, an = ik(h, ank, 6.6, 6.6, P.get('pole', V(1, .14 * s, .15))); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0]); q = lambda t: h * (1 - t) + kn * t; t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i])
        if i == 0:                                                       # chan nguoi: quan vai, giap dui, bao goi, ung cao
            cp(h, kn, 2.1, 'aok', 1.85); bx(q(.45) + V(.2, 1.6, 0), (1.3, .7, 1.8), 'gia2', .4); cp(kn + d * .8, an, 1.85, 'bot3', 1.7); cp(kn + fw * .9 - d * .6, kn + fw * .9 + d * .6, 1.55, 'gia', 1.4); cp(an - V(0, 0, .4), an + unit(t) * 2.4 - V(0, 0, .5), 1.55, 'bot3', 1.3)
        else:                                                            # chan may: dui boc thep, khop goi mau phe, hai piston, ban chan thep
            cp(h, q(.72), 1.95, 'thp2', 1.75); bx(q(.42) + fw * .9, (1.0, 1.1, 1.8), 'thp', .4); cp(kn, kn + V(0, .01, 0), 1.75, 'team'); cp(kn + d * 1.2, an - d * .3, .95, 'gm2'); cp(kn + d * 1.6 - fw * 1.0, an - d * .6 - fw * .8, .6, 'thp3'); cp(kn + d * 2.0 + fw * .8, an - d * 1.2 + fw * .7, 1.05, 'thp'); cp(an - V(0, 0, .3), an + unit(t) * 2.5 - V(0, 0, .5), 1.65, 'thp2', 1.35)
    cp(hip + V(0, -1.4, .3), hip + V(0, 1.4, .3), 2.55, 'aok2')
    f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip
    cp((0, 0, 1.3), (0, 0, 1.7), 2.8, 'bot3'); bx((2.6, 0, 1.5), (.4, .8, .8), 'gld', .15); cp((0, 0, 2.6), (0, 0, 7.0), 2.65, 'aok', 3.2)
    bx((.5, 0, 6.5), (2.9, 3.1, 2.6), 'gia2', .9); bx((3.0, -1.45, 7.1), (.55, 1.35, 1.6), 'gia', .35); bx((3.0, 1.45, 7.1), (.55, 1.35, 1.6), 'gia', .35); cp((3.6, 1.6, 7.4), (3.75, 1.6, 7.4), .85, 'team'); [bx((2.9, 0, z), (.4, 1.9, .3), 'gm2', .1) for z in (4.0, 5.0)]     # giap nguc xam, sao do ben trai
    bx((-3.1, 0, 6.0), (1.0, 2.7, 2.7), 'gm', .4)                                                                                                                                         # hai cuon Tesla cheo sau vai
    for y in (-1, 1):
        a, b = V(-3.7, 2.2 * y, 8.4), V(-4.3, 3.7 * y, 14.6); w = lambda z, a=a, b=b: a * (1 - z) + b * z; cp(a, w(.9), .95, 'dien'); [bx(w(z), (1.4 - .2 * z, 1.4 - .2 * z, .5), 'don', .35) for z in (.0, .42, .84)]; cp(w(1.06), w(1.08), .7, 'gls'); cp((-3.7, 2.2 * y, 5.0), a, .95, 'gm2')
    nk = f.at((0, 0, 9.4)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4)
    cp((-.1, 0, -.5), (-.1, 0, .4), 2.6, 'gia2', 2.3)                                                                                                                                       # co giap
    cp((.15, -.35, 2.5), (.0, -.35, 3.9), 2.0, 'dak'); bx((1.8, -.75, 2.9), (.45, .95, .9), 'dak', .3); bx((1.1, -.5, 1.35), (1.2, 1.35, .6), 'rau', .5)
    cp((-.5, -.45, 4.8), (-.4, -.4, 5.4), 2.1, 'toc', 1.9); bx((.95, -.75, 5.5), (.9, 1.0, .45), 'toc', .4); cp((-1.1, -.8, 3.0), (-1.0, -.8, 4.2), 1.65, 'toc')                             # toc den cat ngan, dau tran
    bx((.35, 1.5, 3.5), (1.75, 1.05, 2.3), 'thp', .8); bx((.6, 1.3, 1.5), (1.35, .8, .6), 'thp2', .3); cp((1.9, 1.05, 3.5), (2.2, 1.05, 3.5), .62, 'gls'); cp((-.3, 2.4, 3.2), (-.3, 2.6, 3.2), .9, 'gm2')                                                      # nua mat trai boc thep, mat dien xanh
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):
        sh = f.at((0, 4.2 * s, 8.4)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 4.9, 4.9, V(-.25, .6 * s, -1)); q = lambda t: sh * (1 - t) + el * t; w = lambda t: el * (1 - t) + h2 * t; r = dict(raw=True); o = V(0, .6 * s, .5)
        if i == 0: cp(sh, el, 1.85, 'aok', 1.7, **r); cp(el, h2, 1.6, 'aok', 1.35, **r); cp(w(.35), w(.65), 1.75, 'gia2', 1.6, **r); cp(w(.84), h2 + unit(h2 - el) * .5, 1.35, 'bot3', **r)
        else: cp(sh, el, 1.5, 'gm2', 1.4, **r); cp(el, el + V(0, 0, .01), 1.75, 'thp3', **r); cp(w(.16), w(.78), 1.95, 'thp', 1.65, **r); cp(w(.45), w(.52), 2.05, 'gm2', **r); cp(w(.86), h2 + unit(h2 - el) * .5, 1.5, 'thp2', **r)                       # tay may
        cp(sh + o + V(0, 0, .8), q(.40) + o, 2.7, 'team', 2.45, **r); cp(q(.46) + o, q(.52) + o, 2.6, 'thp2', **r)                                                                               # giap vai mau phe vien thep
    if P.get('extra'): P['extra'](f)
    return f

goc = C.man; C.man = lambda u, P: boris(P) if u == 'svbor' else goc(u, P)
C.GUN['svbor'] = sung; C.CL['svbor'] = ('aok', 'aok2', 'gia')

def pose(n, k):
    if n == 'idle2': e = U(min(k, 13 - k) / 4); return C.man('svbor', dict(hip=13.5, feet=M.WIDE, lean=.08, hands=N2, nod=.10 * e, look=-.15 * e, wpn=C.gun('svbor', C.mix(C.G0, (4.0, -1.2, 7.0), e), C.mix(C.D0, (.55, .55, .65), e)))), 4                              # nang sung len xem loi dien
    if n == 'cheer': h = np.sin(np.pi * k / 7); return C.man('svbor', dict(hip=13.5, feet=M.WIDE, lean=.08 - .1 * h, nod=-.12 * h, hands=[V(1, 6, 19 + 10 * h) if h > .3 else None, None], wpn=C.gun('svbor', C.G0, C.D0))), 4
    return None

def job(z, to=TO):
    n, (b, _) = next((n, r) for n, r in SEQ.items() if r[0] <= z < sum(r)); j = z - b; k = j if n in ('die1', 'die2') else 0; M.sdf = A.sdf; f, d = pose(n, j) or C.compose('svbor', z)
    f.c = [(a * to, b_ * to, r * to, r2 * to if r2 is not None else None, m) for a, b_, r, r2, m in f.c]; f.b = [(c * to, h * to, R, rd * to, m) for c, h, R, rd, m in f.b]
    q, _ = T.render_fig(f, d, GY, max(0, k - 16) * 4)
    if n == 'drop': q[q == 12] = 0
    return np.concatenate([q, np.zeros((2 * GY - 64, 64), np.uint8)])

if __name__ == '__main__':
    M.setup(sys.argv[1]); M.Y1 = 54; M.MAT.update(C.MAT); M.OK = np.append(M.OK, (2, 9, 15, 237, 238)); T.VAI.update(C.VAI | VAI); nh = 'draft' in sys.argv; S = SEQ
    L = [*range(8), *range(26, 32), *(S['fire'][0] + 6 * d + 2 for d in range(8)), S['idle2'][0] + 6, S['cheer'][0] + 3, S['die1'][0] + 8, S['die2'][0] + 6, S['die1'][0] + 15, S['drop'][0]] if nh else range(N)
    with Pool() as p: R = dict(zip(L, p.map(job, L, 4)))
    F = [R.get(i, R[0]) for i in range(N)]; shp(f'{sys.argv[2]}/svbor.shp', F + [b * 0 for b in F]); print('svbor', 2 * N)
    if nh: np.save(f'{sys.argv[2]}/svbor.npy', np.stack([R[i] for i in L]))
