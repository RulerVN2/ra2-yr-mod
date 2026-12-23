"""Hinh va hieu ung ten lua dung chung (docs/MISSILES.md): than ten lua voxel, khoi duoi (mslsm?), chop lua luc phong (mslfr?).
a = Dong Minh (than trang, khoi xam sang), s = Soviet (than xam toi, khoi nau xam day hon). Ban tinh nhue chi doi mau vet lua trong artmod.ini,
nhung game lay ten muc art theo ten file nen phai co file rieng (duoi e).
Chay: python3 tools/make_missiles.py <normals.json> <thu_muc_fx>
"""
import json, shutil, struct, sys
import numpy as np
from make_f22 import shell
from make_wrecks import write_shp
from polish_abrams import load, save

V = 3.0                                                # voxel moi don vi game
#        dai, ban kinh, sai canh, than, mui, khoang, canh, co canh giua
MISSILES = {'almsl': (9.6, .82, 1.75, 36, 201, 53, 46, False), 'svmsl': (10.2, 1., 2.05, 52, 201, 60, 57, True), 'alptrm': (12., .95, 1.95, 36, 201, 53, 46, False)}
HOT = np.array([15, 176, 179, 182, 184, 186, 188, 190])                                        # nong toi nguoi (bang mau don vi)
SMOKE = {'a': np.array([36, 39, 42, 46, 50]), 's': np.array([45, 49, 53, 56, 59])}

def missile(L, R0, span, body, nose, dark, fin, mid):
    X, Y = np.arange(0, L, 1 / V), np.arange(-7, 8) / V; x, y, z = np.meshgrid(X, Y, Y, indexing='ij'); r = np.hypot(y, z); C = np.zeros(x.shape, np.uint8)
    m = r < np.interp(x, [0, L * .22, L], [.2, R0, R0]); C[m] = body; C[m & (x < L * .2)] = nose; C[m & (abs(x - L * .37) < .4)] = dark; C[m & (x > L - 1.2)] = dark
    blade = np.minimum(abs(y), abs(z)) < .2; C[blade & (r < span) & (r >= R0 * .9) & (x > L * .68 + .9 * r) & (x < L - .4)] = fin
    if mid: C[blade & (r < span * .8) & (r >= R0 * .9) & (x > L * .34 + .9 * r) & (x < L * .56)] = fin
    return C

def grain(W, seed, q):
    r = np.random.default_rng(seed); o = np.zeros((W, W)); yy, xx = np.mgrid[0:W, 0:W] + .5
    for c, a in ((q, 1), (q / 2, .5)):
        n = int(W / c) + 3; g = r.random((n, n)); u, v = xx / c, yy / c; i, j = u.astype(int), v.astype(int); u, v = u - i, v - j; o += a * (g[j, i] * (1 - u) * (1 - v) + g[j, i + 1] * u * (1 - v) + g[j + 1, i] * (1 - u) * v + g[j + 1, i + 1] * u * v)
    return np.clip((o / 1.5 - .5) * 1.9 + .5, 0, 1)

def blobs(W, B):
    yy, xx = np.mgrid[0:W, 0:W] + .5 - W / 2; f = np.zeros((W, W))
    for x, y, r, a in B: f += a * np.clip(1 - ((xx - x)**2 + (yy - y)**2) / (r * r), 0, 1)**1.3
    return f, yy

def smoke_px(out, g, yy, t, S, W, seed, q):
    """khoi: sang o tren, toi o duoi; mon dan tu mep vao theo hat min, t 0..1"""
    m = np.clip(g, 0, 1.3) * (1.25 - .75 * t) > .2 + .62 * t * grain(W, seed, q) + .22 * t; out[m] = S[np.clip(2.1 + yy * .28 - g * .8 + 1.5 * (grain(W, seed + 3, q) - .5) + .9 * t, 0, 4).astype(int)][m]

def hot_px(out, f): m = f > .3; out[m] = HOT[np.clip((1.45 - f) / 1.1 * 7.9, 0, 7).astype(int)][m]

def puff(k, i, W=22):
    """khoi duoi: cham lua -> cum khoi nho -> tan trong 8 khung"""
    R = {'a': 4., 's': 4.7}[k]; S = SMOKE[k]; out = np.zeros((W, W), np.uint8); t = i / 7; r = np.random.default_rng(7)
    if i: g, yy = blobs(W, [(0, -1.2 * t, R * (.75 + .75 * t), 1.)] + [(r.uniform(-1, 1) * R * .55 * (.5 + t), r.uniform(-1, 1) * R * .45 * (.5 + t) - 1.2 * t, R * .7, .55) for _ in range(4)]); smoke_px(out, g, yy, t, S, W, 21, 2.2)
    if i < 3: hot_px(out, blobs(W, [(0, 0, R * (.68, .52, .34)[i], (1.7, 1.25, .8)[i])])[0])
    return out

def launch(k, i, W=56):
    """chop phong: qua lua tron co tia ngan, roi khoi phut loang ra va tan trong 11 khung"""
    R = {'a': 8., 's': 10.}[k]; S = SMOKE[k]; out = np.zeros((W, W), np.uint8); t = max(0, i - 1) / 9; r = np.random.default_rng(31)
    if i:
        B = []
        for j in range(9): a = j / 9 * 2 * np.pi + r.uniform(-.3, .3); d = R * r.uniform(.25, .6) * (.55 + 1.15 * t**.6); B.append((np.cos(a) * d * 1.25, np.sin(a) * d * .7 - 5 * t, R * (.42 + .22 * t), .8))
        g, yy = blobs(W, B); smoke_px(out, g, yy * .5, t, S, W, 41, 4)
    if i < 5:
        q, h = ((.62, 1.2), (1., 1.2), (.95, .95), (.75, .74), (.5, .56))[i]; B = [(0, 0, R * .85 * q, h)]
        for j in range(5): a = j / 5 * 2 * np.pi + r.uniform(-.5, .5); d = R * r.uniform(.4, .62) * q; B.append((np.cos(a) * d, np.sin(a) * d * .75, R * r.uniform(.36, .52) * q, h * .62))
        hot_px(out, blobs(W, B)[0] * (.62 + .6 * grain(W, 50 + i, 3)))
    return out

if __name__ == '__main__':
    nn = np.array(json.load(open(sys.argv[1]))['nn']); o = sys.argv[2]; head, L = load('assets/usa_t1/usbdgtur.vxl'); t0 = L[0][0]; h = open('assets/usa_t1/usbdgtur.hva', 'rb').read()
    for n, a in MISSILES.items():
        C = missile(*a); vox = shell(C, nn); d = np.array(C.shape); size = d / V; mn = -size / 2; t = t0[:64] + struct.pack('<6f', *mn, *(mn + size)) + bytes([int(q) for q in d]) + t0[91:]
        for s in ('', 'e'): save(f'{o}/{n}{s}.vxl', head, [(t, vox)]); open(f'{o}/{n}{s}.hva', 'wb').write(h[:16] + struct.pack('<2I', 1, 1) + h[24:40] + struct.pack('<12f', 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0))
        print(n, len(vox), list(d), size.round(1))
    for k in 'as': write_shp(f'{o}/mslsm{k}.shp', [puff(k, i) for i in range(8)]); write_shp(f'{o}/mslfr{k}.shp', [launch(k, i) for i in range(11)])
    shutil.copy('assets/usa_t2/uapmsl.shp', 'assets/usa_t2/uapmsle.shp')
