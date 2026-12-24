"""M1 Abrams (ID USM1, ban laser USM1L) tac lai tu dau o do net gap doi, theo dang va net nhan ra cua mau V2 ban dau:
dai bang tren mui va hai suon, hai tram sung tren noc, cuon bat sau thap, bay banh ti, thap det mat vat. Diem ban giu nguyen nhu ban cu.
Don vi do la don vi game, f huong ra truoc, goc toa do o truc thap. Chi dung dang va mau son nen; dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_abrams.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
import make_bradley, make_f22
from make_bradley import emit, seg
from make_rhino import star

GZ, GF = 24.7, 59.7                                                       # nong phao: cao, dau nong
MY, MZ, MF, LF = 9.6, 35.5, 20.7, 17.1                                    # hai tram sung: lech ngang, cao, dau nong sung may, dau nong laser
Z0 = 18.
WH = (-26.4, -17.6, -8.8, 0, 8.8, 17.6, 26.4)
SANG, VUA, TOI, DEN = 48, 91, 94, 58                                      # xam sang (huy hieu), thep, thep toi, khe

def vo(C, nn):
    """vo day: giu ca voxel chi ho theo duong cheo, neu khong thi o mat vat nhin xuyen qua bac voxel vao trong ruot thap thanh cham den"""
    V = make_f22.shell(C, nn); D = np.pad(C > 0, 2); O = np.zeros(D.shape, bool)
    for q in ((1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1), (1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)):
        for s in (1, -1): O |= ~np.roll(D, [s * k for k in q], (0, 1, 2))
    O = O[2:-2, 2:-2, 2:-2] & (C > 0); nx = C.shape[0]; them = [(nx - 1 - i, j, k) for i, j, k in zip(*(q.tolist() for q in np.nonzero(O)))]
    for a, b, c in them:
        if (a, b, c) in V: continue
        w = next((V[a + i, b + j, c + k] for i, j, k in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)) if (a + i, b + j, c + k) in V), None)
        if w: V[a, b, c] = list(w)                                         # an theo mau va phap tuyen cua voxel ngoai sat ben
    return V
make_bradley.shell = vo

def eagle(u, v):
    """dai bang sai canh: u doc sai canh (-1..1), v huong len dau (-1..1)"""
    a = abs(u); hi = .02 + .86 * a**.8 - np.clip(a - .9, 0, 1) * 5; lo = hi - np.interp(a, [0, .25, .62, .63, .86, .87, 1], [.62, .74, .62, .50, .40, .28, .12])
    wing = (a > .06) & (a < 1) & (v < hi) & (v > lo); body = a < np.interp(v, [-.62, -.3, .3, .5], [.04, .13, .13, .07], left=0, right=0)
    head = (np.hypot(u, (v - .56) * .55) < .105) | ((u > 0) & (u < .24) & (abs(v - .56 + u * .5) < .1)); tail = (v < -.4) & (v > -.98) & (a < .03 + (-.4 - v) * .42)
    return wing | body | head | tail

def hull():
    f, y, z = grid(44, 42, 22.4, 0, 20); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # xich: ban xich co mau, banh dan huong truoc, banh sao sau de ho nhu xe that
    e = np.clip(np.where(f > 0, f - 27.5, -f - 28.5), 0, 20); lo = e * .74; hi = 12.6 - np.clip(e - 8, 0, 9) * .75; tr = (f < 39.4) & (f > -41) & (a > 14.2) & (a < 20.4) & (z >= lo) & (z < hi); ed = tr & ((z < lo + 1.5) | (f > 37.8) | (f < -39.4))
    put(tr, 61); put(ed, DEN); put(ed & (np.floor((f + z * .5) / 1.6) % 2 == 0), 55)
    for k in (-35.6, *WH, 34.4):
        big = abs(k) < 30; r = np.hypot(f - k, z - (4.5 if big else 7.4)); R = 4.2 if big else 3.5; s = (a > 18.6) & (a < 20.8)
        put(s & (r < R), 59); put(s & (r < R - 1.1), 56); put(s & (r < R - 2.2) & (a > 20), 59); put((a > 18.6) & (a < 21.2) & (r < 1.3), 52)
    # than duoi va san xe
    top = I(f, [-42, -40, 13.5, 37, 40], [15.6, 17.4, 17.4, 11.6, 9.6]); low = I(f, [-42, -36, 30, 40], [7.4, 3.6, 3.6, 7.6])
    h = (f > -42) & (f < 40) & (a < 14.6) & (z > low) & (z < top); put(h, VUA); put(h & (z < 6), TOI)
    tf = I(f, [-42, -40.4, 13.5, 35, 39.6], [15.4, 17, 17, 12.4, 10.4]); fd = (f > -42) & (f < 39.6) & (a >= 14.2) & (a < 20.8) & (z < tf) & (z > np.minimum(12.4, tf - 1.6)); put(fd, VUA); put(fd & (abs(a - 14.8) < .55) & (z > tf - .7), 95)
    # vay giap: hong phang, khe giua cac tam rong han mot don vi de con thay o co that; ba tam truoc day hon
    P = np.array([-27.6, -18.2, -8.8, 8.8, 18.4, 28., 38.4]); n = np.clip(np.searchsorted(P, f) - 1, 0, 5); u = (f - P[n]) / (P[n + 1] - P[n]); thick = np.where(n >= 3, 22.2, 21.7) - np.clip(z - 14.4, 0, 9) * .55 - np.clip(f - 33, 0, 9) * .12
    zl = 8.2 + np.clip(f - 33.4, 0, 9) * .55 + np.clip(-24 - f, 0, 9) * .5; zt = np.minimum(16.8, tf + .5); sk = (f > P[0]) & (f < P[-1]) & (a > 19.6) & (a < thick) & (z > zl) & (z < zt); ex = P[n + 1] - f; gap = sk & ((f - P[n] < .55) | (ex < .55)) & (a > thick - 1.3)
    put(sk, VUA); put(sk & (z < zl + .9), TOI); C[gap] = 0; put(gap & (a < thick - .8), 62)
    fr = sk & (n != 2) & (a > thick - .7); cx = (P[n] + P[n + 1]) / 2; hx = (P[n + 1] - P[n]) / 2
    rec = fr & (abs(f - cx) < hx - 1.7) & (abs(z - 12.4) < 2.7); C[rec & (a > thick - .6)] = 0; put(sk & (abs(f - cx) < hx - 1.7) & (abs(z - 12.4) < 2.7) & (n != 2) & (a <= thick - .6), 92); put(fr & ~rec & (abs(f - cx) < hx - .8) & (abs(z - 12.4) < 3.5), 94)
    for q in (1, 4): put((n == q) & sk & (abs(f - cx - (z - 12.4) * .62) < 2.1) & (a > thick - 1.6), 20)                      # vach xeo mau phe
    em = sk & (n == 2) & (a > thick - 1.5); put(em & (abs(f) < 8), 21); put(em & eagle(f / 7.8, (z - 12.3) / 4.1), SANG)    # tam giua: nen mau phe, dai bang
    put(h & (f > 30) & (z < top - 1.6), 95)
    # mat vat truoc: nen mau phe, dai bang bay ra truoc; cua lai xe o giua sat thap
    rf = h & (z > top - 1); gl = rf & (f > 13.5); put(rf, 91); em = gl & (f > 18.6) & (f < 35.6) & (a < 12.8 - np.clip(f - 31, 0, 9) * .5); put(em, 22); put(em & eagle(y / 12.2, (f - 26.2) / 8.2), SANG)
    put(gl & (((abs(f - 18.2) < .6) | (abs(f - 36.2) < .6)) & (a < 13.4)), 95)
    v = (f > 36.6) & (f < 38) & (a < 12.6) & (z > top - .6) & (z < top + 1.6); put(v, 92)                                     # go chan nuoc
    dv = (f > 11) & (f < 17) & (a < 3.6) & (z > 16) & (z < 18.3 - np.clip(f - 14, 0, 9) * .3); put(dv, 92); put(dv & (f > 15.6) & (a < 2.8) & (z > 16.8), 196)
    for s in (-1, 1):
        l = (abs(y - s * 16.8) < 2.4) & (f > 34) & (f < 38.8) & (z > 10.6) & (z < 14.4); put(l, 93); put(l & (f > 37.7), DEN); put(l & (f > 37.7) & (abs(y - s * 16.8) < 1.5) & (abs(z - 12.5) < 1.1), 179)
        k = np.hypot(f - 39.4, z - 7.8); put((k < 1.6) & (abs(y - s * 8) < .8), 56)                                          # moc keo
        put(seg(p, None, (-13, s * 17.6, 17.6), (9, s * 17.6, 17.6), .8), 56)                                                  # cap keo doc san
        b = (abs(f + 34.4) < 4.6) & (abs(y - s * 17.4) < 2.5) & (z > 16.4) & (z < 19.4); put(b, 92); put(b & (abs(abs(f + 34.4) - 1.8) < .5) & (z > 18.4), DEN)
        k = np.hypot(f + 34.6, y - s * 7); an = np.arctan2(y - s * 7, f + 34.6); q = (k < 5.4) & (z > 16.6) & (z < 18.2); put(q, 90); q = (k < 4.4) & (z > 16.4) & (z < 18.4); C[q & (z > 17.4)] = 0; put(q & (z <= 17.4), 62); put(q & (z <= 17.4) & (np.cos(an * 4 + .6) > .55), 54); put(q & (k < 1.4) & (z <= 18), 91)   # hai quat
    # duoi: luoi xa rong het be ngang nhu Abrams that, den hau
    rr = h & (f < -40.8); gr = (f < -40.6) & (a < 12.8) & (z > 8.2) & (z < 15); put(rr, 94); put(gr & rr, 62); put(gr & rr & (np.floor(z / 1.15) % 2 == 0), 57); put(gr & rr & ((abs(a - 4.3) < .5) | (a > 12.2)), 94)
    for s in (-1, 1): t = (f < -40.6) & (f > -42.6) & (abs(y - s * 17.4) < 2) & (abs(z - 13.9) < 1.3); put(t, DEN); put(t & (f < -41.6) & (abs(y - s * 17.4) < 1.4) & (abs(z - 13.9) < .8), 200)
    put((np.hypot(f, y) < 15.4) & (z > 16.8) & (z < 18.6) & (a < 14.4), 62)
    return C, (f, y), 0.

def station(put, p, s, laser):
    """tram sung dieu khien tu xa: mam xoay, hop sung vat goc, kinh ngam, hop dan (sung may) hoac khoi phat (laser)"""
    f, y, z = p; v = y - s * MY; a = abs(v); c = np.hypot(f + 1, v); put((c < 5) & (z > 27.6) & (z < 30.4), 93); put((c < 5) & (c > 4) & (z > 28.8) & (z < 30) & (np.cos(np.arctan2(v, f + 1) * 8) > 0), 196); put((c < 3) & (z > 30) & (z < 32.6), 58)
    w = 2.9 - np.clip(z - 36, 0, 9) * .7 - np.clip(33.4 - z, 0, 9) * .5; b = (f > -6.4) & (f < 5.6 - np.clip(z - 34.6, 0, 9) * .9) & (a < w) & (z > 32) & (z < 38.2); put(b, 91); put(b & (z > 37.2), 90); put(b & (f < -5.4), 94); put(b & (abs(f + 2.6) < .55) & (z > 35), 95)
    put(b & (z > 34.2) & (z < 36.4) & (f > -5) & (f < -.6) & (a > w - .8), 21)                                                # dai mau phe ngan tren hop sung
    e = (abs(v + s * 3.3) < 1.3) & (f > -1) & (f < 4) & (z > 34) & (z < 37.4); put(e, 93); put(e & (f > 3) & (z > 34.8) & (z < 36.8), 163 if not laser else 200)   # kinh ngam canh sung, phia trong
    g = seg(p, None, (4, s * MY, MZ), ((LF if laser else MF), s * MY, MZ), 1.05 if not laser else 1.25)
    if laser:
        put(g & (f < LF), 57)
        for q in (8.4, 11.2, 14): put((abs(f - q) < .6) & (np.hypot(v, z - MZ) < 2.1), 94)
        put((f > LF - 2.2) & (f < LF) & (np.hypot(v, z - MZ) < 1.8), 200); q = (abs(v - s * 3.6) < 1.2) & (f > -4) & (f < 3) & (z > 33) & (z < 36.6); put(q, 92); put(q & (np.floor(f) % 2 == 0) & (z > 34) & (abs(v - s * 3.6) > .5), 200)
    else:
        put(g & (f < MF), 58); put((f > 6) & (f < 12) & (np.hypot(v, z - MZ) < 1.6), 56); q = (abs(v - s * 3.8) < 1.5) & (f > -4) & (f < 3) & (z > 32.4) & (z < 36.4); put(q, 74); put(q & (z > 35.4) & (np.floor(f * 1.3) % 2 == 0), 152)     # hop dan va day dan dong

def turret(laser):
    f, y, z = grid(35, 62, 20, Z0, 48); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - Z0
    # khoi thap: nhin tren la hinh mui dao, hai ma vat phang gap nhau o ma phao, suon song song, tum duoi thot vao
    fs = f + np.clip(k - 1.6, 0, 20) * .42; w0 = I(fs, [-28, -25, -8, 8.6, 19.4], [14, 16, 17.6, 17.6, 4.2]); w = w0 - np.clip(k - 1.6, 0, 20) * .24 - np.clip(1.6 - k, 0, 9) * 1.1; H = I(f, [-28, -14, 6, 17], [10, 11, 11, 9.2])
    m = (f > -28) & (fs < 19.4) & (a < w) & (k > .4) & (k < H); rf = m & (k > H - 1); sd = m & (a > w - 1.2) & ~rf; ck = sd & (fs > 8.6); put(m, 91); put(rf, 91); put(m & (k < 1.6), 95)
    q = m & (abs(fs - 7.6) < .6) & ((a > w - .8) | (k > H - .7)); C[q] = 0; q = m & (abs(fs - 7.6) < .6) & ~q; put(q & ((a > w - 1.8) | (k > H - 1.6)), 62)                                 # khe tach khoi giap ma
    put(ck & (k > 2.8) & (k < H - 2) & (a > 7) & (a < 15), 90)
    for s in (-1, 1): put(rf & (abs(y - s * 10.6) < .5) & (f > 8) & (f < 13), 95)
    # suon: tam mau phe co sao trang, cum ong khoi, gio do phia sau
    for s in (-1, 1):
        o = w0 - np.clip(k - 1.6, 0, 20) * .24; b = (y * s > o - 1) & (y * s < o + .7) & (f > -9.6) & (f < 1.4) & (k > 2) & (k < 9.8); put(b, 21); put(b & ((f < -8.8) | (f > .6) | (k < 2.7) | (k > 9.2)), 92); put(b & star(f + 4.1, k - 5.6, 3.5), SANG)
        for i in range(3):
            for j in range(2): c = (3.2 + i * 1.9, s * (16.6 - j * .5), Z0 + 4.6 + j * 2.8); t = seg(p, None, c, (c[0] + 1.6, c[1] + s * 2.4, c[2] + 1.), 1.); put(t, 57); put(seg(p, None, (c[0] + 1.6, c[1] + s * 2.4, c[2] + 1.), (c[0] + 1.8, c[1] + s * 2.8, c[2] + 1.1), .6), 62)
        b = (f > -25.4) & (f < -11.4) & (y * s > o - 1.4) & (y * s < o + 2.) & (k > 2.4) & (k < 8.6); put(b, 93); put(b & (abs((f + 25.4) % 4.67 - .2) < .5), 62); put(b & (k > 7.6), 91); bag = b & (f > -20.4) & (f < -16.2) & (k > 3); put(bag, 75)
    # noc: ba tam thoat no kho dan, hai cua, kinh ngam phao thu, kinh toan canh
    for c in (-8.2, 0, 8.2): b = (abs(y - c) < 3.7) & (f > -26.6) & (f < -15.4) & (k > 9) & (k < H + .9); put(b, 92); put(b & ((abs(y - c) > 3.1) | (f < -26) | (f > -16)) & (k > H), 94)
    b = (abs(f - 6.4) < 3.4) & (abs(y - 4.8) < 2.5) & (k > 9.6) & (k < 14.2 - np.clip(5.4 - f, 0, 9) * .7); put(b, 92); put(b & (f > 8.8) & (abs(y - 4.8) < 1.8) & (k > 11) & (k < 13.4), 163)
    c = np.hypot(f - 6.6, y + 5); b = (c < 2.4) & (k > 9.6) & (k < 14.8); put(b, 92); put(b & (k > 13.8), 90); put(b & (f > 7.8) & (k > 11.4) & (k < 13.6), 163)
    c = np.hypot(f + 11, y + 0.); put((c < 3.4) & (k > 9.6) & (k < H + .9), 92); put((abs(c - 3.4) < .45) & (k > 9.6) & (k < H + .6), 60); put((c < 3) & (abs(y) < .5) & (k > 10.6) & (k < H + 1.5), 56)   # cua nap dan
    for s in (-1, 1): put(rf & (abs(y - s * 13.4) < .5) & (f > -14) & (f < 6), 95)
    put(rf & (a < 1.8) & (f > -6) & (f < 2) & (np.floor(f / 1.2) % 2 == 0), 62)
    for s in (-1, 1): station(put, p, s, laser)
    # gio sau thap: khung thep, tui xanh linh, cuon bat mau cat vat ngang
    b = (f > -33.4) & (f < -27.4) & (a < 13.4) & (k > 1.6) & (k < 7.4); put(b, 75); put(b & (np.floor((y + 30) / 5.2) % 2 == 0), 56); put(b & ((np.floor((y + 30) / 5.2) != np.floor((y + 30.8) / 5.2)) | (k < 2.6)), 62); put(b & (f < -32.6) & (abs(k - 6.4) < .6), 55)
    t = (np.hypot(f + 30.4, k - 8.6) < 2.5) & (a < 11.4); put(t, 154); put(t & (k > 9.6), 152); put(t & ((abs(a - 6.4) < .6)), 60); put(t & (a > 10.6), 157)
    # ang ten hai ben, mot co phe
    for s, zt in ((-1, 47.6), (1, 42)): put((np.hypot(f + 24.4, y - s * 13) < 1.5) & (z > 27) & (z < 30.4), 58); put((np.hypot(f + 24.4, y - s * 13) < .62) & (z > 28) & (z < zt), 58)
    put((abs(y + 13) < .6) & (f < -24.8) & (f > -30.2) & (abs(z - 45) < 2.3 - (-24.8 - f) * .36), 20)
    # ma phao va nong: ma phang rong, vo cach nhiet, ong hut khoi, dau nong mau phe
    d = z - GZ; b = (a < 5) & (f > 9) & (f < 20.4 - np.clip(abs(d) - 2.4, 0, 9) * 1.1) & (abs(d) < 4.6); put(b, 92); put(b & (d > 3.4), 91); put(b & (f > 18.2) & (a > 4), 94); put((f > 19) & (f < 24.6 - np.clip(np.hypot(y, d) - 2.4, 0, 9) * 1.4) & (np.hypot(y, d) < 3.4), 20)
    r = np.hypot(y, d); put((f > 24) & (f < GF) & (r < 1.95 - np.clip(f - 44, 0, 20) * .012), 92); put((f > 37) & (f < 44.6) & (r < 2.55 - np.clip(abs(f - 40.8) - 3, 0, 9) * .8), 93); put(((abs(f - 30.4) < .6) | (abs(f - 50) < .6)) & (r < 2.15), 58)
    put((f > GF - 5.4) & (f < GF) & (r < 2.3), 21); put((f > GF - 1.4) & (f < GF) & (r < 2.3), 58); C[(f > GF - 1.2) & (r < 1.1)] = 0; put((abs(y - 2.6) < .7) & (abs(d) < .7) & (f > GF - 3) & (f < GF - 1), 58)
    return C, (f, y), Z0

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); C, fy, z0 = hull()
    for n in ('usm1', 'usm1l'): emit(out, nn, n, C, fy, z0)
    for n, l in (('usm1tur', 0), ('usm1ltur', 1)): emit(out, nn, n, *turret(l))
