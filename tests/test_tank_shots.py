"""Phao tang: khong vu khi nao cua mod con dung dan tron; lua dau nong du 32 huong, dung thu tu, phut dung phia va bat dau o mep nong."""
import math, os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from make_muzzle import ND, SIZE, W, N
from make_apoc_fx import SIZE as APOC

R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); FX = os.path.join(ROOT, 'assets', 'fx')


class Shots(unittest.TestCase):
    def test_no_round_shell(self): self.assertEqual([w for w, v in R.items() if v.get('Projectile') == 'Cannon'], [])

    def test_weapons(self):
        """phao xe: 32 huong; phao cua Bombardier la bo binh nen chi 8 huong, xem test_bombardier"""
        T = {w: v for w, v in R.items() if v.get('Projectile') == 'TankShot' and not w.startswith(('SVBmb', 'EBBmb'))}; self.assertEqual(len(T), 37); listed = {l[2:].strip() for l in open(os.path.join(ROOT, 'mod', 'rulesmod.ini'), encoding='utf-8') if l.startswith('+=')}
        for w, v in T.items():
            L = v['Anim'].split(','); z = L[0][:2]; self.assertEqual(R['TankShot']['Acceleration'], '80', 'toc do va gia toc phai la cap da quet trong game, xem docs/TANK_SHOTS.md'); self.assertEqual(v['Speed'], '80', w); self.assertEqual(L, [f'{z}{k:02}' for k in range(ND)], w)
            for a in L: im = A[a].get('Image', a); self.assertEqual(im[2:], a[2:]); self.assertIn(im[:2].lower(), {**SIZE, **APOC}); self.assertIn(a, listed)

    def test_shell_is_blank(self):
        self.assertEqual(R['TankShot']['Image'], 'TKSHELL'); self.assertIn('TKSHELL', A); b = open(os.path.join(FX, 'tkshell.shp'), 'rb').read(); self.assertEqual(struct.unpack_from('<4H', b), (0, 4, 4, 1)); self.assertEqual(b[32], 0)

    def frame(self, z, k, i):
        b = open(os.path.join(FX if z in SIZE else os.path.join(ROOT, 'assets', 'soviet'), f'{z}{k:02}.shp'), 'rb').read(); _, w, h, n = struct.unpack_from('<4H', b); self.assertEqual(n, N); x, y, cw, ch, fl = struct.unpack_from('<4HB', b, 8 + 24 * i); q = struct.unpack_from('<I', b, 28 + 24 * i)[0]; a = np.zeros((h, w), np.uint8)
        self.assertTrue(x > 0 and y > 0 and x + cw < w and y + ch < h, 'lua cham mep')
        if not fl & 2: a[y:y + ch, x:x + cw] = np.frombuffer(b, np.uint8, cw * ch, q).reshape(ch, cw); return a
        for r in range(ch):
            e, p, c = q + struct.unpack_from('<H', b, q)[0], q + 2, 0
            while p < e:
                if b[p]: a[y + r, x + c] = b[p]; c += 1; p += 1
                else: c += b[p + 1]; p += 2
            q = e
        return a

    def test_flash_follows_the_barrel(self):
        """moi huong: lua nam doc theo nong (mat dat det con mot nua chieu doc), khong lui qua mep nong, khong dai qua co MO (docs/TANK_SHOTS.md)"""
        TOP = {'ts': 18, 'tm': 24, 'th': 30, 'tx': 35, 'vf': 33, 'vx': 41}; self.assertEqual(set(TOP), {**SIZE, **APOC}.keys())
        for z, top in TOP.items():
            for k in range(ND):
                a = self.frame(z, k, 1); y, x = np.nonzero(a); x, y = x + .5 - a.shape[1] / 2, y + .5 - a.shape[0] / 2; t = math.radians(-90 + 360 / ND * k); d = np.array((math.cos(t), math.sin(t) * .5)); d /= np.hypot(*d); l, s = x * d[0] + y * d[1], y * d[0] - x * d[1]
                self.assertLess(abs(s.mean()), 1.3, (z, k)); self.assertGreater(l.mean(), 1.5, (z, k)); self.assertGreater(l[abs(s) < 2.5].min(), -4.5 if math.sin(t) > .01 else -1.6, (z, k)); self.assertLessEqual(l.max(), top)
            a = self.frame(z, ND // 4, 3); y, x = np.nonzero(a); self.assertLessEqual(x.max() + 1 - a.shape[1] // 2, top, z); self.assertLessEqual(np.ptp(y), top * .7, z)


if __name__ == '__main__': unittest.main()
