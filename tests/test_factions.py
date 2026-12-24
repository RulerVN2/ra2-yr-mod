"""Tron phe: moi khoi mot dong trong danh sach, nuoc an giong het nuoc dai dien, du co va man hinh nap dung khuon cua game."""
import os, re, struct, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from make_strings import TEXT
R = load(os.path.join(ROOT, 'mod', 'rulesmod.ini')); O = load(os.path.join(ROOT, 'launcher', 'Resources', 'GameOptions.ini'))['General']; A = lambda n: os.path.join(ROOT, 'assets', 'factions', n)
IDX = ['Americans', 'Alliance', 'French', 'Germans', 'British', 'Africans', 'Arabs', 'Confederation', 'Russians', 'YuriCountry']; BLOC = {'Germans': ('European Coalition', ['French', 'British']), 'Alliance': ('Pacific Coalition', []), 'Africans': ('Eastern Bastion', ['Arabs']), 'Confederation': ('Latin Union', [])}


class Factions(unittest.TestCase):
    def test_list_order(self):
        shown = sorted((c for c in IDX if int(R.get(c, {}).get('ListIndex', 100)) >= 0), key=lambda c: int(R.get(c, {}).get('ListIndex', 100)))
        self.assertEqual(shown, ['Americans', 'Germans', 'Alliance', 'Russians', 'Africans', 'Confederation', 'YuriCountry'])
        self.assertEqual([IDX[int(i)] for i in O['InternalSideIndices'].split(',')], shown)                    # client kieu MO cung thu tu
        t = open(os.path.join(ROOT, 'client', 'TestClient.cs'), encoding='utf-8').read(); ids = [int(i) for i in re.search(r'SideIds = \{([^}]+)\}', t)[1].split(',')]; self.assertEqual([IDX[i] for i in ids], shown)
        for c, n in zip(shown, O['Sides'].split(',')):
            if c in BLOC: self.assertEqual(R[c]['Name'], n)

    def test_hidden_match(self):
        s = lambda c: {k: v for k, v in R[c].items() if k not in ('ListIndex', 'RandomSelectionWeight')}
        for c, (n, hide) in BLOC.items():
            self.assertEqual(R[c]['UIName'], 'NOSTR:' + n); self.assertNotIn('RandomSelectionWeight', R[c])
            for h in hide: self.assertEqual(s(c), s(h)); self.assertEqual((R[h]['ListIndex'], R[h]['RandomSelectionWeight']), ('-1', '0'))

    def test_locks_name_whole_bloc(self):
        for u, v in R.items():
            for k in ('RequiredHouses', 'ForbiddenHouses', 'SW.RequiredHouses', 'SW.ForbiddenHouses'):
                h = set(v.get(k, '').split(','))
                for b in ({'Germans', 'French', 'British'}, {'Africans', 'Arabs'}): self.assertIn(len(h & b), (0, len(b)), (u, k))

    def test_text(self):
        for c in BLOC:
            for k in ('UIName', 'LoadScreenText.Name', 'LoadScreenText.SpecialName', 'LoadScreenText.Brief', 'MenuText.Status'): self.assertLess(len(R[c][k]), 32, (c, k))
            for k in ('LoadScreenText.Brief', 'MenuText.Status'): self.assertIn(R[c][k], TEXT)
            self.assertLess(len(TEXT[R[c]['LoadScreenText.Brief']]), 200); n = R[c]['LoadScreenText.SpecialName'][6:]
            if n not in ('Prism Tank', 'Black Eagle'): self.assertTrue([u for u, v in R.items() if v.get('Name') == n and c in v.get('RequiredHouses', '').split(',')], n)

    def test_american_flag(self):
        """co My ve theo quy cach: 13 soc bang nhau, 50 sao; ban nho cho danh sach chon phe dung khuon 43x21"""
        import make_factions as M, numpy as np
        a = np.asarray(M.america(1248, 657, 2)).astype(int); red = a[int(657 / 26)::int(657 / 13), 900, 1] < 120; c = a[:657, 900, 1] < 120; self.assertEqual(int((c[1:] != c[:-1]).sum()), 12); self.assertTrue(red[0])
        b = open(A(R['Americans']['File.Flag']), 'rb').read(); x0, y0, x1, y1 = struct.unpack('<4H', b[4:12]); self.assertEqual((x1 - x0 + 1, y1 - y0 + 1), (43, 21))

    def test_art(self):
        for c in BLOC:
            b = open(A(R[c]['File.Flag']), 'rb').read(); x0, y0, x1, y1 = struct.unpack('<4H', b[4:12]); self.assertEqual((b[0], b[3], b[65], x1 - x0 + 1, y1 - y0 + 1), (10, 8, 1, 43, 21))
            p = open(A(R[c]['File.LoadScreenPAL']), 'rb').read(); self.assertEqual(len(p), 768); self.assertLess(max(p), 64)
            for r, size in (('800', (800, 600)), ('640', (640, 480))):
                b = open(A(R[c]['File.LoadScreen'] % r), 'rb').read(); z, w, h, n, x, y, fw, fh, fl = struct.unpack('<8HI', b[:20]); self.assertEqual((z, w, h, n, x, y, fw, fh, fl), (0, *size, 1, 0, 0, *size, 0)); self.assertEqual(struct.unpack('<I', b[28:32])[0], 32); self.assertEqual(len(b), 32 + w * h); self.assertNotIn(0, b[32:])
            for k in ('File.Flag', 'File.LoadScreen', 'File.LoadScreenPAL'): self.assertLess(len(R[c][k]), 25)


if __name__ == '__main__': unittest.main()
