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

    def test_infantry_prices(self):
        """linh thuong 60 den 150$, linh chong tang 150 den 300$; gia tri khi nghien luon bang nua gia mua, neu khong Grinder se de ra tien"""
        c = lambda u: int(R[u]['Cost'])
        for u, v in dict(E2=60, E1=120, USRNGR=140, INIT=150, FLAKT=150, GGI=250, USTHNT=300, ENGINEER=300, SENGINEER=300, YENGINEER=300, DOG=100, ADOG=100, YDOG=100, JUMPJET=450, SHK=450).items(): self.assertEqual(c(u), v, u); self.assertEqual(int(R[u]['Soylent']) * 2, v, u)

    def test_light_vehicles_answer_cheap_men(self):
        """xe sung may va lo cot: ha mot GI trong 3 den 9 giay, nhung van gan nhu vo hai voi xe tang"""
        for w in ('USHMG', 'SVFlakTrackMG', 'SVMedvedGun', 'SVSentryGun', 'Vulcan2'):
            v = dps(R, w, 'flak') if R[w].get('Warhead') in R else float(R[w]['Damage']) * int(R[w].get('Burst', 1)) * 15 / float(R[w]['ROF']) * .8      # SA cua game goc: 80% len giap flak
            self.assertTrue(3 < float(R['E1']['Strength']) / v < 9, w)
        for w in ('USHMG', 'SVFlakTrackMG', 'SVMedvedGun'): self.assertLess(dps(R, w, 'medium'), 7, w)


if __name__ == '__main__': unittest.main()
