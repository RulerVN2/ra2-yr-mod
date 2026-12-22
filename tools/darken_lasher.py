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
    hull = [87, 89, 92, 93, 94, 94, 95, 95, 60, 61, 62]; gun = [48, 88, 91, 92, 93, 94, 95, 59, 60, 61, 62]
    for (x, y, z), (c, n) in V.items():
        free = [d for d in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)) if (x+d[0], y+d[1], z+d[2]) not in V]
        n = min(n, 243); up = (0, 0, 1) in free
        if 16 <= c < 32: c = max(16, c - 5)                    # mau phe ro hon
        else:
            r = gun if tur else hull; warm = pal[c][0] - pal[c][2] > 8
            i = np.interp(lum[c], [0, 30, 90, 150, 210], [10, 8, 5, 3, 1] if warm else [10, 9, 7, 5, 3])
            side = (0, 1, 0) in free or (0, -1, 0) in free; end = (1, 0, 0) in free or (-1, 0, 0) in free
            if up and (side or end) and lum[c] > 40: i -= 4       # canh bat sang
            elif up and lum[c] > 40 and x % 9 == 4: i += 3        # duong noi giap
            c = r[int(np.clip(round(i), 0, 10))]
        out[x, y, z] = [c, n]
    return out

def nrm(nn, v): return int(np.argmax(nn @ (np.array(v, float) / np.linalg.norm(v))))

S = 1.2     # phong to 20%, giu mat do 1 voxel ~ 1 pixel

def upscale(t, V):
    mn = np.array(struct.unpack('<3f', t[64:76])); mx = np.array(struct.unpack('<3f', t[76:88])); d = list(t[88:91])
    D = [int(np.ceil(v * S)) for v in d]; W = {}
    src = [[min(int(i * d[a] / D[a]), d[a] - 1) for i in range(D[a])] for a in range(3)]
    for x in range(D[0]):
        for y in range(D[1]):
            for z in range(D[2]):
                q = (src[0][x], src[1][y], src[2][z])
                if q in V: W[x, y, z] = list(V[q])
    return t[:64] + struct.pack('<6f', *(mn * S), *(mx * S)) + bytes([*D, t[91]]), W

class Kit:
    """Gan chi tiet len be mat; toa do x, y tinh bang o luoi da phong to."""
    def __init__(k, W, nn): k.W, k.nn = W, nn
    def top(k, x, y): return max((q[2] for q in k.W if q[0] == x and q[1] == y), default=-1)
    def paint(k, x, y, c):
        z = k.top(x, y)
        if z >= 0 and not 16 <= k.W[x, y, z][0] < 32: k.W[x, y, z][0] = c
    def box(k, x0, x1, y0, y1, h, c, edge=None):
        zs = [k.top(x, y) for x in range(x0, x1) for y in range(y0, y1)]; b = max(zs)
        if min(zs) < 0: b = max(b, 0)
        for x in range(x0, x1):
            for y in range(y0, y1):
                for z in range(max(k.top(x, y), b - 3) + 1, b + h + 1):
                    v = ((x == x1 - 1) - (x == x0), (y == y1 - 1) - (y == y0), 1 if z == b + h else .15)
                    rim = z == b + h and (x in (x0, x1 - 1) or y in (y0, y1 - 1))
                    k.W[x, y, z] = [edge if rim and edge else c, nrm(k.nn, v)]
        return b + h

if __name__ == '__main__':
    src, nj, out = sys.argv[1:4]; J = json.load(open(nj)); nn = np.array(J['nn']); pal = np.array(J['pal'], float)
    for f, tur in (('ltnk', 0), ('ltnktur', 1)):
        h, t, V0 = load(f'{src}/{f}.vxl'); t, V = upscale(t, V0); W = paint(V, pal, nn, tur); d = t[88:91]; K = Kit(W, nn)
        def add(p, c, v):
            if p not in W: W[p] = [c, nrm(nn, v)]
        ys = [q[1] for q in V if 14 < q[0] < 26]; a, b = min(ys), max(ys); m = (a + b) / 2
        if tur:
            tip = [q for q in V if q[0] >= d[0] - 8]; cy = np.mean([q[1] for q in tip])
            def ring(x0, x1, r, c):
                for x in range(x0, x1):
                    zz = [q[2] for q in V if q[0] == x]; cz = np.mean(zz)
                    for y in range(int(cy) - 4, int(cy) + 6):
                        for z in range(int(cz) - 4, int(cz) + 6):
                            if (y - cy)**2 + (z - cz)**2 <= r * r: add((x, y, z), c, (0, y - cy + .01, z - cz))
            ring(d[0] - 7, d[0] - 4, 2.3, 56); ring(d[0] - 3, d[0] - 1, 2.3, 52)      # loa nong hai khoang
            ring(d[0] - 21, d[0] - 14, 2.1, 91); ring(d[0] - 21, d[0] - 20, 2.4, 49); ring(d[0] - 15, d[0] - 14, 2.4, 49)
            for s, y0 in ((-1, a), (1, b)):                                          # ong phong khoi hai ben
                for i in range(3):
                    for q in range(3):
                        y = y0 + s * (q - 1); z = 6 + q // 2
                        for dz in (0, 1): add((20 + i * 2 - q // 2, y, z + dz), 61 if q == 2 else 53, (.4, s, .5))
            c = int(m); z = K.box(7, 11, c + 2, c + 6, 1, 91, 48)                     # cua nap, sung may
            for x in range(9, 18): W[x, c + 3, z + 2] = [55 if x < 12 else 58, nrm(nn, (0, 0, 1))]
            W[9, c + 3, z + 1] = [58, nrm(nn, (0, 0, 1))]; W[10, c + 3, z + 1] = [58, nrm(nn, (0, 0, 1))]
            K.box(1, 5, c - 5, c - 1, 1, 93, 90)                                     # thung do sau thap
            x, y = 3, c + 4; z = K.top(x, y)
            for i in range(1, 9): W[x - i // 4, y, z + i] = [194 if i > 7 else 54, nrm(nn, (-.3, 0, 1))]
        else:
            for y, s in ((a - 1, -1), (b + 1, 1)):                                  # tam chan xich co mep va dinh tan
                for x in range(5, 48):
                    if x % 8 == 5: continue
                    for z in range(8, 13):
                        if any((x, y - s * k, z) in V for k in (1, 2)):
                            add((x, y, z), 89 if z == 12 else 48 if z == 9 and x % 8 in (7, 3) else 18 if x // 8 == 3 and z in (10, 11) else 93, (0, s, .3))
            deck = lambda x, y: K.top(x, y) >= 11
            fx = max(x for x in range(30, 52) if deck(x, a + 3))
            for y in (a + 2, a + 3, b - 3, b - 2):                                  # den truoc
                q = (fx, y, K.top(fx, y))
                if q in W: W[q][0] = 181
            for x in range(8, fx, 4):                                               # dinh tan doc mep than
                for y in (a + 1, b - 1): K.paint(x, y, 47)
            for y0 in (a + 1, b - 3):                                               # hop dung cu tren chan bun
                K.box(12, 18, y0, y0 + 3, 2, 92, 89); K.box(22, 26, y0, y0 + 3, 1, 57, 54)
            for y in range(int(m) - 4, int(m) + 6):                                 # luoi tan nhiet phat sang tim
                for x in range(3, 9):
                    if x % 2: K.paint(x, y, 195 if abs(y - m) < 3.5 else 60)
            for y in (a + 5, b - 5):                                                # ong xa sau
                z0 = 9
                x0 = min((q[0] for q in V if q[1] == y and q[2] in (z0, z0 + 1)), default=0)
                for x in range(x0 - 3, x0):
                    for dy in (-1, 0, 1):
                        for dz in (-1, 0, 1):
                            if abs(dy) + abs(dz) < 2: add((x, y + dy, z0 + dz), 62 if x == x0 - 3 and not (dy or dz) else 54, (-.2, dy, dz + .1))
        save(f'{out}/{f}.vxl', h, t, W); shutil.copy(f'{src}/{f}.hva', out); print(f, len(V0), '->', len(W))
