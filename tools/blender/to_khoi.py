"""To lai khoi cho xe voxel da co (khong doi dang): phap tuyen muot, hoc khe toi, go giap sang, va chon mau theo DO SANG NHIN THAY trong game
(may choi chieu sang ngang va hoi tu duoi len, nen hong xe chay sang con mat tren toi; xam xanh bi ngả tim khi bat sang).
Chay: python3 tools/blender/to_khoi.py <normals.json> <bang VPL rgb .npy: [bac sang][mau] -> rgb> <thu muc ra> <do sang dich, 98; 0 = tu tinh; k1.09 = dung he so cu, cho cac thap phu> <than.vxl> [thap.vxl ...]
Cac tep dua vao cung mot lan dung chung mot he so sang. Chi chay tren ban CHUA to, khong chay chong.
""".replace('ngả', 'nga')
import json, os, shutil, struct, sys
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from polish_abrams import load, save

L_ = np.array([.3, .59, .11]); DIR = np.array([np.cos(np.radians(-20)) * np.cos(np.radians(240)), np.cos(np.radians(-20)) * np.sin(np.radians(240)), np.sin(np.radians(-20))])

def khoi(V, nn, sc):
    K = np.array(list(V)); P = 14; O = np.zeros(K.max(0) + 2 * P + 1, bool); O[tuple((K + P).T)] = True; ng = np.zeros_like(O); ng[0] = True
    while True:                                                          # to dac ruot
        t = ng.copy()
        for ax in range(3): t |= np.roll(ng, 1, ax) | np.roll(ng, -1, ax)
        t &= ~O
        if t.sum() == ng.sum(): break
        ng = t
    D = (~ng).astype(np.float32); p = (K + P).astype(float); r = np.array([v[1] for v in V.values()]); cu = nn[np.minimum(r, len(nn) - 1)]; u = 1 / sc.mean()                     # u: voxel moi don vi
    G = gaussian_filter(D, .75 * u); g = -np.stack([map_coordinates(q, p.T, order=1) for q in np.gradient(G)], 1); m = np.linalg.norm(g, axis=1)[:, None]; g = np.where(m > 1e-4, g / np.maximum(m, 1e-6), cu)
    n = g * .72 + cu * .28 * np.sign((g * cu).sum(1))[:, None]; n /= np.maximum(np.linalg.norm(n, axis=1), 1e-6)[:, None]
    ao = 0.
    for s, w in ((1.2, .3), (2.6, .4), (5.5, .3)):                              # phan bi che theo ba co; mat phang cho .067
        q = gaussian_filter(D, s * u * .66); v = map_coordinates(q, (p + n * s * u).T, order=1); ao = ao + w * np.clip((v - .067) / .55, -.12, 1)
    dac = map_coordinates(gaussian_filter(D, .55 * u), p.T, order=1); edge = np.clip((.5 - dac) * 4.2 - .15, 0, 1) * np.clip(m[:, 0] * 8, 0, 1)
    return K, n, ao, edge

def mau(V, K, n, ao, edge, VR, k):
    C = np.array([v[0] for v in V.values()]); base = VR[16][C]; l0 = base @ L_; hz = np.hypot(n[:, 0], n[:, 1]); lv = np.clip(8 + 20 * (hz * .94 * .72 - n[:, 2] * .342), 0, 31).astype(int); hi = np.clip(8 + 20 * (hz * .94 - n[:, 2] * .342), 0, 31).astype(int)
    f = (.93 - .11 * n[:, 2] + .17 * hz) * (1.08 - .95 * np.clip(ao, -.12, .75)) * (1 + .5 * edge); D = np.clip(k * l0**.86 * 1.62 * f, 3, 235); team = (C >= 16) & (C < 32); sat = np.ptp(base, axis=1); giu = (~team & (sat > 70) & (l0 > 60)) | (l0 > 205) | (C < 16) | (C > 203); out = C.copy()
    r = np.arange(17, 31); out[team] = r[abs(np.clip(k * 88 * f[team] * np.clip(l0[team] / 85, .55, 1.25), 14, 200)[:, None] - (VR[:, 17:31] @ L_)[lv[team]]).argmin(1)]
    q = np.nonzero(~team & ~giu)[0]; ok = np.arange(32, 204); h = base[q] / np.maximum(l0[q], 1)[:, None]; lam = h[:, 2] > h[:, 0] * 1.03; w_ = np.clip(hz[q][lam] * 1.2, 0, 1)[:, None]; h[lam] = h[lam] * .1 + .9 * (np.array([.96, .98, 1.10]) * w_ + np.array([.94, .94, 1.34]) * (1 - w_))      # thep Dong Minh nhu MO: mat tren xanh lam dam, hong sang trang
    t = h * D[q][:, None]
    for i in range(0, len(q), 3000):
        j = q[i:i + 3000]; a = VR[lv[j]][:, ok]; b = VR[hi[j]][:, ok]; w = t[i:i + 3000][:, None]; hb = h[i:i + 3000][:, None]; la, lb = a @ L_, b @ L_; e = (la - D[j][:, None])**2 + 1.6 * ((a - hb * la[..., None])**2).sum(2) + .7 * ((b - hb * lb[..., None])**2).sum(2); out[j] = ok[e.argmin(1)]
    return out

def sang(P, VR):
    """do sang trung binh o huong choi nhat, chieu len man hinh nhu game"""
    r = []
    for y in range(8):
        a = y * np.pi / 4; c, s = np.cos(a), np.sin(a); R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]); X = np.concatenate([x @ R.T for x, _, _ in P]); N = np.concatenate([n @ R.T for _, n, _ in P]); C = np.concatenate([c for _, _, c in P]); l = VR[np.clip(8 + 20 * (N @ DIR), 0, 31).astype(int), C] @ L_
        i = (X[:, 0] + 130).astype(int) * 400 + (-X[:, 1] * .5 - X[:, 2] * .866 + 130).astype(int); o = np.argsort(-X[:, 1] * .866 + X[:, 2] * .5); z = np.full(160000, np.nan); z[i[o]] = l[o]; r.append(np.nanmean(z))
    return max(r)

if __name__ == '__main__':
    nj, vr, out, dich, *F = sys.argv[1:]; nn = np.array(json.load(open(nj))['nn']); F = [f for f in F if os.path.exists(f)]; VR = np.load(vr); co = float(dich[1:]) if dich[0] == 'k' else 0; dich = 0. if co else float(dich); A = []
    for f in F:
        head, L = load(f); S = []
        for t, V in L:
            mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); sc = (mx - mn) / np.array(list(t[88:91])); S.append((t, V, *khoi(V, nn, sc), sc, mn) if V else (t, V))
        A.append((f, head, S))
    goc = sang([((K + .5) * sc + mn, n, np.array([v[0] for v in V.values()])) for _, _, S in A for t, V, K, n, ao, e, sc, mn in [x for x in S if len(x) > 2]], VR)
    if dich <= 0: dich = min(goc, 98.)                                       # 0: giu do sang cu, chi keo xe qua sang ve muc 98 (xe toi co y nhu Thunderbird van toi)
    lo, hi = .35, 2.2
    for _ in range(7):
        k = (lo * hi)**.5; P = [((K + .5) * sc + mn, n, mau(V, K, n, ao, e, VR, k)) for _, _, S in A for t, V, K, n, ao, e, sc, mn in [x for x in S if len(x) > 2]]; b = sang(P, VR); lo, hi = (k, hi) if b < dich else (lo, k)
    if co: k = co; P = [((K + .5) * sc + mn, n, mau(V, K, n, ao, e, VR, k)) for _, _, S in A for t, V, K, n, ao, e, sc, mn in [x for x in S if len(x) > 2]]
    j = 0
    for f, head, S in A:
        R = []
        for x in S:
            if len(x) > 2: ni = np.concatenate([(x[3][i:i + 4000] @ nn.T).argmax(1) for i in range(0, len(x[2]), 4000)]); c = P[j][2]; j += 1; V = {tuple(int(q) for q in p): [int(a), int(b_)] for p, a, b_ in zip(x[2], c, ni)}
            else: V = x[1]
            R.append((x[0], V))
        save(os.path.join(out, os.path.basename(f)), head, R); h = f[:-4] + '.hva'
        if os.path.exists(h): shutil.copy(h, out)
    print(os.path.basename(F[0]), 'k', round(k, 2), 'sang', round(goc), '->', round(b))
