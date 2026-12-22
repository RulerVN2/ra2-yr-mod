"""Dung xe phong drone Skyhammer cua My: xe co drone tren ray, xe trong ray (hau to wo), drone va bom.
Lay y tuong tu mau Athena Drone Cannon (4 cum xich, be phong dien tu), dung lai tu dau. Don vi do la don vi game, f huong ra truoc.
Chay: python3 tools/make_skyhammer.py <normals.json> <thu_muc_ra> [thu_muc_tach_cho_hoat_anh_no]
"""
import json, struct, sys
import numpy as np
from polish_abrams import load, save
from make_f22 import shell

VOX = 1.8; TH = np.radians(17); F0, Z0 = -25.0, 14.0; DU, DW, SC = 18.5, 5.6, 1.22        # goc ray, chan ray, cho drone nam tren ray
I = lambda q, xs, ys: np.interp(q, xs, ys)

def grid(b, f, y1, z0, z1):
    X = np.arange(-f, b, 1 / VOX); Y = np.arange(-y1, y1 + .01, 1 / VOX); Y -= Y.mean(); x, y, z = np.meshgrid(X, Y, np.arange(z0, z1, 1 / VOX), indexing='ij'); return -x, y, z

def drone(put, p, y, q):
    """may bay khong nguoi lai canh tam giac: p huong mui, q huong len, goc toa do o tam than"""
    p, y, q = p / SC, y / SC, q / SC; a = abs(y)
    le = 8.6 - a * 1.22; te = -8.2 + np.clip(a - 5, 0, 20) * .42; w = (a < 12.4) & (p < le) & (p > te) & (abs(q) < .62 - a * .012)
    put(w, 87); put(w & (p > le - 1.5), 84); put(w & (p < te + 1.5), 91); put(w & (a > 6.2) & (a < 10.4) & (p < le - 1.9) & (p > te + 1.9), 19); put(w & (a > 11.5), 19)
    W = I(p, [-10, -7, 0, 6, 10, 13], [1.9, 2.7, 2.9, 2.3, 1.3, .3]); T = I(p, [-10, -6, 1, 6, 10, 13], [1.3, 2.1, 2.9, 2.1, 1.1, .3]); t = np.clip(a / W, 0, 1)
    b = (p > -10) & (p < 13) & (a < W) & (q < T * (1 - t**2)**.5) & (q > -1.5 * (1 - t**3))
    put(b, 85); put(b & (q > T * .62) & (p < 3) & (p > -7), 83); put(b & (q < -.4), 94); put(b & (abs(p + 7.4) < .35), 57)
    put(b & (p > 5.2) & (p < 9.6) & (q > .5) & (a < 1.35), 9); put(b & (abs(p - 4.6) < .45) & (q > 0), 57)          # mat cam bien
    put(b & (p < 1.8) & (p > -1.4) & (q > T * .55) & (a < 1.1), 61)                                                   # cua hut gio tren lung
    put((p < -9.2) & (p > -11) & (np.hypot(y, q - .3) < 1.25), 57); put((p < -10.4) & (p > -11.4) & (np.hypot(y, q - .3) < .85), 9)
    h = q / np.cos(.42); d = a - 3.1 - q * np.tan(.42); fin = (abs(d) < .52) & (q > .2) & (h < 6) & (p < -4.6 - h * .62) & (p > -9 - h * .42)
    put(fin, 87); put(fin & (h > 2.6), 19); put(fin & (h > 5.2), 57)

def truck(load_drone, part=None):
    f, y, z = grid(31, 31, 16.6, 0, 40); a = abs(y); C = np.zeros(f.shape, np.uint8)
    D0 = np.ones(f.shape, bool)
    def put(m, c): C[m] = c
    if part != 'tur':
        # bon cum xich: banh dan, banh ti, guoc xich, tam chan mau phe
        for c0 in (15.2, -15.2):
            g = f - c0; ramp = np.clip(abs(g) - 8.2, 0, 9); tr = (abs(g) < 12.6) & (a > 9.2) & (a < 15.4) & (z > ramp * .95) & (z < 9.4 - ramp * .55)
            put(tr, 60); edge = tr & ((z < ramp * .95 + 1.1) | (z > 8.3 - ramp * .55)); put(edge, 57); put(edge & (np.floor((g + z) / 1.7) % 2 == 0), 54)
            for i, k in enumerate((-9.2, -4.6, 0, 4.6, 9.2)):
                r = np.hypot(g - k, z - (4.4 if abs(k) > 9 else 3.5)); s = (a > 14.6) & (a < 15.7); put(s & (r < 2.25), 57); put(s & (r < 1.75), 92); put(s & (r < .7), 57)
            sk = (abs(g) < 12.2 - np.clip(z - 8, 0, 9) * .5) & (a > 9) & (a < 16.1) & (z > 6.6) & (z < 10.8 - np.clip(a - 14.4, 0, 9) * .8); put(sk, 91); put(sk & (z > 9.7), 89)
            put(sk & (a > 15.3) & (z < 7.4), 95)
            for k in (-7.6, 0, 7.6): put(sk & (abs(g - k) < 2.9) & (a > 15) & (z > 7.6) & (z < 9.8), 19)
            for k in (-3.8, 3.8): put(sk & (abs(g - k) < .34), 57)
        # khop noi giua hai nua xe
        put((abs(f) < 5) & (a < 7) & (z > 4) & (z < 9.5), 58); put((abs(f) < 3) & (a < 7.6) & (z > 4.6) & (z < 9) & (np.floor(f * 1.1) % 2 == 0), 61)
        # nua truoc: mui vat, buong lai thap co kinh, nap khoang may
        top = I(f, [3, 15.5, 20.5, 25.5, 28.6], [14.6, 14.6, 13.4, 9.8, 6.4]); low = I(f, [3, 24, 28.6], [3.4, 3.4, 5.4]); hw = I(f, [3, 20, 28.6], [9.6, 9.6, 8]); hw = hw - np.clip(z - 10.8, 0, 9) * .5
        h = (f > 3) & (f < 28.6) & (a < hw) & (z < top) & (z > low); put(h, 91); put(h & (z > top - .9), 89); put(h & (z < 5.2), 95)
        put(h & (z > top - .9) & (abs(a - 4.2) < 1.5) & (f > 5) & (f < 14), 19); put(h & (z > top - .8) & (a < 1.9) & (f > 5.6) & (f < 13) & (np.floor(f * .9) % 2 == 0), 57); put(h & (abs(f - 14.8) < .35) & (z > 9), 57)
        ws = h & (f > 16.4) & (f < 24.8) & (z > top - 1.1) & (a < 7.4); g = ws & (f > 19.9) & (f < 23.6); put(g, 198); put(g & (f < 21.6), 196); put(g & (a < .5), 57); put(g & (abs(a - 6.9) < .6), 57)
        put(h & (f > 15.6) & (f < 18.8) & (z > top - .8) & (abs(a - 4) < 1.7), 93); put(h & (abs(f - 17.2) < 1.2) & (z > top - .5) & (abs(a - 4) < 1.1), 57)                                    # hai nap ra vao
        nose = h & (f > I(z, [5, 10], [27.4, 24.6])); put(nose & (a < 4.6) & (z > 6) & (z < 7.6) & (np.floor(a * 1.3) % 2 == 0), 60)
        for s in (-1, 1): lamp = (np.hypot(y - s * 6.5, z - 7.6) < 1.05) & (f > 25.4) & (f < 28.2); put(lamp, 57); put(lamp & (np.hypot(y - s * 6.5, z - 7.6) < .8) & (f > 26.4), 33)
        put((f > 27.4) & (f < 29.6) & (a < 8) & (z > 3.6) & (z < 5), 57)
        # nua sau: san dat be phong, thung dien hai ben, duoi xe
        r = (f < -3.4) & (f > -28) & (a < 9.6) & (z > 3.4) & (z < 12.6); put(r, 92); put(r & (z > 11.7), 91); put(r & (z < 5.2), 95); put(r & (f < -27.2) & (a < 6) & (z > 6) & (z < 10) & (np.floor(z * 1.2) % 2 == 0), 58)
        put((f < -27.6) & (f > -28.7) & (abs(a - 8) < .9) & (abs(z - 9.4) < .8), 200); put((f < -27.4) & (f > -29.2) & (a < 9) & (z > 3.6) & (z < 5), 57)
        for k in (-8, -22): cp = (abs(f - k) < 4.4) & (a > 9) & (a < 13.2) & (z > 10) & (z < 14.4 - np.clip(a - 11.8, 0, 9) * .9); put(cp, 93); put(cp & (z > 13.5), 90); put(cp & (abs(f - k) < .5), 57)
        for s, t in ((1, 27), (-1, 22)): put((np.hypot(f - 4.6, y - s * 8.4) < .5) & (z > 10) & (z < t), 57); put((np.hypot(f - 4.6, y - s * 8.4) < .95) & (z > 13) & (z < 15), 60)
    if part != 'hull':
        u = (f - F0) * np.cos(TH) + (z - Z0) * np.sin(TH); w = -(f - F0) * np.sin(TH) + (z - Z0) * np.cos(TH)
        # xi lanh nang va chan be
        for s in (-1, 1):
            t = np.clip((z - 11.5) / 9, 0, 1); put((np.hypot(f - (-9 + 5 * t), y - s * 5.4) < 1.25) & (z > 11.5) & (w < .4), 57); put((np.hypot(f - (-9 + 5 * t), y - s * 5.4) < .85) & (z > 15.6) & (w < .4), 48)
        put((a < 6.4) & (w < .3) & (z > 11.5) & (f > -26) & (f < -17), 93)
        # long ray: day toi, hai thanh giap, hai duong day dien tu phat sang
        bed = (u > -1.6) & (u < 38.5) & (a < 6.6) & (w > -.4) & (w < 1.2); put(bed, 58); put(bed & (a > 5), 91); put(bed & (np.floor(u / 2.6) % 2 == 0) & (a < 5) & (w > .4), 55)
        rail = (u > -1) & (u < 39.6) & (a > 2.3) & (a < 3.7) & (w > .6) & (w < 2.3); put(rail, 57); put(rail & (w > 1.5) & (a < 3.4) & (a > 2.5), 9)
        for k in (3, 12, 21, 30): sd = (abs(u - k - 1) < 3.3) & (a > 6.1) & (a < 7.8) & (w > -.8) & (w < 2.9); put(sd, 90); put(sd & (abs(u - k - 1) < 2.3) & (w > .4) & (a > 7), 19)
        tip = (u > 35.6) & (u < 38.8) & (a > 5) & (a < 7.6) & (w > -.7) & (w < 2.2); put(tip, 57); put(tip & (abs(u - 37.2) < .55), 181)               # vach canh bao dau ray
        # tam chan luong phut phia sau
        bl = (u > -3.2) & (u < -1.2 + 0 * u) & (a < 7.6 - np.clip(w - 5, 0, 9) * .7) & (w > -.4) & (w < 8); put(bl, 92); put(bl & (w > 7.1), 89); put(bl & (u > -1.9) & (a < 5.6) & (np.floor(w * .8) % 2 == 0), 57); put(bl & (u < -2.4) & (abs(w - 4.6) < 1.4) & (a < 5), 19)
        # ngam giu canh
        for s in (-1, 1): put((abs(u - 13.5) < 1) & (abs(y - s * 5) < .9) & (w > 1) & (w < 4), 57)
        if load_drone:
            m = np.zeros(f.shape, bool); D = np.zeros(f.shape, np.uint8)
            def dput(k, c): D[k] = c
            drone(dput, u - DU, y, w - DW); m = D > 0; C[m] = D[m]; D0 &= ~m
    C = np.where(D0 & (C >= 88) & (C < 95), C + 1, C).astype(np.uint8); return C, (f, y), 0.

def craft():
    f, y, z = grid(14.6, 16.6, 16, -3.4, 9); C = np.zeros(f.shape, np.uint8)
    def put(m, c): C[m] = c
    drone(put, f, y, z); put((np.hypot(f - 3, y) < 1.5) & (z < -1) & (z > -2.6), 57); put((np.hypot(f - 3, y) < 1.0) & (z < -1.6) & (z > -2.9), 9); return C, (f, y), -3.

def bomb():
    f, y, z = grid(6, 6, 3.2, -3, 3.2); r = np.hypot(y, z); C = np.zeros(f.shape, np.uint8); R = I(f, [-5, -3, 2, 5.4], [1.1, 1.8, 1.8, .3]); C[(r < R) & (f > -5) & (f < 5.4)] = 92; C[(r < R) & (abs(f - .6) < 1.3)] = 9; C[(r < R) & (f > 3.2)] = 57
    C[(f < -2.6) & (f > -5.6) & (r < 2.9) & ((abs(y) < .4) | (abs(z) < .4))] = 57; return C, (f, y), -3.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); head, L = load('assets/usa_t1/usbdgtur.vxl'); t0 = L[0][0]
    J = [(out, 'usskyh', truck(1)), (out, 'usskyhwo', truck(0)), (out, 'usskyd', craft()), (out, 'usskyb', bomb())]
    if len(sys.argv) > 3: J += [(sys.argv[3], 'usskyh', truck(0, 'hull')), (sys.argv[3], 'usskyhtur', truck(1, 'tur'))]
    for o, name, (C, (f, y), z0) in J:
        V = shell(C, nn); d = np.array(C.shape); mn = np.array([f.min() - .5 / VOX, y.min() - .5 / VOX, z0]); mx = mn + d / VOX; t = t0[:64] + struct.pack('<6f', *mn, *mx) + bytes([int(q) for q in d]) + t0[91:]
        save(f'{o}/{name}.vxl', head, [(t, V)]); h = open('assets/usa_t1/usbdgtur.hva', 'rb').read(); open(f'{o}/{name}.hva', 'wb').write(h[:16] + struct.pack('<2I', 1, 1) + h[24:40] + struct.pack('<12f', 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0)); print(name, len(V), d.tolist())
    c = DU * np.cos(TH) - DW * np.sin(TH) + F0, DU * np.sin(TH) + DW * np.cos(TH) + Z0; print('FLH', round(c[0] * 6.034), 0, round(c[1] * 6.034))
