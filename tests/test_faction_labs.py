"""Nha nghien cuu rieng tung phe cua khoi Xo Viet (ban 113): Ural Secret Center, Latin War Lab, Napalm Storage, Nuclear Heart, Nuclear Converter.
Doi chieu Mental Omega: moi phe mot nha nghien cuu 3x3 (5000 vang, 1500 mau, -300 dien), do chung nhan nha nao cung duoc."""
import os, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from vanilla_grade import load as shp
from ttk_table import damage_factor
R, A, AI = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini')); L = lambda v: [q.strip() for q in v.split(';')[0].split(',')]
EB, LT, RU = 'Africans,Arabs', 'Confederation', 'Russians'; LAB = {RU: 'NATECH', LT: 'LTWLAB', EB: 'EBNHRT'}
NHA = {'SVURAL': (RU, 'Ural Secret Center', 'NATECH,NACNST', 'soviet', 'ngural', 3), 'LTWLAB': (LT, 'Latin War Lab', 'NAWEAP,RADAR,NACNST', 'latin', 'nglwar', 3), 'LTNAPS': (LT, 'Napalm Storage', 'LTWLAB,NACNST', 'latin', 'ngnaps', 2),
       'EBNHRT': (EB, 'Nuclear Heart', 'NAWEAP,RADAR,NACNST', 'ebloc', 'ngnhrt', 3), 'EBNCNV': (EB, 'Nuclear Converter', 'EBNHRT,NACNST', 'ebloc', 'ngncnv', 2)}
F = lambda d, n: os.path.join(ROOT, 'assets', d, n)


class Labs(unittest.TestCase):
    def test_who_builds_what(self):
        for k, (h, ten, pre, *_) in NHA.items():
            u = R[k]; self.assertEqual((u['Owner'], u['RequiredHouses'], u['UIName'], u['Prerequisite'], u['BuildCat'], u['AIBuildThis']), (h, h, 'NOSTR:' + ten, pre, 'Tech', 'yes')); self.assertIn(k, R['BuildingTypes'].values()); self.assertLess(int(u['Power']), 0)
        self.assertEqual(set(L(R['NATECH']['ForbiddenHouses'])), {*LT.split(','), *EB.split(',')})
        for k in ('SVURAL', 'LTNAPS', 'EBNCNV'): self.assertEqual(R[k]['BuildLimit'], '1')

    def test_shared_things_need_any_lab_faction_things_need_their_own(self):
        self.assertEqual(L(R['GenericPrerequisites']['SVLAB']), ['NATECH', 'LTWLAB', 'EBNHRT'])
        for k in ('PrerequisiteTech',): self.assertLessEqual({'GATECH', 'NATECH', 'YATECH', 'LTWLAB', 'EBNHRT'}, set(L(R['General'][k])))
        self.assertLessEqual({'GATECH', 'NATECH', 'YATECH', 'LTWLAB', 'EBNHRT'}, set(L(R['AI']['BuildTech'])))
        for u in ('BORIS', 'ZEP', 'DRED', 'SQD', 'DESO', 'NAINDP', 'NANRCT', 'NAIRON', 'NAMISL'): self.assertIn('SVLAB', L(R[u]['Prerequisite']), u); self.assertNotIn('NATECH', L(R[u]['Prerequisite']), u)
        self.assertEqual(R['APOC']['Prerequisite'], 'NAWEAP,SVURAL')
        for u in ('LTMST', 'LTVUL', 'LTVUM'): self.assertIn('LTWLAB', L(R[u]['Prerequisite']))
        for u in ('EBSVG', 'EBSTR', 'SVLIQ'): self.assertIn('EBNHRT', L(R[u]['Prerequisite']))

    def test_computer_looks_for_its_own_lab(self):
        """moi dong AI cua khoi Xo Viet phai nhin nha ma phe do xay duoc, neu khong doi do khong bao gio ra tran"""
        n = {}
        for k, t in AI['AITriggerTypes'].items():
            v = t.split(',')
            if v[5] in ('NATECH', 'LTWLAB', 'EBNHRT', 'SVURAL'):
                self.assertEqual(len(v), 18); h = next(q for q in LAB if v[2] in q.split(',')); self.assertIn(v[5], {LAB[h], 'SVURAL'} if h == RU else {LAB[h]}, k); n.setdefault(v[0].split(' ')[1] if v[0].startswith('Soviet') else v[0], set()).add(v[2])
        for q in ('Navy', 'Kirov'): self.assertLessEqual({'Confederation', 'Africans', 'Arabs'}, n[q])

    def test_support_power_slots_left_free(self):
        """chieu cua Latin Union lam sau: SuperWeapon va SuperWeapon2 con trong, nang cap an nam o SuperWeapons cua Ares. Chieu cua Nga va Eastern Bastion: test_russia_powers.py, test_eastern_powers.py"""
        for k in ('LTWLAB', 'LTNAPS'):
            self.assertIn(R[k].get('SuperWeapon', 'none'), ('none',), k); self.assertNotIn('SuperWeapon2', R[k])
        for k in ('LTNapalmUpgradeSW', 'EBNuclearUpgradeSW'):
            s = R[k]; self.assertEqual((s['SW.AutoFire'], s['SW.ShowCameo'], s['SW.AlwaysGranted'], s['IsPowered']), ('yes', 'no', 'no', 'no')); self.assertIn(k, R['SuperWeaponTypes'].values()); self.assertIn(k, L(R['LTNAPS']['SuperWeapons']) + L(R['EBNCNV']['SuperWeapons']))

    def test_upgrades_change_only_what_they_promise(self):
        for sw, P in (('LTNapalmUpgradeSW', (('LTCLB', 'LTCLBN'), ('SVBRAND', 'SVBRANDN'))), ('EBNuclearUpgradeSW', (('SVBMB', 'SVBMBN'), ('SVLIQ', 'SVLIQN')))):
            for i, (a, b) in enumerate(P):
                s = R[sw]; self.assertEqual((s[f'Convert{i}.From'], s[f'Convert{i}.To'], s[f'Convert{i}.AffectedHouses']), (a, b, 'owner')); x, y = R[a], R[b]
                doi = {k for k in {*x, *y} if x.get(k) != y.get(k)}; ok = {'UIName', 'Name', 'Image', 'Prerequisite', 'TechLevel', 'GroupAs', 'Ammo', 'Primary', 'ElitePrimary', 'OccupyWeapon', 'EliteOccupyWeapon', 'ImmuneToRadiation', 'AttachEffect.AttachTypes'}; self.assertLessEqual(doi, ok, b); self.assertEqual((y['TechLevel'], y['GroupAs']), ('-1', a))
                self.assertTrue(any(b in R[q].values() for q in ('InfantryTypes', 'VehicleTypes')))
        self.assertIn('SVBRANDN', L(R['LTMST']['Passengers.Allowed']))

    def test_colibri_carries_one_more_bomb(self):
        import make_colibri as M
        self.assertEqual((int(R['LTCLBN']['Ammo']), len(M.NAPN[0])), (int(R['LTCLB']['Ammo']) + 1,) * 2); p, q = A['LTCLB'], A['LTCLN']; self.assertEqual(dict(p), dict(q))
        for e in ('vxl', 'hva'): self.assertTrue(os.path.isfile(F('latin', 'ltcln.' + e)))

    def test_firebrand_burns_harder(self):
        for a, b in (('SVNapalmJet', 'SVNapalmJetN'), ('SVNapalmJetE', 'SVNapalmJetNE')): k = float(R[b]['Damage']) / float(R[a]['Damage']); self.assertTrue(1.2 < k < 1.4, k); self.assertEqual(R[a]['Warhead'], R[b]['Warhead']); self.assertEqual(R[a]['ROF'], R[b]['ROF'])

    def test_bombardier_small_nuclear_shell(self):
        """phat ban khong manh hon, chi no rong hon va de lai mot o nhiem xa: khong duoc tranh viec cua Svarog Cannon"""
        w, n, s = R['SVBmbWH'], R['EBBmbNukeWH'], R[R[R['EBSVG']['Primary']]['Warhead']]
        for a in ('none', 'heavy', 'concrete'): self.assertAlmostEqual(damage_factor(R, 'SVBmbWH', a), damage_factor(R, 'EBBmbNukeWH', a))
        self.assertGreater(float(n['CellSpread']), float(w.get('CellSpread', 0))); self.assertLess(float(n['CellSpread']), float(s['CellSpread'])); self.assertEqual(n['AnimList'], 'EBNBX')
        for a, b in (('SVBmbGun', 'EBBmbGunN'), ('SVBmbGunE', 'EBBmbGunNE'), ('SVBmbHouse', 'EBBmbHouseN'), ('SVBmbHouseE', 'EBBmbHouseNE')): self.assertEqual({k for k in R[b] if R[a].get(k) != R[b][k]}, {'Warhead', 'RadLevel', 'RadType'}); self.assertLess(int(R[b]['RadLevel']), 60)
        self.assertEqual(R['SVBMBN']['ImmuneToRadiation'], 'yes')

    def test_liquidator_aura(self):
        """nhu Eradicator cua Mental Omega (hoat anh gan tren nguoi, 10 sat thuong moi khung hinh hoat anh, Rate 300, 2,7 o, .75 o ria): chi hai doi phuong, vong rong giua khong che nguoi"""
        self.assertEqual(R['SVLIQN']['AttachEffect.AttachTypes'], 'EBLiqAuraAE'); self.assertNotIn('AttachEffect.AttachTypes', R['SVLIQ']); e, h, a = R['EBLiqAuraAE'], R['EBLiqAuraWH'], A['EBLQA']; self.assertIn('EBLiqAuraAE', R['AttachEffectTypes'].values())
        self.assertEqual((e['Duration'], e['Cumulative'], e['Animation']), ('-1', 'no', 'EBLQA')); self.assertEqual((a['Warhead'], a['LoopCount'], a['Damage'], a['Rate'], a['Damage.DealtByInvoker']), ('EBLiqAuraWH', '-1', '10', '300', 'yes'))
        self.assertEqual((h['AffectsAllies'], h['CellSpread'], h['PercentAtMax'], h['Radiation']), ('no', '2.7', '.75', 'yes')); d = lambda g: float(a['Damage']) * damage_factor(R, 'EBLiqAuraWH', g) * float(a['Rate']) / 60
        self.assertAlmostEqual(d('none'), 25); self.assertAlmostEqual(d('heavy'), 10); self.assertEqual((d('aircraft'), d('wood'), d('concrete')), (0, 0, 0))
        q = shp(F('ebloc', 'eblqa.shp')); self.assertEqual(len(q), int(a['LoopEnd'])); H, W = q.shape[1:]; self.assertLess((q > 0).mean((1, 2)).max(), .1, 'vong thua'); self.assertFalse((q[:, H // 2 - 24:H // 2, W // 2 - 6:W // 2 + 6] > 0).any(), 'cho dung cua linh de trong')

    def test_art(self):
        for k, (h, ten, pre, d, f, n) in NHA.items():
            a = A[R[k]['Image']]; self.assertEqual((a['Foundation'], a['Remapable'], a['NewTheater']), (f'{n}x{n}', 'yes', 'yes')); self.assertTrue(os.path.isfile(F(d, a['CameoPCX'])), a['CameoPCX'])
            b, m, l = (shp(F(d, f + q + '.shp')) for q in ('', 'mk', '_a')); g = A[a['ActiveAnim']]; N = int(g['LoopEnd']); e = A[a['ActiveAnimDamaged']]; self.assertEqual((len(l), int(e['Start']), int(e['LoopEnd'])), (4 * N, N, 2 * N)); self.assertEqual(a['Buildup'], R[k]['Image'] + 'MK'); self.assertEqual(len(m), 60)
            self.assertFalse(np.array_equal(l[0], l[N // 2]), 'hoat anh phai chuyen dong'); c = np.where(l[0] > 0, l[0], b[0]); y, x = np.nonzero(c); w = np.ptp(x) + 1
            self.assertTrue({3: 150, 2: 98}[n] < w < {3: 182, 2: 132}[n], (f, w)); t = ((c >= 16) & (c < 32)).sum() / (c > 0).sum(); self.assertTrue(.035 < t < .13, (f, t))


if __name__ == '__main__': unittest.main()
