"""Hayate Scout (ban 170): xe trinh sat cap 1 cua Pacific. Nhanh va nhin xa hon Humvee cung gia, bu lai mong va sung yeu hon; sung gan chet, FLH nam dung dau nong."""
import os, struct, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl

R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); U, P, H, T = R['PAHAY'], A['PAHAY'], R['USHMV'], R['EURDT']; G, E = R[U['Primary']], R[U['ElitePrimary']]
rate = lambda w: int(w['Damage']) * int(w.get('Burst', 1)) / (int(w['ROF']) + 4 * (int(w.get('Burst', 1)) - 1))      # game nghi khoang 4 khung giua hai phat trong loat


class Hayate(unittest.TestCase):
    def test_pacific_tier1(self):
        self.assertEqual((U['Owner'], U['RequiredHouses'], U['Prerequisite'], U['TechLevel']), ('Alliance', 'Alliance', 'GAWEAP', H['TechLevel'])); self.assertIn('PAHAY', R['VehicleTypes'].values())
        for w in ('PAHayateGun', 'PAHayateGunE'): self.assertIn(w, R['WeaponTypes'].values())

    def test_scout_trade(self):
        """cung gia Humvee: nhanh hon, nhin xa hon, nhung thua ve mau va suc ban"""
        n = lambda u, k: int(u[k]); self.assertEqual(n(U, 'Cost'), n(H, 'Cost')); self.assertEqual(n(U, 'Soylent') * 2, n(U, 'Cost'))
        self.assertGreater(n(U, 'Speed'), n(H, 'Speed')); self.assertTrue(n(H, 'Sight') < n(U, 'Sight') < n(T, 'Sight')); self.assertLess(n(U, 'Strength'), n(H, 'Strength')); self.assertLessEqual(float(G['Range']), float(R['USHMG']['Range']))
        k = rate(G) * n(U, 'Strength') / (rate(R['USHMG']) * n(H, 'Strength')); self.assertTrue(.55 < k < .8, k); self.assertTrue(1.2 < rate(E) / rate(G) < 1.6); self.assertNotIn('Sensors', U)

    def test_robot(self): self.assertEqual((U['ImmuneToPsionics'], U['ImmuneToRadiation'], U['Crewed'], U['Turret']), ('yes', 'yes', 'no', 'no'))

    def test_files(self):
        for d, f in (('pacific', 'pahay.vxl'), ('pacific', 'pahay.hva'), ('pacific', P['CameoPCX']), ('pacific', P['AltCameoPCX']), *(('die', q.lower() + '.shp') for q in U['DestroyAnim'].split(','))): self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', d, f)), f)
        for q in U['DestroyAnim'].split(','): self.assertIn(q, A); self.assertIn(q, R['Animations'].values())

    def test_size_and_muzzle(self):
        def o(d, n): t, V = vxl(os.path.join(ROOT, 'assets', d, n))[1][0]; mn, mx, k = struct.unpack('<3f', t[64:76]), struct.unpack('<3f', t[76:88]), t[88:91]; return [[mn[i] + (q[i] + .5) * (mx[i] - mn[i]) / k[i] for i in range(3)] for q in V]
        B, F = o('pacific', 'pahay.vxl'), o('pacific', 'pafbk.vxl'); L = lambda V, i: max(q[i] for q in V) - min(q[i] for q in V); self.assertTrue(45 < L(B, 0) < 54 and 33 < L(B, 1) < 40, (L(B, 0), L(B, 1))); self.assertLess(L(B, 0), .85 * L(F, 0))      # ro rang nho hon Fubuki
        x, y, z = (float(v) / 6.034 for v in P['PrimaryFireFLH'].split(',')); self.assertLess(min(((q[0] - x)**2 + (q[1] - y)**2 + (q[2] - z)**2)**.5 for q in B), 3)


if __name__ == '__main__': unittest.main()
