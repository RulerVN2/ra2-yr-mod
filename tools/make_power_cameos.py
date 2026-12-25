"""Cameo chieu ho tro cua moi phe theo cach Mental Omega ve (docs/WORKFLOW.md): lay canh cua tools/blender/cameo_chieu.py va cameo_chieu2.py, them quang sang, net co, hat, ep ve mot tong mau roi in chu va khung.
Chay: python3 tools/make_power_cameos.py <normals.json, chua bang mau> <thu muc canh> <thu muc ra | - de ghi vao assets> [canh,...]
"""
import os, sys
import numpy as np
from PIL import Image
import make_cameos as M

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
#        ten in (| = xuong dong), tep, tong mau, do ep ve tong, do bao hoa, sang, quang sang, tia sang (tam x, y, do manh)      # canh MO doi chieu
CANH = {
    'recon':      ('RECON DRONE', 'pacific/pardr', (200, 214, 206), .10, .95, 1.10, .1, None),               # Scout Raven
    'cryo':       ('CRYO STRIKE', 'pacific/pacst', (110, 190, 255), .14, .95, 1.06, .3, None),               # Cryoshot
    'cryostorm':  ('CRYO STORM',  'pacific/pacsu', (190, 224, 250), .10, .90, 1.02, .2, None),               # Cryospear
    'rain':       ('ROCKET RAIN', 'pacific/parn', (240, 140, 80),  .12, .90, 1.08, .3, None),               # Rad Attack
    'grid':       ('POWER GRID',  'soviet/svgrd', (236, 176, 110), .22, .80, 1.10, .4, None),
    'overload':   ('OVERLOAD',    'soviet/svovd', (110, 146, 255), .15, .85, 1.10, .5, None),               # Overcharge
    'tankdrop':   ('TANK DROP',   'soviet/svtdp', (160, 186, 206), .10, .95, 1.04, .1, None),               # Tank Drop
    'terrordrop': ('TERROR DROP', 'soviet/svtrd', (186, 164, 156), .20, .60, 1.12, .2, None),               # Terror Drop
    'elitetrain': ('ELITE|TRAINING', 'soviet/svetr'),              # Elite Reserves
    'eftrain':    ('EFFICIENT|TRAINING', 'ebloc/ebtrn'),
    'reinforce':  ('REINFORCE',   'ebloc/ebrnf',  (120, 160, 220), .18, .90, 1.05, .3, None),               # Invulnerable
    'nukedrones': ('NUKE DRONES', 'ebloc/ebdrn',  (190, 190, 140), .12, .85, 1.02, .2, None),               # Rad Attack
    'minibots':   ('MINIBOTS',    'ebloc/ebmbt'),               # EMP Mines
    'enchant':    ('ENCHANTMENT', 'ebloc/ebenc', (190, 236, 60), .15, .90, 1.05, .3, None),             # Nuclear Path
    'resistance': ('RESISTANCE',  'latin/lttrn'),
    'flame':      ('FLAME TURRET', 'latin/ltftu'),               # Flame Tower
    'smoke':      ('SMOKE BOMBS', 'latin/ltsmk'),               # Smoke Bombs
    'ambush':     ('AMBUSH',      'latin/ltamb'),               # Motor Ambush
    'surge':      ('NAPALM SURGE', 'latin/ltsrg', (236, 120, 60),  .10, .90, 1.06, .2, None),               # Nuclear Path
    'wall':       ('WALL|DESTROYER', 'latin/ltwal'),             # Wallbuster
    'airborne':   ('AIRBORNE',    'allied/usab'),               # Airborne
    'vehdrop':    ('VEHICLE DROP', 'allied/usvd', (196, 190, 176), .08, .95, 1.04, .1, None),               # Tank Drop
    'overdrive':  ('OVERDRIVE',   'allied/eucov'),               # Chronoboost
    'rewind':     ('REWIND',      'allied/eucrw', (80, 150, 240),  .20, .90, 1.10, .5, None),               # Backwarp
    'shield':     ('FORCE SHIELD', 'allied/eufsh'),              # Force Shield
    'scan':       ('ORBITAL SCAN', 'usa_t2/ussc', (140, 164, 226), .20, .90, 1.05, .4, None),               # Satellite Scan
    'bomber':     ('BOMBER RUN',  'usa_t3/usbrn'),               # Black Widow, B-52
    'mark':       ('TARGET MARK', 'usa_t2/usmk',  (120, 190, 160), .12, .85, 1.12, .2, None),               # Target Painter
}
VIEN = {'reinforce': ((150, 208, 255), 1.35), 'enchant': ((236, 255, 130), .55)}      # quang sang quanh xe: mau, do manh; can mat na <canh>_m.png

def quang_vien(a, m, mau, k):
    """vien sang sat mep roi tan dan ra ngoai, khong phu len xe"""
    m = np.clip(m, 0, 1); gan = np.clip(M.soft(m, 3.2) * 2.8, 0, 1) * (1 - m); xa = np.clip(M.soft(m, 13) * 1.5, 0, 1) * (1 - m); f = np.clip(gan * 1. + xa * .75, 0, 1)[..., None] * min(k, 1); return a * (1 - f) + (np.array(mau, np.float32) * k + 20 * gan[..., None]) * f
def keo_vet(a, seed=3):
    """Rewind: mep trai mat dong ho bi keo thanh vet sang ngang, moi hang mot do dai"""
    g = np.random.default_rng(seed); o = a.copy(); h, w = a.shape[:2]; d = np.repeat(1 - 10**g.uniform(-2.35, -1.25, h // 5 + 1), 5)[:h, None]; b = np.repeat(g.uniform(.35, 1.25, h // 5 + 1), 5)[:h, None]; t = np.zeros((h, 3), np.float32)
    for x in range(w - 1, -1, -1): t = np.maximum(a[:, x] * (b if x < w * .62 else 1), t * d); o[:, x] = np.maximum(a[:, x], t * np.array((.75, .92, 1.)) if x < w * .6 else a[:, x])
    return o

# tranh cua chu mod (ban 121), 480x384 don vi: khung cat (trai, tren, rong; cao = rong * .8), gamma nang vung toi, do bao hoa. Cat sao cho chu the nam tren dai ten (hang 41; hai dong: 34)
TRANH = {
    'elitetrain': (24, 34, 432, .70, .74), 'eftrain': (10, 52, 330, .80, 1.25), 'resistance': (52, 30, 384, .66, 1.02), 'airborne': (62, 8, 400, .92, 1.0), 'ambush': (44, 36, 392, .56, 1.26),
    'flame': (36, 33, 436, .84, 1.08), 'minibots': (28, 16, 436, .80, 1.15), 'smoke': (10, 22, 470, .86, 1.10), 'wall': (40, 6, 400, .72, 1.05), 'overdrive': (16, 20, 450, .74, 1.0), 'shield': (38, 34, 404, .62, .95),
    'bomber': (46, 27, 366, .78, 1.12), 'cryo': (58, 0, 420, .80, 1.08), 'cryostorm': (32, 26, 424, .78, 1.12), 'recon': (6, 4, 468, .84, 1.10), 'rain': (44, 4, 428, .82, 1.08),
}
def tranh(n):
    x, y, w, ga, bao = TRANH[n]; im = Image.open(os.path.join(ROOT, 'tools', 'cameo_src', 'chieu', n + '.jpg')).convert('RGB'); k = im.width / 480; a = np.pad(np.asarray(im), ((0, 200), (0, 0), (0, 0)), mode='edge'); b = [int(v * k) for v in (x, y, x + w, y + w * .8)]
    a = np.asarray(Image.fromarray(a[b[1]:b[3], b[0]:b[2]]).resize((M.W, M.H), Image.LANCZOS), np.float32) / 255; l = (a @ M.V3(.3, .59, .11))[..., None]; a = a * ((l + 1e-3)**ga / (l + 1e-3)); l = (a @ M.V3(.3, .59, .11))[..., None]; return (l + (a - l) * bao).clip(0, 1) * 255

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
        ten, f, *k = CANH[n]; p = f'{ROOT}/assets/{f}ic.pcx' if out == '-' else f'{out}/{f.split("/")[1]}ic.pcx'
        if n in TRANH: M.finish(tranh(n), ten, p, net=70, mo=True); print(n, 'tranh', p.split('/')[-1]); continue
        doc = lambda q: Image.open(f'{d}/{q}.png').resize((M.W, M.H), Image.LANCZOS); a = np.asarray(doc(n).convert('RGB'))
        if n in VIEN: a = quang_vien(a.astype(np.float32), np.asarray(doc(n + '_m').convert('RGBA'), np.float32)[..., 3] / 255, *VIEN[n])
        if n == 'rewind': a = keo_vet(a.astype(np.float32))
        M.finish(hau_ky(a, *k, seed=i), ten, p, net=55, mo=True); print(n, p.split('/')[-1])
