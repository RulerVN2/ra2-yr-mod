"""He giap va nhip giao tranh theo cach Mental Omega (docs/ARMOR.md)."""
import os, re, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load, power
from ttk_table import BASE, damage_factor, gun, seconds
R = load(os.path.join(ROOT, 'mod', 'rulesmod.ini')); SUB = R['ArmorTypes']
CLASS = dict(medium='EULNC PAMIZ PAFBK EBSTR LTJAG EBBGT HTNK MTNK USBDG LTNK TNKD MGTK HOWI V3 TELE SVMDV EUCHT EUCHTL USLBK USLBKL USSKYH HARV CMIN', heavy='PABFR APOC EBSVG LTMST USM1 USM1L USAIT BFRT MIND AMCV SMCV PCV SVMRZ SVMRZL SVMRZW', light='EUBST PATNG PAZEP LTVUL LTVUM HTK FV USBRD USHMV EURDT USROBO USROBOL SREF YTNK CAOS', bomb='DTRUCK SVWHC SVBRN',
             insulated='TTNK SVMLN', aircraft='ORCA BEAG USF22 USF22L USTHBD SVSPS SCHP USAPCH USAPCHL LTCLB', airship='ZEP EUPGS', ship='DEST SUB CARRIER DRED SVAKL', frigate='AEGIS HYD SAPC LCRF YHVR USLCR EUPRV PACSH', dock='GAYARD NAYARD YAYARD', super='NAIRON YAGNTC GACSPH GAWEAT NAMISL YAPPET', defense='GAPILL NALASR TESLA ATESLA NASAM NAFLAK YAGGUN GTGCAN LTFTUR', bunker='NABNKR SVBNKF', flak='E1 GGI FLAKT INIT USRNGR USTHNT', flame='SVBRAND SVFLMT', jetpack='JUMPJET', plate='SHK DESO BRUTE USPTRO EUPRT SVVOLT SVLIQ SVBMB')


class Armor(unittest.TestCase):
    def test_classes(self):
        for a, us in CLASS.items():
            for u in us.split(): self.assertEqual(R[u].get('Armor', 'chua khai').lower(), a, u)

    def test_every_armor_exists(self):
        """giap go sai ten thi Ares am tham coi la khong giap"""
        for a, b in SUB.items(): self.assertIn(b, [*BASE, *SUB], a); self.assertNotIn(a, BASE)
        for u, d in R.items():
            if 'Armor' in d and 'Strength' in d: self.assertIn(d['Armor'].lower(), [*BASE, *SUB], u)
        for h, d in R.items():
            for k in d:
                m = re.match(r'Versus\.(\w+)', k)
                if m: self.assertIn(m[1].lower(), [*BASE, *SUB], (h, k))

    def test_every_sub_armor_is_used(self):
        for a in SUB: self.assertTrue(any(f'Versus.{a}' in d for d in R.values()) or any(d.get('Armor') == a for d in R.values()), a)

    def test_medic_ignores_sub_armors(self):
        """lop con khong thua huong co PassiveAcquire, phai ghi rieng"""
        for a in SUB:
            if SUB[a] not in ('none', 'flak', 'plate'): self.assertEqual(R['USCM9WH'][f'Versus.{a}.PassiveAcquire'], 'no', a)

    def test_pace(self):
        """giay de phao Rhino ha tung loai; xe tang thuong dau nhau 20 den 27 giay, xe nhe 11 den 16, xe nang tren 30"""
        t = lambda u, g='SVRhinoGun': seconds(R, g, u)
        for u in 'HTNK EBBGT EULNC PAMIZ MTNK USBDG LTNK TNKD MGTK EUCHT'.split(): self.assertTrue(20 <= t(u) <= 28, (u, t(u)))
        self.assertTrue(17 <= t('LTJAG') < 20, 'Jaguar co y mong hon xe tang thuong')
        for u in 'HTK FV USBRD EUBST PATNG USHMV EURDT USROBO SREF YTNK'.split(): self.assertTrue(10.5 <= t(u) <= 16, (u, t(u)))
        self.assertTrue(30 < t('USM1') < t('APOC') and t('APOC') < 65); self.assertGreater(t('SVMDV'), t('HTK') * 1.2)
        for u in ('SVRhinoGun', 'LTJaguarGun', 'EBBogatyrGun', 'PAMizuchiGun', 'US105', '105mm', 'ATGUN'): self.assertTrue(22 <= t('HTNK', u) <= 28, (u, t('HTNK', u)))

    def test_counters(self):
        f = lambda h, a: damage_factor(R, h, a)
        self.assertTrue(f('AP', 'light') > f('AP', 'medium') > f('AP', 'heavy'), 'giap cang nang cang do phao'); self.assertEqual((f('AP', 'ship'), f('AP', 'aircraft')), (1., .75), 'tau va may bay giu nhu cu')
        for h in ('Electric', 'Shock', 'SVGrozaWH', 'SVRhinoTeslaWH'): self.assertLess(f(h, 'insulated'), .6 * f(h, 'heavy') + .01, h)
        for h in ('GUARDWH', 'USATWH'): self.assertGreater(f(h, 'defense'), 3 * f(h, 'steel'), 'linh chong tang pha phong thu, khong pha nha')

    def test_warhead_roles(self):
        """moi dau dan mot vai: dan nho khong pha duoc nha, phao va chong tang yeu voi linh, chi vu khi cong thanh moi an nha"""
        f = lambda h, a: damage_factor(R, h, a); H = 'wood steel concrete'.split()
        for h in 'RifleWH RifleDepWH RifleBldWH SAFlame SSABFlame SA SSA HARVWH GattWH SVMedvedWH USHMGWH RocketeerWH PTBuck'.split():
            self.assertLessEqual(max(f(h, a) for a in H), .25, h); self.assertTrue(f(h, 'none') >= f(h, 'flak') >= f(h, 'plate') > f(h, 'light') >= f(h, 'medium') >= f(h, 'heavy') > 0, h)
        for h in 'AP GUARDWH USATWH FlakTWH MirageWH'.split(): self.assertLessEqual(max(f(h, a) for a in ('none', 'flak', 'plate')), .4, h); self.assertGreaterEqual(f(h, 'medium'), .6, h)
        for h in ('CometWH', 'EUPrismWH'): self.assertGreater(min(f(h, a) for a in H), 1.7 * f(h, 'light'), h)
        for h in ('Electric', 'Shock', 'SVGrozaWH', 'M1ArmorWH'): self.assertTrue(f(h, 'heavy') > f(h, 'medium') > f(h, 'light'), 'diet xe nang: ' + h)

    def test_buildings_and_navy(self):
        """nha cong nghe trau hon nha dien, trung tam xay dung trau nhat; sieu vu khi khong xoa duoc sieu vu khi doi phuong; tau danh nhau 35 den 80 giay"""
        t = lambda g, u: seconds(R, g, u); hp = lambda u: float(R[u]['Strength'])
        self.assertTrue(hp('GACNST') > hp('GAYARD') > hp('GATECH') > hp('GAWEAP') > hp('NAHAND') > hp('GAWALL'))
        for h in ('IonWH', 'DominatorWH'): self.assertLess(damage_factor(R, h, 'super'), .2 * damage_factor(R, h, 'steel'), h)
        for g in ('155mm', 'SubTorpedo'):
            for u in 'SUB AEGIS CARRIER DRED'.split(): self.assertTrue(33 <= t(g, u) <= 80, (g, u, t(g, u)))
        rate = lambda w: float(R[w]['Damage']) / float(R[w]['ROF'])
        self.assertTrue(1.4 <= rate('SubTorpedoE') / rate('SubTorpedo') <= 1.55); self.assertTrue(1.4 <= 2 * rate('155mmE') / rate('155mm') <= 1.55, 'ban tinh nhue ban 2 vien')
        self.assertEqual((R['USPTRO']['Crushable'], R['DESO']['Crushable']), ('no', 'yes'))

    def test_ranks(self):
        """cuu binh trau hon, tinh nhue moi manh hon; khong con quai vat"""
        g = R['General']; self.assertEqual([float(g[k]) for k in ('VeteranRatio', 'VeteranArmor', 'VeteranCombat')], [4.5, 1.4, 1.4])
        for u in 'HTNK LTJAG EBBGT APOC EBSVG LTMST LTVUL USBDG USM1 HTK USHMV EURDT PAHAY USTHNT USRNGR SVMDV'.split(): v, e = power(R, u); self.assertAlmostEqual(v, 1.4); self.assertTrue(1.5 <= e <= 2.6, (u, e))

    def test_ai_plays_fair(self):
        for d in ('Easy', 'Normal', 'Difficult'): self.assertEqual((float(R[d]['Armor']), float(R[d]['ROF']), R[d]['BuildTime']), (1., 1., '.6'))


if __name__ == '__main__': unittest.main()
