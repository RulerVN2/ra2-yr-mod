"""Lam cu sprite cong trinh cho hop voi nha goc cua game: tong tram, vet ban, canh toi, bot anh tim.
Chay: python3 tools/vanilla_grade.py <palette.json> <vao.shp> <ra.shp> [--pad] [--warm]
--warm: nha Soviet, giu tong gach nau hong.
--pad: doi tam nen vuong sach thanh be tong o-liu (truoc day dung cho hinh goc cua Laser Tech Center).
Luon chay tren ban CHUA loc, khong chay chong hai lan.
"""
import json, struct, sys
import numpy as np

CONC = np.array([150., 144, 106])

def load(path):
    b = open(path, 'rb').read(); _, w, h, n = struct.unpack('<4H', b[:8]); out = np.zeros((n, h, w), np.uint8)
    for i in range(n):
        x, y, cx, cy, comp, _, _, off = struct.unpack('<4H4I', b[8 + 24 * i:32 + 24 * i])
        if not (off and cx and cy): continue
        if comp != 3: out[i, y:y + cy, x:x + cx] = np.frombuffer(b, np.uint8, cx * cy, off).reshape(cy, cx); continue
        for r in range(cy):
            end = off + struct.unpack('<H', b[off:off + 2])[0]; q = off + 2; c = 0
            while q < end:
                if b[q]: out[i, y + r, x + c] = b[q]; c += 1; q += 1
                else: c += b[q + 1]; q += 2
            off = end
    return out

def save(path, F):
    n, h, w = F.shape; pos = 8 + 24 * n; tab = data = b''; parts = []
    for f in F:
        ys, xs = np.nonzero(f)
        if not len(ys): tab += bytes(24); continue
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; b = b''
        for r in f[y0:y1, x0:x1].tolist():
            l = bytearray(); i = 0
            while i < len(r):
                if r[i]: l.append(r[i]); i += 1
                else:
                    j = i
                    while j < len(r) and not r[j] and j - i < 255: j += 1
                    l += bytes([0, j - i]); i = j
            b += struct.pack('<H', len(l) + 2) + bytes(l)
        b += b'\0' * (-len(b) % 8); tab += struct.pack('<4H4I', x0, y0, x1 - x0, y1 - y0, 3, 0, 0, pos); parts.append(b); pos += len(b)
    open(path, 'wb').write(struct.pack('<4H', 0, w, h, n) + tab + b''.join(parts))

def smooth(h, w, sy, sx, seed):
    """nhieu muot, -1..1, co chu ky sy x sx pixel"""
    g = np.random.default_rng(seed).uniform(-1, 1, (int(h / sy) + 3, int(w / sx) + 3)); y, x = np.arange(h) / sy, np.arange(w) / sx
    yi, xi = y.astype(int), x.astype(int); s = lambda t: t * t * (3 - 2 * t); fy, fx = s(y - yi)[:, None], s(x - xi)[None]
    a = lambda p, q: g[yi + p][:, xi + q]
    return (a(0, 0) * (1 - fy) + a(1, 0) * fy) * (1 - fx) + (a(0, 1) * (1 - fy) + a(1, 1) * fy) * fx

class Grade:
    net = .55
    def __init__(s, pal, h, w, pad=False, warm=False):
        s.P = np.array(pal, float); s.pad = pad; P = s.P
        s.ok = np.array([i for i in range(32, 200) if not 96 <= i < 112 and not 144 <= i < 162 and not 168 <= i < 176 and not 192 <= i])
        if warm: s.ok = np.array([i for i in range(32, 192) if not 168 <= i < 176 and not 80 <= i < 96])     # nha Soviet: duoc dung gach hong 96-111 va dong vang 144-161, bo dai xam tim
        mx, mn = P.max(1), P.min(1); s.lum = P @ [.3, .59, .11]
        s.glow = ((mx - mn) / np.maximum(mx, 1) > .5) & (mx > 120); s.glow[192:204] = True; s.glow[[6, 9, 10, 11]] = True; s.glow[12] = True; s.glow[128:168] = False
        s.blot = .6 * smooth(h, w, 15, 19, 1) + .4 * smooth(h, w, 6, 7, 2); s.streak = smooth(h, w, 19, 2.2, 3); s.rust = smooth(h, w, 11, 9, 4); s.grain = np.random.default_rng(5).uniform(-1, 1, (h, w)); s.cache = {}

    def nearest(s, c):
        k = np.clip(np.round(c / 3), 0, 85).astype(int); key = k[:, 0] * 10000 + k[:, 1] * 100 + k[:, 2]; u, inv = np.unique(key, return_inverse=True)
        q = np.stack([u // 10000, u // 100 % 100, u % 100], 1) * 3.; return s.ok[((q[:, None] - s.P[s.ok][None])**2 @ np.array([.34, .45, .21])).argmin(1)][inv]

    def __call__(s, f):
        if not f.any(): return f
        f = f.copy(); h, w = f.shape; m = f > 0; team = (f >= 16) & (f < 32); body = m & ~team & ~s.glow[f]
        A = np.pad(m, 1); nb = A[1:-1, :-2] & A[1:-1, 2:] & A[2:, 1:-1] & A[:-2, 1:-1]; edge = m & ~nb
        c = s.P[f]; L = s.lum[f]
        if s.pad:                                                          # nen: dai sat vien duoi cua hinh
            low = np.where(m.any(0), h - 1 - m[::-1].argmax(0), -1); y = np.arange(h)[:, None]; mid = np.nonzero(m.any(0))[0]; x0, x1 = mid.min(), mid.max(); xs = np.arange(w)
            line = np.where((xs >= x0) & (xs <= x1), low, -1); d = line[None] - y; P0 = body & (d >= 0) & (d <= 9) & (low.max() - low <= 48)[None]
            sat = c.max(2) - c.min(2); P0 &= sat < 30
            chip = smooth(1, w, 1, 7, 9)[0]; cut = np.round(np.clip(chip * 2.6, 0, 2)).astype(int); gone = P0 & (d < cut[None]); f[gone] = 0; m &= ~gone; body &= ~gone; P0 &= ~gone; d = d - cut[None]
            t = .72 + .22 * (L / 110) ; c = np.where(P0[..., None], CONC * np.clip(t, .55, 1.05)[..., None], c); c = np.where((P0 & (d < 3))[..., None], CONC * .56, c); c = np.where((P0 & (d < 1))[..., None], CONC * .26, c)
            crack = P0 & (d > 3) & (np.abs(s.rust) < .045); c[crack] *= .5
        gray = L[..., None]; metal = body & (c[..., 2] >= c[..., 0])
        c = np.where(metal[..., None], gray + (c - gray) * .72, c)                                   # bot anh tim
        k = 255 * (np.clip(c, 0, 255) / 255) ** 1.2 * .95
        B = np.where(body, L, 0.); N = body.astype(float); bl = lambda a: sum(np.roll(a, (i, j), (0, 1)) for i in (-1, 0, 1) for j in (-1, 0, 1)); net = L - bl(B) / np.maximum(bl(N), 1)   # net: go sang them, khe toi them, cho chi tiet ro nhu nha cua MO
        k = k * np.clip(1 + s.net * net / np.maximum(L, 24), .55, 1.4)[..., None]
        dirt = 1 + .17 * s.blot + .085 * s.streak + .05 * s.grain; k = k * dirt[..., None]
        r = np.clip(s.rust - .25, 0, 1) * .5 * metal; k = k * (1 - r[..., None]) + (k.mean(2)[..., None] * np.array([1.08, 1.0, .74])) * r[..., None]   # o ban nga vang
        k = np.where(edge[..., None], k * .52, k)
        f[body] = s.nearest(k[body])
        t = team & m; v = f[t].astype(float) + 1.0 - 2.2 * s.blot[t] - .9 * s.grain[t] + 3.5 * edge[t]; f[t] = np.clip(np.round(v), 16, 31)
        return f

if __name__ == '__main__':
    pal, src, dst = sys.argv[1:4]; F = load(src); n = len(F) // 2; g = Grade(json.load(open(pal))['pal'], *F.shape[1:], '--pad' in sys.argv, '--warm' in sys.argv)
    for i in range(n): F[i] = g(F[i])                                      # nua sau la bong, giu nguyen
    save(dst, F); print(dst, len(F))
