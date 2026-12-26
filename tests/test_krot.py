"""Krot Repair Truck (ban 169): xe sua chua chung cua ba phe Xo Viet. Suc hoi ngang Repair Drone cua Mental Omega, chi sua xe phe minh, khong co sung, diem phat tia nam dung thau kinh."""
import os, struct, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl

R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); U, P, W = R['SVKROT'], A['SVKROT'], R['SVKrotBeam']; H = R[W['Warhead']]
MO = dict(Cost=900, Strength=280, hoi=50 / 80)                              # Repair Drone


class Krot(unittest.TestCase):
    def test_all_soviets(self):
        s = 'Russians,Confederation,Africans,Arabs'; self.assertEqual((U['Owner'], U['RequiredHouses'], U['Prerequisite']), (s, s, 'NAWEAP')); self.assertIn('SVKROT', R['VehicleTypes'].values())

    def test_numbers(self):
        """re hon thi mong hon va tam ngan hon; hoi khong qua nua suc ban cua mot Rhino, neu khong hai xe dung canh nhau se bat tu"""
        h = -int(W['Damage']) / int(W['ROF']); self.assertAlmostEqual(h / MO['hoi'], 1, delta=.15); g = R['SVRhinoGun']; self.assertLess(h, .5 * int(g['Damage']) / int(g['ROF']))
        self.assertEqual((U['DefaultToGuardArea'], U['CanPassiveAquire']), ('yes', 'yes'), 'xe hoi mau o Guard thuong chi quet 2 o, phai o Area Guard moi tu di sua')
        self.assertLess(int(U['Cost']), MO['Cost']); self.assertLess(int(U['Strength']), MO['Strength']); self.assertLessEqual(float(W['Range']), 4); self.assertEqual(int(U['Soylent']) * 2, int(U['Cost'])); self.assertEqual(U['Trainable'], 'no')

    def test_repairs_only_own_vehicles(self):
        v = H['Verses'].split(','); self.assertEqual([i for i, x in enumerate(v) if x != '0%'], [3, 4, 5, 9, 10]); self.assertEqual(H['AffectsEnemies'], 'no'); self.assertNotIn('Secondary', U)

    def test_files(self):
        for d, f in (('soviet', 'svkrot.vxl'), ('soviet', 'svkrot.hva'), ('soviet', 'svkrottur.vxl'), ('soviet', 'svkrottur.hva'), ('soviet', P['CameoPCX']), *(('die', q.lower() + '.shp') for q in U['DestroyAnim'].split(','))): self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', d, f)), f)
        for q in U['DestroyAnim'].split(','): self.assertIn(q, A); self.assertIn(q, R['Animations'].values())

    def test_size_and_beam(self):
        def o(n): t, V = vxl(os.path.join(ROOT, 'assets', 'soviet', n))[1][0]; mn, mx, d = struct.unpack('<3f', t[64:76]), struct.unpack('<3f', t[76:88]), t[88:91]; return [[mn[i] + (k[i] + .5) * (mx[i] - mn[i]) / d[i] for i in range(3)] for k in V]
        B, T = o('svkrot.vxl'), o('svkrottur.vxl'); L = [max(q[i] for q in B) - min(q[i] for q in B) for i in range(3)]; self.assertTrue(62 < L[0] < 76 and 28 < L[1] < 38, L)
        x, y, z = (float(v) / 6.034 for v in P['PrimaryFireFLH'].split(',')); self.assertLess(min(((q[0] - x)**2 + (q[1] - y)**2 + (q[2] - z)**2)**.5 for q in T), 2)


if __name__ == '__main__': unittest.main()
