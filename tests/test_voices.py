"""Giong don vi cua chu mod: M1 Abrams (ban 166), Linebacker va Skyhammer (ban 167). Chia nhom nhu Abrams cua Mental Omega."""
import glob, os, re, sys, unittest, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_navy_139 import R
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
import make_sounds as M


def doc(f):
    with wave.open(os.path.join(G, 'assets', 'sound', f + '.wav')) as w: return w.getparams(), np.frombuffer(w.readframes(w.getnframes()), '<i2') / 32768.


class Giong(unittest.TestCase):
    def test_gan_vao_xe(self):
        """ban thuong noi ve hai sung may, ban laser noi ve laser; lenh ban phao dung chung"""
        for u, s in (('USM1', 'M1CrewMG'), ('USM1L', 'M1CrewLaser')): self.assertEqual([R[u][k] for k in ('VoiceSelect', 'VoiceMove', 'VoiceAttack', 'VoiceSecondaryWeaponAttack')], ['M1CrewSelect', 'M1CrewMove', 'M1CrewCannon', s])
        for u, s in (('USLBK', 'CrewLBGuns'), ('USLBKL', 'CrewLBLaser')): self.assertEqual([R[u][k] for k in ('VoiceSelect', 'VoiceMove', 'VoiceAttack', 'VoiceSecondaryWeaponAttack')], ['CrewLBSelect', 'CrewLBMove', s, 'CrewLBMissile'])
        self.assertEqual([R['USSKYH'][k] for k in ('VoiceSelect', 'VoiceMove', 'VoiceAttack')], ['CrewSHSelect', 'CrewSHMove', 'CrewSHLaunch'])

    def test_du_file(self):
        """moi cau dung mot lan, moi file co that va dung dinh dang; danh sach am thanh co du nam nhom"""
        F = [f for n,v in M.VOICES.items() if not n.startswith('VX') for f in v]; self.assertEqual(len(F), 70); self.assertEqual(sorted(F), sorted(os.path.basename(p)[:-4] for k in ('vam1', 'vlb', 'vsh') for p in glob.glob(os.path.join(G, 'assets', 'sound', k + '*.wav'))))
        t = open(os.path.join(G, 'mod', 'soundmod.ini')).read()
        for n in M.VOICES: self.assertEqual((t.count(f'+={n}\n'), t.count(f'\n[{n}]\n')), (1, 1), n); self.assertFalse(set(M.VOICES) & set(M.SOUNDS))
        for f in F: self.assertEqual(doc(f)[0][:3], (1, 2, 22050), f)

    def test_tra_loi_ngay(self):
        """bam la noi ngay: khong qua 60 ms truoc khi nghe ro (MO 0 den 40 ms; cau "Laser locked" vao tieng L em); cau tra loi di chuyen ngan; do to dong deu, khong vo tieng"""
        L = []
        for n, v in M.VOICES.items():
            for f in v:
                x = doc(f)[1]; e = np.sqrt((x[:len(x) // 110 * 110].reshape(-1, 110)**2).mean(1)); self.assertLessEqual(np.nonzero(e > e.max() * 10**(-35 / 20))[0][0] * .005, .06, f); self.assertLess(abs(x).max(), .999, f); self.assertLess(abs(x[-1]), .01, f)
                L.append(20 * np.log10(np.sqrt((e[e > e.max() * .1]**2).mean()))); self.assertLess(len(x) / 22050, 1.2 if n.endswith('Move') else 2.8, f)
        self.assertLess(max(L) - min(L), 4); self.assertTrue(-17 < np.mean(L) < -12.5)

    def test_giong_linh_my(self):
        """moi cau vx* nam trong dung mot nhom, file nao cung co; tong 130 cau goc + 76 cau bo sung"""
        F = [f for n, v in M.VOICES.items() if n.startswith('VX') for f in v]; self.assertEqual(len(F), 206)
        self.assertEqual(sorted(F), sorted(os.path.basename(p)[:-4] for p in glob.glob(os.path.join(G, 'assets', 'sound', 'vx*.wav'))))


if __name__ == '__main__': unittest.main()
