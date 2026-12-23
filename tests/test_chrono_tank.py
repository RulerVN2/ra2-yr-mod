"""Chrono Tank: tia dong bang, ban nang cap sau Chrono Warshop xoa so muc tieu yeu va hoi mau theo mau da rut."""
import os, struct, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl

R, A = (load(os.path.join(ROOT, 'mod', n)) for n in ('rulesmod.ini', 'artmod.ini')); F = lambda n, d='allied': os.path.isfile(os.path.join(ROOT, 'assets', d, n)); EU = {'Germans', 'French', 'British'}
SOUNDS = open(os.path.join(ROOT, 'mod', 'soundmod.ini'), encoding='utf-8').read(); V = lambda w: [int(x.strip().rstrip('%')) / 100 for x in R[w]['Verses'].split(';')[0].split(',')]


class ChronoTank(unittest.TestCase):
    def test_units(self):
        a, b = R['EUCHT'], R['EUCHTL']; self.assertEqual((a['UIName'], a['TechLevel'], b['TechLevel']), ('NOSTR:Chrono Tank', '8', '-1')); self.assertEqual(set(a['Prerequisite'].split(',')), {'GAWEAP', 'GATECH'})
        for u in ('EUCHT', 'EUCHTL'):
            t = R[u]; g = A[t['Image']]; self.assertIn(u, R['VehicleTypes'].values()); self.assertEqual((set(t['RequiredHouses'].split(',')), set(t['Owner'].split(','))), (EU, EU)); self.assertLess(len(t['UIName']) - 6, 32)
            for e in ('.vxl', '.hva', 'tur.vxl', 'tur.hva'): self.assertTrue(F(t['Image'].lower() + e), e)
            for k in ('CameoPCX', 'AltCameoPCX'): self.assertTrue(F(g[k]))
            for n in t['DestroyAnim'].split(','): self.assertIn(n, A); self.assertIn(n, R['Animations'].values()); self.assertTrue(F(n.lower() + '.shp', 'die'))
        same = lambda t: {k: v for k, v in t.items() if k not in ('UIName', 'Name', 'Image', 'Prerequisite', 'TechLevel', 'Strength', 'Primary', 'Secondary', 'ElitePrimary', 'EliteSecondary')}; self.assertEqual(same(a), same(b))

    def test_muzzle_on_barrel(self):
        """diem ban nam dung tieu diem ba vuot"""
        for n in ('euchrtur', 'euchrltur'):
            t, v = vxl(os.path.join(ROOT, 'assets', 'allied', n + '.vxl'))[1][0]; mn = struct.unpack('<3f', t[64:76]); mx = struct.unpack('<3f', t[76:88]); d = t[88:91]; f = max(k[0] for k in v); tip = [k for k in v if k[0] > f - 4]
            P = lambda i, q: mn[i] + (q + .5) * (mx[i] - mn[i]) / d[i]; x, y, z = map(int, A[n[:-3].upper()]['PrimaryFireFLH'].split(',')); self.assertAlmostEqual(P(0, f) * 6.034, x, delta=14); self.assertEqual(y, 0)
            zs = [P(2, k[2]) * 6.034 for k in tip]; self.assertTrue(min(zs) < z < max(zs))

    def test_upgrade_comes_from_warshop(self):
        sw = R['GACWSP']['SuperWeapons'].split(','); self.assertEqual(sw, ['EURewindSW', 'EUCHUpgradeSW']); s = R['EUCHUpgradeSW']; self.assertIn('EUCHUpgradeSW', R['SuperWeaponTypes'].values())
        self.assertEqual((s['Convert0.From'], s['Convert0.To'], s['Convert0.AffectedHouses'], s['SW.ShowCameo'], s['SW.AutoFire']), ('EUCHT', 'EUCHTL', 'owner', 'no', 'yes')); self.assertEqual({k: v for k, v in s.items() if k.startswith('SW.') and k != 'SW.RequiredHouses'}, {k: v for k, v in R['M1LaserUpgrade'].items() if k.startswith('SW.') and k != 'SW.RequiredHouses'})

    def test_beams(self):
        """tia manh nhu Mental Omega; tia thuong danh duoc moi thu ke ca dat trong, tia xoa so chi nham linh va xe dich"""
        for u in ('EUCHT', 'EUCHTL'):
            for k in ('Primary', 'ElitePrimary', 'Secondary', 'EliteSecondary'):
                if k not in R[u]: continue
                w = R[R[u][k]]; rift = 'Rift' in R[u][k]; self.assertEqual((w['Bright'], w.get('LaserOuterSpread')), ('no', None if rift else '0,0,0')); self.assertEqual([x for x in ('IsLaser', 'IsRadBeam') if x in w], ['IsRadBeam' if rift else 'IsLaser'], 'game chi ve mot kieu tia'); self.assertNotIn('LaserThickness', w); self.assertLessEqual(int(w['Beam.Duration' if rift else 'LaserDuration']), 26); self.assertEqual((w.get('CanTarget'), w.get('CanTargetHouses')), ('infantry,units', 'enemies') if rift else (None, None)); self.assertIn(f"[{w['Report']}]", SOUNDS); self.assertIn(w['Warhead'], R['Warheads'].values())
        for w in ('EUCHBeam', 'EUCHBeamE', 'EUCHBeamL', 'EUCHBeamLE'): self.assertGreater(int(R['EUCHFreezeAE']['Duration']), int(R[w]['ROF']), 'ban lien tuc thi khong duoc roi bang')
        for w in ('EUCHBeam', 'EUCHBeamE', 'EUCHBeamL', 'EUCHBeamLE'): self.assertEqual(R[w]['ExtraWarheads'], 'EUCHFreezeWH'); self.assertNotIn('AttachEffect.AttachTypes', R[R[w]['Warhead']])
        for w in ('EUCHRiftWH', 'EUCHMarkWH', 'EUCHFreezeWH'): self.assertEqual((R[w]['AffectsOwner'], R[w]['AffectsAllies']), ('no', 'no'))
        z = R['EUCHFreezeAE']; self.assertEqual((float(z['SpeedMultiplier']), z['DisableWeapons']), (0, 'yes'))
        for x in ('Freeze', 'Weak', 'Charge', 'Glow'): self.assertIn(f'EUCH{x}AE', R['AttachEffectTypes'].values())

    def test_freeze_skips_buildings(self):
        """cong trinh, nhat la phong thu, chi mat mau chu khong bi dong bang"""
        w = R['EUCHFreezeWH']; v = V('EUCHFreezeWH'); self.assertEqual((w['AttachEffect.AttachTypes'], w['EffectsRequireVerses']), ('EUCHFreezeAE', 'yes')); self.assertEqual(v[6:9], [0, 0, 0]); self.assertTrue(all(x > 0 for x in v[:6] + v[9:10]))
        self.assertEqual([k for k, d in R.items() if 'EUCHFreezeAE' in d.get('AttachEffect.AttachTypes', '')], ['EUCHFreezeWH'])
        z = R['EUCHFreezeAE']; self.assertEqual((z['Animation'], z['ExpireWeapon'], z['ExpireWeapon.TriggerOn'], R[R['EUCHThaw']['Warhead']]['AnimList']), ('EUCHFZ', 'EUCHThaw', 'expire', 'EUCHFE'))
        from vanilla_grade import load as shp
        f = shp(os.path.join(ROOT, 'assets', 'allied', 'euchfz.shp')); a = A['EUCHFZ']; self.assertTrue((f[int(a['LoopStart'])] == f[int(a['LoopEnd'])]).all(), 'vong lap phai lien mach')

    def test_erase_chain(self):
        t = R['EUCHTL']
        for a, b in (('Primary', 'Secondary'), ('ElitePrimary', 'EliteSecondary')):
            p, s = R[t[a]], R[t[b]]; self.assertEqual(R[p['Warhead']].get('Temporal'), 'yes', 'xoa so phai la Primary: game dem gio theo Primary'); self.assertNotIn('Temporal', R[s['Warhead']])
            self.assertEqual((p['AttachEffect.RequiredTypes'], s['AttachEffect.DisallowedTypes']), ('EUCHWeakAE',) * 2); self.assertEqual(p['Range'], s['Range']); self.assertGreater(int(R['EUCHWeakAE']['Duration']), int(p['ROF']))
            c = R[s['Warhead']]; self.assertEqual((c['Crit.Affects'], c['Crit.AffectsHouses'], R[c['Crit.Warhead']]['AttachEffect.AttachTypes']), ('infantry,units', 'enemies', 'EUCHWeakAE')); self.assertEqual(V(p['Warhead'])[6:9], [0, 0, 0])
        self.assertNotIn('Crit.Chance', R['EUCHBeamWH']); self.assertNotIn('FeedbackWeapon', R['EUCHBeam'])                                  # chua co Warshop thi khong xoa, khong hoi mau
        ae = R['EUCHChargeAE']; self.assertEqual((ae['Cumulative'], ae['ExpireWeapon'], ae['ExpireWeapon.TriggerOn']), ('yes', 'EUCHMend', 'remove')); self.assertGreater(int(ae['Duration']), int(R['EUCHBeamL']['ROF']) * 2)
        self.assertEqual(R[R[R['EUCHBeamL']['FeedbackWeapon']]['Warhead']]['AttachEffect.AttachTypes'], 'EUCHChargeAE'); self.assertEqual(R[R[R['EUCHRift']['FeedbackWeapon']]['Warhead']]['AttachEffect.RemoveTypes'], 'EUCHChargeAE')
        h = R['EUCHMendWH']; self.assertEqual((h['AffectsEnemies'], h['AffectsOwner'], h['AffectsAllies'], h['AllowDamageOnSelf'], h['ApplyModifiersOnNegativeDamage']), ('no', 'yes', 'yes', 'yes', 'yes')); self.assertEqual(V('EUCHMendWH')[6:], [0] * 5)

    def test_heal_is_a_share_of_the_victim(self):
        """mo phong tung phat: voi xe, luong hoi moi don vi vao khoang mot phan ba mau muc tieu"""
        w = R['EUCHBeamL']; dmg, mend, cap = int(w['Damage']), -int(R['EUCHMend']['Damage']), int(R['EUCHChargeAE']['Cumulative.MaxCount']); cut = float(R['EUCHBeamLWH']['Crit.AffectBelowPercent'].rstrip('%')) / 100; v = V('EUCHBeamLWH')
        def run(hp, armor):
            left, n = hp, 0
            while True:
                mark = left <= cut * hp; left -= dmg * v[armor]; n += 1                          # Phobos xet mau truoc khi tru sat thuong
                if left <= 0: return n, None
                if mark: return n, min(n, cap) * mend / hp
        for hp, armor in ((300, 4), (400, 5), (650, 5), (800, 5)): n, q = run(hp, armor); self.assertIsNotNone(q); self.assertTrue(.27 <= q <= .42, (hp, q)); self.assertLessEqual(n, 10)
        n, q = run(125, 0); self.assertIsNotNone(q, 'linh thuong phai song sot de bi xoa'); self.assertLessEqual(n, 3)

    def test_effects(self):
        for n, pal in (('EUCHMZ', 'euprfx'), ('EUCHHT', 'euprfx'), ('EUCHFZ', 'euprfx'), ('EUCHFE', 'euprfx'), ('EUCHER', 'euprfx'), ('EUCHEI', 'euprfx'), ('EUCHHL', 'euchfx'), ('EUCHHS', 'euchfx')):
            a = A[n]; self.assertIn(n, R['Animations'].values()); self.assertEqual(a['CustomPalette'], pal + '.pal'); b = open(os.path.join(ROOT, 'assets', 'allied', n.lower() + '.shp'), 'rb').read(); self.assertEqual(int(a['End']), struct.unpack_from('<4H', b)[3] - 1); self.assertLess(len(b), 60000)
        self.assertEqual((R['EUCHRiftWH']['Temporal.WarpAway'], R['EUCHBeamWH']['InfDeathAnim'], A['EUCHFZ']['LoopCount']), ('EUCHER', 'EUCHEI', '-1')); self.assertIn(f"[{A['EUCHHL']['Report']}]", SOUNDS)


if __name__ == '__main__': unittest.main()
