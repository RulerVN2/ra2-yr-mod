"""Khung khoa muc tieu cua Tachira Fortress: bon cung mong xoay chum lai trong luc sung do tam ban, do han khi da khoa, dung yen den khi loat phao xong.
Nho hon than xe (ngang 52 pixel, 1 net 2 pixel), o giua trong: chi danh dau, khong phu len don vi. Dung chung bang mau usorb.pal (64-126 do cam).
Chay: python3 tools/make_tachira_fx.py assets/pacific
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_orbital_fx import shp, grid
N, KHOA = 20, 17                                                              # 20 khung, tu khung 17 la da khoa (chop qua lai)


def khung():
    W, H = 64, 40; x, y = grid(W, H); r = np.hypot(x, y * 1.75); a = np.arctan2(y * 1.75, x); o = []
    for k in range(N):
        t = min(1, k / (KHOA - 1)); t = t * t * (3 - 2 * t); R = 30 - 9 * t; q = (a - np.pi / 4 - 1.9 * (1 - t) + np.pi / 4) % (np.pi / 2) - np.pi / 4; f = np.zeros((H, W), int); khoa = k >= KHOA
        sang = 126 if khoa and k % 2 else 114 if khoa else 100 + int(12 * t)
        f[(abs(r - R) < 1.7) & (abs(q) < .42)] = sang
        if khoa: f[(abs(q) < .09) & (r > R - 7) & (r <= R - 1.5)] = sang          # da khoa: bon vach ngan chi vao
        o.append(f.astype(np.uint8))
    return o


if __name__ == '__main__': shp(os.path.join(sys.argv[1], 'patclk.shp'), khung())
