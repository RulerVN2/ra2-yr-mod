"""Ban 154: Ranger va Tank Hunter ha sung nhu GI va Guardian GI cua Mental Omega; hinh rieng, vong che dung yen khi linh xoay."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import numpy as np
import vanilla_grade as G
from veterancy_table import load
R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); LINH = dict(USRNGR='USM4', USTHNT='USAT')
F = {u: G.load(os.path.join(ROOT, 'assets', 'usa_t1', u.lower() + '.shp')) for u in LINH}
body = lambda f: (f > 0) & (f != 12); n = lambda w, k: float(R[w][k]); dps = lambda w: n(w, 'Damage') / n(w, 'ROF')


class Deploy(unittest.TestCase):
    def test_keys(self):
        for u, w in LINH.items():
            d = R[u]; self.assertEqual((d['Deployer'], d['DeployFire'], d['Secondary'], d['EliteSecondary']), ('yes', 'yes', w + 'Dep', w + 'DepE'), u)
            self.assertIn('SecondaryFireFLH', A[u]); self.assertLess(int(A[u]['SecondaryFireFLH'].split(',')[2]), int(A[u]['PrimaryFireFLH'].split(',')[2]), 'quy thi nong sung thap hon')
        self.assertEqual(R['USTHNT']['DeployedCrushable'], 'no')

    def test_gain_is_modest(self):
        """manh hon luc dung tu 8 den 20% (GI cua MO tang 67%), vi hai linh nay dung ban da manh san; Tank Hunter khong them tam vi 7 o da xa hon phao xe tang"""
        for w, x in (('USM4', .5), ('USAT', 0)):
            for e in ('', 'E'):
                a, b = w + e, w + 'Dep' + e; self.assertTrue(1.08 <= dps(b) / dps(a) <= 1.2, (b, dps(b) / dps(a))); self.assertEqual(n(b, 'Range') - n(a, 'Range'), x, b)

    def test_ring_stays_and_soldier_turns(self):
        s = A['UST1Seq']; a = int(s['Deployed'].split(',')[0])
        for u, f in F.items():
            g = f[a:a + 8]; duoi = [x[33:38] for x in g]                      # may dong duoi cung chi co vong che
            for x in duoi[1:]: self.assertGreater((body(x) == body(duoi[0])).mean(), .95, u)
            for i in range(8): self.assertGreater((g[i][:28] != g[(i + 1) % 8][:28]).sum(), 40, (u, i))
            for x in g:
                y, z = np.nonzero(body(x)); self.assertTrue(20 <= np.ptp(z) + 1 <= 30 and 22 <= np.ptp(y) + 1 <= 31, (u, np.ptp(z) + 1, np.ptp(y) + 1))

    def test_flash_on_the_firing_frame(self):
        a = int(A['UST1Seq']['DeployedFire'].split(',')[0])
        for u, f in F.items():
            self.assertEqual(A[u]['FireUp'], '2')
            for d in range(8): self.assertTrue((f[a + 6 * d + 2] != f[a + 6 * d + 1]).any(), (u, d))


if __name__ == '__main__': unittest.main()
