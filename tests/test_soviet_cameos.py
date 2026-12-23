"""Moi cameo cua phe Xo Viet chung mot nen dong tuyet cong nghiep cua tac gia mod: troi xam trang hoi xanh (docs/WORKFLOW.md)."""
import glob, os, unittest
import numpy as np
from PIL import Image
SV = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'soviet')


class SovietCameos(unittest.TestCase):
    def test_pale_grey_sky(self):
        F = sorted(glob.glob(os.path.join(SV, '*ic.pcx'))); self.assertGreaterEqual(len(F), 19)
        for p in F:
            a = np.array(Image.open(p).convert('RGB'), float); self.assertEqual(a.shape, (48, 60, 3)); s = np.concatenate([a[2:14, 3:57].reshape(-1, 3)]); g = s[(s.mean(1) > 165) & (np.ptp(s, axis=1) < 32)]
            # Bombardier (ban 89) phong to, nguoi che bot troi: con 21,6%
            self.assertGreater(len(g) / len(s), .20, (os.path.basename(p), 'troi phai xam trang')); self.assertLess(np.ptp(np.median(g, 0)), 28, os.path.basename(p))

    def test_elite_matches(self):
        for p in glob.glob(os.path.join(SV, '*el.pcx')):
            a, b = (np.array(Image.open(q).convert('RGB'), float) for q in (p, p[:-6] + 'ic.pcx')); self.assertLess(abs(a[:, 16:] - b[:, 16:]).mean(), 4, os.path.basename(p))


if __name__ == '__main__': unittest.main()
