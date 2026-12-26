"""Ban 164: Comandante Reyes, hero cua Latin Union. Moc Morales cua Mental Omega ghi o docs/SOVIET.md."""
import os, struct, sys, unittest
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy_139 import A, R
from test_ban144 import F, ROOT, dps, so
U = R['LTREY']; W = ('LTReyesLauncher', 'LTReyesLauncherE', 'LTReyesCar')


class Reyes(unittest.TestCase):
    def test_moc_hero(self):
        self.assertIn('LTREY', R['InfantryTypes'].values()); self.assertEqual([U[k] for k in ('Cost', 'BuildLimit', 'Prerequisite', 'RequiredHouses', 'Crushable', 'ImmuneToPsionics', 'Cloneable', 'TechLevel')], ['1500', '1', 'NAHAND,LTWLAB,LTNAPS', 'Confederation', 'no', 'yes', 'no', '10'])
        self.assertTrue(int(R['PAYUK']['Strength']) < int(U['Strength']) < int(R['EUVAL']['Strength']))                              # phe nhe va nhanh: mong hon ba hero mac giap thep

    def test_moi_phe_mot_hero(self):
        """nam hero moi cua mod, moi nguoi mot phe (America co Tanya)"""
        H = {'EUVAL': 'Germans,French,British', 'PAYUK': 'Alliance', 'BORIS': 'Russians', 'EBORL': 'Africans,Arabs', 'LTREY': 'Confederation'}
        for u, h in H.items(): self.assertEqual((R[u]['RequiredHouses'], R[u]['Cost'], R[u]['BuildLimit']), (h, '1500', '1'), u)

    def test_hinh(self):
        for k in ('CameoPCX', 'AltCameoPCX'): self.assertEqual(Image.open(F('latin', A['LTREY'][k])).size, (60, 48))
        dau = lambda n: struct.unpack('<4H', open(F('latin', n), 'rb').read(8))
        self.assertEqual(dau('ltrey.shp'), (0, 64, 72, 408)); self.assertEqual((A['LTREY']['Sequence'], A['LTREY']['Crawls']), ('EUHeroSeq', 'no')); self.assertEqual(dau('ltrsh.shp')[3], 1)
        a = A['LTREYR']; self.assertEqual(dau('ltreyr.shp')[3], int(a['End']) + 1); self.assertEqual((a['Flat'], a['Layer']), ('yes', 'surface')); self.assertIn('LTREYR', R['Animations'].values())   # nam sat dat, khong trum len don vi

    def test_chieu(self):
        self.assertEqual([U[k] for k in ('Deployer', 'DeployFire', 'DeployFireWeapon', 'Secondary', 'Ammo', 'Reload', 'NoSecondaryWeaponFallback')], ['yes', 'yes', '1', 'LTReyesRing', '1', '360', 'yes']); w = R['LTReyesRing']; h = R['LTReyesRingWH']
        self.assertEqual([w[k] for k in ('AreaFire', 'FireOnce', 'Ammo', 'FireInTransport')], ['yes', 'yes', '1', 'no']); self.assertEqual((h['CellSpread'], h['AffectsOwner'], h['AffectsAllies']), ('3.5', 'no', 'no')); self.assertLessEqual(int(w['Damage']), int(R['EBOrlovSurge']['Damage']))

    def test_napalm(self):
        """moi phat de lai dat chay chung cua Latin; minh Reyes chiu lua nhu Firebrand; dau dan chinh dot duoc quan minh khi ep ban"""
        for w in (*W, 'LTReyesRing'): self.assertEqual(R[w]['RadType'], 'SVNapalmRad'); self.assertLessEqual(float(R[w]['RadLevel']), 70)
        self.assertEqual((U['Armor'], R['ArmorTypes']['flame']), ('flame', 'flak')); self.assertNotIn('ImmuneToRadiation', U); self.assertNotIn('AffectsAllies', R['LTReyesShellWH'])
        p = R['LTReyesShell']; self.assertEqual((p['Arcing'], p['AA'], p['SubjectToWalls']), ('yes', 'no', 'no'))

    def test_suc_manh(self):
        """no lan nen tung phat phai yeu hon sung don muc tieu cua Valen; kem voi giap day; tinh nhue manh hon 1,25 den 1,6 lan"""
        w = W[0]; self.assertLess(dps(w, 'none'), dps('EUValenLance', 'none')); self.assertLess(so(w, 'heavy'), .45 * so(w, 'none')); self.assertLessEqual(float(R[w + 'E']['Range']), 8); self.assertTrue(1.25 <= dps(w + 'E', 'none') / dps(w, 'none') <= 1.6)
        self.assertEqual([R[x].get('Ammo') for x in W], ['0', '0', None])

    def test_ngoi_xe(self):
        k = int(U['IFVMode']) + 1
        for v in ('FV', 'USBRD', 'EUBST', 'PATNG'): self.assertGreaterEqual(int(R[v]['WeaponCount']), k); self.assertEqual((R[v][f'Weapon{k}'], R[v][f'WeaponTurretIndex{k}']), ('LTReyesCar', '3')); self.assertIn(f'Weapon{k}FLH', A[R[v].get('Image', v)])
        M = [R[u]['IFVMode'] for u in ('EUVAL', 'PAYUK', 'EBORL', 'BORIS', 'LTREY')]; self.assertEqual(len(set(M)), 5)

    def test_mau(self):
        """bo binh dung yen: mau phe 14 den 30%, cao 30 den 40 diem anh"""
        n = s = 0
        with open(F('latin', 'ltrey.shp'), 'rb') as f: b = f.read()
        for i in range(8):
            x, y, w, h, c = struct.unpack_from('<4HB', b, 8 + 24 * i); o = struct.unpack_from('<I', b, 8 + 24 * i + 20)[0]; self.assertTrue(30 <= h <= 40, h)
            for _ in range(h):
                L = struct.unpack_from('<H', b, o)[0] if c & 2 else w; d = b[o + 2:o + L] if c & 2 else b[o:o + w]; o += L; j = 0
                while j < len(d):
                    if c & 2 and d[j] == 0: j += 2; continue
                    if d[j] not in (0, 12): n += 1; s += 16 <= d[j] < 32
                    j += 1
        self.assertTrue(.14 <= s / n <= .30, s / n)

    def test_ai(self): self.assertIn('=1,LTREY\n', open(os.path.join(ROOT, 'mod', 'aimod.ini')).read())


if __name__ == '__main__': unittest.main()
