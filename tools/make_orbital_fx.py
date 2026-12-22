"""Hieu ung va bang mau cho hai support power cua Orbital Uplink.
Chay: python3 tools/make_orbital_fx.py <thu_muc_ra>
Bang mau rieng usorb.pal: 1-63 xanh, 64-126 do cam. Cho mo dan dung cham xen ke de nhin xuyen qua duoc.
"""
import struct, sys
import numpy as np

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16
TAU = 2 * np.pi; ease = lambda t: 1 - (1 - np.clip(t, 0, 1))**3; G = lambda d, s: np.exp(-.5 * (d / s)**2)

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
def draw(I, red, floor=.34):
    """I: do sang 0..1. Duoi nguong floor thi ve thua dan bang luoi cham"""
    H, W = I.shape; I = np.clip(I, 0, 1); B = np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W]
    return np.where(I / floor > B + .06, (64 if red else 1) + (np.maximum(I, .12)**.8 * 62).round(), 0).astype(np.uint8)
def box(x, y, cx, cy, a, b, arm, th=.9):
    """bon goc ngam hinh chu L"""
    u, v = abs(x - cx), abs(y - cy); return (((abs(u - a) < th) & (v <= b + th) & (v > b - arm)) | ((abs(v - b) < th) & (u <= a + th) & (u > a - arm))).astype(float)

def scan(R=7, N=40):
    W, H = 608, 440; x, y = grid(W, H); X, Y = x / 42.43, y / 21.21; r = np.hypot(X, Y); a = np.arctan2(Y, X); out = []
    line = lambda q, w: G(q, w)                                      # q theo o, w theo o
    for k in range(N):
        t = k / N; fade = np.clip((N - k) / 9, 0, 1); q = R * ease((k - 5) / 14); I = np.zeros((H, W))
        beam = np.clip(k / 3, 0, 1) * np.clip((17 - k) / 7, 0, 1)      # cot sang tu ve tinh
        I += beam * (y < 0) * (G(x, 1.6) + .42 * G(x, 6 + 2 * np.sin(k * 1.9))) * np.clip((y + 220) / 60, 0, 1) + beam * 1.1 * G(np.hypot(x, 2 * y), 13)
        if k >= 5:
            I += (1.15 - .4 * t) * line(r - q, .055) + .33 * np.exp(-(q - r).clip(0) / .75) * (r < q) * (k < 24)
            ins = (r < q) * fade; sp = (k - 5) * .23
            d = (sp - a) % TAU; I += ins * (.36 * np.exp(-d / .42) + .55 * G(np.minimum(d, TAU - d) * r, .045))
            I += ins * (.30 * line(r - R * .5, .035) + .22 * (line(X + Y, .04) + line(X - Y, .04)) * (r > .6))
            tick = (np.abs(((a / TAU * 36) % 1) - .5) > .44) & (abs(r - R + .22) < .18); I += .7 * tick * ins
            I += ins * .8 * line(r - R, .045) * (k > 14)
            for i in range(9):                                       # diem du lieu loe len khi tia quet qua
                aa = i * 2.4; rr = 1.6 + (i * 1.83 % 1) * 4.6; ph = (sp - aa) % TAU; I += ins * .95 * np.exp(-ph / .7) * G(np.hypot(X - rr * np.cos(aa), Y - rr * np.sin(aa)), .11)
        out.append(draw(I * (fade if k > 14 else 1), False))
    return out

def scanned(N=16):
    x, y = grid(84, 88); return [draw(box(x, y, 0, -10, 36 - (k % 8 < 4), 25 - (k % 8 < 4), 7) * .72 + .5 * G(y - (-33 + 46 * k / N), .8) * (abs(x) < 32) * (abs(x) % 4 < 2), False) for k in range(N)]

def strike(N=26):
    W, H = 168, 400; x, y = grid(W, H); r = np.hypot(x / 42.43, y / 21.21); out = []
    for k in range(N):
        I = np.zeros((H, W)); c = ease(k / 11); a = 78 - 37 * c; I += box(x, y, 0, -9 * c, a, a * .64, 13 - 3 * c, 1.1) * (.55 + .4 * c) * np.clip((N - k) / 6, 0, 1)
        hit = np.clip((k - 9) / 2, 0, 1) * np.clip((21 - k) / 8, 0, 1); I += hit * (y < 0) * (1.1 * G(x, 1.2) + .4 * G(x, 4.5)) + hit * G(np.hypot(x, 2 * y), 10)
        if k >= 11: q = 1.9 * ease((k - 11) / 12); I += (1 - (k - 11) / (N - 11)) * (G(r - q, .06) + .35 * np.exp(-(q - r).clip(0) / .3) * (r < q))
        if k < 10: I += .5 * (abs(x) < .8) * (abs(y) > a * .62) * (abs(y) < a * .62 + 12) + .5 * (abs(y) < .8) * (abs(x) > a) * (abs(x) < a + 6)
        out.append(draw(I, True))
    return out

def marked(N=16):
    x, y = grid(100, 124); out = []
    for k in range(N):
        s = np.sin(TAU * k / N); a = 41 + 1.6 * s; I = box(x, y, 0, -9, a, a * .66, 9, 1.0) * (.72 + .22 * s)
        e = np.hypot(x / 34, y / 17); th = np.arctan2(y * 2, x); I += .6 * (abs(e - 1) < .05) * (((th / TAU * 8 - k / N) % 1) < .45)
        for j in range(2):                                           # hai mui ten chi xuong muc tieu
            cy = -52 + j * 6 + 2 * ((k / N * 2) % 1); I += (.95 - .35 * j) * (abs(y - cy + abs(x) * .7) < 1.5) * (abs(x) < 7)
        out.append(draw(I, True))
    return out

if __name__ == '__main__':
    o = sys.argv[1]; open(f'{o}/usorb.pal', 'wb').write((palette() / 255 * 63).round().astype(np.uint8).tobytes())
    for n, f in (('usscan', scan), ('usscnd', scanned), ('usmrki', strike), ('usmark', marked)): shp(f'{o}/{n}.shp', f())
