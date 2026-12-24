"""Radar Truck cua Chau Au (ID EURDT), xe do tham doi xung voi Humvee: xe boc thep 4x4 ca bin cao, tru radar o thung sau, sung may tu ve tren noc ca bin.
Than co hai phan trong mot tep: 'body' va 'radar'. Phan radar quay deu 24 khung (WalkRate va IdleRate trong rulesmod.ini cho quay ca luc xe dung yen).
Don vi do la don vi game, f huong ra truoc, goc toa do o giua xe; thap sung co goc rieng o f = OFF (TurretOffset trong artmod.ini).
Chi dung dang va mau son nen; dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_radar_truck.py <normals.json> <thu_muc_ra>
      python3 tools/make_radar_truck.py xac <thu muc hinh da to> <thu muc tam>     tach tam radar ra de make_wrecks.py cho no bat khoi xe
"""
import json, struct, sys
import numpy as np
import make_krechet
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_abrams import vo
from polish_abrams import load, save

OFF = 24 / 6.034                                                          # truc sung so voi giua xe
RF, RZ = -16.4, 27.                                                       # tru radar: vi tri doc xe, cao chan tam
NF = 24                                                                   # khung quay (game nho toi da 32 khung)
AX, WR = (18.4, -17.6), 6.7                                               # truc banh, ban kinh banh
MUZ = (18.4, 0., 31.6)                                                    # dau nong sung, tinh tu truc sung
RN = 10.6                                                                 # noc thung thiet bi thap hon noc ca bin
SANG, VUA, TOI, DEN = 48, 91, 94, 58

def wheels(put, f, a, z):
    for k in AX:
        r = np.hypot(f - k, z - WR); an = np.arctan2(z - WR, f - k); w = (r < WR) & (a > 9.2) & (a < 14.6)
        put(w, 60); put(w & (r > WR - 1) & (np.floor(an * 11 / np.pi) % 2 == 0), 57); put(w & (abs(a - 11.8) < .5) & (r > WR - .7), 57)
        put(w & (r < 4.1) & (a > 13.4), 0); h = (a > 12.4) & (a < 13.5) & (r < 4.1); put(h, 57); put(h & (r < 3.5), 92); put(h & (r > 1.7) & (r < 3.1) & (np.floor(an * 3 / np.pi + .5) % 2 == 0), 59)
        put((r < 1.5) & (a > 12.4) & (a < 14.2), 90); put((r < .7) & (a > 12.4) & (a < 14.4), 57)

def hull():
    f, y, z = p = grid(33, 33, 16.6, 0, 27.6); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # gam xe hinh chu V chong min, hai cau xe
    put((abs(f) < 27) & (a < 2.4 + np.clip(z - 3.4, 0, 9) * 1.5) & (z > 3.4) & (z < 9), 59)
    for k in AX: put((abs(f - k) < 1.3) & (a < 10) & (abs(z - WR) < 1.3), 57)
    # than duoi: vach hong gap mot lan, phinh nhat o z = 12
    top = I(f, [-29, -4.6, -4.5, 17.6, 28.6, 29.6], [21, 21, 18, 18, 14.6, 13.2]); half = 12.9 - np.clip(z - 12.4, 0, 20) * .17 - np.clip(12.4 - z, 0, 9) * .22 - np.clip(f - 24, 0, 9) * .32
    low = I(f, [-29.5, -27.4, 27.4, 29.6], [9.4, 6.8, 6.8, 9]); h = (f > -29) & (f < 29.6) & (a < half) & (z > low) & (z < top); sk = h & (a > half - 1)
    put(h, VUA); put(h & (z > top - .9), 89); put(h & (z < 8.2), 95); put(sk & (abs(z - 12.4) < .5) & (f < 17), 89)
    # hoc banh, vanh chan bun day loe ra ngoai
    for k in AX:
        r = np.hypot(f - k, z - WR); put((r < WR + 1.5) & (a > 8.4), 0); put((r < WR + 1.5) & (a > 7.6) & (a <= 8.4) & h, 62)
        q = (r >= WR + 1.2) & (r < WR + 2.9) & (a > 9) & (a < 14.4) & (z > 7.6) & (z < 16.6); put(q, 94); put(q & (r > WR + 2.1) & (z > 10), 92)
    # mui xe: hai gan, luoi thoat nhiet, hai vach mau phe cheo
    hd = h & (f > 18) & (z > top - 1.1); put(hd & (a < 9.6) & (abs(a - 7.6) < 1.5), 21); put(hd & (abs(a - 5.7) < .45), 57); put(hd & (abs(a - 9.5) < .4), 57)
    g = hd & (a < 4.6) & (f > 20.4) & (f < 26.4); put(g, 60); put(g & (np.floor(f / .95) % 2 == 0), 57); put(hd & (f < 19), 57)
    # mat truoc: luoi tan nhiet, den boc thep, can truoc co toi keo
    q = (f > 28.2) & (f < 30.2) & (a < 7) & (z > 9.4) & (z < 13.4); put(q, 57); put(q & (np.floor(z / .95) % 2 == 0), 92); put(q & (a > 6.3), 91)
    for s in (-1, 1):
        r = np.maximum(abs(y - s * 9.2), abs(z - 11.4)); q = (f > 26.6) & (f < 29.6) & (r < 1.9); put(q, 57); put(q & (r < 1.2) & (f > 28.8), 181)
    q = (f > 28.4) & (f < 32) & (a < 11.4 - np.clip(f - 30, 0, 9) * 1.1) & (z > 5.4) & (z < 8.8); put(q, 93); put(q & (z > 8), 89); put(q & (f > 31) & (a < 3), 57); put(q & (f > 31) & (abs(a - 7.4) < 1) & (abs(z - 7) < .9), 179)
    put(seg(p, None, (30.4, -4.8, 8.6), (30.4, -4.8, 12.6), .55) | seg(p, None, (30.4, 4.8, 8.6), (30.4, 4.8, 12.6), .55) | seg(p, None, (30.4, -4.8, 12.6), (30.4, 4.8, 12.6), .55), 57)
    wheels(put, f, a, z)
    # ca bin cao, kinh chong dan nghieng, vat vao phia tren
    ct = I(f, [-4.6, -3.6, 11.4, 18.2], [25.6, 26.6, 26.6, 17.6]); ch = 11.95 - np.clip(z - 17.4, 0, 12) * .27; c = (f > -4.6) & (f < 18.2) & (a < ch) & (z > 16) & (z < ct); cs = c & (a > ch - 1.1); rf = c & (z > ct - 1) & (f < 11.6)
    put(c, VUA); put(rf, 90); put(cs & (z > 25.4), 89); put(c & (f < -3.6), 93)
    ws = c & (f > 11) & (z > ct - 1.6) & (z > 18) & (a < ch - .9); put(ws, 57); q = ws & (a > .55) & (a < 7.6) & (z > 18.9) & (z < 25.6); put(q, 198); put(q & (z > 24.2), 196)
    for l, r in ((-2.8, 3.8), (5.6, 12.8)):                                  # kinh cua: khung toi, vat theo kinh truoc
        q = cs & (f > l) & (f < np.minimum(r, 17.4 - (z - 17.6) * .74)) & (z > 19.2) & (z < 24.8); put(q, 57); q = q & (f > l + .7) & (f < np.minimum(r, 17.4 - (z - 17.6) * .74) - .8) & (z > 19.9) & (z < 24.1); put(q, 198); put(q & (z > 23), 196)
    ds = sk | cs                                                            # canh cua: khe, tay nam, mang mau phe vat cheo
    for k in (-4, 4.7, 14.2): put(ds & (abs(f - k) < .42) & (z > 8.4) & (z < 25), 57)
    put(ds & (f > -3.4) & (f < 13.8) & (abs(z - 18.4) < .4), 57)
    q = sk & (f > -3) & (f < 13.4) & (z > 13.4) & (z < 17.4); put(q & (abs(f - 4.7) > 1) & (f + z * .9 < 25.6), 20)
    for k in (-1.6, 7.2): put((abs(f - k) < 1.1) & (abs(z - 16.2) < .5) & (a > half - .5) & (a < half + .4), 57)
    q = (f > -3.6) & (f < 9.6) & (a > 9.6) & (a < 13.6) & (z > 6.6) & (z < 7.9); put(q, 57); put(q & (z > 7.2) & (np.floor(f / 1.2) % 2 == 0), 54)     # bac len
    for s in (-1, 1): put(seg(p, None, (14.6, s * 11, 18), (16.4, s * 13.4, 20.4), .45), 57); put((abs(f - 16.6) < .7) & (abs(y - s * 13.8) < 1.3) & (abs(z - 21.2) < 1.8), 57)          # guong
    q = (abs(z - 27) < .7) & (f > -4) & (f < 11) & (abs(a - 8.6) < .55); put(q, 57)                                                                                     # tay vin noc
    # thung thiet bi sau: bon ngan tu, luoi thoat nhiet, chu hieu song radar
    b = (f > -29) & (f < -5.4) & (z > 9.6) & (z < 22.4); bh = 12.5 - np.clip(z - 19.6, 0, 9) * .55; b &= a < bh; bs = b & (a > bh - 1); put(b, VUA); put(b & (z > 21.4), 90)
    r = np.hypot(f - AX[1], z - WR); put(b & (r < WR + 1.5) & (a > 8.4), 0); wheels(put, np.where(f < 0, f, 99), a, z)
    for k in (-28.2, -17.2, -6.2): put(bs & (abs(f - k) < .42) & (z > 10), 57)
    put(bs & (abs(z - 16.2) < .4) & (f < -6), 57)
    v = bs & (f > -15.6) & (f < -7.8) & (z > 17.2) & (z < 20.6); put(v, 61); put(v & (np.floor(z / .95) % 2 == 0), 57)                              # luoi may phat
    e = bs & (f > -27.2) & (f < -18.2) & (z > 16.8) & (z < 21); put(e, 21); u, w = f + 26, z - 17.4; r = np.hypot(u, w); k = (w > -.6) & (u > -.6) & ((r < 1.1) | (abs(r - 2.8) < .5) | (abs(r - 4.9) < .5)) & (np.arctan2(w, u) > -.2); put(e & k, SANG)
    # mat tren thung: vanh dai quanh tru, nap mau phe, hai binh khi
    t = b & (z > 21.4); r = np.hypot(f - RF, y); put(t & (r < 7.6), 93); put(t & (abs(r - 7.2) < .5), 57); put(t & (a > 7) & (a < 10.4) & (abs(f - RF) > 8) , 20); put(t & (abs(f + 6.2) < .4), 57)
    q = (np.hypot(f - RF, y) < 4.8 - np.clip(z - 22, 0, 9) * .5) & (z > 21.8) & (z < RZ); put(q, 92); put(q & (z < 23), 57); put(q & (abs(z - 25) < .4), 57)
    for s in (-1, 1): r = np.hypot(y - s * 9.2, z - 23.2); q = (r < 1.35) & (f > -11.4) & (f < -5.8) if s > 0 else (abs(f + 8.6) < 2.6) & (abs(y + 9.2) < 2) & (z > 22) & (z < 24.4); put(q, 93); put(q & (z > 23.8), 89); put(q & (abs(f + 8.6) < .5), 57)
    # duoi: hai canh cua, thang, den, chan chong gap, banh du phong
    q = (f < -28.2) & (f > -29.6) & (a < 9.6) & (z > 11) & (z < 20.6); put(q, 92); put(q & (a < .45), 57); put(q & ((a > 9) | (z > 20)), 57); put(q & (a > 1.6) & (a < 7.6) & (z > 16.6) & (z < 19.2), 21)
    q = (f < -29) & (f > -30.6) & (y > 2) & (y < 7.4); put(q & ((abs(y - 2.5) < .5) | (abs(y - 6.9) < .5)) & (z > 6) & (z < 16), 57); put(q & (np.floor(z / 1.9) % 2 == 0) & (z > 6) & (z < 15.6), 54)
    r = np.hypot(y + 4.6, z - 13.4); q = (f < -29) & (f > -31.6) & (r < 4.4); put(q, 60); put(q & (r < 2.4) & (f < -31), 92); put(q & (r < .9), 57); q = (f < -28) & (f > -30.6) & (a < 11.4) & (z > 7) & (z < 9.4); put(q, 57); put((f < -28.4) & (f > -30) & (abs(a - 10.8) < .9) & (abs(z - 13) < 1.2), 200)
    for s in (-1, 1):
        q = (abs(f + 27) < 1.2) & (abs(y - s * 13.2) < 1.1) & (z > 8.6) & (z < 18.4); put(q, 93); put(q & (z > 17.2), 89); put((abs(f + 27) < 1.8) & (abs(y - s * 13.2) < 1.6) & (z > 7.4) & (z < 8.8), 57)
    put(seg(p, None, (-27.6, 10.4, 22), (-27.6, 10.4, 25), .8), 57); q = seg(p, None, (-27.6, 10.4, 24), (-27.6, 10.4, 27.6), .45); put(q, 57)
    return C, (f, y), 0.

def radar():
    """tam ang ten phang nga ra sau, thanh nhan biet dich ta tren dinh, hop dien tu sau lung; toa do tinh tu chan tru, mat anten huong +f"""
    f, y, z = p = grid(10, 9, 15.4, 0, 18.6); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); th = np.radians(14); w = z - 1.6; x = f - 1.8 + w * np.tan(th)
    put((np.hypot(f, y) < 3.6) & (z < 1.6), 57); put((np.hypot(f, y) < 3) & (z > .8) & (z < 2.4), 91); q = (abs(a - 3.4) < .8) & (f > -4.4) & (f < 1) & (z > 1) & (z < 7 + f * .6); put(q, 93)      # ban xoay va hai tai do
    hw = 14.3 - np.clip(w - 11, 0, 9) * .5 - np.clip(1.6 - w, 0, 9) * .9; q = (x > -2) & (x < .6) & (a < hw) & (w > 0) & (w < 13.4); put(q, VUA); put(q & (w > 12.5), 88); put(q & (w < .9), 94)      # khung tam
    fc = q & (x > -.2); inn = (a < hw - 1.1) & (w > 1) & (w < 12.4); C[fc & inn] = 0; g = q & (x > -1) & (x <= -.2) & inn; put(g, 60); put(g & ((np.floor((y + 40) / 1.5) + np.floor(w / 1.5)) % 2 == 0), 57)                  # mat phat: luoi o nho toi, lom vao khung
    put(g & (a < .5), 92); put(g & (abs(w - 6.7) < .45), 92); put(fc & ~inn & (a > hw - 1.1) & (w > 2.4) & (w < 10.6), 20)
    bk = (x > -3.4) & (x <= -1.9) & (a < 11.4) & (w > 1.2) & (w < 11); put(bk & ((abs(a - 10.6) < .7) | (abs(a - 6.2) < .6) | (abs(w - 1.8) < .6) | (abs(w - 10.4) < .6)), 93)                                      # gan sau lung
    q = (x > -2.6) & (x <= -1.9) & (a > 6.8) & (a < 10) & (w > 2.4) & (w < 9.8); put(q, 21)
    q = (x > -6) & (x <= -1.9) & (a < 4.6) & (w > 2) & (w < 9); put(q, 92); put(q & (w > 8.2), 89); r = q & (x < -5.2) & (a < 3.6) & (w > 3.4) & (w < 7.4); put(r, 61); put(r & (np.floor(w / .95) % 2 == 0), 57)          # hop dien tu
    q = (abs(x + .9) < 1) & (a < 8.6) & (w > 13.9) & (w < 15.6); put(q, 90); put(q & (w > 15), 88); put(q & (x > -.6) & (np.floor((y + 40) / 1.4) % 2 == 0) & (w < 15), 57); put((abs(x + .9) < .6) & (abs(a - 5) < .6) & (w > 13) & (w < 14.2), 57)
    return C, (f, y), 0.

def turret():
    """tram sung may dieu khien tu trong xe: khong co xa thu"""
    f, y, z = p = grid(7, 19.4, 6.6, 26.2, 36.4); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); r = np.hypot(f, y); g = np.hypot(y, z - MUZ[2])
    put((r < 5) & (z < 27.8), 93); put((r < 5) & (r > 4.1) & (z > 27) & (z < 27.8), 89); put((r < 3.4) & (z < 28.8), 57)
    q = (a > 1.6) & (a < 2.9) & (abs(f + .4) < 2.8 - np.clip(z - 31, 0, 9) * .5) & (z > 28.4) & (z < 33.4); put(q, 91); put(q & (z > 32.5), 88); put(q & (a > 2.3) & (abs(z - 30.4) < 1) & (abs(f + .4) < 1.8), 20)
    q = (f > -4.8) & (f < 5) & (a < 1.3) & (abs(z - MUZ[2]) < 1.25); put(q, 57); put(q & (z > MUZ[2] + .6), 54); put((f >= 5) & (f < 8.4) & (g < 1.05), 58); put((f >= 5) & (f < 8.4) & (g < 1.05) & (np.floor(f * 1.3) % 2 == 0), 54); put((f >= 8.2) & (f < MUZ[0]) & (g < .8), 57); put((f > MUZ[0] - 1.6) & (f < MUZ[0]) & (g < 1.1), 55)
    q = (abs(f + .8) < 2.3) & (y > 2.9) & (y < 5.7) & (z > 28.8) & (z < 32); put(q, 93); put(q & (z > 31.2), 90); put(q & (abs(f + .8) < .45), 57)                          # thung dan
    q = (f > -2.6) & (f < 2.4) & (y < -2.9) & (y > -5.9) & (z > 30) & (z < 34); put(q, 92); put(q & (z > 33.2), 89); e = np.maximum(abs(y + 4.4), abs(z - 32)); q = (f > 1.4) & (f < 2.6) & (e < 1.4); put(q, 57); put(q & (f > 1.8) & (e < .9), 198)              # kinh ngam
    return C, (f, y), 26.2

def spin(i): return [(np.eye(3), (0, 0, 0)), (make_krechet.rz(2 * np.pi * i / NF), (RF, 0, RZ))]

def xac(src, out):
    head, L = load(f'{src}/eurdt.vxl'); one, T = load(f'{src}/eurdttur.vxl')
    def doi(q, d): t, V = q; return t[:64] + struct.pack('<6f', *(np.array(struct.unpack('<6f', t[64:88])) + [*d, *d])) + t[88:], V
    save(f'{out}/eurdt.vxl', head, [L[0], doi(T[0], (OFF, 0, 0))]); save(f'{out}/eurdttur.vxl', one, [doi(L[1], (RF, 0, RZ))])

if __name__ == '__main__':
    if sys.argv[1] == 'xac': xac(*sys.argv[2:]); sys.exit()
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); make_krechet.shell = vo
    make_krechet.write(out, nn, 'eurdt', [('body', *hull()), ('radar', *radar())], [spin(i) for i in range(NF)]); emit(out, nn, 'eurdttur', *turret())
    print('FLH', *(round(6.034 * v) for v in MUZ), 'TurretOffset', round(6.034 * OFF))
