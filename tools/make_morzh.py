"""Morzh (ID SVMRZ, "hai ma"): xe loi nuoc boc thep phun lua cua phe Xo Viet, doi xung voi Borillo cua Mental Omega ve vai tro. Tac tu dau, khong dung khoi cua game goc hay cua mod nao.
Dang: than thuyen mui hech om lay hai xich, tam chan song gap tren mui, buong lai thap co hai den tron; hai ong phun lua dai nhu cap nga o hai ben mui.
Lung la hai cua nap dai cho sau linh, hai ong xa dung, hai binh nhien lieu mau phe va hai chan vit phut nuoc sau duoi.
svmrz: tren can. svmrzw: duoi nuoc, than chim den vay thep, tam chan song dung len, ong tho keo cao, bot song quanh mep nuoc.
Don vi do la don vi game, f huong ra truoc. In ra diem ban (FLH).
Chay: python3 tools/make_morzh.py <normals.json> <thu_muc_ra> [xac]   (xac: tach buong lai thanh svmrztur.vxl cho make_wrecks.py)
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_demo_trucks import lamp, hazard
from make_rhino import olive, star

NY, NF, NZ, TF, TZ = 11.6, 26.0, 18.4, 41.0, 16.2        # ong phun: lech tam, goc (xa, cao), dau nong (xa, cao)
SINK = 8.0                                               # do chim khi noi tren nuoc

def body(water=False):
    f, y, z = grid(39, 47.5, 24, 0, 40 if water else 34); a = abs(y); p = (f, y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # gam va xich; banh ti dia dac
    put((a < 11) & (z > 3.4) & (z < 11) & (f > -30) & (f < 27), 57); tracks(put, f + 1, a, z, 30, (-18, -9, 0, 9, 18), 11.4, 18.2)
    for k in (-18, -9, 0, 9, 18): r = np.hypot(f + 1 - k, z - 4.3); w = (a > 17.4) & (a < 18.9); put(w & (r < 4.1), 57); put(w & (r < 3.2), 91); put(w & (r < 3.2) & (z > 5.4), 89); put(w & (r < 1.9), 94); put(w & (r < .9), 88)
    # than thuyen: hong phinh o z = 14, day mui hech len, mat ben vat vao tren
    wm = I(f, [-36, -33, 12, 24, 32, 35], [16.4, 20, 20, 17.4, 11.6, 7.6]); hw = np.where(z > 14, wm - (z - 14) * .62, wm - (14 - z) * .20); low = I(f, [-36, -31, 16, 26, 35], [11.6, 8.8, 8.8, 11.2, 17]); top = I(f, [-36, -33, -9, 9, 24, 35], [18, 21.4, 22.4, 22.4, 21.2, 20.2])
    b = (f > -36) & (f < 35) & (a < hw) & (z > low) & (z < top); sk = b & (a > hw - 1.15); rf = b & (z > top - .95); up = sk & (z >= 14) & ~rf; lo = sk & (z < 14); bow = b & (f > 25) & (z < low + 1.3)
    put(b, 92); put(lo, 93); put(up, 91); put(rf, 90); put(bow, 94); put(sk & (abs(z - 14) < .55), 88); put(rf & (a > hw - 1.6), 88); put(lo & (z < low + 1), 95)
    # hong: vay thep ba tam (tam giua mau phe, soc canh bao o tam sau), dinh tan, lo chau mai
    for i, (q0, q1) in enumerate(((-30.6, -17.6), (-16.4, -3.4), (-2.2, 10.8))):
        c = (q0 + q1) / 2; v = (f > q0) & (f < q1) & (a > hw - 1) & (a < hw + 1.1) & (z > 7.6) & (z < 13.4); o = v & (a > hw + .1); put(v, 92); put(o & (z > 12.5), 89); put(o & (z < 8.5), 95)
        t = o & (abs(f - c) < 4.6) & (z > 8.9) & (z < 12.3)
        if i == 1: put(t, 22); put(t & (z > 11.5), 20)
        else: put(t & (z < 9.6), 94); [put(o & (np.hypot(f - c - j, z - 10.8) < .65), 57) for j in (-4.4, 0, 4.4)]
        for j in (q0 + .6, q1 - .6): put(o & (abs(f - j) < .5), 57)
        t = up & (abs(f - c) < 2.7) & (abs(z - 17.4) < 1.8); put(t, 93); put(t & (z > 18.5), 88); put(t & (np.hypot(f - c, (z - 17.2) * 1.1) < 1.1), 62)                      # lo chau mai
    for q in (-31.6, -17, -2.8, 11.4): put(up & (abs(f - q) < .5), 94)
    t = up & (f > 13) & (f < 23) & (z > 15.4) & (z < 19); put(t, 21); put(t & star(f - 18, z - 17.2, 2.2), 179); put(t & ((f < 13.8) | (f > 22.2)), 57)                                    # sao hai ben mui
    # tay vin doc mep, day cap keo ben trai
    put(seg(p, None, (-28, 15.9, 22.2), (4, 16.1, 22.2), .5), 57); put(seg(p, None, (-28, -15.9, 22.2), (4, -16.1, 22.2), .5), 57); [put((abs(f - q) < .5) & (abs(a - 15.9) < .5) & (z > 20) & (z < 22.4), 57) for q in (-27, -17, -7, 3)]
    # tam chan song: gap tren mui (can) hoac dung len (nuoc)
    if water:
        m = (abs(f - 33 - (z - 20) * .16) < .8) & (a < 11 - np.clip(z - 25, 0, 9) * .5) & (z > 19) & (z < 28.6); put(m, 91); put(m & (z > 27.7), 88); put(m & (abs(a - 5.5) < .5), 57); t = m & (a < 4.6) & (z > 21) & (z < 26.6); put(t, 21); put(t & star(-y, z - 23.8, 2.5), 179)
        for s in (-1, 1): put(seg(p, None, (32.4, s * 7, 25), (25, s * 7, 21), .55), 57)
    else:
        zt = I(f, [22, 35.4], [21.4, 20.2]); m = (f > 21.4) & (f < 34.6) & (a < 9.6 - np.clip(f - 30, 0, 9) * .55) & (z > zt - .6) & (z < zt + 1); put(m, 91); put(m & ((f < 22.3) | (a > 8.7 - np.clip(f - 30, 0, 9) * .55)), 88); put(m & (abs(f - 28) < .45), 57)
        t = m & (z > zt + .1) & (f > 23) & (f < 32.6) & (a < 5.4); put(t, 21); put(t & star(y, 27.8 - f, 3.4), 179)
    # buong lai: hop vat truoc sau, ba khe nhin boc thep, hai den tron co chup
    ft = 17.6 - np.clip(z - 21, 0, 9) * .85; bk = 2.4 + np.clip(z - 24, 0, 9) * .5; cw = 10.6 - np.clip(z - 22, 0, 9) * .55; k = (f > bk) & (f < ft) & (a < cw) & (z > 20.6) & (z < 27.6); fr = k & (f > ft - 1.1); s_ = k & (a > cw - 1.1); r_ = k & (z > 26.7)
    put(k, 92); put(s_, 91); put(fr, 91); put(r_, 89); put(r_ & (a > 5.4), 88); put(k & (z < 21.9), 57)
    g = fr & (z > 23.2) & (z < 25.8) & (a < 8.4); put(g, 57); put(g & (z > 23.9) & (z < 25.2) & (abs(a - 5.2) < 2.3), 62); put(g & (z > 24.6) & (z < 25.2) & (abs(a - 5.8) < 1.5), 197); put(g & (z > 23.9) & (z < 25.2) & (a < 1.9), 62)
    g = s_ & (f > 6) & (f < 11) & (z > 23.4) & (z < 25.6); put(g, 57); put(g & (z > 24.1) & (z < 25.1) & (f > 6.8) & (f < 10.2), 62)
    d = np.hypot(f - 7.6, y); put((d < 4) & (z > 27) & (z < 28.6), 93); put((d < 4) & (z > 28) & (z < 28.6), 89); put((d < 4) & (d > 3.2) & (z > 28) & (z < 28.6), 57); put((d < 1.2) & (z > 28) & (z < 30.4), 57); put((d < 1.2) & (z > 29.6), 54)          # nap chi huy va kinh tiem vong
    for s in (-1, 1): put((abs(y - s * 8.6) < 1.7) & (f > 14.6) & (f < 18.8) & (z > 20.8) & (z < 23.2), 57); lamp(put, f, y, z, 19.4, s, 8.6, 22.6, 2.1)
    # cap nga: gia thep hai ben mui, ong phun dai chuc nhe xuong, vo tan nhiet dau nong, moi lua
    for s in (-1, 1):
        A, B = (NF, s * NY, NZ), (TF, s * NY, TZ); q = lambda t: tuple(np.array(A) * (1 - t) + np.array(B) * t)
        m = (abs(f - 23.6) < 4.6) & (abs(y - s * NY) < 2.7) & (z > 16.4) & (z < 22.2 - np.clip(f - 25, 0, 9) * .6); put(m, 93); put(m & (z > 21.2 - np.clip(f - 25, 0, 9) * .6), 88); put(m & (abs(f - 23.6) < .5), 57)
        put(seg(p, None, A, q(.95), 1.05), 56); put(seg(p, None, A, q(.95), 1.05) & (z > NZ - (f - NF) * (NZ - TZ) / (TF - NF) + .35), 52); put(seg(p, None, q(.02), q(.16), 1.8), 57); m = seg(p, None, q(.60), q(.94), 1.5); put(m, 57); put(m & (np.floor(f / 1.3) % 2 == 0), 54); put(seg(p, None, q(.93), q(1), 1.35), 59); put(seg(p, None, q(.985), q(1), .8), 62)
        put(seg(p, None, (NF, s * (NY + 1.6), NZ - .6), (TF - 4.6, s * (NY + 1.5), TZ - .5), .5), 74); put((np.hypot(f - TF + 2.4, np.hypot(y - s * NY, z - TZ - 1.5)) < .9), 184)                                             # ong moi va dom lua moi
    # noc khoang linh: hai cua nap dai mo sang hai ben, vach mau phe, quai
    for s in (-1, 1):
        m = (f > -22) & (f < -1) & (y * s > .7) & (y * s < 8.8) & (z > top - .4) & (z < top + 1.1); put(m, 92); put(m & (z > top + .3), 89); put(m & ((abs(f + 21.5) < .5) | (abs(f + 1.5) < .5) | (abs(y * s - 8.3) < .5)), 57)
        t = m & (z > top + .3) & (abs(f + 11.5) < 5.4) & (abs(y * s - 4.6) < 2); put(t, 21); put(t & (abs(f + 11.5) < .5), 57); put((abs(y * s - 4.6) < 1.6) & (abs(f + 18.6) < .5) & (z < top + 2) & (z > top), 57)
        put((abs(f + 6) < 1.3) & (abs(y * s - 9.4) < .7) & (z > top - .5) & (z < top + 1.5), 54)                                                                                    # ban le
        # binh nhien lieu nam doc vai sau, dai thep
        c = np.hypot(y - s * 12.4, z - top - 1.6); m = (c < 2.7) & (f > -33) & (f < -23.4); put(m, 22); put(m & (z > top + 3), 20); put(m & (z < top), 24); [put((c < 3) & (abs(f - q) < .55), 57) for q in (-32.4, -28.2, -24)]
        # ong xa / ong tho
        h = 35 if water else 28.4; c = np.hypot(f + 25.6, y - s * 5); put((c < 1.5) & (z > 20) & (z < h), 57); m = (c < 2.1) & (z > 22.6) & (z < 26.6); put(m, 54); put(m & (np.floor(z / 1.2) % 2 == 0), 57); put((c < 2) & (z > h - 1.6) & (z < h), 53)
        # duoi: hai ong phut nuoc, den hau
        c = np.hypot(y - s * 10.4, z - 12.4); put((c < 3.4) & (f > -38) & (f < -34), 57); put((c < 3.4) & (c > 2.5) & (f < -36.4) & (f > -38), 54); put((c < 2.3) & (f < -36.6) & (f > -37.4), 62); put((f > -37) & (f < -35) & (abs(y - s * 14.4) < 1.1) & (abs(z - 17.4) < .9), 200)
    e = b & (f < -34.9); put(e & (a < 7.4), 93); put(e & (a > 6.8) & (a < 7.8), 57); put(e & (a < .5), 57); hazard(put, e & (a < 6.6) & (z > 17) & (z < 18.6), y + z)
    put((f > -26) & (f < -23.6) & (a < 3) & (z > 21.6) & (z < 24.4), 57); put((np.hypot(f + 23, y + 9.4) < .5) & (z > 21) & (z < (39 if water else 33.4)), 57)                                                      # ang-ten
    # moc keo truoc
    for s in (-1, 1): put((f > 32) & (f < 36.4) & (abs(y - s * 3.4) < .8) & (abs(z - 17.4) < 1), 53)
    zz = z
    if water:                                                                # cat phan chim, them bot song om than
        n = int(round(SINK * 2)); C = np.concatenate([C[:, :, n:], np.zeros_like(C[:, :, :n])], 2); low1 = z < 1.2; put = painter(C)
        ww = I(f, [-38, -34, 12, 24, 33, 37], [15, 19.6, 19.6, 16, 6, 0]); d = a - np.where(ww > 1, ww, -9); w = np.sin(f * .55) * .7 + np.sin(f * 1.7 + 1) * .5
        o = low1 & (C == 0) & (d > -1) & (d < 2.0 + w) & (f > -38) & (f < 38); put(o, 35); put(o & (d > .9 + w * .6), 87); put(o & (f > 24) & (z < 1), 33)
        o = low1 & (f < -36) & (abs(a - 10.4) < 3.4 + w) & (C == 0); put(o, 34)
    return olive(C), (f, y), 0.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn'])
    if len(sys.argv) > 3:
        C, (f, y), z0 = body(); z = z0 + np.arange(C.shape[2]) / 2.; k = (f > 1.6) & (f < 20.4) & (abs(y) < 11) & (z[None, None] > 20.6); emit(out, nn, 'svmrz', np.where(k, 0, C).astype(np.uint8), (f, y), z0); i = int(np.argmax(z > 20.6)); emit(out, nn, 'svmrztur', np.where(k, C, 0).astype(np.uint8)[:, :, i:], (f, y), float(z[i])); sys.exit()
    for n, w in (('svmrz', False), ('svmrzw', True)): C, fy, z0 = body(w); emit(out, nn, n, C, fy, z0)
    for n, q in (('can', 0), ('nuoc', SINK)): print(n, *(round(6.034 * v) for v in (TF, NY, TZ - q)), sep=',')
