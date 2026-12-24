"""Strazh cua Eastern Bastion: xe phong khong hai sung phong xa, tia trung thi an mon vo giap may bay. Doi chieu Sentinel cua Mental Omega (1500, 540 mau, 70 x 6 moi 121 khung hinh, tam 10,5, chi ban may bay)."""
import os, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from ttk_table import damage_factor
from polish_abrams import load as vxl
R, A, AI, SND = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini', 'soundmod.ini')); U, P, W, E = R['EBSTR'], A['EBSTR'], R['EBStrazhWH'], R['EBStrazhAE']; F = lambda d, n: os.path.join(ROOT, 'assets', d, n)
GUN = ('EBStrazhGun', 'EBStrazhGunE'); KHUNG = lambda g: (int(g['Burst']) - 1) * int(g['Burst.Delays']) + int(g['ROF']); dps = lambda n: float(R[n]['Damage']) * int(R[n]['Burst']) * 15 / KHUNG(R[n])
YEU = 1 / float(E['ArmorMultiplier'])


class Strazh(unittest.TestCase):
    def test_eastern_bastion_only(self):
        self.assertEqual((U['Owner'], U['RequiredHouses'], U['Prerequisite'], U['UIName']), ('Africans,Arabs', 'Africans,Arabs', 'NAWEAP,EBNHRT', 'NOSTR:Strazh'))
        for k, V in (('VehicleTypes', ['EBSTR']), ('WeaponTypes', GUN), ('Warheads', ['EBStrazhWH']), ('AttachEffectTypes', ['EBStrazhAE']), ('Animations', U['DestroyAnim'].split(','))):
            for v in V: self.assertIn(v, R[k].values(), v)

    def test_only_shoots_aircraft(self):
        """chu mod: vu khi phong khong. Khong co sung nao ban xuong dat, va lo co trung nha thi cung khong gay sat thuong"""
        self.assertNotIn('Secondary', U)
        for w in GUN: p = R[R[w]['Projectile']]; self.assertEqual((p['AA'], p['AG'], p['Inviso']), ('yes', 'no', 'yes'))
        for a in ('wood', 'steel', 'concrete', 'defense'): self.assertEqual(damage_factor(R, 'EBStrazhWH', a), 0, a)
        for a in ('aircraft', 'jetpack', 'airship'): self.assertGreaterEqual(damage_factor(R, 'EBStrazhWH', a), .9, a)

    def test_two_beam_guns(self):
        import make_strazh as M
        l, r = M.flh(); s = lambda q: ','.join(map(str, q)); self.assertGreater(l[1], 0); self.assertEqual(l[1], -r[1])
        for k in ('PrimaryFireFLH', 'ElitePrimaryFireFLH'): self.assertEqual((P[k], P[k + '.Burst0'], P[k + '.Burst1']), (s(l), s(l), s(r)))
        for w in GUN: g = R[w]; self.assertEqual(g['IsRadBeam'], 'yes'); c = [int(x) for x in g['Beam.Color'].split(',')]; self.assertEqual(max(c), c[1], 'tia xanh la')

    def test_beams_burn_without_gaps(self):
        """nhu Shadray Torch Tank: hai luong tia dot lien tuc. Moi sung ban lai truoc khi tia cu tat; ca dot keo dai vai giay roi nghi"""
        for w in GUN:
            g = R[w]; b, d = int(g['Burst']), int(g['Burst.Delays']); self.assertGreater(int(g['Beam.Duration']), 2 * d, 'hai phat cua cung mot sung cach nhau 2 x Burst.Delays'); self.assertEqual(b % 2, 0); self.assertGreater((b - 1) * d, 1.5 * int(g['ROF'])); self.assertLessEqual(float(g['Damage']), 20)
            self.assertNotIn('IsMagBeam', g, 'game chi cho moi xe mot luong song')
        self.assertLessEqual(int(SND[R[GUN[0]]['Report']]['Limit']), 2, 'moi phat goi tieng mot lan nen phai chan')
        for n in (R[GUN[0]]['Anim'], W['AnimList']): self.assertIn(n, R['Animations'].values()); self.assertTrue(os.path.isfile(F('ebloc', n.lower() + '.shp')), n)

    def test_corrodes_armour_once(self):
        """chu mod: khong cong don, chi mot lan"""
        self.assertEqual((W['AttachEffect.AttachTypes'], W['CellSpread'], E['Cumulative'], E['PenetratesIronCurtain']), ('EBStrazhAE', '.5', 'no', 'no')); self.assertNotIn('Cumulative.MaxCount', E)
        self.assertTrue(1.2 < YEU < 1.45, YEU); self.assertGreater(int(E['Duration']), 3 * int(R[GUN[0]]['ROF']), 'nghi giua hai dot thi khong duoc mat hieu ung')

    def test_one_down_arrow(self):
        """chu mod: khong trum hieu ung len ca don vi, chi mot mui ten xanh chi xuong ben canh nhu Mental Omega"""
        import make_strazh_fx as X
        n = E['Animation']; self.assertFalse([k for k in E if k.startswith(('Tint', 'CumulativeAnim'))]); self.assertIn(n, R['Animations'].values()); self.assertTrue(os.path.isfile(F('ebloc', n.lower() + '.shp')))
        self.assertEqual((A[n]['Layer'], A[n]['LoopCount'], A[n]['CustomPalette']), ('top', '-1', 'svlqfx.pal')); f = X.khung(); self.assertGreater(np.nonzero(f)[1].min(), X.W // 2 + 15, 'nam ben canh, khong de len than'); r = (f > 0).sum(1); r = r[r > 0]; self.assertEqual(r[-1], 1, 'mui nhon o duoi')

    def test_near_sentinel(self):
        mo = 70 * 6 * 15 / 121; d = dps(GUN[0]); self.assertLess(d, mo); self.assertTrue(.95 < d * YEU / mo < 1.1, (d, d * YEU, mo)); self.assertGreater(dps(GUN[1]), d)
        self.assertEqual((R[GUN[0]]['Range'], U['VHPScan']), ('10.5', 'Strong')); self.assertTrue(1300 <= int(U['Cost']) <= 1500); self.assertTrue(450 <= int(U['Strength']) <= 540)

    def test_ai_brings_it(self):
        T = AI['AITriggerTypes']
        for h, a, b in (('Africans', '0F71A03A-G', '0F71A040-G'), ('Arabs', '0F71A03B-G', '0F71A041-G')):
            for t, team, n in ((a, '0F71A042-G', '2,EBSTR'), (b, '0F71A043-G', '1,EBSTR')): v = T[t].split(','); self.assertEqual((len(v), v[1], v[2], v[5]), (18, team, h, 'EBNHRT')); self.assertIn(team, AI['TeamTypes'].values()); f = AI[team]['TaskForce']; self.assertIn(f, AI['TaskForces'].values()); self.assertEqual(AI[f]['0'], n)
        self.assertIn('1,EBSTR', AI[AI['0F71A01E-G']['TaskForce']].values(), 'di kem Svarog vi Svarog khong ban duoc may bay')

    def test_files_and_sound(self):
        for n in ('ebstr.vxl', 'ebstr.hva', 'ebstrtur.vxl', 'ebstrtur.hva', P['CameoPCX'], P['AltCameoPCX']): self.assertTrue(os.path.isfile(F('ebloc', n)), n)
        for n in U['DestroyAnim'].split(','): self.assertTrue(os.path.isfile(F('die', n.lower() + '.shp')), n)
        for s in SND[R[GUN[0]]['Report']]['Sounds'].split(): self.assertTrue(os.path.isfile(F('sound', s.lstrip('$') + '.wav')), s)

    def test_model(self):
        """khong lan mau hong hay mau phe sai; than nam giua Sentinel va Rhino; dau sung dung diem ban"""
        import make_strazh as M
        def pts(n):
            t, V = vxl(F('ebloc', n))[1][0]; self.assertFalse({v[0] for v in V.values()} & set(range(204, 240)), n); b, e = np.frombuffer(t[64:76], '<f4'), np.frombuffer(t[76:88], '<f4'); return b + (np.array(list(V)) + .5) * (e - b) / np.array(list(t[88:91]))
        h, t = pts('ebstr.vxl'), pts('ebstrtur.vxl'); w = np.ptp(h, axis=0); self.assertTrue(67 < w[0] < 80 and 30 < w[1] < 38, w); m = t[t[:, 1] > 0]; m = m[m[:, 0] > m[:, 0].max() - 2]; x, y, z = (v / 6.034 for v in M.flh()[0]); self.assertLess(abs(m[:, 0].max() - x), 1.6); self.assertLess(abs(m[:, 1].mean() - y), .6); self.assertLess(abs(m[:, 2].mean() - z), 1.6)


if __name__ == '__main__': unittest.main()
