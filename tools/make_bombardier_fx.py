"""Vu no dan cua Bombardier: svbmh, cung cach dung va bang mau (svafx.pal) voi phao Apocalypse nhung nho hon mot bac, vong bui thap sat dat vi la dan pha cong su.
Chay: python3 tools/make_bombardier_fx.py assets/soviet
"""
import sys
from make_apoc_fx import blast
from make_orbital_fx import shp

if __name__ == '__main__': F = blast(.68, 17, 31, 1.22, 11); shp(sys.argv[1] + '/svbmh.shp', F); print('svbmh', len(F), F[0].shape)
