"""Venom Minibot (ID EBVNM) cua Eastern Bastion: robot nhen rat nho, tam chan thep, than truoc mau phe, bung la binh dong vi phat sang xanh. Dung hinh ba chieu tu dau roi ve thanh SHP.
Khung nhu Terror Drone (xe dung SHP): 8 huong x 6 khung di, 8 khung dung, 8 huong x 4 khung ban, roi cung bay nhieu khung bong. Huong 0 quay len tren man hinh, dem theo chieu kim dong ho.
Chay: python3 tools/make_minibot.py <bang mau don vi .pal> <thu_muc_ra>
"""
import sys
import numpy as np

W, K, CO = 48, 8, .84                                   # canh khung, so mau con moi pixel, pixel moi don vi
WALK, FIRE = 6, 4
THEP, TOI, PHE, XANH, MAT = range(5)
MAU = {THEP: (150, 156, 170), TOI: (52, 56, 66), PHE: (232, 26, 20), XANH: (96, 232, 66), MAT: (216, 255, 120)}
LA = (3, 4, 5)                                           # cac so mau sang ngoai dai thuong dung cho bung phat quang
HONG = [(2.7, 52), (1.0, 84), (-.8, 112), (-2.3, 142)]              # goc chan tren than (f), huong xoe (do)

def nhen(pha=None, ban=0.):
    """danh sach khoi: ('c' doan tron, a, b, r) hoac ('e' bau, tam, ban truc), chat lieu. pha 0..1 cua buoc di; ban 0..1: chom nguoi, bung sang"""
    o = []; n = .5 * abs(np.sin(2 * np.pi * pha)) if pha is not None else 0; z = 4.2 + n * .5; ng = ban * .9
    P = lambda f, y, h: np.array((f, y, z + h + ng * (f / 5)))
    o += [('e', P(2.1, 0, .2), (2.9, 2.4, 1.85), PHE), ('e', P(4.3, 0, -.1), (1.1, 1.25, 1.), TOI), ('e', P(-.2, 0, .1), (1.2, 1.1, 1.), TOI)]
    o += [('e', P(-3.7, 0, 1.), (3.5, 2.9, 2.6), XANH), ('e', P(-6.6, 0, .9), (1.1, 1.3, 1.2), TOI)] + [('e', P(-3.7 + d, 0, 1.1), (.42, 2.95 - abs(d) * .28, 2.75 - abs(d) * .25), TOI) for d in (-1.75, 1.75)]
    o += [('e', P(4.9, s * .75, .45), (.5, .45, .5), MAT) for s in (-1, 1)] + [('c', P(4.4, s * .7, -.5), P(5.9 + ban, s * .35, -1.3), .42, THEP) for s in (-1, 1)]
    for s in (-1, 1):
        for i, (f, g) in enumerate(HONG):
            t = 0; h = 0.
            if pha is not None: q = (pha + .5 * ((i + (s > 0)) % 2)) % 1; t = np.interp(q, [0, .5, 1], [17, -17, 17]); h = 1.7 * np.sin(np.pi * (q - .5) * 2) if q > .5 else 0
            if ban and i == 0: h += 2.6 * ban; t += 9 * ban
            u = np.radians(g - t); d = np.array((np.cos(u), s * np.sin(u))); a = np.array((f, s * 1.5)); L = (8.6, 7.6, 7.6, 8.8)[i]
            goi = np.array((*(a + d * L * .46), z + 3.1 + h * .5 + ng * f / 6)); chan = np.array((*(a + d * L), .15 + h)); o += [('c', P(*a, .1), goi, .55, TOI), ('c', goi, chan, .5, THEP)]
    return o

def ve(o, huong, pal, bong=False):
    """chieu vuong goc 30 do nhu game; tra ve mang chi so mau"""
    N = W * K; g = np.radians(huong * 45); c, s = np.cos(g), np.sin(g); X = (np.arange(N) + .5) / K - W / 2; x, y = np.meshgrid(X, X); D = np.full((N, N), -1e9); M = np.full((N, N), -1); Nn = np.zeros((N, N, 3))
    def T(p): f, l, h = p; r = f * c + l * s; q = f * s - l * c; return np.array((q, r, h)) * CO                  # q sang phai man hinh, r ra xa, h len cao
    if bong:
        m = np.zeros((N, N), bool)
        for k in o:
            Q = [T(k[1]), T(k[2])] if k[0] == 'c' else [T(k[1])] * 2; R = k[3] if k[0] == 'c' else min(k[2]); E = [np.array((q[0] + .55 * q[2], -q[1] * .5 + .08 * q[2])) for q in Q]; v = E[1] - E[0]; t = np.clip(((x - E[0][0]) * v[0] + (y - E[0][1]) * v[1]) / max(v @ v, 1e-9), 0, 1)
            m |= np.hypot(x - E[0][0] - t * v[0], (y - E[0][1] - t * v[1]) * 1.6) < R
        return (m.reshape(W, K, W, K).mean((1, 3)) > .4).astype(np.uint8)
    ra, up = np.array((0, .866, -.5)), np.array((0, .5, .866)); SP = []                                        # ra: huong nhin vao man; up: truc doc man hinh
    for k in o:                                                                                              # doi moi khoi thanh chuoi bau cau
        if k[0] == 'c': a, b = T(k[1]), T(k[2]); n = max(2, int(np.linalg.norm(b - a) * 3)); SP += [(a + (b - a) * i / (n - 1), np.eye(3) * k[3] * .95, k[4] if k[0] == 'c' else 0) for i in range(n)]
        else: R = np.array([T(e) for e in np.eye(3)]).T; SP.append((T(k[1]), R @ np.diag(k[2]), k[3]))
    for t, A, mat in SP:
        I = np.linalg.inv(A); w = np.linalg.norm(A, axis=1).max() + .3; cx, cy = t[0], -(t @ up); j = [np.clip(int((v + W / 2) * K), 0, N) for v in (cx - w, cx + w, cy - w, cy + w)]; q = np.s_[j[2]:j[3], j[0]:j[1]]; xx, yy = x[q], y[q]
        if not xx.size: continue
        d0 = np.stack([xx - cx, -(yy - cy) * up[1], -(yy - cy) * up[2]], -1) @ I.T; e = I @ ra; a, b, cc = e @ e, d0 @ e, (d0**2).sum(-1) - 1; dd = b * b - a * cc; ok = dd > 0; u = (-b - np.sqrt(np.maximum(dd, 0))) / a; sau = -(u + t @ ra)
        ok &= sau > D[q]; pt = d0 + u[..., None] * e; n = pt @ I; n /= np.linalg.norm(n, axis=-1)[..., None] + 1e-9; D[q] = np.where(ok, sau, D[q]); M[q] = np.where(ok, mat, M[q]); Nn[q] = np.where(ok[..., None], n, Nn[q])
    sun = np.array((-.45, -.35, .82)); sun /= np.linalg.norm(sun); L = .34 + .82 * np.clip(Nn @ sun, 0, 1); col = np.array([MAU[i] for i in range(5)], float)[np.maximum(M, 0)]; L = np.where(M == XANH, .62 + .5 * np.clip(Nn @ sun, 0, 1), np.where(M == MAT, 1., L)); col = np.clip(col * L[..., None], 0, 255)
    b = lambda a: a.reshape(W, K, W, K, -1).mean((1, 3)); al = b((M >= 0) * 1.)[..., 0]; rgb = b(col * (M >= 0)[..., None]) / np.maximum(al, 1e-6)[..., None]; phe = b((M == PHE) * 1.)[..., 0] > .5 * al; out = np.zeros((W, W), np.uint8); on = al > .34; rgb = rgb * np.clip(.35 + al, 0, 1)[..., None]
    ds = np.r_[LA, 32:204]; P = pal[ds].astype(float); d = ((P[None] - rgb[on][:, None])**2 @ np.array((.35, .45, .2))); out[on] = ds[d.argmin(1)]
    t = on & phe; out[t] = np.clip(31 - rgb[t].max(-1) / 255 * 15, 16, 30).astype(np.uint8); return out

def khung(pal):
    F = [(d, nhen((i + .5) / WALK)) for d in range(8) for i in range(WALK)] + [(d, nhen()) for d in range(8)] + [(d, nhen(None, b)) for d in range(8) for b in (.4, .9, 1., .5)]
    return [ve(o, d, pal) for d, o in F] + [ve(o, d, pal, True) for d, o in F]

if __name__ == '__main__':
    from make_orbital_fx import shp
    pal = (np.frombuffer(open(sys.argv[1], 'rb').read(), np.uint8).reshape(256, 3) * (255 / 63)); shp(f'{sys.argv[2]}/ebvnm.shp', khung(pal))
