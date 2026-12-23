"""V3 Launcher (ID V3) ban nang cap, tac tu dau, khong dung khoi cua game goc hay cua mod nao.
Giu net nhan ra ngay: xe xich dai, mot qua ten lua lon mui do nam cheo tren lung, ca bin o dau xe.
Nang len: hai ca bin tach doi kieu xe phong ten lua dan dao that, mui ten lua chui qua giua; gian nang thep co hai kich thuy luc, ban chan lua va chan chong phia sau,
cum may phat ben phai, tu dieu khien va cot do gio ben trai.
Ba khoi: svv3 (con ten lua), svv3wo (da phong, NoSpawnAlt), svv3r (ten lua, goc toa do o duoi). Ten lua tren xe nam dung cho va dung goc V3RocketPitchInitial nen khong giat khi roi be.
Don vi do la don vi game, f huong ra truoc. In ra diem ban (FLH).
Chay: python3 tools/make_v3.py <normals.json> <thu_muc_ra> [thu_muc_cho_xac_xe]     (them thu muc cuoi: tach than va gian nang de lam xac xe)
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_rhino import olive, star

F0, Z0, L = -32.0, 16.6, 66.0                        # duoi ten lua tren be, chieu dai ten lua
TH = np.radians(.21 * 90)                            # V3RocketPitchInitial
R = 4.7

def rocket(put, u, v, w):
    """ten lua: u doc truc tu duoi, v ngang, w len"""
    c = np.hypot(v, w); up = w > R * .45; dn = w < -R * .4
    body = I(u, [0, 1.2, 3, 7, 49, 54, 60, 64, L], [3.4, 3.9, 4.0, R, R, 4.2, 2.7, 1.2, .3]); m = (u > 0) & (u < L) & (c < body)
    put(m, 54); put(m & up, 51); put(m & (w > R * .85), 49); put(m & dn, 57); put(m & (abs(w) < .5) & (abs(v) > 3), 53)      # thep xam den, toi han than xe o liu
    # vach phan doan, dai den trang nhan biet, mui mau phe
    for q in (7, 18.6, 30.4, 40.6): put(m & (abs(u - q) < .5), 59)
    for q in (13, 25, 36): put(m & (abs(u - q) < .4), 57)
    b = m & (u > 41) & (u < 44.4); put(b, 60); put(b & up, 58); b = m & (u > 44.4) & (u < 46.2); put(b, 47); put(b & up, 43); put(b & dn, 52)
    b = m & (u > 46.2); put(b, 57); put(b & up, 54); put(b & dn, 60); put(b & (abs(u - 57.6) < .4), 61); b = m & (u > 49.4) & (u < 53.6); put(b, 25); put(b & up, 23); put(b & dn, 28); put(m & (u > 63.6), 62)      # mui thep toi, chi mot dai mau phe
    b = m & (u > 19.2) & (u < 22); put(b, 25); put(b & up, 23); put(b & dn, 28)
    # so hieu va o van hai ben
    for q in (32.6, 34, 35.2, 37.6, 38.8): put(m & (abs(u - q) < .45) & (abs(w - .4) < 1.3) & (abs(v) > 3.4), 44)
    put(m & (u > 9) & (u < 11.6) & (abs(w - .6) < 1.1) & (abs(v) > 3.4), 58)
    # ong nhien lieu chay doc hai ben duoi
    for s in (-1, 1): q = (np.hypot(v - s * 3.7, w + 3.2) < .95) & (u > 6) & (u < 40); put(q, 56); put(q & (w > -2.9), 52)
    # loa phut va vanh thep
    q = (u > 0) & (u < 3.2) & (c < body); put(q, 57); put(q & up, 54); put((u < 2.4) & (c < 2.7), 0); put((u > 1) & (u < 2.4) & (c < 2.7), 62)
    # bon canh lai duoi lon, bon canh nho giua than: chu X, mep thep, ruot mau phe
    p, q = (v + w) / 2**.5, (w - v) / 2**.5
    for u0, u1, h, sw in ((1.2, 15.6, 11.6, .92), (24.4, 34, 9.2, 1.0)):
        for a, b in ((p, q), (q, p)):
            r = abs(a); k = u1 - (r - R + .8) * sw; m = (abs(b) < .85) & (r > R - 1) & (r < h) & (u > u0) & (u < k); put(m, 25); put(m & (w > 0), 24); put(m & (w < 0), 27); put(m & ((r > h - 1) | (u > k - 1.4) | (u < u0 + .9)), 57)

def launcher(loaded=True, part='all', TH=TH, top=45):
    f, y, z = grid(37, 36, 21.4, 0, top); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    u = (f - F0) * np.cos(TH) + (z - Z0) * np.sin(TH); w = -(f - F0) * np.sin(TH) + (z - Z0) * np.cos(TH); cr = np.hypot(y, w)
    if part != 'rail':
        # ---- xich dai: guoc noi, sau banh ti lon, banh dan
        FL, W0, W1 = 33.6, 11.6, 19.4; e = np.clip(abs(f) - (FL - 7.6), 0, 9); lo = e * .82; hi = 10.2 - e * .22; tr = (abs(f) < FL) & (a > W0) & (a < W1) & (z >= lo) & (z < hi); ed = tr & ((z < lo + 1.5) | (abs(f) > FL - 1.3) | (z > hi - 1.2))
        put(tr, 60); put(ed, 57); put(ed & (np.floor((f + z * .6) / 1.5) % 2 == 0), 53); put(tr & (a > W1 - .8) & (z > lo + 1.5), 0)
        for k in (-24, -14.4, -4.8, 4.8, 14.4, 24):
            r = np.hypot(f - k, z - 4.6); s = (a > W1 - 1.4) & (a < W1 + .2); put(s & (r < 4.4), 57); put(s & (r < 3.5), 91); put(s & (r < 3.5) & (z > 6), 89); put(s & (r < 2.2) & (r > 1.2), 57); put((a > W1 - 1.2) & (a < W1 + .7) & (r < 1.1), 88)
        for k in (-FL + 3.6, FL - 3.6):
            r = np.hypot(f - k, z - 6.6); s = (a > W1 - 1.4) & (a < W1 + .2); put(s & (r < 2.7), 57); put(s & (r < 1.9), 92); put(s & (r < .8), 57)
        # ---- gam va san xe
        h = (abs(f) < 32) & (a < 12) & (z > 3.6) & (z < 12.6); put(h, 93); put(h & (z < 4.8), 95)
        d = (f > -33) & (f < 33) & (a < 20 - np.clip(z - 13, 0, 3) * .5) & (z > 10.4) & (z < 14.2); o = d & (a > 18.8); t = d & (z > 13.3); put(d, 92); put(o, 91); put(t, 90); put(o & (z < 11.3), 95)
        for q in (-22, -11, 0, 11): put(o & (abs(f - q) < .45), 57)
        put(t & (a < 7.4) & (f < 30), 57); put(t & (a < 6.6) & (np.floor(f / 1.5) % 2 == 0) & (f < 30), 94)            # khoang sau giua xe, san luoi
        put(t & (abs(a - 7.8) < .5), 88)
        # vay thep mong che nua tren xich: mau phe xen ke
        for i, q in enumerate((-27.2, -16.4, -5.6, 5.2)):
            b = (abs(f - q) < 5) & (a > 18.4) & (a < 20.2) & (z > 8.2 - np.clip(abs(f - q) - 4, 0, 1) * 2) & (z < 13.2); put(b, 92); put(b & (z > 12.3), 89); put(b & (z < 9), 95)
            if i % 2 == 0: g = b & (a > 19) & (abs(f - q) < 4) & (z > 9.4) & (z < 12.2); put(g, 22); put(g & (z > 11.4), 20); put(g & star(f - q, z - 10.7, 1.7), 179)
            else:
                for j in (-3.4, 3.4): put(b & (a > 19) & (np.hypot(f - q - j, z - 10.6) < .6), 57)
        # ---- hai ca bin tach doi, mui ten lua di giua
        for s in (-1, 1):
            v = y * s; top = I(f, [9.6, 10.8, 13, 23, 30.6, 33.4], [22.6, 25, 26, 26, 19.4, 15.6]); ou = 19.6 - np.clip(z - 19, 0, 9) * .42; b = (f > 9.6) & (f < 33.2 - np.clip(16 - z, 0, 4) * .3) & (v > 8.2) & (v < ou) & (z > 11.6) & (z < top)
            sk = b & (v > ou - 1.1); rf = b & (z > top - 1); ins = b & (v < 9.2); put(b, 92); put(sk, 91); put(rf, 89); put(ins, 93); put(sk & (abs(z - 18.6) < .45), 88); put(b & (f < 10.6), 93); put(rf & (f > 23.4), 91); put(rf & (v > ou - 1.8), 88)
            # kinh truoc hai lop, vien thep, vach sang
            g = rf & (f > 24.2) & (f < 30.2) & (v > 9.6) & (v < ou - 1.4); put(g, 57); g2 = g & (f > 24.9) & (f < 29.5) & (v > 10.3) & (v < ou - 2.1); put(g2, 62); put(g2 & (abs(f - 28.4) < .45), 197); put(g & (abs(v - 13.4) < .5), 57)
            # cua hong: khe kinh, tam cua, tay nam, sao vang tren nen mau phe
            put(sk & (f > 12.6) & (f < 21.6) & ((abs(f - 13) < .45) | (abs(f - 21.2) < .45)), 57); g = sk & (f > 14.2) & (f < 22) & (z > 20.2) & (z < 23.8); put(g, 57); put(g & (f > 14.9) & (f < 21.3) & (z > 20.8) & (z < 23.2), 62); put(g & (abs(z - 22.6) < .4) & (f > 15) & (f < 18), 197)
            g = sk & (f > 14) & (f < 20.4) & (z > 13.4) & (z < 17.8); put(g, 22); put(g & (z > 17), 20); put(g & star(f - 17.2, z - 15.5, 2.3), 179); put(sk & (abs(f - 20.6) < .7) & (abs(z - 18.9) < .5), 54)
            # mui duoi kinh: luoi, den pha doi trong hoc thep
            n = b & (f > 31.2) & (z < 16.6); put(n, 91); n = (f > 31.8) & (f < 34) & (v > 9) & (v < 18.8) & (z > 11.6) & (z < 15.2); put(n, 93); put(n & (z > 14.4), 89); r = np.hypot(v - 16.2, z - 13.3); put(n & (r < 1.7), 57); put((f > 33) & (f < 34.6) & (r < 1.3), 181); put((f > 33.6) & (f < 34.6) & (r < .8), 33)
            r = np.hypot(v - 12.4, z - 13.3); put(n & (r < 1.5), 57); put((f > 33) & (f < 34.4) & (r < 1), 40)
            # noc ca bin: cua nap mau phe, den bao vang
            q = np.hypot(f - 16.6, v - 13); g = (q < 3.1) & (z > 25.4) & (z < 27); put(g, 57); put(g & (q < 2.5) & (z > 26.4), 21); put(g & (abs(f - 16.6) < .5) & (z > 26.4), 57)
            g = (abs(f - 22.4) < .9) & (v > 9.6) & (v < 16.6) & (z > 25.4) & (z < 26.8); put(g, 57)
            for j in (10.6, 13.1, 15.6): put(g & (abs(v - j) < .75) & (f > 22.2), 183)
        # ong khoi va cot do gio sau ca bin trai (y duong), ong khoi doi sau ca bin phai
        put((np.hypot(f - 7.4, y - 16.4) < .7) & (z > 14) & (z < 36), 57); g = (np.hypot(f - 7.4, y - 16.4) < 1.6) & (z > 14) & (z < 19); put(g, 56); put(g & (z > 18.2), 53)
        g = (abs(f - 7.4) < 3.2) & (abs(y - 16.4) < .6) & (z > 33.6) & (z < 34.8); put(g, 56); put((np.hypot(f - 7.4, y - 16.4) < 1.5) & (z > 35) & (z < 36.4), 21)
        for j in (-11.4, -15.2): c = np.hypot(f - 7, y - j); g = (c < 1.5) & (z > 13) & (z < 28.4); put(g, 57); g = (c < 1.9) & (z > 17) & (z < 24.6); put(g, 54); put(g & (np.floor(z / 1.2) % 2 == 0), 57); put((c < .9) & (z > 27.4) & (z < 28.6), 62); g = (c < 1.9) & (z > 26) & (z < 28.4) & (c > .9); put(g, 53)
        # tu dieu khien ben trai: cua, luoi tan nhiet, dai mau phe
        b = (f > -19) & (f < 4.6) & (y > 9) & (y < 19 - np.clip(z - 18, 0, 9) * .5) & (z > 13.6) & (z < 21); o = b & (y > 17.9 - np.clip(z - 18, 0, 9) * .5); t = b & (z > 20.1); put(b, 92); put(o, 91); put(t, 89); put(o & (abs(z - 18) < .4), 88)
        for q in (-18.4, -11, -3.4, 4): put((o | t) & (abs(f - q) < .4), 57)
        g = o & (f > -10) & (f < -4.4) & (z > 14.6) & (z < 17.4); put(g & (np.floor(z / .9) % 2 == 0), 57); g = o & (f > -17.4) & (f < -12) & (z > 14.6) & (z < 17.4); put(g, 22); put(g & (z > 16.6), 20)
        g = o & (f > -2.4) & (f < 3) & (z > 14.8) & (z < 17.4); put(g, 57); 
        for j, c in ((-1.6, 170), (0, 179), (1.6, 200)): put(g & (np.hypot(f - .4 - j, z - 16.1) < .7), c)
        g = t & (f > -10) & (f < -4.4) & (abs(y - 13.4) < 3); put(g, 57); put(g & (np.hypot(f + 7.2, y - 13.4) < 2.4), 91); put(g & (np.hypot(f + 7.2, y - 13.4) < .9), 57)
        # chao lien lac nho tren tu
        c = np.hypot(f + 14.6, y - 13.4); put((c < .8) & (z > 20) & (z < 24), 57); g = (np.hypot(y - 13.4, z - 25.4) < 3) & (abs(f + 14.2 - np.hypot(y - 13.4, z - 25.4)**2 * .16) < .6); put(g, 66); put(g & (np.hypot(y - 13.4, z - 25.4) > 2.3), 57)
        # cum may phat ben phai: vo cong, luoi, hai binh khi nen mau phe
        b = (f > -19) & (f < 1.6) & (y < -9) & (y > -19 + np.clip(z - 17, 0, 9) * .6) & (z > 13.6) & (z < 20.4); o = b & (y < -17.9 + np.clip(z - 17, 0, 9) * .6); t = b & (z > 19.5); put(b, 93); put(o, 91); put(t, 90)
        g = o & (f > -8) & (f < .4) & (z > 14.6) & (z < 18.6); put(g, 57); put(g & (np.floor(f / 1.2) % 2 == 0), 92)
        for q in (-3.8, -13.4): r = np.hypot(f - q, y + 13.4); g = t & (r < 3.6); put(g, 57); an = np.arctan2(y + 13.4, f - q); put(g & (r < 3) & (np.cos(an * 5) > .2), 53); put(g & (r < 1), 91); put(t & (abs(r - 3.9) < .45), 88)
        for q in (15.2, 17.8): c = np.hypot(y + 17.6, z - q)
        c = np.hypot(y + 18.2, z - 16.4); g = (f > -18.4) & (f < -9.4) & (c < 2.4); put(g, 21); put(g & (z > 17.6), 19); put(g & (z < 15.4), 24); 
        for q in (-18, -14, -9.8): put((c < 2.7) & (abs(f - q) < .55), 57)
        # bac thang, xeng va cuon cap hai ben duoi
        for s in (-1, 1): put((f > 5) & (f < 9) & (abs(y - s * 20.1) < .7) & (abs(z - 11.8) < .5), 57)
        put(seg(p, None, (-30, 17.4, 15), (-20.6, 17.4, 15), .8), 155); put((abs(f + 21.6) < 1.4) & (abs(y - 17.4) < 1.5) & (abs(z - 15) < .8), 55)
        # ---- duoi: ban chan lua cheo co vach canh bao, chan chong thuy luc, den hau
        k = -33.6 - (z - 13.6) * .14; g = (f > k - 1.6) & (f < k + .4) & (a < 9.4) & (z > 5.6) & (z < 15.4); put(g, 56); put(g & (z > 14.4), 52); put(g & (f < k - .8) & (a < 8.4) & (z > 6.6) & (z < 9.4), 57); put(g & (f < k - .8) & (a < 8.4) & (z > 6.6) & (z < 9.4) & (np.floor((y + z) / 2) % 2 == 0), 180)
        for s in (-1, 1):
            c = np.hypot(f + 34, y - s * 13.4); put((c < 2) & (z > 6) & (z < 15.4), 57); put((c < 2) & (z > 12.6) & (z < 15.4), 54); put((c < 1.2) & (z > 2.4) & (z < 7), 43); put((c < 2.7) & (z > 1.4) & (z < 3), 57)
            g = (f > -35) & (f < -33) & (abs(y - s * 17.6) < 1.8) & (abs(z - 12.2) < 1.2); put(g, 57); put(g & (f < -34) & (abs(y - s * 17.6) < 1.3) & (abs(z - 12.2) < .8), 200)
        # can truoc: dam thep vach canh bao, moc keo
        g = (f > 31.6) & (f < 34.2) & (a < 11) & (z > 7.4) & (z < 11); put(g, 56); put(g & (z > 10.2), 52); g = g & (f > 33.4) & (z > 8.2) & (z < 10.2); put(g, 57); put(g & (np.floor((y + z) / 2) % 2 == 0), 180)
        for s in (-1, 1): put((f > 33) & (f < 35.6) & (abs(y - s * 6) < .8) & (z > 6) & (z < 8.2), 53)
        g = (np.hypot(f - 25, z - 15.4) < 1.9) & (a < 4); put(g, 57); put(g & (np.floor((y + 9) / 1) % 2 == 0), 53); put((np.hypot(f - 25, z - 15.4) < 2.5) & (abs(a - 4.4) < .6), 91)
        for q in (-5, 0, 5): g = (abs(y - q) < 2) & (f > 28) & (f < 32.4) & (z > 13.4) & (z < 14.8); put(g, 57); put(g & (abs(f - 30.2) < .6), 53)
    if part != 'hull':
        # ---- gian nang: hai dam doc, thanh cheo, bon guoc do, kich thuy luc
        for s in (-1, 1): g = (u > 1) & (u < 50) & (abs(y - s * 3.8) < 1.1) & (w > -8.6) & (w < -5.6); put(g, 91); put(g & (w > -6.6), 88); put(g & (np.floor(u / 3.2) % 2 == 0) & (w < -6.8), 57)
        g = (u > 1) & (u < 50) & (a < 4) & (abs(w + 7) < .8) & (np.floor(u / 2.6) % 2 == 0); put(g, 57)
        for q in (4, 22, 38, 48): g = (abs(u - q) < 1.3) & (a < 7) & (w > -7.4) & (w < -3) & (cr > 4.9); put(g, 93); put(g & (a > 5), 90); put(g & (a > 5.8), 57)
        for q in (22, 48):
            g = (abs(u - q) < 1.3) & (cr > 4.9) & (cr < 6.5) & (w < 2.6); put(g, 56); put(g & (cr > 6), 52)
            for s in (-1, 1): g = (abs(u - q) < 1.3) & (abs(y - s * 5.6) < 1) & (w > 1.6) & (w < 3.4); put(g, 21); put(seg(p, None, (F0 + q * np.cos(TH) + 4 * np.sin(TH), s * 6.4, Z0 + q * np.sin(TH) - 4 * np.cos(TH)), (F0 + q * np.cos(TH) + 7 * np.sin(TH), s * 9, Z0 + q * np.sin(TH) - 7 * np.cos(TH)), .8), 57)     # ngam kep mau phe, chan chong ngang
        for s in (-1, 1):
            t0, t1 = (-14, s * 6, 13), (F0 + 34 * np.cos(TH) + 7 * np.sin(TH), s * 5.4, Z0 + 34 * np.sin(TH) - 7 * np.cos(TH)); m = np.array(t0) * .45 + np.array(t1) * .55; put(seg(p, None, t0, t1, .95), 42); put(seg(p, None, t0, m, 1.6), 57); put(seg(p, None, t0, m, 1.6) & (z > 17), 54)
        g = (np.hypot(f - F0 - 3, z - 13.4) < 2.4) & (a < 7); put(g, 57); put(g & (a > 5.6), 91)                                                                       # truc quay
        if loaded: rocket(put, u, y, w)
    return olive(C), (f, y), 0.

def missile():
    X = np.arange(-.75, L + 1, .5); Y = np.arange(-9, 9.01, .5); f, y, z = np.meshgrid(X, Y, Y, indexing='ij'); C = np.zeros(f.shape, np.uint8); rocket(painter(C), f, y, z); f, y, z = f[::-1], y, z; return olive(C[::-1]), (f, y), -9.25

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, r in (('svv3', launcher()), ('svv3wo', launcher(False)), ('svv3r', missile())): emit(out, nn, n, *r)
    if len(sys.argv) > 3:
        for n, r in (('svv3', launcher(part='hull')), ('svv3tur', launcher(part='rail'))): emit(sys.argv[3], nn, n, *r)
    print('FLH', *(round(6.034 * v) for v in (F0, 0, Z0)), sep=',')
