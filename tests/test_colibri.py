"""Colibri cua Latin Union: truc thang nhe hai canh quat, sung khong het dan, ba qua napalm tu nap lai chi tha len cong trinh. Doi chieu Vulture cua Mental Omega (1450, 380 mau, toc do 34, sung 2 x 20 / 12 khung, mot loat bom 80 nap 195 khung)."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from ttk_table import damage_factor
from polish_abrams import load as vxl
R, A, AI, SND = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini', 'soundmod.ini')); U, P = R['LTCLB'], A['LTCLB']; F = lambda d, n: os.path.join(ROOT, 'assets', d, n)
GUN, BOM = ('LTColibriGun', 'LTColibriGunE'), ('LTColibriNapalm', 'LTColibriNapalmE')
dps = lambda n, a: float(R[n]['Damage']) * int(R[n].get('Burst', 1)) * 15 / float(R[n]['ROF']) * damage_factor(R, R[n]['Warhead'], a)


class Colibri(unittest.TestCase):
    def test_latin_only_from_war_factory(self):
        self.assertEqual((U['Owner'], U['RequiredHouses'], U['Prerequisite'], U['UIName']), ('Confederation', 'Confederation', 'NAWEAP,NARADR', 'NOSTR:Colibri'))
        for k, V in (('VehicleTypes', ['LTCLB']), ('WeaponTypes', [*GUN, *BOM]), ('Warheads', ['LTColibriWH', 'LTColibriNapalmWH'])):
            for v in V: self.assertIn(v, R[k].values())

    def test_flies_like_a_helicopter(self):
        for k in ('JumpJet', 'BalloonHover', 'HoverAttack', 'ConsideredAircraft', 'Crashable'): self.assertEqual(U[k], 'yes', k)
        self.assertEqual((U['Locomotor'], U['MovementZone'], U['Armor']), (R['USAPCH']['Locomotor'], 'Fly', 'aircraft')); a = R['USAPCH']
        self.assertGreater(int(U['JumpjetSpeed']), int(a['JumpjetSpeed'])); self.assertLess(int(U['Strength']), int(a['Strength'])); self.assertLess(int(U['Cost']), int(a['Cost']), 'nhanh hon, mong hon, re hon Apache')

    def test_weapon_choice(self):
        """bom o vi tri Primary va chi nhan cong trinh; het bom thi NoAmmoWeapon chuyen sang sung, sung ban duoc moi thu va khong an vach dan"""
        self.assertEqual((U['Primary'], U['ElitePrimary'], U['Secondary'], U['EliteSecondary']), (*BOM, *GUN)); self.assertEqual((U['NoAmmoWeapon'], U['NoAmmoAmount']), ('1', '0')); self.assertNotEqual(U.get('NoSecondaryWeaponFallback'), 'yes')
        for w in BOM: self.assertEqual((R[w]['CanTarget'], R[w]['Ammo']), ('buildings', '1'))
        for w in GUN: self.assertNotIn('CanTarget', R[w]); self.assertEqual(R[w]['Ammo'], '0'); self.assertGreater(float(R[w]['Range']), 4 * float(R[BOM[0]]['Range']))
        p = R[R[GUN[0]]['Projectile']]; self.assertEqual((p['AA'], p['AG']), ('yes', 'yes')); self.assertEqual(R[R[BOM[0]]['Projectile']]['Vertical'], 'yes')

    def test_bombs_build_up(self):
        import make_colibri as M
        self.assertEqual(int(U['Ammo']), len(M.NAPY), 'so vach bom bang so binh treo duoi bung'); self.assertEqual((U['PipScale'], U['ReloadAmount'], U['Reload']), ('Ammo', '1', U['EmptyReload'])); self.assertTrue(150 <= int(U['Reload']) <= 300)

    def test_gun_hunts_infantry_bombs_hurt_buildings(self):
        g, b = GUN[0], R[BOM[0]]; self.assertGreater(dps(g, 'none'), 5 * dps(g, 'heavy')); self.assertLess(dps(g, 'concrete'), .2 * dps(g, 'none')); self.assertAlmostEqual(dps(g, 'aircraft') / dps(g, 'none'), .5 / 1.1, 1)
        full = int(U['Ammo']) * float(b['Damage']) * damage_factor(R, b['Warhead'], 'wood'); self.assertTrue(200 < full < 400, full); self.assertLess(damage_factor(R, b['Warhead'], 'heavy'), .2)
        self.assertEqual(b['RadType'], 'SVNapalmRad')

    def test_ai_raids(self):
        T = AI['AITriggerTypes']
        for t, team, n in (('0F71A038-G', '0F71A03C-G', '4,LTCLB'), ('0F71A039-G', '0F71A03D-G', '2,LTCLB')): v = T[t].split(','); self.assertEqual((len(v), v[1], v[2], v[5]), (18, team, 'Confederation', 'NARADR')); self.assertIn(team, AI['TeamTypes'].values()); k = AI[team]['TaskForce']; self.assertIn(k, AI['TaskForces'].values()); self.assertEqual(AI[k]['0'], n)

    def test_files_and_sound(self):
        for n in ('ltclb.vxl', 'ltclb.hva', 'ltnap.vxl', 'ltnap.hva', P['CameoPCX'], P['AltCameoPCX']): self.assertTrue(os.path.isfile(F('latin', n)), n)
        self.assertEqual(A[R[R[BOM[0]]['Projectile']]['Image']]['Voxel'], 'yes')
        for q in (R[GUN[0]]['Report'], R[BOM[0]]['Report'], U['MoveSound']):
            for s in SND[q]['Sounds'].split(): self.assertTrue(os.path.isfile(F('sound', s.lstrip('$') + '.wav')), s)

    def test_model(self):
        """ba phan: than va hai canh quat quay nguoc chieu quanh dung hai truc; sung ra dung mieng nong; khong dung mau hong"""
        import make_colibri as M
        L = vxl(F('latin', 'ltclb.vxl'))[1]; h = open(F('latin', 'ltclb.hva'), 'rb').read(); nf, ns = struct.unpack('<2I', h[16:24]); self.assertEqual((len(L), ns, nf), (3, 3, M.NF)); m = np.frombuffer(h[24 + 16 * ns:], '<f4').reshape(nf, ns, 3, 4); det = struct.unpack('<f', L[1][0][12:16])[0]
        for s, d in ((1, 1), (2, -1)): np.testing.assert_allclose(m[1, s, :, 3] * det, (M.RF, d * M.RY, M.RZ), atol=.05); self.assertGreater(m[1, s, 1, 0] * d, .3)
        r = lambda *v: ','.join(str(round(6.034 * x)) for x in v); self.assertEqual((P['SecondaryFireFLH.Burst0'], P['SecondaryFireFLH.Burst1']), (r(M.GF + 1, M.GY, M.GZ), r(M.GF + 1, -M.GY, M.GZ)))
        for t, V in L: self.assertFalse({v[0] for v in V.values()} & set(range(204, 256)))
        self.assertLess(2 * M.BL, 2 * M.RY - 2, 'hai canh quat khong cham nhau')


if __name__ == '__main__': unittest.main()
