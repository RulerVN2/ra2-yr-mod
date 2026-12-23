"""Phao tang: khong vu khi nao cua mod con dung dan tron; lua dau nong du 8 huong, dung thu tu va phut dung phia."""
import os, struct, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from make_muzzle import DIRS, SIZE, W, N
from make_apoc_fx import SIZE as APOC

R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); FX = os.path.join(ROOT, 'assets', 'fx')


class Shots(unittest.TestCase):
    def test_no_round_shell(self): self.assertEqual([w for w, v in R.items() if v.get('Projectile') == 'Cannon'], [])

    def test_weapons(self):
        T = {w: v for w, v in R.items() if v.get('Projectile') == 'TankShot'}; self.assertEqual(len(T), 22)
        for w, v in T.items():
            self.assertEqual(v['Speed'], '100', w); z = v['Anim'].split('_')[0]; self.assertIn(A[f'{z}_N'].get('Image', z).split('_')[0].lower(), {**SIZE, **APOC}); [self.assertEqual(A[f'{z}_{d.upper()}'].get('Image', f'{z}_{d.upper()}')[-3:].split('_')[-1], d.upper()) for d in DIRS]; self.assertEqual(v['Anim'].split(','), [f'{z}_{d.upper()}' for d in DIRS], w)

    def test_shell_is_blank(self):
        self.assertEqual(R['TankShot']['Image'], 'TKSHELL'); self.assertIn('TKSHELL', A); b = open(os.path.join(FX, 'tkshell.shp'), 'rb').read(); self.assertEqual(struct.unpack_from('<4H', b), (0, 4, 4, 1)); self.assertEqual(b[32], 0)

    def test_flash_points_the_right_way(self):
        side = {'n': (0, -1), 'ne': (1, -1), 'e': (1, 0), 'se': (1, 1), 's': (0, 1), 'sw': (-1, 1), 'w': (-1, 0), 'nw': (-1, -1)}
        for z in SIZE:
            for d in DIRS:
                self.assertIn(f'{z}_{d}'.upper(), A); b = open(os.path.join(FX, f'{z}_{d}.shp'), 'rb').read(); self.assertEqual(struct.unpack_from('<4H', b), (0, W, W, N))
                x, y, w, h = struct.unpack_from('<4H', b, 32); self.assertTrue(x > 0 and y > 0 and x + w < W and y + h < W, 'lua cham mep'); cx, cy = x + w / 2 - W / 2, y + h / 2 - W / 2
                for s, c in zip(side[d], (cx, cy)):
                    if s: self.assertGreater(c * s, 1, (z, d))
                    else: self.assertLess(abs(c), 5, (z, d))

    def test_flash_stays_small(self):
        """ty le theo Mental Omega: lua khong dai qua nua than xe (docs/TANK_SHOTS.md)"""
        TOP = {'tkfs': 18, 'tkfm': 24, 'tkfh': 30, 'tkfx': 35, 'svaf': 33, 'svax': 41}; self.assertEqual(set(TOP), {**SIZE, **APOC}.keys())
        for z, top in TOP.items():
            b = open(os.path.join(FX if z in SIZE else os.path.join(ROOT, 'assets', 'soviet'), f'{z}_e.shp'), 'rb').read(); _, w, h, n = struct.unpack_from('<4H', b); f = [struct.unpack_from('<4H', b, 8 + 24 * i) for i in range(n)]
            self.assertLessEqual(max(x + v - w // 2 for x, y, v, _ in f if v), top, z); self.assertLessEqual(max(v for *_, v in f), top * .7, z)


if __name__ == '__main__': unittest.main()
