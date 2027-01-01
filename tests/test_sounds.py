import os, re, sys, unittest, wave
ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import make_sounds as M


class SoundTest(unittest.TestCase):
    def test_files(self):                        # Ares doc duoc: mono, 22050 Hz, 16-bit; khong vo tieng
        for n in M.SOUNDS:
            for f in M.names(n):
                with wave.open(os.path.join(ROOT, "assets", "sound", f + ".wav")) as w:
                    self.assertEqual((w.getnchannels(), w.getframerate(), w.getsampwidth(), w.getcomptype()), (1, 22050, 2, "NONE"), f)
                    x = M.np.frombuffer(w.readframes(w.getnframes()), "<i2")
                self.assertTrue(20000 < abs(x.astype(int)).max() < 32767, f); self.assertLess(abs(int(x[-1]) - (int(x[0]) if M.SOUNDS[n][-1] is M.LOOP else 0)), 700 if M.SOUNDS[n][-1] is M.LOOP else 200, f);         # tieng lap: cuoi noi vao dau
                self.assertLess(len(f), 9)

    def test_ini(self):                          # INI khop bang am thanh, moi tieng deu duoc dung
        self.assertEqual(open(os.path.join(ROOT, "mod", "soundmod.ini")).read(), M.ini())
        used = set(re.findall(r"^(?:Report|DeploySound|AuxSound1|SW\.Sound|MoveSound|DamageSound|ChronoInSound|ChronoOutSound|StartSound|SpecialSound|VoiceSelect|DieSound|ActivateSound)=(\w+)", open(os.path.join(ROOT, "mod", "rulesmod.ini")).read() + open(os.path.join(ROOT, "mod", "artmod.ini")).read(), re.M))
        # tieng cu cua linh My gio chi con lam nguon cho bien the VShot (goi USA V1, giu WAV cu); VShot14 la tuy chon cho phao Robot Tank
        nguon = {'USAegisLaserAttack', 'USApacheGunAttack', 'USApacheLaserAttack', 'USApacheRocketAttack', 'USBradleyAttack', 'USBulldogAttack', 'USHumveeAttack', 'USPeaceAttack', 'USRangerAttack', 'USRaptorAttack', 'USRaptorLaserAttack', 'USRobotLaserAttack', 'USShockAttack', 'USSkyBombAttack', 'USSkyLaunch', 'VShot14'}
        self.assertEqual(set(M.SOUNDS) - used, nguon)

    def test_weight(self):
        """do nang va phan cap to nho, moc lay tu so do tieng sung Mental Omega (docs/SOUND.md)"""
        def load(n):
            for f in M.names(n):
                with wave.open(os.path.join(ROOT, "assets", "sound", f + ".wav")) as w: yield M.np.frombuffer(w.readframes(w.getnframes()), "<i2") / 32768.
        def low(x): X = M.np.abs(M.np.fft.rfft(x))**2; f = M.np.fft.rfftfreq(len(x), 1 / 22050); return X[f < 150].sum() / X.sum()
        def loud(n): return M.np.mean([10 * M.np.log10(M.np.convolve(x * x, M.np.ones(2205) / 2205).max()) for x in load(n)]) + 20 * M.np.log10(M.SOUNDS[n][3] / 100)
        guns = [n for n in M.SOUNDS if n.endswith("Attack") or n in ("SVMinerGun", "USLinebackerGun", "USLinebackerRocket", "USLinebackerLaser")]; self.assertGreater(len(guns), 18)
        for n in guns: self.assertGreater(min(map(low, load(n))), .15, n)
        self.assertLess(loud("USRangerAttack"), loud("USBulldogAttack") - 2); self.assertLess(loud("USBulldogAttack"), loud("USAbramsAttack") - 1); self.assertLess(loud("USBulldogAttack"), loud("EUEstocAttack")); self.assertLess(loud("USHumveeAttack"), loud("USPeaceAttack") - 3)
        for n in M.SOUNDS:
            if n.endswith("Move"): self.assertLess(loud(n), loud("USRangerAttack") - 1, n)                 # dong co khong lan at tieng sung


if __name__ == "__main__":
    unittest.main()
