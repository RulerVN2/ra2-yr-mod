"""Ten lua: moi vu khi ten lua cua mod dung bo hieu ung chung, cap tinh nhue co vet do, dan moi danh dung loai muc tieu nhu dan goc."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from vanilla_grade import load as shp
R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini'))
ART = {'ALMSL': 'MSLSMA', 'ALPTRM': 'MSLSMA', 'UAPMSL': 'MSLSMA', 'SVMSL': 'MSLSMS'}; RED = '255,72,32'
AIR = ('yes', 'no'); GROUND = ('no', 'yes'); BOTH = ('yes', 'yes')
AIM = {'ALSeekerE': (AIR, '80'), 'SVSeeker': (AIR, '80'), 'SVSeekerE': (AIR, '80'), 'ALPatriotMsl': (AIR, '80'), 'ALMedusaE': (AIR, '20'), 'ALSeeker2E': (BOTH, '60'), 'ALGroundE': (GROUND, '100'), 'SVGround': (GROUND, '100'), 'SVGroundE': (GROUND, '100'), 'APGuidedE': (GROUND, '50'), 'F22GuidedE': (GROUND, '100')}
SHARED = {'AAHeatSeeker', 'AAHeatSeeker2', 'AirToGroundMissile', 'MedusaProjectile', 'APGuided', 'F22Guided'} | set(AIM)


class Missiles(unittest.TestCase):
    def test_art(self):
        for n, smoke in ART.items():
            for x in ('', 'E'):
                a = A[n + x]; self.assertEqual((a['Trailer'], a['UseLineTrail'], a['Rotates']), (smoke, 'yes', 'yes')); self.assertEqual(a['LineTrailColor'] == RED, x == 'E', n + x)
                f = [('usa_t2', '.shp')] if n == 'UAPMSL' else [('fx', '.vxl'), ('fx', '.hva')]
                for d, e in f: self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', d, (n + x).lower() + e)), n + x)

    def test_projectiles_aim_like_the_originals(self):
        for p, (t, rot) in AIM.items(): d = R[p]; self.assertEqual(((d['AA'], d['AG']), d['ROT']), (t, rot), p)
        for p in SHARED: self.assertIn(R[p]['Image'].removesuffix('E') if R[p]['Image'].endswith('E') else R[p]['Image'], ART, p)

    def test_elite_weapons_leave_a_red_trail(self):
        E = 'MissileLauncherE HoverMissileE USHoverE USATE USLBMissileE APSalvoE APSalvoLE F22MissileE F22MissileLE MedusaE MaverickE Maverick2E Maverick3E SVKrechetMissileE'.split()
        for w in E: self.assertEqual(A[R[R[w]['Projectile']]['Image']]['LineTrailColor'], RED, w)

    def test_launch_flash_and_smoke(self):
        for n, k in (('MSLSMA', 8), ('MSLSMS', 8), ('MSLFRA', 11), ('MSLFRS', 11)):
            self.assertIn(f'+={n}\n', open(os.path.join(ROOT, 'mod', 'rulesmod.ini'), encoding='utf8').read())
            f = shp(os.path.join(ROOT, 'assets', 'fx', n.lower() + '.shp')); self.assertEqual(len(f), k); area = [int((q > 0).sum()) for q in f]; self.assertTrue(all(area)); self.assertLess(area[-1], max(area) * .7, n); self.assertFalse(((f >= 16) & (f < 32)).any(), 'khong dung mau phe')
        for w in ('HoverMissile', 'USHover', 'USLBMissile', 'RedEye2', 'Medusa', 'APSalvo', 'APSalvoL'): self.assertEqual(R[w]['Anim'], 'MSLFRA')
        self.assertEqual((R['MammothTusk']['Anim'], R['MammothTusk']['Projectile']), ('MSLFRS', 'SVSeeker'))

    def test_only_looks_changed(self):
        for w in ('HoverMissile', 'CRMissileLauncher', 'MissileLauncherE', 'Medusa', 'MaverickE', 'Maverick2E', 'Maverick3', 'Maverick3E', 'MammothTusk'): self.assertLessEqual(set(R[w]) - {'Report', 'Damage', 'ROF'}, {'Anim', 'Projectile', 'Image'}, w)


if __name__ == '__main__':
    unittest.main()
