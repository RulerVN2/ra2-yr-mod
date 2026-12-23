"""Rhino Tank (ID HTNK, hinh SVRHN) ban nang cap, tac tu dau, khong dung khoi cua game goc hay cua mod nao.
Giu net nhan ra ngay: than thap be ngang, thap vom duc, cap thung dau mau phe o hai goc sau, mot khau phao don. Lam nang hon: xich rong ho banh lon,
vay thep nam tam chong mep, gach giap tren mui, khuc go chong lay sau duoi, nong day co ong giam nhiet va loa giam giat.
Don vi do la don vi game, f huong ra truoc. In ra diem ban (FLH).
Chay: python3 tools/make_rhino.py <normals.json> <thu_muc_ra>   (than va thap tach san nen make_wrecks.py dung luon hai tep nay)
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks

GZ, GF, TF = 21.2, 52.0, -1.5                       # do cao nong, dau nong, tam thap theo chieu doc
OLIVE = {88: 70, 89: 72, 90: 73, 91: 74, 92: 75, 93: 76, 94: 77, 95: 78}   # ve bang bac mau xe Dong Minh roi doi sang thep o liu cua Soviet

def olive(C):
    t = np.arange(256, dtype=np.uint8)
    for a, b in OLIVE.items(): t[a] = b
    t[17:26] += 2                                                                                         # mau phe tram hon hai bac, hop mau son Soviet
    return t[C]

def star(u, v, r):
    """ngoi sao nam canh, dinh huong +v"""
    a = np.arctan2(u, v); q = np.abs((a + np.pi / 5) % (2 * np.pi / 5) - np.pi / 5); return np.hypot(u, v) * (np.cos(q) + np.sin(q) * 2.1) < r

def drum(put, p, s, f0, f1, y, z, r):
    """thung dau nam doc: vo mau phe, hai dai thep, nap hai dau"""
    f = p[0]; q = seg(p, None, (f0 + r, s * y, z), (f1 - r, s * y, z), r + 9)
    d = np.hypot(p[1] - s * y, p[2] - z); m = (f > f0) & (f < f1) & (d < r - np.clip(f0 + 1 - f, 0, 1) - np.clip(f - f1 + 1, 0, 1)); put(m, 21); put(m & (p[2] > z + r * .55), 19); put(m & (p[2] < z - r * .3), 24)
    for t in (.24, .76): put(m & (abs(f - f0 - (f1 - f0) * t) < .6), 57)
    e = m & ((f < f0 + .9) | (f > f1 - .9)); put(e, 23); put(e & (d < r * .42), 57)

def hull():
    f, y, z = grid(35, 34, 22.4, 0, 22); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    tracks(put, f, a, z, 31, (-19.4, -9.7, 0, 9.7, 19.4), 10.4, 19.2)
    for k in (-19.4, -9.7, 0, 9.7, 19.4):                                                                      # banh ti lon, moay o thep
        r = np.hypot(f - k, z - 4.4); w = (a > 18.2) & (a < 19.9); put(w & (r < 4.3), 57); put(w & (r < 3.4), 91); put(w & (r < 3.4) & (z > 5.6), 89); put(w & (r < 2.2), 94); put(w & (r < 1), 88)
        an = np.arctan2(z - 4.4, f - k); put(w & (r > 2.3) & (r < 3.2) & (np.cos(an * 5) > .8), 57)
    # than: mui vat hai mat, san truoc doc thoai, san may phang
    top = I(f, [-31, -29, 7, 23, 30.6], [12.6, 14.8, 14.8, 11.6, 7.6]); low = I(f, [-31, -25, 22, 30.6], [6.6, 3.4, 3.4, 6]); h = (f > -31) & (f < 30.6) & (a < 11.6) & (z > low) & (z < top); rf = h & (z > top - .9); gl = rf & (f > 7)
    put(h, 92); put(h & (z < 5.6), 95); put(rf, 91); put(gl, 90)
    ns = h & (f > 28.6); put(ns, 91); put(ns & (z < 6.8), 94)
    for q in (7.4, -13.6): put(rf & (abs(f - q) < .45), 57)
    # gach giap tren mat vat: hai hang, xen ke, chua khoang giua cho cua lai xe
    for i, (q0, q1) in enumerate(((9, 14.6), (15.4, 21))):
        for s0, s1 in ((3.4, 6.9), (7.6, 11.1)):
            q = (f > q0) & (f < q1) & (a > s0) & (a < s1) & (z > top - .5) & (z < top + 1.5); put(q, 56); put(q & (z > top + .7), 54); put(q & (z > top + .7) & (f < q0 + .8), 52)
    dv = (f > 8.8) & (f < 14.4) & (a < 2.7) & (z > top - .5) & (z < top + 1); put(dv, 92); put(dv & (z > top + .2), 89); put(dv & (f > 12.6) & (z > top), 57); put(dv & (f > 13.4) & (a < 1.9) & (z > top), 196)
    # go chan nuoc thang va moc keo
    v = (f > 22.4) & (f < 23.8) & (a < 11.2) & (z > top - .6) & (z < top + 1.4); put(v, 93); put(v & (z > top + .5), 89)
    for s in (-1, 1): k = np.hypot(f - 28.4, y - s * 7.2); hk = (k < 1.7) & (z > top - .8) & (z < top + .9); put(hk, 57); put(hk & (k < .8) & (z > top + .1), 53)
    # vay suon: nam tam thep duc chong mep nhu vay giap, mep duoi so le, mat vat phia tren
    zt = I(f, [-32.6, -29.6, 19, 33.4], [13, 15, 15, 10.2]); wo = 22 - np.where(z > 11.6, (z - 11.6) * 1.05, (11.6 - z) * .16) - np.clip(f - 25, 0, 9) * .4 - np.clip(-29 - f, 0, 9) * .6
    P = (-32.6, -19.8, -7, 5.8, 18.6, 33.4); n = np.clip(np.searchsorted(P, f) - 1, 0, 4); u = (f - np.take(P, n)) / 13.; wo = wo - u * 1.1                      # moi tam no dan ve sau, chong len tam truoc no
    zl = I(f, [-32.6, -27, 24, 33.4], [9.4, 7.6, 7.6, 8.8]) + np.where(n % 2 == 0, 0, .9)
    m = (f > -32.6) & (f < 33.4) & (a > 10) & (a < wo) & (z > zl) & (z < zt); o = m & (a > wo - 1.1); r = m & (z > zt - .9); up = o & (z >= 11.6); lw = o & (z < 11.6)
    put(m, 93); put(lw, 92); put(up, 90); put(r, 90); put(o & (abs(z - 11.6) < .5), 88); put(lw & (z < zl + 1), 95)
    for q in P[1:5]: put((o | r) & (f > q) & (f < q + 1), 88); put((o | r) & (f <= q) & (f > q - .9), 57)
    for q in np.add(P[:5], 6.4):
        for t in (-3.6, 3.6): put(lw & (np.hypot(f - q - t, z - 10) < .6), 57)
    for q in (0, 3): b = up & (f > P[q] + 3) & (f < P[q] + 10.8) & (z > 12) & (z < 14.4); put(b, 22 if q else 93)                                               # mang mau phe tren vai giap
    t = r & (f > P[3] + 3) & (f < P[3] + 10.8) & (a > 13.4) & (a < 17.6); put(t, 21); put(t & (abs(f - P[3] - 6.9) < .5), 57)
    # khay do nghe tren vay: hom ben trai, day cap keo ben phai
    b = (f > -8) & (f < 4) & (y < -13) & (y > -17.4) & (z > 14) & (z < 17); put(b, 93); put(b & (z > 16.2), 90); put(b & (abs(f + 2) < .5), 57)
    for t0, t1 in (((-7, 14.4, 15.4), (10, 13.6, 15.4)), ((-7, 16.2, 15.2), (10, 15.4, 15.2))): put(seg(p, None, t0, t1, .8), 55)
    for q in (-6, 1.4, 8.8): put((abs(f - q) < .6) & (y > 12.6) & (y < 17) & (z > 14) & (z < 16.6), 57)
    # den mui trong loa thep co nap mau phe
    for s in (-1, 1):
        l = (abs(y - s * 15) < 3) & (f > 27.4) & (f < 32.8) & (z > 9) & (z < 13.6 - np.clip(f - 30.4, 0, 3) * .4); put(l, 21); put(l & (z < 10), 57); e = l & (f > 31.8); put(e, 57); put(e & (abs(y - s * 15) < 2.2) & (z > 10) & (z < 12.4), 181); put(e & (abs(y - s * 15) < 1.1) & (z > 10.6) & (z < 11.8), 32)
    # san may: hai quat tan nhiet, luoi giua, cum ong xa
    for s in (-1, 1):
        k = np.hypot(f + 20.4, y - s * 5.6); an = np.arctan2(y - s * 5.6, f + 20.4); q = rf & (k < 4.6); put(q, 57); put(q & (k < 3.8) & (np.cos(an * 6) > .1), 53); put(q & (k < 1.2), 91); put(rf & (abs(k - 4.9) < .45), 88)
    put(rf & (f < -26.4) & (a < 9.4), 57); put(rf & (f < -26.4) & (a < 9) & (np.floor((y + 30) / 1.5) % 2 == 0), 54)
    for s in (-1, 1): drum(put, p, s, -33.6, -17.6, 14.6, 17.4, 3.9); put((abs(f + 25.6) < 1) & (abs(y - s * 14.6) < 3.6) & (z > 13.6) & (z < 14.8), 57)
    # duoi: luoi gio dung, khuc go chong lay treo ngang, den hau, moc keo
    rr = h & (f < -29.8); put(rr & (a < 9) & (z > 6.6) & (z < 12.4), 57); put(rr & (a < 8.4) & (z > 7.2) & (z < 12) & (np.floor((y + 30) / 1.6) % 2 == 0), 53)
    g = np.hypot(f + 32.6, z - 8.4); lg = (g < 2.2) & (a < 11.4); put(lg, 154); put(lg & (z > 9.4), 151); put(lg & (np.floor(y * .9 + f * .3) % 5 == 0), 157); put(lg & (a > 10.5), 148); put((g < 2.7) & (abs(a - 6.4) < .7), 57)
    for s in (-1, 1): t = (abs(y - s * 16) < 2.4) & (f < -31.4) & (f > -33.4) & (abs(z - 11.4) < 1.2); put(t, 57); put(t & (f < -32.6) & (abs(y - s * 16) < 1.8) & (abs(z - 11.4) < .7), 200)
    put((np.hypot(f - TF, y) < 14) & (z > 13.6) & (z < 15.4) & (a < 11.6), 57)
    return olive(C), (f, y), 0.

def turret():
    f, y, z = grid(25, 54, 20, 14, 38); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); g = f - TF; k = z - 15
    # vom duc: nhin tren la hinh trung rong ve sau, ma truoc day; mat ngoai cong lien tuc nen anh sang chay muot
    e0 = np.where(g > 0, g / 17.6, g / 15.8); e1 = a / I(g, [-16, -4, 8, 18], [15.4, 16.6, 16, 11.6]); q = (np.abs(e0)**2.3 + np.abs(e1)**2.3)**(1 / 2.3); H = 11.2 * np.clip(1 - np.clip(q, 0, 1)**2.9, 0, 1)**.62; H = H - np.clip(g - 5, 0, 20) * .1
    m = (q < 1) & (k > 0) & (k < np.maximum(H, 0)) & (q < 1 - np.clip(2.2 - k, 0, 3) * .05); s_ = m & ((k > H - 1.2) | (q > .93))
    put(m, 92); put(s_, 91); put(s_ & (k > 5), 90); put(s_ & (k > 8.4), 89); put(s_ & (k < 2.2), 95)
    put(s_ & (abs(k - 3.4) < .4) & (g < 9), 94)                                                             # duong duc
    # ma giap truoc: hai cum gach giap om theo vom, moi ben ba vien
    th = np.degrees(np.arctan2(y, g * .94))
    for s in (-1, 1):
        for j in range(3):
            c = s * (29 + 19 * j); w = np.radians(th - c) * np.hypot(g, y); b = (abs(w) < 2.7) & (q > .84) & (q < 1.07) & (k > 1.6) & (k < 7.4 - np.clip(q - .96, 0, 1) * 16); put(b, 56); put(b & (k > 6.4 - np.clip(q - .96, 0, 1) * 16), 53); put(b & (q > 1.03) & (k < 6), 55); put(b & (k < 2.4), 58)
    # tam mau phe hai ben suon sau, ngoi sao vang
    for s in (-1, 1):
        b = (q > .82) & (q < 1.055) & (y * s > 5) & (g > -10.9) & (g < -1.1) & (k > 1.6) & (k < 9 - np.clip(q - .94, 0, 1) * 12); put(b, 22); put(b & ((g > -1.8) | (g < -10.2)), 57); put(b & (k > 7.9 - np.clip(q - .94, 0, 1) * 12), 20); put(b & star(g + 6, k - 4.9, 3.7), 179)
    # hom do sau thap, hai ong khoi
    b = (g < -11.4) & (g > -19.4) & (a < 11 - np.clip(-16.6 - g, 0, 9) * .5) & (k > 1.4) & (k < 7.4); put(b, 93); put(b & (k > 6.5), 90); put(b & (abs(k - 4.4) < .45), 57); put(b & (abs(a - 5.4) < .5), 57); put(b & (g < -18.4) & (a < 4.4) & (k > 2.4) & (k < 6), 57)
    for s in (-1, 1):
        t = seg(p, None, (-17.4 + TF, s * 7.6, 23.4), (-11.4 + TF, s * 7.6, 23.4), 1.5); put(t, 60); put(t & (z > 24.2), 54)
    # vom chi huy lech trai voi khe nhin, dai lien nang; cua nap dan ben phai
    c = np.hypot(g + 3.4, y + 5.8); t = c < 4.7; put(t & (k > 7) & (k < 12.4), 92); put(t & (c > 3.7) & (k > 7) & (k < 12.4), 91); put(t & (c > 3.7) & (k > 9.6) & (k < 11.4) & (np.cos(np.arctan2(y + 5.8, g + 3.4) * 7) > -.1), 57); put(t & (k > 11.5) & (k < 12.6), 89); put((c < 3) & (k > 12.2) & (k < 13.4), 90); put((c < 3) & (abs(y + 5.8) < .4) & (k > 12.2) & (k < 13.4), 57)
    c = np.hypot(g + 4.6, y - 5.8); t = c < 3.7; put(t & (k > 8) & (k < 11.6), 91); put(t & (k > 10.8) & (k < 11.6), 89); put((abs(c - 3.4) < .4) & (k > 9) & (k < 11.6), 57)
    b = (abs(g - .6) < 2) & (abs(y + 5.8) < 1.3) & (k > 12) & (k < 15.4); put(b, 57); put(b & (k > 14.6), 54); put(seg(p, None, (.6 + TF, -5.8, 29.4), (12.6 + TF, -5.8, 30.2), .85), 57); put((abs(g - .4) < 1.5) & (y > -4.6) & (y < -2.6) & (k > 12.6) & (k < 15), 73)
    # kinh ngam va den hong ngoai canh nong
    b = (abs(g - 5.4) < 2.4) & (abs(y - 4.6) < 1.9) & (k > 7) & (k < 11.6 - np.clip(3.8 - g, 0, 9) * .7); put(b, 92); put(b & (k > 10.6 - np.clip(3.8 - g, 0, 9) * .7), 89); put(b & (g > 7.1), 57); put(b & (g > 7.1) & (abs(y - 4.6) < 1.1) & (k > 8.8) & (k < 10.8), 249)
    r = np.hypot(y - 7.6, z - 23.4); b = (f > 13.2) & (f < 17) & (r < 3); put(b, 57); put(b & (z > 25.4), 54); put(b & (f > 16.1) & (r < 2.2), 40); put(b & (f > 16.1) & (r < 1.2), 33); put((f > 9) & (f < 14) & (abs(y - 7.6) < .9) & (abs(z - 22.4) < .9), 57)
    q2 = np.hypot(g + 14.6, y - 9); put((q2 < 1.2) & (z > 21) & (z < 24), 60); put((q2 < .6) & (z > 21) & (z < 34), 57)
    # ma phao: khoi duc mau phe thon ve truoc
    w = (z - GZ) / .86; a = abs(y) / .86; core = np.hypot(a, w); r8 = np.maximum(np.maximum(a * .84, abs(w)), (a * .84 + abs(w)) * .76); rm = I(f, [9, 14.6, 18.6, 23.4], [6.2, 6.2, 5.2, 3.7]); b = (f > 9) & (f < 23.4) & (r8 < rm); put(b, 92); put(b & (w > rm - 1.1), 90); put(b & (w < -rm * .45), 95); t = b & (f > 15.4) & (f < 21.2); put(t, 21); put(t & (w > rm - 1.1), 19); put(t & (w < -rm * .45), 24); put(b & ((abs(f - 15) < .5) | (abs(f - 21.6) < .5)), 57); put(b & (f > 22.5), 57)
    # nong: ong bao day, ba dai kep, ong hut khoi, loa giam giat hai buong
    w = (z - GZ) / .7; a = abs(y) / .7; core = np.hypot(a, w)      # thu mat cat nong cho gan ty le xe cua Mental Omega va M1 Abrams, giu chieu dai (docs/WORKFLOW.md)
    c = (f > 23) & (f < GF); b = c & (core < 2.75 - np.clip(f - 24, 0, 30) * .012); put(b, 54); put(b & (w > 1.1), 50); put(b & (w < -1), 58)
    b = c & (f > 31.4) & (f < 38.4) & (core < 3.7 - np.clip(abs(f - 34.9) - 2.4, 0, 9) * .7); put(b, 93); put(b & (w > 1.8), 91); put(b & (w < -1.6), 95)
    for q in (27.2, 41.6): put(c & (abs(f - q) < .7) & (core < 3.1), 57)
    b = c & (f > GF - 6.6) & (a < 3.9 - np.clip(abs(w) - 1.6, 0, 9) * .7) & (abs(w) < 3.1); put(b, 56); put(b & (w > 2.3), 52); put(b & (w < -2), 59); put(b & ((abs(f - GF + 4.6) < .8) | (abs(f - GF + 2) < .8)) & (a > 1.7) & (abs(w) < 2.4), 62); put((f > GF - 1.3) & (f < GF) & (core < 1.7), 62)
    return olive(C), (f, y), 14.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('svrhn', hull()), ('svrhntur', turret())): emit(out, nn, n, C, fy, z0)
    print('FLH', *(round(6.034 * v) for v in (GF, 0, GZ)), sep=',')
