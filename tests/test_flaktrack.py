"""Flak Track: chi doi hinh, khong doi chi so; diem ban nam dung dau nong; Nga van khong co xe nay."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl

R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); SV = os.path.join(ROOT, 'assets', 'soviet'); U, P = R['HTK'], A['SVFLT']


class FlakTrack(unittest.TestCase):
    def test_only_looks_changed(self):
        self.assertLessEqual(set(U), {'Weight', 'ForbiddenHouses', 'Image', 'DestroyAnim', 'DestroyAnim.Random', 'EliteAbilities', 'VeteranAbilities'}); self.assertEqual((U['Image'], U['ForbiddenHouses']), ('SVFLT', 'Russians'))
        for w in ('FlakTrackGun', 'FlakTrackGunE', 'FlakTrackAAGun', 'FlakTrackAAGunE'): self.assertLessEqual(set(R.get(w, {})), {'Anim', 'Report'}, w)

    def test_files(self):
        for f in ('svflt.vxl', 'svflt.hva', 'svflttur.vxl', 'svflttur.hva', P['CameoPCX'], P['AltCameoPCX'], *(q.lower() + '.shp' for q in U['DestroyAnim'].split(','))): self.assertTrue(os.path.isfile(os.path.join(SV, f)), f)
        for q in U['DestroyAnim'].split(','): self.assertIn(q, A); self.assertIn(q, R['Animations'].values())

    def test_muzzle_and_turret_spot(self):
        import make_flaktrack as M
        self.assertEqual(P['TurretOffset'], '-80', 'nhu ban goc, make_flaktrack.OFF dua vao so nay'); v = ','.join(str(round(6.034 * q)) for q in M.tip())
        for k in ('Primary', 'Secondary'):
            for e in ('', 'Elite'): self.assertEqual(P[f'{e}{k}FireFLH'], v)
        t, V = vxl(os.path.join(SV, 'svflttur.vxl'))[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); q = mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91])); self.assertLess(np.linalg.norm(q - np.array(M.tip()), axis=1).min(), 2)


if __name__ == '__main__': unittest.main()
