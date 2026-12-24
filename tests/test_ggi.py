"""Guardian GI chi dung ten lua (docs/EUROPE.md): dung thi ngan va cham, ha sung thi xa va nhanh hon."""
import os, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from ttk_table import dps
import make_ggi as G
R = load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))


class GuardianGI(unittest.TestCase):
    def test_only_missiles(self):
        U = R['GGI']
        for k in ('Primary', 'ElitePrimary', 'Secondary', 'EliteSecondary'): self.assertIn('Launcher', U[k], k)
        for k in ('Secondary', 'EliteSecondary'): self.assertEqual(R[U[k]]['Warhead'], 'GUARDWH')

    def test_deploying_pays(self):
        d, h = R['MissileLauncher'], R['GGILauncherDep']; self.assertGreater(float(h['Range']), float(d['Range'])); self.assertLess(int(h['ROF']), int(d['ROF'])); self.assertLess(float(h['Range']), float(R['USAT']['Range']) + .1)

    def test_not_against_men(self): self.assertLess(dps(R, 'GGILauncherDep', 'flak'), dps(R, 'GGILauncherDep', 'medium') / 3)

    def test_chrono_shift_keeps_the_original_cameo(self): P = R['EUChronoShiftSW']; self.assertEqual(P['SidebarImage'], 'CHROICON'); self.assertNotIn('SidebarPCX', P)

    def test_original_art_stays_out(self): self.assertFalse([f for _, _, F in os.walk(os.path.join(ROOT, 'assets')) for f in F if f == 'ggi.shp'])

    def test_loose_pixels(self):
        o = np.zeros((20, 20), np.uint8); o[2:8, 2:8] = 60; o[15, 15] = 90; v = G.vun(o); self.assertTrue(v[15, 15]); self.assertEqual(int(v.sum()), 1)


if __name__ == '__main__': unittest.main()
