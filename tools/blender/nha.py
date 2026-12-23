"""Dung nha bang Blender Cycles tu danh sach mat (node tools/orbital_uplink/dump.js <dump> <canh>). Can: pip install bpy==5.3.1
Chay: python tools/blender/nha.py <dump> <ra> <so lan phong, 3> <so mau, 28> <khung...: than thanhong a0..a23 b0..b23 mk0..mk29>; bien LUONG = so luong CPU
Moi khung ra hai anh: _c la mau, _m la mat na (do: mau phe, luc: phan chuyen dong, lam: tu phat sang). Ghep bang tools/blender/ghep.py.
"""
import warnings; warnings.filterwarnings('ignore')
import bpy, bmesh, sys, json, math, os
from mathutils import Vector
D, OUT, SS, SPP = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); info = json.load(open(D + '/info.json')); W, T, CX, CY, PAL = (info[k] for k in ('W', 'T', 'CX', 'CY', 'pal'))
lin = lambda c: tuple(((v / 255 + .055) / 1.055)**2.4 if v > 10.3 else v / 255 / 12.92 for v in c)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; ZK = 1 / math.cos(math.radians(30))
sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_denoising = True; cy.max_bounces = 5; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .03
sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('LUONG', 4)); sc.render.film_transparent = True; sc.render.resolution_x, sc.render.resolution_y = W * SS, T * SS; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; cy.pixel_filter_type = 'BOX'; cy.filter_width = 1; sc.render.use_persistent_data = False
if os.environ.get('VUNG'): x0, y0, x1, y1 = map(int, os.environ['VUNG'].split(',')); r = sc.render; r.use_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0 / W, x1 / W, 1 - y1 / T, 1 - y0 / T      # chi dung lai mot vung (pixel game), phan con lai trong suot
# may quay: chieu thang goc, cao 30 do; truc x/y doi cho nhau vi canh goc thuan tay trai
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.ortho_scale = max(W, T); cam.data.clip_end = 3000
d = Vector((1, 1, 0)).normalized() * math.cos(math.radians(30)) + Vector((0, 0, .5)); R = Vector((-1, 1, 0)).normalized(); U = d.cross(R).normalized(); cam.location = d * 1000 - R * CX + U * CY; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
def sun(v, e, a, col): l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.angle = math.radians(a); l.color = col; o = bpy.data.objects.new('s', l); sc.collection.objects.link(o); o.rotation_euler = Vector(v).to_track_quat('Z', 'Y').to_euler(); return o
sun((.65, -.184, 1.05), 3.7, 5, (1, .965, .9)); sun((.5, 1, .55), .35, 40, (.8, .88, 1))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background'] if 'Background' in nt.nodes else nt.nodes.new('ShaderNodeBackground'); tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); cr = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'], sx.inputs[0]); nt.links.new(sx.outputs[2], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0]); cr.color_ramp.elements[0].color = (.10, .095, .08, 1); cr.color_ramp.elements[1].color = (.62, .70, .82, 1); bg.inputs[1].default_value = .42
METAL = {109: (.55, .38), 110: (.55, .42), 111: (.5, .45), 57: (.4, .5), 45: (.6, .4), 53: (.6, .4), 48: (.6, .4), 46: (.6, .4)}
GLOW = {228: 5, 229: 4, 230: 3, 231: 2.2, 232: 1.6, 233: .8, 234: 3.4, 170: 1.6, 169: 1.6, 173: 2.2}
for q in range(225, 240): GLOW.pop(q, None) if q not in (info.get('glow') or []) and q != 234 or info['warm'] else None
if info['warm']: METAL = {232: (.55, .4), 233: (.5, .45), 234: (.5, .45), 236: (.25, .4), 237: (.25, .42), 238: (.3, .45)}; PAL[239] = [v * .84 for v in PAL[239]]         # vang it kim loai thi moi sang o co nho; san be tong bot choi
for q in set(info.get('glow') or []) | {98, 99, 100, 200, 201, 6, 9}: GLOW.setdefault(q, 1.6 if max(PAL[q]) > 150 else .8)
def mat(c):
    if not info['warm'] and info['name'] != 'ggafhq' and 212 <= c < 225: c = 219                          # dai xam ve san bong: de Blender tu do bong
    n = f'm{c}'
    if n in bpy.data.materials: return bpy.data.materials[n]
    m = bpy.data.materials.new(n); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links; b = N.get('Principled BSDF') or N.new('ShaderNodeBsdfPrincipled'); new = lambda t, **k: (lambda q: ([setattr(q, a, v) for a, v in k.items()], q)[1])(N.new('ShaderNode' + t))
    team = 16 <= c < 32; col = (.52,) * 3 if team else lin(PAL[c])
    if c in GLOW:
        b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Specular IOR Level'].default_value = 0; b.inputs['Emission Color'].default_value = (*col, 1)
        lp = new('LightPath'); q = new('MapRange'); q.inputs[3].default_value = GLOW[c] * 1.6; q.inputs[4].default_value = .95; L.new(lp.outputs['Is Camera Ray'], q.inputs[0]); L.new(q.outputs[0], b.inputs['Emission Strength'])
        if c == 234:
            lw = new('LayerWeight'); lw.inputs[0].default_value = .5; r = new('ValToRGB'); L.new(lw.outputs['Facing'], r.inputs[0]); e = r.color_ramp.elements; e[0].position = .08; e[0].color = (.92, .97, 1, 1); e[1].position = .85; e[1].color = (.05, .16, .75, 1); k = e.new(.42); k.color = (.42, .68, 1, 1); L.new(r.outputs[0], b.inputs['Emission Color'])
        return m
    me, ro = METAL.get(c, (0, .6)); ro = .35 if team else ro; b.inputs['Metallic'].default_value = me
    bev = new('Bevel', samples=6); bev.inputs['Radius'].default_value = .9; L.new(bev.outputs[0], b.inputs['Normal'])
    # canh mon sang: lech giua phap tuyen vat va phap tuyen that
    geo = new('NewGeometry'); dt = new('VectorMath', operation='DOT_PRODUCT'); L.new(bev.outputs[0], dt.inputs[0]); L.new(geo.outputs['Normal'], dt.inputs[1]); ed = new('MapRange'); ed.inputs[1].default_value = .97; ed.inputs[2].default_value = .72; L.new(dt.outputs['Value'], ed.inputs[0])
    co = new('TexCoord'); n1 = new('TexNoise'); n1.inputs['Scale'].default_value = .055; n1.inputs['Detail'].default_value = 5; L.new(co.outputs['Object'], n1.inputs['Vector']); mp = new('Mapping'); mp.inputs['Scale'].default_value = (.4, .4, .035); L.new(co.outputs['Object'], mp.inputs[0]); n2 = new('TexNoise'); n2.inputs['Scale'].default_value = 1; n2.inputs['Detail'].default_value = 2; L.new(mp.outputs[0], n2.inputs['Vector'])
    ao = new('AmbientOcclusion', samples=8); ao.inputs['Distance'].default_value = 12
    def math_(op, a, b_, clamp=False):
        q = new('Math', operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b_)):
            if hasattr(v, 'default_value') or hasattr(v, 'links'): L.new(v, q.inputs[i])
            else: q.inputs[i].default_value = v
        return q.outputs[0]
    dirt = math_('ADD', math_('MULTIPLY', math_('SUBTRACT', n1.outputs[0], .5), .75), math_('MULTIPLY', math_('SUBTRACT', n2.outputs[0], .5), .5)); g = math_('ADD', 1, dirt); g = math_('MULTIPLY', g, math_('ADD', math_('MULTIPLY', ao.outputs['AO'], .62), .38)); g = math_('ADD', g, math_('MULTIPLY', ed.outputs[0], .75 if c != 168 else .1))
    mx = new('VectorMath', operation='SCALE'); mx.inputs[0].default_value = col; L.new(g, mx.inputs['Scale']); L.new(mx.outputs[0], b.inputs['Base Color'])
    L.new(math_('ADD', ro - .12, math_('MULTIPLY', n1.outputs[0], .28)), b.inputs['Roughness']); return m
FLAT = {}
def flat(c, g):
    k = (16 <= c < 32, g, c in GLOW) if g != 'san' else (0, 7 if c == 9 else 0, 0)
    if k not in FLAT: m = bpy.data.materials.new('f'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0]); e.inputs[0].default_value = (float(k[0]), float(5 <= k[1] < 8), float(k[2]), 1); FLAT[k] = m
    return FLAT[k]
for fr in sys.argv[5:]:
    J = json.load(open(f'{D}/{fr}.json')); cut = J['cutZ']; key = {}; vs = []; F = []; M = []; mats = []
    for c, g, p in J['faces']:
        if g == 8: pass
        ids = []
        for x, y, z in p:
            q = (round(y, 2), round(x, 2), round(z, 2)); k = q
            if k not in key: key[k] = len(vs); vs.append((y, x, z * ZK))
            if key[k] not in ids: ids.append(key[k])
        if len(ids) < 3: continue
        if (c, g) not in mats: mats.append((c, g))
        F.append(ids); M.append(mats.index((c, g)))
    me = bpy.data.meshes.new(fr); me.from_pydata(vs, [], F); [me.materials.append(mat(c)) for c, g in mats]; me.polygons.foreach_set('material_index', M); me.validate()
    bm = bmesh.new(); bm.from_mesh(me)
    if cut < 1e8: G = [f for f in bm.faces if 0 < mats[f.material_index][1] < 6]; bmesh.ops.bisect_plane(bm, geom=list({v for f in G for v in f.verts}) + list({e for f in G for e in f.edges}) + G, plane_co=(0, 0, cut * ZK), plane_no=(0, 0, 1), clear_outer=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); [setattr(f, 'smooth', True) for f in bm.faces]
    for e in bm.edges: e.smooth = len(e.link_faces) == 2 and e.calc_face_angle(4) < math.radians(33) and e.link_faces[0].material_index == e.link_faces[1].material_index
    bm.to_mesh(me); bm.free(); ob = bpy.data.objects.new(fr, me); sc.collection.objects.link(ob)
    cy.samples = SPP if fr[:2] != 'mk' else max(6, SPP // 3); cy.use_denoising = True; sc.render.filepath = f'{OUT}/{fr}_c.png'; bpy.ops.render.render(write_still=True)
    for i, (c, g) in enumerate(mats): me.materials[i] = flat(c, g)
    cy.samples = 1; cy.use_denoising = False; sc.render.filepath = f'{OUT}/{fr}_m.png'; vt = sc.view_settings.view_transform; sc.view_settings.view_transform = 'Raw'; bpy.ops.render.render(write_still=True); sc.view_settings.view_transform = vt
    if info['bib'] and fr in ('than', 'thanhong', 'a0', 'b0'):                    # mat na san (BibShape) rieng
        for i, (c, g) in enumerate(mats): me.materials[i] = flat(g, 'san')
        sc.render.filepath = f'{OUT}/{fr}_s.png'; sc.view_settings.view_transform = 'Raw'; bpy.ops.render.render(write_still=True); sc.view_settings.view_transform = vt
    bpy.data.objects.remove(ob); bpy.data.meshes.remove(me)
