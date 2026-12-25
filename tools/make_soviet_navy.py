"""Hai quan Lien Xo (ban 135), tac tu dau; dang theo tau cung loai cua game goc, chi tiet theo tau that cua Nga
svsub  Typhoon Attack Sub: than doi det, hai hang nap ong phong truoc thap, thap chi huy bac thang, hai chan vit trong vong.
svhyd  Sea Scorpion: xuong cao toc ba than, hai phao ben dang rong bang tay do (rong 50 nhu Seawolf cua Mental Omega), buong lai kinh vat, thap phao flak doi xoay duoc (svhydtur).
svdrd  Dreadnought (lam lai ban 136): than rong co dai giap, hai ten lua co lon tren gia nghieng, thap chi huy nhu phao dai, ong ten lua du tru doc hai man, ong khoi lon, ra-da dia; ban wo la khi ten lua da phong.
svdms  ten lua cua Dreadnought, cung khoi voi qua nam tren gia.
svtrs  Armored Transport: tau dem khi, khoang hang dai, sau quat nang hai ben, cua do bo, ba quat day.
ltprn  Piranha (ban 138, chi cua Latin): xuong phong loi theo mau cua chu mod, hai ong phong loi lo thien, buong lai ho co khung ong, mieng ca rang trang mau phe o mui.
Kich thuoc theo tau cung loai cua Mental Omega (docs/SOVIET_NAVY.md); khong dung khoi cua game goc hay cua mod nao.
Don vi do la don vi game, f huong ra truoc, y duong la ben trai. In ra FLH.
Chay: python3 tools/make_soviet_navy.py <normals.json> <thu_muc_ra> [ten...]
"""
import json, sys
import numpy as np
import make_linebacker as LB, make_bradley as BR
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_navy import hop, cau

K1, K2, K3, K4, K5 = 70, 72, 73, 74, 76                                                            # kaki cua phe Xo Viet, sang den toi
X1, X2, X3, TOI, DEN = 50, 53, 55, 57, 60                                                          # xam vo tau, san, khe
KINH, DO, DONG = 9, 201, 148
TF, ZF = -8., 14.                                                                                  # thap phao Sea Scorpion

def sao(put, h, cf, cz, f, z, R):
    """sao do phang tren mat hong"""
    u, v = f - cf, z - cz; t = np.arctan2(u, v); r = np.hypot(u, v); put(h & (r < np.minimum(R * .42 / np.maximum(np.cos((t + np.pi / 5) % (2 * np.pi / 5) - np.pi / 5), .3) * 1.12, R)), DO)
def vong(put, p, f0, f1, cy, cz, R, mau, day=1.6):
    """vong quat: ong rong nam doc than, vach mau phe quanh giua"""
    f, y, z = p; k = np.hypot(y - cy, z - cz); m = (f > f0) & (f < f1) & (k < R) & (k > R - day); put(m, mau); c = (f0 + f1) / 2; put(m & (abs(f - c) < (f1 - f0) * .16), 19); put(m & (f > f1 - 1), K1); return k
def ak(put, p, cf, cy, z0):
    """thap AK-630: tru tron thap, dau vom, cum nong ngan"""
    f, y, z = p; d = np.hypot(f - cf, y - cy); put((d < 2.6) & (z > z0) & (z < z0 + 1.4), TOI); put((d < 2.2) & (z > z0 + 1) & (z < z0 + 5.4 - d * .5), K1); put(seg(p, None, (cf + (1 if cf > -40 else -1), cy, z0 + 3.4), (cf + (4.6 if cf > -40 else -4.6), cy, z0 + 3.8), .7), DEN)

# ---------------------------------------------------------------- tau ngam
def tau_ngam():
    f, y, z = p = grid(49, 49, 17, 0, 40); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    k = np.where(f > 28, np.sqrt(np.clip(1 - (np.maximum(f - 28, 0) / 20.4)**2.3, 0, 1)), np.where(f < -18, 1 - np.clip((-18 - f) / 28.5, 0, 1)**1.7 * .72, 1)); kz = np.maximum(k, .001)**.8; cz = 8.2 + (1 - k) * .8
    r = (a / np.maximum(11.4 * k, .01))**2.8 + (abs(z - cz) / np.maximum(8.4 * kz, .01))**2.6; q = (r < 1) & (f > -46.4); s = q & (r > .72); put(q, 58); put(q & (z < 4.6), 60); d = q & (z > cz + 6.6 * kz) & (a < 7.8 * k); put(d, 57)
    put(s & (abs(z - 10.8) < .8) & (f > -30) & (f < 34) & (a > 7), 20)                           # vach mau phe chay doc hong
    put(s & (abs(z - 6.6) < .7) & (np.mod(f + 60, 4.4) < 1.8) & (f > -26) & (f < 26) & (a > 7), 61); put(s & (abs(z - 13.6) < .4) & (a > 6), 55)
    for x in (-34, 31): put(s & (abs(f - x) < .4), 60)
    for x in np.arange(10.5, 34, 5.4):                                                              # hai hang nap ong phong
        for c in (-3.9, 3.9):
            m = q | ((abs(f - x) < 2.6) & (abs(y - c) < 3.2) & (z > 14) & (z < 17.2) & (z < cz + 8.4 * kz + .5)); e = np.maximum(abs(f - x) / 2.3, abs(y - c) / 2.9); m = m & (e < 1.12) & (z > cz + 5.8 * kz); put(m, 60); put(m & (e < .84), 54); put(m & (e < .84) & (abs(y - c) > 1.9) & (a > 4), 21)
    put(q & (f > 40) & (z > 9) & (z < 12) & (np.mod(a + .4, 3) < 1.7) & (a < 7), 61)                # cua ong phong ngu loi
    # thap chi huy: be thoai, than vat, kinh truoc, sao, cot kinh ngam
    e = ((f + 9) / 17.5)**4 + (y / 8)**4; put((e < 1) & (z > 12) & (z < 18 - np.clip(e - .4, 0, 1) * 3), 57)
    t = np.clip((z - 17) / 11.6, 0, 1); hw = 4.8 - t * 1.4; f1, f0 = 4 - t * 4, -19 + t * 3; u = np.maximum(f - (f1 - 4), 0); q = (a < hw * np.sqrt(np.clip(1 - (u / 4.4)**2, 0, 1)) + .3) & (f < f1) & (f > f0) & (z > 17) & (z < 28.6); put(q, 57); put(q & (z > 27.7), 55); put(q & (z < 19), 59)
    g = q & (z > 25) & (z < 26.4) & (f > f1 - 2.6); put(g, KINH); put(g & (np.mod(y + 9, 2.2) < .7), 58); put(q & (z > 26.6) & (z < 27.8) & (a > hw - 1.2), 20); sao(put, q & (a > hw - 1.1), -9, 22.4, f, z, 3.2)
    q = (a < 13) & (a > 3) & (abs(f + 4 + a * .22) < 3 - a * .12) & (abs(z - 21) < .8); put(q, 56); put(q & (a > 9.4), 20)
    for x, w, h, r in ((-4, 1.2, 36.6, .55), (-7.4, -1.2, 34, .7), (-11, .8, 37.4, .5), (-14, -.6, 32, .9)): put(seg(p, None, (x, w, 28), (x, w, h), r), 55); put((np.hypot(f - x, y - w) < r + .25) & (z > h - 1.8) & (z < h), 59)
    put((abs(z - 33.4) < .8) & (abs(f + 7.4) < .7) & (abs(y + 1.2) < 2.6), 52)
    # duoi: canh dung, canh ngang, hai chan vit trong vong
    for s_ in (1, -1):
        zz = (z - 9) * s_; q = (a < 1.1) & (zz > 0) & (zz < (14 if s_ > 0 else 8.4)) & (f < -33 - zz * .32) & (f > -46.5 - zz * .1); put(q, 57); put(q & (zz > 9.6), 20)
    q = (abs(z - 8.6) < 1) & (a < 15.6) & (f < -34 - a * .2) & (f > -44.6); put(q, 57); put(q & (a > 12.6), 20)
    for c in (-7.6, 7.6):
        k = np.hypot(y - c, z - 8.6); m = (f > -47.4) & (f < -43) & (k < 4.6) & (k > 3.4); put(m, 54); put(m & (f > -44.4), 20); t = np.arctan2(z - 8.6, y - c); put((abs(f + 45.6) < .8) & (k < 3.5) & (np.cos(t * 5) > -.1), DONG); put((k < 1.3) & (f > -48.4) & (f < -38), 56)
    q = (a < 14.6) & (a > 6) & (abs(f - 33 + (a - 8) * .3) < 3.2) & (abs(z - 9.4) < .9); put(q, 56); put(q & (a > 11.6), 20)
    return C, (f, y), 0.

# ---------------------------------------------------------------- Sea Scorpion
def bo_cap():
    f, y, z = p = grid(38, 38, 26, 0, 40); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    hb = I(f, [-37, -34, -8, 10, 24, 33, 37.5], [10.8, 11.8, 12.4, 11.2, 7.2, 2.8, .3]); dk = I(f, [-37, 0, 16, 37], [11.4, 12, 14, 18.4]); w = hb * I(z, [0, 5, 9, 18], [.55, .86, 1, 1.04]); q = (a < w) & (z < dk) & (f > -37) & (f < 26 + z * .7)
    put(q, X2); h = q & (a > w - 1.2); put(h & (z < 8) & (z > 3), X3); put(q & (z < 2.6), DEN); put(q & (z > 2.6) & (z < 4), 19); put(h & (abs(z - 8.4) < .5), X1); s = q & (z > dk - .9) & (a < w - .8); put(s, TOI); put(h & (z > dk - 2.4) & (f > 2), 19); put(h & (z > dk - .9), K1)
    for x in (-24, -10, 6, 18): put(h & (abs(f - x) < .3) & (z > 4), TOI)
    sao(put, h, 20.4, 9.6, f, z, 2.7); put(h & (abs(f - 30) < 1.3) & (abs(z - 13) < 1.1), DEN)
    # hai phao ben, tay do
    c = a - 21.2; fw = np.clip((24 - f) / 26, 0, 1)**.62 * np.where(f < -30, .84, 1); top = 8.4 + np.clip(f + 2, 0, 24) * .14; w2 = 3.6 * fw * I(z, [0, 3, 6.8, 9.4], [.55, 1, .96, .62]); q = (abs(c) < w2) & (f > -35) & (f < 24) & (z < top); put(q, X2); put(q & (z < 2.2), DEN); put(q & (z > top - 1), K1); k = q & (abs(c) > w2 - 1.1); put(k & (z > 4) & (z < 5.8) & (c > 0) & (f > -33) & (f < 18), 19); put(q & (f < -34) & (abs(c) < 1.9) & (z > 3) & (z < 6.4), DEN)
    for x in (-22, -6, 10): put(k & (abs(f - x) < .35) & (z > 2.4), TOI)
    for x0, x1 in ((-29, -16), (-9, 4)):                                                                          # hai tay do rong moi ben, mat vat, nep toi
        zt = 12.2 - np.clip(a - 10, 0, 12) * .3; g = (f > x0 + np.clip(a - 10, 0, 9) * .16) & (f < x1 - np.clip(a - 10, 0, 9) * .16) & (a > 9) & (a < 21) & (z < zt) & (z > zt - 3.4); put(g, K3); put(g & (z > zt - .9), K2); put(g & (z > zt - .9) & (abs(f - (x0 + x1) / 2) < 2.6) & (a > 13) & (a < 17.4), 19); put(g & (z > zt - .9) & (abs(a - 18) < .4), TOI)
    # mui: neo, tang; buong lai vat mat
    put((np.hypot(f - 28, y) < 1.4) & (z > 14) & (z < dk + 1.6), X1); put(s & (abs(f - 23.4) < .5) & (a < 5), K1)
    q = hop(put, p, 2, 21, -8, 8, 11, 16.6, .1, (K1, K2, K3)); e = np.clip(z - 16, 0, 9); q = (f > 3.4 + e * .1) & (f < 17 - e * .75) & (a < 6.8 - e * .22) & (f + a < 21 - e * .8) & (z > 16) & (z < 23.6); put(q, K2); o = (a > 5.7 - e * .22) | (f > 15.8 - e * .75) | (f + a > 19.6 - e * .8)
    g = q & o & (z > 18.8) & (z < 21) & (f > 5); put(g, KINH); put(g & (np.mod(f * .7 + a * .7 + 40, 2.9) < 1), DEN); put(q & (z > 22.6), K1); put(q & (z > 22.6) & (abs(f - 7) < 2.6) & (a < 4), 19); put(q & o & (z < 17.4), K4)
    put(seg(p, None, (4.4, 0, 23), (3, 0, 36), .9), K4); put((abs(z - 30.4) < .6) & (abs(f - 3.6) < .8) & (a < 5.4), K3); put((abs(a - 5) < .5) & (abs(f - 3.6) < .5) & (z > 30) & (z < 33), TOI); m = (abs(f - 4.8) < .8) & (a < 4.2 - abs(z - 34.4) * .6) & (abs(z - 34.4) < 1.8); put(m, X1); put(m & (np.mod(y + 9, 1.8) < .6), TOI); cau(put, p, 9, 4.2, 24, 1.5)
    # be thap phao, thung dan, dong co sau
    d = np.hypot(f - TF, y); put((d < 8.2) & (z > 10) & (z < ZF - .4), K3); put((d < 7) & (z > 10) & (z < ZF + .1), TOI)
    for t in (-1, 1):
        q = hop(put, p, -33, -20, t * 5 - 3.4, t * 5 + 3.4, 11, 16.4, .14, (K1, K2, K3)); put(q & (z > 15.6) & (np.mod(f + 40, 2) < 1) & (f < -22) & (f > -31) & (abs(y - t * 5) < 1.9), DEN)
        m = hop(put, p, -35.6, -32, t * 5 - 2, t * 5 + 2, 12, 14.8, .1, (X3, X3, X3)); put(m & (f < -34.6) & (z > 12.8) & (z < 14.2) & (abs(y - t * 5) < 1.4), DEN)
    put((a < 1.2) & (f > -34) & (f < -20) & (z > 11) & (z < 14), 19)
    return C, (f, y), 0.

def thap_flak():
    """phao flak doi: be xoay, khien vat, hai nong dai co ong ham loe, trong dan hai ben"""
    f, y, z = p = grid(11, 23, 11, ZF, ZF + 24); a = abs(y); b = z - ZF; C = np.zeros(f.shape, np.uint8); put = painter(C); d = np.hypot(f, y)
    put((d < 6.6) & (b < 2), K3); put((d < 6.6) & (b > 1.3) & (b < 2), K1); q = (abs(f + 1) < 6.6 - np.clip(b - 5, 0, 9) * .5) & (a < 6.4 - np.clip(b - 5, 0, 9) * .4) & (f + a < 9.4) & (b > 1.6) & (b < 9.4); put(q, K2); put(q & (b > 8.4), K1); put(q & (b < 2.8), K4); put(q & (a > 5.2 - np.clip(b - 5, 0, 9) * .4) & (f > -5) & (f < 2) & (b > 3.4) & (b < 6.6), 19); put(q & (f > 3) & (a < 1.1) & (b > 3), TOI); put(q & (f < -6) & (a < 3.4) & (b > 3) & (b < 7), TOI)
    for t in (-1, 1):
        A, B = np.array((-3., t * 3, 7.4)), np.array((19.5, t * 3, 19.8)); g = lambda s: tuple(A + (B - A) * s + (0, 0, ZF)); put(seg(p, None, g(0), g(.36), 2), K3); put(seg(p, None, g(.3), g(.42), 1.7), 19); put(seg(p, None, g(.36), g(.98), 1.1), X2); put(seg(p, None, g(.62), g(.66), 1.5), X1); put(seg(p, None, g(.9), g(1), 1.4), TOI); put(seg(p, None, g(.96), g(1.02), .9), 61)
        k = np.hypot(f + 3, b - 8); m = (k < 3.4) & (a > 5.2) & (a < 8) & (y * t > 0); put(m, X2); put(m & (a > 7.2) & (k < 2), 19)
    put(seg(p, None, (-6, 0, ZF + 8), (-7, 0, ZF + 14), .5), TOI); put((abs(f + 1) < 1.6) & (a < 1.2) & (b > 9) & (b < 11.2), X1); put((abs(f - .8) < .6) & (a < .9) & (b > 9.4) & (b < 11), KINH)
    return C, (f, y), ZF

# ---------------------------------------------------------------- Dreadnought
def ten_lua(put, p, f0, cy, z0, g=0., L=48., B=4.9):
    """ten lua hanh trinh co lon: than kaki, dau dan, canh va duoi mau phe, duoi tru; f0 la duoi"""
    f, y, z = p; u = (f - f0) + (z - z0) * g; v = (z - z0) - (f - f0) * g; b = abs(y - cy); r = np.hypot(b, v); R = B * I(u, [0, 1.6, 4, L - 13, L - 8, L - 2.6, L], [.72, .9, 1, 1, .92, .48, .06]); q = (u > 0) & (u < L) & (r < R)
    put(q, K2); put(q & (u < 2.4), 59); put(q & (u > L - 12), 21); put(q & (abs(u - 8) < 1.2), 21); put(q & (abs(u - L + 13.2) < 1), DEN); put(q & (abs(u - 22) < .6), K5); put(q & (b < 1.1) & (v > 0) & (u > 11) & (u < 31), K4)
    w = (abs(v) < .9) & (b < B + 4.6) & (u > 11 + (b - B) * 1.1) & (u < 21 - (b - B) * .4); put(w & ~q, K3); put(w & (b > B + 2.6), 21); t = ((abs(v) < .9) & (b < B + 3)) | ((b < .9) & (v > 0) & (v < B + 3.6)); put(t & ~q & (u > .4 + np.maximum(r - B, 0) * .5) & (u < 7.4), 21); put((r < B * .52) & (u > -.8) & (u < .6), DEN)

DOI = -8.                                                                                          # thuong tang Dreadnought lui ve sau
MF, MY, MZ, MG = 7., 11.2, 25., .1                                                                 # duoi ten lua tren Dreadnought, do nghieng gia phong
def chien_ham(may=1):
    """tuan duong ham hang nang: than rong co dai giap hai ben, mui cao, thap chi huy nhu phao dai, ong ten lua du tru doc hai man"""
    f, y, z = p = grid(83, 87, 24, 0, 69); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # than dai, boong mui dai va thon nhu Kuznetsov cua Mental Omega (ban 136: 149 -> 168 don vi)
    hb = I(f, [-82, -76, -54, -18, 10, 40, 66, 86.5], [12.6, 15.8, 17.8, 18.2, 17.4, 13.6, 6.8, .3]); dk = I(f, [-82, 6, 44, 86], [15.6, 16, 18.4, 26]); w = hb * I(z, [0, 9, 16, 25], [.68, .95, 1, 1.08]) - np.maximum(f - 48, 0) * np.clip(15 - z, 0, 15) * .032
    q = (a < w) & (z < dk) & (f < 66 + z * .79); put(q, 52); h = q & (a > w - 1.5); put(q & (z < 3), DEN); put(q & (z > 3) & (z < 5), 19); s = q & (z > dk - 1) & (a < w - 1.2); put(s, TOI); put(h & (z > dk - 1.2), X1); put(h & (z > dk - 3.4) & (z < dk - 1.2) & (f > 8), 19)
    for x in (18, 34, 50): put(h & (abs(f - x) < .5) & (z > 5), X3)
    sao(put, h, 58, 14.4, f, z, 4.4); m = (abs(f - 72) < 2.2) & (a < w + 1) & (a > w - 2) & (abs(z - 18) < 1.7); put(m, DEN)
    # mui: tam chan song chu V, coc neo, tap AK-630 truoc
    v = f + a * .9; put((abs(v - 70) < 1) & (a < w - .8) & (z > 18) & (z < dk + 2.6), X1); put((np.hypot(f - 76, y) < 1.4) & (z > 18) & (z < dk + 1.8), X1); q = hop(put, p, 50, 60, -4.6, 4.6, 16, 22, .2, (K1, K2, K3)); ak(put, p, 55, 0, 21.6)
    f = f - DOI; p = (f, y, z)                                                                    # tu day tro xuong tinh theo goc cu, ca khoi thuong tang lui ve sau
    # dai giap hai ben: tam vat, khe chia, vach mau phe
    bw = 22 * I(f, [-66, -60, 6, 17], [.86, 1, 1, .84]) - np.abs(z - 9) * .28; q = (a < bw) & (a > 14) & (f > -66) & (f < 17 - np.abs(z - 9) * .5) & (z > 1.6) & (z < 14.6); put(q, K3); o = q & (a > bw - 1.5); put(o & (z < 3.4), DEN); put(q & (z > 13.4), K1); put(o & (z > 11.2) & (z < 13), 19); put(o & (z < 6.4) & (z > 3.4), K4); put(q & (f > 13.6), K2)
    for x in (-54, -42, -30, -18, -6, 6): put(o & (abs(f - x) < .55) & (z > 3.4), DEN)
    # gia phong, tam chan lua, ten lua lon
    q = hop(put, p, 13, 50, -4.4, 4.4, 14, 20.4, .1, (X1, K3, K4))
    for t in (-1, 1):
        zc = MZ + (f - MF) * MG; k_ = np.mod(f - MF, 11); m = (f > MF + 1) & (f < MF + 36) & (abs(y - t * MY) < 4.6) & (z > 14) & (z < zc - 3) & ((z > zc - 5) | (k_ < 3.2)); put(m, X2); put(m & (z > zc - 5), X1)
        m = (f > MF - 4.4) & (f < MF - 1.6 - (z - 15) * .08) & (abs(y - t * MY) < 6.6) & (z > 15) & (z < 31); put(m, X2); put(m & (z > 29.4), 19)
        if may: ten_lua(put, p, MF, t * MY, MZ, MG)
        else: put((abs(abs(y - t * MY) - 2.6) < .9) & (f > MF + 2) & (f < MF + 35) & (z > zc - 3.4) & (z < zc - 1.4), X1)
    # ong ten lua du tru xep cheo doc hai man, nap mau phe
    for x in (-34, -9):
        for t in (-1, 1):
            for c, b_ in ((16.2, 18), (21, 18), (18.6, 22)):
                A, B = np.array((x - 12., t * c, b_)), np.array((x + 11., t * c, b_ + 3.4)); g = lambda k: tuple(A + (B - A) * k); put(seg(p, None, g(0), g(1), 2.2), K3 if c != 18.6 else K2); put(seg(p, None, g(.93), g(1), 2.5), X3); put((abs(f - x - 13) < .8) & (np.hypot(y - t * c, z - b_ - 3.5) < 1.7), 19)
                for k in (.12, .5): put(seg(p, None, g(k), g(k + .03), 2.5), X3)
    # thap chi huy: khoi giap bac thang, dai cua so lon, ngoi sao, canh dai chi huy
    q = hop(put, p, -46, 2.4, -13.8, 13.8, 14, 24, .1, (TOI, K2, K3)); q = hop(put, p, -21, 2.4, -12.4, 12.4, 23, 36, .2, (K1, K3, K4)); sao(put, q & (a > 9), -9.6, 29.6, f, z, 4.4); put(q & (z > 33.4) & (z < 34.8) & (np.mod(f + y + 60, 4) < 2), DEN)
    e = z - 36; k_ = np.maximum(e - 5, 0); q = (f > -18 + e * .1) & (f < 4.4 - e * .1 - k_ * .3) & (a < 13 - k_ * .7) & (f + a < 12.4 - e * .1 - k_ * .5) & (z > 35) & (z < 44); put(q, K2); o = (a > 11.6 - k_ * .7) | (f > 3 - e * .1 - k_ * .3) | (f + a > 10.8 - e * .1 - k_ * .5); g = q & o & (z > 38) & (z < 40.4) & (f > -11); put(g, KINH); put(g & (np.mod(f * .7 + a * .7 + 40, 3.4) < 1.2), DEN); put(q & o & (z > 41) & (z < 42.4), 19); put(q & (z > 43), K1); put(q & o & (z < 37), K4)
    q = hop(put, p, -17, -3, -7.4, 7.4, 43, 54, .24, (K1, K2, K3)); m = q & (z > 45.4) & (z < 50.4) & (f > -5.4 - (z - 43) * .24) & (a < 4.2); put(m, X2); put(m & (np.mod(y + 20, 2.8) < .9), DEN); put(q & (z > 51.4) & (z < 53), X3)
    for t in (-1, 1): put((abs(f + 10) < 3.4) & (a < 12.6) & (a > 5) & (abs(z - 45.4) < .9), K3); cau(put, p, -10, t * 11, 47.2, 2.8)
    put(seg(p, None, (-10, 0, 53), (-10, 0, 67.6), 1.4), K4); m = (abs(f + 7.6 + (z - 59.6) * .22) < 1) & (a < 11) & (abs(z - 59.6) < 3.8); put(m, X1); put(m & (np.mod(y + 20.6, 3.6) < 1.5) & (np.mod(z, 2.6) < 1.3), DEN); put(m & (z - 59.6 > 2.8), 19); put((abs(z - 65.4) < .7) & (abs(f + 10) < .9) & (a < 4.6), TOI)
    # ong khoi lon
    q = hop(put, p, -39, -21, -9.4, 9.4, 23, 34, .18, (K1, K3, K4)); put(q & (a > 7) & (z > 26) & (z < 31) & (np.mod(f + 40, 3) < 1.5) & (f > -36) & (f < -24), DEN)
    m = ((f + 30.6)**2 / 40 + y**2 / 34 < 1); m_ = m & (z > 33) & (z < 45 + (f + 30) * .14); put(m_, X3); put(m_ & (z > 41), 59); put(m_ & (z > 37) & (z < 39), 19); put(m_ & ((f + 30.6)**2 / 26 + y**2 / 22 < 1) & (z > 42), 0); put(m & ((f + 30.6)**2 / 26 + y**2 / 22 < 1) & (z > 36) & (z < 42.2), DEN)
    # cot sau: ra-da dia lon ngoanh ve sau
    q = hop(put, p, -56, -43, -8.4, 8.4, 15, 28, .2, (K1, K2, K3)); q = hop(put, p, -53, -46, -3.8, 3.8, 27, 34, .16, (K1, K2, K3)); d = np.sqrt((f + 47)**2 + y**2 + (z - 39)**2); m = (abs(d - 8.4) < 1) & (f < -51.4) & (z > 33); put(m, X1); put(m & (np.hypot(y, z - 39) > 6.2), X3); put(seg(p, None, (-49, 0, 33), (-54, 0, 39), 1.3), TOI); put(seg(p, None, (-54, 0, 39), (-59.6, 0, 39), .8), TOI)
    # boong sau: sau nap gieng phong thang dung, tap AK-630
    q = hop(put, p, -72, -57, -10.4, 10.4, 14, 18, .1, (K3, K3, K4))
    for x in (-68, -61):
        for c in (-7, 0, 7): k = np.hypot(f - x, y - c); m = (k < 3) & (z > 17) & (z < 19); put(m, X3); put(m & (k < 1.9), 19)
    for t in (-1, 1): ak(put, p, -50, t * 12.4, 16); ak(put, p, 1.6, t * 14.6, 15.8)
    return C, (f + DOI, y), 0.

def qua():
    f, y, z = p = grid(3, 50, 11, -7, 12); C = np.zeros(f.shape, np.uint8); ten_lua(painter(C), p, 0, 0, 0); return C, (f, y), -7.

# ---------------------------------------------------------------- tau dem khi
def dem_khi():
    f, y, z = p = grid(54, 53, 33, 0, 46); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # dem: mui tron, duoi vuong, chia mui
    lim = lambda R, F0, F1: (f > F0) & (a < R * np.sqrt(np.clip(1 - (np.maximum(f - 22, 0) / np.maximum(F1 - 22, 1))**2.6, 0, 1))); ph = 1.6 - ((z - 5) / 5)**2 * 2.2; q = lim(29.6 + ph, -49.6 - ph * .5, 51 + ph * .7) & (z < 10); put(q, 56); put(q & (z > 9), 59); th = np.where(f > 22, np.degrees(np.arctan2(a, f - 22)) * .52 + 30, f); put(q & (np.mod(th + 100, 7.2) < .8), 61); put(q & (abs(z - 4.6) < .4), 60)
    q = lim(29.4, -49.6, 50.8) & (z > 9.6) & (z < 14); put(q, K2); put(q & (z > 13), X3); e = ~lim(28, -48.4, 49.4); put(q & e & (z > 10.4) & (z < 12), 19); put(q & e & (z > 13), K1); put(q & e & (np.mod(th + 100, 14) < .7), K5)
    # khoi hai ben, ba quat nang moi ben
    tz = I(f, [-34, -31, 22, 34], [17, 20.4, 20.4, 15]); wd = I(f, [-34, 20, 34], [27, 27, 22]) - np.clip(z - 14, 0, 8) * .3; q = (a > 13) & (a < wd) & (f > -34) & (f < 34) & (z > 12) & (z < tz); put(q, K2); t = q & (z > tz - 1); s = q & (a > wd - 1.2); put(t, K1); put(s, K3); put(s & (z > 15) & (z < 17) & (np.mod(f + 50, 5) < 2.4) & (f < 28), DEN)
    for x in (-24, -7, 10):
        k = np.hypot(f - x, a - 20); m = (k < 5.6) & (z > 18) & (z < 21.6); put(m, K3); put(m & (k > 4.6), X1); put((k < 4.6) & (z > 19) & (z < 21.8), 0); g = (k < 4.6) & (z > 18) & (z < 20.2); put(g, DEN); put(g & (np.cos(np.arctan2(a - 20, f - x) * 4) > .55), X2); put((k < 1.4) & (z > 18) & (z < 21.4), 19)
    # khoang hang dai, mai doc xuong mui
    tz = I(f, [-32, -28, 14, 33], [24, 27, 27, 18]); wd = 13.6 - np.clip(z - 20, 0, 9) * .5; q = (a < wd) & (f > -32) & (f < 33) & (z > 12) & (z < tz); put(q, K2); t = q & (z > tz - 1.1); s = q & (a > wd - 1.2) & ~t; put(t, K1); put(s, K3)
    for x in (-24, -14, -4, 22, 28): put((t | s) & (abs(f - x) < .45), K5)
    m = t & (a < 6) & (f > -26) & (f < 3); put(m, K4); put(m & ((abs(a - 5.6) < .5) | (abs(f + 11.4) < .5) | (f < -25.2) | (f > 2.2)), DEN); put(m & (np.mod(f + 40, 3) < .9) & (a < 4.6), K3); put(s & (abs(z - 23) < .9) & (np.mod(f + 50, 5) < 2) & (f < 12), DEN)
    # cua do bo: hai canh dai, dai mau phe
    k = 33 + np.maximum(f - 33, 0); tz = 18 - np.maximum(f - 32, 0) * .27; q = (f > 31) & (f < 47) & (a < 12.4) & (z > 12) & (z < tz); put(q, K3); t = q & (z > tz - 1); put(t & (np.mod(f, 2.6) < 1), TOI); put(t & (abs(a - 11.4) < 1), 19); put(t & (abs(y) < .5), DEN); put((a > 12.2) & (a < 14.2) & (f > 31) & (f < 44) & (z > 12) & (z < tz + 1.6), K2)
    # dai chi huy tren mai
    e = z - 26; q = (f > 2 + e * .1) & (f < 18 - e * .5) & (a < 9 - e * .2) & (f + a < 22.6 - e * .5) & (z > 25) & (z < 34); put(q, K2); o = (a > 7.8 - e * .2) | (f > 16.6 - e * .5) | (f + a > 21 - e * .5); g = q & o & (z > 28.6) & (z < 31.4) & (f > 4); put(g, KINH); put(g & (np.mod(f * .7 + a * .7 + 40, 3) < .6), DEN); put(q & (z > 33), K1); put(q & (z > 33) & (abs(f - 7) < 2.8) & (a < 5.2), 19); put(q & o & (z < 27.4), K4); put(q & o & (z > 31.8) & (z < 33), K1)
    put(seg(p, None, (4, 0, 33), (3, 0, 43), .9), K4); m = (abs(f - 4.6) < .8) & (a < 5) & (abs(z - 39) < 1.5); put(m, X1); put(m & (np.mod(y + 9, 2.2) < .8), TOI); cau(put, p, 10.6, 3.6, 33.6, 1.8); put(seg(p, None, (3, -5.6, 33), (3, -5.6, 42), .45), TOI)
    # ba quat day tren tru, canh lai sau
    for c in (-18.6, 0, 18.6):
        zc, R = 29., 9.8; k = vong(put, p, -45, -35, c, zc, R, K2); t = np.arctan2(z - zc, y - c); m = (abs(f + 40) < .9) & (k < R - 1.6); put(m & (np.cos(t * 6 + c) > .15), 59); put(m & (abs(k - 5.6) < .4), X3); put((k < 2.4 - np.clip(f + 37, 0, 9) * .4) & (f > -44) & (f < -33.4), K3); put((abs(y - c) < 2.2) & (f > -44) & (f < -36) & (z > 13) & (z < zc - R + 2), K3); put((abs(f + 43.4) < .7) & (k < R - 1.4) & ((abs(y - c) < .6) | (abs(z - zc) < .6)), X3)
        q = (abs(y - c) < .9) & (f > -50) & (f < -44.6) & (z > 20) & (z < 41.6); put(q, K2); put(q & (z > 34.6), 19); sao(put, q, -47.2, 30, f, z, 2.2) if c else None
    q = hop(put, p, -48, -34, -27, 27, 13, 17, .1, (K3, K2, K4)); put(q & (f < -46.6) & (np.mod(y + 40, 5) < 2.4) & (z > 14), DEN)
    return C, (f, y), 0.

# ---------------------------------------------------------------- Piranha cua Latin
PY, PZ, PF = 12.6, 8.6, 13.                                                                       # truc va mieng ong phong loi
def piranha():
    f, y, z = p = grid(39, 38, 17, 0, 32); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # than day chu V, mui dai vuot cao
    hb = I(f, [-34, -32, -8, 8, 22, 31, 37], [9.4, 10, 10.6, 10.2, 7.2, 3.4, .3]); dk = I(f, [-34, -4, 12, 37], [9.4, 10, 11, 14.6]); w = hb * I(z, [0, 4, 8, 15], [.4, .8, 1, 1.05]) - np.maximum(f - 18, 0) * np.clip(9 - z, 0, 9) * .034
    q = (a < w) & (z < dk) & (f > -34) & (f < 28 + z * .66) & (z > np.clip(f - 14, 0, 30) * .12); put(q, K3); put(q & (z < 5.4), 55); put(q & (z < 2.4), DEN); h = q & (a > w - 1.2); s = q & (z > dk - .9) & (a < w - .9); put(s, K4)
    for x in (-24, -11, 3): put(h & (abs(f - x) < .3) & (z > 2.6), K5)
    # mieng ca: moi mau phe, rang trang, mat
    h = q & (a > w - 1.2 - np.clip(f - 14, 0, 14) * .16); u = f - 11 - (z - 7) * .4; v = z - 7.6 - u * .1; R = np.clip(.7 + u * .26, 0, 3.2); m = h & (u > 0) & (f < 34) & (abs(v) < R); put(m, 19); t = 1 - abs(np.mod(u, 4.6) - 2.3) / 2.3; put(m & (u > 2.4) & (f < 33) & (t > .22) & (abs(v) > R - t * 2.2), 39)
    put(h & (np.hypot(f - 21, z - 11.8) < 1.5) & ~m, 37); put(h & (np.hypot(f - 21.4, z - 11.8) < .8) & ~m, 60)
    # boong mui: hai vach chu V mau phe, nap ham
    for x in (17.4, 23.4): put(s & (abs(f - x + a * .8) < 1.35) & (a > .4), 19)
    q = (abs(f - 13) < 2.6) & (a < 2.8) & (z > 10) & (z < 12.2); put(q, X3); put(q & (z > 11.5) & (abs(f - 13) < 1.8) & (a < 2), K4)
    for t in (-1, 1): put(seg(p, None, (20, t * 6.2, 13.2), (30, t * 2.6, 14.8), .7), X1)
    # buong lai ho: thanh ben vat, bang lai, hai ghe, kinh chan gio nghieng
    e = np.clip(z - 9.5, 0, None); q = (f > -9.6 + e * .3) & (f < 11 - e * 1.1) & (a < 7.6 - e * .24) & (z > 9) & (z < 14.6); put(q, K3); put(q & (z > 13.8), K2); put(q & (a > 6.6 - e * .24) & (abs(f - 1) < 2.4) & (z > 10.6) & (z < 13), K4)
    q = (f > -8) & (f < 4) & (a < 5) & (z > 10.4); C[q & (z < 14.7)] = 0; put(q & (z < 11.2), DEN)
    for t in (-1, 1): put((abs(f + 3.4) < 1.7) & (abs(y - t * 2.4) < 1.6) & (z > 11) & (z < 13), 58); put((abs(f + 5.2) < .8) & (abs(y - t * 2.4) < 1.6) & (z > 11) & (z < 15.4), 55)
    q = (abs(f - 6 + (z - 14) * .8) < .95) & (a < 6.2 - (z - 14) * .2) & (z > 13) & (z < 18.4); put(q, X1); put(q & (z > 14.8) & (z < 17.2) & (a < 4.8) & (a > .8), KINH)
    # khung ong: hai vong ngang noi hai thanh doc
    for t in (-1, 1):
        for A, B in (((-8.6, 5.6, 14), (-6.4, 4.8, 20)), ((3.4, 5.2, 18), (1.8, 4.8, 20)), ((-6.4, 4.8, 20), (1.8, 4.8, 20))): put(seg(p, None, (A[0], t * A[1], A[2]), (B[0], t * B[1], B[2]), .85), X1)
    for x in (-6.4, 1.8): put(seg(p, None, (x, -4.8, 20), (x, 4.8, 20), .85), X1)
    put(seg(p, None, (-6.4, 2.6, 20), (-6.4, 2.6, 22), .7), X3); q = seg(p, None, (-7.2, 2.6, 23), (-4.8, 2.6, 23), 1.5); put(q, X3); put(q & (f > -4.4), 38); put(seg(p, None, (-9, -5, 14), (-10.2, -5, 30), .55), DEN)
    # hai ong phong loi treo ngoai man: than thep, ba dai kep, nap duoi, mui qua loi do
    for t in (-1, 1):
        k = np.hypot(y - t * PY, z - PZ); q = (k < 2.7) & (f > -22) & (f < 9.6); put(q, X1); put(q & (z > PZ + 1.4), 49); put(q & (z < PZ - 1.2), X3); put(q & (f < -20.6), 58)
        for x in (-16.4, -4.8, 6.8): put((k < 3.2) & (abs(f - x) < 1), 58); put((abs(f - x) < 1) & (abs(y - t * 10.4) < 1.8) & (abs(z - PZ + .6) < 1.6), X3)
        put((k < 1.95 * np.sqrt(np.clip(1 - ((f - 9.6) / 4)**2, 0, 1))) & (f > 9.4) & (f < PF + .6), 47); put((k < 1.6) & (f > 12) & (f < PF + .6) & (k < 1.95 * np.sqrt(np.clip(1 - ((f - 9.6) / 4)**2, 0, 1))), DO); put(q & (abs(f - 1) < 1.5), 19)
    # san sau: hai phi xang, cuon bat, can dau; hai phut day nuoc
    for t in (-1, 1):
        k = np.hypot(y - t * 5.4, z - 12.4); q = (k < 2.9) & (f > -30) & (f < -21.4); put(q, 122); put(q & ((f < -29.2) | (f > -22.2)), 125); put(q & (abs(f + 25.7) < .6), 58); put((abs(y - t * 5.4) < 3) & (abs(f + 25.7) < 4) & (z > 9) & (z < 10.6), TOI)
        put((abs(f + 12) < 1.4) & (abs(y - t * 6.4) < 1.7) & (z > 9) & (z < 12.8), K5); k = np.hypot(y - t * 4.8, z - 4.6); q = (k < 2.9) & (f > -37.6) & (f < -33); put(q, X3); put(q & (f > -36), X1); put((k < 1.9) & (f < -36.4) & (f > -38), DEN)
    k = np.hypot(f + 17.2, z - 11.6); q = (k < 2.1) & (a < 6.4); put(q, 120); put(q & (np.sin(y * 1.7 + z * 1.3) > .45), 123); put(q & (abs(a - 3.4) < .6), 58)
    return C, (f, y), 0.

if __name__ == '__main__':
    nn = np.array(json.load(open(sys.argv[1]))['nn']); o = sys.argv[2]; X = sys.argv[3:] or ['svsub', 'svhyd', 'svtrs', 'svdrd', 'ltprn']
    if 'svsub' in X: emit(o, nn, 'svsub', *tau_ngam())
    if 'svhyd' in X: emit(o, nn, 'svhyd', *bo_cap()); emit(o, nn, 'svhydtur', *thap_flak())
    if 'svtrs' in X: emit(o, nn, 'svtrs', *dem_khi())
    if 'ltprn' in X: emit(o, nn, 'ltprn', *piranha()); print('  FLH ltprn', *(','.join(str(round(6.034 * v)) for v in (PF, t * PY, PZ)) for t in (1, -1)))
    if 'svdrd' in X: LB.VOX = BR.VOX = 1.48; emit(o, nn, 'svdrd', *chien_ham()); emit(o, nn, 'svdrdwo', *chien_ham(0)); emit(o, nn, 'svdms', *qua())      # dai 168 don vi: o khoi to hon de khong qua 255
    F = lambda *v: ','.join(str(round(6.034 * x)) for x in v); print('  FLH svhyd', F(19.5, 3, ZF + 19.8), 'TurretOffset', F(TF), 'svdrd', F(MF + DOI, MY, MZ), 'svsub', F(46, 0, 9))
