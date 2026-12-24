"""Mizuchi Tank cua Pacific Coalition (ID PAMIZ), xe tang chu luc loi nuoc, dung lai tu dau theo tranh cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: hai phao truoc mui vat tach roi nhau nhu thuyen hai than, hai khoang xich sau tron vai, san giua thap co buong lai ho va hai khe sang, gach giap mau phe tren phao, vien vang mong,
thap bau dep co tam mau phe om suon, vong sang o goc nong, nong tron den co khe sang va loa xe mieng. Nong thu ve dung ti le trong game (docs/WORKFLOW.md).
Don vi do la don vi game, f huong ra truoc, y duong la ben trai xe. In ra diem ban (FLH). Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_mizuchi.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_apocalypse import tan
from make_lancer import SANG, hop

ZT, GZ, GF, TF = 14.6, 20.4, 48.0, -5.0                                 # san thap, truc nong, dau nong, tam thap
VANG = (146, 148, 150)                                                  # vien vang

def cum(put, f, z, a, f0, f1, a0, a1, H, ks):
    """cum xich rieng, hai dau vat"""
    c, L = (f0 + f1) / 2, (f1 - f0) / 2; u = f - c; e = np.clip(abs(u) - (L - 6.5), 0, 9); lo = e * .85; m = (abs(u) < L) & (a > a0) & (a < a1) & (z >= lo) & (z < H); ed = m & ((z < lo + 1.5) | (abs(u) > L - 1.2))
    put(m, 60); put(ed, 57); put(ed & (np.floor((u + z * .6) / 1.5) % 2 == 0), 54)
    for k in ks: r = np.hypot(f - k, z - 4.2); w = (a > a1 - 1) & (a < a1 + .5); put(w & (r < 3.7), 57); put(w & (r < 2.8), 92); put(w & (r < 1.6), 57); put(w & (r < .8), 89)

def hull():
    f, y, z = p = grid(33, 35, 22, 0, 23); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    cum(put, f, z, a, 4.6, 31, 12, 19.4, 9, (11.4, 18.6, 25)); cum(put, f, z, a, -31, -.6, 12.4, 20.4, 9, (-24.6, -17.8, -11, -5.6))
    # than giua: day thap, san nghieng, ho truoc giua hai phao
    top = I(f, [-30, -28, 0, 6, 22, 25.4], [12, 14.8, 14.8, 13.6, 9.4, 7.4]); low = I(f, [-30, -26, 20, 25.4], [6.4, 4, 4, 5.8]); h = (f > -30) & (f < 25.4 - np.clip(a - 7, 0, 9) * .5) & (a < 12.6) & (z > low) & (z < top); rf = h & (z > top - .9); gl = rf & (f > 6)
    put(h, 92); put(h & (z < 6), 95); put(rf, 91); put(gl, 90); q = gl & (f > 21.4 - a * .12) & (f < 23 - a * .12); put(q, VANG[1]); put(h & (f > 24.6), 93)
    # buong lai chim: nen toi, luoi giua, hai khe sang, hai gach mau phe
    q = gl & (a < 7.2) & (f < 20.6 - np.clip(a - 4.4, 0, 9)) & (f > 7.4); put(q, 57); put(q & (a < 6.4) & (f < 19.4) & (f > 8), 95); s = (f > 9.4) & (f < 13.6) & (a < 1.9) & (z > top - .4) & (z < top + 1.3); put(s, 57); put(s & (np.floor(f * 1.3) % 2 == 0), 92)
    for t in (-1, 1):
        q = (abs(y - t * 4.4) < 1.9) & (f > 9) & (f < 13) & (z > top - .4) & (z < top + 1.6); put(q, 93); put(q & (f > 11.6) & (abs(y - t * 4.4) < 1.3), SANG); q = (abs(y - t * 4.9) < 2.7) & (f > 4.6) & (f < 8.6) & (z > top - .5) & (z < top + 1.3); put(q, 20); put(q & (abs(f - 6.6) < .3), 57)
    # phao truoc: mui vat nhon, hong hai mat, noc nghieng
    zt = I(f, [3.4, 6, 14, 22, 34.4], [14.4, 16, 15.6, 13.4, 5.6]); lo = I(f, [3.4, 8, 24, 34.4], [6.4, 5.6, 5.8, 4.6]); wo = 21.4 - np.clip(z - 10.6, 0, 9) * .62 - np.clip(8 - z, 0, 9) * .4 - np.clip(f - 25, 0, 12) * .34; wi = 10.6 + np.clip(z - 11, 0, 9) * .3 + np.clip(f - 27, 0, 9) * .24
    m = (f > 3.4) & (f < 34.4) & (a > wi) & (a < wo) & (z > lo) & (z < zt); r = m & (z > zt - .95); o = m & (a > wo - 1) & ~r; put(m, 92); put(o, 91); put(o & (z < 8.4), 94); put(r, 89); put(r & (f > 22.4), 91); put(m & (f > 33.2), 57)
    q = m & (abs(f - 22.4) < .5); put(q, 57); q = r & (f > 20.6) & (f < 21.9); put(q, VANG[1]); q = o & (f > 20.8) & (f < 21.7) & (z > 10); put(q, VANG[1]); put(o & (abs(f - 12) < .35), 57); put(o & (abs(z - 8.4) < .35), 57)
    for i in range(4): q = (f > 8.4 + i * 2.7) & (f < 10.7 + i * 2.7) & (a > 12.6) & (a < 18.2) & (z > zt - 1) & (z < zt + 1.1); put(q, 19); put(q & (a > 17.7), 23)          # gach giap mau phe
    q = o & (f > 14) & (f < 20.4) & (abs(z - 11.4) < 2.6); u = abs(f - 17.2); put(q & (abs(u - (13.4 - z) * .62) < .62) & (z > 9.4), 34)                                   # chu V nguoc trang tren hong
    b = (f > 5) & (f < 10) & (a > 19) & (a < 21.8) & (z > 9.4) & (z < 13.6); put(b, 91); put(b & (z > 12.8), 88); put(b & (a > 21.2) & (abs(f - 7.5) < 1.6) & (abs(z - 11.4) < 1.2), 93)
    for t in (-1, 1): q = hop(put, p, 21, 27.4, *sorted((t * 13.4, t * 18)), 9, 14.4 - 0); k = q & (z > I(f, [21, 27.4], [14.6, 13])); put(k, 0); put(q & (f > 26.6) & (abs(abs(y - t * 15.7) - 1.05) < .75) & (abs(z - 11.9) < .9), 33); put(q & (f > 26.6) & (abs(y - t * 15.7) < .3), 57)
    # khoang xich sau: vai tron, hai soc mau phe, nap hong, mui ten vang
    zc = 15.4 - np.clip(-27 - f, 0, 9) * .5; wr = np.where(z > 9.6, np.sqrt(np.clip(1 - ((z - 9.6) / (zc - 9.6 + .01))**2, 0, 1)) * 5.4 + 16.4, 21.8 - np.clip(9.6 - z, 0, 9) * .5)
    m = (f > -33) & (f < 2.2 - np.clip(z - 11, 0, 9) * .3) & (a > 11.4) & (a < wr) & (z > 5.6 + np.clip(-27 - f, 0, 9) * .6) & (z < zc); o = m & (z < 12.6) & (a > wr - 1.1); put(m, 90); put(o, 91); put(o & (z < 8), 94); put(m & (f > 1), 93); put(m & (z > zc - .9), 89)
    for k in (-1.8, -6.4): q = m & (abs(f - k) < 1.5) & (z > 10.6); put(q, 19); put(m & (abs(abs(f - k) - 1.7) < .25) & (z > 10.6), 57)
    for k in (-12.4, -22): put(m & (abs(f - k) < .35), 57)
    q = m & (f < -30.2); put(q, 20); put(q & (z < 8), 23)
    b = (f > -8.8) & (f < -2.4) & (a > 21) & (a < 23.4) & (z > 6.6) & (z < 11.6); b = b & (a < 22.4 + .8 * (abs(f + 5.6) < 2.4)); put(b, 91); put(b & (z > 10.8), 88); put(b & (a > 21.8) & (f < -5.4) & (f > -8) & (np.floor(z * 1.2) % 2 == 0), 57)
    q = o & (abs(abs(f + 17) - (z - 6.6) * .7) < .7) & (z > 6.6) & (z < 10.4); put(q, VANG[0]); b = (f > -30) & (f < -23.4) & (a > 21) & (a < 22.8) & (z > 8.4) & (z < 11.6); put(b, 91); put(b & (z > 10.8), 88)
    for t in (-1, 1): q = m & (z > zc - .9) & (f < -20) & (f > -28) & (abs(y - t * 15) < 2.4); put(q, 57); put(q & (np.floor((f + 40) / 1.3) % 2 == 0), 92)
    # san sau, duoi: cua xa nuoc doi
    put(rf & (f < -19) & (abs(f + 23.6) < 3.4) & (a < 7.4), 57); put(rf & (abs(f + 23.6) < 3.4) & (a < 7) & (np.floor((y + 40) / 1.5) % 2 == 0), 92); q = h & (f < -28.8); put(q, 54)
    for t in (-1, 1): r2 = np.hypot(y - t * 5.6, z - 8.6); q = (f < -28.6) & (f > -32) & (r2 < 3.3); put(q, 57); put(q & (f < -31) & (r2 < 2.3), 62); t2 = (f < -32.4) & (f > -34) & (abs(y - t * 16.6) < 1.8) & (abs(z - 10.4) < .9); put(t2, 200)
    put((np.hypot(f - TF, y) < 12) & (z > 14) & (z < 15.4), 57)
    return C, (f, y), 0.

def turret():
    f, y, z = p = grid(25, 50, 18.6, ZT - 1, 40); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); g = f - TF; k = z - ZT
    # bau dep: hong phinh o giua, noc phang vat, duoi nhon
    def bau(d): L = np.where(g > 0, 16.4, 18.4) - d; W = 14.6 - d; q = (abs(g / L)**2.5 + abs(y / W)**2.3); e = 1 - np.clip(abs(k - 4.8) / (np.where(k > 4.8, 6.6, 5.4) - d * .8), 0, 1)**2.1; return (q < e) & (k > .2)
    m = bau(0); o = m & ~bau(1.1); put(m, 92); put(o, 90); put(o & (k < 4), 93); put(o & (k < 1.8), 95); put(o & (abs(k - 4.4) < .4), 57)
    r = o & (k > 9)
    for t in (-1, 1): put(o & (abs(g * .9 - y * t * .5 + 1.5) < .4) & (y * t > 3) & (k > 4.4) & (g > -2), 57)
    pn = o & (k > 5) & (k < 9.4) & (g > -4.6) & (g < 9) & (a > 5); put(pn, 88); put(pn & (k > 8.4), VANG[1])                                  # tam suon vien vang
    q = o & (g < -5.4) & (g > -11) & (a > 5.6) & (k > 2); put(q, 19); put(o & ((abs(g + 5.2) < .35) | (abs(g + 11.2) < .35)) & (a > 5) & (k > 2), 57)          # tam mau phe om suon
    q = o & (g < -12) & (k > 5) & (k < 8.4) & (a > 3); put(q, 57); put(q & (np.floor((g + 40) / 1.1) % 2 == 0), SANG)
    put(r & (a < .4), 57); put(r & (abs(g + 8) < .35), 57)
    # cua truong xe tron ben phai co kinh sang, kinh ngam giua, sung may nghieng phia sau
    c = np.hypot(g + 2, y - 5.4); q = (c < 3.8) & (k > 8) & (k < 12.2); put(q, 92); put(q & (k > 11.4), 89); put(q & (c > 3.1) & (abs(k - 10.4) < .6) & (np.cos(np.arctan2(y - 5.4, g + 2) * 7) > 0), 57); put((c < 2.2) & (k > 12) & (k < 13), 57)
    q = hop(put, p, TF + 1, TF + 5.6, -6.6, -2.4, ZT + 9, ZT + 13.4); put(q & (g > 4.8) & (np.hypot(y + 4.5, k - 11.4) < 1.6), 57); put(q & (g > 4.8) & (np.hypot(y + 4.5, k - 11.4) < 1.1), SANG)
    q = hop(put, p, TF + 1.4, TF + 4.4, 7.8, 10.4, ZT + 8.4, ZT + 11.8); put(q & (g > 3.6) & (abs(y - 9.1) < .9) & (abs(k - 10.4) < .8), SANG)
    put(seg(p, None, (TF - 6, -5, ZT + 9), (TF - 6, -5, ZT + 11.6), 1), 57); q = seg(p, None, (TF - 9, -5, ZT + 11), (TF + 3.4, -8.6, ZT + 15.4), .85); put(q, 57); put(q & (g > 2), 60); put(seg(p, None, (TF - 9.6, -5, ZT + 11.4), (TF - 6, -5.6, ZT + 12.4), 1.5), 54)
    put(seg(p, None, (TF - 12, 6, ZT + 8), (TF - 15, 6.4, ZT + 21), .42), 57)
    # goc nong tron, vong sang, nong den, khe sang, loa thep mieng xe
    w = z - GZ; c = np.hypot(y, w)
    def ong(f0, f1, r, mau, r1=None): R = r if r1 is None else r + (r1 - r) * np.clip((f - f0) / (f1 - f0), 0, 1); q = (f > f0) & (f < f1) & (c < R); put(q, mau[1]); put(q & (w > R * .4), mau[0]); put(q & (w < -R * .4), mau[2]); return q
    ong(8, 16.4, 5, (88, 91, 94), 4); ong(16.4, 17.8, 3.8, (SANG,) * 3); ong(17.8, 21, 3.4, (52, 55, 59), 2.4); ong(21, GF - 6, 1.85, (53, 56, 60))
    for x in range(5): put((abs(f - 24 - x * 2.8) < .95) & (c < 2) & (abs(w) < .6), SANG)
    ong(GF - 7, GF - 5.4, 2.3, (88, 91, 94)); q = ong(GF - 5.4, GF, 2.7, (88, 91, 95)); put(q & (f > GF - (w + 2.7) * .55), 0); put(q & (abs(w) < 1.3) & ((abs(f - GF + 4.4) < .35) | (abs(f - GF + 3.4) < .35)), 57); put((f > GF - 3.4) & (c < 1.7) & (C > 0), 62)
    return C, (f, y), ZT - 1

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('pamiz', hull()), ('pamiztur', turret())): emit(out, nn, n, C, fy, z0)
    print('FLH', *(round(6.034 * v) for v in (GF, 0, GZ)), sep=',')
