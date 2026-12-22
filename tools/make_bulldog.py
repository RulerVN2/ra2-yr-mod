"""Dung xe tang Bulldog cua My: than thap co vay suon, thap bo tron, nong to co dau giam giat.
Giu dang, kich thuoc va diem ban cua mau dau tien; mang phang, mau phe gom thanh vach. f huong ra truoc, goc toa do o truc thap.
Chay: python3 tools/make_bulldog.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg

MZ, GZ = 38.3, 18.25                                                    # dau nong va do cao nong
def body():
    f, y, z = grid(27, 27.4, 18.6, 0, 16.4); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # xich, banh ti
    e = np.clip(abs(f) - 19.5, 0, 9); lo = e * .8; hi = 9.4 - e * .2; tr = (abs(f) < 26.6) & (a > 10.8) & (a < 17) & (z >= lo) & (z < hi); ed = tr & ((z < lo + 1.4) | (abs(f) > 25.4))
    put(tr, 60); put(ed, 57); put(ed & (np.floor((f + z * .6) / 1.5) % 2 == 0), 54)
    for k in (-23, -16.2, -9.7, -3.2, 3.3, 9.8, 16.3, 23):
        big = abs(k) < 20; r = np.hypot(f - k, z - (3.7 if big else 5.8)); s = (a > 16) & (a < 17.4); R = 3.0 if big else 2.2; put(s & (r < R), 57); put(s & (r < R - .7), 92); put(s & (r < R - 1.5), 57); put(s & (r < .8), 89)
    # vay suon: sau tam giap, hai tam mau phe
    top = I(f, [-26.4, -23, 20, 26.4], [11.6, 13, 13, 10.4]); b = np.clip(a - 16.4, 0, 9) * .9; sk = (f > -26.4) & (f < 26.4) & (a > 10) & (a < 18.1) & (z > 6.2 + np.clip(f - 19, 0, 9) * .25) & (z < top - b); o = sk & (a > 17.2)
    put(sk, 91); put(sk & (z > top - .8 - b), 89); put(o & (z < 7.2), 95); put(o & (z > 8) & (z < 10.8) & (((f > -17) & (f < -9.6)) | ((f > 7.8) & (f < 16.2))), 19)
    for k in (-17.6, -8.8, 0, 7.2, 17): put(sk & (abs(f - k) < .4), 57)
    # than: mui vat, san phang
    top = I(f, [-26.4, -25, 9.5, 26.4], [12.6, 14.4, 14.4, 7.8]); low = I(f, [-26.4, 19, 26.4], [4, 3.2, 5.6]); hw = 12.4 - np.clip(z - 12, 0, 9) * .6; h = (f > -26.4) & (f < 26.4) & (a < hw) & (z < top) & (z > low); rf = h & (z > top - .9)
    put(h, 92); put(rf, 90); put(h & (z < 5.4), 95); gl = rf & (f > 10); put(gl, 91); put(gl & (abs(a - 5.4) < 1.6) & (f > 13) & (f < 23), 19)
    for k in (10.6, 23.8): put(gl & (abs(f - k) < .4), 57)
    put(gl & (abs(a - 9.2) < .35) & (f < 23.6), 57); dr = np.hypot(f - 14.8, y); put(gl & (dr < 2.8), 93); put(gl & (dr < 2.8) & (dr > 2.2), 57); put(gl & (abs(f - 17.4) < .5) & (a < 1.6), 196)
    for s in (-1, 1):
        lp = (abs(y - s * 10.4) < 1.6) & (f > 21.6) & (f < 26) & (z > 8.6) & (z < 11.8); put(lp, 57); put(lp & (f > 25) & (abs(y - s * 10.4) < 1) & (z > 9.2) & (z < 11), 33)
        put((np.hypot(f - 26.2, z - 6.8) < 1.1) & (abs(y - s * 5) < .7), 57); put((f < -25.8) & (f > -27) & (abs(y - s * 10.6) < 1.1) & (abs(z - 10.6) < 1), 200)
        bx = (f > -23) & (f < -13.6) & (abs(y - s * 14.4) < 2.4) & (z > 12) & (z < 15.4); put(bx, 93); put(bx & (z > 14.6), 90); put(bx & (abs(f + 18.3) < .35), 57)
    # khoang may sau: hai o luoi, ong xa
    dk = rf & (f < -13.4) & (f > -24.4) & (a > .8) & (a < 9); put(dk, 60); put(dk & (np.floor(f * .85) % 2 == 0), 57)
    rr = h & (f < -25.6); put(rr & (a < 8.6) & (z > 6) & (z < 12), 60); put(rr & (a < 8.6) & (z > 6) & (z < 12) & (np.floor(z * .9) % 2 == 0), 57)
    put((np.hypot(f + .5, y) < 10.6) & (z > 13.6) & (z < 14.9), 57); return C, (f, y), 0.

def turret():
    f, y, z = grid(18, 39, 12, 14, 34); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - 14; p = (f, y, z)
    tp = I(f, [-16, -12, 3, 12], [7.4, 8.4, 8.4, 5.4]); hw = I(f, [-16, -10, 2, 12], [7.4, 10.4, 10.2, 3.8]) - abs(k - 3) * .5; m = (k > .3) & (k < tp) & (a < hw) & (f > -16) & (f < 12 - np.clip(k - 3, 0, 9) * .5); rf = m & (k > tp - .8)
    put(m, 91); put(rf, 89); put(m & (k < 1.4), 95); put(m & (a > hw - 1.1) & (f > -8.4) & (f < -.6) & (k > 1.6), 19)                       # vach mau phe hai ben thap
    for q in (-9, 0): put(m & (abs(f - q) < .4) & (k > 1.4), 57)
    put(m & (f < -15.2) & (a < 5.6) & (k > 1.8) & (k < 6), 57); rk = (f < -14) & (f > -17.6) & (a < 6.4) & (k > 1) & (k < 4.6); put(rk, 93); put(rk & (k > 3.8), 90); put(rk & (f < -16.9) & (np.floor((y + 30) / 1.5) % 2 == 0), 57)
    # khien nong, nong, dau giam giat
    mt = (f > 8) & (f < 13.6) & (a < 3.6 - np.clip(f - 11, 0, 9) * .3) & (abs(z - GZ) < 2.9 - np.clip(f - 11, 0, 9) * .3); put(mt, 94); put(mt & (z > GZ + 1.7), 92)
    r = np.hypot(y, z - GZ); put((f > 12) & (f < 36) & (r < 1.45), 57); put((f > 13) & (f < 19) & (r < 1.95), 92); put((f > 13) & (f < 19) & (r < 1.95) & (z > GZ + .9), 90)
    put((f > 21) & (f < 27) & (r < 1.9), 19); put(((abs(f - 20.6) < .5) | (abs(f - 27.4) < .5)) & (r < 2.1), 60)
    hd = (f > 33.2) & (f < MZ) & (r < 2.5); put(hd, 57); put(hd & (abs(f - 35.6) < .6) & (a > 1), 0); put(hd & (abs(f - 33.7) < .5), 60); put((f > MZ - 1) & (r < 1.1), 54)
    # noc: cua truong xe, kinh ngam, sung phu, ang ten
    hc = np.hypot(f + 5, y - 4); put((hc < 3.2) & (k > 7.4) & (k < 10), 92); put((hc < 3.2) & (k > 9.2) & (k < 10), 89); put((hc < 1.9) & (k > 9.6) & (k < 10.4), 57)
    si = (abs(f - .8) < 1.9) & (abs(y + 4) < 1.9) & (k > 7) & (k < 11); put(si, 91); put(si & (k > 10.2), 89); put((f > 2) & (f < 3) & (abs(y + 4) < 1.3) & (k > 8.4) & (k < 10.2), 200)
    lh = np.hypot(f + 6, y + 4); put(rf & (lh < 2.6), 93); put(rf & (lh < 2.6) & (lh > 2), 57)
    for s in (-1, 1):
        put((np.hypot(f + 13.4, y - s * 4.6) < .55) & (k > 7) & (k < 19.4), 57); put((np.hypot(f + 13.4, y - s * 4.6) < .95) & (k > 7) & (k < 10), 60)
        for j in range(3): C[seg(p, None, (4.6 - j * 1.7, s * (8.2 + j * .6), 18.6), (6.8 - j * 1.7, s * (9.4 + j * .6), 19.8), .7)] = 57
    return C, (f, y), 14.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('usbdg', body()), ('usbdgtur', turret())): q = (C >= 88) & (C < 95); C[q] += 1; emit(out, nn, n, C, fy, z0)
    print('FLH', *(round(6.034 * v) for v in (MZ, 0, GZ)), sep=',')
