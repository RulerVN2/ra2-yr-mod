import os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
import pack_mod as P


class PackTest(unittest.TestCase):
    def test_mix_id(self):                       # gia tri chuan cua XCC cho file danh sach ten
        self.assertEqual(P.mix_id("local mix database.dat") & 0xffffffff, 0x366E051F)

    def test_mix_roundtrip(self):
        f = {"A.shp": b"123", "rulesmd.ini": b"", "abcd.vxl": bytes(range(256))}
        r = P.read_mix(P.build_mix(f)); r.pop(P.LMD)
        self.assertEqual(r, {k.lower(): v for k, v in f.items()})

    def test_old_files(self):                    # don-file-cu.bat: danh sach du moi hinh, tieng dang co, khong dong vao INI hay file la
        c = os.path.join(P.ROOT, 'client'); L = open(os.path.join(c, 'file_cu.txt')).read().split(); A = {n for n in P.collect_assets([]) if not n.endswith('.csf')}
        self.assertTrue({x.rsplit('.', 1)[1] for x in L} <= {'shp', 'vxl', 'hva', 'pcx', 'pal', 'wav'}); self.assertGreater(len(A & set(L)), 1500); self.assertIn('usbdgic.pcx', A & set(L))
        for f in ('choi.bat', 'TestClient.bat'): self.assertIn('call don-file-cu.bat im', open(os.path.join(c, f)).read())

    def test_merge(self):
        with tempfile.TemporaryDirectory() as d:
            w = lambda n, t: open(os.path.join(d, n), "w").write(t)
            w("rulesmd.ini", "[#include]\n+=x.ini\n+=test.ini\n[L]\n0=A\n5=B ; cuoi\n\n[A]\nCost=1 ; gia\nX=2\n")
            w("x.ini", "[P]\nQ=9\n[L]\n+=C\n+=D\n[A]:[P]\nCost=7\n[N]\nK=a=b\n"); w("test.ini", "[A]\nCost=99\n")
            t = P.Merger(os.path.join(d, "rulesmd.ini"), ["test.ini"]).bytes().decode()
        ls = t.split("\r\n")
        for x in ("6=C", "7=D", "Cost=7", "X=2", "Q=9", "K=a=b"): self.assertIn(x, ls)
        self.assertNotIn("include", t); self.assertEqual(t.count("[A]"), 1); self.assertLess(ls.index("7=D"), ls.index("[A]"))


if __name__ == "__main__":
    unittest.main()
