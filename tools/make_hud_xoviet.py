"""HUD (thanh ben + thanh lenh) rieng cho khoi Xo Viet: khung va nut thep ve lai tu dau.

    pip install ra2mix numpy pillow
    python3 tools/make_hud_xoviet.py <duong_dan_ra2.mix> <thu_muc_ra>
    python3 tools/pack_mod.py --base ... --extra <thu_muc_ra>

Ra mot file sidec02.mix. File do van chua hinh cua game (man radar, bieu tuong thanh lenh, cac manh khong ve lai),
nen chi dung tren may nguoi choi / goi gui rieng, KHONG dua len repo. Repo chi co ma ve.
"""
import os, struct, sys, zlib
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pack_mod import mix_id

RA = {}                                   # ten manh -> anh RGBA da ve
K = 4
THAN = (52, 55, 62); TOI = (16, 17, 20); HOC = (24, 25, 29); SANG = (142, 148, 160); VIEN = (86, 91, 102)
DO = (222, 34, 20); DOTOI = (110, 14, 10); VANG = (255, 196, 28); NHAT = (255, 226, 90)

class V:
    def __init__(s, w, h, nen=THAN): s.w, s.h = w, h; s.im = Image.new('RGB', (w * K, h * K), nen); s.d = ImageDraw.Draw(s.im)
    q = staticmethod(lambda box: [box[0] * K, box[1] * K, box[2] * K - 1, box[3] * K - 1])
    def o(s, box, mau, r=0): s.d.rounded_rectangle(s.q(box), r * K, fill=mau)
    def da(s, pts, mau): s.d.polygon([(x * K, y * K) for x, y in pts], fill=mau)
    def tron(s, x, y, r, mau): s.d.ellipse([(x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K], fill=mau)
    def net(s, pts, mau, day): s.d.line([(x * K, y * K) for x, y in pts], fill=mau, width=int(day * K), joint='curve')
    def phim(s, box, mat=(70, 74, 84), r=3):                       # phim thep noi: vien toi, mep sang, mat phang
        x0, y0, x1, y1 = box
        s.o(box, TOI, r + 1); s.o((x0 + 1, y0 + 1, x1 - 1, y1 - 1), SANG, r); s.o((x0 + 2, y0 + 2, x1 - 1, y1 - 1), TOI, r)
        s.o((x0 + 2, y0 + 2, x1 - 2, y1 - 2), mat, r - 1)
        s.o((x0 + 2, y0 + 2, x1 - 2, (y0 + y1) / 2), tuple(min(255, c + 12) for c in mat), r - 1)
    def oc(s, x, y): s.tron(x, y, 3, TOI); s.tron(x, y, 2.2, VIEN); s.tron(x - .6, y - .6, 1, (196, 202, 214))
    def anh(s): return s.im.resize((s.w, s.h), Image.BOX).convert('RGBA')
    def luu(s, ten): RA[ten] = s.anh()

def ray(v, y0=0, y1=None):
    """hai thanh ben: ranh cot dien ben trai, tru thep va chi do ben phai"""
    y1 = v.h if y1 is None else y1
    for box, mau in (((0, y0, 2, y1), TOI), ((2, y0, 4, y1), VIEN), ((4, y0, 17, y1), HOC), ((17, y0, 19, y1), TOI), ((19, y0, 21, y1), VIEN),
                     ((147, y0, 149, y1), TOI), ((149, y0, 151, y1), DO), ((151, y0, 153, y1), TOI), ((153, y0, 155, y1), SANG),
                     ((155, y0, 163, y1), VIEN), ((163, y0, 166, y1), THAN), ((166, y0, 168, y1), TOI)): v.o(box, mau)

def khung():
    for ten in ('side2', 'side2b'):
        v = V(168, 50); ray(v)
        v.o((21, 0, 147, 50), TOI)
        if ten == 'side2':
            for x in (21, 84):
                v.o((x, 0, x + 62, 50), VIEN, 3); v.o((x, 0, x + 61, 49), TOI, 3); v.o((x + 1, 1, x + 61, 49), HOC, 2)
        v.oc(159, 25); v.luu(ten)
    v = V(168, 16); v.o((0, 0, 168, 16), TOI); v.o((1, 1, 167, 16), VIEN, 4); v.o((3, 2, 165, 16), (10, 10, 12), 3); v.luu('credits')
    v = V(168, 32); v.o((0, 0, 3, 32), TOI); v.o((165, 0, 168, 32), TOI); v.o((0, 0, 168, 2), TOI); v.o((0, 2, 168, 3), VIEN)
    v.o((0, 30, 168, 32), TOI); v.oc(7, 17); v.oc(161, 17); v.luu('top')
    v = V(168, 69); v.o((0, 0, 2, 69), TOI); v.o((166, 0, 168, 69), TOI); v.o((0, 0, 168, 2), TOI); v.o((0, 2, 168, 3), VIEN)
    for x, d in ((0, 1), (168, -1)):                                               # ma vat cheo hai ben nut sua/ban
        v.da([(x + 2 * d, 6), (x + 22 * d, 6), (x + 30 * d, 36), (x + 2 * d, 36)], VIEN); v.da([(x + 2 * d, 8), (x + 20 * d, 8), (x + 27 * d, 34), (x + 2 * d, 34)], HOC)
    v.oc(10, 16); v.oc(158, 16); v.o((19, 67, 149, 69), TOI); v.o((149, 40, 151, 69), DO); v.o((17, 40, 19, 69), TOI); v.luu('side1')
    v = V(168, 16); v.o((0, 0, 2, 16), TOI); v.o((166, 0, 168, 16), TOI); v.o((4, 2, 164, 14), HOC, 3); v.luu('tabs')
    v = V(168, 26); v.o((0, 0, 168, 2), VIEN); v.o((0, 2, 168, 4), TOI); v.o((0, 0, 2, 26), TOI); v.o((166, 0, 168, 26), TOI)
    v.oc(14, 16); v.oc(154, 16); v.o((28, 6, 140, 26), HOC, 4); v.luu('side3')
    v = V(168, 63); v.o((0, 0, 2, 63), TOI); v.o((166, 0, 168, 63), TOI); v.o((28, 0, 140, 8), HOC)
    v.da([(30, 12), (138, 12), (128, 63), (40, 63)], TOI)
    for x in range(46, 124, 9): v.o((x, 16, x + 5, 63), VIEN, 2); v.o((x + 1.2, 17, x + 3, 63), SANG, 1)
    for x, d in ((0, 1), (168, -1)):
        v.da([(x + 2 * d, 14), (x + 24 * d, 14), (x + 36 * d, 63), (x + 2 * d, 63)], VIEN); v.da([(x + 2 * d, 17), (x + 21 * d, 17), (x + 32 * d, 63), (x + 2 * d, 63)], HOC)
    v.oc(10, 26); v.oc(158, 26); v.luu('addon')

def sao(v, cx, cy, r, mau):
    t = np.pi * np.arange(10) / 5 - np.pi / 2; q = np.where(np.arange(10) % 2, r * .42, r)
    v.da([(cx + q[i] * np.cos(t[i]), cy + q[i] * np.sin(t[i])) for i in range(10)], mau)

def hinh(v, loai, cx, cy, m, nen):
    """bieu tuong ve net dac; cx,cy la tam"""
    P = lambda pts: v.da([(cx + x, cy + y) for x, y in pts], m)
    O = lambda a, b, c, d, r=0, mau=m: v.o((cx + a, cy + b, cx + c, cy + d), mau, r)
    if loai == 'nha': P([(-10, -1), (0, -10), (10, -1)]); O(-7, 1, 7, 9, 1); O(-2, 4, 2, 9, 0, nen)
    elif loai == 'khien': P([(-9, -8), (0, -10), (9, -8), (8, 2), (0, 10), (-8, 2)])
    elif loai == 'nguoi':
        v.tron(cx, cy - 7, 3.6, m); O(-7, -3, 7, 1.5, 2); O(-3.5, -3, 3.5, 4); O(-4, 3, -.8, 10, 1); O(.8, 3, 4, 10, 1)
    elif loai == 'binh': O(-2.5, -10, 2.5, -3); O(-4, -11, 4, -9, 1); P([(-2.5, -4), (2.5, -4), (9, 8), (8, 10), (-8, 10), (-9, 8)])
    elif loai == 'co_le':
        v.net([(cx - 5, cy - 5), (cx + 6, cy + 6)], m, 4.5); v.tron(cx - 6, cy - 6, 5.5, m); v.da([(cx - 13, cy - 10), (cx - 6, cy - 6), (cx - 10, cy - 13)], nen); v.tron(cx + 7, cy + 7, 3.5, m); v.tron(cx + 7, cy + 7, 1.3, nen)
    elif loai == 'tien':
        v.net([(cx + 6, cy - 6), (cx + 3, cy - 8), (cx - 3, cy - 8), (cx - 6, cy - 5), (cx - 5, cy - 2), (cx + 5, cy + 2), (cx + 6, cy + 5), (cx + 3, cy + 8), (cx - 3, cy + 8), (cx - 6, cy + 6)], m, 3.6)
        O(-1.4, -12, 1.4, 12)
    elif loai == 'len': v.net([(cx - 9, cy + 4), (cx, cy - 5), (cx + 9, cy + 4)], m, 5)
    elif loai == 'xuong': v.net([(cx - 9, cy - 4), (cx, cy + 5), (cx + 9, cy - 4)], m, 5)
    elif loai == 'lien_lac': O(-19, -4, -5, 4, 1); O(5, -4, 19, 4, 1); v.net([(cx - 7, cy + 2), (cx - 1, cy - 3), (cx + 1, cy + 3), (cx + 7, cy - 2)], m, 2.6)
    elif loai == 'tuy_chon': O(-19, -3.5, -7, 3.5, 1); O(7, -3.5, 19, 3.5, 1); v.tron(cx, cy, 5.5, m); v.tron(cx, cy, 2, nen)

MAU = {0: DO, 1: VANG}
def nut():
    mat = (74, 78, 88); mat_bam = (44, 46, 54)
    for ten, loai in (('repair', 'co_le'), ('sell', 'tien')):
        for k in range(2):
            v = V(52, 32); v.phim((0, 0, 52, 32), mat if k == 0 else mat_bam); hinh(v, loai, 26, 16, MAU[k], mat if k == 0 else mat_bam); v.luu(f'{ten}_{k:03d}')
    for i, loai in enumerate(('nha', 'khien', 'nguoi', 'binh')):
        for k, m in enumerate((DO, VANG, None, DOTOI, NHAT)):
            nen = mat_bam if k == 1 else mat
            v = V(32, 28); v.phim((0, 0, 32, 28), nen)
            if m: hinh(v, loai, 16, 14, m, nen)
            v.luu(f'tab{i:02d}_{k:03d}')
    for ten, loai in (('r-up', 'len'), ('r-dn', 'xuong')):
        for k, m in enumerate((DO, VANG, None)):
            v = V(46, 27); v.phim((0, 0, 46, 27), mat_bam if k == 1 else mat)
            if m: hinh(v, loai, 23, 13.5, m, mat)
            else: sao(v, 23, 13.5, 8, TOI); sao(v, 23, 13.5, 6, DO)
            v.luu(f'{ten}_{k:03d}')
    for ten, loai in (('diplobtn', 'lien_lac'), ('optbtn', 'tuy_chon')):
        for k in range(2):
            v = V(72, 22); v.phim((0, 0, 72, 22), mat if k == 0 else mat_bam); hinh(v, loai, 36, 11, MAU[k], mat if k == 0 else mat_bam); v.luu(f'{ten}_{k:03d}')

def thanh_lenh(goc):
    """goc: ten -> [anh RGB cua game]; chi lay bieu tuong vang tren nut roi dat len phim moi"""
    def o_trong(bam=False):
        v = V(52, 32, TOI); v.phim((0, 1, 52, 31)); v.o((7, 5, 45, 27), TOI, 4); v.o((8, 6, 45, 27), VIEN, 3); v.o((8, 6, 44, 26), (110, 16, 10) if bam else HOC, 3); return v.anh()
    nen = goc['bttnbkgd'][0].astype(float); RA['bttnbkgd'] = o_trong()
    for i in range(12):
        for k, g in enumerate(goc.get(f'button{i:02d}', [])):
            g = g.astype(float); m = (np.abs(g - nen).sum(2) > 70) & (g.max(2) > 80) & (g[..., 0] - g[..., 2] > 45); m[:4] = m[-4:] = False
            a = np.array(o_trong(k == 1)); a[..., :3][m] = g[m]; RA[f'button{i:02d}_{k:03d}'] = Image.fromarray(a)
    v = V(856, 32, TOI)
    for x in range(0, 856, 52):
        v.phim((x, 1, x + 52, 31))
        for y in (10, 15, 20): v.o((x + 13, y, x + 39, y + 2.5), TOI, 1)
    v.luu('lspacer')
    for k, m in enumerate((DOTOI, (255, 120, 20), NHAT)):
        v = V(28, 32, TOI); v.phim((0, 1, 28, 31), r=6); v.tron(14, 16, 8.5, TOI); v.tron(14, 16, 7, VIEN); v.tron(14, 16, 5.5, m); v.tron(12.2, 14.2, 1.6, (255, 236, 200)); v.luu(f'lendcap_{k:03d}')
    v = V(28, 32, TOI); v.phim((0, 1, 28, 31), r=6); v.oc(14, 16); v.luu('rendcap')

def radar_ben():
    """hai dai ben cua man radar; phan man giu nguyen cua game"""
    ben = V(168, 110); ben.o((0, 0, 2, 110), TOI); ben.o((166, 0, 168, 110), TOI)
    for x0, x1 in ((2, 13), (155, 166)):
        ben.o((x0, 0, x1, 110), THAN); ben.o((x0 + 2, 4, x1 - 2, 106), TOI, 4); ben.o((x0 + 3, 5, x1 - 3, 105), VIEN, 3)
    ben.o((11, 0, 13, 110), TOI); ben.o((155, 0, 157, 110), TOI)
    return ben.anh()


def doc_shp(b):
    """SHP cua RA2 -> (rong, cao, [khung chi so mau])"""
    _, W, H, n = struct.unpack_from('<4H', b, 0); out = []
    for i in range(n):
        x, y, w, h, fl, _, _, at = struct.unpack_from('<4H4I', b, 8 + 24 * i); f = np.zeros((H, W), np.uint8)
        if at and w and h:
            if fl & 2:
                for r in range(h):
                    ln = struct.unpack_from('<H', b, at)[0]; d = b[at + 2:at + ln]; at += ln; o = bytearray(); k = 0
                    while k < len(d):
                        if d[k]: o.append(d[k]); k += 1
                        else: o += bytes(d[k + 1]); k += 2
                    f[y + r, x:x + w] = np.frombuffer(bytes(o[:w]).ljust(w, b'\0'), np.uint8)
            else:
                f[y:y + h, x:x + w] = np.frombuffer(b[at:at + w * h], np.uint8).reshape(h, w)
        out.append(f)
    return W, H, out


def ghi_shp(frames):
    H, W = frames[0].shape; n = len(frames); head = struct.pack('<4H', 0, W, H, n); at = 8 + 24 * n; hs = body = b''
    for f in frames:
        ys, xs = np.nonzero(f)
        if not len(ys): hs += bytes(24); continue
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; d = b''
        for row in f[y0:y1, x0:x1]:
            o = bytearray(); i = 0; r = row.tolist()
            while i < len(r):
                if r[i]: o.append(r[i]); i += 1
                else:
                    j = i
                    while j < len(r) and not r[j] and j - i < 255: j += 1
                    o += bytes([0, j - i]); i = j
            d += struct.pack('<H', len(o) + 2) + o
        hs += struct.pack('<4H4I', x0, y0, x1 - x0, y1 - y0, 3, 0, 0, at + len(body)); body += d
        if len(body) % 8: body += bytes(8 - len(body) % 8)
    return head + hs + body


def bang_mau(b): return np.minimum(np.frombuffer(b[:768], np.uint8).reshape(256, 3).astype(int) * 255 // 63, 255)


def chi_so(anh, P):
    """anh RGBA -> chi so mau gan nhat trong bang mau cua game (0 = trong suot)"""
    a = np.array(anh.convert('RGBA')); u, inv = np.unique(a[..., :3].reshape(-1, 3).astype(int), axis=0, return_inverse=True)
    near = np.array([1 + int((((P[1:] - c) ** 2) * [2, 4, 3]).sum(1).argmin()) for c in u], np.uint8)
    return np.where(a[..., 3] > 127, near[inv.reshape(-1)].reshape(a.shape[:2]), 0).astype(np.uint8)


MA = lambda ten: mix_id(ten) & 0xffffffff


def dung(manh):
    """manh: {ma file (khong dau): bytes} cua sidec02.mix -> (bytes MIX moi, [ten file da ve lai])"""
    RA.clear(); P = bang_mau(manh[MA('sidebar.pal')]); goc = {}
    for ten in ['bttnbkgd'] + [f'button{i:02d}' for i in range(12)]:
        if MA(ten + '.shp') in manh:
            goc[ten] = [P[k].astype(np.uint8) for k in doc_shp(manh[MA(ten + '.shp')])[2]]
    khung(); nut(); thanh_lenh(goc)
    moi = dict(manh); da_ve = []
    for ten in sorted({t.rsplit('_', 1)[0] if t[-4:-3] == '_' else t for t in RA}):
        i = MA(ten + '.shp')
        if i not in manh: continue
        W, H, ks = doc_shp(manh[i]); ks = list(ks)
        for k in range(len(ks)):
            anh = RA.get(f'{ten}_{k:03d}', RA.get(ten) if len(ks) == 1 else None)
            if anh is None: continue
            if anh.size != (W, H): raise SystemExit(f'{ten}.shp: game co co {W}x{H}, hinh ve {anh.size}')
            ks[k] = chi_so(anh, P)
        moi[i] = ghi_shp(ks); da_ve.append(ten + '.shp')
    if MA('radar.shp') in manh:
        ben = chi_so(radar_ben(), P); ks = [k.copy() for k in doc_shp(manh[MA('radar.shp')])[2]]
        for k in ks: k[:, :13] = ben[:, :13]; k[:, 155:] = ben[:, 155:]
        moi[MA('radar.shp')] = ghi_shp(ks); da_ve.append('radar.shp')
    head = data = b''
    for i, b in sorted((struct.unpack('<i', struct.pack('<I', i))[0], b) for i, b in moi.items()):
        head += struct.pack('<iII', i, len(data), len(b)); data += b
    return struct.pack('<IHI', 0, len(moi), len(data)) + head + data, da_ve


def doc_ra2(duong_dan):
    """ra2.mix -> {ma file: bytes} cua sidec02.mix (ca hai lop deu ma hoa, nho thu vien ra2mix giai)"""
    try:
        from ra2mix import reader as r, cccrypto, const
    except ImportError:
        raise SystemExit('Can thu vien ra2mix: pip install ra2mix')

    def muc(d):
        h, es, d = r.read_file_info(None, d)
        b = (const.MIN_HEADER_SIZE if h.flags is None else const.HEADER_SIZE) + const.FILE_ENTRY_SIZE * len(es)
        if r._header_is_encrypted(h): b += const.SIZE_OF_ENCRYPTED_KEY + cccrypto.get_decryption_block_sizing(h.file_count)[1]
        return {e.id & 0xffffffff: d[b + e.offset:b + e.offset + e.size] for e in es}

    ngoai = muc(open(duong_dan, 'rb').read())
    if MA('sidec02.mix') not in ngoai: raise SystemExit('Khong thay sidec02.mix trong file nay (can ra2.mix, khong phai ra2md.mix)')
    return muc(ngoai[MA('sidec02.mix')])


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    if len(a) != 2: raise SystemExit(__doc__)
    b, da_ve = dung(doc_ra2(a[0])); os.makedirs(a[1], exist_ok=True)
    open(os.path.join(a[1], 'sidec02.mix'), 'wb').write(b); print('sidec02.mix', len(b), 'byte,', len(da_ve), 'manh ve lai')
    return 0


if __name__ == '__main__': sys.exit(main())
