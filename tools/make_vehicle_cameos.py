#!/usr/bin/env python3
"""Cameo xe tu tranh lon cua tac gia mod (ban 155): tools/cameo_src/xe/<ten>.jpg -> 60x48.
Chay: python3 tools/make_vehicle_cameos.py <thu_muc_ra | -> [ten,ten]      ( - = ghi vao assets/ )
Khung cat, do net, tuong phan do nguoc tu bo 60x48 tac gia gui kem (lech trung binh 4,6 / 255). Them hai viec:
- xe trong TRAI (restamp_cameos.py) quay dau sang trai, de thanh ben khong quay ve mot huong;
- nen cho chay trang: Mental Omega trung vi 2,1% diem chay, 90% cameo duoi 7,1%; troi tuyet nguyen ban toi 27%."""
import glob, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from make_cameos import chu, dai, luu
from restamp_cameos import TRAI, quay

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cameo_src', 'xe')
XE = {'usapc': ('APACHE', 1.12), 'usbdg': ('BULLDOG', 1), 'usbrd': ('BRADLEY', 1.08), 'uslbk': ('LINEBACKER', 1.05), 'ussky': ('SKYHAMMER', 1),
      'svrhn': ('RHINO TANK', 1.03), 'svflt': ('FLAK TRACK', 1), 'svv3': ('V3 LAUNCHER', 1.05), 'svmdv': ('MEDVED APC', 1),
      'usm1': ('M1 ABRAMS', 1.12), 'alcmn': ('CHRONO MINER', 1.06),
      'svkrt': ('KROT REPAIR', 1.04),
      'acmir': ('MIRAGE TANK', 1.2), 'acprs': ('PRISM TANK', 1.06), 'euchr': ('CHRONO TANK', 1.22)}      # ten, do sang (tu usm1 tro di: tranh 5:4 lay ca khung)
TIM = {'usm1', 'alcmn', 'acmir', 'acprs', 'euchr'}                          # tranh son xanh tim, keo ve xanh duong nhu cac xe khac
SAN = {'acprs', 'euchr'}                                                   # tranh goc da quay trai san

def net(a, k=.6):
    g = np.exp(-np.arange(-3, 4) ** 2 / 1.28); g /= g.sum(); b = np.pad(a, ((3, 3), (3, 3), (0, 0)), mode='edge')
    b = sum(g[i] * b[i:i + 48] for i in range(7)); b = sum(g[i] * b[:, i:i + 60] for i in range(7)); return a + k * (a - b)

KROT = [(76, 330), (90, 285), (165, 262), (148, 160), (160, 146), (212, 152), (222, 172), (218, 236), (300, 190), (286, 108), (290, 90), (344, 98), (352, 170), (380, 160), (380, 70), (520, 14), (690, 44), (780, 74), (870, 120), (880, 220), (820, 240),
        (930, 260), (985, 370), (1012, 420), (1015, 500), (1050, 510), (1046, 570), (985, 640), (900, 700), (780, 770), (640, 770), (540, 690), (510, 600), (420, 600), (380, 645), (250, 640), (130, 590), (100, 510), (72, 500), (76, 400)]      # vien xe trong tranh 1080 x 864

def nen_tuyet(im):
    """tranh Krot co troi xanh sam, dat nau: keo rieng phan nen ve troi xam trang va dat tuyet xam nhu ca bo Xo Viet, xe giu nguyen"""
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon(KROT, fill=255); m = np.array(m.filter(ImageFilter.GaussianBlur(5)), np.float32)[..., None] / 255; a = np.array(im, np.float32); g = (a @ (.3, .59, .11))[..., None]
    y = np.linspace(0, 1, im.height)[:, None, None]; troi = np.clip((.40 - y) / .12, 0, 1); b = (g + (a - g) * .22) * (.75 - .1 * troi) + (62 + 58 * troi) * np.array((.98, 1, 1.02)); return Image.fromarray((a * m + b * (1 - m)).clip(0, 255).astype(np.uint8))

def vai(a, tu=205, den=247):
    """nen phan qua sang ma giu mau va van may"""
    m = a.max(-1, keepdims=True); return a * np.where(m > tu, (tu + (den - tu) * (1 - np.exp(-(m - tu) / (den - tu)))) / np.maximum(m, 1e-3), 1)

def ve(u, elite=False):
    ten, s = XE[u]; im = Image.open(f'{SRC}/{u}.jpg').convert('RGB'); im = nen_tuyet(im) if u == 'svkrt' else im; k = im.height / 864; hop = (36 * k, 0, 1116 * k, 864 * k) if im.width / im.height > 1.3 else (0, 0, im.width, im.height)
    a = np.array(im.resize((60, 48), Image.LANCZOS, hop), np.float32); a = vai((net(a) * 1.15 - 10).clip(0, 300) * s)
    if u in TIM: m = np.clip((a[..., 2] - a[..., :2].max(-1) - 25) / 40, 0, 1); a[..., 1] += m * 20
    if u in TIM and u != 'usm1': g = (a @ (.3, .59, .11))[..., None]; a = g + (a - g) * .8                      # tranh goc dam mau hon cac xe canh ben
    if u not in TRAI or u in SAN: a = a[:, ::-1]                                       # quay() lat guong: lat truoc thi thanh giu nguyen huong
    a = quay(a, elite); dai(a); chu(a, ten); return a

if __name__ == '__main__':
    out = sys.argv[1]; nha = {os.path.basename(p): p for p in glob.glob('assets/*/*.pcx')}
    for u in sys.argv[2].split(',') if len(sys.argv) > 2 else XE:
        for e in ('ic', 'el'):
            f = f'{u}{e}.pcx'
            if f not in nha and not (u == 'svkrt' and e == 'ic'): continue                                      # Chrono Miner khong len cap nen khong co ban tinh nhue
            luu(ve(u, e == 'el'), nha[f] if out == '-' else f'{out}/{f}'); print(f)
