"""Krechet: bay chi ban may bay, ha xuong chi ban dat; manh hon Siege Chopper goc voi linh va xe, khong hon voi nha; hinh, hoat anh va diem ban khop nhau."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl
from vanilla_grade import load as shp

R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); SV = os.path.join(ROOT, 'assets', 'soviet'); U, P = R['SCHP'], A['SVKRC']
V0 = [100, 80, 60, 80, 50, 50, 100, 100, 60]; D0 = .9                     # SCHOPWH va 160mm goc: 90 sat thuong moi 100 khung hinh


class Krechet(unittest.TestCase):
    def test_air_mode_only_hits_aircraft(self):
        self.assertEqual(U['NoSecondaryWeaponFallback'], 'yes')
        for k in ('Primary', 'ElitePrimary'):
            w = R[U[k]]; q = R[w['Projectile']]; self.assertEqual((q['AA'], q['AG'], w['OmniFire']), ('yes', 'no', 'yes'), k); self.assertEqual(int(w['Burst']) % 2, 0, 'hai canh phai ban deu')

    def test_ground_mode_is_the_cannon(self):
        self.assertNotIn('DeployFireWeapon', U, 'mac dinh 1 = vu khi phu')
        for k in ('Secondary', 'EliteSecondary'): self.assertEqual((R[U[k]]['Projectile'], R[U[k]]['Warhead'], R[U[k]]['Range']), ('Ballistic', 'SVKrechetWH', '12'))

    def test_stronger_but_not_a_base_killer(self):
        w = R[U['Secondary']]; d = int(w['Damage']) / int(w['ROF']); v = [int(x.rstrip('%')) for x in R['SVKrechetWH']['Verses'].split(',')]; q = [d * a / (D0 * b) for a, b in zip(v, V0)]
        self.assertTrue(all(1.5 < x < 2.7 for x in q[:6]), q); self.assertTrue(all(.85 < x < 1.1 for x in q[6:]), q); self.assertLess(d * v[5] / 100, 90 / 65 * 1.0, 'khong vuot phao Rhino khi doi dau xe nang'); self.assertNotIn('ROF', U['EliteAbilities'].split(','))

    def test_files_and_registration(self):
        for f in ('svkrc.vxl', 'svkrc.hva', 'svkrd.vxl', 'svkrd.hva', 'svkrdtur.vxl', 'svkrdtur.hva', 'svkrcdep.shp', P['CameoPCX'], P['AltCameoPCX']): self.assertTrue(os.path.isfile(os.path.join(SV, f)), f)
        self.assertEqual((U['Image'], R['SCHD']['Image'], U['DeployingAnim']), ('SVKRC', 'SVKRD', 'SVKRCDEP')); self.assertIn('SVKRCDEP', R['Animations'].values()); self.assertIn('SVKrechetWH', R['Warheads'].values())

    def test_hva_matches_voxel(self):
        for n, fr, sc in (('svkrc', 4, 3), ('svkrd', 1, 2), ('svkrdtur', 1, 1)):
            b = open(os.path.join(SV, n + '.hva'), 'rb').read(); self.assertEqual(struct.unpack_from('<2I', b, 16), (fr, sc)); self.assertEqual(len(b), 24 + 16 * sc + 48 * fr * sc); L = vxl(os.path.join(SV, n + '.vxl'))[1]; self.assertEqual(len(L), sc); self.assertTrue(all(len(V) for _, V in L))
            M = np.array(struct.unpack_from(f'<{12 * fr * sc}f', b, 24 + 16 * sc)).reshape(-1, 3, 4)[:, :, :3]; self.assertLess(abs(M @ M.transpose(0, 2, 1) - np.eye(3)).max(), 1e-5, 'ma tran phai la phep quay')

    def test_muzzles(self):
        import make_krechet as M
        for k, v in (('Primary', (M.PF + 2, M.PY, M.PZ)), ('Secondary', M.gun_tip())):
            for e in ('', 'Elite'): self.assertEqual(P[f'{e}{k}FireFLH'], ','.join(str(round(6.034 * q)) for q in v))
        t, V = vxl(os.path.join(SV, 'svkrdtur.vxl'))[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); q = mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91])); self.assertLess(np.linalg.norm(q - np.array(M.gun_tip()), axis=1).min(), 2)

    def test_deploy_animation(self):
        f = shp(os.path.join(SV, 'svkrcdep.shp')); self.assertEqual(len(f), 44); self.assertEqual(int(A['SVKRCDEP']['Rate']), 200, '22 khung, dai bang 11 khung Rate=100 cua ban goc')
        for q in f[:22]: self.assertTrue(q.any()); self.assertFalse(q[0].any() or q[-1].any() or q[:, 0].any() or q[:, -1].any(), 'cham mep canvas')
        self.assertLessEqual(set(np.unique(np.array(f[22:]))), {0, 1}); self.assertTrue(((f[0] >= 16) & (f[0] < 32)).any(), 'phai co mau phe')

    def test_chi_cua_nga(self):
        """chi Nga dong duoc; may cua nuoc Soviet khac khong goi Krechet nua"""
        self.assertEqual(U['RequiredHouses'], 'Russians')
        ai = load(os.path.join(ROOT, 'mod', 'aimod.ini'))
        co = {k for k, v in ai.items() if any(x.endswith(',SCHP') for x in v.values() if isinstance(x, str))}
        for k, v in ai['AITriggerTypes'].items():
            f = v.split(',')
            if ai.get(f[1], {}).get('TaskForce') in co: self.assertEqual(f[2], 'Russians', k)


if __name__ == '__main__': unittest.main()
