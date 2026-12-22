"""Nang mau va chi tiet cho M1 Abrams V2 ngay tren file goc trong goi cua nguoi dung.
Chay: python3 tools/polish_abrams.py <thu_muc_goc> <normals.json> <thu_muc_ra>
"""
import json, shutil, struct, sys
import numpy as np

def load(p):
    b = open(p, 'rb').read(); n, = struct.unpack('<I', b[20:24]); bs, = struct.unpack('<I', b[28:32]); h = 802 + 28 * n; L = []
    for i in range(n):
        t = b[h + bs + 92 * i:][:92]; so, eo, do = struct.unpack('<3I', t[:12]); X, Y, Z = t[88:91]; V = {}
        for c in range(X * Y):
            s, = struct.unpack('<i', b[h + so + 4 * c:][:4])
            if s < 0: continue
            e, = struct.unpack('<i', b[h + eo + 4 * c:][:4]); q = h + do + s; z = 0
            while q <= h + do + e:
                z += b[q]; k = b[q + 1]; q += 2
                for _ in range(k): V[c % X, c // X, z] = [b[q], b[q + 1]]; z += 1; q += 2
                q += 1
        L.append((t, V))
    return b[:h], L

def save(p, head, L):
    body, tail = b'', b''
    for t, V in L:
        mn = np.array(struct.unpack('<3f', t[64:76])); mx = np.array(struct.unpack('<3f', t[76:88])); d = np.array(list(t[88:91])); sc = (mx - mn) / d
        a = np.array(list(V)); lo = np.minimum(a.min(0), 0); hi = np.maximum(a.max(0) + 1, d); X, Y, Z = (int(v) for v in hi - lo); cols = {}
        for (x, y, z), v in V.items(): cols.setdefault((y - lo[1]) * X + x - lo[0], []).append((int(z - lo[2]), v))
        st, en, data = [], [], bytearray()
        for q in range(X * Y):
            r = sorted(cols.get(q, []), key=lambda k: k[0])
            if not r: st.append(-1); en.append(-1); continue
            st.append(len(data)); z = i = 0
            while i < len(r):
                j = i
                while j + 1 < len(r) and r[j + 1][0] == r[j][0] + 1: j += 1
                data += bytes([r[i][0] - z, j - i + 1]) + b''.join(bytes(v) for _, v in r[i:j + 1]) + bytes([j - i + 1]); z = r[j][0] + 1; i = j + 1
            if z < Z: data += bytes([Z - z, 0, 0])
            en.append(len(data) - 1)
        n = X * Y; o = len(body); body += struct.pack('<%di' % n, *st) + struct.pack('<%di' % n, *en) + bytes(data)
        tail += struct.pack('<3I', o, o + 4 * n, o + 8 * n) + t[12:64] + struct.pack('<6f', *(mn + lo * sc), *(mn + hi * sc)) + bytes([X, Y, Z, t[91]])
    open(p, 'wb').write(head[:28] + struct.pack('<I', len(body)) + head[32:] + body + tail)

class Model:
    def __init__(m, V, nn, pal):
        m.V, m.nn = V, nn; ok = [i for i in range(32, 192)]
        m.near = lambda rgb: ok[int(((pal[ok] - rgb)**2 @ [.3, .5, .2]).argmin())]
        m.Y = max(k[1] for k in V)
    def nrm(m, v): return int(np.argmax(m.nn @ (np.array(v, float) / np.linalg.norm(v))))
    def add(m, p, c, v): 
        if p not in m.V: m.V[p] = [c, m.nrm(v)]
    def top(m, x, y): return max((z for z in range(45) if (x, y, z) in m.V), default=-1)
    def out(m, x, z, s):
        q = [y for y in range(m.Y + 1) if (x, y, z) in m.V]; return (max(q) if s > 0 else min(q)) if q else None
    def ptop(m, x, y, c, only=None):
        z = m.top(x, y)
        if z >= 0 and (only is None or m.V[x, y, z][0] in only): m.V[x, y, z][0] = c
    def pside(m, x, z, s, c):
        y = m.out(x, z, s)
        if y is not None: m.V[x, y, z][0] = c

SLATE = range(80, 96)
def contrast(V):
    """canh sang, khe toi, duoi dam hon tren: chi doi mau xam xanh"""
    W = {}; zt = max(k[2] for k in V)
    for (x, y, z), (c, n) in V.items():
        if c in SLATE:
            f = lambda *d: (x + d[0], y + d[1], z + d[2]) not in V
            up = f(0, 0, 1); side = f(0, 1, 0) or f(0, -1, 0); end = f(1, 0, 0) or f(-1, 0, 0)
            wall = sum((x + a, y + b, z + 1) in V for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            i = c + (1 if not up else 0)
            if up and (side or end) and not wall: i -= 3
            elif up and wall: i += 2
            c = int(np.clip(i, min(c, 86), 95))
        W[x, y, z] = [c, n]
    V.update(W)

def calm(V, nn, pal, dim, keep):
    """giam lom dom: gop diem mau le vao mang xung quanh, lam deu huong sang, ha tong"""
    lum = pal @ [.3, .59, .11]; plain = lambda c: c in SLATE or 44 <= c <= 62
    near = [(a, b, c) for a in (-2, -1, 0, 1, 2) for b in (-2, -1, 0, 1, 2) for c in (-2, -1, 0, 1, 2) if 0 < a * a + b * b + c * c <= 5]
    for _ in range(2):
        W = {}
        for (x, y, z), (c, n) in V.items():
            if not plain(c) or keep(x, y, z): continue
            q = [V[k][0] for d in near if (k := (x + d[0], y + d[1], z + d[2])) in V and plain(V[k][0]) and nn[min(V[k][1], 243)] @ nn[min(n, 243)] > .6]
            if len(q) < 5: continue
            s = sorted(q + [c], key=lambda i: lum[i]); mid = s[len(s) // 2]
            if lum[c] - lum[mid] > 14: W[x, y, z] = mid
        for k, c in W.items(): V[k][0] = c
    N = {}
    for (x, y, z), (c, n) in V.items():
        a = nn[min(n, 243)].copy() * 2; b = a / 2
        for d in near:
            k = (x + d[0], y + d[1], z + d[2])
            if k in V and (e := nn[min(V[k][1], 243)]) @ b > .55: a = a + e
        N[x, y, z] = int(np.argmax(nn @ a))
    for k, n in N.items():
        c = V[k][0]
        x, y, z = k; f = lambda *d: (x + d[0], y + d[1], z + d[2]) not in V
        edge = f(0, 0, 1) and (f(0, 1, 0) or f(0, -1, 0) or f(1, 0, 0)) and not any((x + a, y + b, z + 1) in V for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        if c in SLATE: c = int(np.clip(c + dim - 3 * edge, 86, 95))
        elif 40 <= c <= 58: c = min(60, c + (7 if c < 50 else 3))
        elif c in (32, 33, 34, 35, 36, 37, 38, 39): c = 38                     # phu hieu trang diu hon
        V[k] = [c, n]

BODY = {*range(84, 96)}
def hull(m):
    V = m.V
    for (x, y, z), v in V.items():                       # nen phu hieu dai bang -> mau phe
        if v[0] == 198: v[0] = 20 + min(4, max(0, 16 - z) // 2)
        elif v[0] in (93, 94, 95) and y in (0, m.Y) and 32 <= x <= 51: v[0] = 24
        elif v[0] == 95 and x >= 66 and 13 < y < 31: v[0] = 21 + (x - 66) // 6
    contrast(V); tan, tan2, cable = m.near((178, 146, 96)), m.near((132, 104, 66)), m.near((52, 50, 50))
    for s in (1, -1):
        y0 = 22 + s * 15
        for x in range(27, 62):                          # day cap keo doc than
            z = m.top(x, y0)
            if z > 0: m.add((x, y0, z + 1), cable, (0, s, 1))
        for x in range(4, 30):                           # dai mau phe tren chan bun sau
            for w in (18, 19): m.ptop(x, 22 + s * w, 20 if w == 18 else 22, BODY)
        for x in range(62, 76):
            for w in (18, 19): m.ptop(x, 22 + s * w, 20 if w == 18 else 22, BODY)
        for x in (0, 1):                                 # den hau
            for z in (14, 15): m.pside(x, z, s, 183)
    for y in range(18, 27):                              # khoang may am nong
        for x in (9, 12, 15):
            if y in (20, 22, 24): m.ptop(x, y, tan2)

def turret(m):
    V = m.V; C = 18
    for v in V.values():                                 # tui bat va do dac sau thap: mau cat, xanh linh
        if 64 <= v[0] < 80: v[0] = {69: m.near((196, 164, 112)), 72: m.near((150, 118, 72)), 73: m.near((112, 116, 70)), 74: m.near((92, 98, 60)), 70: m.near((70, 74, 46))}[v[0]]
    guns = {k for k in V if 7 < k[2] and 23 <= k[0] <= 50 and (4 < k[1] < 12 or 24 < k[1] < 32)}
    contrast(V)
    dark, rim, steel = m.near((26, 26, 28)), m.near((168, 168, 172)), m.near((92, 92, 96))
    for s in (1, -1):
        for x in range(10, 25):                          # soc mau phe doc suon thap
            for z in (7, 8):
                y = m.out(x, z, s)
                if y is not None and V[x, y, z][0] in BODY: V[x, y, z][0] = 20 if z == 8 else 22
        for x in (33, 36, 39):                           # hai hang ong phong khoi
            for z in (6, 9):
                y = m.out(x - 1, z, s)
                if y is None: continue
                for dx in (-1, 0):
                    for dz in (0, 1): m.add((x + dx, y + s, z + dz), dark if (dx, dz) == (0, 0) else rim if dz else steel, (.5, s, .4))
    for y in range(0, m.Y + 1):                          # dai mau phe vat ngang noc truoc
        for x in (40, 41, 42):
            z = m.top(x, y)
            if z >= 0 and (x, y, z) not in guns and V[x, y, z][0] in BODY: V[x, y, z][0] = 20 if x != 42 else 23
    for x in range(10, 17):                              # khung mau phe quanh cua gio sau
        for y in (13, 23): m.ptop(x, y, 21, BODY)
    for k in [k for k in V if k[0] >= 57]: del V[k]      # nong moi thon hon, cung tam va cung do dai
    for x in range(57, 91):
        R, c = (2.5, 92) if 66 <= x <= 72 else (2.3, 20) if 85 <= x <= 88 else (2.3, 54) if x >= 89 else (2.5, 91) if x < 59 else (1.8, 90)
        for y in range(-3, 4):
            for z in range(-3, 4):
                d = y * y + z * z
                if d <= R * R: m.add((x, 18 + y, 5 + z), 62 if x == 90 and d < 2 else 94 if x in (66, 72) else c, (.8 if x == 90 else 0, y + .01, z + .01))
    for (x, y) in {(k[0], k[1]) for k in V if k[2] == max(q[2] for q in V)}:      # co duoi nheo mau phe tren an-ten
        zt = m.top(x, y)
        for i in range(1, 6):
            for dz in range(0, 3):
                if dz * 2 + i <= 7: m.add((x - i, y, zt - 1 - dz), 19 if dz == 0 else 21, (0, 1 if y > C else -1, .5))

if __name__ == '__main__':
    src, nj, out = sys.argv[1:4]; J = json.load(open(nj)); nn = np.array(J['nn']); pal = np.array(J['pal'], float)
    for f in ('usm1', 'usm1l', 'usm1tur', 'usm1ltur'):
        h, L = load(f'{src}/{f}.vxl'); V = L[0][1]; n0 = len(V); m = Model(V, nn, pal)
        turret(m) if 'tur' in f else hull(m)
        calm(V, nn, pal, 1, (lambda x, y, z: z < 9 or x < 8) if 'tur' not in f else (lambda x, y, z: x < 17 and 12 <= y <= 24))
        for v in V.values(): v[1] = min(v[1], 243)
        t = [v[0] for v in V.values()]; save(f'{out}/{f}.vxl', h, L); shutil.copy(f'{src}/{f}.hva', out)
        print(f, n0, '->', len(V), 'mau phe %.1f%%' % (100 * np.mean([16 <= c < 32 for c in t])))
