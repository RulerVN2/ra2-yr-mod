"""Mirage Tank va Prism Tank ban moi, tac tu dau (khong dung khoi cua game goc), lon hon mau goc.
Mirage: than ma vat thap, ham sung co dinh, phao nhiet hai ray, bon cum may chieu hinh nguy trang.
Prism: than xich co may phat sau, thap mang tinh the lon; bon thap = bon nac sac (thap 0 day, thap 3 vua ban xong).
Don vi do la don vi game, f huong ra truoc. In ra diem ban (FLH).
Chay: python3 tools/make_allied_tanks.py <normals.json> <thu_muc_ra> [thu_muc_cho_xac_xe]   (them thu muc cuoi: tach ham sung Mirage lam thap cho make_wrecks.py)
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg

SLATE = (88, 95)
def tracks(put, f, a, z, F, wheels, w0=10.6, w1=16.6):
    """xich, banh dan, banh ti"""
    e = np.clip(abs(f) - (F - 7), 0, 9); lo = e * .78; hi = 9.6 - e * .25; tr = (abs(f) < F) & (a > w0) & (a < w1) & (z >= lo) & (z < hi); ed = tr & ((z < lo + 1.4) | (abs(f) > F - 1.2))
    put(tr, 60); put(ed, 57); put(ed & (np.floor((f + z * .6) / 1.5) % 2 == 0), 54)
    for k in (-F + 3.6, *wheels, F - 3.6):
        big = abs(k) < F - 5; r = np.hypot(f - k, z - (3.8 if big else 6)); s = (a > w1 - 1) & (a < w1 + .5); R = 3.2 if big else 2.3
        put(s & (r < R), 57); put(s & (r < R - .7), 92); put(s & (r < R - 1.6), 57); put(s & (r < .8), 89)

def lamps(put, f, y, z, F, w, h):
    for s in (-1, 1):
        q = (abs(y - s * w) < 1.6) & (f > F - 5) & (f < F) & (abs(z - h) < 1.6); put(q, 57); put(q & (f > F - 1) & (abs(y - s * w) < 1) & (abs(z - h) < 1), 33)

# ---------------------------------------------------------------- Mirage
GZ, GF = 17.2, 33.5                                                     # do cao va dau sung
def mirage(part='all'):
    f, y, z = grid(28.5, 34.5, 18.4, 0, 27); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    if part != 'gun':
        tracks(put, f, a, z, 26.8, (-16.5, -9.9, -3.3, 3.3, 9.9, 16.5))
        # giap suon: mat vat gay khuc, moi ben ba tam xep lop
        for l, r, n in ((-27.6, -9.6, 0), (-9.6, 8.4, 1), (8.4, 27.4, 2)):
            t = (f - l) / (r - l); out = 18 - 1.6 * t; bot = 5.4 + (1.6 * np.clip(f - 18, 0, 9) * .3 if n == 2 else 0); top = I(f, [-27.6, -22, 8, 27.4], [11.4, 13.4, 13.4, 9.4]); sl = np.where(z > 8.6, (z - 8.6) * 1.5, (8.6 - z) * .5)
            m = (f > l) & (f < r) & (a > 9.6) & (a < out - sl) & (z > bot) & (z < top); o = m & (a > out - sl - 1.2); put(m, 91); put(o & (z > 8.6), (92, 90, 91)[n]); put(o & (z <= 8.6), 94); put(m & (z > top - .8), 90); put(o & (abs(z - 8.6) < .5), 88); put(m & (f < l + .8) & (a > 11), 57); put(o & (z < bot + .8), 95)
            put(o & (z > 9.6) & (z < 12.2) & (f > l + 2.6 + (z - 9) * .8) & (f < l + 9 + (z - 9) * .8), 19)
        # than: ma vat, mui dai
        top = I(f, [-27.4, -24, 4, 27.8], [11.4, 14.4, 14.4, 7.2]); low = I(f, [-27.4, 19, 27.8], [4.4, 3.4, 6]); hw = 11.6 - np.clip(z - 11, 0, 9) * .8 - np.clip(f - 20, 0, 9) * .3
        h = (f > -27.4) & (f < 27.8) & (a < hw) & (z < top) & (z > low); rf = h & (z > top - .9); put(h, 92); put(rf, 90); put(h & (z < 5.4), 95); gl = rf & (f > 6)
        put(gl, 91); put(gl & (abs(a - 5.6 + (f - 12) * .12) < 1.3) & (f > 14.6) & (f < 24.4), 19); put(gl & (abs(f - 13.6) < .4), 57); put(gl & (abs(f - 25) < .4), 57); put(gl & (a < .4) & (f > 13.6) & (f < 25), 57)
        lamps(put, f, y, z, 27, 9, 8.6)
        # san sau: luoi tan nhiet xeo, ong xa phang
        dk = rf & (f < -14) & (f > -23.6) & (a < 8.6) & (a > .7); put(dk, 60); put(dk & (np.floor((f + a * .5) * .8) % 2 == 0), 57)
        rr = h & (f < -26.4); put(rr & (a < 8) & (z > 6.6) & (z < 10.6), 57); put(rr & (a < 7.2) & (z > 7.4) & (z < 9.8) & (np.floor(y * .8) % 2 == 0), 61)
        for s in (-1, 1): put((f < -26.4) & (f > -28.2) & (abs(y - s * 10.4) < 1.1) & (abs(z - 9) < .9), 200)
        # bon cum may chieu: de tron, thau kinh xanh la, canh che nghieng
        for cf in (-18.4, 13.2):
            for s in (-1, 1):
                b = 12.4 if cf < 0 else 11.2; hx = np.maximum(abs(f - cf), abs(f - cf) * .5 + abs(y - s * 12.2) * .866); w = z - b - (abs(y) - 12.2) * -.45
                put((hx < 3.6) & (w > -3) & (w < 1.2), 57); put((hx < 3.6) & (hx > 2.6) & (w > .4) & (w < 1.8), 93)                                       # de luc giac nghieng theo suon
                put((hx < 2.6) & (w > .2) & (w < 1.2), 172); put((hx < 1.5) & (w > .2) & (w < 1.6), 169); put((hx < .8) & (w > .2) & (w < 2), 4)
    if part != 'hull':
        # ham sung: nhieu mat vat
        k = z - 13; tp = I(f, [-13, -7, -1, 11.4], [3.6, 8.4, 8.4, 4.4]); hw = I(f, [-13, -8, 2, 11.4], [6.6, 10, 9.6, 4.6]) - (k - 1) * .85
        m = (k > 0) & (k < tp) & (a < hw) & (f > -13) & (f < 11.4); rf = m & (k > tp - .8); sd = m & (a > hw - 1.3); put(m, 92); put(sd & (f > 1.4), 93); put(sd & (f <= 1.4), 91); put(sd & (f < -9.4), 94); put(rf, 89); put(rf & (f > 1), 91); put(sd & (k > 2.6) & (k < 6.4) & (f > -7.4 + k * .4) & (f < -1.6 + k * .4), 19)
        put(m & (abs(f - 1.4) < .4) & (k > .8), 57); put(m & (abs(f + 9.4) < .4) & (k > .8), 57)
        hc = np.hypot(f + 4.6, y - 2.6); put(rf & (hc < 2.6), 93); put(rf & (hc < 2.6) & (hc > 2), 57)
        si = (abs(f + 1.2) < 1.8) & (abs(y + 2.8) < 1.5) & (k > 7.4) & (k < 10.6); put(si, 91); put(si & (k > 9.8), 89); put((f > 0) & (f < 1) & (abs(y + 2.8) < 1) & (k > 8.4) & (k < 10), 168)
        # phao nhiet: hai ray om loi nong, vong giu, mieng lua
        w = z - GZ; bs = (f > 8) & (f < 15) & (a < 4.2) & (abs(w) < 3.2 - np.clip(f - 12, 0, 9) * .2); put(bs, 94); put(bs & (w > 1.9), 91); put(bs & (abs(f - 12.6) < .4), 57)
        core = np.hypot(y, w); put((f > 14) & (f < GF - 1.6) & (core < 1.5), 187); put((f > 14) & (f < GF - 1.6) & (core < 1.55) & (np.floor(f * .7) % 2 == 0), 182)
        for s in (-1, 1):
            r = (f > 14) & (f < GF) & (abs(y - s * 2.7) < 1.1) & (abs(w) < 2.2 - np.clip(f - 26, 0, 9) * .1); put(r, 57); put(r & (w > 1.2), 54); put(r & (f > 16.4) & (f < 21), 19)
        for q in (15.4, 22.4, 28.6): c = (abs(f - q) < .8) & (a < 4) & (abs(w) < 2.7) & ((a > 1.7) | (abs(w) > 1.5)); put(c, 92); put(c & (w > 1.8), 89)
        mz = (f > GF - 2) & (f < GF) & (a < 4) & (abs(w) < 2.3); put(mz & (core > 1.5), 57); put((f > GF - 2.4) & (f < GF - .8) & (core < 1.3), 179)
        # vay ang ten nguy trang sau ham sung
        for s in (-1, 1): v = (abs(y - s * (5 + (z - 19) * .22)) < .6) & (z > 15) & (z < 25) & (f < -9 - (z - 19) * .3) & (f > -13.4 - (z - 19) * .15); put(v, 93); put(v & (z > 23), 19); put(v & (f > -9.9 - (z - 19) * .3), 57)
    return C, (f, y), 0.

# ---------------------------------------------------------------- Prism
def prism_body():
    f, y, z = grid(30, 29.5, 18.2, 0, 21); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); tracks(put, f, a, z, 28, (-17.5, -10.5, -3.5, 3.5, 10.5, 17.5))
    top = I(f, [-28.4, -25, 22, 28.2], [11.6, 12.8, 12.8, 10.2]); b = np.clip(a - 15.6, 0, 9) * .8; sk = (f > -28.4) & (f < 28.2) & (a > 10) & (a < 17.6) & (z > 6.6 + np.clip(f - 21, 0, 9) * .25) & (z < top - b); o = sk & (a > 16.7)
    put(sk, 91); put(sk & (z > top - .8 - b), 89); put(o & (z < 7.6), 95)
    for l, r in ((-26, -15.2), (-4.2, 6.6), (17.6, 25.4)): put(o & (f > l) & (f < r) & (z > 8.4) & (z < 10.8), 19)
    for k in (-14.6, -4.8, 7.2, 17): put(sk & (abs(f - k) < .4), 57)
    # than: mui dai co khoang lai, san phang
    top = I(f, [-28, -26.5, 11, 19, 28.6], [13, 14.6, 14.6, 12.6, 7.8]); low = I(f, [-28, 21, 28.6], [3.8, 3.4, 6]); hw = 12 - np.clip(z - 12, 0, 9) * .7 - np.clip(f - 22, 0, 9) * .25
    h = (f > -28) & (f < 28.6) & (a < hw) & (z < top) & (z > low); rf = h & (z > top - .9); put(h, 92); put(rf, 90); put(h & (z < 5.6), 95); gl = rf & (f > 11.4); put(gl, 91)
    put(gl & (abs(a - 7) < 1.4) & (f > 13.4) & (f < 25.4), 19); put(gl & (abs(f - 19) < .4), 57); put(gl & (abs(f - 26) < .4), 57); put(gl & (abs(a - 4.9) < .35) & (f < 26), 57)
    v = gl & (f > 13.4) & (f < 16) & (a < 3.8); put(v, 57); put(v & (f > 13.9) & (a < 3.4), 198); put(v & (f > 15) & (a < 3.4), 194); lamps(put, f, y, z, 28, 9.4, 9)
    for s in (-1, 1): put((np.hypot(f - 28.2, z - 7) < 1.1) & (abs(y - s * 4.8) < .7), 57); put((f < -27.4) & (f > -28.8) & (abs(y - s * 11) < 1.1) & (abs(z - 10.6) < 1), 200)
    # may phat: hai tru nam sau, vong dong, khe sang xanh
    for s in (-1, 1):
        r = np.hypot(y - s * 5.6, z - 15.6); g = (f > -27) & (f < -13.6) & (r < 4.2); put(g, 92); put(g & (z > 18.4), 90); put(g & ((f < -26) | (f > -14.6)), 57)
        for q in (-24, -20.4, -16.8): put(g & (abs(f - q) < .9) & (r > 3), 57); put(g & (abs(f - q) < .5) & (r > 3), 193)
        put(g & (f < -26.4) & (r < 2.6), 194)
        for u in (0, 1): C[seg((f, y, z), None, (-14, s * (5.4 + u * 2.4), 16.4 - u), (-8.4, s * (6 + u * 2.6), 15), .8)] = 57                         # cap dien len thap
        bx = (f > -12.6) & (f < -4) & (abs(y - s * 13.4) < 2.6) & (z > 11.4) & (z < 15); put(bx, 93); put(bx & (z > 14.2), 90); put(bx & (abs(f + 8.3) < .35), 57)
    rr = h & (f < -27.2); put(rr & (a < 8.4) & (z > 6.4) & (z < 11.4), 60); put(rr & (a < 8.4) & (z > 6.4) & (z < 11.4) & (np.floor(z * .9) % 2 == 0), 57)
    ring = np.hypot(f, y); put((ring < 10.8) & (z > 14) & (z < 15.4), 57); return C, (f, y), 0.

CU, CW, TH = 3.0, 29.0, np.radians(16)                                  # tam tinh the, goc ngua
def prism_turret(st):
    """st 0: sac day, 3: vua ban xong"""
    f, y, z = grid(16, 24, 14.5, 14.8, 43); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - 14.8; f0 = f
    face = ([192, 193, 194, 195, 9], [193, 194, 195, 196, 192], [194, 195, 196, 197, 194], [196, 197, 198, 199, 196])[st]                               # sang, vua, toi, day; loi
    ring = np.hypot(f0, y); put((ring < 10) & (k < 1.8), 93); put((ring < 10) & (k > 1) & (k < 1.8), 91); put((ring < 7.4) & (k < 3), 57)
    # than thap hai tang vat canh
    hw = 8.4 - np.clip(k - 2, 0, 9) * .5; m = (k > 1) & (k < 6.4) & (a < hw) & (f0 < 8.6 - k * .5 - np.clip(a - 4, 0, 9) * .7) & (f0 > -10 + k * .3 + np.clip(a - 5, 0, 9) * .6); put(m, 92); put(m & (k > 5.6), 90); put(m & (a > hw - 1) & (k > 2.4) & (k < 5) & (f0 > -7) & (f0 < 3), 19)
    # cot den sac: ba den moi ben, sang dan
    for s in (-1, 1):
        for j in range(3): d = (abs(f0 - 2.6 + j * 3.4) < 1.1) & (abs(y - s * 6.6) < 1) & (k > 5.4) & (k < 7.6); put(d, 57); put(d & (k > 6.4), (9 if st == 0 else 192) if j < 3 - st else 198)
    u = (f - CU) * np.cos(TH) + (z - CW) * np.sin(TH); w = -(f - CU) * np.sin(TH) + (z - CW) * np.cos(TH)
    # gia chu U: hai tay lon om tinh the, dinh mau phe
    for s in (-1, 1):
        ar = (abs(f0 + 1 - (z - 20) * .1) < 3.4 - np.clip(z - 24, 0, 20) * .16) & (abs(y - s * (9.7 + np.clip(z - 24, 0, 9) * .12)) < 1.5) & (z > 18) & (z < 34); put(ar, 91); put(ar & (z > 30.4), 19); put(ar & (abs(z - 30) < .45), 57); put(ar & (abs(z - 23.4) < .45), 57)
        put((np.hypot(u, w) < 2.2) & (abs(y - s * 9.4) < 2.6), 57); put((np.hypot(u, w) < 1.3) & (abs(y - s * 11.5) < 1), face[1])
    # tinh the luc giac hai dau nhon
    an = np.arctan2(y, w); sec = np.floor((an + np.pi / 6) / (np.pi / 3)) % 6; hx = np.maximum.reduce([abs(w), abs(w * .5 + y * .866), abs(w * .5 - y * .866)]); R = I(u, [-10.5, -5, 3.4, 17], [0, 7.6, 7.6, 0]); cr = (hx < R) & (R > .3)
    tone = np.choose(sec.astype(int), [0, 1, 2, 3, 2, 1]); tone = np.clip(tone + (u < -5) + ((u > 3.4) & (sec % 2 == 1)) - ((u > 3.4) & (sec % 2 == 0)), 0, 3); put(cr, np.array(face)[tone][cr])
    near = np.abs(((an + np.pi / 6) % (np.pi / 3)) - np.pi / 6) > np.pi / 6 - .09; ln = cr & (near | (abs(u + 5) < .35) | (abs(u - 3.4) < .35)) & (hx > R - 1); put(ln, (15, 80, 192, 194)[st]); put(cr & (u > 14.4), (15, 192, 194, 196)[st])
    put(cr & (abs(u) < 1.1), 57); put(cr & (abs(u) < .5), face[4])                                                                              # dai giu
    # bon vuot giu tinh the, mo ra phia truoc
    r = np.hypot(y, w)
    for q in (.785, 2.356, -.785, -2.356):
        t = -w * np.sin(q) + y * np.cos(q); p_ = w * np.cos(q) + y * np.sin(q); cl = (u > -7) & (u < 5) & (abs(t) < .8) & (p_ > 6.2) & (p_ < 8.4 - np.clip(u - 2, 0, 9) * .3); put(cl, 57); put(cl & (u > 3), 91)
    # ba canh guong phia sau hat sang ve truoc
    for q, L in ((0, 8.6), (1.05, 9), (-1.05, 9)):
        p = w * np.cos(q) + y * np.sin(q); t = -w * np.sin(q) + y * np.cos(q); d = u + 9.4 - np.clip(p - 3, 0, 20) * .42; pn = (abs(d) < .8) & (p > 1.6) & (p < 3.6 + L) & (abs(t) < 2.7 - np.clip(p - 7, 0, 9) * .3)
        put(pn, 91); put(pn & (d > 0) & (abs(t) < 1.8) & (p > 3.6), face[1]); put(pn & (d > 0) & (abs(t) < 1.8) & (abs(p - 7.2) < .4), 57); put(pn & (p > 1.4 + L), 19)
    put((np.hypot(u + 9.6, r) < 3), 57); put((u < -9) & (u > -12) & (r < 2.6), 93); return C, (f, y), 14.8

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    J = [(out, 'acmir', mirage()), (out, 'acprs', prism_body())] + [(out, 'acprstur' + (str(i) if i else ''), prism_turret(i)) for i in range(4)]
    if len(sys.argv) > 3: w = sys.argv[3]; J += [(w, 'acmir', mirage('hull')), (w, 'acmirtur', mirage('gun')), (w, 'acprs', prism_body()), (w, 'acprstur', prism_turret(0))]
    for o, n, (C, fy, z0) in J: emit(o, nn, n, C, fy, z0)
    print('FLH Mirage', *(round(6.034 * v) for v in (GF, 0, GZ)), sep=','); u = 17; print('FLH Prism', *(round(6.034 * v) for v in (CU + u * np.cos(TH), 0, CW + u * np.sin(TH))), sep=',')
