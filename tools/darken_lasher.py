"""Nang cap hinh Lasher Tank ngay tren file goc cua nguoi choi (khong kem file goc).
Chay: python3 tools/darken_lasher.py <thu_muc_ltnk_goc> <normals.json> <thu_muc_ra>
"""
import json, shutil, struct, sys
import numpy as np

def load(p):
    b = open(p, 'rb').read(); n, = struct.unpack('<I', b[20:24]); bs, = struct.unpack('<I', b[28:32])
    assert n == 1
    t = b[830 + bs:830 + bs + 92]; so, eo, do = struct.unpack('<3I', t[:12]); X, Y, Z = t[88:91]; V = {}
    for c in range(X * Y):
        s, = struct.unpack('<i', b[830 + so + 4 * c:][:4])
        if s < 0: continue
        e, = struct.unpack('<i', b[830 + eo + 4 * c:][:4]); q = 830 + do + s; z = 0
        while q <= 830 + do + e:
            z += b[q]; k = b[q + 1]; q += 2
            for _ in range(k): V[c % X, c // X, z] = [b[q], b[q + 1]]; z += 1; q += 2
            q += 1
    return b[:830], t, V

def save(p, head, t, V):
    mn = np.array(struct.unpack('<3f', t[64:76])); mx = np.array(struct.unpack('<3f', t[76:88])); d = np.array(list(t[88:91]))
    sc = (mx - mn) / d; a = np.array(list(V)); lo = np.minimum(a.min(0), 0); hi = np.maximum(a.max(0) + 1, d)
    X, Y, Z = (int(v) for v in hi - lo); cols = {}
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
    n = X * Y; body = struct.pack('<%di' % n, *st) + struct.pack('<%di' % n, *en) + bytes(data)
    t2 = struct.pack('<3I', 0, 4 * n, 8 * n) + t[12:64] + struct.pack('<6f', *(mn + lo * sc), *(mn + hi * sc)) + bytes([X, Y, Z, t[91]])
    open(p, 'wb').write(head[:28] + struct.pack('<I', len(body)) + head[32:] + body + t2)

def paint(V, pal, nn, tur):
    lum = pal @ [.3, .59, .11]; out = {}
    hull = [89, 91, 92, 93, 94, 94, 95, 95, 60, 61, 62]; gun = [50, 52, 91, 92, 93, 94, 95, 59, 60, 61, 62]
    for (x, y, z), (c, n) in V.items():
        free = [d for d in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)) if (x+d[0], y+d[1], z+d[2]) not in V]
        n = min(n, 243); up = (0, 0, 1) in free
        if 16 <= c < 32: c = max(16, c - 5)                    # mau phe ro hon
        else:
            r = gun if tur else hull; warm = pal[c][0] - pal[c][2] > 8
            i = np.interp(lum[c], [0, 30, 90, 150, 210], [10, 8, 5, 3, 1] if warm else [10, 9, 7, 5, 3])
            side = (0, 1, 0) in free or (0, -1, 0) in free; end = (1, 0, 0) in free or (-1, 0, 0) in free
            if up and (side or end) and lum[c] > 40: i -= 2.2     # canh bat sang
            elif up and lum[c] > 40 and x % 9 == 4: i += 3        # duong noi giap
            c = r[int(np.clip(round(i), 0, 10))]
        out[x, y, z] = [c, n]
    return out

def nrm(nn, v): return int(np.argmax(nn @ (np.array(v, float) / np.linalg.norm(v))))

if __name__ == '__main__':
    src, nj, out = sys.argv[1:4]; J = json.load(open(nj)); nn = np.array(J['nn']); pal = np.array(J['pal'], float)
    for f, tur in (('ltnk', 0), ('ltnktur', 1)):
        h, t, V = load(f'{src}/{f}.vxl'); n0 = len(V); W = paint(V, pal, nn, tur); d = t[88:91]
        def add(p, c, v):
            if p not in W: W[p] = [c, nrm(nn, v)]
        if tur:
            tip = [p for p in V if p[0] >= d[0] - 7]
            cy = np.mean([p[1] for p in tip]); 
            for x in list(range(d[0] - 7, d[0] - 4)) + [d[0] - 3, d[0] - 2]:      # loa nong
                cz = np.mean([p[2] for p in V if p[0] == x])
                for y in range(int(cy) - 4, int(cy) + 6):
                    for z in range(int(cz) - 4, int(cz) + 6):
                        r = (y - cy)**2 + (z - cz)**2
                        if r <= 2.35**2: add((x, y, z), 57 if x < d[0] - 4 else 53, (0, y - cy + .01, z - cz))
        else:
            ys = [p[1] for p in V if 12 < p[0] < 34]; a, b = min(ys), max(ys)
            for y, s in ((a - 1, -1), (b + 1, 1)):                                  # tam chan xich
                for x in range(5, 40):
                    if x % 7 == 5: continue
                    for z in range(7, 11):
                        near = any((x, y - s * k, z) in V for k in (1, 2))
                        if near: add((x, y, z), 90 if z == 10 else 18 if (x // 7 == 3 and z == 8) else 93, (0, s, .3))
            top = {}
            for x, y, z in V: top[x, y] = max(z, top.get((x, y), -1))
            fx = max(x for (x, y), z in top.items() if z >= 9 and abs(y - (a + b) / 2) > 7 and x < 44)
            for y in (a + 2, a + 3, b - 3, b - 2):                                  # den truoc
                q = (fx, y, top.get((fx, y), -1))
                if q in W: W[q][0] = 181
        save(f'{out}/{f}.vxl', h, t, W); shutil.copy(f'{src}/{f}.hva', out); print(f, n0, '->', len(W))
