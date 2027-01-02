"""Dieu khien trinh ve ban do (FA2sp) tu dong lenh qua may chu MCP co san cua no (chi nghe o 127.0.0.1).
May chu tu bat khi mo Lua Script Terminal (Ctrl+Alt+S) trong trinh ve.

    python3 tools/editor_mcp.py tools                       liet ke cong cu
    python3 tools/editor_mcp.py lua <tep.lua> [tep...]      chay Lua (cac tep noi lien nhau, vd editor/roce.lua truoc)
    python3 tools/editor_mcp.py call <ten> ['{json}']       goi mot cong cu; anh tra ve duoc ghi ra --out
    python3 tools/editor_mcp.py overview <anh.png>          anh toan ban do nhin tu tren (huong nhu trong game)
Anh cua observe duoc chep tu wine prefix (WINEPREFIX, mac dinh wine-editor) ra --out.
"""
import base64, json, os, re, shutil, sys, urllib.request

URL = 'http://127.0.0.1:19198/'
_OPEN = urllib.request.build_opener(urllib.request.ProxyHandler({}))             # khong bao gio di qua proxy


def rpc(method, params=None, timeout=110):
    body = {'jsonrpc': '2.0', 'id': 1, 'method': method}
    if params is not None: body['params'] = params
    r = urllib.request.Request(URL, json.dumps(body).encode(), {'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream'})
    d = json.load(_OPEN.open(r, timeout=timeout))
    if 'error' in d: raise RuntimeError(d['error'].get('message'))
    return d['result']


def call(name, out='editor-shot.png', **args):
    """tra ve phan chu; phan anh (neu co) ghi ra out"""
    r = rpc('tools/call', {'name': name, 'arguments': args}); text = []
    for c in r.get('content', []):
        if c.get('type') == 'image': open(out, 'wb').write(base64.b64decode(c['data'])); text.append('[anh: ' + out + ']')
        else: text.append(c.get('text', ''))
    if r.get('isError'): raise RuntimeError('\n'.join(text))
    t = '\n'.join(text)
    m = re.search(r'"screenshot":\s*"C:((?:\\\\|[^"\\])+)"', t)
    if m:
        f = os.path.join(os.environ.get('WINEPREFIX', 'wine-editor'), 'drive_c', *[x for x in m[1].split('\\') if x])
        if os.path.isfile(f): shutil.copy(f, out); t += '\n[anh: ' + out + ']'
    return t


MAU = (('Water', (40, 90, 150)), ('Road', (90, 90, 96)), ('Pave', (128, 128, 132)), ('Asphalt', (70, 70, 74)), ('Warning', (210, 180, 40)),
       ('Marking', (200, 200, 200)), ('Logo', (110, 140, 190)), ('Hatch', (100, 100, 108)), ('Dry Grass', (188, 164, 88)), ('Soil', (148, 112, 76)),
       ('Clay', (178, 116, 78)), ('Flower', (190, 170, 110)), ('Tall', (110, 140, 60)), ('Rubble', (130, 120, 110)), ('Wood', (150, 108, 64)),
       ('Cliff', (100, 90, 80)))
DAU = dict(B=(255, 255, 255), U=(255, 220, 0), I=(255, 120, 0), T=(20, 70, 30))


def ve(cells, out, k=5):
    """cells: [(x, y, ten bo, dau)] -> anh; huong nhin nhu trong trinh ve: phai = x-y tang, xuong = x+y tang"""
    from PIL import Image, ImageDraw
    xs = [x - y for x, y, _, _ in cells]; ys = [x + y for x, y, _, _ in cells]
    im = Image.new('RGB', ((max(xs) - min(xs) + 2) * k, (max(ys) - min(ys) + 2) * k // 2 + k), (0, 0, 0)); d = ImageDraw.Draw(im)
    diem = []
    for x, y, ten, dau in cells:
        cx, cy = (x - y - min(xs) + 1) * k, (x + y - min(ys) + 1) * k // 2
        mau = next((c for n, c in MAU if n in ten), (150, 158, 84))
        d.polygon([(cx - k, cy), (cx, cy - k // 2 - 1), (cx + k, cy), (cx, cy + k // 2 + 1)], fill=DAU.get(dau[:1], mau) if dau[:1] != 'W' else mau)
        if 'W' in dau: diem.append((cx, cy))
    for cx, cy in diem: d.ellipse([cx - k, cy - k, cx + k, cy + k], outline=(230, 30, 30), width=2)
    im.save(out)


def overview(out):
    lib = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'editor', 'roce.lua')
    t = call('run_lua', script=open(lib, encoding='utf8').read() + '\nroce.dump()')
    m = re.search(r'@@(.*?)@@', t, re.S)
    if not m: raise RuntimeError(t[:400])
    ve([(int(x), int(y), n, d) for x, y, n, d in (c.split(',') for c in m[1].split(';'))], out)


def main(a):
    out = 'editor-shot.png'
    if '--out' in a: i = a.index('--out'); out = a[i + 1]; a = a[:i] + a[i + 2:]
    if a[0] == 'tools':
        for t in rpc('tools/list')['tools']: print(t['name'], '|', ', '.join(t.get('inputSchema', {}).get('properties', {})))
    elif a[0] == 'overview': overview(a[1]); print(a[1])
    elif a[0] == 'lua': print(call('run_lua', out, script='\n'.join(open(f, encoding='utf8').read() for f in a[1:])))
    else: print(call(a[1], out, **(json.loads(a[2]) if len(a) > 2 else {})))


if __name__ == '__main__': main(sys.argv[1:])
