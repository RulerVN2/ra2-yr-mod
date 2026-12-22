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
a = cloudy((52, 28, 22), (92, 54, 36), 12, 26); r = np.hypot(xx - 30, (yy - 20)); m = lambda lo, hi: ((r >= lo) & (r < hi))[..., None]
for lo, hi, c in ((0, 4, (214, 40, 30)), (4, 8, (236, 232, 222)), (8, 12, (214, 40, 30)), (12, 16, (236, 232, 222)), (16, 17.2, (30, 14, 12))): a = np.where(m(lo, hi), np.array(c) * (1.06 - (xx + yy)[..., None] / 260), a)
out(a, 'TARGETS', 'ustdumy.pcx')
