"""Kich ban AI tu sinh (tools/make_ai_teams.py): khong phe nao bi giao quan khong mua duoc. Ban day du chay khi dong goi (can INI goc)."""
import os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import make_ai_teams as M

T = open(M.AIMOD, encoding='utf8').read(); KHOI = T[T.index(M.MO):T.index(M.DONG)]; AI = M.read(M.AIMOD); RUL = M.read(os.path.join(M.ROOT, 'mod', 'rulesmod.ini'))


class AiTeams(unittest.TestCase):
    def test_ids(self):
        ids = re.findall(r'(?m)^\[(\w{8}-G)\]', T); self.assertEqual(len(ids), len(set(ids)))
        kb = re.findall(r'(?m)^(\w{8}-G)=', KHOI); self.assertEqual(len(kb), len(set(kb))); self.assertGreater(len(kb), 150)
        for k in kb: f = AI['AITriggerTypes'][k].split(','); self.assertEqual((len(f), len(f[6])), (18, 64), k); self.assertIn(f[2], M.ALL + M.SOV + M.YR)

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

    def test_every_new_unit_has_a_team(self):
        """don vi rieng cua mod (co RequiredHouses) phai co doi AI goi toi o dung phe (ban 143)"""
        co = {}
        for k, v in AI['AITriggerTypes'].items():
            f = v.split(',')
            for t in (f[1], f[14]): [co.setdefault(u, set()).add(f[2]) for _, u in M.units(AI, t)]
        for ten in ('GHOST USHMV PAHAY USPTRO CARRIER AEGIS DLPH SNIPE USCMED EURDT EUCHT PATCF BORIS SVFLMT SVMRZ SVMRZL SVBRN DTRUCK SVWHC SVTMN SVMLN SVAKL EUPRV PACSH USLCR EBVVD').split():
            r = RUL.get(ten, {}).get('RequiredHouses'); can = set(r.split(',')) if r else set(); self.assertTrue(co.get(ten), ten); self.assertFalse(can - co[ten] - {'Africans'}, (ten, can - co[ten]))

    def test_boats_wait_for_a_shipyard(self):
        """doi tau chi goi khi da co xuong: ban do khong co bien thi khong chiem cho cua doi khac"""
        for ten, _, nha, _, ds, _, _ in M.THEM:
            if any(RUL.get(u, {}).get('Naval') == 'yes' or u in ('DEST', 'HYD', 'CARRIER', 'DLPH') for _, u in ds): self.assertIn(nha, ('GAYARD', 'NAYARD', 'YAYARD'), ten)

    def test_loaded_tachira_has_room(self):
        ds = next(x for x in M.THEM if x[0] == 'Pacific Loaded Tachira')[4]; self.assertLessEqual(sum(n for n, u in ds if u != 'PATCF'), int(RUL['PATCF']['Passengers']))

    def test_ai_builds_what_the_teams_need(self):
        for b in ('USORBT', 'USARMY', 'GACWSP'): self.assertEqual(RUL[b]['AIBuildThis'], 'yes')


if __name__ == '__main__':
    unittest.main()
