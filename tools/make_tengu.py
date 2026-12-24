"""Tengu Walker IFV cua Pacific Coalition (ID PATNG), nguoi may hai chan theo he IFV, dung lai tu dau theo tranh cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: buong lai kinh nhon nhu may bay, hai dong co tren vai co vay dung va canh cup, hop sau ten lua do hai ben, hai tay phao doi, chan hai khop co mang giap mau phe, ban chan ngon.
Than (pazeng) la phan hong va hai chan: bay phan trong mot tep, buoc di 16 khung ghi san trong HVA, game chi chay khi xe di chuyen. Thap la phan than tren, xoay rieng.
Thap 0 ten lua va phao, 1 sung nhieu nong, 2 tay sua chua, 3 cong nghe cao, 4 ten lua nang. Don vi do la don vi game, f huong ra truoc, y duong la ben trai. In ra FLH.
Chay: python3 tools/make_tengu.py <normals.json> <thu_muc_ra>
""".replace('pazeng', 'patng')
import json, sys
import numpy as np
import make_krechet
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_abrams import vo
from make_lancer import SANG, hop

NF, HZ, HY, L1, L2, AZ = 16, 25., 8.4, 11.6, 12.2, 5.4                   # so khung, cao va ngang khop hong, dai dui, dai ong chan, cao co chan
SAI, NHAC = 9.6, 4.6                                                    # nua sai chan, do nhac chan
VANG = 146

def ry(t): c, s = np.cos(t), np.sin(t); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])

def chan(ph):
    """dong hoc nguoc hai khop: ban chan truot deu ra sau luc tru, vong len luc dua; tra ve goc dui, goc ong, vi tri goi va co chan (so voi khop hong)"""
    ph %= 1.; x, h, g = (SAI * (1 - 4 * ph), 0, 0) if ph < .5 else (-SAI * np.cos(np.pi * (2 * ph - 1)), NHAC * np.sin(np.pi * (2 * ph - 1)), .3 * np.sin(2 * np.pi * (ph - .5)))
    x -= 1.; A = np.array([x, AZ + h - HZ]); d = min(np.hypot(*A), L1 + L2 - .15); A = A / np.hypot(*A) * d; b = np.arccos(np.clip((L1**2 + d**2 - L2**2) / (2 * L1 * d), -1, 1)); t = np.arctan2(A[0], -A[1]) + b
    K = np.array([L1 * np.sin(t), -L1 * np.cos(t)]); q = A - K; return t, np.arctan2(q[0], -q[1]), K, A, g

def khung(i):
    o = [(np.eye(3), (0, 0, 0))]
    for s, p in ((1, 0.), (-1, .5)):
        t, u, K, A, g = chan(i / NF + p); o += [(ry(-t), (0, s * HY, HZ)), (ry(-u), (K[0], s * HY, HZ + K[1])), (ry(g), (A[0], s * HY, HZ + A[1]))]
    return o

def hong():
    f, y, z = p = grid(8, 8, 8.4, 19.6, 32); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    q = (abs(f) < 6.4 - np.clip(24 - z, 0, 9) * .7) & (a < 6) & (z > 20.4) & (z < 29); put(q, 94); put(q & (z > 28), 92); put(q & (f < -5) & (a < 3.4) & (abs(z - 25) < 1.8), 57); put(q & (f > 4.6) & (a < 3) & (z > 23) & (z < 26.4), 57); put(q & (f > 4.6) & (a < 2.6) & (z > 23.4) & (z < 26) & (np.floor(z * 1.4) % 2 == 0), 90)
    put((np.hypot(f, z - HZ) < 3) & (a < 8.2), 57); put((np.hypot(f, y) < 5) & (z > 28) & (z < 32), 57); put((np.hypot(f, y) < 5.2) & (abs(z - 30) < .6), 54); return C, (f, y), 19.6

def dui():
    """goc tai khop hong, chi huong xuong"""
    f, y, z = p = grid(6, 6, 5, -L1 - 3.4, 4.6); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); r = np.hypot(f, z); put((r < 3.8) & (a < 2.6), 57); put((r < 2.6) & (a < 3.4), 92); put((r < 1.1) & (a < 3.6), 57)
    hw = 3.6 + np.clip(z + 6, 0, 9) * .12; q = (f > -3.4) & (f < 4.2 - np.clip(abs(z + 5) - 3.4, 0, 9) * .5) & (a < hw) & (z > -L1 + 1.6) & (z < 1.6); put(q, 91); put(q & (f > 3), 90); put(q & (a > hw - .8), 91); put(q & (z < -L1 + 2.6), 57)
    b = q & (z > -6.6) & (z < -3.4); put(b, 19); put(q & ((abs(z + 3.2) < .35) | (abs(z + 6.8) < .35)), 57)
    r = np.hypot(f, z + L1); put((r < 3) & (a < 3.4), 57); put((r < 2.2) & (a < 4), 91); put((r < 1) & (a < 4.2), 57); q = (f > .6) & (f < 5) & (a < 3.2) & (z > -L1 - 2.8) & (z < -L1 + 3.4) & (f + abs(z + L1) * .3 < 5); put(q, 93); put(q & (f > 3.6), 90); return C, (f, y), -L1 - 3.4

def ong():
    f, y, z = p = grid(5.4, 6, 5, -L2 - 2.4, 1.4); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); w = 2.6 + np.clip(-z - 3, 0, 9) * .16
    q = (abs(f + .2) < w) & (a < w + .3) & (z > -L2 + .6) & (z < -1); put(q, 92); put(q & (z > -4), 57); q = (f > w - 1.6) & (f < w + 1.7 - np.clip(-6.4 - z, 0, 9) * -.05) & (a < w + .5) & (z > -L2 + 1) & (z < -5); put(q, 91); put(q & (z > -5.9), 88); put(q & (z < -L2 + 2), 94)
    u = z + 8.4; put(q & (f > w + .4) & ((abs(u - a * .6 + 1) < .5) | (abs(u - a * .6 - .5) < .4)) & (a < 2), 35); put(q & (abs(z + 6.2) < .5), 20); put(seg(p, None, (-3, 0, -2), (-3.2, 0, -L2 + 1), .9), 55); r = np.hypot(f, z + L2); put((r < 2.4) & (a < 3), 57); put((r < 1.4) & (a < 3.4), 90); return C, (f, y), -L2 - 2.4

def ban():
    """ban chan: ba ngon truoc, mot ngon sau; goc tai co chan"""
    f, y, z = p = grid(8, 9.4, 6.4, -AZ, 2.4); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z + AZ
    q = (abs(f) < 3.6) & (a < 3.4) & (k < 5.4 - abs(f) * .5) & (k > .6); put(q, 93); put(q & (k > 3.6), 91)
    for t in (-.42, 0, .42, np.pi):
        x = f * np.cos(t) + y * np.sin(t); w = abs(-f * np.sin(t) + y * np.cos(t)); L = 8.6 if t < 1 else 6.6; q = (x > 1.6) & (x < L) & (w < 1.65) & (k < 4.6 - (x - 1.6) * .42) & (k >= 0); put(q, 92); put(q & (k > 3.7 - (x - 1.6) * .42), 89); put(q & (abs(x - 5.2) < .4), 57); put(q & (x > L - 1), 57); put(q & (k < .8), 57)
    return C, (f, y), -AZ

class Than:
    """than tren; goc truc xoay o giua, cao thuc"""
    def __init__(t): t.p = grid(17, 25, 25, 28, 63); t.f, t.y, t.z = t.p; t.a = abs(t.y); t.C = np.zeros(t.f.shape, np.uint8); t.put = painter(t.C)
    def tube(t, f0, f1, y, z, r, mau, r1=None):
        g = np.hypot(t.y - y, t.z - z); R = r if r1 is None else r + (r1 - r) * np.clip((t.f - f0) / (f1 - f0), 0, 1); q = (t.f > f0) & (t.f < f1) & (g < R); t.put(q, mau[1]); t.put(q & (t.z > z + R * .4), mau[0]); t.put(q & (t.z < z - R * .4), mau[2]); return q
    def giua(t):
        f, y, z, a, put = t.f, t.y, t.z, t.a, t.put
        put((np.hypot(f, y) < 5.6) & (z < 31.6), 57)
        # than: mui nhon chui ra truoc, lung gu
        cz = I(f, [-12, -4, 8, 17], [41, 41.4, 38.4, 34.6]); hh = I(f, [-12, -8, 2, 10, 17], [4, 7.4, 8, 6.2, 2.4]); ww = I(f, [-12, -6, 4, 12, 17], [4.6, 7.4, 7.6, 5.4, 2.4]); e = np.maximum(np.maximum(a / ww, abs(z - cz) / hh), (a / ww + abs(z - cz) / hh) * .68); q = (f > -12) & (f < 17) & (e < 1); o = q & (e > .84); put(q, 92); put(o, 91); put(o & (z > cz + hh * .5), 89); put(o & (z < cz - hh * .4), 94); put(o & (abs(f - 1) < .35), 57); put(o & (abs(z - cz + 1) < .3) & (f < 11), 57)
        put(o & (abs(f + 1 - (z - cz) * .4) < .6) & (z > cz - 2) & (z < cz + 5), VANG); b = o & (f < -2) & (f > -6) & (z > cz - 3); put(b, 19)
        put(o & (f < -8), 56); q = o & (f < -8.6) & (a < 3.6) & (abs(z - cz) < 3.4); put(q, 57); put(q & (np.floor(z * 1.1) % 2 == 0), 60)
        # kinh buong lai: khung chia o
        g = o & (f > 3) & (f < 15.6) & (z > cz - hh * .16 + np.clip(6 - f, 0, 9) * .5); put(g, 57); k = g & (abs(a - 2) > .4) & (abs(f - 9.4 + (a > 2) * 1.6) > .45) & (f > 3.8) & (f < 14.8) & (z > cz - hh * .02 + np.clip(6 - f, 0, 9) * .5); put(k, 198); put(k & (f < 7.4) & (a < 2), 196)
        q = hop(put, t.p, -2.4, 1.4, -2, 2, 48.4, 50.8); put(q & (f > .5) & (a < 1.5) & (z < 50), SANG); put(seg(t.p, None, (-4, 1.4, 49), (-6, 1.4, 58), .42), 57); put(o & (f > 15.4), 57)
        for s in (-1, 1): q = (f > 9) & (f < 14) & (abs(y - s * 5.4) < 1.3) & (abs(z - 33.8) < 1.5); put(q, 92); put(q & (f > 13), SANG)
        # dong co vai, vay dung, canh cup
        for s in (-1, 1):
            t.tube(-13.4, 5.4, s * 9.4, 48, 4.1, (89, 91, 94)); d = np.hypot(y - s * 9.4, z - 48); put((f > 4.2) & (f < 5.6) & (d < 4.2), 57); put((f > 4.4) & (f < 5.6) & (d < 3) & (np.floor(z * 1.2) % 2 == 0), 92); put((abs(f - 2.6) < 1) & (d < 4.25), 20); put((f > -15) & (f < -13) & (d < 3.2), 57); put((f > -15) & (f < -14.4) & (d < 2), 62); put((abs(f + 10.6) < .4) & (d < 4.25), 57)
            u = z - 51; x0, x1 = -4.6 - u * .62, -12 - u * .42; q = (abs(y - s * (9.8 + u * .26)) < .8) & (u > -1) & (u < 10.6) & (f < x0) & (f > x1); put(q, 90); put(q & (f > x0 - 1.9), 19); put(q & (u > 9), 18)
            v = y * s - 12; x0, x1 = 1.4 - v * .72, -8.4 - v * .28; q = (v > -.6) & (v < 11.6) & (abs(z - 47 + v * .1) < .85) & (f < x0) & (f > x1); put(q, 90); put(q & (f > x0 - 1.9), 19); put(q & (v > 10.6), 180); t.tube(-7, -1, s * 16.6, 45, 1.1, (53, 56, 58)); t.tube(-8, -3, s * 20, 44.6, .95, (53, 56, 58))
            put(seg(t.p, None, (-2, s * 6.4, 40), (-2, s * 11, 39.4), 2.4), 57)
    def tenlua(t, s):
        """hop sau ten lua canh than"""
        f, y, z, put = t.f, t.y, t.z, t.put; q = hop(put, t.p, -5, 5.4, *sorted((s * 9, s * 14.4)), 33.4, 43.4); put(q & (abs(y - s * 11.7) > 2.2) & ((z > 42.6) | (z < 34.2)), 57); put(q & (f > 4.4), 94)
        for x in (-1.25, 1.25):
            for v in (-3, 0, 3): r = np.hypot(y - s * 11.7 - x, z - 38.4 - v); put((r < 1.1) & (f > 4) & (f < 6.6 - r), 201)
    def tay(t, s, z1=39.4):
        """hop tay phao ngoai cung"""
        f, y, z, put = t.f, t.y, t.z, t.put; put(seg(t.p, None, (-3, s * 13, 38), (-3, s * 16, 37), 1.7), 57); q = hop(put, t.p, -9, 5.4, *sorted((s * 15.4, s * 20.6)), 31.4, z1, (89, 91, 94)); put(q & (abs(f - 1.6) < 1.1), 20); put(q & (abs(f + 4) < .35), 57); u = f + 5.6; put(q & (abs(y * s) > 19.6) & (abs(abs(z - 35.6) - u * .9 - 1) < .55) & (abs(z - 35.6) < 2), VANG)

def thap(k):
    t = Than(); t.giua(); put = t.put; f, y, z = t.p; Y = 18.
    if k in (0, 1):
        for s in (-1, 1): t.tenlua(s) if k == 0 else hop(put, t.p, -5, 4, *sorted((s * 9, s * 14)), 33.4, 41.4)
        for s in (-1, 1):
            t.tay(s)
            if k == 0:
                for v in (33.6, 37.2): t.tube(5, 9.6, s * Y, v, 1.35, (52, 55, 58)); t.tube(9.4, 20, s * Y, v, .8, (54, 57, 60)); t.tube(18.4, 20.6, s * Y, v, 1.15, (54, 57, 60))
            else:
                t.tube(5, 8, s * Y, 35.4, 2.6, (52, 55, 58)); t.tube(18.4, 20, s * Y, 35.4, 2.3, (54, 57, 60))
                for q in range(5): a = q * 2 * np.pi / 5; t.tube(7.6, 21, s * Y + 1.5 * np.cos(a), 35.4 + 1.5 * np.sin(a), .75, (54, 57, 60))
        return t, {'Weapon1': (6.6, 11.7, 38.4), 'phao': (20.6, Y, 35.4)} if k == 0 else {'Weapon3': (21, Y, 35.4)}
    if k == 2:                                                                                                # tay phai la can sua chua vang den co kep, tay trai la hom do nghe
        t.tay(1); q = hop(put, t.p, 4, 8, 15.6, 20.4, 32.4, 38.6, (180, 182, 184)); put(q & (np.floor((y + z + 60) / 1.6) % 2 == 0), 57)
        A, B, D = (-3, -15.4, 38), (4, -18, 47), (14, -18, 38.4); put(seg(t.p, None, A, (-3, -11, 38), 1.7), 57)
        for m, n, r in ((A, B, 1.8), (B, D, 1.5)): q = seg(t.p, None, m, n, r); put(q, 182); put(q & (np.floor((f + z * .5 + 60) / 2.3) % 2 == 0), 57)
        for m in (A, B, D): put(seg(t.p, None, (m[0], m[1] - 2, m[2]), (m[0], m[1] + 2, m[2]), 2), 92)
        for s in (-1, 1): put(seg(t.p, None, (14, -18 + 1.6 * s, 38), (18, -18 + 2.4 * s, 36.4), .75), 57); put(seg(t.p, None, (18, -18 + 2.4 * s, 36.4), (20, -18 + .8 * s, 35), .75), 57)
        for s in (-1, 1): hop(put, t.p, -5, 4, *sorted((s * 9, s * 13)), 34, 41)
        return t, {'Weapon2 Weapon13': (20, -18, 35)}
    if k == 3:                                                                                                # hai tay phat nang luong: loi sang trong vong thep
        for s in (-1, 1):
            t.tay(s); t.tube(5, 16, s * Y, 35.4, 1.5, (SANG,) * 3)
            for q in (7, 10.4, 13.8): t.tube(q - .9, q + .9, s * Y, 35.4, 2.9, (88, 91, 94)); t.tube(q - .3, q + .3, s * Y, 35.4, 3.1, (57, 57, 57))
            t.tube(15.4, 18, s * Y, 35.4, 2.4, (54, 57, 60)); t.tube(17, 18.6, s * Y, 35.4, 1.5, (SANG,) * 3); q = hop(put, t.p, -5, 4.4, *sorted((s * 9, s * 13.6)), 34, 42.4); put(q & (f > 3.4) & (abs(z - 38.2) < 2.8) & (np.floor(z * 1.2) % 2 == 0), SANG)
        return t, {'Weapon7-12 Weapon14-16 Weapon18-19': (18.6, Y, 35.4)}
    for s in (-1, 1):                                                                                         # hai hop bon ten lua nang thay tay phao
        t.tenlua(s); put(seg(t.p, None, (-3, s * 13, 38), (-3, s * 16, 37), 1.7), 57); q = hop(put, t.p, -9, 9, *sorted((s * 15, s * 23.4)), 30.6, 40, (89, 91, 94)); put(q & (abs(f - 1) < 1.6), 20); put(q & ((abs(f - 6.4) < .35) | (abs(f + 4.4) < .35)), 57); put(q & (f > 8), 94); put(q & (f < -8.2), 57)
        for x in (-1.95, 1.95):
            for v in (-2.2, 2.2): r = np.hypot(y - s * 19.2 - x, z - 35.3 - v); put((r < 1.75) & (f > 8) & (f < 10), 60); put((r < 1.3) & (f > 8) & (f < 11.8 - r * 1.3), 183)
    return t, {'Weapon17': (11.8, 19.2, 35.3)}

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); make_krechet.shell = vo; P = [('hong', *hong())]
    for s in ('t', 'p'): P += [('dui' + s, *dui()), ('ong' + s, *ong()), ('ban' + s, *ban())]
    make_krechet.write(out, nn, 'patng', P, [khung(i) for i in range(NF)])
    for k in range(5):
        t, F = thap(k); emit(out, nn, 'patngtur' + (str(k) if k else ''), t.C, (t.f, t.y), 28.)
        for n, q in F.items(): print('  FLH', n, ','.join(str(round(6.034 * v)) for v in q))
