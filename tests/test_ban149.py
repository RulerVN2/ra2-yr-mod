"""Ban 149: 19 o cameo lam lai. Moc Mental Omega (550 cameo): diem chay trang trung vi 2,1%, 90% duoi 7,1%."""
import os, unittest
import numpy as np
from PIL import Image
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
O = {'usa_t3': 'usthbic usthbel uslrtic', 'usa_t2': 'usf22ic usf22el usapcic usapcel usrobic', 'yuri': 'yustric yustrel', 'allied': 'gafdcic alpuric eucwsic alcvnic alcvnel aldesic aldesel',
     'latin': 'ltcmlic ltcmlel lttrnic ltambic', 'ebloc': 'ebncoic', 'soviet': 'svapxic svapxel svbmbic svbmbel svflkic svlabic'}


class Cameo149(unittest.TestCase):
    def test_khung_va_sang(self):
        self.assertEqual(sum(len(v.split()) for v in O.values()), 28)
        for d, v in O.items():
            for n in v.split():
                with Image.open(os.path.join(A, d, n + '.pcx')) as i: self.assertEqual((i.size, i.mode), ((60, 48), 'P')); a = np.array(i.convert('RGB'), float)
                self.assertLess(a[0, 0].max(), 8, n); b = a[2:40, 16 if n.endswith('el') else 2:57]; self.assertLess((b.max(-1) >= 250).mean(), .071, (n, 'chay sang')); self.assertTrue(85 < (b @ (.3, .59, .11)).mean() < 165, n)


if __name__ == '__main__': unittest.main()
