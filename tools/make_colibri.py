"""Colibri cua Latin Union (ID LTCLB): truc thang nhe hai canh quat ngang, buong lai ho co phi cong, tac tu dau, khong dung khoi cua game goc hay cua mod nao.
Net rieng: than lun tron tan dinh, hai canh quat tren hai can cheo hai ben, hai den pha, hai sung may nang canh mui, ba binh napalm duoi bung (dung bang so vach bom).
Lich su ke tren vo: son reu cu cua quan Nga, tam va gi, den pha va dai mau phe do Latin gan them.
Don vi do la don vi game, f huong ra truoc, +y la ben trai. In ra diem ban (FLH). Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_colibri.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import seg
from make_apocalypse import paint
from make_krechet import oct_, rz, write
from make_rhino import star

RF, RY, RZ, BL = 3., 26., 33., 18.6                      # truc canh quat: f, cach tam, cao; canh dai
GF, GY, GZ = 38.5, 8.7, 10.6                            # mieng sung may
NAPY, NAPZ = (0., 7.4, -7.4), (3.2, 4.6, 4.6)             # ba binh napalm, thu tu tha: giua, trai, phai
NAPN = ((3.6, -3.6, 10.6, -10.6), (3.3, 3.3, 5.6, 5.6))     # ban sau Napalm Storage (ltcln): bon binh, hai binh trong tha truoc
PF = 4.6                                                 # cho ngoi phi cong
DA, KINH = (156, 154, 158), 195                          # mu da: than, dinh dau, duong khau

def body(nap=(NAPY, NAPZ)):
    p = f, y, z = grid(47, 43, 33, -3, 40); a = abs(y); s_ = np.sign(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    F = [-23, -19, -10, 4, 16, 24, 28.4]; w = I(f, F, [3.6, 6.4, 8.8, 9.6, 9.2, 7.8, 5.6]); zb = I(f, F, [12, 9.6, 7.6, 6.8, 6.8, 7.6, 9.2]); zt = I(f, F, [21, 24, 25, 23.4, 21.6, 19.4, 17.4])
    r = oct_(a, z, w, zb, zt, 1.42); b = (f > -23) & (f < 28.4) & (r < 1); c = (zb + zt) / 2; k = (z - c) / ((zt - zb) / 2); sk = b & (r > 1 - 1.3 / np.maximum(np.minimum(w, (zt - zb) / 2), 1))
    # vo: tam thep tan dinh, noc sang, bung tham, dai mau phe o vai
    put(b, 92); put(sk & (k > .55), 90); put(sk & (k < -.45), 94); put(sk & (k < -.8), 95); put(sk & (abs(k - .52) < .1), 88)
    V = (-15.6, -5.2, 13, 22)
    for q in V: put(sk & (abs(f - q) < .42), 57)
    for q in V:
        for h in np.arange(-.75, 1, .3): put(sk & (abs(abs(f - q) - 1.5) < .5) & (abs(k - h) < .055), 57)
    q = sk & (f > -14.6) & (f < -6.2) & (abs(k) < .5); put(q, 22); put(q & (k > .36), 20); put(q & (k < -.36), 24); put(q & star((f + 10.4) * s_, z - c, 2.7), 179)
    q = sk & (y > 0) & (f > 13.8) & (f < 20.6) & (k > -.62) & (k < .3); put(q, 154); put(q & (k > .18), 153); put(q & (k < -.5), 157)                       # tam va gi, chi mot ben
    q = sk & (y < 0) & (f > -3.6) & (f < 1.6) & (k > -.7) & (k < -.1); put(q, 154); put(q & (k > -.2), 152)
    # mui: mat na thep tron, khe hut gio, vien mau phe, hai den pha
    q = b & (f > 25.4); put(q, 93); put(q & (f > 27.2), 56); put(q & (f > 27.6) & (r < .74), 57); put(q & (f > 27.6) & (r < .66) & (np.floor((z + 40) / 1.5) % 2 == 0), 53); put(b & (f > 23.4) & (f < 25.6) & (r > .8), 22); put(b & (f > 23.4) & (f < 25.6) & (r > .8) & (k > .4), 20)
    for s in (-1, 1):
        d = np.hypot(y - s * 6.6, z - 20.6); q = (f > 19.4) & (f < 25.6) & (d < 2.9 - np.clip(21.6 - f, 0, 9) * .7); put(q, 57); put(q & (z > 22), 53); put(q & (f > 24.6) & (d < 2.2), 185); put(q & (f > 24.6) & (d < 1.2), 181); put((f > 19) & (f < 26.6) & (d < 3.2) & (z > 22.6), 90)
    # buong lai ho: mieng khoet, vien da, kinh chan gio thap
    o = np.maximum(abs(f - PF) / 7.6, a / 6); q = (o < 1) & (z > 16.5) & (z < 40); C[q] = 0; put(q & (z < 17.6), 62); q = (o >= 1) & (o < 1.2) & (z > zt - 1.6) & (z < zt + 1.1); put(q, 157); put(q & (z > zt + .3), 155); put((o >= .98) & (o < 1.06) & (z > 16.5) & (z < zt - .6) & b, 57)
    x = 13.6 - np.clip(z - 22, 0, 9) * .5; q = (abs(f - x + a * a * .05) < .75) & (a < 6.2 - np.clip(z - 25, 0, 9) * .35) & (z > 21) & (z < 28.2); put(q, 60); put(q & ((a > 5.1) | (z > 27.3) | (a < .5)), 91); put(q & (abs(y - 2.6 - (z - 24) * .3) < .5) & (z < 27.3), 54)
    pilot(put, p)
    # tua dau va binh xang sau lung, bom tay, dai da
    q = (f > -6) & (f < -3.6) & (a < 4.6 - np.clip(z - 26, 0, 9) * .5) & (z > 22) & (z < 29.6); put(q, 93); put(q & (z > 28.6), 89); put(q & (f > -4.4), 156)
    d = np.hypot(f + 10.4, z - 25.6); q = (d < 3.2) & (a < 6.4); put(q, 91); put(q & (z > 27.4), 88); put(q & (a > 5.8), 57); put((d < 3.6) & (abs(a - 3.2) < .7), 57)
    q = (f > -20) & (f < -14.4) & (a < 5) & (z > 22) & (z < 25.4); put(q, 57); put(q & (np.floor((f + 40) / 1.3) % 2 == 0) & (z > 24), 92)
    for s in (-1, 1): q = seg(p, None, (-15, s * 6.4, 22), (-21.6, s * 9.4, 24.6), 1.6); put(q, 55); put(q & (z > 24.4), 52); put(seg(p, None, (-21, s * 9.2, 24.4), (-22.6, s * 9.8, 25), 1.), 62)
    # can cheo treo canh quat, thanh chong, cum dong co
    for s in (-1, 1):
        A, B = (RF - 1, s * 8, 18.6), (RF, s * RY, 25.4)
        q = seg(p, None, A, B, 2.3, 1.7); put(q, 92); put(q & (z > 18.6 + (a - 8) * .378 + .9), 89); put(q & (abs(a - 13) < .5), 57); t = q & (a > 15) & (a < 19); put(t, 21); put(t & (z > 18.6 + (a - 8) * .378 + .9), 19); put(q & (abs(a - 20) < .5), 57)
        put(seg(p, None, (RF - 3, s * 8.4, 10), (RF - 1, s * 20.6, 22), .75), 55); put(seg(p, None, (RF - 9, s * 7.4, 20), (RF - 2, s * 21, 24), .65), 55); put(seg(p, None, (RF + 1.6, s * 9, 21), (RF + 1.6, s * 23, 26.4), .5), 57)
        d = np.hypot(f - RF, y - s * RY); R = I(z, [18.4, 20, 23, 28.6, 30.6], [1.6, 3.4, 4.6, 4.6, 2.6]); q = (z > 18.4) & (z < 30.6) & (d < R); put(q, 93); put(q & (z > 28.6), 90); put(q & (z < 20.4), 57); t = q & (z > 25.6) & (z < 28.6); put(t, 21); put(t & (z > 27.7), 19)
        an = np.arctan2(y - s * RY, f - RF); put(q & (z > 21) & (z < 25) & (np.floor((an + 7) * 14 / np.pi) % 2 == 0), 57); put(q & (abs(z - 25.3) < .45), 57); put((d < 1.5) & (z > 30) & (z < RZ - .6), 55)
        q = seg(p, None, (RF - 3, s * RY, 22), (RF - 9.4, s * (RY + 1.4), 21), 1.25); put(q, 55); put(q & (z > 22), 52); put(seg(p, None, (RF - 9, s * (RY + 1.3), 21.1), (RF - 10, s * (RY + 1.5), 20.9), .75), 62)
    # sung may nang canh mui: hop khoa nong, day dan, ao tan nhiet duc lo
    for s in (-1, 1):
        d = np.hypot(y - s * GY, z - GZ); q = (abs(y - s * GY) < 2) & (abs(z - GZ) < 2) & (f > 12) & (f < 22.6); put(q, 57); put(q & (z > GZ + 1.1), 53); put(q & (abs(f - 17) < .5), 60)
        q = (f > 22) & (f < 33) & (d < 1.4); put(q, 56); put(q & (z > GZ + .6), 52); put(q & (np.floor(f / 1.5) % 2 == 0) & (d > .8), 60); q = (f > 33) & (f < GF) & (d < .95); put(q, 55); put(q & (z > GZ + .3), 52); q = (f > GF - 2.6) & (f < GF) & (d < 1.4); put(q, 57); put((f > GF - .9) & (f < GF) & (d < .7), 62)
        q = seg(p, None, (15.5, s * 9, 13), (10.5, s * 9.2, 17), 1.1); put(q, 156); put(q & (np.floor((f + z) / 1.1) % 2 == 0), 57)
    # duoi: ong thon, hai canh dung, canh ngang
    q = (f < -20) & (f > -41) & (np.hypot(y, z - 18.4) < I(f, [-41, -20], [1.7, 3.8])); put(q, 92); put(q & (z > 19.8), 89); put(q & (z < 16.8), 94); put(q & (np.floor(f / 5) * 5 - f > -.9), 57)
    q = (a < 13) & (f < -33 - a * .16) & (f > -41.4 - a * .05) & (abs(z - 19) < .95); put(q, 92); put(q & (z > 19), 89); put(q & (f < -39.6) & (np.floor(a / 3) * 3 - a > -.7), 57)
    q = (abs(a - 13) < .95) & (f < -31.6 - np.clip(z - 19, 0, 20) * .42) & (f > -42.6) & (z > 13.8) & (z < 29) & (f < -30 - np.clip(19 - z, 0, 9) * .9); put(q, 94); put(q & (f > -33 - np.clip(z - 19, 0, 20) * .42), 89); t = q & (z > 23.6); put(t, 21); put(t & (z > 28), 19); put(q & (abs(z - 23.4) < .45), 57)
    # binh napalm: vo reu, dai cam, canh on dinh, moc treo
    for y0, z0 in zip(*nap):
        d = np.hypot(y - y0, z - z0); R = I(f, [-13, -9, 6, 11.4, 13.4], [1.2, 3., 3.2, 2.3, .7]); q = (f > -13) & (f < 13.4) & (d < R); put(q, 95); put(q & (z > z0 + 1.6), 93); t = q & (f > 2.8) & (f < 8.4); put(t, 187); put(t & (z > z0 + 1), 186); put(q & (f > 10.2), 200); put(q & ((abs(f - 2.4) < .5) | (abs(f + 6) < .5)), 57)
        for v in (0, np.pi / 2): u = (y - y0) * np.cos(v + .785) + (z - z0) * np.sin(v + .785); e = -(y - y0) * np.sin(v + .785) + (z - z0) * np.cos(v + .785); put((abs(u) < 3.4) & (abs(e) < .5) & (f < -9.4) & (f > -14.4 + abs(u) * .2), 57)
        put((abs(y - y0) < .8) & (abs(abs(f - 1) - 5) < 1) & (z > z0 + 2.4) & (z < 9.6), 57)
    # cang truot
    for s in (-1, 1):
        q = seg(p, None, (-14, s * 14, -1), (15, s * 14, -1), .85); put(q, 55); put(seg(p, None, (15, s * 14, -1), (19, s * 14, 1.6), .85), 55)
        for u in (-9, 11): put(seg(p, None, (u, s * 7.6, 9), (u, s * 14, -.8), .8), 57)
    return paint(C), (f, y), -3.

def pilot(put, p):
    """phi cong an danh: ao da, mu da, kinh bay, khan quang mau phe bay ra sau. Dau to hon that mot chut de con nhin ra trong game"""
    f, y, z = p; a = abs(y)
    q = ((f - PF + .6) / 2.9)**2 + (y / 4.9)**2 + ((z - 21.4) / 4.2)**2 < 1; put(q, 154); put(q & (z > 23.6), 152); put(q & (a < .5) & (f > PF), 157)
    for s in (-1, 1): q = seg(p, None, (PF, s * 4.4, 22.4), (PF + 5.6, s * 2.4, 21), 1.35); put(q, 154); put(q & (z > 22.4), 152); put(seg(p, None, (PF + 5.4, s * 2.4, 21), (PF + 6.4, s * 2.2, 21), 1.3), 57)
    q = (np.hypot(f - PF, y) < 3.1) & (abs(z - 24.9) < 1.15); put(q, 20); put(q & (z < 24.6), 22)                                                     # khan
    for i, (A, B) in enumerate((((PF - 2, 1.4, 25.6), (PF - 7.6, 3.4, 28.4)), ((PF - 2, .4, 25.4), (PF - 9.6, 1.4, 30.2)))): q = seg(p, None, A, B, 1.25, .95); put(q, 20 + i * 2)
    d = np.sqrt((f - PF)**2 + y**2 + ((z - 29.2) * .95)**2); h = d < 3.5; put(h, DA[0]); put(h & (z > 31), DA[1]); put(h & (a < .45) & (z > 29), DA[2]); put(h & (f > PF + 1.5) & (a < 2.7) & (z > 25.4) & (z < 28.8), 145); put(h & (f > PF + 1.5) & (a < 2.7) & (z < 26.6), 147)      # mu, mat
    put((d < 3.9) & (abs(z - 29.6) < .75), 57)
    for s in (-1, 1): e = np.hypot(y - s * 1.55, z - 29.6); q = (f > PF + 2) & (f < PF + 4.2) & (e < 1.55); put(q, 52); put(q & (e < 1.05), 60); put(q & (e < 1.05) & (z > 29.9), KINH); q = (abs(a - 3.3) < .7) & (np.hypot(f - PF, z - 28.4) < 1.3); put(q, DA[2])

def rotor(s, goc=0.):
    f, y, z = grid(20, 20, 20, -2, 3); C = np.zeros(f.shape, np.uint8); put = painter(C)
    for k in range(3):
        t = 2 * np.pi * k / 3 + goc; c, n = np.cos(t), np.sin(t); r = f * c + y * n; w = s * (-f * n + y * c); q = (r > 1.4) & (r < BL) & (abs(z - r * .012 - w * .16) < .6) & (abs(w) < np.where(r < 4, .8, 1.75)); put(q, 58); put(q & (abs(w) < .5), 56); put(q & (r > BL - 3.4) & (r < BL - 1.4), 180)
    r = np.hypot(f, y); put((r < 2.4) & (abs(z) < 1.2), 57); put((r < 1.7) & (z > 0) & (z < 2.4), 54); return C, (f, y), -2.

NF = 4
def spin(i): e = np.eye(3); return [(e, (0, 0, 0)), *((rz(s * 2 * np.pi / 3 * i / NF), (RF, s * RY, RZ)) for s in (1, -1))]
def bomb():
    """qua napalm khi roi: cung mau voi ba binh duoi bung, dau huong f (game tu chuc mui xuong theo huong roi)"""
    f, y, z = grid(14, 14, 5, -5, 5); d = np.hypot(y, z); C = np.zeros(f.shape, np.uint8); put = painter(C); R = I(f, [-9, -6, 6, 10.4, 12.4], [1.6, 3., 3.2, 2.3, .7]); q = (f > -9) & (f < 12.4) & (d < R)
    put(q, 94); put(q & (z > 1.6), 92); t = q & (f > 1.8) & (f < 7); put(t, 187); put(t & (z > 1), 186); put(q & (f > 9.4), 200); put(q & (abs(f + 4) < .5), 57)
    for v in (0, np.pi / 2): u, e = y * np.cos(v + .785) + z * np.sin(v + .785), -y * np.sin(v + .785) + z * np.cos(v + .785); put((abs(u) < 4.4) & (abs(e) < .55) & (f < -5.6) & (f > -12.4 + abs(u) * .3), 57)
    return paint(C), (f, y), -5.

def flh(): return [tuple(round(6.034 * v) for v in q) for q in [(GF + 1, s * GY, GZ) for s in (1, -1)] + [(0, y, z - 3) for y, z in zip(NAPY, NAPZ)]]

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, v in (('ltclb', (NAPY, NAPZ)), ('ltcln', NAPN)): write(out, nn, n, [('Body', *body(v)), ('RotorL', *rotor(1)), ('RotorR', *rotor(-1))], [spin(i) for i in range(NF)])
    write(out, nn, 'ltnap', [('Bomb', *bomb())], [[(np.eye(3), (0, 0, 0))]]); print(*(','.join(map(str, q)) for q in flh()))
