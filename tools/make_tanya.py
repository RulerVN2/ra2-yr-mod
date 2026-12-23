"""Dung Tanya ban My (ID TANY, hinh USTANY): toc nau buoc duoi ngua, ao mau phe, quan tui hop xanh, dai lung deo thuoc no C4, sung laze lai tao rieng.
Sung (Helion Rifle) lay cam hung tu dang mot khau sung phim vien tuong: bao den goc canh co day treo, ray tren lung, lo phan ung tron o giua than, vo hop kim xam vuot nhon ve truoc thanh vuot kep.
Dung chung bo dung hinh voi make_infantry; khong dung khung hinh cua game goc hay cua mod nao.
Chay: python3 tools/make_tanya.py <palette.json> <thu_muc_ra> [nhap]     (ra ustany.shp, ustnmz.shp, ustnht.shp, ustnfx.pal; them tham so cuoi de dung nhanh vai khung)
Khung: xem SEQ. Nhom boi (tread, swim, wet...) chi ve phan nho tren mat nuoc, kem bot song.
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_infantry as M
from make_prism_trooper import spark      # nap truoc: tep nay dat lai M.soldier, phan duoi dat lai lan nua cho Tanya
from make_infantry import V, unit, rx, ry, rz, ik, frame_of, Fig, gait

M.MAT.update(hair=(92, 54, 34), hair2=(62, 36, 24), pants=(92, 112, 64), pants2=(70, 86, 48), top2=(40, 40, 46), strap=(104, 78, 50), c4=(214, 190, 128), led=(236, 60, 40), alloy=(156, 158, 164), alloy2=(104, 106, 114), frame=(40, 42, 50),
             react=(84, 252, 252), react2=(0, 176, 176), core=(252, 252, 252), stripe=(206, 210, 216))
SEQ = dict(ready=(0, 8), walk=(8, 48), fire=(56, 48), idle1=(104, 14), idle2=(118, 16), cheer=(134, 8), die1=(142, 20), die2=(162, 20), drop=(182, 1), tread=(183, 48), swim=(231, 48), wfire=(279, 48), widle1=(327, 14), widle2=(341, 14), wdie1=(355, 20), wdie2=(375, 20))
N = 395
GS = 1.22

def helion(p, d, hot=0, flash=0):
    """sung laze: hot lam lo phan ung va khe mieng ruc sang"""
    def w(f, P):
        R = frame_of(V(*d)); o = V(*p) + V(P.get('hx', 0), 0, P['hip']); g = lambda *q: R @ (V(*q) * GS) + o; re = 'core' if hot else 'react'
        def bx(c, h, m, rd=.12): f.box(g(*c), np.array(h) * GS, m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R, *f.b[-1][3:])
        c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * GS, m, None if r2 is None else r2 * GS, raw=True)
        c((-5.6, 0, .5), (-1.4, 0, .7), .62, 'frame'); c((-5.6, 0, .3), (-5.3, 0, -1.7), .55, 'frame'); c((-5.2, 0, -1.6), (-2.0, 0, -1.1), .42, 'frame'); bx((-3.9, 0, .6), (.32, .72, .72), 'stripe')      # bao khung rong, vach sang
        bx((-.4, 0, .1), (1.9, .62, 1.0), 'frame'); c((-1.0, 0, -1.0), (-1.4, 0, -2.4), .45, 'frame')                                                             # than va tay cam
        c((0, -.9, .2), (0, .9, .2), 1.75, 'alloy'); c((0, -1.45, .2), (0, 1.45, .2), 1.3, 'react'); c((0, -1.95, .2), (0, 1.95, .2), .8, re); c((-.5, 0, 1.5), (.6, 0, 1.5), .75, 'react')                # lo phan ung tron
        bx((1.8, 0, 1.75), (3.4, .42, .32), 'frame'); bx((3.6, 0, 1.2), (.5, .4, .6), 'frame')                                                                    # ray lung
        c((1.6, 0, .1), (6.6, 0, .1), 1.25, 'alloy', .7); c((2.2, 0, -.9), (6.2, 0, -.5), .75, 'alloy2', .45); c((3.4, -.9, .2), (3.4, .9, .2), .5, 'frame')              # vo hop kim vuot nhon
        for y in (-.62, .62): c((5.6, y, -.4), (9.6, y * .55, -.2), .42, 'alloy', .16)                                                                         # hai vuot duoi
        bx((7.6, 0, .85), (2.3, .5, .3), 'frame', .1); c((5.6, 0, .35), (9.6, 0, .35), .66 if hot else .5, 'core' if hot else 'react', .35)                                          # luoi tren va khe phat
        if flash: c((9.8, 0, .3), (12.0, 0, .3), 1.35, 'core', .35)
        return {1: g(-1.2, 0, -1.7), 0: g(3.9, .3, -1.2)}
    return w

def body(u, P):
    f = Fig(); f.glow = 1; hot = P.get('hot', 0); hip = V(P.get('hx', 0), 0, P['hip'])
    for i, s in ((0, 1), (1, -1)):                                      # chan: quan tui hop, bao goi den, ong cao co
        h = hip + V(0, 1.75 * s, 0); ft = V(*P['feet'][i]); ank = ft + V(0, 0, 1.6); kn, an = ik(h, ank, 6.6, 6.6, P.get('pole', V(1, .12 * s, .15)))
        f.cap(h, kn, 1.95, 'pants', 1.5); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0]); f.cap(kn, an, 1.45, 'pants', 1.2); q = kn * .45 + an * .55
        f.cap(q, an, 1.5, 'boot', 1.3); f.cap(kn + fw * .7 - d * .6, kn + fw * .7 + d * .8, 1.35, 'top2', 1.2)
        f.box(h * .5 + kn * .5 + V(0, 1.7 * s, 0), (1.0, .55, 1.3), 'pants2' if i == 0 else 'black', .25)                                                     # tui dui, bao sung phai
        t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); f.cap(an - V(0, 0, .5), an + unit(t) * 2.0 - V(0, 0, .6), 1.2, 'boot', 1.0)
    f.cap(hip + V(0, -1.15, .2), hip + V(0, 1.15, .2), 2.2, 'pants')
    f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip
    f.cap((0, -.35, 1.5), (0, .35, 1.5), 2.45, 'strap')                                                                                                          # that lung deo C4
    for y in (-2.1, 2.1): f.box((-1.3, y, 1.0), (.9, .75, 1.0), 'c4', .2); f.box((-1.3, y * 1.32, 1.3), (.3, .2, .3), 'led', .05)
    f.cap((0, 0, 2.6), (0, 0, 4.4), 2.1, 'top2', 2.25); f.cap((.1, 0, 5.2), (.1, 0, 7.7), 2.45, 'team', 2.7)                                                # dai bung den, ao mau phe
    for y in (-1.7, 1.7): f.cap((2.0, y, 8.6), (1.7, y * .75, 4.0), .42, 'top2'); f.cap((-2.2, y, 8.6), (-2.1, y * .6, 4.0), .42, 'top2')                     # day deo cheo vai
    f.box((-3.2, 0, 5.2), (1.05, 1.9, 2.0), 'strap', .4); f.box((-4.3, 0, 5.6), (.35, 1.4, 1.1), 'c4', .2); f.box((-4.7, .6, 5.9), (.2, .3, .3), 'led', .05)       # tui khoi no sau lung
    nk = f.at((0, 0, 9.0)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4)                 # dau: toc nau, mai lech, duoi ngua
    f.cap((0, 0, -.2), (0, 0, 1.6), 1.05, 'skin'); f.cap((.35, 0, 2.5), (.4, 0, 3.5), 1.75, 'skin', 1.8); f.cap((-.5, 0, 3.6), (-.35, 0, 4.4), 2.2, 'hair'); f.cap((1.1, -1.0, 4.9), (1.3, .9, 4.9), .85, 'hair')
    for y in (-1.75, 1.75): f.cap((.1, y, 3.9), (.1, y * 1.05, 2.0), .75, 'hair', .5)
    f.cap((-.45, -2.15, 3.2), (-.45, 2.15, 3.2), .8, 'top2') if P.get('ear', 1) else None
    sw = P.get('sway', 0.); lift = P.get('tail', 0.); a, b, c = V(-2.3, 0, 4.2), V(-3.7 - .5 * lift, .5 * sw, 2.6 + 1.2 * lift), V(-4.0 - 2.2 * lift, 1.4 * sw, -.8 + 3.2 * lift)
    f.cap(a, a + V(-.5, 0, 0), .95, 'team'); f.cap(a + V(-.6, 0, 0), b, 1.05, 'hair', 1.15); f.cap(b, c, 1.1, 'hair', .4)
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):                                      # tay tran, bao tay den dai toi giua cang tay
        sh = f.at((0, 3.1 * s, 8.0)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 4.9, 4.9, V(-.25, .6 * s, -1))
        f.cap(sh, el, 1.25, 'skin', 1.0, raw=True); q = el * .6 + h2 * .4; f.cap(el, q, 1.0, 'skin', .95, raw=True); f.cap(q, h2, 1.1, 'glove', .95, raw=True); f.cap(h2, h2 + unit(h2 - el) * .5, 1.05, 'glove', raw=True)
        f.cap(sh + V(0, .1 * s, .3), sh * .7 + el * .3 + V(0, .15 * s, 0), 1.55, 'team', 1.3, raw=True)
    if P.get('bomb') is not None: c = V(*P['bomb']); f.box(c, (1.3, 1.0, .75), 'c4', .2, raw=True); f.box(c + V(0, 0, .8), (.5, .5, .2), 'led' if P.get('blink') else 'top2', .1, raw=True)
    return f

HOLD = helion((4.4, -1.5, 4.8), (1, .34, -.26)); RUN = helion((5.0, -1.0, 4.9), (1, .40, -.12)); N2 = [None, None]
STAND = [(1.7, 2.5, 0), (-1.8, -2.5, 0)]; BRACE = [(3.6, 2.6, 0), (-3.8, -2.6, 0)]
st = lambda **k: body(0, dict(dict(hip=13.7, feet=STAND, lean=.05, hands=N2, wpn=HOLD), **k))
M.soldier = body; M.READY = HOLD; M.STAND = STAND; M.gun_at = lambda u, f, p, d: helion(tuple(V(*p) + V(0, 0, 1.0)), tuple(d))(f, dict(hip=0))

def shot(k):
    """k 0..5: nang sung, nap, phat, giat, giu"""
    up = (.75, 1, 1, 1, 1, 1)[k]; rc = (0, 0, 1, .7, .3, .1)[k]; return helion((4.4 + .4 * up - 1.0 * rc, -1.5, 4.8 + 2.9 * up + .3 * rc), (1, .34 * (1 - up) + .05, -.26 * (1 - up) + .05 * rc), hot=k in (1, 2, 3), flash=k == 2), up, rc

def water(k, lean, **q):
    """duoi nuoc: hong nam duoi mat nuoc, chi con nguc, dau, tay"""
    return body(0, dict(dict(hip=q.pop('hip', -4.6), hx=q.pop('hx', 0), feet=[(-3, 2, -20), (-4, -2, -20)], lean=lean, hands=N2, tail=.2), **q))

def compose(i):
    n, (a, L) = next((n, r) for n, r in SEQ.items() if r[0] <= i < r[0] + r[1]); k = i - a; w = 2 * np.pi / 6
    if n in ('ready', 'drop'): return st(), k if n == 'ready' else 4
    if n == 'walk': j = k % 6; return body(0, dict(gait(j, .93, 1.6, .28), hands=N2, wpn=RUN, sway=np.sin(w * j), tail=.75 + .2 * np.cos(2 * w * j))), k // 6
    if n == 'fire': j = k % 6; W, up, rc = shot(j); return body(0, dict(hip=12.9, feet=BRACE, lean=.12 - .10 * rc, hands=N2, wpn=W, hot=j in (1, 2), tail=.25 * rc)), k // 6
    if n == 'idle1': return st(look=.8 * np.sin(2 * np.pi * k / 14), nod=.08 * np.sin(np.pi * k / 13), sway=np.sin(2 * np.pi * k / 7)), 4
    if n == 'idle2':                                                      # quy goi, tung goi C4 trong tay, den bao nhay
        e = float(np.clip(min(k, 15 - k) / 3, 0, 1)); e = e * e * (3 - 2 * e); m = lambda x, y: tuple(V(*x) * (1 - e) + V(*y) * e); z = 2.6 * abs(np.sin(np.pi * (k - 4) / 4)) if 4 <= k <= 12 else 0; hd = V(*m((5.5, 2.0, 17), (6.4, 3.0, 13.6)))
        return body(0, dict(hip=13.7 - 4.9 * e, hx=-1.2 * e, feet=[m(STAND[0], (3.8, 2.6, 0)), m(STAND[1], (-6.0, -2.2, .4))], toe=[(1, .1, 0), (1 - .5 * e, 0, -e)], lean=.05 + .08 * e, nod=.28 * e, hands=[hd if e > .2 else None, None],
                            wpn=helion(m((4.4, -1.5, 4.8), (2.6, -3.6, 5.0)), m((1, .34, -.26), (.55, -.1, .84))), bomb=hd + V(.4, 0, 1.6 + z) if e > .6 else None, blink=k % 2)), 4
    if n == 'cheer': h = np.sin(np.pi * k / 7); return st(wpn=helion((4.4 - 1.6 * h, -1.5 - 1.6 * h, 4.8 + 7.5 * h), (1 - .75 * h, .34 * (1 - h), -.26 + 1.26 * h), hot=h > .8), hands=[V(1, 5.0, 17.5 + 11 * h) if h > .3 else None, None], sway=h), 4
    if n in ('die1', 'die2'): return M.death('usrngr', k, n == 'die2')
    if n == 'tread': j = k % 6; return water(j, .10, hip=-4.6 + .5 * np.sin(w * j), wpn=helion((4.2, -1.4, 6.2), (1, .4, .10)), sway=.4 * np.sin(w * j)), k // 6
    if n == 'swim':                                                       # boi sai: hai tay thay nhau vuon toi, sung deo cheo lung
        j = k % 6; A = [w * j, w * j + np.pi]; hd = [V(3.6 + 6.6 * np.cos(q), 4.6 * s, .6 + 5.4 * max(0., np.sin(q)) - 3.0 * max(0., -np.sin(q))) for q, s in zip(A, (1, -1))]
        def slung(f, P): R = f.M; helion((-3.4, -.2, 7.4), tuple(R @ V(.35, .55, .85)))(f, dict(hip=-4.4)); return {}
        return water(j, 1.0, hip=-4.4, hx=-4.4, hands=hd, nod=-.8, wpn=slung, tail=.6, sway=.6 * np.sin(w * j)), k // 6
    if n == 'wfire': j = k % 6; W, up, rc = shot(j); return water(j, .12 - .08 * rc, wpn=W, hot=j in (1, 2)), k // 6
    if n == 'widle1': return water(k, .10, hip=-4.6 + .5 * np.sin(np.pi * k / 3.5), look=.8 * np.sin(2 * np.pi * k / 14), wpn=helion((4.2, -1.4, 6.2), (1, .4, .10))), 4
    if n == 'widle2': return water(k, .10, hip=-4.6 + .5 * np.sin(np.pi * k / 3.5), hands=[V(1.8, 2.6, 10.5), None] if 3 <= k <= 10 else N2, nod=.2 * np.sin(np.pi * k / 13), wpn=helion((4.2, -1.4, 6.2), (1, .4, .10))), 4
    s = k / 19; q = -1 if n == 'wdie1' else 1; W = helion((4.2 + 2 * s, -1.4 - 3 * s, 6.2 - 3 * s), (1, .4 - s, .1 - s)) if s < .4 else None                  # guc xuong nuoc roi chim han
    return water(k, .1 + q * .9 * min(1, s * 2.2), hip=-4.6 - 13 * max(0, s - .25)**1.2, hands=N2 if W else [V(3 - 3 * q * s, 5 + 3 * s, 4 - 10 * s), V(3, -5 - 3 * s, 3 - 10 * s)], wpn=W, nod=-.4 * q * s), 4

def foam(a, i):
    """bot nuoc vien chan hinh va vong song mo, khong co bong den"""
    o = a.copy(); o[o == 12] = 0; m = o > 0
    if not m.any(): return o
    r = np.random.default_rng(i); y, x = np.nonzero(m); cx = x.mean(); y0 = 33.; Y, X = np.mgrid[:64, :64]; rx_ = max(5., np.ptp(x) * .5 + 1.5); q = np.hypot((X - cx) / rx_, (Y - y0) / (rx_ * .5)); ang = np.arctan2(Y - y0, X - cx); ph = i % 6
    near = np.zeros_like(m); near[1:] |= m[:-1]; near[:, 1:] |= m[:, :-1]; near[:, :-1] |= m[:, 1:]; low = Y > y0 - 2
    o[~m & near & low & (r.random(m.shape) < .75)] = 34; o[~m & (abs(q - 1 - .05 * ph) < .13) & (np.sin(ang * 5 + ph * 1.05) > -.1) & (r.random(m.shape) < .85)] = 38; o[~m & (abs(q - 1.35 - .05 * ph) < .09) & (np.sin(ang * 4 - ph * 1.05) > .45)] = 44
    return o

SDF = M.sdf
def dry(P, p): d, j = SDF(P, p); return np.maximum(d, -p[:, 2]), j

def job(i):
    wet = i >= SEQ['tread'][0]; f, d = compose(i); j = (i - 142) % 20 if 142 <= i < 182 else 0; M.sdf = dry if wet else SDF
    try: a, _ = M.render_fig(f, d, 33, max(0, j - 16) * 4)
    except ValueError: a = np.zeros((64, 64), np.uint8)                    # chim han duoi nuoc
    if wet:
        k = i - SEQ['wdie1'][0]; a = foam(a, i)
        if k >= 0 and k % 20 > 15: a[M.B4[np.mgrid[:64, :64][0] % 4, np.mgrid[:64, :64][1] % 4] < (k % 20 - 15) * 4] = 0
    elif i == SEQ['drop'][0]: a[a == 12] = 0
    return a

DRAFT = {*range(8), *range(26, 32), 38, *range(56 + 24, 86), *range(58, 104, 6), 107, 125, 126, 138, 150, 161, 172, 181, *range(183, 231, 6), *range(255, 261), *range(243, 249), 267, 299, 281, 335, 360, 365}
if __name__ == '__main__':
    M.setup(sys.argv[1]); M.OK = np.append(M.OK, (2, 9, 15)); D = [i for i in range(N) if len(sys.argv) < 4 or i in DRAFT]; out = sys.argv[2]
    with Pool() as pool: r = dict(zip(D, pool.map(job, D, 4)))
    a = [r.get(i, r[0]) for i in range(N)]; M.write_shp(out + '/ustany.shp', a + [b * 0 for b in a])
    q = np.pi / 180; pad = lambda f: np.pad(f, (64 - len(f)) // 2)          # chop dau nong hinh thoi, chop cho trung sau tia
    M.write_shp(out + '/ustnmz.shp', [pad(f) for f in spark(9, 6, 28, [(45 * q, 1.2), (135 * q, 1.2), (-45 * q, 1.2), (-135 * q, 1.2)])])
    M.write_shp(out + '/ustnht.shp', [pad(f) for f in spark(13, 10, 44, [((18 + 72 * j) * q, (1.2, .75)[j % 2]) for j in range(5)] + [(90 * q, 1.1), (-90 * q, .8)])])
    v = np.linspace(0, 1, 31)[:, None]; pal = np.zeros((256, 3)); lo, mid, hi = np.array([(6, 78, 50), (52, 226, 150), (240, 255, 246)], float)      # xanh ngoc dam, xanh ngoc, trang
    pal[1:32] = np.where(v < .55, lo + (mid - lo) * v / .55, mid + (hi - mid) * (v - .55) / .45); open(out + '/ustnfx.pal', 'wb').write((pal / 4).astype(np.uint8).tobytes())
