"""Camaleon cua Latin Union (ltcml, ltcmld): du kich rung, dung lai theo tranh cua chu mod (tools/cameo_src/camaleon.jpg).
ltcml   mu noi xanh, mat ve ran ri, khan co va bang tay mau phe, ao ran ri xan tay, ba lo cam la, hai binh chay ben hong, AK op go
ltcmld  van nguoi do luc cai trang: khan keo len che mat, sung khoac sau lung, tay xach mot binh chay; dong tac ban la quy xuong dat binh
Xuong, phep dung hinh va cach to dung chung voi make_infantry.py va make_us_troops.py. 221 khung than + 221 khung bong:
0 dung, 8 chay, 56 ban (nhip 3 no sung), 120 nhin quanh, 134 xem ban do / sua khan, 148 an mung, 156 va 176 chet, 196 nhay du, 197 quy (trien khai), 205 dung day, 213 lam viec khi quy.
Chay: python3 tools/make_camaleon.py <palette.json> <thu_muc_ra> [draft]
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_infantry as M, make_us_troops as T
from make_infantry import V, unit, rx, ry, rz, ik, Fig, gait, N2

NF = 221
MAT = dict(ber=(74, 88, 50), ber2=(50, 58, 38), face=(226, 172, 130), arm=(204, 154, 118), hair=(52, 40, 34), pnt=(78, 86, 52), web=(112, 104, 66), web2=(150, 140, 92), pack=(98, 100, 62), roll=(134, 130, 88), roll2=(84, 84, 54),
           leaf=(88, 168, 52), leaf2=(56, 122, 40), can=(150, 154, 164), can2=(84, 88, 98), glow=(255, 150, 30), glow2=(255, 196, 70), gm=(58, 62, 74), gm2=(88, 94, 110), gm3=(126, 134, 152), mag=(52, 56, 66), wd=(186, 104, 44), wd2=(140, 74, 32), glv=(70, 62, 52), bt=(66, 56, 46), sole=(30, 28, 30), buc=(186, 170, 110))
JNG = [(150, 156, 98), (92, 112, 58), (112, 88, 58), (184, 182, 128)]
AK = 1.24                                                                  # dai bang khau M4 cua Ranger

def rifle(f, p, d, up=None, flash=0):
    """AK: bang go, op lot go, op che bui khum, bang dan cong, thuoc ngam cao"""
    k = AK; R = M.frame_of(V(*d)); R = R if up is None else R @ rx(up); g = lambda *q: R @ (V(*q) * k) + np.asarray(p, float); c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * k, m, None if r2 is None else r2 * k, raw=True)
    def bx(q, h, m, a=0., rd=.12): f.box(g(*q), np.array(h) * V(k, 1.05, k), m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R @ ry(a), *f.b[-1][3:])
    bx((-3.2, 0, -.55), (1.9, .5, .75), 'wd', .24); bx((-4.9, 0, -.95), (.35, .5, 1.05), 'wd2', .24); bx((.1, 0, 0), (1.9, .6, .8), 'gm'); c((-1.5, 0, .75), (1.7, 0, .75), .5, 'gm3')
    bx((3.3, 0, -.05), (1.45, .68, .75), 'wd'); c((2.2, 0, .85), (4.6, 0, .85), .5, 'wd'); c((4.6, 0, .7), (6.0, 0, .5), .4, 'gm2'); c((4.8, 0, .1), (8.6, 0, .1), .42, 'gm2'); bx((7.7, 0, .85), (.25, .3, .75), 'gm'); c((8.4, 0, .1), (9.1, 0, .1), .58, 'mag')
    bx((1.15, 0, -1.35), (.62, .42, .9), 'mag', -.18); bx((1.75, 0, -2.6), (.6, .42, .85), 'mag', -.55); bx((-1.0, 0, -1.25), (.4, .4, .75), 'wd2', .2)
    if flash: c((9.7, 0, .1), (11.5, 0, .1), 1.05, 'flash', .25)
    return {1: g(-1.0, 0, -1.2), 0: g(3.2, 0, -.7)}

def ak(p, d):
    return lambda f, P: rifle(f, V(*p) + V(P.get('hx', 0), 0, P['hip']), d, flash=P.get('flash'))

def bottle(f, c, R=np.eye(3), s=1., raw=True):
    """binh chay: vo thep, hai dai den, khe sang cam"""
    q = lambda *z: R @ (V(*z) * s) + np.asarray(c, float); w = lambda a, b, r, m: f.cap(q(*a), q(*b), r * s, m, raw=raw)
    w((0, 0, -1.6), (0, 0, 1.4), 1.0, 'can'); w((0, 0, -.75), (0, 0, .75), 1.16, 'glow'); w((0, 0, -1.7), (0, 0, -1.5), 1.12, 'can2'); w((0, 0, 1.3), (0, 0, 1.5), 1.12, 'can2'); w((0, 0, 2.2), (0, 0, 2.6), .5, 'can2')

def free(right=None, put=None):
    """luc cai trang: tay khong sung, tay phai xach binh chay; put = dat binh xuong dat"""
    def w(f, P):
        h = V(P.get('hx', 0), 0, P['hip'])
        if put is not None: bottle(f, put, s=1.15); return {0: V(*put) + V(-.3, .9, 1.6), 1: V(*put) + V(-.3, -.9, 1.4)}
        r = h + V(*(right or (1.6, -5.0, -1.6))); bottle(f, r - V(0, 0, 2.6), s=1.1); return {1: r, 0: h + V(1.4, 5.0, -1.2)}
    return w

def man(P, D):
    """D = 0 cam sung, 1 cai trang"""
    f = Fig(); f.u = 'ltcml'; cp = f.cap; hip = V(P.get('hx', 0), 0, P['hip']); cl = 'jng'
    for i, s in ((0, 1), (1, -1)):                                      # quan ran ri nhet ung, op goi vai
        h = hip + V(0, 1.9 * s, 0); ft = V(*P['feet'][i]); ank = ft + V(0, 0, 1.6); kn, an = ik(h, ank, 6.6, 6.6, P.get('pole', V(1, .12 * s, .15))); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0])
        cp(h, kn, 2.1, cl, 1.65); cp(kn, kn + d * 3.2, 1.65, cl, 1.8); cp(kn + d * 3.2, an, 1.4, 'bt', 1.3); t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); cp(an - V(0, 0, .5), an + unit(t) * 2.3 - V(0, 0, .6), 1.35, 'bt', 1.1)
        cp(kn + fw * .9 - d * .7, kn + fw * .9 + d * .8, 1.3, 'web', 1.15); q = h * .55 + kn * .45 + V(0, 1.9 * s, 0)
        if i == 0: f.box(q, (1.2, .6, 1.5), 'web', .3)
        elif not D or P.get('put'): bottle(f, h * .82 + kn * .18 + V(1.2, -2.6, 0), rx(-.12)); bottle(f, h * .82 + kn * .18 + V(-1.1, -2.6, -.3), rx(-.12))              # hai binh chay ben hong phai
        else: bottle(f, h * .82 + kn * .18 + V(-.6, -2.6, 0), rx(-.12))
    cp(hip + V(0, -1.2, .3), hip + V(0, 1.2, .3), 2.35, cl); f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip; bx = f.box
    cp((0, 0, 1.5), (0, 0, 1.6), 2.85, 'web'); bx((2.8, 0, 1.5), (.3, .8, .6), 'buc', .1); cp((0, 0, 3), (0, 0, 7.4), 2.55, cl, 3.0)
    for y in (-1.75, 1.75): cp((2.6, y, 4.6), (1.2, y * 1.15, 9.3), .6, 'web2'); cp((-2.5, y, 5.6), (-1.0, y * 1.15, 9.3), .55, 'web2')
    for y in (-2.0, 0, 2.0): bx((2.9, y, 4.0), (.8, .85, 1.3), 'web', .2); bx((3.2, y, 5.5), (.45, .6, .55), 'mag', .1)                                                  # bao dan, bang dan lo len
    bx((-3.4, 0, 6.0), (1.5, 2.5, 2.7), 'pack', .6); cp((-3.9, -2.8, 9.3), (-3.9, 2.8, 9.3), 1.15, 'roll'); cp((-3.9, -2.9, 9.3), (-3.9, -2.8, 9.3), .7, 'roll2'); cp((-3.9, 2.8, 9.3), (-3.9, 2.9, 9.3), .7, 'roll2'); bx((-5.0, 0, 5.8), (.4, 2.0, 1.6), 'team', .2)
    for y, z, dy, dz, m in ((-2.4, 7.4, -3.2, .9, 'leaf'), (-2.6, 5.4, -2.8, -.6, 'leaf2'), (2.4, 7.4, 3.2, .9, 'leaf'), (2.6, 5.4, 2.8, -.6, 'leaf2'), (-1.4, 9.4, -2.0, 2.6, 'leaf2'), (-2.2, 3.8, -1.6, -2.2, 'leaf'), (2.2, 3.8, 1.6, -2.2, 'leaf')): cp((-3.9, y, z), (-4.7, y + dy, z + dz), .9, m, .4)     # la nguy trang: thap hon vai de khong dinh vao mu khi nhin tu truoc
    if D: rifle(f, f.at((-5.6, -.6, 6.6)), f.M @ V(-.1, .62, .78), 1.5)                                                                                        # sung khoac cheo sau lung
    cp((.1, 0, 8.9), (.2, 0, 9.7), 2.35, 'team', 2.0); f.box((2.2, 0, 8.0), (.5, 1.5, .9), 'team', .3); f.box((2.6, 0, 6.9), (.4, .7, .6), 'team', .25); cp((-2.0, 0, 9.5), (-3.2, .9, 9.0), .7, 'team', .45)                                         # khan co, nut buoc sau gay
    nk = f.at((0, 0, 9.4)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4)
    cp((0, 0, -.2), (0, 0, 1.6), 1.25, 'face'); cp((.45, 0, 2.2), (.45, 0, 3.2), 1.95, 'face'); cp((-.45, 0, 2.6), (-.45, 0, 3.4), 2.0, 'hair')
    bx((2.35, 0, 3.35), (.25, 1.2, .25), 'hair', .1)
    if D: cp((.55, 0, 1.5), (.55, 0, 2.1), 2.15, 'team', 2.05)                                                                                                   # khan che mui mieng
    else: bx((2.3, .8, 2.4), (.25, .3, .75), 'pnt', .1); bx((2.3, -.8, 2.4), (.25, .3, .75), 'pnt', .1)                                                                     # vet son mat
    cp((-.1, 0, 4.0), (-.1, 0, 4.15), 2.35, 'ber2'); cp((-.3, .5, 5.0), (-.5, -1.2, 5.2), 2.35, 'ber', 2.5); cp((-.4, -2.4, 4.7), (-.4, -2.5, 4.2), 1.45, 'ber', 1.2); bx((1.75, 1.0, 4.7), (.4, .5, .5), 'buc', .1)                                                      # mu noi lech phai
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):                                      # tay ao xan qua khuyu, gang ho ngon, bang tay mau phe
        sh = f.at((0, 3.5 * s, 8.3)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 4.9, 4.9, V(-.25, .55 * s, -1)); q = lambda t: sh * (1 - t) + el * t; w = lambda t: el * (1 - t) + h2 * t; r = dict(raw=True); o = V(0, .35 * s, .25)
        cp(sh, el, 1.65, cl, 1.4, **r); cp(q(.86), q(1.), 1.6, 'roll', 1.55, **r); cp(el, w(.84), 1.15, 'arm', .95, **r); cp(w(.84), h2 + unit(h2 - el) * .5, 1.15, 'glv', **r); cp(q(.32) + o, q(.70) + o, 1.95, 'team', 1.75, **r)
    return f

U = lambda a: (lambda a: a * a * (3 - 2 * a))(float(np.clip(a, 0, 1))); mix = lambda x, y, a: tuple(V(*x) * (1 - a) + V(*y) * a)
REST, RUN, AIM, RECO = ak((4.6, -1.3, 5.6), (1, .26, -.24)), ak((6.2, -.8, 5.2), (1, .30, -.22)), ak((5.2, -1.7, 9.9), (1, .06, 0)), ak((4.5, -1.7, 10.2), (1, .06, .1))
WIDE, KN = M.WIDE, [(3.4, 2.8, 0), (-6.0, -2.2, .4)]

def low(D, a, work=0., hold=0):
    """quy mot goi: a = 0 dung, 1 quy het co. Cai trang thi dat binh chay; cam sung thi chong sung, tay sua khan"""
    P = dict(hip=13.5 - 5.4 * a, hx=-1.4 * a, feet=[mix(WIDE[0], KN[0], a), mix(WIDE[1], KN[1], a)], toe=[(1, .1, 0), (1 - .5 * a, 0, -a)], lean=.1 + .34 * a, nod=.22 * a, hands=N2)
    if D or hold:
        g = V(6.6, -.4, 2.1); b = V(P['hx'] + 1.6, -5.0, P['hip'] - 4.4); P['wpn'] = free(put=tuple(b * (1 - a) + g * a + V(0, 0, .25 * work))); P['put'] = 1; return man(P, D)
    P['wpn'] = ak(mix((4.6, -1.3, 5.6), (4.2, -2.6, 5.2), a), mix((1, .26, -.24), (1, .1, .5), a)); P['hands'] = [mix((5.6, 2.4, 19), (2.6, .6 + .5 * work, P['hip'] + 9.6), a) if a > .45 else None, None]; return man(P, D)

def compose(D, i):
    rest = free() if D else REST; st = lambda **k: man(dict(dict(hip=13.5, feet=WIDE, lean=.1, hands=N2, wpn=rest), **k), D)
    M.soldier = lambda _, P: man(dict(P, wpn=rest if D and P.get('wpn') is not None else P.get('wpn')), D); M.READY = rest; M.gun_at = (lambda _, f, p, d: bottle(f, V(*p) + V(0, 0, 1), ry(1.4))) if D else (lambda _, f, p, d: rifle(f, V(*p), tuple(d)) and None)
    if i < 8: return st(), i
    if i < 56:
        k = (i - 8) % 6; a = np.cos(np.pi * k / 3); return man(dict(gait(k, lean=M.LEAN), hands=N2, wpn=(lambda f, P: (lambda W: {1: W[1], 0: V(3.2 - 3.6 * a, 4.8, P['hip'] + 2.6)})(free((1.6 + 2.2 * a, -5.0, .2))(f, P))) if D else RUN), D), (i - 8) // 6
    if i < 120:
        k = (i - 56) % 8; d = (i - 56) // 8
        if D: return low(1, (.45, .85, 1, 1, 1, .9, .55, .2)[k], np.sin(k)), d                                   # dat binh chay
        return man(dict(hip=13.2, feet=[(3.2, 2.4, 0), (-3.4, -2.4, 0)], lean=(.05, .1, .12, .04, .12, .05, .1, .08)[k], hands=N2, wpn=(REST, AIM, AIM, RECO, AIM, RECO, AIM, AIM)[k], flash=k in (3, 5)), 0), d
    if i < 134:                                                         # nhin quanh, tay che mat
        k = i - 120; P = dict(look=.8 * np.sin(2 * np.pi * k / 14), nod=.1 * np.sin(np.pi * k / 13)); h = U(min(k - 2, 11 - k) / 2); return st(**dict(P, hands=[V(2.0, 3.4, 25.8) * h + V(3.4, 3.4, 16) * (1 - h), None]) if h > 0 else P), 4
    if i < 148: k = i - 134; h = U(min(k, 13 - k) / 4); return low(D, .92 * h, np.sin(k * 1.3)), 4
    if i < 156:
        k = i - 148; h = np.sin(np.pi * k / 7); return st(hands=[V(1, 5, 19 + 11 * h) if h > .3 else None, None], nod=-.12 * h, wpn=rest if D else ak((2.4, -3.4, 5 + 9.4 * h), (1 - .7 * h, .42 * (1 - h), -.42 + 1.4 * h))), 4
    if i < 196: k = i - 156; return M.death('usrngr', k % 20, k >= 20)
    if i == 196: return st(), 4
    if i < 205: return low(D, U((i - 196) / 5), hold=0), 4
    if i < 213: return low(D, U((212 - i) / 6)), 4
    return low(D, 1, np.sin((i - 213) * .9)), 4

def job(a):
    D, i = a; k = (i - 156) % 20 if 156 <= i < 196 else 0; f, d = compose(D, i); q, _ = T.render_fig(f, d, 32, max(0, k - 16) * 4)
    if i == 196: q[q == 12] = 0
    return q

DRAFT = [*range(8), 20, 22, 23, 32, 34, 35, 80, 83, 85, 88, 91, 107, 122, 126, 139, 152, 164, 172, 182, 199, 204]
if __name__ == '__main__':
    M.setup(sys.argv[1]); M.MAT.update(MAT); M.CAMO['jng'] = JNG; T.VAI.update({'jng', 'pack', 'team', 'ber'}); L = DRAFT if 'draft' in sys.argv else range(NF)
    for D, n in enumerate(('ltcml', 'ltcmld')):
        with Pool() as p: R = dict(zip(L, p.map(job, [(D, i) for i in L], 4)))
        F = [R.get(i, R[0]) for i in range(NF)]; M.write_shp(f'{sys.argv[2]}/{n}.shp', F + [b * 0 for b in F]); print(n, 2 * len(F))
