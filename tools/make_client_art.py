"""Banner cua client thu mod va ba nut tha quan trong tran. Chi dung hinh cua mod.
Chay: python3 tools/make_client_art.py <pal.json>   (pal.json: bang mau cong trinh, 256 mau RGB)
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
from make_orbital_cameos import H, W, Z, cloudy, glow, paste, power, sprite, xx, yy
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); A = lambda n: os.path.join(R, 'assets', n)
P = json.load(open(sys.argv[1])); P = P.get('pal', P) if isinstance(P, dict) else P
S = [sprite(P, A(n)) for n in ('usa_t1/ggarmy.shp', 'usa_t2/ggorbt.shp', 'usa_t3/gglrtc.shp', 'allied/ggafhq.shp')]; S = [i.crop(i.getbbox()) for i in S]

C = [i.crop((0, 0, i.width, min(78, i.height))) for i in S]; C = [i.crop(i.getbbox()) for i in C]; b = Image.new('RGBA', (sum(i.width for i in C) + 54, 78)); x = 0
for c in C: b.paste(c, (x, 78 - c.height), c); x += c.width + 18
b.save(os.path.join(R, 'client', 'banner.png'), optimize=True)

def out(a, s, n): power(a, s, os.path.join(R, 'mod', 'dev', n))
a = cloudy((20, 34, 62), (56, 84, 120), 4, 30); glow(a, np.exp(-.5 * (((xx - 30) / 16)**2 + ((yy - 20) / 10)**2)), (70, 110, 170), 1)
a = paste(a, S[1], 1, 5, 24); a = paste(a, S[2], 32, 0, 27); out(paste(a, S[0], 12, 13, 32), 'US BASE', 'ustbase.pcx')
def shape(a, f, col):
    o = Image.new('RGBA', (W, H)); f(ImageDraw.Draw(o), (8, 12, 20, 255), 1.1); f(ImageDraw.Draw(o), col, 0); q = Image.fromarray(a.clip(0, 255).astype(np.uint8)); q.paste(o, (0, 0), o); return np.array(q, float)
def chevron(q, c, d):
    for y in (8, 17, 26): q.polygon([((x + d) * Z, (v + d) * Z) for x, v in ((16, y + 7), (30, y), (44, y + 7), (44, y + 12), (30, y + 5), (16, y + 12))], fill=c)
a = cloudy((16, 30, 66), (34, 62, 112), 9, 26); glow(a, np.exp(-.5 * (((xx - 30) / 14)**2 + ((yy - 20) / 11)**2)), (50, 110, 210), 1); out(shape(a, chevron, (232, 238, 248, 255)), 'US ARMY', 'ustarmy.pcx')
# nut cua phe Chau Au: vong sao vang tren nen xanh (y tuong chung ve chau Au, tu ve)
def stars(q, c, d):
    for k in range(12):
        t = np.pi / 6 * k; x, y = 30 + 14.5 * np.sin(t) + d, 20 - 14.5 * np.cos(t) + d
        q.polygon([((x + r * np.sin(u)) * Z, (y - r * np.cos(u)) * Z) for r, u in ((3.1 if i % 2 == 0 else 1.35, np.pi / 5 * i) for i in range(10))], fill=c)
eu = lambda: cloudy((12, 22, 70), (26, 48, 118), 15, 24)
a = eu(); glow(a, np.exp(-.5 * (((xx - 30) / 12)**2 + ((yy - 20) / 10)**2)), (40, 90, 200), 1); a = shape(a, stars, (255, 208, 70, 255)); q = lambda q, c, d: [q.polygon([((x + d) * Z, (v + d) * Z) for x, v in ((21, y + 5), (30, y), (39, y + 5), (39, y + 9), (30, y + 4), (21, y + 9))], fill=c) for y in (12, 19)]
out(shape(a, q, (232, 238, 248, 255)), 'EU ARMY', 'eutarmy.pcx')
def fort(q, c, d): q.polygon([((x + d) * Z, (v + d) * Z) for x, v in ((21, 28), (21, 13), (24, 13), (24, 16), (28.5, 16), (28.5, 13), (31.5, 13), (31.5, 16), (36, 16), (36, 13), (39, 13), (39, 28), (33, 28), (33, 23), (31.5, 21), (28.5, 21), (27, 23), (27, 28))], fill=c)
a = eu(); glow(a, np.exp(-.5 * (((xx - 30) / 12)**2 + ((yy - 20) / 10)**2)), (40, 90, 200), 1); out(shape(shape(a, stars, (255, 208, 70, 255)), fort, (232, 238, 248, 255)), 'EU BASE', 'eutbase.pcx')
# nut cua phe Xo Viet: sao vang tren nen do sam, kem ba vach (quan) hoac phao dai (can cu)
def star(q, c, d): q.polygon([((x + r * np.sin(u) + d) * Z, (y - r * np.cos(u) + d) * Z) for x, y in ((30, 9.5),) for r, u in ((8.2 if i % 2 == 0 else 3.4, np.pi / 5 * i) for i in range(10))], fill=c)
def bars(q, c, d): [q.polygon([((x + d) * Z, (v + d) * Z) for x, v in ((17, y), (43, y), (43, y + 3), (17, y + 3))], fill=c) for y in (19, 24, 29)]
def keep(q, c, d): q.polygon([((x + d) * Z, (v + d) * Z) for x, v in ((17, 32), (17, 19), (21, 19), (21, 22), (28, 22), (28, 19), (32, 19), (32, 22), (39, 22), (39, 19), (43, 19), (43, 32), (33, 32), (33, 27), (27, 27), (27, 32))], fill=c)
for f, t, n in ((bars, 'SOVIET ARMY', 'svtarmy.pcx'), (keep, 'SOVIET BASE', 'svtbase.pcx')):
    a = cloudy((62, 10, 12), (120, 24, 20), 15, 26); glow(a, np.exp(-.5 * (((xx - 30) / 13)**2 + ((yy - 20) / 11)**2)), (190, 50, 30), .8); out(shape(shape(a, star, (255, 208, 70, 255)), f, (238, 232, 222, 255)), t, n)
a = cloudy((52, 28, 22), (92, 54, 36), 12, 26); r = np.hypot(xx - 30, (yy - 20)); m = lambda lo, hi: ((r >= lo) & (r < hi))[..., None]
for lo, hi, c in ((0, 4, (214, 40, 30)), (4, 8, (236, 232, 222)), (8, 12, (214, 40, 30)), (12, 16, (236, 232, 222)), (16, 17.2, (30, 14, 12))): a = np.where(m(lo, hi), np.array(c) * (1.06 - (xx + yy)[..., None] / 260), a)
out(a, 'TARGETS', 'ustdumy.pcx')
