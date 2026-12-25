"""Ba tau cua hai quan Dong Minh, tac tu dau theo tranh cua chu mod (tools/cameo_src/khutruc.jpg, sanbay.jpg, dobo.jpg)
aldes  Heavy Destroyer: thap phao doi vat mat, o phong thang dung, thap chi huy hinh chop tam canh co tam ra-da phang, khoi ong khoi, san dap co Osprey; ban wo la khi Osprey da bay.
alcvn  Aircraft Carrier: san bay cheo, hai duong phong mui, dai chi huy hai tang kinh lech phai, bon be sung phong khong, bon Hornet; ban wo la san trong.
allct  Amphibious Transport: dem khi, khoang giua nhieu mat vat, hai khoi ben, cua do bo dung cheo, buong lai lech phai, ba thap phao co dinh, cum ten lua quay, hai quat trong vong.
alags  Aegis Cruiser (ban 137): than dai mui co vom ra-da, bon hop ten lua giua tau, thap chop tam canh, chao ra-da.
uslcr  Laser Cruiser (ban 138, chi cua My): tau tang hinh nhe theo mau cua chu mod, man phang do vao trong, thap chop tam canh, bon o phong, san dap; uslcrtur thap laser vong lam mat.
alasw, alhrn  Osprey va Hornet dung kieu voi chiec dau tren san.
Kich thuoc theo tau cung loai cua Mental Omega (docs/ALLIED_NAVY.md); khong dung khoi cua game goc hay cua mod nao.
Don vi do la don vi game, f huong ra truoc, y duong la ben trai. In ra FLH.
Chay: python3 tools/make_allied_navy.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
import make_linebacker as LB, make_bradley as BR
from make_linebacker import I, grid, painter
from make_bradley import emit, seg

TOI, DEN, SANG, VANG, KINH, DO = 57, 60, 38, 146, 201 - 5, 180                                     # khe toi, mat san, vach trang, vach vang, kinh
KINH = MAT_ = 9
TD, ZD = 33., 13.0                                                                               # tam va san thap phao khu truc
TL, ZL = -15., 26.8                                                                               # tam va san thap tau do bo

def hop(put, p, f0, f1, y0, y1, z0, z1, vat=0., mau=(89, 92, 94)):
    """khoi hop bon hong nghieng vao trong khi len cao (vat: don vi ngang moi don vi cao); tra ve mat na"""
    f, y, z = p; e = np.clip(z - z0, 0, None) * vat; q = (f > f0 + e) & (f < f1 - e) & (y > y0 + e) & (y < y1 - e) & (z > z0) & (z < z1); put(q, mau[1]); r = q & (z > z1 - .8); put(r, mau[0]); put(q & ~r & ((f < f0 + e + .7) | (f > f1 - e - .7)), mau[2]); return q

def ciws(put, p, cf, cy, z0, s=1):
    """be sung phong khong tu dong: de vuong, vom sang, nong ngan"""
    f, y, z = p; put((abs(f - cf) < 2.6) & (abs(y - cy) < 2.4) & (z > z0) & (z < z0 + 2.2), 94); d = np.hypot(f - cf, y - cy); q = (d < 2) & (z > z0 + 2) & (z < z0 + 6.6 - d * .5); put(q, 90); put(q & (abs(z - z0 - 3.6) < .4), TOI); put(seg(p, None, (cf + s * 1, cy, z0 + 3.6), (cf + s * 5, cy, z0 + 4.2), .6), TOI)

# ---------------------------------------------------------------- khu truc ham
def ngoi_sao(put, h, cf, cz, f, y, z, R=2.6):
    """huy hieu ngoi sao kem ba vach hai ben, ve tren mat hong"""
    u, v = (f - cf) * np.where(y > 0, -1, 1), z - cz; t = np.arctan2(u, v); r = np.hypot(u, v); k = R * .42 / np.maximum(np.cos((t + np.pi / 5) % (2 * np.pi / 5) - np.pi / 5), .3) ; put(h & (r < np.minimum(k * 1.15, R)), SANG); put(h & (abs(u) > R + .5) & (abs(u) < R + 3) & (abs(v) < 1.6) & (np.mod(v + 5.4, 1.2) < .75), SANG)
def cau(put, p, f0, y0, z0, r):
    """vom ra-da tron"""
    f, y, z = p; d = np.sqrt((f - f0)**2 + (y - y0)**2 + (z - z0)**2); put(d < r, 90); put((d < r) & (z < z0 - r * .55), 94)
def osprey(put, p, cf, z0, k=1.):
    """may bay canh xoay cho tren san dap: hai dau canh dung cao, canh quat ngang, duoi kep"""
    f, y, z = p; u, a, b = (f - cf) / k, abs(y) / k, (z - z0) / k; q = (abs(u) < 11.4) & ((a / I(u, [-11, -5, 6, 10, 11.4], [1.2, 2.4, 2.6, 1.9, .6]))**2 + ((b - I(u, [-11, -4, 11], [4.4, 3.4, 3])) / I(u, [-11, -5, 6, 11.4], [1.1, 2.4, 2.5, 1]))**2 < 1); put(q, 92); put(q & (b > 4.8), 90); put(q & (u > 7.2) & (b > 3.2) & (b < 5.4), KINH); put(q & (abs(u + 1) < 2) & (a > 2) & (b < 4.4), TOI); put(q & (u < -6.4) & (u > -8.4), 19)
    put((abs(u) < 2.1) & (a < 12.6) & (abs(b - 6.4) < .75), 91); put((abs(u) < 2.1) & (a > 7.4) & (a < 9.4) & (abs(b - 6.4) < .8), 19); n = np.hypot(u, a - 12.6); put((n < 1.7) & (b > 2.6) & (b < 9), 92); put((n < 1.7) & (b < 3.6) & (b > 2.6), TOI); put((n < 1.3) & (b >= 9) & (b < 10), 94); t = np.arctan2(a - 12.6, u); put((n < 7.4) & (abs(b - 9.4) < .5) & (np.sin((t + .5) * 1.5)**2 * np.maximum(n, 1)**2 < .7), 58); put((n < 7.4) & (n > 6.2) & (abs(b - 9.4) < .5) & (np.sin((t + .5) * 1.5)**2 * n**2 < .7), VANG)
    put((abs(u + 10.2) < 1.5) & (a < 5) & (abs(b - 5) < .55), 91); put((abs(a - 5) < .6) & (abs(u + 10.6) < 1.7) & (b > 3.4) & (b < 9), 19); put((a > 1.4) & (a < 2.4) & (abs(u) < 3) & (b > -.4) & (b < 1.2), TOI); put((a < .6) & (abs(u - 7) < .8) & (b > -.4) & (b < 1.4), TOI)

def destroyer(may=1):
    f, y, z = p = grid(60, 57, 22, 0, 51); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # than: mui dai nhon, go gay chay doc hong, hong lien len tang giua
    hb = I(f, [-56, -53, -30, 12, 30, 44, 52, 56.5], [11.4, 13, 13.8, 13.8, 11.6, 7, 2.9, .4]); dk = I(f, [-56, -37.4, -36.6, 12, 14.6, 30, 56], [10.4, 10.4, 16, 16, 12, 12.4, 16]); w = hb * I(z, [0, 8.4, 16.4], [.74, 1.02, .93]) - np.maximum(f - 38, 0) * np.clip(12 - z, 0, 12) * .036
    q = (a < w) & (z < dk) & (f > -56); put(q, 91); h = q & (a > w - 1.3); put(h & (z < 8.4), 92); put(q & (z < 2.6), DEN); put(q & (z > 2.6) & (z < 4.3), 19); put(h & (abs(z - 8.4) < .4), 90); san = q & (z > dk - .9) & (a < w - .9); put(san, 57)
    for k in (-46, -30, -12, 6, 24): put(h & (abs(f - k) < .3) & (z > 4.3), 94)
    put(h & (f > 13) & (f < 36) & (z > dk - 2.2) & (z > 9.6 + (f - 13) * .02), 19); put(h & (f > -1) & (f < 0) & (z > 10), 94); put((a < w) & (a > w - 1) & (f > 34) & (z > dk - .2) & (z < dk + 1.2) & (f < 55), 91)
    ngoi_sao(put, h, 43, 9, f, y, z, 2.3); ngoi_sao(put, h, 4, 12.4, f, y, z, 2.3)
    for x in (30, 38.6): put(h & (abs(f - x) < 1) & (abs(z - 11.4) < 1.1) & (np.mod(z, 1) < .5), TOI)
    g = q & (a > w - 5) & (f > -31) & (f < -20) & (z > 9.6) & (z < 14.4); C[g] = 0; put((a < w - 4) & (a > w - 6) & (f > -31) & (f < -20) & (z > 9.6) & (z < 14.4), DEN); put(seg(p, None, (-29, 0, 11.6), (-22, 0, 11.6), 0) | ((abs(a - w + 2.6) < 1.5) & (f > -29.6) & (f < -21.4) & (z > 9.4) & (z < 12.6)), 90)                             # khoang xuong o hong
    # san mui: neo, vach trang, cuc buoc day
    put(san & (abs(a - (52 - f) * .42) < .45) & (f > 40) & (f < 50), SANG)
    for x, u in ((47, 2.2), (43, 4), (49.6, 0)): put((np.hypot(f - x, a - u) < .9) & (z > 13) & (z < dk + 1.2), 93)
    d = np.hypot(f - TD, y); put((d < 6.6) & (z > 10) & (z < ZD + .2), 93); put((d < 5.8) & (z > 10) & (z < ZD + .4), TOI)
    q = hop(put, p, 15.4, 26, -7.4, 7.4, 11, 13.6, .1); r = q & (z > 12.8); put(r, TOI); put(r & (abs(np.mod(f - 15.4, 2.65) - 1.32) < .98) & (abs(np.mod(y + 7.5, 3) - 1.5) < 1.15), 89)                    # o phong thang dung
    # thap chinh: khoi vat, tam ra-da phang, dai buong lai toi, vien mau phe
    B = lambda z: 11.4 - (z - 16) * .3; q = (a < B(z)) & (f < 13.4 - (z - 16) * .42) & (f > -11) & (a + f < 19.4 - (z - 16) * .5) & (z > 12) & (z < 25); put(q, 92); fr = q & ((f > 12.5 - (z - 16) * .42) | (a + f > 18.2 - (z - 16) * .5)); put(fr, 91); put(q & (z < 17), 93)
    m = q & (a + f > 18.2 - (z - 16) * .5) & (z > 17) & (z < 23.4); put(m, 90); put(m & ((z < 17.7) | (z > 22.7)), TOI); m = q & (a > B(z) - 1.1) & (f > -8) & (f < -1.6) & (z > 17.4) & (z < 23); put(m, 89); put(m & ((abs(f + 4.8) > 2.7) | (abs(z - 20.2) > 2.3)), TOI)
    q = (a < 10.4) & (f < 11.6) & (f > -10.6) & (a + f < 17) & (z > 25) & (z < 29.4); put(q, 92); e = (a > 9.3) | (f > 10.4) | (a + f > 15.6); put(q & (z < 27.4) & e, DEN); put(q & (z < 27.4) & e & (np.mod(f * .5 + y * .5 + 60, 2.2) < .4), 92); put(q & (z > 27.4) & (z < 28.8) & e, 19); put(q & (z > 28.6), 91)
    r8 = np.maximum(np.maximum(abs(f), a), (abs(f) + a) * .7071); R = I(z, [29, 40, 40.2, 41.6, 41.8, 44], [7.4, 3.6, 4.6, 4.6, 2, 1.6]); q = (r8 < R) & (z > 29) & (z < 44); put(q, 91); put(q & (z > 41), 90); m = q & (r8 > R - 1) & (z < 40)
    dg = (abs(f) + a) * .7071 > r8 - .4; put(m & (z > 33) & (z < 37.6) & ~dg, 89); put(m & (z > 33) & (z < 37.6) & dg, 93); put(m & ((abs(z - 32.8) < .4) | (abs(z - 37.8) < .4)), TOI); put(m & (z > 38.2) & (z < 39.4) & ~dg, MAT_); put(m & (z > 30) & (z < 31.4) & ((abs(y) < 2.4) | (abs(f) < 2.4)), MAT_)
    put(seg(p, None, (0, 0, 43), (-.6, 0, 50), .75), 93); put((abs(z - 47.4) < .5) & (np.hypot(f, y) < 2.1), 91); put((abs(z - 39.8) < .5) & (abs(f) < .7) & (a < 9), 93); put((abs(a - 8.6) < .6) & (abs(f) < .6) & (z > 39) & (z < 42.4), 94)
    for x, u, zz, r in ((6.4, 7.2, 30.4, 1.9), (-7, 7.8, 30.8, 2.4), (0, 6.2, 35, 1.2)):
        for t in (-1, 1): cau(put, p, x, t * u, zz, r)
    q = hop(put, p, 13, 17.4, -2.8, 2.8, 12, 17.2, .1); ciws(put, p, 15, 0, 16.4)
    # khoi ong khoi, khoi sau, sung phong khong tren noc va hai ben
    q = hop(put, p, -25, -12, -8, 8, 15.6, 28.6, .12, (92, 92, 94)); put(q & (z > 26.2), 57); put(q & (z > 27.6) & (a < 5) & (f > -22) & (f < -14.6), DEN); m = q & (a > 6.8 - (z - 15.6) * .12) & (z > 18.4) & (z < 23); put(m & (np.mod(f + 30, 3.4) < 2.4) & (f > -22.6) & (f < -14), 94); put(m & (np.mod(f + 30, 3.4) < 2.4) & (f > -22.6) & (f < -14) & (np.mod(z, 1.3) < .65), TOI); put(seg(p, None, (-22, 5, 28), (-22, 5, 38), .45), TOI)
    q = hop(put, p, -36.6, -25, -8.6, 8.6, 15.6, 21.4, .1); put(q & (z > 20.6) & (np.mod(f + 40, 2.4) < 1.8) & (np.mod(y + 12, 2.6) < 2) & (f < -28.4) & (a < 6.4), 89); put(q & (a > 7.4) & (f > -34) & (f < -29) & (z > 17) & (z < 20), 19); g = q & (f < -35) & (a < 6.6) & (z < 20); put(g, 94); put(g & (np.mod(z, 1.6) < .8), TOI); ciws(put, p, -27.6, 0, 21)
    for t in (-1, 1): ciws(put, p, -16, t * 10.4, 15.6)
    # san dap: vach trang, Osprey dau
    s = (z > 9.4) & (z < 10.4) & (a < hb - 1) & (f > -55.4) & (f < -37); put(s, 58); put(s & (abs(a - hb + 2.2) < .5), SANG); r = np.hypot(f + 46.6, y); put(s & (abs(r - 6) < .5), SANG); put(s & (r < 3.8) & (((abs(a - 2) < .55) & (abs(f + 46.6) < 2.7)) | ((abs(f + 46.6) < .55) & (a < 2))), SANG); put(s & (abs(a - (f + 56) * .5) < .4) & (f < -50), SANG)
    if may: osprey(put, p, -47, 10.4)
    return C, (f, y), 0.

def osprey_bay():
    """Osprey luc bay, 45 x 55 don vi nhu Osprey cua Mental Omega: than dai, canh vai, hai canh quat ngang, thung mim chong ngam duoi bung"""
    f, y, z = p = grid(24, 23, 29, 0, 17); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    w = I(f, [-22, -16, -8, 12, 18, 22], [1.2, 2.2, 3.7, 3.8, 2.8, .7]); zc = I(f, [-22, -8, 22], [8.6, 6.2, 5.2]); h = I(f, [-22, -8, 12, 18, 22], [1.2, 3.5, 3.6, 2.8, .9]); q = (abs(f) < 22) & ((a / w)**2.6 + (abs(z - zc) / h)**2.6 < 1); put(q, 92); put(q & (z > zc + h * .55), 91); put(q & (z < zc - h * .4), 94)
    put(q & (f > 13) & (z > 5.6) & (z < 8.6), KINH); put(q & (f > 13) & (abs(f - 16.4) < .5) & (z > 5.4), 93); put(q & (abs(f - 5) < .35), TOI); put(q & (abs(f + 6) < 2) & (a > 2.6) & (z > 3.6) & (z < 7.6), TOI); put(q & (f < -9.6) & (f > -13), 19); put(q & (abs(f - 9) < 1.8) & (a > 2.8) & (z > 4) & (z < 7.4), 94)
    q = (a > 2.8) & (a < 4.8) & (f > -8) & (f < 3) & (z > 2.4) & (z < 5); put(q, 93)                                     # hoc banh
    q = (f < 3.6 - a * .05) & (f > -3.4) & (a < 20.6) & (abs(z - 10.2) < 1.05); put(q, 91); put(q & (f < -1.6), 93); put(q & (a > 11) & (a < 15), 19); put((abs(f) < 3.2) & (a < 3) & (z > 8.6) & (z < 10.4), 92)
    d = np.hypot((f - .4) / 1.25, a - 20.4); q = (d < 2.5) & (z > 4.8) & (z < 13); put(q, 92); put(q & (z < 6.2), TOI); put(q & (abs(z - 8.6) < .5), 94); put((np.hypot(f - .4, a - 20.4) < 1.9) & (z >= 13) & (z < 14.6), 94)
    r = np.hypot(f - .4, a - 20.4); t = np.arctan2(a - 20.4, f - .4); m = (r < 8.4) & (abs(z - 14.2) < .6) & (np.sin((t + .5) * 1.5)**2 * np.maximum(r, 1)**2 < 1.05); put(m, 58); put(m & (r > 7), VANG)
    q = (f < -17.4) & (f > -22.6) & (a < 8.4) & (abs(z - 9.6) < .75); put(q, 91); q = (abs(a - 8.2) < .8) & (f < -17) & (f > -23.4) & (z > 7) & (z < 15); put(q, 92); put(q & (z > 9) & (z < 13.6), 19)
    put(seg(p, None, (-9, 0, 1.6), (7, 0, 1.6), 1.5), 49); put(seg(p, None, (5, 0, 1.6), (7.6, 0, 1.6), 1.5), 180); put((abs(f + 8) < 1.2) & (((a < .4) & (abs(z - 1.6) < 1.6)) | ((a < 2.6) & (abs(z - 1.6) < .4))), TOI)
    return C, (f, y), 0.

def thap_doi():
    f, y, z = p = grid(8, 20, 7.5, ZD, ZD + 11); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); b = z - ZD
    put((np.hypot(f, y) < 5.4) & (b < 1), 94); fr = 7.6 - np.clip(b - 2, 0, 9) * .85; bk = -6.4 + np.clip(b - 4, 0, 9) * .4; w = 6.2 - np.clip(b - 1, 0, 9) * .26 - np.maximum(f - 3, 0) * .45; q = (f < fr) & (f > bk) & (a < w) & (b > .8) & (b < 7.6)
    put(q, 91); put(q & (b > 6.7), 89); put(q & (f > fr - .8), 90); put(q & (a > w - .8) & (f > -4.4) & (f < 1.4) & (b > 2.2) & (b < 5.6), 19); put(q & (f < bk + .7), 94); put(q & (b > 6.7) & (abs(a - 2.6) < .4), TOI); put(q & (f > fr - .9) & (abs(a - 2.5) < 1.5) & (b > 1.8) & (b < 5.8), TOI)
    put(q & (abs(f + 4.9) < .3) & (b > 1), 94); k = np.hypot(f + 2, y - 3.6) < 1.3; put(k & (b > 7) & (b < 9), 93); put(k & (b > 8) & (f > -2) & (b < 9), KINH)
    for s in (-1, 1):
        A = lambda u: (4.4 + u, s * 2.5, ZD + 3.9 + u * .06); put(seg(p, None, A(-2), A(3), 1.45), 92); put(seg(p, None, A(3), A(14), .95), 90); put(seg(p, None, A(3), A(14), .95) & (z < A(f - 4.4)[2] - .3), 94); put(seg(p, None, A(6.4), A(7.4), 1.35), 93); put(seg(p, None, A(13.4), A(14.6), 1.25), TOI)
    return C, (f, y), ZD

# ---------------------------------------------------------------- tau san bay
# mep san: ben phai (dai chi huy) va ben trai. Mep truoc cua san cheo cat vuong goc voi duong bang, de may bay ha hut bay thang ra bien
MP, MT = ([-74, -70, -60, -54, 26, 38, 74], [14, 16, 18, 26, 26, 17, 11.4]), ([-74, -70, -58, -50, 8, 27.4, 31.4, 74], [13, 15, 17.4, 25.4, 29.6, 29.6, 13.4, 11.4])
def mep(f): return -I(f, *MP), I(f, *MT)
ZS = 21.
def may_bay(put, p, cf, cy, goc):
    """Hornet dau tren san: mui nhon, canh gap, hai duoi nghieng"""
    f, y, z = p; c, s = np.cos(goc), np.sin(goc); u = (f - cf) * c + (y - cy) * s; v = -(f - cf) * s + (y - cy) * c; a = abs(v); b = z - ZS
    q = (b > .8) & (b < I(u, [-9, 4, 10], [3.4, 4.2, 2.4])) & (a < I(u, [-9, 0, 3, 10], [1.9, 2, 1.4, .3])) & (abs(u) < 10); put(q, 90); q = (abs(b - 2.2) < .55) & (a < 7) & (u < 2.6 - a * .62) & (u > -4.6); put(q, 91); put(q & (a > 5.6), 18); q = (abs(b - 2.2) < .5) & (a < 4.4) & (u < -6.6 - a * .3) & (u > -9.6); put(q, 91)
    q = (abs(a - 1.9 - (b - 3) * .3) < .5) & (b > 3) & (b < 6.8) & (u < -4.6 - (b - 3) * .5) & (u > -8.6); put(q, 19); put((b > 3.6) & (b < 5) & (a < .9) & (u > 2.4) & (u < 6), KINH); put((b > 0) & (b < 1.2) & (((a < .6) & (abs(u - 5) < .6)) | ((abs(a - 1.6) < .6) & (abs(u + 3) < .6))), TOI); put((abs(u + 9.4) < .7) & (a < 1.6) & (b > 1.4) & (b < 3), TOI)

def hornet():
    f, y, z = p = grid(13, 13, 10, 0, 9); C = np.zeros(f.shape, np.uint8); q = (f / 1.2, y / 1.2, z / 1.1 + ZS + .6); may_bay(painter(C), q, 0, 0, 0); return C, (f, y), 0.

def carrier(may=1):
    f, y, z = p = grid(75, 76, 33, 0, 55); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); yr, yl = mep(f)
    # than: mui dut nghieng, hong loe len san
    hb = I(f, [-73, -68, 26, 50, 66, 74], [12.6, 15.6, 15.6, 10.4, 4.2, .4]); v = I(z, [0, 8, 13], [.78, 1, 1]); t = np.clip((z - 13) / 5.4, 0, 1); L = np.where(z < 13, hb * v, hb + (yl - hb) * t); R = np.where(z < 13, -hb * v, -hb + (yr + hb) * t); q = (y < L) & (y > R) & (z < ZS - 2.6) & (f > -73); q &= f < 60 + z * .72
    put(q, 91); put(q & (z < 2.8), DEN); put(q & (z > 2.8) & (z < 4.6), 19); h = q & (z > 4.6) & (z < 13); s = h & (a > hb * v - 1.4)
    for k in (-56, -36, -14, 8, 28, 44): put(s & (abs(f - k) < .4), 94)
    ngoi_sao(put, s, 46, 9, f, y, z, 2.8)
    for x0, x1 in ((-52, -39), (-32, -18), (-9, 5), (12, 25)): m = s & (f > x0) & (f < x1) & (z > 6) & (z < 12); put(m, 94); put(m & (f > x0 + 1) & (f < x1 - 1) & (z > 7) & (z < 11.2), TOI)                                  # cua khoang chua may bay
    put(q & (z >= 13) & (np.mod(f + 80, 7) < 1.1), 94); put(q & (f < -71.6) & (a < 9) & (z > 7) & (z < 14), TOI); put(q & (f < -71.6) & (a < 9) & (z > 7) & (z < 14) & (np.floor(z * .8) % 2 == 0), 94)
    # san bay
    tr = (y > yr) & (y < yl) & (f > -74) & (f < 74); q = tr & (z > ZS - 2.8) & (z < ZS); put(q, 90); m = np.minimum(np.minimum(y - yr, yl - y), np.minimum(f + 74, 74 - f)); put(q & (m < 1.2) & (z < ZS - 1.6), 93); T = q & (z > ZS - .8); put(T, 52); put(T & (m < 1.3), 90)
    put(q & (m < 1.3) & (z < ZS - .6) & (z > ZS - 2.2) & (((f > -50) & (f < -30)) | ((f > 0) & (f < 20))), 19)
    # vach it va day (1,6 don vi = mot diem anh trong game): net manh hon se vo thanh rang cua
    def vach(g, k, mau, r=.8): put(g & (abs(k) < r + .55), 45 if mau == 34 else 55); put(g & (abs(k) < r), mau)
    # duong bang cheo: tu duoi tau, len mep trai, dau truoc ho ra bien
    ct = -4 + (f + 73) * .24; d = y - ct; L = T & (f < 33) & (abs(d) < 8.4)
    for x0, x1, y0, y1 in ((-53, -40, -25, -14), (28, 39, -20, -9.6), (-47, -35, 13.6, 25)):                           # thang nang nam sat mep san
        g = T & (f > x0) & (f < x1) & (y > y0) & (y < y1); put(g, 49); put(g & ((f < x0 + 1.4) | (f > x1 - 1.4) | ((y > y1 - 1.4) if y0 < 0 else (y < y0 + 1.4))), 183)
    put(L, 57)
    for k in (-54, -46, -38): vach(L & (abs(d) < 6.4), f - k + d * .24, 46, .7)                                          # ba day cap ham
    for k in (-7.6, 7.6): vach(L, d - k, 34)
    vach(L & (f > -33) & (f < 24) & (np.mod(f + 33, 15) < 9.5), d, 183, .9); put(L & (f < -71.6), 34)
    for y0 in (-5.4, 4.6):                                                                                          # hai duong phong o mui, tam chan lua phia sau
        g = T & (f > 36) & (f < 73); put(g & (abs(y - y0) < 1.9), 57); put(g & (abs(y - y0) < .8), 40); put((f > 72) & (f < 75) & (abs(y - y0) < 1.8) & (z > ZS - 1.8) & (z < ZS - .2), 90)
        k = f - 34.4; put((abs(k) < 1.2) & (abs(y - y0) < 4) & (z > ZS - .4) & (z < ZS + 2.6 - k), 92); put((k > 0) & (k < 1.2) & (abs(y - y0) < 3) & (z > ZS + .2) & (z < ZS + 1.8), TOI)
    # dai chi huy lech phai: de nho, hai tang kinh xanh loe ra, vom ra-da, cot hai xa ngang
    o = (f, y, z); u = y + 20; q = hop(put, o, -36, -15, -25.6, -14.4, ZS - .4, 28, .05, (92, 92, 94)); put(q & (y > -15.6) & (abs(z - 24.4) < .8) & (np.mod(f, 4) < 1.4), TOI); put(q & (y < -24.4) & (f > -32) & (f < -20) & (z > 22.4) & (z < 26.6), 19); put(q & (y > -15.6) & (f > -34) & (f < -29) & (z > 22) & (z < 26.6), 19)
    q = (f > -31) & (f < -12.4 + (z - 28) * .2) & (abs(u) < 6 + (z - 28) * .16) & (f + abs(u) < -9) & (z > 28) & (z < 34.6); put(q, 91); e = (abs(u) > 5 + (z - 28) * .16) | (f > -13.4 + (z - 28) * .2) | (f + abs(u) > -10.2); k = q & e & (((z > 28.8) & (z < 30.6)) | ((z > 32) & (z < 33.8))) & (f > -27); put(k, KINH); put(k & (np.mod(f * .7 + u * .7 + 60, 2.2) < .4), TOI); put(q & (abs(z - 31.3) < .5), 89); put(q & (z > 33.8), 90)
    q = hop(put, o, -31, -14.6, -25, -15, 34.6, 39.6, .3, (90, 92, 94)); k = abs(z - 37) < 1.5; put(q & k & (f > -16.6) & (abs(u) < 1.7), 89); put(q & k & (abs(u) > 3) & (abs(f + 22) < 2), 89); put(q & (abs(z - 35.2) < .4), TOI)
    for x, w, zz, r in ((-17.4, 3.4, 40.4, 1.7), (-27, -3, 41, 2.1), (-27, 3.2, 40.6, 1.8), (-12.6, -5.6, 35.6, 1.3)): cau(put, p, x, -20 + w, zz, r)
    put(seg(p, None, (-22.6, -20, 39), (-22.6, -20, 53), .95), 93); put((abs(z - 43.6) < .55) & (abs(f + 22.6) < .8) & (abs(u) < 6.4), 92); put((abs(z - 48) < .55) & (abs(f + 22.6) < .8) & (abs(u) < 5), 92); put((abs(abs(u) - 5.8) < .5) & (abs(f + 22.6) < .6) & (z > 43) & (z < 45.6), 94); cau(put, p, -22.6, -20, 50, 1.9)
    # be sung phong khong o bon goc, treo ngoai mep san
    for cf, s in ((62, 1), (46, -1), (-64, 1), (-64, -1)):                                                        # khong be nao chan dau duong bang
        e = float(np.interp(cf, *(MT if s > 0 else MP))); q = (abs(f - cf) < 4.4) & (y * s > e - 3) & (y * s < e + 3.6) & (z > ZS - 5.4) & (z < ZS - 2.4); put(q, 92); put(q & (y * s > e + 2.4), 94); ciws(put, p, cf, s * (e + 1.2), ZS - 2.6, 1 if cf > 0 else -1)
    if may:
        for cf, cy, g in ((17, -17.6, .42), (5.4, -17.8, .42), (-6, -18, .42), (47, 4.6, 0)): may_bay(put, p, cf, cy, g)
    return C, (f, y), 0.

# ---------------------------------------------------------------- tau do bo
def transport():
    f, y, z = p = grid(48, 48, 31, 0, 42); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # dem khi phong: goc bo tron, chia mui, bon tam chan bun
    e = np.maximum(abs(f) - 34, 0); r = np.where(e > 0, np.sqrt(np.maximum(11.6**2 - e**2, 0)) - 11.6, 0); u = a - r; ph = 1.8 - ((z - 4.8) / 4.8)**2 * 2.2; q = (u < 26.8 + ph) & (abs(f) < 45 + ph * .6) & (z < 9.8); put(q, 57); put(q & np.where(a > 24 + r, np.mod(f + 60, 8.5) < .8, np.mod(y + 60, 8.5) < .8), DEN); put(q & (z > 9), 60)
    for x in (18, -26): m = (a > 25) & (a < 30.2 - np.clip(z - 8, 0, 4) * .5) & (abs(f - x) < 4.4) & (z > 2.4) & (z < 11.4); put(m, 94); put(m & (z < 8) & (np.mod(f - x + 9, 2.2) < .8), TOI); put(m & (z > 10.6), 90)
    q = (u < 26.6) & (abs(f) < 45) & (z > 9.6) & (z < 12.4); put(q, 94); put(q & (z > 10.2) & (z < 11.4) & (np.mod(f + y + 100, 9) < 6.4) & (abs(f) > 27), 19)
    # hai khoi ben mat vat dau, dai mau phe chay doc
    tp = I(f, [-31, -29, 16, 33, 35], [17, 19.6, 19.6, 15.4, 12]); w = 25.4 - np.clip(z - 15, 0, 9) * .34; q = (a > 12) & (a < w) & (f > -31) & (f < 35) & (z > 12) & (z < tp); put(q, 94); sd = q & (a > w - 1.2); t = q & (z > tp - 1); put(t, 91); put(sd & (z > 13.6) & (z < 15.4) & (f > -28) & (f < 26), 19)
    for x in (-18, -4, 10): put(q & (abs(f - x) < .4) & (sd | t), TOI)
    put(t & (abs(a - 18.6) < 4) & (np.mod(f + 40, 1.8) < .9) & (((f > -28) & (f < -21)) | ((f > -1) & (f < 5))), TOI); put(sd & (z > 15.8) & (z < 18.8) & (f > -28) & (f < -21) & (np.mod(f, 1.8) < .9), TOI); put(sd & (abs(f + 14) < 1.8) & (z > 12.6) & (np.mod(z, 1.7) < .6), 89); m = t & (f > 20) & (f < 30) & (abs(a - 18.8) < 4); put(m, 90); put(m & ((abs(f - 25) > 4.4) | (abs(a - 18.8) > 3.5)), TOI);
    for s in (-1, 1): put(seg(p, None, (12, s * 22, 21), (-2, s * 22, 21), .5) | seg(p, None, (12, s * 22, 19), (12, s * 22, 21), .5) | seg(p, None, (-2, s * 22, 19), (-2, s * 22, 21), .5), 94)
    # khoang giua vat nhieu mat, doc xuong mui
    tp = I(f, [-30, -26, 9, 32], [23, 26.6, 26.6, 15.4]); w = 13.6 - np.clip(z - 19.4 - np.minimum(tp - 26.6, 0), 0, 9) * .62; q = (a < w) & (f > -30) & (f < 32) & (z > 12) & (z < tp); put(q, 92); t = q & (z > tp - 1.1); c = q & (a > w - 1.1) & ~t; put(t, 91); put(c, 93)
    for x in (-19, -9, 9, 20): put((t | c) & (abs(f - x) < .4), TOI)
    put(t & (abs(a - 5) < .5), 89); put(t & (abs(a - 5.9) < .4), 94)
    for x0, x1, y0 in ((12, 18, 8), (22, 28, 8), (-6, 3, 0), (-27, -21, 0)): m = t & (f > x0) & (f < x1) & (abs(a - y0) < (2 if y0 else 3.6)); put(m, 94); put(m & (np.mod(f + 40, 1.6) < .8), TOI)
    put(c & (np.mod(f + 30, 10) > 3) & (np.mod(f + 30, 10) < 8) & (z > 20) & (z < 24) & (f < 8), 90); m = c & (f > -8) & (f < -1) & (z > 20.4) & (z < 23.6); put(m & (np.mod(f, 1.6) < .8), TOI)
    # cua do bo dung cheo truoc mui, gan doc
    k = 34 + (z - 11) * .5; q = (f > k) & (f < k + 2.2) & (a < 13) & (z > 10.6) & (z < 22.4); put(q, 93); put(q & (f > k + 1.3) & (np.mod(y + 30, 3.2) < 1.2), TOI); put(q & (z > 21.4), 90); put(q & (abs(z - 19.4) < .5), 90); put(q & (z < 12.4) & (np.floor((y + 40) * .5) % 2 == 0), VANG)
    # ba thap phao co dinh: hai goc truoc, mot tren mai
    for x, s, zz in ((25, 18.8, 17), (25, -18.8, 17), (10, 8.6, 24.6)):
        put((np.hypot(f - x, y - s) < 3.4) & (z > zz - 2) & (z < zz + 1.2), 57); q = hop(put, p, x - 3, x + 2.8, s - 2.4, s + 2.4, zz + 1, zz + 5.6, .16, (89, 91, 94)); put(seg(p, None, (x + 1, s, zz + 3.4), (x + 9.4, s, zz + 3.9), .75), TOI); put(q & (f > x + 1.6) & (abs(y - s) < .9), TOI)
    # buong lai lech phai, cot ra-da
    q = hop(put, p, -8, 9, -24, -12.6, 19, 24.4, .16, (91, 93, 94)); o = y + 18.4; q = (abs(f - .6) < 8.4 - abs(z - 26.6) * .3) & (abs(o) < 6.2 - abs(z - 26.6) * .3) & (f + abs(o) < 11.6) & (z > 24.4) & (z < 30.4); put(q, 93); e = (f > 7.2 - abs(z - 26.6) * .3) | (abs(o) > 5 - abs(z - 26.6) * .3) | (f + abs(o) > 10.4); m = q & e & (z > 25.4) & (z < 28.4) & (f > -4); put(m, KINH); put(m & (abs(o) > 5 - abs(z - 26.6) * .3), DEN); put(m & (np.mod(f * .7 + o * .7 + 60, 3.2) < .5), 94); put(q & (z > 29.4), 90); put(q & (z > 29.4) & (abs(f - 2) < 3) & (abs(o) < 2.6), 18)
    put(seg(p, None, (-3, -18.4, 30), (-4, -18.4, 38), 1.1), 92); put((abs(z - 37.2) < .55) & (abs(f + 4) < .8) & (abs(o) < 3.8), 93); put((abs(z - 33.6) < 1.4) & (abs(f - .4) < .8) & (abs(o) < 3.8), 90); put(seg(p, None, (4.6, -21, 30), (4.6, -21, 32.6), .7), 94); put((np.hypot(o + 2.6, z - 33.2) < 1.4) & (abs(f - 4.8) < 1.2), KINH); put(seg(p, None, (-6, -22, 30), (-6, -22, 41), .45), TOI)
    # de cho cum ten lua quay
    d = np.hypot(f - TL, y); put((d < 5) & (z > 25) & (z < ZL + .3), 94)
    # hai quat day trong vong, vach mau phe, canh lai sau
    q = hop(put, p, -43, -31, -24, 24, 12, 16.4, 0, (93, 92, 94)); put(q & (f < -42) & (np.mod(y + 30, 4) < 1.4), TOI)
    for s in (-1, 1):
        cy, cz, R = s * 14.4, 25.4, 11.2; k = np.hypot(y - cy, z - cz); m = (f > -42) & (f < -31) & (k < R) & (k > R - 1.8) & (z > 12); put(m, 93); put(m & (f > -38) & (f < -35), 19); put(m & ((f > -32) | (f < -41.2)), 90); t = np.arctan2(z - cz, y - cy); m = (abs(f + 36) < .9) & (k < R - 1.6); put(m & (np.cos(t * 7 + s) > .2), 58); put(m & (abs(k - 6.4) < .4), 94); put((k < 2.6 - np.clip(f + 32, 0, 9) * .5) & (f > -40) & (f < -28.6), 91)
        put((abs(y - cy) < 2.2) & (f > -40) & (f < -32) & (z > 14) & (z < cz - R + 2), 94); put((abs(f + 40) < .8) & (k < R - 1.5) & ((abs(y - cy) < .6) | (abs(z - cz) < .6)), 93)
        for v in (-4, 4): put((abs(y - cy - v) < .5) & (f > -46.4) & (f < -42) & (k < R - .4), 94)
    return C, (f, y), 0.

def thap_nho():
    """cum ten lua tren mai: hai hop bon ong, mat ngam xanh o giua, nong sung nho duoi mat ngam"""
    f, y, z = p = grid(8, 12, 9, ZL, ZL + 11); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); b = z - ZL
    put((np.hypot(f, y) < 4.4) & (b < 1.4), 94); put((abs(f) < 2.2) & (a < 2) & (b > 1) & (b < 5), 93); q = (abs(f - .4) < 2.8) & (a < 1.8) & (b > 4) & (b < 8.6); put(q, 91); put(q & (b > 7.8), 90); put((np.hypot(y, b - 7) < 1) & (f > 2.4) & (f < 3.9), KINH); put(seg(p, None, (2, 0, ZL + 4.8), (10.4, 0, ZL + 5.1), .75), TOI)
    q = (a > 2.4) & (a < 7.4) & (f > -5) & (f < 5.4) & (b > 3.6) & (b < 9.2); put(q, 92); put(q & (b > 8.4), 90); put(q & (a > 6.4) & (abs(f) < 3) & (b > 5) & (b < 7.8), 19); put(q & (abs(f + 1.2) < .3), 94); put((a > 1.6) & (a < 2.6) & (abs(f) < 1.6) & (b > 5) & (b < 7), TOI)
    m = q & (f > 4.5); put(m, 91)
    for c in (5.1, 7.7):
        for t in (3.7, 6.1): put((np.hypot(a - t, b - c) < .95) & (f > 3.8) & (f < 5.6), DEN); put((np.hypot(a - t, b - c) < .95) & (f < -4.2), TOI)
    return C, (f, y), ZL

# ---------------------------------------------------------------- tuan duong ham Aegis
AF, AY, AZ, AT = (15.4, 1.6), 8.4, 20.6, np.radians(24)                                            # tam hai cap hop ten lua, cach giua, cao, goc ngang
def aegis():
    """than dai mui cong co mui ra-da tron, bon hop ten lua giua tau, thap hinh chop tam canh mang tam ra-da phang lech ve duoi, chao ra-da va cot xa ngang"""
    f, y, z = p = grid(59, 59, 19, 0, 52); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    hb = I(f, [-58, -54, -30, 8, 28, 44, 53, 58.4], [9.6, 12.4, 14.6, 15.2, 13, 8, 3.4, .4]); dk = I(f, [-58, -40, -36, 24, 30, 58], [12, 12, 14, 14, 15.4, 19.4]); w = hb * I(z, [0, 7, 12, 19], [.66, .95, 1, 1.02]) - np.maximum(f - 40, 0) * np.clip(12 - z, 0, 12) * .034
    q = (a < w) & (z < dk) & (f > -58) & (f < 46 + z * .68); put(q, 91); h = q & (a > w - 1.3); put(h & (z < 8), 92); put(q & (z < 2.6), DEN); put(q & (z > 2.6) & (z < 4.3), 19); put(h & (abs(z - 9) < .45), 90); san = q & (z > dk - .9) & (a < w - .9); put(san, 57)
    for k in (-44, -24, -6, 12, 28): put(h & (abs(f - k) < .3) & (z > 4.3), 94)
    put(h & (z > dk - 2.4) & (f > 22), 19); ngoi_sao(put, h, 40, 11, f, y, z, 2.4); put((a < w) & (a > w - 1) & (f > 30) & (f < 55) & (z > dk - .2) & (z < dk + 1.3), 91); put(h & (abs(f - 49) < 1.1) & (abs(z - 13.6) < 1.1), TOI)
    for x0, x1 in ((-54, -47), (-20, -9)): m = h & (f > x0) & (f < x1) & (z > 8.6) & (z < 12); put(m, 94); put(m & (np.mod(f + 60, 2.2) < 1), TOI)
    # mui: vom ra-da dinh huong co vanh mau phe, neo, o phong thang dung
    d = np.sqrt((f - 42)**2 + y**2 + ((z - 16.4) * .92)**2); q = (d < 5.4) & (z > 15); put(q, 91); put(q & (f < 41) & (f > 38.6), 19); put(q & (f > 45), 89); put((np.hypot(f - 42, y) < 6.2) & (z > 14) & (z < 17.4), 93)
    put((np.hypot(f - 51, y) < 1) & (z > 16) & (z < 20.2), 93); q = hop(put, p, 24, 34.4, -6.4, 6.4, 13.4, 16.6, .1); r = q & (z > 15.8); put(r, TOI); put(r & (abs(np.mod(f - 24, 2.6) - 1.3) < .95) & (abs(np.mod(y + 6.4, 3.2) - 1.6) < 1.15), 89)
    # bon hop ten lua nghieng tren be xoay, mieng ong toi, dai mau phe
    for x in AF:
        e = x - AF[0]; g, b = f - x, z - AZ - (-e) * .28; u, v = g * np.cos(AT) + b * np.sin(AT), -g * np.sin(AT) + b * np.cos(AT); c = a - AY; put((np.hypot(f - x, c) < 3.6) & (z > 13) & (b < -1.6), 94); put((abs(f - x) < 1.6) & (abs(c) < 4.4) & (b > -5) & (b < 0), 93)
        q = (abs(u) < 5.4) & (abs(c) < 3.7) & (abs(v) < 3.3); put(q, 92); put(q & (v > 2.3), 90); put(q & (abs(u + 2) < 1.1), 19); put(q & (abs(u - 3) < .35), 94); m = q & (u > 4.5); put(m, 90)
        for j in (-1.7, 1.7):
            for k in (-1.5, 1.5): put(m & (np.hypot(c - j, v - k) < 1.2), DEN); put(m & (np.hypot(c - j, v - k) < .6), 201)
        put(q & (u < -4.7) & (abs(c) < 2.6) & (abs(v) < 2.2), TOI)
    # thap chinh: khoi de tam canh, tam ra-da phang to o bon goc, dai buong lai
    X0 = -22.; g = f - X0; r8 = lambda k: np.maximum(np.maximum(abs(g) * k, a), (abs(g) * k + a) * .7071); r1 = r8(.72); R = I(z, [13, 33], [13, 8.4]); q = (r1 < R) & (z > 13) & (z < 33); put(q, 92); put(q & (z < 16), 93); put(q & (z > 32), 90); s = q & (r1 > R - 1.1); go = (abs(g) * .72 + a) * .7071 > r1 - .35
    m = s & go & (z > 18.4) & (z < 28.6); put(m, 94); put(m & (z > 19.6) & (z < 27.4) & (abs(abs(g) * .72 - a) < 5.6), 93); put(m & (abs(z - 23.5) < 2.6) & (abs(abs(g) * .72 - a) < 3.6), 92); put(s & (abs(z - 17) < .5), TOI); put(s & ~go & (a > abs(g) * .72) & (abs(g) < 5) & (z > 19) & (z < 28.4), 93); put(s & ~go & (a > abs(g) * .72) & (abs(g) < 2.2) & (z > 17.6) & (z < 32), 19); put(s & ~go & (g > 0) & (abs(y) < 4) & (z > 20) & (z < 26), 94); put(s & ~go & (g > 0) & (abs(y) < 4) & (z > 20) & (z < 26) & (np.mod(z, 2) < .8), TOI)
    put(s & (z > 29.2) & (z < 31.4) & (g > -4), KINH); put(s & (z > 29.2) & (z < 31.4) & (g > -4) & (np.mod(f * .6 + y * .6 + 60, 2.6) < .7), TOI)
    r2 = r8(.9); R = I(z, [33, 39, 39.2, 41], [6.6, 4.6, 5.4, 5]); q = (r2 < R) & (z > 32.8) & (z < 41); put(q, 91); put(q & (z > 40.2), 90); put(q & (r2 > R - 1) & (abs(z - 36) < 1.3), 94); put(q & (r2 > R - 1) & (abs(z - 40) < .5), 19)
    put(seg(p, None, (X0, 0, 40), (X0, 0, 51), .95), 93); put((abs(z - 45) < .6) & (abs(g) < .9) & (a < 8.4), 92); put((abs(z - 48.4) < .55) & (abs(g) < .8) & (a < 5.2), 92); put((abs(a - 7.6) < .7) & (abs(g) < .8) & (z > 44) & (z < 47.4), TOI)
    for x, u, zz, r in ((-14.4, 8.6, 32.4, 1.9), (-29, 8, 32.4, 1.9)):
        for t in (-1, 1): cau(put, p, x, t * u * .8, zz, r)
    # khoi sau: ong khoi, chao ra-da nghieng nhin ra sau, sung phong khong duoi lai
    q = hop(put, p, -47, -33, -8.6, 8.6, 12, 21, .14); put(q & (z > 20) & (a < 5) & (f > -44) & (f < -36), DEN); m = q & (a > 7 - (z - 12) * .14) & (z > 14.4) & (z < 18.6) & (np.mod(f + 60, 3) < 1.6) & (f < -35) & (f > -45); put(m, TOI); put(q & (abs(f + 34.6) < 1.2) & (a > 5) & (z > 14) & (z < 19), 19)
    A, N = np.array((-41.6, 0, 33.4)), np.array((-.62, 0, .78)); put(seg(p, None, (-40, 0, 20), tuple(A), 1.4), 93); k = (f - A[0]) * N[0] + (z - A[2]) * N[2]; r = np.sqrt((f - A[0] - k * N[0])**2 + y**2 + (z - A[2] - k * N[2])**2); q = (r < 7) & (abs(k - r * r * .045) < .85); put(q, 91); put(q & (r > 5.8), 94); put(q & (r < 1.6), TOI); put(seg(p, None, tuple(A), tuple(A + N * 5), .6), TOI)
    ciws(put, p, -52, 0, 12, -1); put(san & (f < -49) & (abs(a - 6.4) < .5), SANG)
    return C, (f, y), 0.

# ---------------------------------------------------------------- Laser Cruiser cua My
TC, ZC = 27., 13.6                                                                                # tam va san thap laser
LAM = 2                                                                                  # chat lam mat: xanh ngoc
def tam_canh(f, a, x0, x1, hw, vat):
    """khoang cach toi mep khoi hinh hop vat bon goc: am la o trong"""
    return np.maximum(np.maximum(x0 - f, f - x1), np.maximum(a - hw, (np.maximum(x0 - f, f - x1) + a - hw + vat) * .7071))
def laser_cruiser():
    f, y, z = p = grid(51, 51, 15, 0, 48); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # than: man duoi loe ra toi go nuoc, man tren do vao trong (tang hinh), mui dai nhon
    hb = I(f, [-50, -47, -28, 6, 22, 36, 45, 50.4], [11.2, 12.6, 13.8, 14, 12, 7.4, 3, .3]); dk = I(f, [-50, -28.4, -26, 14, 28, 50], [10.4, 10.4, 12.4, 12.4, 13.2, 16.6]); w = hb * I(z, [0, 6.6, 17], [.62, 1, .84]) - np.maximum(f - 32, 0) * np.clip(9 - z, 0, 9) * .036
    q = (a < w) & (z < dk) & (f > -50 + np.clip(z - 6.6, 0, 9) * .16) & (f < 42 + z * .54); put(q, 91); h = q & (a > w - 1.3 - np.clip(f - 14, 0, 14) * .16); put(q & (z < 6.6), 94); put(q & (z < 2.6), DEN); put(q & (z > 2.6) & (z < 4.2), 19)
    san = q & (z > dk - .9) & (a < w - .9); put(san, 56); put(q & (f < -49), 92)
    for k in (-38, -20, -2, 16): put(h & (abs(f - k) < .3) & (z > 6.8), 92)
    for x, r in ((30.4, 2.3), (36, 1.3)): put(h & (z > 5) & (abs(f - x - (z - 9) * .75) < r), 19)    # hai vach cheo mau phe o mui
    put(h & (abs(f - 43.4) < 1.2) & (abs(z - 11.6) < 1), TOI); put((a < w) & (a > w - 1) & (f > 38) & (f < 48.6) & (z > dk - .2) & (z < dk + 1.1), 91)
    # san dap duoi lai: vong tron, chu H, lan can thap
    m = san & (f < -28.6); put(m, 58); d = np.hypot(f + 39, y); put(m & (abs(d - 7) < .85), SANG); put(m & (abs(a - 2.4) < .8) & (abs(f + 39) < 3.2), SANG); put(m & (abs(f + 39) < .8) & (a < 2.6), SANG); put((a < w) & (a > w - 1) & (f < -29) & (f > -49) & (z > dk - .2) & (z < dk + 1.5), 92)
    # thuong tang lien man, vat bon goc, do vao trong
    e = np.clip(z - 11, 0, None); D = tam_canh(f, a, -27.4 + e * .36, 13.6 - e * .3, 11.6 - e * .3, 5); q = (D < 0) & (z > 11) & (z < 23.4); put(q, 91); put(q & (z > 22.5), 89); s = q & (D > -1.1); put(s & (f > 5), 90); put(s & (z < 13), 92); put(s & (abs(z - 17.6) < .35) & (f < 2), 93)
    m = s & (z > 18.4) & (z < 21) & (f > 2.4); put(m, KINH); put(m & (np.mod(f * .7 + y * .8 + 60, 3) < .8), TOI); put(s & (z > 21) & (z < 21.9) & (f > 2.4), 19)                       # dai kinh buong lai
    for x in (-19.6, -13.8): m = s & (abs(f - x) < 2.5) & (z > 14) & (z < 19.6) & (a > 6); put(m, TOI); put(m & (abs(f - x) < 1.8) & (z > 14.7) & (z < 19) & (np.mod(z - 14.7, 2.2) < 1.35), LAM)          # khe tan nhiet
    for x in (-24.4, -6.6): put(s & (abs(f - x) < 1.3) & (z > 13.6) & (z < 17) & (a > 6), 94)
    put(s & (f < -20) & (a < 4.6) & (z > 11.4) & (z < 18.4), 94); put(s & (f < -20) & (a < .4) & (z < 18.4), TOI)                         # cua nha chua truc thang
    # thap ra-da hinh chop, tam ra-da phang bon goc
    X0 = -2.6; g = f - X0; r8 = lambda k: np.maximum(np.maximum(abs(g) * k, a), (abs(g) * k + a) * .7071); r = r8(.86); r = np.maximum(np.maximum(abs(g) * .84, a), (abs(g) * .84 + a) * .64); R = I(z, [23, 36], [9.4, 4.4]); q = (r < R) & (z > 23) & (z < 36); put(q, 91); put(q & (z > 35.1), 89); s = q & (r > R - 1.1); go = (abs(g) * .84 + a) * .64 > r - .4
    m = s & (z > 25.6) & (z < 33.6); e = np.where(abs(g) * .84 > a, a, abs(g) * .84) / R; put(m & go, 92); put(m & ~go & (e < .5), 94); put(m & ~go & (e < .36) & (z > 26.8) & (z < 32.4), 56); put(m & (abs(z - 29.6) < .35) & ~go, 92); put(s & (abs(z - 24.2) < .7), 19)
    put(seg(p, None, (X0, 0, 34), (X0, 0, 40), 1.7, 1), 91); put((abs(z - 38.4) < .7) & (abs(g) < .9) & (a < 6), 92); put((abs(z - 41.4) < .55) & (abs(g) < .8) & (a < 3.4), 92); put(seg(p, None, (X0, 0, 39), (X0, 0, 46.6), .55), 94)
    cau(put, p, 7.2, 0, 24.2, 2)
    # o phong thang dung: cum sau thap va cum truoc dai chi huy
    q = hop(put, p, -21.4, -11.4, -5.4, 5.4, 22.6, 26.4, .16); r = q & (z > 25.6); put(r, TOI); put(r & (abs(abs(f + 16.4) - 2.1) < 1.6) & (abs(a - 2.2) < 1.7), 90); put(q & ~r & (a > 4) & (abs(z - 24.2) < .8) & (abs(f + 16.4) < 3.2), LAM)
    q = hop(put, p, 14.4, 21, -4.4, 4.4, 11, 14.2, .1); r = q & (z > 13.4); put(r, TOI); put(r & (abs(abs(f - 17.7) - 1.55) < 1.15) & (abs(a - 1.9) < 1.5), 90)
    ciws(put, p, -23.6, 0, 22.4, -1)
    for t in (-1, 1): put(seg(p, None, (-21, t * 6, 22.6), (-22.6, t * 6.6, 32.4), .55), 95)
    put((np.hypot(f - TC, y) < 6) & (z > 12) & (z < ZC + .5), 93)
    return C, (f, y), 0.

def thap_laser():
    """thap laser: vo vat canh thap, loi nong toi quan ba vong lam mat, khoi dau vat canh, thau kinh do cung mau tia"""
    f, y, z = p = grid(8, 21, 6.4, ZC, ZC + 9); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - ZC; ZN = ZC + 4.2
    put((np.hypot(f, y) < 5) & (k < 1.4), 94); e = np.clip(k - 1, 0, None); D = tam_canh(f, a, -7.4 + e * .3, 6.6 - e * .7, 5.4 - e * .36, 3.4); q = (D < 0) & (k > 1) & (k < 7.4); put(q, 91); put(q & (k > 6.5), 89); s = q & (D > -1.1); put(s & (k < 2), 93)
    put(s & (a > 2) & (abs(f + 1.6) < 2.6) & (k > 2.4) & (k < 5.2), 19); put(s & (f < -4) & (a < 2) & (k > 2.4) & (k < 5), TOI); put(q & (k > 6.5) & (abs(f + 2.4) < 1.6) & (a < 1.6), 94)
    r = np.hypot(y, z - ZN); put((r < 1.25) & (f > 3) & (f < 19), TOI)
    for x in (6.4, 8.9, 11.4): put((r < 2) & (abs(f - x) < .72), LAM)
    m = np.maximum(np.maximum(a, abs(z - ZN)), (a + abs(z - ZN)) * .78); q = (m < 1.75) & (f > 12.8) & (f < 19); put(q, 91); put(q & (z > ZN + .9), 89); put(q & (abs(f - 15.4) < 1.8) & (a > 1) & (abs(z - ZN) < .6), 94); put((r < 1.2) & (f > 18.4) & (f < 19.6), 201)
    return C, (f, y), ZC

if __name__ == '__main__':
    nn = np.array(json.load(open(sys.argv[1]))['nn']); o = sys.argv[2]; X = sys.argv[3:] or ['aldes', 'alcvn', 'allct', 'alasw', 'alhrn', 'alags', 'uslcr']
    if 'aldes' in X: emit(o, nn, 'aldes', *destroyer()); emit(o, nn, 'aldeswo', *destroyer(0)); emit(o, nn, 'aldestur', *thap_doi())
    if 'allct' in X: emit(o, nn, 'allct', *transport()); emit(o, nn, 'allcttur', *thap_nho())
    if 'alags' in X:
        emit(o, nn, 'alags', *aegis()); m = (AF[0] + 5.4 * np.cos(AT), AY, AZ + 5.4 * np.sin(AT)); print('  FLH alags', ','.join(str(round(6.034 * v)) for v in m))
    if 'uslcr' in X: emit(o, nn, 'uslcr', *laser_cruiser()); emit(o, nn, 'uslcrtur', *thap_laser()); print('  FLH uslcr', ','.join(str(round(6.034 * v)) for v in (19.6, 0, ZC + 4.2)), 'TurretOffset', round(6.034 * TC))
    if 'alasw' in X: emit(o, nn, 'alasw', *osprey_bay())
    if 'alhrn' in X: emit(o, nn, 'alhrn', *hornet())
    if 'alcvn' in X: LB.VOX = BR.VOX = 1.6; emit(o, nn, 'alcvn', *carrier()); emit(o, nn, 'alcvnwo', *carrier(0))        # tau dai 150 don vi: o khoi to hon de khong qua 255
    for n, q in {'aldes phao': (19, 2.5, ZD + 4.8), 'allct sung': (10.4, 0, ZL + 5.1), 'allct ten lua': (5.4, 4.9, ZL + 6.4)}.items(): print('  FLH', n, ','.join(str(round(6.034 * v)) for v in q))
    print('  FLH alcvn phong', round(6.034 * 60), round(-6.034 * 5.4), round(6.034 * (ZS + 1)), 'CIWS', *[(round(6.034 * cf), round(6.034 * k * float(np.interp(cf, *(MT if k > 0 else MP)) + 1.2)), 136) for cf, k in ((62, 1), (-64, -1))]); print('  TurretOffset', round(6.034 * TD), round(6.034 * TL))
