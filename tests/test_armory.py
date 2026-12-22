"""Mo dau tran va Armory: xay som duoc nhung khong bo qua duoc nha dien; chuoi support power dung cap."""
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(__file__), '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import veterancy_table as T  # noqa: E402
import vanilla_grade as G  # noqa: E402

R = T.load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))
A = T.load(os.path.join(ROOT, 'mod', 'artmod.ini'))
pre = lambda k: set(R[k]['Prerequisite'].split(','))
asset = lambda f: G.load(os.path.join(ROOT, 'assets', 'usa_t1', f))


class Opening(unittest.TestCase):
    def test_yard_alone_opens_barracks_and_refinery(self):
        for yard, *first in (('GACNST', 'GAPILE', 'GAREFN'), ('NACNST', 'NAHAND', 'NAREFN'), ('YACNST', 'YABRCK', 'YAREFN')):
            self.assertEqual([pre(b) for b in first], [{yard}] * 2)
            self.assertGreaterEqual(int(R[yard]['Power']), 50 + 10)                        # Lo quang 50, Barracks 10

    def test_power_plant_still_required_for_the_rest(self):
        for b in ('GAWEAP', 'NAWEAP', 'YAWEAP', 'AMRADR', 'GAAIRC', 'NARADR', 'NAPSIS', 'NASAM', 'NAFLAK', 'YAGGUN', 'USARMY'):
            self.assertIn('POWER', pre(b), b)


class Armory(unittest.TestCase):
    def test_unlocks(self):
        for u in ('USCMED', 'USMTR'):
            self.assertEqual(pre(u), {'GAPILE', 'USARMY'})
        self.assertNotIn('RADAR', pre('USARMY'))

    def test_powers_registered_and_exclusive(self):
        b = R['USARMY']; sw = [b['SuperWeapon'], b['SuperWeapon2'], b['SuperWeapons']]
        self.assertLessEqual(set(sw), set(R['SuperWeaponTypes'].values()) | registered('SuperWeaponTypes'))
        self.assertEqual(R[sw[0]]['SW.NegBuildings'], R[sw[1]]['SW.AuxBuildings'])           # khong bao gio co ca hai
        self.assertEqual(R[sw[2]]['SW.Shots'], '1')

    def test_resupply_helps_own_side_only(self):
        for s in ('USResupplySW', 'USResupply2SW'):
            wh = R[R[s]['SW.Warhead']]; ae = R[wh['AttachEffect.AttachTypes']]
            self.assertLess(int(R[s]['SW.Damage']), 0)
            self.assertEqual((wh['ApplyModifiersOnNegativeDamage'], wh['AffectsEnemies']), ('yes', 'no'))
            self.assertEqual(wh['Verses'].split(',')[6:], ['0%'] * 5)                      # khong sua cong trinh
            self.assertEqual(wh['CellSpread'], R[s]['Range'])
            self.assertLess(float(ae['ROFMultiplier']), 1)

    def test_cursor_names_exist(self):
        known = {'Paradrop', 'Chronosphere', 'IronCurtain', 'AirStrike', 'PsychicReveal', 'UnitRepair', 'InfantryHeal'}   # [MouseCursors] cua Ares, phan biet hoa thuong
        for k, v in R.items():
            if v.get('SW.Warhead') and v.get('SW.ShowCameo', 'yes') == 'yes' and 'Cursor' in v: self.assertIn(v['Cursor'], known, k)

    def test_art(self):
        for f, n in (('ggarmy', 6), ('ggarmy_a', 96), ('ggarmymk', 60)):
            self.assertEqual(asset(f + '.shp').shape, (n, 200, 176))
        fx, ring = asset('ussupd.shp'), A['USSUPD']; self.assertEqual(int(ring['End']) + 1, len(fx))
        xs = (fx == 33).any(axis=(0, 1)).nonzero()[0]
        self.assertAlmostEqual((xs[-1] - xs[0]) / 2, 2.5 * 30 * 2**.5, delta=6)                # vong sang khop ban kinh that
        self.assertFalse(fx[:, 0].any() or fx[:, -1].any() or fx[:, :, 0].any() or fx[:, :, -1].any())
        self.assertEqual(len(asset('ussupb.shp')), int(A['USSUPB']['LoopEnd']))


def registered(name):
    """T.load gop cac dong '+=' ve mot khoa, nen doc lai danh sach tu file"""
    out, on = set(), False
    for l in open(os.path.join(ROOT, 'mod', 'rulesmod.ini'), encoding='utf-8'):
        if l.startswith('['): on = l.startswith(f'[{name}]')
        elif on and l.startswith('+='): out.add(l[2:].split(';')[0].strip())
    return out


if __name__ == '__main__':
    unittest.main()
