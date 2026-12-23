"""Hieu ung ba chieu cua Chrono Warshop. Dich chuyen: vong luc giac mong loang ra dung vung 3x3 o.
Hai chieu kia: mat dong ho nam tren dat dung ban kinh 4 o (Rewind kim quay nguoc, Overdrive kim quay xuoi), rieng Overdrive co mot bieu tuong tinh tren tung don vi.
Chay: python3 tools/make_chrono_fx.py assets/allied
Dich chuyen dung euprfx.pal (1..31); hai mat dong ho dung euchfx.pal: 1..31 xanh luc, 33..63 vang, tu toi den sang.
"""
import sys
import numpy as np
from make_orbital_fx import ease, grid, shp, stamp

def pulse(N=14, W=200, H=200, cy=100):
    y, x = np.mgrid[0:H, 0:W] + .5; x -= W / 2; y -= cy; u, v = x / 42.43, y / 21.21; g = np.random.default_rng(3); rays = [(a * 1.25 * np.cos(t), a * 1.25 * np.sin(t), k) for a, t, k in zip(g.uniform(.2, 1, 11), g.uniform(0, 6.28, 11), g.uniform(.6, 1.2, 11))]; o = []
    hexd = lambda r: np.maximum(abs(v), abs(u) * .866 + abs(v) * .5) / .866 - r
    for k in range(N):
        t = k / (N - 1); a = 1 - max(0, (t - .55) / .45); q = np.zeros((H, W))
        for r, s in ((.45 + 1.1 * ease(t * 1.7), 1.), ((.25 + .75 * ease(t * 1.7)), .55)): q = np.maximum(q, s * a * np.exp(-(hexd(r) / (.030 + .02 * (abs(v) > abs(u) * .5)))**2))
        for ru, rv, s in rays:                                                               # soi sang moc tu dat, rut len roi mat
            h = 62 * s; top = h * ease(t * 2.2); bot = h * ease(max(0, t * 1.9 - .55)); z = rv * 21.21 - y; q = np.maximum(q, (abs(x - ru * 42.43) < .6) * (z > bot) * (z < top) * a * (.35 + .55 * z / h))
        o.append(np.where(q > .14, 1 + np.clip(q, 0, 1) * 30, 0).astype(np.uint8))
    return o

def dial(turn, base, R=4., N=22):
    """mat dong ho: mot vong, 12 vach, hai kim (kim dai hai vong, kim ngan hai gio); turn: -1 quay nguoc, 1 quay xuoi. Net 1 pixel, khong phu nen"""
    W, H = 400, 204; x, y = grid(W, H); r = np.hypot(x / 42.43, y / 21.21); g = np.hypot(x / 42.43**2, y / 21.21**2) / np.maximum(r, .01); th = np.arctan2(y * 2, x); o = []
    for k in range(N):
        t = k / (N - 1); a = 1 - max(0, (t - .7) / .3); q = np.zeros((H, W)); put = lambda m, v: np.maximum(q, m * v * a)
        c = R * ease((k + 2) / 7) if turn > 0 else R * (1.12 - .12 * ease(k / 7)); q = put(abs(r - c) < .75 * g, .95);
        d = abs((th + np.pi / 12) % (np.pi / 6) - np.pi / 12); big = abs((th + np.pi / 4) % (np.pi / 2) - np.pi / 4) < .1; q = put((d * r < .035 + .03 * big) & (r > c * (.80 - .08 * big)) & (r < c * .93), .75)
        for ln, sp, w in ((.74, 2, .045), (.48, 1 / 6, .065)):                                       # kim dai quay mot vong ruoi, kim ngan nua vong
            u = (th + np.pi / 2 - turn * sp * 2 * np.pi * ease(t * 1.15)) % (2 * np.pi); u = np.minimum(u, 2 * np.pi - u); q = put((u * r < w) & (r < c * ln) & (np.cos(u) > 0), 1.)
        tail = (turn * (th + np.pi / 2) - 2 * 2 * np.pi * ease(t * 1.15)) % (2 * np.pi) - 2 * np.pi; q = put((tail > -.9) & (r < c * .74) & (r > c * .70), np.clip(1 + tail / .9, 0, 1) * .8)      # vet dau kim
        q = put(r < .12, 1.); o.append(np.where(q > .12, base + np.clip(q, 0, 1) * 30, 0).astype(np.uint8))
    return o

BOOST = ['#....#....#...', '##...##...##..', '.##...##...##.', '..##...##...##', '...##...##...#', '..##...##...##', '.##...##...##.', '##...##...##..', '#....#....#...']         # ba mui ten chay toi

def icon(base, rows):
    """1 khung, nam goc tren ben trai don vi de khong che linh"""
    W, H = 48, 96; f = stamp(rows, W, H, 6, 18, {'#': base + 27}); e = np.pad(f, 1) > 0; rim = (e[:-2, 1:-1] | e[2:, 1:-1] | e[1:-1, :-2] | e[1:-1, 2:]) & (f == 0); f[rim] = base + 3; return f

def palette():
    P = np.zeros((256, 3)); P[0] = (0, 0, 252); ramp = lambda st: np.stack([np.interp(np.linspace(0, 1, 31), (0, .35, .7, 1), [s[i] for s in st]) for i in range(3)], 1)
    P[1:32] = ramp(((4, 40, 36), (12, 122, 96), (56, 226, 164), (226, 255, 240))); P[33:64] = ramp(((60, 34, 4), (176, 102, 14), (255, 196, 60), (255, 250, 214))); return P

if __name__ == '__main__':
    o = sys.argv[1]; shp(o + '/eucwfx.shp', pulse()); shp(o + '/eucrwd.shp', dial(-1, 1)); shp(o + '/eucovd.shp', dial(1, 33))
    shp(o + '/eucovi.shp', [icon(33, BOOST)])
    open(o + '/euchfx.pal', 'wb').write((palette() / 4).clip(0, 63).astype(np.uint8).tobytes())
