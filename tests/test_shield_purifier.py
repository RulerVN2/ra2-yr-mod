"""Shield Command (chi Chau Au) va Ore Purifier (ca Dong Minh): khoa phe, Force Shield khong tat dien, xe dao vao duoc nha loc."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import vanilla_grade as G
from veterancy_table import load

R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); EU = {'Germans', 'French', 'British'}; AL = os.path.join(ROOT, 'assets', 'allied'); F = lambda n: os.path.isfile(os.path.join(AL, n)); S = lambda n: G.load(os.path.join(AL, n + '.shp')); num = lambda v: int(v.split(';')[0])


class Shield(unittest.TestCase):
    def test_only_europe_has_force_shield(self):
        s = R['GASHLD']; self.assertIn('GASHLD', R['BuildingTypes'].values()); self.assertEqual([set(s[k].split(',')) for k in ('Owner', 'RequiredHouses')], [EU, EU]); self.assertEqual(s['Capturable'].split(';')[0].strip(), 'no')
        for b in ('GATECH', 'NATECH', 'YATECH', 'SVURAL', 'LTWLAB', 'EBNHRT'): self.assertNotIn('ForceShieldSpecial', ','.join(R[b].get(k, '') for k in ('SuperWeapon', 'SuperWeapon2', 'SuperWeapons')), b); self.assertIn('SuperWeapon', R[b], 'phai ghi de nut Force Shield cua ban goc')      # ban goc cho ca ba Battle Lab
        giver = [n for n, v in R.items() for k in ('SuperWeapon', 'SuperWeapon2', 'SuperWeapons') if 'ForceShieldSpecial' in v.get(k, '')]; self.assertEqual(giver, ['GASHLD'])

    def test_no_power_outage(self):
        f = R['ForceShieldSpecial']; self.assertEqual(f['Protect.PowerOutage'], '0'); self.assertNotIn('Protect.PowerOutageDuration', f); self.assertEqual((num(f['Protect.Duration']), f['SW.Range'], f['SW.AffectsHouse']), (450, f['Range'], 'team')); self.assertTrue(F(f['SidebarPCX']))

    def test_dome_matches_the_radius(self):
        f = R['ForceShieldSpecial']; a = A[f['SW.Animation']]; d = S('eushdm'); self.assertEqual(int(a['End']), len(d) - 1); self.assertTrue(F(a['CustomPalette'])); self.assertIn(f['SW.Animation'], R['Animations'].values())
        x = np.argwhere(d.any(0))[:, 1]; self.assertAlmostEqual((x.max() - x.min()) / 2, float(f['Range']) * 42.43, delta=5)
        self.assertLess(max((q > 0).sum() for q in d), 34000); self.assertLess(np.median([(q > 0).sum() for q in d]), 22000); self.assertLess((d[-1] > 0).sum(), 900)      # rong giua, tan het


class Purifier(unittest.TestCase):
    P, V = R['GAOREP'], A['GAPURF']
    def test_shared_and_works_as_refinery(self):
        p = self.P; self.assertNotIn('RequiredHouses', p); self.assertNotIn('Owner', p); self.assertEqual((p['Image'], p['Refinery'], p['DockUnload'], p['NumberOfDocks'], p['Bib'], p['ProduceCashAmount']), ('GAPURF', 'yes', 'yes', '1', 'yes', '20')); self.assertNotIn('FreeUnit', p)
        for u in ('HARV', 'CMIN'): self.assertEqual(R[u]['Dock'].split(','), ['NAREFN', 'GAREFN', 'GAOREP'])
        self.assertEqual((self.V['Foundation'], self.V['QueueingCell'], p['NumberImpassableRows']), ('4x3', '4,1', '3'))         # dung o do cua nha may loc goc

    def test_dock_cell_is_flat(self):
        """o do nam o cot 3 hang giua: than nha khong duoc ve de len, nen o day nam trong file bib"""
        b, bib = S('ggpurf'), S('ggpurfbb'); self.assertEqual((len(b), len(bib)), (6, 4)); self.assertEqual(b.shape[1:], bib.shape[1:]); h, w = b.shape[1:]; y, x = np.mgrid[0:h, 0:w]
        X, Y = (x + .5 - w / 2 - 15) * .7071, (y + .5 - h / 2 - 52.5) * 1.4142; gx, gy = X + Y, Y - X; m = (gx > 44) & (gx < 80) & (abs(gy) < 18); self.assertGreater(m.sum(), 600)
        for k in (0, 1): self.assertEqual((b[k][m] > 0).sum(), 0); self.assertGreater((bib[k][m] > 0).mean(), .97)
        self.assertFalse((bib[2:] > 0).any())

    def test_ore_pour(self):
        a = A[self.V['SpecialAnim']]; q = S('ggpurf_o'); self.assertEqual(int(a['LoopEnd']), len(q)); self.assertEqual(a['LoopCount'], '1'); self.assertTrue(all((k > 0).any() for k in q[2:-3])); self.assertEqual(q.shape[1:], S('ggpurf').shape[1:])

    def test_files(self):
        for s in ('GASHLD', 'GAPURF'):
            self.assertTrue(F(A[s]['CameoPCX']))
            for k in ('ActiveAnim', 'ActiveAnimDamaged'): self.assertIn(A[s][k], R['Animations'].values()); self.assertNotIn('CustomPalette', A[A[s][k]])


if __name__ == '__main__': unittest.main()
