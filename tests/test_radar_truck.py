"""Radar Truck (Chau Au) va cho cho linh cua Humvee (My): hai xe doi xung, mot ben do, mot ben cho."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl
R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); T, H, P = R['EURDT'], R['USHMV'], A['EURDT']; F = lambda d, n: os.path.join(ROOT, 'assets', d, n)


def points(L):
    t, V = L; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); return mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91]))


class RadarTruck(unittest.TestCase):
    def test_roles_mirror(self):
        self.assertEqual((H['Passengers'], H['SizeLimit'], H['PipScale']), ('1', '1', 'Passengers')); self.assertNotIn('OpenTopped', H); self.assertNotIn('Passengers', T); self.assertNotIn('Sensors', H)
        self.assertGreaterEqual(int(T['Sight']), int(H['Sight']) * 1.5); self.assertLess(int(T['Sight']), 15, 'kem thap do dung yen cua MO'); self.assertNotIn('SIGHT', T['VeteranAbilities'])
        self.assertLess(int(T['Speed']), int(H['Speed'])); self.assertGreater(int(T['Cost']), int(H['Cost'])); self.assertEqual(T['Prerequisite'], H['Prerequisite']); self.assertIn('EURDT', R['VehicleTypes'].values())

    def test_detection(self):
        self.assertEqual((T['Sensors'], T['SensorsSight'], T['DetectDisguise']), ('yes', '9', 'yes')); self.assertNotIn('DetectDisguiseRange', T, 'chi chay cho cong trinh')
        ae = R[T['AttachEffect.AttachTypes']]; a = A[ae['Animation']]; w = R[R[a['Weapon']]['Warhead']]; self.assertEqual(int(a['Damage.Delay']) * 900 // int(a['Rate']), 60); self.assertLess(int(a['Damage.Delay']), int(a['LoopEnd']))
        self.assertEqual((w['RemoveDisguise'], w['AffectsOwner'], w['AffectsAllies'], w['EffectsRequireVerses'], w['Malicious']), ('yes', 'no', 'no', 'no', 'no')); self.assertEqual({float(v.rstrip('%')) for v in w['Verses'].split(',')}, {0.}); self.assertLess(int(w['CellSpread']), int(T['SensorsSight']))
        for k, v in (('AttachEffectTypes', T['AttachEffect.AttachTypes']), ('Animations', ae['Animation']), ('WeaponTypes', a['Weapon']), ('Warheads', R[a['Weapon']]['Warhead'])): self.assertIn(v, R[k].values())

    def test_gun_is_self_defence(self):
        dps = lambda n: float(R[n]['Damage']) / float(R[n]['ROF'])
        for k in ('Primary', 'ElitePrimary'): self.assertTrue(.7 < dps(T[k]) / dps(H[k]) < .85); self.assertLess(float(R[T[k]]['Range']), float(R[H[k]]['Range'])); self.assertIn(T[k], R['WeaponTypes'].values())

    def test_radar_spins(self):
        h = open(F('allied', 'eurdt.hva'), 'rb').read(); n, s = struct.unpack('<2I', h[16:24]); self.assertEqual((n, s), (24, 2)); self.assertLessEqual(n, 32, 'game nho toi da 32 khung'); self.assertTrue(int(T['IdleRate']) == int(T['WalkRate']) > 0); self.assertEqual(P['ShadowIndices'], '0,1')
        M = np.frombuffer(h[24 + 16 * s:], '<f4').reshape(n, s, 3, 4); a = np.unwrap(np.arctan2(M[:, 1, 1, 0], M[:, 1, 0, 0])); np.testing.assert_allclose(np.diff(a), 2 * np.pi / n, atol=1e-4); self.assertTrue((M[:, 0] == M[0, 0]).all(), 'than xe dung yen')

    def test_radar_clears_cab_and_gun(self):
        import make_radar_truck as M
        L = vxl(F('allied', 'eurdt.vxl'))[1]; r = points(L[1]); far = np.hypot(r[:, 0], r[:, 1]).max(); g = points(vxl(F('allied', 'eurdttur.vxl'))[1][0]); self.assertGreater(M.OFF - np.hypot(g[:, 0], g[:, 1])[g[:, 0] < 0].max() + 2.5, M.RF + far, 'tam radar quay khong cham be sung')
        b = points(L[0]); near = np.hypot(b[:, 0] - M.RF, b[:, 1]) < far; self.assertLess(b[near & (abs(b[:, 1]) < 9), 2].max(), M.RZ + 1.6)

    def test_files_and_muzzle(self):
        for n in ('eurdt.vxl', 'eurdt.hva', 'eurdttur.vxl', 'eurdttur.hva', P['CameoPCX'], P['AltCameoPCX']): self.assertTrue(os.path.isfile(F('allied', n)), n)
        for q in T['DestroyAnim'].split(','): self.assertTrue(os.path.isfile(F('die', q.lower() + '.shp'))); self.assertIn(q, R['Animations'].values())
        import make_radar_truck as M
        self.assertEqual((P['PrimaryFireFLH'], P['TurretOffset']), (','.join(str(round(6.034 * v)) for v in M.MUZ), str(round(6.034 * M.OFF)))); q = points(vxl(F('allied', 'eurdttur.vxl'))[1][0]); self.assertLess(np.linalg.norm(q - np.array(M.MUZ), axis=1).min(), 1.5)
        for t, V in vxl(F('allied', 'eurdt.vxl'))[1] + vxl(F('allied', 'eurdttur.vxl'))[1]: self.assertFalse({v[0] for v in V.values()} & set(range(204, 240)), 'mau hong cua bang mau goc')


if __name__ == '__main__': unittest.main()
