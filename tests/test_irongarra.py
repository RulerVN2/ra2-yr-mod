"""Iron Garra cua Latin Union: xe tang hang nang, chi Firebrand len duoc va phun lua tu trong ra. Doi chieu Catastrophe Tank cua Mental Omega (1600, 620 mau, 150 / 80 khung, tam 7,5, mot cho ngoi)."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from ttk_table import damage_factor
from polish_abrams import load as vxl
R, A, AI, SND = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini', 'soundmod.ini')); U, G, P, B = R['LTMST'], R['LTGarraGun'], A['LTMST'], R['SVBRAND']; F = lambda d, n: os.path.join(ROOT, 'assets', d, n)
dps = lambda n, a: float(R[n]['Damage']) * int(R[n].get('Burst', 1)) * 15 / float(R[n]['ROF']) * damage_factor(R, R[n]['Warhead'], a)


def points(p):
    t, V = vxl(p)[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); return mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91])), V


class IronGarra(unittest.TestCase):
    def test_latin_only_and_registered(self):
        self.assertEqual((U['Owner'], U['RequiredHouses'], U['Prerequisite'], U['UIName']), ('Confederation', 'Confederation', 'NAWEAP,LTWLAB', 'NOSTR:Iron Garra')); W = [U[k] for k in ('Primary', 'ElitePrimary', 'Secondary', 'EliteSecondary')]
        for k, V in (('VehicleTypes', ['LTMST']), ('WeaponTypes', W), ('Warheads', ['LTGarraWH', 'LTGarraEWH']), ('Animations', [*U['DestroyAnim'].split(','), *(R[R[w]['Warhead']]['AnimList'] for w in W[:2]), *G['Anim'].split(','), *R['LTGarraGunE']['Anim'].split(',')])):
            for v in V: self.assertIn(v, R[k].values())

    def test_only_firebrand_rides(self):
        """khoa Passengers.Allowed cua Ares chi co mot ten; Firebrand vua cho, dung vu khi chinh khi ngoi trong, cung phe voi xe"""
        self.assertEqual((U['Passengers.Allowed'], U['Passengers'], U['OpenTopped'], U['PipScale']), ('SVBRAND,SVBRANDN', '1', 'yes', 'Passengers')); self.assertLessEqual(int(B['Size']), int(U['SizeLimit'])); self.assertEqual((B['OpenTransportWeapon'], B['RequiredHouses']), ('0', U['RequiredHouses'])); self.assertNotEqual(R[B['Primary']].get('FireInTransport'), 'no')
        self.assertEqual([k for k, d in R.items() if 'SVBRAND' in d.get('Passengers.Allowed', '')], ['LTMST'])

    def test_rider_does_not_shorten_gun(self):
        self.assertEqual(U['OpenTopped.IgnoreRangefinding'], 'yes'); self.assertLess(float(R[B['Primary']]['Range']) + float(U['OpenTopped.RangeBonus']), float(G['Range']), 'phai lai gan moi phun lua duoc')

    def test_gun_and_flame_complement(self):
        """phao gioi danh xe, gan nhu vo dung voi linh; lua thi nguoc lai"""
        self.assertLess(dps('LTGarraGun', 'none'), .3 * dps('LTGarraGun', 'medium')); j = B['Primary']; self.assertGreater(dps(j, 'none'), 2.5 * dps('LTGarraGun', 'none')); self.assertLess(dps(j, 'medium'), .2 * dps('LTGarraGun', 'medium'))
        for w in ('Primary', 'ElitePrimary'): self.assertNotEqual(R[R[U[w]]['Projectile']].get('AA'), 'yes')
        for w in ('Secondary', 'EliteSecondary'): p = R[R[U[w]]['Projectile']]; self.assertEqual((p['AA'], p['AG']), ('yes', 'no')); self.assertEqual(R[U[w]]['Burst'], '4')

    def test_between_rhino_and_apocalypse(self):
        a, h = R['APOC'], R['HTNK']; self.assertTrue(int(h['Strength']) < int(U['Strength']) < .7 * int(a['Strength'])); self.assertTrue(.75 < int(U['Cost']) / int(a['Cost']) < .85); self.assertTrue(.6 < dps('LTGarraGun', 'heavy') / dps('SVApocGun', 'heavy') < .8); self.assertGreater(dps('LTGarraGun', 'medium'), 1.2 * dps('SVRhinoGun', 'medium'))

    def test_ai_team(self):
        t = AI['0F71A01B-G']; k = AI[t['TaskForce']]; self.assertEqual((k['0'], k['1']), ('2,LTMST', '3,SVBRAND')); v = AI['AITriggerTypes']['0F71A031-G'].split(','); self.assertEqual((len(v), v[1], v[2], v[5]), (len(AI['AITriggerTypes']['0F71A00C-G'].split(',')), '0F71A01B-G', 'Confederation', 'LTWLAB')); self.assertIn('0F71A01B-G', AI['TeamTypes'].values()); self.assertIn(t['TaskForce'], AI['TaskForces'].values())

    def test_apocalypse_is_russian(self):
        """nhu MO, chi Russia co Apocalypse; may tinh hai phe kia khong duoc goi doi co xe no khong dong duoc"""
        self.assertEqual(R['APOC']['RequiredHouses'], 'Russians'); T = AI['AITriggerTypes']; H = {}
        for k in ('0CAD5AEC-G', '0D2C45DC-G', *(f'0F71A03{i}-G' for i in range(2, 8))): v = T[k].split(','); self.assertEqual((len(v), v[5]), (18, {'Russians': 'SVURAL', 'Confederation': 'LTWLAB'}.get(v[2], 'EBNHRT'))); H.setdefault(v[1], []).append(v[2])
        L, E = ['Confederation'], ['Africans', 'Arabs']; self.assertEqual(H, {'0CAD3CBC-G': ['Russians'], '0CA1614C-G': ['Russians'], '0F71A01C-G': L, '0F71A01D-G': L, '0F71A01E-G': E, '0F71A01F-G': E})
        for t, w in (('0F71A01C-G', '4,LTMST'), ('0F71A01D-G', '1,LTMST'), ('0F71A01E-G', '2,EBSVG'), ('0F71A01F-G', '1,EBSVG')): self.assertEqual(AI[AI[t]['TaskForce']]['0'], w); self.assertIn(t, AI['TeamTypes'].values()); self.assertIn(AI[t]['TaskForce'], AI['TaskForces'].values())

    def test_files_and_sound(self):
        for n in ('ltmst.vxl', 'ltmst.hva', 'ltmsttur.vxl', 'ltmsttur.hva', P['CameoPCX'], P['AltCameoPCX']): self.assertTrue(os.path.isfile(F('latin', n)), n)
        for q in U['DestroyAnim'].split(','): self.assertTrue(os.path.isfile(F('die', q.lower() + '.shp')))
        for s in SND[G['Report']]['Sounds'].split(): self.assertTrue(os.path.isfile(F('sound', s.lstrip('$') + '.wav')), s)

    def test_muzzles_sit_on_the_model(self):
        import make_irongarra as M
        r = lambda *v: ','.join(str(round(round(6.034 * x) * .9)) for x in v); self.assertEqual((P['PrimaryFireFLH'], P['SecondaryFireFLH'], P['AlternateFLH0']), (r(M.GF, 0, M.GZ), r(M.RF + 2, M.RY, M.RZ), r(M.FF, M.FY, M.FZ)))
        q, V = points(F('latin', 'ltmsttur.vxl')); self.assertLess(abs(q[:, 0].max() - M.GF * .9), 1); C = np.array([v[0] for v in V.values()]); red = q[np.isin(C, (201, 202))]; self.assertEqual({(y > M.RY * .9, z > M.RZ * .9) for y, z in red[:, 1:]}, {(a, b) for a in (False, True) for b in (False, True)})
        for i in range(4): f, y, z = (float(v) / 6.034 for v in P[f'SecondaryFireFLH.Burst{i}'].split(',')); self.assertLess(np.linalg.norm(red - (f, y, z), axis=1).min(), 1.5, 'moi ten lua ra tu mot ong')
        self.assertLess(np.linalg.norm(q - np.array((M.FF, M.FY, M.FZ)) * .9, axis=1).min(), 2, 'lua phun ra tu ong canh nong')

    def test_colours_and_size(self):
        for n in ('ltmst.vxl', 'ltmsttur.vxl'): self.assertFalse({v[0] for v in points(F('latin', n))[1].values()} & set(range(204, 256)), 'mau hong cua bang mau goc')
        w = lambda d, n: np.ptp(points(F(d, n))[0][:, 1]); self.assertTrue(w('soviet', 'svrhn.vxl') < w('latin', 'ltmst.vxl') < w('soviet', 'svapx.vxl'))


if __name__ == '__main__': unittest.main()
