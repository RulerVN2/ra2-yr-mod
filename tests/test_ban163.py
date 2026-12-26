"""Ban 163: Boris thanh hero rieng cua Russia, nua nguoi nua may, tay phao Tesla. Moc Volkov cua Mental Omega ghi o docs/SOVIET.md."""
import os, struct, sys, unittest
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy_139 import A, R
from test_ban144 import F, ROOT, dps, so
khung = lambda n: struct.unpack('<4H', dau(n))
def dau(n):
    with open(F('soviet', n), 'rb') as f: return f.read(8)
U = R['BORIS']; AI = open(os.path.join(ROOT, 'mod', 'aimod.ini')).read(); VK = ('SVBorisBolt', 'SVBorisBoltE', 'SVBorisCar')


class Boris(unittest.TestCase):
    def test_chi_russia(self):
        """moi phe mot hero: Latin Union va Eastern Bastion khong con Boris; may khong duoc goi don vi phe no khong xay duoc"""
        self.assertEqual((U['RequiredHouses'], U['Prerequisite']), ('Russians', 'NAHAND,NATECH,SVURAL')); self.assertIn('Russia Boris', AI); self.assertNotIn('Latin Boris', AI); self.assertNotIn('Eastern Boris', AI); self.assertIn('=1,BORIS\n', AI)

    def test_moc_hero(self):
        self.assertEqual([U.get(k) for k in ('Cost', 'BuildLimit', 'TechLevel', 'Crushable', 'ImmuneToPsionics', 'Cloneable', 'Armor')], ['1500', '1', '10', 'no', 'yes', 'no', 'plate'])
        self.assertTrue(int(R['EBORL']['Strength']) < int(U['Strength']) < 600)                                 # Volkov: 600 mau

    def test_hinh(self):
        for k in ('CameoPCX', 'AltCameoPCX'): self.assertEqual(Image.open(F('soviet', A['SVBOR'][k])).size, (60, 48))
        self.assertEqual((U['Image'], A['SVBOR']['Crawls']), ('SVBOR', 'no')); self.assertEqual(khung('svbor.shp'), (0, 64, 72, 362))
        self.assertEqual(khung('svbrp.shp')[3], int(A['SVBRP']['AnimHigh']) + 1); self.assertEqual(khung('svgzh.shp')[3], int(A['SVBRH']['End']) + 1)

    def test_hai_vu_khi(self):
        """nhu Volkov: set khong an vao nha nen game tu chuyen sang cau dien; cau dien manh nhat voi nha"""
        for w in VK: self.assertEqual(R[R[w]['Warhead']]['Verses'].split(',')[6:9], ['0%'] * 3); self.assertEqual(R[w]['IsElectricBolt'], 'true')
        b = [float(x.rstrip('%')) for x in R['SVBorisBombWH']['Verses'].split(',')]; self.assertGreater(min(b[6:9]), max(b[:6])); self.assertNotIn('Ammo', U); self.assertNotEqual(U.get('Deployer'), 'yes')
        self.assertLessEqual(so('SVBorisBomb', 'steel') / int(R['SVBorisBomb']['ROF']), 150 * 1.25 / 50)

    def test_suc_manh(self):
        """khong hon VolkovBolt (60 x 180/90% / 30 khung); ngang hai hero kia khi ban linh"""
        w = 'SVBorisBolt'; r = int(R[w]['ROF']); self.assertLessEqual(so(w, 'none') / r, 60 * 1.8 / r); self.assertLessEqual(so(w, 'heavy') / r, 60 * .9 / r); self.assertLessEqual(dps(w, 'none'), 1.0 * dps('EUValenLance', 'none')); self.assertLessEqual(float(R[w + 'E']['Range']), 8)
        self.assertTrue(1.25 <= dps(w + 'E', 'none') / dps(w, 'none') <= 1.6)

    def test_set_nhay(self):
        """nhay hai lan, lan sau yeu hon lan truoc, ke canh do khong bi dung lai"""
        a, b = R[R['SVBorisBolt']['Projectile']]['ShrapnelWeapon'], R['SVBorisP2']['ShrapnelWeapon']; self.assertEqual(R[a]['Projectile'], 'SVBorisP2'); self.assertTrue(int(R['SVBorisBolt']['Damage']) > int(R[a]['Damage']) > int(R[b]['Damage'])); self.assertEqual(R[b]['Projectile'], 'InvisibleLow')
        for x in (a, b): self.assertNotIn('ExtraWarheads', R[x])

    def test_khong_emp(self):
        """EMP chi danh cho Trung Quoc: Boris khung dung 15 khung nhu dan Tesla cua Rhino, khong nhuom mau ca xe, ngan hon nua nhip ban"""
        for w in VK: self.assertEqual(R[w]['ExtraWarheads'], 'SVBorisStunWH'); self.assertLessEqual(int(R['SVBorisStunAE']['Duration']) * 2, int(R['SVBorisBolt']['ROF']))
        self.assertEqual(R['SVBorisStunAE']['Duration'], R['SVRhinoStunAE']['Duration']); self.assertFalse([k for k in R['SVBorisStunAE'] if k.startswith('Tint')]); self.assertIn('SVBorisStunAE', R['AttachEffectTypes'].values())
        for h in ('SVBorisWH', 'SVBorisArcWH', 'SVBorisBombWH'): self.assertFalse([k for k in R[h] if k.startswith('EMP')]); self.assertNotIn('AffectsAllies', R[h])

    def test_ngoi_xe(self):
        k = int(U['IFVMode']) + 1
        for v in ('FV', 'USBRD', 'EUBST', 'PATNG'): self.assertEqual((R[v][f'Weapon{k}'], R[v][f'WeaponTurretIndex{k}']), ('SVBorisCar', '3')); self.assertGreaterEqual(int(R[v]['WeaponCount']), k); self.assertIn(f'Weapon{k}FLH', A[R[v].get('Image', v)])

    def test_overload(self):
        for h in ('SVOverloadWH', 'SVOverloadUWH'): self.assertIn('BORIS', R[h]['DetonateOnAllMapObjects.AffectTypes'].split(','))

    def test_mau(self):
        """bo binh dung yen: mau phe 14 den 30%, cao 30 den 40 diem anh"""
        n = s = 0
        with open(F('soviet', 'svbor.shp'), 'rb') as f: b = f.read()
        for i in range(8):
            x, y, w, h, c = struct.unpack_from('<4HB', b, 8 + 24 * i); o = struct.unpack_from('<I', b, 8 + 24 * i + 20)[0]; self.assertTrue(30 <= h <= 40, h)
            for _ in range(h):
                L = struct.unpack_from('<H', b, o)[0] if c & 2 else w; d = b[o + 2:o + L] if c & 2 else b[o:o + w]; o += L; j = 0
                while j < len(d):
                    if c & 2 and d[j] == 0: j += 2; continue
                    if d[j] not in (0, 12): n += 1; s += 16 <= d[j] < 32
                    j += 1
        self.assertTrue(.14 <= s / n <= .30, s / n)


if __name__ == '__main__': unittest.main()
