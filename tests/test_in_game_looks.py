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
        own = {v['BibShape'] for v in A.values() if v.get('BibShape', '').startswith('GG')}; self.assertIn('GGPURFBB', own)
        for v in A.values():
            b = v.get('BibShape')
            if b and glob.glob(os.path.join(ROOT, 'assets', '*', b.lower() + '.shp')): self.assertIn(b, own)
        for b in own: self.assertIn(b, R['Animations'].values()); self.assertEqual((A[b]['Layer'], A[b]['NewTheater']), ('ground', 'no'))

    def test_purifier_hull_above_cut(self):
        b = shp(find('ggpurf')); self.assertFalse((b[:2, b.shape[1] // 2 + 58:] > 0).any())

    def test_units_fitted(self):
        so = json.load(open(U.SO))['vxl']
        for p in glob.glob(os.path.join(ROOT, 'assets', '*', '*.vxl')):
            if os.path.basename(os.path.dirname(p)) not in ('fx', 'yuri'): self.assertEqual(so[os.path.basename(p)[:-4]], [hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16], U.heso(os.path.basename(p)[:-4])], p + ': chay lai tools/fit_units.py')
        for k in ('ExtraUnitLight', 'ExtraInfantryLight', 'ExtraAircraftLight'): self.assertEqual(R['AudioVisual'][k], '.08')

    def test_drone_stays_on_target(self):
        h, d = R['USSKYH'], R['USSKYD']; self.assertNotIn('Spawner.LimitRange', h); self.assertEqual((d['CanPassiveAquire'], d['CanRetaliate']), ('no', 'no')); self.assertLessEqual(int(d['GuardRange']), 3)
        for w in (d['Primary'], d['ElitePrimary']): p = R[R[w]['Projectile']]; self.assertGreaterEqual(int(p['ROT']), 8); self.assertNotIn('Ranged', p)

if __name__ == '__main__': unittest.main()
