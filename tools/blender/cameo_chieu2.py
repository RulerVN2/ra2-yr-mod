"""Canh ba chieu cho cameo chieu ho tro (ban 119): ve THANG viec chieu do lam nhu Mental Omega, khong ve an du. Chieu goi quan ve dung quan do, chieu tang suc cho xe ve xe trong quang sang, chieu danh dau ve tam ngam.
Dung chung do nghe voi cameo_chieu.py. Canh tao mat na (reinforce, enchant, overdrive) ra them <canh>_m.png.
Chay: python tools/blender/cameo_chieu2.py <normals.json> <unit.pal> <thu muc ra> <canh,...>; bien THAP = thu muc dump cua canh flametower (node tools/orbital_uplink/dump.js), chi can cho canh flame
"""
import json, os, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]
import cameo_chieu as C; from cameo_chieu import *
import numpy as np
AS = os.path.join(HERE, '..', '..', 'assets'); Rz = lambda g: Matrix.Rotation(rad(g), 4, 'Z'); Rx = lambda g: Matrix.Rotation(rad(g), 4, 'X'); Ry = lambda g: Matrix.Rotation(rad(g), 4, 'Y'); T_ = lambda *p: Matrix.Translation(p)

def khoi(tep, M, phe=(150, 26, 20), sang=1., nham=.55, kim=.1, gam=1., tron_=3):
    """khoi voxel cua mod thanh luoi: chi cac mat ngoai, mau tung o, phap tuyen muot lay tu tep"""
    from polish_abrams import load
    import struct
    P = np.frombuffer(open(sys.argv[2], 'rb').read(), np.uint8).reshape(256, 3) * 255 / 63; V = []; F = []; K = []
    for f in tep:
        _, L = load(os.path.join(AS, f + '.vxl'))
        for t, O in L:
            b = struct.unpack('<6f', t[64:88]); d = t[88:91]; s = [(b[i + 3] - b[i]) / d[i] for i in range(3)]
            for (x, y, z), v in O.items():
                q, r = v[0], v[1]; c = np.array(phe, float) * (1.25 - (q - 16) * .055) if 16 <= q < 32 else P[q]; o = [b[i] + (x, y, z)[i] * s[i] for i in range(3)]
                for ax in range(3):
                    for e in (0, 1):
                        w = [x, y, z]; w[ax] += 2 * e - 1
                        if tuple(w) in O: continue
                        u, k = [i for i in range(3) if i != ax]; g = []
                        for a, h in ((0, 0), (1, 0), (1, 1), (0, 1)): p = list(o); p[ax] += e * s[ax]; p[u] += a * s[u]; p[k] += h * s[k]; g.append(len(V)); V.append((p[1], -p[0], p[2]))
                        F.append(g); K.append([*lin((255 * (c / 255)**gam * sang).clip(0, 255)), 1])
    me = bpy.data.meshes.new('k'); me.from_pydata(V, [], F); a = me.color_attributes.new('mau', 'FLOAT_COLOR', 'CORNER'); a.data.foreach_set('color', np.repeat(np.array(K, np.float32), 4, 0).ravel())
    m = vl('khoi', (100, 100, 100), kim, nham); nt = m.node_tree; b = nt.nodes['Principled BSDF'] if 'Principled BSDF' in nt.nodes else [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]; at = nt.nodes.new('ShaderNodeVertexColor'); at.layer_name = 'mau'; nt.links.new(at.outputs[0], b.inputs['Base Color'])
    for l in list(b.inputs['Normal'].links): nt.links.remove(l)
    me.materials.append(m); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-3); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for _ in range(tron_): bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)                                    # got bac thang voxel
    bmesh.ops.transform(bm, matrix=M, verts=bm.verts); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); o = bpy.data.objects.new('k', me); bpy.context.scene.collection.objects.link(o); return o

def lua_tam(p, rong, cao, quay=0., k=6., seed=0, toi=(120, 20, 4), giua=(255, 120, 20), choi=(255, 226, 130)):
    """tuong lua: tam phang tu sang, mau theo nhieu keo doc, mo dan len tren"""
    m = bpy.data.materials.new('lua'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); L = nt.links; N = lambda t: nt.nodes.new('ShaderNode' + t); tc = N('TexCoord'); mp = N('Mapping'); mp.inputs['Scale'].default_value = (rong * .34, 1, cao * .15); mp.inputs['Location'].default_value = (seed * 3.1, 0, 0); L.new(tc.outputs['UV'], mp.inputs[0])
    s0 = N('SeparateXYZ'); L.new(tc.outputs['UV'], s0.inputs[0]); cb = N('CombineXYZ'); mu = N('Math'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = rong * .5; L.new(s0.outputs[0], mu.inputs[0]); L.new(mu.outputs[0], cb.inputs[0]); mv = N('Math'); mv.operation = 'MULTIPLY'; mv.inputs[1].default_value = cao * .17; L.new(s0.outputs[1], mv.inputs[0]); L.new(mv.outputs[0], cb.inputs[1]); cb.inputs[2].default_value = seed
    n = N('TexNoise'); n.inputs['Scale'].default_value = 1.1; n.inputs['Detail'].default_value = 6; n.inputs['Distortion'].default_value = 1.1; L.new(cb.outputs[0], n.inputs['Vector']); a = N('Math'); a.operation = 'SUBTRACT'; L.new(n.outputs[0], a.inputs[0]); h = N('Math'); h.operation = 'MULTIPLY_ADD'; h.inputs[1].default_value = .55; h.inputs[2].default_value = -.22; L.new(s0.outputs[1], h.inputs[0]); L.new(h.outputs[0], a.inputs[1])
    r = N('ValToRGB'); e = r.color_ramp.elements; e[0].position = .26; e[0].color = (0, 0, 0, 1); e[1].position = .84; e[1].color = (*lin(choi), 1); q = e.new(.44); q.color = (*lin(toi), 1); q = e.new(.62); q.color = (*lin(giua), 1); L.new(a.outputs[0], r.inputs[0])
    em = N('Emission'); em.inputs[1].default_value = k; L.new(r.outputs[0], em.inputs[0]); tr = N('BsdfTransparent'); ad = N('MixShader'); al = N('MapRange'); al.inputs[1].default_value = .22; al.inputs[2].default_value = .42; L.new(a.outputs[0], al.inputs[0]); L.new(al.outputs[0], ad.inputs[0]); L.new(tr.outputs[0], ad.inputs[1]); L.new(em.outputs[0], ad.inputs[2]); o = N('OutputMaterial'); L.new(ad.outputs[0], o.inputs[0])
    me = bpy.data.meshes.new('l'); me.from_pydata([(-rong / 2, 0, 0), (rong / 2, 0, 0), (rong / 2, 0, cao), (-rong / 2, 0, cao)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', v) for i, v in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(m); o = bpy.data.objects.new('l', me); bpy.context.scene.collection.objects.link(o); o.matrix_world = T_(*p) @ Rz(quay)

MAT_NA = []                                                                 # vat the can vien sang: main ve them <canh>_m.png (mat na), make_power_cameos ve quang quanh no
def vien(f):
    """goi f() va ghi moi vat the no tao ra vao mat na"""
    cu = set(bpy.data.objects); f(); MAT_NA.extend(o.name for o in bpy.data.objects if o not in cu)
def ve_mat_na(tep):
    s = bpy.context.scene; [setattr(o, 'hide_render', o.type != 'CAMERA' and o.name not in MAT_NA) for o in bpy.data.objects]; s.render.film_transparent = True; s.cycles.samples = 4; s.render.image_settings.color_mode = 'RGBA'; s.render.filepath = tep; bpy.ops.render.render(write_still=True); MAT_NA.clear()
def anh(P, a, uv=((0, 0), (1, 0), (1, 1), (0, 1)), phat=0.):
    """tam phang mang anh numpy (cao, rong, 3) 0..1; phat > 0: tu sang"""
    h, w = a.shape[:2]; im = bpy.data.images.new('a', w, h, float_buffer=True); im.colorspace_settings.name = 'sRGB'; im.pixels.foreach_set(np.dstack([a, np.ones((h, w))])[::-1].astype(np.float32).ravel()); m = bpy.data.materials.new('a'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; b = nt.nodes.new('ShaderNodeEmission' if phat else 'ShaderNodeBsdfDiffuse'); nt.links.new(t.outputs[0], b.inputs[0]); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(b.outputs[0], o.inputs[0])
    if phat: b.inputs[1].default_value = phat
    me = bpy.data.meshes.new('a'); me.from_pydata(P, [], [(0, 1, 2, 3)]); u = me.uv_layers.new(); [setattr(u.data[i], 'uv', v) for i, v in enumerate(uv)]; me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new('a', me))
def fbm(h, w, co, seed, oc=6):
    g = np.random.default_rng(seed); o = np.zeros((h, w)); k = 1.
    for i in range(oc):
        n = int(co * 2**i) + 2; q = g.random((n + 1, n + 1)); y, x = np.linspace(0, n - .001, h), np.linspace(0, n - .001, w); a, b = y.astype(int), x.astype(int); f, e = (y - a)[:, None], (x - b)[None]; f = f * f * (3 - 2 * f); e = e * e * (3 - 2 * e); a1, b1 = np.minimum(a + 1, n), np.minimum(b + 1, n); o += k * ((q[a][:, b] * (1 - e) + q[a][:, b1] * e) * (1 - f) + (q[a1][:, b] * (1 - e) + q[a1][:, b1] * e) * f); k *= .5
    return (o - o.min()) / np.ptp(o)

def du_ben(c, R, cao, m, m2, md, noi, mui=14, nghieng=0.):
    """du nhin ngang, vom det, mui phong; day thu ve cac diem noi"""
    M = T_(*c) @ Ry(nghieng); bm = bmesh.new(); N, K = mui * 6, 12; rg = []
    for j in range(K + 1):
        t = j / K; e = t * 1.62; q = []
        for i in range(N): a = i * 2 * pi / N; g = abs(cos(a * mui / 2)); k = 1 - .10 * g * t**1.5; q.append(bm.verts.new(M @ Vector((R * sin(e) * k * cos(a), R * sin(e) * k * sin(a), cao * cos(e) + .07 * R * g * t**6))))
        rg.append(q)
    for a, b in zip(rg, rg[1:]): [bm.faces.new((a[i], a[(i + 1) % N], b[(i + 1) % N], b[i])) for i in range(N)]
    o = dat(bm, m); o.data.materials.append(m2); [setattr(p, 'material_index', (p.index % N) // 6 % 2) for p in o.data.polygons]; o.modifiers.new('s', 'SOLIDIFY').thickness = .03 * R
    for i in range(mui): a = (i + .5) * 2 * pi / mui; ong(md, [M @ Vector((R * .98 * cos(a), R * .98 * sin(a), 0)), Vector(noi[i % len(noi)])], .011 * R, 5)

# ---------- Nga ----------
def overload():
    """qua cau dien lon phong tia kin khung (loai canh: Overcharge)"""
    troi((6, 12, 48), (14, 26, 86), (3, 6, 24), .5, 2.4, .8, .7, quang=((60, 100, 230), (0, 1, 0)), qk=.9, qr=20); s1 = vl('s', (190, 216, 255), phat=24); s2 = vl('s2', (90, 130, 255), phat=9); g = random.Random(8); cau(vl('l', (170, 206, 255), phat=5), (0, 0, 0), .85)
    for i in range(13): a = i * 2 * pi / 13 + g.uniform(-.15, .15); d = Vector((cos(a), g.uniform(-.3, .1), sin(a))); tia(s1, d * .8, d * g.uniform(3.9, 5.6), .055, .11, i + 3, 2)
    for i in range(16): a = i * 2 * pi / 16; b = a + g.uniform(.5, .9); tia(s2, (2.05 * cos(a), -.2, 2.05 * sin(a)), (2.05 * cos(b), -.2, 2.05 * sin(b)), .035, .10, i + 60)
    for i in range(12): a = g.uniform(0, 6.28); b = a + g.uniform(1, 2.4); tia(s2, (.95 * cos(a), -.5, .95 * sin(a)), (.95 * cos(b), -.5, .95 * sin(b)), .03, .16, i + 90)
    may((0, -9.5, .1), (0, 0, -.35), 52)

def tha_xe(xe, sang_nen=0):
    v = vl('v', (104, 102, 88), 0, .85, san=.3, go=.3, co=1.2); v2 = vl('v2', (74, 74, 72), 0, .85, san=.3); dy = vl('dy', (92, 94, 92), 0, .8); toi = vl('t', (60, 62, 54), 0, .8); return v, v2, dy, toi
def tankdrop():
    """Rhino dung ngay ngan duoi du, hai chiec nua phia xa (loai canh: Tank Drop)"""
    troi((84, 134, 188), (168, 200, 224), (228, 236, 240), 1., 2.3, .8, 1.); v, v2, dy, toi = tha_xe(0); X = T_(.9, 0, -1.6) @ Rz(-112); rhino((.9, 0, -1.75), Rz(-114), .1, mau_xe((104, 104, 72), (140, 34, 26)))
    hop(toi, (.9, 0, -1.85), (4.6, 6.6, .22), T_(.9, 0, 0) @ Rz(-24) @ T_(-.9, 0, 0), .05); du_ben((1.8, 1.5, 4.9), 3.9, 2.2, v, v2, dy, [(-.9, -1.4, .2), (2.7, -1.6, .2), (-.6, 2.4, .2), (3., 2., .2)], 16, 8)
    du_ben((-6.6, 11, 7.0), 3.5, 2.1, v2, v, dy, [(-6.9, 11, 2.2)], 12); rhino((-6.9, 11, .7), Rz(-100), .085, mau_xe((96, 96, 74), (120, 40, 30))); du_ben((16, 34, 11.5), 3.6, 2.2, v2, v, dy, [(16, 34, 6)], 12); hop(toi, (16, 34, 5), (4, 3, 1.6), None, .3)
    den('SUN', (-6, -7, 9), (0, 0, 0), 3.4, (255, 246, 228), 6); den('AREA', (3, -10, 0), (0, 0, 0), 900, (210, 224, 240), 8); may((-.2, -13.4, 1.4), (.2, 0, 1.9), 43)

# ---------- Eastern Bastion ----------

def reinforce():
    """xe tang Dong Au trong quang xanh thep (loai canh: Invulnerable)"""
    troi((14, 26, 60), (44, 74, 136), (8, 16, 38), .7, 2.2, .8, .9, quang=((90, 140, 220), (.05, 1, .05)), qk=1., qr=26); vien(lambda: rhino((0, 0, -.4), Rz(-54), .105, mau_xe((112, 134, 168), (84, 118, 176), .6))); dat_nen(vl('n', (70, 92, 130), .2, .5, san=.3, go=.4, co=.7), -.45, 60, .05, 60)
    den('AREA', (-6, -7, 7), (0, 0, .5), 1700, (190, 216, 255), 4); den('AREA', (6, 4, 4), (0, 0, 1), 1700, (90, 150, 255), 5); may((-.6, -11, 2.3), (.1, 0, .85), 48)

def drones():
    """ba drone bay ngang tren mat dat nhin tu tren, chan troi hung vang luc (loai canh: Rad Attack)"""
    troi((110, 116, 84), (214, 214, 142), (90, 90, 62), .8, 2., .8, 1., (1, 1, 2), ((250, 252, 170), (-.2, 1, .05)), .9, 34); th = vl('t', (112, 116, 92), .3, .5, san=.35, go=.2, co=1.8); m = vl('m', (140, 40, 28), .1, .5); x = vl('x', (120, 255, 60), phat=1.7); toi = vl('o', (34, 36, 32), .4, .5); vv = vl('v', (196, 168, 44), 0, .6)
    a = fbm(400, 400, 7, 5); b = fbm(400, 400, 3, 9); anh([(-60, -10, -14), (60, -10, -14), (60, 110, -14), (-60, 110, -14)], np.clip(np.stack([.42 + .42 * (a - .5) + .12 * b, .36 + .36 * (a - .5) + .10 * b, .21 + .20 * (a - .5)], -1), 0, 1))
    for c, k in (((-.2, 0, -.1), .74), ((5.0, 7, 2.6), .74), ((-5.6, 10, 2.4), .74)): bay(c, Rz(-50) @ Rx(4) @ Ry(38), th, m, x, toi, vv, k)
    den('SUN', (-6, -3, 9), (0, 0, 0), 4., (255, 246, 206), 5); den('AREA', (4, -8, -2), (0, 0, 0), 420, (206, 226, 160), 5); may((.6, -11.4, 5.4), (.2, 0, .35), 44)

def trefoil(m, c, R):
    for i in range(3):
        a0 = pi / 2 + i * 2 * pi / 3; V = [(r * cos(a0 + t), r * sin(a0 + t)) for r, T in ((R * .30, 1), (R, -1)) for t in [T * (-.52 + 1.04 * q / 20) for q in range(21)]]; dat(loft([[(c[0] + x, c[1] + d, c[2] - z) for x, z in V] for d in (0, .25)]), m, False)
    tron(m, (c[0], c[1], c[2]), (c[0], c[1] + .25, c[2]), [(0, R * .2), (1, R * .2)], 40)
def enchant():
    """xe tang truoc dau hieu phong xa lon phat sang (loai canh: Nuclear Path)"""
    troi((30, 62, 8), (120, 170, 20), (14, 30, 6), .8, 2.4, .5, 1., quang=((236, 255, 120), (.02, 1, .16)), qk=1., qr=40); tron(vl('x', (196, 240, 40), phat=1.5), (.2, 9, 3.6), (.2, 9.3, 3.6), [(0, 6.2), (1, 6.2)], 80); trefoil(vl('d', (26, 40, 10), 0, .9), (.2, 8.6, 3.6), 5.5)
    vien(lambda: khoi(['ebloc/ebsvg'], T_(0, 0, -.6) @ Rz(40) @ Matrix.Scale(.080, 4), (120, 40, 20), 1.1, .5, .3, .7)); dat_nen(vl('g', (54, 64, 30), .1, .5, san=.6, go=.6, co=.6), -.45, 60, .15, 100)
    den('AREA', (1, 6, 6), (0, 0, 1), 3200, (206, 255, 80), 5); den('AREA', (5, -8, 5), (0, 0, 1), 900, (226, 240, 190), 5); may((.6, -11.6, 1.7), (.1, 0, 1.75), 47)

# ---------- Latin Union ----------

def surge():
    """xe Vulcan truoc tuong lua napalm (loai canh: Nuclear Path)"""
    troi((90, 20, 8), (230, 90, 20), (40, 10, 6), .7, 2, .7, .9); lua_tam((0, 9, -2.4), 28, 14, 0, 6, 1); lua_tam((-3, 6.4, -1.8), 20, 8.6, 6, 5, 4); lua_tam((6, 5.2, -1.6), 14, 6.4, -8, 5, 7)
    khoi(['latin/ltvul', 'latin/ltvultur'], T_(0, 0, -.5) @ Rz(-44) @ Matrix.Scale(.092, 4), (200, 34, 24), 1.25, .6, .1, .55); dat_nen(vl('n', (60, 34, 24), 0, .8, go=.6), -.5, 60, .1, 60); den('AREA', (0, 5.4, 4), (0, 0, 0), 2600, (255, 130, 40), 7); den('AREA', (-6, -7, 6), (0, 0, 0), 2600, (255, 232, 210), 4); den('AREA', (7, -2, 2), (0, 0, 1), 700, (255, 100, 36), 4); may((-.7, -11.4, 2.7), (.05, 0, 1.0), 45)

# ---------- Dong Minh ----------

def humvee(M, mau, phe=(30, 70, 160)):
    """xe Humvee dung tay: mui thap, bon cua, kinh dung, banh to; huong -Y"""
    o = vl('hm', mau, .1, .55, san=.3, go=.2, co=2.5); o2 = vl('hm2', [v * .78 for v in mau], .1, .6, san=.3); den_ = vl('hd', (30, 30, 32), 0, .8); kinh = vl('hk', (40, 58, 74), .3, .12); lop = vl('hl', (34, 33, 33), 0, .9, san=.3, go=.4, co=6); mam = vl('hmm', [v * .9 for v in mau], .3, .5); ph = vl('hp', phe, .1, .45); de = vl('hde', (255, 244, 206), phat=4)
    def tam(m, P, x0, x1, b=.05): dat(loft([[(x, y, z) for y, z in P] for x in (x0, x1)]), m, False, b, M)
    tam(o, [(-2.35, .72), (-2.40, 1.30), (-.85, 1.52), (-.85, .62)], -1.02, 1.02, .07); tam(o, [(-.85, .55), (-.85, 1.52), (2.35, 1.55), (2.35, .7)], -1.06, 1.06, .06); tam(o, [(-.62, 1.5), (-.18, 2.12), (1.35, 2.14), (2.3, 1.55)], -.96, .96, .06); hop(ph, (0, -1.6, 1.44), (.8, 1.0, .06), M @ T_(0, 0, 0) @ Rx(-0) , .01) if 0 else tam(ph, [(-2.05, 1.365), (-2.05, 1.40), (-1.15, 1.52), (-1.15, 1.485)], -.55, .55, 0)
    for s in (-1, 1): tam(kinh, [(-.625, 1.58), (-.665, 1.60), (-.27, 2.07), (-.23, 2.05)], *sorted((s * .06, s * .86)), 0); tam(kinh, [(-.42, 1.62), (-.10, 2.02), (.42, 2.02), (.42, 1.62)], *sorted((s * .95, s * .975)), 0); tam(kinh, [(.56, 1.62), (.56, 2.02), (1.28, 2.02), (1.60, 1.62)], *sorted((s * .95, s * .975)), 0)
    tam(den_, [(-2.44, .80), (-2.46, 1.22), (-2.41, 1.22), (-2.38, .80)], -.62, .62, 0); [hop(o, (-.54 + i * .18, -2.46, 1.0), (.06, .06, .44), M, 0) for i in range(7)]; hop(den_, (0, -2.52, .62), (1.9, .16, .22), M, .04)
    for s in (-1, 1):
        cau(de, M @ Vector((s * .80, -2.40, 1.06)), .125 * M.to_scale().x, n=16); hop(o2, (s * 1.02, -1.62, 1.22), (.34, 1.46, .12), M, .04); hop(o2, (s * 1.04, 1.55, 1.26), (.30, 1.46, .12), M, .04); hop(den_, (s * 1.24, -.55, 1.62), (.26, .08, .26), M, .02); hop(o2, (s * 1.07, .5, .98), (.05, 1.5, .72), M, .02)
        for y in (-1.62, 1.52): k = M.to_scale().x; tron(lop, M @ Vector((s * .74, y, .56)), M @ Vector((s * 1.18, y, .56)), [(0, .50 * k), (.12, .57 * k), (.88, .57 * k), (1, .50 * k)], 36, True); tron(mam, M @ Vector((s * 1.18, y, .56)), M @ Vector((s * 1.21, y, .56)), [(0, .30 * k), (1, .26 * k)], 24)
    vong(o2, M @ Vector((0, .5, 2.2)), .42 * M.to_scale().x, .06 * M.to_scale().x, M.to_3x3() @ Vector((0, 0, 1)))
def vehdrop():
    """Humvee treo duoi du, nhin tu tren xuong dong bang xa (loai canh: Bloodhounds, Tank Drop)"""
    troi((112, 152, 196), (208, 210, 200), (240, 240, 236), 1., 2.2, .8, 1.); a = fbm(400, 400, 8, 5); b = fbm(400, 400, 3, 2); anh([(-160, 20, -40), (160, 20, -40), (160, 420, -40), (-160, 420, -40)], np.clip(np.stack([.56 + .30 * (a - .5) + .14 * (b - .5), .49 + .28 * (a - .5) + .16 * (b - .5), .36 + .22 * (a - .5)], -1), 0, 1)); v = vl('v', (46, 78, 130), 0, .8, san=.25, go=.25, co=1.2); v2 = vl('v2', (178, 182, 180), 0, .8, san=.2, go=.25, co=1.2); dy = vl('dy', (104, 104, 100), 0, .8); go = vl('g', (110, 92, 66), 0, .85, san=.4)
    X = T_(-.5, 0, -1.7) @ Rz(-38) @ Rx(3); humvee(X @ Matrix.Scale(1.22, 4), (142, 128, 96)); hop(go, (0, 0, -.12), (3.4, 6.4, .24), X, .05); P = [X @ Vector((sx * 1.6, sy * 3., 0)) for sx in (-1, 1) for sy in (-1, 1)]; du_ben((.7, 1.4, 4.5), 3.8, 2.1, v, v2, dy, P, 16, 6)
    for c, k in (((9.4, 17, 5.0), 1.), ((-13, 34, 9.4), 1.1)): du_ben(c, 3.5 * k, 2.1 * k, v, v2, dy, [(c[0], c[1], c[2] - 4.6 * k)], 12); humvee(T_(c[0], c[1], c[2] - 6.6 * k) @ Rz(-30) @ Matrix.Scale(.95 * k, 4), (134, 122, 94))
    den('SUN', (-6, -7, 9), (0, 0, 0), 3.8, (255, 244, 222), 5); den('AREA', (4, -10, 0), (0, 0, 0), 900, (216, 224, 236), 8); may((-.3, -13, 2.5), (.1, 0, 1.45), 43)

def scan():
    """vong quet dong tam trum tren ban do nhin tu quy dao, tam sang (loai canh: Satellite Scan)"""
    troi((10, 14, 34), (26, 36, 74), (6, 8, 22), .5, 2, .4, .6); n = 700; a = fbm(n, n, 4, 21, 7); b = fbm(n, n, 12, 8); dat_ = np.clip((a - .50) / .03, 0, 1)[..., None]; sau = np.array([.10, .15, .30]) + .10 * b[..., None] * np.array([.6, .9, 1.4]); bo = np.array([.30, .34, .42]) * (.55 + .7 * b[..., None]); im = sau * (1 - dat_) + bo * dat_; bien = np.clip(1 - abs(a - .5) / .012, 0, 1)[..., None]; im = im + bien * np.array([.10, .16, .26]); y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]; r = np.hypot(x, y); t = np.arctan2(y, x); q = np.zeros((n, n))
    for R, w, k in ((.12, .010, 1.), (.24, .008, .8), (.37, .011, 1.), (.52, .008, .8), (.68, .010, .8)): q += k * np.exp(-((r - R) / w)**2) * (.65 + .35 * (np.sin(t * 24) > -.2))
    q += .55 * (np.exp(-(x / .005)**2) + np.exp(-(y / .005)**2)) * (r < .72); q += 1.2 * np.exp(-(r / .07)**2) + .55 * np.exp(-(r / .25)**2) + .45 * np.clip(1 - ((-t - .6) % (2 * pi)) / 1.1, 0, 1)**1.5 * (r < .7); im = np.clip(im * .40 + q[..., None] * np.array([.70, .84, 1.]), 0, 1); anh([(-13, -9, 0), (13, -9, 0), (13, 17, 0), (-13, 17, 0)], im, phat=1.); may((1.0, -10.4, 9.4), (0, 2.6, -.1), 40)

def mark():
    """man hinh ngam dem: xe tang dich trong tam ngam do (loai canh: Target Painter)"""
    troi((14, 40, 40), (50, 104, 92), (8, 26, 28), .8, 2.2, .7, .95); dat_nen(vl('dt', (56, 92, 78), 0, .95, san=.5, go=.7, co=.7), -.05, 90, .25, 120); rhino((0, 0, 0), Rz(-118), .1, mau_xe((118, 150, 118), (120, 60, 46), .4)); p = Vector((-.5, -11.4, 4.3)); t = Vector((.05, 0, 1.15)); d = (p - t).normalized(); c = t + d * 5.4 + Vector((0, 0, .12)); u = Vector((0, 0, 1)).cross(d).normalized(); w = d.cross(u); do = vl('d', (232, 52, 44), phat=2.2)
    for R, r in ((1.18, .034), (.62, .028)): vong(do, c, R, r, d)
    for a in range(4): e = u * cos(a * pi / 2) + w * sin(a * pi / 2); ong(do, [c + e * .40, c + e * 1.62], .03, 6)
    cau(do, c, .05, n=10); den('AREA', (-6, -7, 8), (0, 0, 1), 1900, (190, 255, 220), 4); den('SUN', (5, 8, 5), (0, 0, 0), 2.4, (140, 236, 190), 5); may(p, t, 47)

def chu3(m, s, M, co): c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = co; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = .02; c.offset = .012; o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); o.matrix_world = M @ Rx(90); o.data.materials.append(m); return o
def dong_ho(X, R, mat, bac, den_, so, gio, phut, kieu='la'):
    A = lambda p: X @ Vector((p[0], p[2], p[1])); n = (X.to_3x3() @ Vector((0, 1, 0))).normalized(); O = [tron(mat, A((0, 0, .1)), A((0, 0, -.05)), [(0, R), (1, R)], 90), vong(bac, A((0, 0, -.2)), R + .28, .42, n), vong(bac, A((0, 0, -.42)), R - .10, .09, n)]
    for i in range(60):
        a = i * pi / 30; p = lambda r: A((r * sin(a), r * cos(a), -.09))
        O.append(ong(den_, [p(R * .885), p(R * .95)], (.075 if i % 5 == 0 else .03) * R / 4, 6))
    for i, s in enumerate(so): a = i * pi / 6; o = chu3(den_, s, X @ T_(R * .70 * sin(a), -.09, R * .70 * cos(a)) @ (Ry(math.degrees(a)) if kieu == 'la' else Matrix()), R * .27); O.append(o)
    for g, L, w in ((gio, .50, .15), (phut, .80, .10)): b = X @ T_(0, -.45, 0) @ Ry(g); O.append(dat(loft([[(-w, s, -.16 * R), (w, s, -.16 * R), (w * 1.6, s, L * R * .72), (0, s, L * R), (-w * 1.6, s, L * R * .72)] for s in (-.04, .04)]), den_, False, .01, b))
    O.append(cau(bac, A((0, 0, -.5)), .06 * R)); return O

def rewind():
    """nua mat dong ho ben phai bi keo thanh vet sang ve ben trai (loai canh: Backwarp); vet keo lam o make_power_cameos"""
    troi((2, 8, 24), (4, 14, 40), (1, 4, 14), .5, 2, .3, .5); dong_ho(T_(3.5, 0, -1.0) @ Rz(-6), 4.3, vl('m', (120, 176, 240), phat=.9), vl('b', (70, 120, 200), .8, .3), vl('d', (6, 16, 44), .2, .5), '12 1 2 3 4 5 6 7 8 9 10 11'.split(), -30, -78, 'so'); den('AREA', (-6, -7, 7), (3, 0, 0), 1300, (150, 200, 255), 4); may((0, -11.6, .2), (0, 0, .2), 45)

CANH = dict(overload=overload, tankdrop=tankdrop, reinforce=reinforce, nukedrones=drones, enchant=enchant, surge=surge, vehdrop=vehdrop, rewind=rewind, scan=scan, mark=mark)      # cac chieu con lai dung tranh cua chu mod (bang TRANH trong make_power_cameos.py)
if __name__ == '__main__':
    for n in sys.argv[4].split(','): s = moi(); CANH[n](); s.render.filepath = os.path.join(sys.argv[3], n + '.png'); bpy.ops.render.render(write_still=True); MAT_NA and ve_mat_na(os.path.join(sys.argv[3], n + '_m.png')); print('xong', n, flush=True)
