"""Cameo cho Orbital Uplink va hai support power. Can bang mau cameo va sprite cong trinh.
Chay: python3 tools/make_orbital_cameos.py <data.json> <ggorbt.shp> <mau_dau_file.shp> <thu_muc_ra>
"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
G = dict(A='0110,1001,1111,1001,1001', B='1110,1001,1110,1001,1110', C='0111,1000,1000,1000,0111', D='1110,1001,1001,1001,1110', E='111,100,110,100,111', G='0111,1000,1011,1001,0111', I='1,1,1,1,1', K='1001,1010,1100,1010,1001', L='100,100,100,100,111',
         M='10001,11011,10101,10001,10001', N='1001,1101,1011,1001,1001', O='0110,1001,1001,1001,0110', P='1110,1001,1110,1000,1000', R='1110,1001,1110,1010,1001', S='0111,1000,0110,0001,1110', T='111,010,010,010,010', U='1001,1001,1001,1001,0110',
         H='1001,1001,1111,1001,1001', V='101,101,101,101,010', Y='101,101,010,010,010')
Z = 6; W, H = 60 * Z, 48 * Z
yy, xx = np.mgrid[0:H, 0:W] / Z

def cloudy(top, bot, seed, k=26):
    r = np.random.default_rng(seed); n = sum(w * np.array(Image.fromarray(r.random((max(2, o * 4 // 5), o)).astype(np.float32)).resize((W, H), Image.BICUBIC)) for o, w in ((5, 1), (11, .5), (23, .25)))
    n = (n - n.min()) / (n.max() - n.min()); t = (yy / 48)[..., None]; return np.array(top) * (1 - t) + np.array(bot) * t + (n[..., None] - .5) * k
def glow(a, m, c, s): a += np.array(Image.fromarray((m * 255).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s * Z)), float)[..., None] / 255 * np.array(c)
def paste(a, im, x, y, w):
    im = im.crop(im.getbbox()); h = im.height * w / im.width; im = im.resize((int(w * Z), int(h * Z)), Image.LANCZOS if w * Z < im.width else Image.NEAREST); o = Image.fromarray(a.clip(0, 255).astype(np.uint8)); o.paste(im, (int(x * Z), int(y * Z)), im); return np.array(o, float)

def sprite(P, shp, live=True, k=3):
    """khung nguyen ven cua cong trinh (ghep them hoat anh _a) thanh anh RGBA, mau phe xanh"""
    from vanilla_grade import load
    f = load(shp)[0 if live else k]
    if live: a = load(shp.replace('.shp', '_a.shp'))[k]; f = np.where(a > 0, a, f)
    P = np.array(P, float); im = np.zeros((*f.shape, 4)); t = (f >= 16) & (f < 32); q = P[f]; q[t] = np.array((52, 104, 214)) * ((32 - f[t]) / 16.)[:, None]; m = (f > 0) & (f != 12); im[m, :3] = q[m]; im[m, 3] = 255
    return Image.fromarray(im.clip(0, 255).astype(np.uint8), 'RGBA')

def building(im):
    a = cloudy((16, 26, 54), (70, 96, 140), 3, 40); r = np.random.default_rng(8)
    for _ in range(26): x, y = r.integers(0, W), r.integers(0, H // 2); a[y:y + 3, x:x + 3] += r.uniform(60, 170)
    glow(a, np.exp(-.5 * ((xx - 17.6) / .5)**2) * (yy < 5), (40, 160, 255), .9); glow(a, np.exp(-.5 * (((xx - 34) / 13)**2 + ((yy - 22) / 9)**2)), (70, 120, 190), 1); return paste(a, im.crop((46, 28, 154, 122)), 0, 1, 60) * 1.05
def power_scan():
    """mat dat nhin tu quy dao, vong quet loang ra tu diem sang; mot tong xanh thep"""
    X, Y = (xx - 30) / 1.0, (yy - 20) / .52; r = np.hypot(X, Y); th = np.arctan2(Y, X)
    rng = np.random.default_rng(21); a = cloudy((20, 28, 52), (34, 46, 80), 21, 60)
    gx, gy = (X + Y) / 9, (Y - X) / 9; ix, iy = np.floor(gx).astype(int), np.floor(gy).astype(int); tall = rng.random((64, 64))[ix % 64, iy % 64]; fx, fy = gx % 1, gy % 1   # khoi pho duoi mat dat
    block = (fx > .16) & (fy > .16) & (tall > .35); a += (block * (tall - .2) * 95)[..., None] * np.array((.8, .95, 1.3)); a -= (((fx < .16) | (fy < .16)) * 24)[..., None]
    sweep = ((th + 2.2) % (2 * np.pi)) / (2 * np.pi); a += ((r < 29) * sweep**4 * 120)[..., None] * np.array((.55, .95, 1.3))
    for q, g in ((10, .8), (19, .62), (28, .8)): glow(a, np.exp(-.5 * ((r - q) / .75)**2) * g, (80, 150, 235), .5); a += (np.exp(-.5 * ((r - q) / .5)**2) * g * 175)[..., None] * np.array((.8, 1, 1.1))
    a += (((abs(X) < .4) & (abs(Y) > 13) & (abs(Y) < 33) | (abs(Y) < .8) & (abs(X) > 13) & (abs(X) < 29)) * 95.)[..., None] * np.array((.8, 1, 1.1))
    glow(a, (r < 5.5) * 1., (190, 225, 255), 2.2); glow(a, (abs(X) < .7) * (yy < 20) * (yy / 20), (170, 215, 255), .7)
    for x, y in ((14, 14), (45, 26), (39, 11)): glow(a, (np.hypot(xx - x, yy - y) < 1.) * 1., (190, 240, 255), .45)
    return a
def power_mark():
    """anh nhiet: dang nghieng xe tang sang tren nen xanh toi, vong ngam do; chi hai mau"""
    a = cloudy((16, 50, 52), (10, 30, 36), 9, 34); glow(a, np.exp(-.5 * (((xx - 30) / 19)**2 + ((yy - 23) / 9)**2)), (6, 58, 44), 1); a[yy > 31.5] *= .55
    o = Image.new('RGBA', (W, H)); q = ImageDraw.Draw(o); P = lambda pts, c: q.polygon([(x * Z, y * Z) for x, y in pts], fill=c + (255,))
    A, B, C, D = (58, 150, 92), (112, 214, 128), (206, 255, 178), (16, 62, 48)
    P([(8, 26), (52, 26), (55, 28.5), (50, 34), (12, 34), (6, 29)], A)                                    # xich
    P([(7, 24), (49, 22), (56, 25.5), (53, 27), (8, 27)], B); P([(7, 24), (49, 22), (50, 23), (7, 25)], C)   # than
    P([(17, 16), (35, 15), (41, 19.5), (38, 22.6), (16, 23)], B); P([(17, 16), (35, 15), (36.5, 16.4), (17, 17.4)], C)   # thap phao
    P([(39, 17.8), (57, 15.6), (57, 17.4), (40, 20.2)], B); P([(39, 17.8), (57, 15.6), (57, 16.3), (39, 18.6)], C); P([(22, 13), (28, 12.7), (28.5, 15.5), (21.5, 15.8)], A)
    for x in range(14, 50, 7): q.ellipse([(x - 2.4) * Z, 28 * Z, (x + 2.4) * Z, 32.8 * Z], fill=D + (255,)); q.ellipse([(x - 1.1) * Z, 29.3 * Z, (x + 1.1) * Z, 31.5 * Z], fill=B + (255,))
    b = Image.fromarray(a.clip(0, 255).astype(np.uint8)); b.paste(o, (0, 0), o); a = np.array(b, float); a *= (1 - .13 * (np.floor(yy) % 2))[..., None]
    cy = 21; d = np.hypot(xx - 30, yy - cy); u, v = abs(xx - 30), abs(yy - cy)
    m = ((abs(d - 14.5) < .75) | (u < .6) & (v > 10) & (v < 18.5) | (v < .6) & (u > 10) & (u < 21) | (d < 1.1)).astype(float); glow(a, m, (190, 0, 0), .9); return np.where(m[..., None] > 0, (255, 46, 38), a)

def power(a, s, p):
    """nut support power: khung kinh vat sang, goc bo tron, luu PCX 256 mau voi bang mau rieng (Ares yeu cau 256 mau)"""
    a = np.array(Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((60, 48), Image.LANCZOS), float); a = ((a - 90) * 1.1 + 92).clip(0, 255)
    for j in range(38, 48): a[j] *= max(.22, 1 - (j - 37) / 4)
    y, x = np.mgrid[0:48, 0:60]; tint = np.array((150, 178, 205.))
    for m, k in ((y == 0, .62), (y == 1, .36), (y == 2, .16), (x == 59, .5), (x == 58, .28), (x == 0, .22), (y == 47, .0)): a[m] = a[m] * (1 - k) + tint * k
    a += (np.exp(-np.hypot(x - 2, y - 1.5)**2 / 7) * 190)[..., None]
    w = sum(len(G[c].split(',')[0]) + 1 if c != ' ' else 3 for c in s) - 1; px = (60 - w) // 2; pts = []
    for c in s:
        if c == ' ': px += 3; continue
        g = G[c].split(','); pts += [(41 + j, px + i, j) for j, l in enumerate(g) for i, b in enumerate(l) if b == '1']; px += len(g[0]) + 1
    for j, i, _ in pts: a[j + 1, min(59, i + 1)] = a[j + 1, min(59, i + 1)] * .2
    for j, i, r in pts: a[j, i] = 255 - 13 * r
    a = a.clip(0, 255); 
    for j, i in ((0, 0), (0, 59), (47, 0), (47, 59), (0, 58), (1, 59), (46, 59), (47, 58), (0, 1), (1, 0), (46, 0), (47, 1)): a[j, i] = (0, 0, 0)
    Image.fromarray(a.astype(np.uint8)).quantize(255, method=Image.MEDIANCUT, dither=0).save(p)

def finish(a, lines, ks, cs, hdr, p):
    a = np.array(Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((60, 48), Image.LANCZOS), float); a = np.clip((a - 100) * 1.12 + 100, 0, 255); y0 = 48 - 7 * len(lines)
    for j in range(y0 - 3, 48): a[j] *= max(.05, 1 - (j - y0 + 4) / 4)
    for n, s in enumerate(lines):
        w = sum(len(G[c].split(',')[0]) + 1 if c != ' ' else 3 for c in s) - 1; x = (60 - w) // 2
        for c in s:
            if c == ' ': x += 3; continue
            g = G[c].split(',')
            for j, l in enumerate(g):
                for i, b in enumerate(l):
                    if b == '1': a[y0 + n * 7 + j, x + i] = 255
            x += len(g[0]) + 1
    e = a.reshape(-1, 3); ix = ks[((e[:, None] - cs[None])**2).sum(-1).argmin(1)]; open(p, 'wb').write(hdr + ix.astype(np.uint8).tobytes())

if __name__ == '__main__':
    dj, b, h, o = sys.argv[1:5]; cam = {int(k): c for k, c in json.load(open(dj))['cam'].items() if int(k) > 0}; ks = np.array(list(cam)); cs = np.array([cam[k] for k in ks], float); hdr = open(h, 'rb').read()[:32]
    finish(building(sprite(json.load(open(dj))['pal'], b)), ['UPLINK'], ks, cs, hdr, f'{o}/usorbic.shp')
    power(power_scan(), 'ORBITAL SCAN', f'{o}/usscic.pcx'); power(power_mark(), 'TARGET MARK', f'{o}/usmkic.pcx')
