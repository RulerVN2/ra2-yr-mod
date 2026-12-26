"""Ban 155: cameo xe ve lai. Khong chay trang (Mental Omega: 90% cameo duoi 7,1%), xe khong quay cung mot huong, ban tinh nhue cung hinh ban thuong."""
import os, sys, unittest
import numpy as np
from PIL import Image
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from make_vehicle_cameos import XE, ve
from restamp_cameos import TRAI
O = {'usa_t1': 'usbdg usbrd ushmv', 'usa_t2': 'usapc', 'usa_t3': 'uslbk ussky usm1', 'soviet': 'svrhn svflt svv3 svmdv', 'allied': 'acmir acprs euchr'}
anh = lambda d, n: np.array(Image.open(os.path.join(ROOT, 'assets', d, n + '.pcx')).convert('RGB'), float)


class Cameo155(unittest.TestCase):
    def test_sang_va_tinh_nhue(self):
        for d, v in O.items():
            for u in v.split():
                a, b = anh(d, u + 'ic'), anh(d, u + 'el'); self.assertEqual(a.shape, (48, 60, 3)); c = a[2:40, 2:57]
                self.assertLess((c.max(-1) >= 250).mean(), .071, u); self.assertTrue(85 < (c @ (.3, .59, .11)).mean() < 165, u); self.assertLess(abs(a[:, 16:] - b[:, 16:]).mean(), 4, u)

    def test_chrono_miner(self):
        a = anh('allied', 'alcmnic')[2:40, 2:57]; self.assertLess((a.max(-1) >= 250).mean(), .071); self.assertTrue(85 < (a @ (.3, .59, .11)).mean() < 165); self.assertLess(abs(ve('alcmn')[2:40, 2:57] - a).mean(), 6)

    def test_hai_huong(self):
        self.assertTrue(1 / 3 <= len(set(XE) & TRAI) / len(XE) <= 2 / 3)
        for d, v in O.items():
            for u in v.split():
                if u not in XE: continue
                w, a = ve(u)[2:36, 2:57], anh(d, u + 'ic')[2:36, 2:57]; self.assertLess(abs(w - a).mean(), 6, u); self.assertGreater(abs(w[:, ::-1] - a).mean(), 20, u)


if __name__ == '__main__': unittest.main()
