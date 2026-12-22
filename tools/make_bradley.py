"""Dung Bradley IFV cua My: than sau banh va nam thap theo he IFV goc (0 ten lua, 1 phao, 2 can sua chua, 3 cong nghe cao, 4 be ten lua nang).
Giu dang, kich thuoc va net nhan dang cua mau dau tien; khoi day gap doi, giap phang ro mang, mau phe gom thanh vach.
Don vi do la don vi game, f huong ra truoc, goc toa do o truc thap. In ra diem ban (FLH) cho artmod.ini.
Chay: python3 tools/make_bradley.py <normals.json> <thu_muc_ra>
"""
import json, struct, sys
import numpy as np
from polish_abrams import load, save
from make_f22 import shell
from make_linebacker import I, VOX, grid, painter

CF, Z0 = -1.5, 17.4                                                     # tam va chan thap

def seg(p, q, a, b, r, r2=None):
    """mat na con nhong tu a den b"""
    f, y, z = p; a, b = np.array(a, float), np.array(b, float); v = b - a; t = np.clip(((f - a[0]) * v[0] + (y - a[1]) * v[1] + (z - a[2]) * v[2]) / max(v @ v, 1e-6), 0, 1)
    d = np.sqrt((f - a[0] - t * v[0])**2 + (y - a[1] - t * v[1])**2 + (z - a[2] - t * v[2])**2); return d < r + ((r if r2 is None else r2) - r) * t

def body():
    f, y, z = grid(23, 26.6, 16.6, 0, 27.6); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); WH = (-14.8, .3, 15.4)
    put((a < 10.6) & (z > 3.2) & (z < 9) & (f > -20.6) & (f < 20.5 + np.clip(z - 3.2, 0, 4) * .7), 57)                                   # gam
    hw = I(z, [7.4, 9.4, 13.6, 17.8], [14.6, 15.6, 14.8, 11.8]) - np.clip(f - 19.5, 0, 9) * .42 - np.clip(-20 - f, 0, 3) * .5
    top = I(f, [-22, -21, 9.6, 13.6, 25.4], [16.4, 17.8, 17.8, 16.2, 9.6]); low = I(f, [-22, -19.6, 20, 25.4], [9.2, 7.4, 7.4, 8.2])
    h = (f > -22) & (f < 25.4) & (a < hw) & (z < top) & (z > low); sk = h & (a > hw - .8); rf = h & (z > top - .8); gl = rf & (f > 13.4)
    put(h, 92); put(h & (z > 13.6), 91); put(rf, 89); put(gl, 90); put(h & (z < 8.6), 95); put(rf & (a > hw - 1.4) & (f < 13), 88)          # mang giap: hong, vai nghieng, noc
    # hong xe: gan phan tam, vach mau phe, lo chau mai
    for q in (-7.2, 7.8): put(sk & (abs(f - q) < .4) & (z > 8.4), 57)
    put(sk & (abs(z - 13.6) < .4), 95)
    for l, r in ((-20.4, -8.6), (-5.8, 6.4), (9.2, 17)): put(sk & (f > l) & (f < r) & (z > 11.2) & (z < 13), 19)
    for q in (-14, -.2, 10.6): put(sk & (abs(f - q) < 1.9) & (z > 14.2) & (z < 16.2), 94); put(sk & (abs(f - q) < 1.2) & (abs(z - 15.2) < .55), 60)
    # hoc banh va banh
    for k in WH:
        r = np.hypot(f - k, z - 5.2); put((r < 6.1) & (a > 10.4) & (z < 12), 0); put((r < 6.1) & (a > 9.6) & (a <= 10.4) & (z < 11.6), 60)
        ar = (r >= 6.1) & (r < 6.9) & (a > hw - .8) & (z > 7) & h; put(ar, 95)
    for k in WH:
        r = np.hypot(f - k, z - 5.2); an = np.arctan2(z - 5.2, f - k); w = (r < 5.2) & (a > 10.8) & (a < 15.8)
        put(w, 60); put(w & (r > 4.5) & (np.floor(an * 11 / np.pi) % 2 == 0), 57); face = w & (a > 14.8); put(face & (r > 4) & (r < 4.5), 57); put(w & (r < 3.3) & (a > 15.1), 0)
        put((r < 3.3) & (a > 14.2) & (a <= 15.1), 57); put((r < 2.8) & (a > 14.2) & (a <= 15.1), 92); put((r < 2.5) & (r > 1.5) & (a > 14.2) & (a <= 15.1) & (np.floor(an * 3 / np.pi + .5) % 2 == 0), 57); put((r < 1) & (a > 14.2) & (a < 15.6), 89)
    # mui: kinh lai xe, hai vach mau phe, tam chan nuoc, den
    vz = rf & (f > 10.6) & (f < 13.4) & (a < 7.4); put(vz, 57); put(vz & (f > 11.2) & (a < 6.9), 198); put(vz & (f > 12.3) & (a < 6.9), 196); put(vz & (abs(a - 2.4) < .35), 57)
    put(gl & (abs(a - 3.6) < 1.3) & (f > 14.6) & (f < 23.6), 19); put(gl & (abs(f - 14) < .35), 57); put(gl & (abs(f - 20.6) < .35) & (a < 9), 57); put(gl & (abs(a - 7.6) < .35) & (f < 20.6), 57)
    put(gl & (y > 8.4) & (y < 11.2) & (f > 14.6) & (f < 19.6) & (np.floor(f * .9) % 2 == 0), 57)
    for s in (-1, 1):
        q = (abs(y - s * 9.6) < 1.7) & (f > 21) & (f < 25.2) & (z > 9) & (z < 12.4); put(q, 57); put(q & (f > 24.2) & (abs(y - s * 9.6) < 1.1) & (z > 9.6) & (z < 11.6), 33)
        put((abs(f - 25.4) < .8) & (abs(y - s * 5) < .7) & (abs(z - 8.8) < .8), 57)
    # noc sau: cua cho quan, thung do, ang ten
    ht = rf & (f < -11.6) & (f > -20) & (a < 6.6); put(ht, 90); put(rf & (f < -11.2) & (f > -20.4) & (a < 7) & ((abs(f + 15.8) > 4.1) | (a > 6.4) | (a < .35)), 57)
    for s in (-1, 1):
        b = (f > -21) & (f < -12.4) & (abs(y - s * 10) < 2) & (z > 16.6) & (z < 20); put(b, 93); put(b & (z > 19.2), 90); put(b & (abs(f + 16.7) < .35), 57)
    ring = np.hypot(f - CF, y); put((ring < 9.6) & (z > 17) & (z < 18.2), 57)
    put((np.hypot(f + 19.6, y + 6.6) < .5) & (z > 17) & (z < 27.4), 57); put((np.hypot(f + 19.6, y - 6.6) < .5) & (z > 17) & (z < 24.4), 57); put((np.hypot(f + 19.6, y - 6.6) < .8) & (z > 23) & (z < 24.6), 19)
    # duoi: cua ha, den hau, can
    rr = h & (f < -21.2); put(rr & (a < 8.4) & (z > 8.6) & (z < 16.6), 93); put(rr & (a < 8.8) & (z > 8.2) & (z < 17) & ((a > 8) | (z > 16.2) | (z < 8.8)), 57); put(rr & (a < 1.8) & (abs(z - 12.8) < .7), 57); put(rr & (abs(a - 5) < 1.6) & (abs(z - 12.4) < 1), 19)
    put((f < -20.8) & (f > -22.6) & (abs(a - 11.2) < 1.1) & (abs(z - 11.6) < 1), 200); put((f < -20) & (f > -22.6) & (a < 13) & (z > 6.6) & (z < 7.8), 57)
    return C, (f, y), 0.

class Tur:
    def __init__(t, b=17, fr=24, w=12.4, z1=35.4): t.p = grid(b, fr, w, Z0, z1); t.f, t.y, t.z = t.p; t.a = abs(t.y); t.C = np.zeros(t.f.shape, np.uint8); t.put = painter(t.C)
    def base(t, h=4.6, band=True):
        f, a, k, put = t.f - CF, t.a, t.z - Z0, t.put; put((np.hypot(f, a) < 9.2) & (k < .9), 57)
        hw = 8 - np.clip(k - 1.4, 0, 9) * .55; m = (k > .5) & (k < h) & (a < hw) & (f < 9.6 - np.clip(k - 1, 0, 9) * .8 - np.clip(a - 3, 0, 9) * .75) & (f > -9.6 + np.clip(a - 5, 0, 9) * .8 + k * .2)
        put(m, 92); put(m & (k > h - .8), 90); put(m & (k < 1.4), 95); put(m & (abs(f + 1.2) < .35) & (k > h - .8), 57)
        if band: put(m & (a > hw - .8) & (k > 1.6) & (f < 3) & (f > -6), 19)
        r = (f < -8.4) & (f > -11.6) & (a < 5.4) & (k > .8) & (k < 3.8); put(r, 93); put(r & (np.floor((t.y + 30) / 1.4) % 2 == 0) & (f < -10.8), 57); put(r & (k > 3), 91)     # thung do duoi
        t.h = Z0 + h
    def box(t, a, b, c): put = t.put; put((t.f > a[0]) & (t.f < b[0]) & (t.y > a[1]) & (t.y < b[1]) & (t.z > a[2]) & (t.z < b[2]), c)
    def cap(t, a, b, r, c, r2=None): t.put(seg(t.p, None, a, b, r, r2), c)
    def tube(t, f0, f1, y, z, r, c): t.put((t.f > f0) & (t.f < f1) & (np.hypot(t.y - y, t.z - z) < r), c)
    def sight(t, f, y, z):
        t.box((f - 1.6, y - 1.6, z), (f + 1.6, y + 1.6, z + 2.6), 91); t.box((f - 1.6, y - 1.6, z + 1.9), (f + 1.6, y + 1.6, z + 2.6), 89); t.box((f + .8, y - 1.1, z + .5), (f + 1.7, y + 1.1, z + 1.9), 196)

def turrets():
    R = []; TH = np.radians(13)
    # 0: hai ong ten lua, nong 25 mm o giua
    t = Tur(); t.base(4.2); u0, w0 = -3.4, 26.2; u = (t.f - u0) * np.cos(TH) + (t.z - w0) * np.sin(TH); w = -(t.f - u0) * np.sin(TH) + (t.z - w0) * np.cos(TH); put = t.put
    put((abs(u) < 4.4) & (t.a < 2) & (w > -4.8) & (w < 1.2), 57); put((abs(u + .6) < 3) & (t.a < 1.7) & (w > .6) & (w < 2.2), 93); put((abs(u - 1.8) < .8) & (t.a < .8) & (w > 1.8) & (w < 3), 200)
    for s in (-1, 1):
        r = np.hypot(t.y - s * 4.6, w); m = (u > -9.4) & (u < 8) & (r < 3); put(m, 91); put(m & (w > 2), 89); put(m & (w < -1.6), 94); put(m & (abs(u + 1.6) < 2.6), 19); put(m & ((abs(u + 5) < .4) | (abs(u - 1.8) < .4)), 57)
        put(m & (u < -8.4), 57); put((r < 3.3) & (u > 5.6) & (u < 8.2), 57); put((r < 2.4) & (u > 7.2) & (u < 8), 60); put((r < 1.5) & (u > 7.2) & (u < 8.6), 54); put((r < .8) & (u > 7.2) & (u < 9.2), 182)
    t.box((5.5, -1.8, 18.6), (9, 1.8, 21.6), 94); t.tube(8.6, 15.6, 0, 20.2, .75, 57); t.tube(14.2, 16, 0, 20.2, 1.15, 60)
    R.append(('usbrdtur', t, (u0 + 8.6 * np.cos(TH), 4.6, w0 + 8.6 * np.sin(TH)), 'Weapon1'))
    # 1: phao tu dong
    t = Tur(); t.base(5.4)
    t.box((5, -2.7, 18.6), (9.6, 2.7, 23), 94); t.box((5, -2.7, 22.2), (9.6, 2.7, 23), 91); t.tube(9.2, 14, 0, 20.8, 1.8, 54); t.put((t.f > 9.6) & (t.f < 14) & (np.hypot(t.y, t.z - 20.8) < 1.85) & (np.floor(t.f / 1.1) % 2 == 0), 60); t.tube(13.6, 22, 0, 20.8, 1.05, 57); t.tube(20, 23, 0, 20.8, 1.55, 60)
    for s in (-1, 1): c = 9.2 * s; t.box((-5.4, c - 1.7, 18.4), (2.4, c + 1.7, 21.8), 93); t.box((-5.4, c - 1.7, 21), (2.4, c + 1.7, 21.8), 90); t.put((t.a > 10.2) & (abs(t.f + 1.5) < 1.2) & (abs(t.z - 20) < .6), 182)
    t.cap((-5.4, -2.8, 22.6), (-5.4, -2.8, 23.4), 2.4, 93); t.cap((-5.4, -2.8, 23.8), (-5.4, -2.8, 24), 1.5, 57); t.sight(1, 3.2, 22.6); R.append(('usbrdtur1', t, (23, 0, 20.8), 'Weapon3'))
    # 2: can sua chua
    t = Tur(z1=36.4); t.base(3.6); A, B, D = (-6.5, 0, 23.4), (1.5, 0, 32.4), (13, 0, 26)
    t.cap((-6.5, 0, 20), (-6.5, 0, 22), 3.2, 57); t.cap(A, B, 1.9, 182); t.cap(B, D, 1.5, 182); t.put((t.C == 182) & (np.floor((t.f + t.z * .5) / 2.3) % 2 == 0), 57); t.cap((-1.5, 0, 22), (1, 0, 29.6), .8, 54)
    t.cap((*A[:1], -2.4, A[2]), (*A[:1], 2.4, A[2]), 2.1, 93); t.cap((B[0], -1.8, B[2]), (B[0], 1.8, B[2]), 2.2, 93); t.cap((D[0], -2.2, D[2]), (D[0], 2.2, D[2]), 1.6, 93)
    for s in (-1, 1): t.cap((13.4, 2 * s, 25.6), (16, 2.4 * s, 23.2), .75, 57); t.cap((16, 2.4 * s, 23.2), (16.2, 1.2 * s, 21.4), .75, 57); t.box((-2, min(4 * s, 7.6 * s), 20.6), (4.6, max(4 * s, 7.6 * s), 23), 93); t.box((-2, min(4 * s, 7.6 * s), 22.2), (4.6, max(4 * s, 7.6 * s), 23), 90); t.box((1, min(7 * s, 7.8 * s), 21.4), (2.2, max(7 * s, 7.8 * s), 22.2), 182)
    t.cap((14.4, 0, 24.6), (15.2, 0, 23), .9, 196); R.append(('usbrdtur2', t, (15.2, 0, 23), 'Weapon2 Weapon13'))
    # 3: cong nghe cao: loi nang luong trong vong tu
    t = Tur(); t.base(5); ax = 25.6
    t.box((-6, -3.4, 22), (2, 3.4, 27.6), 92); t.box((-6, -3.4, 26.8), (2, 3.4, 27.6), 90); t.put((t.f > -7) & (t.f < -5.6) & (t.a < 2.8) & (t.z > 22.6) & (t.z < 26.6) & (np.floor(t.z) % 2 == 0), 57)
    t.tube(1, 13, 0, ax, 1.9, 193)
    for q in (3.4, 6.8, 10.2): t.tube(q - .9, q + .9, 0, ax, 3.4, 92); t.put((abs(t.f - q) < .9) & (np.hypot(t.y, t.z - ax) < 3.4) & (t.z > ax + 2.2), 89); t.tube(q - .3, q + .3, 0, ax, 3.6, 57)
    t.tube(12.2, 14.6, 0, ax, 2.9, 57); t.tube(13.6, 15, 0, ax, 1.9, 193); t.box((2, -.9, 21.4), (12, .9, 23), 57)
    for s in (-1, 1): t.cap((-6, 5.6 * s, 24), (.6, 5.6 * s, 24), 1.9, 57); t.put((np.hypot(t.y - 5.6 * s, t.z - 24) < 2.05) & ((abs(t.f + 4.6) < .6) | (abs(t.f + .8) < .6)), 193); t.cap((1.6, 5 * s, 24.4), (4.6, 2.6 * s, 25), .7, 57)
    t.cap((-3, 0, 27.6), (-3, 0, 30), .8, 57); t.cap((-3, 0, 30.4), (-3, 0, 30.6), 1.4, 193); R.append(('usbrdtur3', t, (15, 0, ax), 'Weapon7-12 Weapon14-16'))
    # 4: be ten lua nang, hai hop bon ong
    t = Tur(); t.base(4.2, False); TH = np.radians(9); u = (t.f + 2) * np.cos(TH) + (t.z - 27) * np.sin(TH); w = -(t.f + 2) * np.sin(TH) + (t.z - 27) * np.cos(TH); put = t.put
    t.box((-5, -3, 21), (2, 3, 25.6), 93); t.box((-5, -3, 24.8), (2, 3, 25.6), 90); t.sight(-1, 0, 25.4)
    for s in (-1, 1):
        c = t.y * s; m = (abs(u) < 8.2) & (c > 3.4) & (c < 11.8) & (abs(w) < 4.4); put(m, 91); put(m & (w > 3.6), 89); put(m & (w < -3.4), 95); put(m & (abs(u + .8) < 2.4) & (w > -3.4), 19); put(m & ((abs(u - 2.2) < .4) | (abs(u + 3.8) < .4) | (abs(u - 6.8) < .4)), 57); put(m & (u < -7.4), 57)
        for q in (5.6, 9.6):
            for v in (-2, 2): r = np.hypot(c - q, w - v); put((r < 1.65) & (u > 7) & (u < 9), 60); put((r < 1.65) & (r > 1.2) & (u > 7) & (u < 8.8), 57); put((r < 1.0) & (u > 7) & (u < 9.2), 54); put((r < .7) & (u > 7) & (u < 9.8), 183)
    R.append(('usbrdtur4', t, (-2 + 9.2 * np.cos(TH), 7.6, 27 + 9.2 * np.sin(TH)), 'Weapon17')); return R

def emit(out, nn, name, C, fy, z0):
    head, L = load('assets/usa_t3/uslbktur.vxl'); t0 = L[0][0]; hva = open('assets/usa_t3/uslbktur.hva', 'rb').read(); f, y = fy
    V = shell(C, nn); d = np.array(C.shape); assert d.max() < 256; mn = np.array([f.min() - .5 / VOX, y.min() - .5 / VOX, z0]); mx = mn + d / VOX
    save(f'{out}/{name}.vxl', head, [(t0[:64] + struct.pack('<6f', *mn, *mx) + bytes([int(q) for q in d]) + t0[91:], V)]); open(f'{out}/{name}.hva', 'wb').write(hva); print(name, len(V), d.tolist())

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); C, fy, z0 = body(); emit(out, nn, 'usbrd', C, fy, z0)
    for name, t, p, w in turrets(): emit(out, nn, name, t.C, (t.f, t.y), Z0); print('  FLH', w, ','.join(str(round(6.034 * v)) for v in p))
