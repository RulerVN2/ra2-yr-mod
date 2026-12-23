"""Mirage Tank va Prism Tank ban moi, tac tu dau (khong dung khoi cua game goc), lon hon mau goc.
Mirage: bon cum xich roi, than vat canh, hai tam chieu hinh nguy trang nga theo mai, phao nhiet nong dai, khong thap xoay.
Prism: than xich co may phat sau, thap thap, dau phat la khoi giap dac mat guong phang, sang dan khi sac; bon thap = bon nac sac (thap 0 day, thap 3 vua ban xong).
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
GZ, GF = 21.6, 43.6                                                     # do cao va dau sung
K = 1.07                                               # ti le ca xe Mirage
PA, PZ, PF, TL = 16.4, 26.4, -12.5, np.radians(38)                      # tam tam chieu hinh: ngang, cao, doc; do nga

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
    g_ = grid(33.4, 53, 26, 0, 42.6); f, y, z = (q / K for q in g_); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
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
        # mui huc: hai ngam giap truoc giua
        pr = (f > 25) & (f < 32.4 - a * .34) & (a < 7.6) & (z > 5 + np.clip(f - 28, 0, 9) * .5) & (z < 11.4 - np.clip(f - 25, 0, 9) * .5); put(pr, 91); put(pr & (z > 10.2 - np.clip(f - 25, 0, 9) * .5), 89); put(pr & (z < 6.4), 95); put(pr & (abs(a - 3.6) < .45), 57); put(pr & (a < 2.4) & (z > 8), 19)
        # hai ong xa dung sau ham sung
        for s in (-1, 1):
            q = np.hypot(f + 22.6, y - s * 8.6); ex = (q < 2.2) & (z > 14) & (z < 21.4 - (f + 22.6) * .6); put(ex, 60); put(ex & (z > 20.2 - (f + 22.6) * .6), 57); put(ex & (abs(z - 17.4) < .6), 92); put((q < 1.4) & (z > 19.4) & (z < 21.2 - (f + 22.6) * .6), 184)
        # duoi: hai ong xa phang, vach canh bao
        rr = h & (f < -27); put(rr & (a < 9.4) & (z > 7.6) & (z < 11.8), 57); put(rr & (a < 8.8) & (z > 8.2) & (z < 10.4) & (np.floor((y + 30) * .8) % 2 == 0), 61); put(rr & (a < 8.8) & (z > 10.8) & (z < 11.8) & (np.floor((y + 30) / 1.6) % 2 == 0), 184)
        dk = rf & (f < -15.4) & (f > -25.4) & (a < 7.4) & (a > .7); put(dk, 60); put(dk & (np.floor((f + a * .5) * .8) % 2 == 0), 57)
        # hai tam chieu hinh nga theo mai: khung luc giac dai, kinh toi, cac o luc giac phat sang
        n = (a - PA) * np.cos(TL) + (z - PZ) * np.sin(TL); t = -(a - PA) * np.sin(TL) + (z - PZ) * np.cos(TL); u = f - PF; hx = np.maximum(abs(t) / 9.8, abs(u) / 13.8 * .72 + abs(t) / 9.8 * .42)
        pn = (abs(n) < 2.2) & (hx < 1) & (z > 13); put(pn, 92); put(pn & (n > .6), 89); put(pn & (n < -.6), 95); put(pn & (n > -.2) & (abs(u) > 12.2) & (hx < 1), 19); put(pn & (n > 1.2) & (hx > .86) & (abs(u) < 12.2), 88); gs = pn & (n > .4) & (hx < .84); put(gs, 57)
        q = 6.6; best = np.full(f.shape, 9.); cid = np.zeros(f.shape, np.int8)
        for c, (cu, ct) in enumerate([(0, 0), (q, 0), (-q, 0), (q / 2, q * .866), (-q / 2, q * .866), (q / 2, -q * .866), (-q / 2, -q * .866), (1.5 * q, q * .866), (-1.5 * q, q * .866), (1.5 * q, -q * .866), (-1.5 * q, -q * .866)]):
            du, dt = abs(u - cu), abs(t - ct); d = np.maximum(du, du * .5 + dt * .866); k = d < best; best[k] = d[k]; cid[k] = c
        cell = gs & (best < q / 2 - .32); put(cell, 195); put(cell & (cid < 3), 193); put(cell & (best < 2.2), 2); put(cell & (cid < 3) & (best < 2.2), 9); put(cell & (cid == 0) & (best < 1.2), 15)      # giua sang, vien diu dan
        put((abs(u) < 5) & (n < -1.4) & (n > -3.4) & (abs(t) < 3), 57)
        for k in (-6, 6): put((abs(u - k) < .9) & (n < -1) & (n > -7) & (abs(t + n * .5 + 3.4) < 1) & (z > 14), 57)                                                         # chan do
        put((np.hypot(f + 25.4, y - 5.4) < .55) & (z > 15) & (z < 34), 57); put((np.hypot(f + 25.4, y - 5.4) < 1) & (z > 15) & (z < 19), 60); put((np.hypot(f + 25.4, y + 5.4) < .55) & (z > 15) & (z < 28), 57); put((np.hypot(f + 25.4, y + 5.4) < 1) & (z > 26.6) & (z < 28.4), 19)
    if part != 'hull':
        # ham sung: khoi giap ba tang mui nhon, ma nghieng day; to hon han xe thuong
        k = z - 14.6; tp = I(f, [-14.6, -9, 1, 14.4], [5, 11.4, 11.4, 7.4]); hw = I(f, [-14.6, -9, 3, 14.4], [5.6, 9.8, 9.8, 5]) - np.where(k > 5, (k - 5) * .75, (5 - k) * .10)
        m = (k > 0) & (k < tp) & (a < hw) & (f > -14.6) & (f < 14.4); rf = m & (k > tp - .8); sd = m & (a > hw - 1.2); put(m, 92); put(sd & (f > 3), 93); put(sd & (f <= 3), 91); put(sd & (k < 1.4), 95); put(sd & (abs(k - 5) < .45), 88); put(rf, 89); put(rf & (f > 1), 91); put(m & (abs(f - 3) < .4), 57); put(rf & (abs(a - 3.8) < 1.3) & (f > 4.4) & (f < 11), 19)
        ch = (f > 1) & (f < 13) & (a > hw - .4) & (a < hw + 1.3 - np.clip(f - 9, 0, 9) * .3) & (k > 1) & (k < 7.4 - np.clip(f - 8, 0, 9) * .4) & (z > 13); put(ch, 90); put(ch & (k < 1.8), 94); put(ch & (k > 6.6 - np.clip(f - 8, 0, 9) * .4), 88); put(ch & (abs(f - 6.6) < .4), 57)      # giap ma rieng
        hc = np.hypot(f + 5.4, y - 2.8); put((hc < 3) & (k > 11) & (k < 12.8), 93); put((hc < 2) & (k > 12) & (k < 13.3), 57)
        si = (abs(f - .4) < 2.3) & (abs(y + 3.2) < 2) & (k > 10) & (k < 14.8); put(si, 91); put(si & (k > 13.9), 89); put((f > 2.1) & (f < 3.2) & (abs(y + 3.2) < 1.4) & (k > 11.6) & (k < 13.8), 182)
        # phao nhiet co lon: be khoa hop, hai ray giap om loi nung do, bon vong giu, mieng loe hai buong
        w = (z - GZ) / .88; a = abs(y) / .88; core = np.hypot(a, w); bs = (f > 10) & (f < 20.4) & (a < 5 - np.clip(f - 15, 0, 9) * .22) & (abs(w) < 4.2 - np.clip(f - 15, 0, 9) * .25); put(bs, 94); put(bs & (w > 2.2), 90); put(bs & (abs(f - 15) < .5), 57); put(bs & (f > 15.8) & (f < 19) & (a > 2.4), 19); put(bs & (f > 15.8) & (f < 19) & (w > 1.8) & (a > 1.4), 19)
        w = (z - GZ) / .74; a = abs(y) / .74; core = np.hypot(a, w)      # thu mat cat nong cho gan ty le xe cua Mental Omega va M1 Abrams, giu chieu dai (docs/WORKFLOW.md)
        cr = (f > 20) & (f < GF - 2) & (core < 1.7); put(cr, 184); put(cr & (np.floor(f * .5) % 2 == 0), 180)
        r = (f > 20) & (f < GF) & (a > 1.3) & (a < 3.1) & (abs(w) < 2.1); put(r, 57); put(r & (w > 1.2), 54); put(r & (a > 2.3) & (abs(w) < .6), 60); put((f > 20) & (f < GF) & (a < 1.8) & (w < -1.2) & (w > -2.4), 57)
        for q in (21.4, 27.4, 33.4): c = (abs(f - q) < 1.2) & (a < 3.8) & (abs(w) < 3); put(c, 92); put(c & (w > 2), 89); put(c & (abs(f - q) < .4) & (w <= 2), 94)
        mz = (f > GF - 6.4) & (f < GF) & (a < 4.2 - np.clip(abs(w) - 1.8, 0, 9) * .7) & (abs(w) < 3.2); put(mz & (core > 1.5), 57); put(mz & (w > 2.4), 54); put(mz & (core > 1.5) & ((abs(f - GF + 4.6) < .6) | (abs(f - GF + 2.2) < .6)) & (a > 2.4), 184); put((f > GF - 6.4) & (f < GF - .8) & (core < 1.5), 179)
    return C, g_[:2], 0.

# ---------------------------------------------------------------- Prism
def prism_body():
    """than thuyen theo mau co dien: hai man giap dai om kin nua tren xich, mui che doi, mat doc giua thap hon"""
    f, y, z = grid(32, 34, 19.6, 0, 22); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    pod(put, f, a, z, -.5, 25.6, 9.6, 16.2, 9, (-17.6, -10.6, -3.6, 3.4, 10.4, 17.4))
    # long than va mat doc giua
    top = I(f, [-30, -28, 9, 27.4], [12, 14.4, 14.4, 7.4]); h = (f > -29.6) & (f < 27.4) & (a < 10.4) & (z > I(f, [-30, -24, 20, 27.4], [8, 4, 4, 6])) & (z < top); rf = h & (z > top - .9); gl = rf & (f > 9)
    put(h, 93); put(h & (z < 6), 95); put(rf, 90); put(gl, 91)
    for q in (9.6, 18.6): put(rf & (abs(f - q) < .45), 57)
    put(gl & (a > 3) & (a < 5.4) & (f > 10.6) & (f < 17.6), 19); v = gl & (f > 19.8) & (f < 22.2) & (a < 3.6); put(v, 57); put(v & (a < 3) & (f > 20.3) & (f < 21.8), 196); put(h & (f > 26.4) & (a < 5.6) & (np.floor((y + 30) / 1.4) % 2 == 0), 57)
    # hai man giap
    zt = I(f, [-31.6, -29, -26, 12, 25, 33.4], [12.6, 15.2, 16.4, 16.4, 14.4, 10.4]); zl = I(f, [-31.6, -22, 19, 33.4], [10.6, 5.6, 5.6, 9]); wo = 18.4 - np.where(z > 11.6, (z - 11.6) * .72, (11.6 - z) * .30) - np.clip(f - 26, 0, 9) * .32 - np.clip(-27 - f, 0, 9) * .3
    m = (f > -31.6) & (f < 33.4) & (a > 9.2 - np.clip(z - 14.4, 0, 9) * 0) & (a < wo) & (z > zl) & (z < zt); o = m & (a > wo - 1.1); r2 = m & (z > zt - .9); up = o & (z >= 11.6); lw = o & (z < 11.6)
    put(m, 92); put(up, 90); put(lw, 93); put(o & (abs(z - 11.6) < .5), 88); put(r2, 89); put(r2 & (f > 13), 90); put(lw & (z < zl + .9), 95); put(m & (a < 10) & (z > 12), 94)
    for q in (-20, -7, 6, 18.6): put((o | r2) & (abs(f - q) < .45), 57)
    put(lw & (z > 7.4) & (z < 10.2) & (f > -18.4) & (f < -8.6), 19); put(lw & (z > 7.4) & (z < 10.2) & (f > 7.6) & (f < 17), 19)
    for q in (-3.6, .4): put(lw & (abs(f - q) < 1.2) & (z > 8) & (z < 9.8), 57)
    cap = (o | r2) & (f > 24.4) & (f < 30.8) & (z > 10.6); put(cap, 19); put(cap & (abs(f - 24.8) < .5), 57)                                          # mui mau phe
    cap = (o | r2) & (f < -23.4) & (z > 12.2); put(cap, 19); put(cap & (f > -24.3), 57)
    lv = r2 & (a > 11) & (a < 14.4) & (f > 8.4) & (f < 16.4); put(lv, 94); put(lv & (np.floor(f * .8) % 2 == 0), 57); lv = r2 & (a > 10.6) & (a < 14.4) & (f > -18) & (f < -10); put(lv, 57); put(lv & (np.floor(f * .7) % 2 == 0), 61)
    for s in (-1, 1):
        lp = (abs(y - s * 13) < 2.2) & (f > 29.6) & (f < 34) & (abs(z - 9.9) < 1.2); put(lp, 57); put(lp & (abs(y - s * 13) < 1.6) & (abs(z - 9.9) < .8), 33); tl = (abs(y - s * 14) < 2) & (f < -30.8) & (abs(z - 11.7) < 1); put(tl, 57); put(tl & (abs(y - s * 14) < 1.5) & (abs(z - 11.7) < .7), 200)
    # duoi: luoi tan nhiet, vach canh bao; hai hop tu tren san sau
    rr = h & (f < -28.6); put(rr & (a < 8) & (z > 8.4) & (z < 11.4), 57); put(rr & (a < 7.4) & (z > 8.8) & (z < 11) & (np.floor((y + 30) * .8) % 2 == 0), 61); put(rr & (a < 6.4) & (z > 12) & (np.floor((y + 30) / 1.6) % 2 == 0), 184)
    b = (f > -27) & (f < -15.4) & (a > 1) & (a < 7.4) & (z > 13) & (z < 18.4 - np.clip(-24 - f, 0, 9) * .8 - np.clip(a - 5.8, 0, 9) * .8); put(b, 92); put(b & (z > 17.4 - np.clip(-24 - f, 0, 9) * .8), 90); put(b & (abs(f + 21) < .5), 57)
    for q in (-24, -18.2): put(b & (abs(f - q) < .8) & (z > 14), 193)
    ring = np.hypot(f, y); put((ring < 11.4) & (z > 13) & (z < 15.6), 57); put((ring < 10.6) & (z > 13) & (z < 16.4), 94); return C, (f, y), 0.

CU, CW, TZ = 1.6, 34.4, 15.8                            # truc quay dau phat, chan thap
def prism_turret(st):
    """dau phat co dien: vay ban nguyet mong, mat truoc la lang kinh dung; nang cap thanh ba vay va lang kinh vat canh. Luoi liem mau phe sau lung dung dan len khi sac (st 0: sac day, 3: vua ban xong)"""
    f, y, z = grid(20, 20, 15, TZ, 50.6); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - TZ
    br, md, dk = ((15, 80, 192), (80, 192, 193), (193, 194, 195), (196, 197, 198))[st]
    # thap thap tron, ma mau phe, hai hop tu hai ben
    r = np.hypot(f * .92, y); put((r < 10.4) & (k < 1.6), 57); R = 10.2 - np.clip(k - 3, 0, 9) * .95 - np.clip(1.4 - k, 0, 2) * .5; m = (r < R) & (k > .6) & (k < 7.4); sd = m & (r > R - 1.1); rf = m & (k > 6.4); fr = f > a * 1.05
    put(m, 92); put(sd, 91); put(sd & (k < 2), 95); put(sd & fr, 90); put(rf, 89); ck = sd & ~fr & (f > -3.4) & (k > 1.8); put(ck, 19)
    for t in (.8, 1.96): put((sd | rf) & (abs(np.arctan2(a, f) - t) < .06), 57)
    for q in (-2.9, 2.9): e = m & (r > R - .9) & fr & (abs(y - q) < .9) & (k > 3) & (k < 4.8); put(e, 182)
    bx = (f > -12.6) & (f < 3.6) & (a > 8.4) & (a < 13.2 - np.clip(k - 4, 0, 9) * .7) & (k > .6) & (k < 6); o = bx & (a > 12.1 - np.clip(k - 4, 0, 9) * .7); put(bx, 92); put(bx & (k > 5.1), 90); put(o, 19); put(bx & (abs(f + 4.6) < .5), 57)
    for q in (-10, -7.2, -2, .8): put(o & (abs(f - q) < .8) & (k > 1.8) & (k < 4), md)                                                                # o den bao sac
    bk = (f < -7) & (f > -14.4) & (a < 5.4) & (k > .8) & (k < 5.4 - np.clip(-11 - f, 0, 9) * .8); put(bk, 93); put(bk & (k > 4.4 - np.clip(-11 - f, 0, 9) * .8), 90); put(bk & (f < -13.6) & (a < 4.4), 57); put(bk & (f < -13.6) & (a < 4) & (np.floor((y + 30) / 1.5) % 2 == 0), 184)
    # co
    nk = (abs(f - .6) < 3.4 - k * .06) & (a < 3) & (k > 6) & (z < CW - 3); put(nk, 57); put(nk & (np.floor(k * .55) % 2 == 0), 60)
    u, w = f - CU, z - CW; F0 = 5.2
    def fin(R1, H1, a0, a1, ub, glow):
        """vay: mat truoc phang, lung cong; bac vien, ranh sang chay theo lung"""
        v = ub - u; q = np.hypot(v / R1, (w + .6) / H1); t = np.clip(q, 0, 1); hw = a1 - (a1 - a0) * .45 * t**3; c = (a > a0 if a0 > 1 else a >= 0) & (a < hw) & (v > 0) & (q < 1); rim = c & (q > .86); put(c, 92); put(c & (a > hw - .9), 91); put(rim, 89); put(rim & (w < -2), 94); put(c & (a > hw - .8) & (q > .62) & (q < .74) & (v > 1.4), glow); put(c & (v < 1), 57); return c
    fin(13.4, 11.6, 0, 2.5, F0, md)
    fin(8.4, 7, 3.9, 5.5, F0 - 3.4, dk)
    pv = np.hypot(u + 1.6, w + 1); put((pv < 2.6) & (a < 6.6), 57); put((pv < 2.6) & (a > 5.6) & (a < 6.6), 93); put((pv < 1.4) & (a > 5.6) & (a < 7), 89)              # truc noi ba vay
    # lang kinh: thanh pha le mong mui nhon chay doc mat truoc, vat cheo hai dau; vay phu chi co khe sang
    cr = (abs(w + .3) < 10.2 - np.clip(u - F0, 0, 9) * 1.5) & (a < 1.9) & (u > F0 - 1.2) & (u < F0 + .6 + (1.9 - a) * 1.2); put(cr, md); put(cr & (a < .8), br); put(cr & (abs(w + .3) > 8), dk)
    put((abs(w + .6) < 4.6) & (abs(a - 4.7) < .6) & (u > F0 - 5) & (u < F0 - 3.1), md)
    for s in (-1, 1): put((abs(w + .3 - s * 10.6) < .8) & (a < 1.8) & (u > F0 - 2.4) & (u < F0 + 1), 57)
    # luoi liem mau phe om sat lung vay
    U, q0 = u - 2.4, w + .8; th = np.degrees(np.arctan2(q0, U)) % 360; rr = np.hypot(U, q0); c0 = (92, 112, 134, 156)[st]; L = 74; e = np.clip((th - c0) / L, .04, .96); hw = np.sin(e * np.pi)**.6
    cs = (th > c0) & (th < c0 + L) & (rr > 13) & (rr < 13.4 + 2.8 * hw) & (a < .8 + 1.8 * hw); put(cs, 19); put(cs & (rr < 13.8), 57); put(cs & (rr > 12.6 + 2.8 * hw) & (a < .5), 21)
    tm = np.radians(c0 + L * .5); ln = seg((U, y, q0), None, (-3, 0, 0), (13.4 * np.cos(tm), 0, 13.4 * np.sin(tm)), .9); put(ln & (C == 0), 57)
    return C, (f, y), TZ

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    J = [(out, 'acmir', mirage()), (out, 'acprs', prism_body())] + [(out, 'acprstur' + (str(i) if i else ''), prism_turret(i)) for i in range(4)]
    if len(sys.argv) > 3: w = sys.argv[3]; J += [(w, 'acmir', mirage('hull')), (w, 'acmirtur', mirage('gun')), (w, 'acprs', prism_body()), (w, 'acprstur', prism_turret(0))]
    for o, n, (C, fy, z0) in J: emit(o, nn, n, C, fy, z0)
    print('FLH Mirage', *(round(6.034 * v) for v in (GF * K, 0, GZ * K)), sep=','); print('FLH Prism', *(round(6.034 * v) for v in (CU + 8.4, 0, CW)), sep=',')
