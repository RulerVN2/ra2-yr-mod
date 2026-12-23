"""War Miner (ID HARV, hinh SVHRV) va Chrono Miner (ID CMIN, hinh ALCMN), tac tu dau, khong dung khoi cua game goc hay cua mod nao.
Giu net nhan ra cua ban goc. War Miner: xich, thung quang vang nau co suon, buong lai lech mot ben mau phe, tay bang tai gau xuc ben kia, sung tren noc.
Chrono Miner: xich, vom kinh xanh, vanh chrono om than, trong nghien rang het be ngang truoc mui, thung hang phia sau co mui ten.
Moi xe co ban do quang (svhrvu, alcmnu: thung hat len quanh ban le duoi, cua sau mo, quang trao ra); game doi sang ban nay khi xe nam trong nha may loc (UnloadingClass).
Don vi do la don vi game, f huong ra truoc. In ra TurretOffset va diem ban (FLH).
Chay: python3 tools/make_miners.py <normals.json> <thu_muc_ra> [xac]   (xac: thap sung doi san vao vi tri, thung hang tach thanh khoi rieng cho make_wrecks.py)
"""
import json, struct, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_demo_trucks import lamp, hazard
from make_rhino import olive, star
from polish_abrams import load, save

TIP = np.radians(31)                                    # goc hat thung
OFF, GZ, GY, GF = 2.0, 32.2, 2.1, 17.4                  # thap War Miner: lech doc than, cao nong, lech nong, dau nong tinh tu truc
ORE = (178, 181, 183, 185, 186)

def tilt(f, z, h):
    """toa do trong khung cua thung khi thung quay quanh ban le h = (f, z)"""
    c, s = np.cos(TIP), np.sin(TIP); u, v = f - h[0], z - h[1]; return u * c + v * s + h[0], -u * s + v * c + h[1]

def ore(put, m, f, y, z, k=1.):
    """quang: hat vang to nho, khe toi"""
    n = np.sin(f * 2.3 * k + 1.7 * np.sin(y * 1.9 * k)) + np.sin(y * 2.6 * k + 1.3 * np.sin(z * 2.1 * k + f)) + .6 * np.sin(z * 3.1 * k + f * 1.1)
    for c, t in zip((186, 185, 183, 181, 178), (-9, -1.1, -.2, .8, 1.7)): put(m & (n > t), c)

# ------------------------------------------------------------------ War Miner
def bin_soviet(put, f, y, z, up):
    a = abs(y); w = 14.2 + np.clip(z - 13, 0, 7) * .5; w = w - np.clip(z - 24.6, 0, 9) * .9; ft = -.8 - np.clip(z - 23, 0, 9) * .35; bk = -36 + np.clip(17 - z, 0, 9) * .5 + np.clip(z - 25, 0, 9) * .3
    b = (f < ft) & (f > bk) & (a < w) & (z > 12.4) & (z < 27.4); sk = b & (a > w - 1.1); rf = b & (z > 26.4); fr = b & (f > ft - 1.1); rr = b & (f < bk + 1.2)
    put(b, 153); put(sk, 151); put(sk & (z > 24.6), 149); put(fr, 152); put(rr, 152); put(rf, 150); put(b & (z < 14), 57)
    # suon thep doc hong va mat truoc, nep giua, vien noc
    Q = (-33.6, -27, -20.4, -13.8, -7.2, -2)
    for q in Q: r = (abs(f - q) < .95) & (a > w - 1.2) & (a < w + .9) & (z > 13) & (z < 26.6) & (f > bk); put(r, 154); put(r & (z > 24.4), 148); put(r & (z < 15), 157)
    for q in (-9.4, 0, 9.4): r = (f > ft - .6) & (f < ft + .7) & (abs(y - q) < .8) & (z > 13.4) & (z < 25.6); put(r, 155)
    put(sk & (z > 13.8) & (z < 14.8), 156)
    n = np.sin(f * .83 + 2 * np.sin(z * .7)) + np.sin(z * 1.31 + 1.6 * np.sin(f * .53 + (y > 0) * 2)) ; put(sk & (n > 1.45) & (z < 21), 155); put(sk & (n < -1.6), 149); put(rf & (n > 1.5), 153)                         # vet gi, vet xuoc
    # o giua hong: mau phe mang sao; o sau: vach canh bao thap
    for q0, q1 in ((-26, -14.8),):
        t = sk & (f > q0) & (f < q1) & (z > 15.6) & (z < 24) & (abs(f + 20.4) > 1); put(t, 22); put(t & (z > 23), 20)
    t = (a > w - 1.2) & (a < w + 1.1) & (f > -24.8) & (f < -16) & (z > 15.8) & (z < 23.8) & (f > bk); put(t, 21); put(t & (z > 23), 19); put(t & star(f + 20.4, z - 19.6, 3.4), 179)
    # noc: khung thep, hai mang luoi sang quang, quang lap lanh ben duoi
    put(rf & ((a > w - 2.2) | (f < bk + 2.2) | (f > ft - 2.2) | (a < .9)), 149); g = b & (z > 25.6) & (a > 1.6) & (a < w - 2.8) & (f > -32.6) & (f < -5); put(g, 57)
    if not up: ore(put, g & (z < 26.8), f, y, z)
    put(g & (z > 26.2) & (np.floor((f + 40) / 3.1) % 2 == 0), 156); put(g & (z > 26.6) & (abs(a - 6.6) < .6), 155)
    for s in (-1, 1): put(seg((f, y, z), None, (-31, s * 10.6, 27.4), (-5, s * 10.6, 27.4), .75), 153)
    # vach sau: cua xa ban le tren, vach canh bao, den
    if up:
        m = b & (f < bk + 5) & (a < 11.4) & (z > 13.8) & (z < 24); put(m, 62); ore(put, b & (f < bk + 8) & (a < 11.4) & (z > 13.8) & (z < 18.6 + np.sin(y * .9) * .9), f, y, z)
    else:
        t = rr & (a < 11.4) & (z > 14.6) & (z < 23.8); put(t, 154); put(t & (abs(a - 10.8) < .6), 57); hazard(put, rr & (a < 10) & (z > 15.4) & (z < 18), y + z); put(rr & (a < 9) & (abs(z - 21) < 1.6), 22)
    for s in (-1, 1): put((f < bk + .4) & (f > bk - .8) & (abs(y - s * 13) < 1.2) & (abs(z - 16.4) < 1), 200)
    for s in (-1, 1): put(seg((f, y, z), None, (-34.6, s * 9.6, 25), (-34.6, s * 9.6, 27.8), .9), 57)

def war(up=False):
    f, y, z = grid(41, 41, 22, 0, 47 if up else 31); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    put((a < 11) & (z > 3.6) & (z < 12.6) & (f > -32) & (f < 24), 57); tracks(put, f + 3, a, z, 28.6, (-17.4, -8.7, 0, 8.7, 17.4), 10.8, 17.6)
    for k in (-17.4, -8.7, 0, 8.7, 17.4): r = np.hypot(f + 3 - k, z - 4.2); w = (a > 16.8) & (a < 18.3); put(w & (r < 4), 57); put(w & (r < 3.1), 91); put(w & (r < 3.1) & (z > 5.3), 89); put(w & (r < 1.8), 94); put(w & (r < .9), 88)
    # chan xich day, vat hai dau
    fz = I(f, [-34, -30, 21, 26.4], [9.6, 12, 12, 8.6]); m = (f > -34) & (f < 26.4) & (a > 9.4) & (a < 18.4) & (z > fz - 1.6) & (z < fz + .9); put(m, 92); put(m & (z > fz), 90); put(m & (a > 17.6), 88)
    for q in (-24, -12, 12): put(m & (abs(f - q) < .4), 57)
    # khoi may giua hai ben: hop thap ben phai, luoi tan nhiet, hai ong xa
    m = (f > -.4) & (f < 13) & (y > -15.4) & (y < 1) & (z > 11) & (z < 23.4 - np.clip(-12 - y, 0, 9) * .8 - np.clip(f - 9, 0, 9) * .5); sk = m & (y < -14.2 + np.clip(z - 20, 0, 9) * .8); tp = m & (z > 22.3 - np.clip(-12 - y, 0, 9) * .8 - np.clip(f - 9, 0, 9) * .5); put(m, 92); put(tp, 89); put(sk, 91)
    g = sk & (f > 1.6) & (f < 11) & (z > 13.4) & (z < 19.4); put(g, 57); put(g & (np.floor(z / 1.2) % 2 == 0), 94)
    for q in (3.2, 7.4): c = np.hypot(f - q, y + 13.2); h = 29.4; put((c < 1.35) & (z > 18) & (z < h), 57); put((c < 1.9) & (z > 21.4) & (z < 25.8), 54); put((c < 1.9) & (z > 21.4) & (z < 25.8) & (np.floor(z / 1.1) % 2 == 0), 60); put((c < .8) & (z > h - .9) & (z < h), 62)
    # buong lai ben trai: khoi vat mui mau phe, khung thep, khe kinh boc giap
    ft = 24.6 - np.clip(z - 15, 0, 5) * .28 - np.clip(z - 18.6, 0, 9) * .72; wi = 15.8 - np.clip(z - 19, 0, 9) * .36; ct = 25.4; b = (f > 1.4) & (f < ft) & (y > 1.6) & (y < wi) & (z > 10.6) & (z < ct); fr = b & (f > ft - 1.2); so = b & (y > wi - 1.1); si = b & (y < 2.8); rf = b & (z > ct - 1); put(b, 92); put(so | si, 22); put(fr, 21); put(rf, 20)
    put((so | si | fr) & (z < 14.6), 92); put((so | fr) & (abs(z - 14.6) < .5), 88); put(so & (f < 8) & (z > 21.6) & (z < 23), 20); put((so | fr) & (abs(f - ft) < 1.2) & (y > wi - 1.4), 23)
    g = fr & (z > 18.4) & (z < 23.2) & (y > 3) & (y < 14.2); put(g, 57); g2 = g & (z > 19.4) & (z < 22.4) & (abs(y - 8.4) > .7) & (y > 3.8) & (y < 13.4); put(g2, 197); put(g2 & (z > 21.2), 195); put(g2 & (abs((y - 3.4) - (z - 18) * .9) < .7), 192)
    g = so & (f > 9) & (f < 17.4) & (z > 18.8) & (z < 22.8); put(g, 57); g2 = g & (f > 9.8) & (f < 16.6 - np.clip(z - 20, 0, 9) * .5) & (z > 19.6) & (z < 22); put(g2, 197); put(g2 & (z > 21.2), 195)
    for q in (8.2, 18): put(so & (abs(f - q) < .45) & (z > 13.4) & (z < 23.6), 26)
    put(so & (f > 9.4) & (f < 11) & (abs(z - 17) < .5), 57); put(so & (f > 2.6) & (f < 7) & (z > 14.8) & (z < 21) & (np.floor(z / 1.3) % 2 == 0), 57)
    q = (f > ft - 1) & (f < ft + 1.7) & (y > 2.6) & (y < 14.6) & (z > 23) & (z < 24.2); put(q, 91); d = np.hypot(f - 9, y - 9); put((d < 3.2) & (z > ct - .5) & (z < ct + .8), 91); put((d < 3.2) & (d > 2.4) & (z > ct + .2) & (z < ct + .8), 57)      # vanh che nang, nap noc
    for k in (4.6, 12.4): lamp(put, f, y, z, 26.6, 1, k, 15.4, 1.9)
    q = (f > 21) & (f < 26.8) & (y > 1.4) & (y < 17.6) & (z > 8.4) & (z < 12); put(q, 56); put(q & (z > 11), 52); hazard(put, q & (f > 25.6) & (z < 11), y + z); put((np.hypot(f - 6, y - 14) < .5) & (z > 20) & (z < 30.6), 57)
    put((np.hypot(f - 4, y - 4.6) < 1.3) & (z > ct - .5) & (z < ct + 2.2), 184)
    # tay bang tai: hai ma thep, day gau xuc cho quang, tang quay tren
    A, B = np.array((9.5, 22.2)), np.array((35.4, 6.2)); D = B - A; L = np.hypot(*D); D = D / L; u = (f - A[0]) * D[0] + (z - A[1]) * D[1]; v = -(f - A[0]) * D[1] + (z - A[1]) * D[0]; q = y + 7.6                       # u doc tay, v vuong goc (duong = phia tren)
    m = (u > -1) & (u < L) & (abs(q) < 5.8) & (abs(v) < 2.4); put(m, 57); r = (u > -2.6) & (u < L + 1) & (abs(q) > 4.6) & (abs(q) < 6.3) & (v > -3) & (v < 3.2); put(r, 91); put(r & (v > 2.3), 88); put(r & (v < -2.2), 95); put(r & (np.floor((u + 5) / 5.4) % 2 == 0) & (abs(v) < 1.3), 57)
    k = m & (v > 1.2); put(k, 59); w = np.mod(u + 2, 4.2); bk = (u > -.6) & (u < L - 1) & (abs(q) < 4.6) & (v > 1.2) & (v < 3.9 - w * .5) & (w < 3); put(bk, 55); put(bk & (w < .8), 51); ore(put, bk & (w > 1.1) & (w < 2.6) & (v > 1.9) & (abs(q + np.sin(np.floor((u + 2) / 4.2) * 2.4) * 1.3) < 2.7), f, y, z)
    c = np.hypot(u + .6, v); put((c < 3.6) & (abs(q) < 6), 57); put((c < 3.6) & (abs(q) > 5) & (abs(q) < 6.8), 22); put((c < 1.3) & (abs(q) < 7.3), 53)
    put(seg(p, None, (20.6, -14.4, 10.6), (24, -13.4, 16.4), 1.3), 57); put(seg(p, None, (22.2, -14, 13.4), (24.2, -13.4, 16.8), .8), 50)                                                     # xi lanh nang tay
    # tang cat dau tay: rang xoan
    h = np.hypot(f - 35.6, z - 5.2); an = np.arctan2(z - 5.2, f - 35.6); m = (abs(q) < 6.8); put(m & (h < 3.7), 57); put(m & (h < 3.8) & (h > 2.7), 55); t = m & (h < 5.1) & (h > 2.9) & (np.cos(an * 6 + q * .9) > .35); put(t, 51); put(t & (h > 4.3), 48); put((abs(abs(q) - 7.2) < .7) & (h < 3), 22); put((abs(abs(q) - 7.4) < .8) & (h < 1.2), 53)
    # mang rot tu tay vao thung, be sung
    q2 = (f > -4) & (f < 9) & (y > -12.6) & (y < -2.6) & (z > 21.6) & (z < 25.4 - (f + 4) * .05); put(q2, 93); put(q2 & (z > 24), 57); R = np.hypot(f - OFF, y); put((R < 6 - np.clip(z - 24, 0, 9) * .2) & (z > 14) & (z < 28.4), 93); put((R < 5.4) & (z > 27.6) & (z < 28.6), 57); put((R > 4.6) & (R < 6) & (abs(z - 25.6) < .6), 88)
    if up:
        F, Z = tilt(f, z, (-33, 13)); bin_soviet(put, F, y, Z, True); [(put(seg(p, None, (-12, s * 6, 11), (-10.2, s * 6, 24.4), 1.5), 57), put(seg(p, None, (-11.4, s * 6, 17), (-10.2, s * 6, 25.4), .9), 49)) for s in (-1, 1)]      # hai xi lanh hat thung
        D_ = np.zeros_like(C); dp = painter(D_); gun(dp, f - OFF, y, z); C = np.where(D_ > 0, D_, C)
    else: bin_soviet(put, f, y, z, False)
    return olive(C), (f, y), 0.

def gun(put, f, y, z):
    """thap hai nong 23 mm: khoa nong giua hai ma thep, la chan mau phe vat hai canh, thung dan"""
    a = abs(y); p = (f, y, z); R = np.hypot(f, y); put((R < 4.8) & (z > 28) & (z < 29.4), 57); put((R < 4.8) & (z > 28.8) & (z < 29.6), 92)
    m = (f > -6) & (f < 5) & (a < 3.9 - np.clip(-3 - f, 0, 9) * .3) & (z > 29.2) & (z < 34.2 - np.clip(f - 1, 0, 9) * .35); put(m, 92); put(m & (z > 33.2 - np.clip(f - 1, 0, 9) * .35), 89); put(m & (a > 3 - np.clip(-3 - f, 0, 9) * .3), 91); put(m & (f < -5.2), 57)
    x = 4.6 - np.clip(a - 3, 0, 9) * .55; q = (f > x - 1) & (f < x + .4) & (a < 7.6) & (z > 28.8) & (z < 35.4 - np.clip(a - 5, 0, 9) * .6); put(q, 21); put(q & (z > 34.4 - np.clip(a - 5, 0, 9) * .6), 19); put(q & (abs(a - 4.4) < .4), 25); put(q & (a < 3.2) & (z > 31) & (z < 33.4), 57)
    for s in (-1, 1):
        c = np.hypot(y - s * GY, z - GZ); put((c < 1.35) & (f > 3) & (f < 10), 56); put((c < 1.35) & (f > 5) & (f < 10) & (np.floor(f / 1.2) % 2 == 0), 60); put((c < .95) & (f > 9) & (f < GF), 57); put((c < 1.3) & (f > GF - 2.4) & (f < GF), 54); put((c < .6) & (f > GF - .8) & (f < GF), 62)
        q = (abs(y - s * 5.2) < 1.6) & (f > -4.4) & (f < 2) & (z > 29.4) & (z < 33); put(q, 74); put(q & (z > 32.2), 72); put(q & (abs(f + 1.2) < .4), 57)
    put((np.hypot(f + 1, y) < 1.4) & (z > 33.6) & (z < 35.6), 57); put((np.hypot(f + .2, y) < 1.4) & (abs(z - 35) < .5) & (f > 0), 197)

def turret():
    f, y, z = grid(8, 19, 9.4, 28, 37); C = np.zeros(f.shape, np.uint8); gun(painter(C), f, y, z); return olive(C), (f, y), 28.

# ------------------------------------------------------------------ Chrono Miner
def box_allied(put, f, y, z, up):
    a = abs(y); w = 15.6 - np.clip(z - 24.6, 0, 9) * .8 - np.clip(14.6 - z, 0, 9) * .5; ft = -7.4 - np.clip(z - 22, 0, 9) * .5; bk = -35.4 + np.clip(z - 24, 0, 9) * .4
    b = (f < ft) & (f > bk) & (a < w) & (z > 12.4) & (z < 28); sk = b & (a > w - 1.1); rf = b & (z > 27); rr = b & (f < bk + 1.2); fr = b & (f > ft - 1.1)
    put(b, 93); put(sk, 89); put(sk & (z > 24.6), 86); put(rf, 87); put(fr, 91); put(rr, 90); n = np.sin(f * .9 + 2 * np.sin(z * .8)) + np.sin(z * 1.2 + 1.7 * np.sin(f * .5)); put(sk & (n > 1.6) & (z < 22), 91); put(b & (z < 14), 57)
    for q in (-34.4, -8.6): put((sk | rf) & (abs(f - q) < 1), 91)
    put(sk & (abs(z - 24.4) < .45), 91); put(sk & (z > 14) & (z < 15.2), 92)
    # hong: o lom, hai mui ten trang chi ra truoc, o mau phe phia truoc
    t = sk & (f > -31.6) & (f < -17.6) & (z > 16.2) & (z < 23.4); put(t, 91)
    for q in (-28.4, -23.4): u = f - q + abs(z - 19.8) * .9; put(t & (u > .2) & (u < 2.4) & (abs(z - 19.8) < 2.7), 33)
    t = sk & (f > -16.2) & (f < -10.2) & (z > 16.2) & (z < 23.4); put(t, 19); put(t & (z > 22.4), 17); put(t & (abs(f + 13.2) < .4), 57)
    # noc: hai tu tru thoi gian nam doc, vanh sang, day noi ra truoc
    for s in (-1, 1):
        q = (f, y - s * 7, z); m = seg(q, None, (-30, 0, 28.6), (-14, 0, 28.6), 2.7); put(m, 86); put(m & (z > 30.2), 83); put(m & (z < 28), 92)
        for k in (-28, -22, -16): put(m & (abs(f - k) < 1.1), 57)
        for k in (-25, -19): put(m & (abs(f - k) < 1), 2); put(m & (abs(f - k) < .55), 9)
    put(rf & (a < 2.2) & (f > -31) & (f < -12), 57); put(rf & (a < 1.5) & (f > -30) & (f < -13) & (np.floor(f / 1.5) % 2 == 0), 92)
    if up:
        m = b & (f < bk + 5) & (a < 12) & (z > 13.8) & (z < 25); put(m, 62); ore(put, b & (f < bk + 8) & (a < 12) & (z > 13.8) & (z < 18.4 + np.sin(y * .9) * .9), f, y, z)
    else:
        for q in (-5.2, 5.2): t = rr & (abs(y - q) < 4.5) & (z > 14.8) & (z < 25); put(t, 90); put(t & (abs(y - q) > 3.8), 57); put(t & (abs(z - 22.6) < .9) & (abs(y - q) < 3), 2)
        hazard(put, rr & (a < 9.6) & (z > 14.8) & (z < 16.8), y + z)
    for s in (-1, 1): put((f < bk + .4) & (f > bk - .8) & (abs(y - s * 12.4) < 1.2) & (abs(z - 17) < 1), 200)

def chrono(up=False):
    f, y, z = grid(38, 38, 21, 0, 45 if up else 36); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    put((a < 11) & (z > 3.6) & (z < 12.6) & (f > -32) & (f < 23), 57); tracks(put, f + 3, a, z, 28.4, (-17, -8.5, 0, 8.5, 17), 10.8, 17.4)
    fz = I(f, [-33.4, -29, 18, 25], [9.4, 11.8, 11.8, 8.2]); m = (f > -33.4) & (f < 25) & (a > 9.4) & (a < 18.2) & (z > fz - 2.2) & (z < fz + .9); put(m, 90); put(m & (z > fz), 87); put(m & (a > 17.2), 88); put(m & (z < fz - 1.4), 94)
    for q in (-22, -11, 11): put(m & (abs(f - q) < .4), 57)
    m = m & (a > 17.2) & (f > -9) & (f < 9); put(m & (z > fz - 1.2) & (z < fz - .2), 2)
    # than va vom: elip lon, nua truoc la kinh
    e = np.sqrt(((f - 3) / np.where(f > 3, 20.5, 15.))**2 + (y / 15.4)**2 + ((z - 12.4) / 15.4)**2); b = (e < 1) & (z > 9.6) & (f > -9); sk = b & (e > .925); put(b, 92); put(sk, 88); put(sk & (z > 22), 85); put(sk & (z < 12.4), 91)
    gx = 9.6 - np.clip(z - 20, 0, 9) * .15; gl = sk & (f > gx) & (z > 13.4); put(gl, 194); put(gl & (z < 16.6), 196); put(gl & (z > 19.6), 193); put(gl & (z > 23.4), 192); h = np.hypot((f - 17.6) * .8, (y + 5) * .8) ; put(gl & (h < 3) & (z > 18), 81); put(gl & (a < .5), 57); put(gl & (abs(a - 9) < .45), 57); put(sk & (f > gx - 1.4) & (f <= gx) & (z > 12.6), 57); put(sk & (z > 12.6) & (z <= 13.8) & (f > gx), 57)
    # hai vanh chrono om than, giua chung la dai mau phe
    rr = np.sqrt((y / 15.4)**2 + ((z - 12.4) / 15.4)**2); 
    for k, q in enumerate((-5.4, 4.8)):
        s = np.sqrt(np.clip(1 - ((q - 3) / (20.5 if q > 3 else 15.))**2, 0, 1)); o = (abs(f - q) < 1.9) & (rr > s - .08) & (rr < s + .10) & (z > 10.6); put(o, 86); put(o & (abs(f - q) > 1.2), 91); g = o & (rr > s + .045) & (abs(f - q) < .55); put(g, 2); an = np.arctan2(z - 12.4, y); put(g & (np.cos(an * 6) > .0), 9); cl = (abs(f - q) < 2.6) & (rr > s - .05) & (rr < s + .17) & (abs(np.cos(an * 2)) < .13) & (z > 13); put(cl, 57); put(cl & (rr > s + .12), 88); put(cl & (abs(f - q) < .7) & (rr > s + .13), 9)
    t = sk & (f > -2.6) & (f < 2) & (z > 13); put(t, 19); put(t & (z > 24), 17); put(t & ((f < -2) | (f > 1.4)), 23)
    # mam hut sau vom, hai can phat
    for s in (-1, 1):
        put(seg(p, None, (-5, s * 6.4, 25), (-7.6, s * 8.4, 33.4), .75), 57); put(np.sqrt((f + 7.6)**2 + (y - s * 8.4)**2 + (z - 33.6)**2) < 1.5, 9); put(np.sqrt((f + 7.2)**2 + (y - s * 8.1)**2 + (z - 32.2)**2) < 1.3, 88)
    # mui duoi vom: tam thep vat, den, hai tay do trong nghien
    m = (f > 14) & (f < 26 - np.clip(z - 9, 0, 9) * .7) & (a < 14.6 - np.clip(f - 20, 0, 9) * .3) & (z > 6) & (z < 13.4); put(m, 90); put(m & (z > 12.4), 86); q = m & (f > 24.8 - np.clip(z - 9, 0, 9) * .7) & (a < 7) & (z > 7.6) & (z < 11.4); put(q, 57); put(q & (np.floor((y + 20) / 1.4) % 2 == 0), 92)
    for s in (-1, 1):
        d = np.hypot(y - s * 10.4, z - 11); put((d < 2.2) & (f > 20) & (f < 24.6), 57); put((d < 1.4) & (f > 23.8) & (f < 24.7), 33)
        m = seg(p, None, (17, s * 16.4, 12.4), (31, s * 16.4, 6.6), 2.2); put(m, 90); put(m & (z > 12.6 - (f - 17) * .41), 87); m = (np.hypot(f - 30.4, z - 6.2) < 3.3) & (abs(y - s * 16.4) < 1.7); put(m, 91); put(m & (np.hypot(f - 30.4, z - 6.2) < 2.5) & (abs(y - s * 16.4) > .9), 21); put(m & (np.hypot(f - 30.4, z - 6.2) < 1.5) & (abs(y - s * 16.6) > 1.1), 57); m = (np.hypot(f - 17, z - 12.4) < 2.7) & (abs(y - s * 16.4) < 2.3); put(m, 21); put(m & (np.hypot(f - 17, z - 12.4) < 1.2), 57)
    # trong nghien: loi thep, rang xoan chu V, bui quang; mai che phia tren
    h = np.hypot(f - 30.8, z - 5.9); an = np.arctan2(z - 5.9, f - 30.8); m = a < 14.4; put(m & (h < 4), 57); put(m & (h < 4.1) & (h > 3), 56); t = m & (h < 5.7) & (h > 3.1) & (np.cos(an * 7 + a * .85) > .2); put(t, 54); put(t & (h > 4.8), 49); ore(put, m & (h < 4.2) & (h > 3.2) & (np.cos(an * 7 + a * .85) < -.55), f, y, z)
    for q in (0, 7.2): put((abs(a - q) < .6) & (h < 5) , 91)
    m = (a < 14.8) & (h > 5.9) & (h < 7.2) & (an > 1.1) & (an < 2.7); put(m, 90); put(m & (h > 6.6), 87); put(m & (an < 1.3), 57); put(m & (abs(a - 7.4) < .5), 57); hazard(put, m & (an < 1.45) & (a > 9), y)
    if up:
        F, Z = tilt(f, z, (-32.6, 13)); box_allied(put, F, y, Z, True); m = (f > -31) & (f < -8) & (a < 9.6) & (z > 11.4) & (z < 13.2); put(m, 92); put(m & (abs(a - 5) < .6), 57)
        for s in (-1, 1): put(seg(p, None, (-16, s * 6, 11.4), (-14.8, s * 6, 22), 1.5), 57); put(seg(p, None, (-15.4, s * 6, 16.6), (-14.8, s * 6, 23.2), .9), 35)
    else: box_allied(put, f, y, z, False)
    t = np.arange(256, dtype=np.uint8); t[82:94] += 2; t[192:195] += 1                                                                                 # ha hai bac cho cung tong voi Bulldog, Chrono Tank
    return t[C], (f, y), 0.

if __name__ == '__main__':
    nj, out, *wr = sys.argv[1:]; nn = np.array(json.load(open(nj))['nn'])
    if wr:                                              # xac xe: phan bat ra khi no la thap sung (War Miner) hoac thung hang (Chrono Miner)
        C, fy, z0 = war(); emit(out, nn, 'svhrv', C, fy, z0); C, (f, y), z0 = turret(); emit(out, nn, 'svhrvtur', C, (f + OFF, y), z0)
        C, (f, y), z0 = chrono(); z = np.arange(C.shape[2]) / 2.; k = (f < -7.2) & (z[None, None] > 12.6); emit(out, nn, 'alcmn', np.where(k, 0, C).astype(np.uint8), (f, y), z0); i = int(np.argmax(z > 12.6)); emit(out, nn, 'alcmntur', np.where(k, C, 0).astype(np.uint8)[:, :, i:], (f, y), float(z[i])); sys.exit()
    for n, r in (('svhrv', war), ('svhrvtur', turret), ('svhrvu', lambda: war(True)), ('alcmn', chrono), ('alcmnu', lambda: chrono(True))): emit(out, nn, n, *r())
    print('TurretOffset', round(6.034 * OFF), 'FLH', *(round(6.034 * v) for v in (GF, GY, GZ)))
