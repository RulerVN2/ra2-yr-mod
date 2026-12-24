"""Strazh cua Dong Au (ID EBSTR), xe phong khong phong xa, tac tu dau, khong dung khoi cua game goc hay cua mod nao.
Y tuong tu Sentinel cua Mental Omega (xe banh lop, hai khau phong khong ngoc cao). Net rieng: than thuyen tam banh, hai may phat tia co ong kinh phat sang xanh la nam giua bon thanh do,
hai binh dong vi boc chi sau lung noi ong sang thap, chao dan ban giua hai khau.
Don vi do la don vi game, f huong ra truoc, +y la ben trai, truc thap o TX. In ra diem ban (FLH). Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_strazh.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_apocalypse import paint
from make_rhino import star

AX, WR = (23.6, 10.2, -8.6, -22.), 6.                       # truc banh, ban kinh banh
PV, GY, GO, GL = (-3., 29.6), 11.6, np.radians(27), 29.   # truc nang (f, z), cach tam, goc ngoc, dau loa
SANG, LUC = 173, (173, 174, 175)                            # loi tia, thuy tinh xanh. Trong bang do sang cua game cac so nay cang chieu manh cang xanh, con 168-172 thi loa thanh trang

def rad(put, m, u, v, r):
    """dau phong xa tren nen vang"""
    c = np.hypot(u, v); t = np.degrees(np.arctan2(v, u)); k = m & (c < r); put(k, 180); put(k & (c > r * .3) & (c < r * .88) & ((t + 30) % 120 < 60), 57); put(k & (c < r * .18), 57); put(m & (c >= r) & (c < r + .7), 57)

def kinh(put, q, v, r):
    put(q, LUC[1]); put(q & (v > r * .35), LUC[0]); put(q & (v < -r * .4), LUC[2]); put(q & (abs(v - r * .1) < r * .34), SANG)

def hull():
    f, y, z = p = grid(37, 39, 18.6, 0, 34); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    top = I(f, [-35, -33, 17, 36, 37.6], [15.6, 19.6, 19.6, 13, 11.4]); low = I(f, [-35, -31, 27, 37.6], [9, 4.4, 4.4, 10]); half = 16.6 - abs(z - 13.4) * np.where(z > 13.4, .52, .5) - np.clip(f - 22, 0, 20) * .34; h = (f > -35) & (f < 37.6) & (a < half) & (z > low) & (z < top)
    sk = h & (a > half - 1.1); rf = h & (z > top - 1); put(h, 92); put(rf, 90); put(h & (z < 8), 95); put(sk & (z > 13.4), 91); put(sk & (abs(z - 13.4) < .5), 88); put(rf & (f > 17.4), 91); put(rf & (abs(f - 17.4) < .45), 57)
    # hoc banh va tam banh lop gai to, vanh thep nam bu long
    for k in AX:
        r = np.hypot(f - k, z - WR); an = np.arctan2(z - WR, f - k); q = (r < WR + 1.2) & (a > 9.4) & (z < 13); C[q & h] = 62; C[(r < WR + 1.2) & (a > 11) & (z < 13)] = 0
        w = (r < WR) & (a > 11) & (a < 17); put(w, 60); put(w & (r > WR - 1) & (np.floor(an * 10 / np.pi) % 2 == 0), 57); put(w & (abs(a - 14) < .5) & (r > WR - .8), 57); C[w & (r < 3.7) & (a > 16)] = 0; k2 = (a > 15) & (a < 16.2) & (r < 3.7); put(k2, 57); put(k2 & (r < 3.1), 91); put(k2 & (r > 1.6) & (r < 2.7) & (np.floor(an * 2.5 / np.pi + .5) % 2 == 0), 58); put((r < 1.3) & (a > 15) & (a < 17), 89)
        q = (r > WR + .9) & (r < WR + 2.4) & (a > 11.6) & (a < 17.4) & (z > 9.4); put(q, 93); put(q & (z > 13), 90)
    # suon tren: tam giap roi, tam mau phe co sao, luoi hut gio, xeng
    for s in (-1, 1):
        for k in (-28.6, -15.4, 1, 17): put(sk & (y * s > 0) & (abs(f - k) < .42) & (z > 13.8), 57)
        q = sk & (y * s > 0) & (f > 2.4) & (f < 15.6) & (z > 14.2) & (z < 18.6); put(q, 22); put(q & (z > 17.6), 20); put(q & star((f - 9) * s, z - 16.4, 2.2), 179)
        q = sk & (y * s > 0) & (f > -26.6) & (f < -17.4) & (z > 14.4) & (z < 18); put(q, 57); put(q & (np.floor((f + 60) / 1.4) % 2 == 0), 92)
        q = (abs(f + 7.4) < 5.6) & (abs(y * s - 15.4) < 1.5) & (z > 15.6) & (z < 19); put(q, 93); put(q & (z > 18.2), 90); put(q & (abs(abs(f + 7.4) - 3) < .45), 57)                            # thung do nghe
        for k in np.arange(-32, 17, 3.2): put(rf & (y * s > 0) & (abs(f - k) < .5) & (abs(a - 12) < .5), 57)
    # mui thuyen: tam chan song mau phe, hai den, hai kinh lai co nap, moc keo
    q = rf & (f > 27.6) & (f < 31.6); put(q, 21); put(q & (a > 6.4) & (a < 7.4), 57); q = (abs(f - 33) < .7) & (a < 11.6) & (z > 13) & (z < 16.4); put(q, 93); put(q & (z > 15.6), 89)
    for s in (-1, 1):
        q = (abs(y - s * 5.4) < 3.4) & (f > 18.6) & (f < 24) & (z > 17) & (z < 23 - np.clip(f - 20, 0, 9) * .75); put(q, 92); put(q & (z > 22 - np.clip(f - 20, 0, 9) * .75), 89); g = q & (f > 21) & (abs(y - s * 5.4) < 2.5) & (z > 18.6); put(g, 57); put(g & (abs(y - s * 5.4) < 2) & (z > 19), 198)
        d = np.hypot(y - s * 11.4, z - 15); q = (f > 27.4) & (f < 31.4) & (d < 1.9); put(q, 57); put(q & (f > 30.6) & (d < 1.4), 181); put((abs(f - 31.8) < .4) & (d < 2.3) & ((abs(y - s * 11.4) < .4) | (d > 1.8)), 57)
        k = np.hypot(f - 37.4, z - 9.4); put((abs(y - s * 5) < .9) & (k > .9) & (k < 2.1), 53)
    q = (abs(f - 20.6) < 2) & (a < 1.2) & (z > 18) & (z < 21); put(q, 57)
    # duoi: hai binh dong vi boc chi dung, vanh tan nhiet, khe kinh sang xanh, nap dau phong xa
    q = rf & (f < -13.6) & (f > -33) & (a < 12.4); put(q, 93); put(q & ((a > 11.6) | (f > -14.4)), 57)
    for s in (-1, 1):
        d = np.hypot(f + 24, y - s * 6.6); R = I(z, [19, 20.4, 28.6, 30.4], [6.1, 5.4, 5.4, 3.8]); q = (d < R) & (z > 18.6) & (z < 30.4); t = np.degrees(np.arctan2(y - s * 6.6, f + 24)); put(q, 55); put(q & (d < R - 1), 57); put(q & (z < 20.4), 57); put(q & (abs(z - 27.4) < .7), 57); put(q & (z > 29.4), 52)
        g = q & (z > 21.4) & (z < 26.6); e = g & (np.floor((t + 180) / 22.5) % 2 == 0); put(e, 60); e = g & (np.floor((t + 180) / 22.5) % 4 == 1); put(e, LUC[1]); put(e & (abs(z - 24) < 1.7), SANG); rad(put, q & (z > 29.4), f + 24, y - s * 6.6, 3)
        put(seg(p, None, (-19.4, s * 6.6, 28.4), (-13, s * 5, 24.6), 1.2), 57); put(seg(p, None, (-13, s * 5, 24.6), (-9, s * 4, 21.4), 1.2), 57)
        q = (abs(f + 34.6) < 1.1) & (abs(y - s * 11) < 2) & (abs(z - 14.4) < 1.1); put(q, 57); put(q & (f < -35) & (abs(y - s * 11) < 1.4) & (abs(z - 14.4) < .7), 200)
        q = seg(p, None, (-14, s * 13.4, 20.4), (-31, s * 13.4, 20.4), 1.4); put(q, 55); put(q & (z > 21), 52); put(seg(p, None, (-31, s * 13.4, 20.4), (-33, s * 13.4, 20.4), .9), 62)
    q = (f < -34) & (f > -36.2) & (a < 7.4) & (z > 7) & (z < 15); put(q, 57); put(q & (np.floor(z / 1.5) % 2 == 0), 92); q = (f < -34) & (f > -36.4) & (abs(z - 6) < 1.1) & (a < 12); put(q, 57); put(q & (f < -35.6) & (np.floor((y + z + 60) / 2) % 2 == 0), 180)
    r = np.hypot(f + 1, y); put((r < 11) & (z > 18.8) & (z < 20.8), 57); put((r < 10) & (r > 8.8) & (z > 20) & (z < 21), 55)
    put((np.hypot(f + 15, y + 14) < .5) & (z > 18) & (z < 33.8), 57); put((np.hypot(f + 15, y + 14) < 1.1) & (z > 18) & (z < 21.6), 60)
    return paint(C), (f, y), 0.

def turret():
    f, y, z = p = grid(17, 27, 17.4, 20, 50); a = abs(y); s_ = np.sign(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # thap thap vat goc, tai do hai ben
    top = I(f, [-13, -10, 5, 11], [26, 29.6, 29.6, 24.4]); w = 8.6 - np.clip(z - 23, 0, 9) * .3 - np.clip(f - 5, 0, 9) * .5 - np.clip(-9 - f, 0, 9) * .6; q = (f > -13) & (f < 11) & (a < w) & (z > 20.4) & (z < top); put(q, 94); put(q & (z > top - 1), 90); put(q & (z < 21.6), 57); put(q & (a > w - 1) & (abs(f + 3) < .45), 57)
    e = q & (f > 5) & (z > top - 1); put(e & (a < 1.8), 57); put(e & (a < 1.2), 198); put(q & (a > w - 1.1) & (f > -10) & (f < -4.4) & (z > 23) & (z < 27.6), 22)
    put((np.hypot(f - PV[0], z - PV[1]) < 2.5) & (a < GY), 56); put((np.hypot(f - PV[0], z - PV[1]) < 3.4) & (abs(a - 7.8) < .8), 57)
    # chao dan ban tren tru ngan, nhin cheo len
    put((np.hypot(f + 7, y) < 1.3) & (z > 28) & (z < 36.4), 57); n = np.array([np.cos(.6), np.sin(.6)]); u = (f + 5.4) * n[0] + (z - 38.4) * n[1]; v = np.hypot(-(f + 5.4) * n[1] + (z - 38.4) * n[0], y); q = (v < 6.2) & (abs(u - v * v * .075) < .75); put(q, 91); put(q & (u - v * v * .075 > 0), 88); put(q & (v > 5.4), 21); put((v < .55) & (u > 0) & (u < 4.2), 57); put((v < 1.1) & (abs(u - 4.4) < .8), 180); put((v < 1.9) & (u < .4) & (u > -2.2), 57)
    # hai may phat tia
    u = (f - PV[0]) * np.cos(GO) + (z - PV[1]) * np.sin(GO); v = -(f - PV[0]) * np.sin(GO) + (z - PV[1]) * np.cos(GO); b = a - GY; c = np.hypot(b, v); an = np.arctan2(v, b)
    q = (u > -10.4) & (u < 4.6) & (np.maximum(np.maximum(abs(b), abs(v)), (abs(b) + abs(v)) / 1.5) < 4.3); put(q, 92); put(q & (v > 3.3), 89); put(q & (v < -3.3), 95); put(q & (abs(u + 6.4) < .45), 57); put(q & (u < -9.5), 57); k = q & (u > -5.2) & (u < 3) & (b > 3.2) & (abs(v) < 2.2); put(k, 21); k = q & (u > -5.2) & (u < 3) & (v > 3.3) & (abs(b) < 2.2); put(k, 20)
    q = (u > 4.6) & (u < 9) & (c < 3.7); put(q, 56); put(q & (v > 1.8), 53); put(q & (np.floor(u / 1.1) % 2 == 0), 60)                                             # chong vanh chi
    q = (u > 9) & (u < 19.6) & (c < 1.75); kinh(put, q, v, 1.75); put(q & (abs((u - 9) % 3.6 - 3.3) < .4), 57)                                                      # ong thuy tinh
    for t in (np.pi / 4, 3 * np.pi / 4, -np.pi / 4, -3 * np.pi / 4): q = (u > 8.6) & (u < 20) & (np.hypot(b - 2.15 * np.cos(t), v - 2.15 * np.sin(t)) < .55); put(q, 55); put(q & (np.sin(t) > 0), 52)
    q = (u > 19.6) & (u < 22) & (c < 2.35); put(q, 57); put(q & (v > 1.2), 53); q = (u > 22) & (u < 26.4) & (c < 1.6); put(q, 56); put(q & (v > .6), 52); q = (u > 26.4) & (u < GL) & (c < I(u, [26.4, GL], [1.7, 2.35])); put(q, 57); put(q & (v > 1.2), 54); C[(u > GL - 1.6) & (u < GL) & (c < 1.55)] = 0; put((u > GL - 2.4) & (u < GL - .8) & (c < 1.55), SANG)
    q = seg((f, a, z), None, (-10, 5, 25), (PV[0] - 8, GY - 2.6, PV[1] - 5.6), 1.1); put(q & (C == 0), 57)
    return paint(C), (f, y), 20.

def flh(): return [tuple(round(6.034 * q) for q in (PV[0] + GL * np.cos(GO), s * GY, PV[1] + GL * np.sin(GO))) for s in (1, -1)]

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); emit(out, nn, 'ebstr', *hull()); emit(out, nn, 'ebstrtur', *turret()); print('FLH', *(','.join(map(str, q)) for q in flh()))
