"""Ban 146: hero Commander Valen (European Coalition) va Yukino (Pacific Coalition). Moc Mental Omega ghi o docs/EUROPE.md, docs/PACIFIC.md."""
import os, struct, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy_139 import A, R
from test_ban144 import F, ROOT, dps, so
H = {'EUVAL': ('allied', 'EUValenLance', 'EUValenLock', 'EUValenCar', 'GACWSP', 'Germans,French,British'), 'PAYUK': ('pacific', 'PAYukinoRay', 'PAYukinoNova', 'PAYukinoCar', 'PACRYO', 'Alliance')}


class Hero(unittest.TestCase):
    def test_moc_hero(self):
        """1500$, mot nguoi, khoa bang nha cap 4, mien nhiem tam linh, khong bi can: nhu moi hero Mental Omega"""
        for u, (_, _, _, _, nha, phe) in H.items():
            r = R[u]; self.assertIn(u, R['InfantryTypes'].values()); self.assertEqual((r['Cost'], r['BuildLimit'], r['Prerequisite'], r['RequiredHouses'], r['Crushable'], r['ImmuneToPsionics'], r['SelfHealing'], r['TechLevel']), ('1500', '1', 'GAPILE,GATECH,' + nha, phe, 'no', 'yes', 'yes', '10'))
            self.assertTrue(set(phe.split(',')) <= set(r['Owner'].split(',')))
        self.assertEqual((R['EUVAL']['Teleporter'], R['PAYUK']['SpeedType'], A['PAYUK']['Crawls']), ('yes', 'Hover', 'no')); self.assertGreater(int(R['EUVAL']['Strength']), int(R['PAYUK']['Strength']))

    def test_hinh(self):
        for u, (d, *_) in H.items():
            for k in ('CameoPCX', 'AltCameoPCX'): w = struct.unpack_from('<4H', open(F(d, A[u][k]), 'rb').read(), 4); self.assertEqual((w[2] + 1 - w[0], w[3] + 1 - w[1]), (60, 48))
            _, W, Ht, n = struct.unpack('<4H', open(F(d, u.lower() + '.shp'), 'rb').read(8)); self.assertEqual((W, Ht, n), (64, 72, 408)); s = A[A[u]['Sequence']]
            for k, v in s.items(): p = [int(x) for x in v.split(',')[:3]]; self.assertLessEqual(p[0] + p[1] + (p[2] * 7 if k in ('Walk', 'FireUp', 'Panic') else 0), n // 2, k)
            for k in ('Deploy', 'Deployed', 'DeployedFire', 'Undeploy'): self.assertIn(k, s)
        for d, a in (('allied', 'EUVTL'), ('allied', 'EUVSL'), ('pacific', 'PAYUKNV')): self.assertEqual(struct.unpack('<4H', open(F(d, a.lower() + '.shp'), 'rb').read(8))[3], int(A[a]['End']) + 1); self.assertIn(a, R['Animations'].values())

    def test_khong_emp(self):
        """EMP chi danh cho Trung Quoc"""
        for s in R:
            if s.startswith(('EUVal', 'PAYuk')): self.assertFalse([k for k in R[s] if k.startswith('EMP.')], s)

    def test_chieu(self):
        """nhan D: mot lan, ton 1 dan, nap 360 khung nhu ChronoFreeze cua Siegfried; vu khi chinh khong ton dan"""
        for u, (_, w, c, *_) in H.items():
            r = R[u]; self.assertEqual((r['DeployFire'], r['DeployFireWeapon'], r['Secondary'], r['Ammo'], r['Reload'], r['NoSecondaryWeaponFallback']), ('yes', '1', c, '1', '360', 'yes')); self.assertGreater(int(r['UndeployDelay']), int(R['SVRhinoStunAE']['Duration']))
            self.assertEqual((R[c]['AreaFire'], R[c]['FireOnce'], R[c]['Ammo'], R[c]['FireInTransport']), ('yes', 'yes', '1', 'no')); self.assertEqual((R[w]['Ammo'], R[w + 'E']['Ammo']), ('0', '0'))
        for w, ae, lau in (('EUValenLockWH', 'EUCHFreezeAE', 75), ('PAYukinoFreezeWH', 'PAYukinoFreezeAE', 60)):
            self.assertEqual((R[w]['CellSpread'], R[w]['AffectsAllies'], R[w]['AttachEffect.AttachTypes']), ('3.5', 'no', ae)); self.assertEqual((int(R[ae]['Duration']), float(R[ae]['SpeedMultiplier']), R[ae]['DisableWeapons'], R[ae]['Cumulative']), (lau, 0., 'yes', 'no'))
            self.assertEqual(R[w]['Verses'].split(',')[6:9], ['0%'] * 3); [self.assertEqual(R[w]['Versus.' + x], '0%') for x in ('defense', 'aircraft', 'airship', 'jetpack')]
        self.assertEqual(R['EUValenSlowAE']['SpeedMultiplier'], '0.5'); self.assertEqual(R['PAYukinoRay']['ExtraWarheads'], 'PAChillWH')

    def test_suc_manh(self):
        """sat thuong moi giay len linh khong hon KrukovRadBeam cua MO (150 x 130% / 30 khung); do voi xe, yeu voi nha"""
        for u, (_, w, *_) in H.items():
            self.assertLessEqual(so(w, 'none') / int(R[w]['ROF']), 150 * 1.3 / 30); self.assertLess(so(w, 'medium'), .6 * so(w, 'none')); self.assertLess(so(w, 'steel'), .15 * so(w, 'none')); self.assertLessEqual(float(R[w]['Range']), 9)
            self.assertTrue(1.25 <= dps(w + 'E', 'none') / dps(w, 'none') <= 1.6, w)

    def test_ngoi_xe(self):
        for v in ('FV', 'USBRD', 'EUBST', 'PATNG'):
            self.assertEqual(R[v]['WeaponCount'], '25')
            for u, (_, _, _, c, *_) in H.items(): k = int(R[u]['IFVMode']) + 1; self.assertEqual((R[v][f'Weapon{k}'], R[v][f'WeaponTurretIndex{k}']), (c, '3')); self.assertIn(f'Weapon{k}FLH', A[R[v].get('Image', v)]); self.assertNotIn('Ammo', R[c])

    def test_ai(self):
        t = open(os.path.join(ROOT, 'mod', 'aimod.ini')).read()
        for u in H: self.assertIn(f'=1,{u}\n', t)


if __name__ == '__main__': unittest.main()
