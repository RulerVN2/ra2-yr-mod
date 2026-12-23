"""Thunderbird: oanh tac co chuyen pha cong trinh. Tinh lai vet bom tu toc do va do cao de khong ai chinh lech."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); U = R['USTHBD']
HEIGHT, GRAVITY = 1500, 6                                               # FlightLevel, Gravity cua game goc
V = [int(q.rstrip('%')) for q in R['USTBBombWH']['Verses'].split(';')[0].split(',')]
hp = lambda w: int(R[w]['Damage']) * int(R[w]['Strafing.Shots'])


class Thunderbird(unittest.TestCase):
    def test_unlock_and_pad(self):
        self.assertEqual(set(U['Prerequisite'].split(',')), {'RADAR', 'GATECH'}); self.assertEqual(U['RequiredHouses'], 'Americans')
        self.assertIn('USTHBD', R['General']['PadAircraft'].split(';')[0].strip().split(',')); self.assertIn('AMRADR', U['Dock']); self.assertEqual(U['RadarInvisible'], 'yes')

    def test_pure_building_killer(self):
        self.assertGreaterEqual(min(V[6:9]), 1.5 * max(V[:6]))                                       # yeu nhat voi nha van hon manh nhat voi linh, xe
        self.assertGreaterEqual(min(V[:6]), 10)                                                      # nhung van danh duoc moi thu
        run = hp('USTBBomb'); self.assertGreater(run * V[6] / 100, 750)                              # mot may bay ha nha may dien
        self.assertTrue(2 < 1000 / (run * V[8] / 100) < 3)                                           # nha chinh, sieu vu khi: ba may bay

    def test_stick_is_centred_on_target(self):
        step = lambda n: float(n) * 256 / 100; fall = (2 * HEIGHT / GRAVITY)**.5 * step(U['Speed']) / 256
        for w in ('USTBBomb', 'USTBBombE'):
            d = R[w]; self.assertEqual(d['Speed'], U['Speed'], w); span = (int(d['Strafing.Shots']) - 1) * int(d['ROF']) * step(U['Speed']) / 256
            mid = fall + span / 2 - float(d['Range']); self.assertLess(abs(mid), .35, (w, mid)); self.assertLess(span, 3.5, w)
        self.assertNotIn('FASTER', U['VeteranAbilities'] + U['EliteAbilities'])                       # nhanh hon thi vet bom troi khoi muc tieu

    def test_bomb_falls_free(self):
        p = R['USTBBombP']; self.assertEqual((p['ROT'], p['AA'], A[p['Image']]['Voxel']), ('0', 'no', 'yes'))

    def test_files(self):
        for f in ('usthbd.vxl', 'usthbd.hva', 'ustbmb.vxl', 'ustbmb.hva', A['USTHBD']['CameoPCX'], A['USTHBD']['AltCameoPCX']): self.assertTrue(os.path.isfile(os.path.join(ROOT, 'assets', 'usa_t3', f)), f)


if __name__ == '__main__': unittest.main()
