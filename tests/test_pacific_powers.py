"""Chieu ho tro va xe Cryo cua Pacific Coalition (docs/PACIFIC.md, docs/SUPPORT_POWERS.md). Moc Mental Omega: Blizzard Tank, Cryoshot, Cryospear, Rad Attack, Scout Raven."""
import os, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from ttk_table import damage_factor, seconds
from vanilla_grade import load as shp
from veterancy_table import load
R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); PA = os.path.join(ROOT, 'assets', 'pacific'); L = lambda v: [x.strip() for x in v.split(';')[0].split(',') if x.strip()]; f = lambda h, a: damage_factor(R, h, a)
LAND, AIR, HOUSE = ('none', 'flak', 'plate', 'light', 'medium', 'heavy'), ('aircraft', 'airship'), ('wood', 'steel', 'concrete', 'defense'); O = {'PACryoStrikeSW': 'PAMISC', 'PACryoStormSW': 'PAMISC', 'PARocketRainSW': 'PAMISC', 'PACryoShellsSW': 'PACRYO', 'PAReconSW': 'GAAIRC'}


class PacificPowers(unittest.TestCase):
    def test_each_power_sits_on_its_building(self):
        for k, b in O.items():
            s = R[k]; self.assertIn(k, R['SuperWeaponTypes'].values()); own = [n for n, v in R.items() if k in sum((L(v.get(q, '')) for q in ('SuperWeapon', 'SuperWeapon2', 'SuperWeapons')), [])]; self.assertEqual(own, [b], k); self.assertEqual(s['SW.RequiredHouses'], 'Alliance', k)
            if s.get('SW.ShowCameo') != 'no': self.assertTrue(os.path.exists(os.path.join(PA, s['SidebarPCX'])), k)
        self.assertEqual((R['PAMISC']['RequiredHouses'], R['PAMISC']['Capturable']), ('Alliance', 'no')); self.assertTrue(os.path.exists(os.path.join(PA, A['GAMISC']['CameoPCX'])))

    def test_cost_and_recharge(self):
        """dung gia va hoi cua chieu MO doi chieu"""
        for k, m, t in (('CryoStrike', 800, 4), ('CryoStorm', 1000, 5), ('RocketRain', 1200, 7)): s = R[f'PA{k}SW']; self.assertEqual((s['Money.Amount'], float(s['RechargeTime'])), (str(-m), t), k)
        self.assertNotIn('Money.Amount', R['PAReconSW']); self.assertEqual(R['PAReconSW']['RechargeTime'], '4'); self.assertEqual((R['PACryoStrikeSW']['SW.NegBuildings'], R['PACryoStormSW']['SW.AuxBuildings']), ('PACRYO', 'PACRYO'), 'co Cryo Nexus Spire thi ban manh thay ban thuong')

    def test_freeze_stops_movement_only(self):
        for a, t in (('PAFreezeAE', '180'), ('PAFreezeStormAE', '180')): e = R[a]; self.assertEqual((float(e['SpeedMultiplier']), e['Cumulative'], e['Duration']), (0, 'no', t), a); self.assertNotIn('DisableWeapons', e); self.assertNotIn('ReloadInTransport', e)
        W = {a: [h for h, v in R.items() if a in L(v.get('AttachEffect.AttachTypes', ''))] for a in ('PAFreezeAE', 'PAFreezeStormAE')}
        for a, heavy in (('PAFreezeAE', 0), ('PAFreezeStormAE', 1)):
            (h,) = W[a]; self.assertEqual(R[h].get('AttachEffect.Required', R[h].get('EffectsRequireVerses')), 'yes', h)
            for k in ('none', 'flak', 'plate', 'light'): self.assertGreater(f(h, k), 0, (h, k))
            for k in AIR + HOUSE: self.assertEqual(f(h, k), 0, (h, k))
            self.assertEqual([bool(f(h, k)) for k in ('medium', 'heavy')], [bool(heavy)] * 2, h); self.assertNotEqual(R[h].get('AffectsOwner'), 'no', 'hai ca quan minh nhu MO')

    def test_ground_marks_lie_under_units(self):
        """Layer=ground ve de len xe dung phia sau (thay trong game that); surface thi khong"""
        for a in ('PACFD', 'PACFS', 'PARNM', 'PARNR'): self.assertEqual((A[a]['Layer'], A[a]['Flat']), ('surface', 'yes'), a)

    def test_rocket_rain_hurts(self):
        """Phobos lay Damage cua hoat anh lam sat thuong, khong lay Damage cua vu khi"""
        w = R[A['PARHT']['Weapon']]; self.assertEqual(L(A['PARHT']['Damage']), [w['Damage']]); self.assertTrue(80 <= int(w['Damage']) <= 120); h = w['Warhead']; self.assertGreater(100 * f(h, 'none'), 90); self.assertLess(f(h, 'steel'), .4)

    def test_launch_is_seen_at_the_building(self):
        for k, b in (('PACryoStrikeSW', 'PALCC'), ('PACryoStormSW', 'PALCC'), ('PARocketRainSW', 'PALCH')): self.assertEqual(R[k]['EMPulse.PulseBall'], b); self.assertIn(b, R['Animations'].values()); self.assertGreater(len(shp(os.path.join(PA, b.lower() + '.shp'))), 10)

    def test_recon_drone(self):
        d = R['PARDR']; self.assertEqual(L(R['PAReconSW']['Deliver.Types']), ['PARDR']); self.assertNotIn(d.get('Primary', 'none'), R['WeaponTypes'].values()); self.assertEqual((d['TechLevel'], d['AutoDeath.AfterDelay']), ('-1', '675'))

    def test_arashi_upgrade_is_the_same_gun_plus_cold(self):
        s = R['PACryoShellsSW']; self.assertEqual((s['Convert0.From'], s['Convert0.To'], s['Convert1.From'], s['Convert1.To']), ('PAZEP', 'PAZEPC', 'PAFBK', 'PAFBKC')); a, b = R['PAZEP'], R['PAZEPC']
        for k in ('Strength', 'Armor', 'Speed', 'Cost', 'Sight', 'Image'): self.assertEqual(a.get(k, 'PAZEP'), b.get(k, 'PAZEP'), k)
        for k in ('Primary', 'ElitePrimary'):
            for q in ('Damage', 'ROF', 'Range', 'MinimumRange'): self.assertEqual(R[a[k]][q], R[b[k]][q], (k, q))
        self.assertEqual(b['TechLevel'], '-1')

    def test_cryo_nexus_spire_is_the_twin_of_the_other_tier_four_labs(self):
        b, eu, us = R['PACRYO'], R['GACWSP'], R['USLRLAB']; self.assertIn('PACRYO', R['BuildingTypes'].values()); self.assertEqual((b['Owner'], b['RequiredHouses'], b['Capturable'], b['BuildLimit']), ('Alliance', 'Alliance', 'no', '1'))
        for k in ('Strength', 'Armor', 'Power', 'TechLevel', 'BuildCat'): self.assertEqual(b[k], eu[k], k); self.assertEqual(b[k], us[k], k)
        self.assertEqual((b['Cost'], b['Prerequisite'], b['AIBuildThis']), (eu['Cost'], eu['Prerequisite'] + ',GAROBO', 'yes')); self.assertTrue(os.path.exists(os.path.join(PA, A['GACRNX']['CameoPCX'])))


class Fubuki(unittest.TestCase):
    def test_beam_follows_blizzard_tank(self):
        """16 sat thuong nhip 10 nhu MO; tia sang lien mach: khong tat truoc phat sau"""
        w = R['PACryoBeam']; self.assertEqual((w['Damage'], w['ROF'], w['IsLaser']), ('16', '10', 'yes')); self.assertLess(float(w['Range']), 9); h = w['Warhead']
        for n in ('PACryoBeam', 'PACryoBeamE', 'PACryoAir', 'PACryoAirE'): self.assertGreaterEqual(int(R[n]['LaserDuration']), int(R[n]['ROF']), n)
        self.assertGreater(f(h, 'none'), f(h, 'light')); self.assertGreater(f(h, 'light'), f(h, 'medium')); self.assertLess(max(f(h, k) for k in ('wood', 'steel', 'concrete')), .2)

    def test_nexus_version_only_spreads_the_cold(self):
        a, b = R['PAFBK'], R['PAFBKC']
        for k in ('Strength', 'Armor', 'Speed', 'Cost', 'Image', 'VeteranAbilities'): self.assertEqual(a[k], b[k], k)
        for k in ('Primary', 'ElitePrimary', 'Secondary', 'EliteSecondary'): x, y = R[a[k]], R[b[k]]; self.assertEqual((x['Damage'], x['ROF'], x['Warhead']), (y['Damage'], y['ROF'], y['Warhead']), k); self.assertEqual(float(y['Range']) - float(x['Range']), .5, k); self.assertEqual(y['ExtraWarheads'], 'PAChillWideWH')
        x, y = R['PAChillWH'], R['PAChillWideWH']; self.assertEqual({k: v for k, v in x.items() if k != 'CellSpread'}, {k: v for k, v in y.items() if k != 'CellSpread'}); self.assertLessEqual(float(y['CellSpread']), 1.5); self.assertEqual(b['TechLevel'], '-1')

    def test_support_not_tank_killer(self):
        """mot minh ha xe tang cham hon Mizuchi, gia tri nam o lam cham va giam giap"""
        self.assertGreater(seconds(R, 'PACryoBeam', 'HTNK'), 1.2 * seconds(R, 'PAMizuchiGun', 'HTNK')); e = R['PAChillAE']; self.assertEqual((float(e['SpeedMultiplier']), float(e['ArmorMultiplier']), e['Cumulative']), (.7, .85, 'no')); self.assertLessEqual(int(e['Duration']), 60)
        self.assertEqual(R['PACryoBeam']['ExtraWarheads'], 'PAChillWH'); self.assertEqual({f('PAChillWH', k) for k in HOUSE}, {0.})

    def test_roof_guns_only_shoot_aircraft(self): self.assertEqual({f(R['PACryoAir']['Warhead'], k) > 0 for k in AIR}, {True}); p = R[R['PACryoAir']['Projectile']]; self.assertEqual((p['AA'], p['AG']), ('yes', 'no'))


if __name__ == '__main__': unittest.main()
