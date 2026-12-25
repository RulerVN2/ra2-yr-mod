"""Bulwark cua European Coalition (ID EUBLW), xe che chan cap 4: than thep 8x8, long kinh loi truong phia sau om boi bon tru, hai binh tu dien nam doc suon, u laser phong thu xoay rieng phia truoc.
Dung lai tu dau theo tranh cua chu mod; khong dung khoi cua game goc hay cua mod nao. Don vi do la don vi game, f huong ra truoc, y duong la ben trai xe; u laser co goc rieng o f = OFF.
Chay: python3 tools/make_bulwark.py <normals.json> <thu_muc_ra>, roi qua tools/blender/to_khoi.py. In ra FLH.
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_apocalypse import tan
from make_lancer import SANG, hop

OFF, ZB = 10.4, 27.                                                      # truc u laser, cao noc xe
AX, WR = (25.4, 8.8, -8.6, -25.4), 7.
DF, DR = -9.4, 7.8                                                       # tam long kinh, ban kinh loi

def hull():
    f, y, z = p = grid(41, 41, 22.4, 0, 60); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    put((abs(f) < 33) & (a < 4 + np.clip(z - 4, 0, 9) * 1.4) & (z > 4) & (z < 11), 59)
    for k in AX: put((abs(f - k) < 1.3) & (a < 13) & (abs(z - WR) < 1.3), 57)
    # than: hong dung thap, vai vat, mui nem dai co hai kinh lai
    top = I(f, [-38, -36, 14, 32, 38.4], [21, ZB, ZB, 16.4, 11.4]); half = 18.4 - np.clip(z - 19, 0, 20) * .62 - np.clip(11 - z, 0, 9) * .5 - np.clip(f - 29, 0, 12) * .42; low = I(f, [-38, -35, 33, 38.4], [12, 8.4, 8.4, 10])
    h = (f > -38) & (f < 38.4) & (a < half) & (z > low) & (z < top); sk = h & (a > half - 1); rf = h & (z > top - .95)
    put(h, 93); put(h & (z < 9.6), 95); put(sk & (z > 19), 93); put(sk & (abs(z - 19) < .5), 90); put(rf, 91); put(h & (f > 37), 94); put(h & (f < -36.8), 55)
    for k in AX:
        r = np.hypot(f - k, z - WR); put((r < WR + 1.4) & (a > 11.6), 0); put((r < WR + 1.4) & (a > 10.8) & (a <= 11.6) & h, 62); an = np.arctan2(z - WR, f - k)
        w = (r < WR) & (a > 12) & (a < 19); put(w, 60); put(w & (r > WR - 1.3) & (np.floor(an * 11 / np.pi) % 2 == 0), 57); put(w & (r < 4.6) & (a > 17.6), 0); q = (a > 16.4) & (a < 17.7) & (r < 4.6); put(q, 57); put(q & (r < 4), 94); put(q & (r > 2.1) & (r < 2.8), 57); put((r < 1.7) & (a > 16) & (a < 18.6), 92)
    # bon tam giap treo moi ben: vien khe, den ngoc o mep tren, vach mau phe o tam hai va tam bon (nhu tranh)
    for i, k in enumerate((26.6, 9.2, -8.4, -26)):
        e = abs(f - k); q = (e < 7.4 - np.clip(15 - z, 0, 9) * .22) & (a > 16.4) & (a < 20 - np.clip(z - 19.4, 0, 9) * .7 - np.clip(f - 29, 0, 12) * .42) & (z > 12.6) & (z < 21); o = q & (a > 18.8 - np.clip(z - 19.4, 0, 9) * .7 - np.clip(f - 29, 0, 12) * .42); put(q, 95); put(o, 95); put(q & (z > 20), 91); put(o & (e > 6.5), 57); put(o & (z < 13.4), 95)
        put(o & (e < 3.7) & (z > 17.6) & (z < 19.8), 57); put(o & (e < 3.1) & (z > 18) & (z < 19.4), SANG)
        if i % 2 == 0: put(o & (e < 5) & (z > 14.2) & (z < 16.2), 19)
        else: put(o & (abs(e - 4.6) < .6) & (abs(z - 15.2) < .7), 57)
    # mui: hai kinh lai lon, khe thong gio, vach mau phe vat doc hai mep
    gl = h & (f > 14.6) & (f < 38) & (z > top - 1.3); put(gl & (a < 11.6), 90); q = gl & (abs(a - 4.7) < 4.2) & (f > 17) & (f < 26); put(q, 57); q = gl & (abs(a - 4.7) < 3.5) & (f > 17.8) & (f < 25.2); put(q, 198); put(q & (f < 20.4), 196)
    put(gl & (abs(f - 28.4) < .4) & (a < 12), 57); tan(put, gl, f, a, (15.8, 29.6, 35), (2.4, 7.2), .55)
    e = sk & (z > 19.4) & (z < 24.4) & (f > 13.6) & (f < 24.4) & (abs(z - 19 - (24.4 - f) * .42) < 1.3); put(e, 19)
    # vach mau phe nghieng tren vai, noi u laser voi binh tu dien
    for s in (-1, 1): q = (f > -11.4) & (f < 9) & (y * s > 11.4) & (y * s < 15.4) & (z > 21) & (z < I(f, [-11, 9], [27.6, 23.6])); put(q, 19); put(q & (z > I(f, [-11, 9], [27.6, 23.6]) - .9), 17); put(q & (y * s > 14.6), 21)
    # can truoc, den pha, moc keo
    q = (f > 35.4) & (f < 40.4) & (a < 11.6) & (z > 9) & (z < 13.4); put(q, 93); put(q & (z > 12.6), 89); put(q & (f > 39.6) & (a < 6.6) & (z > 10) & (z < 12.4), 57); put(q & (f > 39.6) & (a < 6) & (z > 10.2) & (z < 12.2) & (np.floor((y + 40) / 1.5) % 2 == 0), 92)
    for s in (-1, 1):
        q = hop(put, p, 34, 38, s * 12.6 - 2, s * 12.6 + 2, 13, 16.6); put(q & (f > 37.2) & (abs(y - s * 12.6) < 1.5) & (abs(z - 14.8) < 1), 181); put(q & (f > 37.2) & (abs(y - s * 12.6) < .7) & (abs(z - 14.8) < .6), 32)
        k = np.hypot(f - 40.6, z - 9.6); put((k < 2) & (k > .8) & (abs(y - s * 8.6) < .8), 53)
        t = (f < -37) & (f > -39) & (abs(y - s * 13) < 1.4) & (abs(z - 16.4) < 1.4); put(t, 57); put(t & (f < -38.2) & (abs(z - 16.4) < .9), 200)
    # duoi: cua hau hai canh, can
    r = h & (f < -36.8); put(r & (a < 9.4) & (z > 11.4) & (z < 23), 58); put(r & (a < 10) & (z > 11) & (z < 23.6) & ((a > 9.4) | (z > 23) | (z < 11.6) | (a < .4)), 53); put(r & (abs(a - 4.8) < 1.6) & (abs(z - 19.6) < .9), 198); put((f < -36.4) & (f > -39) & (a < 14) & (z > 8) & (z < 10), 57)
    # noc: nap cua nguoi lai, hop khi tai, mam u laser
    for s in (-1, 1): q = (abs(f - 13.8) < 1.1) & (abs(y - s * 8.6) < 3) & (z > ZB - 1) & (z < ZB + 1); put(q, 57); put(q & (z > ZB + .3), 60)
    r = np.hypot(f - OFF, y); put((r < 7.8) & (z > ZB - 1) & (z < ZB + .8), 57); put(rf & (r > 7.8) & (r < 8.6), 94)
    # be loi truong: bat giac hai bac
    o8 = lambda k: np.maximum(np.maximum(abs(f - DF), a), (abs(f - DF) + a) * .72) / k; o = o8(1.); q = (o < 11.4) & (z > ZB - 1) & (z < ZB + 3.6); put(q, 92); put(q & (o > 10.4), 93); put(q & (z > ZB + 2.6), 89); q = (o < 9.4) & (z > ZB + 3) & (z < ZB + 5); put(q, 57); put(q & (z > ZB + 4), 55)
    # loi tinh the: vom det nhieu mat nam gon trong long thep. Ban dau dung cao, dinh va dau tru deu sang nen o co that nhin nhu nguoi may; vi vay chi phan bung vom duoc sang, moi thu phia tren deu la thep toi
    c = z - ZB - 4.6; R = DR * np.sqrt(np.clip(1 - ((c - 3.4) / 7.8)**2, 0, 1)); g = (o8(1.) < R) & (c > 0) & (c < 10.6); put(g, 9); an = np.arctan2(y, f - DF); put(g & (np.floor(an * 4 / np.pi + c * .16) % 2 == 0), SANG); put(g & (np.abs((an * 4 / np.pi + c * .16) % 1 - .5) > .42), 198)
    q = (o < 6.6) & (c > 8.6) & (c < 11.6); put(q, 58); put(q & (o > 5.4), 93); put(q & (c > 10.6), 55); put(q & (c > 10.6) & (o < 3.4), 57); put((o < 1.4) & (c > 10.6) & (c < 12.4), 9)
    # bon tru om loi: chan thep, than nghieng vao vanh dinh, khong den
    for sf in (-1, 1):
        for sy in (-1, 1): A = np.array((DF + sf * 8.2, sy * 8.2, ZB + 2.)); B = np.array((DF + sf * 5., sy * 5., ZB + 15.4)); q = seg(p, None, A, B, 2.3) & (z > ZB + 2) & (z < ZB + 16.4); put(q, 59); put(q & ((f - DF) * sf + y * sy > 15. - (z - ZB) * .42), 57); put(q & (abs(z - ZB - 8.4) < .7), 185)
    # hai binh tu dien nam doc: dai mau phe, vong dai dong, khe sang phia ngoai
    for s in (-1, 1):
        d = np.hypot(y - s * 12.6, z - ZB - 2.6); q = (f > -34.6) & (f < -16.6) & (d < 4.4 - np.clip(-33.6 - f, 0, 1) - np.clip(f + 17.6, 0, 1)); put(q, 19); put(q & (z > ZB + 5), 17); put(q & (z < ZB + .4), 22); put(q & ((f < -32.8) | (f > -18.4)), 57)
        for k in (-29.4, -25.6, -21.8): e = q & (abs(f - k) < .75); put(e, 88)
        e = q & (y * s > 15.) & (abs(z - ZB - 2.4) < 1.5) & (f > -32) & (f < -19); put(e, 57); put(e & (np.floor(f * .8 + 40) % 3 != 0), SANG)
        q = hop(put, p, -35, -16, *sorted((s * 8.4, s * 14.6)), ZB - 1.6, ZB - .2, (91, 93, 95)); put(seg(p, None, (-17, s * 10, ZB + 3.4), (-14.6, s * 7, ZB + 3.4), 1.), 54)
        q = hop(put, p, -1.6, 3.6, s * 12.4 - 1.6, s * 12.4 + 1.6, 24, 28.4); put(q & (y * s > 13) & (abs(z - 26.8) < .8) & (abs(f - 1) < 2), 198)
    # luoi thoat nhiet sau loi, ang-ten
    q = rf & (f < -24) & (f > -34) & (a < 7); put(q, 57); put(q & (np.floor((f + 40) / 1.5) % 2 == 0), 92)
    for y0, z1 in ((9.4, 52), (-9.4, 46)): put((np.hypot(f + 36, y - y0) < .55) & (z > ZB - 6) & (z < z1), 57); put((np.hypot(f + 36, y - y0) < 1.2) & (z > ZB - 6) & (z < ZB), 60)
    return C, (f, y), 0.

def turret():
    f, y, z = p = grid(17, 17, 15.4, ZB, 46); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); k = z - ZB; r = np.hypot(f, y)
    put((r < 7.) & (k > .4) & (k < 2.4), 92); put((r < 7.) & (r > 6) & (k < 1.6) & (k > .4), 57); put((r < 6.4) & (k > 1.6) & (k < 2.6), 89)
    m = (abs(f + .6) < 4.8) & (a < 5) & (k > 2) & (k < 10); put(m, 95); put(m & (a > 4.1), 95); rf = (abs(f + .6) < 5.2) & (a < 5.4) & (k > 9.2) & (k < 11); put(rf, 19); put(rf & (k > 10.2), 17); put(rf & (abs(a - 5) < .5), 21)
    # thau kinh lon ben trai, ong laser manh ben phai
    d = np.hypot(y - 1.8, k - 6.2); q = (d < 3.2) & (f > 3.4) & (f < 6.6); put(q, 57); put(q & (d < 2.3) & (f > 5.6), SANG); put(q & (d < 1.) & (f > 5.6), 9)
    d = np.hypot(y + 3.4, k - 5.2); q = (d < 1.9) & (f > 2) & (f < 7.4); put(q, 57); q = (d < 1.35) & (f > 7) & (f < 15.4); put(q, 55); put(q & (k > 5.8), 51); put(q & (abs(f - 10.6) < 2) & (k > 4.8), SANG); put((d < 1.7) & (f > 14.2) & (f < 16), 57); put((d < .8) & (f > 15.4) & (f < 16.2), SANG)
    q = (abs(f + 5.4) < 1.4) & (a < 3.6) & (k > 3) & (k < 8.4); put(q, 57); put(q & (np.floor((k + 9) / 1.4) % 2 == 0), 93)
    return C, (f, y), ZB

def flh(): return [round(6.034 * 16.2), round(6.034 * -3.4), round(6.034 * (ZB + 5.2))]

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); emit(out, nn, 'eublw', *hull()); emit(out, nn, 'eublwtur', *turret()); print('TurretOffset', round(OFF * 6.034), 'FLH', flh())
