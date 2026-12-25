"""Hai quan Lien Xo (ban 135), tac tu dau; dang theo tau cung loai cua game goc, chi tiet theo tau that cua Nga
svsub  Typhoon Attack Sub: than doi det, hai hang nap ong phong truoc thap, thap chi huy bac thang, hai chan vit trong vong.
svhyd  Sea Scorpion: xuong cao toc ba than, buong lai kinh vat, thap phao flak doi xoay duoc (svhydtur).
svdrd  Dreadnought: mui cao, hai ten lua lon tren gia nghieng, thap chi huy bac thang, ra-da luoi, ong khoi, san dap; ban wo la khi ten lua da phong.
svdms  ten lua cua Dreadnought, cung khoi voi qua nam tren gia.
svtrs  Armored Transport: tau dem khi, khoang hang dai, sau quat nang hai ben, cua do bo, ba quat day.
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
MF, MY, MZ, MG = 10., 9.4, 21.4, .1                                                                # duoi ten lua tren Dreadnought, do nghieng gia phong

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
    f, y, z = p = grid(38, 38, 19, 0, 40); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    hb = I(f, [-37, -34, -8, 10, 24, 33, 37.5], [9.6, 10.4, 11, 10, 6.6, 2.6, .3]); dk = I(f, [-37, 0, 16, 37], [11.4, 12, 14, 18.4]); w = hb * I(z, [0, 5, 9, 18], [.55, .86, 1, 1.04]); q = (a < w) & (z < dk) & (f > -37) & (f < 26 + z * .7)
    put(q, X2); h = q & (a > w - 1.2); put(h & (z < 8) & (z > 3), X3); put(q & (z < 2.6), DEN); put(q & (z > 2.6) & (z < 4), 19); put(h & (abs(z - 8.4) < .5), X1); s = q & (z > dk - .9) & (a < w - .8); put(s, TOI); put(h & (z > dk - 2.4) & (f > 2), 19); put(h & (z > dk - .9), K1)
    for x in (-24, -10, 6, 18): put(h & (abs(f - x) < .3) & (z > 4), TOI)
    sao(put, h, 20.4, 9.6, f, z, 2.7); put(h & (abs(f - 30) < 1.3) & (abs(z - 13) < 1.1), DEN)
    # hai phao ben, tay do
    c = a - 14.4; fw = np.clip((13 - f) / 20, 0, 1)**.7 * np.where(f < -28, .84, 1); top = 7.6 + np.clip(f - 2, 0, 11) * .22; q = (abs(c + np.clip(f + 4, 0, 20) * .05) < 2.7 * fw * I(z, [0, 3, 6.4, 8.6], [.6, 1, .95, .6])) & (f > -33) & (f < 13) & (z < top); put(q, X2); put(q & (z < 2.2), DEN); put(q & (z > top - 1), K1); put(q & (z > 3.6) & (z < 5.2) & (c > .5) & (f > -31), 19); put(q & (f < -32) & (abs(c) < 1.5) & (z > 3) & (z < 6), DEN)
    for x in (-24, -4): put((abs(f - x) < 3 - abs(z - 9.4) * .4) & (a > 8) & (a < 13.4) & (abs(z - 7.6 - np.clip(13 - a, 0, 5) * .4) < 1.1), K3)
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
def ten_lua(put, p, f0, cy, z0, g=0., L=38.):
    """ten lua hanh trinh: than toi, mui va canh mau phe, duoi tru; f0 la duoi"""
    f, y, z = p; u = (f - f0) + (z - z0) * g; v = (z - z0) - (f - f0) * g; b = abs(y - cy); r = np.hypot(b, v); R = I(u, [0, 1.6, 4, L - 11, L - 7, L - 2.4, L], [2.4, 3, 3.4, 3.4, 3.1, 1.6, .2]); q = (u > 0) & (u < L) & (r < R)
    put(q, K2); put(q & (u < 2.2), 59); put(q & (u > L - 10), 21); put(q & (abs(u - 7) < 1), 21); put(q & (abs(u - L + 11) < .7), X1); put(q & (abs(u - 18) < .4), K5); put(q & (abs(b) < .7) & (v > 0) & (u > 9) & (u < 25), K4)
    w = (abs(v) < .7) & (b < 7.4) & (u > 9 + (b - 3) * .9) & (u < 17.4 - (b - 3) * .35); put(w & ~q, K3); put(w & (b > 5.8), 21); t = ((abs(v) < .7) & (b < 6)) | ((b < .7) & (v > 0) & (v < 6.6)); put(t & ~q & (u > .4 + np.maximum(r - 3, 0) * .5) & (u < 6), 21); put((r < 1.6) & (u > -.8) & (u < .6), DEN)

def chien_ham(may=1):
    f, y, z = p = grid(75, 75, 22, 0, 56); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    hb = I(f, [-74, -70, -46, -10, 18, 44, 62, 74.5], [12, 14.4, 17.6, 18.6, 17, 11.4, 5, .3]); dk = I(f, [-74, -47.4, -46.6, 20, 50, 74], [11.4, 11.4, 15.4, 15.8, 17.6, 22]); w = hb * I(z, [0, 9, 16, 22], [.66, .94, 1, 1.05]) - np.maximum(f - 44, 0) * np.clip(13 - z, 0, 13) * .03
    q = (a < w) & (z < dk) & (f < 58 + z * .78); put(q, 51); h = q & (a > w - 1.4); put(q & (z < 2.8), DEN); put(q & (z > 2.8) & (z < 4.8), 19); put(h & (z > 4.8) & (z < 7.4), X2); s = q & (z > dk - 1) & (a < w - 1); put(s, TOI); put(h & (z > dk - 1), X1)
    for x in (-60, -38, -18, 2, 24, 44): put(h & (abs(f - x) < .4) & (z > 4.8), X3)
    put(h & (abs(z - 11.4) < .6) & (np.mod(f + 80, 4) < 1.1) & (f > -40) & (f < 42), DEN); sao(put, h, 51, 13, f, z, 3.4); put(h & (abs(f - 61) < 1.6) & (abs(z - 14.4) < 1.3), DEN)
    for x0, x1 in ((-34, -24), (-14, -4)): m = h & (f > x0) & (f < x1) & (z > 9) & (z < 14.2); put(m, K3); put(m & (f > x0 + 1) & (f < x1 - 1) & (z > 10) & (z < 13.4), DEN)
    put(h & (f > -46) & (f < 40) & (z > dk - 2.6) & (z < dk - 1), 19)
    # mui: tam chan song chu V, neo, coc buoc; o phong thang dung giua hai gia ten lua
    v = f + a * .9; put((abs(v - 60) < .8) & (a < w - .8) & (z > 16) & (z < dk + 2), X1)
    for x, u in ((66, 0), (55, 4), (55, -4)): put((np.hypot(f - x, y - u) < 1.1) & (z > 15) & (z < dk + 1.5), X1)
    q = hop(put, p, 14, 50, -3.8, 3.8, 14, 18.6, .1, (K3, K3, K4)); put(q & (z > 17.6) & (np.mod(f - 14, 4.4) < 3.4) & (np.mod(y + 3.8, 3.8) < 2.9) & (f > 15) & (f < 49), X3)
    # gia phong nghieng, tam chan lua, ten lua
    for t in (-1, 1):
        zc = MZ + (f - MF) * MG; m = (f > MF + 1) & (f < MF + 30) & (abs(y - t * MY) < 4) & (z > 14) & (z < zc - 1.6); k_ = np.mod(f - MF, 9); m &= (z > zc - 3.2) | (abs(k_ - 4) < .8) | (abs(k_ - 4 - (z - 17)) < .7); put(m, X2); put(m & (z > zc - 3.2), X1)
        m = (f > MF - 3.6 + (z - 15) * -.12) & (f < MF - 1.8 - (z - 15) * .12) & (abs(y - t * MY) < 5) & (z > 15) & (z < 25); put(m, X2); put(m & (z > 23.8), 19)
        if may: ten_lua(put, p, MF, t * MY, MZ, MG)
        else: put((abs(abs(y - t * MY) - 2) < .7) & (f > MF + 2) & (f < MF + 29) & (z > zc - 2) & (z < zc - .7), X1)
    # thap chi huy bac thang
    q = hop(put, p, -44, 5, -13, 13, 14, 20.4, .1, (TOI, K2, K3)); m = q & (a > 11.6) & (z > 16.6) & (z < 18.4); put(m & (np.mod(f + 50, 4.4) < 1.6), DEN)
    q = hop(put, p, -16, 5, -10.8, 10.8, 20, 27, .16, (K1, K2, K3)); m = q & (z > 23) & (z < 24.6) & ((a > 9) | (f > 3)); put(m & (np.mod(f + y + 60, 3.4) < 1.6), DEN)
    e = z - 27; q = (f > -14.4 + e * .1) & (f < 3.6 - e * .3) & (a < 9.4 - e * .14) & (f + a < 9.6 - e * .3) & (z > 27) & (z < 33.4); put(q, K2); o = (a > 8.2 - e * .14) | (f > 2.4 - e * .3) | (f + a > 8.2 - e * .3); g = q & o & (z > 29.2) & (z < 31.6) & (f > -8); put(g, KINH); put(g & (np.mod(f * .7 + a * .7 + 40, 2.9) < .6), DEN); put(q & o & (z > 31.8) & (z < 32.8), 19); put(q & (z > 32.6), K1); put(q & o & (z < 28.4), K4)
    q = hop(put, p, -14, -1.6, -5.8, 5.8, 33, 42, .2, (K1, K2, K3)); put(q & (z > 36) & (z < 39) & (a > 2.8) & (f > -10) & (f < -6), TOI); sao(put, q & (a > 3.6), -8, 37.4, f, z, 2.3)
    for t in (-1, 1): put((abs(f + 8) < 3) & (a < 10.6) & (a > 4) & (abs(z - 35) < .7), K3); cau(put, p, -8, t * 9, 36.6, 2.2); put((np.hypot(f + 9, y - t * 11.6) < 3) & (z > 26) & (z < 28), K3); ak(put, p, -9, t * 11.6, 27.4)
    put(seg(p, None, (-8, 0, 41), (-8, 0, 55), 1.2), K4); m = (abs(f + 6 + (z - 48) * .2) < .8) & (a < 8.4) & (abs(z - 48) < 3); put(m, X1); put(m & ((np.mod(y + 20, 2.8) < 1.2) & (np.mod(z, 2.2) < 1.1)), DEN); put(m & (abs(abs(z - 48) - 2.6) < .5), 19)                           # ra-da luoi lon
    put((abs(z - 53) < .5) & (abs(f + 8) < .7) & (a < 3.6), TOI); d = np.sqrt((f - 1)**2 + y**2 + (z - 33.4)**2); put((d < 3.8) & (z > 33), X1); put((d < 3.8) & (z > 33) & (z < 34.2), TOI)
    # khoi ong khoi va cot sau
    q = hop(put, p, -34, -18, -8.4, 8.4, 20, 30, .16, (K1, K2, K3)); put(q & (z > 29) & (a < 5) & (f > -31) & (f < -21), DEN); put(q & (z > 26.6) & (z < 28.6), 19); put(q & (a > 6.4) & (z > 21.6) & (z < 25.4) & (np.mod(f + 40, 2.4) < 1.1) & (f > -31) & (f < -21), DEN)
    for t in (-1, 1): put(seg(p, None, (-26, t * 2.6, 29), (-28, t * 2.6, 35), 2), X3); put(seg(p, None, (-27.6, t * 2.6, 34), (-28.4, t * 2.6, 36.4), 1.4), DEN)
    q = hop(put, p, -43, -36, -5, 5, 20, 31, .14, (K1, K2, K3)); put(seg(p, None, (-39.6, 0, 30), (-39.6, 0, 41), .9), K4); k = np.hypot(f + 39.6, z - 37); m = (abs(y) < 6.4) & (abs(z - 37 - abs(y) * .12) < 1.5) & (abs(f + 38.2) < .8); put(m, X1); put(m & (np.mod(y + 20, 2.4) < .9), TOI); put((np.hypot(f + 39.6, y) < 2.4) & (z > 30) & (z < 33.4), X1)
    # san dap sau: vong trang, sao; hai AK-630
    c = np.hypot(f + 61, y); g = q0 = (z > 10.4) & (z < 11.4) & (a < w - 1) & (f < -48); put(g, TOI); put(g & (abs(c - 8.6) < 1), 44); u, v = f + 61, y; t = np.arctan2(v, u); put(g & (c < np.minimum(7 * .42 / np.maximum(np.cos((t + np.pi / 5) % (2 * np.pi / 5) - np.pi / 5), .3) * 1.12, 7)), 19); put(g & (abs(a - 12) < .5) & (f > -70), 150)
    for t in (-1, 1): ak(put, p, -43.6, t * 9.4, 20)
    return C, (f, y), 0.

def qua():
    f, y, z = p = grid(3, 40, 9, -5, 9); C = np.zeros(f.shape, np.uint8); ten_lua(painter(C), p, 0, 0, 0); return C, (f, y), -5.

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

if __name__ == '__main__':
    nn = np.array(json.load(open(sys.argv[1]))['nn']); o = sys.argv[2]; X = sys.argv[3:] or ['svsub', 'svhyd', 'svtrs', 'svdrd']
    if 'svsub' in X: emit(o, nn, 'svsub', *tau_ngam())
    if 'svhyd' in X: emit(o, nn, 'svhyd', *bo_cap()); emit(o, nn, 'svhydtur', *thap_flak())
    if 'svtrs' in X: emit(o, nn, 'svtrs', *dem_khi())
    if 'svdrd' in X: LB.VOX = BR.VOX = 1.6; emit(o, nn, 'svdrd', *chien_ham()); emit(o, nn, 'svdrdwo', *chien_ham(0)); emit(o, nn, 'svdms', *qua())      # dai 150 don vi: o khoi to hon de khong qua 255
    F = lambda *v: ','.join(str(round(6.034 * x)) for x in v); print('  FLH svhyd', F(19.5, 3, ZF + 19.8), 'TurretOffset', F(TF), 'svdrd', F(MF, MY, MZ), 'svsub', F(46, 0, 9))
