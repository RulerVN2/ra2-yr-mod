"""Bieu tuong an mon giap cua Strazh: mui ten xanh la chi xuong nam ben phai muc tieu.
Theo cach cua Mental Omega (hinh tinh nho canh don vi, khong trum len than), tu ve lai. Bang mau dung chung svlqfx.pal.
Chay: python3 tools/make_strazh_fx.py <thu_muc_ra>     ra ebsad.shp
"""
import sys
import numpy as np
from make_orbital_fx import shp

W, H, DX, DY = 96, 80, 24, -9                                # khung, do lech so voi tam muc tieu
MAU = {'o': 40, 'a': 26, 'b': 15, 'c': 5}                    # vien den, canh sang, than, canh toi
HINH = ['...ooooo...', '...oabco...', '...oabco...', '...oabco...', 'ooooabcoooo', 'oaabbbbbcco', '.oaabbbcco.', '..oabbbco..', '...oabco...', '....obo....', '.....o.....']

def khung():
    f = np.zeros((H, W), np.uint8); a = np.array([[MAU.get(c, 0) for c in r] for r in HINH], np.uint8); h, w = a.shape
    y, x = H // 2 + DY - h // 2, W // 2 + DX - w // 2; f[y:y + h, x:x + w] = a; return f

if __name__ == '__main__': shp(f'{sys.argv[1]}/ebsad.shp', [khung()])
