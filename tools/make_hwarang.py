"""Hwarang Grenadier cua Pacific Coalition (pagrn), linh phong luu cap 2, dung theo tranh cua chu mod (tools/cameo_src/hwarang.jpg):
mu kin xam nhat co kinh lam ngang mat, mat na che mieng, ao giap o-liu nhieu tui, giap vai mau phe, op goi va op ong chan xam, ba lo co an-ten va hai binh tron, sung phong luu o quay 40 mm.
Xuong, tu the va cach to dung chung voi make_infantry.py va make_us_troops.py. 197 khung than + 197 khung bong, thu tu nhu SVTroopSeq:
0 dung, 8 chay, 56 ban (no o khung 3), 120 nhin quanh, 134 nap dan, 148 an mung, 156 va 176 chet, 196 nhay du.
Chay: python3 tools/make_hwarang.py <palette.json> <thu_muc_ra> [draft]
      python3 tools/make_hwarang.py <normals.json> <thu_muc_ra> dan      chi dung qua luu dan pagsh.vxl/.hva
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_infantry as M, make_us_troops as T
from make_infantry import V, unit, rx, ry, rz, ik, Fig, gait, N2

NF = 197
MAT = dict(sui=(66, 70, 84), pla=(130, 136, 152), pla2=(98, 104, 120), pla3=(156, 162, 178), ves=(98, 100, 74), ves2=(128, 128, 96), pou=(80, 82, 60), pck=(86, 90, 98), gls=(84, 236, 246), msk=(74, 84, 108), glv=(54, 56, 64), bt=(62, 58, 54), sole=(30, 28, 30), gm=(58, 62, 70), gm2=(92, 96, 104), gm3=(132, 136, 146), drm=(84, 84, 80), drm2=(176, 164, 122), stk=(116, 108, 78), can=(150, 146, 112))

def mgl(f, p, d, up=None, flash=0, mo=0):
    """sung phong luu: nong to co ray, o quay sau vien, tay nam truoc, bang rut, kinh ngam lam. mo: bat o quay ra khi nap"""
    k = 1.24; R = M.frame_of(V(*d)); R = R if up is None else R @ rx(up); g = lambda *q: R @ (V(*q) * k) + np.asarray(p, float); c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * k, m, None if r2 is None else r2 * k, raw=True)
    def bx(q, h, m, rd=.12): f.box(g(*q), np.array(h) * V(k, 1.05, k), m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R, *f.b[-1][3:])
    c((-4.6, 0, .3), (-1.6, 0, .4), .5, 'stk'); bx((-4.9, 0, -.3), (.45, .5, 1.2), 'stk', .2); bx((-1.2, 0, .2), (.7, .6, .9), 'gm'); bx((-1.4, 0, -1.2), (.4, .4, .8), 'gm')
    y = -1.7 * mo; c((-.4, y, -.1), (2.1, y, -.1), 1.9, 'drm'); c((.3, y, -.1), (.6, y, -.1), 2.05, 'drm2'); c((1.4, y, -.1), (1.6, y, -.1), 2.0, 'gm2'); c((2.1, y, -.1), (2.3, y, -.1), 1.3, 'gm')
    c((2.3, 0, .5), (6.6, 0, .5), .86, 'gm'); bx((4.2, 0, 1.25), (1.7, .4, .25), 'stk'); c((6.4, 0, .5), (7.8, 0, .5), 1.12, 'gm2'); c((7.7, 0, .5), (8.0, 0, .5), .72, 'sole'); bx((4.9, 0, -1.0), (.35, .4, .95), 'gm')
    bx((.7, 0, 1.75), (1.6, .3, .2), 'gm2'); c((.2, 0, 2.4), (1.7, 0, 2.4), .6, 'gm'); c((1.8, 0, 2.4), (2.0, 0, 2.4), .5, 'gls')
    if flash: c((8.6, 0, .5), (9.8, 0, .5), .9, 'flash', .35)
    return {1: g(-1.4, 0, -1.2), 0: g(4.9, 0, -.9)}

def gun(p, d, **k): return lambda f, P: mgl(f, V(*p) + V(P.get('hx', 0), 0, P['hip']), d, flash=P.get('flash'), **k)

def man(P):
    f = Fig(); f.u = 'pagrn'; cp = f.cap; hip = V(P.get('hx', 0), 0, P['hip']); cl = 'sui'
    for i, s in ((0, 1), (1, -1)):                                      # quan den, op goi, op ong chan co vach mau phe
        h = hip + V(0, 1.9 * s, 0); ft = V(*P['feet'][i]); ank = ft + V(0, 0, 1.6); kn, an = ik(h, ank, 6.6, 6.6, P.get('pole', V(1, .12 * s, .15))); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0])
        cp(h, kn, 2.1, cl, 1.65); cp(kn, an, 1.6, cl, 1.35); t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); cp(an - V(0, 0, .5), an + unit(t) * 2.3 - V(0, 0, .6), 1.35, 'bt', 1.1)
        cp(kn + fw * 1.0 - d * .8, kn + fw * 1.0 + d * .8, 1.45, 'pla3', 1.25); cp(kn + d * 2.2 + fw * .5, an - d * .9 + fw * .5, 1.5, 'pla', 1.35); cp(kn + d * 2.3 + fw * .6, kn + d * 2.7 + fw * .6, 1.6, 'team')
        q = h * .5 + kn * .5 + V(0, 1.9 * s, 0); f.box(q, (1.3, .65, 1.6), 'pla2' if i == 0 else 'pou', .3)
    cp(hip + V(0, -1.2, .3), hip + V(0, 1.2, .3), 2.35, cl); f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip; bx = f.box
    bx((2.2, 0, .2), (.5, 1.0, 1.1), 'pla2', .3); cp((0, 0, 1.6), (0, 0, 1.7), 2.8, 'pou'); cp((0, 0, 3), (0, 0, 7.4), 2.55, cl, 3.0); bx((.2, 0, 6.0), (2.6, 2.75, 2.8), 'ves', .8)
    for y in (-1.8, 1.8): cp((2.7, y, 5.8), (1.2, y * 1.12, 9.3), .5, 'ves2')
    for y in (-2.0, 0, 2.0): bx((3.1, y, 4.2), (.7, .8, 1.25), 'pou', .2); bx((3.5, y, 5.0), (.4, .7, .3), 'ves2', .1)
    bx((3.0, 0, 7.2), (.4, 1.4, .8), 'ves2', .2)
    bx((-3.5, 0, 6.4), (1.5, 2.5, 3.0), 'pck', .6); bx((-5.0, 0, 7.0), (.4, 1.9, 1.5), 'team', .2); cp((-4.2, -2.2, 3.4), (-4.2, 2.2, 3.4), 1.05, 'can'); cp((-4.2, -.4, 3.4), (-4.2, .4, 3.4), 1.2, 'gm'); cp((-3.4, -2.3, 9.0), (-3.6, -2.5, 14.6), .32, 'gm')
    nk = f.at((0, 0, 9.4)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4)
    cp((0, 0, -.2), (0, 0, 1.6), 1.4, cl); cp((.35, 0, 2.2), (.35, 0, 3.0), 2.05, 'msk'); bx((2.0, 0, 1.6), (.8, 1.2, .8), 'pla2', .35)                                         # mat na
    cp((-.2, 0, 4.0), (-.35, 0, 4.7), 2.7, 'pla', 2.4); cp((-.4, 0, 5.4), (-.5, 0, 5.6), 2.0, 'pla3', 1.7); bx((1.9, 0, 4.55), (.7, 1.9, .3), 'pla3', .2); bx((2.05, 0, 3.15), (.85, 2.1, .72), 'gls', .25); bx((1.9, 0, 5.4), (.5, .6, .6), 'gm', .15)     # mu, kinh lam
    for y in (-2.4, 2.4): cp((-.1, y, 3.0), (-.1, y * 1.08, 3.0), 1.0, 'pla2')
    cp((-2.6, 0, 4.4), (-2.7, 0, 4.5), .9, 'team')
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):                                      # giap vai mau phe vien xam, op cang tay
        sh = f.at((0, 3.6 * s, 8.3)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 4.9, 4.9, V(-.25, .55 * s, -1)); q = lambda t: sh * (1 - t) + el * t; w = lambda t: el * (1 - t) + h2 * t; r = dict(raw=True); o = V(0, .4 * s, .3)
        cp(sh, el, 1.6, cl, 1.35, **r); cp(q(.86), q(1.), 1.55, 'pla2', 1.45, **r); cp(w(.1), w(.72), 1.5, 'pla', 1.25, **r); cp(w(.84), h2 + unit(h2 - el) * .5, 1.15, 'glv', **r)
        cp(sh + o + V(0, 0, .4), q(.34) + o, 2.15, 'team', 1.95, **r); cp(q(.44) + o * .9, q(.5) + o * .9, 1.95, 'pla3', **r)
    return f

U = lambda a: (lambda a: a * a * (3 - 2 * a))(float(np.clip(a, 0, 1))); mix = lambda x, y, a: tuple(V(*x) * (1 - a) + V(*y) * a)
REST, RUN, AIM, RECO = gun((4.4, -1.5, 5.0), (1, .28, -.26)), gun((5.8, -1.0, 4.8), (1, .30, -.20)), gun((4.8, -1.8, 8.4), (1, .06, .16)), gun((3.7, -1.8, 8.9), (1, .06, .30))

def compose(i):
    st = lambda **k: man(dict(dict(hip=13.5, feet=M.WIDE, lean=.08, hands=N2, wpn=REST), **k)); M.soldier = lambda _, P: man(P); M.READY = REST; M.gun_at = lambda _, f, p, d: mgl(f, V(*p) + V(0, 0, .6), tuple(d)) and None
    if i < 8: return st(), i
    if i < 56: k = (i - 8) % 6; return man(dict(gait(k, lean=M.LEAN), hands=N2, wpn=RUN)), (i - 8) // 6
    if i < 120: k = (i - 56) % 8; return man(dict(hip=13.1, feet=[(3.4, 2.5, 0), (-3.6, -2.5, 0)], lean=(.06, .1, .1, -.02, .02, .08, .1, .08)[k], hands=N2, wpn=(REST, AIM, AIM, RECO, RECO, AIM, AIM, REST)[k], flash=k == 3)), (i - 56) // 8
    if i < 134: k = i - 120; return st(look=.8 * np.sin(2 * np.pi * k / 14), nod=.08 * np.sin(np.pi * k / 13)), 4
    if i < 148: k = i - 134; a = U(min(k, 13 - k) / 4); return st(wpn=gun(mix((4.4, -1.5, 5.0), (4.0, -1.8, 5.8), a), mix((1, .28, -.26), (1, .42, .22), a), mo=a), hands=[V(5.0, .2 + .7 * np.sin(k * 1.4), 19.0) if a > .8 else None, None], nod=.24 * a), 4      # nap dan
    if i < 156: k = i - 148; h = np.sin(np.pi * k / 7); return st(hands=[V(1, 5, 19 + 11 * h) if h > .3 else None, None], nod=-.12 * h, wpn=gun((2.4 + 2 * (1 - h), -1.5 - 1.9 * h, 5 + 8.0 * h), (1 - .7 * h, .28 * (1 - h), -.26 + 1.3 * h))), 4
    if i < 196: k = i - 156; return M.death('usrngr', k % 20, k >= 20)
    return st(), 4

def job(i):
    k = (i - 156) % 20 if 156 <= i < 196 else 0; f, d = compose(i); q, _ = T.render_fig(f, d, 32, max(0, k - 16) * 4)
    if i == 196: q[q == 12] = 0
    return q

def shell(out, nj):
    """luu dan 40 mm khi bay (pagsh): dau tron vang, vo o-liu, day chay xanh lanh; voxel de game tu chuc mui theo duong cong"""
    import json
    from make_linebacker import I, grid, painter
    from make_apocalypse import paint
    from make_krechet import write
    f, y, z = grid(8, 8, 4, -4, 4); d = np.hypot(y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); q = (abs(f) < 6) & (d < I(f, [-6, -5, 2, 4.6, 6], [2.0, 2.6, 2.6, 1.9, .6]))
    put(q, 57); put(q & (z > 1.2), 54); put(q & (f > 1.4), 146); put(q & (abs(f + .4) < 1), 90); put(q & (f < -4.6), 9)
    write(out, np.array(json.load(open(nj))['nn']), 'pagsh', [('Shell', paint(C), (f, y), -4.)], [[(np.eye(3), (0, 0, 0))]])

DRAFT = [*range(8), *range(26, 32), 59, 67, 75, 83, 91, 99, 107, 115, 80, 82, 84, 141, 152, 164, 172, 182]
if __name__ == '__main__':
    if 'dan' in sys.argv: shell(sys.argv[2], sys.argv[1]); sys.exit()
    M.setup(sys.argv[1]); M.MAT.update(MAT); M.OK = np.append(M.OK, (9, 237, 238)); T.VAI.update({'sui', 'ves', 'pck'}); L = DRAFT if 'draft' in sys.argv else range(NF)
    with Pool() as p: R = dict(zip(L, p.map(job, L, 4)))
    F = [R.get(i, R[0]) for i in range(NF)]; M.write_shp(f'{sys.argv[2]}/pagrn.shp', F + [b * 0 for b in F]); print('pagrn', 2 * len(F))
