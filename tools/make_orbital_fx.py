"""Hieu ung va bang mau cho hai support power cua Orbital Uplink.
Chay: python3 tools/make_orbital_fx.py <thu_muc_ra>
Bang mau rieng usorb.pal: 1-63 xanh, 64-126 do cam. Net mong, khong phu nen.
"""
import struct, sys
import numpy as np

TAU = 2 * np.pi; ease = lambda t: 1 - (1 - np.clip(t, 0, 1))**3

def palette():
    def ramp(st):
        x = np.linspace(0, 1, 63); return np.stack([np.interp(x, [s[0] for s in st], [s[1][i] for s in st]) for i in range(3)], 1)
    c = ramp([(0, (6, 34, 70)), (.35, (16, 104, 176)), (.7, (60, 206, 250)), (1, (236, 255, 255))]); r = ramp([(0, (66, 8, 4)), (.35, (190, 24, 10)), (.7, (255, 104, 40)), (1, (255, 248, 214))])
    P = np.zeros((256, 3)); P[0] = (0, 0, 252); P[1:64] = c; P[64:127] = r; return P

def shp(p, frames):
    H, W = frames[0].shape; n = len(frames); head = struct.pack('<4H', 0, W, H, n); at = 8 + 24 * n; hs = b''; body = b''
    for f in frames:
        ys, xs = np.nonzero(f)
        if not len(ys): hs += bytes(24); continue
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; d = b''
        for row in f[y0:y1, x0:x1]:
            o = bytearray(); i = 0; r = row.tolist()
            while i < len(r):
                if r[i]: o.append(r[i]); i += 1
                else:
                    j = i
                    while j < len(r) and not r[j] and j - i < 255: j += 1
                    o += bytes([0, j - i]); i = j
            d += struct.pack('<H', len(o) + 2) + o
        hs += struct.pack('<4H4I', x0, y0, x1 - x0, y1 - y0, 3, 0, 0, at + len(body)); body += d
        if len(body) % 8: body += bytes(8 - len(body) % 8)
    open(p, 'wb').write(head + hs + body); print(p.split('/')[-1], n, f'{W}x{H}', len(head + hs + body))

def grid(W, H):
    y, x = np.mgrid[0:H, 0:W]; return x - W / 2 + .5, y - H / 2 + .5
# Nguyen tac: mot net mong, it khung, khong phu nen, khong gan hoat anh len tung muc tieu (tranh giam khung hinh va che cong trinh)
def dot(x, y, on, v): return (on * v).astype(np.uint8)

def scan(R=7, N=14):
    """mot vong mong loang ra dung ban kinh 7 o roi tat"""
    W, H = 600, 304; x, y = grid(W, H); r = np.hypot(x / 42.43, y / 21.21); g = np.hypot(x / 42.43**2, y / 21.21**2) / np.maximum(r, .01); out = []
    for k in range(N):
        q = R * ease((k + 2) / (N - 2)); on = abs(r - q) < .62 * g
        if k >= N - 4: on &= (np.floor((np.arctan2(y * 2, x) / TAU + 1) * 144) % 4) < N - k - 1                 # dut net dan
        out.append(dot(x, y, on, 58 - 2 * max(0, k - 6)))
    return out

def strike(N=10):
    """bon goc ngam nam sat dat, khep lai quanh vung danh dau"""
    W, H = 200, 104; x, y = grid(W, H); X, Y = (x / 30 + y / 15) / 2, (y / 15 - x / 30) / 2; out = []
    for k in range(N):
        a = 2.3 - .8 * ease(k / 6); u, v = abs(X), abs(Y); th = .055
        on = ((abs(u - a) < th) & (v < a + th) & (v > a - .5)) | ((abs(v - a) < th) & (u < a + th) & (u > a - .5))
        out.append(dot(x, y, on & ((k < 8) | ((x.astype(int) + y.astype(int)) % 2 == 0)), 112))
    return out

def marked(N=8):
    """mot mui ten do nho chi xuong muc tieu"""
    x, y = grid(24, 96); out = []
    for k in range(N):
        t = y + 38 - (k if k < 5 else 8 - k) * .75; e = lambda d: (abs(x) * .8 < 5 - t - d) & (t > -2 + d) & (abs(x) < 6.5 - d) & (t < 5 - d)
        f = dot(x, y, e(0), 76); f[e(1.2)] = 108; out.append(f)
    return out

if __name__ == '__main__':
    o = sys.argv[1]; open(f'{o}/usorb.pal', 'wb').write((palette() / 255 * 63).round().astype(np.uint8).tobytes())
    for n, f in (('usscan', scan), ('usmrki', strike), ('usmark', marked)): shp(f'{o}/{n}.shp', f())
