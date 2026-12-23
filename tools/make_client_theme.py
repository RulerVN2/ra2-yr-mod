"""Ve bo giao dien cua client kieu Mental Omega (chay tren CnCNet client): nen, nut, khung, o tick, thanh cuon, bieu tuong phe, con tro, tieng bam.
Tat ca la hinh tu ve; nen lay tu tranh linh cua mod (tools/cameo_src). Chay: python3 tools/make_client_theme.py launcher/Resources
"""
import math, os, struct, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); W, H = 1366, 768; K = 4                       # K: ve to roi thu nho cho muot
THEMES = {'Soviet': ('volt', (214, 44, 34), (255, 120, 60)), 'Allied': ('tanya', (44, 116, 214), (90, 200, 255)), 'EasternBloc': ('liquidator', (96, 168, 44), (180, 240, 90))}
FONT = os.path.join(HERE, '..', 'launcher', 'Resources', 'ChakraPetch-Bold.ttf')
fnt = lambda n: ImageFont.truetype(FONT, n)
arr = lambda m: np.array(m, float)
img = lambda a: Image.fromarray(a.clip(0, 255).astype(np.uint8))

def noise(w, h, seed, amp):
    r = np.random.default_rng(seed); return sum(np.array(Image.fromarray(r.random((max(2, h // s), max(2, w // s))).astype(np.float32)).resize((w, h), Image.BICUBIC)) * a for s, a in ((1, .5), (3, .3), (9, .2))) * amp - amp / 2

def scene(name):
    """nen: tranh linh phong to, hai ben keo dai bang chinh troi cua tranh"""
    src = Image.open(os.path.join(HERE, 'cameo_src', name + '.jpg')).convert('RGB'); h = 860; m = src.resize((round(src.width * h / src.height), h), Image.LANCZOS); a = arr(m)
    x0, y0 = {'volt': (-30, -34), 'tanya': (-20, -16), 'liquidator': (-10, -30)}[name]; bg = arr(src.resize((W + 200, round((W + 200) * src.height / src.width)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(34)))[120:120 + H, 200:200 + W]
    c = bg.copy(); w = a.shape[1]; s = lambda v: np.clip(v, 0, 1)**2 * (3 - 2 * np.clip(v, 0, 1)); q = s((w - 1 - np.arange(w)) / 260)[None, :, None]; X = slice(-x0, w); Y = slice(-y0, -y0 + H); n = w + x0; c[:, :n] = c[:, :n] * (1 - q[:, X]) + a[Y, X] * q[:, X]; return c

def shade(c):
    y, x = np.mgrid[0:H, 0:W] / np.array((H, W)).reshape(2, 1, 1); v = 1 - .55 * np.clip(np.hypot((x - .36) * 1.15, (y - .46) * 1.3) - .42, 0, 1) / .5; return c * np.clip(v, .3, 1)[..., None]

def text(d, xy, t, n, fill, anchor='la', gap=0):
    if not gap: d.text(xy, t, font=fnt(n), fill=fill, anchor=anchor); return
    x, y = xy
    for ch in t: d.text((x, y), ch, font=fnt(n), fill=fill, anchor=anchor); x += fnt(n).getlength(ch) + gap

def plate(w, h, ac, on=False, cut=0, dim=False, bar=3):
    """tam thep: vien den, mep sang, long toi chuyen sac, vach mau ben trai; cut = goc vat"""
    k = K; b = np.linspace(0, 1, h * k)[:, None, None]; top, bot = (np.array(ac) * .62 + 14, np.array(ac) * .20 + 8) if on else (np.array((50, 56, 66.)), np.array((24, 27, 33.)))
    if dim: top, bot = top * .6, bot * .7
    a = np.broadcast_to(top * (1 - b) + bot * b, (h * k, w * k, 3)).copy(); a[: h * k // 2] += 6; a += noise(w * k, h * k, w + h, 5)[..., None]; m = img(a).convert('RGBA'); d = ImageDraw.Draw(m); c = cut * k; W_, H_ = w * k - 1, h * k - 1
    P = [(0, 0), (W_ - c, 0), (W_, c), (W_, H_), (c, H_), (0, H_ - c)]; lit = tuple(int(v) for v in (np.array(ac) * .8 + 60 if on else np.array((112, 120, 132))))
    if bar: d.rectangle((2 * k, 2 * k + (0 if not cut else 0), (2 + bar) * k - 1, H_ - 2 * k - c), fill=tuple(int(v) for v in np.array(ac) * (1.15 if on else .8)))
    d.line([(k * 1.5, k * 1.5), (W_ - c - k * .5, k * 1.5)], fill=lit, width=k); d.line([(k * 1.5, H_ - k * 1.5 - 0), (W_ - k * 1.5, H_ - k * 1.5)], fill=(12, 13, 16), width=k); d.line(P + [P[0]], fill=(6, 7, 9), width=k * 2, joint='curve')
    mk = Image.new('L', m.size); ImageDraw.Draw(mk).polygon(P, fill=255); m.putalpha(mk); return m.resize((w, h), Image.LANCZOS)

def icon(w, h, f, bg=None):
    m = Image.new('RGBA', (w * K, h * K), bg or (0, 0, 0, 0)); f(ImageDraw.Draw(m), w * K, h * K); return m.resize((w, h), Image.LANCZOS)

def star(x, y, r, n=5, q=.4, rot=-90): return [(x + (r if i % 2 == 0 else r * q) * math.cos(math.radians(rot + 180 / n * i)), y + (r if i % 2 == 0 else r * q) * math.sin(math.radians(rot + 180 / n * i))) for i in range(2 * n)]

def box(d, w, h, ac, hot=False):
    d.rectangle((0, 0, w - 1, h - 1), fill=(7, 8, 10)); d.rectangle((K, K, w - 1 - K, h - 1 - K), fill=tuple(int(v * (.75 if hot else .42)) + 18 for v in ac)); d.rectangle((2 * K, 2 * K, w - 1 - 2 * K, h - 1 - 2 * K), fill=(24, 27, 33) if not hot else (46, 52, 62))

def tri(d, w, h, up, col):
    c, r = w / 2, w * .2; y = h / 2; s = -1 if up else 1; d.polygon([(c - r, y - s * r * .55), (c + r, y - s * r * .55), (c, y + s * r * .75)], fill=col)

def controls(ac, hi):
    """moi manh giao dien, tra ve {ten file: anh}"""
    o = {}; grey, white = (150, 158, 170), (235, 240, 246)
    for w, h in ((75, 23), (92, 23), (97, 23), (110, 23), (121, 23), (133, 25), (142, 23), (160, 23)): o[f'{w}pxbtn'], o[f'{w}pxbtn_c'] = plate(w, h, ac), plate(w, h, ac, True)
    for w, h in ((78, 23), (92, 23), (133, 25), (160, 23)): o[f'{w}pxtab'], o[f'{w}pxtab_c'] = plate(w, h, ac, bar=0), plate(w, h, ac, True, bar=0)
    for n, up in (('comboBoxArrow', 0), ('openedComboBoxArrow', 1), ('sbUpArrow', 1), ('sbDownArrow', 0)): o[n] = icon(18, 22, lambda d, w, h: (box(d, w, h, ac), tri(d, w, h, up, hi)))
    for n, on, dis in (('checkBoxChecked', 1, 0), ('checkBoxClear', 0, 0), ('checkBoxCheckedD', 1, 1), ('checkBoxClearD', 0, 1)):
        def f(d, w, h):
            box(d, w, h, (90, 90, 90) if dis else ac)
            if on: d.line([(w * .26, h * .5), (w * .44, h * .7), (w * .76, h * .3)], fill=(120, 124, 130) if dis else hi, width=int(K * 2.4), joint='curve')
        o[n] = icon(18, 18, f)
    def gear(d, w, h, c): d.polygon([(w / 2 + r * math.cos(t), h / 2 + r * math.sin(t)) for i in range(32) for t in [math.pi / 16 * i] for r in [w * (.36 if i % 4 < 2 else .27)]], fill=c); d.ellipse((w * .39, h * .39, w * .61, h * .61), fill=(20, 22, 27))
    def cross(d, w, h, c): d.line((w * .3, h * .3, w * .7, h * .7), fill=c, width=int(K * 2)); d.line((w * .7, h * .3, w * .3, h * .7), fill=c, width=int(K * 2))
    def ask(d, w, h, c): d.text((w / 2, h / 2), '?', font=fnt(int(h * .74)), fill=c, anchor='mm')
    for n, g, s in (('optionsButton', gear, 18), ('optionsButtonClose', cross, 18), ('questionMark', ask, 18)):
        for e, hot in (('', 0), ('_c', 1)): o[n + e] = icon(s, s, lambda d, w, h: (box(d, w, h, ac, hot), g(d, w, h, hi if hot else white)))
    for e, hot in (('', 0), ('_c', 1)):
        o['optionsButtonActive' + e] = icon(18, 18, lambda d, w, h: (box(d, w, h, hi, hot), gear(d, w, h, hi)))
        o['kick' + e] = icon(26, 23, lambda d, w, h: (box(d, w, h, ac, hot), cross(d, w, h, hi if hot else white))); o['ban' + e] = icon(26, 23, lambda d, w, h: (box(d, w, h, ac, hot), d.ellipse((w * .3, h * .24, w * .7, h * .76), outline=hi if hot else white, width=int(K * 1.8)), d.line((w * .37, h * .34, w * .63, h * .66), fill=hi if hot else white, width=int(K * 1.8))))
    lin = lambda w, cs: Image.fromarray(np.array([cs], np.uint8)).convert('RGBA').resize((w, 1))
    o['sbBackground'] = Image.new('RGBA', (18, 1), (13, 15, 18, 255)); row = [tuple(int(v) for v in np.array(ac) * (.35 + .4 * math.sin(math.pi * (i + .5) / 14)) + 22) for i in range(14)]; bar = np.zeros((1, 18, 4), np.uint8); bar[..., 3] = 255; bar[0, 2:16, :3] = row; o['sbMiddle'] = Image.fromarray(bar); cap = np.repeat(bar, 2, 0); cap[0, 2:16, :3] = hi; o['sbThumbTop'] = Image.fromarray(cap); o['sbThumbBottom'] = Image.fromarray(cap[::-1].copy())
    o['trackbarButton'] = plate(12, 45, ac, True, bar=0); o['trackbarButton_difficulty'] = plate(105, 30, ac, True, bar=0)
    for n, on in (('favActive', 1), ('favInactive', 0)): o[n] = icon(21, 21, lambda d, w, h: d.polygon(star(w / 2, h * .53, w * .44), fill=(255, 196, 60) if on else (60, 66, 76), outline=(20, 22, 26) if on else grey))
    for n, on in (('filterActive', 1), ('filterInactive', 0)): o[n] = icon(21, 21, lambda d, w, h: d.polygon([(w * .16, h * .2), (w * .84, h * .2), (w * .58, h * .52), (w * .58, h * .84), (w * .42, h * .74), (w * .42, h * .52)], fill=hi if on else grey))
    for n, up in (('hideChannels_Up', 1), ('hideChannels_Down', 0)): o[n] = icon(16, 16, lambda d, w, h: (box(d, w, h, ac), tri(d, w, h, up, hi)))
    for n, s in (('sortAlphaAsc', -1), ('sortAlphaDesc', 1), ('sortAlphaNone', 0)): o[n] = icon(21, 21, lambda d, w, h: [d.rectangle((w * .16, h * (.24 + i * .2), w * (.16 + (.34 + (i - 1) * .14 * (s or 0))), h * (.32 + i * .2)), fill=hi if s else grey) for i in range(3)] + [d.line((w * .74, h * .22, w * .74, h * .78), fill=hi if s else grey, width=K * 2)] + ([d.polygon([(w * .6, h * (.5 + s * .1)), (w * .88, h * (.5 + s * .1)), (w * .74, h * (.5 + s * .34))], fill=hi)] if s else []))
    disc = lambda c, g: icon(21, 21, lambda d, w, h: (d.ellipse((w * .1, h * .1, w * .9, h * .9), fill=(8, 9, 11)), d.ellipse((w * .16, h * .16, w * .84, h * .84), fill=c), g(d, w, h)))
    tick = lambda d, w, h: d.line([(w * .32, h * .52), (w * .46, h * .66), (w * .7, h * .36)], fill=white, width=K * 2, joint='curve'); bang = lambda d, w, h: (d.rectangle((w * .46, h * .28, w * .54, h * .56), fill=white), d.rectangle((w * .46, h * .64, w * .54, h * .72), fill=white))
    chip = lambda d, w, h: (d.rectangle((w * .34, h * .34, w * .66, h * .66), outline=white, width=int(K * 1.6)), [d.line((w * p, h * .24, w * p, h * .76), fill=white, width=K // 2 + 1) for p in (.43, .57)])
    o.update(statusOk=disc((52, 150, 62), tick), statusError=disc((190, 40, 36), cross_ := (lambda d, w, h: cross(d, w, h, white))), statusWarning=disc((208, 146, 30), bang), statusAI=disc((66, 96, 140), chip), statusInProgress=disc((66, 96, 140), lambda d, w, h: d.polygon([(w * .4, h * .32), (w * .7, h * .5), (w * .4, h * .68)], fill=white)), statusUnavailable=disc((70, 74, 82), cross_), statusEmpty=disc((40, 44, 52), lambda *a: 0), statusClear=Image.new('RGBA', (21, 21)))
    o['rank'] = icon(15, 17, lambda d, w, h: d.polygon(star(w / 2, h * .5, w * .48), fill=(255, 196, 60)))
    # dau vi tri xuat phat: vong ngam quanh so
    def ring(col, gap, r): return icon(84, 84, lambda d, w, h: [d.arc((w * (.5 - r), h * (.5 - r), w * (.5 + r), h * (.5 + r)), 90 * i + gap, 90 * i + 90 - gap, fill=col, width=K * 4) for i in range(4)] + [d.polygon([(w / 2 + math.cos(t) * w * (r - .02) + math.cos(t + s) * w * .035, h / 2 + math.sin(t) * h * (r - .02) + math.sin(t + s) * h * .035) for s in (0, 2.1, 4.2)], fill=col) for i in range(4) for t in [math.pi / 2 * i]])
    o['slocindicator'], o['slocindicatorh'], o['slocindicatorc'], o['slocindicatorr'] = ring((236, 240, 246, 235), 16, .34), ring(hi + (255,), 16, .38), ring(hi + (235,), 16, .34), ring((150, 156, 166, 210), 24, .34)
    for i in list(range(1, 9)) + ['x']: o[f'slocindicator{i}'] = icon(21, 21, lambda d, w, h: (d.ellipse((w * .04, h * .04, w * .96, h * .96), fill=(8, 9, 12)), d.ellipse((w * .1, h * .1, w * .9, h * .9), fill=tuple(int(v * .62) + 10 for v in ac)), d.text((w / 2, h * .5), str(i).upper(), font=fnt(int(h * .62)), fill=white, anchor='mm')))
    # khung cua so 9 px
    prof = [(6, 7, 9), (70, 77, 88), (112, 120, 134), (84, 92, 104), (58, 64, 74), (40, 45, 53), tuple(int(v * .9) for v in ac), tuple(int(v * .4) for v in ac), (6, 7, 9)]; col = np.zeros((9, 1, 4), np.uint8); col[:, 0, :3] = prof; col[..., 3] = 255
    T = np.repeat(col, 615, 1); L = np.repeat(np.transpose(col, (1, 0, 2)), 550, 0); o['border-top'], o['border-bottom'], o['border-left'], o['border-right'] = (Image.fromarray(v.copy()) for v in (T, T[::-1], L, L[:, ::-1]))
    C = np.zeros((9, 9, 4), np.uint8); C[..., 3] = 255
    for y in range(9):
        for x in range(9): C[y, x, :3] = prof[min(x, y)]
    for n, v in (('tl', C), ('tr', C[:, ::-1]), ('bl', C[::-1]), ('br', C[::-1, ::-1])): o['border-corner-' + n] = Image.fromarray(v.copy())
    return o

def flags():
    """bieu tuong sau phe + Yuri + ngau nhien, 26 x 16. Tu ve, khong dung quoc ky vi cac khoi khong phai mot nuoc"""
    w, h = 26, 16; o = {}
    def mk(n, bg, f): o[n + 'icon'] = icon(w, h, lambda d, W_, H_: (d.rectangle((0, 0, W_, H_), fill=(8, 9, 12)), d.rectangle((K, K, W_ - 1 - K, H_ - 1 - K), fill=bg), f(d, W_, H_)))
    wh, go = (240, 243, 248), (255, 204, 70)
    mk('United States', (32, 62, 140), lambda d, W_, H_: (d.polygon(star(W_ * .5, H_ * .53, H_ * .4), fill=wh), [d.line((W_ * a, H_ * y, W_ * b, H_ * y), fill=(206, 60, 56), width=K) for a, b in ((.1, .3), (.7, .9)) for y in (.36, .53, .7)]))
    mk('European Coalition', (24, 52, 148), lambda d, W_, H_: [d.polygon(star(W_ * .5 + H_ * .32 * math.cos(math.pi / 4 * i), H_ * .5 + H_ * .32 * math.sin(math.pi / 4 * i), H_ * .1), fill=go) for i in range(8)])
    mk('Pacific Coalition', (16, 112, 128), lambda d, W_, H_: (d.ellipse((W_ * .5 - H_ * .2, H_ * .16, W_ * .5 + H_ * .2, H_ * .56), fill=wh), [d.arc((W_ * (.02 + .19 * i), H_ * .58, W_ * (.24 + .19 * i), H_ * 1.0), 180, 360, fill=wh, width=K) for i in range(5)]))
    mk('Russia', (170, 28, 26), lambda d, W_, H_: d.polygon([(W_ * .56, H_ * .1), (W_ * .36, H_ * .56), (W_ * .5, H_ * .56), (W_ * .42, H_ * .92), (W_ * .66, H_ * .42), (W_ * .52, H_ * .42)], fill=(150, 220, 255)))
    mk('Eastern Bloc', (60, 66, 58), lambda d, W_, H_: ([d.pieslice((W_ * .5 - H_ * .42, H_ * .08, W_ * .5 + H_ * .42, H_ * .92), a, a + 60, fill=(170, 232, 60)) for a in (240, 0, 120)], d.ellipse((W_ * .5 - H_ * .15, H_ * .35, W_ * .5 + H_ * .15, H_ * .65), fill=(60, 66, 58)), d.ellipse((W_ * .5 - H_ * .08, H_ * .42, W_ * .5 + H_ * .08, H_ * .58), fill=(170, 232, 60))))
    mk('Latin Union', (176, 84, 20), lambda d, W_, H_: (d.polygon([(W_ * .5, H_ * .06), (W_ * .66, H_ * .5), (W_ * .62, H_ * .8), (W_ * .5, H_ * .93), (W_ * .38, H_ * .8), (W_ * .34, H_ * .5), (W_ * .43, H_ * .56)], fill=(255, 214, 80)), d.polygon([(W_ * .5, H_ * .46), (W_ * .57, H_ * .72), (W_ * .5, H_ * .86), (W_ * .43, H_ * .72)], fill=(214, 52, 20))))
    mk('Yuri', (84, 34, 118), lambda d, W_, H_: (d.line((W_ * .5, H_ * .14, W_ * .5, H_ * .88), fill=wh, width=int(K * 1.6)), d.arc((W_ * .5 - H_ * .3, -H_ * .1, W_ * .5 + H_ * .3, H_ * .62), 0, 180, fill=wh, width=int(K * 1.6))))
    q = lambda c: lambda d, W_, H_: d.text((W_ / 2, H_ * .52), '?', font=fnt(int(H_ * .9)), fill=c, anchor='mm')
    mk('random', (50, 54, 62), q(wh)); mk('Random Allies', (32, 62, 140), q(wh)); mk('Random Soviets', (150, 28, 26), q(go)); mk('Spectator', (50, 54, 62), lambda d, W_, H_: (d.ellipse((W_ * .2, H_ * .26, W_ * .8, H_ * .78), fill=wh), d.ellipse((W_ * .41, H_ * .34, W_ * .59, H_ * .68), fill=(20, 22, 28))))
    for n, c in (('Easy', (90, 190, 90)), ('Normal', (230, 180, 60)), ('Hard', (220, 60, 50)), ('None', None)): o['rank' + n] = icon(15, 17, lambda d, W_, H_: c and d.polygon(star(W_ / 2, H_ * .5, W_ * .48), fill=c))
    o['cursor'] = icon(24, 24, lambda d, W_, H_: (d.polygon([(0, 0), (W_ * .72, H_ * .5), (W_ * .4, H_ * .56), (W_ * .2, H_ * .86)], fill=(10, 11, 14)), d.polygon([(W_ * .06, H_ * .07), (W_ * .56, H_ * .46), (W_ * .34, H_ * .5), (W_ * .2, H_ * .7)], fill=(236, 240, 246))))
    return o

def panel(w, h, src, ac, k=.30, r=14):
    """nen cua so: chinh tranh nen lam mo va toi di, them luoi mong"""
    s = max(w / W, h / H); m = img(src).resize((round(W * s) + 1, round(H * s) + 1), Image.LANCZOS).filter(ImageFilter.GaussianBlur(r)); a = arr(m)[:h, :w]; g = a.mean(2, keepdims=True); a = (a * .55 + g * .45) * k + np.array((13, 15, 19)); y, x = np.mgrid[0:h, 0:w]; a += (((x % 24 == 0) | (y % 24 == 0)) * 3.)[..., None]; return img(a).quantize(256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)

def mainmenu(src, ac, hi):
    c = shade(src); x = np.arange(W); q = np.clip((x - 965) / 90, 0, 1)[None, :, None] * .84; c = c * (1 - q) + np.array((13, 15, 20.)) * q; m = img(c); d = ImageDraw.Draw(m, 'RGBA')
    d.rectangle((1040, 0, 1043, H), fill=ac + (255,)); d.rectangle((1044, 0, 1045, H), fill=(0, 0, 0, 160))
    for y in range(0, H, 6): d.line((1046, y, W, y), fill=(255, 255, 255, 5))
    text(d, (1056, 86), 'RA2 YR MOD', 40, (240, 243, 248)); text(d, (1058, 134), 'DEVELOPMENT BUILD', 15, hi, gap=3.1); d.rectangle((1058, 160, 1304, 161), fill=ac + (255,)); return m

def loading(src, ac, hi):
    m = img(shade(src) * .8); d = ImageDraw.Draw(m, 'RGBA'); d.rectangle((0, 600, W, H), fill=(10, 12, 15, 190)); d.rectangle((0, 598, W, 601), fill=ac + (255,)); text(d, (60, 618), 'RA2 YR MOD', 40, (240, 243, 248)); text(d, (62, 666), 'DEVELOPMENT BUILD', 15, hi, gap=3.1); return m

def click(path, f, T, amp):
    n = int(22050 * T); t = np.arange(n) / 22050; r = np.random.default_rng(7).normal(size=n); x = (np.sin(2 * np.pi * f * t) * np.exp(-t * 90) + r * .35 * np.exp(-t * 380) + np.sin(2 * np.pi * f * .5 * np.maximum(t - .022, 0)) * np.exp(-np.maximum(t - .022, 0) * 120) * (t > .022) * .6) * amp; b = (x.clip(-1, 1) * 32000).astype('<i2').tobytes()
    open(path, 'wb').write(b'RIFF' + struct.pack('<I', 36 + len(b)) + b'WAVEfmt ' + struct.pack('<IHHIIHH', 16, 1, 1, 22050, 44100, 2, 16) + b'data' + struct.pack('<I', len(b)) + b)

if __name__ == '__main__':
    out = sys.argv[1]; only = sys.argv[2:] or list(THEMES)
    for n, m in flags().items(): m.save(f'{out}/{n}.png', optimize=True)
    for n, f, T, a in (('button', 740, .09, .34), ('checkbox', 1080, .07, .26), ('dropdown', 560, .08, .26)): click(f'{out}/{n}.wav', f, T, a)
    for t in only:
        art, ac, hi = THEMES[t]; p = f'{out}/Theme{t}'; os.makedirs(p + '/MainMenu', exist_ok=True); src = scene(art)
        for n, m in controls(ac, hi).items(): m.save(f'{p}/{n}.png', optimize=True)
        mainmenu(src, ac, hi).save(f'{p}/MainMenu/mainmenubg.png', optimize=True); loading(src, ac, hi).save(f'{p}/loadingscreen.png', optimize=True)
        plate(250, 42, ac, cut=9, bar=4).save(f'{p}/MainMenu/button.png'); plate(250, 42, ac, True, cut=9, bar=4).save(f'{p}/MainMenu/button_c.png')
        for n, s in (('gamelobbybg', (1240, 688)), ('cncnetlobbybg', (1240, 688)), ('optionsbg', (576, 435)), ('hotkeybg', (600, 450)), ('loadmissionbg', (600, 380)), ('missionselectorbg', (800, 600)), ('privatemessagebg', (600, 600)), ('scoreviewerbg', (740, 521))): panel(*s, src, ac).save(f'{p}/{n}.png', optimize=True)
        img(np.full((100, 100, 3), (24, 27, 33.)) + noise(100, 100, 3, 5)[..., None]).save(f'{p}/genbg.png'); Image.new('RGBA', (1, 1), (0, 0, 0, 255)).save(f'{p}/nopreview.png'); print(t)
