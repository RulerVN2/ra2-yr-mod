"""Tachira Fortress (Pacific Coalition, cap 4): dua model voxel cua tac gia mod ve co va mau cua mod, khong doi dang.
  thu nho con TL (goc dai 150, Centurion Siege Crawler cua Mental Omega 107, Battle Fortress cua mod 86)
  mep duoi giap hong: ho hang banh ti lan va mep xich toi, de xe doc ra la xe xich; tam giap hong gon lai, ba den xanh ngan thay cho dai den dai
Sau do chay tools/blender/to_khoi.py de to lai khoi. Chay: python3 tools/fit_tachira.py <thu muc co patcf.vxl, patcftur.vxl> <thu muc ra>
"""
import os, struct, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polish_abrams import load, save
TL = .79
LECH = -38                                                                   # TurretOffset: -48 cua goi goc nhan TL
FL = {'phao': (541, 0, 377), 'cam': (407, 16, 148), 'linh truoc': (91, 238, 204), 'linh sau': (-103, 238, 204)}
F = lambda n: [round(v * TL) for v in FL[n]]


def doi(n, t, V):
    a, b, d = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])), np.array(list(t[88:91])); K = np.array(list(V)); p = a + (K + .5) * (b - a) / d; c = np.array([v[0] for v in V.values()]); r = [v[1] for v in V.values()]
    x, y, z = p.T
    if n == 'patcf':
        h = abs(y) > 41.5                                                    # mat ngoai giap hong
        q = h & (z < 8.8); c[q] = 60; c[q & (z > 7.8)] = 58; k = np.mod(x + 200, 10.4) - 5.2; e = np.hypot(k, z - 3.9); w = q & (abs(x) < 47); c[w & (e < 3.9)] = 57; c[w & (e < 3)] = 55; c[w & (e < 1.5)] = 59; c[q & (z < .6)] = np.where(np.mod(x + 200, 3) < 1.4, 61, 57)[q & (z < .6)]
        s = h & (z >= 8.8) & (z < 23) & (abs(x) < 52); k = np.mod(x + 43.75, 17.5); o = np.floor((x + 43.75) / 17.5)      # tam giap hong: nam tam lien nhau, khe toi, ba den ngan thay cho dai den dai va vach mau phe vun
        c[s] = 94; c[s & (z > 19.4)] = 92; c[s & (k < 1.1)] = 60; c[s & (abs(z - 19.4) < .6)] = 58; c[s & (abs(k - 9.3) < 4.4) & (abs(z - 14.4) < 1.5) & (np.mod(o, 2) == 0)] = 2
    u = bytearray(t); u[64:88] = struct.pack('<6f', *(a * TL), *(b * TL)); return bytes(u), {tuple(int(i) for i in q): (int(m), j) for q, m, j in zip(K, c, r)}


if __name__ == '__main__':
    i, o = sys.argv[1:3]; os.makedirs(o, exist_ok=True)
    for n in ('patcf', 'patcftur'):
        H, L = load(os.path.join(i, n + '.vxl')); save(os.path.join(o, n + '.vxl'), H, [doi(n, *s) for s in L]); open(os.path.join(o, n + '.hva'), 'wb').write(open(os.path.join(i, n + '.hva'), 'rb').read())
    for n in FL: print('  FLH', n, F(n))
