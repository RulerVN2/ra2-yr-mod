"""Hero Latin Union: Comandante Reyes (ltrey), ban 164. Dung lai theo mau va tranh cua chu mod: mu noi do sao vang, giap o liu sung kim loai, bang dan napalm cheo nguc,
hai binh napalm dong nho len sau vai co dong ho va ong dan, sung phong o quay nong quan dong. Don phu: chuc nong xuong dat, vong lua bung quanh nguoi.
Cao 34 diem anh nhu ba hero kia. Khung hinh, xuong va thu tu khung dung chung make_heroes.py (EUHeroSeq).
Chay: python3 tools/make_reyes.py <palette.json> <thu_muc_ra> [draft]
"""
import sys
from multiprocessing import Pool
import numpy as np
from make_orbital_fx import shp
import make_heroes as H, make_commandos as C, make_infantry as M, make_us_troops as T, make_ashigaru as A
from make_infantry import V, unit, rx, ry, rz, ik, Fig, N2

U, lerp, SEQ, N = C.U, H.lerp, H.SEQ, H.N; TO = 1.09; GY = H.GY
C.MAT.update(olv=(130, 128, 82), olv2=(102, 102, 66), gia=(146, 140, 100), gia2=(116, 112, 80), dog=(162, 104, 66), dog2=(118, 74, 48), dan=(226, 170, 78), dae=(84, 64, 46), gan=(70, 60, 50), dam=(240, 172, 134), tcr=(58, 44, 36), lua=(255, 170, 60), gld=(222, 176, 70))
VAI = {'olv', 'olv2'}

def phong(f, p, d, flash=0):
    """sung phong napalm: bang, than vuong co ray ngam, o quay to duoi bung, ong quan dong, loa nong thep nung"""
    g, c, bx = C.tool(f, p, d, 1.34)
    bx((-3.6, 0, -.2), (1.1, .5, .75), 'gm'); bx((-.6, 0, .1), (2.4, .85, 1.0), 'frm', .2); bx((.2, 0, 1.35), (2.2, .35, .22), 'gm3'); bx((-1.4, 0, -1.3), (.4, .45, .9), 'gm')
    c((-.2, 0, -1.7), (1.9, 0, -1.7), 1.45, 'gm2'); c((1.9, 0, -1.7), (2.05, 0, -1.7), 1.0, 'dan'); c((1.7, 0, .1), (6.4, 0, .1), 1.05, 'gm'); [c((x, 0, .1), (x + .55, 0, .1), 1.3, 'dog') for x in (2.2, 3.7)]
    c((5.4, 0, .1), (7.2, 0, .1), 1.25, 'gm2', 1.35); c((7.2, 0, .1), (8.3, 0, .1), 1.45, 'dog2', 1.35); c((8.4, 0, .1), (8.6, 0, .1), .85, 'lua' if flash else 'frm'); bx((4.2, 0, -1.3), (1.2, .5, .4), 'gm')
    if flash: c((9.4, 0, .1), (11.0, 0, .1), 1.3, 'lua', .4)
    return {1: g(-1.4, 0, -1.2), 0: g(4.0, 0, -1.3)}

def reyes(P):
    f = Fig(); f.u = 'ltrey'; cp, bx = f.cap, f.box; hip = V(P.get('hx', 0), 0, P['hip']); hot = P.get('hot', 0); F = [V(*q) for q in P['feet']]
    for i, s in ((0, 1), (1, -1)):                                      # quan tui hop o liu, bao goi thep, giay cao co
        h = hip + V(0, 2.0 * s, 0); ft = F[i] * V(1, 1.1, 1); ank = ft + V(0, 0, 1.6); kn, an = ik(h, ank, 6.6, 6.6, P.get('pole', V(1, .14 * s, .15))); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0]); q = lambda t: h * (1 - t) + kn * t
        cp(h, kn, 2.15, 'olv', 1.9); cp(kn, kn + d * 2.6, 1.85, 'olv2', 1.7); cp(kn + d * 2.4, an, 1.75, 'dae', 1.65); cp(kn + fw * .9 - d * .7, kn + fw * .9 + d * .7, 1.6, 'team', 1.45); bx(q(.5) + V(.1, 1.9 * s, 0), (1.1, .55, 1.4), 'olv2', .3)
        t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); cp(an - V(0, 0, .4), an + unit(t) * 2.4 - V(0, 0, .5), 1.6, 'dae', 1.3)
    cp(hip + V(0, -1.4, .3), hip + V(0, 1.4, .3), 2.55, 'olv2')
    f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip
    cp((0, 0, 1.2), (0, 0, 1.7), 2.85, 'team'); bx((2.65, 0, 1.4), (.35, .8, .7), 'gld', .15); [bx((1.9, 1.9 * y, 1.0), (.8, .8, 1.0), 'dae', .25) for y in (-1, 1)]; cp((0, 0, 2.6), (0, 0, 7.2), 2.7, 'olv', 3.3)
    bx((.5, 0, 6.6), (2.8, 3.1, 2.4), 'gia2', .9); bx((2.9, -1.4, 7.0), (.55, 1.35, 1.5), 'gia', .35); bx((2.9, 1.4, 7.0), (.55, 1.35, 1.5), 'gia', .35)                                # giap nguc hai manh
    for t in np.linspace(0, 1, 7): a = V(3.0, 2.9, 9.2) * (1 - t) + V(2.9, -2.4, 3.0) * t + V(.75 * np.sin(np.pi * t), 0, 0); cp(a + V(0, .45, .45), a - V(0, .45, .45), .62, 'dan' if int(round(t * 6)) % 2 == 0 else 'dog2')    # bang dan cheo nguc
    bx((-3.2, 0, 6.2), (.9, 2.6, 2.6), 'gan', .4)                                                                                                                                         # hai binh dong nho len sau vai
    for y in (-1, 1):
        cp((-4.7, 1.95 * y, 3.6), (-4.9, 2.1 * y, 10.6), 1.75, 'dog'); cp((-4.75, 2.0 * y, 5.2), (-4.75, 2.0 * y, 5.6), 1.95, 'gm2'); cp((-4.85, 2.05 * y, 8.8), (-4.85, 2.05 * y, 9.2), 1.95, 'gm2'); cp((-4.9, 2.1 * y, 11.8), (-4.95, 2.15 * y, 12.6), .75, 'gm3'); cp((-4.6, 2.15 * y, 13.4), (-4.4, 2.15 * y, 13.4), .8, 'gld')
        if hot: cp((-4.95, 2.15 * y, 14.4), (-5.3, 2.5 * y, 16.0 + hot), .85, 'lua', .3)
    cp((-4.8, -2.4, 11.6), (-2.2, -4.6, 8.4), .5, 'dae'); cp((-2.2, -4.6, 8.4), (.6, -4.6, 4.6), .5, 'dae')
    nk = f.at((0, 0, 9.4)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4)
    cp((0, 0, -.3), (0, 0, .9), 2.1, 'olv2', 1.7); cp((.2, 0, 2.3), (.1, 0, 3.6), 2.05, 'dam', 2.1); bx((.75, 0, 1.2), (1.35, 1.35, .5), 'tcr', .4); bx((2.0, 0, 2.9), (.4, 1.3, .85), 'dam', .25)                                          # mat, ham rau lom chom
    for y in (-1, 1): cp((-.5, 1.75 * y, 3.4), (-.5, 1.8 * y, 2.6), .75, 'tcr')
    cp((-1.3, 0, 3.6), (-1.3, 0, 2.6), 1.3, 'tcr')
    cp((-.15, 0, 4.9), (-.15, 0, 5.1), 2.25, 'frm'); f.b.append((f.at((-.1, -.55, 6.3)), np.array((2.6, 3.0, .95)), f.M @ rx(.30) @ ry(-.12), .95, 'team')); cp((2.35, .7, 5.9), (2.5, .7, 5.95), .72, 'gld')                                                  # mu noi do lech phai, sao vang
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):
        sh = f.at((0, 4.2 * s, 8.4)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 4.9, 4.9, V(-.25, .6 * s, -1)); q = lambda t: sh * (1 - t) + el * t; w = lambda t: el * (1 - t) + h2 * t; r = dict(raw=True); o = V(0, .6 * s, .5)
        cp(sh, el, 1.85, 'olv', 1.7, **r); cp(el, w(.45), 1.65, 'olv', 1.5, **r); cp(w(.42), w(.84), 1.3, 'dam', 1.15, **r); cp(w(.84), h2 + unit(h2 - el) * .5, 1.4, 'gan', **r)                                                                  # tay ao xan, gang da
        cp(sh + o + V(0, 0, .6), q(.24) + o, 2.45, 'gia', 2.25, **r); cp(q(.28) + o, q(.50) + o, 2.5, 'team', 2.3, **r); cp(q(.66) + o * .6, q(.80) + o * .6, 1.95, 'dog2', **r)                                                                    # giap vai vien dong, bang tay mau phe
    if P.get('extra'): P['extra'](f)
    return f

goc = C.man; C.man = lambda u, P: reyes(P) if u == 'ltrey' else goc(u, P)
C.GUN['ltrey'] = phong; C.CL['ltrey'] = ('olv', 'olv2', 'gia')

def pose(n, k):
    if n in ('deploy', 'deployed', 'depfire', 'undeploy'):              # nhac sung, cam nong xuong dat, hai binh xi lua
        e = {'deploy': U((k - 3) / 2) if k > 3 else 0., 'deployed': 1., 'depfire': 1., 'undeploy': U(1 - (k + 1) / 6)}[n]; up = {'deploy': U(k / 3) * (1 - e)}.get(n, 0.); hot = (1. if n != 'deploy' or k >= 5 else 0) if n != 'undeploy' else 0
        a = min(1., max(e, up)); W = C.gun('ltrey', lerp(lerp(C.G0, (3.2, -1.6, 9.5), up), (5.2, -.6, 5.2), e), lerp(lerp(C.D0, (.75, .1, .65), up), (.38, .05, -.95), e))
        P = dict(hip=13.5 - 2.8 * e + .3 * up, hx=.2 * e, feet=[C.mix((2.7, 3.1, 0), (3.4, 4.6, 0), a), C.mix((-2.9, -2.9, 0), (-3.6, -4.2, 0), a)], lean=.08 + .24 * e - .14 * up, nod=.10 * e - .15 * up, hands=N2, hot=hot, wpn=W); return C.man('ltrey', P), 4
    if n == 'cheer': h = np.sin(np.pi * k / 7); return C.man('ltrey', dict(hip=13.5, feet=M.WIDE, lean=.08 - .1 * h, hands=[V(1, 6, 19 + 10 * h) if h > .3 else None, None], nod=-.12 * h, hot=0, wpn=C.gun('ltrey', C.G0, C.D0))), 4
    if n == 'idle2': e = U(min(k, 13 - k) / 4); return C.man('ltrey', dict(hip=13.5, feet=M.WIDE, lean=.08, hands=[lerp((5, 1, 16.5), (3.0, 1.6, 26.4), e) if e > .05 else None, None], nod=.12 * e, wpn=C.gun('ltrey', C.mix(C.G0, (3.4, -2.6, 4.0), e), C.mix(C.D0, (1, -.1, -.5), e)))), 4                                              # sua mu noi
    return None

def job(z, to=TO):
    n, (b, _) = next((n, r) for n, r in SEQ.items() if r[0] <= z < sum(r)); j = z - b; k = j if n in ('die1', 'die2') else 0; M.sdf = A.sdf; f, d = pose(n, j) or C.compose('ltrey', C.seq('pafag')[0][n][0] + j)
    f.c = [(a * to, b_ * to, r * to, r2 * to if r2 is not None else None, m) for a, b_, r, r2, m in f.c]; f.b = [(c * to, h * to, R, rd * to, m) for c, h, R, rd, m in f.b]
    q, _ = T.render_fig(f, d, GY, max(0, k - 16) * 4)
    if n == 'drop': q[q == 12] = 0
    return np.concatenate([q, np.zeros((2 * GY - 64, 64), np.uint8)])

if __name__ == '__main__':
    M.setup(sys.argv[1]); M.Y1 = 54; M.MAT.update(C.MAT); M.OK = np.append(M.OK, (2, 9, 15, 237, 238)); T.VAI.update(C.VAI | VAI); nh = 'draft' in sys.argv; S = SEQ
    L = [*range(8), *range(26, 32), *(S['fire'][0] + 6 * d + 2 for d in range(8)), S['idle2'][0] + 6, S['cheer'][0] + 3, S['die1'][0] + 8, S['die2'][0] + 6, S['die1'][0] + 15, S['drop'][0], S['deploy'][0] + 3, S['deployed'][0]] if nh else range(N)
    with Pool() as p: R = dict(zip(L, p.map(job, L, 4)))
    F = [R.get(i, R[0]) for i in range(N)]; shp(f'{sys.argv[2]}/ltrey.shp', F + [b * 0 for b in F]); print('ltrey', 2 * N)
    if nh: np.save(f'{sys.argv[2]}/ltrey.npy', np.stack([R[i] for i in L]))
