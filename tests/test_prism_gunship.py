"""Prism Gunship: chi Chau Au sau Chrono Warshop; tia chi ban dat, ten lua chi ban may bay, phim D mo man khuc xa; yeu hon goi goc; hinh, diem ban, hieu ung va tieng khop nhau."""
import os, struct, sys, unittest, wave
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl
from fit_units import heso
from vanilla_grade import load as shp

R, A, SND = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini')); AL = os.path.join(ROOT, 'assets', 'allied'); U, P = R['EUPGS'], A['EUPGS']; V = lambda w: [int(x.split(';')[0].strip().rstrip('%')) for x in R[w]['Verses'].split(',')]


class PrismGunship(unittest.TestCase):
    def test_faction_and_tier(self):
        for k in ('Owner', 'RequiredHouses'): self.assertEqual(U[k], 'Germans,French,British')
        self.assertEqual(set(U['Prerequisite'].split(',')), {'GAWEAP', 'GATECH', 'GACWSP'}); self.assertIn('EUPGS', R['VehicleTypes'].values()); self.assertEqual(U['ROT'], U['JumpjetTurnRate'], 'Phobos khuyen dat bang nhau')

    def test_weapon_slots(self):
        self.assertEqual((U['IsGattling'], U['WeaponStages'], U['WeaponCount'], U['TurretCount'], U['DeployFireWeapon']), ('yes', '1', '3', '1', '2'))
        for e in ('', 'Elite'):
            self.assertEqual((U[f'{e}Primary'], U[f'{e}Secondary'], U[f'{e}Weapon3']), (U[f'{e}Weapon1'], U[f'{e}Weapon2'], 'EUPGScreen')); g, a = R[U[f'{e}Weapon1']], R[U[f'{e}Weapon2']]
            self.assertNotIn('AA', R[g['Projectile']]); self.assertIn(a['Projectile'], ('AAHeatSeeker', 'ALSeekerE')); self.assertEqual((g['Ammo'], a['Ammo']), ('0', '0'), 'chi man khuc xa ton dan')
            for w in (g, a): self.assertNotIn('Report', w, 'kieu Gattling khong phat Report'); self.assertIn(A[w['Anim']]['Report'], SND)

    def test_weaker_than_the_package(self):
        g, v = R['EUPGBeam'], V('EUPGWH'); d = [int(g['Damage']) / int(g['ROF']) * x / 100 for x in v]; w = R['EUPGWH']; self.assertLess(float(w['CellSpread']), 2.5)
        self.assertTrue(all(x < 180 / 72 * .8 for x in d)); self.assertGreater(d[0], 2 * d[4], 'chu yeu diet linh'); pr = V('CometWH')
        for i in (6, 7, 8): self.assertLess(d[i], pr[i] / 100, 'Prism Tank (100 moi 100 khung hinh) van la thu pha nha')
        self.assertLess(int(w['Versus.defense'].rstrip('%')), v[7]); self.assertLessEqual(float(g['Range']), 8); self.assertNotIn('FIREPOWER', U['EliteAbilities'])

    def test_screen(self):
        w, h, e = R['EUPGScreen'], R['EUPGScreenWH'], R['EURefractAE']; self.assertEqual((w['Ammo'], w['FireOnce'], U['Ammo'], U['Ammo.DeployUnlockMinimumAmount'], w['Damage']), ('1', 'yes', '1', '1', '0'))
        self.assertEqual((h['AffectsEnemies'], h['AffectsAllies'], h['AttachEffect.AttachTypes'], e['Cumulative']), ('no', 'yes', 'EURefractAE', 'no')); self.assertEqual(V('EUPGScreenWH')[6:], [0] * 5, 'khong che cong trinh')
        self.assertLessEqual(float(e['ArmorMultiplier']), 1.3); self.assertLessEqual(int(e['Duration']), 300); self.assertIn('EURefractAE', R['AttachEffectTypes'].values()); self.assertGreaterEqual(int(U['Reload']), int(e['Duration'])); self.assertEqual(U['Reload'], U['EmptyReload'])
        for k in ('ROFMultiplier', 'SpeedMultiplier'): self.assertNotIn(k, e, 'tang toc la viec cua Chrono Overdrive')

    def test_muzzles_sit_on_the_turret(self):
        import make_prism_gunship as M
        K = heso('eupgs'); r = lambda p: ','.join(str(round(round(6.034 * v) * K)) for v in p); t, X = vxl(os.path.join(AL, 'eupgstur.vxl'))[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); q = mn + (np.array(list(X)) + .5) * (mx - mn) / np.array(list(t[88:91]))
        for e in ('', 'Elite'):
            self.assertEqual(P[f'{e}Weapon1FLH'], r(M.FLH['beam']))
            for i in range(4): self.assertEqual(P[f'{e}Weapon2FLH.Burst{i}'], r(M.FLH['msl'][i]))
        for p in (M.FLH['beam'], *M.FLH['msl'][:4]): self.assertLess(np.linalg.norm(q - np.array(p) * K, axis=1).min(), 1.6 * K, p)

    def test_barrel_is_slim(self):
        h, q = (np.array(list(vxl(os.path.join(AL, n + '.vxl'))[1][0][1])) for n in ('eupgs', 'eupgstur')); x = q[:, 0].max(); s = q[(q[:, 0] > x - 30) & (q[:, 2] < 22)]; self.assertLess(np.ptp(s[:, 1]) / np.ptp(h[:, 1]), .15)

    def test_files(self):
        for n in ('eupgs.vxl', 'eupgs.hva', 'eupgstur.vxl', 'eupgstur.hva', P['CameoPCX'], P['AltCameoPCX']): self.assertTrue(os.path.isfile(os.path.join(AL, n)), n)
        for n, k in (('eupgmz', 'EUPGMZ'), ('eupght', 'EUPGHT'), ('eupgsc', 'EUPGSC'), ('eupgsi', 'EUPGSI')):
            f = shp(os.path.join(AL, n + '.shp')); self.assertEqual(len(f) - 1, int(A[k]['End']), n); self.assertIn(k, R['Animations'].values()); self.assertLess(max(int(x.max()) for x in f), 32)
            for x in f: self.assertFalse(x[0].any() or x[-1].any() or x[:, 0].any() or x[:, -1].any(), n)

    def test_engine_loop_is_seamless(self):
        self.assertEqual(SND['EUPrismGunshipMove']['Control'], 'loop'); w = wave.open(os.path.join(ROOT, 'assets', 'sound', 'epgsm1.wav')); x = np.frombuffer(w.readframes(-1), '<i2').astype(float); d = abs(np.diff(x)); self.assertLess(abs(x[0] - x[-1]), np.percentile(d, 99.5))


class PaintedCameos(unittest.TestCase):
    def test_supplied_portraits(self):
        for u, d, n in (('USTANY', 'usa_t3', 'ustny'), ('SVVOLT', 'soviet', 'svvlt'), ('SVFLMT', 'soviet', 'svflm'), ('SVBRAND', 'soviet', 'svfbr'), ('SVLIQ', 'soviet', 'svliq'), ('SVBMB', 'soviet', 'svbmb')):
            self.assertEqual((A[u]['CameoPCX'], A[u]['AltCameoPCX']), (n + 'ic.pcx', n + 'el.pcx'))
            for e in ('ic', 'el'): b = open(os.path.join(ROOT, 'assets', d, f'{n}{e}.pcx'), 'rb').read(); self.assertEqual(struct.unpack_from('<4H', b, 4), (0, 0, 59, 47)); self.assertEqual((b[3], b[65]), (8, 1), 'Ares can PCX 8 bit mot lop')


if __name__ == '__main__': unittest.main()
