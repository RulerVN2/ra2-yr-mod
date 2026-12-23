"""Apocalypse Tank (ID APOC, hinh SVAPX), tac lai tu dau theo mau V9 cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu nguyen dang V9: bon cum xich roi, thap lon co khoi phong ten lua cao phia sau in bua liem tren noc, hai nong day co vanh mau phe, hai quat may, thung tron ngang duoi xe.
Khac V9: thep o liu sam cung nha voi Rhino, Medved, Groza (V9 xam deu mot mau nen cac khoi dinh vao nhau), chi tiet co vua (gach giap, tam bat dinh, ong xa, do nghe, truc treo giua hai xich), nong ngan va day hon.
Don vi do la don vi game, f huong ra truoc. In ra diem ban (FLH).
Chay: python3 tools/make_apocalypse.py <normals.json> <thu_muc_ra>   (than va thap tach san nen make_wrecks.py dung luon hai tep nay)
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_rhino import olive, star

GY, GZ, GF = 11.8, 28.8, 55.0                                   # phao doi: lech tam, cao, dau nong
MF, MY, MZ = -1.0, 10.2, 42.6                                    # mat ong phong ten lua
PC, PF = 23.4, 21.0                                             # cum xich: tam, nua dai

def paint(C):
    """thep o liu sam hon Rhino mot bac: xe nang nhat phe Soviet"""
    C = C.copy(); m = (C >= 88) & (C <= 94); C[m] += 1; return olive(C)

def emblem(u, v, r):
    """bua liem: luoi liem la vanh khuyet mo len tren trai, can liem, bua cheo; u sang phai, v len tren"""
    u, v = u / r, v / r; d = np.hypot(u - .1, v - .12); d2 = np.hypot(u + .16, v - .26); an = np.degrees(np.arctan2(v - .12, u - .1)); q = np.zeros_like(u); L = lambda a, b, w: seg((u, v, q), None, (*a, 0), (*b, 0), w)
    s = (d < .86) & (d2 > .74) & (an > -152) & (an < 104)                                                 # luoi liem: day nhat phia duoi phai, nhon dan ve mui
    return s | L((-.56, -.46), (-.86, -.8), .12) | L((-.44, .4), (.74, -.84), .1) | L((-.76, .32), (-.34, .72), .17)

def hull():
    f, y, z = grid(50, 56, 31, 0, 27); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    for s in (-1, 1):                                                                                       # bon cum xich, moi cum ba banh lon
        g = f - s * PC; tracks(put, g, a, z, PF, (-11, 0, 11), 15, 27.6)
        for k in (-10.4, 0, 10.4): r = np.hypot(g - k, z - 4.6); w = (a > 26.4) & (a < 28.4); put(w & (r < 4.5), 57); put(w & (r < 3.6), 91); put(w & (r < 3.6) & (z > 5.8), 89); put(w & (r < 2.3), 57); put(w & (r < 1.3), 88)
        # vo cum xich: hop giap vat canh, hai tam bat dinh moi ben, mep duoi so le
        zt = I(g, [-22.4, -18, 16, 22.4], [15, 20, 20, 15.4] if s > 0 else [15.4, 20, 20, 15]); wo = 29.4 - np.clip(z - 14.6, 0, 9) * .8 - np.clip(abs(g) - 19, 0, 9) * .5; zl = np.where(abs(g + 4 * s) < 12.4, 7.6, 8.8) + np.clip(abs(g) - 18.6, 0, 9) * .9
        m = (abs(g) < 22.4) & (a > 14) & (a < wo) & (z > zl) & (z < zt); o = m & (a > wo - 1.2); r = m & (z > zt - .9); up = o & (z >= 14.6); lw = o & (z < 14.6)
        put(m, 93); put(lw, 92); put(up, 90); put(r, 90); put(o & (abs(z - 14.6) < .5), 88); put(lw & (z < zl + 1), 95); put(m & (abs(g) > 21.4), 94)
        q0 = -s * 8.4
        put((o | r) & (abs(g - q0) < .6), 57); put((o | r) & (abs(g - q0 - s * 1.1) < .5), 88)
        for k in (-18.6, -4.4, 4.4, 18.6):
            for h in (10, 13): put(lw & (np.hypot(g - k, z - h) < .7) & (abs(g - q0) > 1.4), 57)
        st = lw & (z < 9.6) & (abs(g) < 19); put(st, 56); put(st & (z > 9), 53); put(st & (np.floor((g + 40) / 5.2 % 1 * 5.2) == 0), 60)                               # dai thep sam chay doc mep duoi, chia dot
        for k in (-16.2, -1.4, 3.4, 16.2): put(up & (abs(g - k) < .4), 94)
        for k in (-19.6, 19.6): b = (abs(g - k) < 1.6) & (a > wo - .6) & (a < wo + 1.1) & (z > 11.4) & (z < 14); put(b, 57); put(b & (z > 13.2), 53)
        b = up & (abs(g + s * 14) < 3.2) & (z > 15.4) & (z < 18.2); put(b, 57); put(b & (abs(g + s * 14) < 2.6) & (z > 16) & (z < 17.7), 93 if s > 0 else 55)
        pl = (abs(g + s * 9) < 6.6) & (a > wo - .8) & (a < wo + .9) & (z > 9.8) & (z < 17.6) & (abs(g + s * 9) + abs(z - 13.6) * .9 < 8.6) if s > 0 else (abs(g - 13.6) < 4.6) & (a > wo - .8) & (a < wo + .9) & (z > 9.8) & (z < 17.6); put(pl, 56); put(pl & (z > 16.4), 51); put(pl & (z < 10.8), 60)
        for k in ((-14, -9, -4) if s > 0 else (10.4, 16.8)):
            for h in (11.8, 15.6): put(pl & (np.hypot(g - k * (1 if s > 0 else 1), z - h) < .75), 49)
        # ngoai: truoc la bien mau phe mang sao, sau la luoi tan nhiet
        c0 = s * 6; b = lw & (abs(g - c0) < 7.4) & (z > 9.7) & (z < 14)
        if s > 0: put(b, 22); put(b & (z > 12.9), 20); put(b & star(y * 0 + (g - c0), z - 11.8, 2.6), 179); put(lw & (abs(abs(g - c0) - 7.9) < .5) & (z > 9.6), 57)
        else: put(b, 57); put(b & (np.floor((g + 40) / 1.5) % 2 == 0), 90); put(b & (abs(z - 11.4) < .4), 57)
        # mat tren: gach giap ERA hai hang phia truoc, nap khoang va vach mau phe phia sau
        if s > 0:
            for i, k in enumerate((-15, -10, -5, 0, 5, 10, 15)):
                for h, w0 in ((18.2, 0), (23.2, 1)): b = (abs(g - k) < 2.05) & (abs(a - h) < 2.1) & (z > zt - 1) & (z < zt + 1.6 - np.clip(a - 23.8, 0, 9) * 1.2); put(b, 21 if (i, w0) in ((3, 0), (3, 1)) else 91); put(b & (z > zt + .6), 19 if (i, w0) in ((3, 0), (3, 1)) else 89)
        else:
            for k in (-12, -4): b = r & (abs(g - k) < 3.2) & (a > 16.4) & (a < 24); put(b, 57); put(b & (abs(g - k) < 2.6) & (a > 17) & (a < 23.4), 56); put(b & (abs(g - k) < 2.6) & (a > 17) & (a < 23.4) & (np.floor(a / 1.4) % 2 == 0), 53)
            b = r & (g > 3) & (g < 8) & (a > 15.6) & (a < 25); put(b, 21); put(b & (abs(g - 5.5) < .5), 57)
    # truc treo giua hai cum xich: tru tron, ong nhun, nap mau phe
    r = np.hypot(f, z - 10.6); put((r < 6) & (a > 12) & (a < 24), 57); put((r < 4.8) & (a > 23) & (a < 25.4), 92); put((r < 4.8) & (a > 23) & (a < 25.4) & (z > 12), 89); put((r < 2.8) & (a > 25) & (a < 26.4), 21); put((r < 1.1) & (a > 26) & (a < 27), 57)
    for s in (-1, 1): put(seg(p, None, (-7, s * 21, 17.4), (7, s * 21, 17.4), 1.5), 55); put(seg(p, None, (-7, s * 21, 17.4), (7, s * 21, 17.4), 1.5) & (np.floor((f + 20) / 1.2) % 2 == 0), 59)
    # than giua: mui chem, san phang
    top = I(f, [-46, -43, 20, 36, 46.6], [13, 17.4, 17.4, 13, 8.4]); low = I(f, [-46, -40, 38, 46.6], [7, 4, 4, 6.4]); h = (f > -46) & (f < 46.6) & (a < 14.8) & (z > low) & (z < top); rf = h & (z > top - .9)
    put(h, 92); put(h & (z < 6), 95); put(rf, 91); put(rf & (f > 20), 90); put(h & (f > 45.4), 93); put(rf & (abs(f - 20.4) < .5), 57)
    # tam giap mui dong them, nap lai xe co kinh, mat xich du phong, moc keo, den pha
    b = (f > 34.6) & (f < 45.6) & (a < 11.4 - np.clip(f - 40, 0, 9) * .4) & (z > top - .6) & (z < top + 1.5); put(b, 91); put(b & (z > top + .6), 89); put(b & (f < 35.6), 57); put(b & (abs(a - 6) < .45), 57)
    for k in (-8.4, -2.8, 2.8, 8.4): b = (abs(y - k) < 2.2) & (f > 37.6) & (f < 42.4) & (z > top + 1) & (z < top + 3); put(b, 55); put(b & (z > top + 2.1), 52); put(b & (abs(abs(f - 40) - 1.4) < .45) & (z > top + 1.9), 60)
    put((abs(f - 40) < .6) & (a < 11.4) & (z > top + 1) & (z < top + 3.1), 57)
    b = (f > 24) & (f < 32) & (a < 4.4) & (z > top - .5) & (z < top + 1.7); put(b, 93); put(b & (z > top + .8), 90); put(b & (f > 30.8), 57); put(b & (f > 31.2) & (a < 3) & (z > top + .4), 249)
    for s in (-1, 1):
        b = rf & (f > 23) & (f < 33) & (abs(y - s * 9.6) < 3.4); put(b, 21); put(b & (abs(f - 28) < .5), 57)
        l = np.hypot(y - s * 11.8, z - 14.6); b = (f > 34) & (f < 42) & (l < 2.7); put(b, 57); put(b & (z > 16), 90); put(b & (f > 41) & (l < 1.9), 181); put(b & (f > 41) & (l < 1), 32)
        k = np.hypot(f - 47, z - 8); put((k < 2) & (k > .8) & (abs(y - s * 8.6) < 1), 53)
        # xich truoc co chan bun rang luoc
        b = (f > 43) & (f < 48.4) & (abs(y - s * 21) < 6.6) & (z > 11) & (z < 16.6 - (f - 43) * .7); put(b, 56); put(b & (z > 15.6 - (f - 43) * .7), 51); put(b & (np.floor((y + 40) / 2.6) % 5 == 0), 57)
    # ban huc: luoi thep chu V day, soc mau phe, sau rang nhon chia ra truoc, hai tay thuy luc
    vb = 49.6 - a * .2; b = (f > vb - 2.6) & (f < vb) & (a < 27.6) & (z > 2.4) & (z < 11.6 - np.clip(a - 15, 0, 9) * .22); put(b, 56); put(b & (z > 10.4 - np.clip(a - 15, 0, 9) * .22), 51); put(b & (z < 3.6), 60); put(b & (f > vb - 1.1) & (np.floor((a + 3.6) / 3.6) % 2 == 0) & (z > 7) & (z < 10), 21)
    for k in (3.6, 10.8, 18, 25): u = np.clip((f - vb) / 6.2, 0, 1); q = (f > vb - 1) & (f < vb + 6.2) & (abs(a - k) < 2.7 * (1 - u)) & (abs(z - 5.4 + u * 1.6) < 2.5 * (1 - u) + .3); put(q, 54); put(q & (z > 6 - u * 1.6), 47); put(q & (z < 4 - u * 1.6), 59); put(q & (f < vb + .3), 60)
    for s in (-1, 1): e = seg(p, None, (40, s * 11.8, 9.4), (48.6, s * 11.8, 7.4), 1.7); put(e, 55); put(e & (z > 9), 51)
    # san may: hai quat lon, luoi khi, ong xa dung, thung tron ngang duoi, den hau
    for s in (-1, 1):
        k = np.hypot(f + 33.4, y - s * 7); an = np.arctan2(y - s * 7, f + 33.4); q = (k < 5.8) & (z > 16.8) & (z < 18.6); put(q, 57); put(q & (k < 4.8) & (np.cos(an * 7 + k * .5) > .15) & (z > 17.6), 53); put(q & (k < 1.5), 90); put((abs(k - 5.7) < .6) & (z > 16.8) & (z < 18.9), 88)
        c = np.hypot(f + 42.4, y - s * 12.4); q = (c < 2.4) & (z > 15) & (z < 25.4 - (f + 42.4) * -.5); put(q, 56); put(q & (abs(y - s * 12.4) < .9) & (f > -42), 52); put(q & (np.floor(z / 1.6) % 3 == 0) & (z < 23), 60); put(q & (c < 1.4) & (z > 22.6 - (f + 42.4) * -.5), 188)
        b = (abs(y - s * 21) < 2.6) & (f < -44.6) & (f > -46.8) & (abs(z - 13) < 1.4); put(b, 57); put(b & (f < -45.8) & (abs(y - s * 21) < 2) & (abs(z - 13) < .9), 200)
        for k in (3.8, 10.4):
            d = np.hypot(f + 47, z - 12.6); q = (d < 3.9) & (abs(y - s * k * 1.05) < 3.2); 
            if k == 10.4: put(q, 21); put(q & (z > 14.8), 19); put(q & (z < 10.6), 24)
            else: put(q, 92); put(q & (z > 14.8), 89); put(q & (z < 10.6), 95)
            put(q & (abs(abs(y - s * k * 1.05) - 2.7) < .5), 57)
    b = rf & (f < -21) & (f > -26.4) & (a < 12); put(b, 57); put(b & (np.floor((y + 40) / 1.5) % 2 == 0), 187); b = rf & (f < -29) & (f > -39) & (a < 1.6); put(b, 57); put(b & (np.floor(f / 1.5) % 2 == 0), 187)
    put((np.hypot(f, y) < 17) & (z > 17) & (z < 18.8), 57); put((np.hypot(f, y) < 15.6) & (z > 18) & (z < 20), 94)
    # do nghe: xeng, choong, day cap tren cum xich sau
    for s in (-1, 1): put(seg(p, None, (-40, s * 26.2, 18.8), (-20, s * 26.2, 18.8), .8), 150 if s < 0 else 54); put((abs(f + 18.6) < 2) & (abs(y - s * 26) < 1.6) & (z > 17.6) & (z < 19.6) & (s < 0), 57); put((abs(abs(f + 30) - 6) < .6) & (abs(y - s * 26) < 1.6) & (z > 17) & (z < 20), 57)
    return paint(C), (f, y), 0.

def turret():
    f, y, z = grid(27, 56, 22, 18, 58); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - 19
    # than thap: da giac duc, ma truoc vat chem, vai doc
    w = I(f, [-22, -16, 6, 19], [12, 17, 17.4, 11.4]) - np.clip(k - 7, 0, 9) * .75 - np.clip(2 - k, 0, 9) * .7; H = I(f, [-22, 4, 19], [15, 15, 9.4]); m = (f > -22) & (f < 19) & (k > 0) & (k < H) & (a < w); s_ = m & (a > w - 1.2); t = m & (k > H - 1)
    put(m, 92); put(s_, 92); put(s_ & (k > 7), 90); put(s_ & (abs(k - 7) < .5), 88); put(s_ & (k < 2.2), 95); put(t, 90); put(t & (f > 4.6), 91)
    # ma giap: tam op chong lop va gach giap
    for s in (-1, 1):
        for i, (q0, q1) in enumerate(((-3.6, 1.8), (2.6, 8), (8.8, 14.2))): b = (f > q0) & (f < q1) & (y * s > w - 1.4) & (y * s < w + 1.4) & (k > 2) & (k < 7.4); put(b, 91); put(b & (k > 6.4), 88); put(b & (k < 2.9), 95); put(b & (y * s > w + .6) & (abs(f - (q0 + q1) / 2) < .5) & (abs(k - 4.8) < 1.4), 57)
        b = (f > -14.4) & (f < -5) & (y * s > w - .8) & (y * s < w + .5) & (k > 2) & (k < 7); put(b, 22); put(b & (k > 6), 20); put(b & (abs(f + 9.7) < .5), 57)
        for i in range(4): e = seg(p, None, (4.4 - i * 2.8, s * (14.6 + i * .1), 32), (7.6 - i * 2.8, s * (17.4 + i * .1), 34.4), 1.0); put(e, 57); put(e & (z > 34), 54)                                               # ong khoi
    for q in (-1.4, 6.2): put(s_ & (abs(f - q) < .4) & (k > 7), 94)
    for s in (-1, 1): c = np.hypot(f + 1, y - s * 11); q = (c < 1.8) & (c > .8) & (z > 32) & (z < 35.4); put(q, 57)
    b = (f < -20.6) & (f > -25.6) & (a < 12.4) & (z > 21) & (z < 29.4); put(b, 93); put(b & (z > 28.4), 89); put(b & (abs(abs(y) - 4.4) < .5), 57); q = b & (f < -24.8) & (abs(abs(y) - 8.6) < 2.8) & (z > 22.6) & (z < 27.4); put(q, 57); put(q & (np.floor(z / 1.3) % 2 == 0), 91); d = np.hypot(f + 23, z - 31); q = (d < 2) & (a < 11.4); put(q, 74); put(q & (z > 32), 72); put(q & (np.floor(y * .8 + z * .4) % 5 == 0), 77); put((d < 2.3) & (abs(a - 6) < .7), 57)      # hom do va cuon bat
    # khoi phong ten lua: hop cao vat canh, noc mau phe in bua liem, hai ben bien sao, sau luoi thoat lua
    zb = 48.8; bw = 16.8 - np.clip(z - 44.4, 0, 9) * .8 - np.clip(33 - z, 0, 9) * .4; ff = MF - np.clip(z - 44, 0, 9) * .9; b = (f > -22.6 + np.clip(z - 43, 0, 9) * .5) & (f < ff) & (a < bw) & (z > 31) & (z < zb); o = b & (a > bw - 1.1)
    put(b, 92); put(o, 92); put(o & (z > 43), 89); put(b & (f > ff - 1), 93); put(b & (z > zb - 1), 88); put(o & (z < 34), 95); put(o & (abs(z - 43) < .5), 57); put(b & (f < -21.6), 93)
    q = b & (z > zb - .9) & (f > -19.6) & (f < -4) & (a < 11); put(q, 22); put(q & emblem(-y, f + 11.8, 8.4), 179); e = b & (z > zb - .9) & ~q & (f > -20.4) & (f < -3.2) & (a < 11.8); put(e, 57)
    q = o & (f > -14.6) & (f < -4.6) & (z > 35) & (z < 42.4); put(q, 22); put(q & (z > 41.4), 20); put(q & star(f + 9.6, z - 38.6, 3.5), 179); put(o & ((abs(f + 15.2) < .5) | (abs(f + 4) < .5)) & (z > 34.4) & (z < 43), 57)
    q = o & (f > -21) & (f < -16.4) & (z > 35) & (z < 42.4); put(q, 57); put(q & (np.floor(z / 1.4) % 2 == 0), 90)
    q = b & (f < -21.4) & (a < 11.4) & (z > 34.4) & (z < 42); put(q, 57); put(q & (np.floor(z / 1.5) % 2 == 0), 93); put(q & (a < .7), 92)
    for s in (-1, 1):                                                                                                                                                              # moi ben bon ong, mieng ong lo dau dan do
        fr = (f > MF - 1.4) & (f < MF + 2) & (abs(y - s * MY) < 5.9) & (abs(z - MZ + 2.8) < 6); put(fr, 56); put(fr & (z > MZ + 2.2), 51); put(fr & (z < MZ - 7.8), 60); put(fr & (abs(y) > MY + 5), 53)
        for i in (-1, 1):
            for h in (0, -5.6): c = np.hypot(y - s * MY - i * 2.8, z - MZ - h); put((f > MF - 6) & (f < MF + 2.6) & (c < 2.6), 58); put((f > MF - 5) & (f < MF + 3) & (c < 2), 62); n = (f > MF - 5) & (f < MF + 4) & (c < 1.75 * (1 - np.clip(f - MF - 1, 0, 9) / 3.4)); put(n, 201); put(n & (z > MZ + h + .5), 249)
    b = (f > -4) & (f < MF + 1) & (a < 4) & (z > 33) & (z < 45); put(b, 93); put(b & (abs(a - 3.6) < .45), 57); l = np.hypot(y, z - 41); put((f > MF) & (f < MF + 2) & (l < 2.8), 57); put((f > MF + 1) & (f < MF + 2.6) & (l < 1.9), 201); put((f > MF + 1) & (f < MF + 2.8) & (l < 1), 249)                        # kinh ngam ten lua
    put((np.hypot(f + 18.6, y - 11) < .6) & (z > 45) & (z < 57), 57); put((np.hypot(f + 18.6, y - 11) < 1.2) & (z > 45) & (z < 48.6), 60)
    # thap chi huy: vom kinh, nap, dai lien; cua nap phao thu
    c = np.hypot(f - 4.4, y + 6.4); q = (c < 5) & (z > 32) & (z < 37); put(q, 92); put(q & (c > 4) & (z > 34) & (z < 36) & (np.cos(np.arctan2(y + 6.4, f - 4.4) * 7) > -.1), 57); put(q & (z > 36), 89); put((c < 3.2) & (z > 36) & (z < 38), 90); put((c < 3.2) & (z > 37) & (z < 38) & (abs(y + 6.4) < .5), 57)
    b = (abs(f - 9) < 2.4) & (abs(y + 6.4) < 1.5) & (z > 36) & (z < 39.6); put(b, 57); put(b & (z > 38.7), 53); put(seg(p, None, (9, -6.4, 38), (22, -6.4, 38.8), .95), 57); put(seg(p, None, (10, -6.4, 38), (16, -6.4, 38.4), 1.4), 55); put((abs(f - 9) < 1.6) & (y > -5) & (y < -2.6) & (z > 36) & (z < 39.4), 73)
    c = np.hypot(f - 3, y - 6.6); q = (c < 3.8) & (z > 33) & (z < 35.4); put(q, 91); put(q & (z > 34.5), 89); put(q & (abs(c - 3.4) < .45), 57)
    b = (abs(f - 10.6) < 2.6) & (abs(y - 6.4) < 2.4) & (z > 29) & (z < 35 - np.clip(9 - f, 0, 9) * .5); put(b, 92); put(b & (z > 34 - np.clip(9 - f, 0, 9) * .5), 89); put(b & (f > 12.4), 57); put(b & (f > 12.6) & (abs(y - 6.4) < 1.6) & (z > 31.4) & (z < 33.8), 249)
    # hai phao: khoi ma phao rieng, vanh mau phe, ao nong bac thang, loa giam giat
    b = (f > 15) & (f < 22) & (a < 5) & (abs(z - 27) < 4.4); put(b, 93); put(b & (z > 30.4), 90); put(b & (f > 21) & (a < 2.4) & (abs(z - 27.4) < 1), 200); put(b & (f > 21) & (abs(z - 27.4) >= 1), 57)
    for s in (-1, 1):
        d = (y - s * GY) / .8; v = (z - GZ) / .8; c = np.hypot(d, v); r8 = np.maximum(np.maximum(abs(d), abs(v)), (abs(d) + abs(v)) * .74)
        b = (f > 9) & (f < 25) & (r8 < I(f, [9, 19, 25], [8, 8, 6.6])); put(b, 92); put(b & (v > I(f, [9, 19, 25], [8, 8, 6.6]) - 1.2), 89); put(b & (v < -4), 95); put(b & (abs(f - 19.4) < .5), 57); put(b & (f > 24), 57)
        for q in (13, 17):
            for h in (-3, 3): put(b & (abs(d * s) > 6) & (d * s > 0) & (np.hypot(f - q, v - h) < .8), 57)
        d = (y - s * GY) / .66; v = (z - GZ) / .66; c = np.hypot(d, v)      # thu mat cat nong cho gan ty le xe cua Mental Omega va M1 Abrams, giu chieu dai (docs/WORKFLOW.md)
        b = (f > 24.6) & (f < 30.4) & (c < 6.3); put(b, 21); put(b & (v > 3.8), 19); put(b & (v < -3), 24); put(b & ((abs(f - 25.4) < .6) | (abs(f - 29.8) < .6)), 57)
        b = (f > 30) & (f < 42) & (c < 5.3); put(b, 55); put(b & (v > 2.4), 51); put(b & (v < -1.8), 59); put(b & (np.floor((f - 30) / 3) % 2 == 1) & (c > 4.6), 58); put(b & (f > 41), 57)
        b = (f > 41.6) & (f < GF) & (c < 4.1); put(b, 56); put(b & (v > 1.8), 52); put(b & (v < -1.4), 60)
        w8 = I(f, [GF - 10, GF - 7.6, GF - 1.6, GF], [4.6, 6, 6, 5]); b = (f > GF - 10) & (f < GF) & (abs(d) < w8 - np.clip(abs(v) - 2, 0, 9) * .8) & (abs(v) < w8 - 1); put(b, 55); put(b & (v > w8 - 2.1), 50); put(b & (v < -3.2), 60)                       # loa giam giat to, ba khe xa hai ben
        for q in (7.2, 4.6, 2): put(b & (abs(f - GF + q) < .8) & (abs(d) > 2.8) & (abs(v) < 3.2), 62)
        put(b & (abs(f - GF + 9) < .6), 21); put((f > GF - 1.6) & (f < GF) & (c < 3), 62)
    return paint(C), (f, y), 18.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('svapx', hull()), ('svapxtur', turret())): emit(out, nn, n, C, fy, z0)
    for n, q in (('Primary', (GF, GY, GZ)), ('Secondary', (MF + 2, MY, MZ - 2.4))): print(n, *(round(6.034 * v) for v in q), sep=',')
