"""Chrono Tank cua European Coalition (EUCHT, ban sau Chrono Warshop EUCHTL), tac tu dau theo dang mau nguoi choi dua: than thap co vay suon chia o,
thap bat giac doi vom, hai cum ba ong ben suon, nong cuon day co ba vuot hoi tu. Ban nang cap: vuot mo rong, loi sang hon, hai vong con quay om vom (cung kieu voi Chrono Warshop).
Don vi do la don vi game, f huong ra truoc. In ra diem ban (FLH).
Chay: python3 tools/make_chrono_tank.py <normals.json> <thu_muc_ra>   (than va thap tach san nen make_wrecks.py dung luon hai tep nay)
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks

GZ, GF, TF = 21.4, 48.0, -3.0                       # do cao nong, tieu diem ba vuot, tam thap theo chieu doc
SEG = (-30.4, -16.2, -1.6, 13.2, 31)                # bon doan vay suon

def hull():
    f, y, z = grid(33, 34, 22, 0, 19); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    tracks(put, f, a, z, 30.6, (-19.8, -12, -4.2, 3.6, 11.4, 19.2), 10.8, 18.2)
    # long than giua hai vay: mui vat, san sau co hai tu tru thoi gian
    top = I(f, [-31, -28.6, 9, 29.6], [11.4, 14, 14, 7.6]); low = I(f, [-31, -25, 21, 29.6], [7, 3.6, 3.6, 5.6]); h = (f > -31) & (f < 29.6) & (a < 11.4) & (z > low) & (z < top); rf = h & (z > top - .9); gl = rf & (f > 9)
    put(h, 93); put(h & (z < 5.8), 95); put(rf, 91); put(gl, 90)
    for q in (9.6, 17.4): put(rf & (abs(f - q) < .45), 57)
    v = gl & (f > 18.6) & (f < 21.4) & (a < 4.4); put(v, 57); put(v & (a < 3.8) & (f > 19.2) & (f < 20.8), 196)                              # khe nhin lai xe
    put(gl & (abs(a - 7) < 1.8) & (f > 10.8) & (f < 16.4), 57); put(gl & (abs(a - 7) < 1.8) & (f > 10.8) & (f < 16.4) & (np.floor(f * .8) % 2 == 0), 61)
    nz = h & (f > 27.4); put(nz & (a < 8.4), 57); put(nz & (abs(a - 3.4) < 1.6) & (z > 6.6) & (z < 8.4), 2); put(nz & (abs(a - 3.4) < .9) & (z > 6.8) & (z < 8.2), 9)
    # mang cay truoc mui
    pr = (f > 26) & (f < 32 - a * .2) & (a < 9.6) & (z > 4.4) & (z < 7.4 - np.clip(f - 28, 0, 9) * .4); put(pr, 92); put(pr & (z > 6.6 - np.clip(f - 28, 0, 9) * .4), 89); put(pr & (abs(a - 5) < .45), 57)
    # vay suon: khoi hop om kin xich, vat hai mat, bon doan roi nhau
    zt = I(f, [-31.6, -29, -25, 14, 26, 33], [12.2, 15, 16, 16, 13.4, 9.6]); zl = I(f, [-31.6, -24, 21, 33], [9.6, 5.4, 5.4, 8.2])
    wo = 21 - np.where(z > 11.6, (z - 11.6) * .95, (11.6 - z) * .26) - np.clip(f - 27, 0, 9) * .3 - np.clip(-28.6 - f, 0, 9) * .5
    m = (f > -31.6) & (f < 33) & (a > 9.8) & (a < wo) & (z > zl) & (z < zt); o = m & (a > wo - 1.1); r = m & (z > zt - .9); up = o & (z >= 11.6); lw = o & (z < 11.6); sk = up | r
    put(m, 92); put(up, 90); put(lw, 93); put(o & (abs(z - 11.6) < .5), 88); put(r, 89); put(r & (f > 15), 90); put(lw & (z < zl + .9), 95); put(m & (a < 10.8) & (z > 13), 94)
    for q in SEG[1:4]: put((o | r) & (abs(f - q) < .55), 57); put(sk & (abs(f - q + 1.1) < .5), 88)
    for k, (f0, f1) in enumerate(zip(SEG, SEG[1:])):
        c = (f0 + f1) / 2; hl = (f1 - f0) / 2; u = f - c
        if k % 2:                                    # doan 2 va 4: mang mau phe trum mai va mat vat
            put(sk & (abs(u) < hl - 1.9), 19); put(up & (abs(u) < hl - 1.9) & (z < 12.6), 22); put(sk & (abs(u) < .4) & (k == 1), 57)
        else:                                        # doan 1 va 3: luoi tan nhiet trong khung
            q = r & (abs(u) < hl - 2.4) & (a > 11.6) & (a < 16); put(q, 57); put(q & (np.floor(f * .72) % 2 == 0), 61); q = up & (abs(u) < hl - 3) & (z > 12.6) & (z < 14.6); put(q, 92)
        q = lw & (abs(u) < hl - 2.2) & (z > 7.4) & (z < 10.4); put(q, 94); put(q & (z > 9.7), 91)
        for s in (-1, 1): put(lw & (np.hypot(u - s * (hl - 1.6), z - 10.4) < .55), 57)
    put(lw & (abs(f + 23.2) < 2.4) & (z > 8.2) & (z < 9.4), 184); put(lw & (abs(f - 6) < 1.6) & (z > 8) & (z < 9.8), 196)
    for s in (-1, 1):
        lp = (abs(y - s * 14.4) < 3) & (f > 29.6) & (f < 33.6) & (abs(z - 9.4) < 1.3); put(lp, 57)
        for q in (-1.4, 1.4): put(lp & (abs(y - s * 14.4 - q) < .8) & (abs(z - 9.4) < .8) & (f > 32.2), 33)
        tl = (abs(y - s * 15) < 2.4) & (f < -30.6) & (f > -32.4) & (abs(z - 11.2) < 1.1); put(tl, 57); put(tl & (f < -31.6) & (abs(y - s * 15) < 1.8) & (abs(z - 11.2) < .7), 200)
    # duoi: khe xa nang luong, vach canh bao; hai tu tru nam ngang tren san sau
    rr = h & (f < -30); put(rr & (a < 8.8) & (z > 7.8) & (z < 11), 57); put(rr & (a < 8) & (z > 8.4) & (z < 10.4) & (np.floor((y + 30) / 1.5) % 2 == 0), 2)
    for s in (-1, 1):
        t = seg((f, y, z), None, (-27.4, s * 5, 15), (-19.4, s * 5, 15), 2.5); put(t, 92); put(t & (z > 16.4), 89); put(t & ((abs(f + 27) < .8) | (abs(f + 19.8) < .8)), 57); put(t & (abs(f + 23.4) < 1.5), 57); put(t & (abs(f + 23.4) < 1), 9)
    put(rf & (f < -18) & (a < 1.6), 57); ring = np.hypot(f - TF, y); put((ring < 12.4) & (z > 12.8) & (z < 15.2), 57)
    return C, (f, y), 0.

def turret(up=False):
    f, y, z = grid(23, 50, 21, 14, 44 if up else 41); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); g = f - TF; k = z - 15; br, md, dk = (15, 9, 2) if up else (9, 2, 2)
    # thap bat giac hai tang: suon vat xuoi, mai co go
    oc = np.maximum(np.maximum(abs(g), a), (abs(g) + a) * .735); R = 13.6 - np.clip(k - 3.4, 0, 9) * .72 - np.clip(2.4 - k, 0, 3) * .7; m = (oc < R) & (k > 0) & (k < 9.4); sd = m & (oc > R - 1.1); rf = m & (k > 8.5); fr = g > a * .6
    put(m, 92); put(sd, 91); put(sd & fr, 90); put(sd & (k < 2.4), 95); put(sd & (abs(k - 3.4) < .5), 88); put(rf, 89)
    th = np.degrees(np.arctan2(a, g)); 
    for t in (22.5, 67.5, 112.5, 157.5): put(sd & (abs(th - t) < 2.2) & (k > 3.4), 88)
    q = sd & (th > 72) & (th < 108) & (k > 4.2) & (k < 8); put(q, 19); q = sd & (th > 28) & (th < 62) & (k > 4.4) & (k < 7.6); put(q, 94); put(q & (k > 5.2) & (k < 6.8) & (abs(th - 45) < 9), 196)
    # hom sau: tu nguon, o kinh, hai an ten
    b = (g < -8) & (g > -18.4) & (a < 8.4 - np.clip(-14 - g, 0, 9) * .5) & (k > 1.6) & (k < 8.6 - np.clip(-14 - g, 0, 9) * .6); bt = b & (k > 7.7 - np.clip(-14 - g, 0, 9) * .6); put(b, 93); put(bt, 90); put(b & (a > 7.4 - np.clip(-14 - g, 0, 9) * .5), 92); w = b & (g < -17.4); put(w & (a < 5.4) & (k > 2.8) & (k < 6), 57); put(w & (a < 4.8) & (k > 3.4) & (k < 5.4) & (np.floor((y + 30) / 1.6) % 2 == 0), md)
    put(bt & (abs(g + 12.4) < .45), 57); put(bt & (a < 3.4) & (g < -13.4), 19)
    for s, h in ((-1, 38), (1, 34)):
        q = np.hypot(g + 13.6, y - s * 6.4); put((q < 1.2) & (z > 22) & (z < 25), 60); put((q < .55) & (z > 22) & (z < h), 57); put((q < .8) & (z > h - 1.4) & (z < h), 200)
    # vom: de den, khe sang xich dao chia tam mui, chom giap; cua khoang canh ben
    e = np.sqrt(g**2 + y**2 + ((z - 24.4) * 1.04)**2); D = 8.8; al = np.arctan2(y, g); d = (e < D) & (z > 23.6); s_ = d & (e > D - 1.1); put((np.hypot(g, y) < 9.8) & (z > 22.6) & (z < 25), 57); put(d, 92); put(s_, 90); put(s_ & (z > 30.4), 89)
    slot = s_ & (z > 26) & (z < 28.6); put(slot, dk); put(slot & (z > 26.6) & (z < 28), md); put(slot & (z > 26.9) & (z < 27.7), br if up else md); put(slot & (np.cos(al * 8) > .86), 57); put(s_ & (abs(z - 29) < .45), 57); put(s_ & (z < 25.9), 93)
    put(s_ & (z > 29.4) & (abs(np.sin(al * 2)) < .13), 57); cp = np.hypot(g, y); put((cp < 2.6) & (z > 32) & (z < 33.8), 57); put((cp < 1.7) & (z > 32.4) & (z < 34.4), md)
    # hai cum ba ong hoi tu ben suon
    for s in (-1, 1):
        v = y - s * 14.6; bx = (abs(v) < 3) & (g > -7) & (g < 4.4) & (k > 1.4) & (k < 7.8); tp = bx & (k > 6.9); put(bx, 92); put(bx & (v * s > 2), 91); put(tp, 89); put(bx & (k < 2.3), 95); put(bx & (abs(g + 3.8) < .5), 57); put(bx & (v * s > 2) & (g > -2.6) & (g < 3.2) & (k > 3) & (k < 6.2), 19)
        for q, w in ((-1.4, 3.2), (1.4, 3.2), (0, 5.8)):
            t = np.hypot(v - q, k - w); put((t < 1.5) & (g > 3) & (g < 7.6), 57); put((t < 1.5) & (g > 4.6) & (g < 5.8), 89); put((t < .95) & (g > 6.4) & (g < 7.8), br if up else md)
    # khoi goc nong mau phe
    w = (z - GZ) / .84; a = abs(y) / .84; core = np.hypot(a, w); r8 = np.maximum(np.maximum(a, abs(w)), (a + abs(w)) * .74); rm = I(g, [8, 13, 17, 20.4], [6.2, 6, 5.2, 4.2]); q = (g > 8) & (g < 20.4) & (r8 < rm); put(q, 19); put(q & (w > rm - 1), 17); put(q & (w < -rm * .5), 22); put(q & (abs(g - 15) < .45), 57); put(q & (g > 19.4), 57)
    # nong cuon day: loi phat sang, vong giap, thanh giu tren va duoi
    w = (z - GZ) / .74; b_ = y / .74; a = abs(b_); core = np.hypot(a, w)      # thu mat cat nong cho gan ty le xe cua Mental Omega va M1 Abrams, giu chieu dai (docs/WORKFLOW.md)
    F0, F1 = 17, 37; c = (f > F0) & (f < F1); put(c & (core < 2.9), 2); put(c & (core < 2.9) & (abs(w) < 1.5 if up else w > 1.2), 9)
    for j in range(5): u = f - 19 - j * 4; q = (abs(u) < 1) & (core < 4.4 - .12 * j); put(q, 92); put(q & (w > 1.8), 88); put(q & (w < -1.8), 95); put(q & (abs(u) < .35) & (w <= 1.8), 57)
    put(c & (a < 1) & (abs(w) > 2) & (abs(w) < 3.3), 57); put(c & (a < .7) & (w > 2.6) & (w < 3.5), 60)
    cl = (f > F1 - 1.4) & (f < F1 + 2.6) & (core < 4.6 - np.clip(f - F1, 0, 9) * .3); put(cl, 57); put(cl & (core > 3.4) & (f < F1 + 1.2), 91); put(cl & (core > 3.4) & (f < F1 + 1.2) & (w > 2.2), 88)
    em = (core < 2.2 - np.clip(f - F1 - 2, 0, 9) * .45) & (f > F1) & (f < F1 + 6); put(em, md); put(em & (core < 1.2), br)
    # ba vuot: mot tren, hai duoi; goc nho, bung ra roi quap vao tieu diem
    o_ = 1.2 if up else 0.
    for t in (90, 210, 330):
        n = (np.cos(np.radians(t)), np.sin(np.radians(t))); rd = b_ * n[0] + w * n[1]; tn = -b_ * n[1] + w * n[0]; rc = I(f, [F1 - 1, F1 + 3.4, F1 + 7.4, GF + 1], [3.6, 4.4 + o_, 4.4 + o_, 3.2 + o_]); tk = I(f, [F1 - 1, F1 + 4, GF + 1], [1.4, 1.3, .7]); wd = I(f, [F1 - 1, F1 + 5, GF + 1], [1.9, 1.6, .8])
        q = (f > F1 - 1) & (f < GF + 1) & (abs(rd - rc) < tk) & (abs(tn) < wd); put(q, 92); put(q & (rd > rc + tk - 1), 19 if t == 90 else 90); put(q & (f > GF - 2.6), 88); put(q & (rd < rc - tk + .8) & (f > F1 + 2) & (f < GF - 1.4), md); put(q & (abs(f - F1 - 3) < .5), 57)
    if up:                                           # hai vong con quay om vom, nghieng nguoc nhau, bon mau sang
        for s in (-1, 1):
            t = np.radians(28 * s); zz = z - 27.4; n = zz * np.cos(t) - y * np.sin(t); p = y * np.cos(t) + zz * np.sin(t); rr = np.hypot(g, p); q = (np.hypot(rr - 11.6, n) < .85) & (z > 24.6); put(q & (C == 0), 90); put(q & (n > .3), 88)
            for u in (0, 90, 180, 270): x = np.radians(u + 45); put((np.sqrt((g - 11.6 * np.cos(x))**2 + (p - 11.6 * np.sin(x))**2 + n**2) < 1.4) & (z > 23.6), 57); put((np.sqrt((g - 12 * np.cos(x))**2 + (p - 12 * np.sin(x))**2 + n**2) < 1.1) & (z > 23.6), 9)
    return C, (f, y), 14.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('euchr', hull()), ('euchrtur', turret()), ('euchrl', hull()), ('euchrltur', turret(True))): emit(out, nn, n, C, fy, z0)
    print('FLH', *(round(6.034 * v) for v in (GF, 0, GZ)), sep=',')
