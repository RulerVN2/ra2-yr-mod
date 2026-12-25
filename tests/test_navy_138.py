"""Ban 138: Laser Cruiser cua My (USLCR) va Piranha cua Latin Union (LTPRN, thay Typhoon)."""
import os, struct, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy import G
from ttk_table import damage_factor
from veterancy_table import load
R, A, AI = (load(os.path.join(G, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini'))
TEP = {'uslcr': 'usa_t2', 'uslcrtur': 'usa_t2', 'ltprn': 'latin'}


def tep(ten, d):
    with open(os.path.join(G, 'assets', d, ten), 'rb') as f: return f.read()


def khung(t):
    b = tep(t + '.vxl', TEP[t]); n, = struct.unpack_from('<I', b, 20); body, = struct.unpack_from('<I', b, 28); k = struct.unpack_from('<6f', b, 802 + 28 * n + body + 64); return [k[i + 3] - k[i] for i in range(3)]


def dps(w): return float(R[w]['Damage']) * int(R[w].get('Burst', 1)) / float(R[w]['ROF']) * 15


class Ban138(unittest.TestCase):
    def test_du_tep_va_dang_ky(self):
        for u, d in (('USLCR', 'usa_t2'), ('LTPRN', 'latin')):
            self.assertIn(u, R['VehicleTypes'].values()); a = A[R[u]['Image']]
            for k in ('CameoPCX', 'AltCameoPCX'): w = struct.unpack_from('<4H', tep(a[k], d), 4); self.assertEqual((w[2] - w[0] + 1, w[3] - w[1] + 1), (60, 48))
            for k in ('Primary', 'ElitePrimary'): self.assertIn(R[u][k], R['WeaponTypes'].values())
        for t, d in TEP.items(): self.assertTrue(tep(t + '.hva', d))

    def test_co_theo_mo(self):
        """Siren 96 x 28 x 28, Piranha Minisub 78 x 34 x 25; Laser Cruiser ngan hon khu truc (116) khoang 15%"""
        a, b = khung('uslcr'), khung('ltprn'); self.assertTrue(94 < a[0] < 104 and 24 < a[1] < 34, a); self.assertTrue(66 < b[0] < 82 and 26 < b[1] < 36, b)

    def test_diem_ban_khop_model(self):
        import make_allied_navy as N, make_soviet_navy as V
        a = A['USLCR']; self.assertEqual(int(a['TurretOffset']), round(6.034 * N.TC)); self.assertEqual([int(v) for v in a['PrimaryFireFLH'].split(',')], [round(6.034 * v) for v in (19.6, 0, N.ZC + 4.2)])
        for i, s in ((0, 1), (1, -1)):
            for e in ('', 'Elite'): self.assertEqual([int(v) for v in A['LTPRN'][f'{e}PrimaryFireFLH.Burst{i}'].split(',')], [round(6.034 * v) for v in (V.PF, s * V.PY, V.PZ)])

    def test_nong_laser_khong_to(self):
        """khoi dau nong khong qua 15% be rong than, loi nong khong qua 10%"""
        import numpy as np
        from test_barrels import points
        q, w = points('usa_t2/uslcrtur.vxl'), khung('uslcr')[1]; r = lambda a, b: np.ptp(q[(q[:, 0] > a) & (q[:, 0] < b)][:, 1]); self.assertLess(r(14, 18) / w, .15); self.assertLess(r(7.2, 8) / w, .105)

    def test_moi_tau_mot_phe(self):
        self.assertEqual((R['USLCR']['Owner'], R['USLCR']['RequiredHouses']), ('Americans', 'Americans')); self.assertEqual((R['LTPRN']['Owner'], R['LTPRN']['RequiredHouses']), ('Confederation', 'Confederation'))
        self.assertEqual(R['SUB']['ForbiddenHouses'], 'Confederation'); self.assertEqual(R['LTPRN']['Prerequisite'], 'NAYARD')

    def test_vai_tro(self):
        """Laser Cruiser khong cham tau ngam, may bay; Piranha danh duoc tau ngam, khong ban len bo"""
        c, p = R['USLCR'], R['LTPRN']; self.assertEqual((c['NavalTargeting'], p['NavalTargeting'], p['LandTargeting'], p['Sensors']), ('0', '5', '1', 'yes')); self.assertEqual(R[R['USLaserCruiserGun']['Projectile']]['AA'], 'no')
        self.assertLess(int(c['Strength']), int(R['DEST']['Strength'])); self.assertLess(int(p['Strength']), int(R['HYD']['Strength'])); self.assertEqual(p['Speed'], '9'); self.assertNotIn('Cloakable', p)

    def test_suc_ban_trong_khung(self):
        self.assertTrue(20 < dps('USLaserCruiserGun') < 28); self.assertTrue(13 < dps('LTPiranhaTorpedo') < 19); f = damage_factor(R, 'USLaserCruiserWH', 'heavy'); self.assertLess(f, .8)
        for w in ('USLaserCruiserGun', 'LTPiranhaTorpedo'): self.assertGreater(dps(w + 'E'), dps(w)); self.assertGreaterEqual(float(R[w + 'E']['Range']), float(R[w]['Range']))

    def test_may_dung(self):
        t = [v for s in AI.values() for v in s.values()]
        for u in ('USLCR', 'LTPRN'): self.assertTrue(any(v.endswith(',' + u) for v in t), u)


if __name__ == '__main__': unittest.main()
