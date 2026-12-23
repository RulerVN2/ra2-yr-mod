"""Ba xe cam tu phe Xo Viet: Demolition Truck, Warhead Carrier, Blast Runner (docs/SOVIET.md)."""
import os, re, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import vanilla_grade as G
from ttk_table import damage_factor
from veterancy_table import load
R, A, S, AI = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini', 'aimod.ini')); SV = os.path.join(ROOT, 'assets', 'soviet')
D, W, B = 'DTRUCK', 'SVWHC', 'SVBRN'; ALL = (D, W, B); N = lambda u, k: float(R[u][k]); gun = lambda u: R[R[u]['Primary']]; hit = lambda u, a: float(gun(u)['Damage']) * damage_factor(R, gun(u)['Warhead'], a)


class DemoTrucks(unittest.TestCase):
    def test_one_variant_per_country(self):
        """moi nuoc dung mot ban, khong nuoc nao bi bo sot"""
        H = [h for u in ALL for h in R[u]['RequiredHouses'].split(',')]; self.assertEqual(sorted(H), ['Africans', 'Arabs', 'Confederation', 'Russians'])
        self.assertEqual((R[D]['RequiredHouses'], R[B]['RequiredHouses']), ('Russians', 'Confederation'))
        for u in ALL: self.assertEqual(R[u]['Owner'], R[u]['RequiredHouses'], u)
        for u in (W, B): self.assertIn(u, R['VehicleTypes'].values()); self.assertEqual(R[u]['Prerequisite'], 'NAWEAP,RADAR')

    def test_nerfed_like_mental_omega(self):
        """ban goc: 300 sat thuong, linh an du. Theo Mental Omega: 180, linh an 15 den 20 phan tram"""
        self.assertEqual((gun(D)['Damage'], N(D, 'Strength'), N(D, 'Speed'), N(D, 'Cost')), ('180', 350, 6, 1300)); self.assertNotIn('RadLevel', gun(D))
        for a in ('none', 'flak', 'plate'): self.assertLessEqual(damage_factor(R, 'SVDemoBombWH', a), .2)
        for u in ALL:
            self.assertLess(float(gun(u)['Damage']), 225, u)                       # duoi ba phan tu ban goc
            for a in ('medium', 'heavy'): self.assertLess(hit(u, a), 210, u)           # ban goc 150 len giap vua, nhung xe tang goc chi 400 mau; o day khong qua nua cay Rhino
            self.assertLess(hit(u, 'medium'), .5 * N('HTNK', 'Strength'), u); self.assertLess(hit(u, 'heavy'), .4 * N('USM1', 'Strength'), u)

    def test_roles(self):
        """Dong Au: trau, cham, manh; My Latin: nhanh, mong, re, no nho"""
        for k, s in (('Strength', 1), ('Cost', 1), ('Speed', -1), ('ROT', -1), ('Weight', 1)): self.assertTrue(s * N(W, k) > s * N(D, k) > s * N(B, k), k)
        self.assertTrue(float(gun(W)['Damage']) > float(gun(D)['Damage']) > float(gun(B)['Damage'])); self.assertLess(N('SVFireBombWH', 'CellSpread'), N('SVDemoBombWH', 'CellSpread'))
        for a in ('defense', 'steel'): self.assertGreater(hit(D, a), hit(B, a) * 1.4)
        self.assertGreater(hit(B, 'none'), hit(D, 'none'), 'lua xang diet linh'); self.assertEqual((gun(W)['RadLevel'], gun(B)['RadType']), ('200', 'SVNapalmRad')); self.assertIn('SVNapalmRad', R['RadiationTypes'].values())

    def test_no_chain_reaction(self):
        """no canh nhau khong keo ca doan no theo: moi vu no lay chua den 30 phan tram mau xe cam tu khac"""
        for u in ALL:
            self.assertEqual(R[u]['Armor'], 'bomb')
            for v in ALL: self.assertLess(hit(u, 'bomb'), .3 * N(v, 'Strength'), (u, v))

    def test_suicide_logic(self):
        for u in ALL:
            r = R[u]; self.assertEqual((r['Deployer'], r['DeployFire'], r['DeployFireWeapon'], r['Explodes'], r['CanPassiveAquire']), ('yes', 'yes', '0', 'yes', 'no'), u); self.assertEqual(r['DeathWeapon'], r['Primary']); g = gun(u); self.assertEqual((g['Suicide'], g['OmniFire']), ('yes', 'yes'))
            self.assertIn(g['Warhead'], R['Warheads'].values()); self.assertIn(r['Primary'], R['WeaponTypes'].values()); self.assertEqual(r['DieSound'], g['Report']); self.assertIn(r['DieSound'], S)
            for w in re.findall(r'\$?([a-z]{3}bl\d)', S[g['Report']]['Sounds']): self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'sound', w + '.wav')), w)
        self.assertEqual(len({R[u]['DieSound'] for u in ALL}), 3)

    def test_ai_can_build_its_truck(self): self.assertEqual(AI['0EC797DC-G']['0'], '1,SVWHC')          # doi Libya

    def test_art(self):
        for u in ALL:
            i = R[u]['Image']; a = A[i]
            for f in (i.lower() + '.vxl', i.lower() + '.hva', a['CameoPCX'], a['AltCameoPCX']): self.assertTrue(os.path.isfile(os.path.join(SV, f)), f)
        for n in ('SVDMX', 'SVWHX', 'SVBRX', 'SVBRF'):
            self.assertIn(n, R['Animations'].values()); s = G.load(os.path.join(SV, n.lower() + '.shp')); self.assertEqual(int(A[n]['End']), len(s) - 1, n); self.assertTrue(os.path.isfile(os.path.join(SV, A[n]['CustomPalette'])))
        self.assertEqual(R['SVFireSpreadWH']['AnimList'], 'SVBRF'); self.assertEqual({float(v.rstrip('%')) for v in R['SVFireSpreadWH']['Verses'].split(',')}, {0.})


if __name__ == '__main__': unittest.main()
