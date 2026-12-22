"""Cameo kieu anh chup: dung lai model o do phan giai cao, goc may thap va sat, nang that, troi va dat ngoai canh.
Chay: python3 tools/make_hero_cameo.py <data.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from PIL import Image, ImageFilter
import make_skyhammer as M
from make_orbital_cameos import G

S = 8; W, H = 60 * S, 48 * S

def blur(a, r):
    for ax in range(3):
        c = np.cumsum(np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(3)]), ax, dtype=np.float32); n = c.shape[ax]
        a = (np.take(c, range(2 * r + 1, n), ax) - np.take(c, range(0, n - 2 * r - 1), ax)) / (2 * r + 1)
    return a
def noise(shape, seed, ox, oy):
    r = np.random.default_rng(seed); o = np.zeros(shape); w = 1
    for k in range(5): o += w * np.array(Image.fromarray(r.random((oy * 2**k + 1, ox * 2**k + 1)).astype(np.float32)).resize(shape[::-1], Image.BICUBIC)); w *= .55
    return (o - o.min()) / (o.max() - o.min())

def surface(pal, vox):
    """diem be mat, phap tuyen muot, do khuat (AO), mau"""
    M.VOX = vox; C, (f, y), _ = M.truck(1); C = np.pad(C, 6); m = (C > 0).astype(np.float32); s = blur(blur(blur(m, 2), 1), 1); g = np.stack(np.gradient(s), -1); far = blur(m, 5)
    sf = np.zeros(m.shape, bool)
    for ax in range(3):
        for d in (1, -1): sf |= (m > 0) & (np.roll(m, d, ax) == 0)
    i, j, k = np.nonzero(sf); n = -g[i, j, k]; n[:, 0] *= -1; n /= np.linalg.norm(n, axis=1)[:, None] + 1e-6
    p = np.stack([f.max() - (i - 6) / vox, y.min() + (j - 6) / vox, (k - 6) / vox], 1); ao = np.clip(1.5 - 1.55 * far[i, j, k], .22, 1); return p, n, ao, C[i, j, k]

def shot(pal, yaw, el, dist, focal, aim, cx, cy, hz, vox=5):
    """anh nen va xe; nang tu trai tren phia sau may"""
    p, n, ao, c = surface(pal, vox); fw = -np.array([np.cos(el) * np.cos(yaw), np.cos(el) * np.sin(yaw), np.sin(el)]); rt = np.cross(fw, [0, 0, 1.]); rt /= np.linalg.norm(rt); up = np.cross(rt, fw)
    eye = np.array(aim) - fw * dist; sun = -fw * .55 + up * .95 - rt * .75; sun /= np.linalg.norm(sun)
    # bong do: chieu theo huong nang bang ban do do sau
    a1 = np.cross(sun, [0, 0, 1.]); a1 /= np.linalg.norm(a1); a2 = np.cross(sun, a1); u, v, dz = p @ a1, p @ a2, p @ sun; iu, iv = ((u - u.min()) * 2.6).astype(int), ((v - v.min()) * 2.6).astype(int); sm = np.full((iu.max() + 1, iv.max() + 1), -1e9); np.maximum.at(sm, (iu, iv), dz); lit = np.clip(1 - (sm[iu, iv] - dz - 1.1) / .9, 0, 1)
    # vat lieu
    base = pal[c].astype(float); team = (c >= 16) & (c < 32); glass = (c >= 192) & (c < 200); cy_ = c == 9; lamp = c == 33; steel = (c >= 40) & (c < 63); paint = (c >= 80) & (c < 96)
    gray = base @ [.3, .59, .11]; base[paint] = gray[paint, None] * np.array((.92, .97, 1.16)) * 1.12 + 8; base[team] = np.array((38, 84, 190)) * 1.1; base[steel] = gray[steel, None] * np.array((1, .98, .95)) * .85 + 10; base[glass] = (26, 36, 58); base[lamp] = (255, 246, 214); base[c == 181] = (232, 176, 40)
    wear = np.sin(p @ [1.9, 1.1, 2.3]) * np.sin(p @ [-1.3, 2.7, .7]) * np.sin(p @ [.6, -.8, 3.1]); base *= (1 + .10 * wear)[:, None]
    dust = np.clip((9 - p[:, 2]) / 9, 0, 1)[:, None] * .38; base = base * (1 - dust) + np.array((128, 100, 72)) * dust                  # bui dat duoi gam
    dif = np.clip(n @ sun, 0, 1) * lit; sky = .5 + .5 * n[:, 2]; hv = sun - fw; hv /= np.linalg.norm(hv); sp = np.clip(n @ hv, 0, 1); gl = np.where(glass, 1.6, np.where(steel, .5, .42))
    col = base * (dif[:, None] * np.array((1.22, 1.13, .98)) + (sky * ao)[:, None] * np.array((.40, .47, .60)) + ((1 - sky) * ao)[:, None] * np.array((.22, .17, .12))) + (sp**26 * lit * gl * 150)[:, None] * np.array((1, .97, .9))
    rim = np.clip(1 + n @ fw, 0, 1)**3 * ao * np.clip(n[:, 2] + .3, 0, 1); col += (rim * 60)[:, None] * np.array((.75, .9, 1.15)); col[cy_] = np.array((96, 226, 255)); col[lamp] = (255, 248, 220)
    # chieu phoi canh, ban do do sau
    q = p - eye; d = q @ fw; X = (cx * S + focal * S * (q @ rt) / d); Y = (cy * S - focal * S * (q @ up) / d)
    img = background(hz * S);         # chan troi ha thap hon that de thay troi
    r = int(np.ceil(focal * S / dist / vox * .62)); Zb = np.full((H, W), 1e9); L = np.zeros((H, W, 3)); em = np.zeros((H, W)); mk = np.zeros((H, W), bool); o = np.argsort(-d)
    for dx in range(-r, r + 1):
        for dy in range(-r, r + 1):
            x, yq = (X[o] + dx).astype(int), (Y[o] + dy).astype(int); k = (x >= 0) & (x < W) & (yq >= 0) & (yq < H); x, yq, w = x[k], yq[k], o[k]; t = np.full((H, W), 1e9); np.minimum.at(t, (yq, x), d[w]); z = d[w] <= t[yq, x]; x, yq, w = x[z], yq[z], w[z]; z = d[w] < Zb[yq, x] - 1e-6; x, yq, w = x[z], yq[z], w[z]; Zb[yq, x] = d[w]; L[yq, x] = col[w]; em[yq, x] = cy_[w] | lamp[w]; mk[yq, x] = 1
    # bong xe tren mat dat
    b = p - sun * (p[:, 2] / sun[2])[:, None]; q = b - eye; d = q @ fw; x, yq = (cx * S + focal * S * (q @ rt) / d).astype(int), (cy * S - focal * S * (q @ up) / d).astype(int); sh = np.zeros((H, W), np.uint8); k = (x >= 0) & (x < W) & (yq >= 0) & (yq < H); sh[yq[k], x[k]] = 255
    sh = np.array(Image.fromarray(sh).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(5)), float)[..., None] / 255; img *= 1 - .68 * sh
    a = np.array(Image.fromarray((mk * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)), float)[..., None] / 255; img = np.where(mk[..., None], L, img * (1 - a * .4))
    for s, g in ((5, .55), (14, .4)): img += np.array(Image.fromarray((em * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(s)), float)[..., None] / 255 * np.array((60, 170, 235)) * g
    return img

def background(hz):
    yy, xx = np.mgrid[0:H, 0:W].astype(float); t = np.clip(yy / max(hz, 1), 0, 1)[..., None]; a = np.array((74, 124, 184.)) * (1 - t) + np.array((196, 222, 238.)) * t
    n = noise((H, W), 12, 3, 9); c = np.clip((n - .44) * 3.2, 0, 1)[..., None] * (.55 + .45 * t); a = a * (1 - c) + np.array((244, 247, 250.)) * c
    h = hz - (12 + 26 * noise((1, W), 4, 6, 1)[0]); m = (yy > h) & (yy <= hz); a[m] = (np.array((112, 104, 84)) * (.72 + .5 * noise((H, W), 6, 20, 14))[..., None])[m]                                  # doi xa
    g = yy > hz; u = np.clip((yy - hz) / (H - hz), 0, 1); e = (np.array((176, 138, 104)) * (1 - u[..., None]) + np.array((120, 88, 62)) * u[..., None]) * (.70 + .6 * noise((H, W), 9, 5, 26))[..., None]; a[g] = e[g]; return a

def finish(img, s, p, elite=False):
    a = np.array(Image.fromarray(img.clip(0, 255).astype(np.uint8)).resize((60, 48), Image.LANCZOS).filter(ImageFilter.UnsharpMask(.7, 70, 0)), float); a = ((a - 112) * 1.10 + 110).clip(0, 255)
    a[41:] = a[41:] * .34 + np.array((40, 30, 22)) * .34; edge = np.array((222, 234, 248.))                                           # dai chu ban trong suot
    for sl, k in ((np.s_[1:47, 58:59], .22), (np.s_[1:47, 59:60], .45), (np.s_[0:1, 1:59], .30), (np.s_[1:47, 0:1], .22)): a[sl] = a[sl] * (1 - k) + edge * k
    y, x = np.mgrid[0:48, 0:60]; a += (np.exp(-np.hypot(x - 2.5, y - 1.5)**2 / 4) * 70)[..., None]
    if elite:
        for y0 in (3, 6, 9):                                            # ba vach nho goc trai
            for i in range(-4, 5):
                yk = y0 + (abs(i) + 1) // 2; a[yk + 2, 7 + i] = (30, 20, 0); a[yk, 7 + i] = (255, 230, 60); a[yk + 1, 7 + i] = (255, 200, 0)
    w = sum(len(G[c].split(',')[0]) + 1 if c != ' ' else 3 for c in s) - 1; px = (60 - w) // 2; P = []
    for c in s:
        if c == ' ': px += 3; continue
        g = G[c].split(','); P += [(42 + j, px + i, j) for j, l in enumerate(g) for i, b in enumerate(l) if b == '1']; px += len(g[0]) + 1
    for j, i, _ in P: a[min(47, j + 1), i] = a[j, i + 1] = (8, 6, 4)
    for j, i, r in P: a[j, i] = (255, 250, 242, 206, 176)[r]
    for j, i in ((0, 0), (0, 1), (1, 0), (0, 59), (0, 58), (1, 59), (47, 0), (47, 59), (46, 0), (46, 59), (47, 1), (47, 58)): a[j, i] = 0
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).quantize(255, method=Image.MEDIANCUT, dither=0).save(p)

if __name__ == '__main__':
    pal = np.array(json.load(open(sys.argv[1]))['pal']); o = sys.argv[2]; im = shot(pal, np.radians(-40), np.radians(19), 100, 95, (1, 0, 15), 30, 21.5, 16)
    Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(sys.argv[3]) if len(sys.argv) > 3 else None; finish(im, 'SKYHAMMER', f'{o}/usskyic.pcx'); finish(im, 'SKYHAMMER', f'{o}/usskyel.pcx', True)
