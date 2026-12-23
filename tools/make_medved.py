"""Medved APC (ID SVMDV): xe nua xich boc giap danh rieng cho Nga, thay Flak Track. Tac tu dau, khong dung khoi cua game goc hay cua mod nao.
Giu net nhan ra ngay cua Flak Track: hai banh lon phia truoc, xich o nua sau, mui xe nho ra truoc ca bin, sung phong khong tren noc.
Nang len: khoang linh hop giap vat hai mat kin mui, vay thep che xich, can huc, lo chau mai hai ben, bat cuon sau duoi.
Thap: cap dai lien nang 14,5 mm o giua de ban dat, hai nong flak chech len hai ben de ban may bay.
Don vi do la don vi game, f huong ra truoc, truc thap nam dung goc toa do nen khong can TurretOffset. In ra diem ban (FLH).
Chay: python3 tools/make_medved.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_rhino import olive, star

GZ, GF, GY = 27.4, 27.0, 1.9                          # dai lien: cao, dau nong, lech tam
FT, FV, FY = np.radians(28), 21.0, 7.4                # flak: goc ngang, chieu dai, lech tam
FO = (1.0, 27.0)                                      # truc quay cua cum flak (f, z)
WF, WZ, WR = 20.4, 6.5, 6.5                           # banh truoc

def flak_tip(): return FO[0] + FV * np.cos(FT), FY, FO[1] + FV * np.sin(FT)

def hull():
    f, y, z = grid(35, 35.4, 20, 0, 24); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); s_ = np.sign(y)
    # gam, truc truoc
    put((a < 10) & (z > 3.4) & (z < 10) & (f > -30) & (f < 28), 57); put((np.hypot(f - WF, z - WZ) < 1.6) & (a < 13), 57)
    # xich nua sau
    tracks(put, f + 13.6, a, z, 17.2, (-8.2, 0, 8.2), 10.4, 17.6)
    for k in (-8.2, 0, 8.2):
        r = np.hypot(f + 13.6 - k, z - 4.1); w = (a > 16.6) & (a < 18.3); put(w & (r < 4), 57); put(w & (r < 3.1), 91); put(w & (r < 3.1) & (z > 5.2), 89); put(w & (r < 1.9), 94); put(w & (r < .9), 88)
    # banh truoc: lop gai to, vanh thep nam bu long
    r = np.hypot(f - WF, z - WZ); an = np.arctan2(z - WZ, f - WF); w = (r < WR) & (a > 11.6) & (a < 17.8); put(w, 60); put(w & (r > WR - .95) & (np.floor(an * 11 / np.pi + (a > 14.7) * .5) % 2 == 0), 57); put(w & (r > WR - 1.6) & (a > 17), 57)
    put(w & (r < 3.9) & (a > 17), 0); h = (a > 16) & (a <= 17); put(h & (r < 3.9), 57); put(h & (r < 3.4), 91); put(h & (r < 3.4) & (z > WZ + 1.4), 89); put(h & (r < 2.4) & (r > 1.4) & (np.cos(an * 5) > .5), 57); put((r < 1.2) & (a > 15.8) & (a < 17.6), 88)
    # khoang linh va ca bin: hop giap vat hai mat, canh gay o z = 13,4
    hw = I(z, [8.4, 13.4, 21.6], [15.6, 17.6, 12.4]) - np.clip(-27.6 - f, 0, 9) * .45 - np.clip(f - 6, 0, 9) * .30
    top = I(f, [-32, -31, -28.4, 5.6, 12.6], [15.4, 17.4, 20.8, 20.8, 15.4]); low = I(f, [-32, -29.6, 2, 5, 13], [10.4, 8.6, 8.6, 5.8, 5.8])
    b = (f > -32) & (f < 12.8) & (a < hw) & (z > low) & (z < top); sk = b & (a > hw - 1.1); rf = b & (z > top - .9); up = sk & (z >= 13.4); lo = sk & (z < 13.4)
    put(b, 92); put(lo, 93); put(up, 91); put(rf, 90); put(sk & (abs(z - 13.4) < .5), 88); put(rf & (a > hw - 1.5) & (f < 5.6), 88); put(lo & (z < low + 1), 95)
    ws = rf & (f > 5.6); put(ws, 91)
    # mui xe: nap may hai ma vat, hai hang khe tan nhiet, luoi mui dung
    ht = I(f, [12, 26, 31.4], [17.4, 16, 12.4]); hh = 9.8 - np.clip(f - 14, 0, 30) * .07 - np.clip(z - 13.2, 0, 9) * .7; m = (f >= 12) & (f < 31.2) & (a < hh) & (z > 5.2) & (z < ht); mt = m & (z > ht - .9); ms = m & (a > hh - 1)
    put(m, 92); put(ms, 93); put(mt, 90); put(mt & (a < .45), 57); put(mt & (abs(f - 13) < .5), 57); lv = mt & (a > 2.2) & (a < 6) & (f > 16) & (f < 24); put(lv, 57); put(lv & (np.floor(f / 1.3) % 2 == 0), 91)
    lv = ms & (f > 24.6) & (f < 28.6) & (z > 7.4) & (z < 11); put(lv & (np.floor(z / .9) % 2 == 0), 57)
    g = m & (f > 30) & (a < 7) & (z > 6.2) & (z < 11.4); put(g, 57); put(g & (np.floor((a + .5) / 1.25) % 2 == 0), 91)
    # chan bun giap gap canh: mat tren phang, doc xuong mui, ma ngoai co tam thep bat bu long va mot vach mau phe
    ft = I(f, [11, 26.6, 31], [15.2, 15.2, 11.2]); fl = np.where(abs(f - WF) < 5.4, 13.2, np.clip(13.2 - (abs(f - WF) - 5.4) * 1.35, 8.4, 14)); e = (f > 11) & (f < 31) & (a > 8) & (a < 18.6 - np.clip(z - 13.6, 0, 9) * .7) & (z > fl) & (z < ft); o = e & (a > 17.5)
    put(e, 92); put(e & (z > ft - .9), 90); put(o, 91); put(o & (z < fl + .8), 57); put(e & (z > ft - .9) & (a > 16.4), 88); q = e & (z > ft - .9) & (f > 14) & (f < 24) & (a > 12) & (a < 16); put(q & ((abs(f - 14.5) < .5) | (abs(f - 23.5) < .5) | (abs(a - 12.5) < .5) | (abs(a - 15.5) < .5)), 94); put(e & (z > ft - .9) & (abs(f - 26) < 1) & (a > 11), 21)
    # kinh chan gio boc thep: hai khe nhin
    for s in (-1, 1):
        q = (f > 6.4) & (f < 11.6) & (abs(y - s * 5.6) < 4.2) & (z > top - .5) & (z < top + .7); put(q, 93); put(q & (z > top + .1), 89); put(q & (abs(f - 9) < .75) & (abs(y - s * 5.6) < 3.2) & (z > top - .2), 57); put(q & (abs(f - 9) < .4) & (abs(y - s * 5.6) < 2.6) & (z > top + .1), 62)
    put(ws & (a < .7), 57)
    # cua ca bin: ngoi sao vang tren ma mau phe, khe nhin hong
    d = sk & (f > -1.4) & (f < 5.4) & (z > 9.6) & (z < 19.4); put(d & ((abs(f + 1) < .45) | (abs(f - 5) < .45)), 57); q = up & (f > -.2) & (f < 4.4) & (z > 16.4) & (z < 18.6); put(q, 57); put(q & (abs(z - 17.4) < .5), 62)
    # hong khoang linh: ba lo chau mai, vach mau phe, gan dung
    for q in (-6.4, -14.6, -22.8):
        t = up & (abs(f - q) < 2.6) & (abs(z - 17) < 1.7); put(t, 93); put(t & (z > 18), 89); put(t & (np.hypot(f - q, (z - 16.8) * 1.1) < 1.05), 62)
    for q in (-2.4, -10.5, -18.7, -26.9): put(sk & (abs(f - q) < .5), 94)
    # vay thep che nua tren xich: bon tam, tam hai va bon mau phe, tam giua mang sao
    vo = 18.9 - np.where(z > 11.4, (z - 11.4) * .5, 0); P = (-31.4, -22.6, -13.8, -5, 3.8); n = np.clip(np.searchsorted(P, f) - 1, 0, 3); zl = 6.9 + np.where(n % 2 == 0, .8, 0) + np.clip(-28.4 - f, 0, 9) * .9
    v = (f > P[0]) & (f < P[4]) & (a > 14) & (a < vo) & (z > zl) & (z < 13); o = v & (a > vo - 1.1); put(v, 93); put(o, 92); put(v & (z > 12.1), 89); put(o & (z < zl + .9), 95); c = np.take(P, n) + 4.4
    for i, q in enumerate((True, False, True, False)):
        t = o & (n == i) & (z > zl + 1.1) & (z < 12) & (abs(f - c) < 3.5)
        if q: put(t, 22); put(t & (z > 11.2), 20)
        else:
            for j in (-3, 3): put(o & (np.hypot(f - c - j, z - 10) < .6) & (n == i), 57)
    for q in P[1:4]: put(o & (abs(f - q) < .5), 57)
    # noc: vanh thap, hai cua nap dai cho linh dung ban, hai ong thong hoi
    put((np.hypot(f, y) < 9.4) & (z > 20.2) & (z < 21.9), 57)
    for s in (-1, 1):
        q = (f > -25.6) & (f < -11.4) & (y * s > .8) & (y * s < 7.6) & (z > 20) & (z < 21.8); put(q, 92); put(q & (z > 21), 89); put(q & ((abs(f + 25.2) < .5) | (abs(f + 11.8) < .5) | (abs(y * s - 7.2) < .45)), 57); t = q & (z > 21) & (abs(f + 18.5) < 4.4) & (abs(y * s - 4.2) < 1.9); put(t, 21); put(t & (abs(f + 18.5) < .5), 57)
        put((np.hypot(f + 28, y - s * 8.6) < 1.3) & (z > 19) & (z < 22.4), 57)
    # hom do nghe, xeng cuoc tren vai trai; cuon cap tren vai phai
    q = (f > -22) & (f < -13) & (y < -13.6) & (y > -16.6) & (z > 13) & (z < 15.6); put(q, 74); put(q & (z > 14.8), 72); put(q & (abs(f + 17.5) < .5), 57)
    put(seg(p, None, (-24, 15.2, 14), (-4, 15.2, 14), .75), 55); put(seg(p, None, (-22, 16.4, 13.7), (-8, 16.4, 13.7), .7), 154)
    # can huc: dam thep chu V, hai cot, moc keo
    x = 33.4 - a * .14; q = (f > x - 1.7) & (f < x) & (a < 15.6) & (z > 5) & (z < 8.4); put(q, 56); put(q & (z > 7.6), 52); put(q & (z < 5.9), 59)
    for k in (4.6, 11.4): put((f > x - 1.6) & (f < x + .3) & (abs(a - k) < 1) & (z > 4) & (z < 10.8), 57)
    put((f > 28) & (f < 32) & (abs(a - 6) < 1) & (z > 5.6) & (z < 7.4), 57)
    for s in (-1, 1): put((f > 31) & (f < 34.2) & (abs(y - s * 1.6) < .7) & (z > 5.6) & (z < 7.6), 53)
    # den pha boc thep tren chan bun
    for s in (-1, 1):
        r = np.hypot(y - s * 13, z - 12.6); q = (f > 27) & (f < 31.6) & (r < 2.1); put(q, 57); put(q & (z > 13.8), 54); put(q & (f > 30.8) & (r < 1.5), 181); put(q & (f > 30.8) & (r < .8), 32)
    # duoi: cua hai canh, bac len, den, hai thung dau mau phe treo cao
    e = b & (f < -30.4); put(e & (a < .5), 57); put(e & (abs(a - 8.6) < .5) & (z < 17), 57); put(e & (abs(a - 1.8) < .5) & (abs(z - 13) < 1.4), 53)
    put((f > -34) & (f < -31) & (a < 8.4) & (z > 7.2) & (z < 8.6), 57); put((f > -32.6) & (f < -31) & (abs(a - 14) < 1.2) & (abs(z - 11) < 1), 200)
    d = np.hypot(f + 32.4, z - 15.4); m = (d < 2.5) & (a < 13); put(m, 74); put(m & (z > 16.4), 72); put(m & (z < 14.2), 77); put(m & (np.floor(y * .7 + z * .5) % 4 == 0), 76); put(m & (a > 12.2), 78)          # bat cuon buoc day
    for q in (3.4, 9.6): put((d < 2.8) & (abs(a - q) < .6), 57)
    for s in (-1, 1): t = e & (y * s > 2.8) & (y * s < 7.6) & (z > 9.8) & (z < 12.4); put(t, 22); put((f > -32.6) & t, 22)
    # ong xa dung ben phai mui, ang ten
    put((np.hypot(f - 11.4, y - 14) < 1.25) & (z > 13) & (z < 21), 60); put((np.hypot(f - 11.4, y - 14) < 1.6) & (z > 15) & (z < 18.6), 54); put((np.hypot(f + 27, y + 11.6) < .55) & (z > 17) & (z < 24), 57)
    return olive(C), (f, y), 0.

def turret():
    f, y, z = grid(13, 28, 13, 21, 42); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - 21
    # than thap: hop giap bat giac thap, vat ra truoc
    w = I(f, [-10.4, -7, 3, 9.6], [5.6, 7.2, 7.2, 4]); H = I(f, [-10.4, -4, 3.4, 9.6], [7.4, 9.4, 9.4, 4.4]); m = (f > -10.4) & (f < 9.6) & (a < w - np.clip(k - 5, 0, 9) * .4) & (k > 0) & (k < H); s_ = m & ((a > w - 1.1 - np.clip(k - 5, 0, 9) * .4) | (f < -9.4)); t = m & (k > H - 1)
    put(m, 92); put(s_, 93); put(s_ & (k > 5), 91); put(t, 90); put(t & (f > 3.4), 91); put(s_ & (k < 1.2), 95); put(t & (a > w - 3) & (f < 3.4), 88)
    q = t & (f > -8.6) & (f < -.6) & (a < 3.6); put(q, 21); put(q & star(-y, f + 4.6, 3), 179); put(q & ((f < -8) | (f > -1.2)), 57)
    q = (f < -9.6) & (f > -12.6) & (a < 4.4) & (k > 1.6) & (k < 6.4); put(q, 93); put(q & (k > 5.5), 89); put(q & (abs(a - 2) < .4), 57)                                 # hop dan sau
    # la chan sung may va cap nong 14,5 mm co ao tan nhiet
    q = (f > 7.4) & (f < 11) & (a < 4.4) & (abs(z - GZ) < 2.6 - np.clip(f - 9.6, 0, 9) * .5); put(q, 93); put(q & (z > GZ + 1.7), 89); put(q & (f > 10.2), 57)
    for s in (-1, 1):
        c = np.hypot(y - s * GY, z - GZ); put((f > 10) & (f < GF) & (c < .95), 57); q = (f > 11.4) & (f < 20.4) & (c < 1.35); put(q, 55); put(q & (np.floor(f / 1.1) % 2 == 0), 59); put(q & (z > GZ + .8), 52); put((f > GF - 2.4) & (f < GF) & (c < 1.3), 56); put((f > GF - 1) & (f < GF) & (c < .6), 62)
    # hai cum flak: gia do, hop khoa nong, nong dai chech len, loa che lua
    u = (f - FO[0]) * np.cos(FT) + (z - FO[1]) * np.sin(FT); v = -(f - FO[0]) * np.sin(FT) + (z - FO[1]) * np.cos(FT)
    for s in (-1, 1):
        d = y - s * FY; c = np.hypot(d, v); put((np.hypot(f - FO[0], z - FO[1]) < 2.4) & (abs(d) < 2.2), 57)
        q = (u > -8) & (u < 6) & (abs(d) < 2) & (abs(v) < 2.2); put(q, 92); put(q & (v > 1.3), 89); put(q & (v < -1.3), 95); put(q & (abs(u + 1) < .5), 57); t = q & (u > 1) & (u < 5) & (d * s > 1.1); put(t, 21)
        q = (u > -7) & (u < -1.6) & (d * s > 1.6) & (d * s < 4) & (abs(v - .4) < 2.4); put(q, 93); put(q & (v > 2), 90); put(q & (d * s > 3.2) & (np.floor(u / 1.2) % 2 == 0), 57)                                # bang dan
        q = (u > 5) & (u < FV); put(q & (c < 1.25), 57); put(q & (c < 1.25) & (v > .5), 53); q = q & (u < 9.6) & (c < 1.75); put(q, 56); put(q & (v > .8), 52); q = (u > FV - 3.6) & (u < FV) & (c < 1.2 + (u - FV + 3.6) * .28); put(q, 56); put(q & (v > .8), 52); put((u > FV - 1) & (u < FV) & (c < 1.1), 62)
    # kinh ngam mai
    q = (abs(f - 1.8) < 1.8) & (abs(y - 3.4) < 1.6) & (k > 9) & (k < 12); put(q, 57); put(q & (k > 11.2), 54); put(q & (f > 2.8) & (abs(y - 3.4) < 1) & (k > 9.8) & (k < 11.2), 249)
    return olive(C), (f, y), 21.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('svmdv', hull()), ('svmdvtur', turret())): emit(out, nn, n, C, fy, z0)
    for n, q in (('Primary', (GF, 0, GZ)), ('Secondary', flak_tip())): print(n, *(round(6.034 * v) for v in q), sep=',')
