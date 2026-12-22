"""Hieu ung tha tiep te va ba cameo cua Armory.
Chay: python3 tools/make_armory_art.py <data.json> <ggarmy.shp> <cameo_mau_dau_file.shp> <thu_muc_ra>
"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from vanilla_grade import load, save
from make_orbital_cameos import Z, W, H, G, xx, yy, cloudy, glow, paste, power, finish

FW, FH, N, LAND = 48, 220, 28, 12; CX, CY = FW // 2, FH // 2

def crate(d, x, y, k, chute, sway):
    """thung tiep te do nghieng, du trang; k la ti le"""
    P = lambda pts, c: d.polygon([((x + a * k) * 4, (y + b * k) * 4) for a, b in pts], fill=c)
    if chute:
        s = sway; top = -30
        for a in (-13, -5, 5, 13): d.line([((x + (a + s) * k) * 4, (y + (top + 6 - abs(a) * .1) * k) * 4), (x * 4, (y - 9 * k) * 4)], fill=(60, 60, 66, 255), width=3)
        d.pieslice([(x + (s - 15) * k) * 4, (y + (top - 9) * k) * 4, (x + (s + 15) * k) * 4, (y + (top + 21) * k) * 4], 180, 360, fill=(206, 208, 216, 255))
        for a, b, c in ((-15, -9, (150, 154, 170, 255)), (-3, 3, (150, 154, 170, 255)), (9, 15, (120, 124, 142, 255))): d.pieslice([(x + (s + a) * k) * 4, (y + (top - 9) * k) * 4, (x + (s + b) * k) * 4, (y + (top + 21) * k) * 4], 180, 360, fill=c)
        d.pieslice([(x + (s - 15) * k) * 4, (y + (top + 3) * k) * 4, (x + (s + 15) * k) * 4, (y + (top + 9) * k) * 4], 180, 360, fill=(84, 88, 104, 255))
    P([(-8, -4), (0, 0), (0, 8), (-8, 4)], (120, 112, 74, 255)); P([(0, 0), (8, -4), (8, 4), (0, 8)], (84, 78, 54, 255)); P([(-8, -4), (0, -8), (8, -4), (0, 0)], (166, 156, 108, 255))
    P([(-5.5, -.6), (-2.5, .9), (-2.5, 4.4), (-5.5, 2.9)], (236, 236, 236, 255)); P([(2, 2.6), (6, .6), (6, 2.2), (2, 4.2)], (232, 176, 60, 255)); P([(-1.3, -7.3), (1.3, -7.3), (1.3, -.7), (-1.3, -.7)], (70, 66, 50, 255))

def fx(P):
    """mot thung tiep te roi du roi mo dan; khong vong sang, khong hoat anh gan len don vi"""
    ok = np.array([i for i in range(32, 200) if not 96 <= i < 112 and not 192 <= i]); out = np.zeros((N, FH, FW), np.uint8); y, x = np.mgrid[0:FH, 0:FW]
    for f in range(N):
        im = Image.new('RGBA', (FW * 4, FH * 4)); q = f / LAND
        crate(ImageDraw.Draw(im), CX, CY - 62 * max(0, 1 - q) - 2, 1, q < 1, 2 * np.sin(q * 6))
        a = np.array(im.resize((FW, FH), Image.BOX), float); m = a[..., 3] > 128; c = a[..., :3][m] / (a[..., 3][m, None] / 255); o = out[f]
        o[m] = ok[((c[:, None] - P[ok][None])**2 @ np.array([.3, .5, .2])).argmin(1)]
        if f > N - 7: o[(x * 7 + y * 13 + x * y) % 7 < f - N + 7] = 0
    return out

def icon(level):
    """thung tiep te lon va mui ten len; cap 1 xanh thep, cap 2 vang"""
    lo, hi = (((14, 28, 58), (40, 74, 122)), ((58, 34, 8), (150, 98, 26)))[level]; a = cloudy(lo, hi, 5 + level, 30); g = ((60, 130, 230), (255, 170, 40))[level]
    glow(a, np.exp(-.5 * (((xx - 24) / 14)**2 + ((yy - 21) / 11)**2)), g, 1.2)
    for i in range(12): th = np.arctan2(yy - 21, xx - 24); a += ((np.abs(((th + i * np.pi / 6 + .2) % (2 * np.pi)) - np.pi) < .09) * 26.)[..., None] * np.array(g) / 255
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); B = Image.new('RGBA', (62 * 4, 74 * 4)); crate(ImageDraw.Draw(B), 31, 58, 1.28, True, 0)
    B = B.crop(B.getbbox()); h = 37; B = B.resize((int(B.width * h * Z / B.height), h * Z), Image.LANCZOS); im.paste(B, (int(24 * Z - B.width / 2), int(2 * Z)), B)
    c = ((150, 215, 255, 255), (255, 226, 96, 255))[level]; e = ((16, 50, 110, 255), (110, 54, 0, 255))[level]
    for n in range(2 + level):
        y0 = 26 - n * 8 + 3 * level; pts = [(48, y0 - 7), (56, y0 + 1), (56, y0 + 5.5), (48, y0 - 2), (40, y0 + 5.5), (40, y0 + 1)]
        d.polygon([(p * Z + 5, q * Z + 6) for p, q in pts], fill=(0, 0, 0, 170)); d.polygon([(p * Z, q * Z) for p, q in pts], fill=c, outline=e, width=4)
    glow(a, np.array(im)[..., 3] / 255., tuple(v * .5 for v in g), .8); o = Image.fromarray(a.clip(0, 255).astype(np.uint8)); o.paste(im, (0, 0), im); return np.array(o, float)

def building(P, shp):
    f = load(shp)[0]; live = load(shp.replace('.shp', '_a.shp'))[3]; f = np.where(live > 0, live, f)      # ghep mam ten lua
    im = np.zeros((*f.shape, 4)); t = (f >= 16) & (f < 32); q = P[f]; q[t] = np.array((52, 104, 214)) * ((32 - f[t]) / 16.)[:, None]; m = (f > 0) & (f != 12); im[m, :3] = q[m]; im[m, 3] = 255
    a = cloudy((44, 84, 150), (176, 200, 222), 3, 60); g = yy > 26; a[g] = (np.array((126, 116, 78)) * (1.05 - .5 * ((yy - 26) / 22))[..., None])[g]; a[g] += np.random.default_rng(2).normal(0, 5, (int(g.sum()), 1))
    b = Image.fromarray(im.clip(0, 255).astype(np.uint8), 'RGBA'); return paste(a, b.crop((68, 78, 198, 176)), 0, 0, 60) * 1.06

if __name__ == '__main__':
    dj, shp, h, o = sys.argv[1:5]; J = json.load(open(dj)); P = np.array(J['pal'], float); cam = {int(k): c for k, c in J['cam'].items() if int(k) > 0}; ks = np.array(list(cam)); cs = np.array([cam[k] for k in ks], float)
    save(f'{o}/ussupd.shp', fx(P)); finish(building(P, shp), ['ARMORY'], ks, cs, open(h, 'rb').read()[:32], f'{o}/usarmic.shp')
    power(icon(0), 'RESUPPLY', f'{o}/usrs1ic.pcx'); power(icon(1), 'RESUPPLY II', f'{o}/usrs2ic.pcx')
