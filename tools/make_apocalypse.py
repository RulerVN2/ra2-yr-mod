"""Apocalypse Tank (ID APOC, hinh SVAPX), tac lai lan hai theo tranh va goi V2 cua chu mod (ban 104). Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: than dai mui doc phang phu gach giap, bon cum xich roi bon banh, chan bun soc mau phe va bien sao, hang gan huc bun duoi mui, thap boong-ke vat canh dinh tan co sao hai ma, hai khoi phong ten lua bon ong o hai suon thap,
hai nong co cuon Tesla xanh va loa xe ranh, vom chi huy kinh xanh, hop ngam va hai ang-ten, khoang tu Tesla hai ben than, hai thung dau nam ngang sau duoi.
Khac goi V2: nong ngan va thon hon (goi V2 dai gan bang than), khoi dac khong ho, thep o liu sam cung nha voi Rhino, Medved, Groza, Svarog; mang mau phe lon hon de nhan ra phe tu xa.
Don vi do la don vi game, f huong ra truoc, +y la ben trai xe. In ra diem ban (FLH). Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_apocalypse.py <normals.json> <thu_muc_ra>   (than va thap tach san nen make_wrecks.py dung luon hai tep nay)
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_rhino import olive, star

GY, GZ, GF = 7.6, 33.0, 57.0                                    # phao doi: lech tam, cao, dau nong
MF, MY, MZ = -1.6, 21.6, 35.6                                     # mat khoi phong ten lua ben suon thap, tam khoi
PC, PF = 23.4, 21.8                                             # cum xich: tam, nua dai
ZT = 24.0                                                        # chan thap
XANH = (194, 10, 196)                                           # cuon Tesla: sang, vua, chan

def paint(C):
    """thep o liu sam hon Rhino mot bac: xe nang nhat phe Soviet"""
    C = C.copy(); m = (C >= 88) & (C <= 94); C[m] += 1; return olive(C)

def tan(put, m, u, v, us, vs, r=.62):
    """hang dinh tan: dau dinh toi tren mat giap"""
    for a in us:
        for b in vs: put(m & (np.hypot(u - a, v - b) < r), 57)

def sao(put, m, u, v, r):
    """ngoi sao mau phe vien sang nhu trong tranh"""
    put(m & star(u, v, r + 2.1), 38); put(m & star(u, v, r), 19)

def cuon(put, m, u, c, r, v, buoc=2.2):
    """cuon Tesla: loi xanh sang, vong day toi chen giua"""
    k = np.floor(u / (buoc / 2)) % 2 == 0; put(m, XANH[1]); put(m & (v > r * .3), XANH[0]); put(m & (v < -r * .45), XANH[2]); put(m & k & (c > r - .9), 57)

def hull():
    f, y, z = grid(52, 53, 31, 0, 30); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    for s in (-1, 1):                                                                                       # bon cum xich, moi cum bon banh
        g = f - s * PC; e = s * g; tracks(put, g, a, z, PF, (-10.8, -3.6, 3.6, 10.8), 15, 27.8)
        le = np.clip(abs(g) - (PF - 7), 0, 9) * .78; w = (abs(g) > PF - 7) & (abs(g) < PF + 1.1) & (a > 15.4) & (a < 27.4) & (z > le - .7) & (z < 8.8) & ((z < le + 1.6) | (abs(g) > PF - 1.4)); lug = np.floor((z + abs(g) * .5) / 1.6) % 2 == 0      # guoc xich noi o hai dau cum
        put(w & lug, 50); put(w & lug & (abs(a - 21.4) < .8), 57); put(w & ~lug & (abs(g) < PF + .2), 60)
        for k in (-10.8, -3.6, 3.6, 10.8): r = np.hypot(g - k, z - 4.2); w = (a > 26.6) & (a < 28.4); put(w & (r < 3.7), 57); put(w & (r < 2.9), 91); put(w & (r < 2.9) & (z > 5.2), 89); put(w & (r < 1.8), 57); put(w & (r < .9), 88)
        # vo cum xich: tam giap bat dinh, hai goc duoi vat cheo; phia truoc chan bun doc xuong, phia sau vat ngan
        zt = I(e, [-21.4, 5, 15, 21.6], [18.6, 18.6, 17, 11.4]) if s > 0 else I(e, [-21.4, 16, 21.6], [18.6, 18.6, 14.6]); wo = 29.6 - np.clip(z - 14, 0, 9) * .5 - np.clip(e - 17, 0, 9) * .3; zl = 6.8 + np.clip(-15 - e, 0, 9) * .95 + np.clip(e - (12.6 if s > 0 else 15), 0, 9) * .95
        m = (e > -21.4) & (e < 21.6) & (a > 13) & (a < wo) & (z > zl) & (z < zt); o = m & (a > wo - 1.2); r = m & (z > zt - .95)
        put(m, 93); put(o, 92); put(o & (z >= 14), 91); put(r, 90); put(o & (abs(z - 14) < .45), 88); put(o & (z < zl + 1), 95); put(m & (e > 20.6), 92); put(r & (a > wo - 1.2), 88)
        if s > 0:
            for k in (-15.6, -.6, 10.4): put(o & (abs(e - k) < .42), 57)
            tan(put, o, e, z, (-19.6, -17.2, 1, 8.8, 12), (9.2, 12.6, 16.6)); tan(put, r, e, a, (-19, -9, 1, 8), (17, 27)); put(r & (abs(e + 4) < 7.6) & (a > 24.4) & (a < 25), 57); put(r & (abs(abs(e + 4) - 7.4) < .4) & (a > 24), 57)
            q = o & (abs(e - 4.9) < 3.7) & (z > zl + .8); put(q, 21); put(q & (z > 14), 20); sao(put, o, e - 4.9, z - 12, 3.1)                                                               # soc mau phe mang sao
            for i in range(4):                                                                              # gach giap ben suon
                for h in (8.6, 11.8, 15): q = (abs(e + 13.2 - i * 3.5) < 1.35) & (abs(z - h) < 1.3) & (a > wo - .8) & (a < wo + 1.1); put(q, 55); put(q & (z > h + .6), 51); put(q & (z < h - .8), 60)
            for k, d in ((10.8, 1.9), (16.2, 1.9)): q = (r | (m & (e > 20.6))) & (abs(e - k) < d) & (a > 14); put(q, 20); put(q & (a > 26.8), 19)                                              # hai vach mau phe tren chan bun
            q = m & (e > 19.4) & (a > 14); put(q, 21)
            for t in (-1, 1):                                                                               # hop den pha doi
                q = (abs(e - 3.6) < 2.8) & (abs(y * t - 22) < 3.4) & (z > 18) & (z < 22.2 - np.clip(3 - e, 0, 9) * .5); put(q, 92); put(q & (z > 21.2 - np.clip(3 - e, 0, 9) * .5), 89); put(q & (e > 5.4), 57)
                for h in (20.5, 23.5): d = np.hypot(y * t - h, z - 20); put(q & (e > 5.6) & (d < 1.15), 181); put(q & (e > 5.6) & (d < .55), 33)
        else:
            for k in (-15.6, -5.2, 5.2, 14.6): put(o & (abs(e - k) < .42), 57)
            tan(put, o, e, z, (-19.6, -17.2, -13.8, -7, -3.4, 3.4, 7, 13, 16.4), (9, 16.6)); put(o & (abs(e - 5.2) < 9.6) & (abs(z - 7.8) < .4), 57)
            for h in (9.8, 12.4, 15): q = (abs(e + 10.4) < 2.2) & (a > wo - .4) & (a < wo + 1.1) & (abs(z - h) < .5); put(q, 53)                                                       # bac leo
            q = o & (abs(e - 9.9) < 3.4) & (abs(z - 12.4) < 3); put(q, 57); put(q & (abs(e - 9.9) < 2.7) & (abs(z - 12.4) < 2.3), 21); q = o & (e > 16) & (z > zl + .8); put(q, 22); put(q & (z > 14), 20)
            q = r & (a > 23.4) & (abs(e - 6) < 4.6); put(q, 57); put(q & (np.floor((e + 40) / 1.4) % 2 == 0), 91)
    # truc treo giua hai cum xich
    r = np.hypot(f, z - 9.6); put((r < 5.6) & (a > 12) & (a < 23), 57); put((r < 4.4) & (a > 22) & (a < 25), 92); put((r < 4.4) & (a > 22) & (a < 25) & (z > 11), 89); put((r < 2) & (a > 24.6) & (a < 26), 57)
    for s in (-1, 1): q = seg(p, None, (-6, s * 20.5, 16), (6, s * 20.5, 16), 1.4); put(q, 55); put(q & (np.floor((f + 20) / 1.2) % 2 == 0), 59)
    # than giua: mui doc dai, san nhom len hai vai om noc cum xich
    top = I(f, [-46, -43.6, 14.6, 45.6], [17, 22.6, 22.6, 11.4]); low = I(f, [-46, -40, 38, 45.6], [7, 3.8, 3.8, 6.6]); hw = I(f, [-46, -42, 5, 15.6, 45.6], [18, 21, 21, 14.4, 13.6]) - np.clip(z - 17.4, 0, 9) * .72; hw = np.where(z < 16, np.minimum(hw, 14.6), hw)
    h = (f > -46) & (f < 45.6) & (a < hw) & (z > low) & (z < top); rf = h & (z > top - .95); o = h & (a > hw - 1.1) & (z > 17.6)
    put(h, 92); put(h & (z < 6), 95); put(rf, 91); put(o & ~rf, 92); put(o & (z > top - 1.4), 89); put(rf & (abs(f - 14.6) < .5), 57); put(h & (f > 44.6), 93); tan(put, o & ~rf, f, z, (-34, -8, 3.4), (18.8, 21.4)); tan(put, rf, f, a, (12.6, 8, 3, -2), (15.6,))
    # gach giap phan ung tren mui: bon hang sau cot
    for i, k in enumerate((20.6, 26.6, 32.6, 38.6)):
        for j in range(6): h0 = (j - 2.5) * 4.25; q = (abs(f - k) < 2.5) & (abs(y - h0) < 1.75) & (z > top - 1) & (z < top + 1.7); put(q, 55); put(q & (z > top + .8), 52 if (i * 2 + j) % 5 else 54); put(q & (f > k + 1.8), 60)
    # gan huc bun duoi mui, go thep, moc keo, cap keo vong quanh gach giap
    vb = 48.6 - np.clip(9 - z, 0, 9) * .62; q = (f > 41) & (f < vb) & (a < 13.4) & (z > 3) & (z < 9.6); put(q & (np.floor((y + 40.55) / 1.15) % 2 == 0), 55); put(q & (np.floor((y + 40.55) / 1.15) % 2 == 0) & (f > vb - 1), 51); put(q & (f < 45) & (z > 3.6), 60)
    q = (f > 43.6) & (f < 48.8) & (a < 13.8) & (z > 9.2) & (z < 11.6); put(q, 91); put(q & (z > 10.8), 88); put(q & (abs(a - 13.2) < .5), 57)
    K = [(20, 13.4, 21.6), (31, 14.3, 18), (40, 13.4, 14.8), (45.6, 9.4, 12.6), (47.4, 4, 12)]
    for s in (-1, 1):
        for u, w in zip(K, K[1:]): q = seg(p, None, (u[0], s * u[1], u[2]), (w[0], s * w[1], w[2]), .85); put(q, 53); put(q & (np.floor((f + a * .8) / 1.1) % 2 == 0), 58)
        k = np.hypot(f - 49, z - 8.4); put((abs(y - s * 10.2) < 1) & (k > .8) & (k < 2.3), 52); put((abs(f - 48.4) < 1) & (abs(y - s * 10.2) < 1.8) & (abs(z - 10) < .9), 57)
    q = seg(p, None, (47.4, -4, 12), (47.4, 4, 12), .85); put(q, 53); put(q & (np.floor((y + 40) / 1.1) % 2 == 0), 58)
    for k in (-8, 0, 8): q = (abs(f - 14) < 1.9) & (abs(y - k) < 2.2) & (z > 22) & (z < 25.2 - np.clip(14 - f, 0, 9) * .5); put(q, 93); put(q & (z > 24.4 - np.clip(14 - f, 0, 9) * .5), 89); put(q & (f > 15) & (z < 24.4) & (abs(y - k) < 1.5), 195)          # ba kinh tiem vong
    # ong khoi sau nong o hai vai, gach giap suon than
    for s in (-1, 1):
        q = (f > 6) & (f < 12.4) & (abs(y - s * 17.2) < 4) & (z > 18) & (z < 23.2); put(q, 93); put(q & (z > 22.3), 90)
        for i in (-2.5, 0, 2.5):
            for h in (19.9, 22.2): c = np.hypot(y - s * (17.2 + i), z - h); q = (f > 9) & (f < 14.6) & (c < 1.15); put(q, 55); put(q & (f > 13.6), 51); put(q & (f > 13.4) & (c < .62), 62)
        for i in range(3): q = (abs(f + 3.2 - i * 3.6) < 1.4) & (y * s > hw - 1) & (y * s < hw + 1) & (z > 18.4) & (z < 21.8); put(q, 55); put(q & (z > 21), 51); put(q & (z < 19.2), 60)
        # khoang tu Tesla: cuon xanh trong long thep
        cy, cz = s * 18.6, 23.4; c = np.hypot(y - cy, z - cz); q = (f > -27) & (f < -11) & (abs(y - cy) < 4.6) & (z > 19) & (z < 22); put(q, 57); q = (f > -25.8) & (f < -12.2) & (c < 3); cuon(put, q, f + 40, c, 3, z - cz)
        for k in (-26.4, -19, -11.6): put((abs(f - k) < .75) & (c < 4.1), 54); put((abs(f - k) < .75) & (c < 4.1) & (z > cz + 2.8), 51)
        for t in (-.2, 1.1): put(seg(p, None, (-26, cy + s * 3.7 * np.cos(t), cz + 3.7 * np.sin(t)), (-12, cy + s * 3.7 * np.cos(t), cz + 3.7 * np.sin(t)), .55), 54)
        # cuon bat va hom do
        q = seg(p, None, (-39.4, s * 18.4, 24), (-31, s * 18.4, 24), 2.9); put(q, 73); put(q & (z > 25.6), 70); put(q & (z < 22.6), 77); put(q & (abs(abs(f + 35.2) - 2.6) < .6), 57)
    # san may: luoi toa nhiet, hai quat
    q = rf & (f < -26.4) & (f > -40) & (a < 13); put(q, 57); put(q & (np.floor((y + 40) / 1.5) % 2 == 0), 92); put(q & (abs(f + 33) < .6), 57)
    # hai thung dau nam ngang sau duoi, dai mau phe
    d = np.hypot(f + 46.6, z - 20.6)
    for s in (-1, 1):
        b = y * s; q = (d < 4.6) & (b > 2.4) & (b < 18.6); put(q, 92); put(q & (z > 23.4), 89); put(q & (z < 18), 95); w = q & (abs(b - 10.5) < 3.2); put(w, 21); put(w & (z > 23.4), 19); put(w & (z < 18), 24)
        for k in (3.2, 6.6, 14.4, 17.8): w = (d < 5) & (abs(b - k) < .6); put(w, 57); put(w & (z > 24), 53)
        w = q & (b > 17.8); put(w & (d < 3.6), 93); put(w & (d < 1.2), 57); w = (abs(b - 10.5) < 4) & (f < -41) & (f > -45) & (z > 14.6) & (z < 18); put(w, 57)
        q = (abs(y - s * 21) < 2.8) & (f < -44) & (f > -46.6) & (abs(z - 12.4) < 1.5); put(q, 57); put(q & (f < -45.4) & (abs(y - s * 21) < 2.1) & (abs(z - 12.4) < .95), 201)
    q = (f < -45) & (f > -47) & (a < 11) & (z > 7.6) & (z < 15); put(q, 93); put(q & (np.floor(z / 1.5) % 2 == 0), 57)
    put((np.hypot(f, y) < 17.4) & (z > 21.8) & (z < 23.4), 57); put((np.hypot(f, y) < 16) & (z > 22.4) & (z < 24.6), 94)
    return paint(C), (f, y), 0.

def turret():
    f, y, z = grid(30, 58, 30, ZT - 1, 60); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - ZT
    # than boong-ke: luc giac keo dai, vach nghieng vao trong khi len cao, noc doc ve truoc
    w0 = I(f, [-24.6, -16.4, 3, 20.4], [11, 17.6, 18.4, 11.6]); w = w0 - np.clip(k - 3, 0, 30) * .33 - np.clip(3 - k, 0, 9) * .7; H = I(f, [-24.6, 1, 20.4], [17.6, 17.6, 11.6]); fr = 20.4 - np.clip(k - 6, 0, 30) * .34 - np.clip(3 - k, 0, 9) * .6
    m = (f > -24.6) & (f < fr) & (k > 0) & (k < H) & (a < w); o = m & (a > w - 1.25); t = m & (k > H - 1.05); g = m & (f > fr - 1.2)
    put(m, 92); put(o, 92); put(o & (k > 9), 91); put(g, 91); put(o & (k < 2.6), 95); put(t, 90); put(t & (f > 1), 91); put(t & (a > w - 1.25), 88); put(o & (abs(f - 3) < .5), 88); put(o & (abs(f + 16.4) < .5), 88); put(t & (abs(f - 1) < .4), 57)
    tan(put, o & ~t, f, k, (-22, -18.4, -14.4, 1, 5, 16.6), (4.6, 14)); tan(put, t, f, a, (-21, -14, -7, 0), (10.6,)); tan(put, t, f, a, (4.6, 11), (8.4, 3))
    for s in (-1, 1): sao(put, o & (y * s > 0) & (k > 2) & (k < H - .6), f - 7.8, k - 8.4, 3.9)                                                                       # sao hai ma
    q = (abs(f - fr + .2) < 1.2) & (a < 2.4) & (k > 6) & (k < 10.4); put(q, 57); put(q & (f > fr) & (a < 1.5) & (k > 7) & (k < 9.4), 195)                                       # kinh ngam giua hai nong
    # duoi thap: hom do va lan can
    q = (f < -23.6) & (f > -28.6) & (a < 10.4) & (k > 4.4) & (k < 12.6); put(q, 92); put(q & (k > 11.6), 89); put(q & (abs(a - 3.6) < .45), 57); w = q & (f < -27.6) & (a > 4.6) & (a < 9.6) & (k > 5.6) & (k < 11); put(w, 21); put(w & (k > 9.8), 20)
    for s in (-1, 1):
        put(seg(p, None, (-22.6, s * 11.2, ZT + 20), (-6, s * 11.8, ZT + 20), .6), 53)
        for x in (-22, -14, -6.4): put(seg(p, None, (x, s * 11.4, ZT + 16.6), (x, s * 11.6, ZT + 20), .6), 54)
    put(seg(p, None, (-22.6, -11.2, ZT + 20), (-22.6, 11.2, ZT + 20), .6), 53)
    # hai khoi phong ten lua ben suon: hop bat giac, hai dai thep, soc mau phe, bon ong lo dau dan do
    for s in (-1, 1):
        u, v = abs(y * s - MY), z - MZ; r8 = np.maximum(np.maximum(u, abs(v)), (u + abs(v)) * .72); q = (f > -22.6) & (f < MF) & (r8 < 6.2 - np.clip(-20.4 - f, 0, 9) * .6) & (y * s > 0); put(q, 92); put(q & (v > 4.9), 89); put(q & (v < -3), 95); put(q & (f < -21.6), 93)
        w = q & (abs(f + 12.2) < 2.9); put(w, 21); put(w & (v > 3), 19); put(w & (v < -3), 24)
        for x in (-16.4, -8): w = (abs(f - x) < .9) & (r8 < 6.8) & (y * s > 0); put(w, 56); put(w & (v > 5), 52)
        w = q & (f > MF - 1.4); put(w, 56); put(w & (r8 > 5.2), 51); put(w & (r8 < 5.1), 58)
        for i in (-2.5, 2.5):
            for h in (-2.5, 2.5): c = np.hypot(y * s - MY - i, v - h); put((f > MF - 5) & (f < MF + .2) & (c < 2), 62); n = (f > MF - 5) & (f < MF + 2.6) & (c < 1.75 * np.sqrt(np.clip(1 - np.clip(f - MF, 0, 9) / 2.6, 0, 1))); put(n, 202); put(n & (v > h + .5), 201)
        q = (abs(f + 12) < 6) & (abs(v) < 2.6) & (y * s > 11) & (y * s < 16.4); put(q, 57)                                                                                       # tay deo
        put(np.hypot(f + 20.4, y - s * 9.4) + np.clip(ZT + 15 - z, 0, 99) * 9 + np.clip(z - 58.6, 0, 99) * 9 < .62, 57); put(np.hypot(f + 20.4, y - s * 9.4) + np.clip(ZT + 15 - z, 0, 99) * 9 + np.clip(z - 45.6, 0, 99) * 9 < 1.4, 60)       # ang-ten
        q = (abs(f - 6.4) < 2) & (abs(y - s * 5.4) < 2) & (z > ZT + 13) & (z < ZT + 19 - np.clip(6.4 - f, 0, 9) * .5); put(q, 93); put(q & (z > ZT + 18 - np.clip(6.4 - f, 0, 9) * .5), 89); put(q & (f > 7.6) & (abs(y - s * 5.4) < 1.4) & (z < ZT + 18), 195)                # kinh tiem vong
    # vom chi huy kinh xanh, nap tron, hop ngam tren cot
    c = np.hypot(f + 3.4, y + 5.6); q = (c < 5.4) & (z > ZT + 16) & (z < ZT + 21); put(q, 92); w = q & (c > 4.2) & (z > ZT + 18) & (z < ZT + 20); put(w, 57); put(w & (np.cos(np.arctan2(y + 5.6, f + 3.4) * 7) > .1), 195); put(q & (z > ZT + 20.1), 89); q = (c < 3.6) & (z > ZT + 20) & (z < ZT + 22); put(q, 91); put(q & (abs(y + 5.6) < .5), 57); put(q & (c > 2.8), 88)
    c = np.hypot(f + 6, y - 5.8); q = (c < 4.6) & (z > ZT + 17) & (z < ZT + 18.9); put(q, 91); put(q & (abs(c - 4) < .5), 57); put(q & (abs(y - 5.8) < .5) & (c < 4), 57)
    put((np.hypot(f + 15.4, y + 1) < 1.8) & (z > ZT + 17) & (z < ZT + 23), 57); q = (abs(f + 15.4) < 2.8) & (abs(y + 1) < 4.4) & (z > ZT + 22) & (z < ZT + 27.4); put(q, 55); put(q & (z > ZT + 26.4), 51); put(q & (f > -13.6), 57); put(q & (f > -13.4) & (abs(abs(y + 1) - 2.1) < 1.4) & (abs(z - ZT - 24.6) < 1.4), 195)
    # hai phao: goi cau tron, cuon Tesla xanh giua hai dai thep, nong thon, loa xe ranh
    for s in (-1, 1):
        d, v = y - s * GY, z - GZ; c = np.hypot(d, v); b = np.sqrt(((f - 17.4) / 1.1)**2 + d * d + v * v); q = (f > 12) & (b < 5.8); put(q, 92); put(q & (v > 3.6), 89); put(q & (v < -3.4), 95)
        def ong(f0, f1, r, mau, vien=0):
            q = (f > f0) & (f < f1) & (c < r); put(q, mau[1]); put(q & (v > r * .42), mau[0]); put(q & (v < -r * .42), mau[2])
            if vien: put(q & ((f < f0 + .9) | (f > f1 - .9)), 57)
        ong(20, 25.4, 4.7, (89, 92, 95), 1); q = (f > 25) & (f < 36.4) & (c < 3.9); cuon(put, q, f, c, 3.9, v); ong(36, 39, 4.1, (51, 55, 60), 1); ong(39, 49, 2.8, (51, 55, 60)); ong(43.4, 45, 3.3, (52, 56, 60))
        w8 = I(f, [GF - 10.4, GF - 8.6, GF - 1, GF], [3, 4.2, 4.2, 3.5]); q = (f > GF - 10.4) & (f < GF) & (abs(d) < w8 - np.clip(abs(v) - 1.8, 0, 9) * .7) & (abs(v) < w8 - .5); put(q, 55); put(q & (v > w8 - 1.6), 50); put(q & (v < -2.3), 60)
        for x in (7.4, 5, 2.6): put(q & (abs(f - GF + x) < .75) & (abs(v) < 2.2), 62)
        put((f > GF - 1.8) & (f < GF) & (c < 2.4), 62)
    return paint(C), (f, y), ZT - 1

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('svapx', hull()), ('svapxtur', turret())): emit(out, nn, n, C, fy, z0)
    for n, q in (('Primary', (GF, GY, GZ)), ('Secondary', (MF + 2, MY, MZ))): print(n, *(round(6.034 * v) for v in q), sep=',')
