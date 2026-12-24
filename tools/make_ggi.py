"""Guardian GI luon vac ong phong ten lua: ghep nua nguoi luc ha sung cua sprite goc len doi chan dang dung va dang di.
Doc ggi.shp GOC cua chinh nguoi choi (ra2md.mix), ghi ggi.shp moi. File ra la hinh goc cua game da sua nen KHONG dua vao repo (giong ltnk*), chi di kem ban dong goi.
Chay: python3 tools/make_ggi.py <ggi.shp goc> <ggi.shp ra>
"""
import sys
import numpy as np
from vanilla_grade import load, save

N, BONG, LE = 372, 12, 8                                                     # LE: noi khung hinh them 8 diem tren va duoi, tam khong doi
OLIU = (75, 76, 77, 124)                                                       # ong quan, sang den toi
# moi huong: cac khung (hang dau, hang cuoi, cot dau, cot cuoi) cua nua nguoi trong khung da ha sung; ngoai ra la bao cat
TREN = [[(0, 25, 0, 93), (26, 32, 41, 54)],
        [(0, 25, 0, 93), (26, 28, 39, 61), (29, 32, 41, 51)],
        [(0, 24, 0, 93), (25, 28, 38, 50), (29, 32, 40, 48)],
        [(0, 25, 0, 93), (26, 27, 30, 34), (26, 27, 38, 51), (28, 30, 40, 50), (31, 32, 41, 49)],
        [(0, 24, 0, 93), (25, 29, 36, 51), (30, 32, 39, 48)],
        [(0, 24, 0, 93), (25, 29, 38, 54), (30, 32, 40, 48)],
        [(0, 25, 0, 93), (26, 31, 37, 53), (26, 27, 31, 35), (32, 32, 40, 47)],
        [(0, 24, 0, 93), (25, 31, 42, 56), (32, 32, 43, 50)]]
LUA = (4, 5, 7, 144, 145, 146, 147, 148, *range(176, 187), 246, 247, 248)               # mau chop lua dau nong
CHOP = {3: (15, 26, 20, 44), 4: (18, 37, 34, 52), 5: (20, 40, 43, 70)}                   # huong co chop lua thap hon vai
DAU_HA = [(46.5, 19), (45, 19), (45, 20), (45, 20), (45, 21), (47, 21), (46, 20), (47, 20)]      # dinh mu trong khung ha sung
SUNG = [[(18, 28, 50, 60)], [(18, 30, 28, 40)], [(18, 34, 25, 42)], [(20, 40, 30, 39), (20, 38, 38, 44)], [(20, 37, 47, 52)], [(20, 37, 49, 64)], [(20, 33, 51, 64)], [(18, 30, 51, 62)]]    # vung khau tieu lien cu
CHAN = (0, 1, 2, 1, 0, 7, 6, 7)                                                # ba huong nhin tu truoc bi khau tieu lien che dui: muon chan cua huong nhin tu sau, buoc chan giong nhau
ONG = [((49.5, 13), (50, 26)), ((37, 15), (60, 25)), ((30, 20), (60, 20)), ((32, 26), (52, 14)), ((40, 27), (40, 14)), ((31, 19), (54, 28)), ((32, 25), (61, 25)), ((43, 28), (60, 18))]

def dau(f):
    """dinh mu: hang dau tien co mau toi cua mu, va cot giua cua ba hang dau"""
    y = np.nonzero(((f > 0) & (f != BONG)).any(1))[0][0]
    for k in range(y, y + 8):
        x = np.nonzero(np.isin(f[k], (94, 95, 55, 56, 57, 58, 59, 60, 61, 125, 126, 127, 167)))[0]
        if len(x) >= 2: return x.mean(), k
    return 46, y

def nua_tren(g, d):
    """nua nguoi tren cung ong phong, them LE hang trong o dinh de chop lua khong bi cat khi nang len"""
    m = np.zeros(g.shape, bool)
    for a, b, c, e in TREN[d]: m[a:b + 1, c:e + 1] = True
    if d in CHOP: a, b, c, e = CHOP[d]; m[a:b + 1, c:e + 1] |= np.isin(g[a:b + 1, c:e + 1], LUA)
    lop = g * (m & (g != BONG)); lo = (lop == 0) & (g == BONG) & m                       # diem den nam lot trong nguoi thi to mau ao toi
    q = np.pad(lop > 0, 1); kin = q[1:-1, :-2].astype(int) + q[1:-1, 2:] + q[:-2, 1:-1] + q[2:, 1:-1]; lop[lo & (kin >= 3)] = 167
    return lop

def chan(f, d, hong, hx):
    """giu chan tu hang hong tro xuong, xoa khau tieu lien, va lai ong quan phia sau no"""
    a = np.where(f == BONG, 0, f); a[:hong] = 0; do = (a >= 16) & (a < 32); goi = hong + 6; z = np.zeros(a.shape, bool)
    for y0, y1, x0, x1 in SUNG[d]: z[y0:y1 + 1, x0:x1 + 1] = True
    if d in (3, 4): z[goi + 2:] = False                                                          # sung che dui: phan duoi goi la chan that
    a[z & (d not in (0,))] = 0; a[np.isin(a, (86, 87, 88, 89, 90, 91, 92, 93)) & z] = 0
    a[:goi][((a[:goi] >= 16) & (a[:goi] < 32)) | ((a[:goi] >= 100) & (a[:goi] < 124)) | ((a[:goi] >= 130) & (a[:goi] < 167))] = 0
    x = np.nonzero(a[goi + 1])[0]; h = np.nonzero(a[hong + 1])[0]; Lk, Rk = (x.min(), x.max()) if len(x) else (43, 50); tam = h.mean() if len(h) >= 4 and d not in (3, 4, 5) else hx + (.5 if d in (3, 4) else -.5)
    Rk = min(Rk, Lk + 13)
    for y in range(hong - 1, goi + 1):                                                          # dui: noi tu hong (rong 8) xuong hang goi
        t = (y - hong + 1) / (goi - hong + 1); L = int(round((tam - 3.6) * (1 - t) + Lk * t)); R = int(round((tam + 3.6) * (1 - t) + Rk * t)); a[y, :L - 1] = 0; a[y, R + 2:] = 0
        for k in range(L, R + 1):
            if a[y, k] or (t > .55 and R - L >= 8 and abs(k - (L + R) / 2) < (t - .45) * 3): continue                      # chua khe giua hai chan
            a[y, k] = (125 if d in (0, 1, 7) else 95) if t < .2 else OLIU[1 + (k - L > (R - L) * .55) + (k == R)]
    return a

def bong_do(o, f, d, dx):
    """bong cua nguoi lay tu khung goc (bo phan cua sung), them bong ong phong do thang xuong dat"""
    b = f == BONG; b[:28] = False; b[:, :39] = b[:, 54:] = False; (x0, y0), (x1, y1) = ONG[d]
    for t in np.linspace(0, 1, 60):
        x = x0 + (x1 - x0) * t + dx; y = (y1 - y0) * (t - .5) + (38.5 if d < 5 else 39.5)
        for k in (0, 1): b[int(round(y)) - k, int(round(x))] = True
    o[(o == 0) & b] = BONG
    return o

def vun(o):
    """cac cum duoi 4 diem tach roi khoi nguoi (vun con lai cua khau tieu lien)"""
    m = o > 0; xem = np.zeros_like(m); ra = np.zeros_like(m)
    for y, x in np.argwhere(m):
        if xem[y, x]: continue
        cum = []; q = [(y, x)]; xem[y, x] = True
        while q:
            a, b = q.pop(); cum.append((a, b))
            for i in range(max(a - 1, 0), a + 2):
                for j in range(max(b - 1, 0), b + 2):
                    if i < m.shape[0] and j < m.shape[1] and m[i, j] and not xem[i, j]: xem[i, j] = True; q.append((i, j))
        if len(cum) < 4:
            for c in cum: ra[c] = True
    return ra

def ghep(f, d, g, ha=0, ngang=1.):
    """f: khung lay chan; g: khung ha sung lay nua nguoi; ha: ngoi thap xuong bao nhieu diem"""
    hx, hy = dau(f); dx = int(round((hx - DAU_HA[d][0]) * ngang + (46 - DAU_HA[d][0]) * (1 - ngang))); dy = int(round(hy - DAU_HA[d][1])); hong = hy + 12
    c = chan(f, CHAN[d], hong, hx)
    if ha: c[:hong + ha - 1] = 0
    t = np.roll(np.pad(nua_tren(g, d), ((LE, LE), (0, 0))), (dy + ha, dx), (0, 1)); o = np.where(t > 0, t, np.pad(c, ((LE, LE), (0, 0))))
    o[vun(o)] = 0; bong_do(o[LE:-LE], f, d, dx); return o

def ong(o, p, q, cao=0, sau=True):
    """ong phong roi khoi tay hoac nam duoi dat, tu p den q; cao: khoang cach toi bong"""
    (x0, y0), (x1, y1) = p, q; n = 80; L = np.zeros_like(o); B = np.zeros(o.shape, bool); doc = abs(x1 - x0) >= abs(y1 - y0)
    for i in range(n + 1):
        t = i / n; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; X, Y = int(round(x)), int(round(y)); M = (59, 60, 61) if t < .10 else (57, 59, 60) if .45 < t < .6 else (88, 90, 57)
        for k, m in zip((-1, 0, 1), M):
            a, b = (Y + k, X) if doc else (Y, X + k)
            if 0 <= a < o.shape[0] and 0 <= b < o.shape[1]: L[a, b] = m
        if .45 < t < .58: L[(Y - 2, X) if doc else (Y, X - 2)] = 60                                # kinh ngam
        if cao >= 0 and 0 <= Y + cao + 2 < o.shape[0] and 0 <= X < o.shape[1]: B[Y + cao + 1:Y + cao + 3, X] = True
    o[(o == 0) & B] = BONG; w = (L > 0) & (((o == 0) | (o == BONG)) if sau else True); o[w] = L[w]; return o

def xoa(f, *V):
    f = f.copy()
    for y0, y1, x0, x1 in V: f[y0:y1 + 1, x0:x1 + 1] = 0
    return f

def make(v):
    o = np.pad(v, ((0, 0), (LE, LE), (0, 0))); K = lambda a: np.pad(a, ((LE, LE), (0, 0))); HA = lambda d: v[315 + d]; dung = lambda d, ha=0: ghep(v[CHAN[d]], d, HA(d), ha)
    for d in range(8):
        o[d] = dung(d)
        for i in range(6): o[8 + 6 * d + i] = ghep(v[8 + 6 * CHAN[d] + i], d, HA(d), 0, .6)
        for i in range(6):                                                                      # ban dung: lop tren lay tu khung ban khi ha sung (chop lua, giat lui)
            o[204 + 6 * d + i] = o[252 + 6 * d + i] = ghep(v[CHAN[d]], d, v[323 + 6 * d + i])
            o[86 + 6 * d + i] = o[8 + 6 * d + i]
        for q, h in ((164, (1, 4)), (180, (4, 1))): o[q + 2 * d], o[q + 2 * d + 1] = dung(d, h[0]), dung(d, h[1])
    for a, day in ((56, (4, 4, 3, 3, 2, 2, 2, 2, 2, 3, 3, 4, 4, 4, 4)), (71, (6, 6, 5, 5, 4, 4, 4, 4, 5, 5, 6, 6, 6, 6, 6))):          # dung cho: xoay nguoi nhin quanh
        for i, d in enumerate(day): o[a + i] = dung(d)
    # chet kieu 1: ong phong vang sang trai
    o[134] = dung(3); X = {135: 37, 136: 36, 137: 39, 138: 35, 139: 37, 140: 36, 141: 40}; T = {135: ((22, 29), (46, 17), 9), 136: ((17, 28), (42, 20), 9), 137: ((14, 26), (41, 23), 7), 138: ((13, 23), (41, 24), 5), 139: ((13, 23), (40, 27), 1), 140: ((12, 21), (39, 27), 0)}
    for i in range(135, 149):
        k = X.get(i, 42); b = xoa(v[i], (15, 36, 0, k)); p, q, c = T.get(i, ((12, 21), (39, 27), 0)); o[i] = K(ong(b, p, q, c))
    # chet kieu 2: ong phong do xuong ben trai
    o[149] = dung(5); T = {150: ((22, 34), (40, 14), 8, (24, 45, 0, 36)), 151: ((14, 37), (34, 20), 6, (28, 45, 0, 32)), 152: ((8, 38), (32, 29), 3, (26, 45, 0, 34))}
    for i in range(150, 164):
        p, q, c, z = T.get(i, ((6, 38), (32, 34), 0, (26, 45, 0, 28))); o[i] = K(ong(xoa(v[i], z), p, q, c))
    # ha sung: dat ong xuong, xep bao cat, nhac ong len
    o[300], o[301] = dung(5, 1), dung(5, 4); nam = ((14, 34), (42, 34), 0)
    o[302] = K(ong(xoa(v[302], (27, 47, 0, 37)), (18, 40), (42, 30), 1)); o[303] = K(ong(xoa(v[303], (20, 36, 0, 36)), *nam))
    for i in (304, 305, 306): o[i] = K(ong(xoa(v[i], (27, 34, 0, 36)), *nam))
    o[307] = K(ong(xoa(v[307], (24, 45, 0, 35)), (16, 31), (42, 30), 5)); o[308] = K(ong(xoa(v[308], (14, 24, 0, 37), (25, 45, 0, 34)), (24, 16), (46, 27), 14))
    for i in range(196, 204): o[i] = K(ong(xoa(v[i], (24, 47, 0, 38)), (27, 40), (38, 14), 0))                                                  # reo mung: chong ong xuong dat, tay kia gio len
    o[N:] = 0; doi = [i for i in range(N) if (o[i, LE:-LE] != v[i]).any() or o[i, :LE].any()]
    return o, doi

if __name__ == '__main__':
    v = load(sys.argv[1]); assert v.shape == (744, 78, 94), 'can ggi.shp goc cua Yuri\'s Revenge'; o, doi = make(v); save(sys.argv[2], o); print(o.shape, len(doi), 'khung da sua')
