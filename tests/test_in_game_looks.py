"""Cac loi chi thay khi chay game that (anh chup ban 84): nhieu mau, hoat canh bi than nha che, thieu san, xe nho va sang, drone danh nham."""
import glob, hashlib, json, os, re, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load; from vanilla_grade import load as shp; from fix_building_anims import NHA, find
import fit_units as U
R, A = load(os.path.join(ROOT, 'mod', 'rulesmod.ini')), load(os.path.join(ROOT, 'mod', 'artmod.ini'))
ANIM = re.compile(r'(Active|Idle|Special|Super|Production|PreProduction|LowPower|PowerUp\d).*Anim(Two|Three|Four)?(Damaged)?$')

class Looks(unittest.TestCase):
    def test_no_custom_palette_on_building_anims(self):
        for n, v in A.items():
            for k, x in v.items():
                if ANIM.match(k) and x in A: self.assertNotIn('CustomPalette', A[x], (n, x))

    def test_hull_never_hides_anim(self):
        for n in NHA:
            b, a = shp(find(n)), shp(find(n + '_a')); m = len(a) // 4
            for k in (0, 1):
                on = (a[k * m:(k + 1) * m] > 0); u = on.any(0); self.assertFalse((b[k][u] > 0).any(), n); self.assertTrue(u.any(), n)

    def test_bibs_are_registered(self):
        own = {v['BibShape'] for v in A.values() if v.get('BibShape', '').startswith(('GG', 'NG'))}; self.assertIn('GGPURFBB', own)
        for v in A.values():
            b = v.get('BibShape')
            if b and glob.glob(os.path.join(ROOT, 'assets', '*', b.lower() + '.shp')): self.assertIn(b, own)
        for b in own: self.assertIn(b, R['Animations'].values()); self.assertEqual((A[b]['Layer'], A[b]['NewTheater']), ('ground', 'no'))

    def test_hull_shadow_never_covers_bib(self):
        """game ve bong than truoc, san bi loai o moi diem co bong: Ore Purifier tung mat ca san vi the"""
        for n in ('ggpurf', 'ggafhq', 'ngsapb'):
            b, s = shp(find(n)), shp(find(n + 'bb'))
            for k in (0, 1): self.assertTrue((s[k] > 0).any(), n); self.assertFalse(((b[len(b) // 2 + k] > 0) & (s[k] > 0)).any(), (n, k))

    def test_purifier_hull_above_cut(self):
        b = shp(find('ggpurf')); self.assertFalse((b[:2, b.shape[1] // 2 + 58:] > 0).any())

    def test_building_colour_and_detail(self):
        """chuan ban 87 theo MO: mau phe tu 5% be mat nha, tong 80-112, net khong mem hon 22"""
        pal = json.load(open(os.path.join(ROOT, 'tests', 'unit_luma.json'))); L = np.array(pal, float)
        for n in NHA + ['ggafhq']:
            b, a = shp(find(n)), shp(find(n + '_a')); f = np.where(a[0] > 0, a[0], b[0])
            if n in ('ggpurf', 'ngsapb'): f = np.where(f > 0, f, shp(find(n + 'bb'))[0])
            m = f > 0; t = (f >= 16) & (f < 32); l = L[f]; self.assertGreater(t.sum() / m.sum(), .048, n); self.assertTrue(80 < l[m & ~t].mean() < 112, n)
            d = (np.abs(np.diff(l, axis=1))[m[:, 1:] & m[:, :-1]].mean() + np.abs(np.diff(l, axis=0))[m[1:] & m[:-1]].mean()) / 2; self.assertGreater(d, 22, n)

    def test_no_magenta_slots(self):
        """bang mau don vi goc: o 204-239 la hong canh sen; nha, hoat canh nha va xe khong duoc dung"""
        for n in NHA + ['ggafhq', 'ggptrt', 'ggptrl', 'ngsflk', 'ngsflt', 'ngssnt', 'ngssnl']:
            for k in ('', '_a', 'mk', 'bb'):
                for p in glob.glob(os.path.join(ROOT, 'assets', '*', n + k + '.shp')): f = shp(p); self.assertFalse(((f >= 204) & (f < 240)).any(), p)
        for p in glob.glob(os.path.join(ROOT, 'assets', '*', '*.vxl')):
            for _, V in U.load(p)[1]: self.assertFalse(any(204 <= v[0] < 240 for v in V.values()), p)

    def test_units_fitted(self):
        so = json.load(open(U.SO))['vxl']
        for p in glob.glob(os.path.join(ROOT, 'assets', '*', '*.vxl')):
            if os.path.basename(os.path.dirname(p)) not in ('fx', 'yuri'): self.assertEqual(so[os.path.basename(p)[:-4]], [hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16], U.heso(os.path.basename(p)[:-4])], p + ': chay lai tools/fit_units.py')
        for k in ('ExtraUnitLight', 'ExtraInfantryLight', 'ExtraAircraftLight'): self.assertEqual(R['AudioVisual'][k], '.08')

    def test_drone_stays_on_target(self):
        h, d = R['USSKYH'], R['USSKYD']; self.assertNotIn('Spawner.LimitRange', h); self.assertEqual((d['CanPassiveAquire'], d['CanRetaliate']), ('no', 'no')); self.assertLessEqual(int(d['GuardRange']), 3)
        for w in (d['Primary'], d['ElitePrimary']): p = R[R[w]['Projectile']]; self.assertGreaterEqual(int(p['ROT']), 8); self.assertNotIn('Ranged', p)

if __name__ == '__main__': unittest.main()
