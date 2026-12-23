"""Linebacker: chi ban may bay, chu ky sung roi ten lua, len ban laser, diem ban khop so phat."""
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(__file__), '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import veterancy_table as T  # noqa: E402

R = T.load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))
A = T.load(os.path.join(ROOT, 'mod', 'artmod.ini'))


class Linebacker(unittest.TestCase):
    def test_every_slot_is_anti_air_only(self):
        for u in ('USLBK', 'USLBKL'):
            for i in range(1, int(R[u]['WeaponCount']) + 1):
                for p in ('', 'Elite'):
                    w = R[R[u][f'{p}Weapon{i}']]
                    self.assertIn(w['Projectile'], ('Invisible4', 'AAHeatSeeker', 'ALSeekerE'))      # cac loai dan goc AA=yes, AG=no
                    self.assertEqual(w['Range'], '10')

    def test_cycle_and_upgrade(self):
        for u in ('USLBK', 'USLBKL'):
            self.assertEqual(R[u]['Gattling.Cycle'], 'yes')
            self.assertEqual(int(R[u]['WeaponCount']), 2 * int(R[u]['WeaponStages']))
            self.assertLess(int(R[u]['Stage1']), int(R[u]['Stage2']))
        up = R['M1LaserUpgrade']
        self.assertIn(('USLBK', 'USLBKL'), [(up.get(f'Convert{i}.From'), up.get(f'Convert{i}.To')) for i in range(9)])
        self.assertEqual(R['USLBLaser']['IsLaser'], 'yes')

    def test_one_muzzle_per_shot(self):
        for u in ('USLBK', 'USLBKL'):
            for i in range(1, 5):
                n = int(R[R[u][f'Weapon{i}']]['Burst'])
                self.assertEqual(len({A[u][f'Weapon{i}FLH.Burst{b}'] for b in range(n)}), n)


if __name__ == '__main__':
    unittest.main()
