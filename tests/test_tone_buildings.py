"""Nen vung sang cua nha: moi tep nha da qua tools/tone_buildings.py, va ham to chi doi so mau, khong doi cau truc tep."""
import hashlib, json, os, struct, sys, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import tone_buildings as B


class ToneBuildings(unittest.TestCase):
    def test_moi_nha_da_nen(self):
        done = json.load(open(B.SO))
        for f in B.files(): self.assertEqual(done.get(B.key(f)), hashlib.sha1(open(f, 'rb').read()).hexdigest(), B.key(f) + ': chay tools/tone_buildings.py')

    def test_chi_doi_so_mau(self):
        T = bytearray(range(256)); T[200] = 100
        row = bytes([200, 0, 5, 200]); data = struct.pack('<H', len(row) + 2) + row     # diem 200, 5 diem trong, diem 200
        b = struct.pack('<4H', 0, 7, 1, 1) + struct.pack('<4H4I', 0, 0, 7, 1, 3, 0, 0, 32) + data
        out = B.to(b, bytes(T))
        self.assertEqual(out, b[:-4] + bytes([100, 0, 5, 100]))


if __name__ == '__main__': unittest.main()
