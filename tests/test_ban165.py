"""Ban 165: Boris theo mau moi cua chu mod (nua mat thep, hai cuon Tesla sau lung, sung dien vong dong); so lieu giu nhu ban 163."""
import os, sys, unittest
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy_139 import A, R
from test_ban144 import F


class BorisMoi(unittest.TestCase):
    def test_cameo_tranh(self):
        """hai cameo cung mot tranh, ban tinh nhue chi them vach vang o goc tren trai; khong dung cameo goc cua game"""
        a, b = (np.array(Image.open(F('soviet', A['SVBOR'][k])).convert('RGB'), int) for k in ('CameoPCX', 'AltCameoPCX')); d = abs(a - b).sum(2) > 60; self.assertGreater(d[:20, :25].mean(), .1); self.assertLess(d[22:].mean(), .02)

    def test_diem_ban(self):
        """sung cam hai tay truoc nguc: dau nong gan truc giua, moi vu khi mot diem"""
        v = {A['SVBOR'][k] for k in ('PrimaryFireFLH', 'ElitePrimaryFireFLH', 'SecondaryFireFLH', 'EliteSecondaryFireFLH')}; self.assertEqual(len(v), 1); f, l, h = map(int, v.pop().split(',')); self.assertTrue(100 <= f <= 130 and abs(l) <= 12 and 140 <= h <= 180)

    def test_giu_so_lieu(self): self.assertEqual((R['BORIS']['Cost'], R['BORIS']['Strength'], R['SVBorisBolt']['Damage'], R['SVBorisBolt']['ROF']), ('1500', '520', '52', '30'))


if __name__ == '__main__': unittest.main()
