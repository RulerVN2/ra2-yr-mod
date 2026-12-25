"""Ban 144: bay don vi moi. Moc Mental Omega ghi o docs/SOVIET.md, docs/EUROPE.md, docs/PACIFIC.md."""
import os, struct, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy_139 import A, AI, R
from ttk_table import damage_factor
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); F = lambda *n: os.path.join(ROOT, 'assets', *n)
LINH = {'SVSPZ': 'soviet', 'EBRSG': 'ebloc', 'EUSAS': 'allied', 'PASAM': 'pacific'}; XE = {'EBATG': 'ebloc', 'EBATGA': 'ebloc', 'LTCLD': 'latin', 'EUBLW': 'allied'}
so = lambda w, a: float(R[w]['Damage']) * int(R[w].get('Burst', 1)) * damage_factor(R, R[w]['Warhead'], a); dps = lambda w, a: so(w, a) / float(R[w]['ROF']) * 15


class Chung(unittest.TestCase):
    def test_khai_bao(self):
        for k, L in (('InfantryTypes', LINH), ('VehicleTypes', XE)):
            for u in L: self.assertIn(u, R[k].values())
        for u in (*LINH, *XE):
            for k in ('Primary', 'Secondary', 'ElitePrimary', 'EliteSecondary'):
                w = R[u].get(k)
                if w: self.assertIn(w, R['WeaponTypes'].values()); self.assertIn(R[w]['Warhead'], R['Warheads'].values()) if R[w]['Warhead'] in R else None

    def test_tep(self):
        for u, d in {**LINH, **XE}.items():
            for k in ('CameoPCX', 'AltCameoPCX'): w = struct.unpack_from('<4H', open(F(d, A[u][k]), 'rb').read(), 4); self.assertEqual((w[2] - w[0] + 1, w[3] - w[1] + 1), (60, 48))
        for u, d in XE.items():
            for s in ('.vxl', '.hva', 'tur.vxl', 'tur.hva'): self.assertTrue(os.path.isfile(F(d, u.lower() + s)), u + s)
            for n in R[u]['DestroyAnim'].split(','): self.assertIn(n, R['Animations'].values()); self.assertTrue(os.path.isfile(F('die', n.lower() + '.shp')))

    def test_dong_tac_nam_trong_tep(self):
        for u, d in LINH.items():
            n = struct.unpack('<4H', open(F(d, u.lower() + '.shp'), 'rb').read(8))[3] // 2
            for k, v in A[A[u]['Sequence']].items():
                a, c, e, *_ = [int(x) if x.lstrip('-').isdigit() else 0 for x in v.split(',')]; self.assertLessEqual(a + (e * 7 if e and k not in ('Idle1', 'Idle2') else 0) + c, n, (u, k))
            self.assertEqual(A[u]['Crawls'], 'no')

    def test_khoa_phe(self):
        P = {'SVSPZ': ('Russians', 'NATECH'), 'EBRSG': ('Africans,Arabs', 'EBNHRT'), 'EUSAS': ('Germans,French,British', 'GAAIRC'), 'PASAM': ('Alliance', 'GAAIRC'), 'EBATG': ('Africans,Arabs', 'EBNCNV'), 'LTCLD': ('Confederation', 'LTNAPS'), 'EUBLW': ('Germans,French,British', 'GACWSP')}
        for u, (h, n) in P.items(): self.assertEqual(R[u]['RequiredHouses'], h); self.assertEqual(R[u]['Prerequisite'].split(',')[-1], n)

    def test_may_biet_dung(self):
        t = open(os.path.join(ROOT, 'mod', 'aimod.ini')).read()
        for u in (*LINH, 'EBATG', 'LTCLD', 'EUBLW'): self.assertIn(',' + u + '\n', t)


class Linh(unittest.TestCase):
    def test_dac_nhiem_theo_navy_seal(self):
        """Navy SEAL cua Mental Omega: 600$, 170 mau, MP5 50 nhip 12 tam 6,5"""
        for u in ('EUSAS', 'PASAM'):
            d = R[u]; self.assertTrue(550 <= int(d['Cost']) <= 750 and 130 <= int(d['Strength']) <= 180); self.assertEqual((d['Armor'], d['Speed'], d['MovementZone'], d['NavalTargeting']), ('flak', '7', 'AmphibiousDestroyer', '4')); self.assertNotIn('C4', d)
            a, b = d['Primary'], d['Secondary']; self.assertLessEqual(dps(a, 'none'), 50 / 12 * 15 * 1.2 * 1.05); self.assertLessEqual(float(R[a]['Range']), 6.5)
            for x in ('wood', 'steel', 'concrete', 'boat', 'frigate', 'ship'): self.assertEqual(so(a, x), 0, x); self.assertGreater(so(b, x), 0, x)       # sung bo qua nha va tau thi game moi doi vu khi
            for x in ('none', 'flak', 'plate', 'light', 'medium', 'heavy'): self.assertEqual(so(b, x), 0, x)

    def test_di_nuoc(self):
        self.assertEqual((R['EUSAS']['SpeedType'], R['PASAM']['SpeedType'], A['PASAM']['OnlyUseLandSequences']), ('Amphibious', 'Hover', 'yes'))
        for k in ('Tread', 'Swim', 'WetAttack', 'WetDie1'): self.assertIn(k, A['EUSasSeq'])

    def test_nhip_luu_dan(self):
        d = R['SVSPZ']; g = R[d['Primary']]; self.assertEqual((g['FeedbackWeapon'], g['AttachEffect.DisallowedTypes'], g['AttachEffect.CheckOnFirer']), ('SVSpetsNadeGap', 'SVSpetsNadeAE', 'yes')); self.assertEqual(R['SVSpetsNadeGapWH']['AttachEffect.AttachTypes'], 'SVSpetsNadeAE'); self.assertIn('SVSpetsNadeAE', R['AttachEffectTypes'].values())
        self.assertEqual(g['Range'], R[d['Secondary']]['Range']); self.assertEqual(int(R['SVSpetsNadeAE']['Duration']), 120)

    def test_phong_xa_vua_phai(self):
        g = R['EBRadShotgun']; self.assertLessEqual(int(g['RadLevel']), 35); self.assertEqual((g['RadType'], R['EBRSG']['ImmuneToRadiation']), ('SVFalloutRad', 'yes')); self.assertLess(float(g['Range']), 5.5)


class CapBon(unittest.TestCase):
    def test_mong_hon_apocalypse_nhung_xa_hon(self):
        P = R['APOC']
        for u in ('EBATG', 'LTCLD'): d = R[u]; self.assertLess(int(d['Strength']), int(P['Strength'])); self.assertLess(abs(int(d['Cost']) - int(P['Cost'])), 200); g = R[d['Primary']]; self.assertGreater(float(g['Range']), float(R[P['Primary']]['Range']) + 2); self.assertGreaterEqual(float(g['MinimumRange']), 3); self.assertLess(dps(d['Primary'], 'heavy'), dps(P['Primary'], 'heavy'))

    def test_hai_che_do(self):
        U, V = R['EBATG'], R['EBATGA']; D = {'Name', 'Image', 'Primary', 'ElitePrimary', 'Convert.Deploy', 'TechLevel', 'GroupAs', 'ThreatPosed'}; self.assertEqual({k: v for k, v in U.items() if k not in D}, {k: v for k, v in V.items() if k not in D})
        self.assertEqual((U['Convert.Deploy'], V['Convert.Deploy'], V['TechLevel'], V['GroupAs']), ('EBATGA', 'EBATG', '-1', 'EBATG')); a, b = (R[R[x['Primary']]['Projectile']] for x in (U, V)); self.assertEqual((a['AA'], a['AG'], b['AA'], b['AG']), ('no', 'yes', 'yes', 'no'))
        self.assertLessEqual(dps(V['Primary'], 'light'), 6 * 70 / 121 * 15)                          # khong hon Sentinel cua Mental Omega

    def test_diem_ban_khop_hinh(self):
        import make_tier4 as T, make_bulwark as B
        for n in ('ebatg', 'ebatga'): self.assertEqual([A[n.upper()][f'PrimaryFireFLH.Burst{i}'] for i in (0, 1)], [','.join(map(str, q)) for q in T.flh_a(n)[:2]])
        self.assertEqual(A['LTCLD']['PrimaryFireFLH'], ','.join(map(str, T.flh_c()))); self.assertEqual((A['EUBLW']['PrimaryFireFLH'], int(A['EUBLW']['TurretOffset'])), (','.join(map(str, B.flh())), round(B.OFF * 6.034)))


class Bulwark(unittest.TestCase):
    def test_khong_cong_don(self):
        E = R['EUBulwarkAuraAE']; self.assertEqual((E['Cumulative'], E['ArmorMultiplier'], E['Animation']), ('no', '1.3', 'EUBWI')); W = R['EUBulwarkAuraWH']; self.assertEqual((W['CellSpread'], W['AffectsEnemies']), ('4.5', 'no'))     # muc cua Spinblade
        for w in ('EUBulwarkAuraWH', 'EUBulwarkMendWH'): self.assertEqual(R[w]['Verses'].split(',')[6:], ['0%'] * 5)                                                                                # khong che nha
        self.assertLess(float(R['EUBulwarkMendWH']['CellSpread']), .5)                                                                                                                                # nhip hoi dem theo tung don vi, khong theo so Bulwark

    def test_chuoi_ba_buoc(self):
        """hoat anh chi kich vu khi voi sat thuong duong cua chinh no, nen phai qua hieu ung mot khung hinh roi moi hoi mau"""
        for f, t, ae, z in (('EUBWP', 'EUBulwarkTick', 'EUBulwarkTickAE', 'EUBulwarkAura'), ('EUBWI', 'EUBulwarkMendTick', 'EUBulwarkMendAE', 'EUBulwarkMend')):
            self.assertEqual((A[f]['Weapon'], A[f]['Damage'], R[R[t]['Warhead']]['AttachEffect.AttachTypes'], R[ae]['Duration'], R[ae]['ExpireWeapon']), (t, '1', ae, '1', z)); self.assertIn(ae, R['AttachEffectTypes'].values()); self.assertIn(z, R['WeaponTypes'].values())
        self.assertLess(float(R['EUBulwarkMend']['Damage']), 0)

    def test_danh_chan(self):
        d = R['EUBLW']; self.assertEqual((d['Interceptor'], d['Interceptor.Weapon'], d['Interceptor.GuardRange']), ('yes', '0', R['TNKD']['Interceptor.GuardRange']))


if __name__ == '__main__': unittest.main()
