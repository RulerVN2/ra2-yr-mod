"""Ban 145: Frost Ashigaru (Pacific, linh cap 3). Moc Mental Omega ghi o docs/PACIFIC.md."""
import os, struct, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy_139 import A, R
from test_ban144 import F, ROOT, dps, so


class Ashigaru(unittest.TestCase):
    def test_tep_va_khoa(self):
        a, b = R['PAFAG'], R['PAFAGC']
        for u in ('PAFAG', 'PAFAGC'): self.assertIn(u, R['InfantryTypes'].values())
        self.assertEqual((a['RequiredHouses'], a['Prerequisite'], a['Cost'], a['Armor'], b['TechLevel']), ('Alliance', 'GAPILE,GATECH', '550', 'plate', '-1'))
        self.assertEqual({k: v for k, v in a.items() if k not in ('Primary', 'ElitePrimary', 'TechLevel')}, {k: v for k, v in b.items() if k not in ('Primary', 'ElitePrimary', 'TechLevel')})
        for k in ('CameoPCX', 'AltCameoPCX'): w = struct.unpack_from('<4H', open(F('pacific', A['PAFAG'][k]), 'rb').read(), 4); self.assertEqual((w[2] + 1 - w[0], w[3] + 1 - w[1]), (60, 48))
        n = struct.unpack('<4H', open(F('pacific', 'pafag.shp'), 'rb').read(8))[3] // 2; self.assertEqual((n, A['PAFAG']['Crawls']), (181, 'no'))
        for k, v in A[A['PAFAG']['Sequence']].items():
            p = [int(x) for x in v.split(',')[:3]]; self.assertLessEqual(p[0] + p[1] + (p[2] * 7 if k in ('Walk', 'FireUp', 'Panic') else 0), n, k)

    def test_vet_bang(self):
        """trung dich -> ReturnWeapon -> dan ngam toc do AM bay ra sau muc tieu 2,5 o, moi khung hinh tha mot mang bang"""
        for w in ('PAFrostRifle', 'PAFrostRifleE', 'PAFrostRifleC', 'PAFrostRifleCE', 'PAFrostHouse', 'PAFrostHouseE', 'PAFrostCar'):
            self.assertIn(w, R['WeaponTypes'].values()); self.assertEqual(R[R[w]['Projectile']]['ReturnWeapon'], 'PAFrostStreak'); self.assertIn(R[w]['ExtraWarheads'], ('PAChillWH', 'PAChillWideWH'))
        p = R[R['PAFrostStreak']['Projectile']]; self.assertLess(float(p['Trajectory.Speed']), 0); self.assertEqual((p['Trajectory.Straight.PassThrough'], p['Trajectory.Straight.DetonationDistance']), ('yes', '2.5'))
        self.assertNotIn('ReturnWeapon', p); self.assertNotIn('ReturnWeapon', R.get(R['PAFrostStreakTick']['Projectile'], {}))                      # khong duoc tu sinh vong lap
        t = A[p['Image']]; self.assertEqual((t['Trailer'], t['SpawnDelay']), ('PAFRT', '1')); a = A['PAFRT']; self.assertEqual((a['Weapon'], a['Damage.DealtByInvoker'], a['Damage']), ('PAFrostStreakTick', 'yes', R['PAFrostStreakTick']['Damage']))
        for f in ('pafrt.shp', 'pafrb.shp'): self.assertTrue(os.path.isfile(F('pacific', f)))
        self.assertEqual(R['PAFrostStreakTick']['ExtraWarheads'], 'PAChillWH'); self.assertEqual(R['PAFrostTrailWH']['AffectsAllies'], 'no')
        for x in ('wood', 'steel', 'concrete', 'aircraft', 'airship', 'jetpack'): self.assertEqual(so('PAFrostStreakTick', x), 0, x)

    def test_suc_manh(self):
        """manh voi linh, do voi xe, vo dung voi nha; suc sat thuong tia khong hon sung Riot Trooper cua MO (60 nhip 30)"""
        w = 'PAFrostRifle'; self.assertLessEqual(dps(w, 'none'), 60 / 30 * 15); self.assertGreater(so(w, 'none'), 2 * so(w, 'medium')); self.assertLessEqual(so(w, 'heavy'), .4 * float(R[w]['Damage'])); self.assertLessEqual(so(w, 'steel'), .1 * float(R[w]['Damage']) + .01)
        self.assertTrue(1.25 <= dps('PAFrostRifleE', 'none') / dps(w, 'none') <= 1.6)

    def test_ngoi_xe(self):
        """moi loai linh moi ngoi trong IFV phai ra dung sung cua no"""
        for v in ('FV', 'USBRD', 'EUBST', 'PATNG'): self.assertEqual((R[v]['Weapon20'], R[v]['WeaponTurretIndex20']), ('PAFrostCar', '3')); self.assertGreaterEqual(int(R[v]['WeaponCount']), 20); self.assertIn('Weapon20FLH', A[R[v].get('Image', v)])
        self.assertEqual(int(R['PAFAG']['IFVMode']) + 1, 20)
        for u in ('EUSAS', 'PASAM'): self.assertEqual(R[u]['IFVMode'], '4', u)              # tieu lien cua Navy SEAL, khong phai tia lang kinh

    def test_nexus(self):
        for s in ('PACryoShellsSW', 'PALabConvWH'): self.assertEqual((R[s]['Convert3.From'], R[s]['Convert3.To']), ('PAFAG', 'PAFAGC'))
        self.assertIn('PAFAG', R['PALabMarkWH']['DetonateOnAllMapObjects.AffectTypes'].split(','))
        self.assertIn(',PAFAG\n', open(os.path.join(ROOT, 'mod', 'aimod.ini')).read())


if __name__ == '__main__': unittest.main()
