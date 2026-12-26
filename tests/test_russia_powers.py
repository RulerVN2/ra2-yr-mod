"""Chieu ho tro cua Nga (docs/SUPPORT_POWERS.md)."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from vanilla_grade import load as shp
from veterancy_table import load
R, A, SND = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini')); SV = os.path.join(ROOT, 'assets', 'soviet'); L = lambda v: [x.strip() for x in v.split(',') if x.strip()]
O = {'SVGridSW': 'NARADR', 'SVGridUSW': 'NARADR', 'SVOverloadSW': 'NATECH', 'SVOverloadUSW': 'NATECH', 'SVTankDropSW': 'NATECH', 'SVTankDropUSW': 'NATECH', 'SVTerrorDropSW': 'NATECH', 'SVEliteTrainSW': 'SVURAL'}


class RussiaPowers(unittest.TestCase):
    def test_each_power_sits_on_its_building(self):
        for k, b in O.items():
            s = R[k]; self.assertIn(k, R['SuperWeaponTypes'].values()); own = [n for n, v in R.items() if k in L(v.get('SuperWeapon', '')) + L(v.get('SuperWeapon2', '')) + L(v.get('SuperWeapons', ''))]; self.assertEqual(own, [b], k)
            self.assertEqual(s['SW.RequiredHouses'], 'Russians', k); self.assertTrue(os.path.exists(os.path.join(SV, s['SidebarPCX'])), k); self.assertNotIn('SW.AutoFire', s); self.assertNotIn('SW.ShowCameo', s)
        self.assertEqual(R['SVCOMM']['SuperWeapon'], 'SVFieldBunkerSW')

    def test_cost_and_recharge(self):
        """gia va hoi da chot voi tac gia mod, so theo Mental Omega"""
        for k, m, t in (('Grid', 500, 5), ('Overload', 1000, 5), ('TankDrop', 3500, 8), ('TerrorDrop', 1100, 5), ('EliteTrain', 1500, 8)): s = R[f'SV{k}SW']; self.assertEqual((s['Money.Amount'], s['RechargeTime']), (str(-m), str(t)), k)

    def test_ural_swaps_in_the_better_version(self):
        """khong bao gio hien hai nut cung luc, va hai ban chi khac dung phan thuong"""
        for k, doi in (('Grid', {'LimboDelivery.Types'}), ('Overload', {'Detonate.Weapon'}), ('TankDrop', {'ParaDrop.Num'})):
            a, b = R[f'SV{k}SW'], R[f'SV{k}USW']; self.assertEqual((a['SW.NegBuildings'], b['SW.AuxBuildings']), ('SVURAL', 'SVURAL')); self.assertNotIn('SW.AuxBuildings', a); self.assertNotIn('SW.NegBuildings', b)
            self.assertEqual({x for x in {*a, *b} if a.get(x) != b.get(x)}, doi | {'SW.NegBuildings', 'SW.AuxBuildings'}, k)

    def test_grid(self):
        for sw, p in (('SVGridSW', '1000'), ('SVGridUSW', '1200')):
            s = R[sw]; self.assertEqual(s['IsPowered'], 'no', 'phai dung duoc luc mat dien'); b = R[s['LimboDelivery.Types']]; self.assertEqual((b['Power'], b['AutoDeath.AfterDelay']), (p, '450'))

    def test_hidden_buildings_vanish_and_never_keep_a_player_alive(self):
        for k in ('SVGRIDP', 'SVGRIDPU', 'SVTRAINB'):
            b = R[k]; self.assertIn(k, R['BuildingTypes'].values()); self.assertEqual((b['AutoDeath.Behavior'], b['KeepAlive'], b['TechLevel'], b['Insignificant'], b['DontScore'], b['AIBuildThis'], b['Capturable']), ('vanish', 'no', '-1', 'yes', 'yes', 'no', 'no')); self.assertNotIn('Factory', b)

    def test_elite_training_is_tier_one_only(self):
        b = R['SVTRAINB']; T = L(b['Academy.Types']); self.assertEqual(set(T), {'E2', 'FLAKT', 'HTNK', 'SVMDV', 'HARV'}); self.assertEqual((b['Academy.InfantryVeterancy'], b['Academy.VehicleVeterancy'], b['AutoDeath.AfterDelay']), ('2', '2', '675'))

    def test_overload(self):
        e = R['SVOverloadAE']; self.assertEqual((e['FirepowerMultiplier'], e['Cumulative']), ('1.25', 'no')); self.assertIn('SVOverloadAE', R['AttachEffectTypes'].values())
        for sw, d in (('SVOverloadSW', '150'), ('SVOverloadUSW', '225')):
            w = R[R[sw]['Detonate.Weapon']]; h = R[w['Warhead']]; P = 'DetonateOnAllMapObjects'; self.assertEqual((w['Damage'], h['CellSpread'], h['AttachEffect.DurationOverrides'], h['AttachEffect.AttachTypes']), ('0', '0', d, 'SVOverloadAE'), 'CellSpread phai bang 0 de khong lan sang don vi dung canh')
            self.assertEqual((h[P], set(L(h[P + '.AffectTypes'])), h[P + '.AffectHouses']), ('yes', {'TTNK', 'HTNK', 'SVVOLT', 'BORIS'}, 'owner'))
        a = A['SVOVA']; q = shp(os.path.join(SV, 'svova.shp')); self.assertEqual((a['Layer'], a['LoopCount'], a['CustomPalette']), ('top', '-1', 'svtfx.pal')); self.assertLess((q > 0).mean(), .02, 'chi mot mui ten nho, khong trum don vi')

    def test_drops(self):
        def xe(s):
            n = {}
            for p in ('ParaDrop', 'ParaDrop.Plane2'):
                if p + '.Types' in s:
                    for t, c in zip(L(s[p + '.Types']), L(s[p + '.Num'])): n[t] = n.get(t, 0) + int(c)
            return n
        self.assertEqual(xe(R['SVTankDropSW']), {'HTNK': 4, 'SVMDV': 2}); self.assertEqual(xe(R['SVTankDropUSW']), {'HTNK': 5, 'SVMDV': 2}); self.assertEqual(xe(R['SVTerrorDropSW']), {'DRON': 2})
        for k in ('SVTankDropSW', 'SVTankDropUSW'): self.assertEqual(R[k]['ParaDrop.Count'], '2')

    def test_sounds(self):
        for k in O:
            if 'SW.Sound' in R[k] and R[k]['SW.Sound'].startswith('SV'): self.assertIn(R[k]['SW.Sound'], SND)


if __name__ == '__main__': unittest.main()
