"""Vet bang cua Frost Ashigaru (docs/PACIFIC.md): pafrt.shp, mot mang bang nho nam sat dat, bang mau pafx.pal.
Dan ngam chay tu muc tieu ra sau, nua o tha mot mang: nam mang noi nhau thanh vet dai 2,5 o. 16 khung x 3 khung hinh game: moc nhanh, giu, roi tan.
pafrb.shp: khung trong cho dan ngam.
Chay: python3 tools/make_ashigaru_fx.py assets/pacific
"""
import sys
import numpy as np
from make_orbital_fx import ease, grid, shp
from make_pacific_fx import BANG, SX, SY, bay, muc, tinh_the

def mang(N=16, R=.56, W=66, H=52):
    x, y = grid(W, H); y = y - 6; r = np.hypot(x / SX, y / SY); th = np.arctan2(y * 2, x); D = np.random.default_rng(5).random((H, W)); B = bay(W, H); G = np.random.default_rng(31); K = G.uniform(-R, R, (15, 2)); u, v = x / SX, y / SY; q = np.hypot(u[..., None] - K[:, 0], v[..., None] - K[:, 1]); d = np.sort(q, -1); nut = d[..., 1] - d[..., 0]; lt = G.uniform(.34, .60, len(K))[np.argmin(q, -1)]
    mep = R * (.88 + .08 * np.sin(3 * th + 1) + .07 * np.sin(7 * th + 2)); T = [(-12, -2, .72, -.3), (11, 5, .6, .35)]; o = []
    for k in range(N):
        g = ease(min(1, (k + 1) / 3)); tan = np.clip((k - 10) / 5.5, 0, 1); f = np.zeros((H, W), np.uint8); e = r / (mep * g); m = (e < 1) & (np.clip((1 - e) * 3.2, 0, 1) * (1 - tan)**.8 * .86 > B * .98); f[m] = muc(BANG, lt + .10 * (D - .5) + .12 * (e > .78))[m]
        n = m & (nut < .035); f[n] = muc(BANG, np.full(x.shape, .88))[n]
        for a, b, z, ng in T:
            h = 12 * z * ease(min(1, (k + 1) / 4)) * (1 - tan)**.7
            if h > 2: tinh_the(f, x, y, a, b, 2.5 * z, h, ng); tinh_the(f, x, y, a + 3.4 * z, b + 1, 1.8 * z, h * .55, ng + .3)
        f[:1] = f[-1:] = 0; f[:, :1] = f[:, -1:] = 0; o.append(f)
    return o

if __name__ == '__main__': shp(sys.argv[1] + '/pafrt.shp', mang()); shp(sys.argv[1] + '/pafrb.shp', [np.zeros((8, 8), np.uint8)])
