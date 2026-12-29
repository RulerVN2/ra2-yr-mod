#!/usr/bin/env python3
"""Doi chu cua cameo ve san: go dai ten va chu cu trong anh 60x48, roi in lai bang font va dai xam chung cua mod.
Chay: python3 tools/restamp_cameos.py <thu_muc_pcx (tim ca thu muc con)> <thu_muc_ra | -> [ten,ten]      ( - = ghi vao assets/ )
Bo anh cua tac gia mod (ban 89) phu dai toi len hang 40-47: diem = PHU[hang][0] * anh goc + PHU[hang][1]; do tu anh nen di kem."""
import glob, os, sys
import numpy as np
from PIL import Image
from make_cameos import UNITS, chu, dai, luu

PHU = {40: (.323, 7.2), 41: (.322, 10.5), 42: (.301, 10.8), 43: (.324, 9.8), 44: (.353, 10.1), 45: (.389, 9.1), 46: (.396, 8.9), 47: (.282, 6.8)}
TEN = {e[2]: e[0] for e in UNITS.values()} | {'svbmb': 'BOMBARDIER', 'euprt': 'PRISM TROOPER'}

# Quay dau xe ve ben trai cho thanh ben do deu tam tap (ban 98): Mental Omega cung nua trai nua phai. Chia xen ke theo thu tu nut cua tung phe.
TRAI = {'yomen', 'yereb', 'pahay', 'svkrt', 'svrhn', 'svv3', 'svkrc', 'svdmt', 'svwhc', 'svmrz', 'usbdg', 'usbrd', 'uslbk', 'usapc', 'usf22', 'acprs', 'euchr'}

def quay(a, elite):
    """lat guong anh da go chu; vach cap tinh nhue ve lai o goc trai tren nhu cu"""
    a = a[:, ::-1].copy()
    if elite:
        for y0 in (3, 6, 9):
            for i in range(-4, 5): k = y0 + (abs(i) + 1) // 2; a[k + 2, 7 + i] = (30, 20, 0); a[k, 7 + i] = (255, 230, 60); a[k + 1, 7 + i] = (255, 200, 0)
    return a

def go_chu(a):
    """tra lai phan anh duoi dai ten; diem nam duoi chu va vien chu thi noi suy tu diem sach gan nhat"""
    a = a.copy(); che = np.zeros(a.shape[:2], bool); trang = np.zeros_like(che); trang[41:46] = a[41:46].min(2) > 200
    for y, x in np.argwhere(trang): che[y - 1:y + 2, max(0, x - 1):x + 2] = True
    che[46:, :2] = che[46:, 58:] = True
    for y, (k, c) in PHU.items(): a[y] = ((a[y] - c) / k).clip(0, 255)
    che[40:47] |= (a[40:47].max(2) <= 0); Y, X = np.mgrid[0:48, 0:60]; sach = ~che & (Y >= 36); sy, sx = np.nonzero(sach)
    for y, x in np.argwhere(che):
        w = 1 / ((sy - y) ** 2 * 1.6 + (sx - x) ** 2) ** 1.5; a[y, x] = (a[sy, sx] * w[:, None]).sum(0) / w.sum()
    return a

def xoa_vet(a, y0=15, y1=18, x0=30, x1=48):
    """Firebrand: vet trang con sot cho xoa lua; noi suy tu hang tren va hang duoi, giu it van cua troi"""
    t, d = a[y0 - 1, x0:x1].copy(), a[y1 + 1, x0:x1].copy(); van = a[y1 + 2:y1 + 3 + y1 - y0, x0:x1] - a[y1 + 2:y1 + 3 + y1 - y0, x0:x1].mean((0, 1))
    for i, y in enumerate(range(y0, y1 + 1)): k = (i + 1) / (y1 - y0 + 2); a[y, x0:x1] = (t * (1 - k) + d * k + van[i] * .25).clip(0, 255)

if __name__ == '__main__':
    src, out = sys.argv[1:3]; chon = sys.argv[3].split(',') if len(sys.argv) > 3 else None; nha = {os.path.basename(p): p for p in glob.glob('assets/*/*.pcx')}; n = 0
    for p in sorted(glob.glob(src + '/**/*.pcx', recursive=True)):
        f = os.path.basename(p).lower(); u = f[:-6]
        if chon and u not in chon: continue
        el = u in TRAI and f[-6:-4] == 'el'                                                        # ban tinh nhue: lay anh thuong roi ve vach, khong lat vach theo
        a = go_chu(np.array(Image.open(p[:-6] + 'ic.pcx' if el else p).convert('RGB'), np.float32))
        if u in TRAI: a = quay(a, el)
        dai(a); u == 'svfbr' and xoa_vet(a); chu(a, TEN[u]); luu(a, nha[f] if out == '-' else f'{out}/{f}'); n += 1
    print(n, 'cameo')
