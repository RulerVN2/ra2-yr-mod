"""Ban 152: can gia xe hang dau cua Dong Minh theo Mental Omega, bot do trau cua hai xe cuoi tran Dong Au."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_new_allies import R

SO = dict(PAMIZ=(750, 420), PATNG=(650, 290), EULNC=(750, 430), USM1=(1400, 560), EBATG=(2100, 720), EBSVG=(2100, 1120))
# Ban 168 can lai xe tang chu luc hai khoi (docs/BALANCE.md)
GIU = dict(LTJAG=(700, 380), EBBGT=(850, 470), HTNK=(850, 480), USBDG=(700, 395))


class Ban152(unittest.TestCase):
    def test_numbers(self):
        for u, (c, h) in {**SO, **GIU}.items():
            self.assertEqual((int(R[u]['Cost']), int(R[u]['Strength'])), (c, h), u)
        for u, (c, h) in SO.items(): self.assertEqual(int(R[u]['Soylent']), c // 2, u)

    def test_both_forms_match(self):
        """doi che do (phong khong, laser) khong duoc lam doi mau hay gia"""
        for a, b in (('EBATG', 'EBATGA'), ('USM1', 'USM1L')):
            for k in ('Cost', 'Strength', 'Soylent', 'Armor', 'Speed'): self.assertEqual(R[a][k], R[b].get(k, R[a][k]), (b, k))


if __name__ == '__main__': unittest.main()
