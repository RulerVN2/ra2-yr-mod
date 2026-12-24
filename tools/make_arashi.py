"""Arashi SPG cua Pacific Coalition (ID PAZEP), phao tu hanh tam xa bon cum xich, dung lai tu dau theo tranh cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: bon cum xich roi co mui phao mau phe, soc mau phe gap khuc quanh mui xe, hai kinh lai phat sang, gia phao ho co hai canh cung mau phe tan dinh, hai xy lanh nang xanh, hai ong giam giat tren va duoi,
nong lon chech len co loa ba khoang, kinh ngam tren tru, thung go dan, binh lam mat, hai chan chong sau. Nong chech san 30 do nen nam trong thap, khong tach file barl.
Nong thu ve dung ti le trong game (docs/WORKFLOW.md). Don vi do la don vi game, f huong ra truoc, y duong la ben trai xe. In ra diem ban (FLH). Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_arashi.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_apocalypse import tan
from make_lancer import SANG, hop
from make_mizuchi import cum

ZT, OFF, TH = 16.4, -1.0, np.radians(30)                                # san thap, truc thap so voi giua xe, goc nang nong
PF, PZ, LN = -5.0, 13.0, 50.0                                           # tam truc nong trong thap (doc, cao tren san), chieu dai nong tu truc
GO = (107, 108, 109)

def hull():
    f, y, z = p = grid(41, 38, 24, 0, 26); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    cum(put, f, z, a, 5, 34.4, 12.4, 21.6, 10, (11.8, 19.6, 27)); cum(put, f, z, a, -34.4, -4.4, 12.4, 21.6, 10, (-27.4, -19.6, -11.6))
    # than: mui vat, bung hep, san giua, khoi may sau cao hon
    top = I(f, [-34, -32, -14, -12, 6, 12, 31, 35], [15.4, 19.6, 19.6, 16.4, 16.4, 15.4, 9.6, 7]); low = I(f, [-34, -30, 29, 35], [7, 4.4, 4.4, 6]); hw = 12.8 + 2.4 * np.clip(1 - abs(f + 2) / 5, 0, 1) - np.clip(z - 13.4, 0, 9) * .4 - np.clip(f - 26, 0, 9) * .3
    h = (f > -34) & (f < 35) & (a < hw) & (z > low) & (z < top); rf = h & (z > top - .95); gl = rf & (f > 12); sk = h & (a > hw - 1) & ~rf
    put(h, 92); put(h & (z < 6.4), 95); put(sk, 91); put(rf, 90); put(gl, 89); put(h & (f > 34), 93)
    # soc mau phe gap khuc quanh mui, mui ten doi giua
    q = gl & (abs(np.maximum(a - 8.4, (f - 27.6) * 1.0 + a * .22)) < 1.05) & (f > 13); put(q, 18); q = gl & (a < 4) & ((abs(f - 21.6 + a * .9) < .75) | (abs(f - 24.2 + a * .9) < .75)); put(q, 86)
    for s in (-1, 1):
        q = (abs(y - s * 6) < 2.2) & (f > 15) & (f < 19.4) & (z > top - .6) & (z < I(f, [15, 18.4, 19.4], [17.6, 15.6, 14.6])); put(q, 91); put(q & (z > I(f, [15, 18.4, 19.4], [17.6, 15.6, 14.6]) - .9), 88); put(q & (f > 18.2) & (abs(y - s * 6) < 1.6), SANG)
        c = np.hypot(f - 11, y - s * 6.4); q = rf & (c < 4); put(q, 57); put(q & (c < 3.5), 91); put(q & (c < 3.5) & (abs(y - s * 6.4) < .35), 57)
        d = np.hypot(y - s * 9.4, z - 11); q = (f > 26) & (f < 30) & (d < 1.7); put(q, 92); put(q & (f > 29) & (d < 1.1), 181); r = np.hypot(f - 35, z - 6.4); put((r < 1.8) & (r > .7) & (abs(y - s * 6.4) < .6), 53)
        # suon giua: khe sang va luoi sang
        q = sk & (y * s > 0) & (abs(f + 1) < 2.2) & (z > 13.4) & (z < 14.6); put(q, SANG); q = sk & (y * s > 0) & (abs(f + 1) < 1.9) & (z > 7.4) & (z < 12); put(q, 57); put(q & (np.floor(z * 1.15) % 2 == 0), SANG)
    # vo bon cum xich: noc nghieng, mui mau phe, hop den, tam suon tan dinh
    for x0, x1, d in ((4.4, 36.4, 1), (-36.4, -4, -1)):
        c = (x0 + x1) / 2; u = (f - c) * d; L = (x1 - x0) / 2; zt = I(u, [-L, -L + 3, 5, L], [13, 14.6, 14.6, 7.6]); wo = 23 - np.clip(z - 11.6, 0, 9) * 1.1 - np.clip(9 - z, 0, 9) * .3
        m = (abs(u) < L) & (a > 11.6) & (a < wo) & (z > np.maximum(8, zt - 4.6) - np.where(a > 21.2, 2.4, 0) + np.clip(abs(u) - L + 4, 0, 9) * .5) & (z < zt); r = m & (z > zt - .95); o = m & (a > wo - 1.1) & ~r; put(m, 92); put(o, 91); put(o & (z < 7), 94); put(r, 90)
        q = r & (u > 7.4); put(q, 19); put(r & (abs(u - 7.1) < .35), 57); put(m & (u > L - 1.2), 57); put(r & (abs(u + 8.6) < 1), 19)
        for k in (-7.4, 1, 8.6): put(o & (abs(u - k) < .4), 57); tan(put, o, u, z, (k - 5.6, k - 1.4), (8.2, 11), .55)
        if d > 0:
            q = o & (abs(abs(u - 4.8) - (z - 9.6)) < 9) & (abs((u - 4.8) - abs(z - 9.6) * -.8 - .8) < .5) & (abs(z - 9.6) < 2); put(q, 34)
            for s in (-1, 1):
                q = (f > 24.6) & (f < 30.4) & (abs(y - s * 16.8) < 3) & (z > 9) & (z < I(f, [24.6, 30.4], [14.8, 13.2])); put(q, 91); put(q & (z > I(f, [24.6, 30.4], [14.8, 13.2]) - .9), 88); put(q & (f > 29.6) & (abs(abs(y - s * 16.8) - 1.3) < .85) & (abs(z - 11.8) < .9), 181)
                q = hop(put, p, 9.4, 18.4, *sorted((s * 13.4, s * 19.4)), 14, 17.4, (90, 93, 95)); u2, v2 = (f - 13.9) / 4.5, (y - s * 16.4) / 3; put(q & (z > 16.5) & (abs(abs(u2) - abs(v2)) < .14), 57); put(q & (f > 17.6) & (abs(abs(y - s * 16.4) - 1.3) < .8) & (abs(z - 15.4) < .7), 58)
    # thung go dan ben trai, hom ben phai, binh lam mat, luoi toa nhiet
    q = hop(put, p, -21, -8.6, 13, 19.4, 14, 19.8, GO); put(q & ((abs(f + 18.4) < .7) | (abs(f + 11.4) < .7)), 57); put(q & (np.floor(z / 1.7) % 2 == 0) & (abs(y - 16) > 2.9), GO[2]); q = hop(put, p, -19, -9.6, -19, -13.4, 14, 17.6); put(q & (abs(f + 14.4) < .4), 57)
    q = seg(p, None, (-24, 7.4, 20), (-16.6, 7.4, 20), 2.1); put(q, 91); put(q & (f > -22.6) & (f < -18) & (np.floor(f * 1.2 + 60) % 2 == 0), SANG)
    q = rf & (f < -15.6) & (f > -30) & (y < 4) & (y > -9.4); put(q, 57); put(q & (np.floor((f + 40) / 1.45) % 2 == 0), 92)
    # hai chan chong sau, duoi, den hau
    for s in (-1, 1):
        put(seg(p, None, (-32, s * 9, 14), (-38, s * 10.4, 19.6), 1.3), 54); put(seg(p, None, (-32, s * 9, 18), (-37, s * 10.4, 16), .8), 57); q = (abs(f + 38.6 - (z - 18) * .1) < 1) & (abs(y - s * 10.4) < 3.4) & (z > 14) & (z < 23.4); put(q, 55); put(q & (f < -38.4), 53); put(q & (z > 22.4), 57)
        t = (f < -32.6) & (f > -34.4) & (abs(y - s * 17) < 1.8) & (abs(z - 9.6) < 1.2); put(t, 57); put(t & (f < -33.4) & (abs(y - s * 17) < 1.3), 200)
    q = h & (f < -33); put(q, 54); put(q & (abs(z - 11) < .4), 57); put((np.hypot(f - OFF, y) < 13) & (z > 15.6) & (z < 17), 57); put(rf & (np.hypot(f - OFF, y) < 14) & (np.hypot(f - OFF, y) >= 13), 94)
    return C, (f, y), 0.

def turret():
    f, y, z = p = grid(17, 43, 17, ZT, 60); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - ZT
    r = np.hypot(f, y); put((r < 12.6) & (k < 1.8), 93); put((r < 12.6) & (r > 11.6) & (k < 1.8), 57); put((r < 11.6) & (k > 1.2) & (k < 1.8), 90)
    # hai ma gia phao: tam day, vien la cung mau phe tan dinh, bung ho
    R = np.hypot(f - PF - 1, k - PZ + 3.4); b = (a > 5.6) & (a < 9.4) & (R < 12.4) & (k > 1) & (k < PZ + 3.4 + np.clip(f - PF, 0, 9) * .5) & (f > PF - 7.4 - np.clip(6 - k, 0, 9) * .4); put(b, 55); put(b & (a > 8.6), 57); e = b & (a > 8.6) & (R < 10.4) & (k > 3) & (abs(f - PF) > 4.6); put(e, 53); tan(put, e, f, k, (PF - 6, PF + 6.4, PF + 9), (5, 9, 13), .55)
    q = (a > 5) & (a < 10.4) & (R < 14.6) & (R > 11.8) & (f > PF + 1.4) & (k > 1); put(q, 20); put(q & (a > 9.6), 21); put(q & ((a < 5.7) | (a > 9.9)), 57); t = np.degrees(np.arctan2(k - PZ + 3.4, f - PF - 1)); put(q & (abs(R - 14.2) < .5) & (abs((t % 16) - 8) < 1.8), 57)
    q = (f > 7) & (f < 9.4) & (a < 5.6) & (k > 1) & (k < 4); put(q, 92); put(q & (k > 3.2), 88)
    put((f > PF - 10) & (f < PF - 1) & (a < 5.6) & (k > 1) & (k < 7), 57); put((f > PF - 10) & (f < PF - 5) & (a < 9) & (k > 1) & (k < 9), 94)
    # truc quay, hai xy lanh nang
    for s in (-1, 1):
        d = np.hypot(f - PF, k - PZ); q = (d < 3.6) & (y * s > 9) & (y * s < 11.4); put(q, 57); put(q & (d < 2.6), 91); put(q & (d < 1.2), 57)
        for x in (4.4, -10): A, B = np.array((PF + .6 * np.sign(x), s * 11.6, ZT + PZ - 1.4)), np.array((x + PF * .3, s * 11.6, ZT + 3)); put(seg(p, None, A, B, 1), 90); M = A + (B - A) * .42; put(seg(p, None, M, B, 1.45), SANG); put(seg(p, None, B, B + (0, 0, .1), 1.9), 57); put(seg(p, None, M, M + (B - A) * .06, 1.75), 57)
    # nong chech: he truc u doc nong, w vuong goc
    u = (f - PF) * np.cos(TH) + (k - PZ) * np.sin(TH); w = -(f - PF) * np.sin(TH) + (k - PZ) * np.cos(TH); c = np.hypot(y, w)
    def ong(u0, u1, r0, mau, r1=None): Q = r0 if r1 is None else r0 + (r1 - r0) * np.clip((u - u0) / (u1 - u0), 0, 1); q = (u > u0) & (u < u1) & (c < Q); put(q, mau[1]); put(q & (w > Q * .4), mau[0]); put(q & (w < -Q * .4), mau[2]); return q
    q = (u > -8) & (u < 6) & (a < 4.4) & (abs(w) < 4.4); put(q, 93); put(q & (w > 3.5), 89); put(q & (u < -7), 57)
    ong(5, 15, 4, (51, 54, 58)); put((abs(u - 14.6) < .5) & (c < 4.3), 57); put((abs(u - 9) < .5) & (c < 4.3), 57); ong(15, 24, 3.2, (52, 55, 59)); ong(24, 25.4, 3.5, (52, 55, 59)); ong(21.6, 23.4, 3.35, (SANG,) * 3); ong(25.4, LN - 7, 2.6, (53, 56, 60), 2.3)
    q = ong(LN - 7.6, LN, 3.35, (50, 54, 58)); put(q & ((abs(u - LN + 5.4) < .8) | (abs(u - LN + 2.6) < .8)) & (abs(w) < 2), 62); put((u > LN - 1.6) & (u < LN) & (c < 1.9), 62); put((abs(u - LN + 7.4) < .5) & (c < 3.6), 57)
    for v, x1, rr in ((5.6, 14, 1.7), (-5.2, 11, 1.7)): q = (u > -5) & (u < x1) & (np.hypot(y, w - v) < rr); put(q, 91); put(q & (w > v + .6), 88); q = (u > x1 - 2) & (u < x1 + .6) & (np.hypot(y, w - v) < rr + .5); put(q, 57)
    # kinh ngam tren tru, ben trai phia sau
    put(seg(p, None, (PF - 6, 8, ZT + 9), (PF - 6, 8, ZT + 18), 1.1), 57); q = hop(put, p, PF - 8, PF - 3.6, 5.6, 10.4, ZT + 18, ZT + 22.4); put(q & (f > PF - 4.5) & (np.hypot(y - 8, k - 20.2) < 1.6), 57); put(q & (f > PF - 4.5) & (np.hypot(y - 8, k - 20.2) < 1.1), SANG)
    x = LN; return C, (f, y), ZT, (PF + x * np.cos(TH), 0, ZT + PZ + x * np.sin(TH))

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); emit(out, nn, 'pazep', *hull()); C, fy, z0, q = turret(); emit(out, nn, 'pazeptur', C, fy, z0)
    print('TurretOffset', round(6.034 * OFF), 'FLH', ','.join(str(round(6.034 * v)) for v in q))
