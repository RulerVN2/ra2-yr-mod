"""Tesla Groza (TTNK): doi ten va hinh, tong sat thuong moi loat nhu ban goc; diem ban la hai qua cau cua cuon Tesla."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl

R, A, W = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini')); SV = os.path.join(ROOT, 'assets', 'soviet'); U, P = R['TTNK'], A['SVGRZ']


class Groza(unittest.TestCase):
    def test_only_looks_changed(self):
        self.assertEqual(set(U) - {'ROT', 'TurretROT', 'OpportunityFire', 'DamageSmokeOffset', 'DamageSound', 'Strength', 'Armor', 'Cost', 'VeteranAbilities', 'EliteAbilities', 'SelfHealing'}, {'UIName', 'Name', 'Image', 'MoveSound', 'DestroyAnim', 'DestroyAnim.Random'}); self.assertEqual(U['UIName'], 'NOSTR:Tesla Groza')

    def test_volley_keeps_the_damage(self):
        for w, d in (('TankBolt', 120), ('TankBoltE', 150)):
            w = R[w]; self.assertEqual(w['Burst'], '2'); self.assertLessEqual(abs(2 * int(w['Damage']) - d), 1); self.assertFalse({'ROF', 'IsElectricBolt'} & set(w)); self.assertEqual(w['Range'], '6.5'); self.assertIn(w['Warhead'], R['Warheads'].values())
            self.assertEqual(R[w['Warhead']]['Verses'], '115%,105%,100%,85%,95%,105%,30%,30%,25%,200%,100%'); self.assertNotIn('CellSpread', R[w['Warhead']])
            for a in (w['Anim'], R[w['Warhead']]['AnimList']): self.assertIn(a, R['Animations'].values()); b = open(os.path.join(SV, a.lower() + '.shp'), 'rb').read(8); self.assertEqual(struct.unpack('<4H', b)[3], int(A[a]['End']) + 1)
            self.assertIn(w['Report'], W)
        self.assertEqual(R['SVGrozaBounce']['ShrapnelCount'], '1', 'hai tia moi loat, goc tach 2')

    def test_files(self):
        for f in ('svgrz.vxl', 'svgrz.hva', 'svgrztur.vxl', 'svgrztur.hva', P['CameoPCX'], P['AltCameoPCX'], *(q.lower() + '.shp' for q in U['DestroyAnim'].split(','))): self.assertTrue(os.path.isfile(os.path.join(SV, f)), f)
        for q in U['DestroyAnim'].split(','): self.assertIn(q, A); self.assertIn(q, R['Animations'].values())
        self.assertIn(U['MoveSound'], W)

    def test_muzzle_on_both_coils(self):
        import make_groza as M
        t, V = vxl(os.path.join(SV, 'svgrztur.vxl'))[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); q = mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91])); v = np.array(M.tip())
        for s in (1, -1): self.assertLess(np.linalg.norm(q - v * (1, s, 1), axis=1).min(), 1.5)
        for k in ('Primary', 'ElitePrimary', 'Secondary', 'EliteSecondary'): self.assertEqual(P[k + 'FireFLH'], ','.join(str(round(6.034 * x)) for x in v))


if __name__ == '__main__': unittest.main()
