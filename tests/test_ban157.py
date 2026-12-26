"""Ban 157: Chrono Miner dung am thanh cua game goc (nguoi dung dan)."""
import os, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
R = load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))


class ChronoMinerSound(unittest.TestCase):
    def test_no_override(self):
        for u in ('CMIN', 'CMON'): self.assertEqual([k for k in R[u] if 'Sound' in k or k.startswith('Voice')], [], u)


if __name__ == '__main__': unittest.main()
