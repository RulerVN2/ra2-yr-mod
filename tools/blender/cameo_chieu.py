"""Canh ba chieu cho cameo chieu ho tro cua phe Xo Viet, theo cach Mental Omega ve (docs/WORKFLOW.md, muc cameo chieu ho tro):
moi chieu mot canh rieng kin khung, mot tong mau chu dao, mot vat the to bi khung cat bot, chat lieu that, khong vien den, khong mui ten hay huy hieu phang.
Hinh dung tu dau, khong dung hinh cua game nao. Can: pip install bpy==5.3.1
Chay: python tools/blender/cameo_chieu.py <normals.json> <unit.pal> <thu muc ra> <canh,...>; sau do tools/make_power_cameos.py ghep chu va khung. Bien LUONG = so luong CPU, MAU = so mau moi diem
"""
import warnings; warnings.filterwarnings('ignore')
import bpy, bmesh, sys, math, os, random
from math import sin, cos, pi, radians as rad
from mathutils import Vector, Matrix, noise
HERE = os.path.dirname(os.path.abspath(__file__)); W, H = 480, 384
lin = lambda c: tuple(((v / 255 + .055) / 1.055)**2.4 if v > 10.3 else v / 255 / 12.92 for v in c)

def moi():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; r = sc.render; r.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = int(os.environ.get('MAU', 48)); c.use_denoising = True; c.max_bounces = 5; c.use_adaptive_sampling = True; c.adaptive_threshold = .03
    r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('LUONG', 2)); r.resolution_x, r.resolution_y = W, H; sc.view_settings.view_transform = 'Filmic'; sc.view_settings.look = 'Medium High Contrast'; return sc

def vl(ten, mau, kim=0., nham=.5, phat=0., san=.35, go=.25, co=4., cu=None):
    """vat lieu: mau loang theo nhieu, tray sang o canh, mat gon. phat: do tu sang; san: do loang; go: do go ghe; co: tan so nhieu; cu: mau gi, ban"""
    m = bpy.data.materials.new(ten); m.use_nodes = True; nt = m.node_tree; L = nt.links; b = nt.nodes['Principled BSDF'] if 'Principled BSDF' in nt.nodes else nt.nodes.new('ShaderNodeBsdfPrincipled')
    if not b.outputs[0].links: o = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'), None) or nt.nodes.new('ShaderNodeOutputMaterial'); L.new(b.outputs[0], o.inputs[0])
    c = (*lin(mau), 1); b.inputs['Metallic'].default_value = kim; b.inputs['Roughness'].default_value = nham
    if phat: b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = phat; return m
    tc = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = co; n.inputs['Detail'].default_value = 8; n.inputs['Roughness'].default_value = .65; L.new(tc.outputs['Object'], n.inputs['Vector'])
    r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; toi = lin(cu or [v * (1 - san) for v in mau]); e[0].position = .36; e[0].color = (*toi, 1); e[1].position = .62; e[1].color = c; q = e.new(.8); q.color = (*(min(1, v * (1 + san * .8)) for v in c[:3]), 1); L.new(n.outputs[0], r.inputs[0])
    bv = nt.nodes.new('ShaderNodeBevel'); bv.samples = 4; bv.inputs['Radius'].default_value = .03; g = nt.nodes.new('ShaderNodeNewGeometry'); d = nt.nodes.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; L.new(bv.outputs[0], d.inputs[0]); L.new(g.outputs['Normal'], d.inputs[1]); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .98; mr.inputs[2].default_value = .8; L.new(d.outputs['Value'], mr.inputs[0])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(mr.outputs[0], mx.inputs[0]); L.new(r.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*(min(1, v * 2.2 + .05) for v in c[:3]), 1); L.new(mx.outputs[2], b.inputs['Base Color'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = go; bp.inputs['Distance'].default_value = .05; n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = co * 5; n2.inputs['Detail'].default_value = 6; L.new(tc.outputs['Object'], n2.inputs['Vector']); L.new(n2.outputs[0], bp.inputs['Height']); L.new(bv.outputs[0], bp.inputs['Normal']); L.new(bp.outputs[0], b.inputs['Normal']); return m

def dat(bm, m, muot=True, bev=0, M=None, ten='o', nhan=2):
    if M is not None: bmesh.ops.transform(bm, matrix=M, verts=bm.verts)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new(ten); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ten, me); bpy.context.scene.collection.objects.link(o); me.materials.append(m)
    for f in me.polygons: f.use_smooth = muot
    if bev: x = o.modifiers.new('b', 'BEVEL'); x.width = bev; x.segments = nhan; x.limit_method = 'ANGLE'; x.angle_limit = rad(30)
    return o
def loft(R, kin=True):
    bm = bmesh.new(); V = [[bm.verts.new(p) for p in r] for r in R]; n = len(R[0])
    for a, b in zip(V, V[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if kin: bm.faces.new(V[0]); bm.faces.new(V[-1])
    return bm
def tron(m, a, b, P, n=32, muot=True, bev=0):
    """vat tien tron tu a den b, P = [(vi tri 0..1, ban kinh)]"""
    a, b = Vector(a), Vector(b); d = b - a; M = Matrix.Translation(a) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); return dat(loft([[(max(r, 1e-3) * cos(i * 2 * pi / n), max(r, 1e-3) * sin(i * 2 * pi / n), t * d.length) for i in range(n)] for t, r in P]), m, muot, bev, M)
def cau(m, c, r, xoay=None, n=40): bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=n, v_segments=n // 2, radius=1); return dat(bm, m, True, 0, Matrix.Translation(c) @ (xoay or Matrix()) @ Matrix.Diagonal((*((r,) * 3 if isinstance(r, (int, float)) else r), 1)))
def hop(m, c, d, M=None, bev=.03): bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); return dat(bm, m, False, bev, (M or Matrix()) @ Matrix.Translation(c) @ Matrix.Diagonal((*d, 1)))
def ong(m, P, r, n=10):
    """ong tron noi qua cac diem, ban kinh r so hoac danh sach"""
    P = [Vector(p) for p in P]; R = []; up = Vector((.3, .2, 1)).normalized()
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); u = d.cross(up); u = (u if u.length > .05 else d.cross(Vector((1, 0, 0)))).normalized(); v = d.cross(u); k = r if isinstance(r, (int, float)) else r[i]; R.append([p + (u * cos(a * 2 * pi / n) + v * sin(a * 2 * pi / n)) * k for a in range(n)])
    return dat(loft(R), m)
def vong(m, c, R, r, z=None):
    Q = (Vector(z).to_track_quat('Z', 'Y').to_matrix().to_4x4() if z else Matrix()); bm = bmesh.new(); N, K = 64, 14; V = [[bm.verts.new(((R + r * cos(b * 2 * pi / K)) * cos(a * 2 * pi / N), (R + r * cos(b * 2 * pi / K)) * sin(a * 2 * pi / N), r * sin(b * 2 * pi / K))) for b in range(K)] for a in range(N)]
    for a in range(N):
        for b in range(K): bm.faces.new((V[a][b], V[(a + 1) % N][b], V[(a + 1) % N][(b + 1) % K], V[a][(b + 1) % K]))
    return dat(bm, m, True, 0, Matrix.Translation(c) @ Q)
def sao(m, c, r, day, M=None, rong=.40):
    bm = bmesh.new(); V = [bm.verts.new(((r if i % 2 == 0 else r * rong) * sin(i * pi / 5), 0, (r if i % 2 == 0 else r * rong) * cos(i * pi / 5))) for i in range(10)]; t = bm.verts.new((0, -day, 0)); u = bm.verts.new((0, day * .3, 0))
    for i in range(10): bm.faces.new((V[i], V[(i + 1) % 10], t)); bm.faces.new((V[i], V[(i + 1) % 10], u))
    return dat(bm, m, False, 0, (M or Matrix()) if c is None else Matrix.Translation(c) @ (M or Matrix()))
def tia(m, a, b, r, lac, seed, nhanh=0):
    """tia dien gap khuc giua hai diem"""
    g = random.Random(seed); P = [Vector(a), Vector(b)]
    for k in range(5):
        Q = [P[0]]
        for p, q in zip(P, P[1:]): L = (q - p).length; Q += [(p + q) / 2 + Vector([g.gauss(0, 1) for _ in range(3)]) * L * lac, q]
        P = Q
    ong(m, P, [r * (1 - .6 * i / len(P)) for i in range(len(P))], 6)
    for j in range(nhanh): i = g.randrange(4, len(P) - 6); d = (Vector(b) - Vector(a)); tia(m, P[i], P[i] + d * g.uniform(.2, .42) + Vector([g.gauss(0, 1) for _ in range(3)]) * d.length * .2, r * .55, lac, seed + 31 * j + 7)

def may(p, t, ong_=50, mo=None, f=2.8):
    s = bpy.context.scene; c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); s.collection.objects.link(o); s.camera = o; o.location = p; d = Vector(t) - Vector(p); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); c.lens = ong_
    if mo is not None: c.dof.use_dof = True; c.dof.focus_distance = mo; c.dof.aperture_fstop = f
    return o
def den(kieu, p, t, E, mau, co=1.):
    l = bpy.data.lights.new('l', kieu); l.energy = E; l.color = lin(mau); o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(t) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    if kieu == 'AREA': l.size = co
    elif kieu == 'SUN': l.angle = rad(co)
    else: l.shadow_soft_size = co
def troi(tren, duoi, may_, k=1., co=2.2, dam=.55, sang=1., keo=(1, 1, 2.4), quang=None, qk=.0, qr=.5):
    """nen troi co may cho may quay; anh sang moi truong dung chung. quang: huong tam sang phia sau vat the, mau quang la (mau, huong)"""
    s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); N = lambda t: nt.nodes.new('ShaderNode' + t); L = nt.links; tc = N('TexCoord'); mp = N('Mapping'); mp.inputs['Scale'].default_value = keo; L.new(tc.outputs['Generated'], mp.inputs[0])
    n = N('TexNoise'); n.inputs['Scale'].default_value = co; n.inputs['Detail'].default_value = 7; n.inputs['Distortion'].default_value = .4; L.new(mp.outputs[0], n.inputs['Vector']); sx = N('SeparateXYZ'); L.new(tc.outputs['Generated'], sx.inputs[0]); mr = N('MapRange'); mr.inputs[1].default_value = -.25; mr.inputs[2].default_value = .6; L.new(sx.outputs[2], mr.inputs[0])
    def mix(f, a, b):
        q = N('Mix'); q.data_type = 'RGBA'
        for i, v in ((0, f), (6, a), (7, b)):
            if hasattr(v, 'links'): L.new(v, q.inputs[i])
            else: q.inputs[i].default_value = v if i == 0 else (*lin(v), 1)
        return q.outputs[2]
    c = mix(mr.outputs[0], duoi, tren); r = N('MapRange'); r.inputs[1].default_value = .42; r.inputs[2].default_value = .70; r.inputs[4].default_value = dam; L.new(n.outputs[0], r.inputs[0]); c = mix(r.outputs[0], c, may_)
    if quang:
        d = N('VectorMath'); d.operation = 'DOT_PRODUCT'; nz = N('VectorMath'); nz.operation = 'NORMALIZE'; L.new(tc.outputs['Generated'], nz.inputs[0]); L.new(nz.outputs[0], d.inputs[0]); d.inputs[1].default_value = Vector(quang[1]).normalized(); q = N('MapRange'); q.interpolation_type = 'SMOOTHERSTEP'; q.inputs[1].default_value = cos(rad(qr)); q.inputs[2].default_value = 1; q.inputs[4].default_value = qk; L.new(d.outputs['Value'], q.inputs[0]); c = mix(q.outputs[0], c, quang[0])
    b = N('Background'); L.new(c, b.inputs[0]); lp = N('LightPath'); st = N('MapRange'); st.inputs[3].default_value = k; st.inputs[4].default_value = sang; L.new(lp.outputs['Is Camera Ray'], st.inputs[0]); L.new(st.outputs[0], b.inputs[1]); o = N('OutputWorld'); L.new(b.outputs[0], o.inputs[0])
def dat_nen(m, z=0., r=60, go=.0, n=90, seed=0):
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=n, y_segments=n, size=r)
    for v in bm.verts: v.co.z = z + go * (noise.noise(v.co * .35 + Vector((seed, 0, 0))) + .4 * noise.noise(v.co * 1.3))
    return dat(bm, m)

DU2 = [92, 82, 70]
def du(m, md, c, R, cao, noi, r=.02, mui=16, xoay=0.):
    """du tron: vom chia mui phong, mep luon; day du ve diem noi"""
    c = Vector(c); bm = bmesh.new(); N, K = mui * 6, 14; rg = []
    for j in range(K + 1):
        t = j / K; e = t * pi / 2 * 1.04; q = []
        for i in range(N): a = i * 2 * pi / N + xoay; g = abs(cos(a * mui / 2 - xoay * mui / 2)); k = 1 - .13 * g * t**1.5; q.append(bm.verts.new(c + Vector((R * sin(e) * k * cos(a), R * sin(e) * k * sin(a), cao * cos(e) + .10 * R * g * t**6)))) 
        rg.append(q)
    for a, b in zip(rg, rg[1:]):
        for i in range(N): bm.faces.new((a[i], a[(i + 1) % N], b[(i + 1) % N], b[i]))
    o = dat(bm, m); o.data.materials.append(vl('vai2', [v * 1.55 for v in DU2], 0, .9, san=.2, go=.3, co=1.5))
    for f in o.data.polygons: q = f.center - Vector(o.location) - c; f.material_index = int(((math.atan2(q.y, q.x) - xoay) / (2 * pi) * mui) % mui) % 2
    o.modifiers.new('s', 'SOLIDIFY').thickness = .03 * R
    for i in range(mui): a = (i + .5) * 2 * pi / mui + xoay + pi / mui * 0; ong(md, [c + Vector((R * .97 * cos(a), R * .97 * sin(a), 0)), Vector(noi)], r, 5)

def rhino(P, xoay, co, mau, thap=True):
    """luoi Rhino Tank cua mod (rhino.py)"""
    a = sys.argv[:]; sys.argv = ['r', a[1], a[2], a[3], '', '']; g = {'__name__': 'r'}; keep = None
    src = open(HERE + '/luoi_xe.py').read().replace("bpy.ops.wm.read_factory_settings(use_empty=True)", ''); g['__file__'] = HERE + '/luoi_xe.py'; exec(compile(src, 'luoi_xe', 'exec'), g); src = open(HERE + '/rhino.py').read().replace('from luoi_xe import *', '').split("\nchay(")[0]; exec(compile(src, 'rhino', 'exec'), g); sys.argv = a
    g['than']();
    if thap: g['thap']()
    M = Matrix.Translation(P) @ xoay @ Matrix.Scale(co, 4); by = {}
    for t, n, m in g['P']: by.setdefault(m, []).append(t)
    for k, T in by.items():
        bm = bmesh.new()
        for t in T: bm.faces.new([bm.verts.new(v) for v in t])
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-3); dat(bm, mau(k), False, 0, M, k)
def mau_xe(o=(84, 88, 62), p=(140, 24, 20), phu=1.):
    C = dict(thep=(o, 0, .55), sang=([v * 1.35 for v in o], .1, .5), toi=([v * .7 for v in o], 0, .6), gach=([v * .9 + 6 for v in o], 0, .6), xam=((92, 94, 98), .5, .45), bat=((74, 76, 74), .4, .5), den=((26, 27, 29), .1, .6), xich=((52, 50, 48), .6, .5), luoi=((12, 12, 13), 0, .7), go=((96, 70, 44), 0, .8), nong=((62, 64, 62), .5, .4), phe=(p, 0, .45)); K = {}
    def f(k):
        if k in K: return K[k]
        c, me, ro = C.get(k, ((60, 60, 60), 0, .5)); K[k] = vl(k, (255, 236, 190), phat=3 * phu) if k in ('den_pha',) else vl(k, c, me, ro, san=.3, go=.15, co=5); return K[k]
    return f

# ---------- phe Nga ----------
def grid():
    """cot dien cao the nhin tu duoi len giua hoang hon, day dien chay sang"""
    troi((74, 40, 34), (240, 150, 62), (44, 26, 28), .5, 2.0, .85, 1.1, (1, 1, 3), ((255, 214, 130), (.25, 1, .28)), .95, 34); th = vl('t', (58, 54, 56), .6, .5, co=3); su = vl('s', (120, 84, 66), .1, .25); sg = vl('d', (255, 226, 150), phat=16); mo_ = vl('m', (70, 44, 38), 0, 1)
    def cot(x, y, k, h=11., m=th):
        P = lambda a, b, c: (x + a * k, y + b * k, c * k); w = lambda z: 1.9 * (1 - z / h * .86) + .1; Z = [0, 2.6, 4.8, 6.6, 8.1, 9.3, 10.2, h]; r = .085 * k
        for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1)): ong(m, [P(i * w(z), j * w(z), z) for z in Z], r * 1.3, 6)
        for a, b in zip(Z, Z[1:]):
            for (i, j), (p, q) in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))): ong(m, [P(i * w(a), j * w(a), a), P(p * w(b), q * w(b), b)], r * .75, 5); ong(m, [P(p * w(a), q * w(a), a), P(i * w(b), j * w(b), b)], r * .75, 5); ong(m, [P(i * w(b), j * w(b), b), P(p * w(b), q * w(b), b)], r * .75, 5)
        for z, L in ((6.6, 4.6), (8.3, 3.7), (9.9, 2.8)):
            for s in (-1, 1):
                for j in (-1, 1): ong(m, [P(0, j * w(z), z), P(s * L, 0, z + .1)], r, 5); ong(m, [P(0, j * w(z), z + .9), P(s * L, 0, z + .1)], r * .8, 5)
                for t in (.3, .55, .78): ong(m, [P(s * L * t, w(z) * (1 - t), z), P(s * L * t, 0, z + .95 - .8 * t)], r * .6, 5); ong(m, [P(s * L * t, -w(z) * (1 - t), z), P(s * L * t, w(z) * (1 - t), z)], r * .6, 5)
                for q in range(7): tron(su, P(s * L, 0, z - .05 - q * .17), P(s * L, 0, z - .19 - q * .17), [(0, .10 * k), (.5, .24 * k), (1, .08 * k)], 14)
        return [P(s * L, 0, z - 1.3) for z, L in ((6.6, 4.6), (8.3, 3.7), (9.9, 2.8)) for s in (-1, 1)]
    A = cot(0, 0, 1.); B = cot(7.5, 34, 1.); C = cot(13, 66, 1.); F = [(p[0] - 8, p[1] - 34, p[2]) for p in A]
    for a, b, c, f in zip(A, B, C, F):
        for u, v, d in ((a, b, 1.7), (b, c, 1.7), (f, a, 1.5)): ong(sg, [Vector(u).lerp(Vector(v), t / 24) - Vector((0, 0, d * 4 * (t / 24) * (1 - t / 24))) for t in range(25)], .042, 6)
    for i, (a, s) in enumerate(((A[0], 3), (A[1], 5), (A[3], 9))): den('POINT', a, (0, 0, 0), 120, (255, 200, 110), .3)
    dat_nen(mo_, -.5, 200, 1.5); den('SUN', (3, 10, 4), (0, 0, 3), 3.2, (255, 176, 96), 4); den('AREA', (-9, -9, 4), (0, 0, 6), 1500, (255, 170, 110), 6); may((-3.4, -9.3, 1.6), (.3, 0, 7.05), 28)

def chan(m, mt, P, r):
    """mot chan robot: cac doan thep thon noi nhau, khop tron"""
    P = [Vector(p) for p in P]
    for i, (a, b) in enumerate(zip(P, P[1:])): k = r[i]; tron(m, a, b, [(0, k * .8), (.12, k * 1.15), (.5, k), (.9, k * .72), (1, k * (.6 if i < len(P) - 2 else .12))], 14); cau(mt, a, k * 1.35, n=20)

def terror(c, M, th, toi, do, k=1.):
    """robot nhen bon chan luoi thep, mat do"""
    T = lambda p: M @ Vector(p) * k + Vector(c); R = M.to_3x3().to_4x4()
    cau(th, T((0, 0, .2)), (1.05 * k, 1.05 * k, .72 * k), R); tron(toi, T((0, 0, -.55)), T((0, 0, .15)), [(0, .55 * k), (.5, 1.1 * k), (1, 1.12 * k)], 36); vong(th, T((0, 0, .1)), 1.12 * k, .09 * k, M @ Vector((0, 0, 1))); cau(toi, T((0, -.86, .12)), .50 * k); cau(do, T((0, -1.10, .12)), .36 * k)
    for i in range(6): a = i * pi / 3 + .3; tron(toi, T((.62 * cos(a), .62 * sin(a), .66)), T((.62 * cos(a), .62 * sin(a), .84)), [(0, .1 * k), (1, .08 * k)], 10)
    for sx in (-1, 1):
        for sy, g in ((-1, -36), (1, 40)):
            a = rad(g); d = Vector((sx * cos(a), sin(a), 0)); chan(th, toi, [T(d * .95 + Vector((0, 0, .1))), T(d * 2.3 + Vector((0, 0, 1.35))), T(d * 3.5 + Vector((0, 0, -.35))), T(d * 3.75 + Vector((0, 0, -2.5)))], [.24 * k, .21 * k, .16 * k])

def terrordrop():
    """Terror Drone treo duoi du giua troi khoi nau do"""
    troi((60, 44, 44), (196, 140, 112), (34, 26, 28), .75, 2.1, .8, 1., (1, 1, 2.2), ((248, 196, 150), (.25, 1, -.02)), .7, 40); th = vl('t', (84, 84, 92), .75, .36, co=3); toi = vl('o', (34, 34, 38), .5, .5); do = vl('d', (255, 26, 12), phat=3.4); v = vl('v', (92, 58, 50), 0, .9, go=.3); dy = vl('dy', (22, 20, 20), 0, .8)
    X = Matrix.Rotation(rad(-22), 4, 'Z') @ Matrix.Rotation(rad(6), 4, 'X'); terror((0, 0, 0), X, th, toi, do)
    du(v, dy, (.3, .6, 5.2), 4.4, 2.6, (0, 0, .9), .02, 18)
    for x, y, z, k in ((-9.5, 15, 3.4, .9), (10.5, 20, 7.2, .9)): terror((x, y, z - 4.2 * k), Matrix.Rotation(rad(40 * (1 if x < 0 else -1)), 4, 'Z'), toi, toi, do, k); du(v, dy, (x, y, z), 2.9 * k, 1.8 * k, (x, y, z - 3.6 * k), .025, 14)
    den('SUN', (6, 6, 8), (0, 0, 0), 5, (255, 190, 140), 5); den('AREA', (-5, -7, 3), (0, 0, 0), 1500, (190, 200, 226), 5); den('AREA', (0, -6, -2), (0, 0, 6), 700, (240, 210, 190), 6); may((.2, -11., -2.3), (.1, 0, .85), 48)

# ---------- Eastern Bastion ----------
def bay(c, M, th, mau, xanh, toi, vach, k=1.):
    """may bay tu sat canh tam giac, mui phat xanh; huong bay -Y"""
    T = M @ Matrix.Scale(k, 4); T = Matrix.Translation(c) @ T; A = lambda p: T @ Vector(p); 
    def tr(m, a, b, P, n=28): return tron(m, A(a), A(b), [(t, r * k) for t, r in P], n)
    tr(th, (0, -2.2, 0), (0, 3., 0), [(0, .62), (.2, .70), (.7, .66), (1, .42)]); tr(xanh, (0, -4.1, 0), (0, -2.2, 0), [(0, .05), (.12, .28), (.4, .5), (.8, .62), (1, .63)]); tr(toi, (0, -2.45, 0), (0, -2.1, 0), [(0, .66), (1, .70)]); tr(toi, (0, -3.35, 0), (0, -3.2, 0), [(0, .50), (1, .54)]); tr(vach, (0, -1.5, 0), (0, -1.1, 0), [(0, .71), (1, .715)]); tr(toi, (0, 3., 0), (0, 3.7, 0), [(0, .42), (.5, .5), (1, .36)])
    for s in (-1, 1):
        bm = bmesh.new(); V = [[bm.verts.new(p) for p in ((s * .4, -1.3, z), (s * 3.3, 2.5, z * .4), (s * 3.3, 3.3, z * .4), (s * .4, 2.8, z))] for z in (-.13, .13)]; bm.faces.new(V[0]); bm.faces.new(V[1]); [bm.faces.new((V[0][i], V[0][(i + 1) % 4], V[1][(i + 1) % 4], V[1][i])) for i in range(4)]; dat(bm, th, False, .03, T)
        bm = bmesh.new(); V = [[bm.verts.new((s * (3.2 + d + z * .22), y, z)) for y, z in ((1.7, -.25), (3.5, -.25), (3.7, 1.35), (2.9, 1.35))] for d in (-.07, .07)]; bm.faces.new(V[0]); bm.faces.new(V[1]); [bm.faces.new((V[0][i], V[0][(i + 1) % 4], V[1][(i + 1) % 4], V[1][i])) for i in range(4)]; dat(bm, mau, False, .02, T)
        hop(toi, (s * 1.7, 2.2, .15), (1.5, .12, .05), T, 0); hop(vach, (s * 1.35, 1.1, .16), (.9, .3, .05), T, 0)
    hop(toi, (0, .8, .66), (.5, 1.3, .35), T, .05)

def venom(c, quay, th, toi, bung, mat, k=1., cui=0):
    M = Matrix.Translation(c) @ Matrix.Rotation(rad(quay), 4, 'Z') @ Matrix.Scale(k, 4); A = lambda p: M @ Vector(p); R = Matrix.Rotation(rad(quay), 4, 'Z')
    cau(toi, A((0, -.9, 1.7)), (.95 * k, 1.05 * k, .72 * k), R); cau(th, A((0, -.9, 1.86)), (.86 * k, .95 * k, .68 * k), R); cau(toi, A((0, -2.0, 1.55)), (.62 * k, .6 * k, .5 * k), R); cau(bung, A((0, 1.7, 2.35)), (1.45 * k, 1.85 * k, 1.3 * k), R @ Matrix.Rotation(rad(14), 4, 'X'))
    for i in range(-2, 3): y = i * .72; r = (1 - (y / 1.95)**2)**.5; vong(toi, A((0, 1.7 + y * .97, 2.35 + y * .24)), 1.0 * k, .001, None) if 0 else dat_vong(toi, A((0, 1.7 + y * .97, 2.35 + y * .24)), (1.47 * r * k, 1.32 * r * k), .1 * k, R @ Matrix.Rotation(rad(14), 4, 'X'))
    for s in (-1, 1):
        cau(mat, A((s * .28, -2.5, 1.68)), .17 * k, n=16); cau(mat, A((s * .5, -2.3, 1.86)), .1 * k, n=12); chan(th, toi, [A((s * .22, -2.45, 1.35)), A((s * .42, -2.95, 1.0)), A((s * .1, -3.1, .55))], [.13 * k, .1 * k])
        for i, (y, g, L) in enumerate(((-1.6, 52, 4.6), (-1.15, 18, 4.2), (-.6, -18, 4.2), (-.2, -50, 4.8))): d = Vector((s * cos(rad(g)), -sin(rad(g)), 0)); o = Vector((s * .6, y, 1.6)); chan(th, toi, [A(o), A(o + d * L * .40 + Vector((0, 0, 1.75 + .15 * (i % 2)))), A(o + d * L * .76 + Vector((0, 0, .15))), A(o + d * L + Vector((0, 0, -1.6)))], [.19 * k, .165 * k, .125 * k])
def dat_vong(m, c, R, r, Q):
    bm = bmesh.new(); N, K = 48, 10; V = [[bm.verts.new(((R[0] + r * cos(b * 2 * pi / K)) * cos(a * 2 * pi / N), r * sin(b * 2 * pi / K), (R[1] + r * cos(b * 2 * pi / K)) * sin(a * 2 * pi / N))) for b in range(K)] for a in range(N)]
    for a in range(N):
        for b in range(K): bm.faces.new((V[a][b], V[(a + 1) % N][b], V[(a + 1) % N][(b + 1) % K], V[a][(b + 1) % K]))
    dat(bm, m, True, 0, Matrix.Translation(c) @ Q)
CANH = dict(grid=grid, terrordrop=terrordrop)                              # cac canh con lai: cameo_chieu2.py (ban 119)
if __name__ == '__main__':
    for n in sys.argv[4].split(','): s = moi(); CANH[n](); s.render.filepath = os.path.join(sys.argv[3], n + '.png'); bpy.ops.render.render(write_still=True); print('xong', n, flush=True)
