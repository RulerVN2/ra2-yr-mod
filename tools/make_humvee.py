"""Dung xe Humvee va tram sung .50 dieu khien tu xa bang voxel. Don vi do la don vi game, mui xe o x=0, chieu x+ ve duoi.
Chay: python3 tools/make_humvee.py <normals.json> <thu_muc_ra>
"""
import json, struct, sys
import numpy as np
from polish_abrams import load, save
from make_f22 import shell

VOX, HATCH = 2.2, 20.0                                  # voxel moi don vi; cua noc nam o goc toa do nen thap khong can TurretOffset
I = lambda q, xs, ys: np.interp(q, xs, ys)

def grid(x0, x1, y1, z0, z1):
    X = np.arange(x0, x1, 1 / VOX); Y = np.arange(-y1, y1 + .01, 1 / VOX); Y -= Y.mean(); return np.meshgrid(X, Y, np.arange(z0, z1, 1 / VOX), indexing='ij')

def body():
    x, y, z = grid(-1.5, 38, 12, 0, 17.4); a = abs(y); C = np.zeros(x.shape, np.uint8); AX = (7, 30)
    def put(m, c): C[m] = c
    wheel = lambda r: np.minimum(np.hypot(x - AX[0], z - 4.3), np.hypot(x - AX[1], z - 4.3)) < r
    put((a < 8) & (z > 2.6) & (z < 7) & (x > 1.5) & (x < 35.5), 58)                    # gam
    side = np.where(z < 9, 10.7, 10.7 - (z - 9) * .18)
    # than duoi: mang phang, canh tren sang, bac cua toi
    top = I(x, [0, 1.2, 12.5, 13, 37], [8.2, 8.9, 10.2, 10.8, 10.8]); low = I(x, [0, 1.5, 34.5, 36.6], [5.2, 3.8, 3.8, 6.2])
    hull = (x > .4) & (x < 36.6) & (a < side) & (z < top) & (z > low); skin = hull & (a > side - .7)
    put(hull, 91); put(hull & (z > top - .7), 89); put(skin & (z < 5.2), 94)
    put(skin & (x > 14.8) & (x < 25.8) & (z > 6.2) & (z < 8.4), 19)                                                  # vach mau phe lien hai cua
    for q in (14.4, 20.3, 26.2): put(skin & (abs(x - q) < .35) & (z > 4.4), 57)
    for q in (19, 24.9): put(skin & (abs(x - q) < .65) & (abs(z - 9.4) < .4), 57)
    # nap may: doc ve mui, hai gan chim, vach mau phe giua, luoi thoat gio
    ht = I(x, [.6, 13.2], [9.6, 12.2]); hood = (x > .6) & (x < 13.2) & (a < 6.9 - np.clip(z - 10.4, 0, 2) * .5) & (z >= 8) & (z < ht); hs = hood & (z > ht - .8)
    put(hood, 91); put(hs, 88); put(hs & (a < 2) & (x > 2.4) & (x < 11.8), 19); put(hs & (abs(a - 2.5) < .35) & (x > 2), 57); put(hs & (abs(x - 12.5) < .35), 57)
    lv = hs & (a > 3.6) & (a < 5.6) & (x > 6.4) & (x < 10.6); put(lv, 60); put(lv & (np.floor(x * 1.1) % 2 == 0), 57)
    # hoc banh, vanh chan bun
    put(wheel(5.4) & (a > 6.8) & (z < 9.4), 0); put(wheel(5.4) & (a > 6.3) & (a <= 6.8) & (z < 9.4) & (z > 2.6), 60); put(wheel(6.1) & ~wheel(5.4) & skin & (z > 5), 95)
    # ca bin: kinh nghieng truoc, duoi vat
    half = 10.3 - np.clip(z - 10.6, 0, 9) * .32; roof = I(x, [13, 15.4, 26.2, 36.4], [10.8, 16.1, 16.1, 11])
    cab = (x > 13) & (x < 36.4) & (a < half) & (z >= 10.2) & (z < roof); rf = cab & (z > roof - .8); cs = cab & (a > half - 1)
    put(cab, 91); put(rf, 88); put(cs & (z < 11.1), 93)
    ws = cab & (x < 15.9) & (z > 11.2) & (z < 15.4) & (a < 8.6) & (z > roof - 1.6); put(ws, 57); gl = ws & (z > 11.8) & (z < 15) & (a < 8) & (a > .5); put(gl, 198); put(gl & (z > 13.9), 196)
    for l, r in ((15.6, 19.7), (21, 25.5)):                                                                          # kinh cua: vien toi, vet sang phia tren
        w = cs & (x > l) & (x < r) & (z > 11.3) & (z < 15.2); put(w, 57); g = w & (x > l + .6) & (x < r - .6) & (z > 11.9) & (z < 14.7); put(g, 198); put(g & (z > 13.7), 196)
    # duoi vat: hai canh nap mau phe
    dk = rf & (x > 28.2) & (x < 33.8); put(dk & (a > 1) & (a < 6.6), 19); put(rf & (x > 27.6) & (x < 34.4) & (a < 7.2) & ((x < 28.2) | (x > 33.8) | (a > 6.6)), 57); put(rf & (a < .45) & (x > 28) & (x < 34), 57); put(cab & (abs(x - 26.9) < .4), 57)
    put(cs & (x > 28.6) & (x < 32) & (z > 11.3) & (z < roof - 1.6) & (np.floor(z * 1.1) % 2 == 0), 57)                   # khe gio hong sau
    # bac len, banh xe
    put((x > 13.6) & (x < 24.6) & (a > 9.6) & (a < 11.4) & (z > 3) & (z < 4.1), 57)
    for q in AX:
        r = np.hypot(x - q, z - 4.3); an = np.arctan2(z - 4.3, x - q); w = (r < 4.45) & (a > 7.2) & (a < 11.7); put(w, 60); put(w & (r > 3.7) & (np.floor(an * 9 / np.pi) % 2 == 0), 57)
        put(w & (r < 2.7) & (a > 11.1), 0); h = (a > 10.4) & (a <= 11.1); put(h & (r < 2.7), 57); put(h & (r < 2.3), 91); put(h & (r < 2) & (r > 1.2) & (np.floor(an * 2.5 / np.pi) % 2 == 0), 57); put((r < .8) & (a > 10.4) & (a < 11.6), 88)
    # mat truoc: luoi tan nhiet, den, can, khung chong va
    f = (x < 1.3) & (x > .3) & (a < 6.4) & (z > 6) & (z < 9.4); put(f, 89); put(f & (a < 5.9) & (np.floor(a / .85 + .5) % 2 == 0) & (z > 6.5) & (z < 9), 61)
    lamp = (x < 1.4) & (x > .1) & (np.hypot(a - 8.2, z - 7.4) < 1.35); put(lamp, 57); put(lamp & (np.hypot(a - 8.2, z - 7.4) < .95), 33)
    put((x < 1.4) & (x > .1) & (a > 9.6) & (a < 10.5) & (abs(z - 7.4) < .6), 179)
    put((x > -.9) & (x < .7) & (a < 9.8) & (z > 3.7) & (z < 5.4), 57); put((x > -1.4) & (x < -.6) & (abs(a - 4) < .5) & (z > 4) & (z < 9.8), 57); put((x > -1.4) & (x < -.6) & (a < 4.4) & ((abs(z - 9.5) < .45) | (abs(z - 7.3) < .4)), 57)
    # duoi xe: den, can, banh du phong; ong xa cao, ang ten
    put((x > 36.2) & (x < 37.4) & (a < 9.4) & (z > 4.4) & (z < 6), 57); put((x > 36.1) & (x < 36.9) & (abs(a - 9.1) < .9) & (z > 7.4) & (z < 9), 200)
    sp = np.hypot(y + 2.4, z - 9); put((x > 36.3) & (x < 37.8) & (sp < 3), 60); put((x > 37.2) & (x < 37.8) & (sp < 1.7), 92); put((x > 37.2) & (x < 37.9) & (sp < .7), 57)
    put((np.hypot(x - 12.6, y - 9.4) < .8) & (z > 9.8) & (z < 15.6), 57); put((np.hypot(x - 12.6, y - 9.4) < 1.1) & (z > 10.4) & (z < 13.2), 60)
    put((np.hypot(x - 35, y + 9.4) < .5) & (z > 10) & (z < 17.3), 57)
    put((np.hypot(x - 20, y) < 5.4) & (z > 15.4) & (z < 16.5), 57)                                                    # vanh cua noc
    return C, (HATCH - (x.max() + .5 / VOX), y.min() - .5 / VOX, 0.)

def turret():
    """tram sung .50 dieu khien tu trong xe: khong co xa thu, co cum kinh ngam ben hong"""
    x, y, z = grid(-14.6, 6, 6, 15.6, 23.4); a = abs(y); C = np.zeros(x.shape, np.uint8); f = -x                        # f: huong ra truoc
    def put(m, c): C[m] = c
    r = np.hypot(x, y); put((r < 4.8) & (z < 16.9), 92); put((r < 4.8) & (r > 4.0) & (z > 16.2) & (z < 16.9), 90); put((r < 3.4) & (z < 17.7), 57)
    # cang chu U om than sung, ma ngoai co vach mau phe
    fork = (a > 1.5) & (a < 2.6) & (abs(f) < 2.3 - np.clip(z - 19, 0, 5) * .35) & (z > 17) & (z < 21.2); put(fork, 91); put(fork & (z > 20.4), 89); put(fork & (a > 2.1) & (abs(z - 18.8) < .7), 19)
    # sung: hop khoa nong, nap, nong co ao tan nhiet, loa giam giat
    put((f > -4.2) & (f < 4.6) & (a < 1.2) & (z > 18.6) & (z < 20.7), 57); put((f > -3.4) & (f < 4) & (a < .7) & (z > 20.2) & (z < 21), 54); put((f > -4.9) & (f <= -4.2) & (a < .8) & (abs(z - 19.6) < .6), 60)
    put((f >= 4.6) & (f < 7.6) & (np.hypot(y, z - 19.6) < .95), 58); put((f >= 4.6) & (f < 7.6) & (np.hypot(y, z - 19.6) < .95) & (np.floor(f * 1.4) % 2 == 0), 55); put((f >= 7.4) & (f < 13.4) & (np.hypot(y, z - 19.6) < .55), 58); put((f > 13.1) & (np.hypot(y, z - 19.6) < .9), 56)
    # hop dan ben trai, cum quang hoc ben phai
    put((f > -2.4) & (f < 1.8) & (y > 2.6) & (y < 5) & (z > 17.2) & (z < 19.8), 93); put((f > -2.4) & (f < 1.8) & (y > 2.6) & (y < 5) & (z > 19.2), 91); put((f > -.6) & (f < .2) & (y > 2.6) & (y < 5) & (z > 17.2) & (z < 19.8), 57)
    put((f > -1.6) & (f < 2.6) & (y < -2.6) & (y > -5) & (z > 18.4) & (z < 21.8), 90); put((f > 2) & (f < 3) & (np.hypot(y + 3.8, z - 20.1) < 1.15), 57); put((f > 2.4) & (f < 3.2) & (np.hypot(y + 3.8, z - 20.1) < .8), 193)
    return C, (-(x.max() + .5 / VOX), y.min() - .5 / VOX, 15.6)

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); head, L = load('assets/usa_t1/usbdgtur.vxl'); t0 = L[0][0]
    for name, (C, mn) in (('ushmv', body()), ('ushmvtur', turret())):
        q = (C >= 88) & (C < 95); C[q] += 1                                         # cung nac xam xanh voi Bradley, Bulldog
        V = shell(C, nn); d = np.array(C.shape); mx = np.array(mn) + d / VOX; t = t0[:64] + struct.pack('<6f', *mn, *mx) + bytes([int(q) for q in d]) + t0[91:]
        save(f'{out}/{name}.vxl', head, [(t, V)]); h = open('assets/usa_t1/usbdgtur.hva', 'rb').read(); open(f'{out}/{name}.hva', 'wb').write(h[:16] + struct.pack('<2I', 1, 1) + h[24:40] + struct.pack('<12f', 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0)); print(name, len(V), list(d), np.round(mn, 1), np.round(mx, 1))
    print('FLH', [round(6.034 * v) for v in (14.4, 0, 19.6)])
