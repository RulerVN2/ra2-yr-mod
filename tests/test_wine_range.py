"""Bai ban tu cham diem (tools/wine_range.py): moi bia phai co dung mot the va mot bien, khong xe nao dat trung o."""
import os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import wine_range as W


class Range(unittest.TestCase):
    def test_every_target_has_one_tag(self):
        ten = set()
        for lo in range(7):
            m = W.build(lo); sec = lambda n: [l.split('=', 1)[1] for l in re.search(rf'(?ms)^\[{n}\]\n(.*?)\n\n', m).group(1).split('\n') if '=' in l]
            var = [l.split(',')[0] for l in sec('VariableNames')]; self.assertEqual(len(var), len(set(var))); self.assertEqual(var[0], 'DONGHO'); ten |= {(v, lo) for v in var[1:]}
            tags = re.findall(r'(?m),(TG\d{6})(?:,|$)', '\n'.join(sec('Units') + sec('Infantry') + sec('Structures'))); self.assertEqual(sorted(tags), [f'TG{i:06d}' for i in range(1, len(var))])
            o = [tuple(l.split(',')[3:5]) for n in ('Units', 'Infantry', 'Structures') for l in sec(n)]; self.assertEqual(len(o), len(set(o)), lo)
        self.assertEqual(len(ten), 2 * 4 * len(W.LINH + W.XE + W.NHA + W.XA) + 2 * len(W.AA) - 2)

    def test_lzo_literal_stream(self):
        self.assertEqual(W.lzo(b'abc'), bytes([20]) + b'abc' + b'\x11\0\0'); self.assertEqual(W.lzo(bytes(300))[:3], bytes([0, 0, 27]))


if __name__ == '__main__':
    unittest.main()
