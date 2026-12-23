"""Dung ten lua cua Patriot (alptrm.vxl/.hva): than trang manh, mui do, dai sam, bon canh duoi.
Chay: python3 tools/make_patriot_missile.py <normals.json> <thu_muc_ra>
"""
import json, struct, sys
import numpy as np
from make_f22 import shell
from polish_abrams import load, save

V = 3.0                                                # voxel moi don vi game
def missile():
    X, Y = np.arange(0, 12, 1 / V), np.arange(-6, 7) / V; x, y, z = np.meshgrid(X, Y, Y, indexing='ij'); r = np.hypot(y, z); C = np.zeros(x.shape, np.uint8)
    R = np.interp(x, [0, 2.6, 11.4], [.2, .95, .95]); m = r < R; C[m] = 36; C[m & (x < 2.4)] = 201; C[m & (abs(x - 4.4) < .4)] = 53; C[m & (x > 10.4)] = 57
    C[(np.minimum(abs(y), abs(z)) < .2) & (r < 1.95) & (r >= .9) & (x > 8.2 + .9 * r) & (x < 11.4)] = 46; return C

if __name__ == '__main__':
    nn = np.array(json.load(open(sys.argv[1]))['nn']); out = sys.argv[2]; head, L = load('assets/usa_t1/usbdgtur.vxl'); t0 = L[0][0]; h = open('assets/usa_t1/usbdgtur.hva', 'rb').read()
    C = missile(); vox = shell(C, nn); d = np.array(C.shape); size = d / V; mn = -size / 2; t = t0[:64] + struct.pack('<6f', *mn, *(mn + size)) + bytes([int(q) for q in d]) + t0[91:]
    save(f'{out}/alptrm.vxl', head, [(t, vox)]); open(f'{out}/alptrm.hva', 'wb').write(h[:16] + struct.pack('<2I', 1, 1) + h[24:40] + struct.pack('<12f', 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0)); print('alptrm', len(vox), list(d), size.round(1))
