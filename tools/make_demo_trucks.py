"""Ba xe cam tu cua phe Xo Viet, tac tu dau, khong dung khoi cua game goc hay cua mod nao (docs/SOVIET.md):
svdmt  Demolition Truck (Nga): xe tai mui dai, thung ho cho mot qua bom hang khong co lon, duoi bom thoi ra sau. Giu net xe tai mui dai cua ban goc.
svwhc  Warhead Carrier (Dong Au): xe tam banh boc thep, thung chi dung dung giua lung dung dau dan hat nhan, canh tan nhiet, khe sang xanh, nap mang dau phong xa.
svbrn  Blast Runner (Latin): xe bon banh nho thap, khung ong, ba thung xang va bo thuoc no buoc sau duoi.
Don vi do la don vi game, f huong ra truoc.
Chay: python3 tools/make_demo_trucks.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_rhino import olive, star

def wheel(put, f, a, z, wf, R, a0, a1, wz=None):
    """banh gai to, vanh thep lom, nam bu long"""
    wz = R if wz is None else wz; r = np.hypot(f - wf, z - wz); an = np.arctan2(z - wz, f - wf); w = (r < R) & (a > a0) & (a < a1); put(w, 60)
    put(w & (r > R - .95) & (np.floor(an * 11 / np.pi + (a > (a0 + a1) / 2) * .5) % 2 == 0), 57); put(w & (r > R - 1.5) & (a > a1 - .8), 57); put(w & (r < R * .62) & (a > a1 - .8), 0)
    h = (a > a1 - 1.8) & (a <= a1 - .7); put(h & (r < R * .62), 57); put(h & (r < R * .54), 91); put(h & (r < R * .54) & (z > wz + R * .2), 89); put(h & (r < R * .38) & (r > R * .2) & (np.cos(an * 5) > .5), 57); put((r < R * .19) & (a > a1 - 1.8) & (a < a1 - .2), 88)

def lamp(put, f, y, z, x, s, w, h, r=1.9):
    d = np.hypot(y - s * w, z - h); put((f > x - 3) & (f < x) & (d < r), 57); put((f > x - 3) & (f < x) & (d < r) & (z > h + r * .5), 54); put((f > x - .8) & (f < x + .1) & (d < r - .55), 181); put((f > x - .8) & (f < x + .1) & (d < r * .45), 33)

def hazard(put, m, u):
    put(m, 57); put(m & (np.floor(u / 1.7) % 2 == 0), 180)

# ------------------------------------------------------------------ Demolition Truck
BZ, BR, B1 = 21.4, 8.8, 1.4                              # qua bom: truc cao, ban kinh, mui

PF = [-39, -36, -27, -17, -6, -2.4, 0, B1]; PR = [2.6, 3.0, 5.4, BR, BR, 7.4, 5.0, 1.2]      # dang giot nuoc: duoi thon dai, mui tu

def bomb(put, f, y, z):
    v, w = y, z - BZ; c = np.hypot(v, w); up = w > BR * .42; dn = w < -BR * .35; b = I(f, PF, PR); m = (f > -38) & (f < B1) & (c < b); up = m & (w > b * .42); hi = m & (w > b * .82); dn = m & (w < -b * .35)
    put(m, 55); put(up, 52); put(hi, 49); put(dn, 59)
    for q in (-27, -17, -6): put(m & (abs(f - q) < .45), 60)                                                      # moi han
    k = m & (f > -13.4) & (f < -9.8); put(k, 22); put(k & up, 20); put(k & dn, 25)                              # mot vach mau phe, mot vach vang hep
    k = m & (f > -3.4) & (f < -2); put(k, 182); put(k & dn, 184)
    put((f > B1 - 1) & (f < B1 + 1) & (c < 1.5), 57)
    for q in (-15.4, -7.6): put((abs(f - q) < 1) & (abs(v) < .9) & (w > BR - .6) & (w < BR + 1), 57)
    # bon canh duoi lon chu X, nua ngoai mau phe, noi nhau bang khung vuong mong: net nhan ra tu moi goc
    p, q = (v + w) / 2**.5, (w - v) / 2**.5
    for a, o in ((p, q), (q, p)):
        r = abs(a); k = (abs(o) < .8) & (r < 11.4) & (r > 2.2) & (f > -39) & (f < -22.5 - np.clip(r - 3, 0, 20) * .95); put(k, 54); put(k & (w > 0), 51); put(k & (r > 7), 22); put(k & (r > 7) & (w > 0), 21); put(k & ((r > 10.5) | (f > -23.6 - np.clip(r - 3, 0, 20) * .95)), 57)
    s = np.maximum(abs(v), abs(w)); put((f > -39) & (f < -36.6) & (s > 7.2) & (s < 8.2), 57); put((f > -39) & (f < -36.6) & (s > 7.2) & (s < 8.2) & (w > 7), 53)

def truck():
    f, y, z = grid(39.5, 37, 17, 0, 32); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # khung gam, cau truc, nhip
    put((abs(a - 5) < 1.4) & (z > 7) & (z < 10.6) & (f > -31) & (f < 30), 57); put((a < 5) & (abs(z - 8.6) < .8) & (np.floor(f / 5) % 2 == 0) & (abs(f) < 29), 59)
    for q in (20.4, -12.4, -23.8): put((np.hypot(f - q, z - 6) < 1.5) & (a < 11), 57); put((abs(f - q) < 5) & (abs(a - 7.6) < .8) & (abs(z - 8.4 + abs(f - q) * .22) < .7), 53)
    wheel(put, f, a, z, 20.4, 6.2, 9.6, 14.8)
    for q in (-12.4, -23.8): wheel(put, f, a, z, q, 6.2, 8.6, 15)
    # mui xe dai: nap khum, hai hang khe tan nhiet, luoi dung
    ht = I(f, [10, 27, 31], [20, 18.4, 16.6]); hw = 7.6 - np.clip(f - 14, 0, 30) * .06; h = (f > 10) & (f < 31) & (a < hw - np.clip(z - ht + 3, 0, 9) * .9) & (z > 7.4) & (z < ht); t = h & (z > ht - 1.4 - np.clip(a - 4, 0, 9) * .5); s_ = h & (a > hw - 1.1)
    put(h, 92); put(s_, 93); put(t, 90); put(t & (a < .45), 57); g = s_ & (f > 15) & (f < 25) & (z > 11.4) & (z < 16); put(g, 57); put(g & (np.floor(f / 1.3) % 2 == 0), 91)
    g = t & (a > 1.6) & (a < 5) & (f > 14) & (f < 20); put(g & (np.floor(f / 1.2) % 2 == 0), 57); g = t & (a < 3.4) & (f > 21.4) & (f < 26.6); put(g, 21); put(g & star(-y, f - 24, 2.3), 179)
    g = h & (f > 30); put(g, 57); put(g & (a < 6.4) & (z > 8.4) & (z < 15.6) & (np.floor((y + 40.5) / 1.25) % 2 == 0), 91); put((f > 30) & (f < 32) & (a < 7.2) & (z > 15.4) & (z < 16.8), 54)
    # chan bun banh truoc: khoi cong roi hai ben
    r = np.hypot(f - 20.4, z - 5.6); e = (r > 7) & (r < 9.8) & (z > 7.6) & (a > 6.6) & (a < 15.4); put(e, 92); put(e & (r > 8.8), 90); put(e & (a > 14.3), 91); put(e & (a > 14.3) & (r < 7.8), 57); put(e & (r > 8.8) & (a > 13.4), 88)
    e = (f > 9) & (f < 13) & (a > 10) & (a < 15) & (abs(z - 7.4) < 1); put(e, 57)                                                          # bac len
    for s in (-1, 1): lamp(put, f, y, z, 31.4, s, 10.2, 13.2); put((f > 27.6) & (f < 30) & (abs(y - s * 10.2) < 2.2) & (z > 9) & (z < 12), 92)
    # can truoc soc vang den, moc keo
    x = 33 - a * .1; q = (f > x - 1.9) & (f < x) & (a < 14.4) & (z > 5.4) & (z < 9.2); put(q, 56); put(q & (z > 8.4), 52); hazard(put, q & (f > x - 1) & (z > 6) & (z < 8.5), y + z)
    for s in (-1, 1): put((f > 31) & (f < 34) & (abs(y - s * 5) < .8) & (abs(z - 5.6) < 1), 53)
    # ca bin boc thep: kinh truoc hai khe, cua mang sao
    b = (f > 1.4) & (f < 11.6 - np.clip(z - 19, 0, 9) * .42) & (a < 11.8 - np.clip(z - 17, 0, 9) * .22) & (z > 8.6) & (z < 26.4); sk = b & (a > 10.8 - np.clip(z - 17, 0, 9) * .22); rf = b & (z > 25.4); fr = b & (f > 10.5 - np.clip(z - 19, 0, 9) * .42)
    put(b, 92); put(sk, 91); put(rf, 89); put(fr, 91); put(b & (f < 2.4), 93); put(rf & (a > 9), 88); put(sk & (abs(z - 18.4) < .45), 88); put(sk & (z < 10), 95)
    g = fr & (z > 19.6) & (z < 24.2) & (a < 9.2); put(g, 57); q = g & (z > 20.4) & (z < 23.4) & (a > .8) & (a < 8.4); put(q, 62); put(q & (z > 22.6) & (a > 3), 197)
    g = sk & (f > 3.2) & (f < 9) & (z > 19.8) & (z < 23.8); put(g, 57); q = g & (f > 4) & (f < 8.2) & (z > 20.5) & (z < 23.1); put(q, 62); put(q & (z > 22.3) & (f < 6.6), 197)
    put(sk & (f > 2.4) & (f < 10.4) & ((abs(f - 2.8) < .45) | (abs(f - 9.8) < .45)) & (z < 25), 57); g = sk & (f > 3.6) & (f < 9.2) & (z > 11.4) & (z < 17); put(g, 22); put(g & (z > 16), 20); put(g & star(f - 6.4, z - 14.1, 2.5), 179); put(sk & (abs(f - 9) < .6) & (abs(z - 18.9) < .5), 54)
    g = (f > 9.6) & (f < 11.4) & (a < 9.6) & (abs(z - 25.6) < .8); put(g, 91)                                                          # mai che nang
    for q in (-5.4, 0, 5.4): d = np.hypot(f - 7.4, y - q); put((d < 1.3) & (z > 26) & (z < 28), 57); put((d < 1.1) & (z > 26.8) & (z < 28.4), 181 if q else 200)
    for s in (-1, 1): put(seg(p, None, (10, s * 11.6, 19), (12.4, s * 14.4, 21.4), .6), 57); q = (abs(f - 12.4) < .7) & (abs(y - s * 14.6) < 1.2) & (z > 19.6) & (z < 23.4); put(q, 57); put(q & (f < 12), 45)      # guong
    # ong xa dung sau ca bin
    c = np.hypot(f + .4, y + 13); put((c < 1.2) & (z > 9) & (z < 30.6), 57); q = (c < 1.75) & (z > 14) & (z < 23); put(q, 54); put(q & (np.floor(z / 1.2) % 2 == 0), 57); put((c < 1.5) & (z > 28.6) & (z < 30.8), 53)
    # thung ho: san, thanh thap co tru, tam giua mau phe
    q = (f > -31) & (f < 0) & (a < 14.4) & (z > 11.4) & (z < 13.4); put(q, 93); put(q & (z > 12.6), 57); put(q & (z > 12.6) & (np.floor(f / 1.4) % 2 == 0), 94)
    w = (f > -31) & (f < 0) & (a < 15.2) & (z > 11) & (z < 19.4) & ((a > 13.6) | (f > -1.4)); put(w, 92); o = w & (a > 14.3); put(o, 91); put(w & (z > 18.5), 89); put(w & (z < 12.2), 95); put(w & (a < 13.7), 93)
    for i, q in enumerate((-26, -15.6, -5.2)): k = o & (abs(f - q) < 4) & (z > 12.8) & (z < 17.8); put(k, 22 if i != 1 else 93); put(k & (z > 16.9), 20 if i != 1 else 90)
    k = o & (abs(f + 15.6) < 4) & (z > 13.2) & (z < 17.4); hazard(put, k, f + z)
    for q in (-30.5, -20.8, -10.4, -.6): put(((a > 13.4) & (a < 15.8)) & (abs(f - q) < .75) & (z > 10.6) & (z < 20.6), 57)
    for s in (-1, 1): put((f > -33) & (f < -30.6) & (abs(y - s * 12.4) < 1.6) & (abs(z - 12) < 1.1), 57); put((f > -33.2) & (f < -32) & (abs(y - s * 12.4) < 1.1) & (abs(z - 12) < .7), 200)
    # yen do bom, day xich
    for q in (-20.4, -5.8): k = (abs(f - q) < 1.5) & (a < 11.6) & (z > 13) & (z < 13.6 + a * .72); put(k, 93); put(k & (z > 12.4 + a * .72), 57)
    bomb(put, f, y, z); c = np.hypot(y, z - BZ)
    for q in (-20.4, -5.8): k = (abs(f - q) < .8) & (c > I(f, PF, PR) - .4) & (c < I(f, PF, PR) + .7); put(k, 57)
    # thung dau va binh khi duoi gam
    for s, c0 in ((1, 74), (-1, 22)): c = np.hypot(y - s * 12, z - 8); k = (f > -3.6) & (f < 7) & (c < 2.8); put(k, c0); put(k & (z > 9.6), c0 - 2); put(k & (z < 6.6), 57); [put((c < 3.1) & (abs(f - q) < .5), 57) for q in (-2, 1.7, 5.4)]
    return olive(C), (f, y), 0.

# ------------------------------------------------------------------ Warhead Carrier
CF, CR, CT = -9.6, 14.2, 33.0                             # thung chi: tam, ban kinh, nap

def carrier():
    f, y, z = grid(37, 37, 20, 0, 36); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    put((a < 9) & (z > 5) & (z < 11) & (abs(f) < 33), 57)
    for q in (25.4, 11.6, -13, -26.2): wheel(put, f, a, z, q, 6.6, 11.4, 18); put((np.hypot(f - q, z - 6.6) < 1.7) & (a < 12), 57)
    # than hop giap thap chay suot, vat mep
    b = (f > -35) & (f < 34) & (a < 18.6 - np.clip(z - 14, 0, 9) * .6) & (z > 11.4 + np.clip(abs(f) - 31, 0, 9) * .4) & (z < 16.8); o = b & (a > 17.4 - np.clip(z - 14, 0, 9) * .6); t = b & (z > 15.8); put(b, 93); put(o, 91); put(t, 90); put(o & (z < 12.4), 95); put(t & (a > 15), 88)
    for q in (18.4, -.6, -19.6): put(o & (abs(f - q) < .5), 57); 
    for q in (25.4, 11.6, -13, -26.2): k = (abs(f - q) < 5) & (a > 17.6) & (a < 19) & (z > 11.4) & (z < 14.6); put(k, 92); put(k & (z > 13.6), 89); k = k & (a > 18.4) & (abs(f - q) < 3.8) & (z < 13.4) & (z > 12); put(k, 22)
    # ca bin mot khoi rong het xe, mui tu vat, khe kinh chi hep
    top = I(f, [8.4, 10, 22, 26.4, 35], [23, 26, 26, 24.6, 16.4]); hw = 17.4 - np.clip(z - 18, 0, 20) * .5 - np.clip(f - 28, 0, 9) * .4; k = (f > 8.6) & (f < 35.4 - np.clip(16 - z, 0, 9) * .7) & (a < hw) & (z > 9.6) & (z < top); s_ = k & (a > hw - 1.1); r = k & (z > top - 1)
    put(k, 92); put(s_, 91); put(r, 89); put(k & (f < 9.6), 93); put(r & (f > 25), 91); put(s_ & (abs(z - 18) < .45), 88); put(r & (a > hw - 2) & (f < 26), 88); put(k & (z < 11), 95)
    g = r & (f > 25.6) & (f < 31) & (a < 12.6); put(g, 57); q = g & (f > 26.8) & (f < 29.8) & (abs(a - 6.4) < 5); put(q, 62); put(q & (f < 27.7) & (abs(a - 7.4) < 2.4), 197); 
    for q in (-6.4, 6.4): put(g & (abs(y - q) < .5), 57)
    g = s_ & (f > 17) & (f < 24.6) & (z > 19.4) & (z < 23); put(g, 57); q = g & (f > 17.8) & (f < 23.8) & (z > 20.2) & (z < 22.3); put(q, 62); put(q & (z > 21.5) & (f < 21), 197)
    put(s_ & (f > 15) & (f < 25.6) & ((abs(f - 15.4) < .45) | (abs(f - 25.2) < .45)) & (z > 11.4) & (z < 24), 57); g = s_ & (f > 16.6) & (f < 24) & (z > 12) & (z < 17); put(g, 22); put(g & (z > 16), 20); put(g & star(f - 20.3, z - 14.3, 2.3), 179)
    # mui: luoi dung, den doi, can huc day
    g = (f > 33) & (f < 35.8) & (a < 6.4) & (z > 9.6) & (z < 14.8); put(g, 57); put(g & (np.floor((y + 40.6) / 1.3) % 2 == 0), 91)
    for s in (-1, 1): lamp(put, f, y, z, 35.6, s, 9.2, 13, 1.9); lamp(put, f, y, z, 35.2, s, 13, 13, 1.6)
    x = 37 - a * .16; q = (f > x - 2.4) & (f < x) & (a < 17) & (z > 4.6) & (z < 9.8); put(q, 56); put(q & (z > 9), 52); hazard(put, q & (f > x - 1) & (z > 5.6) & (z < 8.8), y + z)
    # noc: cua nap mau phe, ong hut loc khong khi doi, day den
    d = np.hypot(f - 17.4, y - 6.4); put((d < 3.6) & (z > 25.4) & (z < 27.2), 57); put((d < 2.9) & (z > 26.4) & (z < 27.4), 21); put((abs(f - 17.4) < .5) & (d < 2.9) & (z > 26.4) & (z < 27.4), 57)
    for j in (-8.6, -4.6): d = np.hypot(f - 15.4, y - j); put((d < 1.5) & (z > 25) & (z < 29.4), 93); put((d < 2) & (z > 28) & (z < 30), 57); put((d < 1.4) & (z > 29.2) & (z < 30.2), 53)
    k = (abs(f - 23) < 1) & (a < 10) & (z > 25.4) & (z < 27.2); put(k, 57)
    for j in (-7.5, -2.5, 2.5, 7.5): put((np.hypot(y - j, z - 26.5) < 1) & (f > 23) & (f < 24.6), 181)
    # ---- thung chi dung: be do, than co canh tan nhiet, khe sang xanh, nap bu long
    u, v = f - CF, y; c = np.hypot(u, v); an = np.arctan2(v, u); put((c < CR + 1.6) & (z > 15.8) & (z < 18.4), 57); put((c < CR + 1.6) & (z > 17.6) & (z < 18.4), 53)
    m = (c < CR - 1.4) & (z > 17) & (z < CT - 1.6); put(m, 58); sun = np.cos(an - 2.2) * .5 + .5
    n = 18; fin = np.abs(((an / (2 * np.pi) * n) % 1) - .5) < .24; rim = m & (c > CR - 2.6); glow = rim & (z > 20) & (z < 29.4) & ~fin; put(rim, 60); put(glow, 171); put(glow & (z > 21.4) & (z < 28), 168)
    k = (c < CR) & (c > CR - 2.6) & (z > 18) & (z < 30.2) & fin; put(k, 56); put(k & (c > CR - .9), 53); put(k & (z > 29.2), 51)
    for zc in (20.4, 28.8): k = (c < CR + .5) & (c > CR - 1) & (abs(z - zc) < .8); put(k, 93); put(k & (z > zc), 90)                                             # hai dai om
    k = (c < CR + .7) & (abs(z - 23.6) < 2.2) & (c > CR - 1.4) & ((abs(abs(an) - np.pi / 2) < .26) | (abs(abs(an) - np.pi) < .22)); put(k, 22); put(k & (z > 25), 20); put(k & (abs(z - 23.6) < .4), 57)     # tam mau phe hai ben va sau
    q = (c < CR - .2) & (z > 30) & (z < CT - .6); put(q, 55); put(q & (c > CR - 1.4), 53); lid = (c < CR - 2) & (z > CT - 1.4) & (z < CT); put(lid, 183); put(lid & (c > CR - 3.2), 57)
    put(q & (c > CR - 1.7) & (z > CT - 1.8) & (np.cos(an * 10) > .7), 60)
    tf = lid & (c > 2.7) & (c < 9.4) & (np.cos(an * 3) > .5); put(lid & (c < CR - 3.2) & (c > 10.2), 182); put(tf, 60); put(lid & (c < 1.7), 60)                       # dau phong xa ba canh nhin tu tren
    # bon tay kep chong thuy luc quanh thung
    for sx in (-1, 1):
        for s in (-1, 1): e = (CF + sx * 11.4, s * 11.4, 30.4); g0 = (CF + sx * 16.2, s * 14.6, 16.4); put(seg(p, None, g0, e, 1.1), 57); put(seg(p, None, np.array(g0) * .5 + np.array(e) * .5, e, .7), 43); put(seg(p, None, (CF + sx * 9.6, s * 9.6, 31.2), e, 1.3), 91)
    # duoi xe: tu bom lam mat, quat, ong dan vao thung
    k = (f > -35) & (f < -26.4) & (a < 12.4) & (z > 16) & (z < 22.6 - np.clip(-32 - f, 0, 9) * .7); put(k, 92); put(k & (z > 21.7 - np.clip(-32 - f, 0, 9) * .7), 90); put(k & (a > 11.4), 91); g = k & (f < -34) & (a < 10) & (z > 16.8) & (z < 20); put(g, 57); put(g & (np.floor(z / 1.1) % 2 == 0), 92)
    for s in (-1, 1): d = np.hypot(f + 30.4, y - s * 6); k = (d < 3.4) & (z > 21.6) & (z < 23.2); put(k, 57); an2 = np.arctan2(y - s * 6, f + 30.4); put(k & (d < 2.8) & (np.cos(an2 * 5) > .2), 53); put(k & (d < .9), 91); put(seg(p, None, (-27, s * 11, 20), (-22.6, s * 10, 24), 1.1), 53)
    for s in (-1, 1): q = (f > -36) & (f < -34) & (abs(y - s * 14.4) < 2) & (abs(z - 14) < 1.2); put(q, 57); put(q & (f < -35) & (abs(y - s * 14.4) < 1.4) & (abs(z - 14) < .8), 200)
    q = (f > -35.8) & (f < -34) & (a < 11) & (z > 9) & (z < 12.6); hazard(put, q, y + z)
    put((np.hypot(f + 32, y - 13.4) < .55) & (z > 16) & (z < 35), 57); put((np.hypot(f + 32, y - 13.4) < 1.1) & (z > 33) & (z < 35), 21)
    return olive(C), (f, y), 0.

# ------------------------------------------------------------------ Blast Runner
def runner():
    f, y, z = grid(23, 23, 14, 0, 21); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    for q in (14, -13.4): wheel(put, f, a, z, q, 5.4 if q > 0 else 5.8, 8.6, 13.4)
    for q in (14, -13.4):
        put((np.hypot(f - q, z - 5.6) < 1) & (a < 9), 57)
        for s in (-1, 1): put(seg(p, None, (q + 3.4, s * 5, 6), (q, s * 8.8, 5.6), .7), 53); put(seg(p, None, (q - 3.4, s * 5, 6), (q, s * 8.8, 5.6), .7), 53); c0, c1 = np.array((q, s * 8, 6.4)), np.array((q - 1.4, s * 5.6, 13)); put(seg(p, None, c0, c1, .85), 21); put(seg(p, None, c0, c0 * .55 + c1 * .45, .6), 45)     # cang chu A, giam xoc mau phe
    # than thuyen hep, mui doc
    top = I(f, [-20, -8, 5, 8, 19, 21.6], [9.6, 9.6, 11.4, 11.4, 8.8, 7]); hw = I(f, [-20, -4, 6, 21.6], [6.6, 7.6, 7.4, 4.6]); b = (f > -20) & (f < 21.6) & (a < hw) & (z > 4 + np.clip(f - 15, 0, 9) * .3) & (z < top); s_ = b & (a > hw - 1); t = b & (z > top - 1); put(b, 92); put(s_, 91); put(t, 90); put(b & (z < 5.2), 57)
    g = t & (f > 9.4) & (f < 19.4); put(g & (a < 1.7), 21); put(g & (abs(a - 2.2) < .4), 57); g = t & (a > 2.6) & (a < 5) & (f > 10) & (f < 14.6); put(g & (np.floor(f / 1.1) % 2 == 0), 57)
    put(s_ & (z > 6) & (z < 9) & (abs(f + 1) < 4.4), 22); put(s_ & (z > 8.1) & (z < 9) & (abs(f + 1) < 4.4), 20)
    # chan bun mong roi tren bon banh
    for q, R in ((14, 5.4), (-13.4, 5.8)): r = np.hypot(f - q, z - R); e = (r > R + .9) & (r < R + 2.1) & (z > R + 3.4) & (a > 8.2) & (a < 13.6); put(e, 91); put(e & (r > R + 1.6), 89); put(e & (a > 12.8), 93); [put(seg(p, None, (q, s * 6, z1), (q, s * 9, R * 2 + 1.2), .6), 57) for s in (-1, 1) for z1 in (10,)]
    # khoang lai kin: kinh chan gio vat, mai tam thep, khong thay nguoi
    k = (f > -5.6) & (f < 7.6 - np.clip(z - 10.6, 0, 9) * .78) & (a < 6.8 - np.clip(z - 11, 0, 9) * .22) & (z > 9.6) & (z < 16.6); fr = k & (f > 6.5 - np.clip(z - 10.6, 0, 9) * .78); sd = k & (a > 5.8 - np.clip(z - 11, 0, 9) * .22); rf = k & (z > 15.7); put(k, 57); put(fr, 62); put(fr & (z > 14) & (a > 1) & (a < 4), 197); put(fr & (a < .5), 57); put(sd, 62); put(sd & (z < 12), 91); put(rf, 90); put(rf & (a > 4.4), 88); put(rf & (abs(y) < 1.4), 21)
    put(sd & (z > 14) & (f > -3) & (f < 0), 197)
    # khung ong chong lat
    for s in (-1, 1):
        for q0, q1 in (((8.6, 6.8, 10.8), (2.4, 5.6, 17.2)), ((2.4, 5.6, 17.2), (-6.4, 5.8, 17.2)), ((-6.4, 5.8, 17.2), (-7.2, 7.4, 9.6)), ((-6.4, 5.8, 17.2), (-19.6, 6.6, 10.6)), ((-7.2, 7.6, 9.8), (8.6, 7.6, 10.4))): put(seg(p, None, (q0[0], s * q0[1], q0[2]), (q1[0], s * q1[1], q1[2]), .72), 54); 
    for q in (2.4, -6.4): put(seg(p, None, (q, -5.7, 17.2), (q, 5.7, 17.2), .72), 54)
    for j in (-3.8, -1.3, 1.3, 3.8): d = np.hypot(y - j, z - 18.4); put((d < 1.15) & (f > 1) & (f < 3), 57); put((d < .8) & (f > 2.4) & (f < 3.4), 181)                             # day den noc
    # hang: hai thung xang dung canh nhau, mot thung nam sau, bo thuoc no va cuon day chay cham
    put((f > -21) & (f < -7.6) & (a < 8.4) & (z > 9) & (z < 10.4), 57)
    for s in (-1, 1):
        d = np.hypot(f + 11.4, y - s * 3.9); k = (d < 3.7) & (z > 10) & (z < 18.4); put(k, 22); put(k & (d > 2.7) & (y * s < 3), 25); put(k & (z > 17.6), 20); put(k & (z > 17.6) & (d > 3), 57); put(k & (d > 2.9) & ((abs(z - 12.8) < .5) | (abs(z - 15.6) < .5)), 26); j = k & (d > 2.8) & (abs(z - 14.2) < .8); put(j, 180); put((np.hypot(f + 10.2, y - s * 4.6) < .8) & (z > 18) & (z < 19), 57)
    d = np.hypot(f + 18.4, z - 13); k = (d < 3) & (a < 6.6); put(k, 56); put(k & (z > 14.4), 52); put(k & (z < 11.4), 59); [put((d < 3.3) & (abs(a - q) < .5), 57) for q in (2.4, 5.6)]; put(k & (a < 1.6), 180); put(k & (a < 1.6) & (np.floor(y / .9) % 2 == 0), 57)
    for j in (-2.5, 0, 2.5): d = np.hypot(y - j, z - 19.4); k = (d < 1.25) & (f > -15.4) & (f < -7.4); put(k, 8); put(k & (z > 19.9), 201); put(k & (abs(y - j) > .85), 60); put(k & (f > -8.4), 132); put(k & (abs(f + 11.6) < .9), 57)       # ba thoi thuoc no, dai buoc
    # can truoc ong, den tron, bien soc, moc keo; ong xa cheo hai ben
    for h in (6.4, 9.2): put(seg(p, None, (22.4, -6.4, h), (22.4, 6.4, h), .75), 54)
    for s in (-1, 1): put(seg(p, None, (22.4, s * 6.4, 6.4), (22.4, s * 6.4, 9.2), .75), 54); put(seg(p, None, (22.4, s * 4, 7), (18, s * 4, 6.4), .7), 57); lamp(put, f, y, z, 20.6, s, 5.6, 11.2, 1.8); c0, c1 = (-9, s * 8.6, 7), (-21.6, s * 9, 13.6); put(seg(p, None, c0, c1, .95), 53); put(seg(p, None, (-20, s * 8.9, 12.8), c1, 1.3), 57)
    for s in (-1, 1): k = (abs(f + 2) < 3) & (abs(y - s * 8.7) < 1.1) & (z > 6) & (z < 10.6); put(k, 74); put(k & (z > 9.8), 72); put(k & (abs(f + 2) < .4), 57)                               # can xang ben hong
    put((np.hypot(f + 6.4, y + 6.4) < .45) & (z > 16) & (z < 20.6), 57)
    return olive(C), (f, y), 0.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, r in (('svdmt', truck()), ('svwhc', carrier()), ('svbrn', runner())): emit(out, nn, n, *r)
