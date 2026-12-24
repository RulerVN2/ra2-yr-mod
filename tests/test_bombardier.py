"""Bombardier: linh phao nang co khien, tier 2, chi Eastern Bastion co (docs/SOVIET.md)."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import vanilla_grade as G
from ttk_table import damage_factor
from veterancy_table import load
R, A, SND, AI, DEV = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini', 'aimod.ini', 'dev/test.ini')); SV = os.path.join(ROOT, 'assets', 'soviet')
B = R['SVBMB']; GUNS = ('SVBmbGun', 'SVBmbGunE', 'SVBmbHouse', 'SVBmbHouseE'); dps = lambda w, a: float(R[w]['Damage']) / float(R[w]['ROF']) * damage_factor(R, R[w]['Warhead'], a)


class Bombardier(unittest.TestCase):
    def test_eastern_bastion_tier_2(self):
        self.assertEqual((B['RequiredHouses'], B['Prerequisite'], B['TechLevel'], B['Cost']), ('Africans,Arabs', 'NAHAND,NARADR', '5', '650')); self.assertLessEqual(set(B['RequiredHouses'].split(',')), set(B['Owner'].split(',')))

    def test_slow_and_tough(self):
        self.assertEqual((B['Speed'], B['Armor'], B['Crushable'], B['Strength']), ('3', 'plate', 'no', '260')); s = R['SVBmbShieldAE']
        self.assertEqual((B['AttachEffect.AttachTypes'], s['DiscardOn'], s['Duration']), ('SVBmbShieldAE', 'move,entry', '-1')); self.assertIn('SVBmbShieldAE', R['AttachEffectTypes'].values()); self.assertGreater(int(B['AttachEffect.RecreationDelays']), 0, 'neu khong se mat khien vinh vien sau khi buoc di')
        self.assertTrue(1.2 <= float(s['ArmorMultiplier']) <= 1.4); self.assertNotIn('Animation', s, 'khong them vong sang')

    def test_good_against_armour_and_defences_weak_against_men(self):
        for w in GUNS:
            self.assertLess(dps(w, 'flak'), dps(w, 'medium') * .4); self.assertGreater(dps(w, 'defense'), dps(w, 'steel') * 2)
            for a in ('aircraft', 'airship'): self.assertEqual(dps(w, a), 0)
        self.assertTrue(1.2 < dps('SVBmbGun', 'medium') / dps('USAT', 'medium') < 1.5); self.assertTrue(1.2 < dps('SVBmbGunE', 'medium') / dps('SVBmbGun', 'medium') < 1.45); self.assertNotIn('FIREPOWER', B['EliteAbilities']); self.assertLess(dps('SVBmbHouse', 'medium'), dps('SVBmbGun', 'medium') * .75)

    def test_weapons(self):
        for w in GUNS: self.assertIn(w, R['WeaponTypes'].values()); self.assertEqual((R[w]['Warhead'], R[w]['Projectile'], R[w]['Report']), ('SVBmbWH', 'TankShot', 'SVBombardierAttack'))
        self.assertIn('SVBmbWH', R['Warheads'].values()); self.assertIn('SVBombardierAttack', SND); self.assertEqual((B['OccupyWeapon'], B['EliteOccupyWeapon']), GUNS[2:])
        for w in GUNS[:2]:
            n = R[w]['Anim'].split(','); self.assertEqual([int(x[2:]) for x in n], list(range(0, 32, 4)), 'tam huong, tu bac theo chieu kim dong ho')
            for x in n: self.assertTrue(os.path.exists(os.path.join(ROOT, 'assets', 'fx', x.lower() + '.shp')), x)

    def test_art(self):
        f = G.load(os.path.join(SV, 'svbmb.shp')); self.assertEqual(len(f), 394); self.assertEqual(A['SVBMB']['Sequence'], 'SVTroopSeq'); self.assertTrue(all(x.any() for x in f[:197]))
        for i in range(8): self.assertTrue(((f[i] >= 16) & (f[i] < 32)).sum() > 12, ('mau phe', i))
        self.assertGreater(max(int((f[i] != f[80]).sum()) for i in range(83, 86)), 60, 'giat lui va khoi phut phai thay duoc'); h = G.load(os.path.join(SV, 'svbmh.shp')); self.assertEqual(int(A['SVBMH']['End']), len(h) - 1); self.assertIn('SVBMH', R['Animations'].values())
        for x in h: self.assertFalse(x[0].any() or x[-1].any() or x[:, 0].any() or x[:, -1].any())
        for k in ('CameoPCX', 'AltCameoPCX'): self.assertTrue(os.path.exists(os.path.join(SV, A['SVBMB'][k])))

    def test_computer_uses_it(self):
        for t, h in (('0F71A008-G', 'Africans'), ('0F71A009-G', 'Arabs')):
            v = AI['AITriggerTypes'][t].split(','); self.assertEqual((len(v), v[2], v[5]), (18, h, 'NARADR')); f = AI[v[1]]['TaskForce']; self.assertIn(v[1], AI['TeamTypes'].values()); self.assertIn(f, AI['TaskForces'].values()); self.assertEqual(AI[f]['0'], '3,SVBMB')
        self.assertIn('SVBMB', DEV['SVTestArmySW']['Deliver.Types'].split(','))


if __name__ == '__main__': unittest.main()
