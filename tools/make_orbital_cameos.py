"""Cameo cho Orbital Uplink va hai support power. Can bang mau cameo va anh dung san (PNG trong suot).
Chay: python3 tools/make_orbital_cameos.py <data.json> <cong_trinh.png> <xe.png> <mau_dau_file.shp> <thu_muc_ra>
"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
G = dict(A='0110,1001,1111,1001,1001', B='1110,1001,1110,1001,1110', C='0111,1000,1000,1000,0111', D='1110,1001,1001,1001,1110', E='111,100,110,100,111', G='0111,1000,1011,1001,0111', I='1,1,1,1,1', K='1001,1010,1100,1010,1001', L='100,100,100,100,111',
         M='10001,11011,10101,10001,10001', N='1001,1101,1011,1001,1001', O='0110,1001,1001,1001,0110', P='1110,1001,1110,1000,1000', R='1110,1001,1110,1010,1001', S='0111,1000,0110,0001,1110', T='111,010,010,010,010', U='1001,1001,1001,1001,0110')
Z = 6; W, H = 60 * Z, 48 * Z
yy, xx = np.mgrid[0:H, 0:W] / Z

def cloudy(top, bot, seed, k=26):
    r = np.random.default_rng(seed); n = sum(w * np.array(Image.fromarray(r.random((max(2, o * 4 // 5), o)).astype(np.float32)).resize((W, H), Image.BICUBIC)) for o, w in ((5, 1), (11, .5), (23, .25)))
    n = (n - n.min()) / (n.max() - n.min()); t = (yy / 48)[..., None]; return np.array(top) * (1 - t) + np.array(bot) * t + (n[..., None] - .5) * k
def glow(a, m, c, s): a += np.array(Image.fromarray((m * 255).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s * Z)), float)[..., None] / 255 * np.array(c)
def paste(a, im, x, y, w):
    im = im.crop(im.getbbox()); h = im.height * w / im.width; im = im.resize((int(w * Z), int(h * Z)), Image.LANCZOS if w * Z < im.width else Image.NEAREST); o = Image.fromarray(a.clip(0, 255).astype(np.uint8)); o.paste(im, (int(x * Z), int(y * Z)), im); return np.array(o, float)

def building(im):
    a = cloudy((16, 26, 54), (70, 96, 140), 3, 40); r = np.random.default_rng(8)
    for _ in range(26): x, y = r.integers(0, W), r.integers(0, H // 2); a[y:y + 3, x:x + 3] += r.uniform(60, 170)
    glow(a, np.exp(-.5 * ((xx - 17.6) / .5)**2) * (yy < 5), (40, 160, 255), .9); glow(a, np.exp(-.5 * (((xx - 34) / 13)**2 + ((yy - 22) / 9)**2)), (70, 120, 190), 1); return paste(a, im.crop((38, 77, 144, 160)), 0, 1.5, 60) * 1.05
def scan():
    a = cloudy((4, 8, 22), (6, 14, 34), 5, 8); r = np.random.default_rng(2)
    for _ in range(30): x, y = r.integers(0, W), r.integers(0, H); a[y:y + 3, x:x + 3] += r.uniform(50, 190)
    d = np.hypot(xx - 34, yy - 65); m = d < 42; land = cloudy((0, 0, 0), (0, 0, 0), 11, 1)[..., 0] > .02; lit = np.clip((44 - d) / 22 + .35, 0, 1.1)[..., None]
    a = np.where(m[..., None], np.where(land[..., None], (104, 158, 92), (36, 100, 186)) * lit * 1.35, a); glow(a, ((d > 41) & (d < 43)).astype(float), (90, 170, 255), 1.1)
    sx, sy = 17, 9; t = (yy - sy) / 22; c = sx + t * 19; half = t * 10.5; cone = (t > 0.12) & (yy < 34 - .02 * (xx - 36)**2) & (abs(xx - c) < half); a += (cone * (.75 - .4 * t.clip(0, 1)))[..., None] * np.array((40, 170, 230)); edge = (t > .12) & (t < 1.05) & (abs(abs(xx - c) - half) < .35); a += edge[..., None] * np.array((90, 200, 230))
    e = np.hypot((xx - 36) / 10.5, (yy - 31.5) / 3.6); a += (abs(e - 1) < .09)[..., None] * np.array((190, 255, 255)); glow(a, (e < 1) * .8, (30, 130, 180), .8)
    o = Image.new('RGBA', (W, H)); q = ImageDraw.Draw(o); p = lambda *v: [z * Z for z in v]
    for s in (-1, 1):
        q.rectangle(p(-6.5 + s * 9, -3, 6.5 + s * 9 - (0 if s < 0 else 0), 3) if 0 else p(sx + (4 if s > 0 else -15), sy - 3.2, sx + (15 if s > 0 else -4), sy + 3.2), fill=(34, 78, 168, 255), outline=(170, 196, 230, 255), width=3)
        for i in range(1, 4): x = sx + s * (4 + i * 2.75); q.line(p(x, sy - 3.2, x, sy + 3.2), fill=(130, 164, 216, 255), width=2)
        q.line(p(sx + s * 4, sy, sx + s * 15, sy), fill=(130, 164, 216, 255), width=2)
    q.rectangle(p(sx - 3.2, sy - 4, sx + 3.2, sy + 4), fill=(204, 208, 220, 255)); q.rectangle(p(sx + .6, sy - 4, sx + 3.2, sy + 4), fill=(138, 142, 160, 255)); q.ellipse(p(sx - 2.6, sy + 2.6, sx + 2.6, sy + 6.2), fill=(236, 240, 248, 255)); q.ellipse(p(sx - 1.2, sy + 3.6, sx + 1.2, sy + 5.6), fill=(90, 230, 255, 255))
    o = o.rotate(-20, center=(sx * Z, sy * Z), resample=Image.BICUBIC); b = Image.fromarray(a.clip(0, 255).astype(np.uint8)); b.paste(o, (0, 0), o); return np.array(b, float)
def mark(im):
    a = cloudy((58, 70, 84), (92, 88, 80), 9, 34); a *= (1.15 - np.hypot((xx - 30) / 40, (yy - 20) / 34) * .75).clip(.2, 1.2)[..., None]; a = paste(a, im, 5, 5, 50) * 1.15
    a *= 1.1; cx, cy = 30, 20; d = np.hypot(xx - cx, yy - cy); th = np.arctan2(yy - cy, xx - cx)
    u, v = abs(xx - cx), abs(yy - cy); m = ((abs(u - 25) < .75) & (v < 17.7) & (v > 9) | (abs(v - 17) < .75) & (u < 25.7) & (u > 16) | (u < .55) & (v > 13) & (v < 17) | (v < .55) & (u > 20) & (u < 25)).astype(float)   # bon goc ngam va vach chi tam
    glow(a, m, (230, 10, 0), .8); a = np.where(m[..., None] > 0, (255, 24, 16), a); return a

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
    dj, b, v, h, o = sys.argv[1:6]; cam = {int(k): c for k, c in json.load(open(dj))['cam'].items() if int(k) > 0}; ks = np.array(list(cam)); cs = np.array([cam[k] for k in ks], float); hdr = open(h, 'rb').read()[:32]
    finish(building(Image.open(b)), ['UPLINK'], ks, cs, hdr, f'{o}/usorbic.shp'); finish(scan(), ['ORBITAL SCAN'], ks, cs, hdr, f'{o}/usscic.shp'); finish(mark(Image.open(v)), ['TARGET MARK'], ks, cs, hdr, f'{o}/usmkic.shp')
