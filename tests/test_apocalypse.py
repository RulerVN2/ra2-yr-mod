"""Apocalypse (APOC): suc manh nhu ban goc, diem ban khop hai nong va hai khoi phong ten lua, dang xe theo tranh cua chu mod."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl
import make_apocalypse as M

R, A, W = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini')); SV = os.path.join(ROOT, 'assets', 'soviet'); U, P = R['APOC'], A['SVAPX']
def points(n): t, V = vxl(os.path.join(SV, n))[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); return mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91])), np.array([v[0] for v in V.values()])


class Apocalypse(unittest.TestCase):
    def test_strength_is_unchanged(self):
        self.assertFalse({'Speed', 'Weight', 'Owner'} & set(U)); self.assertEqual((U['Strength'], U['Armor'], U['Cost']), ('1000', 'heavy', '2000'))
        for w, b, v in (('SVApocGun', '2', '50%,45%,40%,75%,100%,95%,100%,100%,70%,60%,100%'), ('SVApocGunE', '4', '75%,65%,55%,75%,100%,95%,100%,100%,70%,60%,100%')):
            g = R[w]; h = R[g['Warhead']]; self.assertEqual((g['Damage'], g['ROF'], g['Range'], g['Burst']), ({'2': '110', '4': '82'}[b], '80', '7.5', b)); self.assertEqual((h['Verses'], h['CellSpread'], h['PercentAtMax'], h['InfDeath']), (v, '.3', '.5', '3'))
        a = R['SVApocAir']; self.assertEqual((a['Damage'], a['ROF'], a['Range'], a['Burst'], a['Speed'], a['Warhead']), ('50', '80', '8', '2', '20', 'HE')); e = R['SVApocAirE']; self.assertEqual(e, {**a, 'Damage': '66'}); self.assertIn(U['MoveSound'], W)

    def test_weapon_slots(self):
        n = int(U['WeaponCount']); self.assertEqual((U['IsGattling'], U['Gattling.Cycle'], U['TurretCount'], n), ('yes', 'yes', '1', 2 * int(U['WeaponStages'])))
        for i in range(1, n + 1):
            for e in ('', 'Elite'):
                w = R[U[f'{e}Weapon{i}']]; b = R[w['Projectile']]; self.assertEqual((b['AG'], b['AA']), ('yes', 'no') if i % 2 else ('no', 'yes')); self.assertEqual(P[f'{e}Weapon{i}FLH'], P['PrimaryFireFLH' if i == 1 else 'SecondaryFireFLH'])
                self.assertNotIn('Report', w, 'xe Gattling khong phat Report cua vu khi')
                for q in w['Anim'].split(','): self.assertIn(A[q]['Report'], W)
                if i % 2: self.assertEqual(w['Range'], '7.5', 'hai chang cung tam, xe khong phai nhich len')

    def play(self, elite, frames, gap=4):
        """choi lai dong ho cua game: +1 moi khung khi con muc tieu, het chang cuoi thi ve 0; moi loat cach vien `gap` khung"""
        e = 'Elite' * elite; S1, S2 = int(U[e + 'Stage1']), int(U[e + 'Stage2']); val = wait = burst = 0; shots = []
        for t in range(frames):
            w = U[e + ('Weapon1' if val < S1 else 'Weapon3')]
            if not wait: burst += 1; shots.append((t, w)); full = burst >= int(R[w]['Burst']); wait = int(R[w]['ROF']) if full else gap; burst = 0 if full else burst
            wait -= 1; val = val + 1 if val < S2 else 0
        return shots

    def test_rhythm_and_power(self):
        for elite, base in ((0, 209), (1, 311.6)):
            for gap in (3, 4, 5):
                s = self.play(elite, 6000, gap); runs = []
                for _, w in s: runs.append([w, 1]) if not runs or runs[-1][0] != w else runs[-1].__setitem__(1, runs[-1][1] + 1)
                g, m = [n for w, n in runs[2:-2] if 'Gun' in w], [n for w, n in runs[2:-2] if 'Barrage' in w]
                self.assertTrue(all(5 * (1 + elite) <= n <= 7 * (1 + elite) for n in g), g); self.assertTrue(all(5 <= n <= 11 for n in m), m)
                heavy = lambda w: int(R[w]['Damage']) * float(R[R[w]['Warhead']]['Verses'].split(',')[5].rstrip('%')) / 100
                old = 6000 / (80 + gap * (int(R[U['EliteWeapon1' if elite else 'Weapon1']]['Burst']) - 1)) * base; gain = sum(heavy(w) for _, w in s) / old; self.assertTrue(.98 < gain < 1.2, gain)

    def test_files(self):
        for f in ('svapx.vxl', 'svapx.hva', 'svapxtur.vxl', 'svapxtur.hva', P['CameoPCX'], P['AltCameoPCX']): self.assertTrue(os.path.isfile(os.path.join(SV, f)), f)
        for q in U['DestroyAnim'].split(','): self.assertIn(q, A); self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'die', q.lower() + '.shp')))

    def test_muzzles(self):
        q, _ = points('svapxtur.vxl'); tip = q[q[:, 0] > M.GF - 3]
        for s in (1, -1): b = tip[tip[:, 1] * s > 0]; self.assertTrue(np.allclose((b.min(0) + b.max(0))[1:] / 2, (s * M.GY, M.GZ), atol=.6))
        self.assertAlmostEqual(q[:, 0].max(), M.GF, delta=.6)
        for k in ('Primary', 'ElitePrimary'): self.assertEqual(P[k + 'FireFLH'], ','.join(str(round(6.034 * v)) for v in (M.GF, M.GY, M.GZ)))
        for k in ('Secondary', 'EliteSecondary'): self.assertEqual(P[k + 'FireFLH'], ','.join(str(round(6.034 * v)) for v in (M.MF + 2, M.MY, M.MZ)))

    def test_recoil(self):
        """cu giat phai qua nguong 0,01 cua game voi Weight 3,5 goc; cong thuc xem test_rhino.py"""
        d = np.linalg.norm([int(v) for v in P['PrimaryFireFLH'].split(',')]); f = (.04 - d * 2.5e-5) * float(R['SVApocKickWH']['Rocker.AmplitudeOverride']) / 100 / 3.5; self.assertTrue(.0105 < f < .02, f); self.assertLess((.04 - 768 * 2.5e-5) * float(R['SVApocKickWH']['Rocker.AmplitudeOverride']) / 100 / 3.5, .01, 'xe cach ba o khong rung theo')
        for w in ('SVApocGun', 'SVApocGunE'):
            for n in R[w]['Anim'].split(','): self.assertEqual((A[n]['Weapon'], A[n]['Damage'], A[n]['Damage.ApplyOncePerLoop']), ('SVApocKick', '1', 'yes')); self.assertIn(n, R['Animations'].values())
        for w in ('SVApocKickWH', 'SVApocHitWH'): self.assertEqual({float(v.rstrip('%')) for v in R[w]['Verses'].split(',')}, {0.}); self.assertIn(w, R['Warheads'].values())

    def test_effects(self):
        for n in ('SVAPH', 'SVAPHE', 'SVAPM'): b = open(os.path.join(SV, n.lower() + '.shp'), 'rb').read(8); self.assertEqual(struct.unpack('<4H', b)[3], int(A[n]['End']) + 1); self.assertIn(n, R['Animations'].values()); self.assertTrue(os.path.isfile(os.path.join(SV, A[n]['CustomPalette'])))
        import make_apoc_fx as F
        for z in F.SIZE:
            for d in range(32):
                b = open(os.path.join(SV, f'{z}{d:02}.shp'), 'rb').read()
                for i in range(struct.unpack_from('<4H', b)[3]): x, y, w, h = struct.unpack_from('<4H', b, 8 + 24 * i); self.assertTrue(not w or (x > 0 and y > 0 and x + w < F.W and y + h < F.W), (z, d, i))

    def test_design(self):
        """bon cum xich roi; hai khoi phong moi ben bon dau dan do; cuon Tesla xanh tren hai nong va hai ben than; dai bang xe MO (khoang 106), khong dai bang goi V2 (130)"""
        h, hc = points('svapx.vxl'); q, c = points('svapxtur.vxl'); g = h[(abs(h[:, 1]) > 26) & (h[:, 2] < 6)]; self.assertGreater(len(g), 500); self.assertLess((abs(g[:, 0]) < 1).sum(), 30, 'cum xich truoc va sau phai roi nhau')
        for s in (1, -1):
            r = q[np.isin(c, (200, 201, 202)) & (q[:, 1] * s > 0)]; self.assertGreater(len(r), 60); self.assertTrue(np.allclose((r.min(0) + r.max(0))[1:] / 2, (s * M.MY, M.MZ), atol=.8)); self.assertLessEqual(r[:, 0].max(), M.MF + 3)
            for a, b, m in ((q, c, 20), (h, hc, 10)): self.assertGreater((np.isin(b, (10, *range(192, 200))) & (a[:, 1] * s > 2)).sum(), m)
        a = np.concatenate([h, q]); self.assertTrue(100 < np.ptp(a[:, 0]) < 112); self.assertLess(np.ptp(a[:, 1]), 64)


if __name__ == '__main__': unittest.main()
