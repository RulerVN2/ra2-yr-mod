"""Bay xe rieng cua European Coalition (Lancer, Halberd) va Pacific Coalition (Mizuchi, Tengu, Arashi, Battle Fortress, Fubuki): docs/EUROPE.md, docs/PACIFIC.md. Moc Mental Omega: Cavalier 750$ 450 mau; Kappa 750$ 420 mau; Archon 650$ 330 mau; Battle Tortoise 1900$ 1250 mau, cho 4."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl
from ttk_table import damage_factor
R, A, AI, SND = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini', 'soundmod.ini')); F = lambda d, n: os.path.join(ROOT, 'assets', d, n)
EU, PA = 'Germans,French,British', 'Alliance'; HOUSE = dict(EULNC=EU, EUBST=EU, PAMIZ=PA, PATNG=PA, PAZEP=PA, PABFR=PA, PAFBK=PA); DIR = {u: 'allied' if h == EU else 'pacific' for u, h in HOUSE.items()}
SOLID = ('PABFR', 'PAFBK'); IFV = ('EUBST', 'PATNG'); guns = lambda u: [R[u][k] for k in ('Primary', 'ElitePrimary', 'Secondary', 'EliteSecondary') if k in R[u]]; rate = lambda w: float(R[w]['Damage']) * int(R[w].get('Burst', 1)) / float(R[w]['ROF']); num = lambda u, k: int(R[u][k])


def points(p):
    t, V = vxl(p)[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); return mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91])), V


class NewAllies(unittest.TestCase):
    def test_locked_to_one_faction(self):
        for u, h in HOUSE.items(): self.assertEqual((R[u]['Owner'], R[u]['RequiredHouses'], R[u]['AllowedToStartInMultiplayer']), (h, h, 'no'), u); self.assertIn(u, R['VehicleTypes'].values())

    def test_replaced_units_are_gone(self):
        """xe goc ma ca nam nuoc Dong Minh deu da co ban thay thi khong ai mua duoc nua"""
        for u in ('MTNK', 'FV', 'BFRT'): self.assertEqual(set(R[u]['ForbiddenHouses'].split(',')), {'Americans', 'Alliance', 'Germans', 'French', 'British'}, u)

    def test_registered(self):
        for u in HOUSE:
            for w in guns(u) + [R[u]['MoveSound']]:
                s = w
                if w in R: self.assertIn(w, R['WeaponTypes'].values()); self.assertIn(R[w]['Projectile'], {**R, 'InvisibleLow': 0, 'AAHeatSeeker2': 0, 'ALSeeker2E': 0}); s = R[w]['Report']
                self.assertTrue(all(os.path.isfile(F('sound', n.lstrip('$') + '.wav')) for n in SND[s]['Sounds'].split()), s)
            for q in R[u]['DestroyAnim'].split(','): self.assertIn(q, R['Animations'].values()); self.assertIn(q, A); self.assertTrue(os.path.isfile(F('die', q.lower() + '.shp')), q)
            n = u.lower(); parts = [n] + ([n + 'tur'] if u not in SOLID else []) + ([f'{n}tur{i}' for i in range(1, 5)] if u in IFV else [])
            for f in [p + e for p in parts for e in ('.vxl', '.hva')] + [A[u]['CameoPCX'], A[u]['AltCameoPCX']]: self.assertTrue(os.path.isfile(F(DIR[u], f)), f)

    def test_ifv_table_matches_bradley(self):
        """linh ngoi vao xe nao cung ra dung mot loai vu khi; chi doi ten lua mac dinh va sung cua Tengu"""
        import re
        K = [k for k in R['USBRD'] if re.match(r'(Elite)?Weapon\d|WeaponTurretIndex|WeaponCount|TurretCount|\w+Turret(Index|Weapon)$', k)]; self.assertGreater(len(K), 60)
        for u, own in (('EUBST', {'Weapon1', 'EliteWeapon1'}), ('PATNG', {'Weapon1', 'EliteWeapon1', 'Weapon3', 'EliteWeapon3'})):
            self.assertEqual({k for k in K if R[u].get(k) != R['USBRD'][k]}, own); self.assertEqual((R[u]['Primary'], R[u]['ElitePrimary']), (R[u]['Weapon1'], R[u]['EliteWeapon1'])); self.assertEqual((R[u]['Gunner'], R[u]['Passengers'], R[u]['AirRangeBonus']), ('yes', '1', '4'))
            for i in range(1, 20): self.assertIn(f'Weapon{i}FLH', A[u])
            for w in (R[u]['Weapon1'], R[u]['EliteWeapon1']): self.assertLessEqual(4, float(R[w]['Range']))
        self.assertLess(num('PATNG', 'Strength'), num('EUBST', 'Strength')); self.assertGreater(rate('PATenguMissile'), rate('EUHalberdMissile')); self.assertGreater(num('USBRD', 'Speed'), num('EUBST', 'Speed'))

    def test_lancer_heats_up_and_cools(self):
        """choi lai chuoi ban: moi phat manh them 8,5%, bac cao nhat gap ruoi; khong bao gio nguoi giua hai phat, ngung ban thi nguoi"""
        e = R['EULancerHeatAE']; n = int(e['Cumulative.MaxCount']); f = float(e['FirepowerMultiplier']); self.assertAlmostEqual(f**n, 1.5, 1); self.assertEqual(e['Cumulative'], 'yes'); self.assertEqual(R[R['EULancerHeat']['Warhead']]['AttachEffect.AttachTypes'], 'EULancerHeatAE')
        for w in ('EULancerGun', 'EULancerGunE'): self.assertEqual(R[w]['FeedbackWeapon'], 'EULancerHeat'); self.assertGreater(int(e['Duration']), 3 * int(R[w]['ROF']))
        self.assertLessEqual(int(e['Duration']), 20 * 15); self.assertEqual(len(e['CumulativeAnimations'].split(',')), n)
        for i, a in enumerate(e['CumulativeAnimations'].split(','), 1): b = open(F('allied', a.lower() + '.shp'), 'rb').read(); x, y, w, h = struct.unpack('<4H', b[8:16]); self.assertLess(max(w, h), 14); self.assertIn(a, R['Animations'].values()); self.assertTrue(os.path.isfile(F('allied', A[a]['CustomPalette'])))

    def test_tanks_are_worth_their_price(self):
        """mau nhan hoa luc chia binh phuong gia, so voi Rhino cua Mental Omega (850$, 480 mau, 95 / 65); ben MO Cavalier 1,10 va Kappa 1,02 lan. Lancer tinh o muc nong trung binh cua muoi phat"""
        v = lambda u, w, x=1, c=0: num(u, 'Strength') * rate(w) * x / (c or num(u, 'Cost'))**2; r = 480 * 95 / 65 / 850**2; m = float(R['EULancerHeatAE']['FirepowerMultiplier']); heat = np.mean([m**min(i, 5) for i in range(10)])
        self.assertTrue(1 <= v('EULNC', 'EULancerGun', heat) / r < 1.25); self.assertTrue(.95 < v('PAMIZ', 'PAMizuchiGun') / r < 1.1, 'ngang Kappa Hover Tank')

    def test_mizuchi_swims(self): u = R['PAMIZ']; self.assertEqual((u['SpeedType'], u['MovementZone']), ('Amphibious', 'AmphibiousDestroyer'))

    def test_arashi_outranges_but_dies_up_close(self):
        g = R['PAArashiGun']; self.assertGreaterEqual(float(g['Range']), 13); self.assertGreaterEqual(int(g['MinimumRange']), 4); self.assertLess(num('PAZEP', 'Strength'), num('PAMIZ', 'Strength')); self.assertEqual((R['PAArashiShell']['Arcing'], R['PAArashiShell']['AA']), ('yes', 'no'))
        self.assertLess(rate('PAArashiGun') * damage_factor(R, 'PAArashiWH', 'medium') * 15, 14, 'phao tam xa cua MO chi 5 den 14 moi giay len giap vua'); self.assertGreater(damage_factor(R, 'PAArashiWH', 'defense'), damage_factor(R, 'PAArashiWH', 'medium'))
        a = A['PAZEPHIT']; self.assertEqual(a['Report'], 'PAArashiHit'); self.assertEqual(R['PAArashiWH']['AnimList'], 'PAZEPHIT')

    def test_fortress(self):
        """nong mui gan lien than nen khong khai thap; phao 0% len linh de game tu doi sang ten lua"""
        u, a = R['PABFR'], A['PABFR']; self.assertNotIn('Turret', u); self.assertEqual((u['Passengers'], u['OpenTopped'], u['OmniCrusher']), ('4', 'yes', 'yes'))
        for g in ('PAFortressGun', 'PAFortressGunE'): self.assertEqual({damage_factor(R, R[g]['Warhead'], k) for k in ('none', 'flak', 'plate')}, {0.})
        P = np.array([[int(x) for x in a[f'AlternateFLH{i}'].split(',')] for i in range(4)]) / 6.034; q, _ = points(F('pacific', 'pabfr.vxl'))
        for p in P: self.assertLess(np.linalg.norm(q - p, axis=1).min(), 1.6, p)
        self.assertEqual(sorted(np.sign(P[:, 1])), [-1, -1, 1, 1])

    def test_tengu_walks(self):
        """bay khop, muoi sau khung; luc nao cung co it nhat mot ban chan cham dat va khong khop nao thung xuong dat"""
        b = open(F('pacific', 'patng.hva'), 'rb').read(); nf, ns = struct.unpack('<2I', b[16:24]); self.assertEqual((nf, ns), (16, 7)); self.assertEqual(A['PATNG']['ShadowIndices'], ','.join(map(str, range(ns)))); self.assertEqual((R['PATNG']['WalkRate'], A['PATNG']['TurretShadow']), ('1', 'yes'))
        from make_wreck_parts import cloud
        low = np.array([[p[:, 2].min() for p, *_ in cloud(F('pacific', 'patng.vxl'), frame=k)] for k in range(nf)]); g = low.min(1); self.assertLess(np.ptp(g), 1.6, g); self.assertGreater(np.ptp(low.max(0) - low.min(0)), 3, 'chan co nhac len')

    def test_muzzles_sit_on_the_model(self):
        for u in ('EULNC', 'PAMIZ', 'PAZEP', 'PABFR', 'PAFBK'):
            f = np.array([int(x) for x in A[u]['PrimaryFireFLH'].split(',')]) / 6.034; q, _ = points(F(DIR[u], u.lower() + ('' if u in SOLID else 'tur') + '.vxl')); self.assertLess(np.linalg.norm(q - f, axis=1).min(), 4, u); self.assertEqual(A[u]['PrimaryFireFLH'], A[u]['ElitePrimaryFireFLH'])

    def test_team_colour_and_palette(self):
        for u, d in DIR.items():
            for n in ('', 'tur') if u not in SOLID else ('',):
                C = [v[0] for _, V in vxl(F(d, u.lower() + n + '.vxl'))[1] for v in V.values()]; self.assertFalse(set(C) & set(range(204, 256)), u); self.assertGreater(sum(16 <= c < 32 for c in C) / len(C), .012, (u, n))

    def test_ai_uses_them(self):
        N = {}
        for v in AI['AITriggerTypes'].values():
            v = v.split(',')
            if v[1] not in AI: continue
            for x in AI[AI[v[1]]['TaskForce']].values():
                for u in HOUSE:
                    if x.endswith(',' + u): self.assertIn(v[2], HOUSE[u].split(','), v[0]); N[u, v[2]] = N.get((u, v[2]), 0) + 1
        for u, h in HOUSE.items():
            for c in h.split(','): self.assertGreaterEqual(N.get((u, c), 0), 1, (u, c))


if __name__ == '__main__': unittest.main()
