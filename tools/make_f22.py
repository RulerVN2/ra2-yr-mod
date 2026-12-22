"""Dung F-22 Raptor (va ban co phao laser) tu so do that, don vi met, mui may bay o x=0.
Chay: python3 tools/make_f22.py <normals.json> <thu_muc_ra>
"""
import json, struct, sys
import numpy as np
from polish_abrams import load, save

LEN, UNIT, VOX = 18.92, 70 / 18.92, 2.0                # dai 70 don vi game (1,65 o) cho duong bang 4x4; 2 voxel moi don vi
K = UNIT * VOX                                         # voxel moi met
X = np.arange(0, LEN + .1, 1 / K); Y = np.arange(-7.2, 7.21, 1 / K); Y -= Y.mean(); Z = np.arange(-1.9, 4.6, 1 / K)
x, y, z = np.meshgrid(X, Y, Z, indexing='ij'); a = abs(y)
I = lambda q, xs, ys: np.interp(q, xs, ys)

def poly(px, py, P):
    r = np.zeros(px.shape, bool); n = len(P)
    for i in range(n):
        (x0, y0), (x1, y1) = P[i], P[(i + 1) % n]
        if y0 == y1: continue
        r ^= ((y0 > py) != (y1 > py)) & (px < (x1 - x0) * (py - y0) / (y1 - y0) + x0)
    return r

# Ha dai xam: do sang trung binh ngang cac xe khac (truoc la 111, xe trong doi 50-85). Giu thu tu dam nhat nen mang son va khe canh van ro.
DARK = {83: 88, 85: 89, 86: 91, 87: 91, 88: 92, 89: 92, 90: 93, 91: 93, 92: 94, 93: 95, 94: 95, 177: 182}

def build(laser):
    C = np.zeros(x.shape, np.uint8)
    def put(m, c): C[m] = c if np.isscalar(c) else c[m]
    patch = np.sin(x * 1.1 + 1.2) + np.sin(a * 1.7 + x * .45) + .5 * np.sin(a * 2.9 - x * .8) > 1.15     # mang son toi mem, doi xung
    # canh chinh
    wing = poly(x, a, [(6.9, 1.8), (11.7, 6.7), (12.9, 6.95), (13.6, 6.5), (14.9, 1.8)])
    th = .3; w = wing & (abs(z) < th)
    le = 6.9 + (a - 1.8) * .98; te = 14.9 - (a - 1.8) * .277
    put(w, 89); put(w & patch, 90); put(w & (x < le + .5), 87); put(w & (x > te - .75), 92)
    put(w & (abs(x - te + .8) < .09), 95)              # khe canh ta
    put(w & (a > 5.15) & (a < 6.2) & (x > le + .5) & (x < te - .75), 19)               # mot dai mau phe o dau canh, ro o co game
    # canh duoi ngang
    st = poly(x, a, [(14.3, 1.7), (17.0, 4.5), (17.9, 4.55), (18.85, 3.2), (17.5, 1.5)]) & (abs(z + .05) < .22)
    put(st, 90); put(st & (x < 14.95 + (a - 1.7) * .964), 87); put(st & (a > 4.1), 92)
    # than: hai mat vat gap nhau o go canh ben
    W = I(x, [0, .5, 1.5, 3, 4.6, 5.7, 5.8, 6.8, 9, 13, 15.5, 17.2], [.06, .27, .56, .84, 1.02, 1.12, 1.95, 2.2, 2.35, 2.3, 1.95, 1.75])
    T = I(x, [0, .5, 1.5, 3, 4.6, 6.5, 9, 12, 15, 17.2], [.06, .24, .46, .7, .86, 1.02, 1.08, 1.0, .72, .42])
    B = I(x, [0, .5, 1.5, 3, 5.7, 8, 13, 16, 17.2], [.06, .2, .4, .6, .8, .86, .82, .55, .4])
    f = np.clip(a / W, 0, 1); top = T * np.where(x < 5.7, (1 - f**2)**.75, np.clip(1.32 - 1.22 * f**1.5, 0, 1)); bot = -B * np.clip((1 - f) * 2.6, 0, 1)
    body = (x < 17.2) & (a < W) & (z < top) & (z > bot)
    put(body, 88); put(body & patch & (x > 6.6), 90); put(body & (x < 1.75), 92)          # chop radar
    put(body & (z < -.1), 93)
    put(body & (x > 6.6) & (abs(a - 1.42) < .5) & (z > 0) & (x < 10.6), 90)            # mang toi tren vai
    put(body & (x > 7.5) & (x < 16) & (a < .33), 86)    # song lung sang
    put(body & (x > 7.6) & (x < 9.4) & (a < .42) & (z > 0), 91)                       # nap tiep dau
    put(body & (abs(x - 11.1) < .09) & (z > 0) & (a < 2), 94)
    put(body & (abs(a - .5) < .1) & (z > 0) & (x > 7.2) & (x < 15.6), 93)             # ranh doc hai ben song lung
    put(body & (x > 12.2) & (x < 13.6) & (abs(a - 1.0) < .3) & (z > 0), 94)           # cua thoat khi
    put(body & (a > W - .22) & (x < 5.7) & (x > 1.9), 85)                             # go canh sang o mui
    # cua hut gio
    put(body & (x < 5.95) & (x >= 5.7) & (a > 1.1), 85); put(body & (x < 5.95) & (a > 1.25) & (a < 1.85) & (z < .35) & (z > -.55), 61)
    put(body & (abs(x - 1.8) < .1), 94)
    # hai ong xa dep
    noz = (x > 15.9) & (x < 18.0 - .35 * abs(a - .95)) & (abs(a - .95) < .66) & (abs(z - .02) < .46 - (x - 15.9) * .06)
    put(noz, 57); put(noz & (abs(x - 16.5) < .1), 50); put(noz & (x > 17.2) & (abs(z - .02) < .3) & (abs(a - .95) < .56), 182); put(noz & (x > 17.2) & (abs(z - .02) < .16) & (abs(a - .95) < .36), 177)
    # duoi dung nghieng 28 do, choai ra ngoai
    h = (z - .45) / np.cos(np.radians(28)); d = (a - 1.75 - (z - .45) * np.tan(np.radians(28))) * np.cos(np.radians(28))
    fin = (abs(d) < .2) & poly(x, h, [(11.5, -.2), (14.5, 3.6), (16.0, 3.8), (16.7, 1.6), (16.1, -.2)])
    put(fin, 88); put(fin & (h > 1.1) & (h < 3.0), 19); put(fin & (x < 11.75 + h * .79), 87)
    for q in (3.15, 4.55):                              # hai ten lua moi ben, treo duoi canh
        rr = np.hypot(a - q, z + .95); x0 = 8.2 + (q - 3.15) * .9
        put((abs(a - q) < .16) & (z <= -.2) & (z > -.8) & (x > x0 + 1.4) & (x < x0 + 3.2), 92)
        put((rr < .27) & (x > x0) & (x < x0 + 4.6), 83); put((rr < .27) & (x > x0 + .55) & (x < x0 + 1.0), 57)
        put((rr < I(x, [x0 - .7, x0], [.05, .27])) & (x > x0 - .7) & (x <= x0), 57)
        put(((abs(a - q) < .12) & (abs(z + .95) < .6) | (abs(z + .95) < .12) & (abs(a - q) < .6)) & (x > x0 + 3.8) & (x < x0 + 4.6), 85)
    # buong lai: kinh phu vang
    q = ((x - 4.55) / 1.75)**2 + (a / .6)**2 + ((z - .55) / 1.0)**2; can = (q < 1) & (z > .45)
    put(can, 187); put(can & (z > 1.12), 184); put(can & (x > 5.3), 91); put(can & (z < .72), 190)
    put(can & (abs(x - 5.3) < .1), 57); put(can & (abs(x - 3.5) < .09), 57)
    if laser:                                          # hai phao laser tren goc canh
        r = np.hypot(a - 2.3, z - .36); R = I(x, [5.6, 6.2, 9, 10.4], [.2, .31, .31, .12])
        put((r < R) & (x > 5.6) & (x < 10.4), 93); put((r < R) & (x > 5.6) & (x < 9.6) & (abs(a - 2.3) < .11) & (z > .4), 200)
        put((r < .21) & (x > 4.7) & (x <= 5.7), 57); put((r < .24) & (x > 4.7) & (x < 5.1), 200)
        put((r < .33) & (abs(x - 6.3) < .1), 57)
    lut = np.arange(256, dtype=np.uint8)
    for a_, b_ in DARK.items(): lut[a_] = b_
    return lut[C]

def shell(C, nn):
    S = (C > 0).astype(float); P = np.pad(S, 3); s = P.copy()
    for _ in range(2):
        for ax in range(3): s = (np.roll(s, 1, ax) + s * 2 + np.roll(s, -1, ax)) / 4
    g = -np.stack(np.gradient(s), -1)[3:-3, 3:-3, 3:-3]
    p = np.pad(S, 1); inner = np.ones(S.shape, bool)
    for ax in range(3):
        for k in (1, -1): inner &= np.roll(p, k, ax)[1:-1, 1:-1, 1:-1] > 0
    V = {}; nx = C.shape[0]
    for i, j, k in zip(*np.nonzero((C > 0) & ~inner)):
        v = g[i, j, k] * [-1, 1, 1]; m = np.linalg.norm(v); v = v / m if m > 1e-6 else np.array([0, 0, 1.])
        V[nx - 1 - int(i), int(j), int(k)] = [int(C[i, j, k]), int(np.argmax(nn[:244] @ v))]
    return V

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); head, L = load('assets/usa_t1/usbdgtur.vxl'); t0 = L[0][0]
    for name, laser in (('usf22', 0), ('usf22l', 1)):
        C = build(laser); V = shell(C, nn); d = np.array(C.shape); hx = d / VOX / 2
        mn = np.array([-hx[0], -hx[1], .6]); mx = mn + d / VOX
        t = t0[:64] + struct.pack('<6f', *mn, *mx) + bytes([int(q) for q in d]) + t0[91:]
        # ten khoi giu nguyen theo file mau; mot khoi, mot khung hinh
        save(f'{out}/{name}.vxl', head, [(t, V)])
        h = open('assets/usa_t1/usbdgtur.hva', 'rb').read(); fr, n = struct.unpack('<2I', h[16:24]); assert n == 1
        open(f'{out}/{name}.hva', 'wb').write(h[:16] + struct.pack('<2I', 1, 1) + h[24:40] + struct.pack('<12f', 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0))
        at = lambda X_, Y_, Z_: [round(6.034 * v) for v in (hx[0] - X_ * K / VOX, Y_ * UNIT, (Z_ + 1.9) * UNIT + .6)]
        print(name, len(V), list(d), 'ten lua', at(8.2, 3.85, -.95), 'laser', at(4.7, 2.3, .36))
