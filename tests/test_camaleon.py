"""Camaleon cua Latin Union: hai che do doi bang phim trien khai. Doi chieu SEAL va Arsonist cua Mental Omega (600 va 1000$, 170 va 140 mau, AK so voi MP5 62 sat thuong moi giay, bom no sau 540 khung hinh)."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from ttk_table import damage_factor
import vanilla_grade as G
R, A, AI, DEV = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini', 'aimod.ini', 'dev/test.ini')); U, X, D = R['LTCML'], R['LTCMLX'], R['LTCMLD']; LT = os.path.join(ROOT, 'assets', 'latin')
dps = lambda w, a: float(R[w]['Damage']) / float(R[w]['ROF']) * 15 * damage_factor(R, R[w]['Warhead'], a); wh = lambda w: R[R[w]['Warhead']]


class Camaleon(unittest.TestCase):
    def test_one_unit_in_the_sidebar(self):
        self.assertEqual((U['Prerequisite'], U['RequiredHouses'], U['TechLevel'], U['Cost']), ('NAHAND,SVCOMM,NARADR', 'Confederation', '6', '800'))
        for t in (X, D):
            self.assertEqual((t['TechLevel'], t['GroupAs'], t['UIName']), ('-1', 'LTCML', U['UIName']))
            for k in ('Strength', 'Armor', 'Cost', 'Speed', 'Sight', 'Locomotor', 'Trainable', 'VeteranAbilities', 'EliteAbilities'): self.assertEqual(t[k], U[k], k)
        for u in ('LTCML', 'LTCMLX', 'LTCMLD'): self.assertIn(u, R['InfantryTypes'].values()); self.assertNotIn('Convert.Deploy', R[u], 'Ares chi ap dung Convert.Deploy cho xe')

    def test_deploy_switches_and_never_loops(self):
        for t in (U, D): self.assertEqual((t['Deployer'], t['DeployFire'], t['DeployFireWeapon']), ('yes', 'yes', '1'))
        self.assertNotIn('Deployer', X, 'qua mot loai khong trien khai duoc thi Phobos moi cho dung day'); self.assertEqual(U['Secondary'], 'LTCamoMask'); self.assertEqual(D['Secondary'], 'LTCamoBomb'); self.assertEqual(R['LTCamoMask']['AreaFire'], 'yes'); self.assertNotIn('AreaFire', R['LTCamoBomb'])
        self.assertGreater(int(U['UndeployDelay']), max(int(R[w]['ROF']) for w in ('LTCamoAK', 'LTCamoAKE', 'LTCamoMask', 'LTCamoBomb')), 'chua nap xong ma da dung day thi khong doi duoc'); self.assertEqual((D['UndeployDelay'], D['ImmuneToRadiation']), ('-1', 'yes'))
        on, off = R[R['LTCamoMask']['FeedbackWeapon']], R[R['LTCamoBomb']['FeedbackWeapon']]; c = lambda w: (R[w]['Convert.From'], R[w]['Convert.To'], R[w]['Convert.AffectedHouses'], R[w]['EffectsRequireVerses'], R[w]['CellSpread'])
        self.assertEqual([c(on['Warhead']), c(on['ExtraWarheads']), c(off['Warhead'])], [(a, b, 'owner', 'no', '0') for a, b in (('LTCML', 'LTCMLX'), ('LTCMLX', 'LTCMLD'), ('LTCMLD', 'LTCML'))])
        for w in (R['LTCamoMask'], on, off): self.assertEqual(set(R[w['Warhead']]['Verses'].split(',')), {'0%'}); self.assertEqual(w['FireInTransport'], 'no')

    def test_rifle_is_for_infantry(self):
        self.assertTrue(30 < dps('LTCamoAK', 'flak') < 45); self.assertLess(dps('LTCamoAK', 'light'), 9); self.assertLess(dps('LTCamoAK', 'concrete'), 3); self.assertGreater(dps('LTCamoAKE', 'flak'), dps('LTCamoAK', 'flak'))

    def test_disguise_and_fire_bomb(self):
        self.assertEqual((D['Primary'], D['CanDisguise'], D['PermaDisguise'], D['CanPassiveAquire']), ('MakeupKit', 'yes', 'yes', 'no')); self.assertNotIn('CanDisguise', U); b = R['LTCamoBomb']
        v = wh('LTCamoBomb')['Verses'].split(','); self.assertEqual((wh('LTCamoBomb')['IvanBomb'], v[:6], v[6:9]), ('yes', ['0%'] * 6, ['1%'] * 3)); self.assertEqual((b['IvanBomb.Delay'], b['IvanBomb.Detachable'], b['Range'], b['FireOnce']), ('540', 'yes', '1.83', 'yes'))
        m, f = A[R[b['IvanBomb.Warhead']]['AnimList']], A[R['LTCamoSeedWH']['AnimList']]; self.assertEqual((m['Weapon'], f['Weapon']), ('LTCamoBlaze', 'LTCamoBurn'))
        for x in (m, f): self.assertEqual((x['Damage'], x['Damage.ApplyOncePerLoop']), ('1', 'yes'))
        tot = lambda a: sum(float(R[w]['Damage']) * damage_factor(R, R[w]['Warhead'], a) * n for w, n in (('LTCamoBlaze', 1), ('LTCamoBurn', int(f['LoopCount'])))); self.assertAlmostEqual(tot('wood'), 650); self.assertTrue(500 <= tot('concrete') < 750, 'mot qua khong duoc xoa so Construction Yard'); self.assertLess(tot('defense'), 450)
        for w in ('LTCML', 'LTCMLX', 'LTCMLD'): self.assertIn(w, R['InfantryTypes'].values())
        for k in ('LTCMX', 'LTCMF'): self.assertIn(k, R['Animations'].values())

    def test_art(self):
        q = A[A['LTCML']['Sequence']]; self.assertEqual(A['LTCMLD']['Sequence'], A['LTCML']['Sequence']); last = max(int(a) + int(n) * (8 if k in ('Walk', 'FireUp', 'Crawl', 'FireProne', 'Panic') and int(c) else 1) if k not in ('Walk', 'Crawl', 'Panic') else int(a) + int(c) * 8 for k, v in q.items() for a, n, c in [v.split(',')[:3]]); self.assertLessEqual(last, 221)
        self.assertGreater(int(q['Deploy'].split(',')[1]), int(A['LTCML']['FireUp']), 'nhip ban phai nam trong dong tac quy')
        for n in ('ltcml', 'ltcmld'):
            f = G.load(os.path.join(LT, n + '.shp')); self.assertEqual(len(f), 442); self.assertTrue(all(x.any() for x in f[:221])); self.assertFalse(any(x.any() for x in f[221:]))
            for i in range(8): self.assertGreater(((f[i] >= 16) & (f[i] < 32)).sum(), 18, ('mau phe', n, i))
            for x in f[:221]: self.assertFalse(x[0].any() or x[-1].any(), 'cham mep khung')
        self.assertGreater(int((G.load(os.path.join(LT, 'ltcml.shp'))[5] != G.load(os.path.join(LT, 'ltcmld.shp'))[5]).sum()), 80, 'hai che do phai nhin khac nhau')
        for k in ('CameoPCX', 'AltCameoPCX'): self.assertTrue(os.path.exists(os.path.join(LT, A['LTCML'][k])))

    def test_computer_uses_it(self):
        v = AI['AITriggerTypes']['0F71A00D-G'].split(','); self.assertEqual((len(v), v[2], v[5]), (18, 'Confederation', 'NARADR')); self.assertIn(v[1], AI['TeamTypes'].values()); f = AI[v[1]]['TaskForce']; self.assertIn(f, AI['TaskForces'].values()); self.assertEqual(AI[f]['0'], '2,LTCML')
        self.assertIn('LTCML', DEV['SVTestArmySW']['Deliver.Types'].split(','))


if __name__ == '__main__': unittest.main()
