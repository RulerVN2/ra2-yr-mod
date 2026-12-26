"""Krot Repair Truck (ID SVKROT), xe sua chua 6x6 dung chung ba phe Xo Viet, dung lai theo tranh va goi mau cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: ca bin vat kinh nghieng, thanh can soc canh bao, luoi tan nhiet dung, hai tu do nghe co tay nam, hai ong khoi den dung sau, san go, mam xoay vien mau phe,
thap vuong co bien chu thap xanh, dau phat tia gan den hai vong xanh, hai ong dan vang hai ben. Sua so voi goi: than dai hon (62 thay 48), thap thu nho, son reu cung bo voi Medved va Rhino, banh sam.
Don vi do la don vi game, f huong ra truoc, y duong la ben trai xe. In ra diem phat tia (FLH). Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_krot.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_rhino import olive
from fit_units import nhan
from polish_abrams import save

AX, WR = (-20.4, -6.6, 18.6), 6.7                                       # truc banh, ban kinh
ZT, GZ, GF = 23.6, 29.4, 17.6                                          # mam thap, truc dau phat, mat thau kinh
XANH, NHAT = 171, 168
CO = 1.08                                                              # phong sau khi tac: do trong game thay xe hoi be canh Rhino

def wheels(put, f, a, z):
    for k in AX:
        r = np.hypot(f - k, z - WR); an = np.arctan2(z - WR, f - k); w = (r < WR) & (a > 9.4) & (a < 15.4)
        put(w, 60); put(w & (r > WR - 1) & (np.floor(an * 11 / np.pi) % 2 == 0), 57); put(w & (abs(a - 12.4) < .5) & (r > WR - .7), 57)
        put(w & (r < 4) & (a > 14.2), 0); h = (a > 13) & (a < 14.4) & (r < 4); put(h, 57); put(h & (r < 3.3), 94); put(h & (r > 1.7) & (r < 3.1) & (np.floor(an * 3 / np.pi + .5) % 2 == 0), 57)
        put((r < 1.5) & (a > 13) & (a < 15), 92); put((r < .7) & (a > 13) & (a < 15.2), 57)

def hull():
    f, y, z = p = grid(33, 34, 17, 0, 31); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # khung gam, cau xe
    put((f > -29) & (f < 28) & (a < 8.6) & (z > 5.4) & (z < 11), 59)
    for k in AX: put((abs(f - k) < 1.4) & (a < 11) & (abs(z - WR) < 1.4), 57)
    # san than chinh: mot tam dai, hoc banh khoet tron
    b = (f > -30) & (f < 28.4) & (a < np.where(f < 1.6, 14.2, 12.8)) & (z > 9.4) & (z < 13.6); put(b, 93); put(b & (z > 12.8), 90); put(b & (z < 10.4), 95)
    # tu do nghe hai ben thung sau: bon ngan, tay nam, tam mau phe o goc sau
    bw = 14.2 - np.clip(z - 19.4, 0, 9) * .7; t = (f > -30) & (f < .6) & (a < bw) & (z >= 13) & (z < 21); s_ = t & (a > bw - 1); put(t, 92); put(s_, 91); put(t & (z > 20.1), 90)
    for k in (-29.4, -21.6, -11, -.2): put(s_ & (abs(f - k) < .45) & (z > 13.4), 57)
    put(s_ & (abs(z - 13.7) < .4), 57)
    q = s_ & (f > -28.6) & (f < -22.4) & (z > 14.6) & (z < 19.2); put(q, 21)
    for l, r in ((-20.6, -12), (-10, -1.2)):
        q = s_ & (f > l) & (f < r) & (z > 14.6) & (z < 19.2); put(q, 94); put(q & (z > 18.5), 91); put(q & ((f < l + .7) | (f > r - .7)), 57)
        c = (l + r) / 2; put((abs(f - c) < 1.9) & (abs(z - 17) < .8) & (a > 13.6) & (a < 15), 52); put((abs(f - c) < 1.9) & (abs(z - 16.1) < .4) & (a > 13.4) & (a < 14.4), 57)
    # noc thung: hai luoi thoat nhiet hai ben, san go giua, gio mau phe doc mep
    rf = t & (z > 20.1); put(rf & (a > 10.8) & (f < -8), 20)
    for s in (-1, 1):
        q = (f > -26) & (f < -9.4) & (abs(y - s * 7.4) < 2.9) & (z > 20.4) & (z < 22.2); put(q, 94); put(q & (z > 21.4) & (np.floor((f + 40) / 1.35) % 2 == 0), 57); put(q & ((f < -25.3) | (f > -10.1)), 92)
    q = (f > -25) & (f < -10) & (a < 4) & (z > 20.4) & (z < 22); put(q, 147); put(q & (np.floor((y + 20) / 1.7) % 2 == 0) & (z > 21.2), 151); put(q & (abs(abs(f + 17.5) - 4) < .5), 57)
    # hai ong khoi dung, dau be ra sau
    for s in (-1, 1):
        put((np.hypot(f + 28, y - s * 10.4) < 1.55) & (z > 19) & (z < 27), 57); q = (np.hypot(f + 28, y - s * 10.4) < 2) & (z > 21.4) & (z < 25.6); put(q, 54); put(q & (np.floor(z / 1.1) % 2 == 0), 57)
        put(seg(p, None, (-28, s * 10.4, 26.8), (-30.4, s * 10.4, 28), 1.45), 57); put((np.hypot(y - s * 10.4, z - 28.2) < 1) & (f < -30.7) & (f > -32.2), 62)
    # ca bin: mui vat, kinh truoc nghieng hai o, cua hong hai kinh
    ct = I(f, [1.6, 2.6, 18.4, 25, 28.4], [22, 23, 23, 15.9, 14.9]); cw = 13.4 - np.clip(z - 15.4, 0, 12) * .36; c = (f > 1.6) & (f < 28.4) & (a < cw) & (z > 11) & (z < ct); cs = c & (a > cw - 1.1)
    put(c, 92); put(cs, 91); put(c & (z > ct - 1) & (f < 18.6), 90); put(cs & (z > 21.4), 89); put(c & (f < 2.6), 57)
    put(c & (f > 24.6) & (z > ct - 1), 91)
    ws = c & (f > 17.6) & (z > ct - 1.5) & (z > 16.2) & (a < cw - .8); put(ws, 57); q = ws & (a > .6) & (a < cw - 1.9) & (z > 16.9) & (z < 22); put(q, 198); put(q & (z > 20.3), 196)
    for l, r in ((4, 9.4), (11, 20)):
        g = np.minimum(r, 24.4 - (z - 15) * .9); q = cs & (f > l) & (f < g) & (z > 16.4) & (z < 21.2); put(q, 57); q = q & (f > l + .7) & (f < g - .8) & (z > 17) & (z < 20.6); put(q, 198); put(q & (z > 19.6), 196)
    put(cs & (abs(f - 10.2) < .4) & (z > 11.4), 57)
    # cua mau phe va vach vat xuong vom banh truoc
    q = cs & (f > 3.4) & (f < 24 - (z - 11) * .6) & (z > 11.8) & (z < 15.4) & (abs(f - 10.2) > .8); put(q, 20); put((abs(f - 5.6) < 1.5) & (abs(z - 14.2) < .55) & (a > 12.8) & (a < 14), 52)
    r = np.hypot(f - AX[2], z - WR); q = (r >= WR + 1) & (r < WR + 2.7) & (a > 9.4) & (a < 15) & (z > 8.4); put(q, 94); put(q & (r > WR + 1.9), 21)
    q = (f > 2) & (f < 9.6) & (a > 11) & (a < 14.8) & (z > 6.4) & (z < 7.8); put(q, 57); put(q & (z > 7.1) & (np.floor(f / 1.2) % 2 == 0), 54)                                 # bac len
    # hoc banh truoc sau
    for k in AX: r = np.hypot(f - k, z - WR); put((r < WR + 1) & (a > 9), 0)
    r = np.minimum(np.hypot(f - AX[0], z - WR), np.hypot(f - AX[1], z - WR)); q = (r >= WR + .9) & (r < WR + 2) & (a > 9.4) & (a < 14.8) & (z > 9) & (f < 2); put(q, 57)
    wheels(put, f, a, z)
    # mat truoc: luoi tan nhiet dung, den, can soc canh bao
    q = (f > 26.6) & (f < 29.2) & (a < 7.6) & (z > 9.6) & (z < 15); put(q, 60); put(q & (f > 28) & (np.floor((y + 40.65) / 1.3) % 2 == 0), 54)
    for s in (-1, 1): m = np.maximum(abs(y - s * 10), abs(z - 12.8)); q = (f > 26) & (f < 29.4) & (m < 2.1); put(q, 57); put(q & (m < 1.4) & (f > 28.4), 181)
    q = (f > 27.4) & (f < 31.6) & (a < 14 - np.clip(f - 29.6, 0, 9) * .8) & (z > 5) & (z < 9.2); put(q, 57); e = q & (f > 30) & (z > 5.6); put(e, 57); put(e & (np.floor((y * np.where(y > 0, 1, -1) + z * .8 + 40) / 2.2) % 2 == 0), 185); put(q & (z > 8.4), 93)
    for s in (-1, 1): put((f > 31) & (f < 32.6) & (abs(y - s * 5) < .8) & (abs(z - 6.6) < .9), 57)
    # chan chong gap hai goc sau, cua va den hau, moc keo
    for s in (-1, 1):
        q = (abs(f + 30.6) < 1.1) & (abs(y - s * 11.6) < 1.3) & (z > 5.6) & (z < 18.4); put(q, 57); put(q & (z > 17), 185); put((abs(f + 30.6) < 1.7) & (abs(y - s * 11.6) < 1.9) & (z > 4.4) & (z < 6), 57); put((f < -29.4) & (f > -31) & (abs(y - s * 8.4) < .9) & (abs(z - 12) < 1), 200)
    q = (f < -29.4) & (f > -30.8) & (a < 6.8) & (z > 12) & (z < 20); put(q, 93); put(q & ((a < .45) | (a > 6.2) | (z > 19.4)), 57); put(q & (a > 1.6) & (a < 5.2) & (z > 15.6) & (z < 18.4), 21)
    q = (f < -29) & (f > -31.6) & (a < 9.6) & (z > 6.6) & (z < 9); put(q, 57); put((f < -31) & (f > -33) & (a < 1.1) & (abs(z - 8) < 1), 54)
    # mam thap: be thep, vanh den, vien mau phe
    r = np.hypot(f, y); put((r < 8.6) & (z > 19) & (z < 22.2), 94); put((r < 8.2) & (z >= 22) & (z < 22.8), 20); put((r < 7.4) & (z >= 22) & (z < ZT), 57)
    # tren noc ca bin: den xoay vang, vach mau phe
    put(c & (z > 22) & (f > 9) & (f < 13) & (a < 9), 21); q = (abs(f - 13.6) < 1.1) & (abs(y - 5.4) < 1.6) & (z > 22) & (z < 24.6); put(q, 57); put(q & (z > 23.3), 181)
    return olive(C), (f, y), 0.

def turret():
    f, y, z = p = grid(12, 20, 9, ZT - .2, 38); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); r = np.hypot(f, y); g = np.hypot(y, z - GZ)
    put((r < 6.4) & (z < ZT + 1.6), 57); put((r < 5.6) & (z > ZT + .8) & (z < ZT + 2.4), 94)
    # hop may: hong dung, mep tren vat
    hw = 5.9 - np.clip(z - 32.2, 0, 9) * .8; b = (f > -8.6) & (f < 4.4 - np.clip(z - 31.6, 0, 9) * .7) & (a < hw) & (z > 25.4) & (z < 34.4); s_ = b & (a > hw - 1); put(b, 92); put(s_, 91); put(b & (z > 33.5), 90); put(b & (z < 26.4), 95)
    put(b & (z > 33.5) & (a < 3.6) & (f < 1) & (np.floor((f + 40) / 1.35) % 2 == 0), 57); q = b & (f < -7.6) & (a < 4.4) & (z > 27) & (z < 32.4); put(q, 57); put(q & (np.floor(z / 1.1) % 2 == 0), 61); put(b & (f < -7.6) & ~q, 95)
    # bien chu thap: khung mau phe, tam thep, chu thap xanh
    q = (f > -7.8) & (f < 3.4) & (z > 25.8) & (z < 32.8) & (a > 5) & (a < 6.6); put(q, 20); i = (f > -6.6) & (f < 2.2) & (z > 26.9) & (z < 31.8) & (a > 5) & (a < 6.8); put(i, 58)
    k = (a > 5) & (a < 7) & (((abs(f + 2.2) < 1.05) & (abs(z - GZ) < 2.4)) | ((abs(f + 2.2) < 2.5) & (abs(z - GZ) < 1.05))); put(k, 173)
    # dau phat: co gan, hai vong xanh, chup lon, thau kinh
    for lo, hi, w, c in ((3.6, 6.4, 3.5, 57), (6, 13, 2.7, 56), (12.4, 16.4, 3.5, 57), (16.2, 17, 3, 54)): put((f >= lo) & (f <= hi) & (g < w), c)
    an = np.arctan2(z - GZ, y); put((f > 12.4) & (f < 16.4) & (g < 3.5) & (g > 2.7) & (np.floor(an * 7 / np.pi) % 2 == 0), 54); put((f > 3.6) & (f < 6.4) & (g < 3.5) & (g > 2.7) & (np.floor(an * 7 / np.pi) % 2 == 0), 54)
    for k in (8, 10.6): put((abs(f - k) < .75) & (g < 3.2), XANH)
    put((f > 16.2) & (f < GF - .3) & (g < 2.2), 172); put((f > 16.2) & (f < GF) & (g < 1.4), NHAT)
    for s in (-1, 1): put(seg(p, None, (3, s * 5, GZ - 1.6), (9, s * 4.2, GZ - 1.8), .85), 147); put(seg(p, None, (9, s * 4.2, GZ - 1.8), (13.4, s * 3.4, GZ - 1.6), .75), 57)
    put((np.hypot(f + 6.4, y - 3.6) < .45) & (z > 34) & (z < 38), 57)
    return olive(C), (f, y), ZT - .2

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    for n, (C, fy, z0) in (('svkrot', hull()), ('svkrottur', turret())): emit(out, nn, n, C, fy, z0); save(f'{out}/{n}.vxl', *nhan(f'{out}/{n}.vxl', CO))
    print('; diem phat tia', ','.join(str(round(6.034 * CO * v)) for v in (GF + .5, 0, GZ)))
