"""Cameo cho Humvee (thuong, Elite), nang cap Drop Control va hai support power tha du.
Chay: python3 tools/make_drop_cameos.py <data.json> <humvee.png> <ggafdc.shp> <thu_muc_ra>
"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from make_orbital_cameos import G, H, W, Z, cloudy, finish, glow, paste, power, sprite, xx, yy

def sky(top, bot, seed, cl=.55, tone=(214, 224, 234)):
    a = cloudy(top, bot, seed, 10); n = cloudy((0, 0, 0), (0, 0, 0), seed + 40, 2)[..., 0]; m = np.clip((n + .15) * 1.6, 0, 1)[..., None] * cl; return a * (1 - m) + np.array(tone) * m

def chute(a, cx, cy, r, cols, load=0, sag=.62):
    """vom du chia mui, day treo xuong diem cx, cy + 2.1r"""
    o = Image.new('RGBA', (W, H)); q = ImageDraw.Draw(o); n = len(cols); y1 = cy + r * 2.0
    for i in range(n + 1): x = cx - r + 2 * r * i / n; q.line([(x * Z, cy * Z), (cx * Z, y1 * Z)], fill=(222, 228, 236, 255), width=2)
    u = (xx - cx) / r; v = (yy - cy) / (r * sag * 1.25); dome = (u**2 + v**2 < 1) & (yy < cy + r * .13 * abs(np.sin(np.pi * n * (np.arcsin(np.clip(u, -1, 1)) / np.pi + .5)))); g = np.clip(((np.arcsin(np.clip(u / np.sqrt(np.clip(1 - v**2, .02, 1)), -1, 1)) / np.pi + .5) * n).astype(int), 0, n - 1)
    lit = np.clip(1.12 - .34 * u - .30 * (v + 1), .45, 1.3); c = np.array(cols, float)[g] * lit[..., None]; b = Image.fromarray(a.clip(0, 255).astype(np.uint8)); b.paste(o, (0, 0), o); a = np.array(b, float); a[dome] = c[dome]; return a, y1

def soldier(a, x, y, s):
    o = Image.new('RGBA', (W, H)); q = ImageDraw.Draw(o); E = lambda u, v, a_, b_: q.ellipse([(x + (u - a_) * s) * Z, (y + (v - b_) * s) * Z, (x + (u + a_) * s) * Z, (y + (v + b_) * s) * Z], fill=(26, 32, 40, 255)); Ln = lambda p, w: q.line([((x + u * s) * Z, (y + v * s) * Z) for u, v in p], fill=(26, 32, 40, 255), width=max(2, int(w * s * Z)))
    E(0, -1.5, .75, .8); E(0, .6, 1.05, 1.6); Ln([(-1, 0), (-1.6, -2.2)], .6); Ln([(1, 0), (1.6, -2.2)], .6); Ln([(-.5, 2), (-1.0, 4.4)], .75); Ln([(.5, 2), (.8, 4.4)], .75); b = Image.fromarray(a.clip(0, 255).astype(np.uint8)); b.paste(o, (0, 0), o); return np.array(b, float)

def infantry():
    a = sky((44, 96, 160), (150, 190, 216), 4); wt, bl = (238, 241, 246), (46, 98, 196)
    for cx, cy, r in ((47, 8, 5.2), (9, 14, 6)): a, y = chute(a, cx, cy, r, [wt, bl, wt, bl, wt]); a = soldier(a, cx, y + 1.2, r / 9)
    a, y = chute(a, 28, 15, 12, [wt, bl, wt, bl, wt, bl, wt]); return soldier(a, 28, 32.6, 1.05)

def vehicle(car):
    a = sky((150, 104, 62), (228, 186, 118), 12, .5, (250, 222, 170)); tn, dk = (222, 214, 190), (128, 122, 96)
    for cx, cy, r in ((20, 11, 9.5), (40, 11, 9.5)): a, _ = chute(a, cx, cy, r, [tn, dk, tn, dk, tn], sag=.7)
    a, _ = chute(a, 30, 12, 11, [tn, dk, tn, dk, tn, dk, tn], sag=.8); return paste(a, car, 13.5, 21, 33)

def upgrade(im):
    a = sky((40, 74, 124), (120, 158, 192), 9, .4); b = im.crop(im.getbbox()); a = paste(a, b, 6, 0.5, 31)
    return a
def badge(p):
    """mui ten nang cap o goc phai, ve thang len pixel cuoi"""
    im = Image.open(p).convert('RGB'); q = im.load()
    for y in range(4, 16):
        for x in range(45, 57): q[x, y] = (214, 224, 234) if y in (4, 15) or x in (45, 56) else (14, 22, 34)
    for j, w in enumerate((0, 1, 2, 3)):
        for x in range(50 - w, 52 + w): q[x, 6 + j] = (255, 255, 255)
    for y in range(10, 14):
        for x in range(50, 52): q[x, y] = (255, 255, 255)
    im.quantize(255, method=Image.MEDIANCUT, dither=0).save(p)

def humvee(car):
    a = sky((92, 120, 150), (196, 176, 136), 17, .45, (226, 220, 204)); g = np.clip((yy - 24 - 1.6 * np.sin(xx * .16 + 1)) / 1.2, 0, 1)[..., None]; ground = cloudy((150, 122, 78), (104, 82, 52), 23, 60); a = a * (1 - g) + ground * g
    s = np.exp(-.5 * (((xx - 31) / 19)**2 + ((yy - 33) / 4)**2))[..., None]; a *= 1 - .6 * s; return paste(a, car, 4, 4, 52)

if __name__ == '__main__':
    dj, c, u, o = sys.argv[1:5]; cam = {int(k): v for k, v in json.load(open(dj))['cam'].items() if int(k) > 0}; ks = np.array(list(cam)); cs = np.array([cam[k] for k in ks], float); R = lambda n: open(f'assets/usa_t2/{n}.shp', 'rb').read()
    car = Image.open(c); finish(humvee(car), ['HUMVEE'], ks, cs, R('uapcic')[:32], f'{o}/uhmvic.shp')
    a, e, n = (bytearray(q) for q in (R('uapcic')[32:], R('uapcel')[32:], open(f'{o}/uhmvic.shp', 'rb').read())); [n.__setitem__(32 + i, e[i]) for i in range(len(a)) if a[i] != e[i]]; open(f'{o}/uhmvel.shp', 'wb').write(n)       # phu hieu Elite giong cac xe khac
    power(infantry(), 'AIRBORNE', f'{o}/usabic.pcx'); power(vehicle(car), 'VEHICLE DROP', f'{o}/usvdic.pcx'); power(upgrade(sprite(json.load(open(dj))['pal'], u, False)), 'DROP CONTROL', f'{o}/gafdcic.pcx'); badge(f'{o}/gafdcic.pcx')
