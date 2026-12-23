"""Cameo bo binh (My, Chau Au, Soviet) tu tranh chan dung trong tools/cameo_src, chung khung va kieu chu voi make_hero_cameo.
Chay: python3 tools/make_infantry_cameo.py <thu_muc_ra> [ranger|prism|tanya|volt|...]
"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
from make_hero_cameo import finish

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cameo_src')
#  file tranh: ten tren cameo, tien to file, gamma nang vung toi, do bao hoa, sang troi
UNITS = {'ranger': ('RANGER', 'usrng', .84, 1.10, .40), 'hunter': ('TANK HUNTER', 'usthn', .82, 1.10, .45), 'mortar': ('MORTARMAN', 'usmtr', .84, 1.10, .40), 'medic': ('COMBAT MEDIC', 'uscm', .80, 1.08, .40), 'prism': ('PRISM TROOPER', 'euprt', .84, 1.08, .0), 'peace': ('PEACETROOPER', 'usptr', .62, 1.10, .15),
         'tanya': ('TANYA', 'ustny', .82, 1.12, .0), 'volt': ('VOLT TROOPER', 'svvlt', .80, 1.12, .0), 'flame': ('FLAME TROOPER', 'svflm', .80, 1.12, .0), 'firebrand': ('FIREBRAND', 'svfbr', .78, 1.12, .0)}

def grade(p, gamma, sat, sky):
    a = np.array(Image.open(p).convert('RGB'), float) / 255; H, W, _ = a.shape; y = np.mgrid[0:H, 0:W][0] / H
    l = a @ [.3, .59, .11]; a = a * ((l + 1e-3)**gamma / (l + 1e-3))[..., None]; g = (a @ [.3, .59, .11])[..., None]; a = g + (a - g) * sat
    blue = np.clip((a[..., 2] - a[..., 0] - .03) * 7, 0, 1) * np.clip((.62 - y) * 5, 0, 1) * np.clip((l - .22) * 8, 0, 1)          # chi lam sang phan troi, tach nguoi khoi nen
    m = np.array(Image.fromarray((blue * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(3)), float)[..., None] / 255 * sky
    a = a * (1 - m) + (a * .55 + np.array((.50, .58, .68))) * m; return a.clip(0, 1) * 255

if __name__ == '__main__':
    for f, (name, pcx, *k) in UNITS.items():
        if sys.argv[2:] and f not in sys.argv[2:]: continue
        im = grade(f'{SRC}/{f}.jpg', *k)
        for e in (False, True): finish(im, name, f"{sys.argv[1]}/{pcx}{'el' if e else 'ic'}.pcx", e)
