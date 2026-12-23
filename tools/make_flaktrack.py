"""Flak Track (ID HTK) moi cho cac nuoc Soviet ngoai Nga (Nga co Medved APC). Chi doi hinh. Tac tu dau, khong dung khoi cua game goc hay cua mod nao.
Giu net nhan ra ngay: xe tai nua xich, mui dai, ca bin phia truoc, thung ho phia sau va mot khau flak dung tren thung (TurretOffset=-80 nhu ban goc).
Flak ban may bay; sung may 12,7 mm gan ben phai la chan, nam ngang, tu ve mat dat.
Khac Medved de khong lan: Medved la hop giap kin, bon nong giua xe; Flak Track la xe tai boc giap nhe, thung ho, mot nong dai co la chan.
Don vi do la don vi game, f huong ra truoc. Toa do thap tinh tu truc thap; truc thap nam o f = OFF tren xe.
Chay: python3 tools/make_flaktrack.py <data.json co nn> <thu_muc_ra> [thu_muc_cho_make_wrecks]
"""
import json, struct, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_rhino import olive, star
from polish_abrams import load, save

OFF = -80 / 6.034                                       # truc thap so voi goc xe
GE, GP, GL = np.radians(23), 24.6, 25.0                 # flak: goc nang, cao truc nong, dai tu truc den dau nong
WF, WR = 17.6, 6.2                                      # banh truoc: vi tri, ban kinh

MG = (20.4, 6.6, 28.6)                                  # dau nong sung may: xa, lech phai, cao

def tip(): return GL * np.cos(GE), 0., GP + GL * np.sin(GE)

def hull():
    f, y, z = grid(31, 32, 18, 0, 25); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # khung gam
    put((a < 8) & (z > 4) & (z < 8.6) & (f > -28) & (f < 27), 57); put((np.hypot(f - WF, z - WR) < 1.5) & (a < 11), 57)
    # xich nua sau, ba banh lon
    tracks(put, f + 14.2, a, z, 14.6, (-7.4, 0, 7.4), 9.8, 15.8)
    for k in (-7.4, 0, 7.4):
        r = np.hypot(f + 14.2 - k, z - 4.1); w = (a > 14.8) & (a < 16.4); put(w & (r < 3.8), 57); put(w & (r < 2.9), 91); put(w & (r < 2.9) & (z > 5.1), 89); put(w & (r < 1.7), 94); put(w & (r < .8), 88)
    # banh truoc: lop gai to, vanh thep nam bu long
    r = np.hypot(f - WF, z - WR); an = np.arctan2(z - WR, f - WF); w = (r < WR) & (a > 10.4) & (a < 16); put(w, 60); put(w & (r > WR - .9) & (np.floor(an * 11 / np.pi + (a > 13.2) * .5) % 2 == 0), 57); put(w & (r > WR - 1.5) & (a > 15.2), 57)
    put(w & (r < 3.8) & (a > 15.2), 0); h = (a > 14.2) & (a <= 15.2); put(h & (r < 3.8), 57); put(h & (r < 3.3), 91); put(h & (r < 3.3) & (z > WR + 1.2), 89); put(h & (r < 2.3) & (r > 1.3) & (np.cos(an * 5) > .5), 57); put((r < 1.1) & (a > 14) & (a < 15.8), 88)
    # mui xe dai: nap gap song o giua, khe tan nhiet hong, luoi tan nhiet co chop thep
    ht = I(f, [6, 23, 27], [16.6, 15.6, 14]) - np.clip(a - 5.2, 0, 9) * .8; hw = I(f, [6, 27], [8.8, 7.4]); m = (f > 5) & (f < 26.6) & (a < hw) & (z > 6.4) & (z < ht); mt = m & (z > ht - 1); ms = m & (a > hw - 1)
    put(m, 92); put(ms, 93); put(mt, 90); put(mt & (a > 5.4), 91); put(mt & (a < .5), 88); put(mt & (abs(f - 15.4) < .4), 57); put(mt & (a > 3) & (a < 6) & (f > 18) & (f < 23), 21); q = ms & (f > 9.6) & (f < 20.4) & (z > 9.6) & (z < 14); put(q & (np.floor(f / 1.3) % 2 == 0), 57)
    for k in (8.4, 21.6): put(ms & (abs(f - k) < .4), 57)
    g = m & (f > 25.4) & (a < 6.4) & (z > 7.6) & (z < 13.8); put(g, 57); put(g & (np.floor((a + .4) / 1.3) % 2 == 1), 91); put(m & (f > 25.4) & (z > ht - 1.4), 89)
    # chan bun phang, gap canh hai dau; mep truoc quet son mau phe
    ft = I(f, [8, 11.6, 23.4, 27.6], [11.6, 14.2, 14.2, 10.8]); fl = np.where(abs(f - WF) < 5, 12.6, np.clip(12.6 - (abs(f - WF) - 5) * 1.5, 8.6, 14)); e = (f > 8.4) & (f < 27.6) & (a > 7) & (a < 16.4) & (z > fl) & (z < ft); put(e, 92); put(e & (z > ft - .9), 89); o = e & (a > 15.4); put(o, 91); put(o & (z < fl + .8), 57); put(e & (z > ft - .9) & (f > 23.4) & (f < 25), 21)
    # hop dung cu va binh xang tren chan bun
    q = (f > 9) & (f < 14.6) & (y > 9.4) & (y < 14.6) & (z > 13) & (z < 17); put(q, 93); put(q & (z > 16.1), 89); put(q & (abs(f - 11.8) < .4), 57)
    for k in (9.6, 12.7): q = (f > k) & (f < k + 2.4) & (y < -9.8) & (y > -14.6) & (z > 13) & (z < 18.6); put(q, 95); put(q & (z > 17.7), 90); put(q & (abs(z - 15.8) < .4), 57)
    # ca bin boc thep: kinh hai manh nghieng, cua hong mang sao, noc co cua nap
    ct = I(f, [-5, -4, 3.4, 7.8], [21.2, 22, 22, 15.6]); cw = 11.2 - np.clip(z - 15, 0, 9) * .22; b = (f > -4.6) & (f < 7.8) & (a < cw) & (z > 7.6) & (z < ct); sk = b & (a > cw - 1); rf = b & (z > ct - 1)
    put(b, 92); put(sk, 91); put(sk & (z < 9), 95); put(rf, 89); w = rf & (f > 3.6); put(w, 91); put(w & (a > 1) & (a < 8.4) & (z > 16.4) & (z < 20.9), 57); put(w & (a > 1.6) & (a < 7.8) & (z > 17.1) & (z < 20.2), 60); put(w & (abs(y - 5.6) < .8) & (z > 17.4) & (z < 20.2), 54)
    put((f > 2.6) & (f < 5) & (a < 9.6) & (z > 21) & (z < 22.5), 93); put((f > 2.6) & (f < 5) & (a < 9.6) & (z > 21.8) & (z < 22.6), 90)       # tam che nang bang thep tren kinh
    d = sk & (f > -3) & (f < 3); put(d & ((f < -2.2) | (f > 2.2)), 57); q = d & (abs(f) < 2.1) & (z > 9.4) & (z < 15.4); put(q, 22); put(q & (z > 14.5), 20); q = d & (abs(f) < 2) & (z > 16.8) & (z < 20.4); put(q, 57); put(q & (abs(z - 18.6) < 1.1), 60); put(sk & (np.hypot(f - 1.4, z - 16.7) < .6), 53)
    r = np.hypot(f + .6, y + 4); q = rf & (f < 3) & (r < 3); put(q, 92); put(q & (r > 2.2), 57); q = rf & (f < 2.4) & (abs(y - 4.6) < 3); put(q, 21); put(q & (abs(f + .6) < .4), 57)
    # thung ho: vach loe ra ngoai, san toi, ghe go doc hai ben
    wo = 13 + np.clip(z - 11, 0, 9) * .30; wt = I(f, [-31, -29.4, -27.6], [16, 18.4, 18.8]); t = (f > -29.8 + np.clip(z - 11, 0, 9) * -.12) & (f < -4.4) & (a < wo) & (z > 8.2) & (z < wt); inn = t & (a < wo - 1.5) & (f > -28.4) & (f < -5.4) & (z > 10.6)
    put(t, 93); sk = t & (a > wo - 1); put(sk, 92); put(t & (z > wt - .9), 88); put(sk & (z < 9.2), 95); put(inn, 0)
    put((f > -28.4) & (f < -5.4) & (a < 12.6) & (z > 9.6) & (z <= 10.8), 59); put((f > -28.4) & (f < -5.4) & (a < 12.6) & (z > 9.6) & (z <= 10.8) & (np.floor((y + 20) / 2) % 2 == 0), 61); q = (f > -27) & (f < -6) & (a > 9.4) & (a < 12.6) & (z > 12.8) & (z < 14); put(q, 154); put(q & (abs(a - 11) < .4), 57)
    P = (-29.6, -23.4, -17.2, -11, -4.8)                                                                              # bon tam vach moi ben, hai tam mau phe
    for i in range(4):
        q = sk & (f > P[i] + .8) & (f < P[i + 1] - .8) & (z > 11.4) & (z < 17.2)
        if i % 2 == 0: put(q, 22); put(q & (z > 16.2), 20)
        else: put(q & ((z > 16.4) | (z < 12.2)), 94)
    for k in P: put(t & (abs(f - k) < .6) & (a > wo - 1.2), 57); put((abs(f - k - .3) < .7) & (a > wo - .4) & (a < wo + .7) & (z > 9) & (z < 17.6), 94)
    # vay che xich, bac len
    q = (f > -28) & (f < -3) & (a > 12) & (a < 16.4) & (z > 9.4) & (z < 11); put(q, 91); put(q & (z > 10.2), 89); put(q & (np.floor(f / 3) % 4 == 0), 57)
    # do dac: hom dan trong thung, cuon bat tren vach sau, xeng va cuoc hong phai, banh du phong sau ca bin ben trai
    for k in (-25.4, -8.2):
        for s in (-1, 1): q = (abs(f - k) < 2) & (abs(y - s * 6.6) < 2.6) & (z > 10.6) & (z < 15); put(q, 74 if k < -20 else 94); put(q & (z > 14.2), 90); put(q & (abs(y - s * 6.6) < .4), 57)
    d = np.hypot(f + 30, z - 19); m = (d < 2.3) & (a < 11.6); put(m, 74); put(m & (z > 19.9), 72); put(m & (z < 18), 77); put(m & (np.floor(y * .7 + z * .5) % 4 == 0), 76)
    for k in (3, 8.6): put((d < 2.6) & (abs(a - k) < .6), 57)
    # duoi: cua hau, den, moc keo
    q = (f < -28.6) & (f > -31.4) & (a < 10) & (z > 9) & (z < 16.8); put(q, 92); put(q & (a < .5), 57); put(q & (abs(a - 9.4) < .5), 57); t = q & (a > 2.2) & (a < 7.8) & (z > 11) & (z < 14); put(t, 22); put(q & (abs(a - 1.7) < .5) & (abs(z - 12.6) < 1.3), 53)
    put((f < -28.6) & (f > -30.6) & (abs(a - 11.8) < 1) & (abs(z - 10.4) < 1), 200); put((f < -28) & (f > -32) & (a < 1.2) & (z > 5.6) & (z < 7.4), 57)
    # can truoc: ong lan cap toi, hai moc, den pha boc thep
    q = (f > 26.6) & (f < 29.4) & (a < 14.6 - np.clip(f - 28, 0, 9)) & (z > 5.6) & (z < 8.8); put(q, 56); put(q & (z > 8), 52); put(q & (np.floor((y + 40) / 3.4) % 2 == 0) & (f > 28.4) & (z < 8), 21); put((np.hypot(f - 29.4, z - 9.4) < 1.7) & (a < 5.4), 55); put((np.hypot(f - 29.4, z - 9.4) < 1.7) & (a < 5.4) & (np.floor(y * 1.2) % 2 == 0), 57); put((np.hypot(f - 29.4, z - 9.4) < 2.2) & (abs(a - 5.6) < .6), 57)
    for s in (-1, 1):
        r = np.hypot(y - s * 10.6, z - 14.6); q = (f > 21) & (f < 25) & (r < 1.6); put(q, 57); put(q & (z > 15.3), 54); put(q & (f > 24.2) & (r < 1) & (z < 15), 181)
        put((f > 28) & (f < 30.4) & (abs(y - s * 10) < .7) & (z > 6) & (z < 7.8), 53)
    put((np.hypot(f + 3.4, y - 10) < .5) & (z > 19) & (z < 24.9), 57)
    return olive(C), (f, y), 0.

def turret():
    f, y, z = p = grid(12, 27, 11, 11, 40); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); R = np.hypot(f, y)
    # san quay, tru hinh non, cang
    put((R < 6.6) & (z < 12.4), 57); put((R < 6) & (z > 11.8) & (z < 12.8), 94); put((R < 3.6 - np.clip(z - 12, 0, 9) * .18) & (z > 12) & (z < 20), 92); put((R < 3.6 - np.clip(z - 12, 0, 9) * .18) & (z > 12) & (z < 20) & (y > 0), 91)
    q = (abs(a - 3) < .9) & (abs(f) < 3.2 - np.clip(z - 20, 0, 9) * .25) & (z > 17.6) & (z < 26); put(q, 91); put(q & (z > 25), 88); put((np.hypot(f, z - GP) < 1.3) & (a < 4.6), 55); put((a < 3.8) & (abs(f) < 3) & (z > 17.4) & (z < 19.6), 93)
    # khau flak: khoa nong, ap giat, nong dai, loa che lua
    u = f * np.cos(GE) + (z - GP) * np.sin(GE); v = -f * np.sin(GE) + (z - GP) * np.cos(GE); c = np.hypot(y, v)
    q = (u > -9.4) & (u < 5) & (a < 2.2) & (abs(v) < 2.3); put(q, 92); put(q & (v > 1.4), 89); put(q & (v < -1.4), 95); put(q & (u < -8.4), 57); put(q & (abs(u + 2) < .4), 57)
    q = (u > 4) & (u < GL) & (c < I(u, [4, 10, GL], [1.8, 1.45, 1.25])); put(q, 57); put(q & (v > .5), 53); q = (u > 4) & (u < 12.6) & (c < 2.2); put(q, 55); put(q & (np.floor(u / 1.25) % 2 == 0), 59); put(q & (v > 1.3), 52)
    put((u > 1) & (u < 11) & (np.hypot(y, v + 2.6) < 1), 55); q = (u > GL - 4) & (u < GL) & (c < 1.4 + (u - GL + 4) * .24); put(q, 56); put(q & (v > .9), 52); put(q & (abs(u - GL + 2.2) < .4), 62); put((u > GL - 1) & (u < GL) & (c < 1.2), 62)
    # bang dan sau vien dung tren khoa nong, thung dan ben phai
    q = (u > -6.4) & (u < -1) & (a < 1.4) & (v > 2) & (v < 6.6); put(q, 93); put(q & (v > 5.7), 89); put(q & (np.floor(v / 1.1) % 2 == 0) & (a > .8), 57); q = (u > -6) & (u < 1) & (y > 2) & (y < 5.4) & (v > -3.4) & (v < 1); put(q, 94); put(q & (v > .1), 90); put(q & (y > 4.6) & (abs(u + 2.5) < 2) & (abs(v + 1.3) < 1.2), 21)
    # la chan hai canh, vat ra sau, chua khe nong; mang mau phe va sao
    x = 5.4 - a * .34 + (z - 24) * -.10; q = (f > x - 1.1) & (f < x + .3) & (a > 2.3) & (a < 10.2 - np.clip(abs(z - 24) - 3, 0, 9) * .7) & (z > 18.2) & (z < 31.4); o = q & (f > x - .4); put(q, 93); put(o, 91); put(q & (z > 30.5), 88); put(q & (a > 9.2 - np.clip(abs(z - 24) - 3, 0, 9) * .7), 94)
    t = q & (a > 3.6) & (a < 8.4) & (z > 21) & (z < 28.4); put(t, 21); put(t & (z > 27.4), 19)
    for s in (-1, 1): put(t & star(y - s * 6, z - 23.9, 2.2), 179); put((np.hypot(y - s * 8.4, z - 19.8) < .6) & q, 57)
    # sung may tu ve: hop khoa nong va thung dan sau la chan, ao nong duc lo, nong nam ngang
    d = np.hypot(y - MG[1], z - MG[2]); q = (f > -5.6) & (f < 4.4) & (abs(y - MG[1]) < 1.5) & (abs(z - MG[2]) < 1.7); put(q, 57); put(q & (z > MG[2] + .8), 53); q = (f > -4) & (f < 1) & (y > MG[1] + 1.3) & (y < MG[1] + 4.2) & (abs(z - MG[2] + .8) < 1.9); put(q, 74); put(q & (z > MG[2] + .2), 72); put(q & (abs(f + 1.5) < .4), 57)
    q = (f > 3) & (f < 14.4) & (d < 1.6); put(q, 56); put(q & (z > MG[2] + .5), 52); put(q & (np.floor(f / 1.4) % 2 == 0) & (d > 1), 60); put((f > 14) & (f < MG[0]) & (d < 1.05), 57); put((f > MG[0] - 2.4) & (f < MG[0]) & (d < 1.4), 55); put((f > MG[0] - .9) & (f < MG[0]) & (d < .8), 62)
    # ghe xa thu trong, tay quay, kinh ngam vong
    q = (f > -8.4) & (f < -5) & (y < -2.8) & (y > -6.6) & (z > 17) & (z < 18.4); put(q, 154); q = (f > -9.4) & (f < -8) & (y < -2.8) & (y > -6.6) & (z > 17) & (z < 22); put(q, 95); put(q & (z > 21), 90); put(seg(p, None, (-6.6, -4.6, 17), (-2, -3, 14), .8), 57)
    r = np.hypot(f + 1.6, z - 21.8); q = (abs(y + 5) < .5) & (r < 2.3) & ((r > 1.5) | (abs(f + 1.6) < .4)); put(q, 54); r = np.hypot(y + 4, z - 31.6); q = (abs(f - 1.4) < .5) & (r < 2.2) & ((r > 1.4) | (abs(y + 4) < .35) | (abs(z - 31.6) < .35)); put(q, 57); put(seg(p, None, (1.4, -4, 29.6), (1, -3, 25.6), .5), 57)
    return olive(C), (f, y), 11.

if __name__ == '__main__':
    nj, out, *wr = sys.argv[1:]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('svflt', hull()), ('svflttur', turret())): emit(out, nn, n, C, fy, z0)
    if wr:                                              # ban de dung hoat anh chay no: thap da doi san ra sau
        for n, d in (('svflt', 0), ('svflttur', OFF)):
            h, L = load(f'{out}/{n}.vxl'); t, V = L[0]; b = np.array(struct.unpack('<6f', t[64:88])); b[[0, 3]] += d; save(f'{wr[0]}/{n}.vxl', h, [(t[:64] + struct.pack('<6f', *b) + t[88:], V)])
    for n, q in (('Primary', MG), ('Secondary', tip())): print(n, *(round(6.034 * v) for v in q), sep=',')
