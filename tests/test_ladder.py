"""Thang sat thuong theo Mental Omega (docs/ARMOR.md): mot don vi khong gioi moi viec, bac cao khong ban re hon."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from ttk_table import damage_factor, dps
R = load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))


class Ladder(unittest.TestCase):
    def test_apache_hunts_tanks_not_bases(self):
        for w in ('APSalvo', 'APSalvoE'):
            self.assertTrue(20 < dps(R, w, 'medium') < 32, w); self.assertLess(dps(R, w, 'steel'), dps(R, w, 'medium') / 2.5, w); self.assertLess(dps(R, w, 'concrete'), dps(R, w, 'medium') / 2.5, w)

    def test_ambusher_tops_the_medium_tanks(self):
        main = dps(R, 'US105', 'medium'); self.assertTrue(28 < dps(R, 'MirageGun', 'medium') < 32); self.assertTrue(15 < main < 21); self.assertGreater(dps(R, 'MirageGun', 'medium'), main * 1.5)
        for a in ('flak', 'steel', 'concrete'): self.assertLess(damage_factor(R, 'MirageWH', a), .4)

    def test_cheap_robot_stays_near_the_medium_tanks(self):
        self.assertLess(dps(R, 'USRoboLaser', 'medium'), dps(R, 'US105', 'medium') * 1.35)


if __name__ == '__main__': unittest.main()
