"""Quy tac chung cho vu khi tia (docs/LASER.md), rut ra tu cach Mental Omega lam."""
import os, sys, unittest

ROOT = os.path.join(os.path.dirname(__file__), '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import vanilla_grade as G  # noqa: E402
import veterancy_table as T  # noqa: E402

load = lambda n: T.load(os.path.join(ROOT, 'mod', n))
R, A, SND = load('rulesmod.ini'), load('artmod.ini'), load('soundmod.ini')
RED = ('M1TwinLaser', 'APLaser', 'F22Laser', 'USRoboLaser', 'USLBLaser')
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


if __name__ == '__main__': unittest.main()
