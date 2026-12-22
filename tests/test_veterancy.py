"""Len cap: moi don vi My len cap duoc, manh trong khung chung, Skyhammer nhan kinh nghiem tu drone."""
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(__file__), '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import veterancy_table as T  # noqa: E402

D = T.load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))


class Veterancy(unittest.TestCase):
    def us(self):
        return [u for u, _ in T.units(D) if u.startswith('US')]

    def test_every_us_unit_levels_up_with_its_own_elite_weapon(self):
        self.assertGreaterEqual(len(self.us()), 15)
        for u in self.us():
            self.assertNotIn('ROF', T.abil(D[u], 'VeteranAbilities'), u)
            self.assertTrue(D[u].get('ElitePrimary') or u.startswith('USROBO') or u == 'USBDG', u)

    def test_power_stays_in_band(self):
        for u in self.us():
            vet, elite = T.power(D, u)
            self.assertTrue(1.25 <= vet <= 1.6, (u, vet))
            self.assertTrue(vet < elite <= 3.3, (u, elite))

    def test_skyhammer_gets_drone_experience(self):
        self.assertEqual(D['USSKYD']['Trainable'], 'yes')      # Ares chi xet kinh nghiem khi drone Trainable
        self.assertEqual(D['USSKYH']['Experience.SpawnOwnerModifier'], '100%')
        self.assertEqual(D['USSKYH']['Promote.IncludeSpawns'], 'yes')

    def test_kill_count(self):
        d = {'General': {'VeteranRatio': '3.0'}, 'A': {'Cost': '1600'}, 'B': {'Cost': '900'}}
        self.assertEqual(T.kills(d, 'A', 'B'), 6)               # 4800 / 900 = 5,33


if __name__ == '__main__':
    unittest.main()
