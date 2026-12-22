"""Cameo 60x48 cho bo binh My, render can canh tu make_infantry.py.
Chay: python3 tools/make_infantry_cameo.py <palette.json> <thu_muc_ra>
palette.json can "pal" (unittem) va "cam" {chi_so: [r,g,b]} (cameo.pal).
"""
import json, struct, sys
import numpy as np
import make_infantry as M
from make_infantry import V, unit, rz

SS = 4
FONT = dict(A='0110,1001,1111,1001,1001', E='111,100,110,100,111', G='0111,1000,1011,1001,0111', H='1001,1001,1111,1001,1001', K='1001,1010,1100,1010,1001', M='10001,11011,10101,10001,10001',
            N='1001,1101,1011,1001,1001', O='0110,1001,1001,1001,0110', R='1110,1001,1110,1010,1001', T='111,010,010,010,010', U='1001,1001,1001,1001,0110')
FONT[' '] = '00,00,00,00,00'
# khung trong bo sprite, goc quay, ti le px/don vi, tam nhin (ngang, cao), nen
UNITS = dict(urng=('usrngr', 85, 235, 3.1, (3.6, 25.6), 'RANGER', (112, 140, 176)), uthn=('usthnt', 85, 232, 2.9, (3.2, 25.6), 'TANK HUNTER', (112, 140, 176)), umtr=('usmtr', 72 + 6, 222, 2.3, (4.4, 17.6), 'MORTARMAN', (112, 140, 176)))

def shot(u, i, deg, sc, ctr):
    f, _ = M.compose(u, i); R = rz(np.radians(deg)); el = np.radians(14)
    fw, up, rt = V(0, np.cos(el), -np.sin(el)), V(0, np.sin(el), np.cos(el)), V(1, 0, 0)
    P = ([(R @ a, R @ b, r, q, m) for a, b, r, q, m in f.c], [(R @ c, h, R @ Q, d, m) for c, h, Q, d, m in f.b]); mats = [q[-1] for q in P[0] + P[1]]
    W, H = 60 * SS, 40 * SS; mid = R @ V(ctr[0], 0, 0)
    x, y = np.meshgrid(((np.arange(W) + .5) / SS - 30) / sc + mid[0], -((np.arange(H) + .5) / SS - 20) / sc + ctr[1] * np.cos(el))
    o = x.ravel()[:, None] * rt + y.ravel()[:, None] * up - fw * 45; n = len(o); t = np.zeros(n); live = np.arange(n); hit = np.full(n, -1)
    for _ in range(60):
        d, ix = M.sdf(P, o[live] + t[live, None] * fw); g = d < .02; hit[live[g]] = ix[g]; t[live] += d; live = live[~g & (t[live] < 95)]
        if not len(live): break
    h = np.nonzero(hit >= 0)[0]; p = o[h] + t[h, None] * fw; e = .04; g = np.stack([M.sdf(P, p + e * v)[0] - M.sdf(P, p - e * v)[0] for v in np.eye(3)], 1); g /= np.linalg.norm(g, axis=1)[:, None] + 1e-9
    ao = np.clip(M.sdf(P, p + g * 1.2)[0] / 1.2, 0, 1); key = np.clip(g @ unit(V(-.7, -.6, .8)), 0, 1); rim = np.clip(g @ unit(V(.9, .3, .4)), 0, 1)**2
    L = (.52 + .92 * key + .45 * rim) * (.5 + .5 * ao); base = np.zeros((len(h), 3)); nz = M.noise(p @ R)
    for j, m in enumerate(mats):
        s = hit[h] == j
        if m in M.CAMO: base[s] = np.array(M.CAMO[m], float)[np.where(nz[s] > 1.05, 1, np.where(nz[s] < -1.15, 2, np.where(np.abs(nz[s] - .1) < .16, 3, 0)))]
        else: base[s] = (60, 110, 215) if m.startswith('team') else M.MAT[m]
        if m in ('flash', 'smoke', 'lens'): L[s] = 1.05
    c = np.zeros((n, 3)); c[h] = np.clip(base * L[:, None], 0, 255); a = (hit >= 0).astype(float)
    B = lambda v: v.reshape(40, SS, 60, SS, -1).sum((1, 3)) / SS**2
    return B(c), B(a)

if __name__ == '__main__':
    M.setup(sys.argv[1]); cam = {int(k): v for k, v in json.load(open(sys.argv[1]))['cam'].items() if int(k)}
    ks = np.array(list(cam)); cs = np.array([cam[k] for k in ks], float); yy, xx = np.mgrid[0:48, 0:60]
    for tag, (u, i, deg, sc, ctr, name, bg) in UNITS.items():
        c, a = shot(u, i, deg, sc, ctr); rnd = np.random.default_rng(3)
        cl = np.sin(xx * .21 + 1.4 * np.sin(yy * .23)) + np.sin(yy * .37 + xx * .09 + 2); im = np.array(bg)[None, None] * (.92 + .13 * cl - .35 * np.clip((yy - 22) / 18, 0, 1))[..., None] + rnd.normal(0, 4, (48, 60, 1))
        g = np.pad(a[..., 0], 1, mode='edge'); halo = np.maximum.reduce([g[1:-1, 2:], g[1:-1, :-2], g[2:, 1:-1], g[:-2, 1:-1]]); im[:40] *= (1 - .6 * halo)[..., None]
        q = np.pad(c, ((1, 1), (1, 1), (0, 0)), mode='edge'); bl = (q[1:-1, 2:] + q[1:-1, :-2] + q[2:, 1:-1] + q[:-2, 1:-1]) / 4; c = np.clip(c + .55 * (c - bl) * (a > .95), 0, 255); im[:40] = c + im[:40] * (1 - a); im[39:] = (8, 8, 12)
        w = sum(len(FONT[q].split(',')[0]) + 1 for q in name) - 1; x = (60 - w) // 2
        for q in name:
            r = FONT[q].split(',')
            for j, l in enumerate(r):
                for k, b in enumerate(l):
                    if b == '1': im[41 + j, x + k] = 255
            x += len(r[0]) + 1
        for suf in ('ic', 'el'):
            if suf == 'el':
                for k in (0, 4, 8):
                    for q in range(9): im[2 + k + abs(q - 4) // 2:4 + k + abs(q - 4) // 2, 2 + q] = cam[40]
            ix = ks[((im.reshape(-1, 1, 3) - cs)**2 @ V(.3, .5, .2)).argmin(1)].astype(np.uint8)
            open(f'{sys.argv[2]}/{tag}{suf}.shp', 'wb').write(struct.pack('<4H4H4I', 0, 60, 48, 1, 0, 0, 60, 48, 1, 0, 0, 32) + ix.tobytes())
