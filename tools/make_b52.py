"""May bay nem bom B-52 cho chieu Bomber Run cua America (docs/SUPPORT_POWERS.md), theo mau goi usb52 cua chu mod:
than bau dai, mui vat xam toi co mat quan sat, canh xuoi sau, bon hop dong co sau canh treo truoc mep canh, hai thung ben hong than, duoi dung cao vat, cua khoang bom mo.
Khac mau goc: canh va duoi day hon de doc duoc o co nho, mau xam tram hon, them duong noi tam, dai mau phe o hop dong co, dau canh va dinh duoi.
Bom usbmk: Mk 82 o-liu, dai vang, vong duoi vuong.
Chay: python3 tools/make_b52.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit
from make_apocalypse import paint

TO = 1.62                                                    # sai canh 118, dai 116: may bay B-52 cua Mental Omega 140 x 119

def plane():
    f, y, z = (v / TO for v in grid(37 * TO, 38 * TO, 38 * TO, -9 * TO, 17 * TO)); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # canh vai cao, xuoi 33 do, hoi rui ra dau
    le = 13.2 - .60 * np.maximum(a - 4, 0); te = I(a, [0, 10, 36], [-3.4, -4.6, -13.2]); zw = 3.4 - .035 * a; day = I(a, [0, 6, 36.4], [1.7, 1.5, .62]); ch = np.clip((f - te) / np.maximum(le - te, 1), 0, 1); w = (a < 36.4) & (f < le) & (f > te) & (abs(z - zw) < day * np.clip(3.4 * np.minimum(ch, 1 - ch) + .42, 0, 1)); up = z > zw
    put(w, 53); put(w & up & (np.sin(a * .9 + f * .5) + np.sin(a * .37 - f * 1.1) > 1.1), 54); put(w & ~up, 56); put(w & (f > le - 1.1), 51); put(w & (f < te + 2.6), 55); put(w & (abs(f - te - 2.6) < .3), 59)
    for k in (9.5, 15.5, 21.5, 27.5): put(w & (abs(a - k) < .28) & (f < le - 1), 58)
    put(w & up & (abs(f - (le + te) / 2) < .26) & (a < 32), 57); put(w & (a > 32.6) & (a < 35.4), 19); put(w & (a >= 35.4), 57); put(w & up & (a > 5) & (a < 33) & (f < le - 1.1) & (f > le - 2.3), 20)                      # dau canh va vach mau phe doc mep truoc
    # huy hieu nho tren canh: vach va cham sang
    put(w & up & (abs(a - 24.5) < .8) & (abs(f - (le + te) / 2 - .2) < 1.1), 38); put(w & up & (abs(a - 24.5) < 2.3) & (abs(f - (le + te) / 2 - .2) < .4), 40)
    # than bau dai, bung phang
    R = I(f, [-36, -30, -20, -4, 20, 27, 31, 35.4], [1.1, 2.1, 3.5, 4.5, 4.7, 4.2, 3.0, .7]); zc = I(f, [-36, -18, 12, 28, 35], [3.4, 1.2, 0, -.6, -2.0]); u, v = a / R, (z - zc) / np.where(z < zc, R * .94, R); d = (np.abs(u)**2.5 + np.abs(v)**2.5); q = (d < 1) & (f > -36) & (f < 35.4)
    put(q, 52); put(q & (v > .55), 51); put(q & (v < -.35), 55); put(q & (v < -.72), 57); put(q & (np.sin(f * .7 + 1) + np.sin(f * .31 + z * .9) > 1.25), 54)
    for k in (-27, -19, -11, -3, 5, 13, 21): put(q & (abs(f - k) < .27), 58)
    put(q & (abs(z - zc - 1.4) < .24) & (f < 22), 57); put(q & (f > 30.2), 58); put(q & (abs(f - 30.2) < .3), 60)                          # mui che ra-da xam toi
    g = q & (f > 25.4) & (f < 29.6) & (v > .18) & (v < .74); put(g, 60); put(g & (v > .28) & (v < .66) & ((a > .35) & (a < 1.7) & (f > 26.8) | (a > 2.) & (f > 25.8) & (f < 28.4)), 196); put(g & (v > .5) & (a > .35) & (a < 1.7) & (f > 26.8), 194)      # kinh buong lai
    put(q & (abs(f - 23.4) < .8) & (v > .6) & (a < 1.6) & ((abs(f - 23.4) > .5) | (a > 1.3)), 59)                                           # nap tiep dau
    put(q & (abs(f + 14.5) < 1.0) & (abs(v - .15) < .22), 38); put(q & (abs(f + 14.5) < 2.5) & (abs(v - .15) < .08), 40); put(q & (abs(f + 22) < 1.1) & (v > -.5), 19)       # huy hieu va dai mau phe quanh duoi than
    e = np.sqrt((f - 31)**2 + y**2 + (z + 4.0)**2) < 1.5; put(e, 60); put(e & (f > 31.5) & (z < -3.2), 196)                                    # mat quan sat duoi mui
    # hai thung hong than, mui nhon
    q = (np.abs((a - 5.6) / 2.1)**2.4 + np.abs((z + 2.1) / 2.3)**2.4 < I(f, [-9, -6, 10, 16.4], [.35, 1, 1, .02])) & (f > -9) & (f < 16.4); put(q, 54); put(q & (z > -1), 52); put(q & (f > 11.8), 57); put(q & (abs(f - 11.8) < .3), 60); put(q & (abs(f - 3) < .28), 59); put(q & (abs(f + 4) < .28), 59)
    # khoang bom mo: long toi, hai canh cua
    q = (a < 2.3) & (f > -7) & (f < 11) & (z < -2.9) & (z > -4.4); put(q & (C > 0), 60); put((abs(a - 2.9) < .5) & (f > -7) & (f < 11) & (z < -4) & (z > -6.8), 55); put((abs(a - 2.9) < .5) & (abs(f - 2) < .4) & (z < -4) & (z > -6.8), 59)
    for k in (-3.6, 1.6, 6.8): b = np.hypot(y, z + 4.3) < I(abs(f - k), [0, 1.3, 2.2], [1.1, 1.1, .4]); put(b & (abs(f - k) < 2.2), 94); put(b & (abs(f - k - 1.2) < .35), 181)
    # bon hop dong co sau canh
    for ka, kf in ((12.6, 9.6), (23.0, 3.6)):
        x_, z_ = a - ka, z + .9; h = np.maximum(abs(z_), abs(x_) * .866 + abs(z_) * .5); L = f - kf; r = I(L, [-8.6, -6.4, 3, 5], [1.5, 2.5, 3.05, 2.8]); q = (h < r) & (L > -8.6) & (L < 5)
        put(q, 54); put(q & (z_ > 1.2), 52); put(q & (z_ < -1.4), 57); put(q & (L > 1.7) & (L < 3.7), 19); put(q & (L > 4.2), 50); put(q & (abs(L + 2) < .28), 59); put(q & (h < r - .75) & (L > 3.2), 61); put(q & (h < 1.0) & (L > 3.2), 46); put(q & (h < r - .75) & (h > .9) & (L > 3.2) & (np.sin(np.arctan2(z_, x_) * 6) > .35), 56)
        put(q & (L < -6.6), 60); put((h < 1.0) & (L <= -8.2) & (L > -9.2), 185)                                                                       # mieng hut co canh quat, voi xa
        q = (abs(x_) < .75) & (z > .9) & (z < 4.6 - .02 * a) & (f < I(z, [.9, 4.6], [kf + 2.4, kf - 1.2])) & (f > kf - 6.5); put(q, 55); put(q & (f > I(z, [.9, 4.6], [kf + 1.6, kf - 2])), 51)                         # gia treo
    # duoi ngang va duoi dung
    le2 = -23.4 - .62 * a; q = (a < 13.6) & (f < le2) & (f > -33.6 - .16 * a) & (abs(z - 3.9) < I(a, [0, 14], [1.0, .6])); put(q, 53); put(q & (f > le2 - 1), 51); put(q & (f < -31.6), 56); put(q & (a > 11.8), 57)
    q = (a < I(z, [3, 17], [1.05, .6])) & (z > 3) & (z < 16.6) & (f < -21.4 - .72 * (z - 3)) & (f > -33.8 - .22 * (z - 3)); put(q, 53); put(q & (f > -22.6 - .72 * (z - 3)), 51); put(q & (f < -31.4 - .22 * (z - 3)), 56); put(q & (z > 12.4) & (z < 14.8), 19); put(q & (z > 15.8), 57); put(q & (abs(z - 8) < .28), 58)
    q = (np.hypot(y, z - 3.4) < 1.0) & (f < -35) & (f > -36.8); put(q, 60)
    return paint(C), (f * TO, y * TO), -9. * TO

def bom():
    k = 1.15; f, y, z = (v / k for v in grid(11, 11, 4.6, -4.6, 4.6)); r = np.hypot(y, z); C = np.zeros(f.shape, np.uint8); put = painter(C)
    R = I(f, [-7.6, -3, 0, 3.6, 6.2, 7.6], [.6, 1.4, 1.95, 1.95, 1.2, .3]); q = (r < R) & (abs(f) < 7.6); put(q, 94); put(q & (z > .8), 92); put(q & (f > 6.2), 57); put(q & (abs(f - 4.2) < .5), 181); put(q & (f < -5.4), 57)
    s = np.maximum(abs(y), abs(z)); put((np.minimum(abs(y - z), abs(y + z)) < .5) & (r < 3.2) & (f < -4.6) & (f > -8), 57); put((s < 2.7) & (s > 2.0) & (f < -6.2) & (f > -8.4), 57)
    return paint(C), (f * k, y * k), -4.6

if __name__ == '__main__':
    nj, o = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); emit(o, nn, 'usb52', *plane()); emit(o, nn, 'usbmk', *bom())
