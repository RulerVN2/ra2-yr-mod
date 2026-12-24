"""Medved APC: chi Nga co, thay han Flak Track; ti le voi Flak Track goc theo cap Halftrack / Tigr; diem ban nam dung dau nong."""
import os, struct, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl

R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); SV = os.path.join(ROOT, 'assets', 'soviet'); U, P = R['SVMDV'], A['SVMDV']
HTK = dict(Cost=int(R['HTK']['Cost']), Strength=int(R['HTK']['Strength']), Passengers=int(R['HTK']['Passengers']), Speed=8)      # Flak Track: goc, tru suc cho


class Medved(unittest.TestCase):
    def test_russia_only(self):
        self.assertEqual((U['Owner'], U['RequiredHouses'], R['HTK']['ForbiddenHouses']), ('Russians',) * 3); self.assertIn('SVMDV', R['VehicleTypes'].values()); self.assertEqual((U['Prerequisite'], U['TechLevel']), ('NAWEAP', '3'), 'mo khoa cung luc voi Flak Track')

    def test_numbers(self):
        q = {k: int(U[k]) / v for k, v in HTK.items()}; self.assertTrue(1.1 <= q['Cost'] <= 1.25 and 1.2 <= q['Strength'] <= 1.4 and 1.2 <= q['Passengers'] <= 1.5 and q['Speed'] < 1, q); self.assertEqual(U['Passengers'], '3')
        g, e, w = R[U['Primary']], R[U['ElitePrimary']], R['SVMedvedWH']; dps = lambda x: int(x['Damage']) / int(x['ROF']); self.assertLessEqual(dps(g), 42 / 20, 'khong qua sung Tigr APC cua Mental Omega'); self.assertTrue(1.3 < dps(e) / dps(g) < 1.6)
        v = [float(x.rstrip('%')) for x in w['Verses'].split(',')]; self.assertLessEqual(v[5], 20); self.assertLessEqual(max(v[6:9]), 35); self.assertEqual((U['Secondary'], U['EliteSecondary']), ('FlakTrackAAGun', 'FlakTrackAAGunE'))
        self.assertNotIn('ROF', U['VeteranAbilities'].split(','))

    def test_files(self):
        self.assertEqual(U['Image'], 'SVMDV')
        for f in ('svmdv.vxl', 'svmdv.hva', 'svmdvtur.vxl', 'svmdvtur.hva', P['CameoPCX'], P['AltCameoPCX'], *(q.lower() + '.shp' for q in U['DestroyAnim'].split(','))): self.assertTrue(os.path.isfile(os.path.join(SV, f)), f)
        for q in U['DestroyAnim'].split(','): self.assertIn(q, A); self.assertIn(q, R['Animations'].values())
        self.assertIn('SVMedvedWH', R['Warheads'].values())

    def test_muzzles(self):
        import make_medved as M
        for k, v in (('Primary', (M.GF, 0, M.GZ)), ('Secondary', M.flak_tip())):
            for e in ('', 'Elite'): self.assertEqual(P[f'{e}{k}FireFLH'], ','.join(str(round(6.034 * q)) for q in v))
        t, V = vxl(os.path.join(SV, 'svmdvtur.vxl'))[1][0]; mn = struct.unpack('<3f', t[64:76]); mx = struct.unpack('<3f', t[76:88]); d = t[88:91]; Q = [[6.034 * (mn[i] + (k[i] + .5) * (mx[i] - mn[i]) / d[i]) for i in range(3)] for k in V]
        for k in ('Primary', 'Secondary'):
            x, y, z = map(int, P[k + 'FireFLH'].split(',')); self.assertLess(min(((q[0] - x)**2 + (abs(q[1]) - y)**2 + (q[2] - z)**2)**.5 for q in Q), 15, k)


if __name__ == '__main__': unittest.main()
