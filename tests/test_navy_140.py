"""Ban 140: Tuman (Lien Xo dung chung), Voevoda (Eastern Bastion) va thuy loi."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import struct
from test_navy_139 import A, AI, G, R, TEP, dps, khung, tep
from ttk_table import damage_factor
TEP.update(svtmn='soviet', svtmntur='soviet', svnmn='soviet', ebvvd='ebloc', ebvvdtur='ebloc')
LX = 'Russians,Confederation,Africans,Arabs'; TAU = {'SVTMN': ('soviet', LX), 'EBVVD': ('ebloc', 'Africans,Arabs')}


class Ban140(unittest.TestCase):
    def test_du_tep_va_dang_ky(self):
        for u, (d, h) in TAU.items():
            self.assertIn(u, R['VehicleTypes'].values()); a = A[R[u]['Image']]; self.assertEqual((R[u]['Owner'], R[u]['RequiredHouses'], R[u]['Prerequisite']), (h, h, 'NAYARD,RADAR'))
            for k in ('CameoPCX', 'AltCameoPCX'): w = struct.unpack_from('<4H', tep(a[k], d), 4); self.assertEqual((w[2] - w[0] + 1, w[3] - w[1] + 1), (60, 48))
            for k in ('Primary', 'ElitePrimary', 'Secondary', 'EliteSecondary'):
                if k in R[u]: self.assertIn(R[u][k], R['WeaponTypes'].values()); self.assertIn(R[R[u][k]]['Warhead'], R['Warheads'].values())
        for t in ('svtmn', 'svtmntur', 'svnmn', 'ebvvd', 'ebvvdtur'): self.assertTrue(tep(t + '.hva', TEP[t]))

    def test_co_theo_mo(self):
        """Seawolf cua Mental Omega 74 x 55, khu truc 116 dai, tau chien 194"""
        a, b = khung('svtmn'), khung('ebvvd'); self.assertTrue(80 < a[0] < 100 and 34 < a[1] < 50, a); self.assertTrue(116 < b[0] < 140 and 22 < b[1] < 37, b)

    def test_diem_ban_khop_model(self):
        import make_faction_navy as N
        g = lambda u, k: [int(v) for v in A[u][k].split(',')]
        for e in ('', 'Elite'):
            self.assertEqual(g('SVTMN', e + 'PrimaryFireFLH'), N.F(N.FL['svtmn'])); self.assertEqual(g('SVTMN', e + 'SecondaryFireFLH'), N.F(N.FL['svtmn min']))
            x, y, z = N.F(N.FL['ebvvd phao']); self.assertEqual(g('EBVVD', e + 'PrimaryFireFLH.Burst0'), [x, y, z]); self.assertEqual(g('EBVVD', e + 'PrimaryFireFLH.Burst1'), [x, -y, z])
        self.assertEqual((int(A['SVTMN']['TurretOffset']), int(A['EBVVD']['TurretOffset'])), (round(6.034 * N.TK), round(6.034 * N.TV)))

    def test_khoi_khong_gay_sat_thuong(self):
        for w in ('SVTumanSmoke', 'SVTumanSmokeE'): self.assertEqual(R[w]['Damage'], '0')
        h = R['SVTumanSmokeWH']; self.assertEqual((h['CreateAnimsOnZeroDamage'], h['AffectsAllies'], h['AffectsOwner']), ('yes', 'no', 'no')); a = R[h['AttachEffect.AttachTypes']]
        self.assertTrue(.5 < float(a['FirepowerMultiplier']) < .8); self.assertEqual(a['Cumulative'], 'no'); self.assertNotIn('Tint.Color', a)
        v = [float(x.strip('%')) for x in h['Verses'].split(',')]; self.assertGreater(min(v[:6]), 2)                                            # tu 2% tro xuong tau khong tu ban
        self.assertGreaterEqual(int(a['Duration']), int(R['SVTumanSmoke']['ROF']))

    def test_khoi_nho_hon_tau(self):
        from test_latin_powers import shp
        q = shp(os.path.join(G, 'assets', 'soviet', 'svsmk.shp')); self.assertEqual(len(q), int(A['SVSMK']['End']) + 1); self.assertLess(max((f > 0).sum() for f in q), 1800)

    def test_thuy_loi(self):
        m, w, h, d = R['SVNMN'], R['SVNMineBlast'], R['SVNMineWH'], R['SVTumanMine']
        self.assertEqual((R['SVTMN']['Secondary'], d['CanTarget'], d['FireOnce']), ('SVTumanMine', 'water,empty', 'yes')); self.assertNotIn('DeployFire', R['SVTMN'])          # tau cho linh: engine bo qua DeployFire
        self.assertEqual(int(R['SVTumanMineWH']['TransactMoney']), -int(m['Cost'])); self.assertEqual(A[R['SVTumanMineWH']['AnimList']]['CreateUnit'], 'SVNMN'); self.assertEqual(A['SVMNDR']['CreateUnit.Owner'], 'Invoker')
        for k in ('Cloakable', 'Underwater', 'TypeImmune'): self.assertEqual(m[k], 'yes')
        self.assertEqual((m['TechLevel'], m['Speed'], w['Suicide'], h.get('AffectsAllies')), ('-1', '0', 'yes', None)); self.assertGreater(int(m['AutoDeath.AfterDelay']), 900)
        for g in ('ship', 'frigate'): self.assertLess(int(w['Damage']) * damage_factor(R, 'SVNMineWH', g), int(R['HYD'].get('Strength', 450)))                              # mot qua khong ha duoc tau chien nguyen mau

    def test_len_bo_don_linh(self):
        """bai cat cam linh (Foot=0%): tau cho linh phai luot duoc len bo nhu Zubr cua Mental Omega"""
        t = R['SVTMN']; self.assertEqual((t['SpeedType'], t['MovementZone'], t['Passengers'], t['SizeLimit']), ('Hover', 'AmphibiousDestroyer', '5', '1')); self.assertTrue(t['Locomotor'].startswith('{4A582742'))

    def test_voevoda(self):
        self.assertTrue(17 < dps('EBVoevodaGun') < 23); self.assertGreater(dps('EBVoevodaGunE'), dps('EBVoevodaGun')); self.assertGreater(int(R['EBVoevodaGun']['RadLevel']), 0); self.assertEqual(R['EBVoevodaGun']['RadType'], 'SVFalloutRad')
        self.assertEqual((R['EBVVD']['NavalTargeting'], R['EBVVD']['ImmuneToRadiation']), ('0', 'yes')); self.assertLess(int(R['EBVVD']['Strength']), 680 + 1)

    def test_may_dung(self):
        t = [v for s in AI.values() for v in s.values()]
        for u in TAU: self.assertTrue(any(v.endswith(',' + u) for v in t), u)
        self.assertEqual({v.split(',')[2] for v in AI['AITriggerTypes'].values() if 'Voevoda' in v}, {'Africans', 'Arabs'})


if __name__ == '__main__': unittest.main()
