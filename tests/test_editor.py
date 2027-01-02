"""make_editor: khai bao LAT tro dung bo, theo so bo cua temperatmd.ini da noi."""
import os, sys, unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from make_editor import customized, BO
from pack_mod import add_tiles


class Editor(unittest.TestCase):
    def test_lat(self):
        goc = ''.join(f'[TileSet{i:04d}]\r\nSetName = goc{i}\r\nTilesInSet=1\r\n\r\n' for i in range(82)).encode()
        t = customized(add_tiles(goc, open(os.path.join(ROOT, 'mod', 'temperatmod.ini')).read()).decode().replace('\r\n', '\n'))
        for d in ('10=TEMPERATE,TXRoceDryGrass,TXRoceDryGrassLAT', 'TXRoceDryGrass=82', 'TXRoceDryGrassLAT=83', 'TXRoceDarkPavement=86', 'TXRoceDarkPavementLAT=87'):
            self.assertIn(d, t)

    def test_bo_phan_mo(self):
        for n in ('FAData_MO.ini', 'FAData_ObjectBrowser_MO.ini', 'fa2extra_rulesmo.ini', 'FALanguage_English_MO.ini', 'FA2sp.log', 'FinalAlert.ini'): self.assertTrue(BO.search(n), n)
        for n in ('FAData.ini', 'FALanguage.ini', 'fa2extra_rulesmd.ini', 'FA2sp.dll', 'marble.mix', 'ddraw.dll'): self.assertFalse(BO.search(n), n)


if __name__ == '__main__': unittest.main()
