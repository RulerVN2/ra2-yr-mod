"""Hinh cho chieu ho tro cua Latin Union (docs/SUPPORT_POWERS.md), tat ca tac/ve tu dau:
  ltspl  may bay rai khoi: van tai hai dong co canh quat, canh cao, binh khoi duoi canh, cua duoi mo      (voxel, qua tools/blender/to_khoi.py)
  ltwbm  ten lua Wall Destroyer: than ngan map, mui khoan thep, vach cam                                   (voxel, nhu tren)
  ltsmo  dam khoi day phun ra tu mat dat roi tan (bang mau svafx.pal)
  svsmk  cum khoi nho cua tau Tuman (chep vao assets/soviet)
  ltsmd  mui ten cam nho chi xuong: dich trong khoi gay it sat thuong hon; ltsga  ngon lua nho: Napalm Surge
Chay: python3 tools/make_latin_powers.py <normals.json> <thu_muc_ra>
"""
import json, sys
from types import SimpleNamespace
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit
from make_apocalypse import paint
from make_orbital_fx import ease, shp
from make_strazh_fx import HINH, khung
from make_tesla_fx import noise

TO = 1.35                                                    # sai canh 91, dai 85: may bay bom khoi cua Mental Omega 107 x 95

def plane():
    f, y, z = (v / TO for v in grid(31 * TO, 32 * TO, 33.6 * TO, -7 * TO, 15 * TO)); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # than tron, bung phang, duoi vuot len
    R = I(f, [-31, -24, -12, 18, 25, 29, 31.4], [.8, 2.2, 4.6, 4.8, 4.2, 2.6, .5]); zc = I(f, [-31, -12, 20, 31], [3.6, .4, 0, -1.2]); d = np.hypot(y, (z - zc) * np.where(z < zc, 1.12, 1)); q = d < R
    put(q, 92); put(q & (z - zc > R * .55), 90); put(q & (z - zc < -R * .45), 95)
    for k in (-20, -11, -2, 8, 17): put(q & (abs(f - k) < .3), 57)
    put(q & (f > 22.4) & (f < 26.4) & (z - zc > R * .30) & (z - zc < R * .86), 60); put(q & (f > 23) & (f < 26) & (z - zc > R * .42) & (z - zc < R * .8) & (a > .5), 104)                         # kinh buong lai
    for k in range(-6, 16, 4): put(q & (abs(f - k) < .8) & (abs(z - zc - 1.1) < .8) & (a > 3), 60)
    put(q & (f < -13) & (f > -25) & (z - zc < -R * .5) & (a < 2.6), 60); put(q & (abs(f - 13) < 1.6) & (z - zc < R * .5), 20)                                                                                                       # cua duoi mo, dai mau phe
    # canh cao thang, mep sau vuot nhe
    le = I(a, [0, 9, 32.6], [9.4, 9.4, 6.6]); te = I(a, [0, 9, 32.6], [-1.6, -1.6, 1.2]); zw = 4.7 + a * .035; w = (a < 32.6) & (f < le) & (f > te) & (abs(z - zw) < I(a, [0, 33], [1.25, .75])); put(w, 91); put(w & (z > zw + .2), 90)
    put(w & (f > le - 1), 57); put(w & (f < te + 2.4), 94); put(w & (abs(f - te - 2.4) < .3), 57); put(w & (a > 24.6) & (a < 29.6) & (f < le - 1) & (f > te + 2.6), 19); put(w & (abs(a - 20) < .3), 57)
    # hai dong co va canh quat
    e = np.hypot(a - 11.6, z - 3.9); re = I(f, [-4.6, -2, 8, 13, 15.4], [.5, 2, 2.7, 2.6, 1.4]); q = (e < re) & (f < 15.4) & (f > -4.6); put(q, 93); put(q & (z > 5), 91); put(q & (f > 12.4), 57); put(q & (abs(f - 7) < .4), 57); put((e < 1.1) & (f > 15) & (f < 17.4), 92)
    an = np.arctan2(z - 3.9, a - 11.6); la = (e < 7.4) & (e > .9) & (abs(f - 16.2) < .5) & (abs(np.sin(an * 2 + .5) * e / 2) < .62); put(la, 60); put(la & (e > 6.4), 181)      # bon la canh quat, dau la vach vang
    # binh khoi duoi canh, dai mau cam
    c = np.hypot(a - 20.4, z - 1.4); q = (c < I(f, [-4, -2, 7, 9.6], [1, 2.1, 2.1, .8])) & (f > -4) & (f < 9.6); put(q, 95); put(q & (abs(f - 5) < .9), 184); put(q & (abs(f) < .9), 184); put(q & (f < -2.6), 57); put((abs(a - 20.4) < .6) & (abs(f - 3) < 2.2) & (z > 3) & (z < 5), 57)
    # duoi
    q = (a < .8) & (f > -31) & (f < -21.6 - np.clip(z - 4, 0, 9) * .55) & (z > 3) & (z < 14.4); put(q, 92); put(q & (z > 8), 19); put(q & (f < -28.8), 94); put(q & (abs(z - 8) < .4), 38)
    q = (a < 12.4) & (f < -23.6 - a * .22) & (f > -30.4) & (abs(z - 4.8) < .75); put(q, 91); put(q & (f < -28.4), 94); put(q & (f > -24.7 - a * .22), 57)
    return paint(C), (f * TO, y * TO), -7. * TO

def missile():
    f, y, z = (v / 1.3 for v in grid(16.2, 16.2, 7.8, -7.8, 7.9)); r = np.hypot(y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    R = I(f, [-11, -9.6, -8.4, 5.4, 7.6, 11.8], [1.7, 1.9, 2.5, 2.5, 1.9, .35]); q = (r < R) & (f > -11) & (f < 11.8); put(q, 93); put(q & (z > 1.2), 91); put(q & (f > 7), 89); put(q & (f > 5.6) & (f < 7), 57); put(q & (f > 1.6) & (f < 4.4), 184); put(q & (abs(f + 1.4) < .45), 57)
    put(q & (f < -9.4), 60); put(q & (f < -5) & (f > -7), 20)
    b = np.minimum(abs(y - z), abs(y + z)) / 1.414; put((b < .42) & (r < 5.2) & (r > 1.8) & (f < -4.4 - (r - 2) * .75) & (f > -10.6), 57); put((b < .42) & (r < 3.7) & (r > 2) & (f < 1.2 - (r - 2) * .8) & (f > -2.6), 57)
    return paint(C), (f * 1.3, y * 1.3), -7.8

def khoi(N=40, W=150, H=104, seed=41):
    """khoi xam nau: phut thap tu mot diem, cuon ra thanh dam rong, roi rach thanh manh va tan. Mep tan bang hat, trong game con trong mo (Translucent)"""
    g = np.random.default_rng(seed); x0, y0 = np.arange(W) + .5 - W / 2, np.arange(H) + .5 - H / 2; k = SimpleNamespace(a=np.zeros((H, W)), x=np.tile(x0, (H, 1)), y=np.tile(y0[:, None], (1, W))); by = 16; hat = np.random.default_rng(3).random((H, W)); out = []
    B = [(i * 2.39996 + g.uniform(-.3, .3), ((i + .5) / 34) ** .5, g.uniform(.75, 1.2), g.uniform(0, 6.283)) for i in range(34)]                    # rai deu theo xoan oc de dam khoi tron deu, khong lech
    for t in range(N):
        q = t / (N - 1); e = ease(min(1, q * 2.1)); m = np.zeros((H, W)); lt = np.zeros((H, W)) + 1e-9; T = np.zeros((H, W)) + 1e-9; n = noise(k, seed, .5, 9 * q); w = noise(k, seed + 5, .9, 4 * q); bx, bo = (n - .5) * 9, (w - .5) * 9
        for a, r, s, p in B:                                                 # moi cum mot cau khoi, sang tu tren trai; tron mem giua cac cum canh nhau
            R = (7 + 11 * e) * s; x = 50 * e * r * np.cos(a) + 2 * np.sin(p + 3 * q); y = by + 21 * e * r * np.sin(a) - (5 + 15 * e * (1 - .6 * r) + 9 * q) * s * .8; u, v = (k.x + bx - x) / R, (k.y + bo - y) / (R * .76)
            d = np.clip(1 - u * u - v * v, 0, 1); g_ = d ** 2 * np.exp(2.2 * (y - by) / 12); lt += g_ * (.52 - .40 * u - .62 * v); T += g_; m = 1 - (1 - m) * (1 - .75 * d ** .8)
        rach = .20 + 1.05 * np.clip(q - .40, 0, 1) ** 1.05; on = m * (.6 + .8 * w) > rach + (hat - .5) * (.12 + .32 * q)
        c = 39 + np.clip(lt / T * 19 + 5 * (n - .5) + 2 * (1 - q), 0, 21); out.append(np.where(on & (m > .05), c, 0).astype(np.uint8))
    return out

def khoi_nho(N=24, TL=.46, seed=77):
    """svsmk  cum khoi nho cua coi khoi tren tau Tuman (assets/soviet): thu nho dam khoi lon, khung hinh thua hon"""
    L = khoi(N, seed=seed); H, W = L[0].shape; h, w = round(H * TL), round(W * TL); v, u = (np.arange(h) / TL).astype(int), (np.arange(w) / TL).astype(int); return [q[np.ix_(v, u)] for q in L]

LUA = ['....o....', '...oo....', '...oaoo..', '..oabao..', '.ooabbao.', '.oabbbao.', 'oabbcbbao', 'oabcccbao', 'oabcccbao', '.oabcbao.', '..ooooo..']

if __name__ == '__main__':
    nj, o = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); emit(o, nn, 'ltspl', *plane()); emit(o, nn, 'ltwbm', *missile())
    shp(o + '/ltsmo.shp', khoi()); shp(o + '/svsmk.shp', khoi_nho()); shp(o + '/ltsmd.shp', [khung(HINH, {'o': 34, 'a': 22, 'b': 14, 'c': 7})]); shp(o + '/ltsga.shp', [khung(LUA, {'o': 34, 'a': 11, 'b': 20, 'c': 28}, -24)])
