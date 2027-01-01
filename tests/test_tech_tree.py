import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
try:
    import make_tech_tree as T
except ImportError:
    T = None


@unittest.skipIf(T is None, 'can pillow va numpy')
class TechTree(unittest.TestCase):
    def test_chi_lay_cong_trinh_cua_phe_minh(self):
        D = T.Du_lieu.__new__(T.Du_lieu)
        o = {'TechLevel': '1', 'Owner': 'A'}
        D.R = {'BuildingTypes': {'0': 'YARD', '1': 'POW', '2': 'FAC', '3': 'ENEMY'}, 'POW': dict(o, Prerequisite='YARD'),
               'FAC': dict(o, Prerequisite='POWER,YARD'), 'ENEMY': dict(o, Prerequisite='OTHERYARD'), 'TANK': dict(o, Prerequisite='FAC')}
        D.chung = {'POWER': ['OTHERPOW', 'POW']}
        co = D.xay_duoc('A', 'YARD')
        self.assertEqual(co, ['YARD', 'POW', 'FAC'])
        self.assertEqual(D.can('FAC', co, 'YARD'), ('POW',))
        self.assertEqual(D.can('POW', co, 'YARD'), ('YARD',))
        self.assertIsNone(D.can('ENEMY', co, 'YARD'))
        self.assertFalse(D.hop_phe('TANK', 'B'))


if __name__ == '__main__': unittest.main()
