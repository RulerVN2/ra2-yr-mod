"""Aegis AI Tank cua America (ID USAIT), xe khong nguoi lai cap 4, tac theo tranh cua chu mod (tools/cameo_src/aegis.jpg):
hai be xich roi co mat giap vuong va den xanh, eo xep nep, than nguoi may xoay, mot mat quet tam canh, hai tay phao tron, cum ba ong phong ten lua cam truoc nguc.
Khac tranh: loi nong do nhu moi laser cua America (docs/WORKFLOW.md); vong tren tay phao van xanh.
Don vi do la don vi game, f huong ra truoc, y duong la ben trai. In ra FLH.
Chay: python3 tools/make_aegis.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_lancer import hop

MAT, DO, TU, CAM, VANG, YV, ZV = 9, 201, 57, 186, 146, 21.4, 41.2                              # mat quet xanh, loi laser do, thep toi; tam nong laser

def hull():
    f, y, z = p = grid(38, 38, 28, 0, 27); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # gam noi hai be: thap, mui vat, de ho khe truoc va sau
    top = I(f, [-24, -20, 12, 21], [15, 18.4, 18.4, 9]); q = (a < 14) & (f > -24) & (f < 21) & (z > 5.4) & (z < top); put(q, 93); r = q & (z > top - 1); put(r, 91); put(r & (abs(a - 7) < .4), TU); put(r & (f > 12.6) & (a < 6) & (np.floor(f * .9) % 2 == 0), TU)
    put(q & (z < 7), TU); g = q & (f < -23) & (a < 9) & (z > 8); put(g, TU); put(g & (np.floor(z * .9) % 2 == 0), 94)
    put((np.hypot(f, y) < 11.6) & (z > 17) & (z < 20), TU); put((np.hypot(f, y) < 12) & (abs(z - 18.6) < .5), 90)
    # hai be xich: |y| 13..27
    b = a - 20.2; e = np.maximum(f - 24, 0); h = np.maximum(-24 - f, 0); lo = e * .74 + h * .6; hi = 13.4 - np.maximum(e - 6, 0) * .5; tr = (f > -36.4) & (f < 37) & (abs(b) < 5.9) & (z >= lo) & (z < hi) & (e < 13) & (h < 12.4)
    put(tr, 60); ed = tr & ((z < lo + 1.5) | (e > 11.4) | (h > 11)); put(ed, 58); put(ed & (np.floor((f + z * .6 + 90) / 1.7) % 2 == 0), 54); put(tr & (abs(b) < 1) & ~ed, 57)
    for k, zc, R in ((-29.6, 8.2, 4), (-19.4, 4.6, 4.2), (-9.8, 4.6, 4.2), (-.2, 4.6, 4.2), (9.4, 4.6, 4.2), (19, 4.6, 4.2), (29.4, 8.8, 4)):
        r = np.hypot(f - k, z - zc); w = (abs(b) > 5.2) & (abs(b) < 6.5); put(w & (r < R), TU); put(w & (r < R - 1), 94); put(w & (r < R - 2.1), 57); put(w & (r < 1), 91)
        if R == 4: put(w & (r < R - .9) & (np.cos(np.arctan2(z - zc, f - k) * 6) < -.3), 57)
    # giap be: mui vat hai mat, hong nghieng, noc phang
    tp = I(f, [-34.6, -31, 14, 33.6], [16, 22.4, 22.4, 11.4]); lw = I(f, [-35, -29, 24, 34], [12, 9.4, 9.4, 11]); hw = 7.2 - np.clip(z - 17.4, 0, 9) * .55; q = (f > -34.6) & (f < 33.6) & (z > lw) & (z < tp) & (abs(b) < hw); sk = q & (abs(b) > hw - 1); rf = q & (z > tp - 1)
    put(q, 93); put(sk, 94); put(sk & (z > 17.6), 92); put(rf, 89); put(q & (f > 32.4), 94); put(sk & (z < lw + 1.2), 57); put(rf & (f > 14.6), 90)
    for k in (-23, -12, -1, 10): put(sk & (abs(f - k) < .4) & (z < 18.4), TU)
    put(sk & (abs(z - 17.6) < .45), TU); m = sk & (z > 10.8) & (z < 16.8) & (((f > -11.2) & (f < -1.8)) | ((f > 10.8) & (f < 20.6 - (z - 10.8) * .3))); put(m, 19); put(sk & (z > 12.4) & (z < 15.4) & (abs(abs(f + 17.4) - 2.2) < 1), 94)
    m = rf & (f > 15.6) & (f < 27) & (abs(b) < 5.4); put(m & (abs(b) > 2), 19); put(rf & (f > 14) & (f < 14.9), TU); put(rf & (abs(b) < .45) & (f < 14), TU)
    for x0, x1 in ((-27, -15), (-10, 2)): m = rf & (f > x0) & (f < x1) & (abs(b) < 4.6) & (abs(b) > .9); put(m & ((abs(abs(b) - 4.3) < .4) | (f < x0 + .6) | (f > x1 - .6)), TU); put(m & (f > x0 + 2) & (f < x1 - 2) & (abs(b) > 1.8) & (abs(b) < 3.6) & (np.floor(f * .8) % 2 == 0) & (x0 < -20), TU)
    q = (f > -38) & (f < -34) & (abs(b) < 4.6) & (z > 13.4) & (z < 18.6); put(q, TU); put(q & (f < -37) & (np.floor(b * .8 + 9) % 2 == 0), 94); put((f > -36) & (f < -34) & (abs(b) > 5) & (abs(b) < 6.4) & (abs(z - 16) < 1.2), 180)
    # mat truoc be: khoi giap cao co den xanh, tam xam vien mau phe (theo tranh)
    q = (f > 12) & (f < 33.4 - np.clip(z - 13, 0, 14) * .62) & (abs(b) < 7) & (z > 12.6) & (z < I(f, [12, 17], [22.6, 25.6])); g = f > 32.2 - np.clip(z - 13, 0, 14) * .62; put(q, 93); put(q & (z > 24.6), 90); put(q & (abs(b) > 6), 94); fc = q & g; put(fc, 19); put(fc & (abs(b) < 4.8) & (z > 13.8) & (z < 19.6), 90); put(fc & (abs(b) < 4.8) & (z > 13.8) & (z < 14.6), 93); put(fc & (z > 20.6), TU); put(fc & (z > 21.8) & (z < 24.4) & ((abs(b) < 1.6) | (abs(abs(b) - 3.8) < .8)), MAT)
    put(q & (abs(b) > 6) & (z > 16) & (z < 23) & (f > 14.4) & (f < 21 - (z - 16) * .3), 19)
    # canh tay treo noi be voi gam
    for k in (-14, 6): put(seg(p, None, (k, 12, 13), (k, 15, 11), 2.4) | seg(p, None, (k, -12, 13), (k, -15, 11), 2.4), TU)
    return C, (f, y), 0.

def torso():
    f, y, z = p = grid(33, 28, 26, 19, 66); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    def ong(f0, f1, s, r, mau, zc=ZV, yc=YV): d = np.hypot(y - s * yc, z - zc); m = (f > f0) & (f < f1) & (d < r); put(m, mau[1]); put(m & (z > zc + r * .4), mau[0]); put(m & (z < zc - r * .4), mau[2]); return m, d
    # eo xep nep, mam xoay
    r = np.hypot(f, y); put((r < 9.6) & (z < 21), 92); put((r < 6.6) & (z < 28.6), 60); put((r < 7.2) & (z > 21) & (z < 28.6) & (np.floor(z * .72) % 2 == 0), TU)
    # bung: ba dai giap toi loe dan len, hai vach vang ben tam xam
    hw = I(z, [26.6, 30, 33.4], [7.6, 9.6, 11.6]); fr = I(z, [26.6, 33.4], [7.2, 9.6]); g = fr - np.clip(a - 5, 0, 9) * .5; q = (z > 26.6) & (z < 33.4) & (a < hw) & (f < g) & (f > -8.4); put(q, 60); put(q & ((abs(z - 28.8) < .45) | (abs(z - 31.2) < .45)), 94); fc = q & (f > g - 1.2); put(fc & (a < 2.8) & (abs(z - 30) < .8), 88); put(fc & (a > 3.4) & (a < 4.8) & (abs(z - 30) < .9), VANG)
    # nguc chu V rong vai: hai canh xam, khe toi, vach vang doc theo mep duoi
    hw = I(z, [33, 37, 44, 48.6], [11.6, 13.4, 14, 10.4]); fr = I(z, [33, 36, 48.6], [10, 11.4, 3.4]); g = fr - np.clip(a - 4.6, 0, 11) * .62; q = (z > 33) & (z < 48.6) & (a < hw) & (f < g) & (f > -10.6); fc = q & (f > g - 1.1); rf = q & (z > 47.6); put(q, 94); put(fc, 92); put(q & (a > hw - 1), 93); put(rf, 90)
    put(fc & (z > 41.8) & (a > 4.6), 90); put(fc & (z < 36.4) & (a > 5), 60); put(q & (abs(z - (36.8 + np.clip(a - 7, 0, 8) * .38)) < .55) & (a > 5.4) & (f > -2), VANG); put(fc & (a > 7) & (a < 10.6) & (abs(z - 40) < 1), TU); put(fc & (a > 7) & (a < 10.6) & (abs(z - 40) < .8) & (np.floor(a * 1.1) % 2 == 0), MAT)
    # song giua doc tu nguc len dau, hai soc mau phe hai ben
    tp = I(f, [-10, -2, 6, 13], [52, 52, 49.6, 42.4]); q = (f > -10.6) & (f < 13.6) & (a < 4.2) & (z > 34) & (z < tp); put(q, 93); put(q & (z > tp - 1.1), 91); put(q & (z > tp - 1.1) & (np.floor(f * .5) % 3 == 0), TU)
    q = (f > -9) & (f < 12.6) & (a > 4) & (a < 6.4) & (z > 34) & (z < tp - .6 - (a - 4) * .6); put(q, 19); put(q & (z > tp - 1.8), 18); put(q & (abs(f - 3) < .4), TU)
    # cum ba ong phong tam giac truoc nguc, vien mau phe
    q = hop(put, p, 8, 15, -5, 5, 34, 43.4, (90, 92, 94)); put(q & (f > 14), TU); put(q & (f > 13.4) & ((a > 4) | (z < 35.2)), 19)
    for cy, cz in ((-2.2, 37.2), (2.2, 37.2), (0, 41)): d = np.hypot(y - cy, z - cz); put((d < 2.1) & (f > 13.6) & (f < 16.2), CAM); put((d < 1.15) & (f > 14.6) & (f < 16.4), 57)
    # hai buou sau vai co khe sang
    for s in (-1, 1):
        u = y * s; q = (f > -10) & (f < 1.6 - np.clip(z - 47, 0, 9) * .5) & (u > 5.6) & (u < 10.2) & (z > 47) & (z < 53.4 + np.clip(f + 4, -9, 0) * .3); put(q, 91); put(q & (u > 9.2), 93); g = q & (f > .4 - np.clip(z - 47, 0, 9) * .5) & (u > 6.4) & (u < 9.4) & (z > 48); put(g, TU); put(g & (np.floor(z * 1.0) % 2 == 0), MAT)
    # mat quet tam canh lon o giua
    e = np.maximum(np.maximum(a, abs(z - 54.4)), (a + abs(z - 54.4)) * .72); q = (f > -7) & (f < 7.6) & (e < I(f, [-7, 2, 7.6], [3.4, 4.6, 4.8])); put(q, 93); put(q & (z > 57), 90); put(q & (f > 5.6), 92); put(q & (f > 5.6) & (e < 3.6), TU); put((f > 5.6) & (f < 8.4) & (e < 2.7), MAT); put((f > 5.6) & (f < 8.6) & (e < .6), 38); put(q & (abs(f - 1) < .4), TU)
    put(seg(p, None, (-8, -7.6, 52), (-9.4, -8.4, 64.6), .5), TU); put(seg(p, None, (-4, 3, 58), (-4.6, 3.4, 62.6), .5), TU)
    # lung may
    q = (f > -17) & (f < -10) & (a < 9.4 - np.clip(-13 - f, 0, 9) * .5) & (z > 33) & (z < 50 - np.clip(-12 - f, 0, 9) * .9); put(q, 93); put(q & (z > 47), 90); put(q & (abs(a - 5) < .4), TU); g = q & (f < -15.4) & (z > 34.6) & (z < 44) & (a < 7); put(g, TU); put(g & (np.floor(z * .8) % 2 == 0), 94); put(q & (a > 7.2) & (z > 37) & (z < 43) & (f < -11) & (f > -15), 19)
    # vai op trang xam, tay phao tron, day cap
    for s in (-1, 1):
        u = y * s; put(seg(p, None, (0, s * 12, ZV + .6), (0, s * 17, ZV), 3.6), TU); d = np.sqrt((f / 1.25)**2 + ((u - 15) / .8)**2 + ((z - ZV - 1.4))**2); q = (d < 6.2) & (u > 12.4) & (u < 17.6) & (z > ZV - 3); put(q, 90); put(q & (z > ZV + 4), 89); put(q & (abs(u - 15) < .4), 94)
        ong(-14, 9, s, 5.4, (91, 93, 94)); m, d = ong(-14.6, -13, s, 4.4, (TU,) * 3); put(m & (d < 2.6), 94)                     # than tay
        m, d = ong(-11.4, -1, s, 5.6, (90, 92, 60)); put(m & (d > 4.6) & (np.floor(f * .85) % 2 == 0), TU)                                        # canh tan nhiet
        q = (f > -9) & (f < 2) & (u > YV + 4.6) & (u < YV + 6.4) & (abs(z - ZV) < 1.8); put(q, 19); put(q & (abs(z - ZV) < .6) & (f > -5), MAT)
        ong(1.4, 5.4, s, 6.1, (90, 92, 94)); ong(3.0, 4.0, s, 6.3, (VANG,) * 3); m, d = ong(5.4, 9, s, 5.2, (92, 94, 60)); put(m & (d > 4) & (np.floor((np.arctan2(z - ZV, y - s * YV) + 7) * 2.6) % 2 == 0), TU)
        ong(9, 18, s, 3.7, (91, 93, 94)); m, d = ong(10, 16.6, s, 4.2, (89, 91, 94)); put(m & (d > 3.4) & (np.floor((np.arctan2(z - ZV, y - s * YV) + 7) * 1.3) % 2 == 0), TU)
        ong(18, 19.4, s, 3.7, (MAT,) * 3); m, d = ong(19.4, 25, s, 1, (90, 92, 94)); q = (f > 19.4) & (f < 25) & (d < I(f, [19.4, 25], [3.5, 2.5])); put(q, 92); put(q & (z > ZV + 1.2), 89); put(q & (z < ZV - 1.2), 94); put(q & (np.floor((np.arctan2(z - ZV, y - s * YV) + 7) * 1.9) % 2 == 0) & (d > 1.4), TU); put((f > 23.6) & (f < 25.6) & (d < 1.5), DO)
        put(seg(p, None, (-6, s * YV, ZV - 5), (-2, s * (YV - 2.6), ZV - 8.4), 1) | seg(p, None, (-2, s * (YV - 2.6), ZV - 8.4), (1, s * (YV - 7), ZV - 6), 1), TU)
    return C, (f, y), 19.

if __name__ == '__main__':
    nn = np.array(json.load(open(sys.argv[1]))['nn']); o = sys.argv[2]; emit(o, nn, 'usait', *hull()); emit(o, nn, 'usaittur', *torso())
    for n, q in {'laser': (26, YV, ZV), 'ten lua': (16.4, 0, 38.4)}.items(): print('  FLH', n, ','.join(str(round(6.034 * v)) for v in q))
