"""Ban 161: Commissar Orlov, hero cua Eastern Bastion. Moc Mental Omega ghi o docs/SOVIET.md."""
import os, struct, sys, unittest
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy_139 import A, R
from test_ban144 import F, ROOT, dps, so
U = R['EBORL']


class Orlov(unittest.TestCase):
    def test_moc_hero(self):
        self.assertIn('EBORL', R['InfantryTypes'].values()); self.assertEqual((U['Cost'], U['BuildLimit'], U['Prerequisite'], U['RequiredHouses'], U['Crushable'], U['ImmuneToPsionics'], U['ImmuneToRadiation'], U['Cloneable'], U['TechLevel']), ('1500', '1', 'NAHAND,EBNHRT,EBNCNV', 'Africans,Arabs', 'no', 'yes', 'yes', 'no', '10'))
        self.assertTrue(int(R['EUVAL']['Strength']) < int(U['Strength']) < 600); self.assertEqual(U['Armor'], 'plate')                     # Volkov cua MO: 600 mau

    def test_hinh(self):
        for k in ('CameoPCX', 'AltCameoPCX'): self.assertEqual(Image.open(F('ebloc', A['EBORL'][k])).size, (60, 48))
        self.assertEqual(struct.unpack('<4H', open(F('ebloc', 'eborl.shp'), 'rb').read(8)), (0, 64, 72, 408)); self.assertEqual((A['EBORL']['Sequence'], A['EBORL']['Crawls']), ('EUHeroSeq', 'no'))
        self.assertEqual(struct.unpack('<4H', open(F('ebloc', 'ebors.shp'), 'rb').read(8))[3], int(A['EBORS']['End']) + 1); self.assertEqual((A['EBORS']['Flat'], A['EBORS']['Layer']), ('yes', 'surface')); self.assertIn('EBORS', R['Animations'].values())   # nam sat dat, khong trum len don vi

    def test_chieu(self):
        self.assertEqual((U['DeployFire'], U['DeployFireWeapon'], U['Secondary'], U['Ammo'], U['Reload'], U['NoSecondaryWeaponFallback']), ('yes', '1', 'EBOrlovSurge', '1', '360', 'yes')); w = R['EBOrlovSurge']; self.assertEqual((w['AreaFire'], w['FireOnce'], w['Ammo'], w['FireInTransport']), ('yes', 'yes', '1', 'no'))
        for h in ('EBOrlovSurgeWH', 'EBOrlovSurgeErodeWH'): self.assertEqual((R[h]['CellSpread'], R[h]['AffectsOwner'], R[h]['AffectsAllies']), ('3.5', 'no', 'no'))
        self.assertLessEqual(float(w['RadLevel']), float(R['EBOrlovRad']['RadLevelMax'])); self.assertEqual({R[x]['RadType'] for x in ('EBOrlovSurge', 'EBOrlovCannon', 'EBOrlovCannonE', 'EBOrlovCar')}, {'EBOrlovRad'}); self.assertIn('EBOrlovRad', R['RadiationTypes'].values())

    def test_an_mon(self):
        """an mon giap: mot mui ten xanh cua Strazh, khong cong don, khong an vao nha; dau dan gay sat thuong van dot duoc quan minh khi ep ban"""
        for h in ('EBOrlovErodeWH', 'EBOrlovSurgeErodeWH'): self.assertEqual((R[h]['AttachEffect.AttachTypes'], R[h]['EffectsRequireVerses'], R[h]['Versus.defense']), ('EBStrazhAE', 'yes', '0%')); self.assertEqual(R[h]['Verses'].split(',')[6:9], ['0%'] * 3)
        self.assertEqual(R['EBStrazhAE']['Cumulative'], 'no'); self.assertNotIn('AffectsAllies', R['EBOrlovCannonWH'])
        for w in ('EBOrlovCannon', 'EBOrlovCannonE', 'EBOrlovCar', 'EBOrlovSurge'): self.assertEqual(float(R[w]['ExtraWarheads.DamageOverrides']), 0)

    def test_suc_manh(self):
        """khong hon KrukovRadBeam (150 x 130% / 30 khung) va khong hon Valen qua 5%, vi da co them an mon giap"""
        w = 'EBOrlovCannon'; self.assertLessEqual(so(w, 'none') / int(R[w]['ROF']), 150 * 1.3 / 30); self.assertLessEqual(dps(w, 'none'), 1.05 * dps('EUValenLance', 'none')); self.assertLess(so(w, 'medium'), .6 * so(w, 'none')); self.assertLess(so(w, 'steel'), .15 * so(w, 'none')); self.assertLessEqual(float(R[w + 'E']['Range']), 8)
        self.assertTrue(1.25 <= dps(w + 'E', 'none') / dps(w, 'none') <= 1.6); self.assertEqual((R[w]['Ammo'], R[w + 'E']['Ammo']), ('0', '0'))

    def test_ngoi_xe(self):
        k = int(U['IFVMode']) + 1
        for v in ('FV', 'USBRD', 'EUBST', 'PATNG'): self.assertEqual((R[v]['WeaponCount'], R[v][f'Weapon{k}'], R[v][f'WeaponTurretIndex{k}']), (str(k), 'EBOrlovCar', '3')); self.assertIn(f'Weapon{k}FLH', A[R[v].get('Image', v)])
        self.assertNotIn('Ammo', R['EBOrlovCar'])

    def test_mau(self):
        """bo binh dung yen: mau phe 15 den 30%, khong toi den muc thanh bong den, khong chay trang"""
        b = open(F('ebloc', 'eborl.shp'), 'rb').read(); n = 0; s = 0
        for i in range(8):
            x, y, w, h, c = struct.unpack_from('<4HB', b, 8 + 24 * i); o = struct.unpack_from('<I', b, 8 + 24 * i + 20)[0]; self.assertTrue(30 <= h <= 40, h)
            for _ in range(h):
                L = struct.unpack_from('<H', b, o)[0] if c & 2 else w; d = b[o + 2:o + L] if c & 2 else b[o:o + w]; o += L; j = 0
                while j < len(d):
                    if c & 2 and d[j] == 0: j += 2; continue
                    if d[j] not in (0, 12): n += 1; s += 16 <= d[j] < 32
                    j += 1
        self.assertTrue(.15 <= s / n <= .30, s / n)

    def test_boris(self):
        """ban 162: Eastern Bastion chi co Orlov, Boris con cho Russia va Latin Union; may khong duoc goi don vi phe no khong xay duoc"""
        self.assertEqual(set(R['BORIS']['RequiredHouses'].split(',')), {'Russians', 'Confederation'}); t = open(os.path.join(ROOT, 'mod', 'aimod.ini')).read(); self.assertNotIn('Eastern Boris', t); self.assertIn('Russia Boris', t); self.assertIn('Latin Boris', t)

    def test_ai(self): self.assertIn('=1,EBORL\n', open(os.path.join(ROOT, 'mod', 'aimod.ini')).read())


if __name__ == '__main__': unittest.main()
