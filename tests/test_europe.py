"""Phe European Coalition: ba nuoc cu phai giong het nhau, quan rieng khong lot sang phe khac."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from make_strings import TEXT, csf, read

R = load(os.path.join(ROOT, 'mod', 'rulesmod.ini')); EU = {'Germans', 'French', 'British'}; H = lambda u, k: set(R[u].get(k, '').split(','))


class Europe(unittest.TestCase):
    def test_one_country_shown(self):
        order = lambda c: int(R.get(c, {}).get('ListIndex', 100)); self.assertLess(order('Americans'), order('Germans')); self.assertLess(order('Germans'), 100)
        for c in ('French', 'British'): self.assertLess(order(c), 0); self.assertEqual(R[c]['RandomSelectionWeight'], '0')

    def test_countries_match(self):
        a, b, c = ({k: v for k, v in R[x].items() if k not in ('ListIndex', 'RandomSelectionWeight')} for x in ('Germans', 'French', 'British')); self.assertEqual(a, b); self.assertEqual(a, c)

    def test_locks(self):
        for u in ('MGTK', 'SREF', 'TNKD', 'SNIPE', 'GTGCAN'): self.assertEqual(H(u, 'RequiredHouses'), EU, u); self.assertNotIn('ForbiddenHouses', R[u])
        for u, v in R.items():                                              # khong duoc ghi thieu nuoc: ca ba hoac khong nuoc nao
            for k in ('RequiredHouses', 'ForbiddenHouses', 'SW.RequiredHouses'):
                if k in v: self.assertIn(H(u, k) & EU, (set(), EU), (u, k))

    def test_arbalest(self):
        A = load(os.path.join(ROOT, 'mod', 'artmod.ini')); t = R['TNKD']; self.assertEqual((t['UIName'], t['Image']), ('NOSTR:Arbalest', 'ACARB')); self.assertIn('VeteranAbilities', t)
        for n in ('acarb.vxl', 'acarb.hva', A['ACARB']['CameoPCX'], A['ACARB']['AltCameoPCX']): self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'allied', n)), n)
        for n in t['DestroyAnim'].split(','): self.assertIn(n, A); self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'die', n.lower() + '.shp')))

    def test_strings(self):
        p = os.path.join(ROOT, 'assets', 'allied', 'stringtable50.csf'); self.assertEqual(open(p, 'rb').read(), csf(TEXT)); self.assertEqual(read(csf(TEXT)), TEXT)
        for k in ('LoadScreenText.Brief', 'MenuText.Status'): self.assertIn(R['Germans'][k], TEXT)
        for k in ('UIName', 'LoadScreenText.Name', 'LoadScreenText.SpecialName', 'LoadScreenText.Brief', 'MenuText.Status'): self.assertLess(len(R['Germans'][k]), 32, k)   # game cat nhan o 31 ky tu


if __name__ == '__main__': unittest.main()
