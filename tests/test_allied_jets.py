"""Ban 137: Intruder, Black Eagle (ten lua Cryo) va Aegis Cruiser co hinh rieng, co theo Mental Omega."""
import os, struct, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy import A, G, R, khung


def cao(d, ten):
    b = open(os.path.join(G, 'assets', d, ten + '.vxl'), 'rb').read(); n, = struct.unpack_from('<I', b, 20); body, = struct.unpack_from('<I', b, 28); x = struct.unpack_from('<6f', b, 802 + 28 * n + body + 64); return tuple(x[i + 3] - x[i] for i in range(3))


class MayBay(unittest.TestCase):
    def test_hinh_va_cameo(self):
        for u, i, d in (('ORCA', 'EUITR', 'allied'), ('BEAG', 'PABEG', 'pacific'), ('AEGIS', 'ALAGS', 'allied')):
            self.assertEqual(R[u]['Image'], i); a = A[i]; self.assertEqual((a['Voxel'], a['Remapable']), ('yes', 'yes'))
            for f in (i.lower() + '.vxl', i.lower() + '.hva', a['CameoPCX'], a['AltCameoPCX']): self.assertTrue(os.path.isfile(os.path.join(G, 'assets', d, f)), f)

    def test_co_theo_mental_omega(self):
        """dai, rong lech khong qua 15% so voi moc do duoc"""
        for d, n, moc in (('allied', 'euitr', (79, 52)), ('pacific', 'pabeg', (81, 73)), ('allied', 'alags', (117, 32)), ('allied', 'alasw', (45, 58)), ('soviet', 'svhyd', (74, 55))):
            for x, m in zip(cao(d, n), moc): self.assertTrue(.85 < x / m < 1.21, (n, x, m))

    def test_ten_lua_cryo(self):
        for w, tong in (('Maverick2', 200), ('Maverick2E', 300)):
            v = R[w]; self.assertEqual(int(v['Damage']) * int(v['Strafing.Shots']), tong); self.assertEqual((v['Strafing'], v['Strafing.SimulateBurst'], v['ExtraWarheads'], v['ExtraWarheads.DamageOverrides']), ('yes', 'yes', 'PAChillWH', '0'))
            p = R[v['Projectile']]; self.assertEqual((p['Image'], p['AA'], p['AG'], p['Interceptable']), ('PACRM', 'no', 'yes', 'yes'))
        self.assertEqual(R['PACryoMissileWH']['Verses'], R['ORCAAP']['Verses']); self.assertEqual(R['PACryoMissileWH']['InfDeathAnim'], 'PAFRZ'); self.assertEqual(R['PAChillAE']['Cumulative'], 'no')
        f = [A['PABEG'][f'PrimaryFireFLH.Burst{i}'].split(',') for i in (0, 1)]; self.assertEqual((f[0][0], int(f[0][1]), f[0][2]), (f[1][0], -int(f[1][1]), f[1][2]))
        for n in ('pacrm.vxl', 'pacrm.hva', 'pacmb.shp'): self.assertTrue(os.path.isfile(os.path.join(G, 'assets', 'pacific', n)))
        self.assertEqual(struct.unpack('<4H', open(os.path.join(G, 'assets', 'pacific', 'pacmb.shp'), 'rb').read(8))[3], int(A['PACMB']['End']) + 1)

    def test_aegis_ban_du_bon_hop(self):
        for w, p in (('Medusa', 'PrimaryFireFLH'), ('MedusaE', 'ElitePrimaryFireFLH')):
            self.assertEqual(R[w]['Burst'], '4'); q = {tuple(int(v) > 80 if i == 0 else int(v) > 0 for i, v in enumerate(A['ALAGS'][f'{p}.Burst{k}'].split(',')[:2])) for k in range(4)}; self.assertEqual(len(q), 4)


if __name__ == '__main__': unittest.main()
