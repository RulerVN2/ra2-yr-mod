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
# Bon khuon (hoc cach lam cua Mental Omega, hinh tu ve): radar nho giua vung quet; vong ngam chum lai roi tat;
# moi muc tieu chi mot bieu tuong tinh 1 khung; phao khoi mau o diem tha quan.
def scan(R=7, N=24):
    """vong mong loang ra dung ban kinh 7 o, o giua mot man radar nho quet hai vong"""
    W, H = 600, 304; x, y = grid(W, H); r = np.hypot(x / 42.43, y / 21.21); g = np.hypot(x / 42.43**2, y / 21.21**2) / np.maximum(r, .01); th = np.arctan2(y * 2, x); q0 = 2.3; out = []
    for k in range(N):
        f = np.zeros((H, W), int); q = R * ease((k + 2) / 12); on = abs(r - q) < .62 * g
        if k >= 11: on &= (np.floor((th / TAU + 1) * 144) % 4) < 15 - k                                          # dut net dan
        a = (k / 12 * TAU - th) % TAU; gone = k > N - 6; chk = (x.astype(int) + 2 * y.astype(int)) % 4 == 0; ins = r < q0
        f[ins & (a < 1.) & chk & (not gone)] = 34; f[ins & (a < .45) & (x.astype(int) % 2 == 0) & (y.astype(int) % 2 == 0)] = 46
        for c in (q0, q0 / 2): f[abs(r - c) < .6 * g] = 44 if c == q0 else 30
        f[ins & (np.minimum(a, TAU - a) * r < .035) & (not gone)] = 60; f[r < .12] = 62
        if gone: f[(x.astype(int) + y.astype(int) + k) % (k - N + 7) != 0] = 0
        f[on] = 58; out.append(f.astype(np.uint8))
    return out

def strike(N=16):
    """vong ngam: bon cung tron va bon vach, vua xoay vua chum lai quanh vung 1,5 o"""
    W, H = 220, 112; x, y = grid(W, H); r = np.hypot(x / 42.43, y / 21.21); g = np.hypot(x / 42.43**2, y / 21.21**2) / np.maximum(r, .01); out = []
    for k in range(N):
        t = ease(k / 9); q = 2.4 - .9 * t; a = (np.arctan2(y * 2, x) - .9 * (1 - t)) % (TAU / 4) - TAU / 8; f = np.zeros((H, W), int)
        f[(abs(r - q) < .8 * g) & (abs(a) < .52)] = 118; b = np.minimum(a + TAU / 8, TAU / 8 - a)
        f[(b * r < .045) & (abs(r - q) < .3)] = 92
        if k > N - 5: f[(x.astype(int) + y.astype(int)) % (k - N + 6) != 0] = 0
        out.append(f.astype(np.uint8))
    return out

def stamp(rows, W, H, x0, y0, lut):
    f = np.zeros((H, W), np.uint8)
    for j, l in enumerate(rows):
        for i, c in enumerate(l):
            if c in lut: f[y0 + j, x0 + i] = lut[c]
    return f

def marked():
    """1 khung: thoi ngam nho giua than muc tieu"""
    n = 7; rows = [''.join('#' if abs(abs(i) + abs(j) - n) < 1 and min(abs(i), abs(j)) > 1 else '+' if (i == 0 or j == 0) and 2 < abs(i) + abs(j) < 9 else ' ' for i in range(-9, 10)) for j in range(-9, 10)]
    back = [''.join('o' if any(0 <= j + b < 19 and 0 <= i + a < 19 and rows[j + b][i + a] != ' ' for a, b in ((-1, -1), (0, -1), (-1, 0))) and c == ' ' else c for i, c in enumerate(l)) for j, l in enumerate(rows)]
    return [stamp(back, 24, 64, 3, 11, {'#': 90, '+': 122, 'o': 65})]

def boosted():
    """1 khung: hai mui ten len o goc tren ben trai don vi"""
    A = ['    #    ', '   ###   ', '  ## ##  ', ' ##o o## ', ' #o   o# ', '  o # o  ', '   ###   ', '  ## ##  ', ' ##o o## ', ' #o   o# ', '  o   o  ']
    return [stamp(A, 48, 96, 9, 16, {'#': 58, 'o': 6})]

def flare(N=72):
    """phao khoi xanh danh dau diem tha: loi sang nho, khoi bay len va lech sang phai"""
    W, H = 90, 160; x, y = grid(W, H); rng = np.random.default_rng(7); born = np.arange(0, N, 1.); jit = rng.uniform(-1, 1, (len(born), 3)); D = np.random.default_rng(3).uniform(0, 6, (H, W)); out = []
    for k in range(N):
        f = np.zeros((H, W), int)
        for b, (u, v, w) in zip(born, jit):
            t = (k - b) / 20
            if not 0 < t < 1 or b > N - 22: continue
            cx, cy, s = 3 * u * t + 16 * t**1.6, -2 - 46 * t + 3 * v * t, 1.6 + 5.2 * t + w * t; m = np.hypot(x - cx, y - cy) < s
            f[m & (D < 6 * (1 - t) + .6)] = int(46 - 34 * t)
        if 1 < k < N - 12: f[np.hypot(x, (y + 2)) < 2.6 + (k % 3) * .3] = 60; f[(abs(x) < 6) & (abs(y - 1) < 1)] = 40
        out.append(f.astype(np.uint8))
    return out

if __name__ == '__main__':
    o = sys.argv[1]; open(f'{o}/usorb.pal', 'wb').write((palette() / 255 * 63).round().astype(np.uint8).tobytes())
    for n, f in (('usscan', scan), ('usmrki', strike), ('usmark', marked), ('usbuff', boosted), ('usflar', flare)): shp(f'{o}/{n}.shp', f())
