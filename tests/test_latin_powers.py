"""Chieu ho tro cua Latin Union (docs/SUPPORT_POWERS.md)."""
import os, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from ttk_table import damage_factor
from vanilla_grade import load as shp
from veterancy_table import load
R, A, SND = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini')); LT = os.path.join(ROOT, 'assets', 'latin'); L = lambda v: [x.strip() for x in v.split(';')[0].split(',') if x.strip()]
O = {'LTTrainSW': 'SVCOMM', 'LTFlameTurretSW': 'NARADR', 'LTSmokeSW': 'LTWLAB', 'LTAmbushSW': 'LTWLAB', 'LTSurgeSW': 'LTNAPS', 'LTWallSW': 'LTNAPS'}; f = lambda h, a: damage_factor(R, h, a); FIRE = ('LTVUL', 'LTVUM', 'SVBRAND', 'SVBRANDN', 'LTCML', 'LTCLB', 'LTCLBN')


class LatinPowers(unittest.TestCase):
    def test_each_power_sits_on_its_building(self):
        for k, b in O.items():
            s = R[k]; self.assertIn(k, R['SuperWeaponTypes'].values()); own = [n for n, v in R.items() if k in sum((L(v.get(q, '')) for q in ('SuperWeapon', 'SuperWeapon2', 'SuperWeapons')), [])]; self.assertEqual(own, [b], k)
            self.assertEqual(s['SW.RequiredHouses'], 'Confederation', k); self.assertTrue(os.path.exists(os.path.join(LT, s['SidebarPCX'])), k); self.assertNotIn('SW.AutoFire', s)
        self.assertEqual(R['SVFieldBunkerSW']['SW.RequiredHouses'], 'Russians', 'moi phe Xo Viet mot chieu rieng o Commissariat')

    def test_cost_and_recharge(self):
        """gia va hoi da chot voi tac gia mod, so theo Mental Omega"""
        for k, m, t in (('FlameTurret', 500, 4.5), ('Smoke', 1000, 6), ('Ambush', 2200, 6), ('Surge', 800, 5.5), ('Wall', 1200, 8.5)): s = R[f'LT{k}SW']; self.assertEqual((s['Money.Amount'], float(s['RechargeTime'])), (str(-m), t), k)
        self.assertNotIn('Money.Amount', R['LTTrainSW']); self.assertEqual(R['LTTrainSW']['RechargeTime'], '5')

    def test_training_is_half_again_as_fast(self):
        """hai nha linh vo hinh, moi nha nhan thoi gian voi BuildTime.MultipleFactory: 1/.8165^2 = 1,5 lan"""
        n = L(R['LTTrainSW']['Deliver.Types']); self.assertEqual(n, ['LTTRAINB'] * 2); b = R['LTTRAINB']; self.assertIn('LTTRAINB', R['BuildingTypes'].values())
        self.assertEqual((b['Factory'], b['Factory.ExplicitOnly'], b['InvisibleInGame'], b['PlaceAnywhere'], b['AutoDeath.AfterDelay'], b['AutoDeath.Behavior'], b['KeepAlive'], b['TechLevel'], b['LegalTarget']), ('InfantryType', 'yes', 'yes', 'yes', '675', 'vanish', 'no', '-1', 'no')); self.assertEqual(A[b['Image']]['Foundation'], '0x0')
        for u in 'E2 SENGINEER DOG DESO FLAKT TERROR IVAN SVBRAND SVBRANDN LTCML'.split(): self.assertAlmostEqual(float(R[u]['BuildTime.MultipleFactory'])**-len(n), 1.5, 2, u)

    def test_flame_turret(self):
        t, w = R['LTFTUR'], R['LTFlameTurretGun']; self.assertEqual((t['Armor'], t['TechLevel'], t['Powered'], t['BaseNormal'], t['Primary']), ('defense', '-1', 'no', 'no', 'LTFlameTurretGun')); h = w['Warhead']; self.assertGreater(min(f(h, a) for a in ('none', 'flak', 'plate')), 2 * f(h, 'heavy'))
        for n, k in (('nglftw', 6), ('nglftt', 64), ('nglftwmk', 50)): self.assertEqual(len(shp(os.path.join(LT, n + '.shp'))), k, n)
        q = shp(os.path.join(LT, 'nglftt.shp')); self.assertFalse(np.array_equal(q[0], q[8]))

    def test_smoke_blinds_only_the_enemy(self):
        w = R['LTSmokeWH']; e = R['LTSmokeAE']; self.assertEqual((w['AffectsOwner'], w['AffectsAllies'], e['Cumulative'], float(e['FirepowerMultiplier']), w['AttachEffect.DurationOverrides']), ('no', 'no', 'no', .5, '180'))
        for a in ('aircraft', 'airship', 'defense', 'wood', 'steel', 'concrete'): self.assertEqual(f('LTSmokeWH', a), 0, a)
        for a in ('none', 'flak', 'plate', 'light', 'medium', 'heavy'): self.assertGreater(f('LTSmokeWH', a), 0, a)
        p = R[R['LTSmokeSW']['SpyPlane.Type']]; self.assertEqual((p['Primary'], p['Spawned'], p['Selectable']), ('LTSmokeBomb', 'yes', 'no')); self.assertLessEqual(float(R['LTSmokeBomb']['Damage']), 1)

    def test_ambush(self): self.assertEqual(L(R['LTAmbushSW']['Deliver.Types']), ['LTCML'] * 3)

    def test_surge_costs_nothing_when_idle(self):
        e = R['LTSurgeAE']; self.assertEqual((e['Crit.ExtraChance'], e['Cumulative'], R['LTSurgeWH']['AttachEffect.DurationOverrides'], tuple(L(R['LTSurgeWH']['DetonateOnAllMapObjects.AffectTypes']))), ('1', 'no', '300', FIRE)); W = set(L(e['Crit.AllowWarheads']))
        for h in W: self.assertEqual((float(R[h].get('Crit.Chance', 0)), R[h]['Crit.Warhead']), (0, 'LTSurgeBurnWH'), h); self.assertGreater(float(R[h]['Crit.ExtraDamage']), 0, h)
        for u in FIRE: self.assertTrue(any(R[R[u][k]]['Warhead'] in W for k in ('Primary', 'Secondary') if R[u].get(k, 'none') in R and 'Warhead' in R[R[u][k]]), u)

    def test_wall_destroyer(self):
        """mot phat ha moi nha trong quan duoc (nhieu nhat 2000 mau), gan nhu khong hai gi khac"""
        q = R['LTWallMissileP']; self.assertNotIn('Trajectory', q); self.assertEqual((q['ROT'], q['Acceleration']), ('20', '10'))                                       # tu dan nhu MO; Bombard bay lo khi ban xa
        u = R['LTNAPS']; w = R['LTWallMissile']; d = float(w['Damage']); h = w['Warhead']; self.assertEqual((u['EMPulseCannon'], u['Turret'], u['Primary'], w['Projectile']), ('yes', 'yes', 'LTWallMissile', 'LTWallMissileP')); self.assertIn('PrimaryFireFLH', A['NANAPS'])
        for a in ('garwood', 'garsteel', 'garconc'): self.assertGreaterEqual(d * f(h, a), 2000, a)
        for b in ('SVBNKF', 'NABNKR'): self.assertGreaterEqual(d * f(h, R[b]['Armor']), float(R[b]['Strength']), b)
        for a in ('light', 'medium', 'heavy', 'wood', 'steel', 'concrete'): self.assertLess(d * f(h, a), 120, a)
        self.assertLess(d * f(h, 'defense'), 300); c = R[w['ExtraWarheads']]; self.assertEqual((c['Wall'], c['CellSpread'], set(L(c['Verses']))), ('yes', '3', {'0%'}))

    def test_garrison_armor_changes_nothing_else(self):
        """lop giap rieng cua nha trong quan duoc tinh nhu lop goc voi moi vu khi khac"""
        S = R['ArmorTypes']; self.assertEqual([S[k] for k in ('bunker', 'garwood', 'garsteel', 'garconc')], ['defense', 'wood', 'steel', 'concrete']); own = {h for h, v in R.items() if any(k.lower().startswith('versus.gar') and not k.endswith('PassiveAcquire') for k in v)}; self.assertEqual(own, {'LTWallWH'}); self.assertGreater(sum(v.get('Armor', '').startswith('gar') for v in R.values()), 150)
        for h in ('AP', 'SVNapalmJetWH', 'RifleWH'):
            for a in ('wood', 'steel', 'concrete'): self.assertEqual(f(h, 'gar' + {'concrete': 'conc'}.get(a, a)), f(h, a), (h, a))
            self.assertEqual(f(h, 'bunker'), f(h, 'defense'), h)

    def test_art_and_sounds(self):
        for n in ('ltspl', 'ltwbm'):
            for e in ('vxl', 'hva'): self.assertTrue(os.path.isfile(os.path.join(LT, f'{n}.{e}')))
        a, b = (shp(os.path.join(LT, n + '.shp'))[0] > 0 for n in ('ltsmd', 'ltsga')); self.assertLess(max(a.sum(), b.sum()), 160, 'bieu tuong trang thai phai nho')
        q = shp(os.path.join(LT, 'ltsmo.shp')); self.assertEqual(len(q), int(A['LTSMO']['End']) + 1)
        for n in ('LTTrainUp', 'LTSurgeUp', 'LTAmbush', 'LTSmokePop', 'LTWallLaunch', 'LTWallImpact'):
            for g in SND[n]['Sounds'].split(): self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'sound', g + '.wav')), g)


if __name__ == '__main__': unittest.main()
