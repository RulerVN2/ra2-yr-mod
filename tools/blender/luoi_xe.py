"""Do nghe dung xe bang luoi Blender (vat canh, khoi duc tron, mat xich that) roi doi sang voxel cua game. Moi xe mot tep: rhino.py, bulldog.py, groza.py...
Can: pip install bpy==5.3.1. Tham so dong lenh chung: <normals.json> <unit.pal> <thu muc ra> <than|thap|thanthap> <bang sang .npy: [bac sang VPL][mau] -> do sang>; don vi: game, X = truoc"""
import warnings; warnings.filterwarnings('ignore')
import bpy, bmesh, sys, json, math, struct, os
import numpy as np
from math import sin, cos, pi, radians as rad
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
bpy.ops.wm.read_factory_settings(use_empty=True)
#            mau goc (do theo bang mau xe Soviet cua mod), do nhiem ban
MAT = dict(thep=('o', 72, 1), sang=('o', 108, 1), toi=('o', 54, 1), gach=('g', 74, .8), xam=('g', 88, .7), den=('g', 30, .3), xich=('g', 48, .9), luoi=('g', 10, 0), go=('w', 88, .8), nong=('g', 60, .5), phe=('t', 0, .6), sao=('y', 0, 0), den_pha=('y', 0, 0), kinh=('y', 0, 0), do=('y', 0, 0), bat=('o', 92, .5),
    # Dong Minh, do theo MO: mat tren xanh lam dam, hong xam sang
    vo=('b', 76, .6), vosang=('b', 112, .6), votoi=('b', 56, .6), dong=('w', 104, .3), su=('s', 118, .2), lam=('y', 0, 0), vang=('y', 0, 0))      # dai mau: o o-liu, g xam trung tinh, w go, t mau phe, b thep Dong Minh, s su cach dien xanh nhat
P = []                                                                 # (tam giac, phap tuyen tung dinh, vat lieu)
def push(bm, mat, bev=0, smooth=34, M=None, seg=2):
    if M is not None: bmesh.ops.transform(bm, matrix=M, verts=bm.verts)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bev:
        e = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > rad(28)]; bmesh.ops.bevel(bm, geom=e, offset=bev, segments=seg, profile=.5, affect='EDGES', clamp_overlap=True)
    bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update()
    for f in bm.faces:
        if f.calc_area() < 1e-7: continue
        n = []
        for l in f.loops:
            s = Vector()
            for g in l.vert.link_faces:
                if g.normal.dot(f.normal) > cos(rad(smooth)): s += g.normal * g.calc_area()
            n.append(s.normalized() if s.length > 0 else f.normal)
        P.append(([v.co.copy() for v in f.verts], n, mat))
    bm.free()
def loft(rings, cap=True):
    bm = bmesh.new(); V = [[bm.verts.new(p) for p in r] for r in rings]; n = len(rings[0])
    for a, b in zip(V, V[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if cap: bm.faces.new(V[0]); bm.faces.new(V[-1])
    return bm
def hop(mat, c, d, bev=.25, rz=0, ry=0, taper=(1, 1)):                # hop tam c kich thuoc d, vat canh, xoay
    x, y, z = (v / 2 for v in d); q = [(1, 1), (-1, 1), (-1, -1), (1, -1)]; bm = loft([[(a * x, b * y, -z) for a, b in q], [(a * x * taper[0], b * y * taper[1], z) for a, b in q]])
    push(bm, mat, min(bev, min(d) * .3), M=Matrix.Translation(c) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(ry, 4, 'Y'))
def tron(mat, a, b, prof, n=24, bev=0):                               # vat tien tron tu a den b, prof = [(t, r)...]
    a, b = Vector(a), Vector(b); d = b - a; q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); push(loft([[(max(r, .01) * cos(i * 2 * pi / n), max(r, .01) * sin(i * 2 * pi / n), t * d.length) for i in range(n)] for t, r in prof]), mat, bev, M=Matrix.Translation(a) @ q)
def ong(mat, a, b, r, n=14): tron(mat, a, b, [(0, r), (1, r)], n)
def ban(mat, pts, y0, y1, bev=.3): push(loft([[(x, y0, z) for x, z in pts], [(x, y1, z) for x, z in pts]]), mat, bev)      # bien dang canh ben keo theo be ngang
def day(mat, pts, r):                                                  # day cap
    for a, b in zip(pts, pts[1:]): ong(mat, a, b, r, 8)
def sao(mat, M, r, t=.35): push(loft([[((r if i % 2 == 0 else r * .42) * sin(i * pi / 5), (r if i % 2 == 0 else r * .42) * cos(i * pi / 5), z) for i in range(10)] for z in (-t, t)]), mat, 0, M=M)

def xich(s, F, r0, z0, y, w, n=54, banh=(), rb=4.4, yb=0, dan=3.3, mat='bat', phu='den', guoc=True):
    """mot bang xich ben s: tung mat xich co guoc nhon chay quanh vong dai 2F, banh ti long chao o cac toa do banh, hai banh dan o dau"""
    loop = [(-F, z0 - r0), (F, z0 - r0)]
    for t in np.linspace(-pi / 2, pi / 2, 9): loop.append((F + r0 * cos(t), z0 + r0 * sin(t)))
    for t in np.linspace(pi / 2, 3 * pi / 2, 9): loop.append((-F + r0 * cos(t), z0 + r0 * sin(t)))
    Q = np.array(loop + loop[:1]); dl = np.hypot(*np.diff(Q, axis=0).T); c = np.r_[0, dl.cumsum()]; at = lambda u: (np.interp(u % c[-1], c, Q[:, 0]), np.interp(u % c[-1], c, Q[:, 1]))
    for i in range(n):
        u = (i + .5) / n * c[-1]; x, z = at(u); x2, z2 = at(u + .3); a = -math.atan2(z2 - z, x2 - x)
        hop('xich', (x, s * y, z), (c[-1] / n * .8, w, 1.2), .15, ry=a)
        if not guoc: continue
        o = Vector((x, z)) - Vector((np.clip(x, -F, F), z0)); o = o.normalized() * .7; hop('xam', (x + o.x, s * y, z + o.y), (.7, w + .2, .6), 0, ry=a)
    ban('den', [(-F, z0 - r0 + .7), (F, z0 - r0 + .7), (F + r0 - .8, z0), (F, z0 + r0 - .7), (-F, z0 + r0 - .7), (-F - r0 + .8, z0)], s * (y - w / 2 + .6), s * (y + w / 2 - 1.2), 0); e = y + w / 2 + yb
    for f in banh:
        tron(phu, (f, s * (e - 3.4), z0 - r0 + rb), (f, s * e, z0 - r0 + rb), [(0, rb), (.86, rb), (1, rb - .3)], 26); tron(mat, (f, s * (e - .9), z0 - r0 + rb), (f, s * (e + .8), z0 - r0 + rb), [(0, rb * .8), (.55, rb * .79), (.62, rb * .66), (.4, rb * .55), (.4, rb * .35), (.7, rb * .34), (1, rb * .27)], 26)
    for f in (-F, F):
        tron(mat, (f, s * (e - 3.4), z0), (f, s * (e + .4), z0), [(0, dan), (.8, dan), (.84, dan * .57), (1, dan * .4)], 20)
        for k in range(9): a = k * 2 * pi / 9; hop('xam', (f + dan * 1.05 * cos(a), s * (e - .6), z0 + dan * 1.05 * sin(a)), (1.2, 1, .9), .1, ry=-a)
def tam(mat, M, w, h, d, bev=.25, k=1.): push(loft([[(x * w / 2 * q, y * h / 2 * q, z) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for q, z in ((1, -.6), (k, d))]), mat, bev, M=M)    # tam op tren mat nghieng, M dat tam va huong (z ra ngoai)
def dat(p, n, u=(1, 0, 0)): n = Vector(n).normalized(); u = Vector(u); u = (u - n * u.dot(n)).normalized(); v = n.cross(u); return Matrix(((u.x, v.x, n.x, p[0]), (u.y, v.y, n.y, p[1]), (u.z, v.z, n.z, p[2]), (0, 0, 0, 1)))
def quat(c, r, n=5, mat='xam'):
    x, y, z = c; tron(mat, (x, y, z - .6), (x, y, z + .5), [(0, r), (1, r * .95)], 26); tron('luoi', (x, y, z - .2), (x, y, z + .58), [(0, r * .8), (1, r * .8)], 26)
    for k in range(n): a = k * 2 * pi / n + .2; hop(mat, (x + r * .44 * cos(a), y + r * .44 * sin(a), z + .65), (r * .7, .9, .5), 0, rz=a)
    tron('vosang' if mat == 'votoi' else mat, (x, y, z + .3), (x, y, z + 1.2), [(0, r * .27), (1, r * .2)], 12)

# ---- luoi -> voxel
VOX = 138 / 67.; nn = np.array(json.load(open(sys.argv[1]))['nn']); PAL = np.frombuffer(open(sys.argv[2], 'rb').read(), np.uint8).reshape(256, 3).astype(float) * 255 / 63; OUT = sys.argv[3]
def voxel(name, mn, dim, tl=1., bun=False, ph_=98, VOX=VOX):
    """tl: phong ca xe; bun: bui dat bam phan duoi; ph_: do sang mau phe"""
    for i_, (t_, n_, m_) in enumerate(P): P[i_] = ([v * tl for v in t_], n_, m_)
    mn = np.array(mn); dim = np.array(dim); tri = np.array([[v[:] for v in t] for t, _, _ in P]); nor = np.array([[v[:] for v in n] for _, n, _ in P]); names = list(MAT); mt = np.array([names.index(m) for _, _, m in P]); area = np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1) / 2
    cnt = np.maximum(1, np.ceil(area / (.22 / VOX)**2 * 1.5)).astype(int); idx = np.repeat(np.arange(len(tri)), cnt); g = np.random.default_rng(1); u, v = g.random((2, len(idx))); f = u + v > 1; u[f], v[f] = 1 - u[f], 1 - v[f]; w = 1 - u - v; B = np.stack([w, u, v], 1)[..., None]
    X = (tri[idx] * B).sum(1); Nn = (nor[idx] * B).sum(1); Nn /= np.maximum(np.linalg.norm(Nn, axis=1), 1e-6)[:, None]
    # bo diem nam trong ruot khoi khac: ban tia, mat sau gap truoc la dang o trong
    bvh = BVHTree.FromPolygons([tuple(p) for p in tri.reshape(-1, 3)], [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(len(tri))], all_triangles=True)
    K = np.floor((X - mn) * VOX - 1e-6).astype(int); ok = ((K >= 0) & (K < dim)).all(1); assert ok.mean() > .995, ok.mean(); X, Nn, K, idx = X[ok], Nn[ok], K[ok], idx[ok]
    key = K[:, 0] * 1000000 + K[:, 1] * 1000 + K[:, 2]; o = np.argsort(key, kind='stable'); key, X, Nn, K, idx = key[o], X[o], Nn[o], K[o], idx[o]; st = np.r_[0, np.nonzero(np.diff(key))[0] + 1, len(key)]
    dirs = g.normal(size=(24, 3)); dirs /= np.linalg.norm(dirs, axis=1)[:, None]; D = [Vector(d) for d in dirs]; res = []; SM = np.zeros(tuple(dim + 6), bool); SM[tuple((K + 3).T)] = True
    for a, b in zip(st, st[1:]):
        # diem dai dien: phia ngoai cung theo phap tuyen; vat lieu chi tiet dat sau de len truoc
        m = a + int(np.argmax(idx[a:b])); part = np.abs(Nn[a:b] @ Nn[m]) > .5; q = Nn[a:b][part]; q = np.where((q @ Nn[m])[:, None] < 0, -q, q).mean(0); q /= max(np.linalg.norm(q), 1e-6); c = Vector(X[m] + q * .35); s = t = 0.
        for d in D:
            z = d.dot(Vector(q))
            if z < 0: d, z = -d, -z
            h = bvh.ray_cast(c, d, 9); t += z
            if h[0] is None: s += z
            else: s += z * min(1, h[3] / 9)**1.2 * .8
        res.append((K[a], mt[idx[m]], q, s / t, X[m]))
    KK = np.array([r[0] for r in res]); M = np.array([r[1] for r in res]); Q = np.array([r[2] for r in res]); AO = np.array([r[3] for r in res]); XX = np.array([r[4] for r in res])
    keep = AO > .02; KK, M, Q, AO, XX = KK[keep], M[keep], Q[keep], AO[keep], XX[keep]
    # go bat sang: mat do dac quanh voxel thap = canh loi
    pts = {tuple(k): i for i, k in enumerate(KK)}; near = np.zeros((len(KK), 3)); c = np.zeros(len(KK))
    for dx in (-2, -1, 0, 1, 2):
        for dy in (-2, -1, 0, 1, 2):
            for dz in (-2, -1, 0, 1, 2):
                j = np.array([pts.get((k[0] + dx, k[1] + dy, k[2] + dz), -1) for k in KK.tolist()]); h = j >= 0; near[h] += (dx, dy, dz); c[h] += 1
    cur = -(near / np.maximum(c, 1)[:, None] * Q).sum(1); lo = np.clip(-(-cur) , -1, 1); edge = np.clip((cur - .30) * 2.6, 0, 1); khe = np.clip((-cur - .26) * 2.4, 0, 1)
    ns = lambda s, k: (np.sin(XX @ np.array([1.7, .9, 1.3]) * s + k) + np.sin(XX @ np.array([-.8, 1.9, .7]) * s * 1.6 + 2 * k) + np.sin(XX @ np.array([.6, -1.1, 2.1]) * s * 2.3 + 3 * k)) / 3
    dai = np.array([MAT[n][0] for n in names])[M]; base = np.array([MAT[n][1] for n in names], float)[M]; dirt = np.array([MAT[n][2] for n in names])[M]; g1 = ns(.33, 1.) * .6 + ns(.9, 4.) * .4
    hz = np.hypot(Q[:, 0], Q[:, 1]); lv = np.clip(8 + 20 * (hz * .94 * .72 - Q[:, 2] * .342), 0, 31).astype(int); VL = np.load(sys.argv[5])      # anh sang cua game chieu ngang: chon mau sao cho DO SANG NHIN THAY dung y, khong phai mau goc
    f = (.80 + .26 * Q[:, 2]) * (.26 + .86 * AO) * (1 + .60 * edge - .45 * khe) * (1 + dirt * .10 * g1 + dirt * g.normal(0, .02, len(M)) * bun); l = base * f; low = np.clip((8 - XX[:, 2]) / 8, 0, 1) * np.clip(.4 + .6 * g1, 0, 1) if bun else 0 * AO
    C = np.zeros(len(M), int); Lp = PAL @ [.3, .59, .11]; dai = np.where((dai == 'g') & (low > .45) & (base > 30), 'o', dai)                       # bun dat bam phan duoi
    for d_, r_ in dict(o=range(66, 80), g=range(48, 63), w=range(146, 160), s=range(80, 88)).items(): r_ = np.array(r_); q = dai == d_; C[q] = r_[abs(l[q][:, None] - VL[lv[q]][:, r_]).argmin(1)]
    q = np.nonzero(dai == 'b')[0]; r_ = np.array([*range(88, 96), *range(48, 63)]); pen = np.where(np.arange(len(r_)) < 8, 0, 1)[None] * np.where(hz[q] < .6, 60, -60)[:, None]; C[q] = r_[(abs(l[q][:, None] - VL[lv[q]][:, r_]) + pen).argmin(1)] if len(q) else 0
    ph = dai == 't'; r_ = np.arange(17, 31); C[ph] = r_[abs(ph_ * f[ph][:, None] - VL[lv[ph]][:, r_]).argmin(1)]
    for n, v in dict(den_pha=33, kinh=196, do=200, sao=179, lam=193, vang=182).items(): C[M == names.index(n)] = v
    # chi giu voxel nhin thay duoc tu it nhat mot huong may quay
    vis = np.zeros(len(KK), bool); F_ = KK + g.random(KK.shape) * 0
    for el in (8, 30, 55, 80):
        for az in range(0, 360, 15 if el < 60 else 45):
            a, e = rad(az), rad(el); rx = F_ @ (-sin(a), cos(a), 0); ry = F_ @ (-cos(a) * sin(e), -sin(a) * sin(e), cos(e)); dp = F_ @ (cos(a) * cos(e), sin(a) * cos(e), sin(e)); px = np.floor((rx - rx.min()) / 1.0).astype(int); py = np.floor((ry - ry.min()) / 1.0).astype(int); Zb = np.full((px.max() + 1, py.max() + 1), -1e9); np.maximum.at(Zb, (px, py), dp); vis |= dp > Zb[px, py] - 1.3
    KK, C, Q = KK[vis], C[vis], Q[vis]
    NI = np.concatenate([(Q[i:i + 4000] @ nn.T).argmax(1) for i in range(0, len(Q), 4000)]); V = {tuple(int(a) for a in k): [int(c_), int(n_)] for k, c_, n_ in zip(KK, C, NI)}
    from polish_abrams import load, save
    R = os.path.join(ROOT, 'assets/usa_t3/uslbktur'); head, L = load(R + '.vxl'); t0 = L[0][0]; save(f'{OUT}/{name}.vxl', head, [(t0[:64] + struct.pack('<6f', *mn, *(mn + dim / VOX)) + bytes(int(q) for q in dim) + t0[91:], V)]); open(f'{OUT}/{name}.hva', 'wb').write(open(R + '.hva', 'rb').read()); print(name, len(V), 'tam giac', len(P), 'AO tb', AO.mean().round(2)); P.clear()
def chay(n1, mn1, d1, n2, mn2, d2, than, thap, bun=True, **k):
    if 'than' in sys.argv[4]: than(); voxel(n1, mn1, d1, bun=bun, **k)
    if 'thap' in sys.argv[4]: thap(); voxel(n2, mn2, d2, **k)
