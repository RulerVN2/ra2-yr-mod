"""Phe European Coalition: ba nuoc cu phai giong het nhau, quan rieng khong lot sang phe khac."""
import os, struct, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from make_strings import TEXT, csf, read

R = load(os.path.join(ROOT, 'mod', 'rulesmod.ini')); EU = {'Germans', 'French', 'British'}; H = lambda u, k: set(R[u].get(k, '').split(','))


class Europe(unittest.TestCase):
    def test_one_country_shown(self):
        order = lambda c: int(R.get(c, {}).get('ListIndex', 100)); self.assertLess(order('Americans'), order('Germans')); self.assertLess(order('Germans'), 100)
        for c in ('French', 'British'): self.assertLess(order(c), 0); self.assertEqual(R[c]['RandomSelectionWeight'], '0')

    def test_countries_match(self):
        a, b, c = ({k: v for k, v in R[x].items() if k not in ('ListIndex', 'RandomSelectionWeight')} for x in ('Germans', 'French', 'British')); self.assertEqual(a, b); self.assertEqual(a, c)

    def test_locks(self):
        for u in ('MGTK', 'SREF', 'TNKD', 'SNIPE', 'GTGCAN', 'EUPRT', 'EUCHT', 'EUCHTL', 'EUPGS', 'EURDT'): self.assertEqual(H(u, 'RequiredHouses'), EU, u); self.assertNotIn('ForbiddenHouses', R[u])
        for u, v in R.items():                                              # khong duoc ghi thieu nuoc: ca ba hoac khong nuoc nao
            for k in ('RequiredHouses', 'ForbiddenHouses', 'SW.RequiredHouses'):
                if k in v: self.assertIn(H(u, k) & EU, (set(), EU), (u, k))

    def test_estoc(self):
        """phao dien tu diet xe: khong ban linh bang phao, tinh nhue gap ruoi; laser phong thu ban rung ten lua, khong dung toi dan phao"""
        A = load(os.path.join(ROOT, 'mod', 'artmod.ini')); t = R['TNKD']; self.assertEqual((t['UIName'], t['Image']), ('NOSTR:Estoc', 'EUEST')); self.assertIn('VeteranAbilities', t)
        for n in ('euest.vxl', 'euest.hva', A['EUEST']['CameoPCX'], A['EUEST']['AltCameoPCX']): self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'allied', n)), n)
        for n in t['DestroyAnim'].split(','): self.assertIn(n, A); self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'die', n.lower() + '.shp')))
        a, b = (R[t[k]] for k in ('Primary', 'ElitePrimary')); v = R[a['Warhead']]['Verses'].split(','); self.assertEqual(v[:3], ['0%'] * 3); self.assertEqual(v[3:6], ['100%', '100%', '90%']); d = lambda w: float(w['Damage']) / float(w['ROF']); self.assertAlmostEqual(d(b) / d(a), 1.5, delta=.05)
        p, q = R[t['Secondary']], R[t['EliteSecondary']]; self.assertEqual((t['Interceptor'], t['Interceptor.Weapon'], t['Interceptor.CanTargetHouses']), ('yes', '1', 'enemies')); self.assertLess(d(p), d(a) / 2.5)
        for w, r in ((p, 'Interceptor.GuardRange'), (q, 'Interceptor.EliteGuardRange')): self.assertEqual((w['OmniFire'], w['Projectile'], w['Range']), ('yes', 'InvisibleAll', t[r])); self.assertGreaterEqual(int(w['ROF']), 48, 'nhanh hon thi ba xe chan sach ten lua, xem docs/EUROPE.md')
        self.assertEqual(set(R[R[t['Interceptor.WeaponOverride']]['Warhead']]['Verses'].split(',')), {'0%'}); I = {k for k, x in R.items() if x.get('Interceptable') == 'yes'}; self.assertGreater(len(I), 12); self.assertFalse({k for k in I if any(z in k for z in ('Shell', 'TankShot', 'Bomb', 'Torpedo', 'Drone', 'Arc'))})

    def test_armory_shared_with_america(self):
        both = EU | {'Americans'}
        for u, k in (('USARMY', 'RequiredHouses'), ('USARMY', 'Owner'), ('USCMED', 'RequiredHouses'), ('USCMED', 'Owner'), ('USMedicArrivalSW', 'SW.RequiredHouses')): self.assertEqual(H(u, k), both, (u, k))
        self.assertEqual(H('EUPRT', 'Prerequisite'), {'GAPILE', 'USARMY'}); self.assertEqual(H('USMTR', 'RequiredHouses'), {'Americans'}); self.assertEqual(R['GAAIRC']['Image'], R['AMRADR']['Image'])       # san bay chung mot hinh

    def test_prism_trooper(self):
        A = load(os.path.join(ROOT, 'mod', 'artmod.ini')); t, art = R['EUPRT'], A['EUPRT']; F = lambda n: os.path.isfile(os.path.join(ROOT, 'assets', 'allied', n)); self.assertIn('EUPRT', R['InfantryTypes'].values())
        for n in ('euprt.shp', 'euprmz.shp', 'euprht.shp', 'euprfx.pal', art['CameoPCX'], art['AltCameoPCX']): self.assertTrue(F(n), n)
        P = [R[t[k]] for k in ('Primary', 'ElitePrimary')]; self.assertTrue(all(float(w['Range']) > 7 for w in P), 'phai xa hon Tesla Coil'); self.assertEqual(R[P[1]['Projectile']]['ShrapnelCount'], '2')
        for w in P + [R['EUPrismShard'], R['EUPrismCar']]: self.assertEqual((w['Bright'], w['IsLaser'], w['Warhead']), ('no', 'yes', 'EUPrismWH')); self.assertNotIn('LaserThickness', w); self.assertLessEqual(int(w['LaserDuration']), 15)      # tia gon, khong choi
        v = [int(x.rstrip('%')) for x in R['EUPrismWH']['Verses'].split(',')]; self.assertGreater(min(v[6:9]), max(v[0:6]))                                  # manh nhat voi cong trinh
        k = int(t['IFVMode']) + 1
        for u in ('FV', 'USBRD'): self.assertEqual((R[u]['WeaponCount'], R[u][f'Weapon{k}'], R[u][f'WeaponTurretIndex{k}']), ('19', 'EUPrismCar', '3')); self.assertIn(f'Weapon{k}FLH', A[u])
        for n, k in (('euprmz', 'EUPRMZ'), ('euprht', 'EUPRHT')):
            b = open(os.path.join(ROOT, 'assets', 'allied', n + '.shp'), 'rb').read(); c = struct.unpack_from('<4H', b)[3]; self.assertEqual(int(A[k]['End']), c - 1); self.assertTrue(all(0 < struct.unpack_from('<4H', b, 8 + 24 * i)[2] <= 32 for i in range(c)), n)

    def test_chrono_warshop(self):
        A = load(os.path.join(ROOT, 'mod', 'artmod.ini')); b = R['GACWSP']; F = lambda n: os.path.isfile(os.path.join(ROOT, 'assets', 'allied', n)); self.assertIn('GACWSP', R['BuildingTypes'].values())
        self.assertEqual((H('GACWSP', 'RequiredHouses'), H('GACWSP', 'Owner')), (EU, EU)); self.assertIn('GATECH', H('GACWSP', 'Prerequisite'))
        for n in (A['GACWSP']['CameoPCX'], 'eucwfx.shp', 'ggcwsp.shp', 'ggcwsp_a.shp', 'ggcwspmk.shp'): self.assertTrue(F(n), n)
        for k in b: self.assertFalse(k.startswith('Academy') or k.startswith('Cost') and k != 'Cost', 'nha nay chi mo support power')
        # Dich chuyen can du cap ChronoSphere + ChronoWarp, noi bang SW.PostDependent; chi bo binh va khong giet ho
        a = R[b['SuperWeapon']]; w = R[a['SW.PostDependent']]; self.assertEqual((a['Type'], w['Type']), ('ChronoSphere', 'ChronoWarp'))
        self.assertEqual((a['Action'], w['Action']), ('Custom', 'Custom'), 'neu trung Action voi Chronosphere goc, game goi nham chieu')
        self.assertEqual((a['SW.AffectsTarget'], a['Chronosphere.KillOrganic'], a['SW.AffectsHouse']), ('infantry', 'no', 'owner')); self.assertEqual(a['SidebarImage'], 'CHROICON')
        for n in (b['SuperWeapon'], a['SW.PostDependent']): self.assertIn(n, R['SuperWeaponTypes'].values())
        for n in (a['Chronosphere.BlastSrc'], a['Chronosphere.BlastDest']): self.assertIn(n, R['Animations'].values()); c = struct.unpack_from('<4H', open(os.path.join(ROOT, 'assets', 'allied', A[n]['Image'].lower() + '.shp'), 'rb').read())[3]; self.assertEqual(int(A[n]['End']), c - 1)
        for n in ('GACWSP_A', 'GACWSP_AD'): self.assertNotIn('CustomPalette', A[n])

    def test_overdrive_and_rewind(self):
        """hai chieu vung cua Chrono Warshop: chi phe minh, chi linh va xe, moi chieu mot viec"""
        A = load(os.path.join(ROOT, 'mod', 'artmod.ini')); b = R['GACWSP']; F = lambda n: os.path.isfile(os.path.join(ROOT, 'assets', 'allied', n)); o, w = R[b['SuperWeapon2']], R[b['SuperWeapons'].split(',')[0]]; sounds = open(os.path.join(ROOT, 'mod', 'soundmod.ini'), encoding='utf-8').read()
        for n in (b['SuperWeapon2'], b['SuperWeapons'].split(',')[0]):
            s = R[n]; wh = R[s['SW.Warhead']]; an = s['SW.Animation']; self.assertIn(n, R['SuperWeaponTypes'].values()); self.assertIn(s['SW.Warhead'], R['Warheads'].values()); self.assertIn(an, R['Animations'].values())
            self.assertEqual((wh['AffectsEnemies'], wh['AffectsOwner'], wh['CellSpread']), ('no', 'yes', s['Range'])); v = [x.strip() for x in wh['Verses'].split(';')[0].split(',')]; self.assertEqual((v[:6], v[6:]), (['100%'] * 6, ['0%'] * 5))
            self.assertTrue(F(s['SidebarPCX'])); self.assertTrue(F(an.lower() + '.shp')); self.assertTrue(F(A[an]['CustomPalette'])); self.assertIn(f"[{s['SW.Sound']}]", sounds); self.assertLess(int(s['Money.Amount']), 0)
        a, h = R[o['SW.Warhead']], R[w['SW.Warhead']]; ae = R[a['AttachEffect.AttachTypes']]
        self.assertEqual(int(o['SW.Damage']), 0); self.assertLess(float(ae['ROFMultiplier']), 1); self.assertGreater(float(ae['SpeedMultiplier']), 1); self.assertIn(ae['Animation'], R['Animations'].values())
        self.assertLess(int(w['SW.Damage']), -200); self.assertEqual(h['ApplyModifiersOnNegativeDamage'], 'yes'); self.assertNotIn('AttachEffect.AttachTypes', h)      # chi hoi mau, khong tang suc
        for t in h['AttachEffect.RemoveTypes'].split(','): self.assertIn(t, R['AttachEffectTypes'].values())

    def test_strings(self):
        p = os.path.join(ROOT, 'assets', 'allied', 'stringtable50.csf'); self.assertEqual(open(p, 'rb').read(), csf(TEXT)); self.assertEqual(read(csf(TEXT)), TEXT)
        for k in ('LoadScreenText.Brief', 'MenuText.Status'): self.assertIn(R['Germans'][k], TEXT)
        for k in ('UIName', 'LoadScreenText.Name', 'LoadScreenText.SpecialName', 'LoadScreenText.Brief', 'MenuText.Status'): self.assertLess(len(R['Germans'][k]), 32, k)   # game cat nhan o 31 ky tu


if __name__ == '__main__': unittest.main()
