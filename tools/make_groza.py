"""Tesla Groza (ID TTNK, truoc la Tesla Tank) cua Nga, hinh moi SVGRZ. Tac tu dau, khong dung khoi cua game goc hay cua mod nao.
Giu net nhan ra ngay: than xich thap, thap tron o giua, hai cuon Tesla kep hai ben thap chia ve truoc. Hai cuon la cuon that: loi dong, dia su xep nho dan, qua cau thep o dau.
Sau xe la may phat: hop bien ap co canh tan nhiet, ba cot su dung tren nap. Cung nha voi Rhino (thep o liu, sao vang tren nen mau phe) nhung vay suon phang lien khoi.
Don vi do la don vi game, f huong ra truoc. In ra diem ban (FLH) cua hai dau cuon.
Chay: python3 tools/make_groza.py <normals.json> <thu_muc_ra>   (than va thap tach san nen make_wrecks.py dung luon hai tep nay)
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_rhino import olive, star

CE, CP, CY, CL = np.radians(8), (-3.0, 25.2), 13.8, 32.6      # cuon Tesla: goc nang, truc (xa, cao), lech ben, dai tu truc den het qua cau

def paint(C):
    """thep xanh lanh cua cuon Tesla: 241..245 la nam bac sang den toi, ngoai dai o liu"""
    C = olive(C)
    for i, c in enumerate((86, 89, 91, 93, 95)): C[C == 241 + i] = c
    return C

def tip(): return CP[0] + CL * np.cos(CE), CY, CP[1] + CL * np.sin(CE)

def hull():
    f, y, z = grid(34, 34, 22.4, 0, 22); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    tracks(put, f, a, z, 31, (-19, -9.5, 0, 9.5, 19), 10.6, 19.4)
    for k in (-19, -9.5, 0, 9.5, 19): r = np.hypot(f - k, z - 4.3); w = (a > 18.4) & (a < 20); put(w & (r < 4.2), 57); put(w & (r < 3.3), 91); put(w & (r < 3.3) & (z > 5.4), 89); put(w & (r < 2), 57); put(w & (r < 1.1), 88)
    # than: mui chem hai mat, san phang, sau la khoang may phat
    top = I(f, [-30, -28, 9, 24, 31], [12, 14.6, 14.6, 11.4, 7.4]); low = I(f, [-30, -25, 22, 31], [6.4, 3.4, 3.4, 5.8]); h = (f > -30) & (f < 31) & (a < 11.8) & (z > low) & (z < top); rf = h & (z > top - .9)
    put(h, 92); put(h & (z < 5.6), 95); put(rf, 91); put(rf & (f > 9), 90); ns = h & (f > 29); put(ns, 91); put(ns & (z < 6.6), 94)
    # tam mui mau phe mang sao vang, hai ben la o kinh ngam va moc keo
    q = rf & (f > 11.4) & (f < 23) & (a < 5.8 - np.clip(f - 17, 0, 9) * .45); put(q, 21); put(q & star(-y, f - 16.6, 3.2), 179); e = rf & (f > 10.6) & (f < 23.8) & (a < 6.6 - np.clip(f - 17, 0, 9) * .45) & ~q; put(e, 57)
    for s in (-1, 1):
        b = (abs(f - 13) < 2) & (abs(y - s * 8.8) < 1.8) & (z > top - .5) & (z < top + 1.3); put(b, 93); put(b & (z > top + .6), 89); put(b & (f > 14.2), 57)
        k = np.hypot(f - 28.6, y - s * 7.4); hk = (k < 1.7) & (z > top - .8) & (z < top + 1); put(hk, 57); put(hk & (k < .8) & (z > top + .2), 53)
    v = (f > 24.4) & (f < 25.8) & (a < 11.4) & (z > top - .6) & (z < top + 1.3); put(v, 93); put(v & (z > top + .4), 89)
    # vay suon phang lien khoi: ba tam lon, vat tren; tam sau la canh tan nhiet, tam truoc mang mau phe
    zt = I(f, [-32, -29, 21, 33], [12.6, 15.2, 15.2, 10.4]); zl = I(f, [-32, -27.6, 25, 33], [9.2, 6.8, 6.8, 8.6]); wo = 21.6 - np.clip(z - 12, 0, 9) * 1.15 - np.clip(f - 25, 0, 9) * .42 - np.clip(-28 - f, 0, 9) * .7
    m = (f > -32) & (f < 33) & (a > 10) & (a < wo) & (z > zl) & (z < zt); o = m & (a > wo - 1.1); up = o & (z >= 12); lw = o & (z < 12); r = m & (z > zt - .9)
    put(m, 93); put(lw, 92); put(up, 90); put(r, 90); put(o & (abs(z - 12) < .5), 88); put(lw & (z < zl + .9), 95)
    for k in (-10.6, 10.6): put((o | r) & (abs(f - k) < .6), 57); put((o | r) & (f > k + .6) & (f < k + 1.5), 88)
    g = lw & (f > -27) & (f < -12.4) & (z > 8) & (z < 11.4); put(g, 57); put(g & (np.floor(f / 1.2) % 2 == 0), 90)                                                       # canh tan nhiet cua may phat
    q = lw & (f > 13.4) & (f < 25.6) & (z > 8.2) & (z < 11.2); put(q, 22); put(q & (z > 10.3), 20); q = lw & (f > -8.4) & (f < 8.4) & (z > 8.2) & (z < 11.2); put(q & ((abs(f + 8) < .5) | (abs(f - 8) < .5) | (z < 8.8)), 94)
    for k in (-9, -1.6, 1.6, 9, 12, 27): put(lw & (np.hypot(f - k, z - 10) < .6) & (abs(k) != 1.6), 57)
    q = up & (f > -8) & (f < 8) & (z > 12.8) & (z < 14.6); put(q, 93); put(q & (abs(np.abs(f) - 4) < .5), 57)
    q = r & (f > -8) & (f < 8) & (a > 13) & (a < 17); put(q, 21); put(q & (abs(f) < .5), 57)
    for k in (-24, -20, -16): q = r & (abs(f - k) < 1.3) & (a > 13) & (a < 17.4); put(q, 57); put(q & (abs(f - k) < .5), 54)
    for s in (-1, 1):                                                                                                                                                        # hom do va day cap cao the
        b = (f > 13) & (f < 22) & (abs(y - s * 14.8) < 2.2) & (z > 14) & (z < 16.6 - np.clip(f - 20, 0, 9) * .5); put(b, 93); put(b & (z > 15.7 - np.clip(f - 20, 0, 9) * .5), 90); put(b & (abs(f - 17.4) < .5), 57)
        l = (abs(y - s * 14.6) < 2.8) & (f > 27.6) & (f < 32.6) & (z > 9) & (z < 13.2 - np.clip(f - 30.4, 0, 3) * .4); put(l, 92); put(l & (z > 12.2), 89); e = l & (f > 31.6); put(e, 57); put(e & (abs(y - s * 14.6) < 2) & (z > 9.8) & (z < 12), 181)
    # may phat: hop bien ap ngang duoi xe, canh tan nhiet dung, ba cot su tren nap
    b = (f > -33.4) & (f < -21) & (a < 11.4) & (z > 6.4) & (z < 17 - np.clip(-31.6 - f, 0, 9) * .8); put(b, 92); tp = b & (z > 16.1 - np.clip(-31.6 - f, 0, 9) * .8); put(tp, 90); fn = b & (f < -32.2) & (z > 8) & (z < 14.6); put(fn, 57); put(fn & (np.floor((y + 30) / 1.3) % 2 == 0), 54); put(b & (abs(abs(y) - 11) < .5) & (z > 9), 88)
    put(tp & ((abs(a - 4) < .5) | (abs(f + 22) < .5)), 57); q = tp & (f < -30.4) & (a < 10); put(q, 21)
    for k in (-7.8, 0, 7.8):
        c = np.hypot(f + 26.2, y - k); put((c < 1.3) & (z > 16) & (z < 21), 57)
        for i, zz in enumerate((17.4, 18.9, 20.2)): q = (c < 2.7 - i * .35) & (abs(z - zz) < .5); put(q, 243); put(q & (z > zz), 241)
        put((c < 1.2) & (z > 20.6) & (z < 21.9), 241)
    for s in (-1, 1): t = (abs(y - s * 15.6) < 2.2) & (f < -30.6) & (f > -32.8) & (abs(z - 11.2) < 1.1); put(t, 57); put(t & (f < -31.9) & (abs(y - s * 15.6) < 1.6) & (abs(z - 11.2) < .7), 200)
    put((np.hypot(f, y) < 13.6) & (z > 14) & (z < 15.4) & (a < 12), 57)
    return paint(C), (f, y), 0.

def turret():
    f, y, z = grid(23, 34, 20, 14, 36); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - 15; an = np.arctan2(y, f); R = np.hypot(f * .94, y)
    # thap duc tron, vai doc, noc phang; vanh dong quan quanh chan
    w = I(k, [0, 1.4, 5.6, 9.2, 10.4], [12.4, 13, 11.8, 7.4, 5.6]); m = (k > 0) & (k < 10.4) & (R < w); s_ = m & ((R > w - 1.2) | (k > 9.4)); put(m, 92); put(s_, 91); put(s_ & (k > 5.4), 90); put(s_ & (k > 9.2), 88); put(s_ & (k < 1.4), 95)
    q = (k > 1.6) & (k < 4.4) & (R < w + .7) & (R > w - 1); put(q, 148); put(q & (np.floor(k / .9) % 2 == 0), 58)
    for t in range(8): put(q & (abs((an - np.pi / 8 - t * np.pi / 4 + np.pi) % (2 * np.pi) - np.pi) * R < 1), 57)
    put(s_ & (k > 4.8) & (k < 9) & (abs(np.sin(an * 2)) * R < .5) & (f < 3), 57)
    # mat na truoc: khoi ngam giua hai cuon
    b = (f > 7) & (f < 14.6 - np.clip(k - 5, 0, 9) * .8) & (a < 4.6) & (k > 1) & (k < 8); put(b, 92); put(b & (k > 7), 89); put(b & (f > 13 - np.clip(k - 5, 0, 9) * .8) & (a < 3.4) & (k > 3) & (k < 5.4), 57); put(b & (f > 13 - np.clip(k - 5, 0, 9) * .8) & (a < 2.4) & (k > 3.6) & (k < 4.8), 249)
    # noc: cua nap mang sao, kinh ngam vong, ang ten
    c = np.hypot(f + 1.6, y); q = (c < 5) & (k > 10) & (k < 11.4); put(q, 92); q = (c < 4.6) & (k > 10.6) & (k < 11.6); put(q, 21); put(q & star(-y, f + 1.6, 3.6), 179); put((abs(c - 4.7) < .4) & (k > 10.4) & (k < 11.6), 57)
    b = (abs(f - 5) < 1.6) & (abs(y - 2.6) < 1.5) & (k > 9) & (k < 12.6); put(b, 57); put(b & (k > 11.8), 54); put((np.hypot(f + 8.4, y + 3) < 1.1) & (k > 7) & (k < 10.4), 60); put((np.hypot(f + 8.4, y + 3) < .55) & (k > 7) & (k < 21), 57)
    # hai cuon Tesla
    u = (f - CP[0]) * np.cos(CE) + (z - CP[1]) * np.sin(CE); v = -(f - CP[0]) * np.sin(CE) + (z - CP[1]) * np.cos(CE)
    for s in (-1, 1):
        d = y - s * CY; c = np.hypot(d, v)
        q = (abs(u - 1) < 4) & (y * s > 7) & (y * s < CY) & (abs(v + .4) < 2.6); put(q, 93); put(q & (v > 1.2), 89); put(q & (abs(abs(u - 1) - 3.2) < .5), 57)                       # canh tay om vao thap
        b = (u > -11) & (u < 6) & (c < I(u, [-11, -9, 4, 6], [3.6, 4.7, 4.7, 4.2])); put(b, 92); put(b & (v > 3), 89); put(b & (v < -2.6), 95); put(b & (u < -10.2), 57); put(b & (u < -10.2) & (c < 2), 53)                    # vo thep om cuon so cap
        for t in (-7.6, 3.2): put(b & (abs(u - t) < .6), 57)
        q = b & (u > -6) & (u < 1.6) & (d * s > 2.4) & (abs(v) < 2.6); put(q, 57); put(q & (np.floor((u + 20) / 1.1) % 2 == 0), 146)                                                      # cua so lo day dong
        q = (u > 5.6) & (u < 9) & (c < 4.9); put(q, 21); put(q & (v > 3.2), 19); put(q & (v < -2.6), 24); put(q & ((u < 6.2) | (u > 8.4)), 57)                                         # vanh mau phe
        q = (u > 8) & (u < CL - 3) & (c < 2.1); put(q, 147); put(q & (np.floor((u + 20) / .9) % 2 == 0), 149)                                                                       # loi dong
        for i, t in enumerate((11.6, 15.6, 19.4, 23)): R_ = 5 - i * .55; q = (abs(u - t) < 1.05) & (c < R_); put(q, 243); put(q & (v > R_ * .2), 242); put(q & (v > R_ * .6), 241); put(q & (v < -R_ * .3), 244); put(q & (abs(u - t) > .55) & (c < R_ - .6), 245)
        q = (u - CL + 3)**2 + c**2 < 9.2; put(q, 242); put(q & (v > .6), 241); put(q & (v > 1.6), 84); put(q & (v < -1), 243)                                           # qua cau phong dien
        for x0, x1 in (((-10.6, 13.8, 24.4), (-13, 9, 21)), ((-13, 9, 21), (-10, 5, 19))): put(seg(p, None, (x0[0], s * x0[1], x0[2]), (x1[0], s * x1[1], x1[2]), .95), 57)                # cap cao the vong ra sau thap
    return paint(C), (f, y), 14.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('svgrz', hull()), ('svgrztur', turret())): emit(out, nn, n, C, fy, z0)
    print('FLH', *(round(6.034 * v) for v in tip()), sep=',')
