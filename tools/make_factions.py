"""Co va man hinh nap cua bon phe (My chi co co, giu man hinh nap cua game): European Coalition, Eastern Bastion, Pacific Coalition, Latin Union.
Co do chu mod ve (tools/flags_src/*.webp, ti le 3:2). Game can 43x21 nen noi rong hai ben thay vi bop meo.
Chay: python3 tools/make_factions.py assets/factions --geo <world-atlas/countries-50m.json> [--client launcher/Resources] [--preview x.png]
Ban do: Natural Earth (mien cong cong) qua goi npm world-atlas. Chi ve cham dat lien, khong ve duong bien.
"""
import argparse, json, math, os, struct
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); W0, H0 = 1248, 832; WIDE = 1706          # 1706:832 = 43:21

# ma ngan, ten hien o client, mau chu dao, khung emblem tren anh goc, tam ban do (kinh, vi, so do vi tuyen), cac nuoc lam noi
F = {
    'europe': ('eucoal', 'European Coalition', (64, 120, 232), (288, 196, 960, 636), (9, 52, 37), 'France,Germany,United Kingdom,Spain,Portugal,Italy,Netherlands,Belgium,Luxembourg,Denmark,Norway,Sweden,Finland,Iceland,Ireland,Austria,Switzerland,Greece'),
    'eastern': ('ebloc', 'Eastern Bastion', (206, 40, 34), (340, 60, 1126, 700), (22, 48, 24), 'Poland,Czechia,Slovakia,Hungary,Romania,Bulgaria'),
    'pacific': ('pacif', 'Pacific Coalition', (16, 160, 206), (240, 48, 1008, 618), (118, 17, 64), 'Japan,South Korea,Philippines,Indonesia,Malaysia,Thailand,Brunei,Singapore,Timor-Leste'),
    'latin': ('latin', 'Latin Union', (232, 92, 20), (350, 62, 898, 768), (-76, -11, 92), 'Mexico,Guatemala,Belize,Honduras,El Salvador,Nicaragua,Costa Rica,Panama,Cuba,Haiti,Dominican Rep.,Colombia,Venezuela,Ecuador,Peru,Bolivia,Brazil,Paraguay,Uruguay,Argentina,Chile'),
}

def source(n):
    """anh goc, thay goc phai duoi (dau cua cong cu tao anh) bang nen ben canh"""
    m = Image.open(os.path.join(H, 'flags_src', n + '.webp')).convert('RGB'); b = (1096, 680, 1160, 744)
    if n == 'latin': m.paste(m.crop((1096, 576, 1160, 640)), b[:2])                                       # rang cua lap lai theo chieu doc
    else: m.paste(m.crop((1010, 680, 1074, 744)), b[:2])
    return m

def rays(m, l):
    """co Pacific: tia sang noi dai theo dung goc tu tam, hai goc cheo doi ra mep moi, cac dai duoi keo thang"""
    s = np.asarray(m); X, Y = 624., 333.; y, x = np.mgrid[0:H0, 0:WIDE].astype(float); x -= l; dx, dy = x - X, y - Y; q = np.maximum(np.hypot(dx, dy), 1); ux, uy = dx / q, dy / q
    # ban kinh xa nhat con nam trong vung tia sang: mep anh, dai duoi (y < 616), duong cheo o hai goc (|dx| - dy < 700)
    with np.errstate(divide='ignore', invalid='ignore'): k = np.minimum(np.where(ux != 0, 620 / abs(ux), 9e9), np.where(uy > 0, 283 / uy, np.where(uy < 0, -329 / uy, 9e9)))
    d = np.abs(ux) - uy; k = np.minimum(k, np.where(d > 0, 690 / np.maximum(d, 1e-6), 9e9)); k = np.minimum(k, q); o = s[np.clip(np.rint(Y + uy * k), 0, H0 - 1).astype(int), np.clip(np.rint(X + ux * k), 0, W0 - 1).astype(int)].copy()
    b = np.concatenate([np.repeat(s[:, :1], l, 1), s, np.repeat(s[:, -1:], WIDE - W0 - l, 1)], 1); o[622:] = b[622:]                                    # dai duoi
    for c, x0 in ((s[:, :232], 0), (s[:, -232:], WIDE - 232)):                                                                                        # goc cheo
        yy, xx = np.mgrid[0:H0, 0:232]; w = xx if x0 == 0 else 231 - xx; f = w + yy < 224; o[:, x0:x0 + 232][f] = c[f]
    return Image.fromarray(o)

def america(w, h, k=8):
    """co My ve theo quy cach chinh thuc: 13 soc bang nhau, o xanh cao 7 soc rong 0,4 chieu dai, 50 sao"""
    W, HH = w * k, h * k; m = Image.new('RGB', (W, HH), (255, 255, 255)); d = ImageDraw.Draw(m); s = HH / 13; cw, ch = W * .4, s * 7
    for i in range(0, 13, 2): d.rectangle((0, round(i * s), W, round((i + 1) * s) - 1), fill=(181, 26, 62))
    d.rectangle((0, 0, round(cw), round(ch) - 1), fill=(0, 33, 71)); r = s * .4
    for i in range(9):
        for j in range(6 - i % 2):
            x, y = cw / 12 * (1 + 2 * j + i % 2), ch / 10 * (i + 1); d.polygon([(x + r * (1 if a % 2 == 0 else .382) * math.sin(a * math.pi / 5), y - r * (1 if a % 2 == 0 else .382) * math.cos(a * math.pi / 5)) for a in range(10)], fill=(255, 255, 255))
    return m.resize((w, h), Image.LANCZOS)

def america_small(w, h):
    """co nho: 13 soc khong chia het so diem anh nen thanh mau hong; dung 7 soc day deu, o xanh 4 soc, sao thanh cham"""
    a = np.zeros((h, w, 3), np.uint8); s = h / 7; y = np.arange(h); a[:] = np.where((np.floor(y / s) % 2 == 0)[:, None, None], (181, 26, 62), (244, 244, 246)); cw, ch = round(w * .42), round(s * 4); a[:ch, :cw] = (0, 33, 71)
    for i, q in enumerate(range(1, ch - 1, 2)): a[q, 1 + i % 2 * 1:cw - 1:3 if w > 30 else 2] = (236, 240, 250)
    return Image.fromarray(a)

def wide(n):
    m = source(n); o = Image.new('RGB', (WIDE, H0)); e = WIDE - W0; l = e // 2
    if n == 'latin':                                                                                      # noi phan do giua lua va hai vien rang cua
        a, b = 300, 950; o.paste(m.crop((0, 0, a, H0)), (0, 0)); o.paste(m.crop((a, 0, a + 1, H0)).resize((l, H0)), (a, 0)); o.paste(m.crop((a, 0, b, H0)), (a + l, 0)); o.paste(m.crop((b, 0, b + 1, H0)).resize((e - l, H0)), (b + l, 0)); o.paste(m.crop((b, 0, W0, H0)), (b + e, 0))
    elif n == 'pacific': o = rays(m, l)
    elif n == 'eastern': o.paste(m.crop((0, 0, 1, H0)).resize((80, H0)), (0, 0)); o.paste(m, (80, 0)); o.paste(m.crop((W0 - 1, 0, W0, H0)).resize((e - 80, H0)), (W0 + 80, 0))
    else: o.paste(m.crop((0, 0, 1, H0)).resize((l, H0)), (0, 0)); o.paste(m, (l, 0)); o.paste(m.crop((W0 - 1, 0, W0, H0)).resize((e - l, H0)), (W0 + l, 0))
    return o

def emblem(n):
    """tach huy hieu: do mau tung vung cham mep khung"""
    c = source(n).crop(F[n][3]); w, h = c.size; mask = Image.new('L', (w, h), 255); a = np.zeros((h, w), bool); seen = np.zeros((h, w), bool); K = (255, 0, 254)
    for x, y in [(x, y) for x in range(0, w, 6) for y in (0, h - 1)] + [(x, y) for y in range(0, h, 6) for x in (0, w - 1)]:
        if seen[y, x]: continue
        t = c.copy(); ImageDraw.floodfill(t, (x, y), K, thresh=46); f = (np.asarray(t) == K).all(2); seen |= f; a |= f
    p = np.asarray(c).astype(int)
    if n in ('eastern', 'latin'): a |= np.abs(p - p[2, w // 3]).sum(2) < 60
    if n == 'pacific':                                                                                    # tia sang cham vao huy hieu nen cat theo hinh: vong tron, tam gai, hai canh
        q = Image.new('L', (w, h)); d = ImageDraw.Draw(q); X, Y = F[n][3][:2]; P = lambda *v: d.polygon([(x - X, y - Y) for x, y in v], fill=255); d.ellipse((624 - 216 - X, 333 - 216 - Y, 624 + 216 - X, 333 + 216 - Y), fill=255)
        for u in (1, -1):
            x = lambda v: 624 + u * v; P((x(150), 280), (x(376), 280), (x(262), 392), (x(150), 392)); P((x(140), 278), (x(280), 333), (x(140), 388)); P((624 - 42, 333 - u * 130), (624, 333 - u * 278), (624 + 42, 333 - u * 130))
            for t in (1, -1): P((x(74), 333 - t * 128), (x(181), 333 - t * 181), (x(128), 333 - t * 74))
        a = np.asarray(q) == 0
    if n == 'europe':                                                                                     # bo sao roi va manh soc ket giua sao va canh
        a |= np.abs(p - (104, 222, 255)).sum(2) < 60; X, Y = F[n][3][:2]
        for x, y in ((363, 258), (885, 258), (363, 574), (885, 574), (319, 416), (928, 416)): t = c.copy(); ImageDraw.floodfill(t, (x - X, y - Y), K, thresh=60); a |= (np.asarray(t) == K).all(2)
    return c, Image.fromarray(np.where(a, 0, 255).astype('u1')).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.8))

def small(n, w, h):
    m = wide(n); k = .07; m = m.crop((161, 40, 1545, 716) if n == 'pacific' else (round(WIDE * k * .5), round(H0 * k * .5), round(WIDE * (1 - k * .5)), round(H0 * (1 - k * .5)))).resize((w, h), Image.LANCZOS); return ImageEnhance.Contrast(m.filter(ImageFilter.UnsharpMask(.6, 60, 0))).enhance(1.06)

def land(geo, n, w, h):
    """hai mat na: dat lien, va vung cua khoi"""
    T = json.load(open(geo)); s, t = T['transform']['scale'], T['transform']['translate']; A = []
    for arc in T['arcs']:
        x = y = 0; q = []
        for dx, dy in arc: x += dx; y += dy; q.append((x * s[0] + t[0], y * s[1] + t[1]))
        A.append(q)
    lon, lat, span = F[n][4]; k = h / span; cs = math.cos(math.radians(max(abs(lat), 1))); hi = set(F[n][5].split(',')); P = lambda p: (w / 2 + (p[0] - lon) * k * cs, h / 2 - (p[1] - lat) * k)
    a, b = Image.new('L', (w, h)), Image.new('L', (w, h)); da, db = ImageDraw.Draw(a), ImageDraw.Draw(b); found = set()
    for g in T['objects']['countries']['geometries']:
        name = g['properties']['name']
        for poly in ([g['arcs']] if g['type'] == 'Polygon' else g['arcs']):
            r = []
            for i in poly[0]: r += A[i] if i >= 0 else A[~i][::-1]
            if max(p[0] for p in r) - min(p[0] for p in r) > 300: continue
            q = [P(p) for p in r]; da.polygon(q, fill=255)
            if name in hi: db.polygon(q, fill=255); found.add(name)
    assert found == hi, hi - found; return a, b

def screen(n, geo):
    """800x600. Chu do game viet: ten phe canh phai x=740 y=310; ten don vi rieng (20,90); loi gioi thieu (20,158) rong 398 cao 130; ban do nho khoang (499,379)-(715,545)"""
    K = 2; W, HH = 800, 600; c = np.array(F[n][2], float); R = lambda *v: tuple(int(round(x * K)) for x in v); col = lambda k, w=0.: tuple(int(min(255, v * k + 255 * w)) for v in c)
    y, x = np.mgrid[0:HH * K, 0:W * K] / K; g = .085 + .10 * np.exp(-(((x - 610) / 330) ** 2 + ((y - 190) / 260) ** 2)) + .05 * np.exp(-(((x - 210) / 260) ** 2 + ((y - 430) / 200) ** 2)); base = Image.fromarray((np.clip(g[..., None] * c, 0, 255)).astype('u1')); d = ImageDraw.Draw(base, 'RGBA')
    for i in range(0, W, 40): d.line(R(i, 0, i, HH), fill=col(1) + (26,), width=1)
    for i in range(0, HH, 40): d.line(R(0, i, W, i), fill=col(1) + (26,), width=1)
    # huy hieu mo ben trai, duoi loi gioi thieu
    e, a = emblem(n); s = min(330 / e.width, 270 / e.height) * K; z = (round(e.width * s), round(e.height * s)); e, a = e.resize(z, Image.LANCZOS), a.resize(z, Image.LANCZOS); L = np.asarray(e.convert('L')).astype(float) / 255; t = Image.fromarray(np.clip((.16 + .62 * L)[..., None] * (c * .62 + 14), 0, 255).astype('u1')); px, py = 208 * K - z[0] // 2, 440 * K - z[1] // 2
    glow = Image.new('L', base.size); glow.paste(a, (px, py)); base.paste(Image.new('RGB', base.size, col(.55)), (0, 0), glow.filter(ImageFilter.GaussianBlur(14 * K)).point(lambda v: int(v * .34))); base.paste(t, (px, py), a.point(lambda v: int(v * .72))); d = ImageDraw.Draw(base, 'RGBA')
    # thanh ten don vi va co
    d.rectangle(R(8, 79, 262, 118), fill=col(.62) + (255,)); d.line(R(8, 79, 262, 79), fill=col(1, .15) + (255,), width=K); d.line(R(8, 118, 262, 118), fill=col(1, .15) + (255,), width=K)
    d.rectangle(R(261, 57, 425, 141), fill=(0, 0, 0, 255), outline=col(1, .1) + (255,), width=2 * K); base.paste(wide(n).resize(R(154, 75), Image.LANCZOS), R(266, 62))
    # khung ban do
    bx = (460, 42, 758, 336); w, h = (bx[2] - bx[0] - 6) * K, (bx[3] - bx[1] - 6) * K; ld, hl = land(geo, n, w, h); m = Image.new('RGB', (w, h), (4, 6, 9)); md = ImageDraw.Draw(m, 'RGBA'); st = 4 * K; q = 1.45 * K; A, B = np.asarray(ld), np.asarray(hl); halo = hl.filter(ImageFilter.GaussianBlur(9 * K)).point(lambda v: int(v * .42)); m.paste(Image.new('RGB', (w, h), col(.6)), (0, 0), halo); md = ImageDraw.Draw(m, 'RGBA')
    for i in range(0, w, 37 * K): md.line((i, 0, i, h), fill=col(1) + (34,)); md.line((0, i, w, i), fill=col(1) + (34,))
    for j, yy in enumerate(range(st // 2, h, st)):
        for xx in range(st // 2 + (st // 2 if j % 2 else 0), w, st):
            if B[yy, xx]: md.ellipse((xx - q, yy - q, xx + q, yy + q), fill=col(1, .30) + (255,))
            elif A[yy, xx]: md.ellipse((xx - q * .8, yy - q * .8, xx + q * .8, yy + q * .8), fill=col(.34, .10) + (255,))
    base.paste(m, R(bx[0] + 3, bx[1] + 3)); d.rectangle(R(*bx), outline=col(1, .1) + (255,), width=2 * K)
    for X, Y, u, v in ((450, 34, 1, 1), (768, 34, -1, 1), (450, 344, 1, -1), (768, 344, -1, -1)): d.line(R(X, Y, X + 22 * u, Y), fill=(120, 126, 136, 255), width=2 * K); d.line(R(X, Y, X, Y + 22 * v), fill=(120, 126, 136, 255), width=2 * K)
    # khung ban do tran va day noi
    d.rectangle(R(491, 371, 723, 553), fill=(0, 0, 0, 255), outline=col(1, .1) + (255,), width=2 * K); d.rectangle(R(495, 375, 719, 549), outline=col(.4) + (255,), width=K)
    for p in ((425, 99, 443, 99), (443, 99, 443, 184), (443, 184, 459, 184), (759, 184, 780, 184), (780, 184, 780, 434), (780, 434, 724, 434)): d.line(R(*p), fill=col(1, .1) + (255,), width=2 * K)
    # vien kim loai
    for i, v in enumerate((60, 150, 196, 150, 96, 40)): d.rectangle((i * K // 1, i * K, W * K - 1 - i * K, HH * K - 1 - i * K), outline=(v, v + 3, v + 8, 255), width=K)
    return base.resize((W, HH), Image.LANCZOS)

def shp(m, path, pal=None):
    """SHP mot khung khong nen; chi so 0 (trong suot) khong dung den"""
    q = m.quantize(255, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG) if pal is None else m.quantize(palette=pal, dither=Image.FLOYDSTEINBERG); w, h = m.size; d = np.asarray(q).astype(int) + 1; assert d.max() < 256
    open(path, 'wb').write(struct.pack('<4H', 0, w, h, 1) + struct.pack('<4HI', 0, 0, w, h, 0) + b'\0' * 8 + struct.pack('<I', 32) + d.astype('u1').tobytes()); return q

def main():
    a = argparse.ArgumentParser(); a.add_argument('out'); a.add_argument('--geo', required=True); a.add_argument('--client'); a.add_argument('--preview'); o = a.parse_args(); pv = []
    for n, (code, name, *_ ) in F.items():
        f = small(n, 43, 21); f.quantize(255, method=Image.MEDIANCUT, dither=Image.NONE).save(f'{o.out}/{code}i.pcx'); m = screen(n, o.geo); q = shp(m, f'{o.out}/ls800{code}.shp'); shp(m.resize((640, 480), Image.LANCZOS), f'{o.out}/ls640{code}.shp', q)
        p = (q.getpalette() + [0] * 768)[:765]; open(f'{o.out}/mpls{code}.pal', 'wb').write(bytes([0, 0, 0] + [v >> 2 for v in p])); pv.append(m)
        if o.client:                                                                                      # sanh dau: o 26x16
            i = Image.new('RGB', (26, 16), (8, 9, 12)); i.paste(small(n, 24, 14), (1, 1)); i.save(f'{o.client}/{name}icon.png', optimize=True)
    america_small(43, 21).quantize(255, method=Image.MEDIANCUT, dither=Image.NONE).save(f'{o.out}/ameri.pcx')
    if o.client: i = Image.new('RGB', (26, 16), (8, 9, 12)); i.paste(america_small(24, 14), (1, 1)); i.save(f'{o.client}/United Statesicon.png', optimize=True)
    if o.preview:
        s = Image.new('RGB', (1600, 1200))
        for i, m in enumerate(pv): s.paste(m, (800 * (i % 2), 600 * (i // 2)))
        s.save(o.preview)

if __name__ == '__main__': main()
