"""To lai khoi cho xe voxel da co (khong doi dang): phap tuyen muot, hoc khe toi, go giap sang, va chon mau theo DO SANG NHIN THAY trong game
(may choi chieu sang ngang va hoi tu duoi len, nen hong xe chay sang con mat tren toi; xam xanh bi ngả tim khi bat sang).
Chay: python3 tools/blender/to_khoi.py <normals.json> <bang VPL rgb .npy: [bac sang][mau] -> rgb> <thu muc ra> <he so, thuong la 1; .8 cho may bay tang hinh> <than.vxl> [thap.vxl ...]
Cac tep dua vao cung mot lan dung chung mot he so sang. Chi chay tren ban CHUA to, khong chay chong.
""".replace('ngả', 'nga')
import json, os, re, shutil, struct, sys
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from polish_abrams import load, save

L_ = np.array([.3, .59, .11]); DIR = np.array([np.cos(np.radians(-20)) * np.cos(np.radians(240)), np.cos(np.radians(-20)) * np.sin(np.radians(240)), np.sin(np.radians(-20))])

def khoi(V, nn, sc, muot=False):
    K = np.array(list(V)); P = 14; O = np.zeros(K.max(0) + 2 * P + 1, bool); O[tuple((K + P).T)] = True; ng = np.zeros_like(O); ng[0] = True
    while True:                                                          # to dac ruot
        t = ng.copy()
        for ax in range(3): t |= np.roll(ng, 1, ax) | np.roll(ng, -1, ax)
        t &= ~O
        if t.sum() == ng.sum(): break
        ng = t
    D = (~ng).astype(np.float32); p = (K + P).astype(float); r = np.array([v[1] for v in V.values()]); cu = nn[np.minimum(r, len(nn) - 1)]; u = 1 / sc.mean()                     # u: voxel moi don vi
    G = gaussian_filter(D, .75 * u); g = -np.stack([map_coordinates(q, p.T, order=1) for q in np.gradient(G)], 1); m = np.linalg.norm(g, axis=1)[:, None]; g = np.where(m > 1e-4, g / np.maximum(m, 1e-6), cu)
    rong = None
    if muot:                                                               # mat vat nhieu bac voxel: lay phap tuyen tren vung rong hon, tru noi co canh that, neu khong se ra soc
        G2 = gaussian_filter(D, 1.9 * u); h = -np.stack([map_coordinates(q, p.T, order=1) for q in np.gradient(G2)], 1); h /= np.maximum(np.linalg.norm(h, axis=1), 1e-6)[:, None]; phang = map_coordinates(gaussian_filter(D, 1.9 * u), p.T, order=1); rong = np.clip(((h * g).sum(1) - .58) / .2, 0, 1) * np.clip((.975 - abs(h).max(1)) / .04, 0, 1) * np.clip((phang - .34) / .07, 0, 1); g = g * (1 - rong[:, None]) + h * rong[:, None]; cu = g
    n = g * .72 + cu * .28 * np.sign((g * cu).sum(1))[:, None]; n /= np.maximum(np.linalg.norm(n, axis=1), 1e-6)[:, None]
    ao = 0.
    for s, w in ((1.2, .3), (2.6, .4), (5.5, .3)):                              # phan bi che theo ba co; mat phang cho .067
        q = gaussian_filter(D, s * u * .66); v = map_coordinates(q, (p + n * s * u).T, order=1); ao = ao + w * np.clip((v - .067) / .55, -.12, 1)
    dac = map_coordinates(gaussian_filter(D, .55 * u), p.T, order=1); edge = np.clip((.5 - dac) * 4.2 - .15, 0, 1) * np.clip(m[:, 0] * 8, 0, 1)
    if muot: d2 = map_coordinates(gaussian_filter(D, 1.3 * u), p.T, order=1); edge = np.minimum(edge, np.clip((.5 - d2) * 3.4 - .3, 0, 1)); ao = np.where(rong > .5, np.clip(ao - .04, -.05, None), ao)
    return K, n, ao, edge

# do sang nhin thay cua xe Mental Omega (30 xe, trung binh 8 huong): mat tren 66, hong 140, sang nhat 212. Hong phai sang gap doi mat tren thi xe moi noi khoi
TREN, HONG, DUOI = 66., (134., 124.), 70.                                       # hong: xe thep Dong Minh, xe reu Xo Viet
CAM = np.array([0., -.866, .5])

def bang(nn, VR):
    """mau nhin thay trung binh cua [phap tuyen][chi so], chi tinh nhung huong quay ma mat do quay ve may quay"""
    B = np.zeros((len(nn), 256, 3)); W = np.zeros(len(nn)); T = np.zeros(len(nn), int)
    for y in range(16):
        a = y * np.pi / 8; c, s = np.cos(a), np.sin(a); N = nn @ np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]).T; w = np.clip(N @ CAM, 0, 1) + 1e-4; b = np.clip(8 + 20 * (N @ DIR), 0, 31).astype(int); B += w[:, None, None] * VR[b]; W += w; T = np.where(w > .2, np.maximum(T, b), T)
    return B / W[:, None, None], VR[T]                                         # trung binh, va luc duoc chieu sang nhat

def loc(K, n, C, l0, team, giu, u, rong=30.):
    """loc hat: trung binh do sang son goc va da so mau phe, chi giua cac voxel cung mat va gan cung tong, nen vach ngan va cua kinh con nguyen"""
    r = int(np.ceil(1.15 * u)); P = r + 1; G = np.full(K.max(0) + 2 * P + 1, -1); G[tuple((K + P).T)] = np.arange(len(K)); sl = np.zeros(len(K)); sw = np.zeros(len(K)); tl = np.zeros(len(K)); tw = np.zeros(len(K))
    for o in np.ndindex(2 * r + 1, 2 * r + 1, 2 * r + 1):
        o = np.array(o) - r; d2 = (o @ o) / u**2
        if d2 > 1.32: continue
        j = G[tuple((K + P + o).T)]; ok = (j >= 0) & ~giu[j]; ok &= (n * n[j]).sum(1) > .7; w = np.exp(-d2 / .7) * ok; tl += w * team[j]; tw += w; w = w * (team[j] == team) * np.exp(-((l0[j] - l0) / rong)**2); sl += w * l0[j]; sw += w
    q = tl / np.maximum(tw, 1e-6); t = np.where(giu, False, np.where(q > .55, True, np.where(q < .3, False, team))); return np.where(sw > 0, sl / np.maximum(sw, 1e-6), l0), t

THEP, REU, XAM = np.arange(80, 96), np.arange(64, 80), np.arange(48, 64)        # ba dai mau sach MO dung cho gan nhu ca xe; chon tu do ca bang mau thi ra ban, hong va vang lan vao

TRAN = ((8, 8, 5), (10, 9, 6), (11, 10, 6))                                                 # hong khong dung o sang hon muc nay (MO: thep tu 89, reu tu 72), khong thi den chieu vao la trang bech, mat mau phe

MIN = re.compile('usm1|eurdt|patcf')                                                         # model net cao co nhieu mat vat: lam muot phap tuyen, hong dung tran tram hon

BAY = re.compile('ltclb|usapch|svsps|usf22|usthbd|usskyd|eupgs|svkr|usrob')                 # khong co banh xich

def chat(base, l0):
    """chat lieu theo mau son goc: 0 thep xanh, 1 reu, 2 xam trung tinh (xich, nong, lop), 3 mau rieng (vang, cam, kinh)"""
    h = (base[:, 2] - base[:, 0]) / np.maximum(l0, 12); p = np.ptp(base, axis=1) / np.maximum(l0, 12)
    return np.where(p > .72, 3, np.where(h > .055, 0, np.where(h < -.1, 1, 2)))

def mau(V, K, n, ao, edge, VR, kt, kh, nn, BT, med, hong, L, tram=False):
    C = np.array([v[0] for v in V.values()]); base = VR[16][C]; hz = np.hypot(n[:, 0], n[:, 1]); out = C.copy(); ls, team, ni, giu, ch, tho, canh, thap = L
    up = np.clip(n[:, 2], 0, 1)**1.5; dn = np.clip(-n[:, 2], 0, 1)**1.5; f = (kh * hong * (1 - up - dn) + kt * TREN * up + DUOI * dn) * (1.06 - 1.55 * np.clip(ao, -.05, .62)) * (1 + .5 * edge * (.3 + up))
    al = ls / med; al = np.where(al < 1, al**(1.2 if tho else 1.8), al**.8); al = np.where((ch == 2) & (al < 1.25), al * (1 - .3 * hz), al)           # xich, lop, khe phai toi han, chi giap moi sang
    al = np.where((ch == 0) & (ls < .02), .12, al)
    thap = thap & (hz > .6); al = np.where(thap, al * .78, al)                 # banh va xich: toi hon than mot bac
    if canh: f = np.full(len(f), 62.)                                           # canh quat truc thang: phang va mong, phap tuyen gia, de toi deu
    D = np.clip(f * np.clip(al, .06, 1.12 if tho else 1.45), 4, 232); q = np.nonzero(team)[0]
    out[q] = np.arange(17, 31)[abs(np.clip(f[q] * .95 * np.clip((ls[q] / 85)**.5, .7, 1.2), 14, 200)[:, None] - (BT[0][:, 17:31] @ L_)[ni[q]]).argmin(1)]
    for c, d in enumerate((THEP, REU, XAM)):
        q = np.nonzero(~team & ~giu & (ch == c))[0]; e = abs((BT[0][:, d] @ L_)[ni[q]] - D[q][:, None]); e += 900 * (d[None] < d[0] + TRAN[2 if tram else int(tho)][c]) * (hz[q] > .5)[:, None]; e += 900 * (d[None] < d[0] + TRAN[2 if tram else int(tho)][c] + 2) * thap[q][:, None]; out[q] = d[e.argmin(1)]
    q = np.nonzero(~team & ~giu & (ch == 3))[0]; ok = np.arange(32, 204); h = base[q] / np.maximum(base[q] @ L_, 1)[:, None]
    for i in range(0, len(q), 3000):
        j = q[i:i + 3000]; a = BT[0][ni[j]][:, ok]; b = BT[1][ni[j]][:, ok]; hb = h[i:i + 3000][:, None]; la, lb = a @ L_, b @ L_; e = (la - D[j][:, None])**2 + 1.4 * ((a - hb * la[..., None])**2).sum(2) + .9 * ((b - hb * lb[..., None])**2).sum(2); out[j] = ok[e.argmin(1)]
    return out

def do(P, VR):
    """mat tren, hong, ca xe: do sang nhin thay trung binh 8 huong, khong tinh mau phe"""
    r = []
    for y in range(8):
        a = y * np.pi / 4; c, s = np.cos(a), np.sin(a); R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]); X = np.concatenate([x @ R.T for x, _, _ in P]); n = np.concatenate([n for _, n, _ in P]); C = np.concatenate([c for _, _, c in P]); l = VR[np.clip(8 + 20 * (n @ R.T @ DIR), 0, 31).astype(int), C] @ L_
        i = (X[:, 0] + 130).astype(int) * 400 + (-X[:, 1] * .5 - X[:, 2] * .866 + 130).astype(int); o = np.argsort(-X[:, 1] * .866 + X[:, 2] * .5); z = np.full(160000, -1); z[i[o]] = o; z = z[z >= 0]; g = z[(C[z] < 16) | (C[z] > 31)]; nz = n[g, 2]; r.append([l[g][m].mean() if m.sum() > 12 else np.nan for m in (nz > .75, abs(nz) < .4, nz > -2)])
    return np.nanmean(r, 0)

if __name__ == '__main__':
    nj, vr, out, he, *F = sys.argv[1:]; nn = np.array(json.load(open(nj))['nn']); F = [f for f in F if os.path.exists(f)]; VR = np.load(vr); BT = bang(nn, VR); A = []; he = float(he)
    for f in F:
        head, L = load(f); S = []
        for t, V in L:
            mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); sc = (mx - mn) / np.array(list(t[88:91])); S.append((t, V, *khoi(V, nn, sc, bool(MIN.match(os.path.basename(f)))), sc, mn) if V else (t, V))
        A.append((f, head, S))
    P = [x for _, _, S in A for x in S if len(x) > 2]; l = np.concatenate([VR[16][[v[0] for v in x[1].values()]] for x in P]); m = l @ L_; m = m[(np.ptp(l, axis=1) < 60) & (m > 45) & (m < 205)]; med = np.median(m)       # son giap thuong cua xe
    LC = []; w = np.concatenate([chat(VR[16][c], VR[16][c] @ L_)[(c < 16) | (c > 31)] for c in ([v[0] for v in x[1].values()] for x in P) for c in [np.array(c)]]); chung = 0 if (w == 0).sum() >= (w == 1).sum() else 1; hong = HONG[chung]       # son nen cua ca xe
    for t, V, K, n, ao, e, sc, mn in P:
        C = np.array([v[0] for v in V.values()]); base = VR[16][C]; l0 = base @ L_; tm = (C >= 16) & (C < 32); tho = sc.mean() > .8                  # tho: model it voxel (Abrams, Apache), trang va den le te chi la hat
        gi = (~tm & (np.ptp(base, axis=1) > 70) & (l0 > 60)) | ((l0 > 205) & (not tho)) | (C < 16) | (C > 203); ch = chat(base, l0); u = 1.7 if tho else 1 / sc.mean(); ls, t2 = loc(K, n, C, l0, tm, gi, u, 90. if tho else 30.)
        # kinh xanh toi -> den nhu MO
        ls = np.where((ch == 2) & (not tho), ls * .35 + l0 * .65, ls); kinh = (ch == 3) & ~tm & ~gi & (base[:, 2] > base[:, 0] * 1.15) & (l0 < 80); ch = np.where(kinh, 0, ch); ls = np.where(kinh, 0., ls); ch = np.where(tm & ~t2, chung, ch); LC.append((ls, t2, np.concatenate([(n[i:i + 4000] @ nn.T).argmax(1) for i in range(0, len(n), 4000)]), gi, ch, tho, len(P) > 1 and np.ptp(K[:, 2]) < 4, (K[:, 2] < K[:, 2].max() * .36) & (LC == []) & (not BAY.match(os.path.basename(F[0])))))
    xem = lambda Q: do([((K + .5) * sc + mn, n, c) for (t, V, K, n, ao, e, sc, mn), c in zip(P, Q)], VR); truoc = xem([np.array([v[0] for v in x[1].values()]) for x in P]); kt = kh = he
    for v in range(6):                                                       # tu do, tu chinh mat tren va hong cho toi khi khop so cua MO
        Q = [mau(x[1], *x[2:6], VR, kt, kh, nn, BT, med, hong, l, bool(MIN.match(os.path.basename(F[0])))) for x, l in zip(P, LC)]; sau = xem(Q)
        if v < 5: kt = np.clip(kt * (TREN * he / sau[0])**.9, .3, 2) if sau[0] == sau[0] else kt; kh = np.clip(kh * (hong * he / sau[1])**.9, .4, 1.6) if sau[1] == sau[1] else kh
    j = 0
    for f, head, S in A:
        R = []
        for x in S:
            if len(x) > 2: ni = np.concatenate([(x[3][i:i + 4000] @ nn.T).argmax(1) for i in range(0, len(x[2]), 4000)]); c = Q[j]; j += 1; V = {tuple(int(q) for q in p): [int(a), int(b_)] for p, a, b_ in zip(x[2], c, ni)}
            else: V = x[1]
            R.append((x[0], V))
        save(os.path.join(out, os.path.basename(f)), head, R); h = f[:-4] + '.hva'
        if os.path.exists(h): shutil.copy(h, out)
    print(os.path.basename(F[0]), 'son goc', round(med), 'he so %.2f %.2f' % (kt, kh), 'tren/hong/ca xe', *truoc.round().astype(int), '->', *sau.round().astype(int))
