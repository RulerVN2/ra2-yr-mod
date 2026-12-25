"""Frost Ashigaru (Pacific, ID PAFAG), lap lai theo tranh cua chu mod (tools/cameo_src/ashigaru.jpg):
non jingasa rong bang thep trang co mang mau phe, mat na kinh sang, hai binh lanh sau lung, giap vai xep lop, sung Cryo nong boc luoi co binh dung dich va ong dan.
Xuong, tu the, cach to va thu tu khung dung chung voi bon linh ban 144 (make_commandos.py).
Chay: python3 tools/make_ashigaru.py <palette.json> <thu_muc_ra> [draft]
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_commandos as C, make_infantry as M, make_us_troops as T
from make_infantry import V, unit, rx, ry, rz, ik, Fig

U = 'pafag'
C.MAT.update(aow=(172, 178, 190), aow2=(128, 134, 150), aow3=(208, 214, 224), hatw=(150, 157, 172), hatw2=(96, 102, 124), tank=(112, 126, 142), brn=(104, 86, 62), shr=(58, 60, 70))

SDF0 = M.sdf
def sdf(prims, p):
    """them khoi non: cap co vat lieu bat dau bang 'hat' la hinh non dac, day tai a (ban kinh r), dinh tai b (ban kinh r2)"""
    n = len(prims[0]); cone = [i for i, q in enumerate(prims[0]) if q[4].startswith('hat')]
    if not cone: return SDF0(prims, p)
    far = V(0, 0, 1e4); best, idx = SDF0(([(far, far + 1, 1, 1, q[4]) if i in cone else q for i, q in enumerate(prims[0])], prims[1]), p)
    for i in cone:
        a, b, r, r2, _ = prims[0][i]; ax = b - a; H = np.linalg.norm(ax); ax = ax / H; q = p - a; t = q @ ax; rho = np.linalg.norm(q - t[:, None] * ax, axis=1); k = (r - r2) / H; c = 1 / np.sqrt(1 + k * k)
        d = np.maximum.reduce([(rho - (r - k * t)) * c, -t, t - H]) * .9; m = d < best; best[m] = d[m]; idx[m] = i
    return best, idx

def cryo(f, p, d, flash=0):
    """sung Cryo: than trang co quai xach, nong boc luoi to, dau nong sang, binh dung dich duoi than, ong dan vong ve bang sung"""
    g, c, bx = C.tool(f, p, d, 1.26)
    bx((-3.5, 0, -.1), (1.2, .5, .8), 'aow2', .2); bx((-4.7, 0, -.4), (.35, .55, 1.25), 'frm'); bx((0, 0, .1), (2.2, .72, .95), 'aow', .2); bx((-.2, 0, -.9), (1.7, .5, .35), 'frm')
    c((-1.4, 0, 1.9), (1.5, 0, 1.9), .42, 'gm2'); c((-1.4, 0, 1.0), (-1.4, 0, 1.9), .36, 'gm2'); c((1.5, 0, 1.0), (1.5, 0, 1.9), .36, 'gm2')
    c((2.2, 0, .1), (4.4, 0, .1), .72, 'gm'); bx((3.3, 0, -.75), (1.1, .6, .4), 'brn', .15); c((4.8, 0, .1), (7.6, 0, .1), 1.02, 'shr'); c((5.4, 0, .75), (7.0, 0, .75), .42, 'gm3'); c((7.7, 0, .1), (7.9, 0, .1), 1.05, 'gm2'); c((8.5, 0, .1), (8.7, 0, .1), .62, 'gls')
    c((1.4, 0, -1.3), (1.4, 0, -1.5), .95, 'gm2'); c((1.4, 0, -2.2), (1.4, 0, -3.0), .95, 'gls'); c((1.4, 0, -3.8), (1.4, 0, -3.9), .92, 'gm'); bx((-1.2, 0, -1.4), (.4, .42, .8), 'frm')
    for a, b in (((-2.6, -.8, .1), (-3.6, -1.9, -1.6)), ((-3.6, -1.9, -1.6), (-2.2, -1.9, -3.2)), ((-2.2, -1.9, -3.2), (.6, -.8, -3.6))): c(a, b, .38, 'hos')
    if flash: c((9.6, 0, .1), (11.4, 0, .1), 1.15, 'gls', .3)
    return {1: g(-1.2, 0, -1.3), 0: g(3.4, 0, -.9)}

def man(P):
    f = Fig(); f.u = U; cp, bx = f.cap, f.box; hip = V(P.get('hx', 0), 0, P['hip']); cl, cl2 = 'idg2', 'nvy2'
    for i, s in ((0, 1), (1, -1)):                                      # chan: vai sam, giap ong trang, goi mau phe
        h = hip + V(0, 1.9 * s, 0); ft = V(*P['feet'][i]); ank = ft + V(0, 0, 1.6); kn, an = ik(h, ank, 6.6, 6.6, P.get('pole', V(1, .12 * s, .15))); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0])
        cp(h, kn, 2.1, cl, 1.75); cp(kn, an, 1.6, cl, 1.35); t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); cp(an - V(0, 0, .5), an + unit(t) * 2.3 - V(0, 0, .6), 1.35, 'bt', 1.1)
        cp(kn + fw * .9 - d * .7, kn + fw * .9 + d * .7, 1.5, 'team', 1.35); cp(kn + d * 2.0 + fw * .5, an - d * .5 + fw * .5, 1.55, 'aow2', 1.4); cp(kn + d * 3.2 + fw * .7, kn + d * 3.4 + fw * .7, 1.62, 'nvy3')
        bx(h * .66 + kn * .34 + V(.8, 1.5 * s, .2), (1.4, .55, 1.8), 'aow2', .2); bx(h * .5 + kn * .5 + V(1.0, 1.7 * s, -.2), (1.45, .5, .4), 'team', .12)                                  # kusazuri: vat giap hong
    cp(hip + V(0, -1.2, .3), hip + V(0, 1.2, .3), 2.4, cl); f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip
    cp((0, 0, 1.4), (0, 0, 1.6), 2.85, 'brn'); cp((0, 0, 3), (0, 0, 7.4), 2.6, cl, 3.1)
    bx((.3, 0, 6.6), (2.8, 2.85, 2.3), 'aow', .8); bx((3.05, 0, 7.3), (.45, 1.9, 1.1), 'aow3', .3); bx((3.4, 0, 7.5), (.2, .8, .3), 'gls', .1)                                           # giap nguc trang, bung ba lop
    for z, m in ((2.9, 'aow2'), (4.1, 'nvy3')): bx((2.75, 0, z), (.5, 2.3, .5), m, .2)
    for y in (-2.0, 2.0): cp((2.7, y, 6.4), (.4, y * 1.1, 9.4), .52, 'brn')
    bx((-3.0, 0, 6.0), (.9, 2.3, 2.6), 'gm', .4); bx((-4.6, 0, 6.6), (.4, .75, 1.7), 'team', .15)                                                                                    # hai binh lanh lon, van va ong noi
    for y in (-2.0, 2.0): cp((-4.4, y, 3.8), (-4.4, y, 8.4), 1.62, 'tank'); cp((-4.4, y, 5.5), (-4.4, y, 6.6), 1.7, 'gls'); cp((-4.4, y, 9.9), (-4.4, y, 11.0), .55, 'gm3'); cp((-4.4, y - .8, 11.3), (-4.4, y + .8, 11.3), .5, 'gm2')
    cp((-4.2, -3.4, 4.0), (-1.6, -4.4, 2.0), .45, 'hos')
    nk = f.at((0, 0, 9.4)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4); cp((0, 0, -.2), (0, 0, 1.6), 1.5, cl2)
    cp((-.1, 0, 3.4), (-.1, 0, 3.8), 2.45, 'nvy2'); cp((.5, 0, 1.9), (.5, 0, 2.7), 1.95, 'aow2'); bx((2.1, 0, 3.0), (.55, 1.75, .6), 'gls', .22); bx((2.35, 0, 1.6), (.6, 1.1, .75), 'aow', .3)
    for y in (-2.35, 2.35): cp((-.1, y, 2.6), (-.1, y * 1.06, 2.6), .85, 'frm')
    A = V(.15, 0, 4.0); B = V(-.35, 0, 8.2); R0 = 6.5; H0 = 4.2                                                                                                                   # non jingasa: ban kinh vanh 6,5, cao 4,2, dinh nhon
    cp(A - V(0, 0, .5), A + V(0, 0, .1), R0 - .1, 'hatw2', R0); cp(A + V(0, 0, .1), B, R0, 'hatw', .25); sl = np.arctan2(H0, R0)
    for a, m, q, w, l in ((0, 'team', .38, 2.0, 1.75), (np.pi, 'team', .38, 2.0, 1.75), (np.pi / 2, 'hatw2', .34, 1.6, 1.2), (-np.pi / 2, 'hatw2', .34, 1.6, 1.2)):                  # mang mau phe truoc sau, mang xanh tham hai ben
        r = R0 * (1 - q); bx(A + V(np.cos(a) * r, np.sin(a) * r, H0 * q + .1), (l, w, .22), m, .1, rz(a) @ ry(sl))
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):
        sh = f.at((0, 3.6 * s, 8.3)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 4.9, 4.9, V(-.25, .55 * s, -1)); q = lambda t: sh * (1 - t) + el * t; w = lambda t: el * (1 - t) + h2 * t; r = dict(raw=True); o = V(0, .4 * s, .3)
        cp(sh, el, 1.65, cl, 1.4, **r); cp(el, h2, 1.35, cl, 1.05, **r); cp(w(.84), h2 + unit(h2 - el) * .5, 1.15, 'glv', **r)
        for a, m in ((-.05, 'aow2'), (.2, 'team'), (.36, 'nvy3'), (.46, 'team'), (.62, 'aow2')): cp(q(a) + o * 1.4 + V(0, 0, .3), q(a + .07) + o * 1.4, 2.05 if m != 'team' else 2.2, m, **r)
        cp(w(.12), w(.72), 1.55, 'aow', 1.3, **r)
    if P.get('extra'): P['extra'](f)
    return f

goc = C.man; C.man = lambda u, P: man(P) if u == U else goc(u, P)
C.GUN[U] = cryo; C.CL[U] = ('idg2', 'nvy2', 'nvy3')
def seq(): return C.seq(U)
def job(i):
    S, _ = seq(); n, (b, _) = next((n, r) for n, r in S.items() if r[0] <= i < sum(r)); k = i - b if n in ('die1', 'die2') else 0
    M.sdf = sdf; f, d = C.compose(U, i); q, _ = T.render_fig(f, d, 32, max(0, k - 16) * 4)
    if n == 'drop': q[q == 12] = 0
    return q

if __name__ == '__main__':
    M.setup(sys.argv[1]); M.MAT.update(C.MAT); M.OK = np.append(M.OK, (2, 9, 15, 237, 238)); T.VAI.update(C.VAI); S, n = seq(); nh = 'draft' in sys.argv
    L = [*range(8), *range(26, 32), *(S['fire'][0] + 6 * d + 2 for d in range(8)), S['idle2'][0] + 6, S['cheer'][0] + 3, S['die1'][0] + 8, S['die2'][0] + 6, S['die1'][0] + 15, S['drop'][0]] if nh else range(n)
    with Pool() as p: R = dict(zip(L, p.map(job, L, 4)))
    F = [R.get(i, R[0]) for i in range(n)]; M.write_shp(f'{sys.argv[2]}/{U}.shp', F + [b * 0 for b in F]); print(U, 2 * n, S)
    if nh: np.save(f'{sys.argv[2]}/{U}.npy', np.stack([R[i] for i in L]))
