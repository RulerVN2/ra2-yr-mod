"""Cameo bo binh tu dung hoan toan bang khoi 3D (khong dung tranh). Chay: python3 tools/make_sculpt_cameo.py <thu_muc_ra> <ranger|hunter|mortar|peace> [anh_lon.png]"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from make_hero_cameo import background, finish
from sculpt import *

BLUE = (46, 86, 184); STEEL = flat((58, 61, 66), .55, 26, var=.06); GUN = flat((44, 47, 53), .6, 30); GLOVE = flat((52, 54, 58), .12, 10, var=.12, f=30); STRAP = flat((66, 70, 78), .06, 8); DARK = flat((16, 17, 20), .2, 20); BRASS = flat((214, 160, 50), .5, 24); TEAM = flat(BLUE, .18, 14, var=.06)
def camo(a=(112, 120, 138), b=(78, 86, 106), c=(146, 152, 166), f=9, seed=3):
    a, b, c = V(*a), V(*b), V(*c)
    def m(p, n):
        u, v = noise3(p, f, seed), noise3(p, f * 1.15, seed + 9); o = np.repeat(a[None], len(p), 0); o[u > .16] = b; o[(v > .24) & (u < .1)] = c; return o * (1 + .07 * noise3(p, 46, 5))[:, None], .05, 8, 0, 0
    return m
UNI = camo(); VEST = flat((74, 80, 94), .07, 9, var=.10, f=26)

def skin(tone=(206, 150, 116), stub=.12):
    t = V(*tone)
    def m(p, n):
        c = np.repeat(t[None], len(p), 0); x, y, z = p.T; ax = abs(x); fr = z > .12
        def mix(w, k): nonlocal c; c = c * (1 - w[:, None]) + V(*k) * w[:, None]
        g = lambda u, s: np.exp(-(u / s)**2)
        mix(np.clip(1 - (y - .30) / .16, 0, 1) * stub * (y > .2) * 1.6, t * .45); mix(g(ax - .15, .07) * g(y - .50, .05) * fr * .28, (214, 104, 84))
        mix(g(ax - .115, .085) * g(y - .615, .05) * fr * .55, t * .38)                                       # hoc mat
        mix((((ax - .115) / .052)**2 + ((y - .600) / .021)**2 < 1) * fr * 1., (222, 220, 214)); mix((np.hypot(ax - .115, y - .601) < .024) * fr * 1., (30, 34, 44)); mix((abs(y - .626 + .10 * (ax - .115)**2) < .010) * (abs(ax - .115) < .062) * fr * 1., t * .22)
        mix((abs(y - .672 - .10 * (ax - .10)) < .017) * (ax > .04) * (ax < .185) * fr * .92, t * .22)                 # long may
        mix((abs(y - .386) < .010) * (ax < .085) * fr * .9, t * .28); mix((abs(y - .386) < .032) * (ax < .075) * fr * .35, (170, 78, 70)); mix((np.hypot(ax - .028, y - .478) < .014) * fr * .8, t * .3)
        mix((abs(z - .10 + (y - .5) * .25) < .024) * (y < .60) * 1., (48, 50, 56)); mix((abs(y - .262) < .03) * (ax < .1) * (z > .1) * 1., (48, 50, 56)); return c, .10, 14, 0, 1.
    return m

def head(s, R, c, tone, hel, gog=True, stub=.12):
    kw = dict(R=R, c=c)
    s.add(skin(tone, stub), ell((0, .62, 0), (.285, .35, .34)), ell((0, .42, .065), (.215, .20, .245)), ell((0, .315, .175), (.10, .065, .09)), cap((0, .64, .305), (0, .505, .352), .026, .042), ell((0, .668, .275), (.19, .035, .06)), ell((.15, .53, .20), (.085, .07, .09)), ell((-.15, .53, .20), (.085, .07, .09)), ell((0, .386, .29), (.085, .035, .04)), k=.05, **kw)
    s.add(skin(tone, 0), ell((.28, .55, -.01), (.03, .07, .05)), ell((-.28, .55, -.01), (.03, .07, .05)), **kw)
    brim = lambda p: (.47 + .245 * np.clip((p[:, 2] - .02) / .22, 0, 1)**1.0) - p[:, 1]
    s.add(hel, cut(ell((0, .72, -.03), (.385, .375, .435)), brim), **kw)
    if gog:
        g = rot(0, -24); s.add(STRAP, cut(ell((0, .72, -.03), (.396, .386, .446)), lambda p: abs(p[:, 1] - .855 + .10 * (p[:, 2] + .1)) - .036), **kw)
        s.add(DARK, box((0, .865, .345), (.215, .078, .05), .04, g), **kw); s.add(flat((70, 104, 150), 1.1, 40), box((0, .872, .372), (.188, .054, .042), .035, g), **kw)

def molle(p, n):
    b, *r = VEST(p, n); q = (p[:, 1] * 9.5) % 1; b[(q < .42) & (abs(p[:, 0]) < .34) & (p[:, 2] > .2)] *= .74; b[(abs((p[:, 0] * 8) % 1 - .5) > .45) & (p[:, 2] > .2)] *= .82; return b, *r
SAND = flat((150, 134, 104), .08, 9, var=.12, f=26)
def torso(s, uni=UNI, vest=molle, R=None, c=(0, 0, 0), pouch=SAND):
    kw = dict(R=R, c=c)
    s.add(uni, cap((-.55, -.06, -.06), (.55, -.06, -.06), .215), cap((-.3, .06, -.06), (.3, .06, -.06), .16), ell((0, -.62, -.02), (.62, .74, .32)), k=.14, bump=.016, **kw)
    s.add(uni, *[cap((.205 * np.cos(q), .175 - .05 * np.sin(q), .20 * np.sin(q) - .02), (.205 * np.cos(q + .5), .175 - .05 * np.sin(q + .5), .20 * np.sin(q + .5) - .02), .062) for q in np.arange(0, 6.3, .5)], k=.03, bump=.012, **kw)
    s.add(vest, box((0, -.62, .07), (.42, .50, .29), .10), **kw); s.add(STRAP, *[box((q, -.06, .06), (.075, .22, .235), .04) for q in (-.29, .29)], **kw)
    s.add(pouch, *[box((q, -.44, .375), (.092, .105, .055), .03) for q in (-.27, -.05)], bump=.006, bf=20, **kw); s.add(STRAP, *[box((q, -.375, .425), (.03, .05, .015), .008) for q in (-.27, -.05)], **kw); s.add(GUN, box((.29, -.12, .30), (.042, .10, .035), .015), cap((.32, -.05, .30), (.33, .14, .27), .012), **kw)
def arm(s, a, e, h, uni=UNI, patch=None, r=.18, bare=None):
    a, e, h = V(*a), V(*e), V(*h); u = N(e - a); f = N(h - e); s.add(uni, cap(a, e, r + .03, r - .02), *([cap(e, e + f * .10, r - .02, r - .03)] if bare else [cap(e, h, r - .02, .10)]), k=.05, bump=.016)
    if bare: s.add(flat(bare, .12, 14, warm=1., var=.05), cap(e, e + (h - e) * .45, .115, .118), cap(e + (h - e) * .45, h, .118, .075), k=.05); s.add(uni, cyl(e + f * .06, e + f * .15, r - .008, .035), bump=.01)
    if patch: p = a + u * .17; s.add(TEAM, cyl(p - u * .085, p + u * .085, r + .040, .02), bump=.008)
def hand(s, c, axis, back, mat=GLOVE):
    """ban tay nam quanh truc axis; back: huong mu ban tay"""
    a, b = N(V(*axis)), N(V(*back)); t = np.cross(a, b); c = V(*c); P = [box(c + b * .055, (.095, .055, .085), .04, np.stack([a, b, t], 1))]
    for i in range(4): o = c + a * (.075 - .05 * i); P += [cap(o + b * .06 + t * .07, o - b * .015 + t * .10, .029), cap(o - b * .015 + t * .10, o - b * .075 + t * .045, .026)]
    P.append(cap(c + a * .085 - t * .06 + b * .05, c + a * .11 - t * .05 - b * .06, .030)); s.add(mat, *P, k=.012)

def rifle(s, o, d, up=(0, 1, 0)):
    K = dict(R=aim(d, up), c=o)
    s.add(GUN, box((-.10, 0, 0), (.21, .058, .04), .015), box((-.17, .095, 0), (.10, .016, .02), .008), box((-.25, .065, 0), (.016, .04, .018), .006), box((-.08, .065, 0), (.016, .04, .018), .006), box((-.13, -.15, 0), (.032, .085, .028), .012, rot(0, 0, 18)), **K)
    s.add(GUN, box((-.02, -.18, 0), (.045, .13, .025), .012, rot(0, 0, -10)), **K); s.add(GUN, box((-.50, -.02, 0), (.17, .062, .036), .025), cap((-.36, .01, 0), (-.3, .01, 0), .036), **K)
    s.add(flat((58, 62, 70), .3, 18), cyl((.10, .005, 0), (.46, .005, 0), .062, .02), **K); s.add(DARK, *[cyl((q, .005, 0), (q + .014, .005, 0), .065, .003) for q in np.arange(.14, .45, .055)], **K)
    s.add(STEEL, cyl((.44, .01, 0), (.80, .01, 0), .021), cyl((.76, .01, 0), (.90, .01, 0), .032), box((.52, .075, 0), (.014, .062, .012), .005), **K)

def ranger():
    s = Scene(); tone = (222, 170, 138); head(s, rot(12, 2), (0, .02, .02), tone, camo(seed=8)); torso(s)
    o, d = V(.13, -.17, .62), V(1.0, .92, .06); arm(s, (-.66, -.14, -.04), (-.92, -.74, .10), (-.24, -.45, .56), patch=1, bare=tone); arm(s, (.66, -.14, -.04), (.98, -.62, .20), (.40, -.04, .62), bare=tone); rifle(s, o, d); u = N(d)
    hand(s, o - u * .16 + V(0, -.10, .03), (.6, .8, 0), (-.5, -.2, 1)); hand(s, o + u * .27 + V(.01, -.03, .02), u, (.35, -.75, .6)); return s, dict(hz=27, ground=(112, 134, 74), seed=5), dict(sun=(-.6, .75, .8), width=2.12, cx=.03, cy=.27)

def hunter():
    s = Scene(); c = (-.26, .0, 0); tone = (150, 98, 70); head(s, rot(22, 0), c, tone, camo((92, 98, 118), (66, 72, 92), (122, 128, 146), seed=4), stub=.2); torso(s, c=c, R=rot(10))
    a, b = V(.10, .22, -1.2), V(.66, .40, .92); u = N(b - a); T = flat((104, 114, 80), .22, 16, var=.10, f=14)
    s.add(T, cyl(a, b, .200, .02, hole=.150)); s.add(DARK, cyl(a, b - u * .16, .17)); s.add(T, cyl(b - u * .10, b + u * .02, .250, .03, hole=.162)); s.add(BRASS, cyl(b - u * .28, b - u * .20, .210, .008, hole=.15)); s.add(TEAM, cyl(b - u * .62, b - u * .42, .208, .008, hole=.15))
    q = b - u * .50 + V(-.04, .28, 0); s.add(GUN, box(q, (.066, .080, .14), .02, rot(16, -5)), box(q - V(0, .09, 0), (.03, .06, .06), .01)); s.add(flat((90, 190, 235), 1., 30, em=.5), cyl(q + V(.03, .01, .13), q + V(.035, .01, .15), .045))
    kw = dict(R=rot(10, 0, 14), c=(-.93, -.10, .05)); PL = flat((86, 94, 116), .3, 16, var=.07)
    s.add(PL, cut(ell((0, 0, 0), (.27, .27, .30)), lambda p: -.17 - p[:, 1]), **kw); s.add(TEAM, cut(ell((0, 0, 0), (.282, .282, .312)), lambda p: abs(p[:, 1] - .02) - .062), **kw); s.add(STEEL, cut(ell((0, 0, 0), (.285, .285, .315)), lambda p: abs(p[:, 1] + .155) - .02), **kw)
    g = b - u * .46 - V(0, .19, 0); arm(s, (-.92, -.16, -.04), (-1.05, -.78, .16), (-.45, -.9, .45)); arm(s, (.36, -.14, .0), (.90, -.44, .30), g + V(.05, -.10, 0), bare=tone); s.add(GUN, box(g, (.035, .10, .05), .015)); hand(s, g + V(.0, -.02, .02), (0, 1, .1), (.8, -.1, .8))
    return s, dict(hz=28, ground=(134, 128, 84), seed=17, fire=(8, 25)), dict(sun=(-.7, .8, .7), width=2.24, cx=-.02, cy=.25)

def mortar():
    s = Scene(); tone = (218, 164, 130); c = (-.36, .0, -.05); head(s, rot(58, 6), c, tone, camo(seed=21), gog=False, stub=.16); torso(s, R=rot(40), c=c)
    b, a = V(.70, .10, .24), V(.44, -1.5, .1); u = N(b - a); s.add(STEEL, cyl(a, b, .155, .02, hole=.112)); s.add(DARK, cyl(a, b - u * .08, .13)); s.add(flat((78, 82, 90), .5, 22), cyl(b - u * .10, b, .182, .02, hole=.115), cyl(b - u * .52, b - u * .44, .178, .015, hole=.11)); s.add(TEAM, cyl(b - u * .34, b - u * .22, .162, .01, hole=.11))
    s.add(GUN, cap(b - u * .5 + V(.1, 0, 0), (1.15, -1.5, .5), .035), cap(b - u * .5, (.95, -1.5, -.4), .035))
    k = b + u * .36; SH = flat((150, 156, 96), .4, 20); s.add(SH, ell(k, (.118, .19, .118)), cap(k, k - u * .2, .06, .035), k=.03, ); s.add(BRASS, cyl(k + u * .02, k + u * .055, .122, .01)); s.add(STEEL, cap(k + u * .14, k + u * .215, .04, .018)); s.add(STEEL, *[box(k - u * .235, (.075, .05, .008), .003, rot(q)) for q in (0, 60, 120)])
    h = k + V(.0, .19, .02); arm(s, (-.04, -.18, .34), (.22, .02, .74), h + V(-.09, -.02, .10), patch=1, r=.17, bare=tone); hand(s, h + V(-.01, -.02, .02), u, (-.55, .2, .9)); arm(s, (-.76, -.16, -.2), (-.66, -.80, .30), (.22, -.80, .46), patch=1); hand(s, (.34, -.80, .32), u, (-.6, 0, .9))
    return s, dict(hz=27, ground=(176, 146, 104), seed=33), dict(sun=(-.35, .8, .85), width=2.2, cx=.0, cy=.24)

def peace():
    s = Scene(); R, c = rot(18), (-.12, .0, .02); W = flat((160, 167, 180), .35, 22, var=.04); P = flat((84, 92, 110), .38, 18, var=.05); kw = dict(R=R, c=c)
    def shell(p, n): b, *r = W(p, n); st = (abs(p[:, 0]) < .075) & (p[:, 1] > .74); b[st] = V(*BLUE) * 1.05; b[(abs(abs(p[:, 0]) - .09) < .010) & (p[:, 1] > .74)] = 50; return b, *r
    s.add(shell, ell((0, .63, -.02), (.315, .38, .38)), ell((0, .42, .06), (.215, .25, .27)), k=.07, **kw); s.add(P, *[cyl((q * .25, .54, -.03), (q * .36, .54, -.03), .125, .03) for q in (-1, 1)], **kw); s.add(TEAM, *[cyl((q * .35, .54, -.03), (q * .375, .54, -.03), .07, .01) for q in (-1, 1)], **kw)
    vis = lambda p: np.maximum(abs(p[:, 1] - .605 - .03 * np.clip(abs(p[:, 0]) * 3, 0, 1)) - .080, .02 - p[:, 2])
    s.add(DARK, cut(ell((0, .61, .01), (.318, .38, .386)), lambda p: vis(p) - .025), **kw)
    def amber(p, n): t = np.clip((p[:, 1] - .50) / .2, 0, 1)[:, None]; return V(150, 56, 10) * (1 - t) + V(255, 178, 52) * t, 1.3, 50, .25, 0
    s.add(amber, cut(ell((0, .61, .015), (.326, .385, .400)), vis), **kw)
    s.add(P, box((0, .385, .27), (.13, .10, .10), .05), **kw); s.add(DARK, *[box((0, .345 + .034 * i, .372), (.07, .009, .012), .004) for i in range(3)], **kw); s.add(STEEL, *[cyl((q * .13, .36, .27), (q * .19, .35, .33), .055, .015) for q in (-1, 1)], **kw)
    B = flat((54, 60, 80), .08, 9, var=.08, f=24); s.add(B, cap((-.55, -.08, -.06), (.55, -.08, -.06), .22), ell((0, -.62, -.02), (.62, .74, .34)), cap((-.1, .02, -.05), (-.12, .22, -.03), .23), k=.12, bump=.014)
    for q in (-1, 1): s.add(P, box((q * .22, -.30, .30), (.225, .24, .09), .05, rot(q * 16, -10))); s.add(TEAM, box((q * .24, -.15, .385), (.12, .024, .03), .01, rot(q * 16, -10)))
    s.add(P, box((0, -.80, .27), (.30, .16, .09), .05, rot(0, 8))); s.add(STEEL, cap((-.28, .07, .10), (.24, .07, .10), .07)); s.add(P, box((0, .04, .28), (.10, .07, .06), .03))
    def pad(p, n): b = np.repeat(V(*BLUE)[None] * .80, len(p), 0); v = p[:, 1] + abs(p[:, 0]) * .75; f = (p[:, 2] > .1) & (abs(p[:, 0]) < .14); b[f & (abs(v - .02) < .022)] = 236; b[f & (abs(v + .06) < .022)] = 236; b[p[:, 1] < -.115] = (110, 118, 134); return b, .35, 18, 0, 0
    for q in (-1, 1): s.add(pad, cut(ell((0, 0, 0), (.27, .26, .29)), lambda p: -.155 - p[:, 1]), R=rot(q * 24, 0, -q * 10), c=(q * .80, -.10, .04))
    o, d = V(.06, -.20, .68), N(V(1., .30, .10)); K = dict(R=aim(d), c=o); arm(s, (-.80, -.2, 0), (-.98, -.70, .20), (-.38, -.42, .64), B); arm(s, (.80, -.2, 0), (1.06, -.70, .3), (.54, -.20, .68), B)
    for a, b in (((-.98, -.70, .20), (-.42, -.43, .62)), ((1.06, -.70, .3), (.60, -.23, .66))): a, b = V(*a), V(*b); s.add(P, cap(a + (b - a) * .25, a + (b - a) * .85, .185, .135))
    s.add(GUN, box((-.12, 0, 0), (.20, .07, .048), .02), cyl((.05, .035, 0), (1.05, .035, 0), .042, .01), cyl((.05, -.045, 0), (.92, -.045, 0), .036, .01), box((-.44, -.06, 0), (.17, .07, .04), .03, rot(0, 0, 12)), **K); s.add(DARK, cyl((1.03, .035, 0), (1.06, .035, 0), .028), **K)
    s.add(flat((92, 70, 52), .25, 14), cyl((.34, -.045, 0), (.66, -.045, 0), .068, .02), **K); s.add(flat((204, 40, 34), .3, 18), *[cyl((-.20 + .055 * i, -.03, .055), (-.20 + .055 * i, .045, .055), .022) for i in range(4)], **K); s.add(BRASS, *[cyl((-.20 + .055 * i, -.055, .055), (-.20 + .055 * i, -.028, .055), .023) for i in range(4)], **K)
    hand(s, o - d * .32 + V(0, -.08, .02), d, (-.3, -.4, 1), P); hand(s, o + d * .50 + V(0, -.05, .02), d, (.2, -.7, .8), P)
    return s, dict(hz=30, ground=(118, 104, 92), seed=44, dusk=1, fire=(52, 20)), dict(sun=(-.45, .75, .85), key=(1.28, 1.12, .92), width=2.26, cx=.02, cy=.25)

UNITS = dict(ranger=(ranger, 'RANGER', 'usrng'), hunter=(hunter, 'TANK HUNTER', 'usthn'), mortar=(mortar, 'MORTARMAN', 'usmtr'), peace=(peace, 'PEACETROOPER', 'usptr'))
if __name__ == '__main__':
    o, u = sys.argv[1:3]; fn, name, pcx = UNITS[u]; s, b, kw = fn(); dusk = b.pop('dusk', 0); fire = b.pop('fire', 0); bg = background(b['hz'] * 8, b['ground'], b['seed'], .44)
    bg = np.array(Image.fromarray(bg.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), float)
    if dusk: g = (bg @ [.3, .59, .11])[..., None]; y = np.mgrid[0:384, 0:480][0][..., None] / 384; bg = g * V(.72, .66, .66) * (1 - y) + g * V(1.12, .82, .56) * y
    y, x = np.mgrid[0:384, 0:480] / 8.
    if fire:                                                                            # dam chay xa va cot khoi, lam nen co chieu sau
        fx, fy = fire; n = np.array(Image.fromarray((np.random.default_rng(3).random((14, 17)) * 255).astype(np.uint8)).resize((480, 384), Image.BICUBIC), float) / 255
        sm = np.exp(-.5 * ((x - fx - (fy - y) * .25) / (2.2 + np.clip(fy - y, 0, 40) * .22))**2) * (y < fy + 1) * np.clip(.35 + n, 0, 1); bg = bg * (1 - .72 * sm[..., None]) + V(58, 56, 62) * .72 * sm[..., None]
        fl = np.exp(-.5 * (((x - fx) / 3.4)**2 + ((y - fy) / 2.6)**2)); bg = bg + fl[..., None] * V(255, 140, 40) * .95
    im = shoot(s, bg, **kw)
    if len(sys.argv) > 3: Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(sys.argv[3])
    for e in (0, 1): finish(im, name, f"{o}/{pcx}{'el' if e else 'ic'}.pcx", e)
