"""Dung Sapsan, may bay cuong kich chung cua cac phe Xo Viet. Don vi met, mui o x=0. Dang tu thiet ke: goc canh keo dai toi buong lai, canh vuong nho phia truoc,
hai cua hut hop, hai duoi dung thang, can duoi dai. Dai 80, rong 55 don vi, bang co may bay chung cua phe Xo Viet trong Mental Omega.
Chay: python3 tools/make_sapsan.py <normals.json> <thu_muc_ra>, roi to lai bang tools/blender/to_khoi.py he so .95
"""
import json, struct, sys
import numpy as np
from polish_abrams import load, save
from make_f22 import poly, shell

LEN, UNIT, VOX = 21.0, 80 / 21.0, 2.0; K = UNIT * VOX
X = np.arange(0, LEN + .1, 1 / K); Y = np.arange(-7.4, 7.41, 1 / K); Y -= Y.mean(); ZA = -2.3; Z = np.arange(ZA, 5.0, 1 / K)
x, y, z = np.meshgrid(X, Y, Z, indexing='ij'); a = abs(y); I = lambda q, xs, ys: np.interp(q, xs, ys)
REU, REU2, REU3, THEP, THEP2, TOI, DEN, DO, VANG = 71, 73, 74, 72, 73, 57, 61, 19, 182
PODS = ((3.35, 10.4), (4.95, 11.6))                    # hai cum ong phong duoi moi canh: cach tam, dau truoc

def build():
    C = np.zeros(x.shape, np.uint8)
    def put(m, c): C[m] = c if np.isscalar(c) else c[m]
    ran = np.sin(x * .92 + .7) + np.sin(a * 1.25 - x * .5 + 1.9) + .6 * np.sin(a * 2.2 + x * .7); van = ran > .75; van2 = ran < -1.35
    son = lambda m, c=REU: (put(m, c), put(m & van, 74), put(m & van2, 69))                       # son nguy trang: reu, reu dam, xam nhat
    # canh chinh xuoi 45 do, dau canh vat
    w = poly(x, a, [(8.3, 1.9), (13.7, 6.6), (14.6, 7.15), (16.1, 7.15), (16.0, 1.9)]) & (abs(z - .1) < I(a, [1.9, 7.15], [.36, .17])); le = 8.3 + (a - 1.9) * 1.149
    son(w); put(w & (z < 0), THEP2); put(w & (x < le + .3), 70); put(w & (x > 15.0), REU3); put(w & (abs(x - 14.95) < .1), DEN); put(w & (abs(a - 4.5) < .09) & (x > 15), DEN)
    put(w & (a > 6.1) & (a < 6.75) & (x > le + .4) & (x < 15), DO)
    # sao do tren mat canh
    r = np.hypot(x - 13.0, a - 4.3); th = np.arctan2(a - 4.3, -(x - 13.0)); sao = I(np.mod(th, 2 * np.pi / 5), [0, np.pi / 5, 2 * np.pi / 5], [1.0, .42, 1.0]); put(w & (z > 0) & (r < sao * 1.3), DO)
    # canh duoi ngang
    s = poly(x, a, [(16.6, 1.9), (19.0, 4.6), (20.2, 4.75), (20.3, 1.9)]) & (abs(z + .1) < .2); son(s, REU2); put(s & (x < 17.0 + (a - 1.9) * .89), 69); put(s & (a > 4.15), DO)
    # goc canh keo dai (chuyen muot tu buong lai ra canh)
    lx = poly(x, a, [(4.4, .7), (6.6, 1.55), (9.6, 2.7), (9.6, .5)]) & (abs(z - .22) < .2); son(lx); put(lx & (a > I(x, [4.4, 6.6, 9.6], [.7, 1.55, 2.7]) - .2), 70)
    # canh nho phia truoc
    c = poly(x, a, [(6.5, 1.3), (8.1, 3.35), (8.9, 3.4), (8.5, 1.3)]) & (abs(z - .3) < .17); put(c, REU2); put(c & (x < 6.85 + (a - 1.3) * .78), 69); put(c & (a > 2.95), DO)
    # hai hop dong co
    e = (x > 7.7 + (z + 1.5) * .45) & (x < 18.4) & (a > .62) & (a < I(x, [7.7, 12, 18.4], [2.2, 2.25, 2.1])) & (z > I(x, [7.7, 9, 16, 18.4], [-1.6, -1.5, -1.25, -.8])) & (z < I(x, [7.7, 10, 15, 18.4], [.1, .55, .6, .4]))
    son(e, REU2); put(e & (z < -.55), THEP); put(e & (x < 8.25 + (z + 1.5) * .45), 70); put(e & (x < 8.1 + (z + 1.5) * .45) & (a > .82) & (a < 2.02) & (z > -1.42) & (z < -.05), DEN)
    for q in (10.9, 13.6, 16.4): put(e & (abs(x - q) < .09), TOI)
    put(e & (abs(z + .55) < .1), TOI)
    # than giua, song lung va mui
    W = I(x, [0, .4, 1.4, 3, 4.6, 7, 9, 14, 17.2, 19.2], [.06, .24, .52, .84, 1.0, 1.05, 1.1, 1.0, .72, .5]); T = I(x, [0, .4, 1.4, 3, 4.4, 6.6, 8.6, 12, 16, 19.2], [.02, .18, .4, .66, .82, 1.15, 1.2, 1.0, .7, .45]); B = I(x, [0, .4, 1.4, 3, 6, 8, 16, 19.2], [.12, .28, .56, .82, .92, .7, .5, .4])
    f = np.clip(a / W, 0, 1); b = (x < 19.2) & (a < W) & (z < T * (1 - f**2.4)**.5) & (z > -B * (1 - f**2.2)**.5)
    son(b); put(b & (z < -.25), THEP); put(b & (x < 1.9), 70); put(b & (abs(x - 1.95) < .1), DEN); put(b & (x > 7.6) & (x < 17.4) & (a < .26) & (z > .3), REU3); put(b & (abs(x - 9.4) < .09) & (z > 0), TOI)
    put(b & (abs(x - 3.0) < .55) & (a > W - .3) & (abs(z - .05) < .16), DO)
    # can duoi dai giua hai ong xa
    t = (x > 18.6) & (np.hypot(y, z - .02) < I(x, [18.6, 20.2, 21], [.42, .3, .08])); put(t, REU3); put(t & (x > 20.3), 70)
    # ong xa tron
    r = np.hypot(a - 1.42, z + .16); n = (x > 18.0) & (x < 20.0) & (r < I(x, [18, 19, 20], [.82, .8, .62])); put(n, TOI); put(n & (abs(x - 18.7) < .1), 50); put(n & (abs(x - 19.3) < .1), 50); put(n & (x > 19.5) & (r < .5), 188); put(n & (x > 19.5) & (r < .28), 185)
    # hai duoi dung thang, hoi choai
    h = z - .4; d = a - 1.95 - h * .1; v = (abs(d) < I(h, [0, 3.7], [.2, .14])) & poly(x, h, [(14.0, -.2), (17.2, 3.75), (18.9, 3.75), (18.9, 1.4), (18.5, -.2)])
    son(v); put(v & (h > 2.2) & (h < 3.2), DO); put(v & (h >= 3.2), 70); put(v & (x > 18.1) & (h < 2.2), REU3); put(v & (x < 14.25 + h * .81), 71)
    # cum ong phong va ten lua dau canh
    for q, x0 in PODS:
        rr = np.hypot(a - q, z + .95); put((abs(a - q) < .17) & (z <= -.05) & (z > -.7) & (x > x0 + .9) & (x < x0 + 2.9), THEP2)
        g = (rr < I(x, [x0, x0 + .35, x0 + 3.2, x0 + 4.0], [.5, .58, .58, .22])) & (x > x0) & (x < x0 + 4.0); put(g, 72); put(g & (x < x0 + .3), DEN); put(g & (abs(x - x0 - .75) < .16), DO); put(g & (abs(x - x0 - 2.9) < .1), TOI)
    rr = np.hypot(a - 7.12, z - .08); m = (x > 12.3) & (x < 16.6) & (rr < I(x, [12.3, 12.9], [.08, .24])); put(m, 72); put(m & (x < 13.1), TOI); put(((abs(a - 7.12) < .1) & (abs(z - .08) < .5)) & (x > 15.6) & (x < 16.5), 70)
    # buong lai hai nguoi, kinh toi
    q = ((x - 5.0) / 2.15)**2 + (a / .66)**2 + ((z - .72) / .98)**2; k = (q < 1) & (z > .5); put(k, 60); put(k & (z > 1.3) & (abs(x - 4.2) < .5), 54); put(k & (abs(x - 5.1) < .11), 70); put(k & (abs(x - 6.35) < .11), 70); put(k & (z < .68), 70); put(k & (x > 6.4), REU3)
    return C

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); head, L = load('assets/usa_t1/usbdgtur.vxl'); t0 = L[0][0]; C = build(); V = shell(C, nn); d = np.array(C.shape); hx = d / VOX / 2
    mn = np.array([-hx[0], -hx[1], .6]); mx = mn + d / VOX; save(f'{out}/svsps.vxl', head, [(t0[:64] + struct.pack('<6f', *mn, *mx) + bytes([int(q) for q in d]) + t0[91:], V)])
    h = open('assets/usa_t1/usbdgtur.hva', 'rb').read(); fr, n = struct.unpack('<2I', h[16:24]); assert n == 1
    open(f'{out}/svsps.hva', 'wb').write(h[:16] + struct.pack('<2I', 1, 1) + h[24:40] + struct.pack('<12f', 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0))
    at = lambda X_, Y_, Z_: [round(6.034 * v) for v in (hx[0] - X_ * UNIT, Y_ * UNIT, (Z_ - ZA) * UNIT + .6)]; print('svsps', len(V), list(d), 'ong phong', [at(p[1], p[0], -.95) for p in PODS])
