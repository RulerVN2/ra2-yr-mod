"""Rhino Tank ban nang cap: suc manh giu nguyen, hinh khop diem ban, hai cu lac nam trong nguong cua game."""
import os, struct, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl

R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); SV = os.path.join(ROOT, 'assets', 'soviet')
W = 3.5                                                                  # Weight cua Rhino va da so xe tang
force = lambda amp, d, w=W: (.04 - d * 2.5e-5) * amp / 100 / w           # cong thuc trong gamemd.exe, 0x70B280


class Rhino(unittest.TestCase):
    def test_strength_is_unchanged(self):
        for w, burst, wh in (('SVRhinoGun', None, 'AP'), ('SVRhinoGunE', '2', 'RHINAPE')): v = R[w]; self.assertEqual((v['Damage'], v['ROF'], v['Range'], v.get('Burst'), v['Warhead']), ('90', '65', '5.75', burst, wh))
        for k in ('Strength', 'Speed', 'Cost', 'Armor', 'Weight'): self.assertNotIn(k, R['HTNK'])

    def test_files(self):
        t = R['HTNK']; self.assertEqual(t['Image'], 'SVRHN'); a = A['SVRHN']
        for f in ('svrhn.vxl', 'svrhn.hva', 'svrhntur.vxl', 'svrhntur.hva', a['CameoPCX'], a['AltCameoPCX'], *(q.lower() + '.shp' for q in t['DestroyAnim'].split(','))): self.assertTrue(os.path.isfile(os.path.join(SV, f)), f)
        for q in t['DestroyAnim'].split(','): self.assertIn(q, A); self.assertIn(q, R['Animations'].values())

    def test_muzzle_on_barrel(self):
        import make_rhino as M
        for k in ('PrimaryFireFLH', 'ElitePrimaryFireFLH'): self.assertEqual(A['SVRHN'][k], ','.join(str(round(6.034 * v)) for v in (M.GF, 0, M.GZ)))
        t, v = vxl(os.path.join(SV, 'svrhntur.vxl'))[1][0]; mn = struct.unpack('<3f', t[64:76]); mx = struct.unpack('<3f', t[76:88]); d = t[88:91]; P = lambda i, q: mn[i] + (q + .5) * (mx[i] - mn[i]) / d[i]; x, _, z = map(int, A['SVRHN']['PrimaryFireFLH'].split(','))
        f = max(k[0] for k in v); self.assertAlmostEqual(P(0, f) * 6.034, x, delta=8); zs = [P(2, k[2]) * 6.034 for k in v if k[0] > f - 4]; self.assertTrue(min(zs) < z < max(zs))

    def test_kick(self):
        for w in ('SVRhinoGun', 'SVRhinoGunE'):
            for n in R[w]['Anim'].split(','): a = A[n]; self.assertEqual((a['Weapon'], a['Damage'], a['Damage.ApplyOncePerLoop']), ('SVRhinoKick', '1', 'yes')); self.assertIn(n, R['Animations'].values())
        k = R[R['SVRhinoKick']['Warhead']]; self.assertGreater(float(k['CellSpread']), 0); self.assertIn('SVRhinoKick', R['WeaponTypes'].values())
        x, _, z = map(int, A['SVRHN']['PrimaryFireFLH'].split(',')); amp = float(k['Rocker.AmplitudeOverride']); f = force(amp, (x * x + z * z)**.5); self.assertTrue(.0105 < f < .02, f)
        self.assertLess(force(amp, 3 * 256), .01, 'xe dung cach dau nong ba o khong duoc rung theo')

    def test_target_weights(self):
        """game mac dinh Weight=1: xe chien dau nao cua mod cung phai khai, neu khong se bi hat nghieng nhu o to con"""
        for u in ('USBDG', 'USM1', 'USM1L', 'TNKD', 'MTNK', 'MGTK', 'USLBK', 'USLBKL', 'USSKYH', 'EUCHT', 'EUCHTL', 'USBRD', 'FV', 'HTK', 'HOWI', 'USHMV', 'USROBO', 'USROBOL', 'ROBO'): self.assertGreaterEqual(float(R[u]['Weight']), 2, u)

    def test_hit(self):
        h = R[R['SVRhinoGun']['ExtraWarheads']]; self.assertEqual(h['CellSpread'], '0'); self.assertTrue(.01 < force(float(h['Rocker.AmplitudeOverride']), 10) < .02)
        for w in ('SVRhinoKickWH', 'SVRhinoHitWH'): self.assertEqual({float(v.rstrip('%')) for v in R[w]['Verses'].split(',')}, {0.}); self.assertEqual(R[w]['Rocker'], 'yes'); self.assertIn(w, R['Warheads'].values())


if __name__ == '__main__': unittest.main()
