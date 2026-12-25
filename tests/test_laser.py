"""Quy tac chung cho vu khi tia (docs/LASER.md), rut ra tu cach Mental Omega lam."""
import os, sys, unittest

ROOT = os.path.join(os.path.dirname(__file__), '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import vanilla_grade as G  # noqa: E402
import veterancy_table as T  # noqa: E402

load = lambda n: T.load(os.path.join(ROOT, 'mod', n))
R, A, SND = load('rulesmod.ini'), load('artmod.ini'), load('soundmod.ini')
RED = ('USAegisLaser', 'M1TwinLaser', 'APLaser', 'F22Laser', 'USRoboLaser', 'USLBLaser')
HELION = ('USHelionLaser', 'USHelionLaserE', 'USHelionCar')
PRISM = ('PrismShot', 'PrismSupport', 'Comet', 'CometFragment', 'SuperComet', 'SuperCometFragment', 'EUPrismLance', 'EUPrismLanceE', 'EUPrismShard', 'EUPrismCar')
C = lambda w, k: tuple(map(int, R[w][k].split(',')))


class Laser(unittest.TestCase):
    def test_colour_names_the_weapon(self):
        """Mau tia noi len loai vu khi, khong theo mau nguoi choi"""
        for w in RED: r, g, b = C(w, 'LaserOuterColor'); self.assertGreater(r, 180); self.assertLess(max(g, b), 40); self.assertEqual(R[w]['LaserInnerColor'], R[w]['LaserOuterColor'], 'tia phang mau, loi khong trang')
        for w in HELION: r, g, b = C(w, 'LaserOuterColor'); self.assertTrue(g > b > r)
        for w in PRISM: r, g, b = C(w, 'LaserOuterColor'); self.assertTrue(b > g > r)
        for w in RED + HELION + PRISM: self.assertEqual(R[w]['IsHouseColor'], 'no', w)

    def test_elite_is_brighter_and_lasts_longer(self):
        for a, b in [(w, w + 'E') for w in RED + ('USHelionLaser', 'EUPrismLance')] + [('Comet', 'SuperComet')]:
            self.assertGreater(int(R[b]['LaserDuration']), int(R[a]['LaserDuration']), b); self.assertGreater(sum(C(b, 'LaserOuterColor')), sum(C(a, 'LaserOuterColor')), b)

    def test_every_beam_has_muzzle_hit_and_death(self):
        for w in RED + tuple(x + 'E' for x in RED) + HELION:
            h = R[R[w]['Warhead']]; self.assertEqual(R[w]['Bright'], 'yes'); self.assertIn('CombatLightSize', h)
            self.assertEqual({k for k in h if k.startswith('CLDisable')}, {'CLDisableRed'} if w in HELION else {'CLDisableGreen', 'CLDisableBlue'}, 'anh den hat ra mang mau tia')
            for n in (R[w]['Anim'], h['AnimList'], h['InfDeathAnim']): self.assertIn(n, R['Animations'].values()); self.assertIn(n, A)
        for h in ('PrismWarhead', 'CometWH', 'EUPrismWH'): self.assertEqual(R[h]['InfDeathAnim'], 'EULDIE')

    def test_sheets(self):
        D = os.path.join(ROOT, 'assets', 'allied')
        for n in ('USLMZ', 'USTNMZ', 'USLH1', 'USLH2', 'USLH3', 'USTNHT', 'USLDIE', 'USTNDIE', 'EULDIE'):
            a = A[n]; f = G.load(os.path.join(D, a['Image'].lower() + '.shp')); die = n.endswith('DIE'); self.assertEqual(int(a['End']) + 1, len(f) // 2 if die else len(f), n); self.assertEqual(os.path.getsize(os.path.join(D, a['CustomPalette'])), 768)
            if 'Report' in a: self.assertIn(a['Report'], SND)
            for q in f: self.assertFalse(((q > 63) | (q == 32)).any(), n)

    def test_size_follows_power(self):
        """Vet no to nho theo suc sung, khong vet nao to hon phao Apocalypse"""
        W = lambda n, d='allied': max(int((q > 0).any(0).sum()) for q in G.load(os.path.join(ROOT, 'assets', d, n + '.shp')))
        self.assertTrue(W('uslh1') < W('uslh2') < W('uslh4') < W('svaph', 'soviet')); self.assertLess(W('uslmz'), 20)

    def test_ground_beams_stop_at_cliffs(self):
        for w in ('M1TwinLaser', 'M1TwinLaserE', 'USRoboLaser', 'USRoboLaserE') + HELION: self.assertEqual(R[w]['Projectile'], 'USLaserP')
        self.assertEqual((R['USLaserP']['SubjectToCliffs'], R['USLaserP']['SubjectToWalls']), ('yes', 'no'))
        for w in ('APLaser', 'F22Laser'): self.assertNotEqual(R[w]['Projectile'], 'USLaserP')


def cycle(main, laser, wh, armor, delay=4, frames=6000):
    """dien lai vong ban theo ma nguon Phobos: AE khoa vu khi chinh, ban loat cach nhau `delay` khung. Tra ve (nhip vu khi chinh, st chinh/khung, st laser/khung)"""
    M, L = R[main], R[laser]; H = R[R[M['FeedbackWeapon']]['Warhead']]; dur, wait = int(H['AttachEffect.DurationOverrides']), int(H.get('AttachEffect.InitialDelays', 0))
    v = lambda h: float(R[h]['Verses'].split(',')[armor].rstrip('%')) / 100
    t = 0; on = off = -1; n = [0, 0]; first = []; k = 0; cur = None
    while t < frames:
        pick = 1 if on <= t < off else 0
        if pick != cur: cur, k = pick, 0
        w = (M, L)[pick]; n[pick] += 1
        if pick == 0:
            if k == 0: first.append(t); on = t + wait
            off = max(t, on) + dur
        k += 1; b = int(w.get('Burst', 1))
        if k >= b: k = 0; t += int(w['ROF'])
        else: t += delay
    return (first[-1] - first[0]) / (len(first) - 1), n[0] * float(M['Damage']) * v(M['Warhead']) / t, n[1] * float(L['Damage']) * v(wh) / t


class SideLaser(unittest.TestCase):
    """Laser phu ban ca xe va cong trinh, xen giua hai phat cua vu khi chinh"""
    SETS = [('M1120L', 'M1TwinLaser', 'M1BeamWH', 'M1120', 0), ('M1120LE', 'M1TwinLaserE', 'M1BeamWH', 'M1120E', 0), ('APSalvoL', 'APLaser', 'APBeamWH', 'APSalvo', 4), ('APSalvoLE', 'APLaserE', 'APBeamWH', 'APSalvoE', 4)]

    def test_main_gun_keeps_its_pace_and_laser_adds(self):
        for m, l, wh, old, extra in self.SETS[:2]:
            for armor in range(3, 9):
                for d in (3, 4, 5):
                    beat, a, b = cycle(m, l, wh, armor, d); base = float(R[old]['ROF']) + (d if extra else 0); v = float(R[R[old]['Warhead']]['Verses'].split(',')[armor].rstrip('%')) / 100
                    before = float(R[old]['Damage']) * int(R[old].get('Burst', 1)) * v / base
                    self.assertGreater(a, before * .94, (m, armor, d, 'vu khi chinh khong duoc cham di')); self.assertLess(a, before * 1.08); self.assertTrue(.12 < b / before < .36, (m, armor, d, b / before))

    def test_apache_lock_as_measured_in_game(self):
        # Phep dien lai o tren khong khop Apache (loat hai ten lua). Do trong game that, bia 3000 mau: ban thuong 134 giay; khoa 46 hay 34 khung: 158 giay (cham hon!);
        # khoa 20 den 24 khung voi laser 33 / nhip 24: 109 giay, tinh nhue 64 so voi 81. Muon doi nhip hay thoi gian khoa thi phai do lai bang game (docs/AUTO_TEST.md).
        # Ban 143 chi ha sat thuong tinh nhue (41 con 34, ten lua 58 con 50) cho khop x1,4 cua MO, nhip va khoa giu nguyen; ban khong laser ha cung ti le.
        self.assertTrue(20 <= int(R['APLaserGapWH']['AttachEffect.DurationOverrides']) <= 24); self.assertEqual([(R[w]['Damage'], R[w]['ROF'], R[w]['Burst']) for w in ('APLaser', 'APLaserE')], [('33', '24', '2'), ('34', '24', '2')])

    def test_infantry_damage_unchanged(self):
        for l, dmg, rof in (('M1TwinLaser', 45, 27), ('M1TwinLaserE', 55, 24), ('APLaser', 42, 32), ('APLaserE', 42, 30)):
            w = R[l]; self.assertAlmostEqual(float(w['Damage']) / (int(w['ROF']) + 4), dmg / (rof + 4), delta=.06, msg=l)

    def test_wiring(self):
        for u, m, l in (('USM1L', 'M1120L', 'M1TwinLaser'), ('USAPCHL', 'APSalvoL', 'APLaser')):
            for a, b in (('', ''), ('Elite', 'E')):
                M, L = R[R[u][a + 'Primary']], R[R[u][a + 'Secondary']]; self.assertEqual((R[u][a + 'Primary'], R[u][a + 'Secondary']), (m + b, l + b)); self.assertEqual(M['Range'], L['Range'], 'khac tam thi xe phai tien lui giua hai phat')
                self.assertNotIn('CanTarget', L); self.assertNotIn('infantry', M['CanTarget']); self.assertEqual((M['AttachEffect.DisallowedTypes'], M['AttachEffect.CheckOnFirer']), ('USLaserGapAE', 'yes')); self.assertIn(R[M['FeedbackWeapon']]['Warhead'], R['Warheads'].values())
        self.assertIn('USLaserGapAE', R['AttachEffectTypes'].values()); self.assertGreaterEqual(int(R['APLaserGapWH']['AttachEffect.InitialDelays']), 6, 'loat hai ten lua phai phong het truoc khi khoa')
        self.assertEqual(A['USAPCHL']['SecondaryFireFLH'], A['USAPCH']['PrimaryFireFLH']); self.assertEqual(A['USAPCHL']['PrimaryFireFLH.Burst1'], A['USAPCH']['SecondaryFireFLH.Burst1'])

    def test_raptor_missile_carries_a_beam(self):
        for m, l in (('F22MissileL', 'F22Laser'), ('F22MissileLE', 'F22LaserE')):
            w = R[m]; self.assertEqual((w['IsLaser'], w['ExtraWarheads'], w['LaserInnerColor'], w['ExtraWarheads.DamageOverrides']), ('yes', 'F22BeamWH', R[l]['LaserInnerColor'], R[l]['Damage'])); self.assertIn('F22BeamWH', R['Warheads'].values())


class Palette(unittest.TestCase):
    def test_six_bit_channels(self):
        """kenh mau tren 63 bi game tran ve 0: loi trang cua laser do tung hien thanh xanh ngoc"""
        import glob
        L = glob.glob(os.path.join(ROOT, 'assets', '**', '*.pal'), recursive=True); self.assertGreater(len(L), 10)
        for p in L: b = open(p, 'rb').read(); self.assertEqual(len(b), 768, p); self.assertLessEqual(max(b), 63, p)


if __name__ == '__main__': unittest.main()
