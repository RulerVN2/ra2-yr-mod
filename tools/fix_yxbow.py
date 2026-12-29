"""Ban 171: chinh sprite Crossbowman cua goi: chan gan den lan vao bong, bong do rong hon bong linh khac trong mod.
Chay mot lan: python3 tools/fix_yxbow.py <yxbow.shp goc> <data.json co 'pal'> <file ra>"""
import json, struct, sys
import numpy as np
from scipy.ndimage import binary_erosion
from make_orbital_fx import shp

def read(p):
    b = open(p, 'rb').read(); _, w, h, n = struct.unpack('<4H', b[:8]); out = []
    for i in range(n):
        x, y, cw, ch = struct.unpack('<4H', b[8 + 24 * i:16 + 24 * i]); fl = b[16 + 24 * i]; q = struct.unpack('<I', b[28 + 24 * i:32 + 24 * i])[0]; f = np.zeros((h, w), np.uint8)
        for r in range(ch if q else 0):
            if fl & 2:
                e = q + struct.unpack('<H', b[q:q + 2])[0]; q += 2; k = 0
                while q < e:
                    c = b[q]; q += 1
                    if c == 0: k += b[q]; q += 1
                    else: f[y + r, x + k] = c; k += 1
            else: f[y + r, x:x + cw] = list(b[q:q + cw]); q += cw
        out.append(f)
    return out

if __name__ == '__main__':
    src, nj, dst = sys.argv[1:4]; pal = np.array(json.load(open(nj))['pal'], float); lum = pal @ [.3, .59, .11]
    ok = np.arange(32, 192); lut = np.arange(256, dtype=np.uint8)
    for c in range(32, 192):
        if lum[c] < 60: lut[c] = ok[(((pal[ok] - (pal[c] * 1.2 + 10))**2) @ [.3, .59, .11]).argmin()]
    out = []
    for f in read(src):
        s = f == 12; g = np.where(s, 0, lut[f]).astype(np.uint8); g[binary_erosion(s) & (g == 0)] = 12; out.append(g)
    shp(dst, out)
