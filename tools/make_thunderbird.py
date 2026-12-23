"""Dung oanh tac co Thunderbird (canh bay kieu B-2) va bom GBU. Don vi met, mui o x=0, a = khoang cach toi truc doi xung.
Chay: python3 tools/make_thunderbird.py <normals.json> <thu_muc_ra>
"""
import json, struct, sys
import numpy as np
from make_f22 import poly, shell
from polish_abrams import load, save

LEN, HALF = 20.9, 26.2                                 # dai, nua sai canh that
UX, UY, UZ, VOX = 2.35, 2.0, 2.35, 2.0                 # don vi game moi met; keo doc 17% cho canh day dan o co nho
S = .65                                                # do xoe canh: moi mep deu song song mot trong hai mep truoc
N1, P2, N2 = 4.6, 9.2, 15.6                            # mep sau rang cua: khe trong, mui ben, khe ngoai
TIP = (S * HALF * 2 - (LEN - S * (2 * N2 - P2))) / (2 * S)                        # goc sau dau canh (vat cheo)
PLAN = [(0, -.01), (S * HALF, HALF), (S * (2 * HALF - TIP), TIP), (LEN - S * (N2 - P2), N2), (LEN, P2), (LEN - S * N1, N1), (LEN, -.01)]
I = np.interp
# mau: xam than trung tinh, vien canh sang hon mot bac de dang doc duoc tren nen toi
BASE, PATCH, EDGE, SEAM, FLAP, SPINE, DARK, LIP = 54, 55, 47, 59, 53, 51, 60, 47

def grid():
    X = np.arange(0, LEN + .3, 1 / (UX * VOX)); n = int(HALF * UY * VOX) + 1; Y = (np.arange(-n, n + 1)) / (UY * VOX); Z = np.arange(-1.7, 4.4, 1 / (UZ * VOX)); return np.meshgrid(X, Y, Z, indexing='ij')

def build():
    x, y, z = grid(); a = abs(y); C = np.zeros(x.shape, np.uint8); wing = poly(x, a, PLAN); le = S * a
    te = np.where(a < N1, LEN - S * a, np.where(a < P2, LEN - S * (2 * N1 - a), np.where(a < N2, LEN - S * (a - P2), LEN - S * (2 * N2 - P2 - a)))); te = np.where(a > TIP, np.minimum(te, S * (2 * HALF - a)), te); c = np.clip((x - le) / np.maximum(te - le, .5), 0, 1)
    foil = np.clip(np.minimum(c * 5, 1), 0, 1)**.6 * np.clip((1 - c) * 1.6, 0, 1)**.7                                                                                    # mat cat canh: day o truoc, vuot mong ve sau
    half = .22 + (.34 + .75 * np.exp(-(a / 8.5)**2)) * foil
    # ba buou lien than: buong lai o giua, hai dong co hai ben
    mid = I(x, [.8, 2.2, 4.2, 6, 9, 13, 17, 20.6], [0, .85, 2.35, 2.9, 2.6, 1.9, .9, 0]) * np.clip(1 - (a / I(x, [.8, 4, 7, 14, 20.6], [1.0, 2.7, 3.3, 2.8, .9]))**2, 0, 1)**.8
    q = a - 5.35; eng = I(x, [6.3, 6.9, 8.8, 12.5, 15.4, 16.2], [0, 1.75, 2.05, 1.6, .55, 0]) * np.clip(1 - (abs(q) / 1.95)**2.6, 0, 1)**.7
    top = np.maximum(half + mid, half + eng); bot = -.7 * half - .35 * mid
    body = wing & (z < top) & (z > bot); C[body] = BASE; up = body & (z > top - .62)
    def put(m, k): C[m & body] = k
    pat = np.sin(x * .8 + 1.1) + np.sin(a * 1.05 + x * .3) + .5 * np.sin(a * 2.1 - x * .7) > 1.05; put(pat & (a > 3), PATCH)
    put(z < -.1, 57); put(z > half + .45, 53); put(z > half + 1.7, 52); put((a < .7) & (x > 7.5) & (x < 18), SPINE)
    fl = te - 2.0; put(x > fl, FLAP); put((abs(x - fl) < .13) & (a > 8), SEAM)                                                                                                       # canh ta doc mep sau
    for s in (12.4, N2, 19.2): put((abs(a - s) < .15) & (x > fl), SEAM)
    for s in (8.1, 14.2): put((abs(a - s) < .14) & (x > le + 1.2) & (x < fl), 58)                                                                                           # duong noi khoang canh
    put((x - le < .75) & (z > -.3), EDGE); put(x > te - .45, 57)
    band = (a > 15.4) & (a < 21.2) & (x > le + 1.25) & (x < fl - .5); put(band, 19); put(band & ((abs(a - 15.4) < .3) | (abs(a - 21.2) < .3)), 24)                              # dai mau phe song song hai mep truoc
    chev = (a < 2.3) & (x > 14.2 + .65 * a) & (x < 16.6 + .65 * a); put(chev & up, 18)                                                                                  # chu V mau phe tren song lung
    # cua hut gio rang cua, long toi
    lip = 6.55 + .55 * np.abs(((a - 5.35) / 1.5) % 1 - .5) * 2; mouth = (abs(q) < 1.75) & (z > half + .12) & (x > lip - .5) & (x < lip + .6); put(mouth, 61); put((abs(q) < 1.9) & (z > half) & (x > lip + .55) & (x < lip + 1.1), LIP)
    # rang xa phang sau dong co: long mau dong, nong o dau
    ex = (abs(q) < 1.45 - .06 * (x - 15)) & (x > 14.9) & (x < 18.1) & up; put(ex & (x < te - .5), 106); put(ex & (x < 16.9), 104); put(ex & (x < 15.9), 185); put(ex & (x < 15.35), 59); put(ex & (abs(abs(q) - .0) < .14), 108)
    # kinh buong lai om vong
    g = (z > half + .75) & (z < half + 2.0) & (x > 2.5) & (x < 5.5) & (a < 2.35); put(g, 60)                                   # vien kinh toi
    put(g & (z > half + 1.0) & (z < half + 1.85) & (a > .16) & (a < .98) & (x < 4.6), 194); put(g & (z > half + 1.0) & (z < half + 1.85) & (a > 1.25) & (x > 3.3) & (x < 5.0), 196)       # bon o kinh
    put(eng.astype(bool) & (abs(q) < 1.9) & up & ((abs(x - 10.2) < .1) | (abs(x - 13.4) < .1)), 58); put((abs(abs(q) - 1.05) < .1) & (x > 10.2) & (x < 13.4) & up & (z > half + .5), 58)   # nap may dong co
    put((a < 1.2) & (abs(x - 6.6) < .75) & up & (abs(a) > .9), 58); put((a < 1.2) & ((abs(x - 5.9) < .12) | (abs(x - 7.35) < .12)) & up, 58)                            # cua tiep dau
    for bx, ba in ((9.6, 0), ): put((abs(x - bx) < .3) & (a < .3) & up, 200)                                                                                            # den do tren lung
    for sx in (24.6,): put((abs(a - sx) < .35) & (c < .35) & up, 200)
    k = body & (z < bot + .5) & (a < 3.0) & (x > 8) & (x < 14.5); put(k & ((abs(a - 1.5) < .16) | (abs(a - 2.9) < .16) | (abs(x - 8.2) < .2) | (abs(x - 14.3) < .2)), 60)    # hai cua khoang bom o bung
    return C

def bomb():
    """bom dan duong: than thuon, dai vang, canh duoi chu X; don vi game, v voxel moi don vi"""
    v = 2.15; X = np.arange(0, 11, 1 / 3.); Y = np.arange(-7, 8) / 3. * .92; x, y, z = np.meshgrid(X, Y, Y, indexing='ij'); r = np.hypot(y, z); C = np.zeros(x.shape, np.uint8)
    R = I(x, [0, .7, 2, 3.4, 7.4, 9, 10.9], [.25, .75, 1.15, 1.3, 1.3, .95, .62]); C[r < R] = 52; C[(r < R) & (x < 2.0)] = 57; C[(r < R) & (abs(x - 2.6) < .35)] = 181; C[(r < R) & (x > 7.4)] = 57
    f = (np.minimum(abs(y - z), abs(y + z)) < .3) & (r < 2.15) & (x > 8.0 + .4 * r) & (x < 10.6); C[f] = 49; return C, v

if __name__ == '__main__':
    nn = np.array(json.load(open(sys.argv[1]))['nn']); out = sys.argv[2]; head, L = load('assets/usa_t1/usbdgtur.vxl'); t0 = L[0][0]; h = open('assets/usa_t1/usbdgtur.hva', 'rb').read()
    b, bv = bomb()
    for name, C, sc, zo in (('usthbd', build(), None, 1), ('ustbmb', b, 1 / bv, 0)):
        V = shell(C, nn); d = np.array(C.shape); size = d / VOX if sc is None else d * sc; mn = np.array([-size[0] / 2, -size[1] / 2, .6 if zo else -size[2] / 2]); t = t0[:64] + struct.pack('<6f', *mn, *(mn + size)) + bytes([int(q) for q in d]) + t0[91:]
        save(f'{out}/{name}.vxl', head, [(t, V)]); open(f'{out}/{name}.hva', 'wb').write(h[:16] + struct.pack('<2I', 1, 1) + h[24:40] + struct.pack('<12f', 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0)); print(name, len(V), list(d), size.round(1))
    print('khoang bom', [round(6.034 * q) for q in ((LEN / 2 - 11.2) * UX, 1.9 * UY, (1.7 - .9) * UZ + .6)])
