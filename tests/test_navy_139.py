"""Ban 139: Molniya, Akula (Russia), Prism Vessel (European Coalition), Cryo Shark (Pacific Coalition)."""
import os, struct, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy import G
from ttk_table import damage_factor
from veterancy_table import load
R, A, AI = (load(os.path.join(G, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini'))
TEP = {'svmln': 'soviet', 'svmlntur': 'soviet', 'svakl': 'soviet', 'svakm': 'soviet', 'euprv': 'allied', 'euprvtur': 'allied', 'pacsh': 'pacific'}
EU = 'Germans,French,British'; TAU = {'SVMLN': ('soviet', 'Russians'), 'SVAKL': ('soviet', 'Russians'), 'EUPRV': ('allied', EU), 'PACSH': ('pacific', 'Alliance')}


def tep(ten, d):
    with open(os.path.join(G, 'assets', d, ten), 'rb') as f: return f.read()


def khung(t):
    b = tep(t + '.vxl', TEP[t]); n, = struct.unpack_from('<I', b, 20); body, = struct.unpack_from('<I', b, 28); k = struct.unpack_from('<6f', b, 802 + 28 * n + body + 64); return [k[i + 3] - k[i] for i in range(3)]


def dps(w): return float(R[w]['Damage']) * int(R[w].get('Burst', 1)) / float(R[w]['ROF']) * 15


class Ban139(unittest.TestCase):
    def test_du_tep_va_dang_ky(self):
        for u, (d, h) in TAU.items():
            self.assertIn(u, R['VehicleTypes'].values()); a = A[R[u]['Image']]; self.assertEqual((R[u]['Owner'], R[u]['RequiredHouses']), (h, h))
            for k in ('CameoPCX', 'AltCameoPCX'): w = struct.unpack_from('<4H', tep(a[k], d), 4); self.assertEqual((w[2] - w[0] + 1, w[3] - w[1] + 1), (60, 48))
            for k in ('Primary', 'ElitePrimary', 'Secondary', 'EliteSecondary'):
                if k in R[u]: self.assertIn(R[u][k], R['WeaponTypes'].values())
        for t, d in TEP.items(): self.assertTrue(tep(t + '.hva', d))

    def test_co_theo_mo(self):
        """Akula 133 x 46, Siren 96, Angelshark 92 x 48; Molniya nam giua khu truc (116) va Kuznetsov (149)"""
        a, b, c, d = (khung(n) for n in ('svmln', 'svakl', 'euprv', 'pacsh')); self.assertTrue(120 < a[0] < 145 and 26 < a[1] < 38, a); self.assertTrue(125 < b[0] < 142 and 40 < b[1] < 52, b)
        self.assertTrue(88 < c[0] < 104 and 54 < c[1] < 68, c); self.assertTrue(95 < d[0] < 112 and d[1] < 48, d)

    def test_diem_ban_khop_model(self):
        import make_faction_navy as N
        g = lambda u, k: [int(v) for v in A[u][k].split(',')]
        for e in ('', 'Elite'):
            for u, k, n in (('SVMLN', 'Primary', 'svmln phao'), ('SVAKL', 'Primary', 'svakl loi'), ('PACSH', 'Secondary', 'pacsh loi'), ('PACSH', 'Primary', 'pacsh coi')):
                x, y, z = N.F(N.FL[n]); self.assertEqual(g(u, f'{e}{k}FireFLH.Burst0'), [x, y, z]); self.assertEqual(g(u, f'{e}{k}FireFLH.Burst1'), [x, -y, z])
            self.assertEqual(g('EUPRV', e + 'PrimaryFireFLH'), N.F(N.FL['euprv'])); x, y, z = g('SVAKL', e + 'SecondaryFireFLH'); self.assertTrue(6.034 * N.AH[0] < x < 6.034 * N.AH[-1])
        self.assertEqual((int(A['SVMLN']['TurretOffset']), int(A['EUPRV']['TurretOffset'])), (round(6.034 * N.TM), round(6.034 * N.TP)))

    def test_nong_tesla_khong_to(self):
        """moi nong Tesla khong qua 16% be rong than (mau ve hai nong cuon day)"""
        import numpy as np
        from test_barrels import points
        q = points('soviet/svmlntur.vxl'); r = q[(q[:, 0] > 10) & (q[:, 1] > 0)]; self.assertLess(np.ptp(r[:, 1]) / khung('svmln')[1], .165)

    def test_vai_tro(self):
        t = lambda u: (R[u]['NavalTargeting'], R[u]['LandTargeting']); self.assertEqual([t(u) for u in TAU], [('0', '0'), ('7', '2'), ('0', '0'), ('1', '0')])
        for k in ('Underwater', 'Cloakable', 'Sensors'): self.assertEqual(R['SVAKL'][k], 'yes')
        for u in ('SVMLN', 'EUPRV', 'PACSH'): self.assertNotIn('Cloakable', R[u])
        self.assertGreater(float(R['EUPrismVesselBeam']['Range']), 8); self.assertLess(float(R['SVMolniyaTesla']['Range']), 8)                 # khu truc tam 8
        for g in ('ship', 'frigate', 'boat'): self.assertEqual(R['PACryoMortarWH']['Versus.' + g], '0%')                                             # gap tau thi game chuyen sang ngu loi
        self.assertEqual(R['PACryoTorpedo']['ExtraWarheads'], 'PAChillWH'); self.assertEqual(R['PACryoMortar']['ExtraWarheads'], 'PAChillShellWH')

    def test_akula_khong_lan_dreadnought(self):
        """dat hon, yeu mau hon, tam ngan hon, ten lua yeu hon va de ban ha hon Dreadnought"""
        a, d, m = R['SVAKL'], R['DRED'], R['SVAKMS']; self.assertGreater(int(a['Cost']), 2000); self.assertLess(int(a['Strength']), 1100); self.assertLess(float(R['SVAkulaLauncher']['Range']), 25)
        self.assertEqual(a['Spawns'], 'SVAKMS'); self.assertIn('SVAKMS', R['AircraftTypes'].values()); self.assertEqual((m['Missile.Custom'], m['Spawned'], m['MissileSpawn']), ('yes', 'yes', 'yes'))
        self.assertLess(int(m['Missile.Damage']), 300); self.assertLess(int(m['Missile.EliteDamage']), 400); self.assertLess(int(m['Strength']), int(R['DMISL']['Strength']))
        for k in ('Missile.Warhead', 'Missile.EliteWarhead'): self.assertIn(m[k], R)

    def test_suc_ban_trong_khung(self):
        for w, a, b in (('SVMolniyaTesla', 18, 30), ('SVAkulaTorpedo', 14, 22), ('EUPrismVesselBeam', 15, 23), ('PACryoTorpedo', 14, 20), ('PACryoMortar', 13, 20)):
            self.assertTrue(a < dps(w) < b, (w, dps(w))); self.assertGreater(dps(w + 'E'), dps(w)); self.assertGreaterEqual(float(R[w + 'E']['Range']), float(R[w]['Range']))
        self.assertLess(damage_factor(R, 'EUPrismVesselWH', 'heavy'), .7); self.assertLess(damage_factor(R, 'PACryoMortarWH', 'heavy'), .7)

    def test_may_dung(self):
        t = [v for s in AI.values() for v in s.values()]
        for u in TAU: self.assertTrue(any(v.endswith(',' + u) for v in t), u)
        for k, v in AI['AITriggerTypes'].items():
            f = v.split(',')
            if 'Molniya' in f[0] or 'Akula' in f[0]: self.assertEqual((f[2], f[12]), ('Russians', '2'))


if __name__ == '__main__': unittest.main()
