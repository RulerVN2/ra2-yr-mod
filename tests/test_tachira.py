"""Ban 141: Tachira Fortress, phao dai cap 4 cua Pacific Coalition."""
import os, struct, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy_139 import A, AI, G, R, TEP, dps, khung, tep
TEP.update(patcf='pacific', patcftur='pacific', pabfr='pacific'); T, X = R['PATCF'], A['PATCF']


class Tachira(unittest.TestCase):
    def test_du_tep(self):
        self.assertIn('PATCF', R['VehicleTypes'].values())
        for t in ('patcf', 'patcftur'): self.assertTrue(tep(t + '.vxl', 'pacific')); self.assertTrue(tep(t + '.hva', 'pacific'))
        for k in ('CameoPCX', 'AltCameoPCX'): w = struct.unpack_from('<4H', tep(X[k], 'pacific'), 4); self.assertEqual((w[2] - w[0] + 1, w[3] - w[1] + 1), (60, 48))
        for n in T['DestroyAnim'].split(','): self.assertIn(n, R['Animations'].values()); self.assertTrue(tep(n.lower() + '.shp', 'die'))
        self.assertTrue(tep('patclk.shp', 'pacific')); self.assertIn('PATCLK', R['Animations'].values())

    def test_cap_4_nhu_ba_phe_dong_minh(self):
        self.assertEqual((T['Owner'], T['RequiredHouses'], T['Prerequisite'], T['TechLevel']), ('Alliance', 'Alliance', 'GAWEAP,GATECH,PACRYO', R['USAIT']['TechLevel']))

    def test_gia_theo_centurion(self):
        """Mental Omega: Centurion 3000$, 2250 mau, toc do 3 va chi mot chiec; ban nay khong gioi han so luong nen mong hon"""
        self.assertEqual(int(T['Cost']), 3000); self.assertTrue(1200 < int(T['Strength']) < 2250); self.assertLessEqual(int(T['Speed']), 4)

    def test_luong_cu(self):
        """nhu Archelon va Gharial: banh xich + SpeedType=Hover"""
        self.assertEqual((T['SpeedType'], T['MovementZone'], T['Locomotor']), ('Hover', 'AmphibiousDestroyer', R['PABFR']['Locomotor']))

    def test_khoa_roi_moi_ban(self):
        L = 'PATachiraLockAE'; self.assertIn(L, R['AttachEffectTypes'].values())
        for e in ('', 'Elite'):
            a, b = R[T[e + 'Primary']], R[T[e + 'Secondary']]; self.assertEqual(a['AttachEffect.DisallowedTypes'], L); self.assertEqual(b['AttachEffect.RequiredTypes'], L); self.assertEqual(b['CanTarget'], 'units,buildings')
            loat = int(a['ROF']) + int(b['Burst']) * int(b['Burst.Delays']); d = int(R[L]['Duration']); self.assertGreater(d, loat); self.assertLess(d, loat + int(b['ROF']))      # con khoa suot loat, het khoa truoc loat sau
            self.assertGreaterEqual(float(b['Range']), float(a['Range']))                                                                                             # do tam toi dau thi phao voi toi do
        w = R[a['ExtraWarheads']]; self.assertEqual(w['AttachEffect.AttachTypes'], L); v = w['Verses'].split(','); self.assertEqual(v[:3], ['0%'] * 3); self.assertNotIn('0%', v[3:])
        self.assertFalse([k for s in ('PATachiraRange', 'PATachiraCannon') for k in R[s] if k.startswith('DelayedFire')])                                      # Phobos 0.4.0.2 khong co

    def test_suc_ban(self):
        """tinh ca luc do tam: manh hon Apocalypse nhung khong gap ruoi; it hon tinh theo gia"""
        a, b = R['PATachiraRange'], R['PATachiraCannon']; s = 6 * int(b['Damage']) / (int(a['ROF']) + 25 + int(b['ROF'])); g = R['SVApocGun']; q = 2 * int(g['Damage']) / int(g['ROF'])
        self.assertLess(s / q, 1.5 * 0.85); self.assertGreater(s / q, .9)

    def test_co(self):
        """goc dai 150; Centurion cua Mental Omega 107, Battle Fortress cua mod 86"""
        a, f = khung('patcf'), khung('pabfr'); self.assertTrue(100 < a[0] < 120, a); self.assertGreater(a[0], f[0] * 1.15)

    def test_diem_ban(self):
        import fit_tachira as F
        g = lambda k: [int(v) for v in X[k].split(',')]; self.assertEqual(int(X['TurretOffset']), F.LECH)
        for i, n in enumerate(('linh truoc', 'linh sau')): x, y, z = F.F(n); self.assertEqual((g(f'AlternateFLH{2 * i}'), g(f'AlternateFLH{2 * i + 1}')), ([x, y, z], [x, -y, z]))
        self.assertLess(max(abs(a - b) for a, b in zip(g('SecondaryFireFLH'), F.F("phao"))), 8)

    def test_khung_khoa_nho(self):
        w, h, n = struct.unpack_from('<3H', tep('patclk.shp', 'pacific'), 2); self.assertLessEqual((w, h), (64, 40)); a = A['PATCLK']; self.assertEqual((int(a['LoopEnd']), a['LoopCount']), (n, '-1'))


if __name__ == '__main__': unittest.main()
