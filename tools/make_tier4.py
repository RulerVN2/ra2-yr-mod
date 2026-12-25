"""Hai xe cap 4 cua ban 144, dung lai theo tranh cua chu mod, khong dung khoi cua game goc hay cua mod nao:
Atomgrad (EBATG / EBATGA, Eastern Bastion)  bon cum xich, vo giap co sao va soc mau phe, gian bon ten lua hat nhan tren gia nang; ebatgtur nam thap (ban dat), ebatgatur dung cao (phong khong)
Caldera  (LTCLD, Latin Union)               phao napalm tam xa: than xich thap, khien phao cat goc, nong dai co loa giam giat, hai thung napalm sau khoa nong
Don vi do la don vi game, f huong ra truoc, tam thap trung tam xe. Dua qua tools/blender/to_khoi.py roi moi chep vao assets/. In ra diem ban (FLH).
Chay: python3 tools/make_tier4.py <normals.json> <thu_muc_ra>
"""
import json, struct, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_apocalypse import paint
from make_rhino import star
from polish_abrams import load, save

# ================================================================ Atomgrad
PV, HZ, L0, L1 = -15., 24.2, -9., 24.                                  # truc nang gian: vi tri, do cao; duoi va mieng ong doc truc
GOC = {'ebatg': 9., 'ebatga': 50.}
ONG = [(y, w) for w in (11.4, 1.6) for y in (-5.7, 5.7)]                # bon ong, hang tren truoc
RO = 4.6                                                               # ban kinh ong
XANH = (173, 174, 175)                                                 # xanh phong xa, nhu make_strazh.py: so cao hon ma duoi den cua game lai sang hon

def wheel(put, f, a, z, k, w1, r0=3.4):
    r = np.hypot(f - k, z - 4.5); w = (a > w1 - 1) & (a < w1 + .6); put(w & (r < r0 + .9), 57); put(w & (r < r0), 91); put(w & (r < r0) & (z > 5.6), 89); put(w & (r < r0 - 1.3), 57); put(w & (r < 1.1), 88)

def hull_a():
    f, y, z = p = grid(42, 42, 25.4, 0, 40); C = np.zeros(f.shape, np.uint8); put = painter(C); a = abs(y)
    for s in (-1, 1):                                                    # hai cum xich moi ben, khe ho giua xe
        g = f - s * 19.6; tracks(put, g, a, z, 18.8, (-9.4, 0, 9.4), 13.4, 22.4)
        for k in (-9.4, 0, 9.4): wheel(put, g, a, z, k, 22.4)
        e = s * g; wo = 24.4 - np.clip(z - 13.4, 0, 9) * .75 - np.clip(e - 13, 0, 9) * .5; zl = 7.2 + np.clip(abs(g) - 12.4, 0, 9) * .85; zt = I(e, [-19.4, 12, 19.4], [18., 18., 13.6])
        m = (abs(g) < 18.8) & (a > 12.4) & (a < wo) & (z > zl) & (z < zt); o = m & (a > wo - 1.2); rf = m & (z > zt - 1); put(m, 93); put(o, 94); put(o & (z > 13.4), 93); put(rf, 90); put(o & (abs(z - 13.4) < .5), 88); put(o & (z < zl + .9), 95); put(o & (abs(g) > 17.8), 57)
        for k in (-6.4, 6.6): put(o & (abs(e - k) < .45), 57)
        for k in (-16.4, -8, -4.8, 5, 8.2, 16):
            for h in (9.6, 12.): put(o & (np.hypot(e - k, z - h) < .6), 57)
        if s > 0:                                                         # cum truoc: soc mau phe cheo, sao tren tam giua
            b = o & (e + (z - 12) * .8 > 9.6) & (e + (z - 12) * .8 < 14); put(b, 21); put(b & (z > 13.4), 19); q = o & (abs(e - .1) < 4.6) & (z > 8.) & (z < 16.8); put(q, 94); put(q & star(e - .1, z - 12.2, 4.), 20)
        else:                                                             # cum sau: luoi hut gio, cua kho, vach mau phe o duoi xe
            q = o & (abs(e - 1.) < 4.4) & (abs(z - 11.4) < 2.8); put(q, 57); put(q & (np.floor((z + 20) / 1.4) % 2 == 0), 91); q = o & (e > 11) & (e < 15.6) & (z > zl + .8); put(q, 22); put(q & (z > 13.4), 20); q = o & (abs(e + 11.4) < 3.4) & (abs(z - 11.4) < 2.4); put(q, 93); put(q & ((abs(e + 11.4) > 2.8) | (abs(z - 11.4) > 1.9)), 57); put(q & (abs(e + 9.8) < .5) & (abs(z - 11.4) < .9), 53)
        for q0 in (-1, 1): put(rf & (abs(e - 1 - 9.4 * q0) < .45), 57)
    r = np.hypot(f, z - 9.6); put((r < 4.2) & (a > 11) & (a < 21.6), 57); put((r < 3.2) & (a > 20.6) & (a < 22.4), 92); put((r < 1.6) & (a > 21.6) & (a < 23), 57)
    # than giua, mui nghieng lat gach giap
    top = I(f, [-41, -38.4, 14, 40], [13.4, 18.6, 18.6, 9.6]); low = I(f, [-41, -36, 33, 40], [6.6, 3.8, 3.8, 6.2]); h = (f > -41) & (f < 40) & (a < 13.6) & (z > low) & (z < top); rf = h & (z > top - 1); put(h, 92); put(h & (z < 6), 95); put(rf, 91); put(h & (f > 39), 93); put(rf & (abs(f - 14) < .5), 57)
    for i, k in enumerate((18.6, 23, 27.4, 31.8)):
        for j in (-9.6, -4.8, 0, 4.8, 9.6): q = (abs(f - k) < 1.8) & (abs(y - j) < 2) & (z > top - 1) & (z < top + 1.4); put(q, 55); put(q & (z > top + .5), 52 if (i + round(j / 4.8)) % 3 else 54); put(q & (f > k + 1.2), 60)
    for s in (-1, 1):
        q = (f > 34) & (f < 38.6) & (abs(y - s * 16.6) < 3.4) & (z > 10.6) & (z < 17.4); put(q, 57); put(q & (z > 16.4), 89)                                                                  # cum den pha
        for h in (15., 18.2): d = np.hypot(y - s * h, z - 14.2); put(q & (f > 37.6) & (d < 1.3), 181); put(q & (f > 37.6) & (d < .6), 32)
        k = np.hypot(f - 40.6, z - 7.6); put((abs(y - s * 8.6) < 1) & (k > .9) & (k < 2.3), 53); put((abs(f - 39.8) < 1) & (abs(y - s * 8.6) < 1.9) & (abs(z - 9.4) < .9), 57)
    q = (f > 38.4) & (f < 41) & (a < 6) & (z > 6.8) & (z < 9.2); put(q, 21); put(q & (z > 8.4), 19)
    q = (abs(y - 7.) < 3) & (abs(f - 11) < 2.6) & (z > 18) & (z < 20.2); put(q, 93); put(q & (z > 19.4), 89); put((abs(f - 13.4) < .8) & (abs(y - 7.) < 2.3) & (z > 18.4) & (z < 19.8), 198)
    c = np.hypot((f - 11) / 1.3, y + 6.8); put((abs(c - 2.8) < .6) & (z > 18) & (z < 20), 57); put((abs(c - 1.4) < .45) & (z > 18) & (z < 19.8), 53)                                                # cuon day cap
    # mam quay va san sau: thung dong vi co hai dai xanh, ong xa doi, hop do
    r = np.hypot(f + 4, y); put((r < 13) & (z > 18) & (z < 19.8), 57); put((r < 12.2) & (r > 10.8) & (z > 19.2) & (z < 20.2), 55)
    d = np.hypot(f + 33.4, z - 21.2); v = a; q = (d < 4.2) & (v < 11.6 - np.clip(d - 3.2, 0, 1)); put(q, 55); put(q & (z > 23.2), 52); put(q & (z < 19.4), 59); put(q & (v > 10.8), 57); e = q & (v > 3.4) & (v < 6.8); put(e, XANH[1]); put(e & (z > 23.2), XANH[0]); put(e & (z < 19.6), XANH[2]); put(q & (v < 1.6), 21)
    for k in (2.6, 7.6): put((d < 4.7) & (abs(v - k) < .55), 57)
    for s in (-1, 1):
        for k in (-26.8, -23.4): c = np.hypot(f - k, y - s * 15.6); q = (c < 1.5) & (z > 17) & (z < 24.6 - (k + 26.8) * .3); put(q, 55); put(q & (f > k + .3), 52); put(q & (z > 23.4 - (k + 26.8) * .3), 57); put((c < .8) & (z > 23) & (z < 26), 0 * 57 + 57)
        q = (abs(f + 34) < 3.6) & (abs(y - s * 17.4) < 3) & (z > 17) & (z < 20.6); put(q, 92); put(q & (z > 19.6), 89); put(q & (abs(f + 34) < .5), 57)
        q = (abs(f + 41) < 1.1) & (abs(y - s * 10) < 2.2) & (abs(z - 11.4) < 1.1); put(q, 57); put(q & (f < -41.4) & (abs(y - s * 10) < 1.6) & (abs(z - 11.4) < .7), 200)
    q = (f < -40.4) & (f > -42) & (a < 6.6) & (z > 6.6) & (z < 14); put(q, 57); put(q & (np.floor(z / 1.5) % 2 == 0), 92)
    return paint(C), p[:2], 0.

def tower_a(goc):
    f, y, z = p = grid(32, 36, 16.4, 17, 68); C = np.zeros(f.shape, np.uint8); put = painter(C); a = abs(y); t = np.radians(goc); u = (f - PV) * np.cos(t) + (z - HZ) * np.sin(t); w = -(f - PV) * np.sin(t) + (z - HZ) * np.cos(t); up = goc > 30
    # san xoay, hai tai do sau, kich thuy luc cheo chu X
    q = (f > -22) & (f < 10 - np.clip(a - 7, 0, 9) * .8) & (a < 11.4) & (z > 18) & (z < 21); put(q, 95); put(q & (z > 20), 91); put(q & (z < 19), 57); put(q & (a > 10.4) & (z > 20), 88)
    r = np.hypot(f - PV, z - HZ + 1); q = (a > 7.2) & (a < 10.2) & (z > 19) & (((abs(f - PV) < I(z, [19, 24], [6, 3.4])) & (z < HZ - 1)) | (r < 3.4)); put(q, 56); put((r < 2.3) & (a > 9.6) & (a < 11.6), 53); put((r < 1.2) & (a > 11) & (a < 12.2), 57)
    J = 15. if up else 13.; jx = lambda k, h: (PV + k * np.cos(t) - h * np.sin(t), HZ + k * np.sin(t) + h * np.cos(t)); bx_, bz_ = jx(J, -2.6)
    for s in (-1, 1):
        A, B = (5.4, s * 8.2, 20.6), (bx_, s * 8.2, bz_); M = tuple(.5 * i + .5 * j for i, j in zip(A, B)); put(seg(p, None, A, B, .95), 51); q = seg(p, None, A, M, 1.7); put(q, 57); put(q & (z > (A[2] + M[2]) / 2 + 1), 54)
        if not up: q = seg(p, None, (-9, s * 9.4, 20.4), (jx(17, -2.4)[0], s * 9.4, jx(17, -2.4)[1]), 1.05); put(q, 55); q = seg(p, None, (4, s * 9.4, 20.4), (jx(5, -2.4)[0], s * 9.4, jx(5, -2.4)[1]), 1.05); put(q, 53)
        else: q = seg(p, None, (-6, s * 5., 20.4), (jx(6, -2.4)[0], s * 5., jx(6, -2.4)[1]), 1.2); put(q, 55)
    # hop gian: hai khoi ong bat giac ghep doi, gan doc, nap sau
    o8 = np.minimum.reduce([np.maximum.reduce([abs(y - q0), abs(w - w0), (abs(y - q0) + abs(w - w0)) * .735]) for q0, w0 in ONG]); b = (u > L0) & (u < L1) & ((o8 < 5.5) | ((a < 5.4) & (w > -3.4) & (w < 16.4))); sd = b & (a > 10.2); tp = b & (w > 15.8); bt = b & (w < -2.8)
    put(b, 93); put(sd, 94); put(b & (a > 8.4) & (w > 13), 91); put(tp, 90); put(bt, 95); put(sd & (w > 11.4), 92); put(sd & (abs(w - 6.5) < 1), 57)
    for k in (-3.6, 3.4, 10.4): q = (u > k - 1.) & (u < k + 1.) & ((o8 < 6.2) | ((a < 6) & (w > -4) & (w < 17.1))); put(q, 56); put(q & (w > 15.8), 53); put(q & (w < 0), 59)
    q = b & (u > 15.4) & (u < 19.8) & ~bt; put(q, 22); put(q & (w > 13), 20); put(q & (w < 3), 24)                                                                     # dai mau phe gan mieng
    for h in (13.2, 9.6, 3.4, -.4): q = sd & (u > 12) & (u < 14.8) & (abs(w - h) < .8); put(q, XANH[0])
    q = tp & (a < 4.) & (u > 5.2) & (u < 8.6); put(q, 57); put(q & (np.floor((y + 40) / 1.4) % 2 == 0), XANH[1])
    q = tp & (u > -2.4) & (u < 2.2) & (a < 7); put(q, 92); put(q & ((a > 6.2) | (abs(u) > 1.8)), 57)
    rim = (u > L1 - 1.8) & (u < L1 + .9) & (o8 < 6.); put(rim, 57); put(rim & (u > L1), 55); put(rim & (u > L1) & (w > 13.6), 52)
    for q0, w0 in ONG:
        c = np.hypot(y - q0, w - w0); C[(u > L1 - 3) & (c < RO)] = 0; put((u > L1 - 4) & (u < L1 - 3) & (c < RO), 62); v = u - (L1 - 3)
        g = (v > -.5) & (v < 10.4) & (c < 3.7 * np.sqrt(np.clip((10.6 - v) / 6.6, 0, 1))); put(g, 56); put(g & (w > w0 + 1.1), 53); put(g & (w < w0 - 1.6), 59); put(g & (abs(v - 4.6) < .6), 21); put(g & (v > 8.6), 60)                       # dau dan toi mau, vong mau phe
        put((u < L0 + .4) & (u > L0 - 1.2) & (c < 3.6), 57); put((u < L0 - .4) & (u > L0 - 1.2) & (c < 2.2), 62)
    # radar tim muc tieu tren lung gian: cot thap, chao huong ra truoc
    F0, Z0_ = jx(-4.6, 17); put((np.hypot(f - F0, y + 2.4) < .9) & (z > Z0_ - 2) & (z < Z0_ + 5), 57); r = np.hypot(y + 2.4, z - Z0_ - 6.4); q = (abs(f - F0 - 1.4 - r * r * .05) < .8) & (r < 4.); put(q, 54); put(q & (r > 3.1), 51); put((abs(f - F0 - 3) < 1.6) & (r < .6), 57); put((abs(f - F0) < 1.4) & (abs(y + 2.4) < 1.6) & (abs(z - Z0_ - 5.6) < 1.4), 57)
    return paint(C), p[:2], 17.

def flh_a(n):
    t = np.radians(GOC[n]); return [(round(TL * 6.034 * (PV + (L1 + 6) * np.cos(t) - w * np.sin(t))), round(TL * 6.034 * y), round(TL * 6.034 * (HZ + (L1 + 6) * np.sin(t) + w * np.cos(t)))) for y, w in ONG]

# ================================================================ Caldera
CV, CZ, CG, CL = -5., 27.6, 7., 52.                                     # truc nong: vi tri, do cao; goc nang; dau loa doc truc
CAM = (186, 188, 190)
TL = 1.1                                                               # phong ca hai xe cho xung voi Apocalypse

def loang(f, y, z, k=0.):
    """mang ran ri nau tren nen o-liu"""
    q = np.sin(f * .21 + 1.7 * np.sin(y * .13 + z * .1 + k) + k) + np.sin(y * .27 - f * .11 + z * .23 + 2 * k); return q > .72, q < -1.05

def hull_c():
    f, y, z = p = grid(40, 40, 23.4, 0, 48); C = np.zeros(f.shape, np.uint8); put = painter(C); a = abs(y); T = (-25, -15, -5, 5, 15, 25); nau, toi = loang(f, y, z)
    tracks(put, f, a, z, 35.4, T, 12.6, 20.8)
    for k in T: wheel(put, f, a, z, k, 20.8, 3.7)
    for k in (-20, 0, 20): r = np.hypot(f - k, z - 9.4); put((a > 19.6) & (a < 21) & (r < 1.5), 55)                                                          # banh do xich
    top = I(f, [-36.4, -34.4, 15, 35.4], [12.6, 16.2, 16.2, 8.8]); low = I(f, [-36.4, -31, 29, 35.4], [6.6, 3.6, 3.6, 6.2]); h = (f > -36.4) & (f < 35.4) & (a < 13) & (z > low) & (z < top); rf = h & (z > top - 1); put(h, 92); put(h & (z < 6), 95); put(rf, 90); put(rf & nau, 154); put(rf & toi, 93); put(rf & (abs(f - 15) < .5), 57)
    # chan bun va san che xich, mep truoc cong xuong mau phe
    zf = I(f, [-36.4, -33, 27, 35.8], [9.4, 11.6, 11.6, 8.]); q = (f > -36.4) & (f < 35.8) & (a > 12.4) & (a < 22.2) & (z > zf) & (z < zf + 1.9); put(q, 91); put(q & nau, 154); put(q & toi, 93); put(q & (a > 21.2), 93); put(q & (z > zf + 1) & (a > 21.2), 88)
    for s in (-1, 1): e = q & (f > 28.4) & (y * s > 13); put(e, 22); put(e & (z > zf + 1), 20); put(e & (abs(f - 28.8) < .5), 57); e = q & (f < -30.6) & (y * s > 13); put(e, 22); put(e & (z > zf + 1), 20)
    m = (f > -33.4) & (f < 14) & (a < 16.6 - np.clip(z - 13.4, 0, 9) * .7) & (z > 13) & (z < 16.2); put(m, 92); put(m & (z > 15.2), 90); put(m & (z > 15.2) & nau, 154); put(m & (z > 15.2) & toi, 93); put(m & (a > 15.6 - np.clip(z - 13.4, 0, 9) * .7), 91)
    # hop do, thung dan, bao cat cuon tren chan bun
    for s in (-1, 1):
        for i, (k, n) in enumerate(((20.4, 3.6), (11.6, 3.8), (2.4, 4), (-8, 4.6), (-18.6, 4.4), (-27.4, 3))):
            if i in (1, 4) if s > 0 else i in (2, 5): q = np.hypot((abs(y * s - 18.4)) * .9, z - 15) < 2.3; q &= abs(f - k) < n; put(q, 153); put(q & (z > 16), 151); put(q & (abs(abs(f - k) - 1.8) < .45), 57)                # bat cuon
            else: q = (abs(f - k) < n) & (abs(y * s - 18.4) < 2.7) & (z > 13) & (z < 16.6); put(q, 92 if i % 2 else 93); put(q & (z > 15.7), 89); put(q & (abs(z - 14.8) < .4), 57); put(q & (y * s > 20.4) & (abs(f - k) < .9) & (z < 15), 53)
    # mui: hai nap lai, den pha co khung, moc keo, xich du phong
    for j, c in ((6., 93), (-6., 93)): zt = I(f, [15, 35.4], [16.2, 8.8]); q = (abs(y - j) < 3.2) & (abs(f - 20) < 2.8) & (z > zt - 1) & (z < zt + 1.4); put(q, c); put(q & (z > zt + .5), 89); put((abs(f - 22.6) < .7) & (abs(y - j) < 2) & (z > zt) & (z < zt + 1.2), 198)
    for s in (-1, 1):
        zt = I(f, [15, 35.4], [16.2, 8.8]); q = (f > 27) & (f < 30.6) & (abs(y - s * 9.6) < 2) & (z > zt - 1) & (z < 16.4); put(q, 57); d = np.hypot(y - s * 9.6, z - 14.2); put(q & (f > 29.7) & (d < 1.6), 181); put(q & (f > 29.7) & (d < .8), 32); put(q & (z > 15.6), 89)
        k = np.hypot(f - 36.2, z - 7.6); put((abs(y - s * 7.6) < 1) & (k > .8) & (k < 2.2), 53)
        q = (abs(f + 36.2) < 1.1) & (abs(y - s * 9.6) < 1.8) & (abs(z - 11) < 1); put(q, 57); put(q & (f < -36.6) & (abs(y - s * 9.6) < 1.2) & (abs(z - 11) < .6), 200)
        c = np.hypot(y - s * 15, z - 15.4); q = (f > -38) & (f < -30.6) & (c < 1.7); put(q, 55); put(q & (z > 16), 52); put((f < -37) & (c < 1.1), 62)
    q = (f > 34.4) & (f < 36.8) & (a < 5) & (z > 6.6) & (z < 9.2); put(q, 57); put(q & (f > 36) & (np.floor((y + 40) / 1.7) % 2 == 0), 54)
    q = rf & (f < -22) & (f > -29) & (a < 11); put(q, 57); put(q & (np.floor((y + 40) / 1.5) % 2 == 0), 93)
    q = (f < -35.6) & (f > -37.4) & (a < 6.4) & (z > 6.4) & (z < 12.8); put(q, 57); put(q & (np.floor(z / 1.5) % 2 == 0), 92)
    r = np.hypot(f, y); put((r < 12.4) & (z > 15.4) & (z < 17), 57); put((r < 11.6) & (r > 10.2) & (z > 16.4) & (z < 17.2), 55); put((np.hypot(f + 22, y - 12.4) < .5) & (z > 15) & (z < 46), 57); put((np.hypot(f + 22, y - 12.4) < 1.1) & (z > 15) & (z < 19), 60)
    return paint(C), p[:2], 0.

def tower_c():
    f, y, z = p = grid(32, 52, 17.4, 16, 46); C = np.zeros(f.shape, np.uint8); put = painter(C); a = abs(y); t = np.radians(CG); u = (f - CV) * np.cos(t) + (z - CZ) * np.sin(t); w = -(f - CV) * np.sin(t) + (z - CZ) * np.cos(t); c = np.hypot(y, w); nau, toi = loang(f, y, z, 1.3)
    # san xoay hai ben co be nguoi, hai tai do phao
    top = 19.4; q = (f > -24) & (f < 11 - np.clip(a - 6, 0, 9) * .7) & (a < 12.6 - np.clip(-18 - f, 0, 9) * .5) & (z > 16.6) & (z < top); put(q, 94); put(q & (z > top - 1), 91); put(q & (z > top - 1) & nau, 154); put(q & (z < 17.6), 57)
    r = np.hypot(f - CV, z - CZ); q = (a > 5.) & (a < 7.6) & (z > 18) & (((abs(f - CV) < I(z, [18, 26], [7, 3.6])) & (z < CZ)) | (r < 3.8)); put(q, 92); put(q & (a > 6.8) & (abs(f - CV) < I(z, [18, 26], [5.4, 2.2])), 93); put((r < 2.5) & (a > 7) & (a < 8.6), 57); put((r < 1.3) & (a > 8) & (a < 9.2), 53)
    # khien phao: hai tam nghieng hai ben, mep vat, khe ngam ben trai
    x0 = 3.4 - np.clip(a - 7, 0, 9) * .55 - (z - 19) * .16; q = (abs(f - x0) < 1.05) & (a > 3.6) & (a < 13.8 - np.clip(z - 31, 0, 9) * .7) & (z > 18.4) & (z < 37.4 - np.clip(a - 9.4, 0, 9) * .9); put(q, 95); put(q & nau, 157); put(q & toi, 58)
    put(q & (z > 36.2 - np.clip(a - 9.4, 0, 9) * .9), 91); put(q & (a > 12.8 - np.clip(z - 31, 0, 9) * .7), 92); put(q & (a < 4.6), 57); put(q & (abs(y - 9.) < 1.5) & (abs(z - 32.6) < 1.2), 57); put(q & (abs(y - 9.) < .9) & (abs(z - 32.6) < .7), 198)
    e = q & (a > 6) & (a < 12.4) & (z > 21) & (z < 25.4); put(e, 22); put(e & (z > 24.4), 20)
    for j in (6.4, 11.4):
        for h in (20., 28.4, 34.2): put(q & (np.hypot(a - j, z - h) < .7), 57)
    q = (abs(f - x0 + 1.6) < .8) & (abs(a - 9.) < .7) & (z > 19) & (z < 34); put(q, 57)                                                                          # gan sau khien
    def ong(u0, u1, r, mau, gan=0):
        q = (u > u0) & (u < u1) & (c < r); T, M, D = mau; put(q, M); put(q & (w > r * .45), T); put(q & (w < -r * .4), D)
        if gan: put(q & (np.floor((u - u0) / gan) % 2 == 1) & (c > r - .8), 57)
    REU, THEP = (89, 91, 95), (51, 55, 60)
    q = (u > -11) & (u < 4) & (a < 4.2) & (abs(w) < 4.4); put(q, 92); put(q & (w > 3.4), 89); put(q & (w < -3), 95); put(q & (u < -10), 57); put((u < -10.6) & (u > -12.2) & (c < 2.8), 55); put(q & (abs(u + 4) < .5), 57)                               # khoa nong
    ong(4, 17, 3.3, REU); put((u > 6) & (u < 15.6) & (c < 3.4) & (np.floor((u + 40) / 1.6) % 2 == 0) & (abs(w) < 1.3), 57); ong(16.4, 18.4, 3.7, THEP); ong(18.4, CL - 7, 2.15, REU); q = (u > 27) & (u < 30.6) & (c < 2.4); put(q, 22); put(q & (w > 1), 20); ong(CL - 14, CL - 12.6, 2.5, THEP)
    W = I(u, [CL - 7.4, CL - 6, CL - 1, CL], [2.2, 2.95, 2.95, 2.5]); q = (u > CL - 7.4) & (u < CL) & (c < W); put(q, 55); put(q & (w > 1.4), 51); put(q & (w < -1.4), 60)
    for k in (5., 2.4): put(q & (abs(u - CL + k) < .75) & (abs(w) < 1.7) & (a > 1.2), 62)
    put((u > CL - 1.4) & (u < CL + .1) & (c < 1.7), 62)
    # hai xi lanh hoi luc tren va duoi nong
    for h, r0, u1 in ((5.4, 1.55, 15), (-4.8, 1.35, 13)): d = np.hypot(y, w - h); q = (u > -6) & (u < u1) & (d < r0); put(q, 55); put(q & (w > h + .6), 51); put(q & (u > u1 - 1.2), 57); put((abs(u - u1 + 4) < .7) & (a < 1.6) & (abs(w - h * .8) < 2.2), 57)
    # hai thung napalm sau khoa nong, ong dan cong vao khoa nong, thanh khung giu thung
    for s in (-1, 1):
        d = np.hypot(y - s * 7., z - 23.6); q = (f > -27) & (f < -12.6) & (d < 4.1 - np.clip(-26 - f, 0, 1) - np.clip(f + 13.6, 0, 1)); put(q, CAM[1]); put(q & (z > 25.8), CAM[0]); put(q & (z < 21.8), CAM[2]); put(q & (abs(f + 19.8) < 1.3), 22); put(q & (abs(f + 19.8) < 1.3) & (z > 25.6), 20)
        for k in (-24.4, -15.2): put((abs(f - k) < .65) & (d < 4.6), 57)
        put((f < -26.4) & (f > -28.4) & (d < 1.3), 57); put((np.hypot(f + 17.4, y - s * 7) < 1.1) & (z > 27) & (z < 29.6), 57)
        q = seg(p, None, (-17.4, s * 7, 29.4), (-13, s * 3.4, 31), 1.); put(q, 54); q = seg(p, None, (-13, s * 3.4, 31), (-10.6, s * 1.4, 28.6), 1.); put(q, 54)
        q = (f > -28) & (f < -11.6) & (abs(y - s * 11.6) < .6) & (z > 19) & (z < 21.4); put(q, 57); put((abs(abs(f + 19.8) - 7.6) < .6) & (abs(y - s * 11.6) < .6) & (z > 18) & (z < 27), 57)
    q = (f > -29) & (f < -23) & (a < 11.6) & (z > 17.6) & (z < 19.4); put(q, 94); put(q & (z > 18.4), 91)
    q = (abs(f + 1) < 1.6) & (abs(y - 10.6) < 1.4) & (z > 19) & (z < 28.4); put(q, 57); put(q & (z > 26.6) & (f > 0), 198)                                          # kinh ngam cua phao thu
    return paint(C), p[:2], 16.

def flh_c(): t = np.radians(CG); return [round(TL * 6.034 * (CV + (CL + .5) * np.cos(t))), 0, round(TL * 6.034 * (CZ + (CL + .5) * np.sin(t)))]

def phong(p):
    H, L = load(p); save(p, H, [(t[:64] + struct.pack('<6f', *(TL * v for v in struct.unpack('<6f', t[64:88]))) + t[88:], V) for t, V in L])

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); h = hull_a()
    for n in GOC: emit(out, nn, n, *h); emit(out, nn, n + 'tur', *tower_a(GOC[n])); print(n, *(','.join(map(str, q)) for q in flh_a(n)))
    emit(out, nn, 'ltcld', *hull_c()); emit(out, nn, 'ltcldtur', *tower_c()); print('ltcld', flh_c())
    for n in ('ebatg', 'ebatgtur', 'ebatga', 'ebatgatur', 'ltcld', 'ltcldtur'): phong(f'{out}/{n}.vxl')
