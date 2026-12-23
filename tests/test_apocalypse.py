"""Apocalypse (APOC): suc manh nhu ban goc, diem ban khop hai nong va ong ten lua, bua liem khong bi soi guong."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl
import make_apocalypse as M

R, A, W = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini')); SV = os.path.join(ROOT, 'assets', 'soviet'); U, P = R['APOC'], A['SVAPX']
def points(n): t, V = vxl(os.path.join(SV, n))[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); return mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91])), np.array([v[0] for v in V.values()])


class Apocalypse(unittest.TestCase):
    def test_strength_is_unchanged(self):
        self.assertFalse({'Strength', 'Cost', 'Speed', 'Armor', 'Weight', 'Primary', 'ElitePrimary', 'Secondary', 'Owner'} & set(U))
        for w in ('120mmx', '120mmxE'): self.assertFalse({'Damage', 'ROF', 'Range', 'Burst', 'Warhead'} & set(R[w])); self.assertEqual(R[w]['ExtraWarheads'], 'SVRhinoHitWH'); self.assertIn(R[w]['Report'], W)
        self.assertIn(U['MoveSound'], W)

    def test_files(self):
        for f in ('svapx.vxl', 'svapx.hva', 'svapxtur.vxl', 'svapxtur.hva', P['CameoPCX'], P['AltCameoPCX']): self.assertTrue(os.path.isfile(os.path.join(SV, f)), f)
        for q in U['DestroyAnim'].split(','): self.assertIn(q, A); self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'die', q.lower() + '.shp')))

    def test_muzzles(self):
        q, _ = points('svapxtur.vxl'); tip = q[q[:, 0] > M.GF - 3]
        for s in (1, -1): b = tip[tip[:, 1] * s > 0]; self.assertTrue(np.allclose((b.min(0) + b.max(0))[1:] / 2, (s * M.GY, M.GZ), atol=.6))
        self.assertAlmostEqual(q[:, 0].max(), M.GF, delta=.6)
        for k in ('Primary', 'ElitePrimary'): self.assertEqual(P[k + 'FireFLH'], ','.join(str(round(6.034 * v)) for v in (M.GF, M.GY, M.GZ)))
        for k in ('Secondary', 'EliteSecondary'): self.assertEqual(P[k + 'FireFLH'], ','.join(str(round(6.034 * v)) for v in (M.MF + 2, M.MY, M.MZ - 2.4)))

    def test_recoil(self):
        """cu giat phai qua nguong 0,01 cua game voi Weight 3,5 goc; cong thuc xem test_rhino.py"""
        d = np.linalg.norm([int(v) for v in P['PrimaryFireFLH'].split(',')]); f = (.04 - d * 2.5e-5) * float(R['SVRhinoKickWH']['Rocker.AmplitudeOverride']) / 100 / 3.5; self.assertTrue(.0105 < f < .02, f)
        for w in ('120mmx', '120mmxE'):
            for n in R[w]['Anim'].split(','): self.assertEqual(A[n]['Weapon'], 'SVRhinoKick')

    def test_emblem_is_not_mirrored(self):
        """+y nam ben trai xe. Nhin tu sau xe: than luoi liem o ben phai (y am), dau bua phia truoc ben trai (y duong)"""
        q, c = points('svapxtur.vxl'); r = q[(c == 179) & (q[:, 2] > q[(c == 179), 2].max() - 1)]; m = (r.min(0) + r.max(0)) / 2; mid = r[abs(r[:, 0] - m[0]) < 1.5]
        self.assertLess(mid[:, 1].min(), m[1] - 4); front = r[(r[:, 0] > m[0] + 1) & (r[:, 0] < m[0] + 4)]; self.assertGreater(front[:, 1].max(), m[1] + 5)


if __name__ == '__main__': unittest.main()
