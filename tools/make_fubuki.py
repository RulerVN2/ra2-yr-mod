"""Fubuki cua Pacific Coalition (ID PAFBK), xe cryo bon banh, dung lai tu dau theo tranh cua chu mod (goi "Blizzard Tank"). Khong dung khoi cua game goc hay cua mod nao.
Giu tu tranh: mui nem dai co dau phat cryo ho nam giua bon ray, bon banh rieng o bon goc tren tay don voi chan bun dau goc va vanh trong phat sang, hai binh cryo nam doc hai ben co dai om,
cuon lam lanh phat sang o giua, khoi may sau mang sung phong khong hai nong chech len troi. Sung gan chet vao than: ca xe quay ve muc tieu, vi game chi cho moi xe mot goc ban.
Nong thu ve dung ti le trong game (docs/WORKFLOW.md). Don vi do la don vi game, f huong ra truoc, y duong la ben trai xe. In ra FLH. Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_fubuki.py <normals.json> <thu_muc_ra> [thu muc xac: tach sung khoi than cho make_wreck_parts/make_wrecks]
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_apocalypse import tan
from make_lancer import SANG, hop

AX, WY, WR = (21.4, -20.6), 19.2, 7.6                                    # hai truc, tam banh, ban kinh banh
TY, TZ, TR = 9.2, 16.6, 5.4                                              # hai binh cryo
GZ, GA = 29.4, np.radians(20)                                            # truc sung phong khong, goc chech
XANH, NUOC = 198, 196

def hull(sung=True):
    f, y, z = p = grid(36, 36, 26, 0, 40); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # khung gam, tay don
    put((f > -26) & (f < 24) & (a < 5.4) & (z > 5) & (z < 9), 59)
    for k in AX:
        for s in (-1, 1):
            put(seg(p, None, (k - np.sign(k) * 5, s * 7, 9), (k, s * 15, WR + 1), 1.5), 57); put(seg(p, None, (k - np.sign(k) * 1, s * 7, 11.6), (k, s * 14, WR + 3), 1.), 92)
    # than: mui nem dai, hong gap khuc, san binh thap
    top = I(f, [-27, -25.4, -8, -4, 3, 12, 27, 30], [12.4, 13.4, 13.4, 17.6, 18.2, 16.4, 12, 11]); hw = I(f, [-27, -23, -13, -6, 4, 12, 24, 30], [8.4, 10.6, 12.6, 12.6, 11.6, 9.8, 6.4, 5.4]) - np.clip(z - 11, 0, 12) * .34 - np.clip(9 - z, 0, 9) * .5; low = I(f, [-27, -22, 20, 30], [7, 5, 5, 7.6])
    h = (f > -27) & (f < 30) & (a < hw) & (z > low) & (z < top); rf = h & (z > top - .95); sk = h & (a > hw - 1) & ~rf
    put(h, 92); put(h & (z < 7.6), 95); put(sk, 93); put(rf, 90); put(sk & (z > 14.6) & (f > -4) & (f < 12), 19); put(h & (f < -26), 55); gl = rf & (f > 3)
    # ngam dau phat: ranh chu U giua mui, bon ray, loi cau phat sang
    ho = (f > 14.6) & (a < 3.4) & (z > 8.4); put(ho & (z < top + .2), 0)
    r = np.hypot(y, z - 11.4); put((f > 13.6) & (f < 15.6) & (r < 4.2), 57); put((f > 15) & (f < 18.6) & (r < 2.6), 58); put((f > 15.4) & (f < 18) & (r < 2.7) & (np.floor(f * 1.1) % 2 == 0), 91)
    put(np.sqrt((f - 21)**2 + y * y + (z - 11.4)**2) < 2.9, SANG)
    for s in (-1, 1):                                                       # hai ray tren nhat, hai ray duoi co rang bang
        q = (abs(y - s * 4.2) < 1.15) & (f > 12) & (f < 34) & (abs(z - I(f, [12, 34], [15.4, 12.8])) < 1.2); put(q, 90); put(q & (z > I(f, [12, 34], [15.4, 12.8]) + .4), 88); put(q & (f > 33), 94); put(q & (abs(f - 24) < .5), 57); put(q & (abs(f - 28) < 1.2) & (z > I(f, [12, 34], [15.4, 12.8]) + .4), 18)
        q = (abs(y - s * 4.2) < 1.2) & (f > 12) & (f < 32) & (abs(z - 8.6) < 1.1); put(q, 93); put(q & (z > 9), 91); put(q & (f > 31.2), 57); put((abs(y - s * 3.2) < .6) & (f > 22) & (f < 31) & (abs(z - 9.8) < .7) & (np.floor(f * .8) % 2 == 0), SANG)
    # mui: dai mau phe, nap, khe, kinh lai vat
    put(gl & (a < 2.6) & (f > 8.4) & (f < 14), 18); put(gl & (a < 2.9) & ((abs(f - 8.2) < .4) | (abs(f - 14.1) < .4)), 57); put(gl & (a > 5.4) & (f > 3.6) & (f < 13), 19); put(gl & (abs(a - 5.2) < .3) & (f > 4) & (f < 14), 57)
    q = h & (f > -1.4) & (f < 4) & (a < 4.4) & (z > top - 1.1); put(q, 57); put(q & (a < 3.7) & (f > -.8) & (f < 3.4), XANH); put(q & (a < 3.7) & (f > 1.6) & (f < 3.4), NUOC)
    tan(put, gl, f, a, (15.6, 24), (4.4, 5.6), .5)
    # hong: ong xoan lam mat, o thong gio, soc
    q = sk & (f > 3.4) & (f < 11.4) & (z > 10.4) & (z < 14); put(q, 57); put(q & (np.floor((f + z * .5) * .75) % 2 == 0), 88)
    q = sk & (f > -14) & (f < -6) & (z > 8) & (z < 11.6); put(q, 57); put(q & (np.floor((f + 40) * .62) % 2 == 0) & (z > 8.6) & (z < 11), 93); put(sk & (abs(z - 12.4) < .35) & (f < 3), 57)
    # hai binh cryo nam doc: vo kinh xanh, hai dai om, chom trang
    for s in (-1, 1):
        d = np.hypot(y - s * TY, z - TZ); u = abs(f + 11.2); R = np.where(u < 7.4, TR, np.sqrt(np.clip(TR**2 - ((u - 7.4) * 1.15)**2, 0, 99))); m = (d < R) & (u < 12.4); put(m, 92); put(m & (z > TZ + 3), 90); k = m & (u < 7)
        an = np.arctan2(z - TZ, (y - s * TY) * s); put(k, XANH); put(k & (np.sin(f * .9 + an * 2) > .1), NUOC); put(k & (abs(an - .72) < .52) & (np.sin(f * 1.5) > -.75), SANG); put(k & (abs(an - 1.75) < .22), 91); put(k & (an < -.5), 93)
        b = (d < TR + .75) & (d > TR - 1) & (abs(u - 4) < .95); put(b, 90); put(b & (z > TZ + 2), 88); b = (d < TR + .5) & (abs(u - 7.4) < .6); put(b, 57)
        put(seg(p, None, (.8, s * TY, TZ), (3.4, s * (TY - .6), TZ - 2.4), 1.7), 90); put(seg(p, None, (3.4, s * (TY - .6), TZ - 2.4), (3.4, s * (TY - 1), 12), 1.7), 91); put(seg(p, None, (-23, s * TY, TZ), (-24.4, s * (TY - 1), 12), 1.7), 91); put((d < 2.4) & (abs(f - .7) < .5), 57)
    # cuon lam lanh giua: tru nam doc, vong sang xen vong thep
    d = np.hypot(y, z - 19); m = (d < 4.3) & (f > -13) & (f < -3) & (z > 13); put(m, 57); put(m & (f > -11.6) & (f < -4.6) & (np.floor((f + 40) * .72) % 2 == 0), SANG); q = (d < 5) & ((abs(f + 3.4) < 1.2) | (abs(f + 12.8) < 1.2)) & (z > 13); put(q, 92); put(q & (z > 22), 88); put((d < 3.6) & (f > -2.4) & (f < -1), 58)
    # khoi may sau va be sung
    m = (f > -26.4) & (f < -13.6) & (a < 6.6 - np.clip(z - 20, 0, 9) * .5) & (z > 12) & (z < 24.6 - np.clip(-20 - f, 0, 9) * .5); put(m, 92); t = m & (z > 23.6 - np.clip(-20 - f, 0, 9) * .5); put(t, 89); put(m & (a > 5.4) & (abs(f + 19) < 3) & (z > 18) & (z < 21.6), 19); put(m & (abs(f + 14.2) < .5), 94)
    q = m & (f < -25.4); put(q, 55); put(q & (a < 4.4) & (z > 14) & (z < 20) & (np.floor(z * .9) % 2 == 0), 57); put((abs(a - 5) < 1) & (f < -26.4) & (f > -27.6) & (abs(z - 11) < 1), 200)
    # bon banh lon, vanh trong rong phat sang, chan bun dau goc
    for k in AX:
        r = np.hypot(f - k, z - WR); an = np.arctan2(z - WR, f - k); w = (r < WR) & (a > WY - 4) & (a < WY + 4); put(w, 60); put(w & (r > WR - 1.3) & (np.floor(an * 9 / np.pi + np.sign(a - WY) * .5) % 2 == 0), 57); put(w & (r > WR - 1) & (abs(a - WY) < .6), 57)
        o = (a > WY + 2.6) & (a < WY + 4.1); put(o & (r < 5), 0); q = (a > WY + 1.8) & (a <= WY + 2.6) & (r < 5); put(q, 57); put(q & (r > 2.6) & (r < 4.5), SANG); put((a > WY + 1.8) & (a < WY + 3.2) & (r < 1.7), 92); put(o & (r > 4.6) & (r < 5.6), 92)
        e = f - k; H = I(e * np.sign(k), [-10.4, -6, 5, 9.8], [11, 18, 18, 12.4]); q = (abs(e) < 9.6) & (a > WY - 5) & (a < WY + 5) & (z < H) & (z > H - 2.4) & (z > WR + .6); lt = q & (z > H - 1); put(q, 92); put(lt, 90); u = e * np.sign(k); put(q & (abs(a - WY) < 2.7) & (u > 6) & (u < 9), 19); put(q & (abs(a - WY) < 2.7) & (u < -7) & (u > -9), 20)
        put(lt & (abs(e * np.sign(k) + .5) < 3) & (abs(a - WY) < 2.2), 58); put(lt & (abs(e * np.sign(k) + .5) < 5) & (a > WY + 3) & (a < WY + 4.2), 18); put(q & (abs(e * np.sign(k) - 5.2) < .35), 57)
    # den truoc nho o hai ben mui
    for s in (-1, 1): q = hop(put, p, 21, 25, s * 6.4 - 1, s * 6.4 + 1, 10.6, 12.6); put(q & (f > 24.2), 181)
    if sung: C = np.maximum(C, 0); g = gun(p); C = np.where(g > 0, g, C)
    return C, (f, y), 0.

def gun(p=None):
    """be xoay va sung phong khong hai nong, chech 20 do"""
    f, y, z = p; a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); fc = f + 19; u = fc * np.cos(GA) + (z - GZ) * np.sin(GA); v = -fc * np.sin(GA) + (z - GZ) * np.cos(GA)
    put((np.hypot(fc, y) < 4.6) & (z > 23) & (z < 25.6), 57); put((abs(fc) < 2.6) & (a < 2.2) & (z > 25) & (z < GZ), 93); q = (abs(u + 1) < 5) & (a < 4) & (abs(v) < 2.7); put(q, 92); put(q & (v > 1.7), 89); put(q & (v > 1.7) & (abs(u + 1.6) < 1.8) & (a < 2.4), 18); put(q & (abs(u - 2.6) < .4), 57)
    for s in (-1, 1):
        r = np.hypot(y - s * 3.7, v - .2); m = (r < 1.75) & (u > 2) & (u < 15.4); put(m, 92); put(m & (u > 5) & (u < 12.4), 57); put(m & (u > 5) & (u < 12.4) & (np.floor(u * .85) % 2 == 0), SANG); q = (r < 1.95) & (u > 12.4) & (u < 15); put(q, 57); put(q & (u > 14.2) & (r < 1), SANG); put(q & (abs(u - 13.2) < .5), 90)
    q = (y > 4) & (y < 6.6) & (abs(u + .6) < 1.9) & (abs(v - .4) < 1.8); put(q, 92); put(q & (u > .4) & (np.hypot(y - 5.4, v - .4) < 1.1), SANG)
    return C

if __name__ == '__main__':
    nn = np.array(json.load(open(sys.argv[1]))['nn']); o = sys.argv[2]; emit(o, nn, 'pafbk', *hull())
    if len(sys.argv) > 3: emit(sys.argv[3], nn, 'pafbk', *hull(False)); f, y, z = p = grid(36, 36, 26, 0, 40); emit(sys.argv[3], nn, 'pafbktur', gun(p), (f, y), 0.)
    print('FLH dau phat', round(33.7 * 6.03), 0, round(11.4 * 6.03), '| sung phong khong', round((-19 + 15.4 * np.cos(GA)) * 6.03), round(3.7 * 6.03), round((GZ + 15.4 * np.sin(GA)) * 6.03))
