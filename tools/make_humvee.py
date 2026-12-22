"""Dung xe Humvee va tram sung .50 dieu khien tu xa bang voxel. Don vi do la don vi game, mui xe o x=0, chieu x+ ve duoi.
Chay: python3 tools/make_humvee.py <normals.json> <thu_muc_ra>
"""
import json, struct, sys
import numpy as np
from polish_abrams import load, save
from make_f22 import shell

VOX, HATCH = 1.8, 20.0                                  # voxel moi don vi; cua noc nam o goc toa do nen thap khong can TurretOffset
I = lambda q, xs, ys: np.interp(q, xs, ys)

def grid(x0, x1, y1, z0, z1):
    X = np.arange(x0, x1, 1 / VOX); Y = np.arange(-y1, y1 + .01, 1 / VOX); Y -= Y.mean(); return np.meshgrid(X, Y, np.arange(z0, z1, 1 / VOX), indexing='ij')

TONE = np.arange(256); TONE[84:93] = [89, 88, 89, 90, 91, 92, 93, 94, 95]           # ha ve tong xam xanh toi chung cua quan My

def body():
    x, y, z = grid(-1.5, 38, 11.8, 0, 17); a = abs(y); C = np.zeros(x.shape, np.uint8)
    def put(m, c): C[m] = c
    # son nguy trang o vuong mem, hai sac gan nhau
    u, v = np.floor(x / 2.3), np.floor((z + y * .6) / 2.3); camo = (np.sin(u * 1.7 + v * .9) + np.sin(v * 2.1 - u * .6 + 1.3)) > .62
    wheel = lambda r: np.minimum(np.hypot(x - 7, z - 4.1), np.hypot(x - 30, z - 4.1)) < r
    put((a < 8) & (z > 2.6) & (z < 7) & (x > 1.5) & (x < 35.5), 58)                    # gam
    side = np.where(z < 9, 10.7, 10.7 - (z - 9) * .18)
    # than duoi va chan bun
    top = I(x, [0, 1.2, 12.5, 13, 37], [8.2, 8.9, 10.2, 10.8, 10.8]); low = I(x, [0, 1.5, 34.5, 36.6], [5.2, 3.8, 3.8, 6.2])
    hull = (x > .4) & (x < 36.6) & (a < side) & (z < top) & (z > low)
    put(hull, 90); put(hull & camo, 92); put(hull & (z > top - .7), 87); put(hull & (z > top - .7) & camo, 89)
    # nap may noi, doc ve phia mui
    hood = (x > .6) & (x < 13.2) & (a < 6.7 - np.clip(z - 10.4, 0, 2) * .5) & (z >= 8) & (z < I(x, [.6, 13.2], [9.6, 12]))
    put(hood, 88); put(hood & camo, 90); put(hood & (z > I(x, [.6, 13.2], [9, 11.4])) & (a < 2.1) & (x > 3), 19)     # vach mau phe tren nap may
    put(hood & (abs(x - 8.2) < 1.2) & (a > 3.2) & (a < 5.4) & (z > 10), 58)                                          # khe thoat gio
    # hoc banh
    put(wheel(5.3) & (a > 6.8) & (z < 9.2), 0); put(wheel(5.3) & (a > 6.3) & (a <= 6.8) & (z < 9.2) & (z > 2.6), 60)
    # ca bin: kinh nghieng truoc, duoi vat
    half = 10.2 - np.clip(z - 10.6, 0, 9) * .30; roof = I(x, [13, 15, 26.2, 36.4], [10.8, 15.9, 15.9, 10.9])
    cab = (x > 13) & (x < 36.4) & (a < half) & (z >= 10.2) & (z < roof)
    put(cab, 89); put(cab & camo, 91); put(cab & (z > roof - .75), 85); put(cab & (z > roof - .75) & camo, 87)
    put(cab & (x > 27.6) & (x < 33) & (a < 6.6) & (z > roof - .8), 19)                                               # nap sau mau phe
    put(cab & (x > 27.6) & (x < 33) & (a < .5) & (z > roof - .8), 58); put(cab & (abs(x - 26.9) < .4), 58)
    ws = cab & (x < 15.3) & (z > 11.4) & (z < 15.2) & (a < 8); put(ws, 199); put(ws & (z > 13.2), 197); put(ws & (z > 14.3), 195); put(ws & (a < .55), 57)
    win = cab & (a > half - 1.1) & (z > 11.5) & (z < 14.9); put(win & (((x > 16.2) & (x < 20)) | ((x > 21.4) & (x < 25.4))), 198); put(win & (z > 13.7) & (((x > 16.2) & (x < 20)) | ((x > 21.4) & (x < 25.4))), 196)
    # cua, gan cua, bac len
    skin = hull & (a > side - .75)
    for q in (14.8, 20.6, 25.8): put(skin & (abs(x - q) < .35) & (z > 4.4), 57)
    for q in (17.7, 23.2): put(skin & (abs(abs(x - q) - abs(z - 7.4) * .55) < .3) & (z > 5.3) & (z < 9.6) & (abs(x - q) < 1.6), 94); put(skin & (abs(x - q - 1.9) < .5) & (abs(z - 9.9) < .4), 58)
    put((x > 13.4) & (x < 24.6) & (a > 9.6) & (a < 11.3) & (z > 3.2) & (z < 4.2), 57)
    # banh xe
    for q in (7, 30):
        r = np.hypot(x - q, z - 4.1); w = (r < 4.15) & (a > 7.3) & (a < 11.4); tread = np.floor(np.arctan2(z - 4.1, x - q) * 9 / np.pi) % 2 == 0
        put(w, 60); put(w & (r > 3.5) & tread, 57); put(w & (r < 2.3) & (a > 10.6), 87); put(w & (r < 2.3) & (r > 1.75) & (a > 10.2), 58); put(w & (r < .8) & (a > 10.2), 57)
    # mat truoc: luoi tan nhiet, den, can, khung chong va
    f = (x < 1.3) & (x > .3) & (a < 6.2) & (z > 6.1) & (z < 9.4); put(f, 88); put(f & (abs((a % 1.7) - .85) < .45) & (z > 6.6) & (z < 9), 61)
    lamp = (x < 1.4) & (x > .1) & (np.hypot(a - 8.2, z - 7.4) < 1.25); put(lamp, 57); put(lamp & (np.hypot(a - 8.2, z - 7.4) < .95), 33)
    put((x < 1.4) & (x > .1) & (a > 9.5) & (a < 10.4) & (abs(z - 7.4) < .6), 179)
    put((x > -.9) & (x < .7) & (a < 9.6) & (z > 3.9) & (z < 5.5), 57); put((x > -1.4) & (x < -.6) & (abs(a - 3.6) < .45) & (z > 4) & (z < 9.8), 58); put((x > -1.4) & (x < -.6) & (a < 4) & ((abs(z - 9.6) < .4) | (abs(z - 7.4) < .3)), 58)
    # duoi xe: den, can, banh du phong; ong xa cao, ang ten
    put((x > 36.2) & (x < 37.4) & (a < 9.2) & (z > 4.6) & (z < 6), 57); put((x > 36.1) & (x < 36.9) & (abs(a - 9.1) < .9) & (z > 7.4) & (z < 9), 200)
    put((x > 36.3) & (x < 37.7) & (np.hypot(y + 2.4, z - 8.6) < 2.7), 60); put((x > 37.2) & (x < 37.7) & (np.hypot(y + 2.4, z - 8.6) < 1.3), 57)
    put((np.hypot(x - 12.4, y - 9.4) < .7) & (z > 9.8) & (z < 15.4), 57)
    put((np.hypot(x - 35, y + 9.6) < .45) & (z > 10) & (z < 16.9), 58)
    put((x > 17.2) & (x < 23) & (np.hypot(x - 20, y) < 4.6) & (z > 15.4) & (z < 16.2), 57)                          # vanh cua noc
    return TONE[C].astype(np.uint8), (HATCH - (x.max() + .5 / VOX), y.min() - .5 / VOX, 0.)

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
        V = shell(C, nn); d = np.array(C.shape); mx = np.array(mn) + d / VOX; t = t0[:64] + struct.pack('<6f', *mn, *mx) + bytes([int(q) for q in d]) + t0[91:]
        save(f'{out}/{name}.vxl', head, [(t, V)]); h = open('assets/usa_t1/usbdgtur.hva', 'rb').read(); open(f'{out}/{name}.hva', 'wb').write(h[:16] + struct.pack('<2I', 1, 1) + h[24:40] + struct.pack('<12f', 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0)); print(name, len(V), list(d), np.round(mn, 1), np.round(mx, 1))
    print('FLH', [round(6.034 * v) for v in (14.4, 0, 19.6)])
