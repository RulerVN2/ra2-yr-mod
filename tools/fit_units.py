"""Chinh co va tong mau cho xe, may bay sau khi xem anh chup that trong game (ban 85).
1. Co: nhan khung kich thuoc trong tep .vxl (va tinh tien trong .hva) theo bang CO, roi nhan cung he so do cho toa do nong, vet sang trong mod/artmod.ini.
2. Tong: ha vung xam sang va mau phe nhat, giu nguyen den mau (do, vang, xanh ngoc).
3. Khoi: go giap bat sang, khe va hoc toi di (do bang phan dac quanh moi voxel), de ro khoi o co nho nhu xe cua MO.
Moi tep da chinh duoc ghi dau van tay va he so vao tools/fit_units.json nen chay lai khong bi nhan chong: doi so trong bang CO thi chi nhan phan chenh,
khong ha tong lan nua; tep vua dung lai bang make_*.py se duoc chinh lai tu dau.
Chay: python3 tools/fit_units.py <unittem.pal cua game goc> <normals.json> [thu muc xac xe tam da chinh tong san hay chua deu duoc, nhan co va tong]
"""
import glob, hashlib, json, os, re, struct, sys
import numpy as np
from polish_abrams import load, save

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); SO = os.path.join(ROOT, 'tools', 'fit_units.json')
# he so phong: than ke ca thap va bien the. Moc: xe cung vai trong cac mod lon dai 60-85 don vi, xe phong drone dai hon han
CO = {'usbdg': 1.12, 'usbrd': 1.18, 'ushmv': 1.25, 'uslbk': 1.12, 'usm1': 1.08, 'usskyh': 1.45, 'usskyd': 1.5, 'usskyb': 1.3, 'usrob': 1.08, 'usf22': 1.12, 'eupgs': 1.22, 'usthbd': 1.25, 'svbrn': 1.15,
      'ebsvg': .9, 'ltmst': .9}                                    # ban 137: hai xe phao cap 3 dai hon xe cung loai cua Mental Omega (Nuwa Cannon 73, Catastrophe 75), thu mot phan muoi
MY = ('usa_t1', 'usa_t2', 'usa_t3', 'allied')                       # do My va Dong Minh sang hon, ha manh hon do Xo Viet

def heso(n): return next((s for k, s in CO.items() if n.startswith(k)), 1)

MUC = np.array([.62, .72, .82, .91, 1., 1.1, 1.21, 1.33, 1.46])         # cac nac dam nhat theo khoi

DIM = {'usskyd': .70, 'alcmn': .84, 'usapch': .70}                                        # con sang hon mon cung loai cua MO: ha them

def bang_tong(pal, manh, k=1.):
    """[nac][so mau] -> so mau moi; mau thuong chi trong 32-239, mau phe 16-31 dich nac"""
    ok = np.arange(32, 204); T = np.tile(np.arange(256, dtype=np.uint8), (len(MUC), 1)); a, h = TONG[manh]
    for q, f in enumerate(MUC):
        for i in ok:
            c = pal[i]; l = c @ [.3, .59, .11]
            if np.ptp(c) > 70 and l > 60: continue                      # den mau, lua, vach canh bao
            m = (l * a if l < 80 else 80 * a + (l - 80) * h) * f; m = min(m, 140) * k; w = c * m / max(l, 1); d = pal[ok] - w; g = d.mean(1, keepdims=True); T[q, i] = ok[(((d - g) ** 2).sum(1) * 2 + (d ** 2).sum(1)).argmin()]
        for i in range(16, 32): T[q, i] = np.clip(i + round((1 - f) * 9) + (1 if manh else 0), 17, 30)
    return T

TONG = {True: (.92, .50), False: (.90, .60)}                              # do My va Dong Minh: ha vung sang manh hon

def khoi(V, nn):
    """nac dam nhat (chi so trong MUC) cua tung voxel: phan dac trong hop 5x5x5 quanh no; mat phang khoang .6, go .36, khe tren .7"""
    K = np.array(list(V)); n = K.max(0) + 7; O = np.zeros(n, bool); O[tuple((K + 3).T)] = True; ngoai = np.zeros(n, bool); ngoai[0] = True
    while True:                                                          # to tu ngoai vao de biet ruot rong
        t = ngoai.copy()
        for ax in range(3):
            for d in (1, -1):
                r = np.roll(ngoai, d, ax); x = [slice(None)] * 3; x[ax] = 0 if d > 0 else -1; r[tuple(x)] = False; t |= r
        t &= ~O
        if (t == ngoai).all(): break
        ngoai = t
    D = (~ngoai).astype(float)
    for ax in range(3): c = np.cumsum(np.concatenate([np.zeros_like(D.take([0], ax)), np.pad(D, [(2, 2) if q == ax else (0, 0) for q in range(3)])], ax), ax); D = (c.take(range(5, c.shape[ax]), ax) - c.take(range(0, c.shape[ax] - 5), ax)) / 5
    f = D[tuple((K + 3).T)]; up = np.array([nn[min(v[1], 243)][2] for v in V.values()]); g = np.where(f < .6, (.6 - f) * np.clip(.7 + .4 * up, .1, 1.1), (.6 - f) * 1.4)
    return np.abs(1 + g[:, None] - MUC[None]).argmin(1)

XAM = ('usapch',)                                                          # xam xanh 88-95 bi den chieu thi ra tim: mat hong cua cac may nay doi sang xam trung tinh cung do sang
TRUNG = {88: 49, 89: 50, 90: 51, 91: 52, 92: 53, 93: 55, 94: 56, 95: 57}

def to(V, nn, T, xam=False):
    for v, q in zip(list(V.values()), khoi(V, nn)):
        v[0] = int(T[q, v[0]])
        if xam and nn[min(v[1], 243)][2] < .5: v[0] = TRUNG.get(v[0], v[0])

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
        elif s != 1 and (m := re.match(r'((?:LaserTrail\d+\.|Elite)?\w*FLH\d*(?:\.Burst\d+)?=)([-\d, ]+)(.*)$', l)): l = m[1] + ','.join(str(round(float(v) * s)) for v in m[2].strip().split(',')) + (' ' + m[3] if m[3] else '')
        out.append(l)
    return '\n'.join(out)

if __name__ == '__main__':
    nn = np.array(json.load(open(sys.argv[2]))['nn']); pal = np.frombuffer(open(sys.argv[1], 'rb').read(), np.uint8).reshape(256, 3).astype(float) * 255 / 63; so = json.load(open(SO)) if os.path.exists(SO) else {'art': {}, 'vxl': {}}; assert pal[215][1] < 60 < pal[215][0], 'day khong phai bang mau don vi goc'; MAU = {k: bang_tong(pal, k) for k in (True, False)}; dau = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
    if len(sys.argv) > 3:                                                # than, thap tach roi cho make_wrecks.py
        for p in glob.glob(os.path.join(sys.argv[3], '*.vxl')):
            head, L = nhan(p, heso(os.path.basename(p)))
            for _, V in L: to(V, nn, MAU[not os.path.basename(p).startswith('sv')])
            save(p, head, L)
        sys.exit()
    def mot(p):
        d, n = os.path.basename(os.path.dirname(p)), os.path.basename(p)[:-4]
        s = heso(n); c, k = so['vxl'].get(n, ('', 1)); xong = c == dau(p)
        if d in ('fx', 'yuri') or xong and k == s: return
        head, L = nhan(p, s / k if xong else s)
        for _, V in () if xong else L: to(V, nn, next((bang_tong(pal, d in MY, f) for u, f in DIM.items() if n.startswith(u)), MAU[d in MY]), n.startswith(XAM))
        save(p, head, L); return n, [dau(p), s]
    from multiprocessing import get_context
    with get_context('fork').Pool() as P: r = [x for x in P.imap(mot, sorted(glob.glob(os.path.join(ROOT, 'assets', '*', '*.vxl')))) if x]
    so['vxl'].update(r); print(len(r), 'tep', [n for n, _ in r])
    f = os.path.join(ROOT, 'mod', 'artmod.ini'); a = open(f, encoding='utf-8', newline='').read(); a2 = art(a.replace('\r\n', '\n'), so['art']); open(f, 'w', encoding='utf-8', newline='').write(a2.replace('\n', '\r\n') if '\r\n' in a else a2)
    json.dump(so, open(SO, 'w'), indent=0, sort_keys=True); print('art', len(so['art']), 'khoi')
