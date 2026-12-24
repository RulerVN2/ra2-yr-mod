"""Pacific Battle Fortress cua Pacific Coalition (ID PABFR), xe cho linh boc thep hang nang, dung lai tu dau theo tranh cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: luoi ui bay canh co duong sang, mui tron nhu mui tau mang nong ngan, hai vai vat, bon o sung hai ben hong, hop muoi ten lua dau do soc vang den, hai binh nang luong mau phe, tam chan sang, thang sat, banh dan ho.
Hop ten lua gan lien than (khong co thap), xe quay ca than de ban nhu Battle Fortress goc va Battle Tortoise cua MO. Don vi do la don vi game, f huong ra truoc, y duong la ben trai xe.
In ra diem ban cua hop ten lua, nong mui va bon o sung. Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_fortress.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_apocalypse import tan
from make_lancer import SANG, hop

NONG, TL = (44.4, 0, 15.4), (-4.6, 0, 36.4)                             # dau nong mui, mieng hop ten lua
SUNG = ((8.6, 27.4, 19.4), (-17, 27.4, 19.8))                           # hai o sung moi ben

def hull():
    f, y, z = p = grid(41, 47, 29, 0, 50); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    tracks(put, f, a, z, 37, (), 13, 22)
    for k in (-31, 32): r = np.hypot(f - k, z - 6.6); w = (a > 21) & (a < 22.8); put(w & (r < 4.4), 57); put(w & (r < 3.5) & (np.cos(np.arctan2(z - 6.6, f - k) * 6) > -.3), 91); put(w & (r < 1.2), 88)
    for k in (-22, -12.4, -2.8, 6.8, 16.4, 25): r = np.hypot(f - k, z - 4.7); w = (a > 21) & (a < 22.8); put(w & (r < 4.6), 57); put(w & (r < 3.6), 91); put(w & (r < 2.2), 94); put(w & (r < 1), 88)
    # than chinh: hong gap o z = 15, vai vat vao noc
    top = I(f, [-38, -35, -6, 4, 12, 26, 36], [20, 27, 27, 24.6, 23, 18.4, 12.4]); half = 24 - np.clip(z - 14.6, 0, 20) * .62 - np.clip(14.6 - z, 0, 9) * .5 - np.clip(f - 22, 0, 20) * .3 - np.clip(-31 - f, 0, 9) * .3; low = I(f, [-38, -34, 30, 36], [10, 8.6, 8.6, 9.4])
    h = (f > -38) & (f < 36) & (a < half) & (z > low) & (z < top); put((abs(f) < 34) & (a < 13.4) & (z > 4) & (z < 9.4), 95); rf = h & (z > top - .95); sk = h & (a > half - 1.05) & ~rf; up = sk & (z > 14.6)
    put(h, 92); put(sk, 92); put(up, 91); put(sk & (z < 10), 94); put(sk & (abs(z - 14.6) < .5), 89); put(rf, 90); put(rf & (f > 12), 89); put(h & (f < -35), 55)
    # mui tron giua: mat cat hinh thoi giot nuoc, dai mau phe cheo, nong ngan
    cz = I(f, [-4, 10, 30, 40], [19, 17.6, 15.4, 15]); rx = I(f, [-4, 6, 20, 32, 38.6, 40.4], [7, 9, 9.6, 8.6, 5.4, 2.6]); rr = np.hypot(y / rx, (z - cz) / (rx * I(f, [-4, 6, 40], [.95, .92, 1]))); b = (f > -4) & (f < 40.4) & (rr < 1) & (z > 8); o = b & (rr > .86); put(b, 91); put(o, 90); put(o & (z < 12), 94); put(o & (z > cz + 4), 88)
    q = o & (abs(f - 16 + a * .35) < 2.6); put(q, 19); put(o & (abs(abs(f - 16 + a * .35) - 2.8) < .3), 57); put(o & (abs(f - 29.6) < .35), 57); put(o & (abs(f - 6.4) < .35), 57); put(o & (abs(a - 6.4) < 1) & (abs(f - 23) < 2.6) & (z > 16), 86)
    q = seg(p, None, (36, 6.4, 21.4), (38.4, 6.4, 21), 1.8); put(q, 57); put(q & (f > 38.4), SANG); put(seg(p, None, (32, 5.4, 19.6), (36, 6.4, 21.4), 1.4), 92)
    c = np.hypot(y, z - NONG[2])
    for x0, x1, R, mau in ((38, 40.6, 3.2, (19, 20, 23)), (40.4, NONG[0], 1.9, (53, 56, 60)), (NONG[0] - 2.4, NONG[0], 2.4, (52, 55, 59))): q = (f > x0) & (f < x1) & (c < R); put(q, mau[1]); put(q & (z > NONG[2] + R * .4), mau[0]); put(q & (z < NONG[2] - R * .4), mau[2])
    put((f > NONG[0] - 1) & (c < 1.2), 62)
    # hai vai: thanh gan mau phe, khe mat phat sang, den, luoi, den cam, chu V nguoc
    for s in (-1, 1):
        t = y * s; q = (t > 7.4) & (t < 15.4) & (f > -4) & (f < 11) & (z > top - .4) & (z < top + 1.8 - np.clip(abs(t - 11.4) - 3, 0, 9) * .9); put(q, 91); put(q & (z > top + 1), 89); q = (abs(t - 11.4) < 1.2) & (f > -5) & (f < 12.4) & (z > top) & (z < top + 3); put(q, 20); put(q & (z > top + 2.2), 18)
        q = (abs(t - 13.4) < 2.6) & (f > 21) & (f < 25.4) & (z > top - .6) & (z < I(f, [21, 24.6, 25.4], [21.8, 20, 19])); put(q, 91); put(q & (z > I(f, [21, 24.6, 25.4], [21.8, 20, 19]) - .9), 88); put(q & (f > 24.2) & (abs(t - 13.4) < 2), SANG)
        q = rf & (abs(t - 13) < 2.4) & (f > 27.6) & (f < 31); put(q, 57); put(q & (np.floor(f * 1.3) % 2 == 0), 92); q = rf & (t < 17) & (t > 10) & ((abs(f - 18.4 + abs(t - 13.4) * .8) < .7) | (abs(f - 15.6 + abs(t - 13.4) * .8) < .7)); put(q, 34)
        q = (np.hypot(f - 19, t - 17.2) < 1.5) & (z > 18) & (z < top + 1.2); put(q, 184)
        q = (abs(t - 14) < 2.6) & (f > 30.6) & (f < 35.6) & (z > 11.4) & (z < 16); put(q, 92); put(q & (z > 15.1), 88); put(q & (f > 34.6) & (abs(abs(t - 14) - 1.2) < .8) & (abs(z - 13.6) < 1), 181)
        # o sung: khoi phinh co nap, ong sung ngan, vong mau phe
        for x, yy, zz in SUNG:
            u = f - x; q = (abs(u) < 7.4 - np.clip(abs(z - 18.6) - 2.4, 0, 9) * .9) & (t > 14) & (t < 25 - np.clip(abs(u) - 4.4, 0, 9) * .8 - np.clip(z - 19.4, 0, 9) * .7) & (z > 13.4) & (z < 23.4); put(q, 91); put(q & (z > 22.4), 88); put(q & (z < 15), 94); put(q & (abs(z - 21) < .35), 57); put(q & (abs(u) < 4) & (z > 22.4) & (abs(t - 18.6) < 1.5), 93)
            q = (abs(u) < 2.4) & (t > 24) & (t < 25.6) & (abs(z - zz) < 2.2); put(q, 20); r = np.hypot(u, z - zz); put((r < 1.4) & (t > 24) & (t < yy), 57); put((r < 1.05) & (t > 24) & (t < yy + .8), 60)
        # binh nang luong mau phe tren noc sau, tam sang duoi
        r = np.hypot(t - 14.6, z - 28.6); q = (f > -27) & (f < -11.4) & (r < 3.2); put(q, 20); put(q & (z > 30.4), 18); put(q & (z < 26.8), 23); put(q & ((abs(f + 23) < .9) | (abs(f + 15.4) < .9)), 91); put(q & ((f > -12.6) | (f < -26)), 89); put((f > -12) & (f < -10.8) & (r < 2.4), SANG)
        q = up & (y * s > 0) & (f > -26) & (f < -14) & (z > 21.4) & (z < 24.6); put(q, 57); put(q & (np.floor((f + 40) / 1.3) % 2 == 0), SANG)
        # hong: thang sat, thung mau phe, tam va, huy hieu
        for x in (-6.2, -2.4): put(seg(p, None, (x, s * 24.8, 9.6), (x, s * 24.6, 16.8), .5), 57); put(seg(p, None, (x, s * 24.6, 16.8), (x, s * 21.4, 22.4), .5), 57)
        for v in range(4): zz = 10.6 + v * 2.5; yy = 24.7 - max(0, zz - 16.8) * .55; put(seg(p, None, (-6.2, s * yy, zz), (-2.4, s * yy, zz), .5), 54)
        r = np.hypot(f - 21.4, t - 22.6); q = (r < 2.3) & (z > 9) & (z < 16.6); put(q, 20); put(q & (z > 15.4), 18); put(q & (abs(z - 11.4) < .4), 57)
        for x0, x1 in ((-30, -26.4), (-1, 1.6), (14.6, 18)): q = sk & (y * s > 0) & (f > x0) & (f < x1) & (z > 10.4) & (z < 13.4); put(q, 89); put(q & ((f < x0 + .5) | (f > x1 - .5)), 57)
        q = up & (y * s > 0) & (abs(f + 4.4 + 0 * z) < 2) & (abs(z - 23.4) < 1.4); put(q & (abs(f + 4.4) < (z - 21.8) * .8), 34)
    # noc: nap giua toi, khoi nang truoc hop ten lua, khe sang
    q = (abs(f - 2) < 6.4) & (a < 4.4) & (z > top - .4) & (z < top + 2.2); put(q, 57); put(q & (z > top + 1.4), 54); put(q & (abs(f - 2) < .4), 60); put(rf & (abs(a - 9.4) < 2) & (abs(f + 8) < .8), SANG)
    q = (f > -33) & (f < -8) & (a < 13 - np.clip(z - 27, 0, 9) * .7 - np.clip(f + 13, 0, 9) * .8) & (z > 26) & (z < 29.6); put(q, 92); put(q & (z > 28.7), 90); q2 = q & (z > 28.7) & (f < -26); put(q2, 57); put(q2 & (np.floor((f + 40) / 1.3) % 2 == 0), 92)
    r = np.hypot(f + 14, y); put((r < 9.4) & (z > 29) & (z < 30.6), 57); put((r < 8.4) & (z > 30) & (z < 31.4), 93); put((r < 5) & (z > 30) & (z < 33.4), 57)
    # hop ten lua nghieng 9 do: hai hang nam, soc vang den, nap tren
    TH = np.radians(9); u = (f + 14) * np.cos(TH) + (z - 36.6) * np.sin(TH); w = -(f + 14) * np.sin(TH) + (z - 36.6) * np.cos(TH); e = np.maximum(np.maximum(a - 9.6, abs(w) - 4.6), (a - 9.6 + abs(w) - 4.6 + 1.6) * .72); m = (abs(u) < 9.6) & (e < 0); sh = m & (e > -1.1)
    put(m, 91); put(sh & (w > 3.6), 89); put(sh & (w < -3.4), 95); put(m & (u < -8.8), 57); st = sh & (abs(u - 1.4) < 3.2) & (w > -3); put(st, 180); put(st & (np.floor((u + y * .8 + w * .8 + 60) / 1.7) % 2 == 0), 58); put(sh & (abs(u + 5) < .35), 57)
    put((e < -.9) & (u > 8) & (u < 11), 0); put((e < -.9) & (u > 7.2) & (u < 8.2), 61); q = (abs(u + 3.4) < 3.2) & (a < 3.6) & (w > 4) & (w < 5.8); put(q, 20); put(q & (w > 5), 18)
    for x in (-7, -3.5, 0, 3.5, 7):
        for v in (-1.9, 1.9): t = np.hypot(y - x, w - v); q = (t < 1.25) & (u > 7) & (u < 11.4 - t * 1.5); put(q, 201); put(q & (u < 8.6), 58)
    # tam chan sang, ang-ten, may phat
    put(seg(p, None, (-29, 9, 29), (-29, 9, 32.4), 1.6), 57); put(seg(p, None, (-29, 9, 32), (-29, 9, 35), .8), 57); q = (abs(f + 29 - (z - 37) * .2) < .9) & (abs(y - 9) < 4) & (abs(z - 37) < 2.3); put(q, 57); put(q & (f > -29 + 0) & (abs(y - 9) < 3.3) & (abs(z - 37) < 1.6), SANG)
    put(seg(p, None, (-33, -9.4, 26), (-33, -9.4, 30), 1.2), 57); put(seg(p, None, (-33, -9.4, 30), (-36, -10, 46), .45), 57)
    # luoi ui: bay canh, duong sang gap khuc, tay don
    for s in (-1, 1): put(seg(p, None, (33, s * 13, 7.6), (39, s * 13, 7.6), 1.5), 57)
    x = 41 - a * .13 + np.where(z > 9.4, (z - 9.4) * .16, (9.4 - z) * .3); q = (abs(f - x) < 1.1) & (a < 23.4) & (z > 3.4) & (z < 13.6 + np.clip(a - 16, 0, 9) * .16 - 2.6 * (a < 5)); put(q, 54); put(q & (z > 12.4), 52); put(q & (z < 5), 57)
    g = q & (f > x) & (abs(z - 10 - 1.4 * (abs((a % 6.6) - 3.3) > 1.8)) < .55) & (a > 5); put(g, SANG)
    for k in (0, 6.6, 13.2, 19.8):
        t = abs(a - k); q = (t < 1) & (f > x - .5) & (f < x + 2.6 - np.clip(z - 11, 0, 9) * .9 + np.clip(6.4 - z, 0, 9) * .3) & (z > 1.8) & (z < 13.8 - 2.6 * (k == 0)); put(q, 53); put(q & (z > 10), 51); put(q & (z < 4), 57)
    # duoi: cua hau, den, ong xa
    q = h & (f < -36.6); put(q & (a < 9) & (z > 10.4) & (z < 19.4), 60); put(q & (a < 9.6) & ((a > 9) | (abs(z - 10.2) < .5) | (abs(z - 19.4) < .4) | (a < .4)) & (z > 9.8) & (z < 19.8), 55)
    for s in (-1, 1): t = (f < -37) & (f > -39) & (abs(y - s * 15) < 2) & (abs(z - 13) < 1.1); put(t, 57); put(t & (f < -38) & (abs(y - s * 15) < 1.5) & (abs(z - 13) < .7), 200)
    return C, (f, y), 0.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); emit(out, nn, 'pabfr', *hull()); g = lambda q: ','.join(str(round(6.034 * v)) for v in q)
    print('nong mui', g(NONG), ' ten lua', g(TL), ' o sung', *(g((x, s * (w + .8), v)) for x, w, v in SUNG for s in (1, -1)))
