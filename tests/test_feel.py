"""Cam giac dieu khien va phan hoi theo cach Mental Omega (docs/MO_STUDY.md)."""
import os, re, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini'))
SOVIET = 'EBSTR APOC HTNK LTJAG EBBGT HTK SVMDV TTNK V3 HARV SMCV DTRUCK SVWHC SVBRN SVMRZ SVMRZL EBSVG LTMST LTVUL LTVUM'.split(); WEST = 'EULNC EUBST PAMIZ PATNG PAHAY PAZEP PABFR USBDG USBRD USM1 USM1L USAIT EUCHT EUCHTL USHMV EURDT USROBO USROBOL USSKYH USLBK USLBKL TNKD SREF MGTK MTNK FV CMIN AMCV LTNK'.split()


class Feel(unittest.TestCase):
    def test_damage_feedback(self):
        """trung dan nang: moi xe deu keu va boc khoi tu noc, tieng xe Xo Viet rieng"""
        for U, s in ((SOVIET, 'SVVehicleHit'), (WEST, 'USVehicleHit')):
            for u in U: self.assertEqual((R[u].get('DamageSound'), R[u]['DamageSmokeOffset']), (None if u == 'CMIN' else s, '100, 100, 275'), u)   # Chrono Miner giu tieng goc

    def test_turning_is_fair(self):
        """cung hang thi xoay nhanh nhu nhau o moi phe, khong phe nao duoc loi"""
        for G in (('USBDG', 'EULNC', 'PAMIZ', 'MTNK', 'HTNK', 'EBBGT', 'LTNK'), ('HTK', 'SVMDV', 'FV', 'USBRD', 'EUBST', 'EURDT'), ('USM1', 'USM1L', 'TTNK', 'EUCHT', 'EUCHTL')): self.assertEqual(len({(R[u]['ROT'], R[u]['TurretROT']) for u in G}), 1, G)
        t = lambda u: int(R[u]['TurretROT']); self.assertTrue(t('USHMV') >= t('LTJAG') > t('HTNK') > t('USM1') > t('APOC') > t('SREF'))

    def test_no_sluggish_start(self):
        for u in 'AMCV SMCV PCV HARV CMIN APOC V3'.split(): self.assertEqual(R[u]['Accelerates'], 'false', u)

    def test_wreck_flash(self):
        """xac xe goi chop sang dung mot lan, khong gay sat thuong"""
        W = {x for u in R.values() for x in u.get('DestroyAnim', '').split(',') if re.search('DI[E2]$', x)}; self.assertGreater(len(W), 30)
        for w in W: self.assertEqual((A[w]['Damage'], A[w]['Damage.ApplyOncePerLoop'], A[w]['Weapon']), ('1', 'yes', 'ROWreckFlash'), w)
        h = R[R['ROWreckFlash']['Warhead']]; self.assertEqual({float(v.rstrip('%')) for v in h['Verses'].split(',')}, {0.}); self.assertEqual((R['ROWreckFlash']['Bright'], h['Bright'], h['CellSpread']), ('yes', 'yes', '0')); self.assertIn('ROWreckFlashWH', R['Warheads'].values())


if __name__ == '__main__': unittest.main()
