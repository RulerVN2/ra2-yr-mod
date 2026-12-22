"""Dung Robot Tank cua My (ban phao va ban laser) tu dau, giu y tuong cua mau goc: de lo lung ba chan, co quay, dau robot, nong dai, ang ten.
Khong dung voxel cua game goc. Don vi do la don vi game, f huong ra truoc, goc toa do o truc thap.
Chay: python3 tools/make_robot_tank.py <normals.json> <thu_muc_ra>
"""
import json, struct, sys
import numpy as np
from polish_abrams import load, save
from make_f22 import shell

VOX = 1.8
def grid(b, f, y1, z0, z1):
    X = np.arange(-f, b, 1 / VOX); Y = np.arange(-y1, y1 + .01, 1 / VOX); Y -= Y.mean(); x, y, z = np.meshgrid(X, Y, np.arange(z0, z1, 1 / VOX), indexing='ij'); return -x, y, z
def painter(C):
    def put(m, c): C[m] = c
    return put

LEGS = (np.radians(55), np.radians(-55), np.pi)         # hai chan truoc, mot chan sau nhu mau goc

def body():
    f, y, z = grid(22, 17, 20.5, 0, 15); C = np.zeros(f.shape, np.uint8); put = painter(C); r = np.hypot(f, y); th = np.arctan2(y, f)
    # tay noi tu than ra chan
    for q in LEGS:
        u = f * np.cos(q) + y * np.sin(q); v = -f * np.sin(q) + y * np.cos(q); mid = 8.6 + 1.6 * np.sin(np.clip((u - 5) / 11, 0, 1) * np.pi)
        put((u > 5) & (u < 12) & (abs(v) < 2.5 - .05 * u) & (abs(z - mid) < 1.7), 93); put((u > 5) & (u < 12) & (abs(v) < .8) & (z > mid + .9) & (z < mid + 1.7), 57)
        put((abs(u - 10.4) < 1.1) & (np.hypot(z - mid, v * .75) < 2.6), 57); put((abs(u - 10.4) < .45) & (np.hypot(z - mid, v * .75) < 2.75), 89)      # khop
    # than dia: gam, vanh mau phe, mat vat
    put((r < 7.6) & (z > 4.6) & (z < 6.6), 58); put((r < 9.4) & (z >= 6) & (z < 8.2), 93); put((r < 9.6) & (z >= 7.8) & (z < 9.5), 19)
    put((r < 9.4 - (z - 9.4) * 1.5) & (z >= 9.4) & (z < 11.4), 91)
    put((r < 5.4) & (z >= 11.4) & (z < 12.4), 57); put((r < 4.8) & (z >= 12) & (z < 13), 89)
    for a in (-.32, .32): put((r > 8.6) & (r < 10) & (abs(th - a) < .11) & (z > 6.4) & (z < 7.9), 33)                       # den truoc
    # ba chan day: vuot vat canh chuc xuong, mui mau phe nhu mau goc, luong day phat sang duoi day
    for q in LEGS:
        u = f * np.cos(q) + y * np.sin(q) - 13.6; v = abs(-f * np.sin(q) + y * np.cos(q))
        top = np.interp(u, [-3.4, -1.2, 2.2, 7.4], [10.4, 12.2, 11, 4.4]); w = np.interp(u, [-3.4, 0, 3, 7.4], [2.6, 4.3, 4.1, 2.2]); low = np.interp(u, [-3.4, -1, 5, 7.4], [5.4, 3, 1.8, 1.6])
        pod = (u > -3.4) & (u < 7.4) & (v < w) & (z < top - np.clip(v - w * .45, 0, 9) * 1.25) & (z > low); toe = pod & (u > 1.6)
        put(pod, 91); put(pod & (z > top - 1.1) & (v < w * .45), 89); put(toe, 20); put(toe & (z > top - 1.1) & (v < w * .45), 18); put(pod & (abs(u - 1.5) < .42), 57)
        put(pod & (z < low + 1.3), 57); put(pod & (abs(u + .6) < 1.1) & (v < 1.3) & (z > top - .8), 57); put(pod & (u > 6.4) & (v < 1) & (abs(z - 3.9) < .7), 9)
        put((abs(u - 1.2) < 3.8) & (v < 2.8) & (z > .9) & (z < 2.9) & (C == 0), 194); put((abs(u - 1.2) < 2.6) & (v < 1.8) & (z > .3) & (z < 1.2), 9)
    return C, (f, y), 0.

def turret(laser):
    f, y, z = grid(11, 31, 9, 12.4, 33); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C); r = np.hypot(f, y); eye = 200 if laser else 9
    put((r < 3.6) & (z < 15), 57); put((r < 4.0) & (abs(z - 13.8) < .4), 54)
    # dau robot: hom vat nhon ve truoc
    k = z - 14.6; half = np.where(k < 3, 5.6 + k * .55, 7.25 - (k - 3) * .55); nose = np.where(k < 3, 7.5 + k * .8, 9.9 - (k - 3) * 1.45); back = -7.6 + abs(k - 3) * .5
    h = (k > 0) & (k < 7.4) & (a < half) & (f < nose - np.clip(a - 3, 0, 9) * .75) & (f > back)
    put(h, 91); put(h & (k < 1.7), 94); put(h & (k > 6.6), 89); put(h & (abs(k - 3) < .35), 57)
    put(h & (k > 6.6) & (abs(a - 3) < .75) & (f > -6.5) & (f < 1), 19); put(h & (a > half - .8) & (k > 3.7) & (k < 6) & (f < 2) & (f > -5.6), 19)
    put(h & (k > 6.6) & (abs(f - 1.8) < .3), 57); put(h & (f < back + .9) & (a < 4) & (k > 1.8) & (k < 5.6), 58); put(h & (f < back + .9) & (a < 3.4) & (np.floor(k * 1.4) % 2 == 0) & (k > 2) & (k < 5.4), 52)
    vis = h & (f > nose - np.clip(a - 3, 0, 9) * .75 - 1.2) & (a > 2.4) & (a < 5.4) & (k > 3.7) & (k < 5.1); put(vis, eye)                       # cap mat phat sang
    # giap ma hai ben
    s = (a > 6.4) & (a < 8.3) & (f > -4.2) & (f < 3.4 - abs(k - 3)) & (k > .8) & (k < 5.2); put(s, 93); put(s & (k > 4.4), 90)
    # cum cam bien va hai ang ten
    q = np.hypot(f + 3.6, y - 2.2); put((q < 1.9) & (k > 7) & (k < 9.8), 57); put((q < 2.2) & (k > 8.2) & (k < 9.4), 91); put((q < 2.4) & (f > -2.4) & (abs(k - 8.8) < .5) & (abs(y - 2.2) < 1), eye)
    for yy, t in ((-3.2, 33), (-4.8, 27.5)): put((np.hypot(f + 4.4, y - yy) < .5) & (k > 7) & (z < t), 57); put((np.hypot(f + 4.4, y - yy) < .95) & (k > 7) & (k < 8.4), 60)
    # nong
    d = np.hypot(y, z - 17.8)
    put((f > 5.5) & (f < 11.6) & (a < 2.5) & (abs(z - 17.8) < 2.1), 93); put((f > 5.5) & (f < 11.6) & (a < 2.5) & (z > 19.2) & (z < 19.9), 90)
    if laser:                                           # loi do nam giua bon vong tu, dau phat sang
        put((f > 11) & (f < 28) & (d < .95), 200)
        for y0 in (-1, 1): put((f > 11) & (f < 26) & (abs(y - y0 * 1.75) < .45) & (abs(z - 17.8) < .6), 57)
        for q in (12.5, 16.2, 19.9, 23.6): put((abs(f - q) < .95) & (d < 2.5), 90); put((abs(f - q) < .4) & (d < 2.65), 57)
        put((f > 26) & (f < 29.4) & (d < 2.1 - (f - 26) * .15), 57); put((f > 28.6) & (f < 30.2) & (d < 1.15), 200)
    else:                                               # phao: ao nong, bau hut khoi, loa giam giat
        put((f > 11) & (f < 27.5) & (d < 1.15), 57); put((f > 11) & (f < 14.5) & (d < 1.75), 55); put((f > 17.5) & (f < 21) & (d < 1.75), 55)
        put((f > 26.6) & (f < 30.2) & (a < 2) & (abs(z - 17.8) < 1.35), 57); put((abs(f - 28.4) < .55) & (a > 1) & (a < 2) & (abs(z - 17.8) < .8), 61); put((f > 29.6) & (d < .7), 61)
    return C, (f, y), 12.4

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); head, L = load('assets/usa_t1/usbdgtur.vxl'); t0 = L[0][0]
    for name, (C, (f, y), z0) in (('usrob', body()), ('usrobl', body()), ('usrobtur', turret(0)), ('usrobltur', turret(1))):
        V = shell(C, nn); d = np.array(C.shape); mn = np.array([f.min() - .5 / VOX, y.min() - .5 / VOX, z0]); mx = mn + d / VOX; t = t0[:64] + struct.pack('<6f', *mn, *mx) + bytes([int(q) for q in d]) + t0[91:]
        save(f'{out}/{name}.vxl', head, [(t, V)]); h = open('assets/usa_t1/usbdgtur.hva', 'rb').read(); open(f'{out}/{name}.hva', 'wb').write(h[:16] + struct.pack('<2I', 1, 1) + h[24:40] + struct.pack('<12f', 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0)); print(name, len(V), d.tolist())
    print('FLH', [round(6.034 * v) for v in (30.4, 0, 17.8)])
