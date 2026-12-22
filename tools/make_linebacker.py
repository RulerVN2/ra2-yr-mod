"""Dung xe phong khong Linebacker cua My: than xich kieu xe bo binh My, thap kieu Shilka/Tunguska, bon nong, tam ong ten lua, hai radar.
Ban laser thay bon nong sung bang bon cuc phat laser. Dung tu dau; don vi do la don vi game, f huong ra truoc, goc toa do o truc thap.
Chay: python3 tools/make_linebacker.py <normals.json> <thu_muc_ra>
"""
import json, struct, sys
import numpy as np
from polish_abrams import load, save
from make_f22 import shell

VOX = 2.0; TH = np.radians(21); F0, Z0 = -1.0, 22.6            # goc ngang nong va truc quay cua cum sung
GY, GW, GU = (9.2, 13.6), -.6, 31.5                            # vi tri ngang cua hai nong moi ben, cao, dau nong (toa do cum sung)
MY, MW, MU = (9.7, 13.1), (4.2, 7.4), 8.2                      # tam ong ten lua
I = lambda q, xs, ys: np.interp(q, xs, ys)

def grid(b, f, y1, z0, z1):
    X = np.arange(-f, b, 1 / VOX); Y = np.arange(-y1, y1 + .01, 1 / VOX); Y -= Y.mean(); x, y, z = np.meshgrid(X, Y, np.arange(z0, z1, 1 / VOX), indexing='ij'); return -x, y, z

def painter(C):
    def put(m, c): C[m] = c
    return put

def body():
    f, y, z = grid(30, 31, 17.4, 0, 18.5); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # xich: ranh guoc, banh dan, sau banh ti
    e = np.clip(abs(f) - 20.5, 0, 9); lo = e * .72; hi = 9.6 - e * .3; tr = (abs(f) < 28.2) & (a > 10.6) & (a < 16) & (z >= lo) & (z < hi)
    put(tr, 60); ed = tr & ((z < lo + 1.3) | (z > hi - 1.1) | (abs(f) > 27)); put(ed, 57); put(ed & (np.floor((f + z * .6) / 1.5) % 2 == 0), 54)
    for k in (-25, -17.6, -10.6, -3.6, 3.4, 10.4, 17.4, 25):
        big = abs(k) < 20; r = np.hypot(f - k, z - (3.7 if big else 5.9)); s = (a > 15) & (a < 16.5); R = 3.2 if big else 2.3
        put(s & (r < R), 57); put(s & (r < R - .7), 92); put(s & (r < R - 1.5), 57); put(s & (r < .8), 89)
    # vay suon: nam tam giap roi, dai mau phe chay giua
    top = I(f, [-28, -24, 21, 27.6], [10.4, 12, 12, 9.8]); sk = (f > -28) & (f < 27.6) & (a > 10) & (a < 17) & (z > 6.8) & (z < top - np.clip(a - 15.6, 0, 9) * .8)
    put(sk, 91); put(sk & (z > top - .8 - np.clip(a - 15.6, 0, 9) * .8), 89); put(sk & (a > 16) & (z < 7.6), 95)
    for k in (-22.4, -11.2, 0, 11.2, 22.4): put(sk & (abs(f - k) < 4.7) & (a > 16) & (z > 8.1) & (z < 10.6), 19 if abs(k) != 11.2 else 93)
    for k in (-16.8, -5.6, 5.6, 16.8): put(sk & (abs(f - k) < .4), 57)
    # than: mui vat dai, san cao, duoi thang
    top = I(f, [-27, -25.5, 10.5, 18, 27.5], [12.4, 14.8, 14.8, 13.2, 7.6]); low = I(f, [-27, 20, 27.5], [3.6, 3.2, 5.6]); hw = 11.6 - np.clip(z - 12, 0, 9) * .75
    h = (f > -27) & (f < 27.5) & (a < hw) & (z < top) & (z > low); put(h, 92); put(h & (z > top - .9), 90); put(h & (z < 5.4), 95)
    gl = h & (f > 13.5) & (z > top - .9)
    put(gl, 91); put(gl & (abs(a - 7.7) < 1.5) & (f < 24), 19); put(gl & (abs(f - 20.4) < .35), 57); put(gl & (abs(f - 24.8) < .5), 57)
    dr = gl & (np.hypot(f - 16.6, (y + 3.2) * 1.05) < 2.9); put(dr, 93); put(dr & (np.hypot(f - 16.6, (y + 3.2) * 1.05) > 2.3), 57)                    # nap lai xe va kinh tiem vong
    for q in (-5.2, -3.2, -1.2): put((abs(f - 19.6) < .6) & (abs(y - q) < .75) & (z > top - 1) & (z < top + .5), 9)
    put(gl & (abs(y - 3.8) < 2.3) & (f > 14.4) & (f < 19.2) & (np.floor(f * .9) % 2 == 0), 57)                                                       # luoi gio dong co
    nose = h & (f > I(z, [5.6, 7.6], [26, 25.6])); put(nose, 93)
    for s in (-1, 1):
        r = np.hypot(y - s * 8.4, z - 8.9); lamp = (r < 1.7) & (f > 21) & (f < 25.6); put(lamp, 57); put(lamp & (r < 1.2) & (f > 24.6), 33)
        put((np.hypot(f - 27.4, z - 6.2) < 1.1) & (abs(y - s * 4.8) < .6), 57)
        put((abs(f - 25) < .9) & (abs(y - s * 13.2) < 2.6) & (z > 9.4) & (z < 11.2), 93)
        put((f < -26.6) & (f > -28.2) & (abs(y - s * 9.3) < 1) & (abs(z - 9.6) < .9), 200)                                                            # den hau
        # thung do hai ben san sau
        bx = (abs(f + 19.4) < 4.6) & (abs(y - s * 13.2) < 2.8) & (z > 11.4) & (z < 14.6); put(bx, 93); put(bx & (z > 13.8), 90); put(bx & (abs(abs(f + 19.4) - 2.3) < .35), 57)
    put(h & (f < -26.2) & (a < 7) & (z > 5.4) & (z < 12), 93); put(h & (f < -26.2) & (abs(a - 6.4) < .4) & (z > 5) & (z < 12.4), 57); put(h & (f < -26.2) & (abs(z - 8.7) < .4) & (a < 2), 57)    # cua sau
    dk = h & (z > top - .9) & (f < -14) & (f > -25); put(dk & (a < 7.4) & (np.floor(f * .85) % 2 == 0), 57)
    ring = np.hypot(f + .5, y); put((ring < 11.4) & (z > 14) & (z < 15.8), 57); put((ring < 10.6) & (z >= 15.4) & (z < 17), 94)
    return C, (f, y), 0.

def turret(laser):
    f, y, z = grid(21, 34, 17, 16.4, 43); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); eye = 200 if laser else 9
    u = (f - F0) * np.cos(TH) + (z - Z0) * np.sin(TH); w = -(f - F0) * np.sin(TH) + (z - Z0) * np.cos(TH)
    # khoi giua: thap hep, ma vat, tran nghieng
    k = z - 16.4; fr = I(k, [0, 2.4, 9], [8.6, 10.6, 4.6]) - np.clip(a - 3.4, 0, 9) * .9; bk = -15.6 + np.clip(k - 5, 0, 9) * .55; half = 7.6 - np.clip(k - 5.6, 0, 9) * .5
    h = (k > 0) & (k < I(f, [-15, -6, 4], [8.2, 9.6, 9.6])) & (a < half) & (f < fr) & (f > bk)
    tp = I(f, [-15, -6, 4], [8.2, 9.6, 9.6]); put(h, 92); put(h & (k > tp - .8), 90); put(h & (k < 1.6), 95); put(h & (a > half - .7) & (k > 2.4) & (k < 5.6) & (f < -4.2) & (f > -14.4), 19)
    put(h & (k > tp - .8) & (abs(a - 4.3) < .8) & (f < 2.4) & (f > -12), 19); put(h & (abs(f + 3) < .35) & (k > 5), 57)
    put(h & (f < bk + .8) & (a < 5) & (k > 2) & (k < 6.4), 57); put(h & (f < bk + .8) & (a < 4.4) & (k > 2.4) & (k < 6) & (np.floor(k * 1.2) % 2 == 0), 61)
    hat = np.hypot(f + 1, y + 2.4); put((hat < 2.3) & (k > 9) & (k < 10.6), 93); put((hat < 1.5) & (k > 10) & (k < 11), 57)
    # radar ngam: dia tron truoc mui, hoi ngua
    pc = (9.4, 24.8); T2 = np.radians(14); p = (f - pc[0]) * np.cos(T2) + (z - pc[1]) * np.sin(T2); q = -(f - pc[0]) * np.sin(T2) + (z - pc[1]) * np.cos(T2); rr = np.hypot(y, q)
    put((abs(f - 7) < 2.6) & (a < 2) & (abs(z - 24.2) < 1.8), 57); put((rr < 5) & (p > -.4 - (25 - rr**2) * .045) & (p < 1), 93)
    put((rr < 5) & (p > .3) & (p < 1.1), 57); put((rr < 4.3) & (p > .3) & (p < 1.3), 88); put((rr < 4.3) & (rr > 3.2) & (p > .3) & (p < 1.3), 19); put((rr < 1.2) & (p > .3) & (p < 2.3), eye)
    # radar quet: cot sau, luoi cong mau phe hai dau
    put((np.hypot(f + 10.6, y) < 1.7) & (z > 24) & (z < 34), 57); put((np.hypot(f + 10.6, y) < 2.4) & (z > 24) & (z < 27), 93)
    for s in (-1, 1): put((abs(y - s * (z - 27) * .62) < .7) & (abs(f + 10.8) < .8) & (z > 27) & (z < 35), 57)
    d = f + 11.8 - y**2 * .034; H = 3.9 - np.clip(a - 7, 0, 9) * .42; zz = z - 36.4; pn = (abs(d) < .85) & (a < 11.6) & (abs(zz) < H)
    put(pn, 91); put(pn & (d > 0) & ((np.floor(a / 1.5 + .5) % 2 == 0) & (np.floor((zz + 9) / 1.4) % 2 == 0)), 57); put(pn & (a > 8.2), 19); put(pn & (abs(zz) > H - .9), 88)
    put((abs(zz) < .7) & (a < .9) & (d > 0) & (d < 4.6), 57); put((abs(zz) < 1) & (a < 1.2) & (d > 3.6) & (d < 5.2), eye)
    # hai cum hoa luc: tay treo, hop sung, hop bon ong ten lua
    put((abs(u - .4) < 3.4) & (a > 6) & (a < 9.4) & (abs(w - .4) < 2.6), 57)
    cr = (u > -7.6) & (u < 7.4) & (a > 8.3) & (a < 14.6) & (w > -3.4) & (w < 1.9); put(cr, 92); put(cr & (w > 1.1), 90); put(cr & (w < -2.2), 95); put(cr & (a > 13.9) & (u > -5.6) & (u < 1.6) & (w > -2) & (w < .9), 19); put(cr & (abs(u - 3.4) < .4), 57)
    ms = (u > -9.4) & (u < 7.6) & (a > 8) & (a < 14.8) & (w > 2.3) & (w < 9.2 - np.clip(a - 13.6, 0, 9) * .7); put(ms, 91); put(ms & (w > 8.3), 89); put(ms & (abs(u + 1.2) < 2.1), 19); put(ms & (abs(abs(u + 1.2) - 2.4) < .35), 57)
    sa = np.arctan2(w - 5.9, u + 1.2); sr = np.hypot(u + 1.2, w - 5.9)                                                          # sao trang
    put(ms & (a > 14) & (sr < 2.7) & (sr < .95 + 1.75 * np.maximum(0, 1 - np.abs((sa - np.pi / 2 + np.pi / 5) % (2 * np.pi / 5) - np.pi / 5) / .52)), 15)
    put(ms & (u < -8.6), 57); put(ms & (u > 6.7), 93); put((abs(u - 1) < 1.6) & (abs(a - 11.4) < 2) & (w > 1.6) & (w < 2.6), 57)
    for my in MY:
        for mw in MW:
            r = np.hypot(a - my, w - mw); put((r < 1.42) & (u > 5) & (u < MU), 57); put((r < 1.0) & (u > 6) & (u < MU + .5), 88); put((r < .55) & (u > 7) & (u < MU + 1.4), 182)
    for g in GY:
        r = np.hypot(a - g, w - GW)
        if laser:                                       # loi do trong vong tu, thau kinh lon o dau
            put((u > 7) & (u < GU - 2) & (r < .8), 200); put((u > 7) & (u < GU - 4) & (abs(a - g) < .5) & (w < GW - .6) & (w > GW - 1.5), 57)
            for q in (9, 13, 17, 21, 25): put((abs(u - q) < 1.05) & (r < 1.55), 89 if q % 8 == 1 else 92); put((abs(u - q) < .4) & (r < 1.7), 57)
            put((u > GU - 5) & (u < GU - .8) & (r < 1.6), 57); put((u > GU - 1.4) & (u < GU) & (r < 1.15), 200)
        else:                                           # phao tu dong: ao nuoc lam mat, nong mong, loa giam giat
            put((u > 7) & (u < GU - 2) & (r < .85), 57); put((u > 7) & (u < 18) & (r < 1.5), 54); put((u > 7) & (u < 18) & (r < 1.55) & (np.floor(u / 1.6) % 3 == 0), 60); put((u > GU - 4.2) & (u < GU) & (r < 1.4), 57); put((abs(u - GU + 2) < .5) & (r > .9) & (r < 1.4), 52)
    if not laser:
        for q in (16.6, 24): put((abs(u - q) < .6) & (abs(a - 11.4) < 2.6) & (abs(w - GW) < .5), 57)
    # ong khoi va ang ten
    for s in (-1, 1):
        for j in range(3): put((np.hypot(y - s * (4.6 + j * 1.2), z - 19.4) < .55) & (f > 5) & (f < 8.9 - j * .9), 57)
    put((np.hypot(f + 13.4, y - 6) < .45) & (z > 23) & (z < 42), 57); put((np.hypot(f + 13.4, y - 6) < .9) & (z > 23) & (z < 25), 60)
    return C, (f, y), 16.4

def flh(u, y, w): return [round(6.034 * v) for v in (F0 + u * np.cos(TH) - w * np.sin(TH), y, Z0 + u * np.sin(TH) + w * np.cos(TH))]

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); head, L = load('assets/usa_t1/usbdgtur.vxl'); t0 = L[0][0]; hva = open('assets/usa_t1/usbdgtur.hva', 'rb').read()
    for name, (C, (f, y), z0) in (('uslbk', body()), ('uslbkl', body()), ('uslbktur', turret(0)), ('uslbkltur', turret(1))):
        V = shell(C, nn); d = np.array(C.shape); assert d.max() < 256; mn = np.array([f.min() - .5 / VOX, y.min() - .5 / VOX, z0]); mx = mn + d / VOX
        save(f'{out}/{name}.vxl', head, [(t0[:64] + struct.pack('<6f', *mn, *mx) + bytes([int(q) for q in d]) + t0[91:], V)])
        open(f'{out}/{name}.hva', 'wb').write(hva[:16] + struct.pack('<2I', 1, 1) + hva[24:40] + struct.pack('<12f', 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0)); print(name, len(V), d.tolist())
    print('; nong, thu tu cheo ben'); [print(f'Burst{i}', *flh(GU, s * g, GW), sep=',') for i, (s, g) in enumerate(((1, GY[1]), (-1, GY[1]), (1, GY[0]), (-1, GY[0])))]
    print('; ten lua'); [print(f'Burst{i}', *flh(MU + 1, s * m, h), sep=',') for i, (s, m, h) in enumerate(((1, MY[1], MW[1]), (-1, MY[1], MW[1]), (1, MY[0], MW[0]), (-1, MY[0], MW[0])))]
