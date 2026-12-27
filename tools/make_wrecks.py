"""Hoat anh pha huy cho xe voxel: no, thap phao bat tung, than chay roi chim xuong dat. Xuat SHP bang mau don vi (AltPalette=yes).
Chay: python3 tools/make_wrecks.py <normals.json> <thu_muc_vxl> <thu_muc_ra> [ten ...]
"""
import json, struct, sys
from multiprocessing import Pool
import numpy as np
from polish_abrams import load

N = 72                                          # so khung (them N khung bong)
UNITS = {                                       # ten: file ra, co canvas, kieu thap, huong than, thong so
    'usbdg':  dict(out='usbdgdie', W=168, H=168, kind='pop', up=5.2, to=(-14, 27), spin=(5.4, .9), a=.62, fire=1.0),
    'usbrd':  dict(out='usbrddie', W=250, H=216, kind='pop', up=6.2, to=(20, 24), spin=(7.6, 1.6), a=.62, fire=.95, rockets=6),
    'ushmv':  dict(out='ushmvdie', W=180, H=176, kind='pop', up=5.6, to=(16, 22), spin=(6.6, 1.2), a=.62, fire=.78),
    'usrob':  dict(out='usrobdie', W=172, H=172, kind='pop', up=5.8, to=(-18, 24), spin=(6.0, 1.4), a=.62, fire=.85),
    'uslbk':  dict(out='uslbkdie', W=202, H=200, kind='pop', up=5.4, to=(-20, 26), spin=(4.6, 1.1), a=.62, fire=1.15, rockets=6),
    'usskyh': dict(out='usskhdie', W=272, H=258, kind='pop', up=4.6, to=(22, 26), spin=(3.6, .8), a=.62, fire=1.2),   # lay than va be phong tach roi, xem make_skyhammer.py
    'usm1':   dict(out='usm1die', W=196, H=196, kind='jet', a=.62, fire=1.25),
    'acmir':  dict(out='acmirdie', W=210, H=196, kind='pop', up=4.8, to=(-20, 26), spin=(4.8, 1.2), a=.62, fire=1.1),   # ham sung tach roi, xem make_allied_tanks.py
    'acprs':  dict(out='acprsdie', W=190, H=190, kind='pop', up=5.6, to=(20, 26), spin=(4.4, -1.3), a=.62, fire=1.2),
    'euchr':  dict(out='euchdie', W=210, H=196, kind='pop', up=5.0, to=(-18, 27), spin=(4.4, 1.0), a=.62, fire=1.15),
    'patcf':  dict(out='patcfdie', W=292, H=264, kind='pop', up=3.6, to=(-20, 34), spin=(2.4, .7), a=.62, fire=1.8, boom=26),   # thap phao nang bat khoi vanh, hai tuabin nuoc phia sau no theo
    'usait':  dict(out='usaitdie', W=228, H=222, kind='pop', up=4.2, to=(18, 28), spin=(3.2, .9), a=.62, fire=1.35, boom=18),   # than robot hai tay phao bat khoi be, hom ten lua no theo
    'eurdt':  dict(out='eurdtdie', W=196, H=190, kind='pop', up=5.8, to=(-20, 24), spin=(5.6, 1.3), a=.62, fire=.8),   # tam radar bat khoi tru; tach san bang make_radar_truck.py xac
    'svapx':  dict(out='svapxdie', W=200, H=210, kind='pop', up=3.6, to=(-22, 30), spin=(2.9, .5), a=.62, fire=1.6, boom=26),   # xem make_apocalypse.py
    'svrhn':  dict(out='svrhndie', W=210, H=196, kind='pop', up=4.4, to=(-18, 27), spin=(3.6, .9), a=.62, fire=1.3, boom=22),   # hai thung dau no theo
    'svmdv':  dict(out='svmdvdie', W=196, H=190, kind='pop', up=5.2, to=(18, 26), spin=(5.2, 1.2), a=.62, fire=1.0),
    'svkrot': dict(out='svkrtdie', W=192, H=190, kind='pop', up=5.4, to=(-20, 26), spin=(5.0, 1.2), a=.62, fire=.95, boom=20),   # thap han bat khoi mam, thung may phia sau no theo
    'svmrz':  dict(out='svmrzdie', W=222, H=200, kind='pop', up=4.6, to=(-18, 26), spin=(4.2, 1.1), a=.62, fire=1.45, boom=18),   # buong lai bat ra, hai binh nhien lieu no theo; tach san bang make_morzh.py ... xac
    'svgrz':  dict(out='svgrzdie', W=206, H=192, kind='pop', up=4.8, to=(20, 26), spin=(-4.4, 1.0), a=.62, fire=1.15, boom=20),   # may phat phia sau no theo
    'svv3':   dict(out='svv3die', W=216, H=206, kind='pop', up=4.4, to=(20, 28), spin=(2.6, .9), a=.62, fire=1.3, boom=16),   # gian nang cung ten lua bat ra, nhien lieu no theo; tach san bang make_v3.py
    'svflt':  dict(out='svfltdie', W=190, H=180, kind='pop', up=5.6, to=(-22, 25), spin=(6.2, 1.3), a=.62, fire=.95),   # thap doi san ra sau, xem make_flaktrack.py
    'ebsvg':  dict(out='ebsvgdie', W=226, H=214, kind='pop', up=3.8, to=(-20, 30), spin=(2.6, .6), a=.62, fire=1.5, boom=24),   # phao bat khoi tai do, lo phan ung no theo; tach san bang make_svarog.py xac
    'ebstr':  dict(out='ebstrdie', W=206, H=196, kind='pop', up=4.8, to=(20, 27), spin=(4.0, 1.1), a=.62, fire=1.2, boom=18),   # thap hai sung bat ra, hai binh dong vi no theo
    'ltvul':  dict(out='ltvuldie', W=222, H=210, kind='pop', up=5.0, to=(20, 28), spin=(3.8, 1.2), a=.62, fire=1.45, boom=15),   # hop phong bat khoi mam, thung napalm no theo
    'ltmst':  dict(out='ltmstdie', W=224, H=212, kind='pop', up=3.9, to=(20, 30), spin=(3.1, .8), a=.62, fire=1.45, boom=20),   # thap vom bat ra, hai thung dau sau no theo
    'ltjag':  dict(out='ltjagdie', W=200, H=192, kind='pop', up=5.2, to=(-18, 27), spin=(4.8, 1.2), a=.62, fire=1.15, boom=20),   # thap vom nhe bay cao, khoang may no theo
    'ebbgt':  dict(out='ebbgtdie', W=212, H=196, kind='pop', up=4.6, to=(18, 28), spin=(-3.8, .9), a=.62, fire=1.3, boom=22),   # thap bat ra, hai thung dau sau no theo
    'eulnc':  dict(out='eulncdie', W=208, H=196, kind='pop', up=4.8, to=(-18, 27), spin=(4.2, 1.0), a=.62, fire=1.2, boom=20),   # sau xe cua ban 126: tach than va thap bang make_wreck_parts.py; tu dien nap no theo
    'euest':  dict(out='euestdie', W=212, H=200, kind='pop', up=4.2, to=(18, 26), spin=(3.8, -1.0), a=.62, fire=1.2, boom=20),   # khoa nong cung nong tach roi, xem make_estoc.py
    'eubst':  dict(out='eubstdie', W=204, H=200, kind='pop', up=5.6, to=(20, 25), spin=(5.6, 1.4), a=.62, fire=.95, rockets=6),
    'pamiz':  dict(out='pamizdie', W=210, H=196, kind='pop', up=4.7, to=(18, 28), spin=(-4.0, 1.0), a=.62, fire=1.2, boom=20),
    'pafbk':  dict(out='pafbkdie', W=206, H=196, kind='pop', up=5.4, to=(20, 26), spin=(5.2, 1.2), a=.62, fire=.8, boom=18),   # sung phong khong bat ra; khoi than va sung tach san bang make_fubuki.py ... <thu muc xac>
    'pazep':  dict(out='pazepdie', W=236, H=220, kind='pop', up=3.8, to=(-22, 30), spin=(2.6, .8), a=.62, fire=1.45, boom=16),   # phao nang bat khoi be, ho dan no theo
    'pabfr':  dict(out='pabfrdie', W=232, H=212, kind='pop', up=5.0, to=(-20, 32), spin=(4.6, 1.2), a=.62, fire=1.6, boom=18, rockets=5),   # be ten lua tren noc bat ra
    'pahay':  dict(out='pahaydie', W=176, H=172, kind='pop', up=5.8, to=(18, 23), spin=(5.8, 1.3), a=.62, fire=.7),   # vo than tren bat khoi khung banh; tach san bang make_hayate.py ... <thu muc xac>
    'patng':  dict(out='patngdie', W=190, H=200, kind='pop', up=3.4, to=(20, 24), spin=(2.2, 1.0), a=.62, fire=.95, rockets=4),   # than tren do nhao khoi doi chan
    'svhrv':  dict(out='svhrvdie', W=214, H=200, kind='pop', up=5.4, to=(18, 28), spin=(5.6, 1.2), a=.62, fire=1.3, boom=18),   # thap sung bat ra, thung quang no theo; tach san bang make_miners.py ... xac
    'alcmn':  dict(out='alcmndie', W=214, H=200, kind='pop', up=4.2, to=(-20, 28), spin=(2.8, .8), a=.62, fire=1.15, boom=14),   # thung hang bat tung khoi lung xe
    'ebatg':  dict(out='ebatgdie', W=236, H=236, kind='pop', up=3.4, to=(-20, 30), spin=(2.4, .6), a=.62, fire=1.6, boom=22),   # ban 144, tach san bang make_wreck_parts.py: gian ten lua bat khoi mam, thung dong vi no theo
    'ltcld':  dict(out='ltclddie', W=240, H=216, kind='pop', up=4.2, to=(20, 28), spin=(3.0, .9), a=.62, fire=1.5, boom=15),   # phao va khien bat ra, hai thung napalm no theo
    'eublw':  dict(out='eublwdie', W=212, H=212, kind='pop', up=6.0, to=(18, 26), spin=(6.2, 1.4), a=.62, fire=1.15, boom=16),   # u laser bat ra, loi truong no theo
    'ltnk':   dict(out='ltnkdie', W=150, H=150, kind='pop', up=4.4, to=(8, -26), spin=(4.4, -1.2), a=.62, fire=.8, yuri=True),
}
CH = .866
FIRE = [38, 176, 177, 178, 179, 181, 183, 185, 187, 189, 191]
PSI = [38, 194, 192, 193, 195, 196, 197, 198, 199, 199, 199]
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32

def rot(ax, t):
    c, s = np.cos(t), np.sin(t)
    return {'x': np.array([[1, 0, 0], [0, c, -s], [0, s, c]]), 'y': np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]), 'z': np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])}[ax]

def world(p):
    # trong game +y nam ben trai xe, con canh nay ve +y sang phai: doi dau y (va phap tuyen trong frame) de phu hieu khong bi soi guong
    P, C, M = [], [], []
    for t, V in load(p)[1]:
        mn = np.array(struct.unpack('<3f', t[64:76])); mx = np.array(struct.unpack('<3f', t[76:88])); d = np.array(list(t[88:91])); k = np.array(list(V)); v = np.array(list(V.values()))
        P.append((mn + (k + .5) * (mx - mn) / d) * [1, -1, 1]); C.append(v[:, 0]); M.append(np.minimum(v[:, 1], 243))
    return np.concatenate(P), np.concatenate(C), np.concatenate(M)

def noise(p, s, f=.23):
    r = np.random.default_rng(s); q = 0
    for i in range(5): k = r.normal(0, f * (1 + i * .5), 3); q = q + np.sin(p @ k + r.uniform(0, 6.28)) / (1 + i * .4)
    return q / 2

class Scene:
    def __init__(s, u, pal, nn):
        s.w, s.h = u['W'], u['H']; s.pal, s.nn = pal, nn; s.rgb = np.zeros((s.h, s.w), np.uint8); s.z = np.full((s.h, s.w), -1e9); s.sh = np.zeros((s.h, s.w), np.uint8); s.cx, s.cy = s.w // 2, s.h // 2
        s.ok = np.array([*range(40, 63), *range(80, 96), *range(160, 168)])
    def solid(s, P, C, n, burn, glow=0, sink=0, seed=1, ember=(183, 189)):
        """P da o toa do dat, n: vec to phap tuyen; burn 0..1; glow: do nong do"""
        P = P - [0, 0, sink]; m = P[:, 2] > -1; P, C, n = P[m], C[m], n[m]
        if not len(P): return
        L = np.clip(.72 + .5 * n[:, 2] + .3 * n[:, 0] * -.6 + .2 * n[:, 1], .35, 1.35); nz = noise(P, seed, .3)
        base = s.pal[C]; g = base @ [.3, .59, .11]; char = np.stack([g * .30 + 20, g * .27 + 17, g * .25 + 15], 1); rust = np.array([78., 50, 34]); char = np.where((nz > .55)[:, None], char * .5 + rust * .5, char)
        c = (base * (1 - burn) + char * burn) * L[:, None]; idx = s.ok[((c[:, None] - s.pal[s.ok][None])**2 @ [.3, .5, .2]).argmin(1)]
        team = (C >= 16) & (C < 32) & (nz < .15); idx[team] = np.clip(C[team] + 3 + 3 * burn, 16, 30)
        hot = glow > 0; 
        if hot: q = nz > 1.25 - .75 * glow; idx[q] = np.where(nz[q] > 1.5 - .75 * glow, *ember)
        X, Y, Z = P.T; sx, sy, d = X, Y * .5 - Z * CH, CH * Y + .5 * Z
        for ox, oy in ((-.36, -.36), (.36, -.36), (-.36, .36), (.36, .36)): s.put(sx + ox, sy + oy, d, idx)
        px = np.floor(s.cx + X + .55 * Z).astype(int); py = np.floor(s.cy + Y * .5 + .16 * Z).astype(int); k = (px >= 0) & (px < s.w) & (py >= 0) & (py < s.h); s.sh[py[k], px[k]] = 1
    def put(s, sx, sy, d, idx):
        x = np.floor(s.cx + sx).astype(int); y = np.floor(s.cy + sy).astype(int); k = (x >= 0) & (x < s.w) & (y >= 0) & (y < s.h); x, y, d, idx = x[k], y[k], d[k], idx[k]
        o = np.argsort(d, kind='stable'); x, y, d, idx = x[o], y[o], d[o], idx[o]; m = d >= s.z[y, x]; s.z[y[m], x[m]] = d[m]; s.rgb[y[m], x[m]] = idx[m]
    def puff(s, p, r, heat, dens, seed, ramp=FIRE, front=8):
        """cuc lua/khoi: heat 0 (trang) .. 1 (do tham), >1 la khoi; dens: do dac"""
        if r < .6 or dens <= 0: return
        X, Y, Z = p; cx, cy, d = s.cx + X, s.cy + Y * .5 - Z * CH, CH * Y + .5 * Z + front; R = int(r) + 2; x0, x1, y0, y1 = max(0, int(cx) - R), min(s.w, int(cx) + R + 1), max(0, int(cy) - R), min(s.h, int(cy) + R + 1)
        if x0 >= x1 or y0 >= y1: return
        yy, xx = np.mgrid[y0:y1, x0:x1]; u, v = (xx + .5 - cx) / r, (yy + .5 - cy) / r; q = np.random.default_rng(seed); a = q.uniform(0, 6.28, 4)
        rr = np.hypot(u, v) * (1 + .16 * np.sin(3 * np.arctan2(v, u) + a[0]) + .10 * np.sin(5 * np.arctan2(v, u) + a[1])); sw = .12 * np.sin(6 * u + a[2]) + .12 * np.sin(7 * v + a[3])
        al = np.clip((1.05 - rr) * 2.6, 0, 1) * dens; m = (al > BAYER[yy % 4, xx % 4]) & (d >= s.z[y0:y1, x0:x1])
        if heat <= 1: c = np.array(ramp)[np.clip(((heat * .75 + .42 * rr + sw) * 10).astype(int), 0, 10)]
        else: c = np.clip(np.round(57 - 5 * (heat - 1) + 3.2 * (rr + v * .5 + u * .3) + 6 * sw), 46, 61).astype(int)
        s.rgb[y0:y1, x0:x1][m] = c[m]
    def spark(s, p, i): 
        X, Y, Z = p; x, y = int(s.cx + X), int(s.cy + Y * .5 - Z * CH)
        if 0 <= x < s.w and 0 <= y < s.h: s.rgb[y, x] = i

def frame(a):
    name, i, src, nj = a[:4]; u = dict(UNITS[name]); var = a[4] if len(a) > 4 else 0
    if var:                                     # bien the 2: than quay sang duong cheo kia, thap roi phia doi dien
        u['a'] = u['a'] + 1.75
        if 'to' in u: u['to'] = (-u['to'][0], u['to'][1]) if name != 'ltnk' else (-10, 24)
    J = json.load(open(nj)); nn, pal = np.array(J['nn']) * [1, -1, 1], np.array(J['pal'], float); S = Scene(u, pal, nn); F = u['fire']; ramp = PSI if u.get('yuri') else FIRE; em = (194, 198) if u.get('yuri') else (183, 189)
    A = rot('z', u['a']); burn = min(1, .55 + i / 14); sink = max(0, i - 58) * 1.9; glow = float(np.clip(i / 6, 0, 1) * np.clip(1.0 - (i - 8) / 34, 0, 1) * .62)
    P, C, n = world(f'{src}/{name}.vxl'); Q, D, m = world(f'{src}/{name}tur.vxl'); top = P[:, 2].max(); rad = np.abs(P[:, 0]).max()
    # than: thung lo o noc va suon, lun ve mot ben
    hole = noise(P, 7, .2) > 1.02; dent = np.exp(-((P[:, 0] - 2)**2 + P[:, 1]**2) / (rad * .34)**2); keep = ~(hole & (P[:, 2] > top * .45)); P2 = P.copy(); P2[:, 2] -= dent * 3.2 * min(1, i / 3) * (P[:, 2] > top * .5)
    settle = min(1, i / 6); hop = 3.2 * np.sin(min(1, i / 6) * np.pi) * F; Rh = A @ rot('x', .07 * settle) @ rot('y', -.05 * settle); S.solid(P2[keep] @ Rh.T + [0, 0, hop], C[keep], nn[n[keep]] @ Rh.T, burn, glow, sink, 3, em)
    # thap phao
    tc = np.array([Q[Q[:, 0] < np.percentile(Q[:, 0], 70)][:, 0].mean(), 0, Q[:, 2].min() + 3]); q = Q - tc
    if u['kind'] == 'pop':
        v = u['up']; g = v / 11.5; T = 2 * v / g; k = min(i, T); z = max(tc[2], 0) * (1 - k / T) + v * k - g * k * k / 2 + 6 * (k / T); f = k / T; bounce = 3 * abs(np.sin((i - T) / 5 * np.pi)) if T < i < T + 5 else 0
        R = A @ rot('z', u['spin'][1] * f) @ rot('y', u['spin'][0] * f) @ rot('x', .35 * f); R = A @ rot('z', u['spin'][1]) @ rot('y', .22) @ rot('x', .3) if i >= T else R; pos = np.array([u['to'][0] * f, u['to'][1] * f, z + bounce]) + (A @ tc) * [1 - f, 1 - f, 0]
        if i >= T: w = q @ R.T; pos[2] = -np.percentile(w[:, 2], 4) + bounce
        S.solid(q @ R.T + pos, D, nn[m] @ R.T, burn, glow * .8, sink * 1.1, 5, em); land = int(T)
    else:                                       # Abrams: tam thoat no phut lua, thap xo lech tai cho
        f = min(1, i / 9); R = A @ rot('z', .42 * f) @ rot('y', .10 * f) @ rot('x', -.09 * f); pos = A @ tc + [3 * f, 5 * f, 7 * np.sin(f * np.pi) - 2 * f + hop]; S.solid(q @ R.T + pos, D, nn[m] @ R.T, burn, glow * .8, sink, 5, em); land = 9
    # vu no dau
    for j in range(9):
        r = np.random.default_rng(100 + j); t = i + 2.2 - j * .45
        if 0 <= t < 14: d = r.normal(0, 1, 3) * [rad * .42, rad * .24, 4]; S.puff(A @ d + [0, 0, top * .8 + t * 1.5 * F], (5 + 13 * F * (1 - np.exp(-t / 2.4))) * r.uniform(.7, 1.05), max(0, t - 2) / 7 if t < 9 else 1.05 + (t - 9) / 5, 1.3 if t < 9 else 1.3 - (t - 9) / 5, 100 + j, ramp, 40)
    if u['kind'] == 'jet':                      # hai cot lua dan phut thang len sau thap
        for s_ in (-1, 1):
            for j in range(16):
                t = i - 3 - j * 1.15
                if 0 <= t < 9 and i < 30: S.puff(A @ np.array([-17, 7. * s_, top + 12 + t * 5.4]) + [np.sin(j * 2.1 + s_) * t * .5, 0, 0], 2.6 + t * .8, .05 + t / 9, 1.2, 40 * j + s_ + 1, ramp, 30)
    if u.get('boom') and i >= u['boom']:        # no lan hai cua xe nang
        for j in range(6):
            r = np.random.default_rng(300 + j); t = i - u['boom'] - j * .7
            if 0 <= t < 12: S.puff(A @ (r.normal(0, 1, 3) * [14, 9, 3] + [-20, 0, 0]) + [0, 0, top * .8 + t * 1.5], (4 + 15 * (1 - np.exp(-t / 2.4))) * r.uniform(.7, 1), t / 7 if t < 7 else 1.05 + (t - 7) / 5, 1.2 if t < 6 else 1.2 - (t - 6) / 6, 300 + j, ramp, 40)
    for j in range(u.get('rockets', 0)):        # ten lua con lai chay tung toe
        r = np.random.default_rng(500 + j); an = r.uniform(0, 6.28); t0 = 6 + j * 4
        for b in range(9):
            t = i - t0 - b * .5
            if 0 <= t < 9: S.puff(np.array([np.cos(an) * t * 7, np.sin(an) * t * 7, top + 8 + 3.4 * t - .42 * t * t]), 1.9 - b * .12, .1 if b < 2 else 1.05 + b * .1, 1.1 - b * .1, j * 10 + b, ramp, 30)
    # lua chay va khoi
    for j in range(6):
        r = np.random.default_rng(200 + j); b = A @ np.array([r.uniform(-.55, .5) * rad, r.uniform(-.3, .3) * rad, top * .85 - 2]); life = r.integers(8, 13); env = np.clip((i - 5) / 5, 0, 1) * np.clip((56 - j * 2 - i) / 14, 0, 1) * F
        for c in range(3):
            t = (i + j * 3 + c * life / 3) % life; S.puff(b + [np.sin(i * .5 + j) * .8, 0, t * 1.5 - sink], (4.6 - t * .28) * env, .12 + t / life * .8, 1.15, 17 * j + c + int(i // life), ramp, 14)
        for c in range(4):
            t = (i + j * 5 + c * 6) % 24
            if 8 < i - t + 24 and i > 9 + t * .5: S.puff(b + [t * .75, 0, 7 + t * 2.2], (3.0 + t * .36) * min(1.2, F), 1.0 + t / 16, np.clip(1.35 - t / 22, 0, 1.2) * np.clip((64 - i) / 16, 0, 1), 31 * j + c, ramp, 22)
    for j in range(int(26 * F)):                # tia lua, manh vun
        r = np.random.default_rng(700 + j); an, v, w = r.uniform(0, 6.28), r.uniform(1, 4.2), r.uniform(2.6, 6.2); z = top * .8 + w * i - .36 * i * i
        if z > 0 and i > 0: S.spark((np.cos(an) * v * i, np.sin(an) * v * i, z), 177 if i < 6 else 183 if i < 12 else 60); (j % 3 == 0) and S.spark((np.cos(an) * v * i + 1, np.sin(an) * v * i, z), 58)
    if land <= i < land + 7 and u['kind'] == 'pop':
        for j in range(5): S.puff(np.array([*u['to'], 1.]) + [(j - 2) * 6, 3, (i - land) * .8], 3 + (i - land) * .9, 1.6, .7 - (i - land) / 10, 900 + j, ramp, 20)
    if i > 62: k = BAYER[np.mgrid[0:S.h, 0:S.w][0] % 4, np.mgrid[0:S.h, 0:S.w][1] % 4] < (i - 62) / 9; S.rgb[k] = 0; S.sh[k] = 0
    return S.rgb, S.sh

def write_shp(path, frames):
    h, w = frames[0].shape; n = len(frames); head = struct.pack('<4H', 0, w, h, n); off = 8 + 24 * n; tab = data = b''
    for f in frames:
        ys, xs = np.nonzero(f)
        if not len(ys): tab += bytes(24); continue
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; b = b''
        for r in f[y0:y1, x0:x1]:
            l = bytearray(); i = 0
            while i < len(r):
                if r[i]: l.append(int(r[i])); i += 1
                else:
                    j = i
                    while j < len(r) and not r[j] and j - i < 255: j += 1
                    l += bytes([0, j - i]); i = j
            b += struct.pack('<H', len(l) + 2) + bytes(l)
        data += b'\0' * (-(off + len(data)) % 8); tab += struct.pack('<4H4I', x0, y0, x1 - x0, y1 - y0, 3, 0, 0, off + len(data)); data += b
    open(path, 'wb').write(head + tab + data)

if __name__ == '__main__':
    nj, src, out = sys.argv[1:4]
    for name in sys.argv[4:] or UNITS:
        for var in (0, 1):
            o = UNITS[name]['out']; o = o[:-1] + '2' if var else o
            with Pool() as p: r = p.map(frame, [(name, i, src, nj, var) for i in range(N)], 2)
            write_shp(f"{out}/{o}.shp", [a for a, _ in r] + [b for _, b in r]); print(o, 2 * N)
