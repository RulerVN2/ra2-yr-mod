"""Hayate Scout cua Pacific Coalition (ID PAHAY), robot trinh sat bon banh, dung lai theo tranh va goi mau cua chu mod. Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: than hinh trung vat canh treo giua bon tay don, mai thep co may che mat, mot mat xanh trong khe toi, cam hai tam vat ve hop sung, nong co ao thung lo, chan bun goc mau phe co vach trang, hai an ten cong nguoc ra sau.
Sua so voi goi: dai va banh to hon (mau goi 38 x 31, nho hon Humvee), mau phe chi con o chan bun, vien vanh va vach mai, than thep xam cung bo voi Humvee va Mizuchi. Sung gan chet: ca xe quay ve muc tieu.
Don vi do la don vi game, f huong ra truoc, y duong la ben trai xe. In ra FLH. Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_hayate.py <normals.json> <thu_muc_ra> [thu muc xac: tach vo than khoi khung banh cho make_wrecks]
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_lancer import SANG

AX, WY, WR = (14.6, -14.4), 14.4, 7.6                                    # hai truc, tam banh, ban kinh banh
GZ, GF = 11.4, 25.4                                                      # truc sung, dau nong
EZ = 17.2                                                                # tam mat
XANH, NUOC = 198, 196

def hull(phan=None):
    f, y, z = p = grid(28, 25, 22, 0, 40); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # tay don: hai thanh cheo tu than ra truc, khop tron, giam xoc
    for k in AX:
        n = np.sign(k)
        for s in (-1, 1):
            put(seg(p, None, (k - n * 7, s * 5, 13.4), (k, s * 11, WR + 3.4), 1.7), 57); put(seg(p, None, (k - n * 6, s * 5, 9), (k, s * 11.4, WR), 1.3), 58)
            put(seg(p, None, (k - n * 4.4, s * 6.4, 16.4), (k - n * .6, s * 10.4, WR + 3), .95), 92); q = (np.hypot(f - k + n * 3.4, z - 12.2) < 2.3) & (abs(a - 8.8) < 1.2) & (y * s > 0); put(q, 94); put(q & (np.hypot(f - k + n * 3.4, z - 12.2) < 1.1) & (a > 9), 57)
    # bung toi, cam thep vat hai ben
    lo = I(f, [-13, -8, 9, 14], [10, 7.2, 7, 9.4]); w = I(f, [-14, -11, -3, 6, 12, 15.6], [5, 7.6, 9.2, 9, 6.6, 3.4])
    b = (f > -13.4) & (f < 14.4) & (a < w - 1.1 - np.clip(11 - z, 0, 9) * .55) & (z > lo) & (z < 20); put(b, 57); put(b & (z < 9), 60)
    j = (f > -2) & (f < 15.4 - np.clip(z - 13, 0, 9) * .5 - np.clip(12 - z, 0, 9) * .5) & (a < w - .1 - np.clip(12.6 - z, 0, 9) * .8) & (z > 9.2) & (z < 14.6 - np.clip(4 - f, 0, 9) * .15); s_ = j & (z < 14); put(j, 92); put(s_ & (z > 12.6), 92); put(j & (z > 13.7), 89)
    put(j & (abs(f - 3.4) < .4), 57); put(j & (abs(a - 3.6) < .35) & (f > 9), 57)
    # hong giua: tam mau phe hep giua hai banh, khe hut gio
    h = (f > -10) & (f < 1.6) & (a < w + .1) & (z > 11.2) & (z < 16.6); put(h, 93); q = h & (a > w - 1) & (f > -7.6) & (f < .2) & (z > 12) & (z < 15.2); put(q, 57); put(q & (f > -6.8) & (f < -.6) & (z > 12.6) & (z < 14.6), 19)
    # mai thep: mat gap, may chia mui ra truoc che mat
    top = I(f, [-14.6, -12.6, -7, 0, 6, 11, 15.8], [18.4, 21, 23.8, 24.6, 23.8, 21.6, 18.8]) - np.clip(a - 3.6, 0, 9) * I(f, [-14, -4, 8, 15], [.5, .62, .62, .3]); hw = I(f, [-14.6, -11, -3, 5, 10, 13.6, 16.2], [5.6, 8.2, 10, 9.7, 8, 5.6, 1.6]); duoi = I(f, [-14.6, -4, 4, 9, 16], [15, 15.6, 16.4, 18.4, 18.2]) + np.clip(5 - a, 0, 5) * (f > 9) * .16
    m = (f > -14.6) & (f < 16.2) & (a < hw - np.clip(z - 17.4, 0, 9) * .5) & (z > duoi) & (z < top); rf = m & (z > top - 1); put(m, 94); put(rf, 91); put(rf & (f > 9.4), 90); put(m & (z < duoi + .8), 57); put(m & ~rf & (z > duoi + .8) & (z < duoi + 1.7), 92)
    put(m & ~rf & (abs(f - 6.4) < .4), 57); put(m & ~rf & (abs(f + 3.4) < .4), 57)
    put(rf & (abs(a - 3.7) < .35) & (f > -7) & (f < 9), 57); put(rf & (a < 3.7) & ((abs(f - 8.8) < .4) | (abs(f + 6.8) < .4)), 57)
    put(rf & (abs(f - 3.6 + a * .9) < 1.) & (a < 3.3), 20); put(rf & (a > 4.6) & (abs(f + 1) < 3.2) & (a < 7.4), 91)
    q = m & (a > 5.4) & (z > duoi + 2.2) & (z < duoi + 6) & (f > -1.8) & (f < 4.6); put(q, 57); put(q & (np.floor((f + z * .5 + 40) / 1.3) % 2 == 0), 62)
    # khoi may sau mai, luoi tan nhiet, den hau
    q = (f > -14) & (f < -7.4) & (a < 3.5) & (z > 20) & (z < 25.2 - np.clip(-10 - f, 0, 9) * .8); put(q, 92); put(q & (z > 24.2 - np.clip(-10 - f, 0, 9) * .8), 90); put(q & (z > 23.8 - np.clip(-10 - f, 0, 9) * .8) & (a < 2.5) & (np.floor((f + 40) / 1.2) % 2 == 0), 57)
    q = (f > -15.4) & (f < -12) & (a < 5.4) & (z > 10) & (z < 17.4); put(q, 57); put(q & (f < -14.4) & (a < 4.2) & (z > 11) & (z < 16.4) & (np.floor(z / 1.25) % 2 == 0), 92)
    # khe mat toi va mat xanh
    put((f > 6) & (f < 13) & (a < 6.4) & (z > 14) & (z < 18.4) & (a < w - 1), 60)
    r = np.hypot(y, z - EZ + .6); put((f > 9) & (f < 14.4) & (r < 3), 57); put((f > 9) & (f < 15) & (r < 2.4), XANH); put((f > 9) & (f < 15.5) & (r < 1.7), NUOC); put((f > 9) & (f < 15.9) & (r < .9), SANG)
    # hop sung duoi cam, nong co ao thung lo
    q = (f > 9) & (f < 15.6) & (np.maximum(a, abs(z - GZ)) < 2.5) & (a + abs(z - GZ) < 3.7); put(q, 94); put(q & (f > 14.8), 57); g = np.hypot(y, z - GZ); put((f > 14) & (f < GF - 2) & (g < 1.35), 57); put((f > 16) & (f < GF - 2.6) & (g > .8) & (g < 1.4) & (np.floor(f * .8) % 2 == 0), 54); put((f > GF - 2.4) & (f < GF) & (g < 1.6), 57); put((f > GF - .7) & (g < .7) & (f < GF), 0)
    # bon banh lon gai sau, vien vanh mau phe, chan bun goc
    for k in AX:
        n = np.sign(k); e = (f - k) * n; r = np.hypot(e, z - WR); an = np.arctan2(z - WR, e); w = (r < WR) & (a > WY - 3.7) & (a < WY + 3.7); put(w, 60); put(w & (r > WR - 1.2) & (np.floor(an * 9 / np.pi + np.sign(a - WY) * .5) % 2 == 0), 57)
        o = (a > WY + 2.5) & (a < WY + 3.8); put(o & (r < 4.6), 0); q = (a > WY + 1.4) & (a <= WY + 2.5) & (r < 4.6); put(q, 58); put(o & (r > 3.5) & (r < 4.5), 57); put(o & (r > 3.3) & (r < 4.1), 22); put(q & (r > 1.6) & (r < 3.4) & (np.floor(an * 2.5 / np.pi + .5) % 2 == 0), 94); put((a > WY + 1.4) & (a < WY + 3.3) & (r < 1.5), 92)
        H = I(e, [-9.4, -5.6, 1.6, 7, 9.8], [12.4, 17.4, 17.8, 14.8, 10.4]) - np.clip(a - WY - 2.2, 0, 9) * .7 - np.clip(WY - 2.6 - a, 0, 9) * .7; c = (e > -9.4) & (e < 9.8) & (a > WY - 4.4) & (a < WY + 4.6) & (z < H) & (z > H - 2.2) & (r > WR + .5); tp = c & (z > H - 1.)
        put(c, 93); put(tp, 91); put(c & (e > -4.4), 21); put(c & (a < WY - 3.2), 57); put(c & ((e < -8.5) | (z < H - 1.7)), 57); put(c & (abs(e - 4.4) < 1.), 88); put(c & (abs(e + 5.4) < .35), 57); put(c & (e > -4.4) & (a > WY + 3.4) & (abs(e - 4.4) > 1.), 22)
        if n < 0: put(c & (e > 8.6) & (abs(a - WY) < 1.6), 200)
        else: put(c & (e > 8.6) & (abs(a - WY) < 1.6), 181)
    # an ten cong nguoc, de o vai sau
    for s in (-1, 1):
        put(seg(p, None, (-7, s * 6.4, 20), (-7.6, s * 6.7, 23), 1.2), 57); P = [(-7.6, s * 6.7, 23), (-9.4, s * 7.6, 28), (-12.4, s * 8.6, 31.6), (-15.6, s * 9.4, 34)]
        for u, v in zip(P, P[1:]): put(seg(p, None, u, v, .66), 60)
        put(np.sqrt((f + 15.6)**2 + (y - s * 9.4)**2 + (z - 34)**2) < 1.05, 57)
    vo = (z > 14.4) & (a < np.where(z > 21, 13, 9.9))                       # xac xe: vo than, may va an ten bat ra, khung banh o lai
    if phan: C = np.where(vo == (phan == 'vo'), C, 0)
    return C, (f, y), 0.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); emit(out, nn, 'pahay', *hull())
    if len(sys.argv) > 3: emit(sys.argv[3], nn, 'pahay', *hull('khung')); emit(sys.argv[3], nn, 'pahaytur', *hull('vo'))
    print('; FLH', ','.join(str(round(6.034 * v)) for v in (GF + 1, 0, GZ)))
