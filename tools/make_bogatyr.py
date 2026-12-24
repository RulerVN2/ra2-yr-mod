"""Bogatyr Tank cua Eastern Bastion (ID EBBGT), xe tang chu luc can bang, dung lai tu dau theo tranh cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: than det va dai, tam chan nuoc chu V, vay suon nam tam che nua banh, hang rang duoi mui, thap tron thap be ngang, bat che nong, nong phu ben canh nong chinh, hai cum ong khoi, soc mau phe,
den soi tren cua truong xe, hai ang-ten, hai thung dau sau duoi. Them: khung dung dan loi uran xanh mo sau thap, hop voi Nuclear Heart. Nong thu ve dung ti le trong game (docs/WORKFLOW.md).
Don vi do la don vi game, f huong ra truoc, y duong la ben trai xe. In ra diem ban (FLH) cua nong chinh va nong phu. Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_bogatyr.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_apocalypse import tan
from make_rhino import olive

ZT, GZ, GF, TF = 13.8, 19.0, 52.0, 1.0                                 # san thap, truc nong, dau nong, tam thap
PY, PZ, PF = -5.6, 19.6, 31.0                                          # nong phu: ngang (ben phai), cao, dau nong
URAN = (168, 170, 172)                                                 # xanh mo cua loi uran

def hull():
    f, y, z = grid(38, 39, 23, 0, 22); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    tracks(put, f, a, z, 32.4, (), 11, 20)
    for k in (-27.6, 28.2): r = np.hypot(f - k, z - 6); w = (a > 19) & (a < 20.6); put(w & (r < 3.1), 57); put(w & (r < 2.3), 91); put(w & (r < 1), 88)
    for k in (-20.6, -12.4, -4.2, 4, 12.2, 20.4):                                                             # sau banh nho, nua tren khuat sau vay
        r = np.hypot(f - k, z - 4.1); w = (a > 19) & (a < 20.8); put(w & (r < 3.9), 57); put(w & (r < 3), 91); put(w & (r < 1.7), 94); put(w & (r < .8), 88)
    # than det, mui vat rat thoai
    top = I(f, [-32.6, -30, 8, 28, 33.4], [11.4, 13, 13, 8, 5.6]); low = I(f, [-32.6, -28, 25, 33.4], [5.8, 3, 3, 5]); h = (f > -32.6) & (f < 33.4) & (a < 12) & (z > low) & (z < top); rf = h & (z > top - .9); gl = rf & (f > 8)
    put(h, 92); put(h & (z < 5), 95); put(rf, 91); put(gl, 90); put(rf & (abs(f - 8) < .45), 57)
    v = gl & (abs(f - 25.6 + a * .92) < .75) & (a < 11.4); vv = (abs(f - 25.6 + a * .92) < .7) & (a < 11.4) & (z > top - .6) & (z < top + 1.8); put(v | vv, 57); put(vv & (z > top + .7), 88)                                          # tam chan nuoc chu V
    for i in range(3): q = gl & (abs(f - 18.4 + i * 2.6 + a * .92) < .4) & (a < 6 - i * 1.4); put(q, 57)
    tan(put, gl, f, a, (11, 21), (4, 10.6))
    # hang rang thep duoi mui, moc keo
    q = (f > 32) & (f < 34.4) & (a < 11.4) & (z > 4.4) & (z < 6.6); put(q, 57); put(q & (z > 5.8), 53)
    for i in range(7): c = (i - 3) * 3.5; q = (abs(y - c) < 1) & (f > 32.4) & (f < 35.4 - np.clip(4.6 - z, 0, 9) * .5) & (z > 2.2) & (z < 5.4); put(q, 58); put(q & (z > 4.4), 53)
    for s in (-1, 1): k = np.hypot(f - 29.4, y - s * 8.6); q = (k < 1.8) & (z > top - .8) & (z < top + 1.1); put(q, 57); put(q & (k < .8), 53)
    # chan bun, mui cong co soc mau phe
    zt = I(f, [-35.4, -31.6, 23.6, 30.2, 35], [10.6, 13.4, 13.4, 12, 7.4]); m = (f > -35.4) & (f < 35) & (a > 11.4) & (a < 21.4) & (z > zt - 1.7) & (z < zt); put(m, 92); put(m & (z > zt - .8), 90); put(m & (a > 20.7), 88); put(m & (f > 34), 57)
    q = m & (abs(a - 16.6) < 2.1) & (f > 23.6); put(q, 20); put(q & (f > 31), 22); put(q & (abs(abs(a - 16.6) - 1.9) < .3), 57)
    # vay suon: nam tam lon chong mep, hai hang tan, lam bun duoi
    P = (-31.4, -20, -8.6, 2.8, 14.2, 25.6); n = np.clip(np.searchsorted(P, f) - 1, 0, 4); u = (f - np.take(P, n)) / 11.4; wo = 22.6 - u * .9 - np.clip(z - 11, 0, 9) * .55; zl = 5.4 + np.where(n % 2 == 0, 0, .7)
    m = (f > P[0]) & (f < P[-1]) & (a > 20) & (a < wo) & (z > zl) & (z < 13.2); put(m, 94); put(m & (z > 11), 91); put(m & (abs(z - 11) < .4), 90); put(m & (z < zl + 1), 95)
    for k in P[1:-1]: put(m & (f <= k) & (f > k - .9), 57); put(m & (f > k) & (f < k + .8), 92)
    for k in np.add(P[:5], 5.6): tan(put, m, f, z, (k - 3.4, k + 3.4), (7.6, 12))
    q = m & (n == 3) & (u > .24) & (u < .68) & (z > zl + .6); put(q, 21); put(q & (z > 11), 19)
    # gach giap phan ung tren vai mui
    for i in range(3):
        for s in (-1, 1): q = (f > 9.4 + i * 4.4) & (f < 13.2 + i * 4.4) & (a > 12.2) & (a < 19) & (y * s > 0) & (z > 12.6) & (z < 15); put(q, 93); put(q & (z > 14.2), 89); put(q & (abs(a - 15.6) < .4), 57)
    # cua lai xe giua mui, kinh; den truoc co chup
    c = np.hypot(f - 11.6, y); q = gl & (c < 3); put(q, 57); put(q & (c < 2.4), 90); put((abs(f - 14.2) < .7) & (a < 1.8) & (z > top - .5) & (z < top + 1.2), 57); put((f > 14.4) & (f < 15.1) & (a < 1.2) & (z > top) & (z < top + .9), 196)
    for s in (-1, 1): d = np.hypot(y - s * 10.4, z - 12.2); q = (abs(f - 27) < 1.6) & (d < 1.7); put(q, 57); put(q & (f > 28) & (d < 1.1), 181); put((abs(f - 26.6) < .7) & (abs(y - s * 10.4) < .7) & (z < 12) & (z > 7.4), 57)
    # khay do dai tren chan bun, ong xa trai, xeng phai
    for x0, x1 in ((-29, -18.4), (-17.4, -6.6), (-5.6, 5.4)):
        for s in (-1, 1): q = (f > x0) & (f < x1) & (a > 12.6) & (a < 19.6) & (y * s > 0) & (z > 12.8) & (z < 16 - np.clip(a - 17.4, 0, 9) * .7); put(q, 92); put(q & (z > 15.1), 89); put(q & ((f < x0 + .5) | (f > x1 - .5)), 95); put(q & (abs(f - (x0 + x1) / 2) < .4), 57)
    q = (abs(y - 20.6) < 1.7) & (f > -29) & (f < -21) & (abs(z - 14.6) < 1.6); put(q, 55); put(q & (np.floor((f + 40) / 1.2) % 2 == 0), 60)
    q = seg(p, None, (-27, -16, 16.6), (-9, -16, 16.6), .75); put(q, 109); put(q & (f < -23), 57)
    # san may: luoi toa nhiet lon, nap giua
    q = rf & (f < -15.6) & (f > -29) & (a < 10.4); put(q, 57); put(q & (np.floor((f + 40) / 1.5) % 2 == 0), 92); put(q & (abs(a - 5.2) < .5), 90); put(rf & (abs(f + 14.8) < .4), 57)
    # hai thung dau lon sau duoi tren gia, khuc go, den hau
    for s in (-1, 1):
        d = np.hypot(f + 33.4, z - 15); q = (d < 3.9) & (y * s > 1.2) & (y * s < 12.6); put(q, 92); put(q & (z > 17), 89); put(q & (z < 12.8), 95); w = q & (abs(a - 6.9) < 1.6); put(w, 21); put(w & (z > 17), 19); put(q & ((abs(a - 3.6) < .45) | (abs(a - 10.2) < .45)), 57); put(q & ((a < 1.8) | (a > 12)) & (d < 2.6), 57)
        put((abs(a - 6.9) < 3.6) & (y * s > 0) & (abs(f + 32) < 1.4) & (z > 9.4) & (z < 11.6), 57); t = (abs(y - s * 17) < 2) & (f < -34) & (f > -36) & (abs(z - 9.8) < 1.1); put(t, 57); put(t & (f < -35.2) & (abs(y - s * 17) < 1.4) & (abs(z - 9.8) < .7), 200)
    g = np.hypot(f + 33.6, z - 8); q = (g < 1.8) & (a < 10); put(q, 109); put(q & (z > 9), 108); put(q & (abs(a - 6) < .5), 57)
    put((np.hypot(f - TF, y) < 15) & (z > 12.6) & (z < 14.4) & (a < 12), 57)
    return olive(C), (f, y), 0.

def turret():
    f, y, z = grid(26, 54, 21, ZT - 1, 42); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); g = f - TF; k = z - ZT
    # thap duc tron det, be ngang hon dai; hai ma truoc no giap nem
    q0 = (np.abs(g / np.where(g > 0, 16.4, 15.4))**2.3 + np.abs(y / 17)**2.3)**(1 / 2.3); vom = lambda t: (q0**2.4 + np.clip((k - 1) / 8.6, 0, 2)**2.7 + np.clip(1.6 - k, 0, 2) * .05) < t
    m = vom(1) & (k > 0); o = m & ~vom(.82); put(m, 92); put(o, 91); put(o & (k > 5.8), 90); put(o & (k < 1.5), 95); put(o & (abs(k - 5.6) < .3), 88)
    th = np.degrees(np.arctan2(a, g)); b = vom(1.2) & ~vom(.9) & (k > 1) & (k < 6.6) & (th > 24) & (th < 62); put(b, 92); put(b & (k > 5.7), 88); put(b & (k < 2), 95); put(b & ((abs(th - 24.8) < .9) | (abs(th - 43) < .9) | (abs(th - 61.2) < .9)), 57); tan(put, b, th, k, (29, 38, 48, 57), (3.6,), .9)
    # soc mau phe rong vat ngang ma thap
    b = vom(1.06) & ~vom(.86) & (k > .8) & (th > 82) & (th < 104); put(b, 20); put(b & (k > 6), 18); put(b & (k < 2), 23)
    # hai cum ong khoi chech ra truoc
    for s in (-1, 1):
        for i in range(4):
            t = np.radians(66 + i * 8 + (22 if i > 1 else 0)); u, v = TF + np.cos(t) * 17, s * np.sin(t) * 17.4; q = seg(p, None, (u - .6, v - s * .6, ZT + 3.8), (u + 2, v + s * 1.8, ZT + 6.6), 1.05); put(q, 57); put(q & (z > ZT + 6.2), 62)
    # bat che nong, nong chinh co ao nhiet va bau hut khoi, nong phu ben phai
    w = z - GZ; c = np.hypot(y, w); rm = I(f, [13, 17, 21, 23.6], [5, 4.6, 3.6, 2.7]); q = (f > 13) & (f < 23.6) & (np.hypot(y * .8, w) < rm); put(q, 107); put(q & (w > rm * .35), 106); put(q & (w < -rm * .4), 109); put(q & (np.sin(f * 2.1 + a * .8) > .72), 109); put((f > 13.4) & (f < 14.8) & (np.hypot(y * .8, w) < 5.3), 57)
    def ong(f0, f1, r, mau): q = (f > f0) & (f < f1) & (c < r); put(q, mau[1]); put(q & (w > r * .4), mau[0]); put(q & (w < -r * .4), mau[2]); return q
    ong(22, GF, 1.95, (89, 92, 95)); ong(35, 40.6, 2.65, (88, 91, 94)); ong(GF - 2.6, GF, 2.4, (50, 55, 60)); put((f > GF - 1.4) & (f < GF) & (c < 1.4), 62)
    for x in (28, 33.4, 42.4, 46.4): put((abs(f - x) < .5) & (c < 2.3), 57)
    d = np.hypot(y - PY, z - PZ); q = (f > 12.6) & (f < 18) & (d < 2.1); put(q, 92); put(q & (z > PZ + 1), 88); q = (f > 17) & (f < PF) & (d < 1.05); put(q, 55); put(q & (z > PZ + .3), 51); q = (f > PF - 2.4) & (f < PF) & (d < 1.45); put(q, 57); put(q & (f > PF - 1) & (d < .7), 62)
    # kinh ngam ben trai
    q = (abs(g - 8) < 1.9) & (abs(y - 6) < 1.9) & (k > 5) & (k < 10.2 - np.clip(6.6 - g, 0, 9) * .6); put(q, 92); put(q & (k > 9.2), 88); put(q & (g > 9.4) & (abs(y - 6) < 1.2) & (k > 7.2) & (k < 9.4), 196)
    # cua truong xe ben phai voi den soi lon; cua phao thu ben trai
    t = np.hypot(g + 2.4, y + 5.8); q = (t < 4.7) & (k > 5) & (k < 10.8); put(q, 92); put(q & (t > 3.8) & (k > 8.4) & (k < 10) & (np.cos(np.arctan2(y + 5.8, g + 2.4) * 7) > 0), 57); put(q & (k > 10), 88); put((t < 3.2) & (k > 10.6) & (k < 11.8), 90); put((t < 3.2) & (abs(g + 2.4) < .4) & (k > 11) & (k < 12), 57)
    hz = ZT + 13.2; d = np.hypot(y + 5.8, z - hz); q = (f > TF - .4) & (f < TF + 3) & (d < 2.7); put(q, 57); put(q & (z > hz + 1.4), 53); put(q & (f > TF + 2.1) & (d < 2), 194); put(q & (f > TF + 2.1) & (d < 1), 192); put((abs(g - .6) < .8) & (abs(y + 5.8) < .8) & (z > ZT + 10) & (z < hz), 57)
    t = np.hypot(g + 3, y - 6); q = (t < 3.9) & (k > 5) & (k < 9.8); put(q, 91); put(q & (abs(t - 3.2) < .45), 57); put(q & (t < 2.6) & (abs(y - 6) < .4), 57)
    # sau thap: khung dung dan loi uran (ba vien xanh mo), thung do hai ben, hai ang-ten
    q = (g < -12) & (g > -20) & (a < 12.6 - np.clip(-17 - g, 0, 9) * .6) & (k > 1.4) & (k < 7.4); put(q, 93); put(q & (k > 6.5), 89); put(q & (abs(a - 5.2) < .45), 57); put(q & (abs(k - 4.4) < .35) & (a > 5.2), 57)
    for i in (-3, 0, 3): d = np.hypot(g + 16, y - i); q = (d < 1.25) & (k > 6) & (k < 8.4); put((d < 1.6) & (k > 6) & (k < 7.4), 57); put(q, URAN[1]); put(q & (k > 7.7), URAN[0])
    q = (g < -19) & (g > -20.2) & (a < 4.6) & (k > 2.2) & (k < 6); put(q, 57); put(q & (np.floor((y + 30) / 1.5) % 2 == 0), URAN[2])
    for x, yy, h in ((-10.6, 9.4, 40), (-11.6, -9.6, 36)): r = np.hypot(g - x, y - yy); put((r < 1.3) & (k > 4) & (k < 9.4), 60); put((r < .6) & (k > 8) & (z < h), 57)
    return olive(C), (f, y), ZT - 1

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('ebbgt', hull()), ('ebbgttur', turret())): emit(out, nn, n, C, fy, z0)
    print('FLH', *(round(6.034 * v) for v in (GF, 0, GZ)), sep=','); print('FLH phu', *(round(6.034 * v) for v in (PF, PY, PZ)), sep=',')
