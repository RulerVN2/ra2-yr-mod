"""Chieu ho tro cua Eastern Bastion (docs/SUPPORT_POWERS.md)."""
import os, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from ttk_table import damage_factor
from vanilla_grade import load as shp
from veterancy_table import load
R, A, SND = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini')); EB = os.path.join(ROOT, 'assets', 'ebloc'); L = lambda v: [x.strip() for x in v.split(';')[0].split(',') if x.strip()]
O = {'EBTrainSW': 'SVCOMM', 'EBReinfSW': 'NARADR', 'EBReinfCSW': 'NARADR', 'EBDroneSW': 'EBNHRT', 'EBDroneCSW': 'EBNHRT', 'EBMinibotSW': 'EBNHRT', 'EBEnchantSW': 'EBNCNV'}; P = 'DetonateOnAllMapObjects'


class EasternPowers(unittest.TestCase):
    def test_each_power_sits_on_its_building(self):
        for k, b in O.items():
            s = R[k]; self.assertIn(k, R['SuperWeaponTypes'].values()); own = [n for n, v in R.items() if k in sum((L(v.get(q, '')) for q in ('SuperWeapon', 'SuperWeapon2', 'SuperWeapons')), [])]; self.assertEqual(own, [b], k)
            self.assertEqual(s['SW.RequiredHouses'], 'Africans,Arabs', k); self.assertTrue(os.path.exists(os.path.join(EB, s['SidebarPCX'])), k); self.assertNotIn('SW.AutoFire', s)
        self.assertEqual(set(L(R['SVFieldBunkerSW']['SW.RequiredHouses'])), {'Russians'}); self.assertIn('EBNuclearUpgradeSW', L(R['EBNCNV']['SuperWeapons']))

    def test_cost_and_recharge(self):
        """gia va hoi da chot voi tac gia mod, so theo Mental Omega"""
        for k, m, t in (('Reinf', 500, 5), ('Drone', 1200, 7), ('Minibot', 1000, 5), ('Enchant', 1000, 6.5)): s = R[f'EB{k}SW']; self.assertEqual((s['Money.Amount'], float(s['RechargeTime'])), (str(-m), t), k)
        self.assertNotIn('Money.Amount', R['EBTrainSW']); self.assertEqual(R['EBTrainSW']['RechargeTime'], '5')

    def test_converter_swaps_in_the_better_version(self):
        for k, doi in (('Reinf', {'Detonate.Weapon'}), ('Drone', {'EMPulse.WeaponIndex'})):
            a, b = R[f'EB{k}SW'], R[f'EB{k}CSW']; self.assertEqual((a['SW.NegBuildings'], b['SW.AuxBuildings']), ('EBNCNV', 'EBNCNV')); self.assertEqual({x for x in {*a, *b} if a.get(x) != b.get(x)}, doi | {'SW.NegBuildings', 'SW.AuxBuildings'}, k)

    def test_training_only_discounts_infantry(self):
        b = R[R['EBTrainSW']['LimboDelivery.Types']]; self.assertIn('EBTRAINB', R['BuildingTypes'].values()); self.assertEqual((b['FactoryPlant'], float(b['InfantryCostBonus']), b['AutoDeath.AfterDelay'], b['AutoDeath.Behavior'], b['KeepAlive'], b['TechLevel']), ('yes', .8, '675', 'vanish', 'no', '-1'))
        for q in ('Units', 'Aircraft', 'Buildings', 'Defenses'): self.assertEqual(float(b[q + 'CostBonus']), 1)
        self.assertNotIn('FactoryPlant.AllowTypes', b, 'danh sach rieng cua Phobos khong duoc don theo cung duong khi nha an bien mat'); self.assertNotEqual(R['EBTrainSW']['LimboDelivery.IDs'], R['SVEliteTrainSW']['LimboDelivery.IDs'])

    def test_vehicle_auras(self):
        for sw, e, d in (('EBReinfSW', 'EBReinfAE', '120'), ('EBReinfCSW', 'EBReinfAE', '150'), ('EBEnchantSW', 'EBEnchantAE', '300')):
            w = R[R[sw]['Detonate.Weapon']]; h = R[w['Warhead']]; self.assertEqual((w['Damage'], h['CellSpread'], h[P], h[P + '.AffectTargets'], h[P + '.AffectHouses'], h['AttachEffect.AttachTypes'], h['AttachEffect.DurationOverrides']), ('0', '0', 'yes', 'units', 'owner', e, d))
            self.assertIn(e, R['AttachEffectTypes'].values()); self.assertEqual(R[e]['Cumulative'], 'no'); self.assertNotIn('0%', L(h['Verses']), 'moi loai giap deu phai nhan')
        self.assertAlmostEqual(1 / float(R['EBReinfAE']['ArmorMultiplier']), .85, 2); e = R['EBEnchantAE']; self.assertEqual([float(e[k + 'Multiplier']) for k in ('Armor', 'Firepower', 'Speed')], [.7, 1.3, 1.15]); self.assertAlmostEqual(1 / float(e['ROFMultiplier']), 1.1, 2)

    def test_status_icons_are_small_and_do_not_overlap(self):
        a, b = (shp(os.path.join(EB, f'{A[R[e]["Animation"]]["Image"].lower()}.shp'))[0] > 0 for e in ('EBReinfAE', 'EBEnchantAE')); self.assertLess(max(a.mean(), b.mean()), .02); self.assertFalse((a & b).any())

    def test_drones_split_at_the_silo(self):
        u = R['EBNHRT']; self.assertEqual((u['EMPulseCannon'], u['Turret'], u['Primary'], u['Secondary']), ('yes', 'yes', 'EBDroneSilo', 'EBDroneSiloC')); self.assertIn('PrimaryFireFLH', A['NANHRT']); self.assertIn('SecondaryFireFLH', A['NANHRT'])
        for sw, i, k, n in (('EBDroneSW', '0', 'Primary', 2), ('EBDroneCSW', '1', 'Secondary', 3)):
            s, w = R[sw], R[u[k]]; p = R[w['Projectile']]; self.assertEqual((s['Type'], s['EMPulse.WeaponIndex'], s['SW.AITargeting']), ('EMPulse', i, 'Offensive')); self.assertEqual((w['Damage'], set(L(R[w['Warhead']]['Verses']))), ('0', {'0%'}), 'vien moi no ngay trong nha minh, khong duoc gay hai')
            self.assertEqual((p['Airburst'], p['Airburst.UseCluster'], int(p['Cluster']), p['AroundTarget'], p['AirburstWeapon'], p['Trajectory'], p['Trajectory.Straight.TargetSnapDistance']), ('yes', 'yes', n, 'yes', 'EBDroneStrike', 'Straight', '0')); self.assertGreater(float(p['Trajectory.Straight.DetonationDistance']), 512)
        d = R['EBDroneStrike']; q = R[d['Projectile']]; self.assertNotIn('Trajectory', q); self.assertEqual((q['ROT'], q['Acceleration'], q['Image']), ('20', '10', 'EBDRN')); self.assertEqual(A['EBDRN']['Voxel'], 'yes'); self.assertIn(d['RadType'], R['RadiationTypes'].values())
        for e in ('vxl', 'hva'): self.assertTrue(os.path.isfile(os.path.join(EB, 'ebdrn.' + e)))

    def test_drone_damage_is_moderate(self):
        d = R['EBDroneStrike']; f = lambda g: float(d['Damage']) * damage_factor(R, 'EBDroneWH', g); self.assertGreater(f('none'), 125, 'chet Conscript'); self.assertLess(3 * f('heavy'), float(R['HTNK']['Strength']), 'ba chiec trung ca cung khong du ha Rhino'); self.assertLess(3 * f('wood'), 300); self.assertNotIn('AffectsAllies', R['EBDroneWH'])

    def test_minibots(self):
        s, u, w = R['EBMinibotSW'], R['EBVNM'], R['EBVenomBeam']; self.assertEqual((s['ParaDrop.Types'], s['ParaDrop.Num'], s['ParaDrop.Count']), ('EBVNM', '3', '1')); self.assertIn('EBVNM', R['VehicleTypes'].values()); self.assertEqual((u['TechLevel'], u['ImmuneToRadiation'], u['Trainable']), ('-1', 'yes', 'no')); self.assertLess(int(u['Strength']), int(R['DRON']['Strength'])); self.assertLess(int(u['Soylent']) * 3, 1000 / 2)
        self.assertEqual((w['IsRadBeam'], w['RadType']), ('yes', 'SVFalloutRad')); f = lambda g: damage_factor(R, 'EBVenomWH', g); self.assertGreater(min(map(f, ('none', 'flak', 'plate'))), .8); self.assertLess(max(map(f, ('light', 'medium', 'heavy'))), .3); self.assertEqual(max(map(f, ('wood', 'steel', 'concrete'))), 0)

    def test_minibot_is_a_tiny_spider(self):
        """khung nhu Terror Drone: 48 di + 8 dung + 32 ban, roi bay nhieu khung bong; nho hon Terror Drone (cao 13 toi 20, rong 17 toi 25)"""
        a = A['EBVNM']; q = shp(os.path.join(EB, 'ebvnm.shp')); self.assertEqual((a['Voxel'], a['WalkFrames'], a['FiringFrames'], len(q)), ('no', '6', '4', 176)); self.assertTrue((q[88:] <= 1).all())
        for f in q[:88]: y, x = np.nonzero(f); self.assertTrue(13 <= np.ptp(x) + 1 <= 22 and np.ptp(y) + 1 <= 16); self.assertGreater(((f >= 16) & (f < 32)).sum(), 1, 'phai thay mau phe')
        self.assertFalse(np.array_equal(q[0], q[3]))

    def test_sounds(self):
        for n in [R[k]['SW.Sound'] for k in ('EBTrainSW', 'EBReinfSW', 'EBEnchantSW')] + ['EBDroneLaunch', 'EBVenomAttack']:
            for f in SND[n]['Sounds'].split(): self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'sound', f + '.wav')), f)


if __name__ == '__main__': unittest.main()
