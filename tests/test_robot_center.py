"""Robot Control Center: nha cap 2 rieng cua Pacific, noi Air Force Command voi cap 3 (docs/PACIFIC.md)."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import make_ai_teams as M

R = M.read(os.path.join(M.ROOT, 'mod', 'rulesmod.ini')); AI = M.read(M.AIMOD)


class RobotCenter(unittest.TestCase):
    def test_only_pacific_builds_it(self):
        for u in ('GAROBO', 'ROBO'): self.assertEqual((R[u]['Owner'], R[u]['RequiredHouses']), ('Alliance', 'Alliance')); self.assertNotIn('ForbiddenHouses', R[u])
        self.assertEqual(R['USROBO']['Prerequisite'], 'GAWEAP,RADAR')                                  # xe cua My khong can nha nay

    def test_tier_two_link(self):
        b, us = R['GAROBO'], R['USORBT']; self.assertEqual((b['Prerequisite'], b['Cost'], b['Strength']), ('GACNST,POWER,GAAIRC', us['Cost'], us['Strength'])); self.assertLess(int(b['TechLevel']), int(R['PACRYO']['TechLevel']))
        need = {k for k, d in R.items() if 'GAROBO' in d.get('Prerequisite', '').split(',')}; self.assertEqual(need, {'PAZEP', 'PABFR', 'PACRYO'})
        for u in ('PAFBK', 'PAGRN', 'PACSH', 'PAMISC'): self.assertIn('GAAIRC', R[u]['Prerequisite'])      # con quan cap 2 khac de choi khi chua xay

    def test_ai_teams_follow(self):
        for v in AI['AITriggerTypes'].values():
            f = v.split(',')
            if f[5] == 'GAROBO': self.assertEqual(f[2], 'Alliance', f[0])
            if any(u == 'ROBO' for t in (f[1], f[14]) for _, u in M.units(AI, t)): self.assertEqual(f[2], 'Alliance', f[0])


if __name__ == '__main__':
    unittest.main()
