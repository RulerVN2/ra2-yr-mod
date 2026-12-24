"""Aegis AI Tank (America, USAIT) va Hwarang Grenadier (Pacific, PAGRN): docs/USA_TIER3.md, docs/PACIFIC.md. Moc Mental Omega: Apocalypse 2000$ 1050 mau; Aeroblaze laser 60 x2; Siege Cadre 450$ 155 mau, 40 sat thuong nhip 50."""
import hashlib, os, sys, unittest
import numpy as np
from PIL import Image
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from ttk_table import damage_factor
from vanilla_grade import load as shp
R, A, AI, SND = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini', 'soundmod.ini')); F = lambda *p: os.path.join(ROOT, 'assets', *p)
f = lambda h, k: damage_factor(R, h, k)
dps = lambda w: float(R[w]['Damage']) * int(R[w].get('Burst', 1)) / float(R[w]['ROF'])


class Shared(unittest.TestCase):
    def test_registered_with_files(self):
        for u, side, d in (('USAIT', 'VehicleTypes', 'usa_t3'), ('PAGRN', 'InfantryTypes', 'pacific'), ('PAGRNC', 'InfantryTypes', 'pacific')):
            self.assertIn(u, R[side].values()); a = A[R[u]['Image']]
            for k in ('CameoPCX', 'AltCameoPCX'): self.assertEqual(Image.open(F(d, a[k])).size, (60, 48))
            for k in ('Primary', 'ElitePrimary', 'Secondary', 'EliteSecondary'):
                if k not in R[u]: continue
                w = R[R[u][k]]; self.assertIn(R[u][k], R['WeaponTypes'].values()); self.assertIn(w['Warhead'], R['Warheads'].values()); self.assertIn(w['Projectile'], R)
                self.assertTrue(all(os.path.isfile(F('sound', n.lstrip('$') + '.wav')) for n in SND[w['Report']]['Sounds'].split()), w['Report'])

    def test_ai_uses_them(self):
        t = [v for s in AI.values() for v in s.values()]; self.assertTrue(any(v.endswith(',USAIT') for v in t)); self.assertTrue(any(v.endswith(',PAGRN') for v in t)); self.assertEqual(R['USLRLAB']['AIBuildThis'], 'yes')


class Aegis(unittest.TestCase):
    def test_tier_four_after_laser_tech(self):
        u = R['USAIT']; self.assertEqual((u['Owner'], u['RequiredHouses'], u['Prerequisite'], u['TechLevel']), ('Americans', 'Americans', 'GAWEAP,GATECH,USLRLAB', '9'))
        self.assertGreater(int(u['Cost']), int(R['USM1']['Cost'])); self.assertTrue(800 <= int(u['Strength']) <= 1050); self.assertEqual((u['Armor'], u['Speed'], u['ImmuneToPsionics'], u['SelfHealing']), ('heavy', '5', 'yes', 'yes'))

    def test_red_laser_for_ground_missiles_for_air(self):
        for k in ('Primary', 'ElitePrimary'):
            w = R[R['USAIT'][k]]; p = R[w['Projectile']]; self.assertEqual((w['IsLaser'], w['Burst'], p['AA'], p['AG']), ('yes', '2', 'no', 'yes')); r, g, b = map(int, w['LaserInnerColor'].split(',')); self.assertGreater(r, 8 * max(g, b))
        for k in ('Secondary', 'EliteSecondary'): w = R[R['USAIT'][k]]; p = R[w['Projectile']]; self.assertEqual((p['AA'], p['AG']), ('yes', 'no')); self.assertNotIn('CanTarget', w)
        h = 'USAegisWH'; self.assertGreater(f(h, 'heavy'), f(h, 'none')); self.assertLess(f(h, 'steel'), .6)

    def test_linebacker_stays_the_anti_air_specialist(self): self.assertLess(1.8 * dps('USAegisMissile'), dps('USLBMissile')); self.assertLess(float(R['USAegisMissile']['Range']), float(R['USLBMissile']['Range']))

    def test_damage_per_dollar_no_better_than_abrams(self): self.assertLess(dps('USAegisLaser') / int(R['USAIT']['Cost']), 1.1 * float(R['M1120']['Damage']) / float(R['M1120']['ROF']) / int(R['USM1']['Cost']) if 'M1120' in R else 1)

    def test_lasers_leave_both_shoulders(self):
        a = A['USAIT']; x, y, z = map(int, a['PrimaryFireFLH'].split(',')); self.assertGreater(y, 80); self.assertGreater(z, 200); self.assertEqual(len({a[f'SecondaryFireFLH.Burst{i}'] for i in range(3)}), 3)

    def test_voxel_locked(self):
        import json
        q = json.load(open(os.path.join(ROOT, 'tools', 'fit_units.json')))['vxl']
        for n in ('usait', 'usaittur'): self.assertEqual(q[n][0], hashlib.sha256(open(F('usa_t3', n + '.vxl'), 'rb').read()).hexdigest()[:16])
        for n in R['USAIT']['DestroyAnim'].split(','): self.assertIn(n, R['Animations'].values()); self.assertTrue(os.path.isfile(F('die', n.lower() + '.shp')))


class Hwarang(unittest.TestCase):
    def test_tier_two_line_infantry(self):
        u = R['PAGRN']; self.assertEqual((u['Owner'], u['RequiredHouses'], u['Prerequisite'], u['Cost'], u['Armor']), ('Alliance', 'Alliance', 'GAPILE,GAAIRC', '400', 'flak')); self.assertTrue(130 <= int(u['Strength']) <= 155); self.assertEqual(A['PAGRN']['Crawls'], 'no')

    def test_good_against_soldiers_and_houses_not_tanks(self):
        for h in ('PAGrenadeWH', 'PAGrenadeCryoWH'): self.assertGreater(f(h, 'none'), 1); self.assertGreater(f(h, 'wood'), 1); self.assertLess(max(f(h, k) for k in ('medium', 'heavy')), .35); self.assertLessEqual(float(R[h]['CellSpread']), 1); self.assertNotEqual(R[h].get('AffectsAllies'), 'no')
        p = R['PAGrenadeArc']; self.assertEqual((p['Arcing'], p['AA'], p['AG']), ('yes', 'no', 'yes')); self.assertLess(float(R['PAGrenade']['Range']), 8)

    def test_nexus_version_only_adds_cold(self):
        s = R['PACryoShellsSW']; self.assertEqual((s['Convert2.From'], s['Convert2.To']), ('PAGRN', 'PAGRNC')); a, b = R['PAGRN'], R['PAGRNC']; self.assertEqual(b['TechLevel'], '-1')
        self.assertEqual({k for k in {**a, **b} if a.get(k) != b.get(k)}, {'Primary', 'ElitePrimary', 'TechLevel'})
        for k in ('Primary', 'ElitePrimary'): x, y = R[a[k]], R[b[k]]; self.assertEqual([x[q] for q in ('Damage', 'ROF', 'Range')], [y[q] for q in ('Damage', 'ROF', 'Range')]); self.assertEqual((y['ExtraWarheads'], y['ExtraWarheads.DamageOverrides']), ('PAChillWideWH', '0'))
        self.assertEqual(R['PAGrenadeWH']['Verses'], R['PAGrenadeCryoWH']['Verses'])

    def test_sprite_is_as_big_as_other_soldiers(self):
        h = lambda p: float(np.mean([np.ptp(np.nonzero((q != 0) & (q != 12))[0]) + 1 for q in shp(p)[:8]])); s = shp(F('pacific', 'pagrn.shp')); self.assertEqual(len(s), 394)
        self.assertAlmostEqual(h(F('pacific', 'pagrn.shp')), h(F('usa_t1', 'usrngr.shp')), delta=3); self.assertTrue(all((q[:197] != 0).any() for q in s[:197])); self.assertTrue(any(((q >= 16) & (q < 32)).sum() > 12 for q in s[:8]))


if __name__ == '__main__': unittest.main()
