"""Tau rieng cua tung phe (ban 139), dung lai theo ban ve cua chu mod
svmln  Molniya (Russia): tuan duong ham Tesla, bon tru cuon day dong giua tau, cot ra-da luoi; svmlntur thap phao Tesla doi.
svakl  Akula (Russia): tau ngam hai than kep, hai muoi bon nap gieng phong, thap chi huy lech sau; svakm ten lua phong tu gieng.
euprv  Prism Vessel (European Coalition): tau ba than, mach quang hoc chay tu thap ra hai than phu; euprvtur khoi pha le trong bon canh.
pacsh  Cryo Shark (Pacific): tau nua chim dang ca map, vay lung la dai chi huy, khe mang phat lanh, hoc coi Cryo sau vay.
Kich thuoc theo tau cung loai cua Mental Omega (docs/ALLIED_NAVY.md, docs/SOVIET_NAVY.md); khong dung khoi cua game goc hay cua mod nao.
Don vi do la don vi game, f huong ra truoc, y duong la ben trai. In ra FLH.
Chay: python3 tools/make_faction_navy.py <normals.json> <thu_muc_ra> [ten...]
"""
import json, sys
import numpy as np
import make_linebacker as LB
import make_bradley as BR
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_navy import hop, cau
from make_soviet_navy import K1, K2, K3, K4, K5, X1, X2, X3, TOI, DEN, DO, sao, ak, vong

KINH, DONG, DONG2, SU, BAC = 9, 106, 189, 193, 46                                                 # kinh, dong do, dong sang, su cach dien, thep bong
TM, ZM = 33.5, 14.4                                                                                # Molniya: tam va san thap Tesla
BT, BL, BZ = 4., 25., 5.2                                                                         # hai nong Tesla: lech tam, dai, cao so voi san thap
AH = np.arange(12., 45., 6.4)                                                                     # Akula: sau hang nap gieng phong
TP, ZP = 1., 18.                                                                                  # Prism Vessel: tam va san khoi pha le
SF, SY, SZ = 45., 5., 4.6                                                                         # Cryo Shark: mieng ong phong loi
CF, CY, CZ = -12., 3.4, 13.4                                                                      # Cryo Shark: mieng coi

def cuon(put, p, cf, cy, z0, z1, r=2.9):
    """tru cuon Tesla: loi toi, vong day dong tach roi, dia su, qua cau thep"""
    f, y, z = p; d = np.hypot(f - cf, y - cy); put((d < r - .8) & (z > z0) & (z < z1 + 1), TOI); m = (d < r) & (z > z0 + .8) & (z < z1); put(m & (np.mod(z - z0, 2.7) < 1.7), DONG); put(m & (np.mod(z - z0, 2.7) < .9), DONG2)
    put((d < r + .5) & (z > z1) & (z < z1 + 1.6), X3); put(np.sqrt((f - cf)**2 + (y - cy)**2 + (z - z1 - 3.8)**2) < 2.7, BAC)

# ---------------------------------------------------------------- Molniya
def molniya():
    f, y, z = p = grid(63, 72, 18, 0, 60); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    hb = I(f, [-62, -58, -40, -8, 16, 38, 56, 71.4], [10, 12.4, 14.6, 15.6, 15.2, 12, 6.4, .3]); dk = I(f, [-62, -42, -40, 10, 32, 71], [10.8, 10.8, 13, 13, 14, 20]); w = hb * I(z, [0, 7, 13, 20], [.62, .94, 1, 1.06]) - np.maximum(f - 46, 0) * np.clip(12 - z, 0, 12) * .034
    q = (a < w) & (z < dk) & (f > -62 + np.clip(8 - z, 0, 8) * .5) & (f < 56 + z * .78); put(q, K4); put(q & (z < 7), X3); put(q & (z < 2.8), DEN); put(q & (z > 2.8) & (z < 4.4), 19); h = q & (a > w - 1.4 - np.clip(f - 30, 0, 14) * .14); put(h & (abs(z - 7.4) < .5), K2); s = q & (z > dk - .9) & (a < w - 1); put(s, TOI)
    for x in (-50, -30, -12, 6, 22): put(h & (abs(f - x) < .35) & (z > 4.4), K5)
    for x, r in ((43, 2.2), (48.6, 1.3)): put(h & (z > 5) & (abs(f - x - (z - 10) * .62) < r), 19)
    sao(put, h, 57, 12.8, f, z, 3.1); put(h & (abs(f - 64) < 1.2) & (abs(z - 13.4) < 1.1), DEN)
    put((a < w) & (a > w - 1.1) & (f > 38) & (f < 69) & (z > dk - .2) & (z < dk + 1.3), K3); put((np.hypot(f - 61, a - 1.8) < 1.1) & (z > 14) & (z < dk + 1.6), X1)
    # san dap duoi lai
    d = np.hypot(f + 51.4, y); put(s & (f < -42.6), DEN); put(s & (abs(d - 7) < .85), BAC); put(s & (abs(a - 2.2) < .8) & (abs(f + 51.4) < 3), BAC); put(s & (abs(f + 51.4) < .8) & (a < 2.4), BAC); put((a < w) & (a > w - 1) & (f < -43) & (z > dk - .2) & (z < dk + 1.5), X2)
    # thap phao phu nhin ra sau
    q = hop(put, p, -39, -31, -4, 4, 12.6, 17.6, .24, (K1, K2, K3)); put(q & (a > 3) & (abs(z - 15) < 1) & (abs(f + 35) < 2), 19)
    for t in (-1, 1): put(seg(p, None, (-38, t * 1.7, 15.4), (-46, t * 1.7, 16.6), .75), TOI)
    # be may phat, bon tru cuon Tesla, ong dan dong
    q = hop(put, p, -29, -6, -10.6, 10.6, 12.6, 18, .16, (X2, K3, K4)); put(q & (a > 8.6) & (z > 14) & (z < 16.6) & (np.mod(f + 60, 3.2) < 1.6), DEN); put(q & (z > 17.2) & (a > 8) & (abs(f + 17.5) < 9), 19)
    for x in (-23.4, -12.6):
        for t in (-1, 1): cuon(put, p, x, t * 5, 17.6, 34); put(seg(p, None, (x, t * 5, 36.4), (x, 0, 36.4), .8), DONG)
        put(seg(p, None, (x, 0, 17), (x, 0, 36.4), .9), DONG)
    # thuong tang bac thang, dai chi huy, vach do ngang, kinh
    q = hop(put, p, -5, 21, -12, 12, 12.6, 20.4, .1, (TOI, K3, K4)); put(q & (abs(z - 16.4) < .4), K5)
    q = hop(put, p, -3, 18, -9.6, 9.6, 20, 30, .16, (K1, K2, K3)); o = q & ((f > 15.4 - (z - 20) * .16) | (a > 7.6 - (z - 20) * .16)); put(o & (z > 21.6) & (z < 23.2), 19); m = o & (z > 25) & (z < 27.4) & (f > 4); put(m, KINH); put(m & (np.mod(f * .8 + y * .8 + 60, 3) < 1), TOI)
    put((abs(f - 13) < 2.8) & (a < 13) & (a > 7) & (abs(z - 25) < .9), K3)
    # cot ra-da luoi thep: bon chan, thanh giang, tam luoi, xa ngang
    for t in (-1, 1):
        for u in (-1, 1): put(seg(p, None, (4 + u * 3.6, t * 3.6, 29), (4 + u * .9, t * .9, 47), .75), X3)
        for z0, k in ((33.4, 3), (38.6, 2.2), (43.4, 1.5)): put((abs(z - z0) < .7) & (np.maximum(abs(f - 4), a) < k + .7) & (np.maximum(abs(f - 4), a) > k - .7), X3)
    m = (abs(f - 6.4 + (z - 46) * .18) < .9) & (a < 7.4) & (abs(z - 46.6) < 2.8); put(m, X1); put(m & (abs(z - 46.6) > 2), 19); put((abs(z - 52) < .7) & (abs(f - 4) < .8) & (a < 4.4), X2); put(seg(p, None, (4, 0, 46), (4, 0, 58.6), .8), X3)
    d = np.sqrt((f - 11.4)**2 + y**2 + (z - 35)**2); m = (abs(d - 4.4) < .9) & (f + (z - 35) * .3 < 11.6); put(m, X1); put(seg(p, None, (10, 0, 29), (9, 0, 33), 1), X3)
    for t in (-1, 1):
        ak(put, p, -1, t * 12.2, 12.6); ak(put, p, 9.4, t * 12.8, 12.6)
    put((np.hypot(f - TM, y) < 7.4) & (z > 12.6) & (z < ZM + .5), X3)
    return C, (f, y), 0.

def thap_tesla():
    f, y, z = p = grid(11, 29, 8.4, ZM, ZM + 12); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - ZM
    put((np.hypot(f, y) < 6.6) & (k < 1.4), TOI); e = np.clip(k - 1.4, 0, None); w = np.minimum(7 - e * .34, 13.4 - e * .5 - f * .9); q = (f > -9 + e * .3) & (f < 8 - e * .6) & (a < w) & (k > 1) & (k < 9.6); put(q, K3); put(q & (k > 8.7), K1); put(q & (k < 2.4), K4); s = q & (a > w - 1.1); put(s & (f < 1) & (f > -6) & (k > 3.4) & (k < 6), 19); put(q & (f < -7.4 + e * .3) & (a < 3) & (k > 3) & (k < 7), TOI)
    put((np.hypot(f + 2.8, y - 2.6) < 2) & (k > 8) & (k < 10.6), K2); put((np.hypot(f + 2.8, y - 2.6) < 1) & (k > 10) & (k < 11.2), TOI)
    r = np.hypot(a - BT, k - BZ); put((r < 1.5) & (f > 3) & (f < BL - 2), TOI)
    for x in (8.4, 10.9, 13.4): put((r < 2.2) & (abs(f - x) < .85), DONG); put((r < 2.2) & (abs(f - x) < .85) & (k > BZ + 1), DONG2)
    for x in (16.3, 18.9): put((r < 2.35) & (abs(f - x) < .8), SU)
    put(np.sqrt((f - BL + 1.4)**2 + (a - BT)**2 + (k - BZ)**2) < 2.5, BAC)
    return C, (f, y), ZM

# ---------------------------------------------------------------- Akula
def akula():
    f, y, z = p = grid(69, 69, 25, 0, 48); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # hai than tru kep, dau tron, duoi vuot
    CB, RR, HZ = 8.2, 9., 9.4; k = np.where(f > 54, np.sqrt(np.clip(1 - ((f - 54) / 13)**2, 0, 1)), np.where(f < -34, 1 - np.clip((-34 - f) / 30, 0, 1)**1.8 * .72, 1)); km = np.maximum(k, .001); cb = CB * I(f, [-64, -34], [.86, 1]); r = np.hypot(a - cb, z - HZ) / (RR * km)
    q = (r < 1) & (f > -62); s = q & (r > .84); put(q, 58); put(q & (z < 5), 60); lung = (a < cb) & (z < HZ + RR * km * .8) & (z > 3) & (f > -58) & (f < 52); put(lung, 57); put(s & (z > HZ + 3), 56)
    put(s & (abs(z - 10) < .8) & (f > -40) & (f < 52) & (a > cb), 20); put(s & (abs(z - 6.4) < .7) & (np.mod(f + 80, 5) < 2) & (f > -34) & (f < 40) & (a > cb), 61)
    for x in (-36, 4.6, 50): put((s | lung) & (abs(f - x) < .4), 60)
    put(q & (f > 59) & (z > 9.4) & (z < 12) & (np.mod(a, 3.4) < 1.9) & (a < 15), 61)                                              # cua ong phong ngu loi
    # hai muoi bon nap gieng phong, vien mau phe
    top = HZ + np.sqrt(np.clip((RR * km)**2 - (a - cb)**2, 0, None)); top = np.where(a < cb, np.maximum(top, HZ + RR * .8), top); m0 = (q | lung | (z < top + .8)) & (z > top - 1.2) & (z < top + .8)
    g = m0 & (f > AH[0] - 4.6) & (f < AH[-1] + 4.6) & (a > 1.6) & (a < 14.2); put(g, 58); put(g & ((a > 13) | (f < AH[0] - 3.4) | (f > AH[-1] + 3.4)), 19)
    for x in AH:
        for c in (4.6, 10): e = np.maximum(abs(f - x) / 2.5, abs(a - c) / 2.2); put(m0 & (e < 1), 53); put(m0 & (e < .5), 50)
    # thap chi huy lech ve sau tren be thoai
    e = ((f + 14) / 23)**4 + (y / 9.6)**4; put((e < 1) & (z > 14) & (z < 21 - np.clip(e - .3, 0, 1) * 3.4), 57); put((e < 1) & (e > .74) & (z > 17.4) & (z < 19.6), 19)
    t = np.clip((z - 20) / 12, 0, 1); hw = 5.2 - t * 1.4; f1, f0 = 1 - t * 3, -25 + t * 4; u = np.maximum(f - (f1 - 6), 0); v = np.maximum(f0 + 8 - f, 0); q = (a < hw * np.sqrt(np.clip(1 - (u / 6.4)**2, 0, 1)) * (1 - v * .07) + .2) & (f < f1) & (f > f0) & (z > 20) & (z < 32); put(q, 57); put(q & (z > 31), 54); o = q & (a > hw * (1 - v * .07) - 1.2)
    m = q & (z > 28.4) & (z < 30) & (f > f1 - 5); put(m, KINH); put(m & (np.mod(y + 9, 2.4) < .8), 58); put(q & (z > 25) & (z < 27.2) & ((a > hw - 1.6) | (f > f1 - 3)), 19); sao(put, o, -13, 25.2, f, z, 3.6)
    m = (a < 15) & (a > 3) & (abs(f + 6 + a * .2) < 3.4 - a * .12) & (abs(z - 24.2) < .85); put(m, 56); put(m & (a > 11.6), 20)
    for x, c, zz, r_ in ((-6, 1.2, 40, .7), (-10, -1.2, 44, .55), (-13.4, 1, 38, 1), (-17, -.8, 42, .6)): put(seg(p, None, (x, c, 31), (x, c, zz), r_), 55); put((np.hypot(f - x, y - c) < r_ + .4) & (z > zz - 2.4) & (z < zz), 59)
    # canh truoc, canh duoi, vay dung, hai chan vit trong vong
    m = (a > 12) & (a < 23) & (abs(f - 50 + (a - 12) * .24) < 3.6) & (abs(z - 11) < .9); put(m, 56); put(m & (a > 19.6), 20)
    m = (a > 9) & (a < 21.4) & (f < -46 - (a - 9) * .24) & (f > -58) & (abs(z - 9) < 1); put(m, 57); put(m & (a > 18.4), 20)
    zz = z - 13; m = (abs(a - cb) < 1.1) & (zz > 0) & (zz < 15.4) & (f < -44 - zz * .36) & (f > -58 - zz * .06); put(m, 57); put(m & (zz > 11), 20)
    for t in (-1, 1):
        k = np.hypot(y - t * 7.2, z - 9); m = (f > -66.4) & (f < -61) & (k < 5.2) & (k > 3.8); put(m, 53); put(m & (f > -62.6), 20); th = np.arctan2(z - 9, y - t * 7.2); put((abs(f + 64) < .9) & (k < 4) & (np.cos(th * 5) > -.1), 148); put((k < 1.6) & (f > -67.4) & (f < -60), 55)
    return C, (f, y), 0.

def ten_lua_ngam():
    """ten lua hanh trinh phong tu gieng: than thon, dau do, bon canh duoi; goc o duoi"""
    f, y, z = p = grid(2, 30, 6, -6, 6.2); C = np.zeros(f.shape, np.uint8); put = painter(C); r = np.hypot(y, z); R = I(f, [0, 1, 20, 25, 29], [1.9, 2.5, 2.5, 1.8, .3]); q = (r < R) & (f > 0) & (f < 29); put(q, 59); put(q & (f > 21), DO); put(q & (abs(f - 18.6) < .9), DEN); put(q & (abs(f - 9) < 1.4), 19); put(q & (f < 1.4), DEN)
    m = (f > 0) & (f < 6.4 - r * .5) & (r < 5.6) & (np.minimum(abs(y), abs(z)) < .6); put(m & (r > 2.2), X3); m = (f > 11) & (f < 14.4 - r * .3) & (abs(y) < 5) & (abs(z) < .6); put(m & (r > 2.2), X3)
    return C, (f, y), -6.

# ---------------------------------------------------------------- Prism Vessel
def prism_vessel():
    f, y, z = p = grid(48, 50, 33, 0, 36); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # hai than phu: mui kim xuyen song, be tong hop vat
    c = a - 25.4; hw = 4.9 * I(f, [-40, -36, 8, 28, 41], [.86, 1, 1, .62, .06]); t = I(f, [-40, 10, 41], [11.6, 11, 7.4]); ww = hw * I(z, [0, 5, 9, 12], [.3, 1, .9, .6]); q = (abs(c) < ww) & (z > np.clip(f - 22, 0, 30) * .2) & (z < t) & (f > -40) & (f < 41); put(q, 91); put(q & (z < 4.4), 94); put(q & (z < 2.2), DEN); o = q & (z > t - .9); put(o, 89); s = q & (abs(c) > ww - 1.1); put(s & (abs(z - 6.4) < .9) & (f < 26), 19); put(q & (f < -38.6), 93); k = np.hypot(c, z - 6.4); put(q & (f < -38.6) & (k < 3), TOI); put(q & (f < -38.6) & (k < 1.6), 2)
    put(o & (abs(c) < 1.2) & (f > -6) & (f < 27), TOI); put(o & (abs(c) < .85) & (f > -5) & (f < 26), KINH); put(o & (abs(c) < 2.2) & (abs(abs(f + 28) - 3.4) < 2.4), 93)
    # canh noi quat xuoi, thap dan ra ngoai, mach quang hoc zich zac
    zc = I(a, [7, 25], [14.4, 9]); f0 = I(a, [7, 13, 24], [-24, -17, -16]); f1 = I(a, [7, 13, 24], [16, 7, 4]); q = (a > 6) & (a < 25) & (f > f0) & (f < f1) & (abs(z - zc) < 1.9); put(q, 92); o = q & (z > zc + .9); put(o, 90); put(q & ((f < f0 + 2) | (f > f1 - 2)), 19)
    fc = I(a, [7, 13, 17, 25], [1, 1, -5, -5]); put(o & (abs(f - fc) < 1.7), TOI); put(o & (abs(f - fc) < 1.1), KINH)
    # than chinh: mui dai nhon, lung go cao dan ve sau
    hb = I(f, [-44, -38, -14, 8, 26, 49.4], [8.6, 9.8, 10.6, 9.6, 6.8, .5]); t = I(f, [-44, -20, 4, 20, 49], [16, 18, 16.4, 14.6, 9.4]); w = hb * I(z, [1, 7, 12, 19], [.4, .92, 1, .72]); q = (a < w) & (z > 1 + np.clip(f - 14, 0, 40) * .17) & (z < t - np.maximum(a - hb * .5, 0) * .5) & (f > -44) & (f < 49.4); put(q, 91); put(q & (z < 6), 94); put(q & (z < 3), DEN); s = q & (a > w - 1.1); tp = q & (z > t - np.maximum(a - hb * .5, 0) * .5 - .9); put(tp, 89); put(s & (abs(z - 9.4) < .8) & (f < 40), 19); put(tp & (a < 1.8) & (f > 23) & (f < 46), 19); put(s & (abs(f - 36) < 2) & (abs(z - 8) < .6), TOI)
    # buong lai mui, kinh lat, khoi may sau, cua hut
    e = ((f - 18) / 7.6)**2 + (y / 4.8)**2 + ((z - 14) / 4)**2; m = (e < 1) & (z > 13); put(m, 90); put(m & (f > 17.4) & (z > 14.4), KINH); put(m & (f > 17.4) & (z > 14.4) & ((abs(a - 1.9) < .45) | (abs(f - 18) < .5)), TOI)
    q = hop(put, p, -40, -13, -7, 7, 15, 22, .42, (89, 91, 92)); m = q & (f > -17.6 - (z - 15) * .42) & (z > 16.4) & (z < 20.6) & (a < 4.6); put(m, KINH); put(m & (abs(a - 1.6) < .45), TOI); put(q & (z > 21.2) & (abs(f + 28) < 3.4) & (a < 2.4), 94); put(q & (a > 3.6) & (abs(z - 18) < 1.2) & (abs(f + 27) < 6), 94)
    for s_ in (-1, 1):
        zz = z - 16; m = (abs(y - s_ * (6.6 + zz * .34)) < .9) & (zz > 0) & (zz < 13) & (f < -27 - zz * .62) & (f > -42.4 - zz * .24); put(m, 90); put(m & (zz > 9.6), 19)
        k = np.hypot(y - s_ * 5, z - 10); m = (k < 3.2) & (f > -47.4) & (f < -42); put(m, X3); put(m & (k < 2) & (f < -46), KINH)
    put((np.hypot(f - TP, y) < 8) & (z > 14) & (z < ZP - .6), 93); put((abs(np.hypot(f - TP, y) - 7) < .8) & (z > 14) & (z < ZP + .2), 90)
    return C, (f, y), 0.

def pha_le():
    """khoi pha le lo lung giua bon canh hut sang"""
    f, y, z = p = grid(8, 8, 8, ZP, ZP + 16); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - ZP; d = np.hypot(f, y); put((d < 5.8) & (k < 1.8), 93); put((d < 5.8) & (d > 4.6) & (k > .8) & (k < 1.8), 90); put((d < 2) & (k < 4), TOI)
    for u in range(4):
        t = np.pi / 4 + u * np.pi / 2; g, v = f * np.cos(t) + y * np.sin(t), -f * np.sin(t) + y * np.cos(t); R = np.hypot(g, k - 8.2); m = (g > 0) & (abs(R - 6.9) < .8) & (abs(v) < 1.5) & (((k > 1.4) & (k < 7)) | ((k > 11.4) & (k < 13.4))); put(m, 91); put(m & (abs(v) < .6), 94)
    e = (abs(f) + abs(y) + abs(k - 8.2) * .72 + np.maximum(np.maximum(abs(f), abs(y)), abs(k - 8.2) * .8)); m = e < 8.6; put(m, KINH); put(m & (abs(k - 8.2) < .5), 2); put(m & (k < 6.6), 2); put(m & (e < 5), 2)
    return C, (f, y), ZP

# ---------------------------------------------------------------- Cryo Shark
def cryo_shark():
    f, y, z = p = grid(54, 54, 22, 0, 40); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    hb = I(f, [-50, -40, -22, 6, 24, 40, 53.4], [4, 7.4, 10.4, 11, 9.6, 5.8, .5]); t = I(f, [-50, -36, -4, 22, 53], [11, 13, 14, 13, 8.4]); b = I(f, [-50, -30, 26, 53], [4, .4, .6, 6]); m_ = 7.4
    w = hb * np.where(z > m_, 1 - np.clip((z - m_) / 7.4, 0, 1)**1.7 * .62, 1 - np.clip((m_ - z) / 8, 0, 1)**2 * .66); q = (a < w) & (z > b) & (z < t) & (f > -50) & (f < 53.4); put(q, 91); put(q & (z < m_ - .8), 93); put(q & (z < 2.4), DEN); s = q & (a > w - 1.5); put(s & (abs(z - m_) < .8), 19); tp = q & (z > t - 1) ; put(tp, 94)
    m = tp & (a < 3) & (f > 16) & (f < 44); put(m, 93); put(s & (z > m_ + .9) & (z < t - 1), 89)
    for x in (18, 22.2, 26.4, 30.6, 34.8): u = f - x + (z - 10) * .55; m = s & (z > m_ + 1.2) & (z < 12.4) & (abs(u) < 1.5); put(m, TOI); put(m & (abs(u) < 1), KINH)      # khe mang phat lanh
    put(s & (abs(f - 9 - (z - 9) * .9) < 2.1) & (z > m_ + .6), 19)
    for x in (-6, -30, 42): put(s & (abs(f - x) < .35) & (z > 2.4) & (z < m_ - .8), 95)
    # hai ong phong loi duoi mui, lo phu
    k = np.hypot(a - SY, z - SZ); put((k < 2.5) & (f > 25) & (f < SF), 94); put((k < 2.5) & (f > SF - 1.4) & (f < SF), 91); put((k < 1.5) & (f > SF - 1) & (f < SF + .2), DEN)
    # vay lung la dai chi huy
    e = np.clip(z - 13, 0, None); f1, f0 = 17 - e * 1.24, -8 - np.clip(e - 7, 0, 20) * .16; hw = np.where(e < 7.4, 5 - e * .32, 2.6 - (e - 7.4) * .1); u = np.clip((f - f0) / np.maximum(f1 - f0, .1), 0, 1); q = (a < hw * np.clip(1.5 - u * 1.3, .22, 1)) & (f > f0) & (f < f1) & (z > 13) & (e < 21); put(q, 91); put(q & (e < 1.4), 93); o = (a > hw * np.clip(1.5 - u * 1.3, .22, 1) - 1.1) | (f > f1 - 1.6)
    m = q & o & (e > 4) & (e < 6.4) & (f > .6); put(m, KINH); put(m & (np.mod(f + 60, 3.2) < .9), TOI); put(q & (e > 9) & (f < f0 + 3.4), 94); put(q & (e > 15.4), 19)
    # hoc coi: thanh hoc, hai binh lanh phat sang nam doc, hai nong coi ngan huong truoc
    g = np.maximum(abs(f + 22) / 11.4, a / 7.4); put((g < 1) & (z > 9) & (z < 15.4), 93); put((g < 1) & (z > 14.6) & (z < 15.4), 90); C[(g < .82) & (z > 11.4)] = 0; put((g < .82) & (z > 10) & (z < 11.4), DEN)
    k = np.hypot(a - 3.2, z - 13.4); m = (k < 2.3) & (f > -30.4) & (f < -17); put(m, KINH); put(m & ((f > -18.4) | (f < -29) | (abs(f + 23.7) < .8)), 92); put(m & (z > 15) & (abs(abs(f + 23.7) - 3) < 1.4), 2)
    for s_ in (-1, 1): put(seg(p, None, (-17, s_ * CY, 12), (CF, s_ * CY, 17), 1.5), X3); put(seg(p, None, (CF - 1, s_ * CY, 16), (CF, s_ * CY, 17), 1.7), 90)
    # canh giua, canh duoi, vay chu V, hai chan vit trong vong
    m = (a > 7) & (a < 17) & (abs(f - 2 + (a - 7) * .7) < 4 - (a - 7) * .2) & (abs(z - 5.4) < .85); put(m, 91); put(m & (a > 14), 19)
    m = (a > 4) & (a < 19) & (f < -34 - (a - 4) * .52) & (f > -47 - (a - 4) * .14) & (abs(z - 7) < .9); put(m, 91); put(m & (a > 16), 19)
    zz = z - 11; m = (abs(a - 4 - zz * .4) < .9) & (zz > 0) & (zz < 12.4) & (f < -36 - zz * .5) & (f > -48 - zz * .2); put(m, 91); put(m & (zz > 9), 19)
    for s_ in (-1, 1): k = np.hypot(y - s_ * 6.2, z - 7.4); m = (f > -53) & (f < -48) & (k < 4) & (k > 2.7); put(m, 92); put(m & (f > -49.4), 19); th = np.arctan2(z - 7.4, y - s_ * 6.2); put((abs(f + 50.6) < .8) & (k < 2.9) & (np.cos(th * 4) > -.1), X1); put((k < 1.2) & (f > -53.4) & (f < -46), X3)
    return C, (f, y), 0.

DS = {'svmln': molniya, 'svmlntur': thap_tesla, 'svakl': akula, 'svakm': ten_lua_ngam, 'euprv': prism_vessel, 'euprvtur': pha_le, 'pacsh': cryo_shark}
FL = {'svmln phao': (BL + 1, BT, ZM + BZ), 'svakl gieng': (AH[-1], 4.6, 18.6), 'svakl loi': (66, 8.2, 9.4), 'euprv': (4.4, 0, ZP + 8.2), 'pacsh loi': (SF, SY, SZ), 'pacsh coi': (CF, CY, CZ + 3.6)}
VX = {'svmln': 1.75, 'svmlntur': 1.75, 'svakl': 1.75}                                                 # tau dai: mot truc toi da 255 o, giam mat do
F = lambda v: [round(6.034 * float(x)) for x in v]

if __name__ == '__main__':
    nn = np.array(json.load(open(sys.argv[1]))['nn'])
    v0 = LB.VOX
    for n in sys.argv[3:] or DS:
        LB.VOX = BR.VOX = VX.get(n, v0); emit(sys.argv[2], nn, n, *DS[n]())
    for n, v in FL.items(): print('  FLH', n, ','.join(map(str, F(v))))
    print('  TurretOffset svmln', round(6.034 * TM), 'euprv', round(6.034 * TP))
