"""Jaguar cua Latin Union va Bogatyr cua Eastern Bastion: moi phe Xo Viet mot xe tang chu luc rieng. Doi chieu Mental Omega: Rhino 850$ 480 mau 95 / 65; Jaguar 750$ 435 mau 85 / 65, nhanh hon mot bac; Qilin 900$ 510 mau 2 x 65 / 65."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl
R, A, AI, SND = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini', 'soundmod.ini')); F = lambda d, n: os.path.join(ROOT, 'assets', d, n)
HOUSE = {'HTNK': 'Russians', 'LTJAG': 'Confederation', 'EBBGT': 'Africans,Arabs'}; DIR = {'LTJAG': 'latin', 'EBBGT': 'ebloc'}
rate = lambda w: float(R[w]['Damage']) * int(R[w].get('Burst', 1)) / float(R[w]['ROF'])


def points(p):
    t, V = vxl(p)[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); return mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91])), V


class MBT(unittest.TestCase):
    def test_one_per_faction(self):
        for u, h in HOUSE.items(): self.assertEqual((R[u]['Owner'], R[u]['RequiredHouses']), (h, h), u)
        for u in DIR: self.assertEqual(R[u]['Prerequisite'], 'NAWEAP'); self.assertIn(u, R['VehicleTypes'].values())

    def test_registered(self):
        for u in DIR:
            for k in ('Primary', 'ElitePrimary', 'Secondary', 'EliteSecondary'):
                if k in R[u]: self.assertIn(R[u][k], R['WeaponTypes'].values()); self.assertTrue(os.path.isfile(F('sound', SND[R[R[u][k]]['Report']]['Sounds'].split()[0].lstrip('$') + '.wav')))
            for q in R[u]['DestroyAnim'].split(','): self.assertIn(q, R['Animations'].values()); self.assertIn(q, A); self.assertTrue(os.path.isfile(F('die', q.lower() + '.shp')))
            for n in (u.lower() + '.vxl', u.lower() + '.hva', u.lower() + 'tur.vxl', u.lower() + 'tur.hva', A[u]['CameoPCX'], A[u]['AltCameoPCX']): self.assertTrue(os.path.isfile(F(DIR[u], n)), n)
        self.assertIn('EBBogatyrRest', R['WeaponTypes'].values()); self.assertIn('EBBogatyrRestWH', R['Warheads'].values()); self.assertIn('EBBogatyrRestAE', R['AttachEffectTypes'].values())

    def test_jaguar_is_cheap_fast_and_thin(self):
        j, h, b = R['LTJAG'], R['HTNK'], R['EBBGT']; self.assertLess(int(j['Cost']), int(b['Cost'])); self.assertGreater(int(j['Speed']), int(b['Speed'])); self.assertGreater(int(j['TurretROT']), int(h['TurretROT'])); self.assertLess(int(j['Strength']), .85 * int(h['Strength'])); self.assertLess(int(R['LTJaguarGun']['ROF']), int(R['SVRhinoGun']['ROF'])); self.assertLess(rate('LTJaguarGun'), rate('SVRhinoGun'))

    def test_value_for_money(self):
        """mau nhan hoa luc chia binh phuong gia cua ca sau xe tang chu luc: xe loi nhat khong qua xe kem nhat 1,3 lan (truoc ban 168 Bulldog hon Rhino 1,56 lan; MO 1,2). Do bang tran that o docs/BALANCE.md"""
        v = lambda u, w, x=1, c=0: int(R[u]['Strength']) * rate(w) * x / (c or int(R[u]['Cost']))**2; V = {u: v(u, w, x) for u, w, x in (('HTNK', 'SVRhinoGun', 1.05), ('LTJAG', 'LTJaguarGun', 1), ('EBBGT', 'EBBogatyrGun', 1.125), ('USBDG', 'US105', 1), ('EULNC', 'EULancerGun', 1.2), ('PAMIZ', 'PAMizuchiGun', 1))}; self.assertLess(max(V.values()) / min(V.values()), 1.3, V)
        self.assertTrue(.85 < np.mean([V[u] for u in ('HTNK', 'LTJAG', 'EBBGT')]) / np.mean([V[u] for u in ('USBDG', 'EULNC', 'PAMIZ')]) < 1.15, 'hai khoi ngang nhau')

    def test_every_fourth_shot_adds_the_side_gun(self):
        """choi lai chuoi ban: ba phat thuong, phat thu tu hai vien roi moi xoa so dem; tong gap ruoi"""
        b = R['EBBGT']; ae = R['SVRhinoCountAE']
        for g, z in (('Primary', 'Secondary'), ('ElitePrimary', 'EliteSecondary')):
            g, z = R[b[g]], R[b[z]]; lim = int(g['AttachEffect.DisallowedMinCounts']); self.assertEqual((lim, int(z['AttachEffect.RequiredMinCounts'])), (3, 3)); self.assertLessEqual(lim, int(ae['Cumulative.MaxCount'])); self.assertEqual({w['AttachEffect.CheckOnFirer'] for w in (g, z)}, {'yes'}); self.assertEqual((g['FeedbackWeapon'], z['FeedbackWeapon']), ('SVRhinoCount', 'EBBogatyrRest'))
            t, n, rest, seq = 0, 0, None, ''
            for _ in range(8):
                if n >= lim:
                    for i in range(int(z['Burst'])):
                        self.assertGreaterEqual(n, lim, 'nong phu phai con du so dem'); seq += 'x'; rest = t + int(R['EBBogatyrRestAE']['Duration']); t += int(z['Burst.Delays']) if i == 0 else int(z['ROF'])
                        if rest <= t: n, rest = 0, None
                else: seq += '-'; n += 1; t += int(g['ROF'])
            self.assertEqual(seq, '---xx' * 2); self.assertAlmostEqual(int(z['Damage']) * 2 / int(g['Damage']), 1.5, 1); self.assertEqual([g[k] for k in ('ROF', 'Range', 'Warhead', 'Projectile')], [z[k] for k in ('ROF', 'Range', 'Warhead', 'Projectile')])
        e = R['EBBogatyrRestAE']; self.assertEqual((e['ExpireWeapon'], e['ExpireWeapon.TriggerOn'], e['Cumulative']), ('SVRhinoReset', 'expire', 'no')); self.assertEqual(R[R['EBBogatyrRest']['Warhead']]['AttachEffect.AttachTypes'], 'EBBogatyrRestAE')
        self.assertLess(int(e['Duration']), .5 * .9 * int(R['EBBogatyrGunE']['ROF'])); self.assertGreater(int(e['Duration']), 2 * int(R['EBBogatyrPair']['Burst.Delays']))

    def test_nuclear_enchantment_covers_bogatyr(self):
        """chieu tac dong len moi xe cua chu, khong co danh sach ten; giap nao cung nhan"""
        h = R[R[R['EBEnchantSW']['Detonate.Weapon']]['Warhead']]; P = 'DetonateOnAllMapObjects'; self.assertEqual((h[P], h[P + '.AffectTargets'], h[P + '.AffectHouses']), ('yes', 'units', 'owner'))
        self.assertNotIn(P + '.AffectTypes', h); self.assertNotIn('EBBGT', h.get(P + '.IgnoreTypes', ''))
        self.assertGreater(float(h['Verses'].split(',')[4].rstrip('%')), 0); self.assertGreater(float(R['EBEnchantAE']['FirepowerMultiplier']), 1)

    def test_muzzles_sit_on_the_model(self):
        import make_jaguar as J, make_bogatyr as B
        r = lambda *v: ','.join(str(round(6.034 * x)) for x in v)
        for u, M in (('LTJAG', J), ('EBBGT', B)): self.assertEqual({A[u][k] for k in ('PrimaryFireFLH', 'ElitePrimaryFireFLH')}, {r(M.GF, 0, M.GZ)}); q, _ = points(F(DIR[u], u.lower() + 'tur.vxl')); self.assertLess(abs(q[:, 0].max() - M.GF), 1); self.assertLess(np.linalg.norm(q - (M.GF - 1.5, 0, M.GZ + 1.8), axis=1).min(), 1.5)
        for e in ('', 'Elite'): self.assertEqual([A['EBBGT'][f'{e}SecondaryFireFLH.Burst{i}'] for i in (0, 1)], [r(B.GF, 0, B.GZ), r(B.PF, B.PY, B.PZ)])
        self.assertLess(np.linalg.norm(q - (B.PF, B.PY, B.PZ), axis=1).min(), 1.5)

    def test_size_and_colours(self):
        w = lambda d, n: np.ptp(points(F(d, n))[0][:, 1]); self.assertTrue(w('latin', 'ltjag.vxl') < w('soviet', 'svrhn.vxl') < w('latin', 'ltmst.vxl')); self.assertLess(w('ebloc', 'ebbgt.vxl'), w('latin', 'ltmst.vxl'))
        for u, d in DIR.items():
            for n in ('', 'tur'): C = [v[0] for v in points(F(d, u.lower() + n + '.vxl'))[1].values()]; self.assertFalse(set(C) & set(range(204, 256))); self.assertGreater(sum(16 <= c < 32 for c in C) / len(C), .012, (u, n))

    def test_ai_calls_what_it_can_build(self):
        """khong doi nao cua Latin hay Eastern con goi Rhino; ca ba phe deu co du nam doi thiet giap"""
        T, N = AI['AITriggerTypes'], {}
        for k, v in T.items():
            v = v.split(',')
            if v[1] not in AI: continue
            for x in AI[AI[v[1]]['TaskForce']].values():
                for u in HOUSE:
                    if x.endswith(',' + u): self.assertIn(v[2], HOUSE[u].split(','), (k, v[0])); N[u, v[2]] = N.get((u, v[2]), 0) + 1
        for u, h in (('LTJAG', 'Confederation'), ('EBBGT', 'Africans'), ('EBBGT', 'Arabs')): self.assertGreaterEqual(N[u, h], 6)
        for k in ('0D2C448C-G', '0D2C41EC-G', '0C8C56FC-G', '0C8EEAEC-G', '0D2769BC-G'): self.assertEqual(T[k].split(',')[2], 'Russians')
        for k, v in T.items(): self.assertEqual(len(v.split(',')), 18, k)
        for i in range(0x50, 0x73): self.assertEqual(sum(f'0F71A0{i:02X}-G' in d for d in (T, dict.fromkeys(AI['TeamTypes'].values()), dict.fromkeys(AI['TaskForces'].values()))), 1, hex(i))


if __name__ == '__main__': unittest.main()
