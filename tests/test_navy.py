"""Hai quan Dong Minh ban 132: khu truc ham, tau san bay, tau do bo."""
import os, re, struct, sys, unittest
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(G, 'tools'))


def doc(ten):
    r, s = {}, None
    for d in open(os.path.join(G, 'mod', ten), encoding='utf-8'):
        d = d.split(';')[0].strip()
        if d.startswith('['): s = r.setdefault(d[1:d.index(']')], {})
        elif '=' in d and s is not None: k, v = d.split('=', 1); s[k.strip()] = v.strip()
    return r


R, A = doc('rulesmod.ini'), doc('artmod.ini')
VXL = 'aldes aldeswo aldestur allct allcttur alcvn alcvnwo alasw alhrn alags'.split()


def tep(ten):
    with open(os.path.join(G, 'assets', 'allied', ten), 'rb') as f: return f.read()


def khung(ten):
    """kich thuoc that (don vi) cua khoi trong tep vxl"""
    b = tep(ten + '.vxl'); n, = struct.unpack_from('<I', b, 20); body, = struct.unpack_from('<I', b, 28); t = 802 + 28 * n + body
    x0, y0, z0, x1, y1, z1 = struct.unpack_from('<6f', b, t + 64); return x1 - x0, y1 - y0, z1 - z0


class HaiQuan(unittest.TestCase):
    def test_du_tep(self):
        for t in VXL:
            for d in ('vxl', 'hva'): self.assertTrue(os.path.exists(os.path.join(G, 'assets', 'allied', f'{t}.{d}')), t)
        for u, t in (('DEST', 'aldes'), ('CARRIER', 'alcvn'), ('LCRF', 'allct'), ('AEGIS', 'alags')):
            self.assertEqual(R[u]['Image'].lower(), t); a = A[t.upper()]; self.assertEqual(a['Voxel'], 'yes')
            for k in ('CameoPCX', 'AltCameoPCX'):
                b = tep(a[k]); w = struct.unpack_from('<4H', b, 4); self.assertEqual((w[2] - w[0] + 1, w[3] - w[1] + 1), (60, 48))

    def test_san_trong_khi_may_bay_da_bay(self):
        for u in ('DEST', 'CARRIER'): self.assertEqual(R[u]['NoSpawnAlt'], 'yes'); self.assertIn(R[u]['Image'] + 'WO', A)
        self.assertEqual(R['ASW']['Image'], 'ALASW'); self.assertEqual(R['HORNET']['Image'], 'ALHRN')

    def test_khong_doi_cach_di_chuyen(self):
        """goi goc ghi locomotor cua may bay: tau se bay"""
        for u in ('DEST', 'CARRIER', 'LCRF'): self.assertNotIn('4A582746', R[u].get('Locomotor', '').upper())

    def test_tau_san_bay_tu_ve_gan(self):
        c = R['CARRIER']; self.assertEqual(c['CanPassiveAquire'], 'yes'); self.assertNotIn('CanPassiveAquire.Guard', c)
        self.assertLessEqual(float(c['GuardRange']), 7, 'xa hon thi Hornet tu bay di')
        self.assertEqual(c['Secondary'], 'ALCarrierCIWS'); self.assertEqual(c['Interceptor.Weapon'], '1')
        p = R[R['ALCarrierCIWS']['Projectile']]; self.assertEqual((p['AA'], p['AG']), ('yes', 'no'))

    def test_ten_lua_tau_do_bo_chi_ban_may_bay(self):
        p = R[R['ALTransMissile']['Projectile']]; self.assertEqual((p['AA'], p['AG']), ('yes', 'no'))
        self.assertGreater(float(R['LCRF']['Passengers']), 12)

    def test_phao_khu_truc_o_muc_mo(self):
        w = R['ALDesCannon']; self.assertLess(float(w['Damage']) * int(w['Burst']) / float(w['ROF']), 1.35, 'moc MO 90/75 = 1.2')

    def test_co_tau(self):
        """dai hon ban goc, khong qua co MO 15%"""
        for t, a, b in (('aldes', 100, 129), ('alcvn', 143, 171), ('allct', 62, 116)): self.assertTrue(a <= khung(t)[0] <= b, (t, khung(t)))

    def test_duong_bang_ho_ra_bien(self):
        """truoc dau duong bang cheo khong con san, khong ai dau, khong be sung: may bay ha hut bay thang ra duoc"""
        import numpy as np, make_allied_navy as N
        for may in (0, 1):
            C, (f, y), _ = N.carrier(may); f, y = np.broadcast_arrays(f[:, :, 0], y[:, :, 0]); z = N.grid(75, 76, 33, 0, 55)[2]; z = np.broadcast_to(z, C.shape)
            d = y - (-4 + (f + 73) * .24); cao = np.where(C > 0, z, -1).max(2)
            self.assertLess(cao[(abs(d) < 6) & (f > 33)].max(), N.ZS - 2, 'con vat chan truoc duong bang')
            self.assertLess(cao[(abs(d) < 7) & (f > -71) & (f < 26)].max(), N.ZS + .5, 'co vat tren duong bang')
            self.assertGreater(cao[(abs(d) < 7) & (f > -71) & (f < 26)].min(), N.ZS - 1.5, 'duong bang thung')

    def test_nong_phao_nam_tren_thap(self):
        for a, x in (('ALDES', 33), ('ALLCT', -15)): self.assertEqual(int(A[a]['TurretOffset']), round(6.034 * x))


if __name__ == '__main__': unittest.main()
