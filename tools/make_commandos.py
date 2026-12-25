"""Bon linh cua ban 144, dung lai theo tranh cua chu mod (tools/cameo_src/spetsnaz, breacher, sas, samurai.jpg):
svspz  Spetsnaz (Russia)              mu thep co tam che mat, ao giap o-liu deo day luu dan, giap vai thep vien mau phe, AK; don phu: nem luu dan
ebrsg  Rad Breacher (Eastern Bastion) mu sang co vach mau phe, mat na phong doc kinh luc, giap vai mau phe, binh phong xa sau lung, sung hoa cai bang trong
eusas  SAS (European Coalition)       do den, mat na kinh lam, giap vai va op cang tay mau phe, MP5 nong giam thanh; don phu: quy dat C4; biet boi
pasam  Modern Samurai (Pacific)       mu kabuto sung thep, giap vai xep lop, hai cum day sau lung, sung ngan; don phu: chem kiem; luot tren nuoc nen khong co khung boi
Xuong, tu the va cach to dung chung voi make_infantry.py va make_us_troops.py. Khung: xem seq(u), chay voi 'seq' de in ra cho artmod.ini.
Chay: python3 tools/make_commandos.py <palette.json> <thu_muc_ra> [draft] [svspz|ebrsg|eusas|pasam ...]
      python3 tools/make_commandos.py seq
"""
import sys
from multiprocessing import Pool
import numpy as np
import make_infantry as M, make_us_troops as T, make_tanya as Y
from make_infantry import V, unit, rx, ry, rz, ik, frame_of, Fig, gait, N2

UN = ('svspz', 'ebrsg', 'eusas', 'pasam')
LAY = [('ready', 8), ('walk', 48), ('fire', 48), ('idle1', 14), ('idle2', 14), ('cheer', 8), ('die1', 20), ('die2', 20), ('drop', 1), ('second', 64), ('tread', 48), ('swim', 48), ('wfire', 48), ('widle1', 14), ('widle2', 14), ('wdie1', 20), ('wdie2', 20)]
def seq(u):
    o, n = {}, 0
    for k, c in LAY:
        if k == 'second' and u in ('ebrsg', 'pafag'): break
        if k == 'tread' and u != 'eusas': break
        o[k] = (n, c); n += c
    return o, n

MAT = dict(oli=(108, 106, 70), oli2=(84, 84, 56), oli3=(134, 130, 90), stl=(118, 122, 122), stl2=(84, 88, 90), stl3=(158, 162, 162), vis=(150, 84, 44), gre=(96, 112, 58), gre2=(150, 160, 96), frm=(34, 34, 38), gm=(60, 62, 70), gm2=(94, 98, 108), gm3=(136, 140, 150), wod=(104, 92, 66), bt=(56, 54, 52), sole=(30, 28, 30), glv=(60, 60, 64),
           blk=(66, 68, 76), blk2=(48, 50, 58), blk3=(92, 96, 108), wht=(186, 184, 174), wht2=(150, 150, 144), grn=(120, 252, 90), grn2=(70, 180, 60), msk=(56, 58, 64), drm=(80, 82, 84), hos=(70, 72, 74),
           nvy=(64, 72, 96), nvy2=(48, 54, 76), nvy3=(94, 104, 132), gls=(84, 226, 246), c4r=(214, 60, 44), web=(98, 96, 72),
           sil=(150, 156, 170), sil2=(108, 114, 130), sil3=(196, 202, 212), idg=(66, 70, 104), idg2=(50, 54, 84), kat=(110, 246, 252), kat2=(214, 252, 252), hlt=(44, 46, 60), jet=(130, 134, 146))
VAI = {'oli', 'oli2', 'blk', 'nvy', 'idg', 'web'}

# ---------- sung ----------
def tool(f, p, d, k, up=0.):
    R = frame_of(V(*d)); R = R @ rx(up); g = lambda *q: R @ (V(*q) * k) + np.asarray(p, float)
    c = lambda a, b, r, m, r2=None: f.cap(g(*a), g(*b), r * k, m, None if r2 is None else r2 * k, raw=True)
    def bx(q, h, m, rd=.12, Q=None): f.box(g(*q), np.array(h) * V(k, 1.06, k), m, rd, raw=True); f.b[-1] = (*f.b[-1][:2], R if Q is None else R @ Q, *f.b[-1][3:])
    return g, c, bx

def ak(f, p, d, flash=0):
    g, c, bx = tool(f, p, d, 1.2)
    bx((-3.6, 0, -.1), (1.3, .45, .8), 'oli2'); bx((-4.8, 0, -.4), (.35, .5, 1.3), 'frm'); bx((0, 0, 0), (2.0, .6, .85), 'gm'); bx((.2, 0, .95), (1.4, .4, .25), 'gm2'); c((-.6, 0, 1.7), (1.0, 0, 1.7), .5, 'gm2')
    bx((3.2, 0, .1), (1.4, .65, .75), 'wod'); c((2.0, 0, .85), (4.8, 0, .85), .4, 'gm2'); c((4.6, 0, .1), (7.8, 0, .1), .45, 'gm2'); c((7.6, 0, .1), (8.8, 0, .1), .7, 'frm'); bx((6.6, 0, .9), (.25, .3, .7), 'gm')
    bx((1.1, 0, -1.5), (.6, .42, 1.1), 'frm', .12, ry(-.2)); bx((1.75, 0, -3.1), (.55, .42, .8), 'frm', .12, ry(-.5)); bx((-1.2, 0, -1.2), (.4, .4, .8), 'frm')
    if flash: c((9.4, 0, .1), (12.2, 0, .1), 1.05, 'flash', .25)
    return {1: g(-1.2, 0, -1.2), 0: g(3.3, 0, -.7)}

def saiga(f, p, d, flash=0):
    """sung hoa cai: bang trong lon co vien dan luc, nong to"""
    g, c, bx = tool(f, p, d, 1.26)
    bx((-3.4, 0, -.2), (1.3, .45, .7), 'frm'); bx((-4.6, 0, -.5), (.35, .5, 1.2), 'frm'); bx((0, 0, 0), (2.1, .7, .95), 'gm'); bx((.2, 0, 1.05), (1.4, .4, .25), 'gm3')
    bx((3.4, 0, .1), (1.7, .72, .85), 'gm2'); c((2.4, 0, .95), (5.0, 0, .95), .45, 'gm3'); c((4.8, 0, .1), (7.4, 0, .1), .68, 'gm'); c((7.2, 0, .1), (8.0, 0, .1), .95, 'gm2'); bx((6.4, 0, 1.0), (.25, .3, .7), 'gm')
    c((.9, -.75, -1.9), (.9, .75, -1.9), 1.7, 'drm'); c((.9, -1.0, -1.9), (.9, 1.0, -1.9), 1.05, 'grn'); c((.9, -1.1, -1.9), (.9, 1.1, -1.9), .55, 'frm'); bx((-1.3, 0, -1.2), (.4, .4, .8), 'frm')
    if flash: c((8.9, 0, .1), (11.6, 0, .1), 1.5, 'flash', .4)
    return {1: g(-1.3, 0, -1.2), 0: g(3.4, 0, -.8)}

def mp5(f, p, d, flash=0):
    """MP5: nong giam thanh dai, bang cong"""
    g, c, bx = tool(f, p, d, 1.16)
    c((-4.2, 0, .3), (-1.4, 0, .3), .42, 'gm2'); bx((-4.4, 0, -.3), (.35, .42, 1.1), 'frm'); bx((-.1, 0, .1), (1.7, .58, .8), 'gm'); bx((.2, 0, 1.0), (1.2, .4, .22), 'gm3'); bx((2.6, 0, .1), (1.2, .62, .7), 'frm')
    c((3.6, 0, .2), (8.6, 0, .2), .78, 'gm2'); c((3.8, 0, .7), (8.4, 0, .7), .34, 'gm3'); c((8.6, 0, .2), (8.8, 0, .2), .5, 'sole'); bx((1.0, 0, -1.3), (.5, .4, 1.0), 'frm', .12, ry(-.15)); bx((1.4, 0, -2.6), (.45, .4, .7), 'frm', .12, ry(-.45)); bx((-1.1, 0, -1.1), (.38, .4, .8), 'frm')
    if flash: c((9.3, 0, .2), (10.8, 0, .2), .7, 'flash', .2)
    return {1: g(-1.1, 0, -1.1), 0: g(2.8, 0, -.7)}

def m4(f, p, d, flash=0):
    g, c, bx = tool(f, p, d, 1.14)
    c((-4.0, 0, .1), (-1.6, 0, .2), .5, 'gm2'); bx((-4.3, 0, -.4), (.6, .45, 1.0), 'gm'); bx((0, 0, 0), (1.8, .6, .8), 'gm'); bx((.1, 0, .85), (1.6, .4, .22), 'gm3'); c((-.4, 0, 1.6), (.9, 0, 1.6), .5, 'gm2'); c((1.0, 0, 1.6), (1.2, 0, 1.6), .45, 'gls')
    bx((3.1, 0, .1), (1.5, .62, .72), 'gm2'); c((4.4, 0, .1), (7.0, 0, .1), .42, 'gm2'); c((6.8, 0, .1), (7.6, 0, .1), .6, 'frm'); bx((.9, 0, -1.6), (.55, .4, 1.2), 'frm'); bx((-1.1, 0, -1.1), (.38, .4, .8), 'frm')
    if flash: c((8.2, 0, .1), (10.8, 0, .1), 1.0, 'flash', .25)
    return {1: g(-1.1, 0, -1.1), 0: g(3.1, 0, -.7)}

GUN = dict(svspz=ak, ebrsg=saiga, eusas=mp5, pasam=m4)
def gun(u, p, d, **k): return lambda f, P: GUN[u](f, V(*p) + V(P.get('hx', 0), 0, P['hip']), d, flash=P.get('flash', 0), **k)
def katana(f, p, d, hot=1):
    """luoi kiem sang xanh, can boc day den"""
    u = unit(V(*d)); p = np.asarray(p, float); c = lambda a, b, r, m, r2=None: f.cap(p + u * a, p + u * b, r, m, r2, raw=True); n = unit(np.cross(u, V(.3, 1, .2)))
    c(-2.6, 1.2, .55, 'hlt'); c(1.4, 1.7, 1.15, 'sil2'); c(1.9, 13.0, .72, 'kat', .45); f.cap(p + u * 2 + n * .3, p + u * 12 + n * .3, .4, 'kat2', raw=True)

# ---------- nguoi ----------
CL = dict(svspz=('oli', 'oli2', 'oli3'), ebrsg=('blk', 'blk2', 'blk3'), eusas=('blk', 'nvy2', 'nvy3'), pasam=('idg', 'idg2', 'nvy3'))
def man(u, P):
    f = Fig(); f.u = u; cp, bx = f.cap, f.box; hip = V(P.get('hx', 0), 0, P['hip']); cl, cl2, cl3 = CL[u]; big = u == 'svspz'; wet = P.get('wet', 0)
    for i, s in ((0, 1), (1, -1)):                                      # chan
        h = hip + V(0, 1.9 * s, 0); ft = V(*P['feet'][i]); ank = ft + V(0, 0, 1.6); kn, an = ik(h, ank, 6.6, 6.6, P.get('pole', V(1, .12 * s, .15))); d = unit(an - kn); fw = unit(V(1, 0, 0) - d * d[0])
        cp(h, kn, 2.2 if big else 2.05, cl, 1.7); cp(kn, an, 1.6, cl, 1.35); t = V(*P.get('toe', [(1, .15 * s, 0)] * 2)[i]); cp(an - V(0, 0, .5), an + unit(t) * 2.3 - V(0, 0, .6), 1.35, 'bt', 1.1)
        if u == 'svspz': cp(kn + fw * .9 - d * .8, kn + fw * .9 + d * .9, 1.5, 'stl2', 1.35); cp(kn + d * 3.2, an, 1.6, 'bt', 1.4); cp(kn + d * 2.5, kn + d * 2.8, 1.7, 'team')
        elif u == 'ebrsg': cp(kn + fw * 1.0 - d * .8, kn + fw * 1.0 + d * 1.0, 1.5, 'team', 1.3); cp(kn + d * 2.4 + fw * .4, an - d * .6 + fw * .4, 1.5, 'wht2', 1.35)
        elif u == 'eusas': cp(kn + fw * .9 - d * .7, kn + fw * .9 + d * .9, 1.35, 'nvy3', 1.2); cp(kn + d * 3, an, 1.5, 'bt', 1.3)
        else:                                                            # giap ong chan thep xep lop, de giay co khe day sang
            cp(kn + fw * .9 - d * .8, kn + fw * .9 + d * .8, 1.5, 'sil', 1.3); cp(kn + d * 1.9 + fw * .5, an - d * .6 + fw * .5, 1.55, 'sil2', 1.4); cp(kn + d * 3.0 + fw * .6, kn + d * 3.3 + fw * .6, 1.65, 'team')
            if P.get('jet'): cp(an - V(1.6, 0, .4), an - V(3.6, 0, .8), .75, 'gls', .25)
        q = h * .5 + kn * .5 + V(0, 1.95 * s, 0); bx(q, (1.2, .6, 1.5), {'svspz': 'oli2', 'ebrsg': 'msk', 'eusas': 'web' if i else 'frm', 'pasam': 'web'}[u], .3)
        if u == 'pasam': bx(h * .72 + kn * .28 + V(.7, 1.5 * s, .4), (1.4, .5, 1.7), 'sil2', .2); bx(h * .55 + kn * .45 + V(.9, 1.7 * s, 0), (1.5, .5, .45), 'team', .15)          # vat giap hong
    cp(hip + V(0, -1.2, .3), hip + V(0, 1.2, .3), 2.35, cl); f.M = rz(P.get('twist', 0)) @ ry(P.get('lean', 0)); f.o = hip
    cp((0, 0, 1.5), (0, 0, 1.6), 2.8, 'frm' if u != 'svspz' else 'web'); cp((0, 0, 3), (0, 0, 7.4), 2.6, cl, 3.1)
    if u == 'svspz':                                                     # ao giap day, day luu dan ngang nguc, co ao thep, ba lo nho
        bx((.1, 0, 5.8), (3.0, 3.1, 3.0), 'oli2', .9); bx((2.7, 0, 8.3), (.7, 1.7, .9), 'stl', .3); bx((3.1, 0, 3.6), (.6, 2.5, 1.1), 'oli3', .2)
        for y in (-2.2, -.75, .75, 2.2): cp((3.4, y, 5.4), (3.4, y, 6.4), .72, 'gre'); cp((3.5, y, 6.9), (3.5, y, 7.1), .42, 'gre2')
        bx((-3.4, 0, 5.8), (1.1, 2.4, 2.6), 'oli2', .5); bx((-4.5, 0, 6.6), (.35, 1.8, 1.3), 'team', .2); cp((-3.4, 2.4, 8.6), (-3.7, 2.7, 14.0), .32, 'frm')
    elif u == 'ebrsg':                                                   # giap nguc sang, binh phong xa mot ben, hop loc va dong ho sau lung
        bx((.4, 0, 6.0), (2.7, 2.8, 2.8), 'wht2', .8); bx((3.0, 0, 6.4), (.5, 1.8, 1.7), 'wht', .3); bx((3.1, 0, 3.4), (.5, 2.3, .9), 'msk', .2); bx((3.5, 0, 6.6), (.25, .45, 1.3), 'team', .1)
        bx((-3.5, 0, 6.0), (1.3, 2.7, 3.1), 'drm', .4); cp((-4.4, -2.5, 3.4), (-4.4, -2.5, 8.8), 1.35, 'grn2'); cp((-4.9, -2.6, 4.6), (-4.9, -2.6, 7.6), .95, 'grn'); cp((-4.4, -2.5, 9.0), (-4.4, -2.5, 9.6), 1.5, 'gm2', 1.1); cp((-4.4, -2.5, 2.8), (-4.4, -2.5, 3.2), 1.5, 'gm2')
        bx((-5.0, 1.0, 6.6), (.4, 1.3, 1.4), 'team', .2); cp((-3.6, 1.4, 9.4), (-3.6, 1.4, 10.2), .95, 'gm3')
        for y in (-2.1, 2.1): cp((-2.4, y, 9.0), (1.6, y * .8, 8.6), .55, 'hos')
    elif u == 'eusas':                                                   # ao giap toi, bo ba ong thuoc no do, tui dan, tui lung bet
        bx((.1, 0, 6.0), (2.6, 2.75, 2.8), 'nvy2', .8)
        for y in (-1.7, 1.7): cp((2.7, y, 5.8), (1.2, y * 1.12, 9.3), .5, 'web')
        for y in (.9, 1.7, 2.5): cp((3.2, y, 5.6), (3.2, y, 7.0), .42, 'c4r')
        for y in (-1.8, 0, 1.8): bx((3.1, y, 3.8), (.6, .75, 1.2), 'web', .2)
        bx((2.9, -1.2, 6.7), (.4, 1.0, .7), 'nvy3', .15); bx((-3.2, 0, 5.8), (1.1, 2.3, 2.5), 'blk2', .5); bx((-4.3, 0, 6.6), (.35, 1.7, 1.2), 'team', .2); bx((-3.3, 1.6, 9.0), (.4, .5, .7), 'frm', .1); cp((-3.3, 1.6, 9.4), (-3.4, 1.8, 12.6), .28, 'frm')
    else:                                                                # giap nguc thep, hai cum day phan luc, vo kiem cheo lung
        bx((.3, 0, 6.2), (2.7, 2.75, 2.7), 'sil2', .8); bx((3.0, 0, 7.0), (.4, 2.0, 1.2), 'sil', .3); bx((3.35, 0, 7.4), (.2, .7, .3), 'gls', .1)
        for h in (3.4, 4.7): bx((3.0, 0, h), (.45, 2.3, .45), 'nvy2', .15)
        bx((-3.0, 0, 6.2), (.9, 2.0, 2.4), 'gm', .4); bx((-3.9, 0, 6.2), (.35, 1.2, 1.4), 'team', .2)
        for y in (-3.3, 3.3):
            cp((-3.6, y, 5.4), (-3.2, y, 9.2), 1.45, 'jet', 1.6); cp((-3.2, y, 9.6), (-3.2, y, 9.9), 1.25, 'gm'); cp((-3.65, y, 4.7), (-3.7, y, 4.5), 1.2, 'gm'); cp((-3.4, y, 7.0), (-3.4, y, 7.5), 1.68, 'team')
            if P.get('jet'): cp((-3.8, y, 3.8), (-4.6, y, .6 - P['jet']), .95, 'gls', .3)
        if not P.get('blade'): cp((-3.9, -3.2, 2.2), (-3.9, 2.4, 10.2), .5, 'kat', .62); cp((-3.9, 2.7, 10.6), (-3.9, 2.9, 10.9), 1.0, 'sil2'); cp((-3.9, 3.1, 11.2), (-3.9, 4.8, 13.6), .55, 'hlt')
    # dau
    nk = f.at((0, 0, 9.4)); M0 = f.M; f.o = nk; f.M = rz(P.get('look', 0) + P.get('twist', 0)) @ ry(P.get('nod', 0) + P.get('lean', 0) * .4); cp((0, 0, -.2), (0, 0, 1.6), 1.45, cl)
    if u == 'svspz':                                                     # mu thep tron, tam che mat co khe kinh ho phach
        cp((-.1, 0, 3.4), (-.2, 0, 4.7), 2.75, 'stl2', 2.55); cp((-.3, 0, 5.4), (-.35, 0, 5.6), 2.1, 'stl', 1.8); bx((2.0, 0, 3.2), (.75, 1.95, 1.75), 'stl', .5); bx((2.65, 0, 3.8), (.3, 1.5, .5), 'vis', .12); bx((1.9, 0, 5.0), (.5, 1.9, .28), 'stl3', .15)
        for y in (-2.6, 2.6): cp((-.1, y, 3.2), (-.1, y * 1.06, 3.2), .95, 'frm')
        cp((-.2, 0, 2.5), (-.2, 0, 2.6), 2.7, 'team')
    elif u == 'ebrsg':
        cp((-.15, 0, 3.6), (-.25, 0, 4.7), 2.65, 'wht', 2.4); bx((1.8, 0, 4.7), (.9, 2.1, .3), 'wht2', .2)
        for a in np.linspace(-.9, 1.1, 7): cp((-.25 - 2.75 * np.sin(a), 0, 4.6 + 2.6 * np.cos(a)), (-.25 - 2.75 * np.sin(a), 0, 4.65 + 2.6 * np.cos(a)), .85, 'team')
        cp((.5, 0, 2.2), (.5, 0, 2.9), 2.05, 'msk'); bx((2.1, 0, 3.5), (.55, 1.75, .75), 'grn', .25); cp((2.0, 0, 1.6), (3.0, 0, 1.2), 1.0, 'msk', .85)
        for y in (-1.3, 1.3): cp((1.7, y, 1.5), (2.3, y * 1.6, 1.2), .75, 'gm2')
        cp((-1.6, -2.0, 2.0), (-3.6, -2.3, .2), .5, 'grn2')
    elif u == 'eusas':
        cp((-.15, 0, 3.8), (-.3, 0, 4.7), 2.6, 'blk2', 2.3); bx((-.3, 0, 6.6), (1.6, .8, .35), 'blk3', .2); bx((1.9, 0, 5.2), (.5, .7, .6), 'gm2', .15); cp((-.15, 0, 3.3), (-.15, 0, 3.4), 2.66, 'nvy3')
        cp((.45, 0, 2.2), (.45, 0, 2.9), 2.0, 'msk'); bx((2.1, 0, 3.3), (.55, 1.75, .72), 'gls', .25); cp((2.0, 0, 1.6), (2.9, 0, 1.3), .95, 'msk', .8)
        for y in (-1.2, 1.2): cp((1.7, y, 1.5), (2.2, y * 1.6, 1.2), .68, 'gm2')
        for y in (-2.5, 2.5): cp((0, y, 3.0), (0, y * 1.08, 3.0), .95, 'frm')
    else:                                                                # kabuto: mu sung cong, tam che gay, mat na
        cp((-.15, 0, 3.8), (-.3, 0, 4.7), 2.55, 'sil', 2.2); bx((1.7, 0, 4.7), (1.0, 2.1, .3), 'sil2', .2); cp((.45, 0, 2.0), (.45, 0, 2.9), 2.0, 'nvy2'); bx((2.1, 0, 3.4), (.5, 1.7, .62), 'gls', .22); bx((2.2, 0, 1.8), (.6, 1.1, .7), 'nvy3', .3)
        for h, r in ((3.0, 3.0), (1.9, 3.35)): cp((-1.0, 0, h), (-1.05, 0, h - .1), r, 'sil2'); cp((-1.05, 0, h - .55), (-1.05, 0, h - .6), r + .02, 'team' if h < 2 else 'nvy2')
        for s in (-1, 1): cp((1.6, .9 * s, 5.6), (1.8, 2.3 * s, 7.4), .62, 'sil3', .55); cp((1.8, 2.3 * s, 7.4), (1.5, 2.5 * s, 9.8), .55, 'sil3', .3)
        bx((1.9, 0, 5.7), (.45, .7, .6), 'team', .15)
    f.M, f.o = M0, hip
    W = P['wpn'](f, P) if P.get('wpn') else {}; hands = [P['hands'][i] if P['hands'][i] is not None else W[i] for i in (0, 1)]
    for i, s in ((0, 1), (1, -1)):
        sh = f.at((0, 3.6 * s, 8.3)); hd = np.asarray(hands[i], float); el, h2 = ik(sh, hd, 4.9, 4.9, V(-.25, .55 * s, -1)); q = lambda t: sh * (1 - t) + el * t; w = lambda t: el * (1 - t) + h2 * t; r = dict(raw=True); o = V(0, .4 * s, .3)
        cp(sh, el, 1.65, cl, 1.4, **r); cp(el, h2, 1.35, cl, 1.05, **r); cp(w(.84), h2 + unit(h2 - el) * .5, 1.15, 'glv', **r)
        if u == 'svspz': cp(sh + o + V(0, 0, .5), q(.42) + o, 2.2, 'stl', 1.95, **r); cp(q(.5) + o, q(.6) + o, 2.15, 'team', **r); cp(sh + o + V(0, .3 * s, 1.5), sh + o + V(0, .3 * s, 1.6), 1.7, 'team', **r); cp(w(.12), w(.7), 1.55, 'stl2', 1.3, **r)
        elif u == 'ebrsg': cp(sh + o + V(0, 0, .5), q(.5) + o, 2.3, 'team', 1.95, **r); cp(q(.86), q(1.), 1.6, 'wht2', 1.5, **r); cp(w(.45), w(.78), 1.45, 'gm2', 1.3, **r)
        elif u == 'eusas': cp(sh + o + V(0, 0, .4), q(.44) + o, 2.1, 'team', 1.8, **r); cp(w(.2), w(.7), 1.45, 'team', 1.25, **r); cp(q(.86), q(1.), 1.5, 'nvy3', 1.4, **r)
        else:                                                            # sode: ba lop thep, mep mau phe
            for a, m in ((-.05, 'sil'), (.2, 'team'), (.34, 'sil2'), (.56, 'team'), (.68, 'sil2')): cp(q(a) + o * 1.4 + V(0, 0, .3), q(a + .07) + o * 1.4, 2.1 if m != 'team' else 2.2, m, **r)
            cp(w(.15), w(.72), 1.5, 'sil', 1.25, **r); cp(w(.3), w(.5), 1.55, 'gls', 1.4, **r) if s > 0 else None
    if P.get('extra'): P['extra'](f)
    return f

U = lambda a: (lambda a: a * a * (3 - 2 * a))(float(np.clip(a, 0, 1))); mix = lambda x, y, a: tuple(V(*x) * (1 - a) + V(*y) * a)
G0, D0 = (4.6, -1.4, 5.2), (1, .30, -.26)
BR = [(3.4, 2.5, 0), (-3.6, -2.5, 0)]

def nade(c): return lambda f: (f.cap(V(*c) - V(0, 0, .4), V(*c) + V(0, 0, .4), 1.05, 'gre', raw=True), f.cap(V(*c) + V(0, 0, 1.2), V(*c) + V(0, 0, 1.5), .5, 'gre2', raw=True))
def second(u, k):
    """8 khung don phu; ra don o khung 4"""
    if u == 'svspz':                                                     # nem luu dan qua vai: tay phai vung ra sau roi hat toi, sung nam tay trai
        a = (.4, .8, 1, .75, 0, -.2, -.1, .3)[k]; b = V(-3.5, -6.0, 26.0) if a > .7 else V(1, -5, 21); fw = V(7.5, -3.0, 24.5); hd = V(3.2, -4.8, 15.5) * (1 - U(a)) + b * U(a) if k < 4 else (fw, V(8.0, -1.8, 19), V(6.5, -2.5, 16), V(4.0, -3.5, 15))[k - 4]
        W = gun(u, (3.0, 2.2, 3.4), (.75, .1, -.65)); wp = lambda f, P: {0: W(f, P)[1], 1: hd}
        return man(u, dict(hip=13.0, feet=BR if k > 3 else [(2.6, 2.6, 0), (-3.8, -2.4, 0)], lean=(-.04, -.12, -.18, 0, .22, .26, .18, .08)[k], twist=(-.15, -.3, -.42, -.1, .3, .34, .2, 0)[k], hands=N2, wpn=wp, extra=nade(hd + V(.4, 0, 1.2)) if k < 4 else None))
    if u == 'eusas':                                                     # quy goi, ap khoi thuoc no xuong truoc mat, lui tay
        e = U((.55, 1, 1, 1, 1, 1, .8, .4)[k]); r = (0, .3, .8, 1, 1, .5, .2, 0)[k]; hd = V(4.6 + 4.2 * r, .8, 14.5 - 4.6 * r); c = V(9.8, .6, 7.6)
        W = gun(u, (-2.2, -3.8, 5.0), (.2, .25, -.95)); wp = lambda f, P: (W(f, P), {0: hd, 1: hd + V(-.6, -2.2, .2)})[1]
        def ex(f): b = c if k >= 4 else hd + V(1.2, .2, .6); f.box(b, (.9, 1.5, 1.1), 'web', .2, raw=True); [f.cap(b + V(.6, y, -.8), b + V(.6, y, .8), .5, 'c4r', raw=True) for y in (-.8, .1, 1.0)]; k in (4, 6) and f.cap(b + V(.5, 0, 1.4), b + V(.5, 0, 1.6), .7, 'gls', raw=True)
        return man(u, dict(hip=13.5 - 4.6 * e, hx=-1.0 * e, feet=[mix((2.7, 3.1, 0), (3.8, 2.8, 0), e), mix((-2.9, -2.9, 0), (-6.0, -2.2, .4), e)], toe=[(1, .1, 0), (1 - .5 * e, 0, -e)], lean=.12 + .32 * e, nod=.2 * e, hands=N2, wpn=wp, extra=ex if k < 7 else None))
    # Samurai: rut kiem chem cheo tu vai phai xuong hong trai, buoc dan toi
    p = [(1.5, -4.6, 21.5), (-.5, -4.6, 24.0), (-1.0, -4.0, 24.8), (4.5, -2.6, 22.5), (8.0, .4, 16.0), (7.2, 3.2, 12.4), (5.6, 2.2, 13.4), (3.2, -2.0, 16.0)][k]
    d = [(-.3, -.35, .9), (-.8, -.35, .5), (-.95, -.3, .15), (.35, -.25, .95), (.95, .15, .1), (.45, .75, -.45), (.4, .8, -.1), (-.1, .2, .95)][k]; W = gun(u, (-2.6, 3.4, 4.6), (.15, -.2, -.95))
    wp = lambda f, P: (W(f, P), {1: V(*p), 0: V(*p) - unit(V(*d)) * 1.9 + V(0, .5, 0)})[1]
    return man(u, dict(hip=(13.2, 13.4, 13.4, 13.0, 12.2, 11.9, 12.2, 13.0)[k], hx=(0, -.4, -.6, .6, 1.6, 1.8, 1.0, .2)[k], feet=[(2.4 + 2.2 * (3 <= k <= 6), 2.6, 0), (-3.4 - 1.2 * (3 <= k <= 6), -2.6, 0)], lean=(0, -.08, -.12, .12, .30, .32, .2, .06)[k], twist=(-.2, -.4, -.5, -.1, .35, .5, .35, 0)[k], hands=N2, wpn=wp, blade=1, extra=lambda f: katana(f, V(*p), d)))

def water(u, k, lean, **q): return man(u, dict(dict(hip=q.pop('hip', -4.6), hx=q.pop('hx', 0), feet=[(-3, 2, -20), (-4, -2, -20)], lean=lean, hands=N2, wet=1), **q))
def die_prep(u):
    M.soldier = lambda _, P: man(u, P); M.READY = gun(u, G0, D0); M.gun_at = lambda _, f, p, d: GUN[u](f, V(*p) + V(0, 0, .6), tuple(d)) and None

def compose(u, i):
    die_prep(u); S, _ = seq(u); n, (a, L) = next((n, r) for n, r in S.items() if r[0] <= i < r[0] + r[1]); k = i - a; w = 2 * np.pi / 6; REST = gun(u, G0, D0)
    st = lambda **q: man(u, dict(dict(hip=13.5, feet=M.WIDE, lean=.08, hands=N2, wpn=REST), **q)); jet = u == 'pasam'
    if n in ('ready', 'drop'): return st(), k if n == 'ready' else 4
    if n == 'walk': j = k % 6; return man(u, dict(gait(j, .95 if u != 'svspz' else .9, lean=M.LEAN if u != 'svspz' else .3), hands=N2, wpn=gun(u, (5.9, -1.0, 4.9), (1, .32, -.20)), jet=1.2 + .8 * (j % 2) if jet else 0)), k // 6
    if n == 'fire':
        j = k % 6; z = 9.4 if u != 'ebrsg' else 7.4; r = (0, 0, 1, .7, .3, 0)[j] * (1. if u != 'ebrsg' else 1.8); e = .5 if j == 0 or (j == 5 and u == 'ebrsg') else 1.; W = gun(u, mix(G0, (5.0 - .8 * r, -1.8, z + .25 * r), e), mix(D0, (1, .06, .10 * r), e))
        return man(u, dict(hip=13.1, feet=BR, lean=.10 - .09 * r, hands=N2, wpn=W, flash=j == 2)), k // 6
    if n == 'idle1': return st(look=.8 * np.sin(2 * np.pi * k / 14), nod=.08 * np.sin(np.pi * k / 13)), 4
    if n == 'idle2':
        e = U(min(k, 13 - k) / 4)
        if u == 'svspz': return st(hands=[None, V(3.4, .4, 21.5) * e + V(2.6, -3.6, 15.5) * (1 - e)], wpn=gun(u, mix(G0, (3.4, 1.4, 4.4), e), mix(D0, (.5, .1, -.85), e)), nod=.30 * e, extra=nade((4.4, .6, 22.4 + .3 * (k % 2))) if e > .8 else None), 4          # xem luu dan
        if u == 'pasam':                                                 # rut kiem dung doc truoc mat roi tra vao vo
            p, d = V(4.8, -.6, 17.5 + 2 * e), (.05, .02, 1); W = gun(u, (-2.6, 3.4, 4.6), (.15, -.2, -.95))
            if e > .55: return st(blade=1, wpn=lambda f, P: (W(f, P), {1: p, 0: p - V(0, -.5, 1.9)})[1], extra=lambda f: katana(f, p, d), nod=.1 * e), 4
            return st(hands=[None, V(-1.5, -3.6, 24) * e + V(3, -3, 16) * (1 - e)]), 4
        return st(wpn=gun(u, mix(G0, (4.0, -1.8, 5.8), e), mix(D0, (1, .42, .22), e)), hands=[V(5.0, .2 + .7 * np.sin(k * 1.4), 18.6) if e > .8 else None, None], nod=.24 * e), 4                                  # thay bang dan
    if n == 'cheer': h = np.sin(np.pi * k / 7); return st(hands=[V(1, 5, 19 + 11 * h) if h > .3 else None, None], nod=-.12 * h, wpn=gun(u, (2.4 + 2 * (1 - h), -1.5 - 1.9 * h, 5 + 8.0 * h), (1 - .7 * h, .28 * (1 - h), -.26 + 1.3 * h))), 4
    if n in ('die1', 'die2'): return M.death('usrngr', k, n == 'die2')
    if n == 'second': return second(u, k % 8), k // 8
    UP = lambda z=6.6: gun(u, (4.4, -1.4, z), (1, .3, .10))
    if n == 'tread': j = k % 6; return water(u, j, .10, hip=-4.6 + .5 * np.sin(w * j), wpn=UP()), k // 6
    if n == 'swim':
        j = k % 6; A = [w * j, w * j + np.pi]; hd = [V(3.6 + 6.6 * np.cos(q), 4.6 * s, .6 + 5.4 * max(0., np.sin(q)) - 3.0 * max(0., -np.sin(q))) for q, s in zip(A, (1, -1))]
        def slung(f, P): GUN[u](f, f.at((-4.2, -.2, 6.0)), tuple(f.M @ V(.25, .5, .85))); return {}
        return water(u, j, 1.0, hip=-4.4, hx=-4.4, hands=hd, nod=-.8, wpn=slung), k // 6
    if n == 'wfire': j = k % 6; r = (0, 0, 1, .7, .3, 0)[j]; return water(u, j, .12 - .08 * r, wpn=gun(u, (4.8 - .8 * r, -1.6, 9.0 + .25 * r), (1, .06, .1 * r)), flash=j == 2), k // 6
    if n == 'widle1': return water(u, k, .10, hip=-4.6 + .5 * np.sin(np.pi * k / 3.5), look=.8 * np.sin(2 * np.pi * k / 14), wpn=UP()), 4
    if n == 'widle2': return water(u, k, .10, hip=-4.6 + .5 * np.sin(np.pi * k / 3.5), hands=[V(1.8, 2.6, 10.5), None] if 3 <= k <= 10 else N2, nod=.2 * np.sin(np.pi * k / 13), wpn=UP()), 4
    s = k / 19; q = -1 if n == 'wdie1' else 1; W = gun(u, (4.2 + 2 * s, -1.4 - 3 * s, 6.2 - 3 * s), (1, .4 - s, .1 - s)) if s < .4 else None
    return water(u, k, .1 + q * .9 * min(1, s * 2.2), hip=-4.6 - 13 * max(0, s - .25)**1.2, hands=N2 if W else [V(3 - 3 * q * s, 5 + 3 * s, 4 - 10 * s), V(3, -5 - 3 * s, 3 - 10 * s)], wpn=W, nod=-.4 * q * s), 4

SDF = Y.SDF
def job(a):
    u, i = a; S, _ = seq(u); n, (b, L) = next((n, r) for n, r in S.items() if r[0] <= i < r[0] + r[1]); wet = n in ('tread', 'swim', 'wfire', 'widle1', 'widle2', 'wdie1', 'wdie2'); k = i - b if n in ('die1', 'die2') else 0
    M.sdf = SDF; f, d = compose(u, i); M.sdf = Y.dry if wet else SDF
    try: q, _ = T.render_fig(f, d, 33 if wet else 32, max(0, k - 16) * 4)
    except ValueError: q = np.zeros((64, 64), np.uint8)
    if wet:
        q = Y.foam(q, i); k = i - b
        if n[:4] == 'wdie' and k > 15: q[M.B4[np.mgrid[:64, :64][0] % 4, np.mgrid[:64, :64][1] % 4] < (k - 15) * 4] = 0
    elif n == 'drop': q[q == 12] = 0
    return q

def draft(u):
    S, n = seq(u); o = [*range(8), *range(26, 32), *(S['fire'][0] + 6 * d + 2 for d in range(8)), S['idle2'][0] + 6, S['cheer'][0] + 3, S['die1'][0] + 8, S['die2'][0] + 6, S['die1'][0] + 15]
    if 'second' in S: a = S['second'][0]; o += [a + 16 + k for k in range(8)] + [a + 40 + k for k in range(8)]
    if 'swim' in S: o += [S['tread'][0] + 6 * d for d in (0, 3, 5)] + [S['swim'][0] + 18 + k for k in range(6)] + [S['wfire'][0] + 32, S['wdie1'][0] + 9]
    return o
if __name__ == '__main__':
    if sys.argv[1] == 'seq':
        for u in UN: print(u, seq(u))
        sys.exit()
    M.setup(sys.argv[1]); M.MAT.update(MAT); M.OK = np.append(M.OK, (2, 9, 15, 237, 238)); T.VAI.update(VAI); nh = 'draft' in sys.argv
    for u in [a for a in sys.argv[3:] if a in UN] or UN:
        n = seq(u)[1]; L = draft(u) if nh else range(n)
        with Pool() as p: R = dict(zip(L, p.map(job, [(u, i) for i in L], 4)))
        F = [R.get(i, R[0]) for i in range(n)]; M.write_shp(f'{sys.argv[2]}/{u}.shp', F + [b * 0 for b in F]); print(u, 2 * len(F))
        if nh: np.save(f'{sys.argv[2]}/{u}.npy', np.stack([R[i] for i in L]))
