"""Morzh: xe loi nuoc phun lua cua phe Xo Viet (docs/SOVIET.md)."""
import os, re, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import vanilla_grade as G
from polish_abrams import load as vxl
from ttk_table import damage_factor
from veterancy_table import load
R, A, SND = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini')); SV = os.path.join(ROOT, 'assets', 'soviet'); M, L, W = R['SVMRZ'], R['SVMRZL'], R['SVMRZW']
def cells(n):
    t, V = vxl(os.path.join(SV, n))[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); return mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91]))


class Morzh(unittest.TestCase):
    def test_role(self):
        self.assertEqual([M[k] for k in ('Cost', 'Strength', 'Armor', 'Speed', 'Passengers', 'SizeLimit', 'Prerequisite')], ['1000', '700', 'heavy', '6', '6', '2', 'NAWEAP,RADAR'])
        self.assertEqual(sorted((M['RequiredHouses'] + ',' + L['RequiredHouses']).split(',')), ['Africans', 'Arabs', 'Confederation', 'Russians'])          # moi nuoc dung mot ban
        for u in ('SVMRZ', 'SVMRZL', 'SVMRZW'): self.assertIn(u, R['VehicleTypes'].values())
        skip = {'Name', 'RequiredHouses', 'Primary'}; self.assertEqual({k: v for k, v in M.items() if k not in skip}, {k: v for k, v in L.items() if k not in skip})

    def test_swims_like_the_robot_tank(self):
        for k in ('SpeedType', 'MovementZone'): self.assertEqual(M[k], R['USROBO'][k])
        self.assertEqual(M['WaterImage'], 'SVMRZW'); self.assertGreater(int(W['TechLevel']), 10); self.assertNotEqual(M['Image'], W['Image'])
        self.assertEqual({k: v for k, v in M.items() if k not in ('Name', 'Image', 'RequiredHouses', 'TechLevel')}, {k: v for k, v in W.items() if k not in ('Name', 'Image', 'TechLevel')})
        a, b = cells('svmrz.vxl'), cells('svmrzw.vxl'); self.assertGreater(b[:, 2].max(), 28); hull = lambda q: np.percentile(q[:, 2], 80); self.assertLess(hull(b), hull(a) - 5)          # than chim, ong tho van nho cao

    def test_flame(self):
        for w in (M['Primary'], L['Primary']):
            g = R[w]; d = float(g['Damage']) * int(g['Burst']) / float(g['ROF']); self.assertTrue(1.15 < d < 1.4, w); self.assertEqual(g['Range'], '5'); self.assertEqual((R[g['Projectile']]['AA'], R[g['Projectile']]['AG']), ('no', 'yes')); f = lambda a: damage_factor(R, g['Warhead'], a)
            self.assertGreaterEqual(min(map(f, ('none', 'flak', 'plate'))), 1.2); self.assertLessEqual(max(map(f, ('light', 'medium', 'heavy'))), .2); self.assertIn(g['Warhead'], R['Warheads'].values()); self.assertIn(w, R['WeaponTypes'].values()); self.assertIn(g['Report'], SND)
        g = R[L['Primary']]; self.assertEqual((g['RadType'], g['ExtraWarheads']), ('SVNapalmRad', 'SVFireSpreadWH')); self.assertLess(float(g['ExtraWarheads.DetonationChances'].rstrip('%')), 20); self.assertNotIn('RadLevel', R[M['Primary']])

    def test_jets_leave_the_nozzles(self):
        for n, t in (('SVMRZ', 'svmrz.vxl'), ('SVMRZW', 'svmrzw.vxl')):
            x, y, z = (float(v) / 6.034 for v in A[n]['PrimaryFireFLH'].split(',')); q = cells(t); self.assertLess(np.abs(q - (x, y, z)).max(1).min(), 1.5, n); self.assertLess(np.abs(q - (x, -y, z)).max(1).min(), 1.5, n)

    def test_files(self):
        a = A['SVMRZ']
        for f in (a['CameoPCX'], a['AltCameoPCX'], 'svmrz.hva', 'svmrzw.hva', *(q.lower() + '.shp' for q in M['DestroyAnim'].split(','))): self.assertTrue(os.path.isfile(os.path.join(SV, f)), f)
        self.assertEqual(int(A['SVFPG']['End']), len(G.load(os.path.join(SV, 'svfpg.shp'))) - 1); self.assertEqual(A['SVFJG']['Trailer'], 'SVFPG'); self.assertIn('SVFPG', R['Animations'].values())
        for s in ('SVMorzhAttack', 'SVMorzhMove'):
            for w in re.findall(r'smrz\w\d', SND[s]['Sounds']): self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'sound', w + '.wav')), w)


if __name__ == '__main__': unittest.main()
