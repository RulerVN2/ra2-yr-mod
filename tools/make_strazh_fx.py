"""Bieu tuong an mon giap cua Strazh: mui ten xanh la chi xuong nam ben phai muc tieu.
Theo cach cua Mental Omega (hinh tinh nho canh don vi, khong trum len than), tu ve lai. Bang mau dung chung svlqfx.pal.
Kem hai quang sang nho cua tia dot lien tuc: EBSBM o dau nong, EBSBH cho tia cham muc tieu. Moi phat mot quang, song rat ngan vi cu 3 khung hinh lai co phat moi.
Chay: python3 tools/make_strazh_fx.py <thu_muc_ra>     ra ebsad.shp, ebsbm.shp, ebsbh.shp; svova.shp (mui ten chi len cua Tesla Overload, bang mau svtfx.pal) vao assets/soviet;
ebena.shp (mui ten xanh la chi len cua Nuclear Enchantment, svlqfx.pal), ebara.shp (khien nho ben trai cua Armor Reinforcement, svtfx.pal)
"""
import sys
import numpy as np
from make_orbital_fx import shp

W, H, DX, DY = 96, 80, 24, -9                                # khung, do lech so voi tam muc tieu
MAU = {'o': 40, 'a': 26, 'b': 15, 'c': 5}                    # vien den, canh sang, than, canh toi
HINH = ['...ooooo...', '...oabco...', '...oabco...', '...oabco...', 'ooooabcoooo', 'oaabbbbbcco', '.oaabbbcco.', '..oabbbco..', '...oabco...', '....obo....', '.....o.....']

KHIEN = ['.ooooooooo.', 'oaabobbbcco', 'oaabobbbcco', 'oaabobbbcco', 'ooooooooooo', 'oaabobbbcco', 'oaabobbbcco', '.oaabobcco.', '..oabobco..', '...oaoco...', '....ooo....']

def khung(hinh=HINH, mau=MAU, dx=DX):
    f = np.zeros((H, W), np.uint8); a = np.array([[mau.get(c, 0) for c in r] for r in hinh], np.uint8); h, w = a.shape
    y, x = H // 2 + DY - h // 2, W // 2 + dx - w // 2; f[y:y + h, x:x + w] = a; return f

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32

def quang(k, R, N, tua):
    """quang sang: loi trang xanh, ria tan bang diem lam tam, tua lua xoe ngau nhien"""
    n = 2 * R + 5; y, x = np.mgrid[:n, :n] - n // 2; r = np.hypot(x, y); t = np.arctan2(y, x); g = np.random.default_rng(k); P = g.uniform(0, 6.28, 3); out = []
    for i in range(N):
        q = i / N; s = R * (.72 + .28 * np.sin(np.pi * min(1, q * 1.4))) * (1 - .55 * q); w = 1 + tua * sum(np.sin(m * t + P[j] + i * (.5 - j * .4)) for j, m in enumerate((3, 5, 8))) / 2
        v = np.clip(1 - r / (s * w), 0, 1); out.append(np.where(v > .28 * np.tile(BAYER, (n // 4 + 1,) * 2)[:n, :n] + .1 * q, 4 + np.round(np.clip(v * 1.5 * (1 - .45 * q), 0, 1) * 26), 0).astype(np.uint8))
    return out

if __name__ == '__main__':
    o = sys.argv[1]; shp(f'{o}/ebsad.shp', [khung()]); shp(f'{o}/../soviet/svova.shp', [khung(HINH[::-1], {'o': 32, 'a': 29, 'b': 19, 'c': 9})])
    shp(f'{o}/ebena.shp', [khung(HINH[::-1])]); shp(f'{o}/ebara.shp', [khung(KHIEN, {'o': 32, 'a': 29, 'b': 19, 'c': 9}, -DX)]); shp(f'{o}/ebsbm.shp', quang(5, 6, 5, .10)); shp(f'{o}/ebsbh.shp', quang(9, 11, 7, .34))
