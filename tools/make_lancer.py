"""Lancer cua European Coalition (ID EULNC), xe tang chu luc, dung lai tu dau theo tranh cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: than thap mui vat rat thoai, vay suon nam tam lon hai mau (xam nhat, xanh thep), khe sang duoi vay, thap neng hinh thoi giap vat, tam giap ma thap sang vien mau phe, nong vuong canh co khe tu sang,
hai kinh ngam (hop truoc, tru sau), cua truong xe tam canh, cum ong khoi, hai ang-ten. Nong thu ve dung ti le trong game (docs/WORKFLOW.md).
Don vi do la don vi game, f huong ra truoc, y duong la ben trai xe. In ra diem ban (FLH). Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_lancer.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_apocalypse import tan

ZT, GZ, GF, TF = 14.0, 19.2, 51.0, -1.5                                 # san thap, truc nong, dau nong, tam thap
SANG = 2                                                                # khe tu sang

def rangri(C, u, v, bien, lo=88, hi=92):
    """hai mang son lon canh thang nhu tranh: mang nhat va mang thep; chi doi mau giap"""
    m = (C >= lo) & (C <= hi) & bien; C[m] -= 3; return C

def hop(put, p, f0, f1, y0, y1, z0, z1, mau=(88, 91, 94)):
    f, y, z = p; q = (f > f0) & (f < f1) & (y > y0) & (y < y1) & (z > z0) & (z < z1); put(q, mau[1]); r = q & (z > z1 - .9); put(r, mau[0]); put(q & ((f < f0 + .5) | (f > f1 - .5)) & ~r, mau[2]); return q

def hull():
    f, y, z = grid(35, 35, 21.5, 0, 21); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    tracks(put, f, a, z, 30.6, (), 10.8, 19.2)
    for k in (-25.6, 26.4): r = np.hypot(f - k, z - 6); w = (a > 18.2) & (a < 19.8); put(w & (r < 3.3), 57); put(w & (r < 2.5) & (np.cos(np.arctan2(z - 6, f - k) * 6) > -.2), 91); put(w & (r < 1), 88)
    for k in (-18.4, -9.8, -1.2, 7.4, 16.6): r = np.hypot(f - k, z - 4.3); w = (a > 18.2) & (a < 19.8); put(w & (r < 4.2), 57); put(w & (r < 3.2), 91); put(w & (r < 1.9), 94); put(w & (r < .9), 88)
    # than: mui vat dai, san may hoi cao
    top = I(f, [-31.4, -29.4, -12, 7, 26, 31.6], [11.6, 14.2, 14, 13, 8.6, 6]); low = I(f, [-31.4, -27, 24, 31.6], [6, 3.2, 3.2, 5.4]); h = (f > -31.4) & (f < 31.6) & (a < 11.6) & (z > low) & (z < top); rf = h & (z > top - .9); gl = rf & (f > 7)
    put(h, 92); put(h & (z < 5.2), 95); put(rf, 91); put(gl, 90); put(h & (f > 30.6), 93); put(rf & (abs(f - 7) < .45), 57)
    put(gl & (abs(a - 1.4 - (f - 9) * .3) < 1.5) & (f > 10), 18)                                              # hai soc mau phe cheo tren mui
    c = np.hypot(f - 11.6, y); q = gl & (c < 3.7); put(q, 57); put(q & (c < 3), 90); q = (abs(f - 13.8) < 1) & (a < 2.4) & (z > top - .6) & (z < top + 1.5); put(q, 92); put(q & (f > 14.1) & (z > top) & (a < 1.9), 196); put(q & (z > top + .9), 89)
    tan(put, gl, f, a, (15.6, 24.6), (4.6, 9.8))
    # chan bun, mang tren vay
    zt = I(f, [-33.6, -30.6, 20, 27, 33.4], [11, 14.2, 14.2, 11.6, 7]); m = (f > -33.6) & (f < 33.4) & (a > 11) & (a < 20.6 - np.clip(z - zt + 2.4, 0, 9) * .6) & (z > zt - 2.4) & (z < zt); put(m, 92); put(m & (z > zt - .8), 90); put(m & (f > 32.6), 57)
    for k in (-20, -8.4, 3.4, 15, 25.6): put(m & (abs(f - k) < .4), 57)
    for x0, x1 in ((-18.4, -10), (-7, 2), (5, 13.6)): q = m & (z > zt - .8) & (f > x0) & (f < x1) & (abs(a - 15.4) < 2.6); put(q, 89); put(q & ((f < x0 + .5) | (f > x1 - .5) | (abs(abs(a - 15.4) - 2.3) < .3)), 94)
    # vay suon: nam tam phang, vat dau, le noi, khe sang duoi
    P = (-29.6, -18.6, -7.4, 3.8, 15, 28.4); n = np.clip(np.searchsorted(P, f) - 1, 0, 4); zl = 5.6 + np.clip(f - 20.4, 0, 9) * .42 + np.clip(-24 - f, 0, 9) * .5; wo = 21.6 - np.clip(z - 11.4, 0, 9) * .8 - np.clip(8 - z, 0, 9) * .18
    m = (f > P[0]) & (f < P[-1]) & (a > 18.8) & (a < wo) & (z > zl) & (z < 13.4); put(m, 92); put(m & (z > 11.2), 90); put(m & (z < zl + 1.2), 95)
    for k in P[1:-1]: put(m & (abs(f - k) < .55), 57); q = (abs(f - k) < 1.6) & (a > 18.6) & (a < 22) & (abs(z - 12.2) < .8); put(q, 93); put(q & (z > 12.2), 89)
    for k in np.add(P[:5], 5.6): tan(put, m, f, z, (k - 4, k + 4), (8, 10.6))
    q = m & (n == 0) & (z > zl + 1.4) & (abs(f + 24.4) < 3.4); put(q, 20); put(q & (z > 11.2), 18)
    for k in (-13, -1.8, 9.4): put(m & (abs(f - k) < 2.4) & (abs(z - zl - 1.5) < .5), SANG)
    for k in (-1.8,): put(m & (abs(f - k) < 2.4) & (abs(z - 11.6) < .5), SANG)
    # den hop, moc keo
    for s in (-1, 1):
        q = (abs(y - s * 8.6) < 1.7) & (f > 24.4) & (f < 28.4) & (z > 7) & (z < 11.4); put(q, 92); put(q & (z > 10.5), 88); put(q & (f > 27.4) & (abs(y - s * 8.6) < 1.1) & (z > 8.6) & (z < 10.4), 181)
        put((np.hypot(f - 32, z - 5.4) < 1.5) & (abs(y - s * 7) < .6), 57)
    # san may: hai luoi toa nhiet, khe giua, duoi xe
    for s in (-1, 1): q = rf & (f < -17) & (f > -27.6) & (abs(y - s * 5.4) < 3.6); put(q, 57); put(q & (np.floor((f + 40) / 1.4) % 2 == 0), 92)
    put(rf & (abs(f + 15.6) < .4), 57); q = h & (f < -30.4); put(q, 54); put(q & (z > top - 1.6), 92); put(q & ((abs(a - 5) < .4) | (abs(z - 9) < .35)), 57)
    for s in (-1, 1):
        t = (abs(y - s * 15.2) < 1.9) & (f < -32.6) & (f > -34.4) & (abs(z - 10.6) < 1.1); put(t, 57); put(t & (f < -33.6) & (abs(y - s * 15.2) < 1.4) & (abs(z - 10.6) < .7), 200)
        q = (f < -31.8) & (f > -33) & (abs(y - s * 15) < 4) & (z > 5.2) & (z < 9.4); put(q, 57)
    put((np.hypot(f - TF, y) < 13) & (z > 13) & (z < 14.6) & (a < 11.6), 57)
    s = np.sin(f * .115 + 1.1 + np.sign(y) * .9 + z * .09); return rangri(C, f, z, (s > .1) & (z > 5) & (a > 11.6) | (s > .55) & (z > 8) & (a > 4) & (a <= 11.6)), (f, y), 0.

def turret():
    f, y, z = grid(26, 53, 19, ZT - 1, 40); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); g = f - TF; k = z - ZT
    # vo thap: ma vat nhon ra truoc, suon nghieng, duoi hop
    def vo(d):
        hw = I(g, [-18, -14, -6, 6, 15.4, 19.6], [10.6, 12.6, 14.6, 14.6, 8.4, 4.6]) - d - np.clip(k - 3.4, 0, 9) * .95 - np.clip(3.4 - k, 0, 9) * .9; top = I(g, [-18, -10, 4, 12, 19.6], [7.8, 8.8, 8.8, 7.6, 5.4]) - d; bot = I(g, [-18, -8, 12, 19.6], [2.6, .4, .4, 2]) + d
        return (g > -18 + d) & (g < 19.6 - d) & (a < hw) & (k > bot) & (k < top), top, hw
    m, top, hw = vo(0); put(m, 92); r = m & (k > top - .9); put(r, 90); put(m & (k < 2.4), 95); o = m & (a > hw - .9) & ~r; put(o, 91); put(o & (k < 3.2), 94)
    # tam giap ma: mang sang vien mau phe
    ma = o & (g > 5.4) & (g < 17.4) & (k > 1.8) & (k < 8.2); u = (g - 5.4) / 12; put(ma, 87); put(ma & ((u < .17) | (k < 3.7)), 19); put(ma & (abs(u - .22) < .04), 57); tan(put, ma, u, k, (.3, .8), (4, 6.6), .5)
    sn = o & (g > -5.6) & (g < 3.6) & (k > 2.4) & (k < 8); put(sn, 88); put(sn & ((abs(g + 5.2) < .5) | (abs(g - 3.2) < .5) | (abs(k - 2.8) < .45)), 57); tan(put, sn, g, k, (-3.6, 1.6), (4.2, 6.4), .5)
    put(o & (abs(g + 9) < 2.6) & (abs(k - 4.6) < 1.8), 89); put(o & (abs(g + 9) < 2.6) & (abs(abs(g + 9) - abs(k - 4.6) * 1.4) < .45), 94)
    # noc: ranh giua, hai tam lon, soc
    put(r & (abs(a - 3.4) < .35) & (g > 2), 57); q = r & (a < 3) & (g > 3.4) & (g < 13); put(q, 87); put(q & (abs(g - 8.4) < .35), 57); q = r & (g > -16.6) & (g < -11) & (abs(y - 5.6) < 2.8); put(q, 87); put(q & (abs(abs(y - 5.6) - 2.6) < .35), 57); put(r & (abs(g + 10.4) < .35), 57); q = r & (a > 7.4) & (g > -9.6) & (g < 5.6); put(q & (abs(g - .6) < 2.4), 19); put(q & (abs(abs(g - .6) - 2.6) < .3), 57)
    # cua truong xe (phai) tam canh co kinh; cua phao thu (trai) tron
    c = np.maximum(np.maximum(abs(g + 4.6), abs(y + 6)), (abs(g + 4.6) + abs(y + 6)) * .72); q = (c < 4.2) & (k > 7) & (k < 11); put(q, 92); put(q & (c > 3.4) & (k > 8.8) & (k < 10.2) & (np.cos(np.arctan2(y + 6, g + 4.6) * 8) > -.2), 197); put(q & (k > 10.2), 89); put((c < 2.8) & (k > 10.6) & (k < 11.8), 91); put((c < 2.8) & (abs(y + 6) < .35) & (k > 11.2) & (k < 11.9), 57)
    c = np.hypot(g + 3, y - 5.6); q = (c < 3.7) & (k > 7) & (k < 9.8); put(q, 89); put(q & (abs(c - 3) < .4), 57); put((abs(g + 3) < 1.6) & (abs(y - 5.6) < .5) & (k < 10.6) & (k > 9), 57)
    # kinh ngam phao thu truoc (hop) va kinh toan canh tren tru
    q = hop(put, p, TF + 4.6, TF + 9.4, -8.6, -4.6, ZT + 6, ZT + 11.4); put(q & (g > 8.6) & (abs(y + 6.6) < 1.4) & (abs(k - 9) < 1.3), 198); put(q & (g > 8.6) & (abs(y + 6.6) < 1.4) & (k > 9.2) & (k < 10), 196)
    q = seg(p, None, (TF + 4.4, 5, ZT + 8), (TF + 4.4, 5, ZT + 9.4), 1.9); put(q, 57); q = hop(put, p, TF + 2.8, TF + 6, 3.4, 6.6, ZT + 9.6, ZT + 13); put(q & (g > 5.2) & (abs(y - 5) < 1) & (abs(k - 11.4) < 1), SANG)
    c = np.hypot(g + 11, y + 1); put((c < 2.7) & (k > 7.6) & (k < 10.4), 57); put((c < 2.2) & (k > 9.4) & (k < 11.4), 91); q = hop(put, p, TF - 13.2, TF - 8.8, -3.4, 1.4, ZT + 11.4, ZT + 16.6); put(q & (g > -9.8) & (np.hypot(y + 1, k - 14.2) < 1.5), 57); put(q & (g > -9.8) & (np.hypot(y + 1, k - 14.2) < .9), SANG)
    # nong: hop giap goc, than nong vuong canh, khe tu sang, loa co vach
    w = z - GZ; o8 = lambda s=1.: np.maximum(np.maximum(abs(y), abs(w)), (abs(y) + abs(w)) * .72)
    def ong(f0, f1, r, mau): q = (f > f0) & (f < f1) & (o8() < r); put(q, mau[1]); put(q & (w > r * .45), mau[0]); put(q & (w < -r * .45), mau[2]); return q
    ong(16, 21.4, 4.1, (88, 91, 94)); put((abs(f - 21) < .5) & (o8() < 4.2), 57); ong(21.4, 29.6, 2.9, (88, 91, 94)); put((abs(f - 29.4) < .45) & (o8() < 3), 57); ong(29.6, GF - 4.4, 2.05, (89, 92, 95))
    for x in (32.4, 36.4, 40.4): put((abs(f - x) < 1.3) & (o8() < 2.15) & (abs(w) < .6), SANG)
    q = ong(GF - 4.8, GF, 2.55, (52, 56, 60)); put(q & ((abs(f - GF + 3.4) < .4) | (abs(f - GF + 2.2) < .4)) & (abs(w) < 1.6), 62); put((f > GF - 1.2) & (f < GF) & (o8() < 1.4), 62)
    # sung may tren cua truong xe, cum ong khoi hai ben, gio sau, ang-ten
    q = seg(p, None, (TF - 2.4, -9.4, ZT + 11.6), (TF + 7, -9.4, ZT + 12), .7); put(q, 57); hop(put, p, TF - 5, TF - .6, -10.6, -8.4, ZT + 10.2, ZT + 12.6, (53, 56, 60))
    for s in (-1, 1):
        for i in range(3): q = seg(p, None, (TF - 1.4 - i * .2, s * (13.2 - i * .3), ZT + 4 + i * 1.7), (TF + 2.4 - i * .2, s * (14.6 - i * .5), ZT + 5 + i * 1.7), .85); put(q, 57); put(q & (f > TF + 1.6), 62)
        put(seg(p, None, (TF - 14.6, s * 8.4, ZT + 7), (TF - 14.6, s * 8.4, ZT + 9.6), 1), 57); put(seg(p, None, (TF - 14.6, s * 8.4, ZT + 9), (TF - 17, s * 8.6, ZT + (24 if s > 0 else 20)), .42), 57)
    q = (g < -18) & (g > -21) & (a < 9.6) & (k > 3.2) & (k < 7.4); put(q, 57); put(q & (np.floor((y + 40) / 1.6) % 2 == 0) & (k > 4), 93); put(q & (k > 6.6), 91)
    s = np.sin(g * .17 + y * .1 + .4); return rangri(C, f, z, (s < -.25) & (g < 4) & (k > 2)), (f, y), ZT - 1

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('eulnc', hull()), ('eulnctur', turret())): emit(out, nn, n, C, fy, z0)
    print('FLH', *(round(6.034 * v) for v in (GF, 0, GZ)), sep=',')
