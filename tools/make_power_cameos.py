"""Cameo chieu ho tro cua moi phe theo cach Mental Omega ve (docs/WORKFLOW.md): lay canh cua tools/blender/cameo_chieu.py va cameo_chieu2.py, them quang sang, net co, hat, ep ve mot tong mau roi in chu va khung.
Chay: python3 tools/make_power_cameos.py <normals.json, chua bang mau> <thu muc canh> <thu muc ra | - de ghi vao assets> [canh,...]
"""
import os, sys
import numpy as np
from PIL import Image
import make_cameos as M

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
#        ten in, tep, tong mau, do ep ve tong, do bao hoa, sang, quang sang, tia sang (tam x, y, do manh)
CANH = {
    'grid':       ('POWER GRID',  'soviet/svgrd', (255, 176, 92),  .25, .95, 1.10, .5, None),
    'overload':   ('OVERLOAD',    'soviet/svovd', (104, 140, 255), .30, .90, 1.35, .9, None),
    'tankdrop':   ('TANK DROP',   'soviet/svtdp', (150, 172, 190), .10, 1.15, 1.06, .1, None),
    'terrordrop': ('TERROR DROP', 'soviet/svtrd', (214, 150, 122), .22, .85, 1.05, .25, None),
    'elitetrain': ('TRAINING',    'soviet/svetr', (255, 120, 60),  .12, .95, 1.10, .35, None),
    'eftrain':    ('TRAINING',    'ebloc/ebtrn',  (196, 190, 130), .20, .95, 1.05, .1, None),
    'reinforce':  ('REINFORCE',   'ebloc/ebrnf',  (120, 160, 220), .20, .95, 1.08, .45, None),
    'nukedrones': ('NUKE DRONES', 'ebloc/ebdrn',  (190, 206, 120), .15, 1.0, 1.02, .2, None),
    'minibots':   ('MINIBOTS',    'ebloc/ebmbt',  (120, 200, 130), .15, 1.0, 1.0, .2, None),
    'enchant':    ('ENCHANTMENT', 'ebloc/ebenc',  (190, 255, 70),  .45, .90, 1.05, .5, (.55, .50, .55)),
    'resistance': ('RESISTANCE',  'latin/lttrn',  (236, 176, 88),  .22, 1.0, 1.02, .15, None),
    'flame':      ('FLAME TURRET', 'latin/ltftu', (170, 176, 196), .06, 1.1, 1.08, .2, None),
    'smoke':      ('SMOKE BOMBS', 'latin/ltsmk',  (214, 178, 140), .15, .95, 1.06, .1, None),
    'ambush':     ('AMBUSH',      'latin/ltamb',  (96, 180, 104),  .15, .95, 1.12, .2, None),
    'surge':      ('NAPALM SURGE', 'latin/ltsrg', (255, 116, 36),  .10, .95, 1.06, .3, None),
    'wall':       ('WALL|DESTROYER', 'latin/ltwal',  (176, 170, 168), .06, 1.05, 1.06, .1, None),
    'airborne':   ('AIRBORNE',    'allied/usab',  (120, 176, 240), .08, 1.0, 1.0, .1, None),
    'vehdrop':    ('VEHICLE DROP', 'allied/usvd', (236, 186, 140), .10, 1.05, 1.08, .3, None),
    'chrono':     ('CHRONO SHIFT', 'allied/eucsh', (70, 150, 255), .15, 1.0, 1.25, .8, None),
    'overdrive':  ('OVERDRIVE',   'allied/eucov', (110, 160, 255), .12, .95, 1.05, .6, None),
    'rewind':     ('REWIND',      'allied/eucrw', (100, 210, 196), .15, .95, 1.05, .3, None),
    'shield':     ('FORCE SHIELD', 'allied/eufsh', (110, 160, 240), .12, 1.0, 1.10, .7, None),
    'scan':       ('ORBITAL SCAN', 'usa_t2/ussc', (70, 120, 220),  .08, 1.0, 1.10, .3, None),
    'mark':       ('TARGET MARK', 'usa_t2/usmk',  (110, 220, 120), .20, .90, 1.12, .5, None),
}

def hau_ky(a, tong, ep, bao, sang, quang, tia, seed=0):
    a = a.astype(np.float32); l = (a @ M.V3(.3, .59, .11))[..., None]; g = np.random.default_rng(seed); yy, xx = np.mgrid[0:M.H, 0:M.W].astype(np.float32)
    hue = l * np.array(tong, np.float32) / (np.array(tong) @ M.V3(.3, .59, .11)); a = l + (a - l) * bao; a = a * (1 - ep) + hue * ep                                                 # ep ve mot tong chu dao
    b = np.clip(a - 176, 0, None); q = sum(np.stack([M.soft(b[..., i], r) for i in range(3)], -1) * k for r, k in ((5, .9), (16, 1.1), (40, 1.2))); a = a + q * quang                       # quang sang quanh cho choi
    if tia:
        cx, cy, k = tia; dx, dy = xx - cx * M.W, yy - cy * M.H; t = np.arctan2(dy, dx); r = np.hypot(dx, dy) / M.W; f = sum(np.maximum(0, np.cos(t * n + p))**e * w for n, p, e, w in ((9, .4, 5, 1), (14, 1.9, 7, .8), (23, .7, 9, .5))); m = f * np.exp(-r / .55) * np.clip(r / .12, 0, 1); lum = (a @ M.V3(.3, .59, .11)) / 255
        a = a + (m * k * np.clip(lum * 1.6, .1, 1))[..., None] * np.array(tong, np.float32) * .8
    a = np.maximum(a, 0) * sang; m = a.max(-1, keepdims=True); a = a * np.where(m > 200, (200 + 55 * (1 - np.exp(-(m - 200) / 90))) / np.maximum(m, 1), 1) + 6; a = a + 20 * np.exp(-(a @ M.V3(.3, .59, .11))[..., None] / 40); a = M.paint(a.astype(np.float32), 4)                                                      # net co
    n = np.kron(g.normal(0, 1, (M.H // 8 + 1, M.W // 8 + 1)), np.ones((8, 8)))[:M.H, :M.W]; a = a * (1 + .022 * n[..., None]) + 1.2 * n[..., None]                                             # hat nhu tranh thu nho
    v = np.hypot((xx / M.W - .5) * 1.25, (yy / M.H - .45) * 1.1); return a * (1 - .5 * np.clip(v - .42, 0, 1))[..., None]                                              # toi nhe bon goc

if __name__ == '__main__':
    d, out = sys.argv[2:4]
    for i, n in enumerate(sys.argv[4].split(',') if len(sys.argv) > 4 else CANH):
        ten, f, *k = CANH[n]; a = np.asarray(Image.open(f'{d}/{n}.png').convert('RGB').resize((M.W, M.H), Image.LANCZOS)); p = f'{ROOT}/assets/{f}ic.pcx' if out == '-' else f'{out}/{f.split("/")[1]}ic.pcx'
        M.finish(hau_ky(a, *k, seed=i), ten, p, band=(74, 76, 82), dark=.66, net=55); print(n, p.split('/')[-1])
