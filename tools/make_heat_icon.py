"""Mui ten nho bao do nong nong phao cua Lancer: mot mui ten chi len o goc tren trai xe, day dan tu duoi len theo so bac (1 den 5), lanh thi xanh thep, nong thi cam roi vang.
Chay: python3 tools/make_heat_icon.py assets/allied
"""
import sys
import numpy as np
from make_orbital_fx import shp, stamp
HINH = ['....1....', '...111...', '..11111..', '.1111111.', '111111111', '...111...', '...111...', '...111...', '...111...', '...111...']; W, H = 48, 96

def icon(n):
    """hang nao da nong thi lay mau 11 den 20 (cam len vang), chua nong thi mau 5"""
    f = stamp(HINH, W, H, 5, 18, {'1': 1}); ys = np.nonzero(f.any(1))[0]; e = np.pad(f, 1) > 0; rim = (e[:-2, 1:-1] | e[2:, 1:-1] | e[1:-1, :-2] | e[1:-1, 2:]) & (f == 0); o = np.zeros_like(f); o[rim] = 2
    for i, y in enumerate(ys[::-1]): o[y][f[y] > 0] = (11 + i if i < 2 * n else 5)
    return o

def palette():
    P = np.zeros((256, 3)); P[0] = (0, 0, 252); P[2] = (18, 16, 20); P[5] = (74, 88, 110)
    for i in range(10): P[11 + i] = [np.interp(i, (0, 5, 9), c) for c in ((214, 236, 252), (72, 132, 214), (20, 34, 96))]
    return P

if __name__ == '__main__':
    o = sys.argv[1]; open(o + '/eulnh.pal', 'wb').write((palette() / 4).clip(0, 63).astype(np.uint8).tobytes())
    for n in range(1, 6): shp(f'{o}/eulnh{n}.shp', [icon(n)])
