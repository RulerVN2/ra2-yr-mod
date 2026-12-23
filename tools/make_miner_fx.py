"""Hieu ung cho hai may dao, hinh tu ve:
rominfx.pal          1..31 vang quang (toi den sang), 33..63 bui nau xam
romingm.pal          nhu tren nhung manh vun mau da quy (xanh ngoc den tim), dung khi dao mo da quy
svmog.shp, almog.shp  quang va bui vang ra o dau tay xuc (War Miner) va truoc trong nghien (Chrono Miner): 8 huong x 15 khung lap khong moi noi (OreGathering.Anims cua Phobos).
                      Game ve tam hinh tai diem cach tam xe 30 lepton ve phia mui; khoi khung thu k ung voi huong 7 - k (0 = bac, theo chieu kim dong ho), doc tu DrawIt.
alcwo.shp, alcwi.shp  Chrono Miner bien mat va hien ra: mau euprfx.pal, vong bep sat dat cung cot sang manh, tat nhanh
Chay: python3 tools/make_miner_fx.py assets
"""
import sys
import numpy as np
from make_orbital_fx import ease, grid, shp
from make_miners import chrono, war

LEP = 6.034                                             # lepton cho moi don vi model
def palette(gem=False):
    P = np.zeros((256, 3)); x = np.linspace(0, 1, 31); st = lambda *c: np.stack([np.interp(x, np.linspace(0, 1, len(c)), [q[i] for q in c]) for i in range(3)], 1)
    P[1:32] = st((44, 22, 92), (120, 60, 190), (40, 176, 190), (206, 255, 246)) if gem else st((92, 48, 8), (196, 112, 16), (248, 190, 62), (255, 244, 176)); P[33:64] = st((58, 52, 40), (112, 100, 78), (164, 150, 122), (206, 196, 170)); return P

def shell(model):
    """be mat xe: toa do (truoc, trai, cao) cua cac khoi lo ra ngoai, bo phan duoi san"""
    C, (f, y), z0 = model; m = C > 0; q = np.pad(m, 1); inn = q[2:, 1:-1, 1:-1] & q[:-2, 1:-1, 1:-1] & q[1:-1, 2:, 1:-1] & q[1:-1, :-2, 1:-1] & q[1:-1, 1:-1, 2:]; i = np.argwhere(m & ~inn)
    return np.stack([f[i[:, 0], 0, 0] if f.ndim == 3 else f.ravel()[i[:, 0]], y[0, i[:, 1], 0] if y.ndim == 3 else y.ravel()[i[:, 1]], z0 + i[:, 2] / 2.], 1)

def gather(body, tip, half, seed, N=15, W=104, H=92):
    """tip: (truoc, lech trai, cao) cua mieng xuc; half: nua be ngang mieng"""
    o = []; x, y = grid(W, H); g = np.random.default_rng(seed); M = 26
    U = g.uniform(-1, 1, M); ph = g.random(M); vf = g.uniform(-3, 9, M); vs = g.uniform(-5, 5, M); vz = g.uniform(9, 19, M); sz = g.choice([1, 1, 2], M); br = g.uniform(.45, 1, M); D = [(g.uniform(-1, 1), g.random(), g.uniform(2.4, 4.6), g.uniform(-3, 5)) for _ in range(9)]
    for k in range(8):
        a = np.radians(45 * (7 - k)); F = np.array((np.sin(a), -np.cos(a))); L = np.array((F[1], -F[0]))                      # L: ben trai xe
        def scr(f, l, z): w = (F * (f * LEP - 30) + L * l * LEP); return (w[0] - w[1]) * 30 / 256, (w[0] + w[1]) * 15 / 256 - z * .87
        w = body[:, :1] * F * 1. + body[:, 1:2] * L; near = lambda w, z: (w[..., 0] + w[..., 1]) * .612 + z * .5                  # khoi xe nam gan nguoi xem hon mieng xuc thi che bui quang
        k_ = near(w, body[:, 2]) > near(F * tip[0] + L * tip[1], tip[2]) + 14; q = w * LEP - F * 30; hx = np.round((q[:, 0] - q[:, 1]) * 30 / 256 + W / 2).astype(int); hy = np.round((q[:, 0] + q[:, 1]) * 15 / 256 - body[:, 2] * .87 + H / 2).astype(int); hide = np.zeros((H, W), bool); ok = k_ & (hx >= 0) & (hx < W) & (hy >= 0) & (hy < H); hide[hy[ok], hx[ok]] = True
        for n in range(N):
            f = np.zeros((H, W), np.uint8); dn = np.zeros((H, W))
            for u, p, r, v in D:                                                                   # bui: cum mem loang va mo dan
                t = (n / N + p) % 1; cx, cy = scr(tip[0] - 1 + v * t, tip[1] + u * half, tip[2] - 2 + 7 * t); R = r * (.7 + 1.5 * t); dn += np.clip(1 - np.hypot(x - cx, (y - cy) * 1.35) / R, 0, 1) * (1 - t)**.8 * min(1, t * 6) * .9
            j = np.sin(x * 1.9 + n * 0) * np.sin(y * 2.3 + x * .7); m = dn + .16 * j > .34; f[m] = 33 + np.clip(8 + dn * 22 - (y > 0) * 2, 0, 30).astype(int)[m]
            for i in range(M):                                                                  # vien quang bay vong cung
                t = (n / N + ph[i]) % 1
                if t > .8: continue
                cx, cy = scr(tip[0] + vf[i] * t, tip[1] + U[i] * half + vs[i] * t, tip[2] + vz[i] * t * 1.4 - 22 * t * t); px, py = int(round(cx + W / 2)), int(round(cy + H / 2)); c = int(np.clip(30 * br[i] * (1.1 - .45 * t), 5, 31))
                if 1 < px < W - 3 and 1 < py < H - 3: f[py:py + sz[i], px:px + sz[i]] = c; f[py + sz[i], px] = max(1, c - 14)
            f[hide] = 0; o.append(f)
    return o

def warp(out, N=16, W=132, H=112, cy=76):
    y, x = np.mgrid[0:H, 0:W] + .5; x -= W / 2; y -= cy; r = np.hypot(x, y * 2) ; th = np.arctan2(y * 2, x); g = np.random.default_rng(7 if out else 9); R0 = 50.; o = []; S = [(g.uniform(0, 6.28), g.uniform(.25, .95), g.uniform(.6, 1.1)) for _ in range(13)]
    for n in range(N):
        t = n / (N - 1); q = np.zeros((H, W)); e = ease(t * 1.5)
        rad = R0 * (1 - .82 * e) if out else R0 * (.16 + .84 * e); a = (1 - t)**1.1
        q = np.maximum(q, a * np.exp(-((r - rad) / 2.3)**2)); arc = .5 + .5 * np.cos(th * 3 + (t * 7 if out else -t * 7)); q = np.maximum(q, .8 * a * np.exp(-((r - rad * .72) / 1.9)**2) * (arc > .45))
        for b, d, h in S:                                                                       # vach sang dung: rut len khi bien mat, roi xuong khi hien ra
            u = np.clip(t * 1.5 - (1 - h) * .4, 0, 1); lo, hi = ((48 * h * u, 48 * h * min(1, u * 1.6 + .2)) if out else (0 if u > .5 else 46 * h * (1 - 2 * u), 46 * h * (1 - u) + 1)); cx, c_y = d * rad * np.cos(b), d * rad * np.sin(b) / 2; z = c_y - y
            q = np.maximum(q, (abs(x - cx) < .55) * (z > lo) * (z < hi) * a * (.45 + .5 * np.clip((z - lo) / max(hi - lo, 1), 0, 1)))
        core = np.exp(-((x / 7)**2 + ((y + 15) / 17)**2)) * np.clip(1 - abs(t - (.4 if out else .04)) * 5, 0, 1); q = np.maximum(q, core)                                        # loe sang hep o giua, chi vai khung
        o.append(np.where(q > .15, 1 + np.clip(q, 0, 1) * 30, 0).astype(np.uint8))
    return o

if __name__ == '__main__':
    A = sys.argv[1]
    for n, g in (('rominfx', False), ('romingm', True)): open(f'{A}/fx/{n}.pal', 'wb').write((palette(g) / 4).clip(0, 63).astype(np.uint8).tobytes())
    shp(f'{A}/soviet/svmog.shp', gather(shell(war()), (36, -7.6, 3), 6.5, 4)); shp(f'{A}/allied/almog.shp', gather(shell(chrono()), (32, 0, 3.4), 14, 6)); shp(f'{A}/allied/alcwo.shp', warp(True)); shp(f'{A}/allied/alcwi.shp', warp(False))
