"""Ban 147: bo Spy Satellite va Service Depot, Grand Cannon cho ca ba phe Dong Minh. Moc Mental Omega: MCV can xuong xe + radar, NADPT TechLevel=-1."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy_139 import R
BO = ('GASPYSAT', 'GADEPT', 'NADEPT')


class Ban147(unittest.TestCase):
    def test_da_bo(self):
        for b in BO: self.assertEqual(R[b]['TechLevel'], '-1', b)

    def test_khong_con_gi_can_nha_da_bo(self):
        """MCV cua game goc can Service Depot: bo nha ma quen sua thi khong ai mua duoc MCV"""
        for u, p in (('AMCV', 'GAWEAP,RADAR'), ('SMCV', 'NAWEAP,RADAR')): self.assertEqual(R[u]['Prerequisite'], p)
        for u, r in R.items():
            for k in ('Prerequisite', 'PrerequisiteOverride', 'SW.AuxBuildings'): self.assertFalse(set(r.get(k, '').split(',')) & set(BO), (u, k))

    def test_grand_cannon(self):
        r = R['GTGCAN']; self.assertEqual(set(r['RequiredHouses'].split(',')), {'Americans', 'Alliance', 'Germans', 'French', 'British'}); self.assertNotIn('ForbiddenHouses', r); self.assertNotIn('BuildLimit', r)

        self.assertEqual((r['Prerequisite'], r['TechLevel'], r['Cost'], r['Power'], r['Strength']), ('GACNST,GATECH', '9', '1800', '-150', '1650'))                 # ban 150: moc Mental Omega
        w = R['GrandCannonWeapon']; self.assertEqual((w['Damage'], w['ROF'], w['Range'], w['MinimumRange']), ('145', '140', '14', '4')); self.assertEqual(R['GrandCannonWH']['Verses'], '35%,35%,30%,110%,105%,60%,15%,15%,15%,60%,100%')


if __name__ == '__main__': unittest.main()
