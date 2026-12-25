"""Ban 148: Tesla Cannon, phao phong thu cap 3 chung cua khoi Xo Viet. Moc Mental Omega: Hammer Defense 1800$, 1650 mau, -150 dien, 140 sat thuong moi 140 khung, tam 4 den 14."""
import os, sys, unittest
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy_139 import A, R
from test_ban144 import F, ROOT
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from vanilla_grade import load
V = lambda w: [int(x.rstrip('%')) for x in R[w]['Verses'].split(',')]


class TeslaCannon(unittest.TestCase):
    def test_moc(self):
        r = R['NATCAN']; w = R[r['Primary']]; self.assertIn('NATCAN', R['BuildingTypes'].values()); self.assertEqual(set(r['RequiredHouses'].split(',')), {'Russians', 'Confederation', 'Africans', 'Arabs'}); self.assertEqual(r['Owner'], r['RequiredHouses'])
        self.assertEqual((r['Prerequisite'], r['TechLevel'], r['Cost'], r['Powered'], r['Power']), ('SVLAB,NACNST', '9', '1800', 'yes', '-150')); self.assertNotIn('BuildLimit', r); self.assertEqual((r['Strength'], r['Armor']), (R['GTGCAN']['Strength'], R['GTGCAN']['Armor']))
        self.assertEqual((w['Damage'], w['ROF'], w['Range'], w['MinimumRange']), ('140', '140', '14', '4')); self.assertLessEqual(float(w['Damage']) / float(w['ROF']), float(R['GrandCannonWeapon']['Damage']) / float(R['GrandCannonWeapon']['ROF']), 'khong manh hon Grand Cannon'); self.assertIn('NATCAN', R['AI']['SovietBaseDefenses'].split(','))

    def test_vai_tro(self):
        """manh voi linh hon Grand Cannon, khong hon ve xe va cong trinh, yeu voi cong trinh; khong ban may bay"""
        a, b = V('SVTeslaCannonWH'), V('GrandCannonWH'); self.assertTrue(all(x > y for x, y in zip(a[:3], b[:3]))); self.assertTrue(all(x <= y for x, y in zip(a[3:9], b[3:9]))); self.assertLessEqual(max(a[6:9]), 20)
        self.assertEqual(R['SVTeslaCannonP']['AA'], 'no'); self.assertEqual(R['SVTeslaCannonWH']['Versus.aircraft'], '0%')

    def test_khong_emp(self):
        for s in ('SVTeslaCannonWH', 'SVTeslaCannonStunWH', 'SVTeslaCannonGun'): self.assertFalse([k for k in R[s] if 'EMP' in k])
        self.assertEqual(R['SVTeslaCannonStunWH']['AttachEffect.AttachTypes'], 'SVRhinoStunAE')

    def test_hinh(self):
        r, a = R['NATCAN'], A['NASTCN']; self.assertEqual((r['Image'], r['TurretAnim'], r['TurretAnimIsVoxel'], a['Foundation'], a['Buildup']), ('NASTCN', 'NASTCT', 'no', '2x2', 'NASTCNMK'))
        for n in ('NASTCT', 'SVTCO', 'SVTCM', 'SVTCH'): self.assertIn(n, R['Animations'].values()); self.assertIn(n, A)
        b, t, m = (load(F('soviet', n + '.shp')) for n in ('ngstcn', 'ngstct', 'ngstcnmk')); self.assertEqual((len(b), len(t), len(m)), (6, 64, 50)); self.assertEqual(b.shape[1:], t.shape[1:]); self.assertTrue(os.path.isfile(F('soviet', a['CameoPCX'])))
        for k in range(32): q = t[k] > 0; self.assertTrue((q & (b[0] > 0)).any()); self.assertFalse(q[0].any() or q[-1].any() or q[:, 0].any() or q[:, -1].any()); self.assertTrue(t[32 + k].any())
        top = lambda k: np.argwhere(t[k])[:, 1].min() - t.shape[2] / 2; self.assertLess(top(8), -55); self.assertGreater(top(24), -40)                         # huong 8 nong chi trai, 24 chi phai
        x = np.nonzero((b[0] > 0).any(0))[0]; self.assertTrue(104 <= np.ptp(x) + 1 <= 122, 'vua nen 2x2')
        for n in ('svtco', 'svtcm', 'svtch'): self.assertTrue(os.path.isfile(F('soviet', n + '.shp')))
        self.assertEqual(int(A['SVTCO']['AnimHigh']) + 1, len(load(F('soviet', 'svtco.shp')))); self.assertEqual(int(A['SVTCH']['End']) + 1, len(load(F('soviet', 'svtch.shp'))))


if __name__ == '__main__': unittest.main()
