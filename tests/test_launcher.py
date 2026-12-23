"""Client kieu MO (launcher/): so phe khop chi so nuoc, du bieu tuong, du giao dien, tuy chon thu nghiem phu het moi suc manh, khong lan file cua nguoi khac."""
import glob, os, re, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from pack_client import wanted
L = os.path.join(ROOT, 'launcher'); R = os.path.join(L, 'Resources'); ini = lambda *p: load(os.path.join(R, *p)); opt = lambda n: load(os.path.join(L, 'INI', 'Game Options', n + '.ini'))
DEF, OPT, LOB = ini('ClientDefinitions.ini'), ini('GameOptions.ini'), ini('GameLobbyBase.ini'); TEST = load(os.path.join(ROOT, 'mod', 'dev', 'test.ini')); RULES = load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))


class Launcher(unittest.TestCase):
    def test_sides(self):
        s = OPT['General']['Sides'].split(','); n = OPT['General']['InternalSideIndices'].split(',')
        self.assertEqual(len(s), len(n)); self.assertEqual(len(set(n)), len(n))
        for x in s + list(OPT['RandomSelectors']) + ['random', 'Spectator']: self.assertTrue(os.path.exists(os.path.join(R, x + 'icon.png')), x)
        for k in OPT['RandomSelectors'].values(): self.assertTrue(all(int(i) < len(s) for i in k.split(',')))

    def test_themes(self):
        t = [v.split(',')[1].strip('/') for v in DEF['Themes'].values()]; self.assertEqual(sorted(t), sorted(os.path.basename(p) for p in glob.glob(os.path.join(R, 'Theme*'))))
        f = [sorted(os.path.relpath(p, os.path.join(R, x)) for p in glob.glob(os.path.join(R, x, '**'), recursive=True)) for x in t]; self.assertTrue(all(x == f[0] for x in f))
        for n in ('DTACnCNetClient.ini', 'loadingscreen.png', 'gamelobbybg.png', 'MainMenu/mainmenubg.png', 'MainMenu/button.png', 'MainMenu/button_c.png'): self.assertIn(n, f[0])

    def test_no_default_renderer(self): self.assertNotIn('Default', ini('Renderers.ini')['Renderers'].values())                  # muc Default xoa ddraw.dll cua Steam
    def test_required_files(self): self.assertIn('CnCNet-Spawner.dll', DEF['Settings']['RequiredFiles']); self.assertIn('cncnet5.dll', DEF['Settings']['ForbiddenFiles']); self.assertFalse(wanted('cncnet5.dll'))

    def test_options_point_to_files(self):
        used = {v['CustomIniPath'].replace('\\', '/') for v in LOB.values() if 'CustomIniPath' in v}
        for p in glob.glob(os.path.join(L, 'INI', 'Game Options', '*.ini')): self.assertIn('INI/Game Options/' + os.path.basename(p), used)

    def test_fast_powers(self):
        f = opt('FastPowers')
        for n, v in RULES.items():
            if n in RULES['SuperWeaponTypes'].values() or n.endswith('SW'):
                if float(v.get('RechargeTime', 0)) > 1: self.assertIn(n, f)
        for n, v in f.items(): self.assertLessEqual(float(v['RechargeTime']), 1, n)

    def test_test_buttons(self):
        self.assertEqual({n for n, v in TEST.items() if v.get('SW.AlwaysGranted') == 'yes'}, set(opt('NoTestButtons')))

    def test_menu_buttons(self):
        m = ini('MainMenu.ini'); self.assertEqual([m['btnUpdateMod']['Arguments'], m['btnReport']['Arguments']], ['update', 'report'])
        c = open(os.path.join(ROOT, 'client', 'TestClient.cs'), encoding='utf-8').read(); self.assertIn('ask == "update"', c); self.assertIn('%*', open(os.path.join(ROOT, 'client', 'TestClient.bat'), encoding='utf-8').read())

    def test_vietnamese(self):
        v = ini('Translations', 'vi', 'Translation.ini')['Values']; have = {k.split(':')[3] for k in v if k.startswith('INI:Controls:') and k.endswith(':Text')}
        need = {n for f in ('MainMenu.ini', 'GameLobbyBase.ini', 'OptionsWindow.ini') for n, x in ini(f).items() if x.get('Text') and x.get('Visible', 'yes').lower() not in ('no', 'false') and x.get('Enabled', 'yes').lower() not in ('no', 'false')}
        self.assertEqual(need - have, set())
        for k, x in v.items(): self.assertTrue(x, k)

    def test_nothing_foreign(self):
        for p in glob.glob(os.path.join(L, '**'), recursive=True):
            if os.path.isfile(p): self.assertRegex(p, r'\.(ini|png|wav|ttf|txt)$')
        self.assertTrue(os.path.exists(os.path.join(R, 'ChakraPetch.License.txt')))


if __name__ == '__main__': unittest.main()
