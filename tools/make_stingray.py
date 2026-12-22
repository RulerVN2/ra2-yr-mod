"""Dung Stingray Tank (Yuri, Tier 1): VXL + HVA. Thiet ke goc cua mod.
Chay: python3 tools/make_stingray.py <vxl_mau> <normals.json> <thu_muc_ra>
- vxl_mau: mot file VXL bat ky, chi de lay phan dau va bang mau.
- normals.json: {"nn": [[x,y,z], ...244]} bang phap tuyen loai 4.
"""
import json, math, struct, sys
import numpy as np

N = 80                      # luoi: x -40..39, y -40..39, z 0..39
gx, gy, gz = np.meshgrid(np.arange(N) - 39.5, np.arange(N) - 39.5, np.arange(40) + .5, indexing='ij')
ay = np.abs(gy)

def lerp(x, pts):
    a, b = zip(*sorted(pts)); return np.interp(x, a, b)

def capsule_x(x0, x1, y, z, r):
    dx = np.clip(gx, x0, x1) - gx
    return dx**2 * 4 + (ay - y)**2 + (gz - z)**2 <= r * r

def cyl_y(x, z, r, y0, y1):
    return ((gx - x)**2 + (gz - z)**2 <= r * r) & (ay >= y0) & (ay <= y1)

def hull():
    c = np.zeros(gx.shape, int); parts = []
    def put(m, col): c[m] = col; parts.append(m)
    # gam xe
    put((ay < 11) & (gz > 2.5) & (gz < 10) & (gx > -24 + (10 - gz) * .5) & (gx < 24 - (10 - gz) * .7), 58)
    # cum xich: vien thuoc dep
    tx = np.clip(gx, -19, 17) - gx
    pod = (tx**2 + ((gz - 5.2) * 1.02)**2 <= 5.2**2) & (ay > 10.5) & (ay < 18)
    put(pod, 59)
    put(pod & (tx**2 + (gz - 5.2)**2 > 4.1**2) & (np.floor((gx + 40) / 2) % 2 == 0), 55)
    for i, x in enumerate((-18, -9, 0, 9, 17)):       # banh xe
        r = 3.3 if i in (0, 4) else 2.9
        put(cyl_y(x, 4.9, r, 17, 18.6), 52)
        put(cyl_y(x, 4.9, r - 1.2, 17, 19.1), 57)
        put(cyl_y(x, 4.9, .8, 17, 19.6), 47)
    # vo giap hinh ca duoi
    w = lerp(gx, [(-27, 9), (-22, 14), (-12, 19), (0, 21.5), (7, 20.5), (15, 15.5), (22, 9.5), (27, 5.5)])
    u = np.clip(ay / w, 0, 1)
    crown = lerp(gx, [(-27, 11.5), (-20, 14.5), (-8, 16.5), (4, 16.5), (14, 14.5), (27, 10.5)])
    top = 9.6 + (crown - 9.6) * (1 - u**2.4)
    bot = 8.6 - 0.8 * (1 - u)
    shell = (ay <= w) & (gx > -27) & (gx < 27) & (gz <= top) & (gz >= bot)
    put(shell, 91)
    put(shell & (u < .42) & (gz > 10), 89)
    put(shell & (gx < -12) & (gz > 10), 92)
    rim = shell & (w - ay < 1.6)
    put(rim, 68)
    # hai thuy truoc mui
    lob = ((gx - 27) / 6)**2 + ((ay - 6.2 + (gx - 24) * .12) / 1.9)**2 + ((gz - 9.6) / 1.9)**2 <= 1
    put(lob, 90); put(lob & (gx > 30.4), 67)
    # khe tam giap doc theo canh
    surf = shell & (gz > top - 1.15)
    for k in (.42, .72):
        put(surf & (np.abs(ay - w * k) < .5) & (gx > -21) & (gx < 15), 94)
    put(surf & (np.abs(gx - 13) < .5) & (u < .72), 94)
    # vach mau doi tren canh, cat cheo ve sau
    s = gx + ay * .55
    put(surf & (s > 3) & (s < 7.6) & (u > .47) & (u < .9), 18)
    put(surf & (s > -.6) & (s < .8) & (u > .47) & (u < .9), 22)
    put(surf & (ay < 1.6) & (gx > 15) & (gx < 24), 19)
    # luoi tan nhiet va ong xa phia sau
    put(surf & (ay < 6) & (gx < -15) & (gx > -23), 58)
    put(surf & (ay < 6) & (gx < -15) & (gx > -23) & (np.floor(gx) % 2 == 0), 53)
    ex = capsule_x(-29, -24, 7.5, 11, 1.7)
    put(ex, 54); put(ex & (gx < -28.4), 61)
    # den truoc
    put(((gx - 24.6)**2 + (ay - 2.6)**2 * .8 + (gz - 10.6)**2 <= .9), 180)
    return np.logical_or.reduce(parts), c

def turret():
    c = np.zeros(gx.shape, int); parts = []
    def put(m, col): c[m] = col; parts.append(m)
    x0 = -3.0
    put((gx - x0)**2 + gy**2 <= 7.6**2, 0); parts.pop()
    ring = ((gx - x0)**2 + gy**2 <= 8.2**2) & (gz > 15) & (gz < 17.2)
    put(ring, 59)
    # than thap giot nuoc
    t = np.clip((gx + 15) / 25.5, 0, 1)
    prof = np.where((t > 0) & (t < 1), 9.6 * np.sqrt(np.clip(t, 0, 1)) * np.sqrt(np.clip(1 - t**2.6, 0, 1)) * 1.12, 0)
    h = np.where(prof > 0, 7.4 * np.sqrt(np.clip(prof / 9.4, 0, 1)), 0)
    k = np.clip(ay / np.maximum(prof, .01), 0, 1)
    ttop = 16.4 + h * np.sqrt(np.clip(1 - k**2.3, 0, 1))
    body = (ay <= prof) & (gz > 16.2) & (gz <= ttop)
    put(body, 89)
    put(body & (gz < 17.6), 93)
    skin = body & (gz > ttop - 1.2)
    put(skin & (np.abs(ay - prof * .55) < .5) & (gx > -11) & (gx < 5), 94)
    put(body & (gx > -9.5) & (gx < -5.5) & (k > .6), 18)
    put(body & (gx > -4.6) & (gx < -3.4) & (k > .6), 22)
    # cua nap va kinh ngam
    hat = ((gx + 4)**2 + (gy)**2 <= 3.1**2) & (gz > 22) & (gz < 25)
    put(hat, 91); put(hat & ((gx + 4)**2 + gy**2 <= 1.7**2), 60)
    # mat cam bien
    put(((gx - 6.4)**2 + (ay - 5)**2 + (gz - 20.2)**2 <= 1.3**2), 181)
    # khien phao, nong, loa
    put(((gx - 9) / 3.4)**2 + (gy / 3.4)**2 + ((gz - 19.4) / 2.9)**2 <= 1, 53)
    def tube(a, b, r): return (gx > a) & (gx < b) & (gy**2 + (gz - 19.5)**2 <= r * r)
    put(tube(9, 34, 1.55), 50)
    put(tube(14, 20, 2.3), 90); put(tube(14, 15, 2.3), 68); put(tube(19, 20, 2.3), 68)
    put(tube(31, 36, 2.3), 54); put(tube(32.9, 34.1, 2.3), 60); put(tube(35, 36, 1.2), 62)
    # duoi ang-ten cong len
    arc = 19.5 + ((-gx - 13).clip(0) ** 1.6) * .11
    tail = (gx < -12) & (gx > -28) & (gy**2 + (gz - arc)**2 <= np.where(gx > -20, 1.5, 1.1)**2)
    put(tail, 90); put(tail & (np.floor(-gx) % 4 == 0), 68)
    zt = 19.5 + 15**1.6 * .11
    put((gx + 28)**2 + gy**2 + (gz - zt)**2 <= 1.3**2, 181)
    return np.logical_or.reduce(parts), c

def tracks():
    c = np.zeros(gx.shape, int)
    m = (gz < 1) & (ay > 11) & (ay < 17.6) & (gx > -20) & (gx < 18) & (np.floor(gx + 40) % 4 < 2)
    c[m] = 57
    return m, c

def blur(a):
    k = np.array([1, 3, 4, 3, 1.]); k /= k.sum()
    for ax in range(3): a = np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), ax, a)
    return a

def limb(m, c, nn, flat=False):
    p = np.pad(m, 1)
    inner = p[2:, 1:-1, 1:-1] & p[:-2, 1:-1, 1:-1] & p[1:-1, 2:, 1:-1] & p[1:-1, :-2, 1:-1] & p[1:-1, 1:-1, 2:] & p[1:-1, 1:-1, :-2]
    sh = m & ~inner
    g = np.stack(np.gradient(-blur(np.pad(m, 4).astype(float))), -1)[4:-4, 4:-4, 4:-4]
    out = []
    for i, j, k in np.argwhere(sh):
        v = np.array([0, 0, -1.]) if flat else g[i, j, k]
        L = np.linalg.norm(v); v = v / L if L > 1e-6 else np.array([0, 0, 1.])
        out.append((i, j, k, int(c[i, j, k]), int(np.argmax(nn @ v))))
    return out

def write_vxl(path, sample, limbs):
    head = open(sample, 'rb').read(802)
    body = b''; tails = b''; names = b''
    for n, (name, vox) in enumerate(limbs):
        a = np.array(vox); lo = a[:, :3].min(0); hi = a[:, :3].max(0) + 1
        xs, ys, zs = (hi - lo).tolist(); cols = {}
        for x, y, z, col, nr in vox: cols.setdefault((y - lo[1]) * xs + x - lo[0], []).append((z - lo[2], col, nr))
        st, en, data = [], [], bytearray()
        for q in range(xs * ys):
            r = sorted(cols.get(q, []))
            if not r: st.append(-1); en.append(-1); continue
            st.append(len(data)); z = 0; i = 0
            while i < len(r):
                j = i
                while j + 1 < len(r) and r[j + 1][0] == r[j][0] + 1: j += 1
                cnt = j - i + 1
                data += bytes([r[i][0] - z, cnt]) + b''.join(bytes([v[1], v[2]]) for v in r[i:j + 1]) + bytes([cnt])
                z = r[j][0] + 1; i = j + 1
            if z < zs: data += bytes([zs - z, 0, 0])
            en.append(len(data) - 1)
        o = len(body); sz = 4 * xs * ys
        body += struct.pack('<%di' % len(st), *st) + struct.pack('<%di' % len(en), *en) + bytes(data)
        mn = [lo[0] - 40, lo[1] - 40, lo[2]]; mx = [hi[0] - 40, hi[1] - 40, hi[2]]
        tails += struct.pack('<3If12f6f4B', o, o + sz, o + 2 * sz, 1 / 12, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, *map(float, mn + mx), xs, ys, zs, 4)
        names += name.encode().ljust(16, b'\0') + struct.pack('<3I', n, 1, 0)
    h = bytearray(head); h[20:32] = struct.pack('<3I', len(limbs), len(limbs), len(body))
    open(path, 'wb').write(bytes(h) + names + body + tails)

def write_hva(path, names, frames):
    b = path.split('/')[-1].encode()[:15].ljust(16, b'\0') + struct.pack('<2I', len(frames), len(names))
    b += b''.join(n.encode().ljust(16, b'\0') for n in names)
    for f in frames:
        for tx in f: b += struct.pack('<12f', 1, 0, 0, tx, 0, 1, 0, 0, 0, 0, 1, 0)
    open(path, 'wb').write(b)

if __name__ == '__main__':
    sample, nj, out = sys.argv[1:4]
    nn = np.array(json.load(open(nj))['nn'])
    H, K, U = limb(*hull(), nn), limb(*tracks(), nn, True), limb(*turret(), nn)
    write_vxl(out + '/yustry.vxl', sample, [('Hull', H), ('Tracks', K)])
    write_vxl(out + '/yustrytur.vxl', sample, [('Turret', U)])
    # xich: chu ky 4 voxel / 8 khung; don vi dich chuyen la 1/12 voxel
    write_hva(out + '/yustry.hva', ['Hull', 'Tracks'], [(0, 21 - 6 * i) for i in range(8)])
    write_hva(out + '/yustrytur.hva', ['Turret'], [(0,)])
    print('voxel: than %d, xich %d, thap %d, tong %d' % (len(H), len(K), len(U), len(H) + len(K) + len(U)))
