import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
import make_ai_teams as M

R = M.read(os.path.join(M.ROOT if hasattr(M, 'ROOT') else os.path.join(os.path.dirname(__file__), '..'), 'mod', 'rulesmod.ini'))


class Garrison(unittest.TestCase):
    def test_anti_tank_infantry_can_garrison(self):
        for unit in ('GGI', 'USTHNT', 'YXBOW', 'FLAKT'):
            q = R[unit]; self.assertEqual((q['Occupier'], q['OccupyPip']), ('yes', 'PersonWhite'), unit)
            for key in ('OccupyWeapon', 'EliteOccupyWeapon'):
                w = R[q[key]]; self.assertIn(q[key], R['WeaponTypes'].values(), q[key])
                self.assertEqual((w['Range'], w['Projectile']), ('6', 'InvisibleHigh'), q[key]); self.assertIn('OccupantAnim', w)


if __name__ == '__main__': unittest.main()
