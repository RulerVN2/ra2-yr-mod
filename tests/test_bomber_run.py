"""Bomber Run cua America (docs/SUPPORT_POWERS.md): mot B-52 tha 12 bom thanh vet. Moc Mental Omega: Black Widow 1200$, 7,5 phut, mot may bay."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from ttk_table import damage_factor
from veterancy_table import load
R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); S, P, W = R['USBomberRunSW'], R['USB52'], R['USB52Bombs']; T3 = os.path.join(ROOT, 'assets', 'usa_t3'); f = lambda a: damage_factor(R, W['Warhead'], a)


class BomberRun(unittest.TestCase):
    def test_price_and_place(self):
        self.assertEqual((S['Money.Amount'], S['RechargeTime'], S['SpyPlane.Count']), ('-1200', '7.5', '1')); self.assertEqual((S['SW.RequiredHouses'], S['SW.AuxBuildings']), ('Americans', 'GATECH')); self.assertIn('USBomberRunSW', R['SuperWeaponTypes'].values())
        self.assertEqual([n for n, v in R.items() if 'USBomberRunSW' in ','.join(v.get(k, '') for k in ('SuperWeapon', 'SuperWeapon2', 'SuperWeapons')).split(',')], ['AMRADR'])

    def test_plane_only_comes_with_the_power(self):
        self.assertEqual((S['SpyPlane.Type'], P['TechLevel'], P['Selectable'], P['Landable'], P['Primary']), ('USB52', '-1', 'no', 'no', 'USB52Bombs')); self.assertIn('USB52', R['AircraftTypes'].values())
        self.assertGreater(int(P['Strength']), 600); self.assertLess(int(P['Strength']), 1300, 'phong khong day van ban roi duoc (Black Widow 1300)')

    def test_line_of_bombs(self):
        """goi goc 190 x 6 va nang cap 230 x 8, no lan 2,2 o; ban nay rai doc duong bay, moi muc tieu trung khoang ba qua"""
        self.assertEqual((W['Strafing'], W['Strafing.Shots']), ('yes', '12')); d = int(W['Damage']); self.assertTrue(110 <= d <= 140); self.assertGreater(f('none'), f('medium')); self.assertGreater(f('medium'), f('concrete'))
        self.assertLess(3 * d * f('heavy'), 460, 'ba qua chua du diet Rhino nguyen mau'); self.assertGreater(3 * d * f('light'), 280); self.assertLess(3 * d * f('steel'), 500); self.assertLessEqual(float(R[W['Warhead']]['CellSpread']), 2); self.assertNotEqual(R[W['Warhead']].get('AffectsAllies'), 'no')

    def test_files(self):
        for n in ('usb52.vxl', 'usb52.hva', 'usbmk.vxl', 'usbmk.hva', S['SidebarPCX']): self.assertTrue(os.path.isfile(os.path.join(T3, n)), n)
        self.assertEqual((A['USB52']['Voxel'], A[R[W['Projectile']]['Image']]['Voxel']), ('yes', 'yes'))


if __name__ == '__main__': unittest.main()
