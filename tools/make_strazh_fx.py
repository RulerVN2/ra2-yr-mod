"""Bieu tuong an mon giap cua Strazh: mui ten xanh la chi xuong nam ben phai muc tieu, mot, hai hoac ba mui ten tuy so tang.
Theo cach cua Mental Omega (hinh tinh nho canh don vi, khong trum len than), tu ve lai. Bang mau dung chung svlqfx.pal.
Chay: python3 tools/make_strazh_fx.py <thu_muc_ra>     ra ebsad1.shp, ebsad2.shp, ebsad3.shp
"""
import sys
import numpy as np
from make_orbital_fx import shp

W, H, DX, DY, BUOC = 96, 80, 24, -9, 13                      # khung, do lech so voi tam muc tieu, khoang cach giua hai mui ten
MAU = {'o': 40, 'a': 26, 'b': 15, 'c': 5}                    # vien den, canh sang, than, canh toi
HINH = ['...ooooo...', '...oabco...', '...oabco...', '...oabco...', 'ooooabcoooo', 'oaabbbbbcco', '.oaabbbcco.', '..oabbbco..', '...oabco...', '....obo....', '.....o.....']

def khung(n):
    f = np.zeros((H, W), np.uint8); a = np.array([[MAU.get(c, 0) for c in r] for r in HINH], np.uint8); h, w = a.shape
    for i in range(n):
        y = H // 2 + DY + round((i - (n - 1) / 2) * BUOC) - h // 2; x = W // 2 + DX - w // 2; f[y:y + h, x:x + w][a > 0] = a[a > 0]
    return f

if __name__ == '__main__':
    for n in (1, 2, 3): shp(f'{sys.argv[1]}/ebsad{n}.shp', [khung(n)])
