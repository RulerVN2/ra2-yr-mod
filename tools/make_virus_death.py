"""Hoat anh linh trung dan cua Virus (InfDeath=8): xanh dan tu vet dan, co giat, phong len roi no thanh khi doc.
Dung chung cho moi loai bo binh nen linh khong mang net rieng va khong dung mau phe.
Chay: python3 tools/make_virus_death.py <palette.json> <thu_muc_ra>
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_infantry as M
from make_infantry import V, ry, rx, rz

N, GY = 44, 32
M.MAT.update(slime=(120, 190, 60), slime2=(78, 140, 40), toxic=(150, 198, 84), gas=(128, 176, 74), gas2=(98, 142, 58), dark=(52, 74, 34))
SICK, VEIN, PALE = np.array([112., 158, 66]), np.array([66., 98, 42]), np.array([158., 198, 100])

def figure(k):
    a = lambda x, y: float(np.clip((k - x) / (y - x), 0, 1)); shake = np.sin(k * 2.3) * a(6, 10) * (1 - a(29, 31)); sw = a(12, 29) ** 1.3; grab = a(1, 4)
    lean = -.28 * np.sin(np.pi * a(0, 4)) + .42 * a(5, 11) - .5 * a(17, 28) + .10 * shake; buck = a(5, 14)
    P = dict(hip=14.2 - 4.6 * buck + 1.6 * a(18, 28), feet=[(1.4 + .9 * buck, 2.4 + .8 * sw, 0), (-1.4 - 1.6 * buck, -2.4 - .8 * sw, 0)], lean=lean, twist=.16 * shake, nod=-.35 * a(16, 26) + .3 * a(4, 9) * (1 - a(16, 26)), look=.22 * shake)
    h = P['hip']; t = V(3.2 + 5 * lean, 1.6, h + 9.4); g = V(3.2 + 5 * lean, -1.6, h + 9.2); out = a(16, 24)            # om co, roi dang tay
    P['hands'] = [V(1.5, 5, 18) * (1 - grab) + grab * (t * (1 - out) + V(1 + shake, 11.5, h + 8.5 + 2.5 * shake) * out), V(2.5, -5, 17) * (1 - grab) + grab * (g * (1 - out) + V(1 - shake, -11.5, h + 8.5 - 2.5 * shake) * out)]
    f = M.soldier('usthnt', P); no = ('team', 'yellow', 'olive', 'lens', 'white', 'red')
    f.c = [c for c in f.c if c[-1] not in no]; f.b = [b for b in f.b if b[-1] not in no and not (b[-1] == 'slate2' and b[1][0] < 1.6)]
    g = 1 + .42 * sw + .05 * shake * sw; mid = V(0, 0, h + 5)
    f.c = [(mid + (p - mid) * (1 + .10 * sw), mid + (q - mid) * (1 + .10 * sw), r * (g if m in ('slate', 'skin', 'slate3') else 1 + .3 * sw), r2 * (g if m in ('slate', 'skin', 'slate3') else 1 + .3 * sw), m) for p, q, r, r2, m in f.c]
    f.b = [(mid + (c - mid) * (1 + .10 * sw), s * (1 + .12 * sw), R, d, m) for c, s, R, d, m in f.b]; front = -2 + 30 * a(2, 20)
    if sw > .05:                                                             # bung phong tron, dau va tay van tach rieng
        o = V(1.0 - 1.6 * sw, 0, h + 3.4); f.cap(o, o + V(0, 0, .8), 2.6 + 3.7 * sw + .35 * shake, 'slate', raw=True)
        if sw > .3:
            for u in np.random.default_rng(4).normal(0, 1, (8, 3)): q = o + (1.6 + 4.1 * sw) * u / np.linalg.norm(u); f.cap(q, q + V(0, 0, .2), .7 + .9 * sw, 'slate3', raw=True)      # buou
    def tint(p, base):                                                       # vung nhiem lan tu co ra
        d = np.linalg.norm(p - V(0, 0, h + 9), axis=1) + 1.6 * np.sin(p[:, 0] * 1.3 + p[:, 2]) ; w = np.clip((front - d) / 4, 0, 1)[:, None] * .92; n = M.noise(p * 1.4)
        c = np.where((n > 1.35)[:, None], VEIN, np.where((n < -1.75)[:, None], PALE, SICK)); return base * (1 - w) + (c * 1.02) * w
    f.tint = tint
    if k < 3: f.cap(V(3.4, -.8, h + 9), V(4.4 + k, -1.4 - k, h + 9.6), .9, 'toxic', .4, raw=True)            # dau dan
    for j in range(int(10 * a(9, 27))):                                      # giot nho
        r = np.random.default_rng(j); s = (k * .9 + j * 3.1) % 9; q = V(r.uniform(-4, 4), r.uniform(-6, 6), max(.5, h + 6 - s * 2.4)); f.cap(q, q - V(0, 0, .9), .62, 'slime', .4, raw=True)
    return f

def splat(k):
    """k: 0.. sau khi no"""
    f = M.Fig(); f.tint = lambda p, b: b; s = min(1, .35 + k / 4); fade = max(0, (k - 9) / 5)
    for j in range(13):
        r = np.random.default_rng(50 + j); an = r.uniform(0, 6.28); R = r.uniform(0, 9.5) * s; q = V(np.cos(an) * R, np.sin(an) * R, .1); w = (3.4 - R * .22) * (1 - .55 * fade)
        if w > .5: f.box(q, (w, w, .32), 'slime2' if j % 3 else 'slime', .32, raw=True)
    for j in range(20):                                                      # bui nhay vang ra
        r = np.random.default_rng(90 + j); an, v, u = r.uniform(0, 6.28), r.uniform(.8, 1.9), r.uniform(1.4, 3.2); z = 11 + u * k - .42 * k * k
        if z > .4: q = V(np.cos(an) * v * (k + 1), np.sin(an) * v * (k + 1), z); f.cap(q, q + V(0, 0, .6), 1.15 - .05 * k, ('slime', 'toxic', 'dark')[j % 3], raw=True)
    if k < 9:                                                                # khi doc: nhieu cum nho loang ngang roi thua dan
        for j in range(48):
            r = np.random.default_rng(20 + j); u = r.normal(0, 1, 3) * V(1, 1, .75); u /= np.linalg.norm(u); w = 3.6 - .3 * k + r.uniform(-.5, .5) - (.9 if j % 4 == 0 else 0)
            if w > .5 and r.uniform() > (k - 3) / 7: q = V(0, 0, 9 + .5 * k) + u * (6.2 + 1.9 * k ** .8) * r.uniform(.45, 1) * V(1, 1, .8); f.cap(q, q + V(0, 0, .6), w, ('gas', 'gas2', 'toxic')[j % 3], raw=True)
    e = min(k, 7); z = max(2.0, 17 + 2.2 * e - .8 * e * e); q = V(-1.1 * e, 1.5 * e, z); f.M = ry(-.5 * e) @ rx(.3 * e); f.o = q                        # mu roi lai
    f.cap((0, 0, 0), (0, 0, .5), 2.6, 'slate3'); f.box((1.6, 0, .2), (1.1, 2.1, .35), 'slate3', .3)
    for s_, j in ((1, 0), (-1, 1)): q = V(-.4 + j, 2.6 * s_, 1.0); f.cap(q, q + V(2.1, .4 * s_, -.1), 1.15, 'boot', 1.0, raw=True)      # doi ung
    return f

def shade_frame(i): return M.render_fig(figure(i) if i < 30 else splat(i - 30), 3, GY, fade=max(0, i - (N - 5)) * 3)

if __name__ == '__main__':
    M.setup(sys.argv[1])
    with Pool() as p: r = p.map(shade_frame, range(N), 1)
    M.write_shp(f'{sys.argv[2]}/usvirdie.shp', [a for a, _ in r] + [b for _, b in r]); print(2 * N)
