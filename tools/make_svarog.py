"""Svarog Cannon cua Dong Au (ID EBSVG), xe phao hat nhan, dung lai theo tranh cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: bon cum xich roi, vo giap vat goc co sao va soc mau phe, phao co dinh dat tren hai tai do hinh thang, cuon day do nong giua nong, loa giam giat ba khe, hai binh lo sau lung.
Them cho hop phe hat nhan: nap lo phan ung mang dau phong xa phia sau. Phao khong quay (nhu Nuwa Cannon cua Mental Omega) nen ca xe chi co mot tep than; lam nong thon hon tranh cho dung ti le trong game.
Don vi do la don vi game, f huong ra truoc. In ra diem ban (FLH). Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_svarog.py <normals.json> <thu_muc_ra>
      python3 tools/make_svarog.py xac <normals.json> <thu_muc_ra>     tach phao khoi than de make_wrecks.py cho no bat ra
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_apocalypse import paint
from make_rhino import star

GZ, GF = 31.4, 57.4                                                   # truc nong, dau nong
PC, PF = 20.4, 19.6                                                   # cum xich: tam, nua dai
NONG = (187, 188, 190)                                                # do nong: sang, vua, chan
PV = -5.4                                                             # truc quay nong tren tai do

def den(put, m, q): put(m, 57); put(m & q, NONG[0])

def hull(put, p):
    f, y, z = p; a = abs(y)
    for s in (-1, 1):
        g = f - s * PC; tracks(put, g, a, z, PF, (-10, 0, 10), 13.8, 25)
        for k in (-9.6, 0, 9.6): r = np.hypot(g - k, z - 4.5); w = (a > 24) & (a < 25.8); put(w & (r < 4.4), 57); put(w & (r < 3.5), 91); put(w & (r < 3.5) & (z > 5.6), 89); put(w & (r < 2.2), 57); put(w & (r < 1.2), 88)
        # vo cum xich: tam giap vat goc, suon nghieng vao phia tren, hai dau chem
        e = s * g                                                                    # e > 0: phia ngoai cung cua xe
        zt = I(e, [-20, 12, 20.6], [18.6, 18.6, 13.4]); wo = 27.4 - np.clip(z - 12.6, 0, 9) * .62 - np.clip(e - 12, 0, 9) * .34 - np.clip(-16.6 - e, 0, 9) * .4; zl = 7.4 + np.clip(abs(g) - 13.4, 0, 9) * .95
        m = (e > -19.4) & (e < 20.6) & (a > 12.6) & (a < wo) & (z > zl) & (z < zt); o = m & (a > wo - 1.2); r = m & (z > zt - .95); up, lw = o & (z > 13), o & (z <= 13)
        put(m, 93); put(o, 92); put(up, 91); put(r, 90); put(o & (abs(z - 13) < .5), 88); put(o & (z < zl + 1), 95); put(m & (e > 19.6), 93); put(r & (a > wo - 1.2), 88)
        for k in (-8.6, 2.6, 13): put(o & (abs(e - k) < .42), 57)                       # khe tam giap
        for k in (-17.4, -10, -7.2, 1.2, 4, 11.6, 14.4):
            for h in (9.6, 16): put(o & (np.hypot(e - k, z - h) < .62), 57)
        # soc mau phe cheo o mui, sao tren tam giua
        b = o & (e + (z - 12.6) * .9 > 13.6) & (e + (z - 12.6) * .9 < 18.4) & (z > zl + 1); put(b, 21); put(b & (z > 13), 20)
        if s > 0:
            q = o & (e > 4) & (e < 11.4) & (z > zl + 1.2) & (z < 16.6) & (e + z * .5 > 11); put(q, 22); put(q & (z > 13), 20); put(o & (abs(e + z * .5 - 10.8) < .45) & (e > 3) & (e < 12), 57)
            q = o & (abs(e + 3) < 5) & (z > 8.4) & (z < 17.4); put(q, 91); put(q & star(e + 3, z - 12.7, 4.3), 179)
            q = o & (abs(e + 13) < 2.4) & (abs(z - 14.4) < 1.2); put(q, 57); put(q & (abs(e + 13) < 1.7) & (z < 15), 54)
        else:
            for i in range(3):                                                       # gach giap phan ung ba cot ba hang
                for h in (9.4, 12.4, 15.4): q = (abs(e - 4.6 - i * 3) < 1.15) & (abs(z - h) < 1.15) & (a > wo - .8) & (a < wo + 1.1); put(q, 55); put(q & (z > h + .5), 51); put(q & (z < h - .7), 60)
            q = o & (abs(e + 3) < 3.4) & (abs(z - 12.4) < 3.2); put(q, 57); put(q & (abs(e + 3) < 2.6) & (abs(z - 12.4) < 2.4), 93); put(q & (abs(e + 3) < 1.5) & (abs(z - 13) < .6), 57)
            for h in (9.4, 12.2, 15): put((abs(e + 14) < 2.4) & (a > wo - .4) & (a < wo + 1) & (abs(z - h) < .5), 57)                                # thang leo
        # noc cum xich
        if s > 0:
            for sy in (-1, 1):                                                       # cap den pha trong hop thep, day cap cuon
                q = (e > 9.6) & (e < 15.6) & (abs(y * sy - 20.2) < 3.6) & (y * sy > 0) & (z > zt - 1) & (z < 20.4); put(q, 57); put(q & (z > 19.4), 88)
                for h in (18.5, 21.9): d = np.hypot(y * sy - h, z - 18.4); put(q & (e > 14.6) & (d < 1.25), 181); put(q & (e > 14.6) & (d < .6), 32)
                c = np.hypot((e + 3.6) / 1.9, y * sy - 19.6); q = (y * sy > 0) & (z > zt - .4) & (z < zt + 1.5); put(q & (abs(c - 3.4) < .62), 57); put(q & (abs(c - 3.4) < .62) & (np.floor((e + 40) / 1.3) % 2 == 0), 53); put(q & (abs(c - 1.9) < .45), 59)
            q = r & (e > 3.4) & (e < 8.8) & (a > 15.6) & (a < 23.4); put(q, 21); put(q & (abs(e - 6.1) < .45), 57)
        else:
            q = r & (abs(e - 5) < 4.4) & (a > 15.4) & (a < 23.4); put(q, 57); put(q & (np.floor((e + 40) / 1.4) % 2 == 0), 92)
            q = (y > 15.4) & (y < 22.6) & (abs(e + 9.6) < 5.4) & (z > zt - .5) & (z < zt + 5); put(q, 92); put(q & (z > zt + 4), 89); put(q & (abs(abs(e + 9.6) - 3) < .45), 57); put(q & (abs(z - zt - 3) < .4), 57)                  # hom do
            q = (y < -15.4) & (y > -23) & (abs(e + 9.6) < 4.6) & r; put(q, 21); put(q & (abs(y + 19.2) < .5), 57)
    # khop noi hai cum xich: tru treo tron va ong nhun
    r = np.hypot(f, z - 10); put((r < 5.4) & (a > 11) & (a < 22), 57); put((r < 4.2) & (a > 21) & (a < 23.4), 92); put((r < 4.2) & (a > 21) & (a < 23.4) & (z > 11.4), 89); put((r < 1.8) & (a > 23) & (a < 24.4), 57)
    for s in (-1, 1): q = seg(p, None, (-6, s * 18.6, 16.4), (6, s * 18.6, 16.4), 1.4); put(q, 55); put(q & (np.floor((f + 20) / 1.2) % 2 == 0), 59)
    # than giua, mui nghieng dai
    top = I(f, [-42, -39.6, 15, 40.4], [14, 18.4, 18.4, 9.2]); low = I(f, [-42, -37, 34, 40.4], [6.4, 3.8, 3.8, 6]); h = (f > -42) & (f < 40.4) & (a < 14) & (z > low) & (z < top); rf = h & (z > top - 1)
    put(h, 92); put(h & (z < 6), 95); put(rf, 91); put(h & (f > 39.4), 93); put(rf & (abs(f - 15) < .5), 57)
    for i, k in enumerate((20, 24.6, 29.2, 33.8)):                                     # bon hang gach giap tren mui
        for j in (-9.6, -4.8, 0, 4.8, 9.6): q = (abs(f - k) < 1.9) & (abs(y - j) < 2) & (z > top - 1) & (z < top + 1.5); put(q, 55); put(q & (z > top + .6), 52 if (i + round(j / 4.8)) % 3 else 54); put(q & (f > k + 1.3), 60)
    q = rf & (f > 36.4); put(q, 93); put(rf & (abs(f - 36.6) < .5), 88)
    for s in (-1, 1):
        k = np.hypot(f - 41.4, z - 7.6); q = (abs(y - s * 9.4) < 1) & (k > .9) & (k < 2.4); put(q, 53); put((abs(f - 40.4) < 1) & (abs(y - s * 9.4) < 2) & (abs(z - 9.6) < 1), 57)       # moc keo
        q = (f > 38.4) & (f < 41.6) & (abs(y - s * 19) < 6) & (z > 9.4) & (z < 13.6 - (f - 38.4) * .8); put(q, 21); put(q & (z > 12.8 - (f - 38.4) * .8), 19)                                 # chan bun mau phe
    q = (abs(y - 7.6) < 3.2) & (abs(f - 13) < 2.6) & (z > 18) & (z < 20.2); put(q, 93); put(q & (z > 19.4), 89); put((abs(f - 15.4) < .8) & (abs(y - 7.6) < 2.4) & (z > 18.4) & (z < 19.8), 198)          # nap lai xe
    # san sau: luoi toa nhiet, lo phan ung co nap dau phong xa, hai binh lo nam doc
    q = rf & (f < -14.6) & (f > -21) & (a < 12); put(q, 57); put(q & (np.floor((y + 40) / 1.5) % 2 == 0), 187)
    c = np.hypot(f + 31, y); t = np.degrees(np.arctan2(y, f + 31)); q = (c < 6.8) & (z > 18) & (z < 23.4); put(q, 92); put(q & (c > 5.8) & (np.floor((t + 180) / 15) % 2 == 0) & (z < 22), 57); put(q & (z > 22.4), 57); lid = q & (z > 22.4) & (c < 5.9); put(lid, 183); put(lid & (c > 1.7) & (c < 5) & ((t + 30) % 120 < 60), 57); put(lid & (c < 1), 57)
    for s in (-1, 1):
        d = np.hypot(y - s * 11.4, z - 23.6); q = (f > -44) & (f < -25) & (d < 5 - np.clip(-43 - f, 0, 1) - np.clip(f + 26, 0, 1)); put(q, 55); put(q & (z > 26.4), 52); put(q & (z < 21.4), 60); den(put, q & (f > -36.4) & (f < -30), np.floor((f + 60) / 1.6) % 2 == 0)
        for k in (-41.2, -37.6, -28.6): put((abs(f - k) < .7) & (d < 5.5), 57)
        put(q & (f > -40.4) & (f < -38.4), 21); den(put, (f < -43) & (f > -44.8) & (d < 3.4), (np.floor((y + 40) / 1.3) % 2 == 0) & (d < 2.8)); put((abs(f + 34.6) < 7) & (abs(abs(f + 34.6) - 5) < 1.1) & (abs(y - s * 11.4) < 3.6) & (z > 17.6) & (z < 20), 57)
        q = seg(p, None, (-25.6, s * 11.4, 22.4), (-19, s * 6.8, 26), 1.3); put(q, 54); put(q & (np.floor((f + 60) / 1.3) % 2 == 0), 58)                  # ong dan nhiet vao khoa nong
        q = (abs(f + 42) < 1.4) & (abs(y - s * 19) < 2.6) & (abs(z - 13.4) < 1.3); put(q, 57); put(q & (f < -42.4) & (abs(y - s * 19) < 1.9) & (abs(z - 13.4) < .8), 200)
    q = (f < -41.2) & (f > -43) & (a < 9) & (z > 7) & (z < 15); put(q, 57); put(q & (np.floor(z / 1.5) % 2 == 0), 92); put(q & (a < .6), 57)
    put((np.hypot(f + 24, y - 13.6) < .55) & (z > 18) & (z < 50), 57); put((np.hypot(f + 24, y - 13.6) < 1.2) & (z > 18) & (z < 22), 60)
    # be phao: tam de, hai tai do hinh thang co gan, o truc tron
    q = (f > -17) & (f < 10) & (a < 12.6) & (z > 18) & (z < 20.2); put(q, 93); put(q & (z > 19.4), 90); put(q & ((a > 11.6) | (f > 9) | (f < -16)), 57)
    for k in (-14.6, -5.4, 3.8, 8.4): put((np.hypot(f - k, a - 10.8) < .8) & (z > 19.4) & (z < 21), 53)
    w = I(z, [19, 28, 35], [8.6, 4.8, 3.2]); r = np.hypot(f - PV, z - GZ); q = (a > 8.6) & (a < 11.2) & (z > 19) & (((abs(f - PV) < w) & (z < GZ)) | (r < 4.9)); put(q, 56); put(q & (abs(abs(f - PV) - w + .5) < .5) & (z < 27.6), 53)
    for k in (-3.6, 0, 3.6): put((a > 10.6) & (a < 12) & (abs(f - PV - k * (29.6 - z) / 9) < .55) & (z > 20) & (z < 26.6), 57)
    put((r < 4.1) & (a > 10.6) & (a < 12.2), 57); put((r < 3.3) & (a > 11.4) & (a < 13), 55); put((r < 3.3) & (a > 11.4) & (a < 13) & (z > GZ + 1), 53); put((r < 1.4) & (a > 12.4) & (a < 13.6), 57)

def gun(put, p):
    f, y, z = p; a = abs(y); v = z - GZ; c = np.hypot(y, v); o8 = np.maximum(np.maximum(a, abs(v)), (a + abs(v)) * .735)
    def ong(f0, f1, r, mau, gan=0):
        q = (f > f0) & (f < f1) & (c < r); t, m, d = mau; put(q, m); put(q & (v > r * .45), t); put(q & (v < -r * .4), d)
        if gan: put(q & (np.floor((f - f0) / gan) % 2 == 1) & (c > r - .8), 57)
        return q
    THEP, REU = (51, 55, 60), (89, 92, 95)
    # khoa nong: khoi hop vat canh, noc mang bien sao mau phe, nap tron phia sau
    q = (f > -21) & (f < 5) & (o8 < 8.3 - np.clip(-17 - f, 0, 9) * .5); put(q, 92); put(q & (v > 6.9), 89); put(q & (v > 3) & (v <= 6.9) & (a > 5), 90); put(q & (v < -4), 95); put(q & (f > 4), 57); put(q & (abs(f + 13.4) < .45), 57)
    t = q & (v > 7.1); e = t & (f > -12.4) & (f < 2.6) & (a < 4); put(e, 21); put(e & star(-y, f + 5, 3.5), 179); put(t & (abs(a - 4.4) < .4) & (f > -13) & (f < 3), 57)
    for s in (-1, 1): e = q & (abs(f + 16.8) < 2.4) & (abs(v) < 2.6) & (y * s > 7); put(e, 57); put(e & (np.floor(z / 1.4) % 2 == 0), 91)
    ong(-26.6, -20.6, 6.2, THEP); put((f > -23) & (f < -21.6) & (c < 6.8), 57); den(put, (f > -27.8) & (f < -26) & (c < 4), (c < 3.2) & (np.floor((v + 40) / 1.3) % 2 == 0))
    # than nong: vanh dai bac thang, cuon day do nong co hai nep doc, ong giua, nong, loa giam giat
    ong(5, 12.6, 7.2, REU); put((c < 7.2) & (c > 6.2) & (abs(f - 7) < .5), 57); q = (f > 9) & (f < 11.4) & (c < 7.7); put(q, 21); put(q & (v > 3.6), 19); put((f > 11.6) & (f < 13) & (c < 7.5), 57)
    q = (f > 12.6) & (f < 29) & (c < 6.1); k = np.floor((f - 12.6) / 1.17) % 2 == 0; put(q & (c < 5), 190); put(q & k, 187); put(q & k & (v > 3.4), 186); put(q & k & (v < -3), 188); C[q & ~k & (c > 5)] = 0
    for s in (-1, 1): e = (f > 12.6) & (f < 29) & (abs(v) < 1.05) & (y * s > 3) & (a < 7); put(e, 57); put(e & (v > .3), 53)
    e = (f > 12.6) & (f < 29) & (a < 1.05) & (v < 0) & (c < 7); put(e, 57)
    ong(28.4, 34, 6.7, THEP); put((f > 28.4) & (f < 34) & (c > 5.8) & (c < 6.9) & ((abs(f - 29.2) < .5) | (abs(f - 33.2) < .5)), 57); ong(34, 37, 5.4, THEP)
    ong(37, GF - 11, 4.1, THEP); w = I(f, [GF - 11.6, GF - 9.6, GF - 1.4, GF], [4.6, 5.7, 5.7, 4.9]); q = (f > GF - 11.6) & (f < GF) & (c < w); put(q, 55); put(q & (v > 2.6), 50); put(q & (v < -2.4), 60); put(q & (abs(f - GF + 10.4) < .5), 57)
    for k in (8, 5.4, 2.8): put(q & (abs(f - GF + k) < .72) & (abs(v) < 3.2) & (a > 2.6), 62)
    put((f > GF - 2) & (f < GF) & (c < 3.4), 62)
    # ong hoi luc tren nong, ong day duoi nong, bon chan thuy luc
    d = np.hypot(y, v - 9.6); q = (f > -3) & (f < 21) & (d < 2.1); put(q, 55); put(q & (v > 10.4), 51); put(q & (f > 19), 187); put((abs(f - 20.4) < .8) & (d < 2.6), 57); put((abs(f - 16.4) < .7) & (d < 2.6), 57); put((abs(f - 16.4) < 1) & (a < 1.8) & (v > 4) & (v < 9), 57); put((abs(f - 1) < 2.6) & (a < 2.8) & (v > 6.6) & (v < 10.6), 92)
    d = np.hypot(y, v + 9); q = (f > -6) & (f < 15) & (d < 1.9); put(q, 55); put(q & (v < -9.6), 60); put(q & (f > 13), 187); put((abs(f - 9.6) < .9) & (a < 2.4) & (v < -5) & (v > -11), 57)
    for s in (-1, 1):
        for x0, x1 in ((8.6, -.6), (-16, -9.6)): q = seg(p, None, (x0, s * 9.8, 21.4), (x1, s * 9.4, 28.6), 1.55); put(q, 55); put(q & (np.hypot(f - x0, z - 21.4) > 4), 51); put(np.hypot(f - x0, z - 21.4) + abs(y - s * 9.8) * .6 < 2.1, 57)

def build(parts=('hull', 'gun')):
    global C
    p = grid(46, 59, 29, 0, 51); C = np.zeros(p[0].shape, np.uint8); put = painter(C)
    for n in parts: globals()[n](put, p)
    return paint(C), p[:2], 0.

if __name__ == '__main__':
    x = sys.argv[1] == 'xac'; nj, out = sys.argv[1 + x:3 + x]; nn = np.array(json.load(open(nj))['nn'])
    if x: emit(out, nn, 'ebsvg', *build(('hull',))); emit(out, nn, 'ebsvgtur', *build(('gun',)))
    else: emit(out, nn, 'ebsvg', *build()); print('FLH', round(6.034 * GF), 0, round(6.034 * GZ))
