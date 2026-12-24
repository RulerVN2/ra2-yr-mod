"""Jaguar Tank cua Latin Union (ID LTJAG), xe tang chu luc re va nhanh, dung lai tu dau theo tranh cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: thap vom tron, bat che nong, loa giam giat hai buong, nam banh lo ngoai voi khe rong sau banh dau, vet ran ri, soc do tren chan bun, sao do ben thap, sung may tren cua nap dan,
cuon bat va thung go, banh du phong. Hai thung dau sau duoi trong tranh da bo theo y chu mod. Nong thu ve dung ti le trong game (docs/WORKFLOW.md).
Don vi do la don vi game, f huong ra truoc, y duong la ben trai xe. In ra diem ban (FLH). Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_jaguar.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_apocalypse import tan
from make_rhino import olive, star

ZT, GZ, GF, TF = 14.2, 20.0, 47.0, 1.5                                 # san thap, truc nong, dau nong, tam thap
VAI, GO = (106, 107, 109), (107, 108, 109)                             # vai bat, go

def ranri(C, f, y, z):
    """mang ran ri reu sam va nau dat tren giap, mep mem nhu trong tranh"""
    n = np.sin(f * .27 + y * .19 + .6) + np.sin(y * .33 - z * .3 + f * .13) + np.sin(z * .37 + f * .21 - 1.4); m = (C >= 88) & (C <= 92)
    a = m & (n > .7); C[a] = np.array([108, 109, 109, 109, 110], np.uint8)[C[a] - 88]; return C

def cuon(put, p, a, b, r, mau=VAI):
    """cuon bat co hai dai buoc"""
    q = seg(p, None, a, b, r); put(q, mau[1]); put(q & (p[2] > a[2] + r * .4), mau[0]); put(q & (p[2] < a[2] - r * .4), mau[2]); v = np.array(b, float) - a; t = sum((p[i] - a[i]) * v[i] for i in range(3)) / (v @ v)
    for k in (.25, .75): put(q & (abs(t - k) < .07), 57)

def hom(put, p, f0, f1, y0, y1, z0, z1, mau):
    f, y, z = p; q = (f > f0) & (f < f1) & (y > y0) & (y < y1) & (z > z0) & (z < z1); put(q, mau[1]); r = q & (z > z1 - .9); put(r, mau[0]); put(q & ((f < f0 + .5) | (f > f1 - .5)) & ~r, mau[2]); put(q & (abs(z - z1 + 1.3) < .4), 57)
    for k in (.28, .72): put(q & (abs(f - f0 - (f1 - f0) * k) < .4), 57)

def hull():
    f, y, z = grid(34, 34, 20.5, 0, 22); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    tracks(put, f, a, z, 28.4, (), 10.4, 18.6)
    for k in (-23.6, 24.4): r = np.hypot(f - k, z - 6); w = (a > 17.6) & (a < 19.2); put(w & (r < 3.2), 57); put(w & (r < 2.4) & (np.cos(np.arctan2(z - 6, f - k) * 6) > -.2), 91); put(w & (r < 1), 88)
    for k in (17.4, 6.6, -1.8, -10.2, -18.6):                                                                 # nam banh lon, khe rong sau banh dau: net nhan ra cua xe
        r = np.hypot(f - k, z - 4.3); w = (a > 17.6) & (a < 19.4); put(w & (r < 4.2), 57); put(w & (r < 3.3), 91); put(w & (r < 3.3) & (z > 5.4), 89); put(w & (r < 2), 94); put(w & (r < 1), 88); put(w & (r > 1.8) & (r < 3) & (np.cos(np.arctan2(z - 4.3, f - k) * 5) > .82), 57)
    # than hep giua hai xich, mui vat, san may phang
    top = I(f, [-28.6, -26.6, 10, 23, 28.6], [11.4, 13.6, 13.6, 9.6, 6.4]); low = I(f, [-28.6, -24, 21, 28.6], [6, 3.2, 3.2, 5.8]); h = (f > -28.6) & (f < 28.6) & (a < 11.4) & (z > low) & (z < top); rf = h & (z > top - .9); gl = rf & (f > 10)
    put(h, 92); put(h & (z < 5.4), 95); put(rf, 91); put(gl, 90); put(h & (f > 27.4), 93)
    put(rf & (abs(f - 10) < .45), 57); tan(put, gl, f, a, (12.4, 25.4), (3.4, 9.6))
    # chan bun mong chay suot xe, mui cong xuong; soc mau phe nhu tranh
    zt = I(f, [-31.6, -28, 21, 26.4, 30.8], [10.2, 12.8, 12.8, 11.6, 7.4]); m = (f > -31.6) & (f < 30.8) & (a > 10.8) & (a < 19.8) & (z > zt - 1.5) & (z < zt); put(m, 92); put(m & (z > zt - .8), 90); put(m & (a > 19.1), 88); put(m & (f > 29.8), 57)
    for s in (-1, 1): q = m & (abs(a - 15.4) < 2.1) & (f > 20.4) & (y * s > 0); put(q, 20); put(q & (f > 27), 22); put(q & (abs(abs(a - 15.4) - 1.9) < .3), 57)
    for k in (-14, 1.6, 18.4): put(m & (abs(f - k) < .4), 57)
    # tam chan nuoc, moc keo, cua lai xe ben trai, hai den co long sat, mot den tren chan bun
    v = (f > 20.6) & (f < 22) & (a < 11) & (z > top - .6) & (z < top + 1.7); put(v, 93); put(v & (z > top + .8), 88)
    for s in (-1, 1): k = np.hypot(f - 26, y - s * 6.6); q = (k < 1.7) & (z > top - .8) & (z < top + 1); put(q, 57); put(q & (k < .8), 53)
    c = np.hypot(f - 13.2, y - 5.4); q = gl & (c < 3.3); put(q, 57); put(q & (c < 2.7), 90); put((abs(f - 16.4) < .8) & (abs(y - 5.4) < 1.8) & (z > top - .5) & (z < top + 1.2), 57); put((f > 16.6) & (f < 17.3) & (abs(y - 5.4) < 1.2) & (z > top) & (z < top + .9), 196)
    for x, yy, zz in ((24.4, -8.4, 11.4), (24.4, -4.4, 11.2), (25.4, 15.4, 14.4)):
        d = np.hypot(y - yy, z - zz); q = (abs(f - x) < 1.7) & (d < 1.7); put(q, 57); put(q & (f > x + 1) & (d < 1.1), 181); put((abs(f - x) < .7) & (abs(y - yy) < .7) & (z < zz) & (z > zz - 4.2), 57)
    for yy in (-10.6, -6.4, -2.4): put(seg(p, None, (22.4, yy, 9.4), (26.8, yy, 12.6), .45), 55)
    # khay do ben trai: thung dung cu, hom go; ben phai: hai binh dau det, xeng, cap keo
    hom(put, p, 4.6, 15.4, 12.4, 18.6, 12.4, 16.4, (88, 91, 94)); hom(put, p, -7, 3, 12.6, 18.4, 12.4, 16.2, GO); hom(put, p, -14.6, -9, 12.4, 17.6, 12.4, 15.4, GO)
    for x0, x1 in ((4, 15), (-8, 2.6)): q = (f > x0) & (f < x1) & (y < -12) & (y > -18.8) & (z > 12.4) & (z < 16.6 - np.clip(-16.6 - y, 0, 9) * .9); put(q, 92); put(q & (z > 15.6), 89); w = q & (abs(f - (x0 + x1) / 2) < 1.7); put(w, 21); put(w & (z > 15.4), 19); put(q & (abs(abs(f - (x0 + x1) / 2) - 1.9) < .3), 57)
    q = seg(p, None, (-25, -15.4, 13.6), (-10.4, -15.4, 13.6), .8); put(q, GO[1]); put(q & (f < -21), 57)
    # san may: luoi toa nhiet, hai cua quat, ong xa ben trai
    q = rf & (f < -15) & (f > -25.6) & (a < 9.6); put(q, 57); put(q & (np.floor((f + 40) / 1.5) % 2 == 0), 92); put(q & (a < .6), 90)
    q = (abs(y - 18.6) < 1.8) & (f > -25.4) & (f < -17.6) & (abs(z - 11.4) < 1.8); put(q, 55); put(q & (np.floor((f + 40) / 1.2) % 2 == 0), 60)
    # duoi xe de tron (ban 123 bo hai thung dau): soc mau phe tren chan bun sau, den hau; banh du phong tren san may
    q = h & (f < -27.4); put(q, 95); put(q & (z > top - 1.6), 92); put(q & (z < 5.6), 57); put(q & ((abs(a - 5.6) < .4) | (abs(z - 9.6) < .35)), 57)
    for s in (-1, 1): put(seg(p, None, (-28.4, s * 8.6, 7.6), (-30.4, s * 8.6, 7), .9), 57)
    for s in (-1, 1):
        q = m & (abs(a - 15.4) < 2.1) & (f < -24.6) & (y * s > 0); put(q, 20); put(q & (z < 11.4), 22); put(q & (abs(abs(a - 15.4) - 1.9) < .3), 57)
        t = (abs(y - s * 15) < 1.8) & (f < -30.4) & (f > -32.4) & (abs(z - 9.6) < 1.1); put(t, 57); put(t & (f < -31.6) & (abs(y - s * 15) < 1.3) & (abs(z - 9.6) < .7), 200)
    r = np.hypot(f + 20.6, y - 9.4); q = (r < 4.8) & (z > 13.4) & (z < 16); put(q, 60); put(q & (r > 4.1), 57); put(q & (r < 2.9), 57); put(q & (r < 2.6) & (z > 15), 91); put(q & (r < 1) & (z > 15), 57)
    put((np.hypot(f - TF, y) < 13.4) & (z > 13) & (z < 14.8) & (a < 11.4), 57)
    C[:] = np.where((z > 8) & (f > -27.6), ranri(C.copy(), f, y, z), C); return olive(C), (f, y), 0.

def turret():
    f, y, z = grid(23, 49, 18, ZT - 1, 40); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); g = f - TF; k = z - ZT
    # vom duc hinh qua trung: tron deu, cao nhat hoi lech ve sau, chan om vao
    rx = np.where(g > 0, 15.8, 14.6); q0 = np.hypot(g / rx, y / 14.4); vom = lambda t: (q0**2.15 + np.clip((k - .8) / 10.4, 0, 2)**2.3 + np.clip(1.8 - k, 0, 2) * .05) < t
    m = vom(1) & (k > 0); o = m & ~vom(.82); put(m, 92); put(o, 91); put(o & (k > 6.4), 90); put(o & (k < 1.6), 95); put(o & (abs(k - 2.7) < .35), 94)
    # sao mau phe hai ben, tay vin
    for s in (-1, 1):
        u, v = g * .95 - 1.4, k - 5.4; q = vom(1.13) & ~vom(.8) & (y * s > 6) & (k > .8); put(q & star(u, v, 3.5), 20)
        for x in (-8.6, 7.6): put(seg(p, None, (x + TF - 1.8, s * 12.6 * np.sqrt(max(0, 1 - (x / 16)**2)), ZT + 6.4), (x + TF + 1.8, s * 12.4 * np.sqrt(max(0, 1 - (x / 16)**2)), ZT + 6.4), .55), 53)
    # bat che nong: khoi vai nhan, vien thep; nong, bau hut khoi, loa hai buong
    w = z - GZ; c = np.hypot(y, w); rm = I(f, [12, 16, 19.6, 22], [5.2, 4.7, 3.5, 2.6]); q = (f > 12) & (f < 22) & (np.hypot(y * .82, w) < rm); put(q, VAI[1]); put(q & (w > rm * .35), VAI[0]); put(q & (w < -rm * .4), VAI[2]); put(q & (np.sin(f * 2.1 + abs(y) * .8) > .72), VAI[2]); put((f > 12.6) & (f < 14.2) & (np.hypot(y * .82, w) < 5.5), 57)
    def ong(f0, f1, r, mau): q = (f > f0) & (f < f1) & (c < r); put(q, mau[1]); put(q & (w > r * .4), mau[0]); put(q & (w < -r * .4), mau[2]); return q
    ong(21, GF, 1.75, (89, 92, 95)); ong(34.4, 39.4, 2.3, (88, 91, 94)); ong(28.2, 29.4, 2.15, (52, 56, 60)); put((abs(f - 34.4) < .5) & (c < 2.4), 57)
    q = ong(GF - 5.6, GF, 2.65, (50, 55, 60)); put(q & ((abs(f - GF + 4) < .75) | (abs(f - GF + 1.8) < .75)) & (abs(w) < 1.7), 62); put((f > GF - 1.4) & (f < GF) & (c < 1.4), 62)
    # sung dong truc nho ben phai, kinh ngam
    q = seg(p, None, (13, -5.4, GZ + .4), (19.4, -5.4, GZ + .4), .8); put(q, 57)
    q = (abs(g - 8.2) < 1.8) & (abs(y - 5.4) < 1.7) & (k > 6) & (k < 10.8 - np.clip(7 - g, 0, 9) * .6); put(q, 92); put(q & (k > 9.8), 88); put(q & (g > 9.4) & (abs(y - 5.4) < 1.1) & (k > 8) & (k < 10), 196)
    # cua truong xe (trai) co khe kinh; cua nap dan (phai) voi sung may va hom dan
    t = np.hypot(g + 2.4, y - 5.2); q = (t < 4.4) & (k > 6) & (k < 11.8); put(q, 92); put(q & (t > 3.5) & (k > 9.2) & (k < 11) & (np.cos(np.arctan2(y - 5.2, g + 2.4) * 7) > 0), 57); put(q & (k > 11), 88); put((t < 3) & (k > 11.6) & (k < 12.8), 90); put((t < 3) & (abs(g + 2.4) < .4) & (k > 12) & (k < 13), 57)
    t = np.hypot(g + 1.6, y + 5.4); q = (t < 4) & (k > 6) & (k < 11.2); put(q, 91); put(q & (abs(t - 3.3) < .45), 57); put((t < 1.2) & (k > 10) & (k < 13.4), 57)
    h0 = ZT + 14.2; q = (abs(g + 1.4) < 3.2) & (abs(y + 5.4) < 1.15) & (abs(z - h0) < 1.2); put(q, 55); put(q & (z > h0 + .5), 51); q = seg(p, None, (TF + 1, -5.4, h0), (TF + 11.6, -5.4, h0 + .5), .75); put(q, 57); put(q & (z > h0 + .5), 53); put((abs(f - TF - 11.4) < .9) & (np.hypot(y + 5.4, z - h0 - .5) < 1.1), 57)
    q = (abs(g + .6) < 1.8) & (abs(y + 7.7) < 1.3) & (abs(z - h0 + .4) < 1.7); put(q, 73); put(q & (z > h0 + .5), 70)
    # sau thap: ba cuon bat, ang-ten
    cuon(put, p, (TF - 12.6, 10.6, ZT + 5.6), (TF - 16.4, 3.4, ZT + 5.6), 2.4); cuon(put, p, (TF - 16.4, -2.2, ZT + 5.2), (TF - 13.4, -9.8, ZT + 5.2), 2.2, (70, 73, 77)); cuon(put, p, (TF - 7.4, 12.8, ZT + 7), (TF - 12.4, 10.2, ZT + 7), 1.8, (70, 73, 77))
    r = np.hypot(g + 8.4, y + 8); put((r < 1.2) & (k > 5) & (k < 10.4), 60); put((r < .6) & (k > 8) & (z < 39), 57)
    return olive(ranri(C, f, y, z)), (f, y), ZT - 1

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('ltjag', hull()), ('ltjagtur', turret())): emit(out, nn, n, C, fy, z0)
    print('FLH', *(round(6.034 * v) for v in (GF, 0, GZ)), sep=',')
