"""Client thu mod: danh sach don vi, ban do sinh ra, cap nhat, cai Spawner, bao loi. Phan chay that can mono + mcs, khong co thi bo qua."""
import base64, hashlib, http.server, io, json, os, re, shutil, struct, subprocess, sys, tempfile, threading, unittest, zipfile
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load

CL = os.path.join(ROOT, 'client'); U = load(os.path.join(CL, 'units.ini')); TEST = load(os.path.join(ROOT, 'mod', 'dev', 'test.ini'))
MONO = shutil.which('mono') and shutil.which('mcs')


def lzo(d, n):
    """LZO1X: chi nhan doan nguyen van dau + dau ket thuc, dung nhu client ghi ra"""
    t, i = d[0], 1
    if t > 17: k = t - 17
    else:
        assert t == 0
        while d[i] == 0: t += 255; i += 1
        k = t + 15 + d[i] + 3; i += 1
    assert k == n and d[i + k:] == b'\x11\0\0'; return d[i:i + k]


def f80(d, n):
    o, i = bytearray(), 0
    while True:
        c = d[i]; i += 1
        if c == 0x80: break
        if c == 0xFE: k, v = struct.unpack_from('<HB', d, i); i += 3; o += bytes([v]) * k
        else: assert c & 0xC0 == 0x80; k = c & 63; o += d[i:i + k]; i += k
    assert len(o) == n and i == len(d); return bytes(o)


def pack(m, sec, dec):
    b = base64.b64decode(''.join(m[sec].values())); o, i = b'', 0
    while i < len(b): c, n = struct.unpack_from('<HH', b, i); o += dec(b[i + 4:i + 4 + c], n); i += 4 + c
    return o


class Lists(unittest.TestCase):
    def test_mod_units_exist(self):
        R = load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))
        for s in ('Buildings', 'Infantry', 'Vehicles', 'EU.Buildings', 'EU.Infantry', 'EU.Vehicles'):
            for i in U[s]:
                if i.startswith('US'): self.assertIn(i, R)

    def test_foundation_matches_art(self):
        R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini'))
        for i, v in U['Buildings'].items():
            f = A.get(R.get(i, {}).get('Image', i), {}).get('Foundation')
            if f and v.split('|')[2] != '0': self.assertEqual(f, 'x'.join(v.split('|')[2:]), i)

    def test_every_text_has_english(self):
        t = re.sub(r'(?m)^\s*//.*$|\s//\s.*$', '', open(os.path.join(CL, 'TestClient.cs'), encoding='utf8').read()); s = r'"((?:[^"\\]|\\.)*)"'; vn = lambda x: re.search('[\u00c0-\u1ef9]', x)
        pairs = re.findall(r'L\.S\(' + s + ', ' + s, t); self.assertGreater(len(pairs), 80); rest = re.sub(r'L\.S\(' + s + ', ' + s, '', t)
        self.assertEqual([x for x in re.findall(s, rest) if vn(x)], ['Tiếng Việt'])
        for v, e in pairs: self.assertFalse(vn(e), e); self.assertEqual(sorted(re.findall(r'{\d}', v)), sorted(re.findall(r'{\d}', e)), v)

    def test_europe_lists(self):
        D = lambda s: set(TEST[s]['Deliver.Types'].split(',')); self.assertEqual(D('EUTestArmySW'), set(U['EU.Infantry']) | set(U['EU.Vehicles'])); self.assertLessEqual(D('EUTestBaseSW'), set(U['EU.Buildings']))
        self.assertFalse(D('USTestArmySW') & {'MGTK', 'SREF'})
        for s in ('EUTestBaseSW', 'EUTestArmySW'): self.assertTrue(os.path.isfile(os.path.join(ROOT, 'mod', 'dev', TEST[s]['SidebarPCX'])))

    def test_no_repeated_section(self):
        h = [l.strip() for l in open(os.path.join(ROOT, 'mod', 'dev', 'test.ini')) if l.startswith('[')]; self.assertEqual(len(h), len(set(h)))

    def test_drop_buttons(self):
        D = lambda s: TEST[s]['Deliver.Types'].split(',')
        self.assertEqual(set(D('USTestArmySW')), set(U['Infantry']) | set(U['Vehicles']))
        self.assertLessEqual({i for i in U['Buildings'] if i.startswith('US')} - {'USDROP'}, set(D('USTestBaseSW')))      # USDROP la nang cap, khong tha duoc
        self.assertLessEqual(set(D('USTestDummySW')), set(U['TargetInfantry']) | set(U['TargetVehicles']) | set(U['TargetBuildings']))
        for s in ('USTestBaseSW', 'USTestArmySW', 'USTestDummySW'): self.assertTrue(os.path.isfile(os.path.join(ROOT, 'mod', 'dev', TEST[s]['SidebarPCX'])))


@unittest.skipUnless(MONO, 'can mono + mcs')
class Run(unittest.TestCase):
    @classmethod
    def setUpClass(c):
        c.tmp = tempfile.mkdtemp(); c.exe = os.path.join(c.tmp, 'RA2TestClient.exe'); lib = [f'-r:{x}.dll' for x in ('System.Core', 'System.Drawing', 'System.Windows.Forms', 'System.IO.Compression', 'System.IO.Compression.FileSystem')]
        subprocess.run(['mcs', '-langversion:5', '-warnaserror', '-nologo', '-target:winexe', '-out:' + c.exe, *lib, os.path.join(CL, 'TestClient.cs')], check=True)
        c.web = os.path.join(c.tmp, 'web'); os.mkdir(c.web)
        class Q(http.server.SimpleHTTPRequestHandler):
            def __init__(s, *a): super().__init__(*a, directory=c.web)
            def log_message(s, *a): pass
        c.srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Q); threading.Thread(target=c.srv.serve_forever, daemon=True).start(); c.url = f'http://127.0.0.1:{c.srv.server_port}/'

    @classmethod
    def tearDownClass(c): c.srv.shutdown(); c.srv.server_close(); shutil.rmtree(c.tmp)

    def setUp(s):
        s.g = tempfile.mkdtemp(dir=s.tmp); s.h = os.path.join(s.g, '_mod_client'); os.mkdir(s.h); shutil.copy(s.exe, s.h); shutil.copy(os.path.join(CL, 'units.ini'), s.h)
    def put(s, n, t): open(os.path.join(s.g, n), 'wb').write(t if isinstance(t, bytes) else t.encode('latin1'))
    def get(s, n): return open(os.path.join(s.g, n), 'rb').read()
    def cli(s, *a, ok=True, **e):
        r = subprocess.run(['mono', os.path.join(s.h, 'RA2TestClient.exe'), *a], capture_output=True, text=True, env={**os.environ, 'no_proxy': '*', **e}); self_ok = r.returncode == 0; s.assertEqual(self_ok, ok, r.stdout + r.stderr); return r.stdout + r.stderr

    def check_map(s, w):
        m = load(os.path.join(s.g, 'spawnmap.ini')); iso = pack(m, 'IsoMapPack5', lzo); s.assertEqual(len(iso), (2 * w - 1) * w * 11 + 4)
        cells = {struct.unpack_from('<HH', iso, i) for i in range(0, len(iso) - 4, 11)}; s.assertEqual(len(cells), (2 * w - 1) * w)
        l, t, lw, lh = map(int, m['Map']['LocalSize'].split(','))
        inside = lambda x, y: (x, y) in cells and 2 * l <= x - y + w - 1 < 2 * (l + lw) and 2 * t <= x + y - w - 1 < 2 * (t + lh)
        ov = pack(m, 'OverlayPack', f80); od = pack(m, 'OverlayDataPack', f80); s.assertEqual((len(ov), len(od)), (262144, 262144)); ore = {(i % 512, i // 512) for i, v in enumerate(ov) if v != 255}; s.assertGreater(len(ore), 60)
        s.assertTrue(all(102 <= ov[y * 512 + x] <= 121 and inside(x, y) for x, y in ore))
        for k in '01': v = int(m['Waypoints'][k]); s.assertTrue(inside(v % 1000, v // 1000))
        size = {i: tuple(map(int, v.split('|')[2:])) for g in ('Buildings', 'EU.Buildings', 'TargetBuildings') for i, v in U[g].items()}; size['NACNST'] = (4, 4); used = {}
        def take(x, y, who): s.assertTrue(inside(x, y), who); s.assertNotIn((x, y), used, who); s.assertNotIn((x, y), ore, who); used[x, y] = who
        for v in m.get('Structures', {}).values():
            f = v.split(','); s.assertEqual(len(f), 17)
            for dx in range(size[f[1]][0]):
                for dy in range(size[f[1]][1]): take(int(f[3]) + dx, int(f[4]) + dy, v)
        for v in m.get('Units', {}).values(): f = v.split(','); s.assertEqual(len(f), 14); take(int(f[3]), int(f[4]), v)
        spots = set()
        for v in m.get('Infantry', {}).values():
            f = v.split(','); s.assertEqual(len(f), 14); k = (int(f[3]), int(f[4])); s.assertTrue(inside(*k)); s.assertNotIn(k, used, v); s.assertIn(f[5], '234'); s.assertNotIn((k, f[5]), spots); spots.add((k, f[5]))
        return m

    def test_range_map(s):
        s.put('RA2MD.INI', '[Options]\r\nScreenWidth=1280 ; giu\r\n'); s.cli('--prepare', 'Range'); m = s.check_map(80)
        own = [v.split(',') for v in m['Structures'].values()]; s.assertIn('USLRLAB', [v[1] for v in own]); hq = next(v for v in own if v[1] == 'AMRADR'); s.assertEqual((hq[10], hq[12]), ('1', 'USDROP')); s.assertEqual({v[0] for v in own}, {'<Player @ A>', '<Player @ B>'})
        s.assertIn(b'ScreenWidth=1280 ; giu', s.get('RA2MD.INI')); s.assertIn(b'QuickExit=yes', s.get('RA2MD.INI')); s.assertTrue(os.path.isfile(os.path.join(s.h, 'RA2MD.INI.goc')))
        p = load(os.path.join(s.g, 'spawn.ini')); s.assertEqual(p['Settings']['Scenario'], 'spawnmap.ini'); s.assertEqual(p['HouseCountries']['Multi2'], '8')

    def test_screen(s):
        """game phai phu het man hinh: khong con cua so 800x600 nam o goc"""
        hd = '1920x1080;1536x864;1536x824;800x600,1024x768,1280x720,1366x768,1600x900,1920x1080'; k4 = '3840x2160;2560x1440;2560x1400;1280x720,1600x900,1920x1080,2560x1440,3840x2160'; ws = '1680x1050;1680x1050;1680x1010;800x600,1280x800,1440x900,1680x1050'
        for d, mode, zoom, want in ((hd, 0, 0, (1366, 768)), (hd, 0, 1, (1600, 900)), (hd, 0, 2, (1920, 1080)), (hd, 1, 1, (1536, 864)), (hd, 2, 1, (1392, 784)), (k4, 0, 2, (1920, 1080)), (k4, 1, 0, (2560, 1440)), (ws, 0, 1, (1440, 900)), (ws, 0, 2, (1680, 1050)), (hd, 0, 3, (800, 600)), (hd, 2, 3, (800, 600)), ('1366x768;1366x768;1366x728;800x600', 0, 1, (1366, 768))):
            s.put('RA2MD.INI', '[Video]\r\nScreenWidth=800\r\nScreenHeight=600\r\nStretchMovies=no\r\n[Audio]\r\nX=1\r\n'); s.cli('--screen', str(mode), str(zoom), RA2TC_SCREEN=d); v = load(os.path.join(s.g, 'RA2MD.INI'))
            s.assertEqual((int(v['Video']['ScreenWidth']), int(v['Video']['ScreenHeight'])), want, (d[:9], mode, zoom)); s.assertEqual((v['Video']['Video.Windowed'], v['Video']['NoWindowFrame'], v['Video']['StretchMovies'], v['Audio']['X']), ('yes' if mode else 'no', 'yes' if mode == 1 else 'no', 'no', '1'))
        t = open(os.path.join(ROOT, 'client', 'TestClient.cs'), encoding='utf-8').read(); s.assertEqual(t.count('"-win '), 1); s.assertIn('(window ? "-win " : "")', t); s.assertNotIn('-win', open(os.path.join(ROOT, 'client', 'choi.bat')).read())

    def test_range_full(s): s.cli('--prepare', 'Range', '', '10'); m = s.check_map(80); n = lambda *g: 10 * sum(len(U[i]) for i in g); s.assertEqual((len(m['Units']), len(m['Infantry'])), (n('Vehicles', 'TargetVehicles'), n('Infantry', 'TargetInfantry')))
    def test_range_europe(s):
        s.cli('--prepare', 'Range', '', '10', '3'); m = s.check_map(80); own = {v.split(',')[1] for g in ('Structures', 'Units', 'Infantry') for v in m[g].values() if v.startswith('<Player @ A>')}
        s.assertEqual(own, set(U['EU.Buildings']) | set(U['EU.Infantry']) | set(U['EU.Vehicles'])); s.assertEqual(load(os.path.join(s.g, 'spawn.ini'))['Settings']['Side'], '3')
        s.assertEqual((len(m['Units']), len(m['Infantry'])), tuple(10 * (len(U['EU.' + g]) + len(U['Target' + g])) for g in ('Vehicles', 'Infantry')))
    def test_skirmish_map(s): s.cli('--prepare', 'Skirmish'); s.assertNotIn('Structures', s.check_map(110))
    def test_own_map(s): s.put('a.map', '[Map]\r\nTheater=SNOW\r\n[IQ]\r\nProduction=5\r\n'); s.cli('--prepare', 'MapFile', os.path.join(s.g, 'a.map')); m = load(os.path.join(s.g, 'spawnmap.ini')); s.assertEqual((m['Map']['Theater'], m['IQ']['Production']), ('SNOW', '99'))

    def mod_zip(s, files, sha='a' * 40):
        b = io.BytesIO()
        with zipfile.ZipFile(b, 'w') as z:
            for n, t in files.items(): z.writestr('ra2-yr-mod-main/' + n, t)
            z.comment = sha.encode()
        open(os.path.join(s.web, 'mod.zip'), 'wb').write(b.getvalue()); return {'RA2TC_MOD': s.url + 'mod.zip'}

    def test_update(s):
        f = {f'assets/x/f{i}.shp': str(i) for i in range(60)}; f.update({'mod/rulesmod.ini': 'new', 'mod/artmod.ini': 'art', 'mod/soundmod.ini': '[SoundList]\n+=NewSound\n[NewSound]\nVolume=70\n', 'mod/aimod.ini': '[T]\n1=2,B\n', 'mod/dev/test.ini': '[SuperWeaponTypes]\n+=Cheat\n[Cheat]\nA=2\n[SuperWeaponTypes]\n+=Base\n', 'client/TestClient.cs': 'x', 'client/TestClient.bat': 'y', 'docs/a.md': 'no'})
        s.put('rulesmod.ini', 'old'); s.put('ltnk.vxl', 'mine'); s.put('aimd.ini', '; ai\r\n[T]\r\n0=1,A\r\n1=5,B\r\n'); s.put('soundmd.ini', '; dau\r\n[SoundList]\r\n0=A\r\n1=B\r\n\r\n[A]\r\nVolume=5\r\n'); s.put('test.ini', '[SuperWeaponTypes]\r\n+=Mine\r\n[Mine]\r\nX=1\r\n[SuperWeaponTypes]\r\n+=Cheat\r\n[Cheat]\r\nA=1\r\n'); e = s.mod_zip(f); s.cli('--update', **e)
        s.assertEqual(s.get('rulesmod.ini'), b'new'); s.assertEqual(s.get('ltnk.vxl'), b'mine'); s.assertFalse(os.path.exists(os.path.join(s.g, 'a.md'))); s.assertEqual(s.get('f3.shp'), b'3'); s.assertEqual(s.get('_mod_client/version.txt'), b'a' * 40)
        q = s.get('aimd.ini').decode(); s.assertTrue(q.startswith('; ai')); s.assertIn('0=1,A\r\n1=2,B', q); s.assertNotIn('5,B', q)
        q = s.get('soundmd.ini').decode(); s.assertIn('1=B\r\n2=NewSound', q); s.assertIn('Volume=70', q); s.assertTrue(q.startswith('; dau'))
        t = s.get('test.ini').decode(); s.assertIn('+=Mine\r\n+=Cheat\r\n+=Base', t); s.assertEqual((t.count('[SuperWeaponTypes]'), t.count('+=Cheat')), (1, 1)); s.assertIn('A=2', t); s.assertNotIn('A=1', t)
        bk = os.path.join(s.h, 'backup'); s.assertEqual(open(os.path.join(bk, os.listdir(bk)[0], 'rulesmod.ini')).read(), 'old')
        s.assertIn('mới nhất', s.cli('--update', **e)); s.assertEqual(len(os.listdir(bk)), 1); s.assertEqual(s.get('test.ini').decode(), t)
        del f['assets/x/f3.shp']; s.assertIn('1 file bỏ', s.cli('--update', **s.mod_zip(f))); s.assertFalse(os.path.exists(os.path.join(s.g, 'f3.shp'))); s.assertTrue(os.path.exists(os.path.join(s.g, 'ltnk.vxl')))

    def test_update_mix(s):                            # goi gon (ban 160): cap nhat ghi thang vao MIX, khong rai file roi
        import pack_mod as PM
        f = {f'assets/x/f{i}.shp': str(i) for i in range(60)}; f.update({'assets/x/st50.csf': 'csf', 'mod/rulesmod.ini': 'new', 'mod/artmod.ini': 'art', 'mod/dev/us.pcx': 'P', 'mod/dev/test.ini': '[A]\r\nB=1\r\n', 'client/TestClient.cs': 'x', 'client/don-file-cu.bat': 'z'})
        s.put('expandmd50.mix', PM.build_mix({'f1.shp': b'cu', 'f2.shp': b'2', 'bo.shp': b'bo', 'ltnk.vxl': b'mine', 'abcd.wav': b''})); s.put('_mod_client/mix.txt', 'f1.shp\nf2.shp\nbo.shp\n'); s.put('rulesmod.ini', 'old'); s.put('f2.shp', 'roi cu'); e = s.mod_zip(f); s.cli('--update', **e)
        m = PM.read_mix(s.get('expandmd50.mix')); m.pop(PM.LMD); s.assertEqual(m, {**{f'f{i}.shp': str(i).encode() for i in range(60)}, 'us.pcx': b'P', 'ltnk.vxl': b'mine', 'abcd.wav': b''}); s.assertEqual(s.get('expandmd50.mix'), PM.build_mix(m))
        s.assertEqual(sorted(x for x in os.listdir(s.g) if x != '_mod_client'), ['artmod.ini', 'don-file-cu.bat', 'expandmd50.mix', 'rulesmod.ini', 'st50.csf', 'test.ini'])
        bk = os.path.join(s.h, 'backup'); b = os.path.join(bk, os.listdir(bk)[0]); s.assertEqual({n: open(os.path.join(b, n)).read() for n in os.listdir(b)}, {'f1.shp': 'cu', 'bo.shp': 'bo', 'f2.shp': 'roi cu', 'rulesmod.ini': 'old'}); s.assertIn('mới nhất', s.cli('--update', **e))

    def test_update_play_client(s):                    # co client kieu MO thi nut cap nhat thay ca giao dien; khong co thi bo qua launcher/
        z = {**{f'assets/x/f{i}.shp': str(i) for i in range(60)}, 'mod/rulesmod.ini': 'new', 'mod/artmod.ini': 'a', 'client/a.cs': '1', 'launcher/Resources/Game Options/a b.ini': 'L'}; f = os.path.join(s.g, 'Resources', 'Game Options', 'a b.ini')
        s.put('rulesmod.ini', 'old'); s.cli('--update', **s.mod_zip(z)); s.assertFalse(os.path.exists(f)); os.makedirs(os.path.join(s.g, 'Resources'), exist_ok=True); s.put('Resources/clientdx.exe', 'x'); s.cli('--update', **s.mod_zip(z)); s.assertTrue(os.path.exists(f))
    def test_english(s): s.put('_mod_client/settings.ini', '[Match]\nlang=en\n'); s.assertIn('1 changed, 63 new', s.cli('--update', **s.full()))
    def full(s): s.put('rulesmod.ini', 'old'); return s.mod_zip({**{f'assets/x/f{i}.shp': str(i) for i in range(60)}, 'mod/rulesmod.ini': 'new', 'mod/artmod.ini': 'a', 'client/a.cs': '1', 'client/b.ini': '2'})
    def test_update_refuses_wrong_zip(s): s.put('rulesmod.ini', 'old'); s.cli('--update', ok=False, **s.mod_zip({'mod/rulesmod.ini': 'x'})); s.assertEqual(s.get('rulesmod.ini'), b'old')

    def spawner(s, digest=None):
        b = io.BytesIO()
        with zipfile.ZipFile(b, 'w') as z: z.writestr('Release/CnCNet-Spawner.dll', 'DLL'); z.writestr('LICENSE.md', 'GPL')
        d = os.path.join(s.web, 'download', 'v9'); os.makedirs(d, exist_ok=True); open(os.path.join(d, 'CnCNet-Spawner-v9.zip'), 'wb').write(b.getvalue())
        return {'RA2TC_SPAWNER_PIN': s.url + 'download/v9/CnCNet-Spawner-v9.zip|' + (digest or hashlib.sha256(b.getvalue()).hexdigest())}
    def test_spawner(s): s.assertIn('v9', s.cli('--spawner', **s.spawner())); s.assertEqual(s.get('CnCNet-Spawner.dll'), b'DLL')
    def test_spawner_bad_hash(s): s.cli('--spawner', ok=False, **s.spawner('1' * 64)); s.assertFalse(os.path.exists(os.path.join(s.g, 'CnCNet-Spawner.dll')))
    def test_spawner_esc_crash(s):                      # 0.0.0.18 + Syringe 0.7.x vang khi bam Esc: client phai nhan ra; doi mot trong hai la het
        def dll(name, v):
            c = os.path.join(s.g, 'v.cs'); open(c, 'w').write(f'[assembly: System.Reflection.AssemblyFileVersion("{v}")]'); subprocess.run(['mcs', '-nologo', '-target:library', '-out:' + os.path.join(s.g, name), c], check=True)
        for sp, sy, r in (('0.0.0.18', '0.7.3.0', 'BAD'), ('0.0.0.17', '0.7.3.0', 'OK'), ('0.0.0.18', '0.1.0.4', 'OK')): dll('CnCNet-Spawner.dll', sp); dll('Syringe.exe', sy); s.assertIn(r, s.cli('--check'))
        s.assertIn('/v0.0.0.17/', open(os.path.join(ROOT, 'client', 'TestClient.cs'), encoding='utf-8').read())

    def test_report(s):
        import getpass; me = getpass.getuser(); s.put('gamemd.exe', 'x'); d = os.path.join(s.g, 'debug', 'snapshot-20260101-000000'); os.makedirs(d); open(os.path.join(d, 'except.txt'), 'w').write(rf'C:\Users\{me}\RA2 crash'); open(os.path.join(d, 'extcrashdump.dmp'), 'w').write('bi mat'); s.put('debug/debug.1.log', rf'C:\Users\{me}\x'); s.put('spawn.ini', 'a')
        from PIL import Image
        Image.new('RGB', (4, 4)).save(os.path.join(s.g, 'SCRN.1.BMP')); s.cli('--report', 'nhà bị lệch'); b = os.path.join(s.h, 'bao_loi'); z = zipfile.ZipFile(os.path.join(b, os.listdir(b)[0]))
        s.assertEqual(sorted(z.namelist()), ['anh/SCRN.1.png', 'crash/except.txt', 'log/debug.1.log', 'spawn.ini', 'thong_tin.txt']); s.assertIn('nhà bị lệch', z.read('thong_tin.txt').decode('utf-8-sig'))
        for n in ('crash/except.txt', 'log/debug.1.log'): s.assertIn(rb'Users\USER', z.read(n)); s.assertNotIn(me.encode(), z.read(n))


if __name__ == '__main__': unittest.main()
