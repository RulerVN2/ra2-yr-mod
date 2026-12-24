"""Canh ba chieu cho cameo chieu ho tro cua Latin Union va phe Dong Minh; cung cach va cung do nghe voi cameo_chieu.py (moi chieu mot canh, mot tong mau, mot vat the to).
Chay: python tools/blender/cameo_chieu2.py <normals.json> <unit.pal> <thu muc ra> <canh,...>; bien THAP = thu muc dump cua canh flametower (node tools/orbital_uplink/dump.js), chi can cho canh flame
"""
import json, os, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]
import cameo_chieu as C; from cameo_chieu import *
import numpy as np
AS = os.path.join(HERE, '..', '..', 'assets'); Rz = lambda g: Matrix.Rotation(rad(g), 4, 'Z'); Rx = lambda g: Matrix.Rotation(rad(g), 4, 'X'); Ry = lambda g: Matrix.Rotation(rad(g), 4, 'Y'); T_ = lambda *p: Matrix.Translation(p)

def khoi(tep, M, phe=(150, 26, 20), sang=1., nham=.55, kim=.1, gam=1.):
    """khoi voxel cua mod thanh luoi: chi cac mat ngoai, mau tung o, phap tuyen muot lay tu tep"""
    from polish_abrams import load
    import struct
    P = np.frombuffer(open(sys.argv[2], 'rb').read(), np.uint8).reshape(256, 3) * 255 / 63; nn = np.array(json.load(open(sys.argv[1]))['nn'], float); V = []; F = []; K = []; N = []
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
                        F.append(g); K.append([*lin((255 * (c / 255)**gam * sang).clip(0, 255)), 1]); n = nn[min(r, len(nn) - 1)]; N += [(n[1], -n[0], n[2])] * 4
    me = bpy.data.meshes.new('k'); me.from_pydata(V, [], F); a = me.color_attributes.new('mau', 'FLOAT_COLOR', 'CORNER'); a.data.foreach_set('color', np.repeat(np.array(K, np.float32), 4, 0).ravel())
    m = vl('khoi', (100, 100, 100), kim, nham); nt = m.node_tree; b = nt.nodes['Principled BSDF'] if 'Principled BSDF' in nt.nodes else [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]; at = nt.nodes.new('ShaderNodeVertexColor'); at.layer_name = 'mau'; nt.links.new(at.outputs[0], b.inputs['Base Color'])
    for l in list(b.inputs['Normal'].links): nt.links.remove(l)
    me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(F)); me.normals_split_custom_set(N); o = bpy.data.objects.new('k', me); bpy.context.scene.collection.objects.link(o); o.matrix_world = M; return o

def lua_tam(p, rong, cao, quay=0., k=6., seed=0, toi=(120, 20, 4), giua=(255, 120, 20), choi=(255, 226, 130)):
    """tuong lua: tam phang tu sang, mau theo nhieu keo doc, mo dan len tren"""
    m = bpy.data.materials.new('lua'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); L = nt.links; N = lambda t: nt.nodes.new('ShaderNode' + t); tc = N('TexCoord'); mp = N('Mapping'); mp.inputs['Scale'].default_value = (rong * .34, 1, cao * .15); mp.inputs['Location'].default_value = (seed * 3.1, 0, 0); L.new(tc.outputs['UV'], mp.inputs[0])
    s0 = N('SeparateXYZ'); L.new(tc.outputs['UV'], s0.inputs[0]); cb = N('CombineXYZ'); mu = N('Math'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = rong * .5; L.new(s0.outputs[0], mu.inputs[0]); L.new(mu.outputs[0], cb.inputs[0]); mv = N('Math'); mv.operation = 'MULTIPLY'; mv.inputs[1].default_value = cao * .17; L.new(s0.outputs[1], mv.inputs[0]); L.new(mv.outputs[0], cb.inputs[1]); cb.inputs[2].default_value = seed
    n = N('TexNoise'); n.inputs['Scale'].default_value = 1.1; n.inputs['Detail'].default_value = 6; n.inputs['Distortion'].default_value = 1.1; L.new(cb.outputs[0], n.inputs['Vector']); a = N('Math'); a.operation = 'SUBTRACT'; L.new(n.outputs[0], a.inputs[0]); h = N('Math'); h.operation = 'MULTIPLY_ADD'; h.inputs[1].default_value = .55; h.inputs[2].default_value = -.22; L.new(s0.outputs[1], h.inputs[0]); L.new(h.outputs[0], a.inputs[1])
    r = N('ValToRGB'); e = r.color_ramp.elements; e[0].position = .26; e[0].color = (0, 0, 0, 1); e[1].position = .84; e[1].color = (*lin(choi), 1); q = e.new(.44); q.color = (*lin(toi), 1); q = e.new(.62); q.color = (*lin(giua), 1); L.new(a.outputs[0], r.inputs[0])
    em = N('Emission'); em.inputs[1].default_value = k; L.new(r.outputs[0], em.inputs[0]); tr = N('BsdfTransparent'); ad = N('MixShader'); al = N('MapRange'); al.inputs[1].default_value = .22; al.inputs[2].default_value = .42; L.new(a.outputs[0], al.inputs[0]); L.new(al.outputs[0], ad.inputs[0]); L.new(tr.outputs[0], ad.inputs[1]); L.new(em.outputs[0], ad.inputs[2]); o = N('OutputMaterial'); L.new(ad.outputs[0], o.inputs[0])
    me = bpy.data.meshes.new('l'); me.from_pydata([(-rong / 2, 0, 0), (rong / 2, 0, 0), (rong / 2, 0, cao), (-rong / 2, 0, cao)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', v) for i, v in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(m); o = bpy.data.objects.new('l', me); bpy.context.scene.collection.objects.link(o); o.matrix_world = T_(*p) @ Rz(quay)

def cum_khoi(m, c, r, n, seed, det=1.):
    """dam khoi: nhieu cau xu xi chong nhau"""
    g = random.Random(seed); c = Vector(c)
    for i in range(n):
        a, t = i * 2.4 + g.uniform(-.4, .4), ((i + .5) / n)**.5; k = r[2] * g.uniform(.55, 1.05); p = c + Vector((r[0] * t * cos(a), r[1] * t * sin(a), r[2] * g.uniform(-.2, .75) * (1.1 - t))); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1)
        for v in bm.verts: q = v.co * 1.4 + p; f = 1 + .34 * noise.noise(q * 1.1) + .20 * (1 - abs(noise.noise(q * 2.4)) * 2) + .10 * (1 - abs(noise.noise(q * 5.2)) * 2); v.co *= f * k
        dat(bm, m, M=Matrix.Translation(p))

# ---------- Latin Union ----------
def sung(M, th, go):
    """sung truong nong dung doc truc Z (goc o bang sung, mieng nong tren cung)"""
    A = lambda p: M @ Vector(p); tron(th, A((0, 0, 3.4)), A((0, 0, 7.4)), [(0, .085), (.9, .075), (.9, .12), (1, .12)], 14); tron(th, A((0, -.24, 3.6)), A((0, -.24, 5.6)), [(0, .10), (1, .07)], 12); hop(th, (0, .02, 2.75), (.26, .52, 1.9), M, .05); hop(go, (0, -.06, 4.25), (.34, .50, 1.25), M, .10); hop(th, (0, -.14, 6.9), (.07, .36, .10), M, .01)
    dat(loft([[(-.13, -.22, 1.9), (.13, -.22, 1.9), (.13, .28, 1.9), (-.13, .28, 1.9)], [(-.15, -.05, .9), (.15, -.05, .9), (.15, .50, .9), (-.15, .50, .9)], [(-.16, .0, 0), (.16, .0, 0), (.16, .92, 0), (-.16, .92, 0)]]), go, False, .05, M); P = [(0, .28 + .95 * (t / 8), 3.15 + .55 * (t / 8)**2 * 1.2) for t in range(9)]
    dat(loft([[(-.11, y, z - .24), (.11, y, z - .24), (.11, y + .05, z + .24), (-.11, y + .05, z + .24)] for _, y, z in P]), th, False, .03, M); hop(go, (0, .58, 2.0), (.17, .72, .24), M @ T_(0, 0, 0), .06)

def la_co(m, p, L, W, huong, ru=.55, cuon=.25, seed=0):
    """la dai cong ru, gan giua lom"""
    d = Vector(huong).normalized(); s = d.cross(Vector((0, 0, 1))); s = s.normalized() if s.length > .05 else Vector((1, 0, 0)); bm = bmesh.new(); R = []; g = random.Random(seed)
    for i in range(17):
        t = i / 16; c = Vector(p) + d * L * t - Vector((0, 0, ru * L * t * t)); w = W * sin(pi * min(1, t * .96 + .04))**.75 * (1 - .25 * t); R.append([bm.verts.new(c + s * w * u + Vector((0, 0, cuon * W * abs(u)**1.2 + .03 * W * sin(t * 40)))) for u in (-1, -.5, 0, .5, 1)])
    for a, b in zip(R, R[1:]): [bm.faces.new((a[i], a[i + 1], b[i + 1], b[i])) for i in range(4)]
    o = dat(bm, m); o.modifiers.new('s', 'SOLIDIFY').thickness = .02

def cay_co(p, cao, tm, lm, seed=0, nghieng=.1):
    g = random.Random(seed); P = [Vector(p) + Vector((nghieng * cao * (t / 8)**2, 0, cao * t / 8)) for t in range(9)]; ong(tm, P, [.32 - .015 * t for t in range(9)], 10)
    for i in range(13): a = i * 2 * pi / 13 + g.uniform(-.2, .2); la_co(lm, P[-1], cao * .52 * g.uniform(.85, 1.1), .42, (cos(a), sin(a), g.uniform(.15, .7)), .62, .5, i)

def resistance():
    """ba khau sung truong dung chum giua trai rung luc nang chieu, khan do buoc o dau nong"""
    troi((150, 104, 52), (250, 204, 118), (120, 78, 40), .7, 2., .55, 1.05, quang=((255, 240, 176), (.30, 1, .16)), qk=1., qr=36); th = vl('t', (44, 42, 42), .75, .36, co=4); go = vl('g', (142, 76, 34), 0, .42, san=.4, co=3); do = vl('d', (176, 24, 16), 0, .8, san=.3); dt = vl('n', (146, 108, 62), 0, .95, go=.6, co=1.); tm = vl('tm', (62, 44, 28), 0, .9); lm = vl('lm', (56, 66, 24), 0, .7, san=.4); lu = vl('lu', (98, 82, 48), 0, .9, san=.4, go=.5, co=1.5)
    dat_nen(dt, 0, 90, .16, 120); dinh = Vector((0, 0, 6.35))
    for i, a in enumerate((200, 318, 82)): c = Vector((2.55 * cos(rad(a)), 2.55 * sin(rad(a)), 0)); z = (dinh - c).normalized(); y = Vector((cos(rad(a)), sin(rad(a)), 0)); x = y.cross(z).normalized(); y = z.cross(x); sung(Matrix((x, y, z)).transposed().to_4x4().copy() if 0 else (Matrix.Translation(c) @ Matrix((x, y, z)).transposed().to_4x4()), th, go)
    for j in range(3): vong(do, (0, 0, 6.0 + j * .17), .42 - .03 * j, .13)
    la_co(do, (.35, -.35, 6.1), 1.9, .34, (.7, -.6, .1), .7, .2, 3); la_co(do, (.2, -.42, 6.05), 1.6, .30, (.1, -.8, .0), .9, .2, 4)
    bm = loft([[(-5, 0, 0), (0, 0, 6.4), (5, 0, 0)], [(-5, 11, 0), (0, 11, 6.4), (5, 11, 0)]]); dat(bm, lu, False, 0, T_(-8.5, 13, 0) @ Rz(24)); [cay_co((x, y, 0), h, tm, lm, i, n) for i, (x, y, h, n) in enumerate(((7.5, 15, 11, .12), (13, 24, 14, -.08), (-2, 30, 13, .1), (-14, 26, 15, .06)))]
    for x, y, r in ((-3.4, -.6, 0), (-3.1, .5, 30), (3.3, .9, -20)): hop(lu, (0, 0, .34), (1.5, .85, .68), T_(x, y, 0) @ Rz(r), .28)
    den('SUN', (4, 9, 4.4), (0, 0, 2), 4.2, (255, 206, 120), 4); den('AREA', (-6, -8, 6), (0, 0, 3), 900, (255, 226, 180), 5); may((.8, -11.6, 1.7), (.15, 0, 3.75), 46, 11.0, .9)

def flame():
    """Flame Turret cua mod nhin tu duoi len luc hoang hon do, chi co ngon lua moi o mieng voi"""
    D = os.environ['THAP']; inf = json.load(open(D + '/info.json')); troi((70, 96, 134), (206, 190, 178), (52, 66, 92), .8, 2.2, .8, 1., (1, 1, 2.6), ((255, 214, 170), (-.45, 1, .05)), .9, 26); by = {}; doi = {}
    for n in ('than', 'a10'):
        J = json.load(open(f'{D}/{n}.json'))
        for c, _, p in J['faces']: by.setdefault(c, []).append([(q[1], q[0], q[2]) for q in p])
    M = Rz(0) @ Matrix.Scale(.1, 4)
    for c, L in by.items():
        k = inf['pal'][c]; phe = 16 <= c < 32; s = max(k) - min(k); mm = vl(f'c{c}', (158, 24, 18) if phe else [min(255, v * .82) for v in k], 0 if phe or s > 40 else .55, .42, san=.3, go=.15, co=.6) if c not in (inf['glow'] or []) or c > 215 and c not in (254, 255, 212) else vl(f'c{c}', k, phat=5)
        for p in L:
            bm = bmesh.new(); V = [bm.verts.new(v) for v in p]
            try: bm.faces.new(V)
            except ValueError: bm.free(); continue
            doi.setdefault(c, (mm, []))[1].append(p); bm.free()
    for c, (mm, L) in doi.items():
        bm = bmesh.new(); [bm.faces.new([bm.verts.new(v) for v in p]) for p in L]; bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.02); dat(bm, mm, False, 0, M)
    dat_nen(vl('n', (112, 70, 46), 0, .95, go=.6, co=.8), 0, 90, .12, 120); tg = vl('tg', (70, 46, 38), 0, .9)
    for x, y, h in ((-9, 26, 4), (-4, 30, 6), (6, 28, 5), (11, 24, 3.4), (15, 30, 7)): hop(tg, (x, y, h / 2), (4, 3, h))
    den('SUN', (-7, 5, 5), (0, 0, 1), 4.0, (255, 206, 160), 4); den('AREA', (5, -7, 4), (0, 0, 2), 900, (232, 232, 240), 4); den('AREA', (-5, -6, 1), (0, 0, 2), 300, (180, 200, 240), 3); may((-1.4, -8.6, 1.05), (-.05, 0, 2.05), 48, 8.6, 2.6)

def smoke():
    """may bay rai khoi bay thap, sau duoi la man khoi the tich vang xam cuon len"""
    troi((150, 160, 172), (232, 214, 190), (208, 200, 192), .85, 1.8, .7, 1., quang=((255, 240, 210), (.4, 1, .1)), qk=.7, qr=40); dat_nen(vl('n', (104, 84, 62), 0, 1), -4.6, 120, .5, 60); s = bpy.context.scene; s.cycles.volume_step_rate = 2.5; s.cycles.volume_bounces = 2
    khoi(['latin/ltspl'], T_(-.3, 1., 2.75) @ Rz(140) @ Rx(-8) @ Matrix.Scale(.106, 4), (160, 30, 24), 1.05, gam=.72); m = bpy.data.materials.new('kh'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = lambda t: nt.nodes.new('ShaderNode' + t); L = nt.links; tc = N('TexCoord'); n = N('TexNoise'); n.inputs['Scale'].default_value = .36; n.inputs['Detail'].default_value = 6; n.inputs['Roughness'].default_value = .58; n.inputs['Distortion'].default_value = .5; L.new(tc.outputs['Object'], n.inputs['Vector'])
    sx = N('SeparateXYZ'); L.new(tc.outputs['Object'], sx.inputs[0]); h = N('MapRange'); h.inputs[1].default_value = -4.5; h.inputs[2].default_value = 4.; h.inputs[3].default_value = .30; h.inputs[4].default_value = .74; L.new(sx.outputs[2], h.inputs[0]); a = N('Math'); a.operation = 'SUBTRACT'; L.new(n.outputs[0], a.inputs[0]); L.new(h.outputs[0], a.inputs[1]); d = N('MapRange'); d.inputs[1].default_value = 0; d.inputs[2].default_value = .10; d.inputs[4].default_value = 3.2; L.new(a.outputs[0], d.inputs[0]); v = N('VolumePrincipled'); v.inputs['Color'].default_value = (*lin((246, 226, 200)), 1); v.inputs['Anisotropy'].default_value = .2; L.new(d.outputs[0], v.inputs['Density']); o = N('OutputMaterial'); L.new(v.outputs[0], o.inputs[1]); hop(m, (0, 9, -.3), (30, 15, 8.6), None, 0)
    den('SUN', (7, -1, 7), (0, 0, 0), 5.2, (255, 224, 184), 4); den('AREA', (-6, -8, 5), (0, 0, 0), 900, (206, 214, 232), 6); may((.4, -13.5, -.4), (.2, 0, .75), 42)

def ambush():
    """tac ke hoa nap trong la, mat xoay ve may quay: chieu goi ba linh Camaleon; khong ve nguoi, khong ve sung ban"""
    troi((6, 24, 18), (26, 66, 48), (2, 8, 8), .5, 2, .6, .8, quang=((170, 206, 120), (.35, 1, .2)), qk=.9, qr=30); la = [vl(f'l{i}', c, 0, .42, san=.45, go=.15, co=1.5) for i, c in enumerate(((36, 78, 34), (24, 58, 32), (58, 100, 40), (16, 40, 24)))]; da = vl('da', (112, 176, 44), 0, .5, san=.5, go=1., co=2.2, cu=(38, 104, 62)); mat = vl('mt', (206, 178, 60), 0, .45, san=.4, go=.8, co=3, cu=(116, 148, 40)); den_ = vl('d', (8, 10, 8), 0, .08); go = vl('g', (92, 66, 42), 0, .9, san=.5, go=1., co=1.6); cam = vl('c', (226, 120, 34), 0, .5, san=.3)
    # than: (x, tam z, nua day, nua cao); mom ben trai, gay va lung chay ra khoi khung ben phai
    P = [(-3.55, -.42, .12, .12), (-3.3, -.38, .42, .36), (-2.7, -.22, .74, .66), (-1.8, .0, 1.02, .98), (-.8, .22, 1.18, 1.24), (.3, .48, 1.16, 1.42), (1.2, .62, 1.0, 1.36), (2.0, .3, .94, 1.12), (3.0, -.1, 1.15, 1.3), (4.4, -.2, 1.45, 1.75), (6.4, -.2, 1.6, 2.1)]; R = []
    for t in range(61):
        u = t / 60 * (len(P) - 1); i = min(int(u), len(P) - 2); f = u - i; f = f * f * (3 - 2 * f) * .5 + f * .5; x, z, w, h = (P[i][k] * (1 - f) + P[i + 1][k] * f for k in range(4)); R.append([(x, w * cos(a) * (1 - .22 * max(0, sin(a))), z + h * sin(a)) for a in [q * 2 * pi / 56 for q in range(56)]])
    bm = loft(R)
    for v in bm.verts: n = Vector((0, v.co.y, v.co.z - .2)).normalized(); v.co += n * .055 * (1 - 2 * min(1, abs(noise.noise(v.co * 3.6)) * 3.2)) + n * .05 * noise.noise(v.co * 1.4)
    dat(bm, da)
    for s in (-1, 1): ong(da, [(-3.3, s * .30, .02), (-2.4, s * .62, .62), (-1.2, s * .80, 1.28), (0, s * .72, 1.92), (1.1, s * .36, 2.45), (1.75, 0, 2.62)], [.09, .15, .19, .20, .18, .10], 12)            # go tren mat chay len mao
    dat(loft([[(x, -.10, z0), (x, .10, z0), (x, .05, z1), (x, -.05, z1)] for x, z0, z1 in ((-.6, 1.2, 1.55), (.2, 1.6, 2.15), (1.0, 1.7, 2.5), (1.75, 1.4, 2.66), (2.05, 1.1, 2.2), (2.3, .9, 1.3))]), da)
    ong(den_, [(-3.42, -.32, -.52), (-2.8, -.76, -.50), (-2.0, -1.0, -.46), (-1.0, -1.17, -.36), (-.1, -1.18, -.12), (.4, -1.12, .16)], .045, 8); [tron(cam, (2.3 + i * .48, 0, .95 + .13 * i), (2.42 + i * .48, 0, 1.42 + .16 * i), [(0, .15), (1, .02)], 10) for i in range(8)]
    for x, z, r in ((1.2, .1, .5), (3.0, .3, .55), (3.6, -.7, .5), (4.4, .5, .6)): cau(cam, (x, -.72 - .1 * x, z), (r, .5, r * .62), n=24)
    c = Vector((-1.35, -.92, .52)); d = Vector((-.22, -1, .06)).normalized(); tron(mat, c, c + d * .78, [(0, .92), (.25, .86), (.55, .66), (.82, .44), (1, .30)], 48); [vong(mat, c + d * t, r, .055, d) for t, r in ((.14, .89), (.32, .80), (.48, .69), (.62, .57))]; cau(den_, c + d * .70, .30, n=28); cau(vl('lo', (255, 250, 230), phat=14), c + d * .98 + Vector((-.10, 0, .13)), .06, n=12)
    ong(go, [(-7, .6, -2.6), (-3, .3, -2.1), (0, .1, -1.95), (3, .3, -2.3), (8, .4, -2.2)], [.5, .55, .6, .62, .7], 20); [ong(da, [(1.9 + q * .5, -.9, -.7), (1.4 + q * .4, -1.2, -1.3), (1.2 + q * .45, -.75, -1.75), (1.1 + q * .4, -.5, -2.4)], [.36, .27, .24, .16], 14) for q in (0, 1)]
    g = random.Random(7)
    for i in range(60): a = g.uniform(0, 2 * pi); r = g.uniform(3.4, 8); la_co(la[g.randrange(4)], (r * cos(a) * 1.25, g.uniform(2.4, 9), r * sin(a) * .85 + .4), g.uniform(2., 3.8), g.uniform(.34, .7), (g.uniform(-1, 1) + .4 * cos(a), g.uniform(-1.0, .1), g.uniform(-.2, 1)), g.uniform(.2, .7), .3, i)
    for i, (x, z, hx, hz) in enumerate(((-5.0, -2.9, .8, .8), (3.9, -2.8, -.5, .9), (5.2, 2.8, -1, -.1), (-5.0, 3.5, 1, -.35), (1.8, 3.9, .2, -.4))): la_co(la[i % 3], (x, -2.4 + .3 * (i % 3), z), 2.9, .62, (hx, -.15, hz), .35, .3, i + 90)
    den('AREA', (-5, -6, 6), (-.5, 0, 0), 1500, (250, 246, 210), 3); den('AREA', (5, 6, 5), (0, 0, 0), 1900, (190, 236, 130), 4); den('AREA', (3, -6, -3), (0, 0, 0), 260, (110, 200, 190), 3); may((-1.5, -10.2, .9), (-.35, 0, .12), 47, 9.4, 2.)

def surge():
    """ba thung bom napalm nam chong truoc tuong lua"""
    troi((60, 8, 4), (190, 50, 12), (30, 6, 4), .6, 2, .7, .7); v = vl('v', (166, 160, 150), .45, .38, san=.3, go=.2, co=1.8, cu=(96, 62, 40)); cam = vl('c', (236, 104, 16), .1, .4, san=.25); den_ = vl('d', (24, 20, 20), .3, .5); go = vl('g', (70, 46, 30), 0, .9)
    lua_tam((0, 8, -3.6), 26, 13, 0, 7, 1); lua_tam((-3, 5.4, -3.2), 18, 8.4, 6, 6, 4); lua_tam((5, 4.2, -3.2), 14, 6.4, -8, 6, 7)
    def bom(c, q, k=1.):
        M = T_(*c) @ Rz(q) @ Matrix.Scale(k, 4); A = lambda p: M @ Vector(p); X = lambda m, a, b, P, n=48: tron(m, A((a, 0, 0)), A((b, 0, 0)), [(t, r * k) for t, r in P], n)
        X(v, -3.4, 3.2, [(0, .45), (.10, 1.02), (.2, 1.22), (.75, 1.22), (.9, .92), (1, .5)]); X(cam, -4.7, -3.1, [(0, .06), (.35, .5), (.75, .9), (1, 1.05)]); X(cam, -1.75, -1.0, [(0, 1.245), (1, 1.245)]); X(cam, .9, 1.65, [(0, 1.245), (1, 1.245)]); X(den_, -3.22, -3.02, [(0, 1.09), (1, 1.12)])
        for a in (45, 135, 225, 315): d = Vector((0, cos(rad(a)), sin(rad(a)))); dat(loft([[(1.9, *(d * .8 + d.cross(Vector((1, 0, 0))) * s * .05).yz), (3.9, *(d * .3 + d.cross(Vector((1, 0, 0))) * s * .05).yz), (4.2, *(d * 1.75 + d.cross(Vector((1, 0, 0))) * s * .04).yz), (3.2, *(d * 1.75 + d.cross(Vector((1, 0, 0))) * s * .04).yz)] for s in (-1, 1)]), den_, False, .02, M)
        for x in (-.7, .55): dat_vong(den_, A((x, 0, 1.36)), (.2 * k, .2 * k), .06 * k, Rz(q + 0))
    bom((-.2, -1.2, -1.75), 24); bom((3.1, 1.3, -1.8), 24); bom((1.5, .15, .32), 24)
    for x in (-3.5, 3.2): hop(go, (x, 0, -3.25), (.7, 8, .6), Rz(24), .05)
    dat_nen(vl('n', (46, 26, 20), 0, .8, go=.6), -3.5, 60, .1, 60); den('AREA', (0, 5.4, 2.5), (0, -2, -1), 3000, (255, 120, 30), 7); den('AREA', (-7, -6, 5), (0, 0, -1), 1300, (255, 210, 170), 4); den('AREA', (7, -4, 0), (0, 0, -1), 500, (255, 90, 30), 4); may((-2.7, -12.2, 1.2), (.2, 0, -.55), 50)

def wall():
    """ten lua lao cheo xuong buc tuong be tong da nut"""
    troi((74, 92, 128), (192, 196, 206), (56, 66, 92), .8, 2.1, .8, 1., (1, 1, 2), ((236, 232, 220), (-.35, 1, .25)), .8, 36); bt = [vl(f'b{i}', c, 0, .9, san=.35, go=.6, co=1.2) for i, c in enumerate(((150, 142, 132), (132, 122, 112), (166, 158, 146)))]; th = vl('t', (112, 116, 118), .5, .4, san=.3); do = vl('d', (190, 34, 20), .15, .4); toi = vl('o', (30, 32, 36), .5, .5); cam = vl('c', (238, 150, 30), .1, .4); g = random.Random(5); W = Rz(-24)
    for r in range(9):
        for i in range(-7, 8):
            x = i * 2.1 + (r % 2) * 1.05; z = -5.4 + r * .98
            if (x - .5)**2 / 3.2 + (z - 1.6)**2 / 3.0 < 1.0 or z > 1.0 + .5 * sin(i * 1.7) and abs(x - .5) < 2.4 or z > 2.6 + .8 * noise.noise(Vector((i * .9, r, 3))): continue
            hop(bt[g.randrange(3)], (x, g.uniform(-.05, .05), z), (2.0, 1.3, .92), T_(1.2, 3.4, 0) @ W, .07)
    for i in range(18): a = g.uniform(0, 2 * pi); hop(bt[g.randrange(3)], (0, 0, 0), [g.uniform(.25, .8) for _ in range(3)], T_(1.6 + 2.6 * cos(a) * g.random()**.5, 1.2 + g.uniform(-1.6, .8), 1.8 + 1.8 * sin(a) * g.random()**.5) @ Rz(g.uniform(0, 180)) @ Rx(g.uniform(0, 180)), .05)
    A = Vector((-4.5, -2.4, 4.7)); B = Vector((.75, .7, .45)); d = (B - A).normalized(); u = d.cross(Vector((0, 0, 1))).normalized(); w = u.cross(d); L = (B - A).length; Q = lambda t, r=0, a=0: A + d * t * L + (u * cos(a) + w * sin(a)) * r
    tron(th, Q(.05), Q(.72), [(0, .74), (1, .74)], 48); tron(do, Q(.72), Q(1.), [(0, .74), (.4, .66), (.78, .36), (1, .04)], 48); tron(toi, Q(-.05), Q(.06), [(0, .52), (1, .72)], 40); tron(cam, Q(.60), Q(.66), [(0, .755), (1, .755)], 48); tron(toi, Q(.71), Q(.735), [(0, .76), (1, .76)], 48); tron(toi, Q(.32), Q(.335), [(0, .755), (1, .755)], 48)
    for k in range(4):
        a = k * pi / 2 + pi / 4; n = (-u * sin(a) + w * cos(a)) * .05; dat(loft([[p + s * n for p in (Q(.34, .7, a), Q(.02, .7, a), Q(-.04, 1.75, a), Q(.12, 1.75, a))] for s in (-1, 1)]), do, False, .02); dat(loft([[p + s * n for p in (Q(.62, .7, a), Q(.44, .7, a), Q(.42, 1.2, a), Q(.50, 1.2, a))] for s in (-1, 1)]), toi, False, .02)
    den('SUN', (-7, -4, 9), (0, 0, 0), 3.8, (255, 232, 204), 4); den('AREA', (5, -8, 0), (0, 0, 0), 600, (150, 180, 230), 6); may((-.4, -11.6, .2), (-.35, 0, 1.15), 45)

# ---------- Dong Minh ----------
def nguoi(m, m2, c, k, dang=1):
    """linh du: hinh nho, chi doc duoc dang nguoi"""
    c = Vector(c); P = lambda *p: c + Vector(p) * k; tron(m, P(0, 0, .5), P(0, 0, 1.35), [(0, .20 * k), (.7, .29 * k), (1, .2 * k)], 14); cau(m2, P(0, 0, 1.62), (.20 * k, .22 * k, .21 * k), n=16); hop(m2, tuple(P(0, .25, .95)), (.46 * k, .28 * k, .6 * k), None, .05 * k)
    for s in (-1, 1): ong(m, [P(s * .26, 0, 1.25), P(s * .5, -.1, 1.55), P(s * .36, -.05, 2.05)], .085 * k, 8); ong(m, [P(s * .11, 0, .55), P(s * .18, -.16, .12), P(s * .16, .08, -.42)], .11 * k, 8)

def airborne():
    """du trang xanh nhin tu duoi len giua troi xanh"""
    troi((22, 72, 156), (84, 146, 212), (190, 216, 240), 1., 2., .55, 1., (1, 1, 1.8)); C.DU2 = (166, 166, 162); v = vl('v', (18, 50, 128), 0, .75, san=.2, go=.25, co=1.5); dy = vl('dy', (200, 206, 214), 0, .8); m = vl('m', (44, 50, 50), 0, .8); m2 = vl('m2', (24, 28, 34), .1, .6)
    for i, (x, y, z, k) in enumerate(((-1.3, 0, 3.1, 1.), (7.4, 8, 6.6, .95), (13.5, 30, 5., 1.))): du(v, dy, (x, y, z), 3.5 * k, 2.0 * k, (x + .1, y, z - 3.4 * k), .026, 12, .1 * i); nguoi(m, m2, (x + .1, y, z - 6.0 * k), 1.5 * k)
    den('SUN', (-4, -7, 10), (0, 0, 0), 4., (255, 248, 232), 4); den('AREA', (3, -8, -6), (0, 0, 3), 900, (170, 206, 246), 8); may((1.2, -10.6, -4.2), (.5, 0, 1.15), 39)

def vehdrop():
    """Humvee tren san khoang may bay van tai, cua duoi mo ra troi chieu"""
    troi((190, 128, 116), (255, 214, 156), (255, 236, 206), 1.1, 1.7, .8, 1.15, (1, 1, 2.2), ((255, 246, 214), (.05, 1, .02)), 1., 30); th = vl('t', (120, 112, 112), .3, .6, san=.3, go=.2); s2 = vl('s2', (74, 74, 82), .3, .5); do = vl('d', (255, 70, 40), phat=9); va = vl('va', (222, 176, 40), 0, .6); vai = vl('vai', (96, 90, 74), 0, .9, san=.4); N = 28
    def khung(y0, y1, R, r, m): dat(loft([[((q * cos(a)) * 1.02, y, 1.35 + q * sin(a) * .92) for q, y in ((R, y0), (R, y1), (r, y1), (r, y0))] for a in [(-.5 + i / N * 2) * pi for i in range(N + 1)]], False), m, False)
    dat(loft([[(4.35 * cos((-.5 + i / N * 2) * pi), y, 1.35 + 4.0 * sin((-.5 + i / N * 2) * pi)) for i in range(N)] for y in (-12, 8.8)], False), th)
    for i in range(5): khung(-3.6 + i * 3.0, -2.9 + i * 3.0, 4.3, 3.9, s2)
    hop(s2, (0, -2, -1.75), (7.2, 22, .3)); [hop(va, (s * 2.7, -2, -1.585), (.12, 22, .02), None, 0) for s in (-1, 1)]; hop(s2, (0, 12.3, -2.7), (6.4, 7.4, .3), Rx(0), .05)
    for s in (-1, 1):
        for i in range(4): cau(do, (s * 3.35, -4 + i * 3.2, 3.6), .11, n=12)
        ong(s2, [(s * 3.6, 8, 3.4), (s * 3.0, 14.5, -2.4)], .12, 8)
    hop(vai, (0, .6, -1.45), (5.0, 7.4, .34), Rz(-16), .06); khoi(['usa_t1/ushmv'] if os.path.exists(AS + '/usa_t1/ushmv.vxl') else [HMV], T_(.1, .4, -1.2) @ Rz(-30) @ Matrix.Scale(.142, 4), (36, 92, 214), 1.2, gam=.45)
    den('AREA', (0, 11, 3), (0, 0, -.5), 2400, (255, 206, 150), 6); den('AREA', (-3, -7.5, 3.4), (0, 1, -.5), 1700, (220, 228, 246), 3); den('AREA', (3.6, -3, 2), (0, 1, -.8), 160, (255, 180, 140), 2); may((-1.0, -8.9, 1.1), (.15, 0, -.1), 35)
HMV = next((os.path.relpath(os.path.join(d, 'ushmv'), AS) for d, _, f in os.walk(AS) if 'ushmv.vxl' in f), '')

def chrono():
    """cong dich chuyen xanh lam xoay tron, bong ba linh buoc ra tren san uot"""
    troi((4, 10, 34), (14, 34, 84), (2, 5, 18), .6, 2, .7, .7); s1 = vl('s', (150, 224, 255), phat=26); s2 = vl('s2', (60, 150, 255), phat=8); th = vl('t', (70, 84, 104), .8, .35); m = vl('m', (10, 14, 24), 0, .7); g = random.Random(2)
    n = 512; yy, xx = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]; q = np.hypot(xx, yy); t = np.arctan2(yy, xx); w = (.5 + .5 * np.cos(3 * t + 9 * np.log(q + .08))) * .75 + (.5 + .5 * np.cos(7 * t + 13 * np.log(q + .08) + 1)) * .25; c = np.exp(-(q / .34)**2); I = np.clip(w**1.6 * (.25 + .75 * np.exp(-(q / .75)**2)) + c * 1.3 + .06, 0, 1.6) * (q < 1); K = np.stack([I**2.6 * .75, I**1.5 * .62, I**.95 * .98, (q < 1) * 1.], -1).clip(0, 1)      # xoay nuoc mem, sang dan vao tam
    im = bpy.data.images.new('xoay', n, n, float_buffer=True); im.colorspace_settings.name = 'sRGB'; im.pixels.foreach_set(K.astype(np.float32).ravel()); m0 = bpy.data.materials.new('x'); m0.use_nodes = True; nt = m0.node_tree; nt.nodes.clear(); ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = im; em = nt.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value = 1.7; o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(ti.outputs[0], em.inputs[0]); nt.links.new(em.outputs[0], o.inputs[0])
    me = bpy.data.meshes.new('x'); me.from_pydata([(-4.1, 3, -1.5), (4.1, 3, -1.5), (4.1, 3, 6.7), (-4.1, 3, 6.7)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', v) for i, v in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(m0); bpy.context.scene.collection.objects.link(bpy.data.objects.new('x', me))
    vong(th, (0, 2.6, 2.6), 4.15, .42, (0, 1, 0)); [hop(th, (4.2 * cos(a), 2.4, 2.6 + 4.2 * sin(a)), (.9, .9, .9), None, .12) for a in [i * pi / 4 + pi / 8 for i in range(8)]]; [cau(s1, (4.2 * cos(a), 1.92, 2.6 + 4.2 * sin(a)), .2, n=14) for a in [i * pi / 4 + pi / 8 for i in range(8)]]
    for x, y, k in ((-.1, -.6, 1.75), (-2.0, .9, 1.5), (1.9, .9, 1.5)): c = (x, y, -1.05); nguoi(m, m, (x, y, -1.05 + .42 * k), k); hop(m, (x + .28 * k, y - .3, -1.05 + 1.35 * k), (.09 * k, 1.1 * k, .13 * k), None, .02)
    for i in range(3): a = g.uniform(0, 6.28); tia(s1, (3.9 * cos(a), 2.2, 2.6 + 3.9 * sin(a)), (5.6 * cos(a + .3), .6, 2.4 + 5.2 * sin(a + .3)), .05, .13, i + 4, 1)
    sn = vl('n', (22, 34, 58), .6, .16, san=.3, go=.35, co=.8); dat_nen(sn, -1.1, 60, .03, 60); den('AREA', (0, 5, 3), (0, -3, 0), 1500, (110, 190, 255), 5); den('AREA', (-4, -6, 6), (0, 0, 1), 160, (120, 160, 230), 4); may((.5, -9.6, .5), (0, 0, 1.75), 42)

def banh_rang(m, c, R, n, day, z, lo=.35, nan=5, quay=0., m2=None):
    Q = Vector(z).to_track_quat('Z', 'Y').to_matrix().to_4x4(); M = Matrix.Translation(c) @ Q @ Rz(quay); P = []; h = 2 * pi * R / n * .30
    for i in range(n):
        a = i * 2 * pi / n
        for da, r in ((-.27, R * .985 - h), (-.15, R * 1.0), (.15, R * 1.0), (.27, R * .985 - h)): t = a + da * 2 * pi / n; P.append((r * cos(t), r * sin(t)))
    L = len(P); r1 = R - 2.4 * h; bm = bmesh.new(); V = [[bm.verts.new((x, y, s * day / 2)) for x, y in P] for s in (-1, 1)]; W = [[bm.verts.new((r1 * cos(i * 2 * pi / L), r1 * sin(i * 2 * pi / L), s * day / 2)) for i in range(L)] for s in (-1, 1)]
    for i in range(L): j = (i + 1) % L; bm.faces.new((V[0][i], V[0][j], V[1][j], V[1][i])); bm.faces.new((W[0][j], W[0][i], W[1][i], W[1][j])); [bm.faces.new((V[s][i], V[s][j], W[s][j], W[s][i])) for s in (0, 1)]
    dat(bm, m, False, .04, M); tron(m, M @ Vector((0, 0, -day * .7)), M @ Vector((0, 0, day * .7)), [(0, R * lo * .8), (.1, R * lo), (.9, R * lo), (1, R * lo * .8)], 40); tron(m2 or m, M @ Vector((0, 0, day * .7)), M @ Vector((0, 0, day * .9)), [(0, R * lo * .5), (1, R * lo * .42)], 30); tron(m, M @ Vector((0, 0, -day * .18)), M @ Vector((0, 0, day * .18)), [(0, r1 * 1.01), (1, r1 * 1.01)], 60) if nan == 0 else None
    for i in range(nan): a = i * 2 * pi / nan; hop(m, (R * .52, 0, 0), (r1 - R * lo * .7, R * .17, day * .62), M @ Rz(math.degrees(a)), .05)

def overdrive():
    """banh rang thep lon an khop, dien xanh phong o cho an khop"""
    troi((10, 18, 40), (40, 66, 120), (6, 10, 24), .7, 2, .7, .9, quang=((60, 110, 210), (.05, 1, .05)), qk=1., qr=30); a = vl('a', (176, 186, 200), .9, .28, san=.25, go=.12, co=2); b = vl('b', (96, 116, 150), .9, .34, san=.3, go=.12, co=2); d = vl('d', (196, 150, 70), .95, .28, co=2); s1 = vl('s', (170, 220, 255), phat=34); z = (-.42, -1, .26)
    banh_rang(a, (-2.3, 0, .3), 3.7, 22, 1.25, z, .30, 5, 4, d); banh_rang(b, (3.55, 1.4, 2.7), 2.75, 16, 1.25, z, .32, 4, 10, d); banh_rang(d, (3.1, -.3, -3.1), 2.3, 14, 1.1, z, .34, 0, 6, b); banh_rang(b, (-2.3, 3.4, 1.2), 5.2, 30, .9, z, .2, 6, 3)
    g = random.Random(3)
    for i in range(4): t = Vector((1.25 + g.uniform(-.2, .2), -1.1, 1.3 + g.uniform(-.3, .3))); tia(s1, t, t + Vector((g.uniform(-2.6, 2.6), -.7, g.uniform(-2.2, 2.6))), .055, .13, i + 20, 1)
    den('POINT', (1.2, -2.2, 1.4), (0, 0, 0), 420, (120, 190, 255), .4); den('AREA', (-7, -7, 7), (0, 0, 0), 1900, (226, 236, 255), 4); den('AREA', (7, -3, -4), (0, 0, 0), 900, (70, 120, 255), 4); den('AREA', (3, 7, 5), (0, 0, 0), 1500, (90, 150, 255), 5); may((.9, -12.6, .5), (.5, 0, .35), 47)

def rewind():
    """mat dong ho qua quyt co nhin sat, ruot may lo ra, kim luot nguoc de lai vet sang"""
    troi((6, 34, 34), (20, 84, 80), (3, 18, 20), .6, 2, .6, .8); bac = vl('b', (190, 206, 204), .95, .22, co=2); mat = vl('m', (206, 220, 208), .05, .35, san=.18, go=.08, co=1.2); den_ = vl('d', (12, 24, 28), .3, .4); dg = vl('g', (206, 158, 72), .95, .26); s1 = vl('s', (110, 255, 236), phat=9); s2 = vl('s2', (40, 180, 170), phat=2.4); M = Rx(90) @ Rz(0); X = Rz(-20) @ Rx(-16) @ Ry(8); A = lambda p: X @ Vector((p[0], p[2], p[1])); R = 4.2                # p = (ngang, doc, sau)
    n = X.to_3x3() @ Vector((0, 1, 0)); tron(mat, A((0, 0, .1)), A((0, 0, -.05)), [(0, R), (1, R)], 90); vong(bac, A((0, 0, -.2)), R + .3, .46, n); vong(bac, A((0, 0, -.45)), R - .12, .10, n); tron(bac, A((0, R + .6, 0)), A((0, R + 1.7, 0)), [(0, .42), (.4, .42), (.4, .66), (1, .60)], 24); vong(bac, A((0, R + 2.3, 0)), .75, .13, n)
    for i in range(60): a = i * pi / 30; k = i % 5 == 0; p = lambda r: A((r * sin(a), r * cos(a), -.09)); ong(den_, [p(R * (.74 if k else .86)), p(R * .92)], .11 if k else .03, 6)
    tron(den_, A((-.7, -1.35, -.06)), A((-.7, -1.35, -.08)), [(0, 1.62), (1, 1.62)], 48); vong(dg, A((-.7, -1.35, -.12)), 1.62, .09, n); zz = -n; banh_rang(dg, A((-1.15, -1.1, -.2)), .98, 18, .14, zz, .2, 5, 0); banh_rang(bac, A((.05, -1.9, -.24)), .72, 14, .14, zz, .25, 4, 9); banh_rang(dg, A((-.35, -.55, -.3)), .5, 12, .12, zz, .3, 0, 5)
    def kim(g, L, w, m, d=-.45): b = X @ T_(0, d, 0) @ Ry(g); dat(loft([[(-w, s, -.6), (w, s, -.6), (w * 1.5, s, L * .72), (0, s, L), (-w * 1.5, s, L * .72)] for s in (-.04, .04)]), m, False, .01, b)
    kim(-58, 3.5, .10, den_); kim(38, 2.35, .15, den_); [kim(-58 + 13 * j, 3.45, .06 - .009 * j, s1 if j < 3 else s2, -.4 + .02 * j) for j in range(1, 6)]; cau(dg, A((0, 0, -.5)), .24)
    den('AREA', (-6, -7, 7), (0, 0, 0), 1100, (214, 255, 246), 4); den('AREA', (7, -4, -3), (0, 0, 0), 500, (60, 220, 210), 4); den('AREA', (0, -6, -6), (0, 0, 0), 200, (160, 230, 220), 4); may((1.1, -10.6, .5), (.05, 0, .15), 47, 10.4, 2.2)

def shield():
    """vom nang luong xanh trum len can cu luc chang vang"""
    troi((26, 44, 96), (138, 164, 214), (22, 32, 70), .75, 2.2, .75, 1., (1, 1, 2.6), ((236, 224, 220), (.3, 1, .02)), .9, 30); nha = [vl(f'n{i}', c, .2, .6, san=.25) for i, c in enumerate(((176, 184, 196), (124, 134, 152), (206, 210, 214)))]; xd = vl('x', (24, 66, 160), .1, .45); den_ = vl('d', (255, 214, 130), phat=6); dt = vl('dt', (78, 84, 74), 0, .95, san=.4, go=.6, co=.6); g = random.Random(4); dat_nen(dt, 0, 120, .25, 90)
    for x, y, a, b, h in ((-.4, 1.2, 2.2, 2.2, 2.9), (-3.4, .4, 2.4, 2., 1.7), (2.8, .2, 2.4, 2.4, 1.5), (-1.7, -2.3, 1.8, 1.5, 1.), (1.4, -2.2, 1.9, 1.4, 1.1), (3.6, 3.4, 2, 2, 2.3), (-3.4, 3.8, 2.2, 2, 2.1)):
        hop(nha[g.randrange(3)], (x, y, h / 2), (a, b, h), None, .08); hop(xd, (x, y, h + .1), (a * .8, b * .8, .2), None, .05); hop(nha[1], (x + .3, y, h + .45), (a * .35, b * .35, .6), None, .05); [hop(den_, (x - a * .28 + a * .28 * i, y - b / 2 - .02, h * .55), (.24, .05, .2), None, 0) for i in range(3)]
    tron(nha[0], (-.4, 1.2, 2.9), (-.4, 1.2, 5.2), [(0, .22), (1, .06)], 12); cau(nha[2], (-3.4, .4, 2.2), .85); cau(vl('c', (150, 214, 255), phat=20), (-.4, 1.2, 5.3), .2)
    m = bpy.data.materials.new('vom'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = lambda t: nt.nodes.new('ShaderNode' + t); L = nt.links; lw = N('LayerWeight'); lw.inputs[0].default_value = .30; pw = N('Math'); pw.operation = 'POWER'; pw.inputs[1].default_value = 1.7; L.new(lw.outputs['Facing'], pw.inputs[0]); e = N('Emission'); e.inputs[0].default_value = (*lin((70, 150, 255)), 1); e.inputs[1].default_value = 2.3; t = N('BsdfTransparent'); t.inputs[0].default_value = (.80, .90, 1, 1); mx = N('MixShader'); L.new(pw.outputs[0], mx.inputs[0]); L.new(t.outputs[0], mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); o = N('OutputMaterial'); L.new(mx.outputs[0], o.inputs[0])
    cau(m, (0, .6, 0), (6.6, 6.6, 6.1), n=96); s1 = vl('s', (120, 190, 255), phat=7); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1); dl = {f: f.calc_center_median().normalized() for f in bm.faces}
    for ed in bm.edges:                                                       # canh luoi luc giac: noi tam cac tam giac ke nhau
        if len(ed.link_faces) == 2:
            p, q = (dl[f] for f in ed.link_faces); f = lambda v: Vector((v.x * 6.62, v.y * 6.62 + .6, v.z * 6.12))
            if p.z > .02 and q.z > .02 and p.y < .25: ong(s1, [f(p), f(q)], .022, 5)
    bm.free(); vong(s1, (0, .6, .06), 6.65, .07); den('SUN', (5, 9, 4), (0, 0, 0), 3., (255, 220, 190), 5); den('AREA', (-7, -8, 8), (0, 0, 1), 1500, (150, 190, 255), 6); den('POINT', (0, -.5, 4.4), (0, 0, 0), 500, (110, 180, 255), 1); may((-1.3, -14.6, 3.1), (.1, 0, 2.35), 38)

def scan():
    """ve tinh do tham bay tren mat dat, canh pin mat troi, chum quet xanh roi xuong"""
    troi((2, 4, 12), (6, 12, 32), (3, 5, 14), .5, 3, .4, .5); g = random.Random(9); sao_ = vl('st', (230, 240, 255), phat=8); [cau(sao_, (g.uniform(-30, 30), 60, g.uniform(-6, 26)), g.uniform(.05, .13), n=6) for _ in range(90)]
    dt = vl('dt', (30, 92, 150), 0, .5, san=.4, go=.0, co=.10, cu=(10, 44, 112)); nt = dt.node_tree; cau(dt, (3, 34, -36.6), 34, n=160); may_ = vl('my', (240, 246, 252), 0, 1); L = nt.links; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); r2 = nt.nodes.new('ShaderNodeValToRGB'); n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = .16; n2.inputs['Detail'].default_value = 9; n2.inputs['Distortion'].default_value = 1.4; tc = nt.nodes.new('ShaderNodeTexCoord'); L.new(tc.outputs['Object'], n2.inputs['Vector']); L.new(n2.outputs[0], r2.inputs[0]); r2.color_ramp.elements[0].position = .50; r2.color_ramp.elements[1].position = .66; mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; cu = b.inputs['Base Color'].links[0].from_socket; L.new(r2.outputs[0], mx.inputs[0]); L.new(cu, mx.inputs[6]); mx.inputs[7].default_value = (.86, .92, .98, 1); L.new(mx.outputs[2], b.inputs['Base Color'])
    ri = bpy.data.materials.new('ri'); ri.use_nodes = True; nt = ri.node_tree; nt.nodes.clear(); N = lambda t: nt.nodes.new('ShaderNode' + t); L = nt.links; lw = N('LayerWeight'); lw.inputs[0].default_value = .12; e = N('Emission'); e.inputs[0].default_value = (*lin((90, 170, 255)), 1); e.inputs[1].default_value = 2.6; t = N('BsdfTransparent'); m = N('MixShader'); L.new(lw.outputs['Facing'], m.inputs[0]); L.new(t.outputs[0], m.inputs[1]); L.new(e.outputs[0], m.inputs[2]); o = N('OutputMaterial'); L.new(m.outputs[0], o.inputs[0]); cau(ri, (3, 34, -36.6), 34.5, n=160)
    M = T_(-.3, 0, 1.3) @ Rz(26) @ Ry(-17) @ Rx(14); A = lambda p: M @ Vector(p); vang = vl('v', (226, 170, 76), .85, .34, san=.3, go=.5, co=5); th = vl('t', (190, 198, 208), .7, .3); xp = vl('xp', (44, 86, 190), .5, .22, san=.3, co=2); lu = vl('lu', (196, 208, 224), .8, .3); toi = vl('o', (20, 24, 34), .4, .4)
    hop(vang, (0, 0, 0), (1.9, 1.9, 2.7), M, .1); hop(th, (0, 0, 1.45), (1.6, 1.6, .25), M, .05); tron(th, A((0, 0, -1.35)), A((0, 0, -2.5)), [(0, .62), (.7, .62), (.72, .78), (1, .84)], 36); tron(vl('ok', (110, 200, 255), phat=5), A((0, 0, -2.51)), A((0, 0, -2.54)), [(0, .62), (1, .62)], 30); ong(th, [A((0, 0, 1.5)), A((0, 0, 2.3))], .08); dia = loft([[A((r * cos(i * pi / 16), r * sin(i * pi / 16), 2.25 + r * r * .30)) for i in range(32)] for r in (.05, .4, .8, 1.15)], False); dat(dia, th).modifiers.new('s', 'SOLIDIFY').thickness = .05
    for s in (-1, 1):
        ong(th, [A((s * .95, 0, 0)), A((s * 1.6, 0, 0))], .09)
        for j in range(3):
            x = s * (2.5 + j * 1.85); hop(xp, (x, 0, 0), (1.7, .08, 2.5), M, .02); [hop(lu, (x, -.05, -1.25 + 2.5 * k / 5), (1.72, .03, .035), M, 0) for k in range(6)]; [hop(lu, (x - .86 + 1.72 * k / 4, -.05, 0), (.035, .03, 2.52), M, 0) for k in range(5)]
    e = bpy.data.materials.new('ch'); e.use_nodes = True; nt = e.node_tree; nt.nodes.clear(); em = N = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (*lin((80, 190, 255)), 1); em.inputs[1].default_value = 1.2; tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .22; nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(mx.outputs[0], o.inputs[0])
    a, b = A((0, 0, -2.6)), Vector((3.2, 9, -7.2)); [tron(e, a, b, [(0, .3 * k), (1, 2.9 * k)], 48) for k in (.4, .7, 1.)]
    den('SUN', (-6, -7, 8), (0, 0, 0), 5., (255, 246, 230), 2); den('AREA', (4, -4, -8), (0, 0, 0), 500, (90, 160, 255), 6); may((.6, -13.4, 1.4), (.25, 0, .15), 46)

def mark():
    """nhin qua kinh nhin dem: Rhino bi tia laser do chieu vao thap phao"""
    troi((10, 40, 22), (60, 130, 74), (6, 26, 14), .7, 2.2, .7, .9, quang=((150, 230, 150), (-.4, 1, .05)), qk=.8, qr=34); dt = vl('dt', (56, 92, 58), 0, .95, san=.5, go=.7, co=.7); dat_nen(dt, -.05, 90, .3, 140); s1 = vl('s', (255, 40, 24), phat=30); s2 = vl('s2', (255, 90, 60), phat=60)
    rhino((0, 0, 0), Rz(-122), .1, mau_xe((104, 128, 98), (92, 116, 88), .5)); D = Vector((-.62, -1.05, 2.42)); ong(s1, [(8.5, -7.5, 9.5), D], [.05, .032], 8); cau(s2, D, .16); den('POINT', D + Vector((.1, -.5, .3)), (0, 0, 0), 90, (255, 50, 30), .2)
    vt = vl('vt', (130, 255, 150), phat=2.2)
    g = random.Random(3); da = vl('da', (70, 100, 72), 0, .95, san=.4); [cau(da, (g.uniform(-14, 14), g.uniform(5, 22), 0), (g.uniform(.6, 2.2), g.uniform(.6, 1.6), g.uniform(.4, 1.3)), n=14) for _ in range(16)]
    den('AREA', (-6, -7, 8), (0, 0, 1), 1900, (190, 255, 190), 4); den('SUN', (5, 8, 4), (0, 0, 0), 2.4, (150, 255, 160), 5); may((-.6, -11.6, 3.7), (.1, 0, 1.4), 50)

CANH = dict(resistance=resistance, flame=flame, smoke=smoke, ambush=ambush, surge=surge, wall=wall, airborne=airborne, vehdrop=vehdrop, chrono=chrono, overdrive=overdrive, rewind=rewind, shield=shield, scan=scan, mark=mark)
if __name__ == '__main__':
    for n in sys.argv[4].split(','): s = moi(); CANH[n](); s.render.filepath = os.path.join(sys.argv[3], n + '.png'); bpy.ops.render.render(write_still=True); print('xong', n, flush=True)
