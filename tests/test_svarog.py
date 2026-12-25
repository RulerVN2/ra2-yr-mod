"""Svarog Cannon cua Eastern Bastion: phao hat nhan cham, trau, ban moi thu tren mat dat. Doi chieu Nuwa Cannon cua Mental Omega (130 / 120 khung, no lan 2 o, mau 1180, gia 2000)."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from ttk_table import damage_factor
from polish_abrams import load as vxl
R, A, AI = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini')); U, G, W, P = R['EBSVG'], R['SVSvarogGun'], R['SVSvarogWH'], A['EBSVG']; F = lambda d, n: os.path.join(ROOT, 'assets', d, n)
dps = lambda n, a: float(R[n]['Damage']) * int(R[n].get('Burst', 1)) * 15 / float(R[n]['ROF']) * damage_factor(R, R[n]['Warhead'], a)


def points(p):
    t, V = vxl(p)[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); return mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91])), V


class Svarog(unittest.TestCase):
    def test_bloc_only_and_registered(self):
        self.assertEqual((U['Owner'], U['RequiredHouses'], U['Prerequisite']), ('Africans,Arabs', 'Africans,Arabs', 'NAWEAP,EBNHRT'))
        for k, V in (('VehicleTypes', ['EBSVG']), ('WeaponTypes', [U['Primary'], U['ElitePrimary'], U['DeathWeapon']]), ('Warheads', [G['Warhead']]), ('Animations', [W['AnimList'], A[R[G['Projectile']]['Image']]['Trailer'], *U['DestroyAnim'].split(',')])):
            for v in V: self.assertIn(v, R[k].values())

    def test_slow_and_tough(self):
        a = R['APOC']; self.assertLess(int(U['Speed']), 4, 'Apocalypse cua game goc chay 4'); self.assertTrue(1.1 < int(U['Strength']) / int(a['Strength']) < 1.3); self.assertGreater(int(U['Cost']), int(a['Cost'])); self.assertEqual((U['Armor'], U['Turret'], U['SelfHealing']), ('heavy', 'no', 'yes'))

    def test_hits_everything_but_air(self):
        for n in (U['Primary'], U['ElitePrimary']): p = R[R[n]['Projectile']]; self.assertEqual((p['AA'], p['AG'], p['Arcing']), ('no', 'yes', 'yes'))
        self.assertEqual((W['Versus.aircraft'], W['Versus.airship']), ('0%', '0%')); self.assertGreaterEqual(min(float(v.rstrip('%')) for v in W['Verses'].split(',')), 55, 'khong loai muc tieu nao bi gan nhu mien nhiem')

    def test_role_is_area_not_duel(self):
        for a in ('medium', 'heavy'): self.assertTrue(.45 < dps(U['Primary'], a) / dps('SVApocGun', a) < .75, 'don van van thua Apocalypse')
        self.assertGreaterEqual(float(W['CellSpread']), 2); self.assertTrue(float(R['SVApocGun']['Range']) < float(G['Range']) <= 9); self.assertGreaterEqual(float(G['MinimumRange']), 1)
        self.assertGreater(float(G['Damage']) * damage_factor(R, 'SVSvarogWH', 'flak'), float(R['E1']['Strength']), 'mot phat ha mot GI'); self.assertGreater(int(G['RadLevel']), 0); self.assertLess(float(W['CellSpread']) * float(G['Damage']), 8 * 210 * .5, 'nho hon han Warhead Carrier')

    def test_ai_team(self):
        t = AI['0F71A017-G']; self.assertEqual(AI[t['TaskForce']]['0'], '1,EBSVG'); n = len(AI['AITriggerTypes']['0F71A009-G'].split(','))
        for k in ('0F71A00A-G', '0F71A00B-G'): v = AI['AITriggerTypes'][k].split(','); self.assertEqual((len(v), v[1], v[5]), (n, '0F71A017-G', 'EBNHRT'))

    def test_files_and_muzzle(self):
        for n in ('ebsvg.vxl', 'ebsvg.hva', 'ebsgs.shp', 'ebsgt.shp', 'ebsgx.shp', P['CameoPCX'], P['AltCameoPCX']): self.assertTrue(os.path.isfile(F('ebloc', n)), n)
        for q in U['DestroyAnim'].split(','): self.assertTrue(os.path.isfile(F('die', q.lower() + '.shp')))
        self.assertEqual(struct.unpack('<4H', open(F('ebloc', 'ebsgx.shp'), 'rb').read(8))[3], int(A['EBSGX']['End']) + 1); self.assertEqual(struct.unpack('<4H', open(F('ebloc', 'ebsgt.shp'), 'rb').read(8))[3], int(A['EBSGT']['End']) + 1)
        import make_svarog as M
        self.assertEqual(P['PrimaryFireFLH'], f'{round(round(6.034 * M.GF) * .9)},0,{round(round(6.034 * M.GZ) * .9)}'); q, V = points(F('ebloc', 'ebsvg.vxl')); self.assertLess(abs(q[:, 0].max() - M.GF * .9), 1); self.assertFalse({v[0] for v in V.values()} & set(range(204, 256)), 'mau hong cua bang mau goc')

    def test_size_and_gun(self):
        """ban 137 thu con 90% (moc Nuwa Cannon cua MO): nho hon Apocalypse mot chut; loa giam giat la net rieng cua xe nay nen duoc rong hon gioi han 15% cua xe tang, nhung khong qua 22% (tranh goc khoang 30%)"""
        q, _ = points(F('ebloc', 'ebsvg.vxl')); h = points(F('soviet', 'svapx.vxl'))[0]; w = np.ptp(q[:, 1]); self.assertTrue(.78 < w / np.ptp(h[:, 1]) < 1.05); m = q[q[:, 0] > q[:, 0].max() - 8]; self.assertLess(np.ptp(m[abs(m[:, 2] - np.median(m[:, 2])) < 6][:, 1]) / w, .22)


if __name__ == '__main__': unittest.main()
