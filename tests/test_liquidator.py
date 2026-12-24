"""Desolator dung chung cho Nga va Latin Union; Liquidator la ban nang cap chi Eastern Bastion co (docs/SOVIET.md)."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
import vanilla_grade as G
from veterancy_table import load
R, A, SND, AI, DEV = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'soundmod.ini', 'aimod.ini', 'dev/test.ini')); SV = os.path.join(ROOT, 'assets', 'soviet')
D, L = R['DESO'], R['SVLIQ']; dps = lambda w: float(w['Damage']) / float(w['ROF']); S = lambda x: set(x.split(','))


class Liquidator(unittest.TestCase):
    def test_every_soviet_house_has_exactly_one(self):
        d, l = S(D['RequiredHouses']), S(L['RequiredHouses']); self.assertEqual((d, l), ({'Russians', 'Confederation'}, {'Africans', 'Arabs'})); self.assertEqual(S(L['Owner']), d | l); self.assertEqual((D['Prerequisite'], L['Prerequisite']), ('NAHAND,SVLAB', 'NAHAND,EBNHRT')); self.assertIn('SVLIQ', R['InfantryTypes'].values())

    def test_better_but_dearer(self):
        for k in ('Cost', 'Strength'): self.assertTrue(1.2 < int(L[k]) / int(D[k]) < 1.35, k)
        b, e, de = R['SVLiqBeam'], R['SVLiqBeamE'], R['RadBeamWeaponE']; self.assertTrue(1 < dps(b) / (125 / 50) < 1.2); self.assertTrue(1 < dps(e) / (int(de['Damage']) / 50) < 1.25); self.assertGreater(float(b['Range']), 6); self.assertGreater(float(e['Range']), float(de['Range'])); self.assertLess(float(de['Range']), 8)
        self.assertGreater(int(R['SVLiqField']['RadLevel']), int(R['RadEruptionWeapon']['RadLevel'])); self.assertGreater(int(R['SVLiqFieldWH']['CellSpread']), int(R['RadEruptionWarhead']['CellSpread'])); self.assertEqual((L['Crushable'], D['Crushable']), ('no', 'yes')); self.assertNotIn('FIREPOWER', L['EliteAbilities'])

    def test_deploy_uses_the_desolator_logic(self):
        for k in ('IsDesolator', 'IsDesolator.RadDependant', 'ImmuneToRadiation', 'Deployer', 'DeployFire'): self.assertEqual(L[k], 'yes', k)
        for h in ('SVLiqFieldWH', 'RadEruptionWarhead'): self.assertEqual(float(R[h]['CellSpread']) % 1, 0, 'Phobos so khop ban kinh sau khi bo phan le')
        q = {k: list(map(int, A['SVLiqSeq'][k].split(',')[:2])) for k in ('Deploy', 'Deployed', 'DeployedFire', 'Undeploy')}; f = G.load(os.path.join(SV, 'svliq.shp')); self.assertEqual(len(f), 456)
        for k, (a, n) in q.items():
            for i in range(a, a + n): self.assertTrue(f[i].any(), (k, i))
        self.assertGreater((f[q['Deployed'][0]] != f[0]).sum(), 150)

    def test_beam_leaves_a_small_patch(self):
        """vet nhiem xa phai yeu hon vung trien khai nhieu, va tat trong chua day 8 giay"""
        t = R['SVFalloutRad']; self.assertEqual((R['SVLiqBeam']['RadType'], R['SVLiqField']['RadType']), ('SVFalloutRad', 'SVFieldRad')); self.assertLessEqual({'SVFalloutRad', 'SVFieldRad'}, set(R['RadiationTypes'].values())); self.assertNotIn('CellSpread', R['SVLiqWH'])
        n, m, d = int(R['SVLiqBeam']['RadLevel']), int(t['RadDurationMultiple']), int(t['RadLevelDelay']); life = n * m; self.assertLess(life, 240); self.assertGreater(life // d, 1, 'phai co it nhat mot nac giam')
        hurt = sum(int(max(0, n * (1 - (f // d) / (life // d))) * float(t['RadLevelFactor'])) for f in range(16, life, 16)); self.assertTrue(20 < hurt < 60, hurt); self.assertLess(int(t['RadLevelMax']) * float(t['RadLevelFactor']), 15)
        for k in ('SVFalloutRad', 'SVFieldRad'): self.assertEqual(R[k]['RadColor'], '170,255,40')

    def test_registered_and_present(self):
        for w in ('SVLiqBeam', 'SVLiqBeamE', 'SVLiqField'): self.assertIn(w, R['WeaponTypes'].values()); self.assertIn(R[w]['Warhead'], R['Warheads'].values()); self.assertIn(R[w]['Report'], SND)
        for n in ('SVLQH', 'SVLQD'):
            f = G.load(os.path.join(SV, n.lower() + '.shp')); self.assertIn(n, R['Animations'].values()); self.assertEqual(int(A[n]['End']), len(f) - 1); self.assertLess(max(int(x.max()) for x in f), 32); self.assertEqual(A[n]['CustomPalette'], 'svlqfx.pal')
            for x in f: self.assertFalse(x[0].any() or x[-1].any() or x[:, 0].any() or x[:, -1].any(), n)
        self.assertEqual(os.path.getsize(os.path.join(SV, 'svlqfx.pal')), 768); self.assertLessEqual({'DESO', 'SVLIQ'}, S(DEV['SVTestArmySW']['Deliver.Types']))

    def test_computer_teams_only_ask_for_what_the_house_can_train(self):
        T = AI['AITriggerTypes']; self.assertEqual(AI['0EC7C19C-G']['0'], '2,SVLIQ', 'doi goc cua Iraq')
        for t, h, u in (('0F71A005-G', 'Russians', 'DESO'), ('0F71A006-G', 'Confederation', 'DESO'), ('0F71A007-G', 'Africans', 'SVLIQ')):
            v = T[t].split(','); self.assertEqual((len(v), v[2], v[5]), (18, h, {'Russians': 'NATECH', 'Confederation': 'LTWLAB'}.get(h, 'EBNHRT'))); f = AI[v[1]]['TaskForce']; self.assertIn(v[1], AI['TeamTypes'].values()); self.assertIn(f, AI['TaskForces'].values()); self.assertEqual(AI[f]['0'], '2,' + u); self.assertIn(h, S(R[u]['RequiredHouses']))


if __name__ == '__main__': unittest.main()
