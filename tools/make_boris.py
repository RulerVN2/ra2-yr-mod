"""Hero Russia: Boris nua nguoi nua may (svbor), ban 163. Cot truyen cua chu mod: Boris duoc che lai thanh cyborg, tay phai la dai bac Tesla; cam hung Volkov cua Mental Omega, hinh tu dung.
Nua trai con la nguoi: mu long, rau quai non, ao khoac, tay tran deo gang. Nua phai la may: chan piston, nguc va vai thep, mat do, khau phao Tesla thay ca cang tay, cuon Tesla nho sau vai.
Cao 34 diem anh, khung hinh va thu tu khung dung chung EBRadSeq (181 khung hinh va 181 khung bong).
Chay: python3 tools/make_boris.py <palette.json> <thu_muc_ra> [draft]
      python3 tools/make_boris.py cameo <thu_muc_ra>              cameo tam, cho tranh cua chu mod
"""
import sys
from multiprocessing import Pool
import numpy as np
from make_orbital_fx import shp
import make_heroes as H, make_commandos as C, make_infantry as M, make_us_troops as T, make_ashigaru as A
from make_infantry import V, unit, rx, ry, rz, ik, Fig, N2

U, lerp = C.U, H.lerp; SEQ, N = C.seq('pafag'); TO = 1.10; GY = H.GY
C.MAT.update(aok=(118, 98, 72), aok2=(88, 74, 56), lon=(128, 112, 94), lon2=(98, 84, 70), rau=(74, 54, 42), dak=(248, 186, 144), thp=(146, 152, 160), thp2=(104, 110, 120), thp3=(182, 188, 196), tes=(104, 160, 255), mdo=(255, 64, 40), bot3=(66, 60, 54), gld=(214, 168, 64))
VAI = {'aok', 'aok2', 'lon'}

def phao(f, p, d, flash=0):
    """dai bac Tesla lien canh tay: hop khoa thep, bon vong cuon day quanh loi xanh, qua cau phong dien giua ba ngam"""
    p = np.asarray(p, float) + f.M @ V(-1.2, -2.5, -.3); g, c, bx = C.tool(f, p, d, 1.30)
    c((-3.2, 0, 0), (-.2, 0, 0), 1.55, 'thp2', 1.75); bx((-1.6, 0, 1.5), (1.4, .7, .5), 'thp', .2); c((-.9, 0, 0), (-.6, 0, 0), 1.95, 'team')
    c((.2, 0, 0), (8.6, 0, 0), 1.30, 'tes', 1.15); [c((x, 0, 0), (x + .5, 0, 0), 1.75 - .04 * x, 'thp2') for x in (.4, 2.7, 5.0, 7.3)]
    for q in (np.pi / 2, np.pi * 7 / 6, np.pi * 11 / 6): c((8.0, 1.35 * np.cos(q), 1.35 * np.sin(q)), (10.6, 1.05 * np.cos(q), 1.05 * np.sin(q)), .42, 'thp3')
    c((9.9, 0, 0), (10.1, 0, 0), .95 + .55 * bool(flash), 'gls')
    if flash: c((11.0, 0, 0), (12.6, 0, 0), 1.2, 'gls', .3)
    return {1: g(-2.6, 0, 0), 0: g(1.0, 1.4, -.6)}

def boris(P):
    f = Fig(); f.u = 'svbor'; cp, bx = f.cap, f.box; hip = V(P.get('hx', 0), 0, P['hip']); F = [V(*q) for q in P['feet']]
    for i, s in ((0, 1), (1, -1)):
        h = hip + V(0, 2.0 * s, 0); ft = F[i] * V(1, 1.08, 1); ank = ft + V(0, 0, 1.6); kn, an = ik(h, ank, 6.6, 6.6, P.get('pole', V(1, .14 * s, .15))); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0]); q = lambda t: h * (1 - t) + kn * t; t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i])
        if i == 0:                                                       # chan nguoi: quan vai, ung cao, vat ao khoac
            cp(h, kn, 2.0, 'aok2', 1.8); cp(kn + d * .8, an, 1.85, 'bot3', 1.7); cp(an - V(0, 0, .4), an + unit(t) * 2.4 - V(0, 0, .5), 1.55, 'bot3', 1.3); cp(q(.0) + V(-.8, .8, 0), q(.95) + V(-1.4, 1.2, -.4), 2.1, 'aok', 2.0)
        else:                                                            # chan may: dui boc thep, khop goi mau phe, hai piston, ban chan thep
            cp(h, q(.72), 1.95, 'thp2', 1.75); bx(q(.42) + fw * .9, (1.0, 1.1, 1.8), 'thp', .4); cp(kn, kn + V(0, .01, 0), 1.75, 'team'); cp(kn + d * 1.2, an - d * .3, .95, 'gm2'); cp(kn + d * 1.6 - fw * 1.0, an - d * .6 - fw * .8, .6, 'thp3'); cp(kn + d * 2.0 + fw * .8, an - d * 1.2 + fw * .7, 1.05, 'thp'); cp(an - V(0, 0, .3), an + unit(t) * 2.5 - V(0, 0, .5), 1.65, 'thp2', 1.35)
    cp(hip + V(-1.4, .8, 0), hip + unit((F[0] + F[1]) / 2 + V(-2.4, .8, 1.5) - hip) * 6.4, 2.1, 'aok', 2.1); cp(hip + V(0, -1.4, .3), hip + V(0, 1.4, .3), 2.5, 'aok2')
    f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip
    cp((0, 0, 1.3), (0, 0, 1.7), 2.8, 'bot3'); bx((2.6, 0, 1.5), (.4, .8, .8), 'gld', .15); cp((0, .4, 2.6), (0, .4, 7.2), 2.7, 'aok', 3.2)
    bx((.4, -1.7, 6.2), (2.8, 1.9, 3.1), 'thp2', .9); bx((2.7, -1.8, 7.2), (.7, 1.5, 1.7), 'thp', .4); cp((3.3, -1.3, 5.4), (3.5, -1.3, 5.4), .85, 'tes'); [cp((2.9, -.6 - .7 * j, 3.6), (3.0, -.6 - .7 * j, 3.6), .4, 'thp3') for j in range(3)]                       # nua nguc thep, loi dien
    for z in (3.6, 5.4, 7.2): cp((3.05, 1.3, z), (3.1, 1.3, z), .42, 'gld')                                                                                                                # nut ao vang ben nguoi
    bx((-3.1, -.3, 6.0), (1.1, 2.5, 2.7), 'gm', .4); bx((-4.3, .8, 6.0), (.35, 1.0, 1.6), 'team', .2); cp((-3.6, -2.0, 8.0), (-3.9, -2.4, 13.2), .7, 'gm2'); [cp((-3.6 - .06 * j, -2.0 - .08 * j, 9.0 + 1.35 * j), (-3.6 - .06 * j, -2.0 - .08 * j, 9.25 + 1.35 * j), 1.35 - .12 * j, 'thp') for j in range(3)]; cp((-3.95, -2.45, 14.0), (-3.95, -2.45, 14.1), 1.15, 'gls')   # cuon Tesla nho sau vai phai
    cp((-3.4, -2.6, 5.0), (-1.2, -4.4, 6.0), .6, 'tes')
    nk = f.at((0, 0, 9.4)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4)
    cp((.1, 0, -.4), (.1, 0, .5), 2.85, 'team', 2.4)                                                                                                                                        # khan quang mau phe
    cp((.1, 0, 2.7), (-.05, 0, 3.7), 2.05, 'dak'); bx((1.75, .85, 3.0), (.4, .85, .75), 'dak', .3); bx((1.2, .5, 1.45), (1.2, 1.6, .85), 'rau', .6); bx((1.1, -1.25, 2.6), (1.05, .85, 1.75), 'thp', .4); cp((2.15, -.95, 3.5), (2.25, -.95, 3.5), .62, 'mdo'); cp((2.0, .9, 3.45), (2.05, .9, 3.45), .35, 'rau')
    cp((-.25, 0, 4.9), (-.3, 0, 5.7), 2.65, 'lon', 2.45); bx((1.75, 0, 5.15), (.75, 2.0, .85), 'lon2', .5); cp((2.55, 0, 5.3), (2.65, 0, 5.3), .72, 'mdo')                                         # mu long, sao do
    cp((-.3, 2.35, 4.6), (-.2, 2.5, 2.2), 1.05, 'lon2', .9); cp((-.3, -2.35, 4.6), (-.3, -2.4, 3.2), 1.05, 'lon2')
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):
        sh = f.at((0, 4.1 * s, 8.4)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 4.9 if i == 0 else 3.6, 4.9 if i == 0 else 3.2, V(-.25, .6 * s, -1)); q = lambda t: sh * (1 - t) + el * t; w = lambda t: el * (1 - t) + h2 * t; r = dict(raw=True); o = V(0, .6 * s, .5)
        if i == 0: cp(sh, el, 1.85, 'aok', 1.65, **r); cp(el, h2, 1.6, 'aok', 1.35, **r); cp(w(.70), w(.76), 1.7, 'lon', **r); cp(w(.86), h2 + unit(h2 - el) * .5, 1.35, 'bot3', **r); cp(sh + V(0, .7, .9), q(.22) + V(0, .8, .4), 2.0, 'team', 1.9, **r)
        else: cp(sh, el, 1.6, 'gm2', 1.5, **r); cp(el, h2, 1.5, 'thp2', 1.6, **r); cp(sh + o + V(0, 0, .8), q(.45) + o, 2.75, 'thp', 2.5, **r); cp(sh + o * 1.6 + V(0, 0, 1.5), sh + o * 1.8 + V(0, 0, .4), 2.3, 'team', **r)                              # vai thep, nap mau phe
    if P.get('extra'): P['extra'](f)
    return f

goc = C.man; C.man = lambda u, P: boris(P) if u == 'svbor' else goc(u, P)
C.GUN['svbor'] = phao; C.CL['svbor'] = ('aok', 'aok2', 'lon')

def pose(n, k):
    st = lambda **q: (C.man('svbor', dict(dict(hip=13.5, feet=M.WIDE, lean=.08, hands=[V(1.2, 6.2, 11.5), None], wpn=C.gun('svbor', C.G0, C.D0)), **q)), 4)                                # tay trai buong, tay phao chuc xuong
    if n in ('ready', 'drop'): return st()[0], k if n == 'ready' else 4
    if n == 'walk': j = k % 6; w = np.sin(np.pi / 3 * j); return C.man('svbor', dict(M_gait(j), hands=[V(1.0 + 3.6 * w, 5.8, 12.6 + .8 * abs(w)), None], wpn=C.gun('svbor', (5.2, -1.0, 5.2 + .3 * abs(w)), (1, .12, -.22)))), k // 6
    if n == 'idle1': return st(look=.8 * np.sin(2 * np.pi * k / 14), nod=.08 * np.sin(np.pi * k / 13))
    if n == 'idle2': e = U(min(k, 13 - k) / 4); return st(hands=[lerp((1.2, 6.2, 11.5), (6.4, .2, 20.6), e), None], nod=.22 * e, look=-.15 * e, wpn=C.gun('svbor', C.mix(C.G0, (4.6, -1.0, 7.4), e), C.mix(C.D0, (.8, .75, .35), e)))                              # nang phao len ngam
    if n == 'cheer': h = np.sin(np.pi * k / 7); return st(lean=.08 - .1 * h, nod=-.12 * h, wpn=C.gun('svbor', C.mix(C.G0, (3.4, -2.0, 9.5), h), C.mix(C.D0, (.35, -.1, 1.), h)))                                                                               # gio phao len troi
    return None
def M_gait(j): return C.gait(j, .92, lean=M.LEAN)

def job(z, to=TO):
    n, (b, _) = next((n, r) for n, r in SEQ.items() if r[0] <= z < sum(r)); j = z - b; k = j if n in ('die1', 'die2') else 0; M.sdf = A.sdf; f, d = pose(n, j) or C.compose('svbor', z)
    f.c = [(a * to, b_ * to, r * to, r2 * to if r2 is not None else None, m) for a, b_, r, r2, m in f.c]; f.b = [(c * to, h * to, R, rd * to, m) for c, h, R, rd, m in f.b]
    q, _ = T.render_fig(f, d, GY, max(0, k - 16) * 4)
    if n == 'drop': q[q == 12] = 0
    return np.concatenate([q, np.zeros((2 * GY - 64, 64), np.uint8)])

def tuong():
    """tuong ban than cho cameo: ti le nguoi that hon linh trong game. x ra truoc, y sang trai cua Boris, z len; goc o giua mat"""
    f = Fig(); cp = lambda a, b, q, m, q2=None: f.cap(V(*a), V(*b), q, m, q2, raw=True); bx = lambda c, h, m, rd=.2, R=np.eye(3): f.b.append((V(*c), np.array(h, float), R, rd, m)); non = lambda a, b, q, m, q2: f.c.append((V(*a), V(*b), q, q2, 'hat_' + m))
    # mu long: chop tron, vanh long lat len truoc tran, hai tai mu ru xuong, sao do vien vang
    cp((-.4, 0, 1.7), (-.5, 0, 2.5), 2.45, 'long', 2.25); bx((1.55, 0, 1.75), (.62, 1.95, .78), 'long2', .45, ry(-.10)); [bx((-.35, 2.28 * y, .15), (1.05, .42, 1.75), 'long2', .4, rx(.10 * y)) for y in (-1, 1)]
    bx((2.22, 0, 1.85), (.12, .46, .46), 'gld', .08, rx(np.pi / 4)); bx((2.24, 0, 1.85), (.12, .46, .46), 'gld', .08); bx((2.36, 0, 1.85), (.08, .3, .3), 'do', .06)
    # mat nguoi ben trai, tam thep va mat do ben phai, rau quai non
    cp((-.2, 0, .7), (-.1, 0, -.5), 1.95, 'da', 1.8); bx((1.35, .35, .05), (.55, 1.25, .75), 'da', .45); cp((1.95, .05, .25), (2.2, .05, -.35), .26, 'da', .36); bx((1.75, .85, .62), (.35, .62, .16), 'rau', .12); cp((1.86, .85, .22), (1.9, .85, .22), .2, 'den')
    bx((1.15, .15, -1.15), (.95, 1.45, .72), 'rau', .55); bx((.2, .6, -.9), (1.2, 1.35, .9), 'rau', .5); bx((1.93, .35, -.62), (.3, .72, .17), 'rau', .14)
    bx((1.15, -.95, .15), (.95, .85, 1.05), 'thep', .35); bx((.7, -1.2, -.85), (1.05, .7, .6), 'thep2', .3); cp((1.95, -.85, .3), (2.12, -.85, .3), .46, 'den'); cp((2.2, -.85, .3), (2.28, -.85, .3), .27, 'mdo'); [cp((1.95, -.5 - .55 * k, -.55), (2.0, -.5 - .55 * k, -.55), .12, 'gld') for k in range(2)]
    cp((.5, -1.9, -.4), (.2, -2.2, -2.2), .2, 'day'); cp((.0, -2.0, -.2), (-.4, -2.3, -2.2), .2, 'do')
    # khan do, ao khoac co long, nua nguc thep
    cp((.35, -.1, -2.3), (.45, .1, -2.35), 1.95, 'do'); bx((1.7, .5, -2.9), (.7, .9, .55), 'do', .35, rx(.3)); bx((2.0, .9, -4.1), (.35, .55, 1.2), 'do', .25, rx(.12))
    bx((-.5, .4, -6.6), (2.5, 3.6, 3.5), 'vai', 1.5); cp((-.6, 3.2, -4.2), (-.6, 4.9, -5.0), 1.6, 'vai', 1.6); bx((1.4, 2.35, -4.0), (.8, .75, 1.7), 'long', .5, rx(.40)); bx((.0, 3.1, -3.1), (1.4, .9, .6), 'long', .5, rx(-.35)); cp((-.6, 5.2, -5.6), (.6, 5.3, -9.2), 1.55, 'vai', 1.4)
    for z in (-5.6, -7.2): cp((2.15, 1.6, z), (2.3, 1.6, z), .24, 'gld')
    bx((.3, -2.0, -6.1), (2.2, 2.0, 2.9), 'thep2', .9); bx((2.1, -1.5, -5.2), (.5, 1.35, 1.2), 'thep', .35); [bx((2.35, -1.4, -6.9 - .5 * k), (.3, 1.3, .16), 'den', .08) for k in range(3)]; bx((2.62, -1.5, -5.1), (.12, .75, .22), 'do', .08)
    # vai thep phai: nap tron nhieu lop, khop do
    cp((-.5, -5.0, -4.7), (-.5, -5.5, -5.6), 2.15, 'thep2', 2.0); bx((-.4, -4.7, -3.15), (1.9, 1.75, .4), 'thep', .35, rx(.42)); bx((-.4, -6.1, -4.2), (1.9, 1.0, .36), 'do', .3, rx(1.0)); [cp((x, -4.6, -2.68), (x, -4.6, -2.62), .2, 'gld') for x in (-1.6, .8)]
    # cuon Tesla nho sau vai
    cp((-3.0, -3.6, -6.0), (-3.0, -3.6, 1.6), .5, 'thep2'); [non((-3.0, -3.6, -2.2 + 1.0 * k), (-3.0, -3.6, -1.85 + 1.0 * k), 1.25 - .14 * k, 'dong', 1.25 - .14 * k) for k in range(4)]; cp((-3.0, -3.6, 2.3), (-3.0, -3.6, 2.35), .78, 'dien')
    # khau phao Tesla thay cang tay, dua cheo truoc nguc
    d = unit(V(.55, .78, .34)); n = unit(np.cross(V(0, 0, 1), d)); R = np.stack([d, n, np.cross(d, n)], 1); o = V(4.0, -1.6, -8.2); g = lambda *q: o + R @ V(*q)
    cp((-.4, -5.4, -6.0), g(-3.0, 0, -.2), 1.35, 'thep2', 1.5); non(g(-3.4, 0, 0), g(-.6, 0, 0), 1.45, 'thep2', 1.7); non(g(-.6, 0, 0), g(-.25, 0, 0), 1.9, 'do', 1.9); bx(g(-1.9, 0, 1.55), (1.1, .5, .3), 'thep', .15, R)
    cp(g(-.2, 0, 0), g(4.6, 0, 0), .86, 'dien'); [non(g(x, 0, 0), g(x + .5, 0, 0), 1.5, 'dong', 1.5) for x in (.2, 1.4, 2.6)]; non(g(3.8, 0, 0), g(4.5, 0, 0), 1.6, 'thep', 1.45)
    for q in np.arange(np.pi / 2, 6.5, 2 * np.pi / 3): cp(g(4.4, 1.25 * np.cos(q), 1.25 * np.sin(q)), g(6.6, .95 * np.cos(q), .95 * np.sin(q)), .30, 'thep', .16)
    cp(g(5.7, 0, 0), g(5.75, 0, 0), .74, 'dien')
    return f

def cameo(out):
    from make_orlov import chan_dung
    MAU = {'long': (104, 88, 72), 'long2': (124, 106, 88), 'gld': (206, 156, 58), 'do': (150, 32, 28), 'da': (214, 160, 128), 'rau': (62, 44, 34), 'den': (28, 29, 33), 'thep': (128, 134, 140), 'thep2': (76, 82, 90), 'mdo': (255, 60, 40), 'day': (40, 40, 44), 'vai': (92, 78, 56), 'dien': (120, 200, 255), 'dong': (150, 96, 56)}; MAU |= {'hat_' + k: MAU[k] for k in ('thep', 'thep2', 'do', 'dong')}
    chan_dung(out, tuong(), MAU, 'svbor', 'BORIS', goc=-6, cao=-2.9, rong=18.6, sang=('dien', 'mdo'), quang=(20, 50, 84))

if __name__ == '__main__':
    if sys.argv[1] == 'cameo': cameo(sys.argv[2]); sys.exit()
    M.setup(sys.argv[1]); M.Y1 = 54; M.MAT.update(C.MAT); M.OK = np.append(M.OK, (2, 9, 15, 237, 238)); T.VAI.update(C.VAI | VAI); nh = 'draft' in sys.argv; S = SEQ
    L = [*range(8), *range(26, 32), *(S['fire'][0] + 6 * d + 2 for d in range(8)), S['idle2'][0] + 6, S['cheer'][0] + 3, S['die1'][0] + 8, S['die2'][0] + 6, S['die1'][0] + 15, S['drop'][0]] if nh else range(N)
    with Pool() as p: R = dict(zip(L, p.map(job, L, 4)))
    F = [R.get(i, R[0]) for i in range(N)]; shp(f'{sys.argv[2]}/svbor.shp', F + [b * 0 for b in F]); print('svbor', 2 * N)
    if nh: np.save(f'{sys.argv[2]}/svbor.npy', np.stack([R[i] for i in L]))
