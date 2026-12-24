"""Vulcan cua Latin Union: xe phong rocket napalm cong thanh, hai che do ban. Doi chieu Buratino cua Mental Omega (1350, 360 mau, 8 x 45 hoac 8 x 60 moi 150 khung, tam 5 den 15)."""
import os, struct, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from ttk_table import damage_factor
R, A, AI = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini')); U, V = R['LTVUL'], R['LTVUM']; F = lambda d, n: os.path.join(ROOT, 'assets', d, n)
salvo = lambda g, a: float(R[g]['Damage']) * int(R[g]['Burst']) * damage_factor(R, R[g]['Warhead'], a)


class Vulcan(unittest.TestCase):
    def test_latin_tier3(self):
        for u in (U, V): self.assertEqual((u['Owner'], u['RequiredHouses'], u['Prerequisite']), ('Confederation', 'Confederation', 'NAWEAP,NATECH'))
        self.assertEqual((V['TechLevel'], V['GroupAs']), ('-1', 'LTVUL'), 'che do hai khong hien tren thanh xay dung')
        for k, L in (('VehicleTypes', ['LTVUL', 'LTVUM']), ('WeaponTypes', [u[p] for u in (U, V) for p in ('Primary', 'ElitePrimary')]), ('Warheads', ['LTVulcanWH']), ('Animations', ['LTVHX', *U['DestroyAnim'].split(',')])):
            for v in L: self.assertIn(v, R[k].values())

    def test_two_modes_same_truck(self):
        """doi qua doi lai bang phim trien khai; ngoai vu khi va hop phong thi giong het nhau"""
        self.assertEqual((U['Convert.Deploy'], V['Convert.Deploy'], U['IsSimpleDeployer'], V['IsSimpleDeployer']), ('LTVUM', 'LTVUL', 'yes', 'yes')); D = {'Name', 'Image', 'Primary', 'ElitePrimary', 'Convert.Deploy', 'TechLevel', 'GroupAs'}
        self.assertEqual({k: v for k, v in U.items() if k not in D}, {k: v for k, v in V.items() if k not in D})
        for s in ('.vxl', '.hva'): self.assertEqual(open(F('latin', 'ltvul' + s), 'rb').read(), open(F('latin', 'ltvum' + s), 'rb').read())
        self.assertNotEqual(open(F('latin', 'ltvultur.vxl'), 'rb').read(), open(F('latin', 'ltvumtur.vxl'), 'rb').read())
        P = [R[R[u['Primary']]['Projectile']] for u in (U, V)]; self.assertGreaterEqual(float(P[1]['BallisticScatter.Min']), 2 * float(P[0]['BallisticScatter.Max'])); self.assertGreater(float(R['LTVulcanSpread']['Damage']), float(R['LTVulcanSalvo']['Damage']))

    def test_siege_not_antitank(self):
        for g in ('LTVulcanSalvo', 'LTVulcanSpread'):
            self.assertLess(salvo(g, 'heavy'), .12 * float(R['HTNK'].get('Strength', 400)) * 2, 'gan nhu vo hai voi xe tang'); self.assertGreater(salvo(g, 'defense'), 4 * salvo(g, 'heavy')); self.assertGreater(salvo(g, 'flak'), 5 * salvo(g, 'heavy'))
            G = R[g]; self.assertEqual((G['Range'], G['MinimumRange']), ('14', '5')); self.assertEqual(R[G['Projectile']]['AA'], 'no')
        W = R['LTVulcanWH']; self.assertEqual((W['Versus.aircraft'], W['Versus.airship']), ('0%', '0%')); self.assertLess(float(R['LTVulcanSalvo']['Range']), 18, 'V3 Launcher van ban xa hon (goc cua game: 18)')

    def test_muzzles_match_model(self):
        import make_vulcan as M
        for n in M.GOC:
            P = A[n.upper()]; L = [','.join(map(str, q)) for q in M.flh(n)]; self.assertEqual(len(set(L)), int(R['LTVulcanSalvo']['Burst']))
            for e in ('', 'Elite'): self.assertEqual([P[f'{e}PrimaryFireFLH.Burst{i}'] for i in range(8)], L)

    def test_files(self):
        for n in ('ltvul.vxl', 'ltvul.hva', 'ltvultur.vxl', 'ltvultur.hva', 'ltvum.vxl', 'ltvumtur.vxl', 'ltvumtur.hva', 'ltvhx.shp', A['LTVUL']['CameoPCX'], A['LTVUL']['AltCameoPCX']): self.assertTrue(os.path.isfile(F('latin', n)), n)
        for q in U['DestroyAnim'].split(','): self.assertTrue(os.path.isfile(F('die', q.lower() + '.shp')))
        self.assertEqual(struct.unpack('<4H', open(F('latin', 'ltvhx.shp'), 'rb').read(8))[3], int(A['LTVHX']['End']) + 1)

    def test_ai_team(self):
        t = AI['0F71A018-G']; self.assertEqual(AI[t['TaskForce']]['0'], '1,LTVUL'); T = AI['AITriggerTypes']; v = T['0F71A00C-G'].split(','); self.assertEqual((len(v), v[1], v[2], v[5]), (len(T['0F71A009-G'].split(',')), '0F71A018-G', 'Confederation', 'NATECH'))


if __name__ == '__main__': unittest.main()
