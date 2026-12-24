"""Bo hieu ung dung chung cho moi vu khi tia cua Dong Minh (docs/LASER.md). Hinh ve theo chi so bang mau, khong theo mau that, nen mot hinh dung duoc cho nhieu mau tia:
uslfx.pal     tia do cua xe va may bay My: 1..31 do tham, do, trang hong; 33..63 khoi xam lanh toi den sang
ustnfx.pal    Helion Rifle cua Tanya: cung cach xep, xanh ngoc
eulfx.pal     tia Prism: cung cach xep, xanh bang
uslmz         chop dau nong: vong sang no ra roi tat (8 khung)
uslh1..3      cho trung: nho (Apache, F-22, Robot Tank ban linh), vua (Abrams, Robot Tank), tren khong (Linebacker, khong co bui dat)
uslh4         cho trung cua Tanya: lon nhat, them tia lang kinh
usldie        linh chet vi laser: ca nguoi ruc sang, sam lai thanh than roi ra tro (24 khung)
Chay: python3 tools/make_laser_fx.py <palette.json> assets/allied
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_infantry as M
from make_apoc_fx import blast
from make_orbital_fx import shp
from make_prism_trooper import spark

RAMP = dict(uslfx=[(70, 0, 4), (178, 8, 10), (246, 30, 26), (255, 124, 104), (255, 238, 230)], ustnfx=[(4, 58, 40), (10, 138, 96), (42, 224, 156), (142, 255, 214), (240, 255, 248)],
            eulfx=[(12, 34, 66), (28, 104, 150), (92, 190, 236), (182, 234, 255), (246, 252, 255)])

def palette(k):
    pal = np.zeros((256, 3)); v = np.linspace(0, 1, 31); K = np.array(k, float)
    for c in range(3): pal[1:32, c] = np.interp(v, [0, .25, .55, .8, 1], K[:, c]); pal[33:64, c] = np.interp(v, [0, 1], [(24, 24, 28)[c], (168, 168, 176)[c]])
    return (pal / 4).round().clip(0, 63).astype(np.uint8).tobytes()            # 6 bit: 64 bi game tran ve 0, trang thanh xanh ngoc

def muzzle(W=32, N=8):
    """loi trang bung len mot nhip, tach thanh vong mong no rong roi dut doan"""
    y, x = np.mgrid[:W, :W] + .5 - W / 2; r = np.hypot(x, y); th = np.arctan2(y, x); g = np.random.default_rng(5); ph = g.uniform(0, 6.28, 3); o = []
    for t in range(N):
        q = t / (N - 1); core = 1.7 * (1 - q)**3 * np.exp(-(r / (3.6 - 1.6 * q))**2); R = 1.5 + 6.6 * q**.6; brk = .5 + .5 * np.sin(5 * th + ph[0]) * np.sin(3 * th + ph[1]); ring = (1.05 - .62 * q) * np.exp(-((r - R) / (1.15 - .45 * q))**2) * np.clip(1.5 - 1.5 * q * brk, 0, 1)
        star = .9 * max(0, 1 - 2.4 * q) * np.exp(-(np.minimum(abs(x), abs(y)) / .7)**2) * np.clip(1 - r / 10, 0, 1); v = core + ring + star; o.append(np.where(v > .17, 1 + np.clip(v, 0, 1) * 30, 0).astype(np.uint8))
    return o

def burst(*a):
    """vu no nho cua blast nhung giu mau tia: loi trang chi con o khung dau"""
    return [np.where((f > 0) & (f < 32), 1 + 30 * (np.clip(f - 1., 0, 30) / 30)**1.5 * (1., .88, .74, .66, .58, .50, .42)[min(t, 6)], f).astype(np.uint8) for t, f in enumerate(blast(*a))]

def helion_hit():
    o = burst(.64, 14, 77, .8, 7); H, W = o[0].shape
    for t, s in enumerate(spark(13, 6, 48, [((14 + 72 * j) * np.pi / 180, (1.15, .8)[j % 2]) for j in range(5)] + [(np.pi / 2, 1.2), (-np.pi / 2, .8)])):
        q = np.zeros((H, W), np.uint8); y0, x0 = (H - 48) // 2, (W - 48) // 2; q[y0:y0 + 48, x0:x0 + 48] = s; o[t] = np.where((q > 0) & ((o[t] > 31) | (q > o[t])), q, o[t])
    return o

def ash(k):
    """khung 0..23: 0-3 ruc sang; 4-12 guc xuong, sam lai, con vien do; 13-23 ra tro tu tren xuong"""
    f, d = M.death('usrngr', min(k, 14), False); a, _ = M.render_fig(f, d, 32, 0); a = a.copy(); a[a == 12] = 0; m = a > 0; lum = (M.PAL[a] @ [.3, .59, .11]) / 255; H, W = a.shape; y, x = np.mgrid[:H, :W]
    n = (np.random.default_rng(9).random((H, W)) + np.random.default_rng(10).random((H // 2 + 1, W // 2 + 1)).repeat(2, 0).repeat(2, 1)[:H, :W]) / 2; heat = float(np.interp(k, [0, 1, 3, 6, 10, 15, 23], [.75, 1.15, 1., .66, .42, .28, .1])); p = np.pad(m, 1); edge = m & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])
    v = heat * (.45 + .75 * lum) + edge * .30 * min(1, heat * 1.4) - n * .35 * min(1, k / 6); hot = m & (v > .16 + .20 * min(1, k / 9)); o = np.where(hot, 1 + np.clip(v, 0, 1) * 30, np.where(m, 33 + np.clip(.06 + .42 * lum + .10 * n, 0, 1) * 30, 0)).astype(np.uint8)
    if k > 12:
        q = (k - 12) / 11; ys = np.nonzero(m)[0]; top = (y - ys.min()) / max(1, np.ptp(ys)); o[m & (n < q * 1.35 - .25 * top)] = 0                                                       # tan dan
        g = np.random.default_rng(3)
        for j in range(16):                                                  # tan lua va tro bay len
            s = g.uniform(0, .5); u = (q - s) / (1 - s)
            if 0 < u < .9: X = int(g.choice(np.nonzero(m)[1]) + g.uniform(-2, 5) * u); Y = int(g.choice(ys) - (5 + 9 * g.random()) * u); o[Y % H, X % W] = (24 if u < .45 else 10) if j % 2 else 48
    return o

def job(a):
    n, fn, k = a; return n, fn(*k)

if __name__ == '__main__':
    M.setup(sys.argv[1]); out = sys.argv[2]
    J = [('uslmz', muzzle, ()), ('uslh1', burst, (.42, 11, 21, .7, 6)), ('uslh2', burst, (.58, 13, 34, .8, 7)), ('uslh3', burst, (.48, 11, 55, 0., 6)), ('uslh4', helion_hit, ())] + [(k, ash, (k,)) for k in range(24)]
    with Pool() as p: r = p.map(job, J, 1)
    for n, F in r[:5]: shp(f'{out}/{n}.shp', F); b = np.any([f > 0 for f in F], 0); print(n, len(F), F[0].shape, 'rong', np.ptp(np.nonzero(b)[1]) + 1, 'cao', np.ptp(np.nonzero(b)[0]) + 1)
    D = [f for _, f in r[5:]]; M.write_shp(f'{out}/usldie.shp', D + [f * 0 for f in D])
    for n, k in RAMP.items(): open(f'{out}/{n}.pal', 'wb').write(palette(k))
