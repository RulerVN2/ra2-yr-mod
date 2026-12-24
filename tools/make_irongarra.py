"""Iron Garra cua Latin Union (ID LTMST), xe tang hang nang co cho cho mot linh Firebrand, dung lai tu dau theo tranh va khoi mau cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu mau: thap vom duc, mot nong day co loa xe ranh, sau luoi vuot truoc mui, bon cum xich co vay treo xich sat, cum bon ong ten lua sau thap, thung do, cap keo, thung dau, ong khoi.
Them: tam giap thep bat dinh mang vet cao mau phe, hai ong phun lua canh nong (mieng ban cua Firebrand ngoi trong), kinh ngam, mat xich du phong tren mui; nong thu ve dung ti le trong game (docs/WORKFLOW.md).
Don vi do la don vi game, f huong ra truoc. In ra diem ban (FLH). Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_irongarra.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_apocalypse import paint, tan
from make_rhino import star

ZT, GZ, GF = 21, 29.6, 57                                              # san thap, truc nong, dau nong
PC, PF = 19.6, 18.8                                                    # cum xich: tam, nua dai
FY, FZ, FF = 6.2, 28.2, 34                                             # hai ong phun lua: ngang, cao, dau ong
RY, RZ, RF = -14.6, 40.4, -7.4                                         # cum ten lua: tam ngang, tam cao, mieng ong

def xichsat(put, m, u, v, u0, u1, v0, sag):
    """day xich vong xuong giua hai moc tren mat giap"""
    t = (u - u0) / (u1 - u0); d = v - (v0 - sag * 4 * t * (1 - t)); q = m & (t > 0) & (t < 1); k = np.floor(u / 1.1) % 2 == 0
    put(q & (abs(d + .9) < .5), 58); put(q & (abs(d) < .62), 57); put(q & (abs(d) < .62) & k, 50)
    for x in (u0, u1): put(m & (np.hypot(u - x, v - v0) < 1.15), 57); put(m & (np.hypot(u - x, v - v0 - .2) < .6), 51)

def hop(put, p, f0, f1, y0, y1, z0, z1, mau=(88, 91, 94), dai=True):
    """thung do go thep: nap sang, nep cheo, dai mau phe"""
    f, y, z = p; q = (f > f0) & (f < f1) & (y > y0) & (y < y1) & (z > z0) & (z < z1); put(q, mau[1]); r = q & (z > z1 - 1); put(r, mau[0]); put(q & (abs(z - z1 + 1.5) < .5), 57)
    u, v = (f - f0) / (f1 - f0), (y - y0) / (y1 - y0); put(r & ((abs(u - v) < .09) | (abs(u + v - 1) < .09)), mau[2])
    for x in (f0 + .5, f1 - .5): put(q & (abs(x - f) < .5) & (z < z1 - 1), mau[2])
    if dai: put(q & (abs(u - .5) < .16), 21); put(r & (abs(u - .5) < .16), 19)

def ranri(C, f, y, z):
    """mang ran ri xanh sam loang tren giap o liu nhu khoi mau, khong dung vao thep, soc mau phe"""
    n = np.sin(f * .31 + y * .12 + 1.2) + np.sin(y * .37 - z * .23 + f * .09) + np.sin(z * .41 + f * .17 - 2); m = (C >= 88) & (C <= 92) & (n > .5); C[m] = np.array([75, 76, 76, 77, 78], np.uint8)[C[m] - 88]; return C

def hull():
    f, y, z = grid(50, 54, 29, 0, 34); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    for s in (-1, 1):                                                                                       # bon cum xich, moi cum ba banh ti lon
        g = f - s * PC; e = s * g; tracks(put, g, a, z, PF, (-8.2, 0, 8.2), 14, 25.6)
        le = np.clip(abs(g) - (PF - 7), 0, 9) * .78; w = (abs(g) > PF - 7) & (abs(g) < PF + 1.1) & (a > 14.4) & (a < 25.2) & (z > le - .7) & (z < 8.8) & ((z < le + 1.6) | (abs(g) > PF - 1.4)); lug = np.floor((z + abs(g) * .5) / 1.6) % 2 == 0
        put(w & lug, 50); put(w & lug & (abs(a - 19.8) < .8), 57); put(w & ~lug & (abs(g) < PF + .2), 60)
        for k in (-8.2, 0, 8.2): r = np.hypot(g - k, z - 4.5); w = (a > 24.4) & (a < 26.2); put(w & (r < 4), 57); put(w & (r < 3.2), 91); put(w & (r < 3.2) & (z > 5.6), 88); put(w & (r < 2), 57); put(w & (r < 1), 88)
        # chan bun va vay: mui cum truoc cong xuong thanh cung, vay la tam thep dung bat dinh, goc duoi vat
        zt = I(e, [-20.4, 9, 14, 18, 20.8], [17.4, 17.4, 16.4, 13.6, 9.6]) if s > 0 else I(e, [-20.4, 15, 20.8], [17.4, 17.4, 14]); wo = 27.8 - np.clip(z - 14.6, 0, 9) * .55; zl = 6.6 + np.clip(-14.6 - e, 0, 9) * .85 + np.clip(e - (11.4 if s > 0 else 14), 0, 9) * 1.0
        m = (e > -20.4) & (e < 20.8) & (a > 12.6) & (a < wo) & (z > zl) & (z < zt); o = m & (a > wo - 1.25); r = m & (z > zt - 1.1)
        put(m, 93); put(o, 92); put(o & (z > 14.6), 90); put(o & (abs(z - 14.6) < .45), 88); put(o & (z < zl + .9), 95); put(r, 90); put(r & (a > wo - 1.1), 88)
        for k in ((-13.4, -6.6, .4, 7.4) if s > 0 else (-14, -7.2, -.4, 6.4, 13.2)): put(o & (abs(e - k) < .42) & (z < 15), 57)
        tan(put, o, e, z, (-15.2, -11.8, -8.2, -5, -1.2, 2, 5.8, 9.2, 15), (8.6, 12.8))
        q = o & (abs(e + 3.2) < 2.2) & (z > zl + .4); put(q, 21); put(q & (z > 14.6), 19); put(q & (z < 8.6), 23)                                        # soc mau phe tren vay
        if s > 0:
            q = m & (e > 10) & (z > zt - 1.4); put(q, 91); put(q & (np.floor((a + 40) / 2.35) % 2 == 0) & (e > 11.4) & (e < 19), 88); put(m & (e > 19.6), 57)                               # gan noi tren chan bun
            q = (r | (m & (e > 11))) & (abs(a - 19.6) < 2.1) & (z > zt - 1.4); put(q, 20); put(q & (e > 17.4), 21); put(q & ((abs(e - 14.6) < .5) | (abs(e - 17.2) < .5)), 23)
            for t in (-1, 1): q = (abs(e - 9.4) < 1) & (abs(y * t - 16.4) < 1) & (z > 16.6) & (z < 18.8); put(q, 53)
            for i in range(3):                                                                               # mat xich du phong treo ngoai vay
                q = (abs(e - 4.2) < 2.3) & (abs(z - 8.5 - i * 3.1) < 1.25) & (a > wo - .6) & (a < wo + 1.2); put(q, 58); put(q & (z > 9 + i * 3.1), 53); put(q & (abs(e - 4.2) < .45), 62)
            xichsat(put, (a > wo - .4) & (a < wo + 1) & (z > 7), e, z, -12.4, .4, 14.6, 3.6)
        else:
            xichsat(put, (a > wo - .4) & (a < wo + 1) & (z > 7), e, z, -9.6, 4.4, 14.6, 3.8)
            q = o & (e > 14.6) & (z > zl + .8); put(q, 92); q = o & (abs(e - 9.8) < 2.4) & (abs(z - 11.6) < 2.6); put(q, 57); put(q & (abs(e - 9.8) < 1.8) & (abs(z - 11.6) < 2), 93); put(q & (abs(z - 12.4) < .5) & (abs(e - 9.8) < 1.2), 57)
    # truc treo giua hai cum xich, ong nhun
    r = np.hypot(f, z - 9.4); put((r < 5.2) & (a > 12) & (a < 21.6), 57); put((r < 4) & (a > 20.6) & (a < 23.4), 92); put((r < 4) & (a > 20.6) & (a < 23.4) & (z > 10.8), 88); put((r < 1.8) & (a > 23) & (a < 24.4), 57)
    for s in (-1, 1): q = seg(p, None, (-6, s * 19, 15), (6, s * 19, 15), 1.4); put(q, 55); put(q & (np.floor((f + 20) / 1.2) % 2 == 0), 59)
    # than: mui vat dai, vai nhom ra om noc xich
    top = I(f, [-41, -39, 13, 38.6], [16, 20.8, 20.8, 11]); low = I(f, [-41, -36, 32, 38.6], [6.4, 3.6, 3.6, 6.4]); hw = I(f, [-41, -38, 6, 14, 38.6], [16, 18.4, 18.4, 14, 13.2]) - np.clip(z - 16.6, 0, 9) * .8; hw = np.where(z < 15.6, np.minimum(hw, 13.4), hw)
    h = (f > -41) & (f < 38.6) & (a < hw) & (z > low) & (z < top); rf = h & (z > top - 1); o = h & (a > hw - 1.1) & (z > 16.8)
    put(h, 92); put(h & (z < 6), 95); put(o, 92); put(rf, 91); put(rf & (a > hw - 1), 88); put(rf & (abs(f - 13) < .5), 88); put(h & (f > 37.4), 93); tan(put, rf, f, a, (17, 22, 27, 32, 36), (12.6,)); tan(put, o & ~rf, f, z, (-34, -28, -22, -4, 2), (18.4,))
    gl = rf & (f > 13.6)
    q = gl & (abs(f - 21.6) < 4.2) & (abs(y - 5.8) < 4); put(q, 57); put(q & (abs(f - 21.6) < 3.6) & (abs(y - 5.8) < 3.4), 90); tan(put, q, f, y, (19, 24.2), (3.4, 8.2)); put((abs(f - 18.8) < .7) & (abs(y - 5.8) < 1.6) & (z > top - .6) & (z < top + .9), 53)            # nap lai xe
    q = gl & (abs(f - 31.2) < 4.4) & (abs(y - 5.4) < 4.4); put(q & star(f - 31, y - 5.4, 3.8), 20)                                                                                                             # sao mau phe tren mui
    for i in range(6):                                                                                       # mang xich du phong nam cheo tren mui
        k = 18.6 + i * 2.7; q = (abs(f - k) < 1.05) & (abs(y + 3.6) < 3.7) & (z > top - 1) & (z < top + 1.7); put(q, 57); put(q & (z > top + .7), 54); put(q & (abs(abs(y + 3.6) - 1.5) < .5), 61); put(q & (f > k + .5), 60)
    for t in (-1, 1): q = (abs(f - 13.6) < 1.9) & (abs(y - t * 5.6) < 3.4) & (z > 20) & (z < 22.8 - np.clip(13.6 - f, 0, 9) * .5); put(q, 93); put(q & (z > 22 - np.clip(13.6 - f, 0, 9) * .5), 89); put(q & (f > 14.6) & (z < 22) & (abs(abs(y - t * 5.6) - 1.5) < 1.1), 195)       # kinh tiem vong
    q = (abs(f - 28) < 2.6) & (abs(y + 10.6) < 2.9) & (z > 13) & (z < 19.6 - np.clip(28 - f, 0, 9) * .4); put(q, 92); put(q & (z > 18.7 - np.clip(28 - f, 0, 9) * .4), 88)                                                                                              # hop den pha doi
    for i in (-11.9, -9.3): d = np.hypot(y - i, z - 17.2); q = (f > 28) & (f < 31.4) & (d < 1.4); put(q, 57); put(q & (f > 30.2) & (d < 1.05), 181); put(q & (f > 30.2) & (d < .5), 33)
    # cap keo thep vong tu vai xuong mui, hai moc
    K = [(12, 14.6, 20), (20, 13, 18.6), (27, 11, 16.6), (33, 9.6, 14.6), (37.8, 4.6, 12.6), (38.4, -3.4, 12.4), (37, -10.6, 12.6)]
    for u, w in zip(K, K[1:]): q = seg(p, None, u, w, .95); put(q, 53); put(q & (np.floor((f + y * .8 + 60) / 1.1) % 2 == 0), 58)
    for u in (K[0], K[-1]): q = np.sqrt((f - u[0])**2 + (y - u[1])**2 + (z - u[2])**2) < 1.7; put(q, 57)
    # dam ngang va sau luoi vuot cong ra truoc roi quap xuong
    q = (f > 37) & (f < 40.6) & (a < 14.4) & (z > 7.4) & (z < 11); put(q, 93); put(q & (z > 10), 89); put(q & (f > 39.8), 57)
    for i in range(6):
        c = (i - 2.5) * 5.1; k = np.hypot(f - 39.6, z - 2.4); t = np.degrees(np.arctan2(f - 39.6, z - 2.4)); n = np.clip((t + 12) / 100, 0, 1); q = (abs(y - c) < 1.7 - n * .95) & (k < 9) & (k > 9 - 4.6 * (1 - n)**.7) & (t > -12) & (t < 88)
        put(q, 50); put(q & (k > 8.1), 44); put(q & (k < 9 - 4.6 * (1 - n)**.7 + .9) & (n < .6), 54); put((abs(f - 40.6) < 1.7) & (abs(y - c) < 2) & (z > 8) & (z < 11.6), 57); put((abs(f - 40.6) < 1.7) & (abs(y - c) < 2) & (z > 10.9) & (z < 11.8), 53)
    # noc cum truoc: hai thung dan moi ben; noc cum sau: thung soc mau phe va cuon bat ran ri
    for s in (-1, 1):
        for x0, x1, zz in ((2.4, 10.8, 22.8), (12.2, 20.8, 22)): y0, y1 = sorted((s * 17, s * 25)); hop(put, p, x0, x1, y0, y1, 17, zz, dai=False); put((abs(f - (x0 + x1) / 2) < .7) & (abs(a - 25.2) < .6) & (y * s > 0) & (abs(z - 19.8) < .9), 57)
        q = seg(p, None, (24.6, s * 15.4, 18.6), (24.6, s * 24, 18), 2.1); put(q, 73); put(q & (z > 19.4), 70); put(q & (np.sin(y * 1.7 + f) + np.cos(f * 1.3) > .9), 77); put(q & (abs(abs(a - 19.6) - 2.6) < .5), 57)
        y0, y1 = sorted((s * 18.6, s * 25.4)); hop(put, p, -17.6, -7.6, y0, y1, 17, 21.6)
        q = seg(p, None, (-32.4, s * 21.4, 19.8), (-21.6, s * 21.4, 19.8), 3.1); put(q, 73); put(q & (z > 21.2), 70); put(q & (z < 18.4), 77); put(q & (np.sin(f * 1.1 + s) + np.cos(y * 1.9 + z) > 1), 77); put(q & (abs(abs(f + 27) - 3) < .55), 57)
    # san may: luoi toa nhiet, hai thung dau nam doc co day mau phe, ong khoi cong
    q = rf & (f < -20.4) & (f > -34) & (a < 11.4); put(q, 57); put(q & (np.floor((y + 40) / 1.5) % 2 == 0), 92); put(q & (abs(f + 27.2) < .6), 57)
    for s in (-1, 1):
        d = np.hypot(y - s * 9.6, z - 22.6); q = (f > -47) & (f < -33) & (d < 5); put(q, 92); put(q & (z > 25.4), 89); put(q & (z < 19.6), 95)
        for k in (-45.6, -41.4, -34.6): put((abs(f - k) < .6) & (d < 5.45), 57); put((abs(f - k) < .6) & (d < 5.45) & (z > 25.8), 53)
        w = q & (abs(f + 38) < 1.7); put(w, 21); put(w & (z > 25.4), 19); w = (f < -46) & (f > -47.6) & (d < 4.3); put(w, 21); put(w & (z > 24), 19); put(w & (d < 1), 57); put((f < -46) & (f > -47.6) & (d > 4.3) & (d < 5), 57)
        q = seg(p, None, (-30.6, s * 14.6, 20), (-30.6, s * 14.6, 27.4), 1.9); put(q, 55); put(q & (y * s > 15.2), 51); q = seg(p, None, (-30.6, s * 14.6, 27.4), (-36, s * 14.6, 30.4), 1.9); put(q, 55); put(q & (z > 30), 51); put(np.sqrt((f + 37)**2 + (y - s * 14.6)**2 + (z - 30.8)**2) < 1.5, 62); put((abs(z - 22) < .7) & (np.hypot(f + 30.6, y - s * 14.6) < 2.5), 57)
        q = (abs(y - s * 19.6) < 2.6) & (f < -39.4) & (f > -41.6) & (abs(z - 12.6) < 1.4); put(q, 57); put(q & (f < -40.4) & (abs(y - s * 19.6) < 1.9) & (abs(z - 12.6) < .9), 201)
    q = (f < -40) & (f > -42) & (a < 11) & (z > 7) & (z < 15); put(q, 92); put(q & (np.floor(z / 1.5) % 2 == 0), 57)
    put((np.hypot(f, y) < 17.6) & (z > 20) & (z < 21.6), 57); put((np.hypot(f, y) < 16) & (z > 20.6) & (z < 22), 94)
    return paint(ranri(C, f, y, z)), (f, y), 0.

def turret():
    f, y, z = grid(32, 58, 26, ZT - 1, 60); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - ZT
    # vom duc: tron, bung nhat o mot phan ba chieu cao, tran thoai, mat truoc keo dai ve khien nong
    def vom(ph): rx = np.where(f > 0, 19.4, 21.4); h = np.clip((k - 4) / 13.4, 0, 1); lo = np.clip((4 - k) / 4, 0, 1) * .12; return np.hypot((f + 1.4) / rx, y / 18.2) + h**2.5 * .98 + lo < ph
    m = vom(1) & (k > 0) & (k < 15.4); o = m & ~vom(.94); t = m & (k > 14.2)
    put(m, 92); put(o, 91); put(o & (k > 11), 90); put(o & (k < 2.8), 95); put(t, 90); put(o & (abs(k - 3.6) < .45), 88)
    # tam giap thep rieng, bat dinh, mang vet cao va sao mau phe; giua ba tam co khe toi
    ang = np.degrees(np.arctan2(a, f + 1.4)); R1 = vom(1.1) & ~vom(.98) & (k > 1.6) & (k < 11.4)
    for i, (c, w) in enumerate(((58, 13.5), (90, 13.5), (121, 12.5))):
        u = (ang - c) / w; tr = 1 - np.clip(k - 5.6, 0, 9) * .045; q = R1 & (abs(u) < tr); put(q, 47); put(q & (k > 9.6), 44); put(q & (k < 3), 54); put(q & (abs(u) > tr - .09), 57)
        for uu in (-.76, .76):
            for kk in (3, 9.8): put(q & (np.hypot((u - uu) * w * .32, k - kk) < .6), 60)
        uu, v = u * w * .32, k - 6.6
        if i < 2:                                                                                             # ba vet vuot cheo: mep trang, long mau phe
            for n in (-1, 0, 1): d = uu * .86 - v * .5 - n * 2.35; e = uu * .5 + v * .86; l = abs(e - n * .4) < 3.5 - abs(n) * .7; put(q & l & (abs(d) < .6), 18)
        else: put(q & star(uu, v, 3.5), 20)
    # khien nong, mot nong chinh, hai ong phun lua
    q = (f > 11) & (f < 22.6 - abs(z - GZ) * .25) & (a < 8.6 - np.clip(f - 15, 0, 9) * .35) & (abs(z - GZ) < 5.8 - np.clip(f - 15, 0, 9) * .2); put(q, 92); put(q & (z > GZ + 3.8), 89); put(q & (z < GZ - 3.6), 95); put(q & (abs(f - 16.4) < .4), 57)
    c = np.hypot(y, z - GZ); v = z - GZ
    def ong(f0, f1, r, mau, vien=0):
        q = (f > f0) & (f < f1) & (c < r); put(q, mau[1]); put(q & (v > r * .42), mau[0]); put(q & (v < -r * .42), mau[2])
        if vien: put(q & ((f < f0 + .8) | (f > f1 - .8)), 57)
        return q
    ong(21, 27, 4.1, (51, 55, 60), 1); w = ong(23, 25.2, 4.3, (19, 21, 23)); ong(27, 48, 2.9, (89, 92, 95)); ong(33.6, 38, 3.2, (19, 21, 23)); ong(41, 42.4, 3.4, (52, 56, 60))
    q = ong(GF - 11, GF, 0, (0, 0, 0)); r = I(f, [GF - 11, GF - 9.4, GF - 1.2, GF], [3, 4.1, 4.1, 3.4]); q = (f > GF - 11) & (f < GF) & (c < r); put(q, 55); put(q & (v > 2), 49); put(q & (v < -2), 60)
    for x in (8.4, 6.2, 4, 1.9): put(q & (abs(f - GF + x) < .62) & (abs(v) < 2.5) & (c > 1.8), 62)
    put((f > GF - 1.8) & (f < GF) & (c < 2.2), 62)
    for s in (-1, 1):
        c2 = np.hypot(y - s * FY, z - FZ); q = (f > 10) & (f < FF) & (c2 < 1.75); put(q, 91); put(q & (z > FZ + .7), 88); put(q & (z < FZ - .7), 95); w = (f > FF - 5) & (f < FF) & (c2 < 2.3); put(w, 55); put(w & (z > FZ + .9), 51); put(w & (np.floor(f / 1.1) % 2 == 0) & (c2 > 1.6), 60); put(w & (f > FF - 1.4) & (c2 < 1.3), 62)
        put((abs(f - 22.6) < .8) & (c2 < 2.4), 57); q = (abs(f - 27.6) < .9) & (abs(a - 4) < 2.2) & (y * s > 0) & (abs(z - FZ) < .8); put(q, 57)
    q = (f > 5) & (f < 14.4) & (a < 6.4) & (k > 12.8 - np.clip(f - 7, 0, 9) * .42) & (k < 15.6 - np.clip(f - 5, 0, 10) * .42); put(q, 55); put(q & (k > 14.6 - np.clip(f - 5, 0, 10) * .42), 51); put(q & (abs(y) < 3) & (f > 6.4) & (f < 11) & (k > 14.6 - np.clip(f - 5, 0, 10) * .42), 20)              # tam che nong bang thep
    # noc vom: cua truong xe vien kinh, nap mau phe; cua linh Firebrand; kinh ngam xanh tren cot
    c = np.hypot(f + 7, y - 5); q = (c < 6) & (k > 13) & (k < 18); put(q, 92); w = q & (c > 4.7) & (k > 15) & (k < 17); put(w, 57); put(w & (np.cos(np.arctan2(y - 5, f + 7) * 8) > .1), 195); put(q & (k > 17), 88); q = (c < 4.6) & (k > 17) & (k < 19); put(q, 20); put(q & (c > 3.8), 57); put(q & (abs(f + 7) < .5), 23); put((abs(f + 3.4) < .8) & (abs(y - 5) < 1.4) & (k > 18) & (k < 20), 53)
    c = np.hypot(f + 5.4, y + 6.4); q = (c < 4.7) & (k > 13) & (k < 16.4); put(q, 91); put(q & (abs(c - 4.1) < .5), 57); put(q & (abs(y + 6.4) < .5) & (c < 4), 57); put((abs(f + 8) < .6) & (abs(y + 6.4) < 1.5) & (k > 15.8) & (k < 17.4), 53)
    put((np.hypot(f - 3.4, y + 4.4) < 1.5) & (k > 13.4) & (k < 18), 57); q = (abs(f - 3.4) < 2.4) & (abs(y + 4.4) < 2.6) & (abs(k - 19.6) < 2.4); put(q, 92); put(q & (k > 21), 88); c = np.hypot(y + 4.4, k - 19.6); q = (f > 3) & (f < 8.4) & (c < 2.5); put(q, 55); put(q & (k > 20.8), 51); put(q & (f > 7.2) & (c < 1.8), 195); put(q & (f > 7.2) & (c < .7) & (k > 19.4), 9)
    # tay vin, ang-ten
    for s in (-1, 1): put(seg(p, None, (-4, s * 13.4, ZT + 12.6), (4, s * 13.2, ZT + 12.6), .6), 53)
    for x, yy in ((-13.4, 9.4), (-14.4, 2.4)):
        r = np.hypot(f - x + (z - ZT - 12) * .1, y - yy); put((r < .62) & (k > 9) & (z < 58), 57); put((r < 1.4) & (k > 9) & (z < ZT + 16.6), 60)
    # duoi thap: gio do dan thep, cuon luoi nguy trang
    q = (f < -18) & (f > -25.4) & (a < 10.4) & (k > 3) & (k < 9); e = q & ((a > 9.4) | (f < -24.4) | (k < 4) | (k > 8.1)); put(q, 77); put(q & (np.sin(y * 1.3) + np.cos(f * 1.9 + z) > .7), 75); put(e & (np.floor((y + 60) / 1.7) % 2 == 0), 57); put(e & (k > 8.1), 56)
    # cum bon ong ten lua sau vai phai: gia do, hop bat goc hai dai thep, dau dan do
    u, v = y - RY, z - RZ; put((abs(f + 13.4) < 2.4) & (abs(y + 13) < 2) & (k > 8) & (z < RZ - 3), 57); r8 = np.maximum(np.maximum(abs(u), abs(v)), (abs(u) + abs(v)) * .7); q = (f > -23) & (f < RF) & (r8 < 5.5 - np.clip(-21.4 - f, 0, 9) * .6); put(q, 92); put(q & (v > 4.3), 88); put(q & (v < -3), 95); put(q & (f < -22), 57); put(q & (f < -22) & (r8 < 4), 55); put(q & (f < -22) & (abs(abs(u) - 2.2) < 1.2) & (abs(abs(v) - 2.2) < 1.2), 62)
    w = q & (abs(f + 15) < 1.7); put(w, 21); put(w & (v > 4.3), 19); put(w & (v < -3), 23)
    for x in (-19.2, -10.8): w = (abs(f - x) < .8) & (r8 < 6) & (f < RF); put(w, 56); put(w & (v > 4.6), 51)
    w = q & (f > RF - 1.2); put(w, 56); put(w & (r8 > 4.6), 51); put(w & (r8 < 4.5), 58)
    for i in (-2.25, 2.25):
        for h in (-2.25, 2.25): c = np.hypot(u - i, v - h); put((f > RF - 5) & (f < RF + .2) & (c < 1.85), 62); n = (f > RF - 5) & (f < RF + 2.4) & (c < 1.6 * np.sqrt(np.clip(1 - np.clip(f - RF, 0, 9) / 2.4, 0, 1))); put(n, 202); put(n & (v > h + .5), 201)
    return paint(ranri(C, f, y, z)), (f, y), ZT - 1

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('ltmst', hull()), ('ltmsttur', turret())): emit(out, nn, n, C, fy, z0)
    for n, q in (('PrimaryFireFLH', (GF, 0, GZ)), ('SecondaryFireFLH', (RF + 2, RY, RZ)), ('AlternateFLH0', (FF, FY, FZ))): print(n + '=' + ','.join(str(round(6.034 * v)) for v in q))
