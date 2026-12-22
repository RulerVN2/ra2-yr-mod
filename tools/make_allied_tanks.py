"""Mirage Tank va Prism Tank ban moi, tac tu dau (khong dung khoi cua game goc), lon hon mau goc.
Mirage: bon cum xich roi, than vat canh, hai tam chieu hinh nguy trang nga theo mai, phao nhiet nong dai, khong thap xoay.
Prism: than xich co may phat sau, thap thap mang chao guong xep canh va lon tinh the, xoe dan khi sac; bon thap = bon nac sac (thap 0 day, thap 3 vua ban xong).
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
GZ, GF = 20.4, 37.5                                                     # do cao va dau sung
PA, PZ, PF, TL = 15.2, 25.4, -12.5, np.radians(38)                      # tam tam chieu hinh: ngang, cao, doc; do nga

def pod(put, f, a, z, fc, L, a0, a1, H, ks):
    """cum xich roi hai dau vat"""
    u = f - fc; e = np.clip(abs(u) - (L - 6), 0, 9); lo = e * .9; hi = H - e * .35; m = (abs(u) < L) & (a > a0) & (a < a1) & (z >= lo) & (z < hi); ed = m & ((z < lo + 1.5) | (abs(u) > L - 1.3))
    put(m, 60); put(ed, 57); put(ed & (np.floor((u + z * .6) / 1.5) % 2 == 0), 54)
    for k in ks: r = np.hypot(u - k, z - 3.9); w = (a > a1 - 1) & (a < a1 + .5); put(w & (r < 3), 57); put(w & (r < 2.3), 92); put(w & (r < 1.4), 57); put(w & (r < .7), 89)
    for k in (-L + 3.4, L - 3.4): r = np.hypot(u - k, z - H * .62); w = (a > a1 - 1) & (a < a1 + .5); put(w & (r < 2.1), 57); put(w & (r < 1.4), 93)

def cowl(put, f, a, z, f0, f1, a0, a1, z0, z1, nose, tail):
    """giap trum cum xich: mai vat ba mat, mui va duoi doc"""
    top = np.minimum(z1, np.minimum(z0 + 2 + (f1 - f) * nose, z0 + 2.4 + (f - f0) * tail)); sl = np.where(z > z0 + 3, (z - z0 - 3) * 1.05, (z0 + 3 - z) * .35)
    m = (f > f0) & (f < f1) & (a > a0) & (a < a1 - sl) & (z > z0) & (z < top); o = m & (a > a1 - sl - 1.1); rf = m & (z > top - .9)
    put(m, 91); put(o & (z > z0 + 3), 90); put(o & (z <= z0 + 3), 93); put(o & (abs(z - z0 - 3) < .5), 88); put(rf, 89); put(rf & (z < z1 - 1), 91); put(o & (z < z0 + .8), 95); return m, o, rf

def mirage(part='all'):
    f, y, z = grid(31, 38.5, 22, 0, 36); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    if part != 'gun':
        # bon cum xich roi: sau to va rong, truoc nho va khep vao
        pod(put, f, a, z, -14.5, 15, 12.4, 20, 11, (-6.6, 0, 6.6)); pod(put, f, a, z, 18.6, 10.4, 9.6, 16, 8.6, (-3.2, 3.2))
        # than giua: thuyen vat canh, eo lo gia treo
        top = I(f, [-28, -25, 4, 29.4], [12.4, 16, 15.4, 8.6]); low = I(f, [-28, -24, 22, 29.4], [7, 4.6, 4.6, 7]); hw = I(f, [-28, 2, 9, 29.4], [11.4, 11.4, 9.2, 6.4]) - np.clip(z - 11, 0, 9) * .75
        h = (f > -28) & (f < 29.4) & (a < hw) & (z < top) & (z > low); rf = h & (z > top - .9); put(h, 92); put(h & (a > hw - 1) & (z < 11), 94); put(rf, 90); put(h & (z < 6), 95); gl = rf & (f > 8); put(gl, 91)
        for k in (12.4, 25.4): put(gl & (abs(f - k) < .4), 57)
        put(gl & (abs(a - 3.6 + (f - 12) * .06) < .4) & (f > 12.4) & (f < 25.4), 57); put(gl & (a < 2.4) & (f > 19) & (f < 24.6), 19)
        v = gl & (f > 13.4) & (f < 15.4) & (a < 2.6); put(v, 57); put(v & (f > 13.8) & (a < 2.2), 196)
        nz = h & (f > 27.6); put(nz & (a < 4.4), 57); put(nz & (a < 3.8) & (np.floor((y + 30) / 1.3) % 2 == 0), 61)
        for q in (3.2, 7.2): put((np.hypot(f - q, z - 8.2) < 2) & (a > 8) & (a < 13), 57); put((np.hypot(f - q, z - 8.2) < 1.2) & (a > 8) & (a < 13.6), 89)                   # gia treo o eo xe
        # giap trum xich
        m, o, r2 = cowl(put, f, a, z, -29.6, 1.4, 10.4, 21.4, 8.4, 16.4, .8, 1.2); put(o & (abs(f + 14) < .4), 57); put(o & (f > -27) & (f < -21.4) & (z > 9.4) & (z < 11.2), 57); put(o & (f > -27) & (f < -21.4) & (z > 9.4) & (z < 11.2) & (np.floor(f * 1.1) % 2 == 0), 60)
        put(o & (f > -5.4) & (f < -1) & (z > 11.6), 19); put(r2 & (f > -5.4) & (f < -1) & (z < 16), 19); put(o & (f > -11.6) & (f < -7.4) & (z > 9.2) & (z < 11), 94)
        m, o, r2 = cowl(put, f, a, z, 7.4, 29.6, 8.6, 17, 6.6, 12.6, .55, 1.2); put(o & (abs(f - 16.4) < .4), 57); put(r2 & (f > 21) & (f < 26.6), 19); put(o & (f > 21) & (f < 26.6) & (z > 9.6), 19); put(o & (f > 10) & (f < 14.8) & (z > 7.4) & (z < 9.2), 94)
        for s in (-1, 1):
            lp = (abs(y - s * 12.6) < 1.7) & (f > 25.8) & (f < 30.2) & (abs(z - 8) < 1.3); put(lp, 57); put(lp & (f > 29.2) & (abs(y - s * 12.6) < 1.1) & (abs(z - 8) < .8), 33)
            tl = (abs(y - s * 16.4) < 2) & (f < -28.6) & (f > -30.4) & (abs(z - 10.8) < 1.1); put(tl, 57); put(tl & (f < -29.6) & (abs(y - s * 16.4) < 1.4) & (abs(z - 10.8) < .7), 200)
        # duoi: hai ong xa phang, vach canh bao
        rr = h & (f < -27); put(rr & (a < 9.4) & (z > 7.6) & (z < 11.8), 57); put(rr & (a < 8.8) & (z > 8.2) & (z < 10.4) & (np.floor((y + 30) * .8) % 2 == 0), 61); put(rr & (a < 8.8) & (z > 10.8) & (z < 11.8) & (np.floor((y + 30) / 1.6) % 2 == 0), 184)
        dk = rf & (f < -15.4) & (f > -25.4) & (a < 7.4) & (a > .7); put(dk, 60); put(dk & (np.floor((f + a * .5) * .8) % 2 == 0), 57)
        # hai tam chieu hinh nga theo mai: khung luc giac dai, kinh toi, cac o luc giac phat sang
        n = (a - PA) * np.cos(TL) + (z - PZ) * np.sin(TL); t = -(a - PA) * np.sin(TL) + (z - PZ) * np.cos(TL); u = f - PF; hx = np.maximum(abs(t) / 9, abs(u) / 12.6 * .72 + abs(t) / 9 * .42)
        pn = (abs(n) < 1.7) & (hx < 1) & (z > 13); put(pn, 92); put(pn & (n > .6), 89); put(pn & (n < -.6), 95); put(pn & (n > -.2) & (abs(u) > 11.4) & (hx < 1), 19); gs = pn & (n > .2) & (hx < .84); put(gs, 57)
        q = 6.6; best = np.full(f.shape, 9.); cid = np.zeros(f.shape, np.int8)
        for c, (cu, ct) in enumerate([(0, 0), (q, 0), (-q, 0), (q / 2, q * .866), (-q / 2, q * .866), (q / 2, -q * .866), (-q / 2, -q * .866), (1.5 * q, q * .866), (-1.5 * q, q * .866), (1.5 * q, -q * .866), (-1.5 * q, -q * .866)]):
            du, dt = abs(u - cu), abs(t - ct); d = np.maximum(du, du * .5 + dt * .866); k = d < best; best[k] = d[k]; cid[k] = c
        cell = gs & (best < q / 2 - .32); put(cell, 195); put(cell & (cid < 3), 193); put(cell & (best < 2.2), 2); put(cell & (cid < 3) & (best < 2.2), 9); put(cell & (cid == 0) & (best < 1.2), 15)      # giua sang, vien diu dan
        put((abs(u) < 5) & (n < -1.4) & (n > -3.4) & (abs(t) < 3), 57)
        for k in (-6, 6): put((abs(u - k) < .9) & (n < -1) & (n > -7) & (abs(t + n * .5 + 3.4) < 1) & (z > 14), 57)                                                         # chan do
        put((np.hypot(f + 25.4, y - 5.4) < .55) & (z > 15) & (z < 34), 57); put((np.hypot(f + 25.4, y - 5.4) < 1) & (z > 15) & (z < 19), 60); put((np.hypot(f + 25.4, y + 5.4) < .55) & (z > 15) & (z < 28), 57); put((np.hypot(f + 25.4, y + 5.4) < 1) & (z > 26.6) & (z < 28.4), 19)
    if part != 'hull':
        # ham sung: mai nhon nhieu mat, chup kinh ngam
        k = z - 15; tp = I(f, [-13, -8, 0, 12], [4, 9.4, 9.4, 7]); hw = I(f, [-13, -8, 2, 12], [5, 8.8, 8.6, 4.4]) - np.where(k > 4, (k - 4) * .7, (4 - k) * .12)
        m = (k > 0) & (k < tp) & (a < hw) & (f > -13) & (f < 12); rf = m & (k > tp - .8); sd = m & (a > hw - 1.2); put(m, 92); put(sd & (f > 2), 93); put(sd & (f <= 2), 91); put(sd & (k < 1.4), 95); put(rf, 89); put(rf & (f > 1), 91); put(m & (abs(f - 2) < .4), 57); put(rf & (abs(a - 3.4) < 1.1) & (f > 3.4) & (f < 9.4), 19)
        hc = np.hypot(f + 5, y - 2.4); put((hc < 2.7) & (k > 9) & (k < 10.6), 93); put((hc < 1.7) & (k > 9.8) & (k < 11), 57)
        si = (abs(f + 1) < 2) & (abs(y + 3) < 1.7) & (k > 8.4) & (k < 12.2); put(si, 91); put(si & (k > 11.4), 89); put((f > .4) & (f < 1.4) & (abs(y + 3) < 1.2) & (k > 9.8) & (k < 11.4), 182)
        # phao nhiet nong dai: be khoa, hai ray manh om loi, vong giu, mieng loe
        w = z - GZ; core = np.hypot(y, w); bs = (f > 9) & (f < 17) & (a < 3.8 - np.clip(f - 13, 0, 9) * .2) & (abs(w) < 3.2 - np.clip(f - 13, 0, 9) * .25); put(bs, 94); put(bs & (w > 1.6), 91); put(bs & (abs(f - 13) < .4), 57)
        put((f > 16) & (f < GF - 1.4) & (core < 1), 187); put((f > 16) & (f < GF - 1.4) & (core < 1.05) & (np.floor(f * .6) % 2 == 0), 182)
        r = (f > 16) & (f < GF) & (a > .9) & (a < 2.3) & (abs(w) < 1.5); put(r, 57); put(r & (w > .8), 54); put((f > 16) & (f < GF) & (a < 1.4) & (w < -.8) & (w > -1.7), 57)
        for q in (17.6, 24, 30): c = (abs(f - q) < .9) & (a < 2.9) & (abs(w) < 2.2); put(c, 92); put(c & (w > 1.3), 89)
        put((f > 19) & (f < 22.6) & (a < 2.5) & (abs(w) < 1.7) & ((a > .9) | (w < 0)), 19)
        mz = (f > GF - 3.4) & (f < GF) & (a < 3) & (abs(w) < 2.3); put(mz & (core > 1.1), 57); put(mz & (abs(f - GF + 2.8) < .5), 60); put((f > GF - 1.6) & (f < GF - .6) & (core < 1.2), 179)
    return C, (f, y), 0.

# ---------------------------------------------------------------- Prism
def prism_body():
    g_ = grid(32.4, 31.8, 19.4, 0, 21); f, y, z = g_[0] / 1.08, g_[1] / 1.06, g_[2] / 1.04; a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); tracks(put, f, a, z, 28, (-17.5, -10.5, -3.5, 3.5, 10.5, 17.5))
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
        r = np.hypot(y - s * 5.4, z - 14.2); g = (f > -27) & (f < -15) & (r < 4); put(g, 92); put(g & (z > 17), 90); put(g & ((f < -26) | (f > -16)), 57)
        for q in (-23.4, -20): put(g & (abs(f - q) < .9) & (r > 3), 57); put(g & (abs(f - q) < .5) & (r > 3), 193)
        put(g & (f < -26.4) & (r < 2.6), 194)
        for u in (0, 1): C[seg((f, y, z), None, (-15.6, s * (5.4 + u * 2.4), 15.6 - u), (-10, s * (6 + u * 2.6), 14.6), .8)] = 57                         # cap dien len thap
        bx = (f > -12.6) & (f < -4) & (abs(y - s * 13.4) < 2.6) & (z > 11.4) & (z < 15); put(bx, 93); put(bx & (z > 14.2), 90); put(bx & (abs(f + 8.3) < .35), 57)
    rr = h & (f < -27.2); put(rr & (a < 8.4) & (z > 6.4) & (z < 11.4), 60); put(rr & (a < 8.4) & (z > 6.4) & (z < 11.4) & (np.floor(z * .9) % 2 == 0), 57)
    ring = np.hypot(f, y); put((ring < 10.8) & (z > 14) & (z < 15.4), 57); return C, g_[:2], 0.

CU, CW, TH, TZ = 1.5, 32.6, np.radians(12), 15.4                         # tam chao guong, goc ngua, chan thap
def prism_turret(st):
    """thap thap co dien, chao guong xep canh nhu quat; st 0: sac day, xoe het va sang; 3: vua ban xong, khep va toi"""
    f, y, z = grid(18, 23, 16.6, TZ, 50); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - TZ
    face = ([80, 192, 193, 194, 9], [192, 193, 194, 195, 9], [194, 195, 196, 197, 193], [196, 197, 198, 199, 195])[st]
    ring = np.hypot(f, y); put((ring < 10.6) & (k < 1.4), 57); put((ring < 9.8) & (k < 2), 93)
    # than thap: thap, mui vat, duoi dai
    tp = I(f, [-15, -11, 3, 10], [4.4, 6.8, 6.8, 3.6]); hw = I(f, [-15, -9, 3, 10], [6.4, 8.6, 8.6, 4.4]) - np.where(k > 3.4, (k - 3.4) * .7, 0); m = (k > .8) & (k < tp) & (a < hw) & (f > -15) & (f < 10); rf = m & (k > tp - .8); sd = m & (a > hw - 1.1)
    put(m, 92); put(sd, 91); put(sd & (k < 1.8), 95); put(rf, 90); put(rf & (f > 4), 91); put(sd & (f > 4), 93)
    for q in (-9.6, 3.4): put(m & (abs(f - q) < .4) & (k > 1.6), 57)
    v = m & (f > 5) & (f < 8.6) & (k > tp - 1.4) & (a < 1.8); put(v, 57); put(v & (a < 1.3) & (f > 5.6) & (f < 8), 182)                                      # kinh ngam
    put(m & (f < -14.2) & (a < 5) & (k > 1.4) & (k < 3.8), 57); put(m & (f < -14.2) & (a < 4.6) & (k > 1.8) & (k < 3.4) & (np.floor((y + 30) / 1.3) % 2 == 0), 184)
    # hai hop tu dien mau phe, moi hop ba den bao sac
    for s in (-1, 1):
        c = y * s; b = (f > -9) & (f < 2.6) & (c > 7) & (c < 11.8 - np.clip(k - 4.6, 0, 9) * .7) & (k > 1.2) & (k < 6.4); put(b, 19); put(b & (k > 5.6), 21); put(b & (abs(f + 3.2) < .4), 57); put(b & ((f < -8.2) | (f > 1.8)), 57); put(b & (k < 2), 94)
        for i in range(3): d = (abs(f + 6.4 - i * 3.2) < 1) & (c > 8) & (c < 10.6) & (k > 5.8) & (k < 7); put(d, 57); put(d & (k > 6.2) & (abs(f + 6.4 - i * 3.2) < .8), (9 if st == 0 else 192) if i < 3 - st else 199)
    # co: khop cau, hai pit tong
    nk = np.hypot(f - .4 * (k - 6) * .2, y); put((nk < 4) & (k > 5.6) & (k < 8), 93); put((nk < 2.6) & (k > 7) & (z < CW - 4), 57); put((nk < 3.2) & (abs(k - 9.6) < .6), 89)
    for s in (-1, 1): C[seg((f, y, z), None, (-6, 3.4 * s, TZ + 6), (-3, 2 * s, CW - 4), .7)] = 60
    u = (f - CU) * np.cos(TH) + (z - CW) * np.sin(TH); w = -(f - CU) * np.sin(TH) + (z - CW) * np.cos(TH); r = np.hypot(y, w); an = np.arctan2(y, w)
    # chao guong: sau canh vat phang, xoe theo muc sac; mat truoc la guong, lung thep, mep mau phe
    sp = (1, .8, .6, .4)[st]
    for i in (0, 5, 1, 4, 2, 3):
        c = (i - 2.5) * np.radians(37) * sp; p = w * np.cos(c) + y * np.sin(c); t = -w * np.sin(c) + y * np.cos(c); L = 15.6 if i in (2, 3) else 14.6 if i in (1, 4) else 13
        d = u + 4.6 - np.clip(p, 0, 20)**2 * .017 + abs(i - 2.5) * (1 - sp) * 1.9; wd = np.minimum(p * .335, (L + 3 - p) * 1.35) + .5; pn = (abs(d) < .95) & (p > 1.4) & (p < L) & (abs(t) < wd)
        put(pn, 57); put(pn & (p > L - 1.4), 89); gl = pn & (abs(t) < wd - .55) & (p < L - 1.4) & (p > 4)                                             # canh kinh tinh the, gan thep, hai mat deu sang
        put(gl, face[1 + i % 2]); put(gl & (t * (1 if i > 2 else -1) > wd * .25), face[2 + i % 2]); put(gl & (p > L - 4.6), face[i % 2]); put(gl & (abs(t) < .5) & (p > 6), face[0])
        if i in (2, 3): put(pn & (p > L - 1.6), 19)
    put((r < 3.6) & (u > -8) & (u < -3.6), 93); put((r < 3.6) & (u > -8.6) & (u < -7.4), 57); put((r < 2) & (u > -9.6) & (u < -8), 192 if st < 2 else 197); put((r < 3) & (u > -4) & (u < -1.6), 57)
    # tinh the o tieu diem: tam mat, ba chan giu
    hx = np.maximum(a, abs(w)) * .7 + (a + abs(w)) * .36; Rr = I(u, [-2.4, 3.4, 13.4], [0, 4.3, 0]); cr = (hx < Rr) & (Rr > .3); sec = np.floor((an + np.pi) / (np.pi / 4)).astype(int) % 2
    put(cr, np.array(face)[np.clip(sec + (u < 3.4) + (w < -.5), 0, 3)][cr]); put(cr & (abs(u - 3.4) < .5), face[0]); put(cr & (u > 11), (15, 192, 194, 196)[st]); put(cr & (a < .6) & (w > 0), (15, 80, 192, 194)[st])
    for q in (0, 2.2, -2.2): t = -w * np.sin(q) + y * np.cos(q); p = w * np.cos(q) + y * np.sin(q); put((abs(t) < .7) & (p > 2.4) & (abs(p - 5 + abs(u - 1) * .22) < .8) & (u > -4) & (u < 5.4), 57); put((abs(t) < .9) & (abs(p - 4.2) < 1) & (u > 4.6) & (u < 6), 89)
    return C, (f, y), TZ

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    J = [(out, 'acmir', mirage()), (out, 'acprs', prism_body())] + [(out, 'acprstur' + (str(i) if i else ''), prism_turret(i)) for i in range(4)]
    if len(sys.argv) > 3: w = sys.argv[3]; J += [(w, 'acmir', mirage('hull')), (w, 'acmirtur', mirage('gun')), (w, 'acprs', prism_body()), (w, 'acprstur', prism_turret(0))]
    for o, n, (C, fy, z0) in J: emit(o, nn, n, C, fy, z0)
    print('FLH Mirage', *(round(6.034 * v) for v in (GF, 0, GZ)), sep=','); u = 13.4; print('FLH Prism', *(round(6.034 * v) for v in (CU + u * np.cos(TH), 0, CW + u * np.sin(TH))), sep=',')
