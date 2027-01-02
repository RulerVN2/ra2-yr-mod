"""150 tile dia hinh: tep TMP dung dang, khai bao khop so tep, noi vao cuoi temperatmd.ini khong xe dich tile cu."""
import glob, os, re, struct, sys, unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from pack_mod import add_tiles

INI = open(os.path.join(ROOT, 'mod', 'temperatmod.ini')).read()
BO = re.findall(r'FileName=(\w+)\nTilesInSet=(\d+)', INI)


class Tiles(unittest.TestCase):
    def test_du_150_tep_va_khop_khai_bao(self):
        ten = sorted(f'{p}{i + 1:02d}.tem' for p, n in BO for i in range(int(n)))
        self.assertEqual((len(ten), ten), (150, sorted(os.listdir(os.path.join(ROOT, 'assets', 'tiles')))))
        for p, _ in BO: self.assertLessEqual(len(p) + 2, 8)

    def test_dinh_dang_tmp(self):
        for f in glob.glob(os.path.join(ROOT, 'assets', 'tiles', '*.tem')):
            b = open(f, 'rb').read()
            self.assertEqual((len(b), struct.unpack('<5I', b[:20])), (1872, (1, 1, 60, 30, 20)), f)
            self.assertIn(b[20 + 41], (13, 14), f)                           # loai 11 (duong): game khong dat duoc xe xuat phat
            self.assertNotIn(0, b[72:972], f)                                # khong co diem thung

    def test_noi_vao_cuoi(self):
        goc = b'[General]\r\nClearTile=0\r\n[TileSet0000]\r\nTilesInSet=1\r\n[TileSet0001]\r\nTilesInSet=2\r\n[Tunnel Floor]\r\nA=1\r\n'
        t = add_tiles(goc, INI).decode()
        so = [int(x) for x in re.findall(r'\[TileSet(\d{4})\]', t)]
        self.assertEqual(so, list(range(2 + len(BO))))
        self.assertLess(t.rindex('[TileSet'), t.index('[Tunnel Floor]'))


if __name__ == '__main__': unittest.main()
