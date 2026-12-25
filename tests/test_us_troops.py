"""Ranger, Tank Hunter, Mortarman (tools/make_us_troops.py, docs/USA_TIER1.md): du khung, mau phe, do sang, huong nhin va diem ban."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import numpy as np
import vanilla_grade as G
from veterancy_table import load
A = load(os.path.join(ROOT, 'mod', 'artmod.ini')); F = {u: G.load(os.path.join(ROOT, 'assets', 'usa_t1', u + '.shp')) for u in ('usrngr', 'usthnt', 'usmtr')}; N = dict(usrngr=522, usthnt=522, usmtr=514); J = dict(usrngr=176, usthnt=176, usmtr=256)
body = lambda f: (f > 0) & (f != 12); team = lambda f: (f >= 16) & (f < 32)


class Troops(unittest.TestCase):
    def test_frames(self):
        for u, f in F.items():
            self.assertEqual(len(f), N[u]); h = N[u] // 2; self.assertTrue(all(x.any() for x in f[:8]))
            for i, x in enumerate(f[:h]): self.assertFalse(x[0].any() or x[-1].any() or x[:, 0].any() or x[:, -1].any(), (u, i, 'cham mep o'))
            self.assertFalse((f[J[u]] == 12).any(), 'khung nhay du khong co bong')

    def test_height_and_team_colour(self):
        for u, (lo, hi) in dict(usrngr=(26, 32), usthnt=(28, 34), usmtr=(22, 30)).items():
            t = []
            for i in range(8):
                b = body(F[u][i]); y = np.nonzero(b.any(1))[0]; self.assertTrue(lo <= y[-1] - y[0] + 1 <= hi, (u, i, y[-1] - y[0] + 1)); t.append(team(F[u][i]).sum() / b.sum())
            self.assertTrue(.11 <= np.mean(t) <= .24, (u, np.mean(t))); self.assertGreater(min(t), .06, u)

    def test_facings(self):
        """khung 0 quay len, chay theo chieu nguoc kim dong ho: 2 trai, 6 phai; nong sung phai chi dung phia"""
        for i, s in ((1, -1), (2, -1), (3, -1), (5, 1), (6, 1), (7, 1)):
            f = F['usrngr'][i]; b = body(f); x = np.nonzero(b.any(0))[0]; y = np.nonzero(b.any(1))[0][-1]; c = np.median(np.nonzero(b[y - 6:y + 1])[1]); self.assertGreater((x[-1] - c) - (c - x[0]) if s > 0 else (c - x[0]) - (x[-1] - c), 1, i)

    def test_launcher_length_and_muzzle(self):
        f = body(F['usthnt'][6]); self.assertGreaterEqual(max(np.ptp(np.nonzero(r)[0]) + 1 for r in f if r.any()), 23, 'ong phong')
        self.assertEqual((A['USRNGR']['PrimaryFireFLH'], A['USTHNT']['PrimaryFireFLH'], A['USTHNT']['ElitePrimaryFireFLH']), ('96,10,135', '83,20,140', '83,20,140'))

    def test_walk_moves(self):
        for u, f in F.items():
            for d in range(8): g = f[8 + 6 * d:14 + 6 * d]; self.assertGreater(min(int((g[k] != g[(k + 1) % 6]).sum()) for k in range(6)), 40, (u, d))


if __name__ == '__main__': unittest.main()
