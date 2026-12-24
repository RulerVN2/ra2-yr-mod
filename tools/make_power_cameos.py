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
    'grid':       ('POWER GRID',  'soviet/svgrd', (236, 176, 110), .22, .80, 1.10, .4, None),
    'overload':   ('OVERLOAD',    'soviet/svovd', (110, 146, 255), .15, .85, 1.10, .5, None),               # Overcharge
    'tankdrop':   ('TANK DROP',   'soviet/svtdp', (160, 186, 206), .10, .95, 1.04, .1, None),               # Tank Drop
    'terrordrop': ('TERROR DROP', 'soviet/svtrd', (186, 164, 156), .20, .60, 1.12, .2, None),               # Terror Drop
    'elitetrain': ('ELITE|TRAINING', 'soviet/svetr', (220, 70, 40), .15, .95, 1.10, .3, None),              # Elite Reserves
    'eftrain':    ('EFFICIENT|TRAINING', 'ebloc/ebtrn', (180, 180, 140), .10, .95, 1.10, .1, None),
    'reinforce':  ('REINFORCE',   'ebloc/ebrnf',  (120, 160, 220), .18, .90, 1.05, .3, None),               # Invulnerable
    'nukedrones': ('NUKE DRONES', 'ebloc/ebdrn',  (190, 190, 140), .12, .85, 1.02, .2, None),               # Rad Attack
    'minibots':   ('MINIBOTS',    'ebloc/ebmbt',  (150, 186, 160), .12, .90, 1.04, .1, None),               # EMP Mines
    'enchant':    ('ENCHANTMENT', 'ebloc/ebenc', (190, 236, 60), .15, .90, 1.05, .3, None),             # Nuclear Path
    'resistance': ('RESISTANCE',  'latin/lttrn',  (226, 170, 110), .10, .95, 1.08, .2, None),
    'flame':      ('FLAME TURRET', 'latin/ltftu', (200, 186, 170), .08, .95, 1.06, .1, None),               # Flame Tower
    'smoke':      ('SMOKE BOMBS', 'latin/ltsmk',  (206, 176, 160), .15, .80, 1.06, .1, None),               # Smoke Bombs
    'ambush':     ('AMBUSH',      'latin/ltamb',  (150, 160, 140), .10, .85, 1.08, .1, None),               # Motor Ambush
    'surge':      ('NAPALM SURGE', 'latin/ltsrg', (236, 120, 60),  .10, .90, 1.06, .2, None),               # Nuclear Path
    'wall':       ('WALL|DESTROYER', 'latin/ltwal', (190, 160, 150), .08, .90, 1.06, .3, None),             # Wallbuster
    'airborne':   ('AIRBORNE',    'allied/usab',  (150, 180, 214), .10, .90, 1.04, .1, None),               # Airborne
    'vehdrop':    ('VEHICLE DROP', 'allied/usvd', (196, 190, 176), .08, .95, 1.04, .1, None),               # Tank Drop
    'chrono':     ('CHRONO SHIFT', 'allied/eucsh', (150, 200, 240), .12, .90, 1.06, .5, None),              # Chronoshift
    'overdrive':  ('OVERDRIVE',   'allied/eucov', (90, 206, 230),  .15, .90, 1.05, .3, None),               # Chronoboost
    'rewind':     ('REWIND',      'allied/eucrw', (80, 150, 240),  .20, .90, 1.10, .5, None),               # Backwarp
    'shield':     ('FORCE SHIELD', 'allied/eufsh', (140, 176, 220), .12, .90, 1.04, .2, None),              # Force Shield
    'scan':       ('ORBITAL SCAN', 'usa_t2/ussc', (140, 164, 226), .20, .90, 1.05, .4, None),               # Satellite Scan
    'mark':       ('TARGET MARK', 'usa_t2/usmk',  (120, 190, 160), .12, .85, 1.12, .2, None),               # Target Painter
}
VIEN = {'reinforce': ((150, 208, 255), 1.35), 'overdrive': ((120, 246, 255), 1.15), 'enchant': ((236, 255, 130), .55)}      # quang sang quanh xe: mau, do manh; can mat na <canh>_m.png

def quang_vien(a, m, mau, k):
    """vien sang sat mep roi tan dan ra ngoai, khong phu len xe"""
    m = np.clip(m, 0, 1); gan = np.clip(M.soft(m, 3.2) * 2.8, 0, 1) * (1 - m); xa = np.clip(M.soft(m, 13) * 1.5, 0, 1) * (1 - m); f = np.clip(gan * 1. + xa * .75, 0, 1)[..., None] * min(k, 1); return a * (1 - f) + (np.array(mau, np.float32) * k + 20 * gan[..., None]) * f
def keo_vet(a, seed=3):
    """Rewind: mep trai mat dong ho bi keo thanh vet sang ngang, moi hang mot do dai"""
    g = np.random.default_rng(seed); o = a.copy(); h, w = a.shape[:2]; d = np.repeat(1 - 10**g.uniform(-2.35, -1.25, h // 5 + 1), 5)[:h, None]; b = np.repeat(g.uniform(.35, 1.25, h // 5 + 1), 5)[:h, None]; t = np.zeros((h, 3), np.float32)
    for x in range(w - 1, -1, -1): t = np.maximum(a[:, x] * (b if x < w * .62 else 1), t * d); o[:, x] = np.maximum(a[:, x], t * np.array((.75, .92, 1.)) if x < w * .6 else a[:, x])
    return o

def may(co, seed, keo=1.):
    """nhieu khoi muot 0..1 cung co anh"""
    g = np.random.default_rng(seed); o = 0
    for i in range(5): n = int(co * 2**i) + 2; o = o + np.asarray(Image.fromarray((g.random((max(2, int(n * keo)), n)) * 255).astype(np.uint8)).resize((M.W, M.H), Image.BICUBIC), np.float32) / 255 * .5**i
    return (o - o.min()) / np.ptp(o)
def phuc_kich():
    """Ambush: ba Camaleon (tranh cua tac gia mod) buoc ra tu man khoi trong rung; mat na tools/cameo_src/camaleon_mask.png"""
    src = os.path.join(ROOT, 'tools', 'cameo_src'); t, m = Image.open(f'{src}/camaleon.jpg').convert('RGB'), Image.open(f'{src}/camaleon_mask.png').convert('L'); W, H = M.W, M.H; y = np.mgrid[0:H, 0:W][0] / H; k = may(3, 5)[..., None]; a = np.array((150, 164, 150), np.float32) * (1.12 - .42 * y[..., None]) * (.72 + .5 * k)
    la = np.clip((may(7, 11, 1.6) - .56) * 9, 0, 1) * np.clip(1.25 - 1.5 * y, 0, 1); a = a * (1 - .62 * la[..., None]) + np.array((34, 50, 34)) * .62 * la[..., None]                                            # tan la mo phia sau
    def nguoi(cx, dinh, cao, lat, mo):
        nonlocal a
        s = cao * H / 384; q = (int(480 * s), int(384 * s)); f, g = t.resize(q, Image.LANCZOS), m.resize(q, Image.LANCZOS); v = 255
        if lat: f, g = f.transpose(Image.FLIP_LEFT_RIGHT), g.transpose(Image.FLIP_LEFT_RIGHT)
        L, G = Image.new('RGB', (W, H)), Image.new('L', (W, H)); o = (int(cx * W - q[0] * (.45 if lat else .55)), int(dinh * H - 24 * s)); L.paste(f, o); G.paste(g, o); L, G = np.asarray(L, np.float32) * 1.22 + 10, np.asarray(G, np.float32)[..., None] / 255; L = L * (1 - mo) + np.array((158, 168, 154)) * mo; a = a * (1 - G) + L * G
    def khoi(seed, duoi, day): nonlocal a; f = np.clip((may(4, seed) - .42 + (y - duoi) * 1.5) * 2.4, 0, 1)[..., None] * day; a = a * (1 - f) + np.array((196, 200, 188), np.float32) * (.82 + .3 * may(6, seed + 1)[..., None]) * f
    nguoi(.17, .20, .82, False, .30); nguoi(.86, .17, .82, True, .30); khoi(3, .92, .75); nguoi(.52, .05, 1.12, False, 0); khoi(8, 1.16, .8); return a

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
        ten, f, *k = CANH[n]; doc = lambda q: Image.open(f'{d}/{q}.png').resize((M.W, M.H), Image.LANCZOS); a = phuc_kich() if n == 'ambush' else np.asarray(doc(n).convert('RGB')); p = f'{ROOT}/assets/{f}ic.pcx' if out == '-' else f'{out}/{f.split("/")[1]}ic.pcx'
        if n in VIEN: a = quang_vien(a.astype(np.float32), np.asarray(doc(n + '_m').convert('RGBA'), np.float32)[..., 3] / 255, *VIEN[n])
        if n == 'rewind': a = keo_vet(a.astype(np.float32))
        M.finish(hau_ky(a, *k, seed=i), ten, p, net=55, mo=True); print(n, p.split('/')[-1])
