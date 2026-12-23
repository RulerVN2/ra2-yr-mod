"""Chinh co va tong mau cho xe, may bay sau khi xem anh chup that trong game (ban 85).
1. Co: nhan khung kich thuoc trong tep .vxl (va tinh tien trong .hva) theo bang CO, roi nhan cung he so do cho toa do nong, vet sang trong mod/artmod.ini.
2. Tong: ha vung xam sang va mau phe nhat, giu nguyen den mau (do, vang, xanh ngoc).
Moi tep da chinh duoc ghi dau van tay va he so vao tools/fit_units.json nen chay lai khong bi nhan chong: doi so trong bang CO thi chi nhan phan chenh,
khong ha tong lan nua; tep vua dung lai bang make_*.py se duoc chinh lai tu dau.
Chay: python3 tools/fit_units.py <unittem.pal cua game goc> [thu muc xac xe tam, chi nhan co]
"""
import glob, hashlib, json, os, re, struct, sys
import numpy as np
from polish_abrams import load, save

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); SO = os.path.join(ROOT, 'tools', 'fit_units.json')
# he so phong: than ke ca thap va bien the. Moc: xe cung vai trong cac mod lon dai 60-85 don vi, xe phong drone dai hon han
CO = {'usbdg': 1.12, 'usbrd': 1.18, 'ushmv': 1.25, 'uslbk': 1.12, 'usm1': 1.08, 'usskyh': 1.35, 'usskyd': 1.5, 'usskyb': 1.3, 'usrob': 1.08, 'usf22': 1.12, 'eupgs': 1.22, 'usthbd': 1.25}
MY = ('usa_t1', 'usa_t2', 'usa_t3', 'allied')                       # do My va Dong Minh sang hon, ha manh hon do Xo Viet

def heso(n): return next((s for k, s in CO.items() if n.startswith(k)), 1)

def bang_tong(pal, manh):
    """so mau -> so mau toi hon; chi trong 32-239"""
    ok = np.arange(32, 240); t = np.arange(256, dtype=np.uint8); a, b = (.90, .55) if manh else (.96, .70)
    for i in ok:
        c = pal[i]; l = c @ [.3, .59, .11]
        if np.ptp(c) > 70 and l > 60: continue                      # den mau, lua, vach canh bao
        m = l * a if l < 80 else 80 * a + (l - 80) * b; w = c * m / max(l, 1); d = pal[ok] - w; g = d.mean(1, keepdims=True); t[i] = ok[(((d - g) ** 2).sum(1) * 2 + (d ** 2).sum(1)).argmin()]
    for i in range(16, 32): t[i] = min(30, max(i, 18) + (1 if manh else 0))      # mau phe: bo hai nac nhat nhat
    return t

def nhan(p, s):
    head, L = load(p); L = [(t[:64] + struct.pack('<6f', *(np.array(struct.unpack('<6f', t[64:88])) * s)) + t[88:], V) for t, V in L]; h = p[:-4] + '.hva'
    if s != 1 and os.path.exists(h):
        b = open(h, 'rb').read(); nf, ns = struct.unpack('<2I', b[16:24]); o = 24 + 16 * ns; m = np.array(struct.unpack_from('<%df' % (12 * nf * ns), b, o)).reshape(-1, 3, 4); m[:, :, 3] *= s; open(h, 'wb').write(b[:o] + struct.pack('<%df' % m.size, *m.ravel()) + b[o + 4 * m.size:])
    return head, L

def art(text, cu):
    """nhan toa do trong cac khoi [ten] cua don vi vua phong to; cu: khoi da nhan -> he so"""
    out, s, ten = [], 1, None
    for l in text.split('\n'):
        if m := re.match(r'\[(\w+)\]', l): ten = m[1].lower(); k = heso(ten); s = k / cu.get(ten, 1); cu.update({ten: k} if k != 1 else {})
        elif s != 1 and (m := re.match(r'((?:LaserTrail\d+\.|Elite)?\w*FLH(?:\.Burst\d+)?=)([-\d, ]+)(.*)$', l)): l = m[1] + ','.join(str(round(float(v) * s)) for v in m[2].strip().split(',')) + (' ' + m[3] if m[3] else '')
        out.append(l)
    return '\n'.join(out)

if __name__ == '__main__':
    if len(sys.argv) > 2:
        for p in glob.glob(os.path.join(sys.argv[2], '*.vxl')): save(p, *nhan(p, heso(os.path.basename(p))))
        sys.exit()
    pal = np.frombuffer(open(sys.argv[1], 'rb').read(), np.uint8).reshape(256, 3).astype(float) * 255 / 63; so = json.load(open(SO)) if os.path.exists(SO) else {'art': {}, 'vxl': {}}; dau = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
    for p in sorted(glob.glob(os.path.join(ROOT, 'assets', '*', '*.vxl'))):
        d, n = os.path.basename(os.path.dirname(p)), os.path.basename(p)[:-4]
        s = heso(n); c, k = so['vxl'].get(n, ('', 1)); xong = c == dau(p)
        if d in ('fx', 'yuri') or xong and k == s: continue
        head, L = nhan(p, s / k if xong else s); T = bang_tong(pal, d in MY)
        for _, V in () if xong else L:
            for v in V.values(): v[0] = int(T[v[0]])
        save(p, head, L); so['vxl'][n] = [dau(p), s]; print(n, s)
    f = os.path.join(ROOT, 'mod', 'artmod.ini'); a = open(f, encoding='utf-8', newline='').read(); a2 = art(a.replace('\r\n', '\n'), so['art']); open(f, 'w', encoding='utf-8', newline='').write(a2.replace('\n', '\r\n') if '\r\n' in a else a2)
    json.dump(so, open(SO, 'w'), indent=0, sort_keys=True); print('art', len(so['art']), 'khoi')
