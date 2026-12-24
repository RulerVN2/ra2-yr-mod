"""Canh bon chieu cua Pacific (ban 129): Recon Drone, Cryo Strike, Cryo Storm, Rocket Rain. Ve thang viec chieu do lam nhu Mental Omega, moi chieu mot chu the to va mot tong mau.
Chay: python tools/blender/cameo_chieu3.py <normals.json> <unit.pal> <thu muc ra> <canh,...>
"""
import os, sys
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')]
import cameo_chieu2 as C2; from cameo_chieu2 import *

def ten_lua(c, d, k, than, dau, canh, lua=None, dai=5.):
    """ten lua: c = mui, d = huong bay; lua = (mau trong, mau ngoai) thi co vet lua keo sau"""
    d = Vector(d).normalized(); c = Vector(c); u = d.orthogonal().normalized(); v = d.cross(u); L = 3.2 * k; b = c - d * L; tron(than, c - d * .85 * k, b, [(0, .30 * k), (.03, .31 * k), (.94, .31 * k), (1, .22 * k)], 40); tron(dau, c, c - d * .9 * k, [(0, .02 * k), (.18, .12 * k), (.5, .23 * k), (1, .30 * k)], 40)
    tron(dau, c - d * 1.6 * k, c - d * 1.85 * k, [(0, .325 * k), (1, .325 * k)], 40)
    for i in range(4):
        w = u * cos(i * pi / 2 + .4) + v * sin(i * pi / 2 + .4); n = d.cross(w) * .03 * k; P = [b + d * .9 * k + w * .28 * k, b + d * .3 * k + w * .85 * k, b - d * .12 * k + w * .85 * k, b + w * .28 * k]; dat(loft([[p + n for p in P], [p - n for p in P]]), canh, False)
    if lua:
        for r, l, m in ((.20, dai * .55, lua[0]), (.34, dai, lua[1])): tron(m, b, b - d * l * k, [(0, r * .7 * k), (.12, r * k), (.45, r * .7 * k), (1, .01)], 24)

def tinh_the(m, p, d, h, r, seed):
    """mot tinh the bang sau canh, dau vat nhon"""
    g = random.Random(seed); d = Vector(d).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); p = Vector(p); R = [(0, 1.), (.62, .92), (1, .04)]; dat(loft([[p + d * h * t + (u * cos(i * pi / 3 + seed) + v * sin(i * pi / 3 + seed)) * r * q * g.uniform(.9, 1.1) for i in range(6)] for t, q in R]), m, False)

def recon():
    """drone bon canh quat lo lung sat may quay, vinh bien va doi nui mo xa ben duoi (loai canh: Scout Raven)"""
    troi((46, 104, 116), (150, 190, 176), (214, 226, 208), 1., 2.2, .8, .9, quang=((250, 236, 190), (-.35, 1, .10)), qk=.6, qr=22); a = fbm(500, 500, 5, 12); b = fbm(500, 500, 18, 4); d = np.clip((a - .52) / .05, 0, 1)[..., None]
    im = np.array([.07, .19, .22]) * (.8 + .4 * b[..., None]) * (1 - d) + np.array([.30, .33, .20]) * (.55 + .8 * b[..., None]) * d; anh([(-90, 6, -16), (90, 6, -16), (90, 190, -16), (-90, 190, -16)], np.clip(im, 0, 1))
    khoi(['pacific/pardr'], T_(0, 0, .0) @ Rx(34) @ Rz(38) @ Matrix.Scale(.128, 4), (60, 150, 235), 2.6, .35, .25, .8); den('SUN', (-6, -6, 9), (0, 0, 0), 7., (255, 240, 214), 4); den('AREA', (5, -8, 3), (0, 0, 0), 2600, (190, 226, 230), 6); may((.1, -11.4, 3.7), (.0, 0, -.1), 56)

def cryo():
    """mot dau dan cryo lon chui xuong giua lan hoi lanh (loai canh: Cryoshot)"""
    troi((6, 20, 52), (20, 62, 118), (60, 130, 180), .8, 2.2, .7, .8, quang=((120, 200, 250), (.3, 1, .3)), qk=.6, qr=16); than = vl('t', (176, 190, 204), .5, .34, san=.35, go=.1); dau = vl('d', (90, 214, 255), .1, .2, phat=1.6); canh = vl('c', (44, 66, 96), .3, .45)
    trong = vl('l', (214, 246, 255), phat=7); ngoai = vl('l2', (60, 150, 240), phat=2.2); ten_lua((-1.45, -1.2, -.35), (-.80, -.42, -.62), 1.62, than, dau, canh, (trong, ngoai), 4.6); g = random.Random(4); bang = vl('b', (170, 226, 255), .1, .12, phat=.5)
    for i in range(26): p = Vector((g.uniform(-3.4, 3.6), g.uniform(-3, 2), g.uniform(-1.4, 3.6))); tinh_the(bang, p, (g.uniform(-1, 1), g.uniform(-1, 1), g.uniform(-1, 1)), g.uniform(.10, .30), g.uniform(.03, .07), i)
    den('AREA', (-5, -8, 5), (0, 0, 0), 1500, (214, 236, 255), 4); den('AREA', (6, 2, 4), (0, 0, 1), 1500, (80, 170, 255), 4); may((-.2, -11.4, 1.2), (-.25, 0, .85), 44)

def cryostorm():
    """xe tang bi khoa cung giua cac tinh the bang (loai canh: Cryospear)"""
    troi((44, 92, 132), (112, 164, 196), (196, 222, 236), 1., 2.2, .9, 1., quang=((255, 255, 255), (.1, 1, .1)), qk=.5, qr=14); rhino((0, .2, -.35), Rz(-52), .090, mau_xe((108, 128, 146), (108, 60, 62), .5)); dat_nen(vl('n', (96, 160, 204), .1, .3, san=.35, go=.3, co=.6), -.45, 60, .08, 60); g = random.Random(9)
    m = vl('b', (40, 168, 240), .0, .16, phat=.55); m2 = vl('b2', (150, 226, 255), .0, .16, phat=.75)
    for i in range(30):
        a = i * 2 * pi / 30 + g.uniform(-.08, .08); R = g.uniform(3.0, 3.9); f = sin(a) < -.2; h = g.uniform(.7, 1.5) if f else g.uniform(1.6, 3.8); tinh_the(m if i % 3 else m2, (R * cos(a) * 1.02, R * sin(a) * .85, -.6), (cos(a) * .42 + g.uniform(-.2, .2), sin(a) * .35, 1), h, h * .15 + .08, i)
    for i in range(12): a = i * 2 * pi / 12 + .2; tinh_the(m2, (2.2 * cos(a), 2.0 * sin(a), -.5), (-cos(a) * .3, -sin(a) * .3, 1), g.uniform(.5, 1.0), .16, i + 40)
    den('AREA', (-6, -7, 7), (0, 0, .5), 1500, (236, 246, 255), 4); den('AREA', (5, 6, 5), (0, 0, 1), 2200, (150, 214, 255), 5); may((-.5, -11.8, 3.1), (0, 0, .78), 45)

def rain():
    """loat rocket lao cheo xuong tren nen troi chieu do cam (loai canh: Rad Attack)"""
    troi((58, 22, 30), (206, 92, 44), (54, 26, 28), .9, 2.2, .8, .95, quang=((255, 190, 110), (.25, 1, -.02)), qk=.7, qr=18); than = vl('t', (150, 146, 140), .4, .4, san=.3); dau = vl('d', (196, 34, 24), .1, .4); canh = vl('c', (62, 60, 60), .3, .5); trong = vl('l', (255, 238, 180), phat=9); ngoai = vl('l2', (255, 116, 24), phat=3.4)
    D = (-.62, -.30, -.72)
    for c, k in (((-1.7, -1.6, -.55), 1.25), ((1.55, .6, -.15), 1.0), ((-3.2, 4.6, 1.5), .95), ((3.9, 5.5, 2.5), .95), ((.9, 8.5, 3.3), .95), ((-6.8, 11, 3.0), .9), ((6.8, 13, 5.6), .95), ((1.0, 16, -.6), .9)): ten_lua(c, D, k, than, dau, canh, (trong, ngoai), 4.4)
    den('AREA', (-6, -8, 4), (0, 0, 0), 1500, (255, 226, 200), 4); den('AREA', (6, 4, 4), (0, 0, 1), 1500, (255, 130, 60), 5); may((0, -12, .6), (.05, 0, .95), 45)

CANH = dict(recon=recon, cryo=cryo, cryostorm=cryostorm, rain=rain)
if __name__ == '__main__':
    for n in sys.argv[4].split(','): s = moi(); CANH[n](); s.render.filepath = os.path.join(sys.argv[3], n + '.png'); bpy.ops.render.render(write_still=True); print('xong', n, flush=True)
