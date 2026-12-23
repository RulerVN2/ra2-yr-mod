"""Bon cong trinh My theo cung mot chuan (docs/WORKFLOW.md, muc Mental Omega): xam trung tinh, mau phe la diem nhan, du trang thai."""
import json
import os
import sys
import unittest

import numpy as np

ROOT = os.path.join(os.path.dirname(__file__), '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import vanilla_grade as G  # noqa: E402
import veterancy_table as T  # noqa: E402

P = np.array(json.load(open(os.path.join(ROOT, 'tools', 'airforce_hq', 'unitt.json'))), float)
A = T.load(os.path.join(ROOT, 'mod', 'artmod.ini'))
SHEETS = {'GAARMY': ('usa_t1/ggarmy', 48), 'GAORBT': ('usa_t2/ggorbt', 48), 'GALRTC': ('usa_t3/gglrtc', 24), 'GAAFHQ': ('allied/ggafhq', 48), 'GACWSP': ('allied/ggcwsp', 48)}
load = lambda f: G.load(os.path.join(ROOT, 'assets', f + '.shp'))


class SharedStandard(unittest.TestCase):
    def test_look(self):
        for name, (f, _) in SHEETS.items():
            q = load(f)[0]; q = q[q > 0]; team = (q >= 16) & (q < 32); lum = P[q] @ [.3, .59, .11]
            with self.subTest(name):
                self.assertTrue(.025 < team.mean() < .10, team.mean())
                self.assertTrue(75 <= lum.mean() <= 100, lum.mean()); self.assertGreaterEqual(lum.std(), 47)
                c = P[q[~team]]; purple = (c[:, 2] > c[:, 1] + 18) & (c[:, 0] >= c[:, 1] - 1); self.assertLess(purple.mean(), .05)

    def test_every_state_and_frame_range(self):
        for name, (f, live) in SHEETS.items():
            body, anim, mk = load(f), load(f + '_a'), load(f + 'mk')
            with self.subTest(name):
                self.assertEqual((len(body), len(anim), len(mk)), (6, live * 2, 60)); self.assertTrue(body.shape[1:] == anim.shape[1:] == mk.shape[1:])
                self.assertTrue((body[0] != body[1]).any())
                self.assertEqual(int(A[A[name]['ActiveAnimDamaged']]['LoopEnd']), live); self.assertEqual(int(A[A[name]['ActiveAnim']]['LoopEnd']), live // 2)
                for x in (body[:3], anim[:live], mk[:30]): self.assertFalse(x[:, 0].any() or x[:, -1].any() or x[:, :, 0].any() or x[:, :, -1].any())

    def test_fires_start_on_the_building(self):
        for name, (f, _) in SHEETS.items():
            b, a = load(f), load(f + '_a'); m = (b[1] > 0) | (a[len(a) // 4] > 0); h, w = m.shape
            for k, v in A[name].items():
                if k.startswith('DamageFireOffset'):
                    x, y = map(int, v.split(',')); self.assertTrue(m[h // 2 + y - 2:h // 2 + y + 3, w // 2 + x - 2:w // 2 + x + 3].any(), (name, k))


if __name__ == '__main__':
    unittest.main()
