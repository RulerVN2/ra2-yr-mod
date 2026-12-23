"""War Miner va Chrono Miner: hinh, ban do quang, sung, hieu ung (docs/MINERS.md)."""
import os, re, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import vanilla_grade as G
import make_miners as M
from polish_abrams import load as vxl
from ttk_table import damage_factor
from veterancy_table import load
R, A, SND = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini')); SV, AL, FX = (os.path.join(ROOT, 'assets', d) for d in ('soviet', 'allied', 'fx')); H, C = R['HARV'], R['CMIN']
def cells(p):
    t, V = vxl(p)[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); return mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91]))


class Miners(unittest.TestCase):
    def test_stats(self):
        self.assertEqual((H['Strength'], C['Strength']), ('1200', '1100'))
        for a, b in ((H, 'HORV'), (C, 'CMON')):              # luc do quang game doi sang loai xe kia: mau va giap phai nhu nhau
            for k in ('Strength', 'Armor', 'ROT'): self.assertEqual(a[k], R[b][k], (b, k))
            self.assertEqual((a['Soylent'], a['AutoCrush']), ('700', 'no')); self.assertNotEqual(a['Image'], R[b]['Image'])
            for k in ('Storage', 'Cost', 'Speed', 'UnloadingClass', 'Locomotor', 'Dock'): self.assertNotIn(k, a)          # kinh te giu nhu ban goc
        self.assertNotIn('Primary', C)

    def test_unload_model_tips_the_bin(self):
        for d, a, b in ((SV, 'svhrv', 'svhrvu'), (AL, 'alcmn', 'alcmnu')):
            p, q = (cells(os.path.join(d, n + '.vxl')) for n in (a, b)); top = lambda v, lo, hi: v[(v[:, 0] > lo) & (v[:, 0] < hi)][:, 2].max()
            self.assertGreater(top(q, -20, -10), top(p, -20, -10) + 4, b); self.assertGreater(q[:, 0].min(), p[:, 0].min() - 4.5, b); self.assertLess(abs(np.ptp(q[:, 1]) - np.ptp(p[:, 1])), 1.5, b)          # hat len, khong thoi ra khoi duoi xe
            self.assertAlmostEqual(q[:, 0].max(), p[:, 0].max(), delta=.6)                                                    # dau xe dung yen khi doi hinh

    def test_gun(self):
        g, e = R[H['Primary']], R[H['ElitePrimary']]; dps = lambda w: float(w['Damage']) / float(w['ROF']); self.assertTrue(1.2 < dps(e) / dps(g) < 1.5)
        for w in (g, e): self.assertEqual((w['Range'], w['Warhead']), ('6', 'HARVWH'))
        f = lambda a: damage_factor(R, 'HARVWH', a)
        self.assertGreaterEqual(f('none'), 1.); self.assertLess(f('heavy'), .3)
        x, y, z = (float(v) / 6.034 for v in A['SVHRV']['PrimaryFireFLH'].split(',')); q = cells(os.path.join(SV, 'svhrvtur.vxl')); t = q[q[:, 0] > q[:, 0].max() - 1]
        b = q[(q[:, 0] > q[:, 0].max() - 7) & (q[:, 1] > 0)]; self.assertLess(np.ptp(b[:, 1]) / np.ptp(cells(os.path.join(SV, 'svhrv.vxl'))[:, 1]), .1)          # nong manh
        self.assertAlmostEqual(q[:, 0].max(), x, delta=.8); self.assertAlmostEqual(t[:, 2].mean(), z, delta=.8); self.assertAlmostEqual(t[:, 1].mean(), y, delta=.3); self.assertAlmostEqual(float(A['SVHRV']['TurretOffset']) / 6.034, M.OFF, delta=.1)

    def test_turret_clears_the_bin(self):
        h, t = cells(os.path.join(SV, 'svhrv.vxl')), cells(os.path.join(SV, 'svhrvtur.vxl')); self.assertGreater(t[t[:, 0] > 8][:, 2].min(), h[h[:, 0] < -4][:, 2].max() + 1.5)          # quay sung ra sau, nong van o tren thung quang

    def test_gather_animation(self):
        for u, d in ((H, SV), (C, AL)):
            an, fr, ti = (u['OreGathering.' + k].split(',') for k in ('Anims', 'FramesPerDir', 'Tiberiums')); self.assertEqual(ti, ['0', '1', '2', '3']); self.assertEqual(len(an), 4); self.assertEqual(set(fr), {'15'}); self.assertNotEqual(an[0], an[1])
            for n in set(an):
                self.assertIn(n, R['Animations'].values()); F = G.load(os.path.join(d, A[n]['Image'].lower() + '.shp')); self.assertEqual((len(F), int(A[n]['End'])), (120, 119)); self.assertEqual(os.path.getsize(os.path.join(FX, A[n]['CustomPalette'])), 768)

    def test_warp(self):
        self.assertNotEqual(C['WarpIn'], C['WarpOut'])
        for k in ('WarpIn', 'WarpOut'):
            n = C[k]; self.assertIn(n, R['Animations'].values()); self.assertEqual(len(G.load(os.path.join(AL, n.lower() + '.shp'))) - 1, int(A[n]['End']))
        for k in ('ChronoInSound', 'ChronoOutSound', 'MoveSound'): self.assertIn(C[k], SND['SoundList'].values() if 'SoundList' in SND else SND)
        self.assertEqual(A['ALCMN']['UseLineTrail'], 'yes')

    def test_files(self):
        for n, d in (('SVHRV', SV), ('SVHRVU', SV), ('ALCMN', AL), ('ALCMNU', AL)):
            for e in ('.vxl', '.hva'): self.assertTrue(os.path.isfile(os.path.join(d, n.lower() + e)), n)
            for k in ('CameoPCX', 'AltCameoPCX'):
                if k in A[n]: self.assertTrue(os.path.isfile(os.path.join(d, A[n][k])), k)
        for u, d in ((H, SV), (C, AL)):
            for q in u['DestroyAnim'].split(','): self.assertIn(q, R['Animations'].values()); self.assertTrue(os.path.isfile(os.path.join(d, q.lower() + '.shp')), q)


if __name__ == '__main__': unittest.main()
