"""Cong trinh cua mod theo cung mot chuan (docs/WORKFLOW.md, muc Mental Omega): xam trung tinh, mau phe la diem nhan, du trang thai."""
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
SHEETS = {'GAARMY': ('usa_t1/ggarmy', 48), 'GAORBT': ('usa_t2/ggorbt', 48), 'GALRTC': ('usa_t3/gglrtc', 24), 'GAAFHQ': ('allied/ggafhq', 48), 'GACWSP': ('allied/ggcwsp', 48), 'GASHLD': ('allied/ggshld', 48), 'GAPURF': ('allied/ggpurf', 48), 'GAMISC': ('pacific/ggmisc', 48), 'GACRNX': ('pacific/ggcrnx', 48), 'NASLAB': ('soviet/ngslab', 32), 'NASCOM': ('soviet/ngscom', 32), 'NASAPB': ('soviet/ngsapb', 48)}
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

class FlakCannon(unittest.TestCase):
    R = T.load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))

    def test_turret_is_drawn_on_the_base(self):
        base, tur, mk = load('soviet/ngsflk'), load('soviet/ngsflt'), load('soviet/ngsflkmk'); r = self.R['NAFLAK']
        self.assertEqual((r['Image'], r['TurretAnim'], r['TurretAnimIsVoxel']), ('NASFLK', 'NASFLT', 'no')); self.assertEqual((len(base), len(tur), len(mk)), (6, 64, 50)); self.assertEqual(base.shape[1:], tur.shape[1:])
        for k in range(32):                                                      # moi huong deu cham vao be va khong bi cat mep
            m = tur[k] > 0; self.assertTrue((m & (base[0] > 0)).any(), k); self.assertFalse(m[0].any() or m[-1].any() or m[:, 0].any() or m[:, -1].any(), k); self.assertTrue(tur[32 + k].any(), k)
        top = lambda k: np.argwhere(tur[k])[:4].mean(0) - np.array(tur.shape[1:]) / 2                      # dau nong: 0 len, 8 trai, 24 phai
        self.assertLess(top(8)[1], -8); self.assertGreater(top(24)[1], 8); self.assertLess(abs(top(0)[1]), 14); self.assertLess(top(0)[0], top(16)[0] - 8)

    def test_twin_guns_keep_the_original_damage(self):
        w = self.R['SVFlakTwin']; self.assertEqual(int(w['Damage']) * int(w['Burst']), 40); self.assertEqual((w['ROF'], w['Range'], w['Projectile'], w['Warhead']), ('20', '12', 'FlakProj', 'FlakWH'))
        self.assertGreater(int(A['NASFLK']['PrimaryFireFLH'].split(',')[1]), 30)

    def test_soviet_buildings_keep_their_stats(self):
        self.assertEqual(set(self.R['NATECH']), {'Image', 'UIName', 'Strength', 'SuperWeapon', 'SuperWeapons', 'ForbiddenHouses'}); self.assertFalse({'Cost', 'Strength', 'Power'} & set(self.R['NAFLAK']))

class Patriot(unittest.TestCase):
    R = T.load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))

    def test_turret_is_drawn_on_the_base(self):
        base, tur, mk = load('allied/ggptrt'), load('allied/ggptrl'), load('allied/ggptrtmk'); r = self.R['NASAM']
        self.assertEqual((r['Image'], r['TurretAnim'], r['TurretAnimIsVoxel']), ('GAPTRT', 'GAPTRL', 'no')); self.assertEqual((len(base), len(tur), len(mk)), (6, 64, 50)); self.assertEqual(base.shape[1:], tur.shape[1:])
        q = base[0][base[0] > 0]; self.assertTrue(.025 < ((q >= 16) & (q < 32)).mean() < .10)
        for k in range(32):
            m = tur[k] > 0; self.assertTrue((m & (base[0] > 0)).any(), k); self.assertFalse(m[0].any() or m[-1].any() or m[:, 0].any() or m[:, -1].any(), k); self.assertTrue(tur[32 + k].any(), k)

    def test_buildup_ends_with_the_turret_up(self):
        for d, f in (('allied', 'ggptrt'), ('soviet', 'ngsflk')):                       # khung xay cuoi = be + thap huong 28 (bac), khong nhay hinh khi xay xong
            mk, base, tur = load(f'{d}/{f}mk')[24], load(f'{d}/{f}')[0], load(f'{d}/' + {'ggptrt': 'ggptrl', 'ngsflk': 'ngsflt'}[f])[28]
            want = (base > 0) | (tur > 0); self.assertLess(((mk > 0) != want).mean() / want.mean(), .02, f)

    def test_same_strength_as_the_original(self):
        w, p = self.R['RedEye2'], self.R['ALPatriotMsl']; self.assertTrue(75 <= int(w['Damage']) * int(w['Burst']) <= 77); self.assertFalse({'ROF', 'Range', 'Warhead'} & set(w))
        self.assertEqual((p['AA'], p['AG'], p['Image']), ('yes', 'no', 'ALPTRM')); self.assertFalse({'Cost', 'Strength', 'Power', 'Range'} & set(self.R['NASAM']))
        self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'allied', A['GAPTRT']['CameoPCX'])))


if __name__ == '__main__':
    unittest.main()
