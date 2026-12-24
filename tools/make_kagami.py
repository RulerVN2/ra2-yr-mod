"""May bay khong nguoi lai trinh sat Kagami cua Pacific Coalition (ID PARDR), tu ve: bon canh quat trong vong bao, than det, cau quang hoc duoi bung, hai ang-ten. Khong vu khi.
Don vi do la don vi game, f huong ra truoc, y duong la ben trai. Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_kagami.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit, seg
from make_lancer import SANG, hop

QF, QY, QR, ZQ = 10.6, 11.4, 7.4, 8.4                                    # tam canh quat, ban kinh vong bao, cao

def hull():
    f, y, z = p = grid(21, 20, 20, 0, 20); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    for s in (-1, 1):
        for k in (-1, 1): put(seg(p, None, (k * 4, s * 3.4, 8.4), (k * QF, s * QY, ZQ), 1.3), 92); put(seg(p, None, (k * 4, s * 3.4, 9.6), (k * QF, s * QY, ZQ + 1), .6), 57)
    hw = I(f, [-12, -9, 5, 12, 15], [2.4, 4.6, 5, 3.6, 1.8]); top = I(f, [-12, -8, 4, 15], [11, 13.6, 13.4, 9.6]); h = (f > -12) & (f < 15) & (a < hw) & (z > I(f, [-12, 0, 15], [7.4, 5.6, 7])) & (z < top); rf = h & (z > top - 1)
    put(h, 92); put(rf, 90); put(h & (z < 7.4), 94); put(rf & (abs(f + 3) < 3.4), 18); put(rf & (abs(abs(f + 3) - 3.6) < .4), 57); q = h & (f > 8.6) & (z > 8.4); put(q, 57); put(q & (f > 11.6), SANG); put(h & (f < -11), 57)
    b = np.sqrt((f - 5)**2 + y * y + (z - 4.6)**2); put(b < 3.3, 57); put((b < 3.3) & (f > 6.6), 198); put((b < 3.5) & (f > 7.2) & (a < 1.4) & (abs(z - 4.6) < 1.4), SANG)                                                    # cau quang hoc
    for k in (-1, 1):
        for s in (-1, 1):
            r = np.hypot(f - k * QF, y - s * QY); an = np.arctan2(y - s * QY, f - k * QF); v = (r < QR) & (r > QR - 1.5) & (abs(z - ZQ) < 2.1); put(v, 92); put(v & (z > ZQ + 1), 19 if k > 0 else 89); put(v & (z < ZQ - 1.2), 57)
            put((r < QR - 1.5) & (abs(z - ZQ - .2) < .55) & (np.cos(3 * an + 1.1 * r / QR + k + s) > .25), 58); put((r < 1.8) & (abs(z - ZQ) < 1.9), 57); put((r < 1.1) & (z > ZQ + 1.2) & (z < ZQ + 2.6), 90)
            put(seg(p, None, (k * QF, s * (QY + QR - 1), ZQ - 1), (k * QF, s * (QY + QR), 2.4), .7), 57)                       # chan dap
    for s in (-1, 1): put(seg(p, None, (-9, s * 2.2, 12), (-12, s * 3.2, 18.6), .55), 57)
    put((np.hypot(f + 6, y) < 1.4) & (z > 13) & (z < 15.4), 200)
    return C, (f, y), 0.

if __name__ == '__main__': emit(sys.argv[2], np.array(json.load(open(sys.argv[1]))['nn']), 'pardr', *hull())
