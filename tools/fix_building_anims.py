"""Lam cho hoat canh gan tren nha (ActiveAnim) hien dung trong game. Hai loi thay o anh chup that cua nguoi dung:
1. Game ve hoat canh cua nha bang bang mau cua NHA, bo qua CustomPalette cua Ares: moi diem anh phai dung bang mau don vi.
2. Than nha co do sau rieng nen che mat phan hoat canh nam tren no: khoet dung vung do khoi than, roi hoat canh mang luon hinh nen.
3. San (BibShape) bien mat o cho co bong cua than: khoet bong khoi vung san (ban 90, Ore Purifier).
Chay: python3 tools/fix_building_anims.py <unit.pal cua game goc> [thu muc bang mau rieng cu]
Chay lai nhieu lan khong doi gi them. Phai chay sau moi lan dung lai hinh nha bang tools/orbital_uplink/build.js.
"""
import glob, os, sys
import numpy as np
from vanilla_grade import load, save

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
NHA = ['gglrtc', 'ggorbt', 'ggarmy', 'ggshld', 'ggpurf', 'ggcwsp', 'ngslab', 'ngscom', 'ngsapb']
RIENG = {'ggshld': 'eushld.pal', 'ggpurf': 'gapurf.pal', 'ggcwsp': 'eucwsp.pal'}

find = lambda n: glob.glob(os.path.join(ROOT, '*', n + '.shp'))[0]
pal = lambda p: np.frombuffer(open(p, 'rb').read(), np.uint8).reshape(256, 3).astype(float) * 255 / 63

# 204-239 trong bang mau goc la hong canh sen (o bo trong); chi bang cua MO moi co dai xanh o do
def bang(cu, moi):
    """so mau cu -> so mau gan nhat trong bang don vi; khong dung mau phe (16-31) va cac o dac biet"""
    ok = np.array([9, 10, *range(32, 204)]); w = np.array([.3, .5, .2]); t = np.zeros(256, np.uint8)
    for i in range(1, 256):
        d = moi[ok] - cu[i]; m = d.mean(1, keepdims=True); t[i] = ok[(((d - m) ** 2) @ w * 1.6 + (d ** 2) @ w).argmin()]
    return t

def khoet(than, anim):
    n = len(anim) // 4                                  # thuong, hu hai, roi bong
    for k in (0, 1):
        A = anim[k * n:(k + 1) * n]; b = than[k].copy(); U = (A > 0).any(0); A[:] = np.where(U & (A == 0), b, A); than[k][U] = 0

def ha_san(than, bib, y0):
    """phan than thap hon hang y0 chuyen sang san (BibShape), vi game cat ngang than o do"""
    for k in (0, 1):
        t = than[k, y0:]; bib[k, y0:] = np.where(t > 0, t, bib[k, y0:]); t[:] = 0

def bo_bong(than, bib):
    """bong cua than (khung 3, 4) khong duoc phu len san: game ve bong truoc va ghi do sau, san ve sau nen bi loai o moi diem co bong"""
    for k in (0, 1): than[len(than) // 2 + k][bib[k] > 0] = 0

def diu_do(than, anim):
    """long tu laser: do bet va choi (6, 200, 201) o phan dung yen thanh do tham, de vien loi noi len"""
    n = len(anim) // 4
    for k in (0, 1):
        A = anim[k * n:(k + 1) * n]; yen = (A == A[:1]).all(0); q = np.isin(A, (6, 200, 201)) & yen; A[q] = 202; than[k][than[k] == 201] = 202

if __name__ == '__main__':
    unit = pal(sys.argv[1]); assert unit[215][1] < 60 < unit[215][0], 'day khong phai bang mau don vi goc (o 204-239 phai la hong canh sen)'
    for n in NHA:
        b, a = load(find(n)), load(find(n + '_a')); assert len(a) % 4 == 0, n
        if n in RIENG and len(sys.argv) > 2 and os.path.exists(p := os.path.join(sys.argv[2], RIENG[n])): a = bang(pal(p), unit)[a]
        khoet(b, a)
        if n == 'gglrtc': diu_do(b, a)
        if n in ('ggpurf', 'ngsapb'): f = load(find(n + 'bb')); ha_san(b, f, b.shape[1] // 2 + 58); bo_bong(b, f); save(find(n + 'bb'), f)
        save(find(n), b); save(find(n + '_a'), a); print(n, a.shape)
