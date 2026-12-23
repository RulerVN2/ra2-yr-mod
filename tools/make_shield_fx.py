"""Hieu ung cho Shield Command va Ore Purifier, hinh tu ve:
eushfx.pal   1..63 xanh tham -> xanh troi -> trang
eushdm.shp   vom khien to ong ban kinh 4 o: o luc giac thap sang tu mat dat len, con lai vien manh, roi tan tu dinh xuong. Rong giua, khong che can cu
ggpurf_o.shp quang trut tu thung xe vao pheu cua Ore Purifier (SpecialAnim), mau lay tu bang mau cong trinh
Chay: python3 tools/make_shield_fx.py assets/allied
"""
import sys
import numpy as np
from make_orbital_fx import ease, shp

Q = 2**-.5; CELL = 42.43                                # mot o dat = 42,43 don vi, 1 don vi = 1 diem anh theo chieu ngang
def palette():
    x = np.linspace(0, 1, 63); P = np.zeros((256, 3)); st = ((14, 40, 104), (32, 110, 214), (110, 196, 255), (240, 252, 255)); P[1:64] = np.stack([np.interp(x, (0, .4, .75, 1), [s[i] for s in st]) for i in range(3)], 1); return P

def lattice(n=5):
    """dinh cua khoi hai muoi mat chia nho: o Voronoi quanh moi dinh la hinh luc giac deu gan nhu to ong"""
    g = (1 + 5**.5) / 2; V = np.array([(-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1)], float)
    F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    P = {tuple(np.round((q := (V[a] * i + V[b] * j + V[c] * (n - i - j))) / np.linalg.norm(q), 5)) for a, b, c in F for i in range(n + 1) for j in range(n + 1 - i)}; return np.array(sorted(P))

def dome(x, y, R, flat=.8, n=5):
    """x, y: diem anh tinh tu tam vom tren mat dat. Tra ve (mat na, so o, khoang cach toi vien o 0..1, do cao 0..1, do nghieng sang)"""
    eye = np.array((Q * .866, Q * .866, .5)); ax = np.array((Q, -Q, 0)); up = np.array((-Q * .5, -Q * .5, .866)); k = np.array((1, 1, 1 / flat)); P = x[..., None] * ax - y[..., None] * up; A, B = P * k, eye * k
    a, b, c = B @ B, A @ B, (A * A).sum(-1) - R * R; D = b * b - a * c; t = (-b + np.sqrt(np.maximum(D, 0))) / a; q = (A + t[..., None] * B) / R; m = (D > 0) & (q[..., 2] > 0)
    C = lattice(n); C = C[C[:, 2] > -.2]; d = q.reshape(-1, 3) @ C.T; o = np.argpartition(-d, 1, 1)[:, :2]; v = np.take_along_axis(d, o, 1); s = np.argsort(-v, 1); o, v = np.take_along_axis(o, s, 1), np.take_along_axis(v, s, 1)
    e = (np.arccos(np.clip(v[:, 1], -1, 1)) - np.arccos(np.clip(v[:, 0], -1, 1))).reshape(m.shape) * n * .9; return m, o[:, 0].reshape(m.shape), np.clip(e, 0, 1), np.clip(q[..., 2], 0, 1), 1 - np.abs(q @ eye).clip(0, 1)

def shield(N=24, W=356, H=256, cy=164):
    y, x = np.mgrid[0:H, 0:W] + .5; x -= W / 2; y -= cy; m, cell, e, z, rim = dome(x, y, 4 * CELL); g = np.random.default_rng(3); J = g.random(cell.max() + 1)[cell]; out = []
    hz = np.array([z[cell == i].mean() if (cell == i).any() else 0 for i in range(cell.max() + 1)])[cell]
    for k in range(N):
        t = k / (N - 1); on = np.clip((t - hz * .24 - J * .05) / .05, 0, 1); off = np.clip((t - .62 - (1 - hz) * .22 - J * .08) / .07, 0, 1); flash = np.exp(-((t - hz * .24 - J * .05 - .06) / .055)**2)
        line = np.exp(-(e / .13)**2); v = line * (.36 + .5 * rim) + flash * (.55 * line + .30 * (np.sin(x * 1.57 + y * 3.14) > .2)); v = v * on * (1 - off)
        r = np.hypot(x, y * 2) / (4 * CELL); foot = np.exp(-((r - 1) / .012)**2) * min(1, t * 8) * np.clip((1 - t) * 4, 0, 1) * .8; hit = np.exp(-((r - ease(t * 3.2)) / .03)**2) * np.clip(1 - t * 3.2, 0, 1) * .8; v = np.maximum(np.where(m, v, 0), np.maximum(foot, hit))
        out.append(np.where(v > .17, 1 + np.clip(v, 0, 1) * 62, 0).astype(np.uint8))
    return out

def pour(N=20, W=300, H=290, cx=15, cy=52.5, M=70):
    """quang roi tu mep thung (x = 28, cao 17) vao pheu (x = 8..22, cao 11), mot it bui"""
    g = np.random.default_rng(8); T0 = g.uniform(0, .72, M); Y = g.normal(0, 7, M).clip(-12, 12); D = g.uniform(5, 17, M); C = g.integers(177, 186, M); Z = g.integers(1, 3, M); out = []
    for k in range(N):
        f = np.zeros((H, W), np.uint8); t = (k / N - T0) / .22
        for i in np.nonzero((t >= 0) & (t <= 1))[0]:
            u = t[i]; x, y, z = 28 - D[i] * u, Y[i], 17 + 3 * u - 9 * u * u; px, py = int(W / 2 + cx + (x - y) * Q), int(H / 2 + cy + (x + y) * .5 * Q - z); f[py:py + Z[i], px:px + 2] = C[i]; f[py + Z[i], px:px + 2] = 188
        out.append(f)
    return out

if __name__ == '__main__':
    A = sys.argv[1]; open(f'{A}/eushfx.pal', 'wb').write((palette() / 4).clip(0, 63).astype(np.uint8).tobytes()); shp(f'{A}/eushdm.shp', shield()); shp(f'{A}/ggpurf_o.shp', pour())
