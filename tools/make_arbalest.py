"""Arbalest (ID TNKD), xe diet tang cua European Coalition, tac tu dau, khong dung khoi cua game goc.
Giu cau truc co dien: phao co dinh khong thap, goc nong va dau nong mau phe, kinh ngam lech mot ben. Net rieng: khien giap uon hinh canh no,
hai thanh giam giat chay tu dau canh ve khoa nong nhu day no, nong hai tang rat dai.
Don vi do la don vi game, f huong ra truoc. In ra diem ban (FLH).
Chay: python3 tools/make_arbalest.py <normals.json> <thu_muc_ra> [thu_muc_cho_xac_xe]   (them thu muc cuoi: tach ham phao lam thap cho make_wrecks.py)
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks

GZ, GF = 20.2, 55.4                                                     # do cao nong, dau nong
BX, BF, BH = [0, 4.6, 13, 21.4], [22.4, 21.4, 16, 5], [5.8, 5.8, 5, 2.9]   # canh no nhin tu tren: ba mat phang gap khuc; ngang, doc, nua chieu cao
BOW = lambda a: np.interp(a, BX, BF)

def arbalest(part='all'):
    f, y, z = grid(33, 56.4, 23, 0, 37); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    if part != 'gun':
        tracks(put, f, a, z, 30.4, (-19.6, -11.8, -4, 3.8, 11.6, 19.4), 10.4, 17.8)
        # than: mui vat dai, san may sau thap hon ham phao
        top = I(f, [-31, -29, -17, 12, 31], [12.6, 15.6, 16.2, 16.2, 8]); low = I(f, [-31, -25, 22, 31], [7, 3.4, 3.4, 6]); hw = 12.4 - np.clip(z - 12, 0, 9) * .5
        h = (f > -31) & (f < 31) & (a < hw) & (z > low) & (z < top); rf = h & (z > top - .9); put(h, 92); put(rf, 90); put(h & (z < 5.6), 95); gl = rf & (f > 13); put(gl, 91)
        for q in (18.4, 25): put(gl & (abs(f - q) < .45), 57)
        put(gl & (a > 5) & (a < 8.6) & (f > 19.4) & (f < 24), 19); put(h & (f > 29.8) & (a < 7) & (np.floor((y + 30) / 1.4) % 2 == 0), 57)
        for s in (-1, 1): k = np.hypot(f - 27.6, y - s * 5.4); put(gl & (k < 1.6), 57); put(gl & (k < .9), 88)                                          # moc keo
        # giap suon: bon tam day xep vay, mep duoi vat, tam sau ngan ho banh dan
        zt = I(f, [-31.4, -28, 16, 32.4], [14, 16, 16, 11]); wo = 20.4 - np.where(z > 11.4, (z - 11.4) * .8, (11.4 - z) * .3) - np.clip(f - 24, 0, 9) * .22; zl = I(f, [-31.4, -24, 22, 32.4], [10, 6.4, 6.4, 9])
        m = (f > -31.4) & (f < 32.4) & (a > 11) & (a < wo) & (z > zl) & (z < zt); o = m & (a > wo - 1.1); r = m & (z > zt - .9); lw = o & (z < 11.4)
        put(m, 92); put(o, 90); put(lw, 93); put(o & (abs(z - 11.4) < .5), 88); put(r, 89); put(r & (f > 17), 90); put(lw & (z < zl + .9), 95)
        for q in (-19, -5.4, 8.2, 20.6): put((o | r) & (abs(f - q) < .5), 57); put(o & (abs(f - q - 1) < .5) & (z > 11.4), 88)
        for q in (-12.2, 1.4): put(lw & (abs(f - q) < 5) & (z > 7.6) & (z < 10.4), 19)
        for q in (-25, 14.4): put(lw & (abs(f - q) < 3.4) & (z > 7.8) & (z < 10), 94)
        for q in (-16.4, -8, -2.6, 5.4, 11, 17.8, -21.6): put(lw & (np.hypot(f - q, z - 10.4) < .55), 57)                                                # bu long
        cp = (o | r) & (f > 22.6) & (f < 30.4) & (z > 10.4); put(cp, 19); put(cp & (abs(f - 23) < .5), 57)
        for s in (-1, 1):
            lp = (abs(y - s * 14.4) < 2.2) & (f > 29.4) & (f < 33.4) & (abs(z - 9.6) < 1.4); put(lp, 57); put(lp & (abs(y - s * 14.4) < 1.6) & (abs(z - 9.6) < .9) & (f > 32), 33)
            tl = (abs(y - s * 15) < 2) & (f < -30.8) & (f > -32.4) & (abs(z - 12) < 1.1); put(tl, 57); put(tl & (f < -31.6) & (abs(y - s * 15) < 1.5) & (abs(z - 12) < .7), 200)
        # san may: hai luoi tan nhiet, hai ong xa to, xeng cay sau
        for s in (-1, 1): q = rf & (abs(f + 23.6) < 3.8) & (abs(y - s * 5.4) < 3.6); put(q, 57); put(q & (np.floor(f * .8) % 2 == 0), 61)
        for s in (-1, 1): e = seg((f, y, z), None, (-20, s * 11.6, 17.6), (-32, s * 11.6, 17.6), 2.1); put(e, 60); put(e & (abs(f + 23) < .6), 92); put(e & (abs(f + 28) < .6), 92); put(e & (f < -31.4), 57); put(seg((f, y, z), None, (-31, s * 11.6, 17.6), (-32.6, s * 11.6, 17.6), 1.2), 184)
        rr = h & (f < -30); put(rr & (a < 9) & (z > 8) & (z < 12), 57); put(rr & (a < 8.4) & (z > 8.6) & (z < 11.4) & (np.floor((y + 30) * .8) % 2 == 0), 61)
    if part != 'hull':
        # ham phao: mat truoc doc lien tu mui, suon vat, lung thang dung
        ct = I(f, [-17.6, -16, -13, 4, 21], [23, 27, 28, 28, 24.6]); hw = I(f, [-17.6, -13, 6, 22], [12.4, 14.4, 14.4, 11]) - np.clip(z - 17, 0, 14) * .42
        m = (f > -17.6) & (f < BOW(a) - .5) & (a < hw) & (z > 14.6) & (z < ct); rf = m & (z > ct - .9); sd = m & (a > hw - 1.1); gl = rf & (f > 6)
        put(m, 92); put(sd, 91); put(sd & (z < 16.2), 95); put(sd & (abs(z - 22.6) < .45), 88); put(rf, 89); put(gl, 90); put(m & (a > hw - 1.1) & (z > ct - 1), 88)
        for q in (-6.6, 5.6): put((sd | rf) & (abs(f - q) < .45), 57)
        # vai giap: khoi dac noi lung khien voi suon ham, thon ve sau
        ws = I(f, [-15, -11, 5, 9], [12.6, 14.4, 20.4, 19]); vt = I(f, [-15, 0, 8, 16], [21.6, 24.6, 25.6, 25.4]) - np.clip(a - 11, 0, 12) * .3; v = (f > -15) & (f < BOW(a) - .5) & (a > 8) & (a < ws - np.clip(z - 19.4, 0, 9) * .5) & (z > 15.4) & (z < vt); vo = v & (a > ws - 1.2 - np.clip(z - 19.4, 0, 9) * .5); vr = v & (z > vt - .9)
        put(v, 92); put(vo, 91); put(vo & (z < 16.6), 95); put(vr, 90); put(vr & (a > ws - 2.2 - np.clip(z - 19.4, 0, 9) * .5), 88)
        for q in (-6.6, 1.4): put((vo | vr) & (abs(f - q) < .45), 57)
        sd = vo
        # o canh bao vang den va mang mau phe tren suon ham phao
        hz = sd & (f > -5.6) & (f < .6) & (z > 16.8) & (z < 20); put(hz, 57); put(hz & (z > 17.3) & (z < 19.5) & (np.floor((f + z) / 1.7) % 2 == 0), 184)
        put((sd | (m & (a > hw - 1.1))) & (f > -15.8) & (f < -7.6) & (z > 17.4) & (z < 21.6), 19)
        bk = m & (f < -16.4); put(bk & (a < 8) & (z > 17) & (z < 23), 94); put(bk & (abs(a - 8) < .5) & (z > 17) & (z < 23), 57); put(bk & (a < .5) & (z > 17) & (z < 23), 57)      # cua nap dan sau
        # thung do sau lung va hai ben suon
        b = (f > -21.4) & (f < -17) & (a < 9.4) & (z > 18) & (z < 22.6); put(b, 60); put(b & (z > 21.6), 92); put(b & (abs(a - 3.4) < .5), 57)
        # khien giap hinh canh no: thanh giap cong day, hai lop, thon ve dau canh
        d = f - BOW(a); n = d * np.where(a < 4.6, .98, np.where(a < 13, .84, .61)); hh = I(a, BX, BH); zc = GZ + I(a, BX, [0, 0, .6, 2.4]); zz = z - zc; fx = 1.3 - np.clip(abs(zz) - hh * .4, 0, 9) * .55
        bw = (a < 21.4) & (abs(zz) < hh) & (n < fx) & (n > -1.7); fr = bw & (n > fx - 1.1); tp = bw & (zz > hh - .9)
        put(bw, 94); put(fr, 92); put(fr & (zz > hh * .4), 89); put(fr & (zz < -hh * .4), 94); put(tp, 88); put(bw & (zz < -hh + .9), 95)
        put((fr | tp) & (abs(a - 13) < .5), 57); q = (fr | tp) & (a > 15.6) & (a < 20.2); put(q, 19); put(bw & (a >= 20.2), 57)
        for q in (7.2, 10.6): put(fr & (np.hypot(a - q, zz) < .7), 57)
        # hai thanh giam giat: day no, cang tu dau canh ve khoa nong tren noc
        for s in (-1, 1):
            t0, t1 = (BOW(18.6) - 1.4, s * 17.8, 22.6), (-4.6, s * 3.4, 30.2); tm = tuple(p + (q - p) * .5 for p, q in zip(t0, t1))
            q = seg((f, y, z), None, t0, t1, .8); put(q, 57); q = seg((f, y, z), None, t0, tm, 1.35); put(q, 94); put(q & (z > 25), 92); put(seg((f, y, z), None, t0, tuple(p + (q - p) * .08 for p, q in zip(t0, t1)), 1.7), 54)
        # khoa nong tren noc: khoi giap doc noi hai thanh
        k = (f > -13.4) & (f < 4) & (a < 4.2 - np.clip(z - 29, 0, 9) * .7) & (z > 27) & (z < 32 - np.clip(f + 2, 0, 9) * .6 - np.clip(-10 - f, 0, 9) * .7); put(k, 92); put(k & (z > 31 - np.clip(f + 2, 0, 9) * .6 - np.clip(-10 - f, 0, 9) * .7), 90); put(k & (abs(f + 8.6) < 1.1), 57); put(k & (a < 1.9) & (f > -6.6) & (f < 2) & (z > 28.4), 19)
        # kinh ngam hop to lech phai, vom chi huy lech trai
        g = f + 9.6; s0 = (abs(g) < 4) & (abs(y - 7.6) < 2.9) & (z > 26) & (z < 33 - np.clip(-2 - g, 0, 9) * .7); put(s0, 91); put(s0 & (z > 32 - np.clip(-2 - g, 0, 9) * .7), 88); put(s0 & (abs(y - 7.6) > 2) & (z < 32), 93); e = s0 & (g > 3.2); put(e, 57); put(e & (abs(y - 7.6) < 2) & (z > 28.8) & (z < 31.6), 193); put(e & (abs(y - 7.6) < 1) & (z > 29.8) & (z < 31.2), 15)
        c = np.hypot(f + 10, y + 8); put((c < 3.9) & (z > 26.6) & (z < 30), 93); put((c < 3.9) & (c > 3) & (z > 27.8) & (z < 29) & (np.floor(np.arctan2(y + 8, f + 10) * 2.4) % 2 == 0), 196); put((c < 3) & (z > 29) & (z < 30.8), 90); put((c < 3) & (z > 29) & (abs(f + 10) < .4), 57)
        for s, t in ((-1, 36.6), (1, 33)): q = np.hypot(f + 15.6, y - s * 3); put((q < .55) & (z > 25) & (z < t), 57); put((q < 1.1) & (z > 25) & (z < 27.6), 60)
        # khoi goc nong vat canh mau phe, nhu mui thu
        w = (z - GZ) / .84; a = abs(y) / .84; core = np.hypot(a, w); r8 = np.maximum(np.maximum(a, abs(w)), (a + abs(w)) * .76); rm = I(f, [19, 22, 25, 30.4], [6.4, 6.4, 5.8, 4]); q = (f > 19) & (f < 30.4) & (r8 < rm); put(q, 19); put(q & (w > rm - 1), 17); put(q & (w < -rm * .55), 22); put(q & (abs(f - 24.8) < .45), 57)
        # nong hai tang: ong bao day co ong giam giat duoi, ong bao nhiet dai co dai kep, loa giam giat hai buong mau phe
        w = (z - GZ) / .72; a = abs(y) / .72; core = np.hypot(a, w)      # thu mat cat nong cho gan ty le xe cua Mental Omega va M1 Abrams, giu chieu dai (docs/WORKFLOW.md)
        a1 = (f >= 30.4) & (f < 38.6) & (core < 3.5); put(a1, 92); put(a1 & (w > 1.6), 89); put(a1 & (w < -1.6), 95); put((abs(f - 30.8) < .9) & (core < 4.1), 57); put((abs(f - 38.2) < .9) & (core < 3.9), 57)
        a2 = (f >= 38.6) & (f < GF - 7) & (core < 2.6); put(a2, 60); put(a2 & (w > 1.4), 93); put(a2 & (abs(f - 43.4) < .8), 57)
        cy = (f > 22) & (f < 35) & (np.hypot(a, w + 5.2) < 1.7); put(cy, 57); put(cy & (f < 32), 93)
        mz = (f > GF - 7.6) & (f < GF) & (a < 4.3 - np.clip(abs(w) - 1.6, 0, 9) * .7) & (abs(w) < 3.5); put(mz, 19); put(mz & (w > 2.6), 17); sl = mz & ((abs(f - GF + 5.2) < .9) | (abs(f - GF + 2.2) < .9)) & (a > 1.6) & (abs(w) < 2.6); put(sl, 57); put(mz & (f > GF - .8), 57); put((f > GF - 1.4) & (core < 1.6), 62); put((abs(f - GF + 7.8) < .8) & (core < 3.4), 57)
    return C, (f, y), 0.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); J = [(out, 'acarb', arbalest())]
    if len(sys.argv) > 3: J += [(sys.argv[3], 'acarb', arbalest('hull')), (sys.argv[3], 'acarbtur', arbalest('gun'))]
    for o, n, (C, fy, z0) in J: emit(o, nn, n, C, fy, z0)
    print('FLH', *(round(6.034 * v) for v in (GF, 0, GZ)), sep=',')
