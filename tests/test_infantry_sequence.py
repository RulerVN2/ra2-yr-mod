"""Khung trong Sequence phai nam trong nua dau cua SHP (nua sau la bong) va lan di bo du 6 khung nhu linh goc."""
import glob, os, re, struct, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class SequenceTest(unittest.TestCase):
    def test_frames(self):
        art = open(os.path.join(ROOT, 'mod/artmod.ini'), encoding='utf-8').read()
        sec = {m[1]: m[2] for m in re.finditer(r'(?ms)^\[(\w+)\]\n(.*?)(?=^\[|\Z)', art)}
        for unit in ('USRNGR', 'USTHNT', 'USMTR', 'USPTRO', 'USCMED', 'EUPRT', 'USTANY', 'SVVOLT', 'SVBRAND', 'SVFLMT', 'SVLIQ', 'SVBMB', 'LTCML', 'LTCMLD'):
            path, = glob.glob(os.path.join(ROOT, 'assets/*/%s.shp' % unit.lower()))
            half = struct.unpack('<4H', open(path, 'rb').read(8))[3] // 2
            seq = sec[re.search(r'(?m)^Sequence=(\w+)', sec[unit])[1]]
            for name, start, count, step in re.findall(r'(?m)^(\w+)=(\d+),(\d+),(\d+)', seq):
                facings = 7 if int(step) else 0
                self.assertLess(int(start) + facings * int(step) + int(count) - 1, half, (unit, name))
            self.assertIn('Walk=8,6,6', seq, unit)

if __name__ == '__main__':
    unittest.main()
