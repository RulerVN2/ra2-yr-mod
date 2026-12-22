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
                self.assertTrue(20000 < abs(x.astype(int)).max() < 32767, f); self.assertLess(abs(int(x[-1])), 200, f); self.assertLess(len(f), 9)

    def test_ini(self):                          # INI khop bang am thanh, moi tieng deu duoc dung
        self.assertEqual(open(os.path.join(ROOT, "mod", "soundmod.ini")).read(), M.ini())
        used = set(re.findall(r"^(?:Report|AuxSound1|SW\.Sound)=(\w+)", open(os.path.join(ROOT, "mod", "rulesmod.ini")).read(), re.M))
        self.assertEqual(set(M.SOUNDS) - used, set())


if __name__ == "__main__":
    unittest.main()
