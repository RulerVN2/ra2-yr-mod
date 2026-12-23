"""Krechet (ID SCHP, truoc la Siege Chopper): truc thang phong khong, ha xuong thi thanh khau phao. Tac tu dau, khong dung khoi cua game goc hay cua mod nao.
Giu net nhan ra ngay cua Siege Chopper: than kieu Hind, hai cua hut gio mau phe, ba chan chong, canh quat gap lai de nhuong cho cho nong phao.
Nang len: hai buong lai ma vat, bon ong ten lua duoi moi canh, khau phao 152 mm nam doc lung khi bay va dung len khi ha xuong.
Hoat anh mo chan dung chung cac khoi nay nen khong lech mot diem anh nao so voi xe. Don vi do la don vi game, f huong ra truoc.
Chay: python3 tools/make_krechet.py <data.json co nn, pal> <thu_muc_ra>
"""
import json, struct, sys
import numpy as np
import make_linebacker as L
from make_linebacker import I, grid, painter
from make_bradley import seg
from make_f22 import shell
from make_rhino import olive, star
from polish_abrams import load, save

DET = 1 / 12                                            # ti le ma game nhan vao do doi trong HVA
MF, MZ, ZR = 4.6, 30.0, 26.6                            # truc canh quat: f, cao khi bay, cao khi da thu
BL, NB = 41.0, 5                                        # canh quat: dai, so canh
TF, TY, TZ = -51.0, 3.6, 21.0                           # truc canh quat duoi
GP, GE, GL = (-3.0, 32.4), np.radians(29), 41.0         # khau phao: truc nang, goc nang, dai
SP, SE = (-3.0, 25.0), np.radians(182.5)                # khi bay: ha thap, nam doc duoi
PF, PY, PZ = 9.6, 17.2, 9.0                             # mieng ong ten lua
FOLD = [(1, 25), (1, 16), (-1, 10), (-1, 18), (1, 7)]    # canh quat gap: ben, goc lech so voi duoi

def gun_tip(): return GP[0] + GL * np.cos(GE), 0., GP[1] + GL * np.sin(GE)

def oct_(a, z, w, zb, zt, k=1.5):
    c, h = (zb + zt) / 2, np.maximum((zt - zb) / 2, .01); u, v = a / np.maximum(w, .01), abs(z - c) / h; return np.maximum(np.maximum(u, v), (u + v) / k)

def gun(put, p, piv, th):
    """khau phao, dung duoc o moi goc nang; v luon huong len"""
    f, y, z = p; a = abs(y); s = 1 if np.cos(th) > 0 else -1; u = (f - piv[0]) * np.cos(th) + (z - piv[1]) * np.sin(th); v = s * (-(f - piv[0]) * np.sin(th) + (z - piv[1]) * np.cos(th)); c = np.hypot(a, v)
    q = (u > -8.6) & (u < 6.4) & (oct_(a, v, 3.5, -3, 3) < 1); put(q, 92); put(q & (v > 2), 89); put(q & (v < -2), 95); put(q & (u < -7.6), 57); put(q & (abs(u + 3) < .45), 57)      # khoi khoa nong
    t = q & (u > -2) & (u < 5.2) & (a > 2.4) & (abs(v) < 2.1); put(t, 21); put(q & (u > -6.6) & (u < -4) & (v > 2) & (a < 2), 57)
    for k in (-1, 1): q = (u > 3) & (u < 17.6) & (np.hypot(y - k * 1.5, v - 2.3) < 1.05); put(q, 55); put(q & (v > 2.9), 52); put(q & (abs(u - 17) < .7), 57)                     # xi lanh giam giat
    q = (u > 5) & (u < GL) & (c < I(u, [5, 14, GL], [2.35, 1.8, 1.55])); put(q, 92); put(q & (v > .7), 89); put(q & (v < -.8), 95)
    q = (u > 5.6) & (u < 13.6) & (c < 2.6); put(q, 93); put(q & (v > 1.2), 90); put(q & (np.floor(u / 1.6) % 2 == 0), 57)
    q = (u > 22) & (u < 27.6) & (c < 2.3); put(q, 91); put(q & (v > 1), 88); put(q & ((u < 22.7) | (u > 26.9)), 57)                                                              # bau hut khoi
    q = (u > GL - 5.4) & (u < GL) & (a < 3) & (abs(v) < 1.9); put(q, 56); put(q & (v > 1), 52); put(q & ((abs(u - GL + 3.6) < .55) | (abs(u - GL + 1.5) < .55)) & (a > 1.2), 62); put((u > GL - 1) & (c < 1) & (u < GL), 62)

def blade(put, p, ang, droop, z0, R=BL, wd=1.75):
    f, y, z = p; c, s = np.cos(ang), np.sin(ang); r = (f - MF) * c + y * s; w = -(f - MF) * s + y * c; h = z - z0 + r * droop
    q = (r > 2) & (r < R) & (abs(w) < np.where(r < 7, .95, wd)) & (abs(h) < .62); put(q, 58); put(q & (abs(w) < .5), 56); put(q & (r > R - 4.4) & (r < R - 2.2), 53)

def hub(put, p, z0):
    f, y, z = p; r = np.hypot(f - MF, y); put((r < 3.2) & (abs(z - z0) < 1.3), 57); put((r < 2.2) & (z > z0) & (z < z0 + 2.2), 54); put((r < 1.2) & (z > z0 + 1) & (z < z0 + 2.4), 52)
    for k in range(NB): t = 2 * np.pi * k / NB; put(np.hypot(f - MF - 3.4 * np.cos(t), y - 3.4 * np.sin(t)) + abs(z - z0) * .8 < 1.5, 55)

def airframe(p, legs):
    """than may bay; legs 0 = chan gap sat bung, 1 = chong han xuong dat"""
    f, y, z = p; a = abs(y); s_ = np.sign(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    F = [-54, -44, -30, -20, -12, 10, 24, 34, 41]; w = I(f, F, [1.8, 2.5, 3.5, 5.6, 8.4, 8.6, 8, 6.4, 2.6]); zb = I(f, F, [12, 10.6, 9, 7.6, 5.8, 5.2, 5.2, 6.2, 8.8]); zt = I(f, F, [16.4, 16.4, 17, 18.6, 21, 22, 18, 14.8, 12.4])
    # than: hop giap vat canh, bung tham, noc sang, duong gan
    r = oct_(a, z, w, zb, zt); b = (f > -54) & (f < 41) & (r < 1); c = (zb + zt) / 2; k = (z - c) / ((zt - zb) / 2); sk = b & (r > 1 - 1.25 / np.maximum(np.minimum(w, (zt - zb) / 2), 1))
    put(b, 92); put(sk & (k > .52), 90); put(sk & (abs(k) <= .52), 92); put(sk & (k < -.45), 94); put(sk & (k < -.8), 95); put(sk & (abs(k - .5) < .11) & (f < 26), 88)
    for q in (-46.5, -38, -29, -21, -13): put(sk & (abs(f - q) < .4), 57)
    for q in (-33.5, -25): put(sk & (abs(f - q) < 1.3) & (k > .3), 21)                                                # hai khoanh son mau phe quanh duoi, net cua Siege Chopper
    # cua khoang, gan giap hong, sao vang tren mang mau phe
    d = sk & (f > -11) & (f < -1) & (abs(k) < .62); put(d & ((f < -10.2) | (f > -1.8) | (abs(f + 6) < .4)), 57); q = sk & (f > 1) & (f < 10.4) & (abs(k) < .62); put(q, 22); put(q & (k > .42), 20); put(sk & star(f - 5.7, z - 13.4, 3.5) & (f > 1) & (f < 10.4), 179); put(q & ((f < 1.8) | (f > 9.6)), 57)
    # mui: chop ra da, khe quang, can khong toc
    q = b & (f > 35.4); put(q, 56); put(q & (k > .35), 53); put(b & (abs(f - 35.4) < .5), 57); q = np.sqrt((f - 33.6)**2 + y**2 + (z - 5.6)**2) < 3; put(q, 57); put(q & (z > 6.4), 54); put(q & (f > 35.2) & (a < 1.6) & (z < 6.4), 200)
    put(seg(p, None, (34, 5.2, 13), (45, 5.2, 13), .5), 56)
    # hai buong lai bac: khung thep, kinh toi, mot vet sang tren kinh
    for f0, z0, L_, hh, ww in ((28.6, 14.4, 7.2, 6.2, 5), (18, 17.2, 7.4, 7, 5.4)):
        r = np.maximum(np.maximum(abs(f - f0) / L_ + np.clip(z - z0, 0, 9) / hh * .62, a / ww + np.clip(z - z0 - 1, 0, 9) / hh * .42), (z - z0) / hh); q = (r < 1) & (z > z0 - 3); e = q & (r > .8); put(q, 91); put(e & (z > z0 + hh - 1.1), 89)
        g = q & (z > z0 + .8) & (z < z0 + hh - .9) & (r > .7); put(g, 60); put(g & (z > z0 + hh * .55), 58); put(g & (f > f0 + 1.5) & (abs(y + 1.9) < .7), 54); put(g & ((abs(f - f0) < .45) | (abs(a - ww * .62) < .4)), 92)
    # than dong co hai ben noc, cua hut gio mau phe co nam loc bui, ong xa vat ra ngoai
    for s in (-1, 1):
        cy, cz = 6.1, 22.4; d = np.hypot(y - s * cy, (z - cz) * 1.05); R = I(f, [-17, -12, 8, 14], [2.8, 4.3, 4.6, 4.3]); q = (f > -16.6) & (f < 14) & (d < R); t = np.clip((z - cz) / R, -1, 1)
        put(q, 92); put(q & (t > .45), 89); put(q & (t > .8), 88); put(q & (t < -.3), 94); put(q & (abs(f + 2) < .4), 57); put(q & (abs(f + 11) < .4), 57); v = q & (f > -9.6) & (f < -3.6) & (t > .1) & (t < .8); put(v & (np.floor(f / 1.1) % 2 == 0), 57)
        q = (f > 8.4) & (f < 15.4) & (d < 5.1); put(q, 21); put(q & (t > .5), 19); put(q & (t < -.4), 24); put(q & (f < 9.2), 57); put((f > 14) & (f < 16) & (d < 3.9), 62); q = (np.hypot(d, f - 14) < 3); put(q & (f > 14), 55); put(q & (f > 14) & (z > cz + .6), 52)
        q = seg(p, None, (-13, s * 7, 22.4), (-18.6, s * 10.6, 21.8), 2.5); put(q, 57); put(q & (z > 23), 54); put(seg(p, None, (-18, s * 10.2, 21.9), (-20, s * 11.4, 21.6), 1.4), 62)
    # bo truc giua hai dong co
    q = (f > -2) & (f < 11) & (a < 3.6 - np.clip(z - 24, 0, 9) * .35) & (z > 18) & (z < 25.6); put(q, 93); put(q & (z > 24.7), 90); q = (f > -12) & (f <= -1) & (a < 5.6) & (z > 17) & (z < 23); put(q, 94); put(q & (z > 22.2), 57)
    # canh ngan xuoi xuong, tam dau canh mau phe
    zw = 14.8 - (a - 7) * .16; q = (a > 6) & (a < 23.6) & (f > -9.6 + (a - 7) * .2) & (f < 4.6 - (a - 7) * .22) & (abs(z - zw) < 1.15); put(q, 92); put(q & (z > zw + .3), 89); put(q & (z > zw + .3) & (abs(a - 12) < .4), 57); t = q & (a > 13.6) & (a < 16.4) & (z > zw + .3); put(t, 21)
    q = (abs(a - 23.6) < .9) & (f > -9.6) & (f < 4) & (z > 8.8) & (z < 15.4 - np.clip(f, 0, 9) * .6); put(q, 21); put(q & (z > 14), 19); put(q & (abs(f + 3) < .5), 57)
    # hop ten lua hai nhan hai duoi moi canh: mieng ong toi, dau dan lo ra
    q = (oct_(abs(a - PY), z, 4.6, PZ - 4, PZ + 4, 1.72) < 1) & (f > -10.6) & (f < PF); put(q, 93); put(q & (z > PZ + 3), 90); put(q & (z < PZ - 3), 95); put(q & ((abs(f + 6.4) < .45) | (abs(f - 5.4) < .45)), 57); put(q & (f > PF - .9), 57); put(q & (f < -9.8), 57); t = q & (abs(a - PY) > 3.4) & (f > -5) & (f < 4) & (abs(z - PZ) < 1.6); put(t, 21)
    for i in (-2.1, 2.1):
        for j in (-1.9, 1.9):
            d = np.hypot(a - PY - i, z - PZ - j); put((d < 1.75) & (f > PF - 1.4) & (f < PF + .2), 62); put((d < 1.15 - np.clip(f - PF + .4, 0, 9) * .55) & (f > PF - 2) & (f < PF + 1.4), 48); put((d < 1.3) & (f < -9.8) & (f > -11), 62)
    # duoi: canh dung vat, canh ngang dau mau phe
    x = -43 - (z - 15) * .55; q = (a < 1.1) & (z > 14) & (z < 28.6) & (f < x) & (f > x - 8.6 + np.clip(z - 22, 0, 9) * .3); put(q, 92); put(q & (f > x - 1.2), 89); t = q & (z > 23); put(t, 21); put(t & (z > 27.6), 19); put(q & (abs(z - 23) < .5), 57); put(q & star(f + 50 + 0 * z, z - 19.2, 2.2), 179)
    zs = 14.4; q = (a > 1) & (a < 12.6) & (f < -41 - a * .32) & (f > -48.4 - a * .12) & (abs(z - zs) < .85); put(q, 92); put(q & (z > zs), 89); t = q & (a > 8.4); put(t, 21); put(t & (z > zs), 20)
    put(seg(p, None, (TF, 0, TZ), (TF, TY - .8, TZ), 1.4), 57); put(seg(p, None, (-50, 0, 12), (-53, 0, 8.4), .7), 57)
    # chan: ong thuy luc, dam de
    e = legs
    for s in (-1, 1):
        A, B = (-5.6, s * 8.6, 7), np.array([-5.6 - 3 * e, s * (11.4 + 9.6 * e), 5.4 - 3.4 * e]); put(seg(p, None, A, B, 1.5), 55); put(seg(p, None, A, A + (B - A) * .55, 2.1), 92); put(seg(p, None, (1.6, s * 8, 7), B, .85), 53); foot(put, p, B)
    A, B = (30.6, 0, 6.6), np.array([31 + 5.6 * e, 0, 5.4 - 3.4 * e]); put(seg(p, None, A, B, 1.5), 55); put(seg(p, None, A, A + (B - A) * .5, 2.1), 92); foot(put, p, B)
    return C, put

def foot(put, p, B):
    f, y, z = p; r = np.hypot(f - B[0], y - B[1]); h = z - B[2]; q = (r < 3.9 - np.clip(h, 0, 9) * 1.3) & (h > -1.7) & (h < 1.4); put(q, 93); put(q & (h > .4), 90); put(q & (h < -1), 57); put((r < 1.4) & (h > 0) & (h < 2), 57)

def body(legs=0., stow=True, ring=False, fold=False):
    p = grid(56, 46, 25, 0, 34); C, put = airframe(p, legs)
    if stow: gun(put, p, SP, SE); q = (abs(p[0] - SP[0]) < 3.4) & (abs(p[1]) < 4.4) & (p[2] > 21) & (p[2] < 26.6); put(q & (abs(p[1]) > 3.3), 57)
    if ring: r = np.hypot(p[0], p[1]); put((r < 6.6) & (p[2] > 22) & (p[2] < 26.2), 57); put((r < 5.6) & (p[2] > 25.4) & (p[2] < 27), 54)
    if fold: folded(put, p)
    return olive(C), (p[0], p[1]), 0.

def blades(k):
    """vi tri nam canh khi gap k phan (0 dang quay, 1 da xep doc hai ben duoi): goc, do ru, cao, nua be rong"""
    o = []
    for i, (s, g) in enumerate(FOLD):
        a0 = 2 * np.pi * i / NB; a1 = np.pi + s * np.radians(g); a1 = (a1 - a0 + np.pi) % (2 * np.pi) - np.pi + a0; o.append((a0 + (a1 - a0) * k, .012 + k * .12, MZ + (ZR - 2 - MZ) * k, 1.75 - .45 * k))
    return o

def folded(put, p):
    hub(put, p, ZR - 2)
    for a, d, z, w in blades(1.): blade(put, p, a, d, z, BL - 3, w)

def rotor():
    f, y, z = grid(44, 44, 44, -3, 4); p = (f + MF, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    for k in range(NB): blade(put, p, 2 * np.pi * k / NB, .012, 0)
    hub(put, p, 0); put((np.hypot(f, y) < 1.5) & (z < 0), 57); return C, (f, y), -3.

def tail_rotor():
    f, y, z = grid(11, 11, 1.4, -11, 11); C = np.zeros(f.shape, np.uint8); put = painter(C); r = np.hypot(f, z)
    for k in range(4): t = np.pi * k / 2; u, w = f * np.cos(t) + z * np.sin(t), -f * np.sin(t) + z * np.cos(t); q = (u > 0) & (u < 10) & (abs(w) < 1.15) & (abs(y) < .55); put(q, 58); put(q & (u > 7.4), 54)
    put((r < 1.8) & (abs(y) < 1.2), 55); return C, (f, y), -11.

def turret(gun_on=True):
    p = f, y, z = grid(13, 37, 9, 26, 56); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    q = (np.hypot(f, y) < 6.4) & (z < 28); put(q, 93); put(q & (z > 27.1), 90); put(q & (np.hypot(f, y) > 5.5) & (np.floor(np.arctan2(y, f) * 12 / np.pi) % 2 == 0), 57)
    k = z - 27.4; q = (a > 3.5) & (a < 6.4) & (k > 0) & (f > -9 + k * .35) & (f < 5.4 - k * .55) & (z < 36.4); o = q & (a > 5.3); put(q, 92); put(o, 91); put(q & (z > 35.4), 89); t = o & (z > 29.6) & (z < 34.6) & (f > -6.4) & (f < 1.6 - k * .2); put(t, 21); put(t & ((abs(z - 30) < .45) | (f < -6)), 57)   # hai ma phao
    q = (abs(f + 7.6) < 1.5) & (a < 6.2) & (z > 27.4) & (z < 32.4); put(q, 93); put(q & (z > 31.6), 89); put((np.hypot(f - GP[0], z - GP[1]) < 1.4) & (a < 6.9), 55)
    if gun_on: gun(put, p, GP, GE)
    q = (abs(f - 2.4) < 1.7) & (abs(y - 5.4) < 1.5) & (z > 34) & (z < 38); put(q, 57); put(q & (z > 37.2), 54); put(q & (f > 3.4) & (abs(y - 5.4) < .9) & (z > 35) & (z < 37.2), 62)
    return olive(C), (f, y), 26.

# ---------- xuat file ----------
def rz(t): c, s = np.cos(t), np.sin(t); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.]])
def ry(t): c, s = np.cos(t), np.sin(t); return np.array([[c, 0, s], [0, 1., 0], [-s, 0, c]])

NF = 4                                                  # khung quay
def spin(i): return [(np.eye(3), (0, 0, 0)), (rz(2 * np.pi / NB * i / NF), (MF, 0, MZ)), (ry(np.pi / 2 * i / NF), (TF, TY, TZ))]

def write(out, nn, name, parts, frames):
    """parts: [(ten, C, fy, z0)]; frames: danh sach [(R, T)] theo tung khung"""
    head, T0 = load('assets/usa_t2/usapch.vxl'); hh = head[:802]; t0 = T0[0][0]; n = len(parts); V = []; H = b''
    for i, (nm, C, (f, y), z0) in enumerate(parts):
        d = np.array(C.shape); assert d.max() < 256; mn = np.array([f.min() - .5 / L.VOX, y.min() - .5 / L.VOX, z0]); V.append((t0[:12] + struct.pack('<f', DET) + t0[16:64] + struct.pack('<6f', *mn, *(mn + d / L.VOX)) + bytes(int(q) for q in d) + t0[91:], shell(C, nn))); H += nm.encode().ljust(16, b'\0') + struct.pack('<3I', i, 1, 0)
    hd = bytearray(hh + H); hd[20:28] = struct.pack('<2I', n, n); save(f'{out}/{name}.vxl', bytes(hd), V)
    open(f'{out}/{name}.hva', 'wb').write(bytes(16) + struct.pack('<2I', len(frames), n) + b''.join(q[0].encode().ljust(16, b'\0') for q in parts) + b''.join(struct.pack('<12f', *(v for r in range(3) for v in (*R[r], T[r] / DET))) for fr in frames for R, T in fr)); print(name, [len(v) for _, v in V])

# ---------- hoat anh mo chan (SHP bang mau don vi) ----------
KF, CV, AN = 22, (190, 150), (95, 74)                   # so khung, co canvas, diem goc cua xe tren canvas
OK = np.array([*range(40, 80), *range(80, 96), *range(176, 180)]); SMO = lambda x, a, b: float(np.clip((x - a) / (b - a), 0, 1)**2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1)))

def cloud(C, fy, z0, nn):
    V = shell(C, nn); d = np.array(C.shape); mn = np.array([fy[0].min() - .5 / L.VOX, fy[1].min() - .5 / L.VOX, z0]); k = np.array(list(V)); v = np.array(list(V.values())); return mn + (k + .5) / L.VOX, v[:, 0], nn[np.minimum(v[:, 1], 243)]

def draw(cl, pal, a=np.pi / 4, el=.5):
    """chieu nhu game: cung goc nhin, cung cach to sang voi anh xem truoc cua cac xe"""
    W, H = CV; ch = np.sqrt(1 - el * el); P = np.concatenate([c[0] for c in cl]) @ rz(a).T; C = np.concatenate([c[1] for c in cl]); N = np.concatenate([c[2] for c in cl]) @ rz(a).T
    b = np.clip(.7 + .52 * N[:, 2] + .36 * N[:, 1] - .38 * N[:, 0], .4, 9); b = np.where(C >= 176, np.maximum(b, 1.05), b); idx = OK[((np.clip(pal[C] * b[:, None], 0, 255)[:, None] - pal[OK][None])**2 @ [.3, .5, .2]).argmin(1)]; t = (C >= 16) & (C < 32); idx[t] = np.clip(np.round(32 - b[t] * (32 - C[t])), 16, 31)
    X, Y, Z = P.T; sx, sy, d = AN[0] + X, AN[1] + Y * el - Z * ch, ch * Y + el * Z; im = np.zeros((H, W), np.uint8); zb = np.full((H, W), -1e9); r = .72
    for ox in range(-1, 2):
        for oy in range(-1, 2):
            x = np.round(sx).astype(int) + ox; y = np.round(sy).astype(int) + oy; k = (abs(x - sx) <= r) & (abs(y - sy) <= r) & (x >= 0) & (x < W) & (y >= 0) & (y < H); o = np.nonzero(k)[0][np.argsort(d[k], kind='stable')]; o = o[d[o] > zb[y[o], x[o]]]; zb[y[o], x[o]] = d[o]; im[y[o], x[o]] = idx[o]
    sh = np.zeros((H, W), np.uint8); x = np.floor(AN[0] + X + .5 * Z).astype(int); y = np.floor(AN[1] + Y * el + .12 * Z).astype(int); k = (x >= 0) & (x < W) & (y >= 0) & (y < H); sh[y[k], x[k]] = 1; return im, sh

def deploy_frame(a):
    i, nj = a; J = json.load(open(nj)); nn, pal = np.array(J['nn']), np.array(J['pal'], float); t = i / (KF - 1); e, k, g = SMO(t, 0, .42), SMO(t, .40, .72), SMO(t, .62, 1.); cl = [cloud(*body(e, False), nn), ]
    q, c, n = cloud(*tail_rotor(), nn); R = ry(np.pi / 2 * (i % NF) / NF * (t < .4)); cl.append((q @ R.T + [TF, TY, TZ], c, n @ R.T))
    p = grid(48, 50, 46, 20, 60); C = np.zeros(p[0].shape, np.uint8); put = painter(C); hub(put, p, MZ + (ZR - 2 - MZ) * k); sp = 2 * np.pi / NB * (i * .28 if t < .4 else 0)
    for an, dr, z, w in blades(k): blade(put, p, an + sp, dr, z, BL - 3 * k, w)
    cl.append(cloud(C, p[:2], 20, nn))
    q, c, n = cloud(*turret(gun_on=False), nn); q = q - [0, 0, 11 * (1 - SMO(t, .5, .8))]; m = (q[:, 2] > 22); cl.append((q[m], c[m], n[m]))
    p = grid(56, 40, 5, 15, 78); C = np.zeros(p[0].shape, np.uint8); u = SMO(t, .5, .8); gun(painter(C), p, (GP[0], SP[1] + (GP[1] - SP[1]) * u), SE + (GE - SE) * g); cl.append(cloud(olive(C), p[:2], 15, nn)); return draw(cl, pal)

def deploy(out, nj):
    from multiprocessing import Pool; from make_wrecks import write_shp
    with Pool(4) as p: r = p.map(deploy_frame, [(i, nj) for i in range(KF)], 1)
    write_shp(f'{out}/svkrcdep.shp', [a for a, _ in r] + [b for _, b in r]); print('svkrcdep', 2 * KF)

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); one = [[(np.eye(3), (0, 0, 0))]]
    write(out, nn, 'svkrc', [('Body', *body()), ('Rotor', *rotor()), ('Tail', *tail_rotor())], [spin(i) for i in range(NF)])
    write(out, nn, 'svkrd', [('Body', *body(1., False, True, True)), ('Tail', *tail_rotor())], [[one[0][0], spin(0)[2]]]); write(out, nn, 'svkrdtur', [('Gun', *turret())], one)
    deploy(out, nj)
    for n, q in (('Primary', (PF + 2, PY, PZ)), ('Secondary', gun_tip())): print(n, *(round(6.034 * v) for v in q), sep=',')
