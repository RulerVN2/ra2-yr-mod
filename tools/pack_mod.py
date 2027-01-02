#!/usr/bin/env python3
"""Dong goi mod thanh ba ban:
  <out>/gon/      it file, de gui nguoi choi: hinh, model, tieng gom het vao expandmd50.mix; INI van de roi cho de sua
  <out>/dev/      file roi, de thu nhanh (INI con dung [#include])
  <out>/release/  expandmd50.mix (hinh, model) + expandmd51.mix (INI da tron san), de phat hanh

Chay:  python3 tools/pack_mod.py --base <thu_muc_INI_nen> --out dist [--extra <thu_muc>] [--skip test.ini]
Xem:   python3 tools/pack_mod.py --list file.mix
INI trong ban release da tron het include thanh mot file, khong phu thuoc viec Ares doc include trong MIX.
"""
import argparse, glob, os, re, shutil, struct, subprocess, sys, zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LMD = 'local mix database.dat'
INIS = {'rulesmd.ini': 'rulesmod.ini', 'artmd.ini': 'artmod.ini', 'aimd.ini': 'aimod.ini', 'soundmd.ini': 'soundmod.ini', 'uimd.ini': None}


def mix_id(name):
    """Ma ten file cua Tiberian Sun / RA2 (CRC32 co dem), so co dau."""
    n = name.upper(); a = len(n) & ~3; k = len(n) & 3
    if k: n += chr(k) + n[a] * (3 - k)
    return struct.unpack('<i', struct.pack('<I', zlib.crc32(n.encode('latin1'))))[0]


def build_mix(files):
    """files: dict ten -> bytes. MIX khong ma hoa; kem danh sach ten de XCC Mixer hien dung."""
    files = {k.lower(): v for k, v in files.items()}
    names = sorted(files) + [LMD]; body = b''.join(n.encode('latin1') + b'\0' for n in names)
    files[LMD] = b'XCC by Olaf van der Spek\x1a\x04\x17\x27\x10\x19\x80\x00' + struct.pack('<5I', 52 + len(body), 0, 0, 5, len(names)) + body
    ids = {mix_id(n): n for n in files}
    if len(ids) != len(files): raise ValueError('trung ma ten file')
    if len(files) > 65535: raise ValueError('qua nhieu file')
    head, data = b'', b''
    for i in sorted(ids): b = files[ids[i]]; head += struct.pack('<iII', i, len(data), len(b)); data += b
    return struct.pack('<IHI', 0, len(files), len(data)) + head + data


def read_mix(b):
    flags, n, size = struct.unpack('<IHI', b[:10])
    if flags & 0x20000: raise ValueError('MIX ma hoa, khong doc duoc')
    at = 10 + 12 * n; raw = {i: b[at + o:at + o + s] for i, o, s in struct.iter_unpack('<iII', b[10:at])}
    if at + size > len(b): raise ValueError('MIX bi cut')
    db = raw.get(mix_id(LMD)); names = {mix_id(x.decode('latin1')): x.decode('latin1') for x in db[52:].split(b'\0') if x} if db else {}
    return {names.get(i, '%08x' % (i & 0xffffffff)): v for i, v in raw.items()}


HEAD = re.compile(r'^\s*\[([^\]]+)\](?:\s*:\s*\[([^\]]+)\])?')
code = lambda l: l.split(';')[0].strip()


class Merger:
    """Giu nguyen van INI nen, chi thay hoac chen dong tu cac file nap them."""
    def __init__(s, path, skip=()):
        s.skip = {x.lower() for x in skip}; s.sec = {}; s.out = [[None, []]]; s.notes = []; s.log = []; s.count = 0
        inc = s._base(path)
        for f in inc: s.include(os.path.join(os.path.dirname(path), f))

    def _lines(s, path): return open(path, encoding='latin1', newline='').read().lstrip('\xef\xbb\xbf').replace('\r\n', '\n').replace('\r', '\n').split('\n')

    def _base(s, path):
        inc = []; cur = None
        for l in s._lines(path):
            m = HEAD.match(l)
            if m:
                cur = m.group(1).strip()
                if cur.lower() == '#include': continue
                b = [cur, [l]]; s.out.append(b); s.sec.setdefault(cur, []).append(b); continue
            if cur and cur.lower() == '#include':
                if code(l).startswith('+='): inc.append(code(l)[2:].strip())
                elif '=' in code(l): inc.append(code(l).split('=', 1)[1].strip())
                continue
            s.out[-1][1].append(l)
        return inc

    def _put(s, name, key, val):
        if name not in s.sec: b = [name, ['', f'[{name}]']]; s.out.append(b); s.sec[name] = [b]
        blocks = s.sec[name]
        if key is None:                                              # "+=": cap so thu tu moi
            used = [int(k) for b in blocks for l in b[1][1:] for k in [code(l).split('=')[0].strip()] if '=' in l and k.isdigit()]; key = str(max(used, default=-1) + 1)
        else:
            for b in reversed(blocks):
                for i in range(len(b[1]) - 1, 0, -1):
                    c = code(b[1][i])
                    if '=' in c and not c.startswith('[') and c.split('=', 1)[0].strip() == key: b[1][i] = f'{key}={val}'; return
        b = blocks[-1][1]; i = len(b)
        while i > 1 and not code(b[i - 1]): i -= 1
        b.insert(i, f'{key}={val}'); s.count += 1

    def _keys(s, name):
        return [tuple(x.strip() for x in code(l).split('=', 1)) for b in s.sec.get(name, []) for l in b[1] if '=' in code(l) and not HEAD.match(l)]

    def include(s, path, depth=0):
        if os.path.basename(path).lower() in s.skip: s.log.append('bo qua ' + os.path.basename(path)); return
        if depth > 8: raise ValueError('include long nhau qua sau')
        s.log.append('tron ' + os.path.basename(path)); cur = None; inc = []
        for l in s._lines(path):
            c = code(l); m = HEAD.match(c)
            if m:
                cur = m.group(1).strip()
                if m.group(2):                                        # [A]:[B] cua Ares: chep khoa tu B
                    for k, v in s._keys(m.group(2).strip()): s._put(cur, k, v)
                if len(s.sec.get(cur, [])) > 1: s.notes.append(f'[{cur}] bi lap trong INI nen, ghi vao muc cuoi')
            elif cur is None or '=' not in c: continue
            elif cur.lower() == '#include': inc.append(c.split('=', 1)[1].strip())
            else: k, v = (x.strip() for x in c.split('=', 1)); s._put(cur, None if k == '+' else k, v)
        for f in inc: s.include(os.path.join(os.path.dirname(path), f), depth + 1)

    def bytes(s): return '\r\n'.join('\n'.join(b[1]).replace('\n', '\r\n') for b in s.out if b[1]).encode('latin1')


def add_tiles(base, mod):
    """noi cac bo tile cua mod vao cuoi temperatmd.ini, danh so tiep theo bo cuoi: ban do cu giu nguyen so tile"""
    t = base.decode('latin1').replace('\r\n', '\n')
    so = [int(x) for x in re.findall(r'(?m)^\[TileSet(\d{4})\]', t)]
    if so != list(range(len(so))): raise SystemExit('temperatmd.ini: TileSet khong lien tuc')
    n = iter(range(len(so), 10000))
    moi = re.sub(r'(?m)^\[TileSet\d{4}\]', lambda m: f'[TileSet{next(n):04d}]', mod[mod.index('[TileSet'):])
    i = re.search(r'(?m)^\[(?:Tunnel Floor|Waterfalls)', t); i = i.start() if i else len(t)
    return (t[:i] + moi + '\n' + t[i:]).replace('\n', '\r\n').encode('latin1')


def collect_assets(extra):
    files = {}
    for p in sorted(glob.glob(os.path.join(ROOT, 'assets', '*', '*'))) + [q for d in extra for q in sorted(glob.glob(os.path.join(d, '*')))]:
        n = os.path.basename(p).lower()
        if not os.path.isfile(p): continue
        if n in files: raise SystemExit('Trung ten file: ' + p)
        files[n] = p
    return files


BAT = r'''@echo off
rem Chuyen file roi cua mod sang thu muc _file_roi de game doc tu MIX. Dat file nay canh gamemd.exe.
cd /d "%~dp0"
if not exist gamemd.exe ( echo Khong thay gamemd.exe o day. & pause & exit /b 1 )
if exist _file_roi ( echo Da co thu muc _file_roi, chay hoan-tac.bat truoc. & pause & exit /b 1 )
mkdir _file_roi
{moves}
echo Xong. Chay hoan-tac.bat neu muon quay lai file roi.
pause
'''
UNDO = r'''@echo off
rem Tra file roi ve cho cu.
cd /d "%~dp0"
if not exist _file_roi ( echo Khong co thu muc _file_roi. & pause & exit /b 1 )
move /-Y "_file_roi\*" . 
rmdir _file_roi
echo Xong. File roi duoc uu tien hon MIX.
pause
'''


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--base'); a.add_argument('--out', default=os.path.join(ROOT, 'dist')); a.add_argument('--extra', action='append', default=[])
    a.add_argument('--skip', action='append', default=['test.ini']); a.add_argument('--list'); o = a.parse_args(argv)
    if o.list:
        for n, v in sorted(read_mix(open(o.list, 'rb').read()).items()): print(f'{len(v):>9}  {n}')
        return 0
    if not o.base: a.error('can --base')
    dev, rel, gon = (os.path.join(o.out, x) for x in ('dev', 'release', 'gon'))
    for d in (dev, rel, gon):
        if os.path.isdir(d) and os.listdir(d): raise SystemExit(f'{d} dang co file; xoa hoac chon --out khac')
        os.makedirs(d, exist_ok=True)
    A = collect_assets(o.extra); ini = {}
    for n, mod in INIS.items():
        p = os.path.join(o.base, n)
        if not os.path.isfile(p):
            if mod and n != 'aimd.ini': raise SystemExit('Thieu ' + p)
            continue
        m = Merger(p, o.skip)
        if mod and mod not in [x.split()[-1] for x in m.log]: m.include(os.path.join(ROOT, 'mod', mod))
        ini[n] = m.bytes(); print(n, '|', ', '.join(m.log) or 'giu nguyen', f'| {m.count} dong them')
        for x in sorted(set(m.notes)): print('   luu y:', x)
    p = os.path.join(o.base, 'temperatmd.ini')
    if os.path.isfile(p):
        ini['temperatmd.ini'] = add_tiles(open(p, 'rb').read(), open(os.path.join(ROOT, 'mod', 'temperatmod.ini'), encoding='latin1').read())
        print('temperatmd.ini | noi mod/temperatmod.ini')
    else:
        print('khong co temperatmd.ini trong --base: tile moi khong duoc khai bao')
    if 'aimd.ini' in ini:
        import make_ai_teams as M                                                                       # doi AI goi quan bi khoa thi phe do dung im
        hong = M.broken(M.read(M.AIMOD, M.read(os.path.join(o.base, 'aimd.ini'))), M.read(os.path.join(ROOT, 'mod', 'rulesmod.ini'), M.read(os.path.join(o.base, 'rulesmd.ini'))))
        if hong: raise SystemExit(f'{len(hong)} kich ban AI goi quan khong mua duoc, chay tools/make_ai_teams.py: {hong[:3]}')
        quen = M.forgotten(M.read(M.AIMOD, M.read(os.path.join(o.base, 'aimd.ini'))), M.read(os.path.join(ROOT, 'mod', 'rulesmod.ini'), M.read(os.path.join(o.base, 'rulesmd.ini'))))
        if quen: raise SystemExit(f'don vi chua day cho AI, them vao THEM trong tools/make_ai_teams.py: {quen}')
    for n, p in A.items(): shutil.copy(p, os.path.join(dev, n))
    for f in ('rulesmod.ini', 'artmod.ini'): shutil.copy(os.path.join(ROOT, 'mod', f), dev)
    for p in glob.glob(os.path.join(ROOT, 'mod', 'dev', '*')): shutil.copy(p, dev)
    os.makedirs(os.path.join(dev, '_mod_client'), exist_ok=True)                                        # client thu mod, xem docs/TEST_CLIENT.md
    for p in glob.glob(os.path.join(ROOT, 'client', '*')): shutil.copy(p, dev if p.endswith('.bat') else os.path.join(dev, '_mod_client'))
    sha = subprocess.run(['git', '-C', ROOT, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    if sha: open(os.path.join(dev, '_mod_client', 'version.txt'), 'w').write(sha)                       # de goi bao loi ghi dung ban mod
    for n in ('soundmd.ini', 'aimd.ini', 'temperatmd.ini'):
        if n in ini: open(os.path.join(dev, n), 'wb').write(ini[n])                                     # ban nen khong co [#include], nen dua ban da tron
    for name, files in (('expandmd50.mix', {n: open(p, 'rb').read() for n, p in A.items()}), ('expandmd51.mix', ini)):
        b = build_mix(files); back = read_mix(b); back.pop(LMD)
        assert back == {k.lower(): v for k, v in files.items()}, 'doc lai khong khop'
        open(os.path.join(rel, name), 'wb').write(b); print(name, len(files), 'file,', len(b), 'byte')
    thu = {os.path.basename(p): p for p in glob.glob(os.path.join(ROOT, 'mod', 'dev', '*.pcx'))}; hinh = {n: p for n, p in {**A, **thu}.items() if not n.endswith('.csf')}
    open(os.path.join(gon, 'expandmd50.mix'), 'wb').write(build_mix({n: open(p, 'rb').read() for n, p in hinh.items()}))
    for f in os.listdir(dev):
        if f not in hinh: p = os.path.join(dev, f); (shutil.copytree if os.path.isdir(p) else shutil.copy)(p, os.path.join(gon, f))
    cua = os.path.join(ROOT, 'assets')                                                                  # mix.txt: file co tren repo, de client biet cai nao duoc phep bo khi cap nhat
    open(os.path.join(gon, '_mod_client', 'mix.txt'), 'w').write(''.join(n + '\n' for n, p in sorted(hinh.items()) if p.startswith(cua) or n in thu)); print('gon:', len(os.listdir(gon)), 'muc o ngoai cung')
    loose = sorted(A) + ['rulesmod.ini', 'artmod.ini'] + sorted(ini) + ['extenginerules.ini', 'extengineart.ini', 'uiext.ini', 'test.ini']
    for f, t in (('chuyen-sang-mix.bat', BAT.replace('{moves}', '\n'.join(f'if exist "{n}" move "{n}" _file_roi >nul' for n in loose))), ('hoan-tac.bat', UNDO)):
        open(os.path.join(rel, f), 'w', newline='\r\n').write(t)
    return 0


if __name__ == '__main__': sys.exit(main())
