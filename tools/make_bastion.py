"""Bastion AMC cua European Coalition (ID EUBST), xe boc thep 8x8 theo he IFV, dung lai tu dau theo tranh cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: mui nem hai kinh lon, bon banh moi ben thanh hai cap, vanh chan bun gap khuc, son nguy trang hai mau, dai mau phe chay suot suon, san sau nang cao cho thap, hom do hai ben,
thap co hai cum ong phong sau canh, moi cum sau ten lua dau mau phe, kinh ngam doi o giua. Thap 1 den 4 (sung, can sua chua, cong nghe cao, ten lua nang) la cua make_bradley.py, dat len chan de cua xe nay.
Don vi do la don vi game, f huong ra truoc, y duong la ben trai xe; thap co goc rieng o f = OFF (TurretOffset trong artmod.ini). In ra FLH.
Chay: python3 tools/make_bastion.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
import make_bradley
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_apocalypse import tan
from make_lancer import SANG, hop

OFF, ZB = -7.4, 24.                                                      # truc thap so voi giua xe, cao san thap
AX, WR = (20, 7.6, -9, -21.4), 6.3                                       # bon truc banh

def loang(C, f, y, z, m):
    """hai mau nguy trang: mang nhat canh thang, vai vet nau dat o mep thap"""
    s = np.sin(f * .2 + z * .16 + np.sign(y) * .7) + np.sin(f * .11 - z * .3 + 1.6) * .8; q = m & (C >= 88) & (C <= 93); a = q & (s > .35); C[a] -= 3; return C

def hull():
    f, y, z = p = grid(32, 32, 17.4, 0, 28); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    put((abs(f) < 27) & (a < 3 + np.clip(z - 3.4, 0, 9) * 1.4) & (z > 3.4) & (z < 9), 59)
    for k in AX: put((abs(f - k) < 1.2) & (a < 11) & (abs(z - WR) < 1.2), 57)
    # than: hong gap o z = 13, mui nem dai, san sau cao hon noc ca bin
    top = I(f, [-30, -28.6, 2, 5, 11.6, 17.4, 28.6, 31], [22.6, 23.8, 23.8, 21.6, 21.4, 15.8, 12.6, 9.8]); half = 14.2 - np.clip(z - 13, 0, 20) * .34 - np.clip(13 - z, 0, 9) * .4 - np.clip(f - 21, 0, 12) * .28; low = I(f, [-30, -27.6, 24, 31], [10, 7.4, 7.4, 9.4])
    h = (f > -30) & (f < 31) & (a < half) & (z > low) & (z < top); sk = h & (a > half - 1); rf = h & (z > top - .95)
    put(h, 92); put(h & (z < 8.6), 95); put(sk, 92); put(sk & (z > 13) & (z < 14), 89); put(rf, 90); put(h & ((f > 29.4) | (f < -29)), 94); put(h & (f < -28.8), 55)
    # bon hoc banh, vanh chan bun gap khuc chia hai cap
    for k in AX:
        r = np.hypot(f - k, z - WR); put((r < WR + 1.2) & (a > 9), 0); put((r < WR + 1.2) & (a > 8.2) & (a <= 9) & h, 62)
        an = np.arctan2(z - WR, f - k); w = (r < WR) & (a > 9.6) & (a < 15.4); put(w, 60); put(w & (r > WR - 1.1) & (np.floor(an * 10 / np.pi) % 2 == 0), 57); put(w & (r < 4) & (a > 14.2), 0); q = (a > 13.2) & (a < 14.3) & (r < 4); put(q, 57); put(q & (r < 3.4), 94); put(q & (r > 1.8) & (r < 2.4), 57); put((r < 1.5) & (a > 13) & (a < 14.9), 92)
    for c in ((AX[0] + AX[1]) / 2, (AX[2] + AX[3]) / 2):
        e = np.clip(abs(f - c) - 7.4, 0, 20); ho = 15.6 - e * .92; q = (abs(f - c) < 14.2) & (a > 9.4) & (a < 16.2) & (z < ho) & (z > ho - 2.3) & (z > 7.4); put(q, 92); put(q & (z > ho - .9), 88); put(q & (abs(abs(f - c) - 7.4) < .4), 57); put(q & (a > 15.6) & (z < ho - .9), 94)
        t = (a > 13) & (a < 15.8) & (abs(f - c) < 2.7 - np.clip(13.6 - z, 0, 9) * .62) & (z > 9.6) & (z < 14.4); put(t, 91); put(t & (abs(f - c) < .5) & (abs(z - 12.6) < .5), 57)
    # dai mau phe chay suot suon
    q = sk & (z > 15.4) & (z < 17.6) & (f < 24) & (f > -29); put(q, 19); put(sk & ((abs(z - 15.2) < .3) | (abs(z - 17.8) < .3)) & (f < 24) & (f > -29), 57)
    # ca bin: hai kinh truoc co khung, kinh cua, nap mui, bac len san sau
    ws = h & (f > 11.2) & (f < 17.6) & (z > top - 1.2); put(ws, 88); q = ws & (abs(a - 4.6) < 3.7) & (f > 12) & (f < 16.9); put(q, 57); q = ws & (abs(a - 4.6) < 3.2) & (f > 12.6) & (f < 16.4); put(q, 198); put(q & (f < 13.8), 196)
    q = sk & (z > 18.4) & (z < 20.6) & (f > 7) & (f < 15.6 - (z - 18.4) * .9); put(q, 57); q = sk & (z > 18.9) & (z < 20.1) & (f > 7.7) & (f < 14.8 - (z - 18.4) * .9); put(q, 198)
    for k in (5.8, 16.4): put(sk & (abs(f - k) < .35) & (z > 9) & (z < 20.6), 57)
    q = sk & (f > -4.4) & (f < 1.4) & (z > 11) & (z < 21.4); put(q & ((f < -3.9) | (f > .9) | (z > 20.8)), 57); put(q & (abs(f + 1.5) < 1.2) & (abs(z - 19.4) < .8), 198); put(q & (abs(f - .1) < .4) & (abs(z - 14.4) < 1.1), 57)
    gl = rf & (f > 17.6); put(gl & (abs(a - 7.6) < .35) & (f < 27), 57); put(gl & (abs(f - 27) < .35) & (a < 7.6), 57); put(gl & (abs(a - 4) < .9) & (abs(f - 21) < 1.6), 57); tan(put, gl, f, a, (19, 25.4), (2, 6), .55)
    # noc ca bin: cua truong xe, hai kinh quan sat phat sang
    c = np.maximum(np.maximum(abs(f - 6.6) * .9, a), (abs(f - 6.6) + a) * .72); q = (c < 3.6) & (z > 20.8) & (z < 23.4); put(q, 92); put(q & (z > 22.6), 88); put(q & (c > 3) & (abs(z - 22) < .5) & (np.cos(np.arctan2(y, f - 6.6) * 8) > 0), 198)
    for s in (-1, 1):
        q = hop(put, p, 7.6, 10.4, s * 7.4 - 1.3, s * 7.4 + 1.3, 20.6, 24); put(q & (f > 9.6) & (abs(y - s * 7.4) < .9) & (abs(z - 22.4) < .8), SANG)
        # guong, den hai tang, moc keo
        put(seg(p, None, (13.4, s * 11.6, 17), (15.4, s * 15, 17.6), .5), 57); put((abs(f - 15.4) < .8) & (abs(y - s * 15.2) < 1.3) & (z > 15.4) & (z < 19.6), 58)
        q = hop(put, p, 25.2, 28.8, s * 8.2 - 1.6, s * 8.2 + 1.6, 12, 14.8); put(q & (f > 28) & (abs(y - s * 8.2) < 1.1) & (abs(z - 13.4) < .7), 181)
        q = (f > 28.4) & (a < half) & (abs(y - s * 6.6) < 2.2) & (z > 9.8) & (z < 12) & h; put(q, 57); put(q & (abs(abs(y - s * 6.6) - 1) < .6) & (abs(z - 10.9) < .6), 181)
        put((np.hypot(f - 31, z - 8.4) < 1.7) & (np.hypot(f - 31, z - 8.4) > .7) & (abs(y - s * 5) < .6), 53)
    # luoi thoat nhiet truoc thap, hom do hai ben, tui bat, xeng
    q = rf & (f > -.6) & (f < 3.4) & (abs(a - 4) < 2.8); put(q, 57); put(q & (np.floor(f * 1.4 + 40) % 2 == 0), 92)
    for s in (-1, 1):
        for x0, x1 in ((-14.4, -5), (-24.4, -15)):
            y0, y1 = sorted((s * 9.6, s * 14)); q = hop(put, p, x0, x1, y0, y1, 18.4, 24.4, (89, 92, 95)); o = q & (abs(y) > 13.1); u, v = (f - (x0 + x1) / 2) / (x1 - x0) * 2, (z - 21.4) / 3; put(o & (abs(abs(u) - abs(v)) < .13), 94); put(o & ((abs(u) > .9) | (abs(v) > .84)), 57); put(q & (abs(f - x0 - 2) < .4), 57); put(q & (abs(f - x1 + 2) < .4), 57)
        for x, c in ((-27.4, 73), (-23.6, 75)): q = (abs(f - x) < 1.7) & (y * s > 12.4) & (y * s < 15) & (z > 17.6) & (z < 20.6); put(q, c); put(q & (z > 20), c - 3); put(q & (abs(f - x) < .35), 57)
    q = seg(p, None, (-13, 14.6, 18.4), (-4, 14.6, 18.4), .6); put(q, 107); put(q & (f < -11), 57)
    # duoi: cua hau, den, can
    r = h & (f < -29); put(r & (a < 8.6) & (z > 10) & (z < 20), 58); put(r & (a < 9) & (z > 9.6) & (z < 20.4) & ((a > 8.5) | (z > 19.8) | (z < 10.2) | (a < .35)), 53); put(r & (abs(a - 4.4) < 1.2) & (abs(z - 17) < .8), 198); put(r & (abs(a - 3) < .5) & (abs(z - 14) < 1), 57)
    for s in (-1, 1): t = (f < -29.4) & (f > -31) & (abs(y - s * 11) < 1.1) & (abs(z - 13.4) < 1.4); put(t, 200); put(t & (abs(z - 13.4) < .3), 57)
    put((f < -28.6) & (f > -31) & (a < 12.4) & (z > 7) & (z < 8.6), 57)
    put((np.hypot(f - OFF, y) < 9.4) & (z > 22.6) & (z < ZB + .8), 57); put(rf & (np.hypot(f - OFF, y) > 9.4) & (np.hypot(f - OFF, y) < 10.2), 94)
    return loang(C, f, y, z, (z > 9) & ~((a > 13.1) & (z > 18) & (f < -5))), (f, y), 0.

def turret():
    f, y, z = p = grid(16, 17, 17.4, ZB, 47); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - ZB
    # dia quay, khoi than chu V om hai truc
    r = np.hypot(f, y); put((r < 9.2) & (k < 1.6), 92); put((r < 9.2) & (r > 8.2) & (k < 1.6), 57); put((r < 8.4) & (k > 1) & (k < 2.2), 89)
    hw = 5.6 - np.clip(k - 5, 0, 9) * .12; m = (k > 1.6) & (k < 11) & (a < hw) & (f < 6.4 - np.clip(k - 3, 0, 9) * .5) & (f > -6.6 + np.clip(k - 5, 0, 9) * .3); put(m, 92); put(m & (k > 10.1), 89); put(m & (a > hw - .9), 91); put(m & (abs(f - 1) < .35), 57)
    q = m & (f > 4.6 - np.clip(k - 3, 0, 9) * .5) & (a < 1.9) & (k > 5) & (k < 8.6); put(q, 57); put(q & (a < 1.4) & (k > 5.6) & (k < 8), 90)
    for s in (-1, 1): q = (y * s > 5) & (y * s < 8) & (np.hypot(f + .4, k - 9) < 3.4); put(q, 57); put(q & (np.hypot(f + .4, k - 9) < 2), 92); put(q & (np.hypot(f + .4, k - 9) < .9), 60)
    # kinh ngam doi tren dinh
    q = hop(put, p, -2.4, 2.4, -1.9, 1.9, ZB + 11, ZB + 16.4); put(q & (f > 1.7) & (np.hypot(y, k - 15) < 1), SANG); put(q & (f > 1.7) & (np.hypot(y, k - 12.6) < 1), 198); put(seg(p, None, (-3.4, 0, ZB + 11), (-3.4, 0, ZB + 22.4), .4), 57)
    # hai cum ong sau canh, nghieng len 11 do, moi cum 6 ten lua dau mau phe
    TH = np.radians(11); u = (f + .4) * np.cos(TH) + (z - ZB - 10) * np.sin(TH); w = -(f + .4) * np.sin(TH) + (z - ZB - 10) * np.cos(TH)
    for s in (-1, 1):
        c = y * s - 11.6; o = np.maximum(np.maximum(abs(c) * 1.16, abs(w)), (abs(c) * 1.08 + abs(w)) * .74); m = (abs(u) < 10.4) & (o < 5.1); sh = m & (o > 4.1); put(m, 91); put(sh & (w > 3), 88); put(sh & (w < -2.6), 94); put(sh & (abs(c) > 3.2) & (abs(w) < 2.6), 90)
        put(sh & ((abs(u - 6) < .45) | (abs(u + 1) < .45) | (abs(u + 7) < .45)), 57); put(sh & (abs(u + 4) < 2.2) & (abs(w) < 2.2) & (c > 0), 19); put(sh & (abs(u + 4) < 2.2) & (w > 3), 19); put(m & (u < -9.4), 57); put(m & (u < -9.8) & (o < 3.6) & (np.floor((w + 20) / 1.3) % 2 == 0), 92)
        put((o < 4.2) & (u > 8.6) & (u < 11), 0); put((o < 4.2) & (u > 7.8) & (u < 8.8), 61); put((o < 5.2) & (o > 4.1) & (u > 9.2) & (u < 10.6), 57)
        for x in (-1.9, 1.9):
            for v in (-2.85, 0, 2.85): t = np.hypot(c - x, w - v); L = 11.6 - t * 1.4; q = (t < 1.12) & (u > 7.6) & (u < L); put(q, 21); put(q & (u < 9.2), 58); put(q & (u > 10.8), 17)
    s = np.sin(f * .33 + z * .21 + .4) + np.sin(y * .24 + 1); q = (C >= 88) & (C <= 92) & (s > .9); C[q] -= 3
    x = 11.6; return C, (f, y), ZB, (-.4 + x * np.cos(TH), 11.6, ZB + 10 + x * np.sin(TH))

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); emit(out, nn, 'eubst', *hull()); C, fy, z0, q = turret(); emit(out, nn, 'eubsttur', C, fy, z0)
    print('  TurretOffset', round(6.034 * OFF)); print('  FLH Weapon1', ','.join(str(round(6.034 * v)) for v in q)); c0, d = make_bradley.CF, ZB - make_bradley.Z0
    for n, t, q, w in make_bradley.turrets()[1:]: emit(out, nn, n.replace('usbrd', 'eubst'), t.C, (t.f - c0, t.y), make_bradley.Z0 + d); print('  FLH', w, ','.join(str(round(6.034 * v)) for v in (q[0] - c0, q[1], q[2] + d)))
