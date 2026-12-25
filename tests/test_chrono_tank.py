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
        sw = R['GACWSP']['SuperWeapons'].split(','); self.assertEqual(sw, ['EURewindSW', 'EUCHUpgradeSW', 'EULabAISW']); s = R['EUCHUpgradeSW']; self.assertIn('EUCHUpgradeSW', R['SuperWeaponTypes'].values())
        self.assertEqual((s['Convert0.From'], s['Convert0.To'], s['Convert0.AffectedHouses'], s['SW.ShowCameo'], s['SW.AutoFire']), ('EUCHT', 'EUCHTL', 'owner', 'no', 'yes')); self.assertEqual({k: v for k, v in s.items() if k.startswith('SW.') and k != 'SW.RequiredHouses'}, {k: v for k, v in R['M1LaserUpgrade'].items() if k.startswith('SW.') and k != 'SW.RequiredHouses'})

    def test_beams(self):
        """tia manh nhu Mental Omega; chi nham linh va xe dich"""
        for u in ('EUCHT', 'EUCHTL'):
            for k in ('Primary', 'ElitePrimary', 'Secondary', 'EliteSecondary'):
                if k not in R[u]: continue
                w = R[R[u][k]]; rift = 'Rift' in R[u][k]; self.assertEqual([x for x in ('IsLaser', 'IsRadBeam') if x in w], ['IsRadBeam' if rift else 'IsLaser'], 'game chi ve mot kieu tia'); self.assertEqual((w['Bright'], w.get('LaserOuterSpread')), ('no', None if rift else '0,0,0')); self.assertNotIn('LaserThickness', w)
                self.assertEqual((w['CanTarget'], w['CanTargetHouses']), ('infantry,units', 'enemies')); self.assertIn(f"[{w['Report']}]", SOUNDS); self.assertIn(w['Warhead'], R['Warheads'].values())
        for x in ('Freeze', 'Weak', 'Drain', 'DrainE', 'Glow'): self.assertIn(f'EUCH{x}AE', R['AttachEffectTypes'].values())

    def test_no_damage(self):
        """xe khong tru mau: tia dong bang lam tron ve 0 ke ca khi len cap, tia xoa so la Temporal"""
        up = float(R['General']['VeteranCombat']) ** 2
        for w in ('EUCHBeam', 'EUCHBeamE', 'EUCHBeamL', 'EUCHBeamLE'): h = R[w]['Warhead']; self.assertEqual(h, 'EUCHBeamLWH' if 'BeamL' in w else 'EUCHBeamWH'); self.assertEqual({int(float(R[w]['Damage']) * up * v) for v in V(h)}, {0}); self.assertNotIn('Crit.ExtraDamage', R[h])
        for w in ('EUCHRiftWH', 'EUCHRiftEWH'): self.assertEqual(R[w]['Temporal'], 'yes')
        for w in ('EUCHPulseWH', 'EUCHWaveWH', 'EUCHMarkWH'): self.assertEqual(set(V(w)), {0})

    def test_freeze_skips_buildings(self):
        """cong trinh, nhat la phong thu, khong bi dong bang va khong bi xoa"""
        self.assertEqual([k for k, d in R.items() if 'EUCHFreezeAE' in d.get('AttachEffect.AttachTypes', '')], ['EUCHBeamWH', 'EUCHBeamLWH', 'EUValenLockWH'])
        for h in ('EUCHBeamWH', 'EUCHBeamLWH', 'EUValenLockWH'): self.assertEqual(R[h]['EffectsRequireVerses'], 'yes')
        for h in ('EUCHBeamWH', 'EUCHBeamLWH', 'EUCHRiftWH', 'EUCHRiftEWH', 'EUValenLockWH'): v = V(h); self.assertEqual(v[6:9], [0, 0, 0]); self.assertTrue(all(x > 0 for x in v[:6] + v[9:10])); self.assertEqual((R[h]['AffectsOwner'], R[h]['AffectsAllies']), ('no', 'no'))
        z = R['EUCHFreezeAE']; self.assertEqual((float(z['SpeedMultiplier']), z['DisableWeapons']), (0, 'yes'))
        for w in ('EUCHBeam', 'EUCHBeamE', 'EUCHBeamL', 'EUCHBeamLE'): self.assertGreater(int(z['Duration']), int(R[w]['ROF']), 'ban lien tuc thi khong duoc roi bang')
        self.assertEqual((z['Animation'], z['ExpireWeapon'], z['ExpireWeapon.TriggerOn'], R[R['EUCHThaw']['Warhead']]['AnimList']), ('EUCHFZ', 'EUCHThaw', 'expire', 'EUCHFE'))
        from vanilla_grade import load as shp
        f = shp(os.path.join(ROOT, 'assets', 'allied', 'euchfz.shp'))
        for n in ('EUCHFZ', 'EUCHDR', 'EUCHDRE'): a = A[n]; self.assertTrue((f[int(a['LoopStart'])] == f[int(a['LoopEnd'])]).all(), 'vong lap phai lien mach')

    def test_erase_chain(self):
        t = R['EUCHTL']
        for a, b, ae, an in (('Primary', 'Secondary', 'EUCHDrainAE', 'EUCHDR'), ('ElitePrimary', 'EliteSecondary', 'EUCHDrainEAE', 'EUCHDRE')):
            p, s = R[t[a]], R[t[b]]; h = R[p['Warhead']]; self.assertEqual((h.get('Temporal'), h['Temporal.HealthFactor'], h['AttachEffect.AttachTypes']), ('yes', '1.0', ae), 'xoa so phai la Primary: game dem gio theo Primary'); self.assertNotIn('Temporal', R[s['Warhead']])
            self.assertEqual((p['AttachEffect.RequiredTypes'], s['AttachEffect.DisallowedTypes']), ('EUCHWeakAE',) * 2); self.assertGreater(int(R['EUCHWeakAE']['Duration']), int(s['ROF'])); self.assertGreater(int(R['EUCHFreezeAE']['Duration']), int(s['ROF']))
            c = R[s['Warhead']]; self.assertEqual((c['Crit.AffectBelowPercent'], c['Crit.Affects'], c['Crit.AffectsHouses'], R[c['Crit.Warhead']]['AttachEffect.AttachTypes']), ('50%', 'infantry,units', 'enemies', 'EUCHWeakAE'), 'chi xoa muc tieu da yeu'); self.assertEqual(p['Range'], s['Range'])
            z = R[ae]; self.assertEqual((z['Animation'], z['Animation.TemporalAction'], z['Animation.UseInvokerAsOwner']), (an, 'None', 'yes')); self.assertEqual((A[an]['Weapon'], A[an]['Damage'], A[an]['Damage.DealtByInvoker'], A[an]['Normalized']), ('EUCHPulse', '1', 'yes', 'no')); self.assertIn(an, R['Animations'].values())
            self.assertLess(int(z['Duration']), 2 * int(A[an]['Damage.Delay']), 'tia bi cat thi khong duoc hut them dot nao')
        self.assertNotIn('AttachEffect.DisallowedTypes', R['EUCHBeam']); self.assertNotIn('Crit.Chance', R['EUCHBeamWH'])                 # chua co Warshop thi khong xoa, khong hoi mau
        self.assertEqual(R[R['EUCHPulse']['Projectile']]['ReturnWeapon'], 'EUCHMend')
        for w in ('EUCHPulse', 'EUCHMend', 'EUCHThaw', 'EUCHWave'): self.assertIn(w, R['WeaponTypes'].values())                       # khong xe nao cam truc tiep nen phai khai bao thi game moi doc
        h = R['EUCHMendWH']; self.assertEqual((h['AffectsEnemies'], h['AffectsOwner'], h['AffectsAllies'], h['AllowDamageOnSelf'], h['ApplyModifiersOnNegativeDamage']), ('no', 'yes', 'yes', 'yes', 'yes')); self.assertEqual(V('EUCHMendWH')[6:], [0] * 5)

    def test_heal_is_a_share_of_the_victim(self):
        """thoi gian xoa = 10 x mau / Damage; moi dot hut hoi mot luong co dinh, nen tong hoi ti le voi mau bi xoa"""
        mend = -int(R['EUCHMend']['Damage'])
        for w, an in (('EUCHRift', 'EUCHDR'), ('EUCHRiftE', 'EUCHDRE')):
            step = int(A[an]['Damage.Delay']) * 900 // int(A[an]['Rate']); hp = step * int(R[w]['Damage']) / 10; self.assertTrue(.45 <= mend / hp <= .55, (w, mend / hp))
            for left in (50, 62, 150, 200, 400): q = 10 * left / int(R[w]['Damage']) // step * mend / left; self.assertTrue(.24 <= q <= .55, (w, left, q))

    def test_effects(self):
        for n, pal in (('EUCHMZ', 'euprfx'), ('EUCHHT', 'euprfx'), ('EUCHFZ', 'euprfx'), ('EUCHFE', 'euprfx'), ('EUCHER', 'euprfx'), ('EUCHHL', 'euchfx'), ('EUCHHS', 'euchfx')):
            a = A[n]; self.assertIn(n, R['Animations'].values()); self.assertEqual(a['CustomPalette'], pal + '.pal'); b = open(os.path.join(ROOT, 'assets', 'allied', n.lower() + '.shp'), 'rb').read(); self.assertEqual(int(a['End']), struct.unpack_from('<4H', b)[3] - 1); self.assertLess(len(b), 60000)
        self.assertEqual((R['EUCHRiftWH']['Temporal.WarpAway'], A['EUCHFZ']['LoopCount']), ('EUCHER', '-1')); self.assertIn(f"[{A['EUCHHL']['Report']}]", SOUNDS)


if __name__ == '__main__': unittest.main()
