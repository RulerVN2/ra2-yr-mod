"""Vulcan cua Latin Union (ID LTVUL / LTVUM), xe phong rocket napalm cong thanh, tac tu dau, khong dung khoi cua game goc hay cua mod nao.
Y tuong: than xich va hop phong boc giap (kieu xe TTS-1 cua Rise of the East) cong hai che do ban, rocket nhiet ap (Buratino cua Mental Omega). Net rieng:
tam ong phong to xep hai hang bon thay cho luoi ong nho, giap va chap vay, long thep chong dan, hai thung napalm sau lung.
Che do ban nhin la biet: ltvultur hop phong nam thap (ban chum), ltvumtur hop dung cao (rai rong). Than hai che do giong het nhau.
Don vi do la don vi game, f huong ra truoc, tam thap phao trung tam xe. In ra diem ban (FLH) cua tung ong. Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_vulcan.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_allied_tanks import tracks
from make_apocalypse import paint
from make_rhino import star

PV, HZ, L0, L1 = -12., 25.2, -9., 27.                                 # truc nang hop: vi tri, do cao; duoi va mieng hop doc truc ong
GOC = {'ltvul': 11., 'ltvum': 33.}                                     # goc nang: ban chum, rai rong
ONG = [(y, w) for w in (6.9, .3) for y in (-9.3, 9.3, -3.1, 3.1)]      # thu tu phong: ngoai vao trong, hang tren truoc
NAP = (184, 186, 188)                                                  # cam chay cua napalm

def hull():
    f, y, z = p = grid(38, 38, 23.4, 0, 44); C = np.zeros(f.shape, np.uint8); put = painter(C); a = abs(y)
    tracks(put, f, a, z, 33.4, (-23, -13.8, -4.6, 4.6, 13.8, 23), 12.2, 20.6)
    for k in (-23, -13.8, -4.6, 4.6, 13.8, 23): r = np.hypot(f - k, z - 4.5); w = (a > 19.8) & (a < 21.4); put(w & (r < 4.3), 57); put(w & (r < 3.4), 91); put(w & (r < 3.4) & (z > 5.6), 89); put(w & (r < 2.1), 57); put(w & (r < 1.1), 88)
    # than: gam, san, mui hai mat nghieng
    top = I(f, [-35, -33, 17, 34.6], [12.6, 16.4, 16.4, 8.6]); low = I(f, [-35, -30, 28, 34.6], [6.6, 3.6, 3.6, 6.4]); h = (f > -35) & (f < 34.6) & (a < 12.6) & (z > low) & (z < top); put(h, 92); put(h & (z < 5.6), 95)
    m = (f > -34) & (f < 33.4) & (a < 20.8 - np.clip(z - 13.4, 0, 9) * .8) & (z > 10.2 + np.clip(abs(f) - 30, 0, 9) * .5) & (z < np.minimum(top, 16.4)); o = m & (a > 19.6 - np.clip(z - 13.4, 0, 9) * .8); rf = (m | h) & (z > top - 1); put(m, 93); put(o, 92); put(rf, 90); put(o & (z > 13.2), 90); put(o & (abs(z - 13.2) < .45), 88)
    put(rf & (abs(f - 17) < .5), 57)
    # vay giap va chap vay: tam tran, tam mau phe, tam gi, duong han
    for s in (-1, 1):
        for i, (k, q0) in enumerate(((-25.4, 5.4), (-14, 5.6), (-2.6, 5.4), (8.8, 5.6), (20, 5.2))):
            zl = 6.6 + (i % 2) * .9; q = (abs(f - k) < q0) & (y * s > 20.2) & (y * s < 21.8) & (z > zl) & (z < 13.4); c = (92, 91, 154, 92, 91)[i] if s > 0 else (91, 154, 92, 91, 92)[i]
            put(q, c); put(q & (z > 12.5), 89 if c != 154 else 152); put(q & (z < zl + .9), 95 if c != 154 else 157); put(q & (abs(f - k) > q0 - .55), 57)
            for j in (-3.6, 3.6): put(q & (np.hypot(f - k - j, z - 11.3) < .62), 57)
            if i == (3 if s > 0 else 3): g = q & (abs(f - k) < 4.2) & (z > 8.4) & (z < 12.4); put(g, 22); put(g & (z > 11.4), 20); put(g & star((f - k) * s, z - 10.4, 1.9), 179)
        # long thep chong dan che nua sau
        for h in np.arange(7.4, 17.4, 1.9): put((f > -34) & (f < -10.6) & (abs(y * s - 23) < .5) & (abs(z - h) < .5), 57)
        for k in (-33.6, -26, -18.4, -11): put((abs(f - k) < .5) & (abs(y * s - 23) < .5) & (z > 6.8) & (z < 17), 53); put((abs(f - k) < .5) & (y * s > 19) & (y * s < 23) & (abs(z - 13.6) < .5), 57)
    # mui: gach giap, moc keo, den pha trong hop, chan bun mau phe
    for i, k in enumerate((20.4, 24.8, 29.2)):
        for j in (-9, -4.5, 0, 4.5, 9): zt = I(f, [17, 34.6], [16.4, 8.6]); q = (abs(f - k) < 1.8) & (abs(y - j) < 1.85) & (z > zt - 1) & (z < zt + 1.4); put(q, 55); put(q & (z > zt + .5), 52 if (i + round(j / 4.5)) % 3 else 54); put(q & (f > k + 1.2), 60)
    for s in (-1, 1):
        zt = I(f, [17, 34.6], [16.4, 8.6]); q = (f > 28) & (f < 35.4) & (abs(y - s * 17) < 3.9) & (z > zt - 1.6) & (z < zt + .8); put(q, 22); put(q & (z > zt), 21); put(q & (f > 34.4), 25); put(q & (abs(f - 28.5) < .5), 57)
        q = (f > 22) & (f < 26.4) & (abs(y - s * 15.6) < 2.5) & (z > 11.6) & (z < 18.4); put(q, 57); put(q & (z > 17.4), 89); d = np.hypot(y - s * 15.6, z - 15.8); put(q & (f > 25.6) & (d < 1.8), 181); put(q & (f > 25.6) & (d < .9), 32)
        for h in (-1.7, 0, 1.7): put((abs(f - 27) < .5) & (abs(y - s * 15.6 - h) < .4) & (z > 13) & (z < 18.4), 57)
        k = np.hypot(f - 35.4, z - 7.6); put((abs(y - s * 8) < 1) & (k > .8) & (k < 2.2), 53)
    q = (f > 33.6) & (f < 36) & (a < 5.6) & (z > 6.6) & (z < 9.4); put(q, 57); put(q & (f > 35.2) & (np.floor((y + z + 40) / 1.9) % 2 == 0), 180)
    q = (abs(y - 6.2) < 3) & (abs(f - 13.4) < 2.6) & (z > 16) & (z < 18.2); put(q, 93); put(q & (z > 17.4), 89); put((abs(f - 15.8) < .8) & (abs(y - 6.2) < 2.3) & (z > 16.4) & (z < 17.8), 198)           # nap lai xe
    q = (abs(y + 6.2) < 3) & (abs(f - 13.4) < 2.6) & (z > 16) & (z < 17.4); put(q, 57); put(q & (np.floor((y + 40) / 1.3) % 2 == 0), 92)
    # san sau: luoi toa nhiet, hai thung napalm nam ngang co dai cam, ong xa
    q = rf & (f < -20) & (f > -24.6) & (a < 11); put(q, 57); put(q & (np.floor((y + 40) / 1.5) % 2 == 0), 93)
    for s in (-1, 1):
        d = np.hypot(f + 30.6, z - 19.2); v = abs(y - s * 8.2); q = (d < 3.9) & (v < 7.2 - np.clip(d - 2.9, 0, 1)); put(q, 24); put(q & (z > 21), 21); put(q & (z < 17.4), 27); put(q & (v > 6.6), 57)
        for k in (-4.6, 4.6): put((d < 4.4) & (abs(y - s * 8.2 - k) < .6), 57)
        e = q & (abs(y - s * 8.2) < 2); put(e, NAP[1]); put(e & (z > 21), NAP[0]); put(e & (z < 17.4), NAP[2]); put((np.hypot(f + 30.6, y - s * 8.2) < 1.1) & (z > 22) & (z < 24.2), 57)
        c = np.hypot(y - s * 16.4, z - 14.6); q = (f > -37) & (f < -29) & (c < 1.7); put(q, 55); put(q & (z > 15.4), 52); put((f < -36) & (c < 1.1), 62)
        q = (abs(f + 35) < 1.2) & (abs(y - s * 10) < 1.8) & (abs(z - 11) < 1); put(q, 57); put(q & (f < -35.4) & (abs(y - s * 10) < 1.2) & (abs(z - 11) < .6), 200)
    q = (f < -34.4) & (f > -36) & (a < 7) & (z > 6.6) & (z < 13); put(q, 57); put(q & (np.floor(z / 1.5) % 2 == 0), 92)
    # do nghe: xeng, cuon cap, khuc go
    put(seg(p, None, (-18, 17.4, 17), (0, 17.4, 17), .8), 155); put((abs(f - .8) < 1.6) & (abs(y - 17.4) < 1.5) & (abs(z - 17) < .8), 55); put(seg(p, None, (-17, -17, 17.4), (3, -17, 17.4), 1.3), 153); put((abs(abs(f + 7) - 7) < .6) & (abs(y + 17) < 1.8) & (abs(z - 17.4) < 1.8), 57)
    r = np.hypot(f, y); put((r < 11.8) & (z > 15.6) & (z < 17.2), 57); put((r < 11) & (r > 9.6) & (z > 16.6) & (z < 17.4), 55)                                                                                              # vanh thap
    put((np.hypot(f + 26, y - 14.6) < .5) & (z > 15) & (z < 41), 57); put((np.hypot(f + 26, y - 14.6) < 1.1) & (z > 15) & (z < 19), 60)
    return paint(C), p[:2], 0.

def tower(goc):
    f, y, z = p = grid(30, 36, 18.4, 16, 60); C = np.zeros(f.shape, np.uint8); put = painter(C); a = abs(y); t = np.radians(goc); u = (f - PV) * np.cos(t) + (z - HZ) * np.sin(t); w = -(f - PV) * np.sin(t) + (z - HZ) * np.cos(t)
    # mam quay thap, hai tai do, kich thuy luc
    top = I(f, [-17, -14, 7, 14], [18.4, 20.6, 20.6, 18]); q = (f > -17) & (f < 14) & (a < 10.6 - np.clip(f - 7, 0, 9) * .5 - np.clip(-13 - f, 0, 9) * .6) & (z > 17) & (z < top); put(q, 95); put(q & (z > top - .95), 91); put(q & (z < 18), 57)
    r = np.hypot(f - PV, z - HZ); q = (a > 13.2) & (a < 15.4) & (z > 18) & (((abs(f - PV) < I(z, [18, 25], [6.6, 3.6])) & (z < HZ)) | (r < 3.8)); put(q, 56); put(q & (a > 14.6) & (z > HZ - 1) & (r > 2.6), 53); put((r < 2.6) & (a > 14.6) & (a < 16.4), 57); put((r < 1.5) & (a > 16) & (a < 17), 53); q = (abs(f - PV) < 6.6) & (a > 9) & (a < 15.4) & (z > 17) & (z < 19); put(q, 57)
    for s in (-1, 1):
        A, B = (8.4, s * 6.4, 19.6), (PV + 13 * np.cos(t) + 3.6 * np.sin(t), s * 6.4, HZ + 13 * np.sin(t) - 3.6 * np.cos(t)); M = tuple(.45 * i + .55 * j for i, j in zip(A, B)); put(seg(p, None, A, B, 1.), 43); q = seg(p, None, A, M, 1.7); put(q, 57)
    # hop phong boc giap: vo day, gan doc, dai mau phe, vien canh bao o mieng
    b = (u > L0) & (u < L1) & (a < 12.9) & (w > -3.6) & (w < 10.8) & ((a < 11.6) | (abs(w - 3.6) < 6)); sd = b & (a > 11.8); tp = b & (w > 9.8); bt = b & (w < -2.6)
    put(b, 93); put(sd, 94); put(tp, 90); put(bt, 95); put(sd & (w > 7.6), 93); put(sd & (w < .4), 95); put(sd & (abs(w - 3.6) < .45), 57); put(tp & (a > 10.6), 88)
    for k in (-3.4, 4.6, 12.6, 20.4): q = (sd | tp | bt) & (abs(u - k) < .5); put(q, 57); put((abs(u - k) < .9) & (w > 10.4) & (w < 11.7) & (a < 11.4), 55)
    q = (sd | tp) & (u > 13.4) & (u < 19.6); put(q, 22); put(q & tp, 20); put(q & sd & (w < 1), 24); q = tp & (u > 13.4) & (u < 19.6) & star(-y, u - 16.4, 2.7); put(q, 179)
    q = sd & (u > 5.4) & (u < 11.8) & (w > -1.6) & (w < 8.8); put(q, 154); put(q & (w > 7.8), 152); put(q & (w < -.6), 157); put(q & ((abs(u - 6) < .5) | (abs(u - 11.2) < .5)), 57)                                      # tam va han them hai ben hop
    q = tp & (abs(u + .6) < 2.4) & (a < 7.6); put(q, 57); put(q & (abs(a - 3.8) < 3) & (abs(u + .6) < 1.6), 92)
    for s in (-1, 1): put((abs(y - s * 8.6) < .7) & (abs(u - 8.6) < 2.2) & (w > 11.4) & (w < 12.6), 57); put((abs(y - s * 8.6) < .7) & (abs(abs(u - 8.6) - 1.9) < .5) & (w > 10.4) & (w < 12), 57)                                                     # quai cau hop
    rim = (u > L1 - 2) & (u < L1 + .9) & (a < 13.7) & (w > -4.4) & (w < 11.6) & ((a < 12.4) | (abs(w - 3.6) < 6.8)); put(rim, 57); e = rim & ((a > 12.8) | (w > 10.8)); put(e & (np.floor((u * 1. + y + w + 60) / 2.6) % 2 == 0), NAP[0])
    k = rim & (u > L1 + .1); put(k, 59)
    for q0, w0 in ONG:
        c = np.hypot(y - q0, w - w0); put((u > L1 - 7) & (u < L1 + 1.6) & (c < 2.95), 54); put((u > L1 - .4) & (u < L1 + 1.6) & (c < 2.95) & (c > 2.2) & (w > w0 + .8), 51); C[(u > L1 - 6) & (c < 2.3)] = 0; put((u > L1 - 7) & (u < L1 - 6) & (c < 2.3), 62)
        v = u - (L1 - 6); g = (v > 0) & (v < 5) & (c < 2.1 * np.clip((5.6 - v) / 3.4, 0, 1)); put(g, 187); put(g & (w > w0 + .6), 185); put(g & (v < 1.6), 57)                                                                                         # dau rocket cam trong ong
        put((u < L0 + .2) & (u > L0 - 1) & (c < 2.6), 57); put((u < L0 - .2) & (u > L0 - 1) & (c < 1.5), 62)
    # kinh ngam quang hoc ben phai hop, cong tac va day cap ben trai
    q = (u > 14) & (u < 21) & (y < -12.6) & (y > -16.4) & (w > 6) & (w < 10.4); put(q, 55); put(q & (w > 9.4), 52); put(q & (u > 20) & (np.hypot(y + 14.5, w - 8.2) < 1.4), 198)
    q = seg(p, None, (PV + 2, 14.2, HZ + 3), (PV + 4, 11, 20), .8); put(q, 57)
    return paint(C), p[:2], 16.

def flh(n):
    """diem ban cua tam ong theo thu tu phong, don vi lepton"""
    t = np.radians(GOC[n]); return [(round(6.034 * (PV + (L1 + 1) * np.cos(t) - w * np.sin(t))), round(6.034 * y), round(6.034 * (HZ + (L1 + 1) * np.sin(t) + w * np.cos(t)))) for y, w in ONG]

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); h = hull()
    for n in GOC: emit(out, nn, n, *h); emit(out, nn, n + 'tur', *tower(GOC[n])); print(n, *(','.join(map(str, q)) for q in flh(n)))
