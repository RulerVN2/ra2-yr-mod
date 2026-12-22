"""Hieu ung cap cuu cua Combat Medic: hai dau cong nho bay len canh linh, 30 khung = mot vong lap (hai nhip hoi mau).
Chay: python3 tools/make_medic_fx.py <thu_muc_ra>      (chi so mau theo unittem.pal, art can AltPalette=yes)
"""
import sys
import numpy as np
from make_infantry import write_shp

GREEN, DARK, WHITE = 4, 3, 15

def plus(a, x, y, t):
    """t 0..1: hien ra, bay len, mo dan"""
    arm = 1 if t < .12 or t > .8 else 2; pts = {(0, 0)} | {(d * i, 0) for i in range(1, arm + 1) for d in (1, -1)} | {(0, d * i) for i in range(1, arm + 1) for d in (1, -1)}
    if .12 <= t <= .66:
        for i, j in pts: a[y + j + 1, x + i + 1] = DARK                   # bong lech goc, giu ro hinh dau cong
    for i, j in pts: a[y + j, x + i] = GREEN if t < .8 else DARK
    if t < .66: a[y, x] = WHITE

def frame(k):
    a = np.zeros((64, 64), np.uint8)
    for s, x, y in ((0, 42, 19), (9, 22, 16)):
        if 0 <= k - s < 15: t = (k - s) / 14; plus(a, x, y - int(round(10 * t)), t)
    return a

if __name__ == '__main__':
    write_shp(sys.argv[1] + '/uscmfx.shp', [frame(k) for k in range(30)])
