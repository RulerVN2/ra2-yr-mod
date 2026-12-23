"""Dung Prism Trooper (European Coalition) theo tranh cameo: giap tam sang, giap vai mau phe, mat na sang, ba lo mang tinh the,
sung lang kinh la mot tinh the lon nam trong long thep. Dung chung bo dung hinh voi make_infantry.
Chay: python3 tools/make_prism_trooper.py <palette.json> <thu_muc_ra>      (ra euprt.shp, euprmz.shp, euprht.shp)
Khung: dung 0, chay 8 (6x8), ban 56 (8x8), nhin quanh 120 (14), xem sung 134 (14), an mung 148 (8), chet 156 va 176 (20), nhay du 196.
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_infantry as M
from make_infantry import V, unit, rx, ry, rz, ik, frame_of, Fig, gait

M.MAT.update(plate=(168, 170, 178), plate2=(118, 120, 130), suit=(54, 56, 66), metal=(92, 94, 104), metal2=(60, 62, 72), crest=(196, 198, 206), strap=(112, 88, 60), ice=(84, 252, 252), ice2=(0, 176, 176), core=(252, 252, 252))
GLOW = ('ice', 'ice2', 'core')

def crystal(cap, a, b, r, hot=0, lo=.15):
    """tinh the hai dau nhon: vo toi, long sang"""
    a, b = V(*a), V(*b); m = a * .58 + b * .42
    cap(tuple(a), tuple(m), r * .7, 'ice2' if not hot else 'ice', r); cap(tuple(m), tuple(b), r, 'ice', r * lo)
    u = unit(b - a); cap(tuple(m - u * .3), tuple(m + u * .5), r * (.55 if not hot else .92), 'core', r * .4)

GS = 1.12
def prism(p, d, hot=0, flash=0):
    """sung lang kinh; hot: tinh the ruc sang"""
    def w(f, P):
        R = frame_of(V(*d)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']); g = lambda *q: R @ (V(*q) * GS) + o
        def bx(c, h, m, rd=.15): f.box(g(*c), np.array(h) * GS, m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R, *f.b[-1][3:])
        c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * GS, m, None if r2 is None else r2 * GS, raw=True)
        bx((-4.2, 0, -.5), (.6, .6, 1.5), 'metal2'); c((-4, 0, -.2), (-1.8, 0, 0), .75, 'metal2')                          # bang sung
        bx((0, 0, 0), (2.2, .95, 1.25), 'metal'); bx((-.2, 0, .1), (1.2, 1.08, .42), 'ice' if hot else 'ice2'); bx((.5, 0, -1.9), (.8, .7, 1.0), 'metal2')
        c((-1.2, 0, 2.1), (1.4, 0, 2.1), .38, 'metal2'); bx((2.4, 0, 0), (.6, 1.75, 1.75), 'metal', .5)                        # tay xach, khop sau
        crystal(c, (2.4, 0, 0), (9.2, 0, 0), 1.75, hot, .7)                                                                    # tinh the lo ra giua cac vong thep
        bx((6.0, 0, 0), (.42, 1.95, 1.95), 'metal2', .3)
        for z in (-1.9, 1.9): c((3.0, 0, z), (8.8, 0, z), .30, 'metal')
        bx((9.6, 0, 0), (.7, 1.8, 1.8), 'metal', .5); bx((10.4, 0, 0), (.3, 1.15, 1.15), 'core' if hot else 'ice', .2)
        if flash: c((10.8, 0, 0), (12.6, 0, 0), 1.7, 'core', .5)
        return {1: g(-1.0, 0, -1.5), 0: g(3.2, .5, -1.7)}
    return w

def trooper(u, P):
    f = Fig(); f.glow = 1; hot = P.get('hot', 0); hip = V(P.get('hx', 0), 0, P['hip']); cl = 'suit'
    for i, s in ((0, 1), (1, -1)):                                      # chan: giap dui, goi mau phe, ong dong lon, giay to
        h = hip + V(0, 2.1 * s, 0); ft = V(*P['feet'][i]); ank = ft + V(0, 0, 1.8); kn, an = ik(h, ank, 6.7, 6.7, P.get('pole', V(1, .12 * s, .15)))
        f.cap(h, kn, 2.1, cl, 1.7); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0]); q = lambda t: h * (1 - t) + kn * t
        f.cap(q(.18) + fw * .5 + V(0, .5 * s, 0), q(.72) + fw * .5 + V(0, .4 * s, 0), 2.1, 'plate', 1.85)
        f.cap(kn + d * 1.6 + fw * .35, an - d * .4 + fw * .1, 1.75, 'plate', 1.95); f.cap(kn + fw * 1.0 - d * .6, kn + fw * 1.0 + d * .9, 1.6, 'team', 1.4)
        t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); f.cap(an - V(0, 0, .5), an + unit(t) * 2.4 - V(0, 0, .6), 1.5, 'metal2', 1.3)
    f.cap(hip + V(0, -1.4, .3), hip + V(0, 1.4, .3), 2.3, cl)
    f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip
    f.cap((0, -.4, 1.4), (0, .4, 1.4), 2.8, 'strap'); f.box((2.7, 0, 1.3), (.5, 1.0, .8), 'plate2', .2)                      # that lung
    for y in (-2.9, 2.9): f.box((.2, y, .6), (1.3, .7, 1.4), 'strap', .3)
    f.cap((0, 0, 3), (0, 0, 5.4), 2.7, cl, 3.0); f.box((1.3, 0, 3.6), (1.65, 1.9, .95), 'plate2', .4)                                    # bung khop
    for y in (-1.6, 1.6): f.box((1.0, y, 7.1), (2.45, 1.5, 2.2), 'plate', .7)                                              # yem nguc hai manh
    f.box((-1.4, 0, 6.9), (1.7, 3.2, 2.6), 'plate2', .7); f.box((3.35, 0, 7.4), (.3, .45, 1.3), 'ice' if hot else 'ice2', .1)
    f.cap((.3, 0, 9.6), (.3, 0, 10.0), 2.75, 'team', 2.4)                                                                              # co ao mau phe
    f.box((-4.4, 0, 6.6), (1.7, 2.6, 2.9), 'metal', .5); f.box((-6.1, 0, 5.6), (.35, 1.9, 1.3), 'team', .2)                 # ba lo va ba tinh the
    f.box((-4.4, 0, 9.6), (1.5, 2.7, .45), 'metal2', .2); cp = lambda a, b, r, m, r2=None: f.cap(a, b, r, m, r2)
    crystal(cp, (-4.4, 0, 9.4), (-5.0, 0, 15.2), 1.35, hot); crystal(cp, (-4.4, 1.9, 9.4), (-5.0, 3.3, 13.0), .95, hot); crystal(cp, (-4.4, -1.9, 9.4), (-5.0, -3.3, 13.0), .95, hot)
    nk = f.at((0, 0, 9.9)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4)        # mu kin
    f.cap((0, 0, 0), (0, 0, 1.4), 1.5, cl); f.cap((.1, 0, 2.4), (-.1, 0, 3.9), 2.45, 'plate', 2.55); f.box((2.0, 0, 1.5), (1.1, 1.25, 1.0), 'metal', .4)
    f.box((1.9, 0, 3.25), (.95, 2.3, .85), 'ice', .25); f.box((1.9, 0, 4.6), (1.05, 2.25, .5), 'plate2', .25); f.box((-.4, 0, 6.2), (2.3, .7, .75), 'team', .25)
    for y in (-2.5, 2.5): f.cap((-.1, y, 2.9), (-.1, y * 1.12, 2.9), 1.15, 'metal2')
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):                                      # tay: vai to mau phe hai tang, cang tay boc giap
        sh = f.at((0, 4.1 * s, 8.4)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 5.0, 5.0, V(-.25, .6 * s, -1))
        f.cap(sh, el, 1.6, cl, 1.35, raw=True); q = lambda t: el * (1 - t) + h2 * t; f.cap(q(.05), q(.72), 1.6, 'plate', 1.45, raw=True)
        f.cap(q(.8), h2 + unit(h2 - el) * .5, 1.15, 'metal2', raw=True); o = V(0, .55 * s, .4)
        f.cap(sh + o + V(0, 0, .5), sh * .62 + el * .38 + o, 2.35, 'team', 2.05, raw=True); f.cap(sh + o + V(0, .1 * s, 1.5), sh + o + V(0, .5 * s, 1.5), 1.75, 'plate', raw=True)
    return f

HOLD = prism((4.4, -1.6, 4.6), (1, .30, -.30)); RUN = prism((4.8, -1.0, 4.6), (1, .36, -.16)); N2 = [None, None]
STAND = [(1.9, 2.8, 0), (-2.0, -2.8, 0)]; BRACE = [(3.8, 2.8, 0), (-4.0, -2.8, 0)]
st = lambda **k: trooper(0, dict(dict(hip=13.9, feet=STAND, lean=.06, hands=N2, wpn=HOLD), **k))

M.soldier = trooper; M.READY = HOLD                                     # dung lai hai kieu chet cua bo binh My
M.gun_at = lambda u, f, p, d: prism(tuple(V(*p) + V(0, 0, 1.2)), tuple(d))(f, dict(hip=0))
M.STAND = STAND

def compose(i):
    if i < 8: return st(), i
    if i < 56: k = (i - 8) % 6; return trooper(0, dict(gait(k, .93, 1.9, .30), hands=N2, wpn=RUN)), (i - 8) // 6
    if i < 120:                                                          # nang sung, tinh the sang dan, phat, giat nhe, ha
        k = (i - 56) % 8; up = (.6, 1, 1, 1, 1, 1, .8, .4)[k]; rc = (0, 0, 0, .3, 1, .5, .2, 0)[k]
        w = prism((4.4 + .4 * up - 1.1 * rc, -1.6, 4.6 + 2.6 * up + .3 * rc), (1, .30 * (1 - up) + .05, -.30 * (1 - up) + .05 * rc), hot=k in (2, 3, 4), flash=k == 3)
        return trooper(0, dict(hip=13.1, feet=BRACE, lean=.06 + .06 * up - .08 * rc, hands=N2, wpn=w, hot=k in (2, 3))), (i - 56) // 8
    if i < 134: k = i - 120; return st(look=.8 * np.sin(2 * np.pi * k / 14), nod=.08 * np.sin(np.pi * k / 13)), 4
    if i < 148:                                                          # quy mot goi, dung sung len xem tinh the
        k = i - 134; a = float(np.clip(min(k, 13 - k) / 4, 0, 1)); a = a * a * (3 - 2 * a); e = lambda x, y: tuple(V(*x) * (1 - a) + V(*y) * a)
        return trooper(0, dict(hip=13.9 - 4.8 * a, hx=-1.4 * a, feet=[e(STAND[0], (3.8, 2.8, 0)), e(STAND[1], (-6.2, -2.4, .4))], toe=[(1, .1, 0), (1 - .5 * a, 0, -a)], lean=.06 + .10 * a, nod=.25 * a, hands=N2,
                               wpn=prism(e((4.4, -1.6, 4.6), (5.0, -.4, 6.0)), e((1, .30, -.30), (.55, .62, .62)), hot=a > .95 and k % 3 == 1))), 4
    if i < 156: k = i - 148; h = np.sin(np.pi * k / 7); return st(wpn=prism((4.4 - 1.6 * h, -1.6 - 1.6 * h, 4.6 + 7.5 * h), (1 - .75 * h, .30 * (1 - h), -.30 + 1.3 * h), hot=h > .8), hands=[V(1, 5.4, 18 + 11 * h) if h > .3 else None, None]), 4
    if i < 196: k = i - 156; return M.death('usrngr', k % 20, k >= 20)
    return st(), 4

def job(i):
    k = (i - 156) % 20 if 156 <= i < 196 else 0; f, d = compose(i); a, _ = M.render_fig(f, d, 33, max(0, k - 16) * 4)
    if i == 196: a[a == 12] = 0
    return a

def spark(n, frames, W, rays):
    """chop nho hinh sao lang kinh: loi trang, vien xanh, vai tia mong roi tat. Chi so theo bang mau euprfx.pal"""
    y, x = np.mgrid[0:W, 0:W] + .5 - W / 2; r = np.hypot(x, y * 1.25); th = np.arctan2(y * 1.25, x); o = []
    for k in range(frames):
        t = k / frames; a = (1 - t)**1.3; v = 1.5 * a * np.exp(-(r / (n * (.30 + .12 * t)))**2)
        for j, (ang, ln) in enumerate(rays): d = np.abs(np.angle(np.exp(1j * (th - ang)))) * r; v += a * .9 * np.exp(-(d / .75)**2) * np.clip(1 - r / (n * ln * min(1, .55 + 1.2 * t)), 0, 1)
        o.append(np.where(v > .10, 1 + np.clip(v, 0, 1) * 30, 0).astype(np.uint8))
    return o

DRAFT = {*range(8), *range(26, 32), *range(56 + 24, 88), *range(59, 120, 8), 141, 142, 150, 152, 166, 188}      # chay nhanh khi chinh hinh
if __name__ == '__main__':
    M.setup(sys.argv[1]); M.OK = np.append(M.OK, (2, 9, 15))
    with Pool() as pool: a = pool.map(job, [i for i in range(197) if len(sys.argv) < 4 or i in DRAFT], 4); D = iter(a); a = a if len(sys.argv) < 4 else [next(D) if i in DRAFT else a[0] for i in range(197)]
    M.write_shp(sys.argv[2] + '/euprt.shp', a + [b * 0 for b in a])
    q = np.pi / 180; pad = lambda f: np.pad(f, (64 - len(f)) // 2)                                                          # hieu ung gon: chop dau nong, chop cho trung
    M.write_shp(sys.argv[2] + '/euprmz.shp', [pad(f) for f in spark(7, 6, 24, [(0, 1.3), (180 * q, 1.3), (90 * q, .9), (-90 * q, .9)])])
    M.write_shp(sys.argv[2] + '/euprht.shp', [pad(f) for f in spark(11, 9, 40, [((30 + 60 * j) * q, (1.1, .8)[j % 2]) for j in range(6)])])
    v = np.linspace(0, 1, 31)[:, None]; pal = np.zeros((256, 3)); lo, mid, hi = np.array([(14, 62, 108), (70, 190, 236), (244, 254, 255)], float)      # bang mau: xanh sam, xanh bang, trang
    pal[1:32] = np.where(v < .55, lo + (mid - lo) * v / .55, mid + (hi - mid) * (v - .55) / .45); open(sys.argv[2] + '/euprfx.pal', 'wb').write((pal / 4).astype(np.uint8).tobytes())
