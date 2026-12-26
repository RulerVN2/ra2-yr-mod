"""Ban 153: Conscript 80$ (chu mod chon, MO 60$); Bulldog (ban 168: 395 mau nhu MO) va Humvee cua America sat Mental Omega hon."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_new_allies import R


class Ban153(unittest.TestCase):
    def test_numbers(self):
        for u, (c, h) in dict(USBDG=(700, 395), USHMV=(400, 260)).items():
            self.assertEqual((int(R[u]['Cost']), int(R[u]['Strength']), int(R[u]['Soylent'])), (c, h, c // 2), u)
        self.assertEqual((R['E2']['Cost'], R['E2']['Soylent']), ('80', '40')); self.assertLess(80, int(R['E1']['Cost']) if 'Cost' in R['E1'] else 120)

    def test_bulldog_guns_share_one_rhythm(self):
        """phao va dan chong linh doi qua lai nen phai cung nhip; van cham hon Bulldog cua MO (45)"""
        self.assertEqual({R[w]['ROF'] for w in ('US105', 'US105E', 'USShock', 'USShockE')}, {'48'})


if __name__ == '__main__': unittest.main()
