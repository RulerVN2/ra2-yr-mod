"""Doi chu ten tren cameo 60 x 48 da ve san (ban 139): xoa chu cu bang cach va theo diem lan can, viet lai ten bang bo chu chung.
Chay: python3 tools/relabel_cameo.py <vao.pcx> <ra.pcx> <TEN MOI>
"""
import sys
import numpy as np
from PIL import Image
from make_hero_cameo import G

def xoa(a):
    """chu trang xam trung tinh va bong den o ba phan cuoi cameo"""
    m = np.zeros(a.shape[:2], bool); v = a[41:47, 2:58]; m[41:47, 2:58] = (v.min(2) > 160) & (np.ptp(v, axis=2) < 26)
    b = m.copy(); b[1:] |= m[:-1]; b[:, 1:] |= m[:, :-1]; b[:, :-1] |= m[:, 1:]; b[1:, 1:] |= m[:-1, :-1]; b[:-1] |= m[1:]; b[:40] = 0; b[47] = 0; b[:, 0] = b[:, 59] = 0
    ok = ~b; a = a.copy(); y, x = np.mgrid[0:48, 0:60]; T = [t for t in zip(*np.nonzero(ok)) if 34 <= t[0] <= 47 and 1 <= t[1] <= 58 and a[t].max() > 24]; T = np.array(T); V = a[T[:, 0], T[:, 1]]
    for j, i in zip(*np.nonzero(b)): w = np.exp(-(((T[:, 0] - j) * 1.6)**2 + (T[:, 1] - i)**2) / 9.); a[j, i] = (V * w[:, None]).sum(0) / w.sum()
    return a

def viet(a, s):
    g_ = dict(G); wd = lambda: sum(len(g_[c].split(',')[0]) + 1 if c != ' ' else 3 for c in s) - 1; px = (60 - wd()) // 2; P = []
    for c in s:
        if c == ' ': px += 3; continue
        g = g_[c].split(','); P += [(42 + j, px + i, j) for j, l in enumerate(g) for i, b in enumerate(l) if b == '1']; px += len(g[0]) + 1
    for j, i, _ in P: a[min(47, j + 1), i] = a[j, i + 1] = (8, 6, 4)
    for j, i, r in P: a[j, i] = (255, 250, 242, 206, 176)[r]
    return a

if __name__ == '__main__':
    v, r, ten = sys.argv[1:4]; a = viet(xoa(np.array(Image.open(v).convert('RGB'), float)), ten)
    for j, i in ((0, 0), (0, 1), (1, 0), (0, 59), (0, 58), (1, 59), (47, 0), (47, 59), (46, 0), (46, 59), (47, 1), (47, 58)): a[j, i] = 0
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).quantize(255, method=Image.MEDIANCUT, dither=0).save(r)
