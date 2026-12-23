"""Commissariat, Field Bunker, Volt Trooper, Flame Trooper va Firebrand (docs/SOVIET.md)."""
import os, re, struct, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import vanilla_grade as G
from ttk_table import damage_factor
from veterancy_table import load
R, A, SND, AI, DEV = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini', 'aimod.ini', 'dev/test.ini')); SV = os.path.join(ROOT, 'assets', 'soviet')
C, B, P, V, F, T = (R[k] for k in ('SVCOMM', 'SVBNKF', 'SVFieldBunkerSW', 'SVVOLT', 'SVBRAND', 'SVFLMT')); SOV = {'Russians', 'Confederation', 'Africans', 'Arabs'}; dps = lambda w: float(R[w]['Damage']) / float(R[w]['ROF'])


class Commissariat(unittest.TestCase):
    def test_gates_like_the_field_bureau(self):
        self.assertEqual((C['Cost'], C['Strength'], C['Armor'], C['Power'], C['TechLevel'], C['Adjacent'], C['BuildLimit']), ('800', '1000', 'wood', '-50', '3', '2', '1')); self.assertEqual(set(C['Prerequisite'].split(',')), {'NAHAND', 'NACNST'})
        for u in ('SHK', 'SVVOLT', 'SVBRAND', 'SVFLMT'): self.assertEqual(R[u]['Prerequisite'], 'NAHAND,SVCOMM', u)
        self.assertNotIn('Prerequisite', R['NABNKR'], 'Battle Bunker mo khoa nhu ban goc')
        for k in ('Owner', 'RequiredHouses'): self.assertEqual(set(C[k].split(',')), SOV)
        self.assertIn('SVCOMM', R['BuildingTypes'].values())

    def test_computer_players_build_it(self):
        """khong co dong nay may mat Tesla Trooper va linh rieng"""
        self.assertEqual((C['AIBuildThis'], C['AIBasePlanningSide']), ('yes', '1'))

    def test_russia_swaps_tesla_trooper_for_volt(self):
        self.assertEqual((R['SHK']['ForbiddenHouses'], V['RequiredHouses'], F['RequiredHouses']), ('Russians', 'Russians', 'Confederation'))
        self.assertEqual(set(T['RequiredHouses'].split(',')) | set(F['RequiredHouses'].split(',')), SOV); self.assertFalse(set(T['RequiredHouses'].split(',')) & set(F['RequiredHouses'].split(',')), 'moi nuoc dung mot loai linh phun lua')
        for u in ('SVVOLT', 'SVBRAND', 'SVFLMT'): self.assertIn(u, R['InfantryTypes'].values()); self.assertEqual((R[u]['AllowedToStartInMultiplayer'], R[u]['Owner'].count(',')), ('no', 3))

    def test_computer_teams(self):
        T = AI['AITriggerTypes']
        for t, team, tf, u, h in (('0F71A001-G', '0F71A011-G', '0F71A021-G', 'SVVOLT', 'Russians'), ('0F71A002-G', '0F71A012-G', '0F71A022-G', 'SVBRAND', 'Confederation'), ('0F71A003-G', '0F71A013-G', '0F71A023-G', 'SVFLMT', 'Africans'), ('0F71A004-G', '0F71A013-G', '0F71A023-G', 'SVFLMT', 'Arabs')):
            v = T[t].split(','); self.assertEqual((len(v), v[1], v[2], v[4], v[5]), (18, team, h, '1', 'SVCOMM')); self.assertEqual(len(v[6]), 64); self.assertEqual(AI[team]['TaskForce'], tf); self.assertIn(u, AI[tf]['0'])
            self.assertIn(team, AI['TeamTypes'].values()); self.assertIn(tf, AI['TaskForces'].values())


class FieldBunker(unittest.TestCase):
    def test_flak_trooper_can_garrison(self):
        q = R['FLAKT']; self.assertEqual((q['Occupier'], q['OccupyPip']), ('yes', 'PersonWhite')); self.assertGreater(float(R[q['OccupyWeapon']]['Range']), 5)
        for k in ('OccupyWeapon', 'EliteOccupyWeapon'): w = R[q[k]]; self.assertIn(q[k], R['WeaponTypes'].values()); self.assertEqual((w['Warhead'], w['Projectile']), ('FlakTWH', 'InvisibleHigh')); self.assertIn('OccupantAnim', w)
        self.assertAlmostEqual(dps('SVUCFlak'), dps('FlakGuyGun'))
        for b in ('NABNKR', 'SVBNKF'): self.assertNotIn('CanBeOccupiedBy', R[b])

    def test_power(self):
        self.assertEqual(C['SuperWeapon'], 'SVFieldBunkerSW'); self.assertEqual((P['Type'], P['Deliver.Types'], P['Money.Amount'], P['RechargeTime'], P['SW.AITargeting']), ('UnitDelivery', 'SVBNKF', '-800', '5.5', 'None'))
        for d in P['SW.Designators'].split(','): self.assertEqual(R[d]['DesignatorRange'], '9', d)
        self.assertIn('SVFieldBunkerSW', R['SuperWeaponTypes'].values()); self.assertIn(P['SW.Sound'], SND)

    def test_bunker_matches_the_battle_bunker_and_is_not_buildable(self):
        self.assertEqual([B[k] for k in ('Strength', 'Armor')], [R['NABNKR'][k] for k in ('Strength', 'Armor')]); self.assertGreater(int(B['TechLevel']), 10); self.assertEqual((B['CanBeOccupied'], B['CanOccupyFire'], B['InitialPayload.Types'], B['InitialPayload.Nums']), ('yes', 'yes', 'E2', '2'))
        self.assertLess(int(B['Soylent']), 800, 'ban ham khong duoc lai')

    def test_four_states(self):
        """game chon khung 2 va 3 khi co linh ben trong"""
        b, mk = G.load(os.path.join(SV, 'ngsbnk.shp')), G.load(os.path.join(SV, 'ngsbnkmk.shp')); self.assertEqual((len(b), len(mk)), (8, 50)); self.assertEqual(b.shape[1:], mk.shape[1:])
        for i, j in ((0, 1), (0, 2), (1, 3), (2, 3)): self.assertTrue((b[i] != b[j]).any(), (i, j))
        q = b[0][b[0] > 0]; self.assertTrue(.025 < ((q >= 16) & (q < 32)).mean() < .10); self.assertTrue((mk[24] == b[0]).mean() > .98); h, w = b[0].shape; a = A['NASBNK']
        for k in range(int(B['MaxNumberOccupants'])): x, y = map(int, a[f'MuzzleFlash{k}'].split(',')); self.assertTrue((b[2][h // 2 + y - 3:h // 2 + y + 4, w // 2 + x - 3:w // 2 + x + 4] > 0).any(), k)


class Troops(unittest.TestCase):
    def test_volt_is_better_but_dearer(self):
        self.assertGreater(int(V['Cost']), 500); self.assertGreater(int(V['Strength']), int(R['SHK']['Strength'])); self.assertTrue(1.1 < dps('SVVoltBolt') / (50 / 60) < 1.4)
        self.assertGreater(dps('SVVoltBoltE'), dps('SVVoltBolt')); self.assertEqual((R['SVVoltP']['ShrapnelWeapon'], R['SVVoltP']['ShrapnelCount'], R['SVVoltPE']['ShrapnelCount']), ('SVVoltArc', '1', '2')); self.assertLess(int(R['SVVoltArc']['Damage']), 30)
        f = lambda h, a: damage_factor(R, h, a); self.assertGreater(f('SVVoltWH', 'medium'), f('Shock', 'medium')); self.assertLess(f('SVVoltWH', 'none'), f('Shock', 'none')); self.assertEqual((V['Sensors'], V['SensorsSight']), ('yes', '7')); self.assertIn('SVVTH', R['Animations'].values()); self.assertEqual(int(A['SVVTH']['End']), len(G.load(os.path.join(SV, 'svvth.shp'))) - 1)

    def test_firebrand_burns_infantry_not_tanks(self):
        f = lambda a: damage_factor(R, 'SVFlameWH', a); self.assertGreaterEqual(min(map(f, ('none', 'flak', 'plate'))), 1.2); self.assertLessEqual(max(map(f, ('light', 'medium', 'heavy'))), .2); self.assertTrue(.5 < f('defense') < .8)
        self.assertAlmostEqual(dps('SVFlameJet'), 1.); self.assertLess(float(R['SVFlameJet']['Range']), 5.5); self.assertLess(int(F['Cost']), int(V['Cost'])); self.assertGreater(int(F['Speed']), int(T['Speed'])); self.assertGreater(int(T['Speed']), int(V['Speed']))

    def test_only_the_latin_flame_leaves_burning_ground(self):
        self.assertEqual((T['Primary'], F['Primary']), ('SVFlameJet', 'SVNapalmJet')); self.assertNotIn('RadLevel', R['SVFlameJet']); w = R['SVNapalmJet']; self.assertEqual((w['RadType'], w['ExtraWarheads']), ('SVNapalmRad', 'SVFireSpreadWH')); self.assertLess(dps('SVNapalmJet'), dps('SVFlameJet')); self.assertLess(int(F['Strength']), int(T['Strength'])); self.assertGreater(int(F['Cost']), int(T['Cost']))
        for h in ('SVFlameWH', 'SVNapalmJetWH', 'SVMorzhWH', 'SVMorzhNapalmWH', 'SVNapalmWH'): self.assertLessEqual(damage_factor(R, h, 'flame'), .05, h)          # linh phun lua khong tu chet chay
        self.assertEqual(damage_factor(R, 'SVVoltWH', 'flame'), damage_factor(R, 'SVVoltWH', 'flak'))

    def test_art_and_sound(self):
        for u in ('SVVOLT', 'SVBRAND', 'SVFLMT'): self.assertEqual(struct.unpack('<4H', open(os.path.join(SV, u.lower() + '.shp'), 'rb').read(8))[3], 394); self.assertIn('Cameo', A[u])
        self.assertEqual(A['SVFJT']['Trailer'], 'SVFPF')
        for n in ('SVFPF', 'SVFHX'): self.assertIn(n, R['Animations'].values()); self.assertEqual(int(A[n]['End']), len(G.load(os.path.join(SV, n.lower() + '.shp'))) - 1, n)
        for w in ('SVVoltBolt', 'SVVoltBoltE', 'SVVoltArc', 'SVFlameJet', 'SVFlameJetE', 'SVNapalmJet', 'SVNapalmJetE'): self.assertIn(w, R['WeaponTypes'].values())
        for s in ('SVVoltAttack', 'SVFlameAttack', 'SVBunkerDrop'):
            for w in re.findall(r's\w+\d', SND[s]['Sounds']): self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'sound', w + '.wav')), w)
        for f in (A['NASCOM']['CameoPCX'], P['SidebarPCX']): self.assertTrue(os.path.isfile(os.path.join(SV, f)), f)

    def test_dev_buttons(self):
        for s in ('SVTestBaseSW', 'SVTestArmySW'): self.assertIn(s, DEV['SuperWeaponTypes'].values()); self.assertEqual(set(DEV[s]['SW.RequiredHouses'].split(',')), SOV); self.assertTrue(os.path.isfile(os.path.join(ROOT, 'mod', 'dev', DEV[s]['SidebarPCX'])))
        self.assertIn('SVCOMM', DEV['SVTestBaseSW']['Deliver.Types']); self.assertLessEqual({'SVVOLT', 'SVFLMT', 'SVBRAND', 'FLAKT'}, set(DEV['SVTestArmySW']['Deliver.Types'].split(',')))


if __name__ == '__main__': unittest.main()
