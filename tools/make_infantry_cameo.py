"""Cameo bo binh (My, Chau Au, Soviet) tu tranh chan dung trong tools/cameo_src, chung khung va kieu chu voi make_hero_cameo.
Chay: python3 tools/make_infantry_cameo.py <thu_muc_ra> [ranger|prism|tanya|volt|...]
"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
from make_hero_cameo import finish

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cameo_src')
#  file tranh: ten tren cameo, tien to file, gamma nang vung toi, do bao hoa, sang troi
UNITS = {'ranger': ('RANGER', 'usrng', .84, 1.10, .40), 'hunter': ('TANK HUNTER', 'usthn', .76, 1.14, .0), 'mortar': ('MORTARMAN', 'usmtr', .84, 1.10, .40), 'medic': ('COMBAT MEDIC', 'uscm', .80, 1.08, .40), 'prism': ('PRISM TROOPER', 'euprt', .84, 1.08, .0), 'peace': ('PEACETROOPER', 'usptr', .62, 1.10, .15),
         'tanya': ('TANYA', 'ustny', .82, 1.12, .0), 'volt': ('VOLT TROOPER', 'svvlt', .80, 1.12, .0), 'flame': ('FLAME TROOPER', 'svflm', .80, 1.12, .0), 'firebrand': ('FIREBRAND', 'svfbr', .78, 1.12, .0), 'liquidator': ('LIQUIDATOR', 'svliq', .80, 1.12, .0),
         'spetsnaz': ('SPETSNAZ', 'svspz', .80, 1.12, .85), 'breacher': ('BREACHER', 'ebrsg', .82, 1.12, .0), 'sas': ('SAS', 'eusas', .80, 1.12, .0), 'ashigaru': ('ASHIGARU', 'pafag', .80, 1.12, .0), 'samurai': ('SAMURAI', 'pasam', .82, 1.12, .0), 'valen': ('CMDR VALEN', 'euval', .92, 1.10, .0), 'yukino': ('YUKINO', 'payuk', .96, 1.10, .0), 'atomgrad': ('ATOMGRAD', 'ebatg', .74, 1.16, .0), 'caldera': ('CALDERA', 'ltcld', .74, 1.16, .0), 'bulwark': ('BULWARK', 'eublw', .74, 1.16, .0),
         'hwarang': ('HWARANG', 'pagrn', .84, 1.14, .0), 'bombardier': ('BOMBARDIER', 'svbmb', .84, 1.12, .0), 'yxbow': ('CROSSBOWMAN', 'yxbow', .80, 1.10, .0), 'camaleon': ('CAMALEON', 'ltcml', 1.0, 1.0, .0),
         'thunderbird': ('THUNDERBIRD', 'usthb', .90, 1.06, .0), 'raptor': ('F-22 RAPTOR', 'usf22', 1.15, .92, .0), 'lasertech': ('LASER TECH', 'uslrt', 1.30, 1.10, .0), 'dropcontrol': ('DROP CONTROL', 'gafdc', 1.12, .94, .0),
         'purifier': ('ORE PURIFIER', 'alpur', 1.08, 1.06, .0), 'stingray': ('STINGRAY', 'yustr', 1.12, 1.16, .0),
         'svarog': ('SVAROG', 'ebsvg', .66, 1.22, .0), 'apoc': ('APOCALYPSE', 'svapx', .66, 1.20, .0), 'teslacannon': ('TESLA CANNON', 'svtcn', .86, 1.26, .0), 'irongarra': ('IRON GARRA', 'ltmst', .68, 1.14, .0),
         'jaguar': ('JAGUAR', 'ltjag', .74, 1.18, .0), 'bogatyr': ('BOGATYR', 'ebbgt', .92, 1.30, .0),
         'destroyer': ('DESTROYER', 'aldes', .98, .84, .0), 'carrier': ('CARRIER', 'alcvn', 1.0, .94, .0), 'dobo': ('TRANSPORT', 'allct', .76, 1.16, .0),
         'lancer': ('LANCER', 'eulnc', .72, 1.16, .0), 'halberd': ('HALBERD', 'eubst', .74, 1.16, .0), 'mizuchi': ('MIZUCHI', 'pamiz', .74, 1.14, .0), 'tengu': ('TENGU', 'patng', .74, 1.16, .0), 'arashi': ('ARASHI', 'pazep', .72, 1.16, .0), 'fortress': ('FORTRESS', 'pabfr', .72, 1.18, .0), 'estoc': ('ESTOC', 'euest', .66, 1.18, .0), 'aegis': ('AEGIS AI', 'usait', .70, 1.16, .0), 'tachira': ('TACHIRA', 'patcf', .90, 1.24, .0), 'fubuki': ('FUBUKI', 'pafbk', .78, 1.12, .0)}                    # xe, cung lam tu tranh cua chu mod; tranh Apocalypse lat ngang cho xe quay phai
SNOW = {'volt': 61, 'flame': 62, 'firebrand': 63, 'irongarra': 64, 'jaguar': 65, 'bogatyr': 66, 'caldera': 67}                    # tranh nen toi: tach nguoi bang <ten>_mask.png roi dat len nen chung cua phe Xo Viet (make_cameos.tundra)
# tranh ban 149: khung cat (trai, tren, rong theo phan tram be ngang tranh; cao = rong * .8). Cat sao cho chu the nam tren dai ten; phan thieu o day keo dai bang guong
KHUNG = {'thunderbird': (6, 0, 94), 'raptor': (3, 0, 95), 'lasertech': (14, 0, 72), 'dropcontrol': (2, 0, 96), 'stingray': (0, 4, 98), 'carrier': (0, 2, 98), 'destroyer': (3, 0, 96), 'purifier': (6, 4, 92), 'camaleon': (17, 1, 76)}
def cat(im, x, y, w):
    k = im.width / 100; a = np.pad(np.asarray(im), ((0, im.height // 3), (0, 0), (0, 0)), mode='reflect'); return Image.fromarray(a[int(y * k):int((y + w * .8) * k), int(x * k):int((x + w) * k)]).resize((960, 768), Image.LANCZOS)
def vai(a, tu=.80, den=.965):
    """nen phan qua sang (cameo Mental Omega chi vai phan tram diem chay trang), giu mau"""
    m = a.max(-1, keepdims=True); return a * np.where(m > tu, (tu + (den - tu) * (1 - np.exp(-(m - tu) / (den - tu)))) / np.maximum(m, 1e-3), 1)

GREY = dict(band=(74, 76, 82), dark=.66)                              # dai ten xam chung cua moi cameo (ban 89)

def grade(p, gamma, sat, sky):
    n = os.path.basename(p)[:-4]; im = Image.open(p).convert('RGB'); a = np.array(cat(im, *KHUNG[n]) if n in KHUNG else im, float) / 255; H, W, _ = a.shape; y = np.mgrid[0:H, 0:W][0] / H
    l = a @ [.3, .59, .11]; a = a * ((l + 1e-3)**gamma / (l + 1e-3))[..., None]; g = (a @ [.3, .59, .11])[..., None]; a = g + (a - g) * sat; a = vai(a) if n in KHUNG else a
    blue = np.clip((a[..., 2] - a[..., 0] - .03) * 7, 0, 1) * np.clip((.62 - y) * 5, 0, 1) * np.clip((l - .22) * 8, 0, 1)          # chi lam sang phan troi, tach nguoi khoi nen
    m = np.array(Image.fromarray((blue * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(3)), float)[..., None] / 255 * sky
    a = a * (1 - m) + (a * .55 + np.array((.50, .58, .68))) * m; return a.clip(0, 1) * 255

def portrait(f):
    im = grade(f'{SRC}/{f}.jpg', *UNITS[f][2:])
    if f == 'apoc':                                                   # troi va tuyet xam nhat nhu ca bo; cuon Tesla xanh dam thi giu
        H, W, _ = im.shape; y = np.mgrid[0:H, 0:W][0] / H; loc = lambda m, r: np.array(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(r)), float)[..., None] / 255
        g = (im @ [.3, .59, .11])[..., None]; d = (im[..., 2] - im[..., 0]) / np.maximum(g[..., 0], 40); m = loc(np.clip(d * 14 - .6, 0, 1) * np.clip((.62 - d) * 6, 0, 1), 1.2); im = im * (1 - .72 * m) + g * .72 * m
        t = m * np.clip((.5 - y) * 6, 0, 1)[..., None] * .62; im = im * (1 - t) + (im * .55 + np.array((118, 122, 130))) * t
    if f == 'liquidator':                                             # tranh da co nen tuyet: chi khu anh xanh cua troi cho cung tong xam voi ca bo
        g = (im @ [.3, .59, .11])[..., None]; k = (np.clip((im[..., 2] - im[..., 0]) / 14, 0, 1) * np.clip((im[..., 2] - im[..., 1] + 10) / 12, 0, 1) * np.clip((g[..., 0] - 90) / 50, 0, 1))[..., None]; im = im * (1 - .85 * k) + g * .85 * k
    if f == 'spetsnaz':                                               # troi dong cua tranh: nang len xam trang va khu xanh cho cung bo, chi phan phia tren vai
        g = (im @ [.3, .59, .11])[..., None]; y = np.mgrid[0:im.shape[0], 0:im.shape[1]][0][..., None] / im.shape[0]; k = np.clip((im[..., 2:] - im[..., :1] - 4) / 10, 0, 1) * np.clip((g - 95) / 45, 0, 1) * np.clip((.6 - y) * 6, 0, 1); im = im * (1 - k) + (g * .3 + im * .2 + 104) * k
    if f in SNOW:
        from make_cameos import tundra
        h, w, _ = im.shape; m = np.array(Image.open(f'{SRC}/{f}_mask.png').convert('L').resize((w, h), Image.BICUBIC), float)[..., None] / 255; bg = np.array(Image.fromarray(tundra(SNOW[f], 25).astype(np.uint8)).resize((w, h), Image.LANCZOS), float)
        sh = np.array(Image.fromarray((m[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)), float)[..., None] / 255; im = im * m + bg * (1 - .38 * sh) * (1 - m)       # vien toi mong de nguoi noi len nen sang
    return im

if __name__ == '__main__':
    for f, (name, pcx, *k) in UNITS.items():
        if sys.argv[2:] and f not in sys.argv[2:]: continue
        im = portrait(f)
        for e in (False, True): finish(im, name, f"{sys.argv[1]}/{pcx}{'el' if e else 'ic'}.pcx", e, **GREY)
