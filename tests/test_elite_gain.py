"""Tinh nhue manh len vua phai va deu tay (docs/VETERANCY.md): moi khau sung x1,25 den x1,6, Mental Omega la x1,4."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import elite_gain as E
from veterancy_table import abil, load

GOC = os.environ.get('RULESMD'); D = load(*([GOC] if GOC else []), os.path.join(os.path.dirname(E.__file__), '..', 'mod', 'rulesmod.ini'))


class EliteGain(unittest.TestCase):
    def test_every_gun(self):
        D['General'].setdefault('VeteranCombat', '1.4'); n = 0; mien = set(sum(E.MIEN.values(), []))
        for u, s in D.items():
            if u in mien or not s.get('Owner') or 'ElitePrimary' not in s: continue
            for k, w, x in E.he_so(D, u): n += 1; self.assertTrue(E.MIN <= x <= E.MAX, f'{u} {k} {w} x{x:.2f}')
        self.assertGreater(n, 50)

    def test_big_vehicles_repair_themselves_when_elite(self):
        for u in ('PATCF', 'PABFR', 'USAIT', 'EBVVD', 'SVTMN', 'SVAKL', 'SVMLN', 'EUPRV', 'PACSH', 'USLCR', 'LTPRN'): self.assertIn('SELF_HEAL', abil(D[u], 'EliteAbilities'), u)


if __name__ == '__main__':
    unittest.main()
