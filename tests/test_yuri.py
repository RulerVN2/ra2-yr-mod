"""Don vi moi cua Yuri (ban 171): Crossbowman, Scorpio Stinger, Omen, Nautilus (thay Boomer), Erebus va bo hinh xe ve lai."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load

R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini'))
MOI = ('YXBOW', 'YSCOR', 'YOMEN', 'YEREB')
DS = {'YXBOW': 'InfantryTypes', 'YSCOR': 'VehicleTypes', 'YOMEN': 'VehicleTypes', 'YNMAG': 'VehicleTypes', 'YEREB': 'VehicleTypes', 'YEORB': 'AircraftTypes'}
co = lambda ten: os.path.isfile(os.path.join(ROOT, 'assets', 'yuri', ten))


class Yuri(unittest.TestCase):
    def test_yuri_only(self):
        for u in MOI: self.assertEqual(R[u]['Owner'], 'YuriCountry', u)
        for u, l in DS.items(): self.assertIn(u, R[l].values(), u)

    def test_files(self):
        for u in MOI:
            for k in ('CameoPCX', 'AltCameoPCX'): self.assertTrue(co(A[u][k]), (u, k))
        for k in ('CameoPCX', 'AltCameoPCX'): self.assertTrue(co(A['YNAUT'][k]), k)
        self.assertTrue(co('yxbow.shp'))
        for v in ('yscor', 'yscortur', 'yscortur1', 'yomen', 'ynaut', 'ynmag', 'yereb', 'yeorb', 'mind', 'disk', 'caos', 'yxbap', 'yxbair'):
            self.assertTrue(co(v + '.vxl') and co(v + '.hva'), v)

    def test_omen_keeps_firing(self):
        """thu trong game: don vi jumpjet khong thap ma cam ban khi di chuyen thi ban mot phat roi dung"""
        self.assertNotIn('MobileFire', R['YOMEN'])
        for w in ('YOmenPulse', 'YOmenPulseE'): self.assertEqual(R[w]['OmniFire'], 'yes', w)

    def test_scorpio_engineer_repairs(self):
        U = R['YSCOR']; self.assertEqual((U['Gunner'], U['Passengers'], U['Weapon2']), ('yes', '1', 'YSWeld'))
        self.assertLess(int(R['YSWeld']['Damage']), 0); self.assertEqual(R['YSWeld']['CanTargetHouses'], 'team')

    def test_nautilus(self):
        self.assertEqual(R['BSUB']['Image'], 'YNAUT'); self.assertEqual(int(R['YNDropWH']['TransactMoney']), -int(R['YNMAG']['Cost']))
        self.assertIn('AutoDeath.AfterDelay', R['YNMAG'])

    def test_erebus(self):
        """chi ban theo lenh, chi pha nha; qua cau ban ha duoc"""
        U = R['YEREB']; self.assertEqual((U['CanPassiveAquire'], U['Spawns']), ('no', 'YEORB'))
        v = [x.strip() for x in R['YELockWH']['Verses'].split(',')]; self.assertEqual(v[:6] + v[6:9], ['0%'] * 6 + ['100%'] * 3)
        self.assertGreater(int(R['YEORB']['Strength']), 0); self.assertEqual(R['YEORB']['MissileSpawn'], 'yes')


if __name__ == '__main__': unittest.main()
