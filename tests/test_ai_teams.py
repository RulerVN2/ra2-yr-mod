"""Kich ban AI tu sinh (tools/make_ai_teams.py): khong phe nao bi giao quan khong mua duoc. Ban day du chay khi dong goi (can INI goc)."""
import os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import make_ai_teams as M

T = open(M.AIMOD, encoding='utf8').read(); KHOI = T[T.index(M.MO):T.index(M.DONG)]; AI = M.read(M.AIMOD); RUL = M.read(os.path.join(M.ROOT, 'mod', 'rulesmod.ini'))


class AiTeams(unittest.TestCase):
    def test_ids(self):
        ids = re.findall(r'(?m)^\[(\w{8}-G)\]', T); self.assertEqual(len(ids), len(set(ids)))
        kb = re.findall(r'(?m)^(\w{8}-G)=', KHOI); self.assertEqual(len(kb), len(set(kb))); self.assertGreater(len(kb), 150)
        for k in kb: f = AI['AITriggerTypes'][k].split(','); self.assertEqual((len(f), len(f[6])), (18, 64), k); self.assertIn(f[2], M.ALL + M.SOV)

    def test_teams_use_units_of_their_own_house(self):
        n = 0
        for k in re.findall(r'(?m)^(\w{8}-G)=', KHOI):
            f = AI['AITriggerTypes'][k].split(',')
            for t in (f[1], f[14]):
                for _, u in M.units(AI, t):
                    d = RUL.get(u, {}); n += 1
                    if d.get('RequiredHouses'): self.assertIn(f[2], d['RequiredHouses'].split(','), f'{f[0]}: {u}')
                    self.assertNotIn(f[2], d.get('ForbiddenHouses', '').split(','), f'{f[0]}: {u}')
        self.assertGreater(n, 150)

    def test_carriers_are_not_overloaded(self):
        for ds, cho in (('SVMDV', 3), ('USBRD', 1)):
            for i, s in AI.items():
                q = {v.split(',')[1]: int(v.split(',')[0]) for k, v in s.items() if k.isdigit() and v.count(',') == 1 and v[0].isdigit()}
                for lo in ('SENGINEER', 'IVAN', 'ENGINEER'):
                    if q.get(ds) == 1 and lo in q: self.assertLessEqual(q[lo], cho, i)

    def test_ai_builds_what_the_teams_need(self):
        for b in ('USORBT', 'USARMY', 'GACWSP'): self.assertEqual(RUL[b]['AIBuildThis'], 'yes')


if __name__ == '__main__':
    unittest.main()
