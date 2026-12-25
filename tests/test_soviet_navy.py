"""Hai quan Lien Xo ban 135: tau ngam, Sea Scorpion, Dreadnought, tau dem khi."""
import os, struct, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy import A, G, R
SV = os.path.join(G, 'assets', 'soviet')
TAU = {'SUB': 'SVSUB', 'HYD': 'SVHYD', 'DRED': 'SVDRD', 'SAPC': 'SVTRS'}


def tep(ten):
    with open(os.path.join(SV, ten), 'rb') as f: return f.read()


def khung(ten):
    b = tep(ten + '.vxl'); n, = struct.unpack_from('<I', b, 20); body, = struct.unpack_from('<I', b, 28); return struct.unpack_from('<6f', b, 802 + 28 * n + body + 64)


class HaiQuanLienXo(unittest.TestCase):
    def test_du_tep(self):
        for t in 'svsub svhyd svhydtur svdrd svdrdwo svdms svtrs'.split():
            for d in ('vxl', 'hva'): self.assertTrue(os.path.exists(os.path.join(SV, f'{t}.{d}')), t)
        for u, t in TAU.items():
            self.assertEqual(R[u]['Image'], t); self.assertEqual(A[t]['Voxel'], 'yes')
            for k in ('CameoPCX', 'AltCameoPCX'): w = struct.unpack_from('<4H', tep(A[t][k]), 4); self.assertEqual((w[2] - w[0] + 1, w[3] - w[1] + 1), (60, 48))

    def test_co_tau_theo_mo(self):
        """dai hon ban goc, khong qua co MO 15%"""
        for t, a, b in (('svsub', 80, 110), ('svhyd', 58, 85), ('svdrd', 149, 171), ('svtrs', 76, 125)): k = khung(t); self.assertTrue(a <= k[3] - k[0] <= b, (t, k))

    def test_ten_lua_khop_gia_phong(self):
        import make_soviet_navy as N
        a = A['SVDRD']['PrimaryFireFLH']; self.assertEqual([int(v) for v in a.split(',')], [round(6.034 * v) for v in (N.MF + N.DOI, N.MY, N.MZ)])
        self.assertEqual(R['DMISL']['Image'], 'SVDMS'); k = khung('svdms'); self.assertGreater(k[3], 46, 'mat than ten lua'); self.assertGreater(k[0], -4, 'goc toa do phai o duoi')
        self.assertAlmostEqual(float(R['General']['DMislPitchInitial']) * 1.5708, N.MG, delta=.01)
        self.assertIn('SVDRDWO', A)

    def test_gia_trong_khi_da_phong(self):
        import numpy as np, make_soviet_navy as N
        a, b = N.chien_ham(1)[0], N.chien_ham(0)[0]; self.assertGreater(((a > 0) & (b == 0)).sum(), 5000); self.assertEqual(((b > 0) & (a == 0)).sum(), 0)

    def test_nong_phao_flak_du_dai(self):
        k = khung('svhydtur'); self.assertGreater(k[3], 19); self.assertEqual(R['HYD']['Turret'], 'yes'); self.assertEqual(int(A['SVHYD']['TurretOffset']), round(6.034 * -8))

    def test_ten_lua_theo_mo(self):
        """150 mau, dung dung roi phong, no that tren tau (Conventional=yes thi chi toe nuoc)"""
        self.assertEqual(R['DMISL']['Strength'], '150'); g = R['General']; self.assertEqual((g['DMislPitchFinal'], g['DMislTurnRate'], g['DMislAltitude']), ('1', '0.16', '1400'))
        for w, a in (('DMISLWH', 'SVDMH'), ('DMISLEWH', 'SVDME')): self.assertEqual(R[w]['Conventional'], 'no'); self.assertEqual(R[w]['AnimList'], a); self.assertTrue(os.path.exists(os.path.join(SV, a.lower() + '.shp')))

    def test_chi_so_giu_nguyen(self):
        """ban nay chi doi hinh"""
        self.assertEqual([R[u]['Strength'] for u in TAU], ['700', '450', '1100', '900'])


if __name__ == '__main__': unittest.main()
