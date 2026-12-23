"""Sung truong ban vao xe tang phai yeu, nhung van tu ban tra duoc. Bang so: docs/BALANCE.md."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
R = load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))
RIFLES = {'RifleWH': 'M60 M60E M1Carbine M1CarbineE CRM60 USM4 USM4E', 'RifleDepWH': 'Para ParaE', 'RifleBldWH': 'UCPara UCElitePara UCM1Carbine UCEliteM1Carbine', 'PTBuck': 'PTPump PTPumpE'}
WARHEADS = set(RIFLES) | {'SAFlame', 'SSABFlame'}
# sat thuong moi giay cua 10 linh, truoc khi nhan giap (so goc cua game: Damage / ROF x 15, trong nha x 1.32)
RAW = {'RifleWH': 112.5, 'RifleDepWH': 250, 'RifleBldWH': 396, 'SAFlame': 250, 'SSABFlame': 831, 'PTBuck': 429}


def verses(h): return [float(x.strip().rstrip('%')) for x in R[h]['Verses'].split(',')]


class Balance(unittest.TestCase):
    def test_rifles_use_their_own_warhead(self):
        for h, ws in RIFLES.items():
            self.assertIn(h, R['Warheads'].values())
            for w in ws.split(): self.assertEqual(R[w]['Warhead'], h, w)

    def test_bunker_guns_stay_ahead_of_rifles(self):
        """SA, SSA dung cho lo cot, Sentry Gun, Gattling: van an xe tot hon sung truong"""
        for h in ('SA', 'SSA'): self.assertTrue(all(a >= b for a, b in zip(verses(h)[3:6], verses('RifleWH')[3:6])), h)

    def test_weak_against_tanks_but_still_fires(self):
        for h in WARHEADS:
            v = verses(h); self.assertEqual(len(v), 11, h); self.assertTrue(all(x > 2 for x in v), h); self.assertGreaterEqual(v[0], 100, h)
            self.assertTrue(v[5] <= v[4] <= v[3] <= 40 and v[4] <= 15, h)

    def test_rocketeer_only_slightly_weaker(self):
        for w in ('20mm', '20mmE'): self.assertEqual(R[w]['Warhead'], 'RocketeerWH')
        self.assertIn('RocketeerWH', R['Warheads'].values()); self.assertEqual(verses('RocketeerWH')[3:6], [50, 30, 30])

    def test_ten_riflemen_need_seconds_not_moments(self):
        for h, raw in RAW.items(): self.assertGreater(400 / (raw * verses(h)[5] / 100), 7, h)          # Rhino 400 mau


class LaserUpgrade(unittest.TestCase):
    def test_robot_laser_beats_its_gun(self):
        """Laser Tech Center phai lam Robot Tank manh len ca tung phat lan tung giay (phao goc: 65 / nhip 60 / tam 5)"""
        w = R['USRoboLaser']; d = float(w['Damage'].split(';')[0]); self.assertGreater(d, 65 * 1.15); self.assertTrue(1.3 < d * .95 / float(w['ROF']) / (65 / 60) < 1.6); self.assertGreater(float(w['Range']), 5)


if __name__ == '__main__': unittest.main()
