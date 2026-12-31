import os, struct, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
try:
    import numpy as np, PIL
    import make_hud_xoviet as H
except ImportError:
    H = None

# (ten, rong, cao, so khung) cua cac manh trong sidec02.mix
MANH = [('side1', 168, 69, 1), ('side2', 168, 50, 1), ('side2b', 168, 50, 1), ('side3', 168, 26, 1), ('top', 168, 32, 1), ('credits', 168, 16, 1),
        ('tabs', 168, 16, 1), ('addon', 168, 63, 1), ('radar', 168, 110, 33), ('repair', 52, 32, 2), ('sell', 52, 32, 2), ('r-up', 46, 27, 3),
        ('r-dn', 46, 27, 3), ('diplobtn', 72, 22, 2), ('optbtn', 72, 22, 2), ('bttnbkgd', 52, 32, 1), ('lspacer', 856, 32, 1),
        ('lendcap', 28, 32, 3), ('rendcap', 28, 32, 1)] + [(f'tab{i:02d}', 32, 28, 5) for i in range(4)] + [(f'button{i:02d}', 52, 32, 2) for i in range(12)]


@unittest.skipIf(H is None, 'can numpy va pillow')
class Hud(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pal = bytes(v for i in range(256) for v in ((i % 8) * 9, (i // 8 % 8) * 9, (i // 64) * 21))
        cls.goc = {H.MA('sidebar.pal'): pal, H.MA('gclock2.shp'): b'giu nguyen', H.MA('power.shp'): b'giu nguyen 2'}
        for ten, w, h, n in MANH: cls.goc[H.MA(ten + '.shp')] = H.ghi_shp([np.full((h, w), 7, np.uint8)] * n)
        cls.mix, cls.ve = H.dung(cls.goc)
        _, n, _ = struct.unpack('<IHI', cls.mix[:10]); at = 10 + 12 * n
        cls.moi = {i & 0xffffffff: cls.mix[at + o:at + o + s] for i, o, s in struct.iter_unpack('<iII', cls.mix[10:at])}

    def test_dung_co_va_so_khung(self):
        for ten, w, h, n in MANH:
            W, Hh, ks = H.doc_shp(self.moi[H.MA(ten + '.shp')])
            self.assertEqual((W, Hh, len(ks)), (w, h, n), ten)

    def test_ve_lai_du_manh(self):
        self.assertEqual(sorted(self.ve), sorted(t + '.shp' for t, *_ in MANH))

    def test_manh_khac_giu_nguyen(self):
        self.assertEqual(set(self.moi), set(self.goc))
        for ten in ('sidebar.pal', 'gclock2.shp', 'power.shp'): self.assertEqual(self.moi[H.MA(ten)], self.goc[H.MA(ten)], ten)

    def test_man_radar_giu_cua_game(self):
        for k in H.doc_shp(self.moi[H.MA('radar.shp')])[2]: self.assertTrue((k[:, 13:155] == 7).all())


if __name__ == '__main__': unittest.main()
