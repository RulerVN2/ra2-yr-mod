"""Hai may bay cuong kich dung moi, thay hinh goc cua game: euitr Intruder (European Coalition), pabeg Black Eagle (Pacific Coalition). Khong dung khoi cua game goc hay cua mod nao.
Intruder: giu bong dang may bay cat canh ngan cua ban goc: canh vai cup xuong, cua hut lon hai ben, bon voi phun xoay, mot duoi dung.
Black Eagle: giu mau den cua ban goc, lam thanh tiem kich hai dong co: canh xuoi rong, hai duoi dung, hai qua ten lua Cryo to dau xanh bang duoi canh.
Co theo Harrier 79 x 52 x 16 va Black Eagle 81 x 73 x 14 cua Mental Omega. Don vi do la don vi game, f huong ra truoc. In ra FLH.
Chay: python3 tools/make_allied_jets.py <normals.json> <thu_muc_ra> [ten...], roi to lai bang tools/blender/to_khoi.py
"""
import json, sys
import numpy as np
import make_linebacker as LB
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_f22 import poly

DEN, TOI, KINH, SANG = 60, 57, 9, 38

def than(p, F, W, T, B, e=2.4):
    """than tron vat: nua rong W, len tren T, xuong duoi B quanh truc cao zc"""
    f, y, z = p; w = np.maximum(I(f, F, W), .01); t = np.clip(abs(y) / w, 0, 1); k = (1 - t**e)**(1 / e); return (abs(y) < w) & (z < I(f, F, T) * 1 + 0) & (z - I(f, F, [(a + b) / 2 for a, b in zip(T, B)]) < k * (I(f, F, T) - I(f, F, B)) / 2) & (I(f, F, [(a + b) / 2 for a, b in zip(T, B)]) - z < k * (I(f, F, T) - I(f, F, B)) / 2)

def tenlua(put, p, y0, z0, f1, L, r, than_, mui, canh=1.8):
    """ten lua treo: mui thon, bon canh duoi"""
    f, y, z = p; d = np.hypot(abs(y) - y0, z - z0); g = (f < f1) & (f > f1 - L) & (d < r * I(f, [f1 - L, f1 - L * .3, f1], [1, 1, .15])); put(g, than_); put(g & (f > f1 - L * .34), mui); put(g & (f < f1 - L + 1.2), TOI)
    k = (f < f1 - L + 3.4) & (f > f1 - L) & (((abs(abs(y) - y0) < .45) & (abs(z - z0) < canh)) | ((abs(z - z0) < .45) & (abs(abs(y) - y0) < canh))); put(k & ~g, TOI)

def intruder():
    f, y, z = p = grid(39, 40, 27, 0, 23); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); v1, v2, v3, v4 = 91, 92, 94, 89
    loang = np.sin(f * .24 + .6) + np.sin(a * .34 - f * .13 + 1.2) + .5 * np.sin(a * .6 + f * .2) > .62
    # canh vai xuoi, cup xuong dau canh
    zc = 12.2 - a * .16; w = poly(f, a, [(13, 4), (-3, 24.4), (-7.4, 26), (-11.6, 26), (-11, 4)]) & (abs(z - zc) < I(a, [4, 26], [1.25, .75])); le = 13 - (a - 4) * .784; te = I(a, [4, 26], [-11, -11.6])
    put(w, v2); put(w & loang, v3); put(w & (f > le - 1.5), v1); put(w & (f < te + 3), v1); put(w & (abs(f - te - 3.3) < .45), TOI); put(w & (a > 20.4) & (a < 24.4), 19); put(w & (abs(a - 13) < .4) & (f < te + 3), TOI)
    # canh duoi cup xuong
    s = poly(f, a, [(-23.4, 2), (-31, 12.4), (-35.4, 13), (-35, 2)]) & (abs(z - 11.6 + a * .16) < .75); put(s, v2); put(s & (f > -23.4 - (a - 2) * .73 - 1.2), v1); put(s & (a > 9.6), 19)
    # than va song lung
    F = [-36, -30, -18, -6, 6, 16, 24, 32, 38.6]; q = than(p, F, [2, 2.9, 3.6, 4.6, 5, 4.4, 3.6, 2.4, .5], [13.6, 14, 14.4, 15, 15.4, 15.8, 14.4, 12.2, 10], [10.6, 9.4, 7.4, 5.6, 5.2, 5.4, 5.8, 7, 8.8]); put(q, v2); put(q & loang & (z > 9), v3); put(q & (z < 8), v4); put(q & (f > 34.4), v3); put(q & (abs(f - 34.2) < .4), TOI)
    for x in (-24, -13): put(q & (abs(f - x) < .35), TOI)
    put(q & (a < .8) & (z > 13) & (f < 6), v1)
    # hai cua hut to hai ben, mieng ban nguyet toi
    e = (f < 17 - abs(z - 10.4) * .24) & (f > -10) & (a < I(f, [-10, 2, 17], [4.6, 7.6, 8])) & (a > 2) & (((z - 10.4) / I(f, [-10, 4, 17], [3, 4.4, 4.6]))**2 + ((a - 3) / I(f, [-10, 2, 17], [2, 4.7, 5]))**2 < 1); put(e, v2); put(e & (z < 7.8), v4); m = e & (f > 14.6 - abs(z - 10.4) * .24); put(m, v4); put(m & (((z - 10.4) / 3.7)**2 + ((a - 3.4) / 3.7)**2 < 1) & (a > 3.8), DEN)
    put(e & (abs(f - 3) < .4), TOI); put(e & (a > 6) & (f > 5) & (f < 11) & (abs(z - 10.4) < 1.6), 19)
    # bon voi phun xoay
    for x, r in ((-1.6, 1.9), (-11.4, 1.8)): k = (np.hypot(f - x, z - 8.4) < r) & (a < I(f, [-14, 0], [6.4, 8.6])) & (a > 3); put(k, TOI); put(k & (np.hypot(f - x, z - 8.4) < r * .55), 50)
    # buong lai mot nguoi
    k = (((f - 21.6) / 6.8)**2 + (a / 2.7)**2 + ((z - 13.4) / 4.2)**2 < 1) & (z > 12.8); put(k, 58); put(k & (z > 15.8) & (a < 1.7) & (f > 18), KINH); put(k & (abs(f - 24.6) < .55), v3); put(k & (abs(f - 19) < .5), v3); put(k & (z < 13.8), v3)
    # duoi dung, dai mau phe
    h = z - 13.4; k = (a < I(h, [0, 9], [.95, .6])) & poly(f, h, [(-20.6, -.6), (-30.4, 9), (-35.4, 9), (-34.4, -.6)]); put(k, v2); put(k & (h > 4.6) & (h < 7.8), 19); put(k & (f < -32.6 - h * .1), v3); put((a < .7) & (abs(z - 23 + 1.2) < .6) & (f < -31) & (f > -37), v1)
    put(seg(p, None, (-35, 0, 12), (-38.4, 0, 12), 1.2), TOI)
    # gia treo: hai ten lua moi ben, thung dau phu
    for y0, zz, f1, L in ((10.6, 7.6, 11, 15), (17.4, 6.8, 5.6, 14)): put((abs(a - y0) < .55) & (z > zz) & (z < 12.2 - y0 * .16) & (f < f1 - 6) & (f > f1 - 12), TOI); tenlua(put, p, y0, zz, f1, L, 1.35, 90, 57)
    return C, (f, y), 0., (11, 10.6, 7.6)

def black_eagle():
    f, y, z = p = grid(41, 41, 35, 0, 22); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); v0, v1, v2, v3 = 51, 54, 57, 59
    loang = np.sin(f * .2 + 1.1) + np.sin(a * .27 + f * .11 + .4) > .7
    # canh xuoi rong, dau canh vat
    w = poly(f, a, [(13, 5), (-10.6, 31), (-14, 33.4), (-19.4, 33.4), (-17.4, 5)]) & (abs(z - 9.8) < I(a, [5, 33], [1.35, .75])); le = 13 - (a - 5) * .908; te = I(a, [5, 33.4], [-17.4, -19.4])
    put(w, v2); put(w & loang, v1); put(w & (f > le - 1.7), v0); put(w & (f < te + 3), v1); put(w & (abs(f - te - 3.4) < .45), DEN); put(w & (a > 27.6) & (a < 31.6), 19); put(w & (abs(a - 17) < .4) & (f < te + 3.4), DEN)
    # tam noi goc canh toi buong lai
    s = poly(f, a, [(25, 2), (15, 5), (6, 12), (6, 2)]) & (abs(z - 10.4) < .85); put(s, v1); put(s & (a > I(f, [6, 15, 25], [12, 5, 2]) - 1.3), v0)
    # canh duoi ngang
    s = poly(f, a, [(-25, 6), (-33.6, 17.4), (-39.4, 18.2), (-38, 6)]) & (abs(z - 9) < .75); put(s, v2); put(s & (f > -25 - (a - 6) * .754 - 1.3), v0); put(s & (a > 14.4), 19)
    # hai hop dong co vuong, cua hut nghieng
    e = (f < 13 - (z - 9) * .5) & (f > -33) & (a > 1) & (a < I(f, [-33, -10, 13], [6.8, 8, 7.6])) & (z > I(f, [-33, -8, 13], [6.4, 4.6, 5])) & (z < I(f, [-33, 0, 13], [12, 13, 12.6])); put(e, v2); put(e & loang, v1); put(e & (z < 6.8), v3); m = f > 12 - (z - 9) * .5; put(e & m, v0); put(e & m & (a > 3.4) & (a < 7) & (z > 5.8) & (z < 11.8), DEN)
    for x in (-24, -8, 4): put(e & (abs(f - x) < .35), DEN)
    put(e & (a > I(f, [-33, -10, 13], [6.8, 8, 7.6]) - 1) & (f > 3) & (f < 9.6) & (z > 7) & (z < 10), 19)
    # than giua, mui nhon
    F = [-34, -20, 0, 12, 20, 28, 35, 40.6]; q = than(p, F, [1.8, 2.6, 3.6, 4.4, 4.2, 3.2, 1.9, .4], [12, 14, 15, 15.4, 15, 12.8, 10.8, 9.2], [8, 8, 7, 5.8, 5.6, 6, 6.8, 8.4]); put(q, v2); put(q & loang, v1); put(q & (z < 7), v3); put(q & (f > 36), v0); put(q & (abs(f - 35.6) < .4), DEN); put(q & (z > 11.4) & (a < 1) & (f < 8), v0)
    # vach bang doc song lung va hai ben mui: dau hieu cua doi Cryo
    put(q & (f > 24.6) & (f < 27.4) & (a > 1.6), 19); put(e & (z > I(f, [-33, 0, 13], [12, 13, 12.6]) - .9) & (abs(a - 4.6) < .8) & (f > -20) & (f < 2), KINH)
    # ong xa
    r = np.hypot(a - 4.2, z - 9.2); n = (f < -32) & (f > -37.6) & (r < I(f, [-37.6, -32], [2.4, 3.2])); put(n, TOI); put(n & (abs(f + 34.6) < .4), 49); put(n & (f < -36.8) & (r < 1.7), 188)
    # hai duoi dung nghieng nhe
    h = z - 11.6; k = (abs(a - 7.4 - h * .12) < I(h, [0, 10], [.85, .6])) & poly(f, h, [(-17.4, -.6), (-28, 9.8), (-34, 9.8), (-33, -.6)]); put(k, v1); put(k & (h > 5.4) & (h < 8.6), 19); put(k & (f < -31 - h * .1), v2)
    # buong lai hai nguoi
    k = (((f - 20.4) / 8)**2 + (a / 2.9)**2 + ((z - 13.6) / 4.4)**2 < 1) & (z > 13); put(k, 58); put(k & (z > 16) & (a < 1.7) & (f > 16.4), KINH); put(k & (abs(f - 24.4) < .55), v2); put(k & (abs(f - 19.6) < .55), v2); put(k & (z < 14), v2)
    # hai ten lua Cryo: than xam nhat, vach mau phe, dau xanh bang; ten lua nho dau canh
    put((abs(a - 14.4) < .6) & (z > 7) & (z < 9.4) & (f < 2) & (f > -8), DEN); tenlua(put, p, 14.4, 5.8, 9, 23, 2.1, 49, KINH, 3.4); d = np.hypot(a - 14.4, z - 5.8); put((d < 2.3) & (abs(f + .4) < .8), 19); put((d < 2.3) & (abs(f + 6) < .6), KINH)
    put((abs(a - 22.4) < .5) & (z > 7) & (z < 9.4) & (f < -6) & (f > -12), DEN); tenlua(put, p, 22.4, 6.4, -1.6, 14, 1.2, 49, TOI, 2)
    return C, (f, y), 0., (9, 14.4, 5.8)

def cryo_missile():
    """ten lua Cryo khi bay"""
    f, y, z = p = grid(12, 12, 5, -4, 4.1); C = np.zeros(f.shape, np.uint8); put = painter(C); tenlua(put, (f, y + 0, z), 0, 0, 11, 22, 2.1, 49, KINH, 3.4); d = np.hypot(y, z); put((d < 2.3) & (abs(f - 1.6) < .8), 19); put((d < 2.3) & (abs(f + 4) < .7), KINH); return C, (f, y), -4.

if __name__ == '__main__':
    nn = np.array(json.load(open(sys.argv[1]))['nn']); o = sys.argv[2]; X = sys.argv[3:] or ['euitr', 'pabeg', 'pacrm']
    for n, g in (('euitr', intruder), ('pabeg', black_eagle)):
        if n in X: C, fy, z0, m = g(); emit(o, nn, n, C, fy, z0); print('  FLH', n, ','.join(str(round(6.034 * v)) for v in m))
    if 'pacrm' in X: emit(o, nn, 'pacrm', *cryo_missile())
