"""Estoc cua European Coalition (thay Arbalest, van dung ID TNKD, hinh EUEST): phao chong tang khong thap, dung lai tu dau theo tranh cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: hop phao mat vat gap khuc, mui dai, o khoet dat khoi khoa nong, phao dien tu hai ray ho cuon day sang, loa ho hai hong, chup laser phong thu tam canh co mat tron tren noc, ba kinh ngam sang, vay suon sau tam, dai mau phe
chay theo mep noc va mep truoc suon, hai chu V, hai hop giap phu hong trai. Nong thu ve dung ti le trong game (docs/WORKFLOW.md).
Don vi do la don vi game, f huong ra truoc, y duong la ben trai xe. In ra diem ban (FLH). Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_estoc.py <normals.json> <thu_muc_ra> [thu_muc_tam]     (thu muc tam: than va khoa nong + nong tach roi cho make_wrecks.py)
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_apocalypse import tan
from make_lancer import hop

GZ, GF, SANG = 17.4, 53.0, 2                                            # truc nong, dau nong, mau tu sang
LAS = (-9.0, 0.0)                                                       # tam chup laser

def estoc(phan='all'):
    f, y, z = grid(35, 55, 22, 0, 37); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    if phan != 'gun':
        tracks(put, f, a, z, 30.6, (), 10.8, 19.2)
        for k in (-25.6, 26.4): r = np.hypot(f - k, z - 6); w = (a > 18.2) & (a < 19.8); put(w & (r < 3.3), 57); put(w & (r < 2.5) & (np.cos(np.arctan2(z - 6, f - k) * 6) > -.2), 91); put(w & (r < 1), 88)
        for k in (-18.4, -9.8, -1.2, 7.4, 16.6): r = np.hypot(f - k, z - 4.3); w = (a > 18.2) & (a < 19.8); put(w & (r < 4.2), 57); put(w & (r < 3.2), 91); put(w & (r < 1.9), 94); put(w & (r < .9), 88)
        # than duoi, vay suon sau tam
        put((abs(f) < 30) & (a < 11.6) & (z > 3.2 + np.clip(f - 24, 0, 9) * .5) & (z < 12), 95)
        P = (-30.4, -20.6, -11, -1.4, 8.2, 17.8, 31.4); zl = 5.4 + np.clip(f - 22, 0, 12) * .42 + np.clip(-25 - f, 0, 9) * .6; zt = I(f, [-31, -28, 18, 31.4], [14.4, 15.6, 15.6, 10.4]); wo = 22 - np.clip(z - 11.6, 0, 9) * .75 - np.clip(8.4 - z, 0, 9) * .18 - np.clip(f - 26, 0, 9) * .45
        m = (f > P[0]) & (f < P[-1]) & (a > 18.6) & (a < wo) & (z > zl) & (z < zt); put(m, 92); put(m & (z > 11.8), 90); put(m & (z < zl + 1.2), 95)
        for k in P[1:-1]: put(m & (abs(f - k) < .5), 57); q = (abs(f - k) < 1.5) & (a > 17.6) & (a < 20.6) & (abs(z - 15) < .8); put(q, 57)
        for k in np.add(P[:6], 4.8): tan(put, m, f, z, (k - 3.2, k + 3.2), (7.4, 10.8), .55)
        # hop phao: mui dai doc 30 do, suon nghieng, san may sau thap hon mot bac
        top = I(f, [-32, -30.4, -20.6, -19.6, 2.6, 30.8, 32], [15.4, 18.4, 19.6, 24, 24.4, 8.8, 7.2]); half = I(z, [6, 12, 15.4, 24.4], [17.6, 19.2, 19, 12.6]) - np.clip(f - 22, 0, 12) * .42 - np.clip(-27 - f, 0, 9) * .5
        h = (f > -32) & (f < 32) & (a < half) & (z > 8 - np.clip(z * 0 + 26 - f, 0, 2)) & (z < top); rf = h & (z > top - .95); gl = rf & (f > 2.6); sk = h & (a > half - 1.05) & (z > 14.6) & ~rf
        put(h, 92); put(sk, 90); put(rf, 91); put(gl, 90); put(h & (f > 31), 57); put(rf & (abs(f + 19.4) < .5), 57); put(rf & (abs(f - 2.8) < .4), 57)
        # dai mau phe: mep noc va mep truoc suon
        vien = sk & (z > top - 3) & (f > -18.6) & (f < 5); put(vien, 19); put(sk & (abs(z - top + 3.3) < .4) & (f > -18.6) & (f < 5), 57)
        d = f - I(z, [8.8, 24.4], [30.8, 2.6]); q = sk & (d > -5.4) & (d < -1) & (z > 15); put(q, 19); put(sk & (abs(d + 5.7) < .4) & (z > 15), 57); put(q & (abs(z - 19) < .4), 57)
        q = gl & (a > half - 2.2) & (f < 16); put(q, 18)
        # hai chu V (trang nhat, vang) tren suon
        for k, c in ((1.4, 86), (-2.2, 184)): q = sk & (abs(f - k + abs(z - 18) * 1.1) < 1) & (z < 20.4) & (z > 15.4) & (d < -6.2); put(q, c)
        # hop giap phu cheo chu X (hong trai hai hop, hong phai mot hop va ro dung cu)
        for s, L in ((1, (-15.4, -9.2)), (-1, (-14,))):
            for k in L:
                t = y * s; q = (abs(f - k) < 2.8) & (t > 13) & (t < half + 2) & (z > 15.6) & (z < 21); put(q, 95 if k < -12 else 94); o = q & (t > half + 1); put(o & (abs(abs(f - k) - abs(z - 18.3)) < .5), 57); put(q & (z > 20.2), 91)
        q = (y < -15) & (y > -half - 1.8) & (f > -8.4) & (f < -3.4) & (z > 15.4) & (z < 18.6); put(q, 57); put(q & (z > 17.8), 93)
        # kinh ngam sang: hai cai tren noc, mot cai tren ma truoc ben trai
        for x, yy, zz in ((-1.4, 7.4, 24), (-1.4, -7.4, 24), (13.4, 9.6, 18.4)):
            q = (abs(f - x) < 3.2) & (abs(y - yy) < 2.9) & (z > top - .4) & (z < top + .8); put(q, 93); q = hop(put, p, x - 1.6, x + 1.8, yy - 1.9, yy + 1.9, zz - 2, zz + 2.6); put(q & (f > x + .9) & (abs(y - yy) < 1.4) & (abs(z - zz - 1.1) < .9), SANG)
        # nap cua, luoi toa nhiet, day cap
        q = rf & (f > -17.6) & (f < -4) & (abs(y + 8.4) < 3); put(q & ((abs(abs(y + 8.4) - 2.8) < .4) | (f < -17) | (f > -4.6)), 57); q = rf & (abs(f + 14.6) < 2.2) & (abs(y - 8) < 2.4); put(q, 57); put(q & (np.floor((f + 40) * .8) % 2 == 0), 92)
        for s in (-1, 1): q = rf & (f < -21.6) & (f > -28.6) & (abs(y - s * 6.6) < 4.8); put(q, 57); put(q & (np.floor((f + 40) / 1.3) % 2 == 0), 92)
        c = np.maximum(abs(f + 25) - 2.4, 0); q = (abs(np.hypot(c, y - 14.4) - 1.7) < .55) & (z > top - .2) & (z < top + .9); put(q, 62)
        # den truoc: hop hai bong, moc keo, moc vong
        for s in (-1, 1):
            zz = 13.6; q = hop(put, p, 21.4, 26, *sorted((s * 11.6, s * 16.4)), 9, zz + 1.6); put(q & (f > 25.1) & (abs(abs(y - s * 14) - 1.2) < .85) & (abs(z - zz + .4) < 1), 181); put((np.hypot(f - 32, z - 6.4) < 1.5) & (abs(y - s * 7) < .6), 57)
        # duoi xe: toi, hai canh cua, den do, chan bun
        put(h & (f < -30.8), 58); q = h & (f < -31); put(q & (a < 8) & (z > 9.6) & (z < 16), 61); put(q & (a < 8.5) & (z > 9.2) & (z < 16.4) & ((a > 7.9) | (z > 15.8) | (z < 9.8) | (a < .35)), 55)
        for s in (-1, 1): q = (f < -31) & (f > -32) & (abs(y - s * 11.4) < 1.3) & (abs(z - 13.4) < .7); put(q, 200); q = (f < -30.6) & (f > -31.8) & (abs(y - s * 15) < 4) & (z > 5) & (z < 9.6); put(q, 57)
        # o khoet cua khoa nong: vien giap noi, long toi
        e = np.maximum(a - 7.6, abs(f - 14.6) - 8.4); put((e < 1.4) & (z > top - .8) & (z < top + .9) & (z > 9), 89); put((e < 1.4) & (e > .9) & (z > top + .1) & (z < top + .9), 93); put((e < 0) & (z > top - 1.6) & (z < top + 1), 62)
        q = (e < 0) & (z > top - 3.6) & (z <= top - 1.6); put(q, 60)
        # chup laser phong thu: vanh, dau tam canh vat, mat tron, tai hai ben
        g, w = f - LAS[0], y - LAS[1]; r = np.hypot(g, w); put((r < 6.4) & (z > 23.6) & (z < 25.2), 57); put((r < 5.6) & (z > 24.6) & (z < 26), 91)
        e = np.maximum(np.maximum(abs(g), abs(w)), (abs(g) + abs(w)) * .74) + np.clip(z - 31.4, 0, 9) * .8 + np.clip(27.6 - z, 0, 9) * .5; q = (e < 4.9) & (z > 25.8) & (z < 34); put(q, 94); put(q & (z > 32.4), 91); put(q & (z < 27.4), 95); put(q & (g > 2.4), 91)
        o = q & (g > 2.6); r = np.hypot(w, z - 29.9); put(q & (g > 3) & (abs(w) < 3.2) & (abs(z - 29.9) < 2.9), 57); put(o & (r < 2.5), 60); put((g > 3) & (g < 5) & (r < 1.9), SANG); put((g > 4.2) & (g < 5.6) & (abs(w) < 3.4) & (abs(z - 33) < .8), 89)
        r = np.hypot(g, z - 29.9); put((abs(abs(w) - 4.8) < .7) & (r < 1.9), 57); put((abs(abs(w) - 5.2) < .5) & (r < 1.2), 93); put(q & (z > 33.1) & (abs(w) < .4), 57)
    if phan != 'hull':
        # khoi khoa nong nhieu canh, phao dien tu hai ray, cuon day sang, loa ho
        w = z - GZ
        def o8(ky=1., kz=1.): return np.maximum(np.maximum(a / ky, abs(w) / kz), (a / ky + abs(w) / kz) * .72)
        R = I(f, [6, 10, 19, 25], [5.4, 6.4, 5.8, 3.4]); q = (f > 6) & (f < 25) & (o8(1.05) < R); put(q, 91); put(q & (w > R * .42), 88); put(q & (w < -R * .42), 94); put(q & (abs(f - 19) < .4), 57); put(q & (w > R * .5) & (abs(a - 2.2) < .4) & (f < 19), 57)
        def ong(f0, f1, r, mau, ky=1.): q = (f > f0) & (f < f1) & (o8(ky) < r); put(q, mau[1]); put(q & (w > r * .42), mau[0]); put(q & (w < -r * .42), mau[2]); return q
        ong(24.6, 27.4, 3.1, (88, 91, 94)); ong(27.2, GF - 5.4, 2.35, (88, 91, 94), .9)
        q = (f > 28.4) & (f < GF - 6) & (abs(w) < .95) & (a < 2.4); put(q, 60); put(q & (np.floor(f * .9) % 2 == 0), SANG); put((abs(f - 33.4) < .7) & (o8() < 2.6), 57); q = (f > 28.4) & (f < 32.6) & (a < .7) & (w > 1.6) & (w < 2.5); put(q, 20)
        q = ong(GF - 5.6, GF, 3, (55, 58, 60)); put((f > GF - 4) & (f < GF + .1) & (abs(w) < .8) & (a > 1.2) & (a < 3.2), 62); put((f > GF - 1.4) & (f < GF + .1) & (o8() < 1.7), 62); put(q & (abs(f - GF + 4.6) < .4), 62)
        # sung may dong truc ben phai khoa nong
        q = seg(p, None, (14, -8.4, GZ + 1.4), (19, -8.4, GZ + 1.2), 1.9); put(q, 92); put(q & (z > GZ + 2.4), 89); q = seg(p, None, (19, -8.4, GZ + 1.2), (24.4, -8.4, GZ + 1), .75); put(q, 57); put(q & (f > 23.4), 62)
    return C, (f, y), 0.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); J = [(out, 'euest', 'all')]
    if len(sys.argv) > 3: J += [(sys.argv[3], 'euest', 'hull'), (sys.argv[3], 'euesttur', 'gun')]
    for o, n, k in J: C, fy, z0 = estoc(k); emit(o, nn, n, C, fy, z0)
    print('FLH', *(round(6.034 * v) for v in (GF, 0, GZ)), sep=','); print('LASER', *(round(6.034 * v) for v in (LAS[0] + 5, 0, 29.9)), sep=',')
