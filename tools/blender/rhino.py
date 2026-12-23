"""Rhino Tank dung bang luoi Blender (vat canh, khoi duc tron, mat xich that) roi doi sang voxel cua game.
Can: pip install bpy==5.3.1
Chay: python tools/blender/rhino.py <normals.json> <unit.pal> <thu muc ra> <than|thap|thanthap> <bang sang .npy: [bac sang VPL][mau] -> do sang>; don vi: game, X = truoc"""
import warnings; warnings.filterwarnings('ignore')
import bpy, bmesh, sys, json, math, struct, os
import numpy as np
from math import sin, cos, pi, radians as rad
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
bpy.ops.wm.read_factory_settings(use_empty=True)
#            mau goc (do theo bang mau xe Soviet cua mod), do nhiem ban
MAT = dict(thep=('o', 72, 1), sang=('o', 108, 1), toi=('o', 54, 1), gach=('g', 74, .8), xam=('g', 88, .7), den=('g', 30, .3), xich=('g', 48, .9), luoi=('g', 10, 0), go=('w', 88, .8), nong=('g', 60, .5), phe=('t', 0, .6), sao=('y', 0, 0), den_pha=('y', 0, 0), kinh=('y', 0, 0), do=('y', 0, 0), bat=('o', 92, .5))      # dai mau: o o-liu, g xam trung tinh, w go, t mau phe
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

GZ, GF, TF = 21.2, 52.0, -1.5
def than():
    top = lambda f: float(np.interp(f, [-31, -29, 7, 23, 30.6], [12.6, 14.8, 14.8, 11.6, 7.6]))
    ban('thep', [(-31, 6.6), (-25, 3.4), (22, 3.4), (30.8, 6.0), (30.8, 7.8), (23, 11.7), (7, 14.8), (-29, 14.8), (-31, 12.6)], -11.8, 11.8, .5)
    for s in (-1, 1):
        # xich: tung mat xich chay quanh vong, co guoc nhon
        L = [(-23.4, 0.7), (23.4, 0.7)]; loop = []; A, B = 23.6, -23.6; r0, z0 = 4.9, 5.6
        for t in np.linspace(-pi / 2, pi / 2, 9): loop.append((A + r0 * cos(t), z0 + r0 * sin(t)))
        for t in np.linspace(pi / 2, 3 * pi / 2, 9): loop.append((B + r0 * cos(t), z0 + r0 * sin(t)))
        loop.append(loop[0]); Q = np.array(loop); dl = np.hypot(*np.diff(Q, axis=0).T); c = np.r_[0, dl.cumsum()]; n = 58
        for i in range(n):
            u = (i + .5) / n * c[-1]; x, z = np.interp(u, c, Q[:, 0]), np.interp(u, c, Q[:, 1]); x2, z2 = np.interp((u + .3) % c[-1], c, Q[:, 0]), np.interp((u + .3) % c[-1], c, Q[:, 1]); a = -math.atan2(z2 - z, x2 - x)
            hop('xich', (x, s * 14.9, z), (c[-1] / n * .8, 8.6, 1.3), .15, ry=a); o = Vector((x, z)) - Vector((np.clip(x, B, A), z0)); o = o.normalized() * .75; hop('xam', (x + o.x, s * 14.9, z + o.y), (.7, 8.8, .6), 0, ry=a)
        ban('den', [(x, z) for x, z in ((-24, 1.4), (24, 1.4), (27.6, 5), (24, 9.6), (-24, 9.6), (-27.6, 5))], s * 11.4, s * 17.6, 0)
        for f in (-17.4, -8.7, 0, 8.7, 17.4):                          # banh ti: vanh cao su, long chao, moay o
            tron('den', (f, s * 15.6, 4.75), (f, s * 19.3, 4.75), [(0, 4.55), (.86, 4.55), (1, 4.25)], 28); tron('bat', (f, s * 18.4, 4.75), (f, s * 20.1, 4.75), [(0, 3.7), (.55, 3.65), (.62, 3.05), (.40, 2.5), (.40, 1.6), (.7, 1.55), (1, 1.2)], 28)
        for f, r in ((-25.2, 3.5), (25.2, 3.5)):
            tron('bat', (f, s * 15.6, 5.7), (f, s * 19.8, 5.7), [(0, r), (.8, r), (.84, 2), (1, 1.4)], 20)
            for k in range(10): a = k * pi / 5; hop('xam', (f + 3.7 * cos(a), s * 19, 5.7 + 3.7 * sin(a)), (1.3, 1, 1), .1, ry=-a)
        # chan bun va nam tam giap suon: vai nghieng, mat duoi dung, mep so le
        E = [-32.4, -19.6, -6.9, 5.8, 18.5, 33.2]
        def cat(f, e=0, dz=0): k = float(np.interp(f, [-32.4, -29.4, 18.8, 33.2], [-1.9, 0, 0, -4.4])); w = float(np.interp(f, [-32.4, -28, 25, 33.2], [-1.6, 0, 0, -2.6])) + e; return [(f, s * y, z) for y, z in ((10.4, 13.2 + k), (10.4, 15 + k), (17.0 + w, 15 + k), (21.6 + w, 11.9 + k * .8), (21.3 + w, 9.3 + dz + k * .1), (20.2 + w, 9.3 + dz + k * .1), (20.3 + w, 11.4 + k * .8), (16.6 + w, 13.5 + k))]
        for i in range(5):
            m = np.linspace(E[i] + .22, E[i + 1] - .22, 4); push(loft([cat(q, .5 * (1 - (q - m[0]) / (m[-1] - m[0])), (i % 2) * .8) for q in m]), 'thep', .28)
            for q in (E[i] + 3, E[i + 1] - 3): tron('sang', (q, s * 21.2, 10.7), (q, s * 22.1, 10.7), [(0, .62), (1, .5)], 8)
        for i, f in ((0, -26), (3, 12.2)): push(loft([[(f + a, s * (y + o), z + o * .8) for o in (0,) for a, y, z in ((-4.2, 17.6, 14.9), (4.2, 17.6, 14.9), (4.2, 21.3, 12.4), (-4.2, 21.3, 12.4))], [(f + a, s * (y + .5), z + .5) for a, y, z in ((-4, 17.6, 14.9), (4, 17.6, 14.9), (4, 21.3, 12.4), (-4, 21.3, 12.4))]]), 'phe', .12)   # mang mau phe tren vai giap
        # den mui trong khung thep
        hop('phe', (29.8, s * 15, 11.4), (5, 6, 3.8), .5, ry=.16); hop('den', (32, s * 15, 11), (1.2, 5, 2.9), .2, ry=.16); tron('den_pha', (32.2, s * 15, 11), (33.1, s * 15, 10.9), [(0, 1.35), (.6, 1.3), (1, .9)], 14)
        for q in (-2.6, 2.6): ong('xam', (31.6, s * 15 + q, 9), (33.4, s * 15 + q, 13.2), .35, 6)
        ong('xam', (33.4, s * 15 - 2.6, 13.2), (33.4, s * 15 + 2.6, 13.2), .35, 6)
        # thung dau phu mau phe
        tron('phe', (-34, s * 14.6, 17.6), (-17.4, s * 14.6, 17.6), [(0, 3.1), (.045, 3.9), (.955, 3.9), (1, 3.1)], 26)
        for t in (-29.6, -21.8): tron('den', (t - .55, s * 14.6, 17.6), (t + .55, s * 14.6, 17.6), [(0, 4.15), (1, 4.15)], 26)
        tron('xam', (-34.5, s * 14.6, 17.6), (-33.6, s * 14.6, 17.6), [(0, 1.5), (1, 1.7)], 12); hop('den', (-25.7, s * 14.6, 14.2), (14, 4.6, 1.4), .3)
        # moc keo mui
        tron('xam', (29.6, s * 7.2, 7.4), (32.6, s * 7.2, 7.8), [(0, 1.5), (.5, 1.1), (1, 1.4)], 10)
        # quat tan nhiet
        tron('xam', (-20.4, s * 5.6, 14.6), (-20.4, s * 5.6, 15.7), [(0, 5), (1, 4.7)], 28); tron('luoi', (-20.4, s * 5.6, 15.0), (-20.4, s * 5.6, 15.78), [(0, 4), (1, 4)], 28)
        for k in range(8): a = k * pi / 4 + .2; hop('xam', (-20.4 + 2.2 * cos(a), s * 5.6 + 2.2 * sin(a), 15.85), (3.4, .9, .5), 0, rz=a)
        tron('sang', (-20.4, s * 5.6, 15.4), (-20.4, s * 5.6, 16.5), [(0, 1.3), (1, 1)], 12)
        hop('den', (-32.4, s * 16, 11.2), (1.8, 5, 2.6), .2); hop('do', (-33.3, s * 16, 11.3), (.7, 3.8, 1.5), .1)
        # gach giap mat vat
        for q0 in (12.0, 18.2):
            for y in (5.0, 9.4): hop('gach', (q0, s * y, top(q0) + .75), (5.4, 3.8, 1.7), .3, ry=math.atan2(3.2, 16)); tron('den', (q0, s * y, top(q0) + 1.5), (q0, s * y, top(q0) + 1.85), [(0, .55), (1, .5)], 8)
        push(loft([[(24.8, 0, top(24.6) - .4), (22.4, s * 11.4, top(22.6) - .4), (22.4, s * 11.4, top(22.6) + 1.7), (24.8, 0, top(24.6) + 1.9)], [(25.5, 0, top(24.6) - .4), (23.1, s * 11.4, top(22.6) - .4), (23.1, s * 11.4, top(22.6) + 1.5), (25.5, 0, top(24.6) + 1.7)]]), 'sang', .12)          # go chan nuoc
    # lai xe
    tron('thep', (11.2, 0, 13.4), (11.5, 0, 15.6), [(0, 3.5), (.8, 3.4), (1, 3)], 24); tron('sang', (11.5, 0, 15.5), (11.55, 0, 16.0), [(0, 2.3), (1, 2)], 20)
    for y in (-1.7, 0, 1.7): hop('den', (15.1, y, 14.5), (1.3, 1.4, 1.5), .15, ry=.2); hop('kinh', (15.8, y, 14.5), (.4, 1, .8), 0, ry=.2)
    # luoi san may, luoi hau
    hop('luoi', (-27.6, 0, 14.9), (3.4, 19, .5), 0)
    for i in range(13): hop('xam', (-27.6, -9 + i * 1.5, 15.2), (3.4, .55, .8), 0)
    hop('sang', (-13.6, 0, 15), (1, 20, .6), .1); hop('luoi', (-31.2, 0, 9.7), (.6, 17.4, 5), 0)
    for i in range(6): hop('xam', (-31.5, 0, 7.7 + i * .85), (.9, 17.4, .36), 0, ry=.5)
    # go chong lay, day keo, hom do nghe
    tron('go', (-33.6, -11.6, 7.9), (-33.6, 11.6, 7.9), [(0, 1.9), (.03, 2.15), (.4, 2.05), (.7, 2.2), (.97, 2.1), (1, 1.8)], 16)
    for y in (-6.4, 6.4): tron('den', (-33.6, y - .5, 7.9), (-33.6, y + .5, 7.9), [(0, 2.45), (1, 2.45)], 16); hop('den', (-32, y, 7.6), (2.6, .9, .9), .1)
    day('xam', [(-13, 13.4, 15.6), (-4, 14.6, 15.7), (6, 13.6, 15.7), (12, 15, 15.5), (17, 13.4, 15.4)], .55); day('xam', [(-13, 15.4, 15.6), (-4, 16.2, 15.7), (6, 15.4, 15.7), (12, 16.4, 15.3)], .55)
    for f in (-10, 1, 11): hop('den', (f, 14.8, 15.8), (1, 5, 1.3), .15)
    for f, l in ((-8.4, 7.4), (0, 7), (8.4, 7.4)): hop('toi', (f, -14.6, 16.2), (l, 4.6, 2.6), .35); hop('sang', (f, -14.6, 17.55), (l + .1, 4.7, .4), .1); hop('den', (f, -17, 16.4), (1.1, .5, 1.2), .1)
    tron('den', (TF, 0, 14.4), (TF, 0, 15.9), [(0, 13.4), (1, 13)], 44)

def thap():
    n = 56; H0 = 15.2
    def r(a): c, s = cos(a), sin(a); e = 2.25; fx = 17.4 if c > 0 else 15.8; wy = 16.0 - 3.4 * max(0, c)**2; return 1 / ((abs(c) / fx)**e + (abs(s) / wy)**e)**(1 / e)
    LV = [(0, .90), (1.4, .985), (2.6, 1.0), (4.2, .985), (6.2, .93), (8.0, .84), (9.5, .71), (10.5, .55), (11.1, .36), (11.35, .15)]
    push(loft([[(TF + r(i * 2 * pi / n) * s * cos(i * 2 * pi / n), r(i * 2 * pi / n) * s * sin(i * 2 * pi / n), H0 + z - max(0, cos(i * 2 * pi / n)) * z * .13) for i in range(n)] for z, s in LV]), 'thep', 0, smooth=60)
    # ma giap: gach nem om vom, moi ben bon vien
    for s in (-1, 1):
        for j in range(4):
            a = s * rad(24 + 16.5 * j); R0 = r(a); hop('gach', (TF + (R0 - .5) * cos(a), (R0 - .5) * sin(a), H0 + 4.4), (3.4, 4.1, 5.6), .4, rz=a, ry=.0, taper=(.55, .96)); tron('den', (TF + (R0 + .9) * cos(a), (R0 + .9) * sin(a), H0 + 4.2), (TF + (R0 + 1.4) * cos(a), (R0 + 1.4) * sin(a), H0 + 4.2), [(0, .5), (1, .45)], 8)
        # tam mau phe va sao vang o suon sau
        a = s * rad(112); R0 = r(a) + .3; M = Matrix.Translation((TF + R0 * cos(a), R0 * sin(a), H0 + 4.8)) @ Matrix.Rotation(a + (pi / 2), 4, 'Z') @ Matrix.Rotation(pi / 2 - .16, 4, 'X')
        bm = loft([[(x, y, z) for x, y in ((-5, -3.7), (5, -3.7), (4.6, 3.7), (-4.6, 3.7))] for z in (-1.2, .55)]); push(bm, 'phe', .3, M=M); sao('sao', M @ Matrix.Translation((0, -.1, 0)), 3.3, 1.0)
        # ong phong khoi
        for k in range(3): a = s * rad(88 - k * 9); b = Vector((TF + (r(a) - 1.2) * cos(a), (r(a) - 1.2) * sin(a), H0 + 8.2)); ong('den', b, b + Vector((cos(a * .55) * 2.6, sin(a * .55) * 2.6, 1.5)), .8, 10)
    # hom do sau thap, luoi, cuon bat
    hop('toi', (TF - 15.4, 0, H0 + 4.4), (6.4, 19, 5.4), .5); hop('sang', (TF - 15.4, 0, H0 + 7.2), (6.5, 19.2, .5), .1)
    for y in (-6.4, 0, 6.4): hop('den', (TF - 18.8, y, H0 + 4.4), (.6, 1, 5.2), 0)
    tron('go', (TF - 16, -8, H0 + 8.6), (TF - 16, 8, H0 + 8.6), [(0, 1.3), (.05, 1.6), (.95, 1.6), (1, 1.3)], 14)
    for y in (-5, 5): tron('den', (TF - 16, y - .4, H0 + 8.6), (TF - 16, y + .4, H0 + 8.6), [(0, 1.85), (1, 1.85)], 14)
    # vom chi huy va dai lien
    cx, cyy = TF - 3.6, -5.6; tron('thep', (cx, cyy, H0 + 8), (cx, cyy, H0 + 12.4), [(0, 5.1), (.7, 4.8), (1, 4.3)], 28)
    for k in range(9): a = k * 2 * pi / 9 + .2; hop('den', (cx + 4.5 * cos(a), cyy + 4.5 * sin(a), H0 + 11.4), (1.1, 1.7, 1.3), .15, rz=a); hop('kinh', (cx + 5.05 * cos(a), cyy + 5.05 * sin(a), H0 + 11.4), (.3, 1.1, .7), 0, rz=a)
    tron('sang', (cx, cyy, H0 + 12.2), (cx, cyy, H0 + 13.1), [(0, 3.5), (.6, 3.4), (1, 2.6)], 24); hop('den', (cx - 3.4, cyy, H0 + 12.8), (1.2, 2.4, 1), .2)
    mx = cx + 4.6; hop('den', (mx, cyy, H0 + 13.6), (1.4, 1.6, 2.8), .2); hop('nong', (mx + 1.4, cyy, H0 + 15), (6.2, 1.7, 1.8), .25); tron('nong', (mx + 4, cyy, H0 + 15.1), (mx + 13, cyy, H0 + 15.6), [(0, .7), (.93, .62), (.94, .95), (1, .95)], 10); hop('toi', (mx + .6, cyy + 2, H0 + 14.6), (2.6, 2, 2.2), .2)
    lx, ly = TF - 4.8, 6; tron('thep', (lx, ly, H0 + 8), (lx, ly, H0 + 11.2), [(0, 4.2), (1, 3.9)], 26); tron('sang', (lx, ly, H0 + 11), (lx, ly, H0 + 11.8), [(0, 3.3), (1, 2.7)], 24); hop('den', (lx - 3.3, ly, H0 + 11.5), (1, 2, .9), .2)
    # kinh ngam, den hong ngoai
    hop('thep', (TF + 5.2, 4.8, H0 + 9.4), (5.4, 4.2, 3.8), .5, taper=(.8, .85)); hop('den', (TF + 7.7, 4.8, H0 + 9.3), (.8, 3, 2.4), .1); hop('kinh', (TF + 8.05, 4.8, H0 + 9.4), (.4, 2, 1.3), 0)
    tron('den', (12.6, 8, 23), (16.6, 8, 23), [(0, 2), (.35, 3.1), (1, 3.1)], 22); tron('den_pha', (16.2, 8, 23), (17, 8, 23), [(0, 2.4), (.6, 2.3), (1, 1.6)], 20); hop('den', (12, 7.4, 21.6), (4, 1.4, 1.4), .2)
    tron('den', (TF - 13.6, 9.2, H0 + 6), (TF - 13.6, 9.2, H0 + 9.6), [(0, 1.3), (1, .8)], 10); ong('den', (TF - 13.6, 9.2, H0 + 9), (TF - 14.6, 9.2, H0 + 19.4), .34, 6)
    # ma phao mau phe
    def vd(x, w, h): return [(x, a * w, GZ + b * h) for a, b in ((1, .45), (.55, 1), (-.55, 1), (-1, .45), (-1, -.45), (-.55, -1), (.55, -1), (1, -.45))]
    push(loft([vd(9, 6.2, 5.4), vd(14.6, 6.0, 5.2)]), 'thep', .4); push(loft([vd(14.8, 5.6, 4.8), vd(20.4, 4.3, 3.9)]), 'phe', .45); push(loft([vd(20.4, 3.9, 3.5), vd(22.4, 2.9, 2.8)]), 'den', .3)
    # nong: vo giu nhiet tung doan, ong hut khoi, loa giam giat hai buong
    tron('nong', (21.8, 0, GZ), (GF - 5.6, 0, GZ), [(0, 2.05), (.18, 2.0), (.185, 2.35), (.21, 2.35), (.215, 1.95), (.40, 1.92)], 24)
    x = lambda t: 21.8 + (GF - 27.4) * t
    tron('thep', (x(.38), 0, GZ), (x(.68), 0, GZ), [(0, 1.95), (.1, 2.6), (.9, 2.6), (1, 1.9)], 26); tron('nong', (x(.66), 0, GZ), (x(1), 0, GZ), [(0, 1.9), (.38, 1.88), (.39, 2.2), (.47, 2.2), (.48, 1.8), (1, 1.75)], 24)
    tron('xam', (GF - 6, 0, GZ), (GF, 0, GZ), [(0, 1.8), (.06, 2.7), (.94, 2.7), (1, 2.3)], 22); tron('luoi', (GF - .5, 0, GZ), (GF + .06, 0, GZ), [(0, 1.3), (1, 1.3)], 16)
    for f in (GF - 4.4, GF - 1.9): hop('luoi', (f, 0, GZ), (1.2, 5.7, 1.9), 0)

# ---- luoi -> voxel
VOX = 138 / 67.; nn = np.array(json.load(open(sys.argv[1]))['nn']); PAL = np.frombuffer(open(sys.argv[2], 'rb').read(), np.uint8).reshape(256, 3).astype(float) * 255 / 63; OUT = sys.argv[3]
def voxel(name, mn, dim):
    mn = np.array(mn); tri = np.array([[v[:] for v in t] for t, _, _ in P]); nor = np.array([[v[:] for v in n] for _, n, _ in P]); names = list(MAT); mt = np.array([names.index(m) for _, _, m in P]); area = np.linalg.norm(np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]), axis=1) / 2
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
    f = (.80 + .26 * Q[:, 2]) * (.26 + .86 * AO) * (1 + .60 * edge - .45 * khe) * (1 + dirt * .10 * g1 + dirt * g.normal(0, .02, len(M))); l = base * f; low = np.clip((8 - XX[:, 2]) / 8, 0, 1) * np.clip(.4 + .6 * g1, 0, 1) if name == 'svrhn' else 0 * AO
    C = np.zeros(len(M), int); Lp = PAL @ [.3, .59, .11]; dai = np.where((dai == 'g') & (low > .45) & (base > 30), 'o', dai)                       # bun dat bam phan duoi
    for d_, r_ in dict(o=range(66, 80), g=range(48, 63), w=range(146, 160)).items(): r_ = np.array(r_); q = dai == d_; C[q] = r_[abs(l[q][:, None] - VL[lv[q]][:, r_]).argmin(1)]
    ph = dai == 't'; r_ = np.arange(17, 31); C[ph] = r_[abs(98 * f[ph][:, None] - VL[lv[ph]][:, r_]).argmin(1)]
    for n, v in dict(den_pha=33, kinh=196, do=200, sao=179).items(): C[M == names.index(n)] = v
    # chi giu voxel nhin thay duoc tu it nhat mot huong may quay
    vis = np.zeros(len(KK), bool); F_ = KK + g.random(KK.shape) * 0
    for el in (8, 30, 55, 80):
        for az in range(0, 360, 15 if el < 60 else 45):
            a, e = rad(az), rad(el); rx = F_ @ (-sin(a), cos(a), 0); ry = F_ @ (-cos(a) * sin(e), -sin(a) * sin(e), cos(e)); dp = F_ @ (cos(a) * cos(e), sin(a) * cos(e), sin(e)); px = np.floor((rx - rx.min()) / 1.0).astype(int); py = np.floor((ry - ry.min()) / 1.0).astype(int); Zb = np.full((px.max() + 1, py.max() + 1), -1e9); np.maximum.at(Zb, (px, py), dp); vis |= dp > Zb[px, py] - 1.3
    KK, C, Q = KK[vis], C[vis], Q[vis]
    NI = np.concatenate([(Q[i:i + 4000] @ nn.T).argmax(1) for i in range(0, len(Q), 4000)]); V = {tuple(int(a) for a in k): [int(c_), int(n_)] for k, c_, n_ in zip(KK, C, NI)}
    from polish_abrams import load, save
    R = os.path.join(ROOT, 'assets/usa_t3/uslbktur'); head, L = load(R + '.vxl'); t0 = L[0][0]; save(f'{OUT}/{name}.vxl', head, [(t0[:64] + struct.pack('<6f', *mn, *(mn + dim / VOX)) + bytes(int(q) for q in dim) + t0[91:], V)]); open(f'{OUT}/{name}.hva', 'wb').write(open(R + '.hva', 'rb').read()); print(name, len(V), 'tam giac', len(P), 'AO tb', AO.mean().round(2)); P.clear()
if 'than' in sys.argv[4]: than(); voxel('svrhn', (-35.6, -23.2, -.6), np.array([144, 96, 48]))
if 'thap' in sys.argv[4]: thap(); voxel('svrhntur', (-23.5, -19.5, 13), np.array([158, 81, 48]))
