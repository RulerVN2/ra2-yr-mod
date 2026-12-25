"""Moi cameo cua phe Xo Viet chung mot nen dong tuyet cong nghiep cua tac gia mod: troi xam trang hoi xanh (docs/WORKFLOW.md)."""
import glob, os, unittest
import numpy as np
from PIL import Image
CHIEU = ('svgrd', 'svovd', 'svtdp', 'svtrd', 'svetr')                 # chieu ho tro: moi chieu mot canh rieng, xem test_power_cameos
TAU = ('svmln', 'svakl', 'svtmn')                                        # tau ban 139, 140: tranh bien cua chu mod, nen troi giong thay cho nen tuyet
SV = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'soviet')


class SovietCameos(unittest.TestCase):
    def test_pale_grey_sky(self):
        F = [p for p in sorted(glob.glob(os.path.join(SV, '*ic.pcx'))) if os.path.basename(p)[:5] not in CHIEU + TAU]; self.assertGreaterEqual(len(F), 19)
        for p in F:
            a = np.array(Image.open(p).convert('RGB'), float); self.assertEqual(a.shape, (48, 60, 3)); s = np.concatenate([a[2:14, 3:57].reshape(-1, 3)]); g = s[(s.mean(1) > 165) & (np.ptp(s, axis=1) < 32)]
            # Bombardier (ban 89) phong to, nguoi che bot troi: con 21,6%
            self.assertGreater(len(g) / len(s), .20, (os.path.basename(p), 'troi phai xam trang')); self.assertLess(np.ptp(np.median(g, 0)), 28, os.path.basename(p))

    def test_elite_matches(self):
        for p in glob.glob(os.path.join(SV, '*el.pcx')):
            a, b = (np.array(Image.open(q).convert('RGB'), float) for q in (p, p[:-6] + 'ic.pcx')); self.assertLess(abs(a[:, 16:] - b[:, 16:]).mean(), 4, os.path.basename(p))

    def test_power_cameos(self):
        """cameo chieu ho tro theo cach Mental Omega: net mem nhu tranh (MO trung binh 19), khong hai chieu nao trung canh"""
        G = [np.array(Image.open(p).convert('RGB'), float)[3:34, 3:57] for p in [os.path.join(SV, k + 'ic.pcx') for k in CHIEU] + [os.path.join(SV, '..', 'ebloc', k + 'ic.pcx') for k in ('ebtrn', 'ebrnf', 'ebdrn', 'ebmbt', 'ebenc')] + [os.path.join(SV, '..', 'latin', k + 'ic.pcx') for k in ('lttrn', 'ltftu', 'ltsmk', 'ltamb', 'ltsrg', 'ltwal')] + [os.path.join(SV, '..', 'allied', k + 'ic.pcx') for k in ('usab', 'usvd', 'eucov', 'eucrw', 'eufsh')] + [os.path.join(SV, '..', 'usa_t2', k + 'ic.pcx') for k in ('ussc', 'usmk')]]; T = []
        for a in G: l = a @ (.3, .59, .11); T.append(abs(np.diff(l, axis=1)).mean()); self.assertLess(T[-1], 42); self.assertTrue(60 < l.mean() < 170)
        self.assertLess(np.mean(T), 28)
        for i, a in enumerate(G):
            for b in G[:i]: self.assertGreater(abs(a - b).mean(), 35)


if __name__ == '__main__': unittest.main()
