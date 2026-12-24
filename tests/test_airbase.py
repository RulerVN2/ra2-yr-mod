"""Airbase va Sapsan dung chung cho moi phe Xo Viet. Doi chieu Soviet Airbase (1000$, 1100 mau, 4 cho dau, khong radar) va Foxtrot (1350$, 230 mau) cua Mental Omega."""
import os, re, subprocess, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from ttk_table import damage_factor
from polish_abrams import load as vxl
import vanilla_grade as G
R, A, AI, DEV = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini', 'dev/test.ini')); B, U, I = R['SVAIRB'], R['SVSPS'], A['NASAPB']; SV = os.path.join(ROOT, 'assets', 'soviet'); SOV = {'Russians', 'Confederation', 'Africans', 'Arabs'}
split = lambda s: s.split(';')[0].strip().split(','); num = lambda s: float(split(s)[0]); shp = lambda k: G.load(os.path.join(SV, 'ngsapb' + k + '.shp')); sortie = lambda w, a: num(R[w]['Damage']) * num(R[w]['Strafing.Shots']) * damage_factor(R, R[w]['Warhead'], a)


class Airbase(unittest.TestCase):
    def test_every_soviet_faction_shares_it(self):
        for x in (B, U): self.assertEqual((set(split(x['Owner'])), set(split(x['RequiredHouses']))), (SOV, SOV))
        self.assertIn('SVAIRB', R['BuildingTypes'].values()); self.assertIn('SVSPS', R['AircraftTypes'].values()); self.assertEqual((B['AIBasePlanningSide'], B['AIBuildThis']), ('1', 'yes')); self.assertEqual(U['Prerequisite'], 'SVAIRB')

    def test_works_as_an_airfield(self):
        self.assertEqual([B[k] for k in ('Factory', 'UnitReload', 'Helipad', 'NumberOfDocks', 'Radar')], ['AircraftType', 'yes', 'yes', '4', 'no']); self.assertEqual((num(B['Cost']), num(B['Strength'])), (800, 1100)); self.assertIn('SVSPS', split(R['General']['PadAircraft']))
        for u in ('ORCA', 'BEAG', 'USF22', 'USF22L', 'USTHBD', 'SVSPS'): self.assertEqual(set(split(R[u].get('Dock') or R['USF22']['Dock'])), {'GAAIRC', 'AMRADR', 'SVAIRB'}, u)

    def test_docks_match_the_painted_marks(self):
        out = subprocess.check_output(['node', '-e', "console.log('@'+require('./tools/orbital_uplink/airbase.js').DOCK.join(','))"], cwd=ROOT, text=True).split('@')[1]; D = np.array([float(q) for q in out.split(',')]).reshape(-1, 2)
        O = np.array([[float(q) for q in I[f'DockingOffset{k}'].split(',')[:2]] for k in range(4)]); self.assertLess(abs(O - D * 256 / 42.426).max(), 1.5); self.assertEqual(I['Foundation'], '3x5')
        self.assertTrue((abs(O[:, 0]) + 0 < 384).all() and (abs(O[:, 1]) < 640).all(), 'cho dau phai nam trong nen')
        for i in range(4):
            for j in range(i): self.assertGreater(np.hypot(*(O[i] - O[j])) / 6.034, 45, 'hai may bay dau chong len nhau')

    def test_art(self):
        b, a, l, s = shp(''), shp('_a'), shp('_b'), shp('bb'); self.assertEqual((len(a), len(l), len(s), len(shp('mk'))), (96, 60, 4, 60)); self.assertTrue(b.shape[1:] == a.shape[1:] == l.shape[1:] == s.shape[1:])
        self.assertFalse(((b[0] > 0) & (s[0] > 0)).any(), 'duong bang thuoc san, khong thuoc than nha'); self.assertGreater((s[0] > 0).sum(), 9500)
        for k in range(15): self.assertTrue((s[0][l[k] > 0] > 0).mean() > .75, k)
        self.assertGreater((l[0] != l[1]).sum(), 0); self.assertFalse(l[30:].any())
        for n, e in (('NASAPB_A', 24), ('NASAPB_AD', 48), ('NASAPB_B', 15), ('NASAPB_BD', 30)): self.assertEqual(int(A[n]['LoopEnd']), e); self.assertIn(n, R['Animations'].values())

    def test_sapsan_role(self):
        f, s = 'F22Missile', 'SVSapsanRocket'; self.assertEqual((U['Armor'], U['Ammo'], U['Primary'], U['ElitePrimary']), ('aircraft', '1', s, s + 'E')); self.assertTrue(num(R['USF22']['Cost']) > num(U['Cost']) >= 1200)
        self.assertGreater(sortie(s, 'flak'), 2.5 * sortie(f, 'flak')); self.assertLess(sortie(s, 'heavy'), 1.05 * sortie(f, 'heavy')); self.assertLess(sortie(s, 'wood'), .55 * sortie(f, 'wood'))
        self.assertGreaterEqual(num(R['SVSapsanWH']['CellSpread']), 1); self.assertTrue(1.2 < sortie(s + 'E', 'heavy') / sortie(s, 'heavy') < 2)
        for w in (s, s + 'E'): self.assertEqual((R[w]['Strafing'], R[w]['Strafing.SimulateBurst'], R[w]['Burst'], R[R[w]['Projectile']]['AA']), ('yes', 'yes', '1', 'no')); self.assertIn(R[w]['Report'], load(os.path.join(ROOT, 'mod', 'soundmod.ini')))

    def test_sapsan_model(self):
        (t, V), = vxl(os.path.join(SV, 'svsps.vxl'))[1]; K = np.array(list(V)); c = np.array([v[0] for v in V.values()]); team = ((c >= 16) & (c < 32)).mean(); self.assertTrue(.025 < team < .12, team)
        d = np.ptp(K, axis=0) / 2; self.assertTrue(72 < d[0] < 84 and 48 < d[1] < 62, d)
        for k in ('CameoPCX', 'AltCameoPCX'): self.assertTrue(os.path.isfile(os.path.join(SV, A['SVSPS'][k])))
        self.assertTrue(os.path.isfile(os.path.join(SV, I['CameoPCX'])))

    def test_computer_uses_it(self):
        T = {v.split(',')[2]: v.split(',') for v in AI['AITriggerTypes'].values() if 'SVAIRB' in v}; self.assertEqual(set(T), SOV)
        for v in T.values(): self.assertEqual((len(v), v[1], v[5]), (18, '0F71A01A-G', 'SVAIRB'))
        self.assertIn('0F71A01A-G', AI['TeamTypes'].values()); f = AI['0F71A01A-G']['TaskForce']; self.assertIn(f, AI['TaskForces'].values()); self.assertEqual(AI[f]['0'], '3,SVSPS'); self.assertIn('SVAIRB', split(DEV['SVTestBaseSW']['Deliver.Types']))


if __name__ == '__main__': unittest.main()
