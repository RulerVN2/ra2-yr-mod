"""Nong phao xe tang khong duoc phinh to: be ngang loa va than nong so voi be ngang than xe (M1 Abrams khoang 0,09 va 0,05; dau nong Chrono Tank la ba vuot nen rong hon)."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from polish_abrams import load as vxl

def points(p):
    t, V = vxl(os.path.join(ROOT, 'assets', p))[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); return mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91]))

#        than, thap (rong = nong lien than), nong lech tam (hai nong)
TANKS = {'Abrams': ('usa_t3/usm1.vxl', 'usa_t3/usm1tur.vxl', 0), 'Bulldog': ('usa_t1/usbdg.vxl', 'usa_t1/usbdgtur.vxl', 0), 'Rhino': ('soviet/svrhn.vxl', 'soviet/svrhntur.vxl', 0), 'Apocalypse': ('soviet/svapx.vxl', 'soviet/svapxtur.vxl', 1),
         'Jaguar': ('latin/ltjag.vxl', 'latin/ltjagtur.vxl', 0), 'Bogatyr': ('ebloc/ebbgt.vxl', 'ebloc/ebbgttur.vxl', 0), 'Caldera': ('latin/ltcld.vxl', 'latin/ltcldtur.vxl', 0), 'Strazh': ('ebloc/ebstr.vxl', 'ebloc/ebstrtur.vxl', 1), 'Lancer': ('allied/eulnc.vxl', 'allied/eulnctur.vxl', 0), 'Mizuchi': ('pacific/pamiz.vxl', 'pacific/pamiztur.vxl', 0), 'Iron Garra': ('latin/ltmst.vxl', 'latin/ltmsttur.vxl', 0), 'Chrono': ('allied/euchr.vxl', 'allied/euchrtur.vxl', 0), 'Estoc': ('allied/euest.vxl', None, 0), 'Mirage': ('allied/acmir.vxl', None, 0)}


class Barrels(unittest.TestCase):
    def test_not_fat(self):
        for n, (hull, gun, twin) in TANKS.items():
            h = points(hull); q = points(gun) if gun else h; q = q[q[:, 1] > 0] if twin else q; wide = np.ptp(h[:, 1]); x = q[:, 0].max(); q = q[abs(q[:, 2] - np.median(q[q[:, 0] > x - 3][:, 2])) < 4]; w = [np.ptp(s[:, 1]) for d in np.arange(1, 16, 1.) for s in (q[abs(q[:, 0] - x + d) < .6],) if len(s)]
            self.assertLess(max(w) / wide, .2 if n == 'Chrono' else .15, (n, 'loa')); self.assertLess(min(w) / wide, .1, (n, 'than nong'))

    def test_groza_coils(self):
        h, q = points('soviet/svgrz.vxl'), points('soviet/svgrztur.vxl'); x = q[:, 0].max(); q = q[(q[:, 1] > 0) & (q[:, 0] > x - 16)]
        import make_groza as M
        self.assertLess(2 * (q[:, 1].max() - M.CY) / np.ptp(h[:, 1]), .23)          # do nua ngoai, vi nua trong dinh vao than thap


if __name__ == '__main__': unittest.main()
