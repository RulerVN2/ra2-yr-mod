"""Prism Gunship (ID EUPGS, chi European Coalition): phao ham bay hai duoi mang thap Prism. Y tuong, ten va bo cuc tu goi cua tac gia mod, hinh tac lai tu dau.
Giu net rieng cua goi: mui nhon, hai dong co ong bat giac, hai can duoi noi bang canh ngang, thap bat giac co vom lang kinh sau gan va nong hai ray.
Doi: hop ten lua tu duoi canh len hai ma thap, vi game quay moi diem ban theo thap; nong ngan lai cho dung ty le chung (docs/WORKFLOW.md).
Don vi do la don vi game, f huong ra truoc. Chay: python3 tools/make_prism_gunship.py <data.json co nn> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg

BY, EY, EF, EZ = 17.6, 29.4, 3.0, 11.6                  # can duoi; dong co: ngang, doc, cao
TZ, GZ, GT = 17.6, 25.0, 31.6                           # chan thap, do cao nong, dau lang kinh
MF, MY, MZ = 7.6, 14.6, 25.4                            # mieng hop ten lua
BR, MD, DK = 15, 81, 193                                # ba muc sang cua lang kinh

def o8(a, b, k=.735): a, b = abs(a), abs(b); return np.maximum(np.maximum(a, b), (a + b) * k)

def hull():
    f, y, z = grid(47, 47, 41, 0, 32); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # canh giua: hop day noi than, can duoi va dong co; mep truoc vat cheo
    le = 15.5 - np.clip(a - 8, 0, 40) * .26; te = -13 + np.clip(a - 16, 0, 40) * .34; zt = 15.6 - np.clip(a - 14, 0, 40) * .10 - np.clip(f - le + 5, 0, 9) * .55; zb = 8.6 + np.clip(f - le + 5, 0, 9) * .42 + np.clip(te + 4 - f, 0, 9) * .4
    w = (f < le) & (f > te) & (a < 27) & (z > zb) & (z < zt); r = w & (z > zt - .9); put(w, 93); put(r, 90); put(w & (z < zb + .9), 95); put(w & (f > le - 1.3) & (abs(z - 12) < 1), 57)
    for q in (12.6, 22.4): put(r & (abs(a - q) < .45), 57)
    v = r & (a > 13.6) & (a < 21.6) & (f > -8) & (f < -2.6); put(v, 57); put(v & (np.floor(f * .8) % 2 == 0), 61)
    q = r & (a > 13.8) & (a < 21.4) & (f > 1.6) & (f < 8.4); put(q, 19); put(q & (abs(f - 5) < .4), 57)
    # than: mui nhon chuc xuong, buong lai kinh toi co khung, lung phang do thap
    hw = I(f, [-20, -16, 8, 20, 31, 39, 44], [5.4, 8.8, 9.4, 8.8, 7, 4.8, 2.6]); zu = I(f, [-20, -16, 12, 21, 31, 39, 44], [13.6, 17.4, 17.8, 17.4, 14.6, 11.4, 8.8]); zl = I(f, [-20, -13, 16, 28, 38, 44], [9.4, 5.2, 4.4, 4.4, 4.8, 5.6])
    c, h = (zu + zl) / 2, (zu - zl) / 2; s = np.maximum(np.maximum(a / hw, abs(z - c) / h), (a / hw + abs(z - c) / h) * .70); m = (f > -20) & (f < 44) & (s < 1)
    e = m & (s > 1 - 1.15 / np.minimum(hw, h)); up = (z - c) / h; put(m, 92); put(e & (up > .42), 89); put(e & (abs(up) <= .42), 91); put(e & (up < -.42), 94); put(e & (up < -.8), 95); put(e & (up > .86), 90)
    for q in (18.4, 34.2): put(e & (abs(f - q) < .45), 57)
    put(e & (abs(up - .42) < .06) & (f < 34), 88)
    k = m & (f > 20) & (f < 32.6) & (z > I(f, [20, 32.6], [14.4, 9.6])) & (up > .1); ke = k & (s > 1 - 1.4 / np.minimum(hw, h)); put(k, 198); put(ke, 198); put(ke & (up > .5), 197); put(ke & (up > .72) & (abs(a - 2.6) < .9), 194)       # kinh buong lai
    for q in (20.5, 24.6, 28.8, 32.2): put(ke & (abs(f - q) < .45), 90)
    put(ke & (a < .5), 90); q = e & (f > 35) & (f < 38.2) & (up > -.3); put(q, 19); q = e & (f > 41.2); put(q, 57); put(e & (f > 38.8) & (f < 40.6) & (abs(up + .1) < .3) & (a > 2.4), 33)
    for q in (1, -1): t = np.hypot(f - 14.6, y - q * 5.4); put((t < 1.5) & (z > 16) & (z < 18.6), 57); put((t < .9) & (z > 17) & (z < 18.9), 90)                                             # vong mui mau phe
    q = e & (f > 6) & (f < 17.6) & (abs(up) < .38); put(q, 19); put(q & (abs(f - 11.8) < .4), 57)
    q = np.sqrt((f - 29)**2 + y**2 + (z - 4)**2); put(q < 3, 57); put((q < 2.9) & (f > 29.8), 196); put((f > 27) & (f < 31) & (a < 2.4) & (z > 4) & (z < 6.4), 93)      # mat ngam duoi cam
    for q in (-1, 1): put(seg((f, y, z), None, (38, q * 3.4, 6.4), (45, q * 3.4, 6.4), .55), 57)
    # may phat sau than: canh tan nhiet, khe xa sang
    b = (f > -23.6) & (f < -14) & (a < 6.6 - np.clip(-20 - f, 0, 9) * .5) & (z > 8) & (z < 19.4 - np.clip(-18 - f, 0, 9) * .9); tb = b & (z > 18.4 - np.clip(-18 - f, 0, 9) * .9); put(b, 93); put(tb, 90); put(b & (a > 5.4 - np.clip(-20 - f, 0, 9) * .5), 91); put(b & (np.floor(f * .62) % 2 == 0) & (a > 3) & (z > 10), 57); rr = b & (f < -22.6); put(rr & (a < 4.4) & (z > 9.6) & (z < 13), 57); put(rr & (a < 3.6) & (z > 10.4) & (z < 12.2), MD)
    # hai can duoi: ong vat canh, vong noi, ong bao mau phe, khe sang doc suon
    d = o8(y - np.sign(y) * BY, (z - 13.2) * .95); R = I(f, [-41, -36, -10, 8, 13], [3, 3, 3.9, 4.3, 2.6]); m = (f > -41) & (f < 13) & (d < R); o = m & (d > R - 1.1); put(m, 92); put(o & (z > 14.8), 89); put(o & (abs(z - 13.2) <= 1.6), 91); put(o & (z < 11.6), 94)
    for q in (-12.8, -17, -26.4, -33.4): put(o & (abs(f - q) < .7), 57)
    q = o & (f > -25.7) & (f < -17.7); put(q, 19); put(q & (z < 11.6), 22); put(q & (abs(f + 21.7) < .35), 57)
    put(o & (f > -32.4) & (f < -27.4) & (abs(z - 13.2) < .9), 57); put(o & (f > -31.8) & (f < -28) & (abs(z - 13.2) < .5), MD)
    # duoi: canh ngang noi hai can, hai vay dung nga ra ngoai, den hieu o dinh vay
    lt = -33.6 - np.clip(a - 4, 0, 40) * .10; t = (a < 21) & (f < lt) & (f > -45.6) & (abs(z - 14.8) < I(f, [-45.6, -40, -34], [.7, 1.5, 1.2])); rf = t & (z > 14.8); put(t, 92); put(rf, 89); put(t & (z < 14.2), 94); put(rf & (abs(f + 42.4) < .4), 57); q = rf & (a > 6) & (a < 12.4) & (f < -36) & (f > -41); put(q, 91); put(q & (abs(a - 9.2) < .4), 57); put(rf & (f > lt - 1), 88)
    for q in (0, 13.4): put(rf & (abs(a - q) < .4) & (f < -36), 57)
    q = (a < 2.2) & (f > -44) & (f < -36.6) & (z > 14) & (z < 17.6 - np.clip(-41 - f, 0, 9) * .5); put(q, 93); put(q & (z > 16.6 - np.clip(-41 - f, 0, 9) * .5), 90); put(q & (f > -37.4), 196)
    u = a - 19.2 - (z - 13) * .24; q0 = I(z, [8, 13, 31], [-36, -31.6, -40.6]); q1 = I(z, [8, 13, 31], [-43, -45.8, -46]); v = (abs(u) < I(z, [8, 14, 31], [1, 1.5, .8])) & (z > 8) & (z < 30.6) & (f < q0) & (f > q1); put(v, 91); put(v & (f > q0 - 1.1), 88); put(v & (abs(f - q1 - 3) < .4) & (z > 14), 57)
    q = v & (z > 21) & (z < 28.4); put(q, 19); put(q & (z < 21.9), 57); put(v & (z > 28.4), 89); put(v & (z > 29.4) & (f < q1 + 1.8), 200); put(v & (z < 10), 95)
    # dong co ong bat giac: vong hut truoc, canh quat, bang mau phe, khe luc day sang duoi bung, mieng xa sau
    u, w = y - np.sign(y) * EY, z - EZ; d = o8(u, w); g = f - EF; R = I(g, [-16.4, -12, -7, 9, 13.4], [4.6, 6.2, 7.6, 7.6, 6.8]); m = (g > -16.4) & (g < 13.4) & (d < R); o = m & (d > R - 1.2)
    put(m, 57); put(o, 91); put(o & (w > 3.4), 89); put(o & (w < -3), 94); put(o & (w > R * .93), 90); put(o & (abs(abs(u) - abs(w) * 1.0) < .5) & (w > 0), 88)
    for q in (9.4, 3.4, -4.4, -10): put(o & (abs(g - q) < .5), 57)
    q = o & (g > -3.9) & (g < 2.9) & (w > -3); put(q, 19); put(q & (w > R * .93), 17); q = o & (g > 9.9); put(q, 60); put(q & (g > 12.4), 88)
    i = (d < R - 1.6) & (g < 13.4); th = np.degrees(np.arctan2(w, u)) % 45; put(i & (g > 9.6), 0); fan = i & (g > 8.6) & (g < 9.8); put(fan, 57); put(fan & (th < 20), 61); hb = np.hypot(u, w) < I(g, [8, 12.6], [2.6, .6]); put(hb & (g > 8) & (g < 12.6), 90)
    e = (d < R - 1.4) & (g < -15.4) & (g > -16.4); put(e, DK); put(e & (d < R - 2.2), MD); put(e & (d < 1.4), BR)
    for q in (-6.8, 6.2): s_ = o & (w < -5.4) & (abs(g - q) < 1.7); put(s_, 57); put(s_ & (abs(g - q) < 1.1) & (abs(u) < 2.6), MD)
    q = o & (g > -9.4) & (g < -5) & (u * np.sign(y) > 5) & (abs(w) < 1.8); put(q, 57); put(q & (np.floor(g * .9) % 2 == 0), 61)
    # tam giap ngoai cua dong co
    p = a - EY - 9.2; q = (abs(p) < 1.7) & (g > -10 + abs(w + 1) * .7) & (g < 8.4 - abs(w + 1) * .7) & (w > -5) & (w < 3.4); put(q, 92); put(q & (p > .6), 91); put(q & (w > 2.4), 88); put(q & (p > .6) & (w < -4), 95); put(q & (p > .6) & (g > 2) & (g < 5.4) & (abs(w + 1) < 1.4), 184); put(q & (p > .6) & (abs(g + 1.4) < .4), 57); put((abs(p + 2) < 1.4) & (abs(g + .8) < 4) & (abs(w + 1) < 1.6) & (C == 0), 57)
    # vong do thap
    r = np.hypot(f, y); put((r < 12.4) & (z > 16) & (z < 18.4), 57); put((r < 11.6) & (r > 10.4) & (z > 17.4) & (z < 18.4), 93)
    return C, (f, y), 0.

def turret():
    f, y, z = grid(18, 34, 20, TZ, 38.4); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - TZ
    # thap bat giac hai tang, suon vat
    oc = o8(f, y); R = 12 - np.clip(k - 3.6, 0, 9) * .62 - np.clip(1.8 - k, 0, 3) * .8; m = (oc < R) & (k < 9.6); sd = m & (oc > R - 1.1); rf = m & (k > 8.7); th = np.degrees(np.arctan2(a, f)); fr = th < 62
    put(m, 92); put(sd, 91); put(sd & fr, 90); put(sd & (k < 1.8), 95); put(sd & (abs(k - 3.6) < .5), 88); put(rf, 89)
    for t in (22.5, 67.5, 112.5, 157.5): put(sd & (abs(th - t) < 2.2) & (k > 3.6), 88)
    q = sd & (th > 116) & (th < 154) & (k > 4.4) & (k < 8.2); put(q, 19); q = sd & (th > 160) & (k > 3) & (k < 7); put(q, 57); put(q & (np.floor((y + 30) * .8) % 2 == 0), 61)
    # vom lang kinh: de den, sau gan thep, kinh sang dan len dinh
    r = np.hypot(f + .6, y); al = np.degrees(np.arctan2(y, f + .6)) % 60; e = np.sqrt((f + .6)**2 + y**2 + ((z - TZ - 9) * .92)**2); D = 8; put((r < 9.2) & (k > 8.8) & (k < 10.6), 57); d = (e < D) & (k > 9); s = d & (e > D - 1.1); h = k - 9
    put(d, DK); put(s, 195); put(s & (h > 2.4), DK); put(s & (h > 3.8), 192); put(s & (h > 5.2), MD); put(s & (h > 3) & (al > 24) & (al < 32) & (f > -2), BR); put(s & (al < 7) & (h > .8), 90); put(s & (al > 7) & (al < 11) & (h > .8), 57); put(s & (abs(h - 1.4) < .6), 91); put((r < 2.6) & (h > 7.4) & (h < 9.3), 57); put((r < 1.6) & (h > 8) & (h < 9.9), BR)
    # hai hop sau ong ten lua tren ma thap
    for t in (-1, 1):
        v = y - t * MY; w = z - MZ; bx = (abs(v) < 3.2) & (f > -8.4) & (f < MF - .6 - np.clip(w - 1.6, 0, 9) * .5) & (abs(w) < 3.6); put(bx, 92); put(bx & (v * t > 2.2), 91); put(bx & (w > 2.6), 89); put(bx & (w < -2.6), 95); q = bx & (f > -5) & (f < 1.6) & ((v * t > 2.2) | (w > 2.6)); put(q, 19); put(bx & (abs(f - 2.6) < .4), 57); put(bx & (f < -7.6) & (abs(v) < 2.2) & (abs(w) < 2.4), 57)
        fa = (abs(v) < 3.2) & (abs(w) < 3.4) & (f > MF - 2.4) & (f < MF - .6); put(fa, 57)
        for q in (-1.5, 1.5):
            for p in (-2.2, 0, 2.2): t0 = np.hypot(v - q, w - p); put((t0 < 1.05) & (f > MF - 2) & (f < MF), 60); put((t0 < .62) & (f > MF - 2) & (f < MF + .1), 184)
        put((abs(a - 11.4) < 1.6) & (abs(f + 1.4) < 3.4) & (abs(w) < 1.8) & (C == 0), 57)
    # khoi goc nong va hai ray om dai tinh the
    w = z - GZ; q = (f > 7) & (f < 14.6) & (o8(y, w) < I(f, [7, 11, 14.6], [5.2, 4.8, 3.8])); put(q, 19); put(q & (w > I(f, [7, 11, 14.6], [4.2, 3.8, 2.8])), 17); put(q & (w < -2.4), 22); put(q & (abs(f - 12) < .5), 57)
    c = (f > 14) & (f < GT - 3) & (a < 1.1) & (abs(w) < 1.4); put(c, DK); put(c & (w > .3), MD); put(c & (np.floor((f - 14) / 2.6) % 2 == 0) & (abs(w) < .9), BR)
    for t in (-1, 1):
        v = y - t * 2.4; rl = (f > 13.6) & (f < GT - 1.4 - np.clip(-w, 0, 9) * .4) & (abs(v) < 1.15) & (abs(w) < 1.9); put(rl, 92); put(rl & (w > .9), 88); put(rl & (w < -1), 95); put(rl & (f > GT - 5.4) & (f < GT - 3), 19)
        for q in (18, 23): put(rl & (abs(f - q) < .5), 57)
    for q in (16.6, 21.4): put((abs(f - q) < .8) & (a < 3) & (w < -.8) & (w > -2.6), 57)
    e = (f > GT - 4) & (f < GT) & (o8(y, w) < I(f, [GT - 4, GT - 2.4, GT], [1.3, 1.9, .5])); put(e, MD); put(e & (abs(y) < .8), BR)
    # anten sau thap
    q = np.hypot(f + 9, y - 5); put((q < 1.2) & (k > 8) & (k < 11), 57); put((q < .55) & (k > 9) & (z < 36.4), 57); put((q < .8) & (z > 35) & (z < 36.8), 200)
    return C, (f, y), TZ

FLH = dict(beam=(GT, 0, GZ), msl=[(MF, s * (MY + q), MZ + p) for q, p in ((-1.5, 2.2), (1.5, 0), (-1.5, -2.2)) for s in (1, -1)])

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('eupgs', hull()), ('eupgstur', turret())): emit(out, nn, n, C, fy, z0)
    r = lambda p: ','.join(str(round(6.034 * v)) for v in p); print('tia', r(FLH['beam']), 'ten lua', *map(r, FLH['msl']))
