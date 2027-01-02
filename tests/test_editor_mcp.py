"""Anh toan ban do cua editor_mcp: dung huong va dung mau."""
import os, sys, tempfile, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import editor_mcp


class Overview(unittest.TestCase):
    def test_ve(self):
        from PIL import Image
        f = os.path.join(tempfile.mkdtemp(), 'a.png')
        editor_mcp.ve([(10, 10, 'ROCE Dark Pavement', ''), (12, 10, '', 'B'), (10, 12, 'Water', '')], f)
        im = Image.open(f).convert('RGB'); w, h = im.size
        mau = {im.getpixel((x, y)) for x in range(w) for y in range(h)}
        for c in ((128, 128, 132), (255, 255, 255), (40, 90, 150)): self.assertIn(c, mau)
        cot = lambda c: min(x for x in range(w) for y in range(h) if im.getpixel((x, y)) == c)
        self.assertLess(cot((40, 90, 150)), cot((255, 255, 255)))            # y tang = sang trai, x tang = sang phai


if __name__ == '__main__': unittest.main()
