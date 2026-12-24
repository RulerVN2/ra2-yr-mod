"""V3 Launcher, Sentry Gun va Tanya (docs/SOVIET.md, docs/USA_TIER3.md)."""
import json, os, re, sys, unittest

import numpy as np

ROOT = os.path.join(os.path.dirname(__file__), '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import vanilla_grade as G  # noqa: E402
import veterancy_table as T  # noqa: E402

load = lambda n: T.load(os.path.join(ROOT, 'mod', n))
R, A, SND, AI = load('rulesmod.ini'), load('artmod.ini'), load('soundmod.ini'), load('aimod.ini')
P = np.array(json.load(open(os.path.join(ROOT, 'tools', 'airforce_hq', 'unitt.json'))), float)
F = lambda *n: os.path.join(ROOT, 'assets', *n)
V = lambda w: [float(x.rstrip('%')) for x in R[w]['Verses'].split(',')]


class Base(unittest.TestCase):
    def anim(self, folder, name, pal=None):
        self.assertIn(name, R['Animations'].values()); s = G.load(F(folder, name.lower() + '.shp')); self.assertLess(int(A[name].get('End', 0)), len(s))
        if pal: self.assertEqual(A[name]['CustomPalette'], pal)
        return s


class V3(Base):
    def test_model_files(self):
        self.assertEqual(R['V3']['Image'], 'SVV3'); self.assertEqual(R['V3ROCKET']['Image'], 'SVV3R')
        for n in ('svv3', 'svv3wo', 'svv3r'):                                      # svv3wo: xe sau khi phong, engine tu them duoi WO
            self.assertIn(n.upper(), A); [self.assertTrue(os.path.isfile(F('soviet', n + e)), n + e) for e in ('.vxl', '.hva')]

    def test_rocket_is_dark(self):
        """Nguoi dung yeu cau ten lua toi mau: than khong duoc trang nhu ban goc"""
        import make_v3; q = make_v3.missile()[0]; q = q[q > 0]; body = q[(q < 16) | (q > 31)]; self.assertGreater(len(body), 1000)
        self.assertLess((P[body] @ [.3, .59, .11]).mean(), 95)

    def test_effects(self):
        r = R['V3ROCKET']
        for n in (r['Missile.TakeOffAnim'], r['Missile.TrailerAnim'], R['V3WH']['AnimList'], R['V3EWH']['AnimList']): self.anim('soviet', n, 'svafx.pal')
        for n in R['V3']['DestroyAnim'].split(','): self.anim('soviet', n); self.assertEqual(A[n]['Weapon'], 'ROWreckFlash')
        self.assertIn(r['AuxSound1'], SND); self.assertIn(A['SVV3H']['Report'], SND)

    def test_still_counterable(self):
        """Nhanh va ben hon ban goc nhung van ban ha duoc, van hong khi bi ap sat"""
        self.assertLess(int(R['V3ROCKET']['Strength']), 220); self.assertLess(int(R['V3ROCKET']['Speed']), 26); self.assertGreaterEqual(int(R['V3Launcher']['MinimumRange']), 5)


class Sentry(Base):
    def test_gun(self):
        b, w = R['NALASR'], R[R['NALASR']['Primary']]; dps = int(w['Damage']) * int(w['Burst']) / int(w['ROF']); self.assertTrue(1.1 < dps / (80 / 30) < 1.35, dps)   # nhinh hon Pillbox
        self.assertEqual((b['Powered'], b['Armor']), ('no', 'defense')); self.assertIn(w['Report'], SND); self.assertIn(b['Primary'], R['WeaponTypes'].values())

    def test_art(self):
        b, t, m = (G.load(F('soviet', n + '.shp')) for n in ('ngssnt', 'ngssnl', 'ngssntmk')); self.assertEqual((len(b), len(t)), (6, 64)); self.assertEqual(len(m) % 2, 0); self.assertEqual(b[0].shape, t[0].shape)
        self.assertEqual((R['NALASR']['TurretAnim'], A['NASSNT']['Buildup'], A['NASSNL']['LoopEnd']), ('NASSNL', 'NASSNTMK', '31'))


class Tanya(Base):
    U = R['TANY']

    def test_america_only(self):
        self.assertEqual(self.U['RequiredHouses'], 'Americans')
        T = {k: v for k, v in AI['AITriggerTypes'].items() if 'Tanya' in v or v.startswith('Allied Anti-') and 'Floater' not in v}
        for k, v in T.items(): self.assertEqual((v.split(',')[2], len(v.split(','))), ('Americans', 18), k)
        self.assertEqual(len(T), 5)

    def test_laser_hits_every_ground_target(self):
        for k in ('Primary', 'ElitePrimary'):
            w = R[self.U[k]]; self.assertEqual((w['IsLaser'], w['Warhead'], w['Projectile']), ('yes', 'USHelionWH', 'USLaserP')); self.assertIn(w['Report'], SND); self.assertEqual(A[w['Anim']]['CustomPalette'], 'ustnfx.pal')
        v = V('USHelionWH'); self.assertGreater(min(v), 2); self.assertGreater(min(v[:3]), max(v[3:6])); self.assertGreater(min(v[3:6]), max(v[6:9])); self.assertIn('USHelionWH', R['Warheads'].values()); self.assertEqual(A[R['USHelionWH']['AnimList']]['CustomPalette'], 'ustnfx.pal')
        self.assertNotIn('C4', self.U)                                              # giu C4=yes va Secondary=Sapper cua ban goc
        self.assertNotIn('Secondary', self.U)

    def test_colour_is_her_own(self):
        """Tia xanh ngoc: khac laser do cua My va khac Prism xanh bang"""
        r, g, b = map(int, R['USHelionLaser']['LaserOuterColor'].split(',')); self.assertTrue(g > b > r)

    def test_ifv(self):
        k = int(self.U['IFVMode']) + 1; self.assertEqual(k, 19)
        for u in ('FV', 'USBRD'): self.assertEqual((R[u]['WeaponCount'], R[u][f'Weapon{k}'], R[u][f'WeaponTurretIndex{k}']), ('19', 'USHelionCar', '3')); self.assertIn(f'Weapon{k}FLH', A[u])

    def test_sequence(self):
        seq = A[A['USTANY']['Sequence']]; [self.assertIn(k, seq) for k in ('Tread', 'Swim', 'WetAttack', 'WetIdle1', 'WetDie1', 'WetDie2', 'Paradrop')]
        self.assertLess(int(A['USTANY']['FireUp']), int(seq['FireUp'].split(',')[1]))


if __name__ == '__main__': unittest.main()
