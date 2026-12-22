"""Nan khoi bang ham khoang cach (SDF) va chup anh: dung cho cameo bo binh tu dung. x phai, y len, z ve phia nguoi xem."""
import numpy as np
from PIL import Image, ImageFilter

V = lambda *a: np.array(a, float)
N = lambda v: v / (np.linalg.norm(v) + 1e-9)
def rot(yaw=0, pitch=0, roll=0):
    a, b, c = np.radians([yaw, pitch, roll]); Y = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]]); X = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]]); Zr = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]]); return Y @ X @ Zr
def aim(d, up=(0, 1, 0)):
    """khung truc: x theo huong d"""
    x = N(V(*d)); z = N(np.cross(x, V(*up))); return np.stack([x, np.cross(z, x), z], 1)

# hinh co ban: tra ve (ham, tam, ban kinh bao)
def ell(c, r):
    c, r = V(*c), V(*r)
    def f(p): q = (p - c) / r; k = np.linalg.norm(q, axis=1); return np.where(k < 1e-6, -r.min(), k * (k - 1) / (np.linalg.norm(q / r, axis=1) + 1e-9))
    return f, c, r.max()
def cap(a, b, r1, r2=None):
    a, b = V(*a), V(*b); r2 = r1 if r2 is None else r2; ba = b - a; L = ba @ ba
    def f(p): h = np.clip((p - a) @ ba / L, 0, 1); return np.linalg.norm(p - a - h[:, None] * ba, axis=1) - (r1 + (r2 - r1) * h)
    return f, (a + b) / 2, L**.5 / 2 + max(r1, r2)
def box(c, h, r=.02, R=None):
    c, h = V(*c), V(*h); g = np.maximum(h - r, 1e-3)
    def f(p): q = p - c; q = q @ R if R is not None else q; q = np.abs(q) - g; return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - r
    return f, c, np.linalg.norm(h)
def cyl(a, b, r, e=.01, hole=0):
    a, b = V(*a), V(*b); ax = N(b - a); L = np.linalg.norm(b - a) / 2; m = (a + b) / 2
    def f(p):
        q = p - m; t = q @ ax; s = np.linalg.norm(q - t[:, None] * ax, axis=1); s = np.abs(s - (r + hole) / 2) - (r - hole) / 2 if hole else s - r
        d = np.stack([s, np.abs(t) - L], 1) + e; return np.linalg.norm(np.maximum(d, 0), axis=1) + np.minimum(d.max(1), 0) - e
    return f, m, np.hypot(L, r)
def cut(pr, g):
    """giu phan g(p) < 0"""
    f, c, r = pr; return (lambda p: np.maximum(f(p), g(p))), c, r

class Scene:
    def __init__(s): s.g = []
    def add(s, mat, *prims, k=0., R=None, c=(0, 0, 0), bump=0., bf=11.):
        R = np.eye(3) if R is None else R; c = V(*c); m = np.mean([q[1] for q in prims], 0); r = max(np.linalg.norm(q[1] - m) + q[2] for q in prims) + k; s.g.append((mat, prims, k, R, c, R @ m + c, r + bump, bump, bf))
    def dist(s, P, want=False):
        D = np.full(len(P), 9.); I = np.zeros(len(P), int)
        for i, (_, prims, k, R, c, m, r, bump, bf) in enumerate(s.g):
            b = np.linalg.norm(P - m, axis=1) - r; n = np.nonzero(b < np.minimum(D, .25))[0]; far = (b >= .25) & (b < D); D[far] = b[far]; I[far] = i
            if not len(n): continue
            Q = (P[n] - c) @ R; d = None
            for f, _, _ in prims:
                e = f(Q)
                if d is None: d = e
                elif k: h = np.clip(.5 + .5 * (d - e) / k, 0, 1); d = d * (1 - h) + e * h - k * h * (1 - h)
                else: d = np.minimum(d, e)
            if bump: d = d * .85 - bump * (1 - 2.4 * abs(noise3(Q * V(1, .62, 1), bf, 77)))                # nep vai
            u = d < D[n]; D[n[u]] = d[u]; I[n[u]] = i
        return (D, I) if want else D

def shoot(sc, bg, width=2.2, cx=0., cy=.10, eye=(0, .05, 7.), sun=(-.55, .75, .75), key=(1.18, 1.10, .98), amb=(.44, .52, .66), rim=(.55, .72, 1.0), step=60):
    H, W, _ = bg.shape; eye = V(*eye); y, x = np.mgrid[0:H, 0:W]; T = np.stack([(x + .5 - W / 2) / W * width + cx, (H / 2 - y - .5) / W * width + cy, np.zeros((H, W))], -1).reshape(-1, 3); d = T - eye; d /= np.linalg.norm(d, axis=1)[:, None]
    t = np.full(len(d), 4.6); live = np.arange(len(d)); hit = np.zeros(len(d), bool)
    for _ in range(step):
        q = sc.dist(eye + d[live] * t[live, None]); t[live] += q * .92; h = q < .0025; hit[live[h]] = 1; live = live[~h & (t[live] < 9.5)]
        if not len(live): break
    ix = np.nonzero(hit)[0]; P = eye + d[ix] * t[ix, None]; _, I = sc.dist(P, True); e = .004; n = sum(np.array(k)[None] * sc.dist(P + V(*k) * e)[:, None] for k in ((1, -1, -1), (-1, -1, 1), (-1, 1, -1), (1, 1, 1))); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
    sun = N(V(*sun)); sh = np.ones(len(P)); s = np.full(len(P), .03); O = P + n * .012; a = np.nonzero(n @ sun > 0)[0]
    for _ in range(26):
        if not len(a): break
        q = sc.dist(O[a] + sun * s[a, None]); sh[a] = np.minimum(sh[a], np.clip(q * 14 / s[a], 0, 1)); s[a] += np.clip(q, .02, .3); a = a[(s[a] < 2.6) & (sh[a] > .02)]
    ao = np.zeros(len(P))
    for h, w in ((.03, 1.), (.08, .8), (.18, .55), (.34, .3)): ao += w * np.clip(1 - sc.dist(P + n * h) / h, 0, 1)
    ao = np.clip(1 - ao * .42, .12, 1); col = np.zeros((len(P), 3)); sp = np.zeros(len(P)); gl = np.zeros(len(P)); em = np.zeros(len(P)); warm = np.zeros(len(P))
    for i, (mat, _, _, R, c, *_) in enumerate(sc.g):
        m = I == i
        if m.any(): r = mat((P[m] - c) @ R, n[m] @ R); col[m] = r[0]; sp[m], gl[m], em[m], warm[m] = r[1:]
    nd = n @ sun; dif = np.clip(nd, 0, 1) * sh; sky = .5 + .5 * n[:, 1]; hv = sun[None] - d[ix]; hv /= np.linalg.norm(hv, axis=1)[:, None]; sv = np.clip((n * hv).sum(1), 0, 1)**gl * sh * sp; fr = np.clip(1 + (n * d[ix]).sum(1), 0, 1)**3
    rl = d[ix] - 2 * (n * d[ix]).sum(1)[:, None] * n; env = np.clip(rl[:, 1] * 1.4 + .15, 0, 1)
    L = dif[:, None] * V(*key) + (sky * ao)[:, None] * V(*amb) + ((1 - sky) * ao)[:, None] * V(.26, .21, .16) + (warm * np.clip(1 - abs(nd - .12) * 3, 0, 1) * .12)[:, None] * V(1, .4, .25)
    c = col * L + (sv * 255)[:, None] * V(1, .97, .9) + ((env * sp * .22 + fr * ao * .30 * np.clip(n[:, 1] + .6, 0, 1)) * 255)[:, None] * V(*rim); c = c * (1 - em[:, None]) + col * em[:, None]
    A = np.zeros(H * W); A[ix] = 1; F = np.zeros((H * W, 3)); F[ix] = c; A = A.reshape(H, W); F = F.reshape(H, W, 3)
    dk = np.array(Image.fromarray((A * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)), float)[..., None] / 255; return np.where(A[..., None] > 0, F, bg * (1 - .28 * dk))

def noise3(p, f, seed=0):
    r = np.random.default_rng(seed); o = 0
    for i in range(6): o = o + np.sin(p @ (N(r.normal(size=3)) * f * (1 + .35 * i)) + r.uniform(0, 6.3))
    return o / 6
def flat(c, sp=.05, gl=12, em=0., warm=0., var=0., f=9):
    c = V(*c)
    def m(p, n): b = np.repeat(c[None], len(p), 0); b = b * (1 + var * noise3(p, f))[:, None] if var else b; return b, sp, gl, em, warm
    return m
