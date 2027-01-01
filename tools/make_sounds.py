"""Tong hop am thanh vu khi bang toan hoc, khong lay mau tu game hay mod nao.
Chay: python3 tools/make_sounds.py <thu_muc_ra> [ten_am_thanh ...]
File ra: WAV mono 22050 Hz 16-bit PCM (dang Ares doc duoc tu file roi hoac MIX).
"""
import os, sys, wave, zlib
import numpy as np

SR = 44100
hipass = lambda f, c: (1j * f / c)**2 / ((1j * f / c)**2 + 1.414j * f / c + 1)      # loc nhan qua, khong rung truoc
db = lambda v: 10 ** (v / 20)
t_ = lambda T: np.arange(int(T * SR)) / SR

class Kit:
    def __init__(k, seed): k.r = np.random.default_rng(seed)
    def j(k, v, p=.06): return v * (1 + k.r.uniform(-p, p))               # xe dich nhe giua cac bien the

    def burst(k, T, lo, hi, amp, tau, n=26, att=.0004):
        """on nhieu dai tan, moi dai tat rieng: dai cao tat nhanh, dai tram ngan lau"""
        t = t_(T); N = len(t); f = np.fft.rfftfreq(N, 1 / SR); X = np.fft.rfft(k.r.standard_normal(N)); out = np.zeros(N)
        c = np.geomspace(lo, hi, n); w = np.log(c[1] / c[0])
        for q in c:
            g = np.exp(-.5 * (np.log(np.maximum(f, 1) / q) / w)**2); b = np.fft.irfft(X * g, N); b /= b.std() + 1e-9
            out += b * amp(q) * np.exp(-t / tau(q))
        return out * (1 - np.exp(-t / att)) / np.sqrt(n)

    def sweep(k, T, mag):
        """on co pho doi theo thoi gian: mag(t, f) -> do lon"""
        N = int(T * SR); n, h = 1024, 256; x = k.r.standard_normal(N + 2 * n); w = np.hanning(n); out = np.zeros(N + 2 * n); f = np.fft.rfftfreq(n, 1 / SR)
        for i in range(0, N + n, h): out[i:i + n] += np.fft.irfft(np.fft.rfft(x[i:i + n] * w) * mag(max(0, (i - n / 2) / SR), f), n) * w
        return out[n:n + N]

    def reverb(k, x, T, mix, dark=2600):
        ir = k.burst(T, 90, 7000, lambda f: (300 / f)**.25, lambda f: T * .24 * min(1, (dark / f)**.7), 14, .012)
        for d, g in ((.023, .5), (.041, .36), (.067, .26)): ir[int(k.j(d) * SR)] += g * 1.6
        ir /= np.sqrt((ir**2).sum()); n = len(x) + len(ir); m = 1 << (n - 1).bit_length()
        f = np.fft.rfftfreq(m, 1 / SR); hp = hipass(f, 210)
        wet = np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m) * hp, m)[:n]; wet *= np.abs(x).max() / (np.abs(wet).max() + 1e-9) * mix * 1.3
        wet[:len(x)] += x; return wet

def add(*xs):
    """add((am, tre_giay, do_lon), ...)"""
    n = max(len(x) + int(d * SR) for x, d, _ in xs); o = np.zeros(n)
    for x, d, g in xs: i = int(d * SR); o[i:i + len(x)] += x * g
    return o

def tone(T, f0, f1, tf, tau, shape=np.sin, att=.0008):
    """tan so truot tu f0 ve f1 voi hang so thoi gian tf"""
    t = t_(T); p = 2 * np.pi * (f1 * t + (f0 - f1) * tf * (1 - np.exp(-t / tf))); return shape(p) * np.exp(-t / tau) * (1 - np.exp(-t / att))

def crack(T=.004):                                                      # song xung kich chu N
    n = int(T * SR); return np.concatenate([np.linspace(1, -1, n), -np.exp(-np.arange(n * 2) / n * 2.5)])

def metal(k, fs, tau, T=.12):
    t = t_(T); return sum(np.sin(2 * np.pi * k.j(f, .03) * t + k.r.uniform(0, 6)) * np.exp(-t / (tau * (fs[0] / f)**.6)) for f in fs) / len(fs)

def saw(p, m=9): return sum(np.sin(p * i) / i for i in range(1, m)) * .6

def cannon(k, size, T, drive=2.2):
    """phao tang. size 1 = 105 mm; lon hon thi tram va ngan hon"""
    f0 = k.j(74) / size
    blast = k.burst(T, 45 / size, 9000, lambda f: 1 / (1 + (np.log2(f * size / 260) / 1.9)**2), lambda f: .2 * size * (120 / max(f, 90))**.6 + .01)
    return k.reverb(np.tanh(drive * add((crack(.0022 * size), 0, 1.5), (blast, .0005, .8), (tone(T, f0 * 3.6, f0 * .85, .04 * size, .1 * size), .001, .8), (k.burst(.09, 900, 11000, lambda f: 1, lambda f: .014), 0, 1.0))), .9 * size, .22, 1900)

def shot(k, body, bright, T=.22, drive=2, wet=.16):
    """phat sung ngan: tieng dau nong, than, duoi"""
    b = k.burst(T, 110, 11000, lambda f: 1 / (1 + (np.log2(f / body) / 1.7)**2) + bright * (f > 2500), lambda f: .026 * (body / f)**.6 + .005)
    return k.reverb(np.tanh(drive * add((crack(.0009), 0, .9), (b, .0003, 1.0), (tone(T, body * .7, body * .24, .014, .022), 0, .6))), .32, wet, 2300)

def rocket(k, T, f0, size=1, pop=1):
    """bat lua roi vut di: dai tan truot xuong, nho dan"""
    def mag(t, f):
        c = f0 * (.38 + .62 * np.exp(-t / (.3 * size))); a = (.35 + .65 * min(1, t / .10)) * min(1, t / .01) * np.exp(-max(0, t - .13) / (.34 * size))
        return a * (np.exp(-.5 * (np.log2(np.maximum(f, 20) / c) / .95)**2) + .2 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (260 / size)) / .8)**2) + .12 * (f > c) * (c / np.maximum(f, 20))**.8)
    w = k.sweep(T, mag); t = t_(T)[:len(w)]; w *= np.clip(1 - t / T, 0, 1)**.7; r = np.convolve(k.r.standard_normal(len(w)), np.ones(900) / 30, 'same'); w = w / np.abs(w).max() * (1 + .3 * r / (np.abs(r).max() + 1e-9))
    ig = k.burst(.3, 80, 7000, lambda f: 1 / (1 + (np.log2(f / 480) / 1.8)**2), lambda f: .03 * size * (250 / f)**.45 + .005)
    return k.reverb(np.tanh(1.7 * add((ig, 0, 1.0 * pop), (tone(.2, 300 / size, 95 / size, .02, .035 * size), 0, .5 * pop), (w, .006, 1.0))), .5, .16, 2600)

def laser(k, hi, lo, T, tf, tau, weight=.4, sizzle=.35):
    """nang luong phong ra: hai lop truot tan lech nhau, dieu che nhanh, xeo xeo o duoi"""
    hi, lo = k.j(hi, .04), k.j(lo, .04); t = t_(T); a = tone(T, hi, lo, tf, tau, saw) + .8 * tone(T, hi * 1.011, lo * 1.017, tf, tau, saw) + .35 * tone(T, hi * 2.02, lo * 1.5, tf * .7, tau * .6)
    a *= .72 + .28 * np.sin(2 * np.pi * k.j(92) * t + 3 * np.exp(-t / .05))
    z = k.sweep(T, lambda q, f: min(1, q / .004) * np.exp(-q / (tau * 1.25)) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / 5200) / .7)**2)); z = z / np.abs(z).max() * (.55 + .45 * np.sign(np.sin(2 * np.pi * 61 * t)) * np.exp(-t / .2))
    x = add((a, 0, .55), (z, .003, sizzle), (k.burst(.05, 1500, 11000, lambda f: 1, lambda f: .006), 0, .55), (tone(T, lo * 1.4, max(75, lo * .4), .03, tau * .6), 0, weight * .6))
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); x = np.fft.irfft(F / (1 + (f / 6500)**4)**.5, len(x))
    return k.reverb(np.tanh(1.5 * x), .45, .17, 3200)

def lowshare(x, fc=150):
    X = np.abs(np.fft.rfft(x))**2; f = np.fft.rfftfreq(len(x), 1 / SR); return X[(f > 30) & (f < fc)].sum() / X[f > 30].sum()

def weigh(k, x, low, tail, hits=(0,), size=1, room=.2, drive=1.35):
    """Them suc nang kieu tieng sung ngoai chien truong (do tu so lieu, xem docs/SOUND.md):
    low  = phan nang luong duoi 150 Hz can dat; tail = so giay den khi con -20 dB; hits = thoi diem tung phat (giay)"""
    n = max(len(x), int((tail * 1.7 + max(hits)) * SR)); o = np.zeros(n); o[:len(x)] = x / np.abs(x).max(); L = n / SR
    # 1. cu dam: on tram + sin truot xuong, moi phat mot cu
    tau = .1 * size if len(hits) == 1 else .055
    boom = add(*[(add((k.burst(.6 * size, 34, 150, lambda f: 1, lambda f: tau * (70 / f)**.4, 12, .003), 0, .55), (tone(.6 * size, k.j(135) / size**.5, k.j(50) / size**.4, .035 * size, tau * 1.15, att=.002), 0, 1)), h, k.j(1, .1)) for h in hits]); boom = np.concatenate([boom, np.zeros(max(0, n - len(boom)))])[:n]
    # 2. khong gian: vong lai tu xa, toi dan, lan song khong deu
    wob = np.interp(np.arange(n) / SR, np.arange(0, L + .2, .07), k.r.uniform(.55, 1.25, len(np.arange(0, L + .2, .07))))
    rate = .85 * np.log(10) / tail; h0 = max(hits)
    air = k.sweep(L, lambda t, f: min(1, t / .03) * np.exp(-rate * max(0, t - h0)) * (np.maximum(f, 40) / 200)**-.55 / (1 + (f / (420 + 3200 * np.exp(-max(0, t - h0) / (.28 * tail))))**4)**.5 * (f > 45)); air = np.pad(air, (0, max(0, n - len(air))))[:n]; air = air / np.abs(air).max() * wob
    F = np.fft.rfft(o); f = np.fft.rfftfreq(n, 1 / SR); far = np.fft.irfft(F / (1 + (f / 900)**4)**.5, n)
    for d, g in ((.085, .20), (.15, .13), (.235, .08)): i = int(k.j(d, .12) * SR * size**.5); o[i:] += far[:n - i] * g * room / .2
    o += air * room * 2.0
    for _ in range(4):                                                  # can dung ti le tram, tinh ca phan tram co san
        q = lowshare(o)
        if q >= low - .01: break
        lo = np.sum(boom**2); e = np.sum(o**2); o += boom * np.sqrt(max(0, (low - q) / (1 - low)) * e / lo)
    return np.tanh(drive * o / np.abs(o).max() * 1.15)

def bulldog(k): return weigh(k, cannon(k, .88, .75), .45, .62)
def abrams(k): return add((weigh(k, cannon(k, 1.32, 1.15, 2.7), .56, .85, size=1.35, room=.24, drive=1.7), 0, 1), (metal(k, (410, 655, 1130, 1720), .05, .3), .42, .12))      # khoa nong lui ve
def estoc(k):                                                            # Estoc: phao dien tu. Tu xa bat len, dan be gay khong khi rat danh, than tram ngan, roi hai ray con rung nho dan
    t = t_(.42); ray = np.sin(2 * np.pi * (1320 * t - 760 * t**2)) * np.exp(-t / .11) * (1 + .6 * np.sin(2 * np.pi * 61 * t)) / 1.6; up = np.sin(2 * np.pi * (180 * t_(.05) + 9000 * t_(.05)**2)) * (t_(.05) / .05)**1.5
    return add((up, 0, .12), (weigh(k, add((cannon(k, 1.2, .8, 3.0), 0, 1), (crack(.0011), 0, 1.0), (k.burst(.16, 2200, 9500, lambda f: 1, lambda f: .03), .004, .4)), .52, .74, size=1.25, room=.24, drive=1.8), .045, 1), (ray, .075, .17))
def estoclaze(k):                                                        # tia laser phong thu tren noc Estoc: chop ngan, mong, nghe ro nhung khong at phao
    return lbody(k, laser(k, 3400, 1500, .11, .02, .05, .4, .5), .12, .2, body=.4)
def rhino(k):                                                            # phao xe tang Soviet: than tram, day, cut hon phao Dong Minh; khoa nong thep lon dap lai
    return add((weigh(k, cannon(k, 1.18, .72, 3.1), .56, .74, size=1.25, room=.22, drive=1.9), 0, 1), (metal(k, (238, 402, 690, 1080), .07, .35), .36, .17))
def rhinotesla(k):                                                       # phat Tesla: van la phao nang, them tieng phong dien xe toac roi lach tach tat dan
    T = .62; t = t_(T); gate = np.repeat(k.r.random(int(T * 160) + 2) > .45, SR // 160)[:len(t)]; z = k.sweep(T, lambda q, f: np.exp(-q / .16) * (.5 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / 3400) / .9)**2) + np.exp(-.5 * (np.log2(np.maximum(f, 20) / 1300) / .7)**2))); n = min(len(z), len(gate)); z = z[:n] / np.abs(z).max() * (.35 + .65 * gate[:n])
    hum = tone(T, 118, 96, .1, .17, saw) * (1 + .5 * np.sin(2 * np.pi * 50 * t))
    return add((weigh(k, add((cannon(k, 1.12, .7, 2.8), 0, .9), (hum, .004, .24)), .48, .72, size=1.2, room=.22, drive=1.8), 0, 1), (z, .002, .46), (crack(.0008), 0, .5))
def groza(k):                                                            # cuon Tesla phong dien: nut xe chat, tieng set truot xuong lach tach, cu dam tram nhu phao nang, bien ap u tram dap lai
    T = .5; t = t_(T); gate = np.repeat(k.r.random(int(T * 190) + 2) > .38, SR // 190)[:len(t)]; z = k.sweep(T, lambda q, f: min(1, q / .003) * np.exp(-q / .13) * (np.exp(-.5 * (np.log2(np.maximum(f, 20) / (900 + 3800 * np.exp(-q / .07))) / .8)**2) + .35 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / 5200) / .6)**2))); n = min(len(z), len(gate)); z = z[:n] / np.abs(z).max() * (.3 + .7 * gate[:n])
    hum = tone(T, 200, 98, .06, .16, saw) * (1 + .6 * np.sin(2 * np.pi * 50 * t))
    return weigh(k, np.tanh(1.8 * add((crack(.0012), 0, 1.2), (z, .001, 1.), (hum, .002, .42), (k.burst(.06, 1800, 11000, lambda f: 1, lambda f: .008), 0, .6), (cannon(k, 1.0, .5, 2.0), 0, .55))), .5, .74, size=1.3, room=.24, drive=1.9)
def apoc(k):                                                             # phao doi co lon cua Apocalypse: than tram nhat phe Soviet, duoi dai, khoa nong thep nang dong lai
    return add((weigh(k, np.tanh(1.5 * add((cannon(k, 1.36, .6, 3.4), 0, 1), (crack(.0018), 0, .7))), .62, .82, size=1.5, room=.26, drive=2.0), 0, 1), (metal(k, (176, 298, 512, 830), .1, .42), .4, .2))
def shock(k):                                                           # dan chan dong: no tram + vong xung ngan
    t = t_(.8); ring = tone(.8, 520, 150, .09, .2) * (1 + .6 * np.sin(2 * np.pi * 27 * t)) / 1.6
    return weigh(k, add((cannon(k, 1.0, .7, 1.8), 0, .8), (ring, .012, .42), (tone(.8, 170, 62, .09, .17), .01, .45)), .46, .6)
def rifle(k):                                                           # moi lan ban la mot loat 3 vien
    h = [i * k.j(.082, .03) for i in range(3)]
    return weigh(k, add(*[(shot(k, 700, .45, .16, 2.1, .13), q, 1 - .08 * i) for i, q in enumerate(h)]), 0.26, 0.42, h)
def hmg(k):                                                             # .50: cham va day hon sung truong
    h = [i * k.j(.098, .03) for i in range(4)]
    return weigh(k, add(*[(shot(k, 430, .42, .2, 2.7, .16), q, 1 - .05 * i) for i, q in enumerate(h)], (metal(k, (1900, 3100), .012), .44, .06)), 0.36, 0.5, h)
def kpv(k):                                                             # cap dai lien 14,5 mm: cham, tram va nang hon .50
    h = [i * k.j(.112, .03) for i in range(4)]
    return weigh(k, add(*[(shot(k, 310, .38, .26, 3.1, .18), q, 1 - .05 * i) for i, q in enumerate(h)], *[(shot(k, 350, .36, .2, 2.8, .16), q + .028, .55) for q in h], (metal(k, (1500, 2500), .014), .5, .06)), .42, .56, h, size=1.15)
def dshk(k):                                                            # 12,7 mm tren Flak Track: nhip deu, khan va mong hon cap 14,5 mm cua Medved, it tram hon
    h = [i * k.j(.104, .03) for i in range(4)]
    return weigh(k, add(*[(shot(k, 375, .5, .19, 2.9, .13), q, 1 - .05 * i) for i, q in enumerate(h)], (metal(k, (1250, 2150, 3300), .02), .47, .08)), .32, .48, h)
def mg3(k):                                                              # 7,62 mm tu ve tren Radar Truck: nhip nhanh, tieng mong va gon hon .50 cua Humvee
    h = [i * k.j(.056, .04) for i in range(6)]
    return weigh(k, add(*[(shot(k, 610, .5, .11, 2.4, .1), q, 1 - .04 * i) for i, q in enumerate(h)], (metal(k, (2300, 3700), .01), .4, .05)), .24, .42, h)
def hayategun(k): return weigh(k, add((shot(k, 720, .55, .1, 2.2, .08), 0, 1), (metal(k, (2700, 4100), .008), .01, .05)), .2, .26)      # mot phat, moi loat ba phat game tu goi ba lan
def krechetgun(k):                                                       # phao 152 mm dat tren ba chan: no day va dai nhat phe Soviet, chan de thep rung theo
    return add((weigh(k, cannon(k, 1.4, 1.2, 3.0), .6, .95, size=1.45, room=.26, drive=1.8), 0, 1), (metal(k, (176, 312, 540, 905), .11, .5), .30, .15))
def krechetmsl(k): return weigh(k, add((rocket(k, .95, 1750, 1., 1.3), 0, 1), (rocket(k, .8, 2150, .85, .6), .07, .5)), .36, .62, (0, .07))            # hai qua roi ong lech nhau mot nhip
def navalgun(k):                                                       # phao doi tren tau: hai phat lech nhau mot nhip, day hon Bulldog, vang xa tren mat nuoc
    return add((weigh(k, cannon(k, 1.15, 1.0, 2.7), .5, .8, size=1.2, room=.28, drive=1.7), 0, 1), (weigh(k, cannon(k, 1.1, .9, 2.5), .45, .7, size=1.15, room=.26, drive=1.6), .07, .7))
def ciws(k):                                                           # sung phong khong tren tau san bay: loat rat day, nghe thanh mot tieng ro
    h = [i * .0165 * k.j(1, .05) for i in range(20)]; return weigh(k, add(*[(shot(k, 440, .42, .11, 2.6, .1), q, 1 - .015 * i) for i, q in enumerate(h)], (tone(.42, 1100, 1500, .12, .25), 0, .05), (metal(k, (1700, 2900), .012), .36, .05)), .3, .42, h)
def transgun(k): return weigh(k, add((shot(k, 390, .4, .18, 2.7, .14), 0, 1), (shot(k, 410, .4, .18, 2.7, .14), .27 / 1, .92)), .3, .42, (0, .27))      # phao nho tren tau do bo: hai phat ro
def apgun(k): return weigh(k, shot(k, 400, .36, .2, 2.6, .14), .34, .36)
def aagun(k):                                                           # bon nong lien thanh, mot tieng moi loat
    h = [i * k.j(.052, .04) for i in range(4)]
    return weigh(k, add(*[(shot(k, 480, .38, .15, 2.4, .11), q, 1 - .07 * i) for i, q in enumerate(h)], (metal(k, (1700, 2900), .012), .24, .05)), 0.38, 0.6, h)
def aarocket(k): return weigh(k, rocket(k, .95, 2300, .95, 1.1), .32, .62)
def apocrocket(k): return weigh(k, add((rocket(k, 1.15, 1700, 1.1, .9), 0, 1), (tone(.35, 170, 58, .05, .12), 0, .7), (metal(k, (330, 560, 940), .04, .3), .0, .16)), .46, .7)      # ten lua to roi ong: phut khi tram, ong thep vang
def laa(k): return lbody(k, add(*[(laser(k, 3200 - 150 * i, 360, .3, .035, .07, .4, .28), i * .05, 1 - .1 * i) for i in range(4)]), .22, .5)
def coax(k): return weigh(k, add((shot(k, 560, .48, .13, 2.2, .1), 0, 1), (shot(k, 620, .45, .13, 2.2, .1), .045, .75)), .26, .34, (0, .045))               # hai nong lech nhau
def shotgun(k):
    """shotgun 12: tieng no day va day hoi (khong phai tieng "bup" nghen), cu dam tram 60-110 Hz, roi moi len dan"""
    T = .5; boom = k.burst(T, 60, 9500, lambda f: 1 / (1 + (np.log2(f / 420) / 1.75)**2) + .10 * (f > 2200), lambda f: .05 * (220 / f)**.55 + .008)
    kick = tone(T, k.j(215), k.j(68), .022, .10); air = k.burst(.3, 1400, 9000, lambda f: 1, lambda f: .035)
    b = add((np.tanh(3.2 * add((crack(.0016), 0, 1.6), (boom, .0004, 2.6), (kick, .0008, .55), (air, .001, .5))), 0, 1), (tone(T, 125, 62, .04, .09), 0, .12))
    b = weigh(k, k.reverb(b, .5, .2, 2100), .42, .62, room=.22, drive=1.6); c = k.burst(.05, 700, 9000, lambda f: 1, lambda f: .009)
    return add((b, 0, 1), (c, .56, .15), (c * .8, .585, .10), (metal(k, (620, 1250, 2130, 3400), .02), .56, .22), (c * .9, .70, .17), (metal(k, (480, 930, 1710, 2900), .026), .70, .28), (k.burst(.08, 200, 1200, lambda f: 1, lambda f: .014), .70, .10))
def mortar(k):                                                          # "thump" rong cua ong coi
    hollow = sum(tone(.5, f * 1.25, f, .03, .11 / i**.7) / i / (1.8 if i == 1 else 1) for i, f in ((1, k.j(128)), (2, k.j(265)), (3, k.j(430))))
    return weigh(k, k.reverb(np.tanh(1.8 * add((hollow, 0, 1), (k.burst(.4, 90, 5000, lambda f: (180 / f)**.6, lambda f: .06 * (180 / f)**.5), 0, .5), (crack(.0018), 0, .5))), .6, .2, 1500), .5, .55)
def hunter(k): return weigh(k, rocket(k, 1.05, 1350, 1.1, 1.5), .42, .72, size=1.1)
def bradley(k): return weigh(k, rocket(k, .85, 1900, .85, 1.1), .33, .58)
def aprocket(k): return weigh(k, rocket(k, .9, 1650, .92, 1.1), .33, .6)
def raptor(k):                                                          # tha khoi khoang bung, 0.05 giay sau moi no may
    return weigh(k, add((metal(k, (520, 870, 1490), .03, .15), 0, .16), (k.burst(.08, 150, 3000, lambda f: (300 / f)**.4, lambda f: .012), 0, .3), (rocket(k, 1.15, 2300, 1.25, 1.1), .05, 1)), .34, .85, (.05,), 1.1)
def lbody(k, x, low, tail, hits=(0,), body=.5):
    """tia laser co suc nong: luong on trung tram chay kem tieng truot"""
    T = tail; z = k.sweep(T, lambda t, f: min(1, t / .006) * np.exp(-t / (tail * .42)) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (330 + 900 * np.exp(-t / .05))) / 1.15)**2)); z /= np.abs(z).max()
    return weigh(k, add((x / np.abs(x).max(), 0, 1), (z, .002, body)), low, tail, hits, room=.17)

def lheavy(k): return lbody(k, laser(k, 1900, 190, .6, .055, .16, .75, .33), .38, .62, body=.7)
def lair(k): return lbody(k, laser(k, 2700, 300, .45, .045, .11, .45, .33), .24, .46)
def lrobot(k): return lbody(k, laser(k, 1550, 230, .55, .065, .14, .6, .28), .34, .52, body=.6)
def lraptor(k): return lbody(k, laser(k, 3700, 460, .32, .035, .07, .35, .28), .2, .4)

def v3launch(k):                                                         # dong co ten lua lon: nut moi lua, gam tram dai, tieng gio xa dan
    r = rocket(k, 1.9, 620, 1.5, 1.6); z = k.sweep(1.8, lambda t, f: np.minimum(1, t / .05) * np.exp(-t / .75) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (150 + 260 * np.exp(-t / .3))) / 1.3)**2))
    return weigh(k, add((r / np.abs(r).max(), 0, 1), (z / np.abs(z).max(), .03, .9), (cannon(k, .7, .5), 0, .45)), .62, 1.3, size=1.5, room=.22, drive=1.5)
def v3blast(k):                                                          # dau no 250: cu dam tram, manh vo va vong am lon, to hon phao Apocalypse
    return weigh(k, add((cannon(k, 1.7, 1.7, 3.0), 0, 1), (cannon(k, 1.1, .9), .07, .5), (metal(k, (240, 390, 610), .07, .5), .1, .10)), .66, 1.5, size=1.7, room=.34, drive=1.9)
def demoblast(k):                                                        # Demolition Truck: qua bom nang, hai cu dam lien, thep thung xe vang bay
    return weigh(k, add((cannon(k, 1.9, 2.0, 3.2), 0, 1), (cannon(k, 1.3, 1.1), .09, .55), (metal(k, (210, 340, 560, 900), .10, .7), .14, .10)), .68, 1.9, (0, .09), size=1.9, room=.36, drive=2.0)
def bombard(k):                                                          # Bombardier: phao khong giat, cu dam gon, hoi phut nguoc ra sau, khien thep rung
    return weigh(k, add((cannon(k, .92, .8, 2.4), 0, 1), (k.burst(.42, 260, 5200, lambda f: (700 / f)**.5, lambda f: .10 * (400 / f)**.4), .015, .30), (metal(k, (365, 590, 1010), .05, .28), .01, .15)), .46, .66, size=1.12)
def nukeblast(k):                                                        # Warhead Carrier: hut hoi mot nhip, dam tram nhat trong ba xe, roi gio gam cuon len theo cot nam
    z = k.sweep(2.6, lambda t, f: min(1, t / .5) * np.exp(-max(0, t - .5) / .8) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (120 + 160 * np.exp(-t / .6))) / 1.2)**2)); s = k.sweep(.12, lambda t, f: (t / .12)**2 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / 900) / 1.2)**2))
    return weigh(k, add((s / np.abs(s).max(), 0, .22), (cannon(k, 2.2, 2.2, 3.2), .11, 1), (z / np.abs(z).max(), .16, .7)), .72, 2.5, (.11,), size=2.2, room=.42, drive=1.9)
def teslacannon(k):                                                       # Tesla Cannon: tu nap rit len ngan, cu dam cua phao lon, set xe toac keo dai, bien ap u tram tat dan
    T = .9; t = t_(T); gate = np.repeat(k.r.random(int(T * 150) + 2) > .4, SR // 150)[:len(t)]; z = k.sweep(T, lambda q, f: min(1, q / .003) * np.exp(-q / .2) * (np.exp(-.5 * (np.log2(np.maximum(f, 20) / (700 + 3000 * np.exp(-q / .1))) / .8)**2) + .3 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / 4600) / .6)**2))); n = min(len(z), len(gate)); z = z[:n] / np.abs(z).max() * (.3 + .7 * gate[:n])
    u = t_(.11); up = np.sin(2 * np.pi * (240 * u + 7000 * u**2)) * (u / .11)**1.6; hum = tone(T, 150, 74, .16, .3, saw) * (1 + .6 * np.sin(2 * np.pi * 50 * t))
    return add((up, 0, .13), (weigh(k, add((cannon(k, 1.45, 1.3, 3.0), 0, 1), (z, .001, .72), (hum, .004, .34), (crack(.0016), 0, .8)), .6, 1.1, size=1.6, room=.27, drive=1.9), .1, 1))
def teslacannonhit(k):                                                   # qua cau dien vo: dam gon, chum tia lach tach bo ra dat roi tat
    T = .8; t = t_(T); gate = np.repeat(k.r.random(int(T * 120) + 2) > .5, SR // 120)[:len(t)]; z = k.sweep(T, lambda q, f: np.exp(-q / .24) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (1100 + 2600 * np.exp(-q / .12))) / .9)**2)); n = min(len(z), len(gate)); z = z[:n] / np.abs(z).max() * (.25 + .75 * gate[:n])
    return weigh(k, add((cannon(k, 1.3, 1.2, 3.0), 0, 1), (z, .004, .62), (crack(.001), 0, .5)), .58, 1.0, size=1.5, room=.3, drive=1.8)
def svarog(k):                                                           # Svarog Cannon: phao lon do nong: cu dam tram, thep nong dai rung lau, hoi phut qua khe loa giam giat
    return weigh(k, add((cannon(k, 1.5, 1.6, 3.0), 0, 1), (metal(k, (175, 290, 470, 760), .09, .8), .01, .16), (k.burst(.8, 240, 4200, lambda f: (500 / f)**.5, lambda f: .2 * (400 / f)**.4), .05, .3)), .62, 1.25, size=1.6, room=.26, drive=1.8)
def svaroghit(k):                                                        # dau dan hat nhan nho: dam gon roi gio gam cuon len, bang mot nua Warhead Carrier
    z = k.sweep(1.6, lambda t, f: min(1, t / .28) * np.exp(-max(0, t - .28) / .45) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (150 + 200 * np.exp(-t / .4))) / 1.2)**2))
    return weigh(k, add((cannon(k, 1.4, 1.5, 3.0), 0, 1), (z / np.abs(z).max(), .06, .55)), .64, 1.5, size=1.7, room=.34, drive=1.8)
def garra(k):                                                            # Iron Garra: mot nong day bo dan toc do cao: nut xe gat, than tram, hoi rit ngan qua loa xe ranh, khoa nong thep dap lai
    w = k.sweep(.5, lambda t, f: min(1, t / .01) * np.exp(-t / .11) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (700 + 2600 * np.exp(-t / .06))) / .7)**2)); return add((weigh(k, np.tanh(1.5 * add((cannon(k, 1.28, .85, 3.0), 0, 1), (crack(.0016), 0, .85), (w / np.abs(w).max(), .012, .32))), .58, .84, size=1.4, room=.25, drive=1.9), 0, 1), (metal(k, (214, 356, 610, 980), .08, .38), .41, .18))
def jaguar(k):                                                           # Jaguar: nong nhe ban day, no sac va cut, hai buong loa phut nhanh, vo dan dong keng ra
    return add((weigh(k, add((cannon(k, .98, .5, 2.6), 0, 1), (crack(.0012), .002, .6)), .46, .56, size=1.1, room=.17, drive=1.75), 0, 1), (metal(k, (620, 1040, 1660, 2480), .05, .22), .24, .13))
def bogatyr(k):                                                          # Bogatyr: nong dai ap suat cao, no danh roi vang dai hon Rhino, may nap dan xoay va khoa nong
    return add((weigh(k, add((cannon(k, 1.24, .92, 3.0), 0, 1), (crack(.0015), 0, .7)), .55, .8, size=1.32, room=.26, drive=1.9), 0, 1), (tone(.2, 150, 210, .05, .08, saw), .36, .07), (metal(k, (300, 505, 860, 1340), .07, .32), .46, .14))
def lancer(k):                                                           # Lancer: phao nap dien: tu xa cach mot cai roi no danh thep, duoi rit xuong nhanh; khong phai tieng laze
    return add((weigh(k, add((cannon(k, 1.06, .7, 2.8), 0, 1), (crack(.0013), 0, .75), (tone(.22, 2100, 420, .035, .05, saw), .004, .16)), .5, .66, size=1.15, room=.2, drive=1.8), 0, 1), (tone(.18, 620, 980, .06, .06), .30, .05), (metal(k, (480, 810, 1370), .05, .25), .38, .12))
def mizuchi(k):                                                          # Mizuchi: phao 115 mm loa xe mieng: than day, tieng phut hoi nuoc uot theo sau
    return weigh(k, add((cannon(k, 1.14, .8, 2.7), 0, 1), (crack(.0014), 0, .6), (k.burst(.5, 900, 6500, lambda f: (1400 / f)**.4, lambda f: .1 * (1400 / f)**.4), .03, .3)), .53, .76, size=1.24, room=.24, drive=1.8)
def arashi(k):                                                           # Arashi: luu phao nong dai: no tram, vang rat xa, nong giat lui roi truot ve
    r = k.sweep(.5, lambda t, f: np.sin(np.pi * min(1, t / .5)) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (300 + 500 * t)) / .8)**2)); return add((weigh(k, cannon(k, 1.46, 1.45, 2.9), .6, 1.2, size=1.5, room=.34, drive=1.75), 0, 1), (r / np.abs(r).max(), .42, .06), (metal(k, (196, 330, 560, 880), .09, .45), .9, .16))
def arashihit(k):                                                        # dau dan no manh cham dat: dam day, dat da roi lat dat
    c = add(*[(k.burst(.04, 700, 4200, lambda f: 1, lambda f: .006), .25 + .07 * i + k.r.uniform(0, .05), k.r.uniform(.03, .09)) for i in range(9)]); return add((weigh(k, cannon(k, 1.3, 1.1, 2.7), .58, .95, size=1.4, room=.26, drive=1.7), 0, 1), (c, 0, 1))
def fubuki(k):                                                           # tia Cryo: hoi lanh rit deu, tieng u thuy tinh cao mong; ban lien tuc nen ngan va em
    T = .42; t = t_(T); e = np.minimum(1, t / .02) * np.clip((T - t) / .16, 0, 1); z = k.sweep(T, lambda q, f: np.exp(-.5 * (np.log2(np.maximum(f, 20) / 4300) / .75)**2) + .5 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / 900) / .8)**2)); z = z[:len(t)] / np.abs(z).max() * e[:len(z)]
    h = sum(a * np.sin(2 * np.pi * k.j(f, .01) * t + k.r.uniform(0, 6)) for f, a in ((880, .5), (1318, .4), (1760, .3), (2637, .2))) * e * (.8 + .2 * np.sin(2 * np.pi * 23 * t)); return lbody(k, add((z, 0, .8), (h, 0, .34), (np.sin(2 * np.pi * 96 * t) * e, 0, .42), (k.burst(.05, 1200, 9000, lambda f: 1, lambda f: .008), 0, .4)), .14, .22, body=.4)
def fubukiaa(k):                                                         # sung Cryo tren noc: tieng nang luong truot xuong, sac, ket bang tieng bang vo
    return lbody(k, add((laser(k, 2900, 760, .22, .035, .08, .5, .45), 0, 1), (metal(k, (2350, 3320, 4710), .05, .2), .01, .3)), .2, .3, body=.5)
def cryofall(k):                                                         # dan Cryo lao xuong: rit truot xuong roi no bang, bang rao rao phu mat dat
    T = 2.2; t = t_(T); w = tone(T, 1500, 420, 1.1, 9) * np.clip(t / .5, 0, 1); a = k.sweep(T, lambda q, f: min(1, q / .8) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (3200 - 1000 * q)) / .6)**2)); return add((w * np.clip((T - t) / .05, 0, 1), 0, .16), (a / np.abs(a).max() * np.clip((T - t[:len(a)]) / .05, 0, 1), 0, .5))
def cryohit(k):
    z = k.sweep(1.7, lambda q, f: min(1, q / .01) * np.exp(-q / .42) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (1100 + 3000 * np.exp(-q / .2))) / 1.1)**2)); c = add(*[(metal(k, (k.r.uniform(1900, 3600), k.r.uniform(3700, 6200)), .03, .16), .05 + 1.1 * k.r.random()**1.6, k.r.uniform(.05, .2)) for _ in range(24)])
    return weigh(k, add((cannon(k, 1.15, .9, 2.2), 0, .6), (z / np.abs(z).max(), .01, 1), (c, .02, 1)), .42, 1.0, size=1.3, room=.26, drive=1.5)
def cryolaunch(k): return weigh(k, add((rocket(k, 1.5, 1250, 1.5, 1.2), 0, 1), (k.burst(1.2, 2500, 9000, lambda f: 1, lambda f: .3), .02, .3)), .4, .9)      # mot dan lon roi gian, hoi lanh xi theo
def rainlaunch(k):                                                       # Rocket Rain: sau qua roi gian noi nhau
    return add(*[(weigh(k, rocket(k, 1.0, 1450, 1.2, 1.1), .4, .6), i * .333, 1 - .04 * i) for i in range(6)])
def rainhit(k): return weigh(k, add((cannon(k, 1.0, .8, 2.6), 0, 1), (crack(.0014), 0, .5)), .52, .7, size=1.15, room=.22, drive=1.6)
def icebreak(k):                                                         # linh dong bang: nut rang rac roi vo vun nhu thuy tinh day
    c = add(*[(metal(k, (k.r.uniform(1500, 2900), k.r.uniform(3100, 5600), k.r.uniform(5800, 7800)), .035, .2), d, g) for d, g in [(0, .4), (.06, .3)] + [(.2 + .5 * k.r.random()**1.8, k.r.uniform(.2, .7)) for _ in range(16)]]); return weigh(k, add((k.burst(.05, 900, 8000, lambda f: 1, lambda f: .007), .2, 1), (c, 0, .9)), .1, .35, (.2,))
def halberd(k):                                                          # Halberd: ten lua roi ong sau canh, tieng bat nap dien roi rit; tram hon Bradley
    return weigh(k, add((rocket(k, .85, 1700, 1.05, 1.1), 0, 1), (metal(k, (520, 860, 1420), .03, .16), 0, .12)), .32, .58)
def tengu(k):                                                            # Tengu: hai qua tu hai vai noi nhau, sac va cao hon Halberd
    a = rocket(k, .75, 2250, .9, 1.25); return weigh(k, add((a, 0, 1), (rocket(k, .7, 2050, .9, 1), .085, .75)), .28, .52)
def tengugun(k):                                                         # tay phao nhieu nong cua Tengu khi cho linh sung: loat ngan day, dong co quay rit nhe
    h = [i * k.j(.05, .03) for i in range(6)]; return weigh(k, add(*[(shot(k, 420, .45, .15, 2.7, .12), q, 1 - .04 * i) for i, q in enumerate(h)], (tone(.4, 900, 1400, .1, .2), 0, .05)), .32, .46, h)
def fortress(k):                                                         # Pacific Battle Fortress: nong ngan o mui: no cut, day, vo thep lon vang theo
    return add((weigh(k, cannon(k, 1.2, .72, 3.1), .55, .72, size=1.3, room=.22, drive=1.85), 0, 1), (metal(k, (150, 262, 440, 700), .1, .5), .05, .16))
def tachira(k):                                                          # Tachira: phao gia toc nong dai, sau phat lien nhau: cu day dien tu sac o dau, than tram that ngan de tung phat van tach ro
    t = t_(.2); ray = np.sin(2 * np.pi * (1050 * t - 1500 * t**2)) * np.exp(-t / .055)
    return add((weigh(k, add((cannon(k, 1.08, .62, 3.0), 0, 1), (crack(.0010), 0, .9), (tone(.2, 210, 62, .035, .07), 0, .6)), .36, .5, size=1.2, room=.18, drive=1.8), 0, 1), (ray, .004, .16))
def tachiralock(k):                                                      # khoa muc tieu: ba tieng nac nhanh dan, tieng cuoi cao va ngan; em, khong rit
    beep = lambda f, T: tone(T, f, f, .1, T * .6, np.sin, .002) * np.minimum(1, (T - t_(T)) / .008); return k.reverb(add((beep(980, .06), 0, .5), (beep(980, .06), .34, .5), (beep(980, .06), .62, .5), (beep(1310, .05), .84, .55), (beep(1310, .05), 1.0, .55), (beep(1960, .16), 1.16, .6)), .3, .1, 3600)
def vulcan(k):                                                           # Vulcan: rocket to roi hop thep, tieng phut khan va dai hon Apocalypse; tam qua noi nhau thanh mot loat gam
    return weigh(k, add((rocket(k, 1.0, 1350, 1.25, 1.1), 0, 1), (tone(.3, 190, 64, .04, .1), 0, .6), (metal(k, (240, 410, 690), .05, .3), .0, .2)), .42, .62)
def sapsan(k):                                                           # Sapsan: rocket phut khoi ong phong khi may bay lao nhanh, gon va sac hon Vulcan; bon tieng noi nhau thanh mot loat
    return weigh(k, add((rocket(k, .8, 1800, 1.15, 1.2), 0, 1), (tone(.24, 230, 82, .03, .08), 0, .5), (metal(k, (410, 690, 1130), .03, .2), .0, .12)), .34, .6)
def vulcanhit(k):                                                        # rocket napalm cham dat: mot tieng bup ngan roi gio lua, nhe vi co tam qua lien nhau
    z = k.sweep(1.0, lambda t, f: min(1, t / .05) * np.exp(-max(0, t - .08) / .26) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (300 + 800 * np.exp(-t / .16))) / 1.2)**2))
    return weigh(k, add((cannon(k, .8, .7, 2.2), 0, .7), (z / np.abs(z).max(), .015, 1)), .46, .8, size=1.1, room=.2, drive=1.5)
def vulcanmode(k):                                                       # doi che do: kich thuy luc re len roi chot thep dap
    n = t_(.55); p = 2 * np.pi * np.cumsum(150 + 130 * n / .55) / SR; h = saw(p, 7) * np.clip(n / .05, 0, 1) * np.clip((.55 - n) / .06, 0, 1)
    return weigh(k, add((h, 0, .35), (k.burst(.55, 500, 5000, lambda f: (900 / f)**.5, lambda f: .3), 0, .22), (metal(k, (320, 530, 890, 1400), .06, .25), .54, 1), (metal(k, (260, 470), .05, .2), .62, .6)), .2, .5, (.54,))
def napalmblast(k):                                                      # Blast Runner: tieng phut xang chay, it dam, nhieu gio, lach tach ve cuoi
    z = k.sweep(1.7, lambda t, f: min(1, t / .06) * np.exp(-max(0, t - .1) / .5) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (260 + 900 * np.exp(-t / .22))) / 1.25)**2)); c = add(*[(k.burst(.03, 1400, 7000, lambda f: 1, lambda f: .004), .5 + .085 * i + k.r.uniform(0, .05), k.r.uniform(.05, .16)) for i in range(12)])
    return weigh(k, add((cannon(k, 1.15, 1.0, 2.4), 0, .8), (z / np.abs(z).max(), .02, 1), (c, 0, 1)), .5, 1.3, size=1.3, room=.24, drive=1.6)
def flamejet(k):                                                         # sung phun lua: tieng phut gio am, khong dam, lach tach nhe; ngan de noi lien thanh luong
    z = k.sweep(.62, lambda t, f: min(1, t / .035) * np.exp(-max(0, t - .22) / .12) * (np.exp(-.5 * (np.log2(np.maximum(f, 20) / (420 + 500 * np.exp(-t / .1))) / 1.1)**2) + .22 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / 3200) / .8)**2))); c = add(*[(k.burst(.02, 1600, 7000, lambda f: 1, lambda f: .003), .06 + .055 * i + k.r.uniform(0, .03), k.r.uniform(.04, .1)) for i in range(7)])
    return weigh(k, add((z / np.abs(z).max(), 0, 1), (c, 0, 1)), .3, .7, room=.12, drive=1.3)
def morzhfire(k):                                                        # phun lua doi tren xe: nhu flamejet nhung tram va day hon
    a = flamejet(k); return weigh(k, add((a, 0, 1), (tone(.5, 92, 60, .12, .16, saw), .01, .5), (k.burst(.5, 90, 700, lambda f: 1, lambda f: .16), .01, .6)), .5, .8, size=1.2, room=.14, drive=1.35)
def volt(k):                                                             # thuong Tesla: tach gat, tieng set hai nhip (tia chinh roi tia nhay), u dien ngan
    T = .42; t = t_(T); gate = np.repeat(k.r.random(int(T * 210) + 2) > .42, SR // 210)[:len(t)]; z = k.sweep(T, lambda q, f: min(1, q / .002) * np.exp(-q / .1) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (1300 + 4200 * np.exp(-q / .06))) / .75)**2)); n = min(len(z), len(gate)); z = z[:n] / np.abs(z).max() * (.3 + .7 * gate[:n]); hum = tone(T, 240, 120, .05, .11, saw)
    return weigh(k, np.tanh(1.6 * add((crack(.001), 0, 1.), (z, 0, 1.), (z, .085, .45), (hum, .002, .38), (shot(k, 260, .3, .2, 2.2, .1), 0, .4))), .36, .52, room=.18, drive=1.5)
def gridup(k):                                                           # Emergency Grid: ba cau dao dong lan luot, bien ap u len dan roi giu deu
    T = 1.5; t = t_(T); p = 2 * np.pi * np.cumsum(50 + 50 * np.clip(t / .7, 0, 1)**1.3) / SR; e = np.clip(t / .12, 0, 1) * np.where(t < .85, .35 + .65 * t / .85, np.exp(-(t - .85) / .3)); u = (saw(p) + .5 * saw(p * 2.01) + .25 * np.sin(p * 6)) * e * (1 + .15 * np.sin(2 * np.pi * 12 * t))
    dao = lambda: add((metal(k, (310, 640, 1240, 2300), .035, .25), 0, .9), (k.burst(.08, 1500, 9000, lambda f: 1, lambda f: .012), 0, .5), (tone(.2, 170, 60, .03, .06), 0, .8))
    return weigh(k, k.reverb(np.tanh(add((u, 0, .55), (dao(), .02, .8), (dao(), .30, .9), (dao(), .58, 1.1))), .6, .22, 3000), .34, .95, (.02, .30, .58))
def overload(k):                                                         # Tesla Overload: dien nap don len roi hai nhip set danh dong loat
    T = .55; t = t_(T); p = 2 * np.pi * np.cumsum(160 * 2**(3.2 * (t / T)**1.4)) / SR; nap = (np.sin(p) + .4 * saw(p * .5)) * (t / T)**1.5 * (1 + .3 * np.sin(2 * np.pi * 38 * t))
    return add((nap, 0, .45), (volt(k), .5, 1.), (volt(k), .66, .7))
def reinforce(k):                                                       # Armor Reinforcement: ba tam thep ap vao than xe lan luot, chot khoa, tieng rung ngan
    tam = lambda f, a: add((metal(k, (f, f * 1.72, f * 2.9, f * 4.3), .11, .4), 0, .8), (tone(.3, 150, 62, .035, .09), 0, .9), (k.burst(.09, 900, 7000, lambda f: 1, lambda f: .014), 0, .45))
    return weigh(k, k.reverb(add((tam(270, 1), .0, .7), (tam(330, 1), .19, .8), (tam(225, 1), .38, 1.1), (metal(k, (820, 1430, 2350), .03, .2), .56, .5)), .5, .2, 3000), .34, .8, (0, .19, .38))
def enchant(k):                                                         # Nuclear Enchantment: lo phan ung tang cong suat: u tram len dan, do phong xa don dap, mot nhip dam day o cuoi
    T = 1.5; t = t_(T); q = np.clip(t / 1.05, 0, 1); p = 2 * np.pi * np.cumsum(58 + 104 * q**1.8) / SR; e = np.where(t < 1.05, .2 + .8 * q**1.4, np.exp(-(t - 1.05) / .16)); u = (saw(p) + .6 * saw(p * 1.503) + .5 * np.sin(p * .5)) * e * (1 + .28 * np.sin(2 * np.pi * np.cumsum(7 + 22 * q) / SR))
    return weigh(k, np.tanh(1.2 * add((u, 0, .55), (geiger(k, T, lambda v: 14 + 60 * min(1, v / 1.05)), 0, .4), (cannon(k, .8, .7, 2.), 1.05, .7))), .4, 1., (1.05,), room=.2, drive=1.25)
def recruit(k):                                                         # Efficient Training: hoi trong tap hop ngan: day nhanh roi ba tieng dut
    d = lambda: add((k.burst(.13, 700, 7000, lambda f: (1600 / f)**.3, lambda f: .035), 0, .8), (tone(.14, 262, 176, .02, .05), 0, .9)); hits = [(i * .062, .30 + .045 * i) for i in range(9)] + [(.62, 1.), (.84, 1.), (1.06, 1.25)]
    return weigh(k, k.reverb(add(*[(d(), a, g) for a, g in hits]), .4, .16, 3600), .2, .7, (.62, .84, 1.06), room=.1)
def dronelaunch(k):                                                     # Nuclear Drones: may phong day, dong co canh quat nho ru len roi xa dan
    T = 1.7; t = t_(T); f = 82 + 92 * (1 - np.exp(-t / .3)) - 22 * np.clip((t - .7) / 1., 0, 1); e = np.clip(t / .12, 0, 1) * np.exp(-np.maximum(0, t - .55) / .5); m = lambda c: (saw(2 * np.pi * np.cumsum(f * c) / SR) + .5 * saw(2 * np.pi * np.cumsum(f * c * 2.01) / SR)) * e
    return weigh(k, add((k.burst(.5, 200, 4200, lambda f: (500 / f)**.4, lambda f: .11), 0, .9), (metal(k, (310, 560, 940), .05, .3), 0, .5), (m(1.), .05, .5), (m(1.043), .16, .42)), .42, 1.0, size=1.1, room=.18, drive=1.35)
def venom(k):                                                           # Venom Minibot: tia phong xa nho: bat lua nhanh, xeo manh, do phong xa lach tach; gon hon Strazh
    T = .5; t = t_(T); e = np.minimum(1, t / .008) * np.exp(-t / .15); p = 2 * np.pi * np.cumsum(k.j(260, .03) * (1 + 1.1 * np.exp(-t / .045))) / SR; h = (saw(p) + .5 * np.sin(p * 1.51)) * (1 + .35 * np.sin(2 * np.pi * k.j(41) * t)); z = k.sweep(T, lambda q, f: np.exp(-.5 * (np.log2(np.maximum(f, 20) / (1900 + 2400 * np.exp(-q / .05))) / .7)**2))
    return weigh(k, np.tanh(1.3 * add((h * e, 0, .5), (z / np.abs(z).max() * e, 0, .6), (geiger(k, .4, lambda q: 50), .04, .35), (shot(k, 330, .25, .15, 2.2, .1), 0, .35))), .3, .45, room=.12, drive=1.3)
def resist(k):                                                           # Resistance Training: trong tay go dap don, bon nhip roi hai nhip chac
    d = lambda f, q: add((tone(.26, f * 1.5, f, .02, .10), 0, 1), (k.burst(.05, 900, 5200, lambda f: (1400 / f)**.4, lambda f: .012), 0, .5)); H = [(0, 150, .9), (.17, 235, .55), (.27, 235, .6), (.42, 150, .9), (.59, 235, .55), (.69, 300, .7), (.86, 150, 1.1), (1.02, 150, 1.2)]
    return weigh(k, k.reverb(add(*[(d(k.j(f, .02), 1), a, g) for a, f, g in H]), .35, .14, 3200), .28, .6, (0, .42, .86, 1.02), room=.12)
def ambushup(k):                                                         # Ambush: la soat, khoa nong len dan, bup khoi nhe
    z = k.sweep(.5, lambda t, f: np.clip(t / .12, 0, 1) * np.exp(-max(0, t - .2) / .12) * (.6 + .4 * np.sin(2 * np.pi * 17 * t)) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / 3400) / .9)**2))
    return weigh(k, add((z / np.abs(z).max(), 0, .55), (metal(k, (1250, 2100, 3300), .022, .12), .40, .55), (metal(k, (900, 1500, 2600), .03, .16), .52, .8), (smokepop(k), .60, .6)), .26, .8, (.60,), room=.16)
def smokepop(k):                                                         # bom khoi: tieng bup duc roi khoi xi dai, khong phai tieng no
    z = k.sweep(1.6, lambda t, f: min(1, t / .06) * np.exp(-max(0, t - .1) / .55) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (1500 + 1700 * np.exp(-t / .3))) / 1.0)**2))
    return weigh(k, add((tone(.3, 210, 74, .03, .08), 0, .9), (k.burst(.2, 120, 1600, lambda f: 1, lambda f: .04), 0, .5), (z / np.abs(z).max(), .02, .55)), .34, 1.0, size=1.0, room=.16)
def napalmup(k):                                                         # Napalm Surge: van dau mo rit, dau chay, lua bat phut lon
    z = k.sweep(1.7, lambda t, f: (.18 * np.clip(t / .5, 0, 1) if t < .62 else np.exp(-(t - .62) / .42)) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (2600 if t < .62 else 320 + 900 * np.exp(-(t - .62) / .14))) / 1.15)**2))
    return weigh(k, add((metal(k, (410, 690, 1130), .04, .2), .02, .5), (z / np.abs(z).max(), 0, 1), (cannon(k, .8, .6, 2.), .62, .5)), .42, 1.0, (.62,), size=1.2, room=.2, drive=1.4)
def wallhit(k):                                                          # Wall Destroyer cham dich: cu no dam gon roi gach da do
    c = add(*[(k.burst(.10, 260, 3200, lambda f: (700 / f)**.5, lambda f: .022), .16 + .075 * i + k.r.uniform(0, .05), .8 * .84**i) for i in range(14)])
    return weigh(k, add((cannon(k, 1.4, 1.35, 2.7), 0, 1), (c, 0, .5), (metal(k, (300, 520, 860), .06, .3), .05, .1)), .58, 1.3, size=1.5, room=.3, drive=1.7)
def bunkerdrop(k):                                                       # khoi be tong cham dat: cu dam tram ngan, xich thep rung, bui roi
    return weigh(k, add((cannon(k, 1.25, .8, 1.8), 0, .9), (metal(k, (240, 410, 690, 1180), .09, .5), .03, .4), (metal(k, (520, 930, 1490), .05, .3), .19, .22), (k.burst(.4, 300, 2600, lambda f: 1, lambda f: .1), .05, .35)), .5, 1.0, size=1.3, room=.24, drive=1.5)
def sentry(k): return weigh(k, add((shot(k, 470, .50, .15, 2.4, .12), 0, 1), (shot(k, 520, .47, .15, 2.4, .12), .055, .85), (shot(k, 490, .48, .15, 2.4, .12), .11, .8)), .34, .42, (0, .055, .11))      # cap dai lien doi: ba phat gat, khan
def helion(k):                                                           # Helion Rifle: lo phan ung hit mot nhip, tia sang gat, duoi hai not lech nhau nghe la tai
    t = t_(.06); up = np.sin(2 * np.pi * (900 * t + 9000 * t**2)) * (t / .06)**1.4; b = lbody(k, laser(k, 2950, 520, .42, .045, .11, .6, .30), .30, .46, body=.6)
    odd = add(*[(tone(.34, k.j(f, .01), k.j(f * .82, .01), .12, .09, att=.001), 0, .5) for f in (740, 1047)]); return add((up, 0, .13), (b / np.abs(b).max(), .045, 1), (odd, .05, .22))

def lhit(k):                                                             # kim loai bi dot: mot tieng xeo ngan, tach nhe
    T = .26; z = k.sweep(T, lambda t, f: min(1, t / .003) * np.exp(-t / .07) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (3600 - 1500 * t / T)) / .8)**2)); return weigh(k, add((z / np.abs(z).max(), 0, 1), (k.burst(.05, 900, 7000, lambda f: 1, lambda f: .012), 0, .6), (metal(k, (900, 1450, 2300), .03, .2), .004, .12)), .2, .28)
def ldeath(k):                                                           # xeo dai roi vo vun thanh tro
    T = .7; t = t_(T); z = k.sweep(T, lambda q, f: min(1, q / .01) * np.exp(-q / .22) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (4200 * np.exp(-q / .5))) / .9)**2)); c = add(*[(k.burst(.03, 1200, 6500, lambda f: 1, lambda f: .006), .16 + .045 * i, .5 * .86**i) for i in range(9)]); return weigh(k, add((z / np.abs(z).max(), 0, 1), (c / np.abs(c).max(), 0, .45)), .25, .7)

def prismlance(k):                                                      # tinh the nap mot nhip roi phat tia manh; duoi la tieng ngan cua thuy tinh
    t = t_(.10); up = np.sin(2 * np.pi * (520 * t + 5200 * t**2)) * (t / .10)**1.5
    ring = add(*[(tone(.55, k.j(f, .01), k.j(f, .01), .3, .15 / (1 + i * .5), att=.001), 0, .5 / (1 + i)) for i, f in enumerate((1318, 1976, 2637, 3951))])
    b = lbody(k, laser(k, 2100, 420, .5, .05, .12, .5, .26), .30, .5, body=.55); return add((up, 0, .16), (b / np.abs(b).max(), .085, 1), (ring, .095, .20))
def chronobeam(k):                                                      # tia lanh: tieng rit trong nhu thuy tinh cang, duoi vo thanh bang vun
    ice = [(tone(.09, k.j(f, .12), k.j(f, .12) * .97, .02, .028, att=.0006), .10 + i * .021 + k.r.uniform(0, .012), .5 / (1 + i * .16)) for i, f in enumerate((3300, 4150, 2850, 4700, 3700, 5200, 4300))]
    b = lbody(k, laser(k, 2500, 640, .42, .09, .13, .3, .42), .26, .48, body=.5); return add((b / np.abs(b).max(), 0, 1), *[(x, d, g * .34) for x, d, g in ice])
def chronoerase(k):                                                     # nang luong bi hut nguoc vao, nghen lai roi "bup" bien mat
    T = .62; t = t_(T); u = t / T; hum = (np.sin(2 * np.pi * np.cumsum(110 + 760 * u**2.4) / SR) + .45 * np.sin(2 * np.pi * np.cumsum(166 + 1150 * u**2.4) / SR)) * u**1.3 * (.7 + .3 * np.sin(2 * np.pi * np.cumsum(9 + 30 * u) / SR)); air = k.burst(T, 700, 5200, lambda f: 1, lambda f: .2)[::-1]
    pop = add((tone(.4, 420, 44, .035, .11), 0, 1), (tone(.5, 1240, 1236, .02, .16), .01, .16)); return weigh(k, k.reverb(np.tanh(1.2 * add((hum, 0, .55), (air / np.abs(air).max(), 0, .4), (pop, T - .01, 1))), .45, .22, 4200), .30, .5, (T,))
def chronomend(k):                                                      # hai not am trong tho nhe, nho hon tieng sung
    n = lambda f, d: (tone(.6, f, f, .02, .2, att=.012) + .25 * tone(.6, 2 * f, 2 * f, .02, .12, att=.012), d, .7); return k.reverb(add(n(587, 0), n(880, .09), (k.burst(.4, 2500, 7000, lambda f: 1, lambda f: .14), .02, .06)), .5, .3, 4600)
def bombdrop(k):                                                          # chot nha bom, roi tieng rit tut dan theo qua bom
    T = 1.0; f0 = k.j(1500, .05); t = t_(T); w = 2 * np.pi * np.cumsum(f0 * np.exp(-t * .75)) / SR; env = np.minimum(1, t / .12) * np.clip((T - t) / .5, 0, 1)
    whis = (np.sin(w) + .3 * np.sin(2.01 * w)) * env * (1 + .15 * np.sin(2 * np.pi * 9 * t)); air = k.sweep(T, lambda q, f: min(1, q / .1) * np.exp(-q / .5) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (1300 * np.exp(-q * .8))) / .8)**2)); air /= np.abs(air).max()
    return weigh(k, add((metal(k, (310, 560, 940), .035, .2), 0, .55), (k.burst(.12, 120, 2400, lambda f: (250 / f)**.5, lambda f: .02), 0, .5), (whis, .06, .22), (air, .05, .75)), .30, .6, room=.14)

def scan(k):                                                             # nap nang luong tu quy dao roi xung "ping" quet ra
    t = t_(1.5); up = np.sin(2 * np.pi * (180 * t + 420 * t**2)) * np.clip(t / .35, 0, 1) * np.exp(-np.maximum(0, t - .35) / .03) * .5
    ping = add(*[(tone(1.1, f, f * .985, .3, .28, np.sin, .002), 0, g) for f, g in ((1180, 1), (1774, .4), (2362, .22))])
    blip = add(*[(tone(.05, k.j(f), f, .1, .02), i * .07, .35) for i, f in enumerate((2100, 2650, 2100, 3150, 2650))])
    return k.reverb(np.tanh(1.3 * add((up, 0, .8), (ping, .37, .8), (tone(.5, 260, 90, .06, .12), .37, .6), (blip, .55, .5))), .9, .35, 4000)
def mark(k):                                                             # ba tieng khoa muc tieu, roi tia chieu xuong
    beep = lambda f, T: tone(T, f, f, .1, T * .7, saw, .001) * np.minimum(1, (T - t_(T)) / .006)
    lock = add((beep(1050, .055), 0, .6), (beep(1050, .055), .11, .6), (beep(1400, .055), .22, .6), (beep(2100, .22), .33, .7))
    return k.reverb(np.tanh(1.3 * add((lock, 0, 1), (laser(k, 3200, 260, .5, .06, .12, .7, .5), .36, .7))), .6, .2, 3500)
def heal(k):                                                             # may hoi mau: ba not am di len tren nen u diu, khong gat
    n = lambda f, T: tone(T, f, f, .02, T * .45) + .35 * tone(T, 2 * f, 2 * f, .03, T * .3) + .12 * tone(T, 3 * f, 3 * f, .03, T * .2)
    T = .62; t = t_(T); hum = (np.sin(2 * np.pi * 110 * t) + .5 * np.sin(2 * np.pi * 220.7 * t)) * np.sin(np.pi * t / T)**1.2 * (1 + .25 * np.sin(2 * np.pi * 11 * t))
    return k.reverb(np.tanh(add((hum, 0, .55), (n(440, .22), 0, .5), (n(554, .22), .09, .5), (n(659, .36), .18, .6), (k.burst(.4, 1500, 6000, lambda f: 1, lambda f: .12), 0, .04))), .5, .25, 4200)
def krotweld(k):                                                         # tia han cua Krot: tieng u dien am, lach tach tia lua nho, khong gat vi lap lai lien tuc
    T = .7; t = t_(T); e = np.clip(t / .05, 0, 1) * np.clip((T - t) / .25, 0, 1); hum = (np.sin(2 * np.pi * 98 * t) + .6 * np.sin(2 * np.pi * 196.6 * t) + .35 * np.sin(2 * np.pi * 392 * t + 2 * np.sin(2 * np.pi * 6 * t))) * e * (1 + .3 * np.sin(2 * np.pi * 24 * t))
    tia = [(k.burst(.05, 2200 + 500 * (i % 3), 7000, lambda f: 1, lambda f: .012), q, .16) for i, q in enumerate((.03, .1, .15, .24, .3, .41, .47))]
    return k.reverb(np.tanh(add((hum, 0, .5), *tia, (tone(.2, 660, 880, .03, .1), 0, .16))), .35, .2, 5200)
def rewind(k):                                                           # tieng hut nguoc dang len, roi ba not am di len
    T = .75; t = t_(T); up = (t / T)**2.2; x = (np.sin(2 * np.pi * np.cumsum(180 + 720 * up) / SR) * .6 + .3 * np.sin(2 * np.pi * np.cumsum(361 + 1440 * up) / SR)) * up; n = lambda f, T: tone(T, f, f, .02, T * .45) + .3 * tone(T, 2 * f, 2 * f, .03, T * .3)
    return k.reverb(np.tanh(add((x, 0, .7), (k.burst(.7, 900, 5000, lambda f: 1, lambda f: .3)[::-1], .02, .12), (n(523, .3), .74, .6), (n(659, .3), .83, .6), (n(784, .5), .92, .7))), .6, .28, 4200)
def shieldup(k):                                                         # vom khien dung len: hai not thuy tinh nang dan, cu dap tram khi khep vom, tieng o nho
    T = 1.5; t = t_(T); u = np.clip(t / .5, 0, 1); f = 180 + 260 * u**1.6; p = 2 * np.pi * np.cumsum(f) / SR; e = np.clip(t / .08, 0, 1) * np.where(t < .5, .35 + .65 * u, np.exp(-(t - .5) / .42)); x = (np.sin(p) + .5 * np.sin(1.5 * p + .4) + .28 * np.sin(3.01 * p)) * e * (1 + .18 * np.sin(2 * np.pi * 17 * t))
    tick = add(*[(tone(.12, k.j(2100 + 130 * i, .04), 1500, .02, .025), .05 + .045 * i, .16) for i in range(10)]); return weigh(k, k.reverb(np.tanh(add((x, 0, .9), (tick, 0, 1), (tone(.6, 150, 46, .05, .16), .48, 1.1), (k.burst(.4, 900, 6000, lambda f: 1, lambda f: .09), .48, .25))), .8, .3, 3600), .30, .9, (.0, .48))
def shieldoff(k):                                                        # khien tat: not truot xuong va vun roi thua dan
    T = 1.1; t = t_(T); p = 2 * np.pi * np.cumsum(430 * np.exp(-t / .7) + 60) / SR; x = (np.sin(p) + .45 * np.sin(1.5 * p)) * np.exp(-t / .34) * np.clip(t / .02, 0, 1); q = [k.r.uniform(.02, .7) for _ in range(12)]
    return weigh(k, k.reverb(add((x, 0, .9), *[(tone(.1, k.j(2600, .2), 1700, .02, .022), z, .15 * (1 - z)) for z in q]), .7, .28, 3600), .18, .7, (0,))
def overdrive(k):                                                        # dong co rong hai nhip len so roi vut di: khong co tieng dong ho, de tai phan biet voi rewind
    def rev(T, f0, f1): t = t_(T); p = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * (t / T)**.7) / SR; return (saw(p) + .6 * saw(p * 1.505) + .5 * np.sin(p * .5)) * np.minimum(1, t / .02) * np.minimum(1, (T - t) / .04) * (1 + .25 * np.sin(2 * np.pi * 31 * t))
    whoosh = k.burst(.7, 500, 3800, lambda f: 1, lambda f: .28)
    return k.reverb(np.tanh(1.3 * add((rev(.24, 58, 150), 0, .6), (rev(.5, 84, 250), .25, .75), (tone(.3, 130, 48, .05, .1), .25, .9), (whoosh, .42, .5))), .45, .2, 3400)
def skylaunch(k):                                                       # ray dien tu nap roi phong, dong co drone vut di
    t = t_(.42); hum = np.sin(2 * np.pi * (90 * t + 620 * t**2)) * np.clip(t / .3, 0, 1) * np.clip((.42 - t) / .02, 0, 1)
    return weigh(k, k.reverb(np.tanh(1.3 * add((hum, 0, .5), (metal(k, (410, 690, 1230), .05, .2), .40, .35), (tone(.3, 240, 60, .05, .1), .40, .8), (rocket(k, 1.0, 3000, 1.2, .8), .41, .9))), .6, .18, 3800), .32, .6, (.41,), 1.2)
def skybomb(k):                                                         # tia tu nap roi no tram
    return weigh(k, k.reverb(np.tanh(1.3 * add((laser(k, 2600, 180, .5, .07, .14, .7, .5), 0, .8), (tone(.7, 120, 34, .08, .22), .10, 1), (k.burst(.6, 60, 1500, lambda f: (300 / f)**.5, lambda f: .16), .10, .8))), .7, .2, 3200), .55, .95, size=1.4, room=.24, drive=1.7)

def engine(k, idle, rev, T=2.6, whine=None, tracks=0, rough=.35, dark=700):
    """xe khoi dong chay: vong may len ga roi troi ra xa. idle, rev = nhip no (Hz); whine = tua bin hoac mo to dien (Hz dau, Hz dinh, do lon)"""
    t = t_(T); n = len(t); idle, rev = k.j(idle, .05), k.j(rev, .05); up = np.clip(t / .55, 0, 1)**1.4; g = up * (1 - .25 * np.clip((t - .9) / 1.2, 0, 1))
    f0 = idle + (rev - idle) * g; r = np.convolve(k.r.standard_normal(n + 2000), np.ones(2001) / 2001**.5, 'valid')[:n]; ph = 2 * np.pi * np.cumsum(f0 * (1 + .012 * r)) / SR
    x = sum(np.sin(i * ph + k.r.uniform(0, 6)) * (1 / i**.75) * (1 + .35 * np.sin(ph / 2 * (i % 3 + 1) / 2)) for i in range(1, 15))
    x += rough * 5 * np.convolve(k.r.standard_normal(n + 60), np.hanning(61) / 5, 'valid')[:n] * np.clip(np.sin(ph), 0, 1)**2          # hoi xa phut theo nhip no
    F = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR); x = np.fft.irfft(F / (1 + (f / dark)**2.6)**.5 * hipass(f, 38), n); x /= np.abs(x).max()
    bed = k.sweep(T, lambda q, f: (np.maximum(f, 100) / 600)**-.8 * (f > 250)); bed = np.pad(bed, (0, max(0, n - len(bed))))[:n]; x += .22 * bed / np.abs(bed).max()                    # hoi gio va tieng lop, xich tren dat
    if whine:
        a, b, v = whine; w = 2 * np.pi * np.cumsum(k.j(a, .03) + (b - a) * np.clip(t / 1.1, 0, 1)**.7) / SR; air = k.sweep(T, lambda q, f: np.exp(-.5 * (np.log2(np.maximum(f, 20) / (500 + 900 * min(1, q))) / 1.1)**2)); air /= np.abs(air).max()
        x += v * (np.sin(w) + .5 * np.sin(1.507 * w) + .3 * np.sin(2.02 * w)) * .3 + v * 1.6 * air
    if tracks:                                                          # xich: tieng leng keng deu, nhanh dan theo xe
        q, u = .12, []
        while q < T - .3: z = k.r.uniform(.72, 1.35); u.append((metal(k, [z * k.j(h, .15) for h in (240, 410, 730, 1350, 2400)], .022, .1) + .5 * k.burst(.1, 350, 5000, lambda f: 1, lambda f: .012), q, k.j(1, .45))); q += k.j(.135 - .055 * min(1, q / .9), .12)
        c = add(*u)[:n]; x[:len(c)] += tracks * c / np.abs(c).max()
    env = np.clip(t / .5, 0, 1)**1.2 * np.where(t < 1.0, 1, np.exp(-(t - 1.0) / .62)) * np.clip((T - t) / .25, 0, 1)
    return np.tanh(1.3 * x * env / np.abs(x * env).max())

def m_bulldog(k): return engine(k, 26, 52, tracks=.6)
def m_abrams(k): return engine(k, 22, 40, 3.0, (780, 1750, .24), .55, .5, 620)          # tua bin khi: gio va tieng rit, khong phai tieng no phut
def m_rhino(k): return engine(k, 19, 37, 2.9, tracks=.75, rough=.6, dark=560)              # may dau V12 lon: no phut cham va nang
def m_jaguar(k): return engine(k, 23, 47, 2.6, tracks=.65, rough=.55, dark=680)            # may dau nhe hon, vong nhanh, xich lach cach
def m_bogatyr(k): return engine(k, 20, 40, 2.9, (330, 640, .10), .7, .5, 580)             # may dau V12 co tang ap, xich nang
def m_apoc(k): return engine(k, 15, 29, 3.2, tracks=1.0, rough=.7, dark=460)               # hai may dau ghep: cham, tram, bon cum xich nghien dat
def m_miner(k): return engine(k, 16, 27, 2.9, tracks=.8, rough=.5, dark=480)             # xe dao quang: may to chay cham, thung rong rung
def twin23(k):                                                           # hai nong 23 mm ban xen ke: nhip day, sau hon dai lien, vo dan roi leng keng
    h = [i * k.j(.076, .03) for i in range(5)]
    return weigh(k, add(*[(shot(k, 330 if i % 2 else 295, .42, .22, 3., .16), q, 1 - .05 * i) for i, q in enumerate(h)], (metal(k, (1350, 2250, 3100), .02), .46, .07)), .36, .5, h, size=1.05)
def m_groza(k): return engine(k, 17, 34, whine=(260, 720, .34), tracks=.5, rough=.3, dark=620)                                                     # may dau keo may phat, mo to dien hu len
def m_medved(k): return engine(k, 24, 50, 2.6, tracks=.4, rough=.6, dark=760)               # may dau xe tai quan su, xich nhe hon xe tang
def m_morzh(k): return engine(k, 21, 44, 2.9, tracks=.55, rough=.55, dark=560)               # may lon, xich nang, tram hon Medved
def m_lancer(k): return engine(k, 24, 48, 2.6, (380, 900, .20), .55, .4, 700)               # diesel lai dien: mo to u nhe len theo vong
def m_mizuchi(k): return engine(k, 22, 45, 2.7, (300, 560, .22), .5, .35, 640)            # tua bin va may bom nuoc, bon cum xich nhe
def m_arashi(k): return engine(k, 17, 31, 3.0, (220, 430, .16), .85, .55, 520)            # phao tu hanh nang, bon cum xich
def m_halberd(k): return engine(k, 27, 60, 2.6, rough=.65, dark=980)                       # diesel lon, tam banh lop
def m_fortress(k): return engine(k, 15, 27, 3.2, (170, 330, .14), 1.0, .65, 450)          # hai may lon, xich rong
def m_fubuki(k): return engine(k, 28, 58, 2.5, (520, 1180, .34), .5, .25, 900)             # mo to dien banh khong truc: tieng u dien tu len dan, it no may
def m_kagami(k):                                                         # bon canh quat nho lech nhip: vo ve cao, lap khong moi noi
    T = 2.; N = int(SR * T); t = np.arange(N) / N; f = np.fft.rfftfreq(N, 1 / SR); x = np.fft.irfft((np.maximum(f, 20) / 900)**-.5 / (1 + (f / 4200)**4)**.5 * (f > 200) * np.exp(1j * k.r.uniform(0, 2 * np.pi, len(f))), N); x /= np.abs(x).max()
    y = x * .35 + sum(a * np.sin(2 * np.pi * round(h * i * T) * t + k.r.uniform(0, 6)) for h, a0 in ((186, .3), (193, .26), (201, .24), (178, .22)) for i, a in ((1, a0), (2, a0 * .7), (3, a0 * .5), (5, a0 * .25))); c = np.abs(y[2::2] - y[:-2:2]) + .3 * np.abs(y[2::2]); return np.roll(y, -2 * (int(np.argmin(c)) + 1))      # cat vong o cho song phang nhat
def laegis(k):                                                          # Aegis AI Tank: laser nang hai vai ban so le, tram hon Abrams, co tieng nap dien ngan truoc khi phong
    return lbody(k, add((laser(k, 1700, 165, .62, .06, .17, .8, .36), .03, 1), (tone(.10, 260, 620, .07, .03), 0, .22)), .44, .66, (.03,), .78)
def aegismsl(k): return weigh(k, add((rocket(k, .8, 1750, .95, 1.1), 0, 1), (metal(k, (470, 790, 1300), .03, .16), 0, .14)), .32, .56)          # ba ong phong truoc nguc bat nap roi rit len
def m_aegis(k): return engine(k, 18, 32, 3.0, (240, 520, .22), .9, .4, 540)                # mo to dien tren hai cum xich doc lap: u tram, it no may
def hwarang(k):                                                         # sung phong luu o quay: tieng "thup" rong ngan, tach co ngay sau
    hollow = sum(tone(.35, f * 1.3, f, .025, .075 / i**.7) / i for i, f in ((1, k.j(172)), (2, k.j(355)), (3, k.j(590))))
    return weigh(k, add((k.reverb(np.tanh(1.8 * add((hollow, 0, 1), (k.burst(.25, 110, 5200, lambda f: (200 / f)**.6, lambda f: .045 * (200 / f)**.5), 0, .5), (crack(.0014), 0, .5))), .35, .14, 1700), 0, 1), (metal(k, (980, 1640, 2600), .018, .05), .13, .12)), .34, .4)
def hwaranghit(k): return weigh(k, add((cannon(k, .8, .5, 2.6), 0, 1), (metal(k, (620, 1100, 1900), .03, .12), .03, .07)), .4, .5, size=.9)       # 40 mm cham dat: no gon, manh vo nho
def m_tengu(k):                                                          # nguoi may cat buoc: mo to khop rit len xuong, ban chan thep dap hai nhip
    w = lambda a, b: tone(.34, a, b, .12, .3, saw, .05); d = lambda g: weigh(k, add((k.burst(.3, 50, 900, lambda f: 1, lambda f: .04), 0, 1), (metal(k, (210, 350, 590), .06, .3), .004, .4)), .5, .3, size=1.1, room=.12)
    return add((w(240, 420), 0, .22), (d(1), .27, 1), (w(420, 260), .42, .2), (w(260, 440), .56, .22), (d(1), .84, .9), (w(440, 240), .98, .16))
def m_bradley(k): return engine(k, 31, 66, 2.4, tracks=.5, rough=.4)
def m_humvee(k): return engine(k, 36, 88, 2.3, rough=.8, dark=1500)                      # V8 dau, banh lop, khong co xich
def m_hayate(k): return engine(k, 26, 60, 2.2, (620, 1180, .3), .15, .25, 900)           # bon mo to dien trong banh: rit cao, nhe
def m_radartruck(k): return engine(k, 31, 72, 2.5, rough=.6, dark=1200)                 # diesel tua bin nho, banh lop; em va tram hon Humvee
def m_linebacker(k): return engine(k, 28, 58, 2.6, (420, 640, .10), .55, .35)
def m_skyhammer(k): return engine(k, 20, 36, 3.1, (260, 520, .22), .42, .4, 520)        # xe nang, mo to dien nap may phong
def m_colibri(k):
    """hai dong co piston nho lech nhip nhau, canh quat ngan dap nhanh: tieng vo ve gion, lap khong moi noi"""
    T = 2.4; N = int(SR * T); t = np.arange(N) / N; f = np.fft.rfftfreq(N, 1 / SR); w = (np.maximum(f, 20) / 300)**-.9 / (1 + (f / 3200)**4)**.5 * (f > 60); x = np.fft.irfft(w * np.exp(1j * k.r.uniform(0, 2 * np.pi, len(f))), N); x /= np.abs(x).max()
    no = lambda h, a, s: a * np.maximum(0, np.sin(2 * np.pi * round(h * T) * t + s))**6; e = no(54, 1, 0) + no(57.5, .8, 1.3); c = sum(a * np.sin(2 * np.pi * round(108 * i * T) * t + k.r.uniform(0, 6)) for i, a in ((1, .30), (2, .2), (3, .12), (5, .06)))
    y = np.tanh(1.3 * (x * (.25 + .75 * e) + c * (.7 + .3 * np.sin(2 * np.pi * round(3.5 * T) * t)))); return np.roll(y, -int(np.argmin(np.abs(np.diff(y)) + np.abs(y[1:]))) - 1)      # bat dau o cho song phang nhat de diem noi khong lach cach
def colibri(k):                                                         # hai sung 14,5 mm ban so le: hai cu tram gon, vo dan leng keng
    h = (0, .062); return weigh(k, add(*[(shot(k, (330, 300)[i], .4, .22, 2.9, .17), q, (1, .92)[i]) for i, q in enumerate(h)], (metal(k, (1500, 2550), .012), .2, .05)), .38, .5, h, size=1.1)
def m_gunship(k):
    """hai dong co ong: on gio va tieng rit tua bin, lap khong moi noi (pho roi rac, moi tan so la boi cua 1 / do dai)"""
    N = int(SR * 2.4); f = np.fft.rfftfreq(N, 1 / SR); w = (np.maximum(f, 20) / 160)**-1.05 / (1 + (f / 2600)**4)**.5 * (f > 38); w += .55 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / 620) / .22)**2) + .28 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / 1240) / .12)**2)
    x = np.fft.irfft(w * np.exp(1j * k.r.uniform(0, 2 * np.pi, len(f))), N); x /= np.abs(x).max(); t = np.arange(N) / N; c = lambda h, a: a * np.sin(2 * np.pi * round(h * 2.4) * t + k.r.uniform(0, 6))
    return x * (.86 + .14 * np.sin(2 * np.pi * 31 * t)) + c(58, .22) + c(61, .18) + c(622, .05) + c(634, .05) + c(1262, .025)
def gunship(k):                                                          # lang kinh sac nhanh roi phat tia day: nang hon Prism Trooper, van ngan nhu thuy tinh
    t = t_(.12); up = np.sin(2 * np.pi * (300 * t + 3600 * t**2)) * (t / .12)**1.6
    ring = add(*[(tone(.7, k.j(f, .01), k.j(f, .01), .3, .20 / (1 + i * .5), att=.001), 0, .5 / (1 + i)) for i, f in enumerate((880, 1318, 1976, 2637))])
    b = lbody(k, laser(k, 1700, 210, .62, .07, .18, .7, .30), .36, .62, body=.7); return add((up, 0, .13), (b / np.abs(b).max(), .10, 1), (ring, .12, .15))
def geiger(k, T, rate):                                                 # tieng do phong xa: cu tach kho, roi rac ngau nhien, mat do doi theo thoi gian
    n = int(T * SR); x = np.zeros(n + 900); i = 0; c = np.sin(2 * np.pi * 2900 * t_(.006)) * np.exp(-t_(.006) / .0009)
    while i < n: x[i:i + len(c)] += c * k.r.uniform(.4, 1); i += 1 + int(k.r.exponential(1 / rate(i / SR)) * SR)
    return x[:n]
def liqbeam(k):                                                         # tia phong xa: nap tram, luong tia rung khan, do phong xa lach tach tat dan
    T = .55; t = t_(T); wob = 1 + .35 * np.sin(2 * np.pi * k.j(31) * t); b = tone(T, k.j(330), 118, .10, .17, saw, .012) * wob; z = k.sweep(T, lambda q, f: min(1, q / .02) * np.exp(-q / .15) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (700 + 1900 * np.exp(-q / .09))) / .9)**2))
    return weigh(k, np.tanh(1.5 * add((b, 0, .8), (z / np.abs(z).max(), 0, .75), (tone(T, 74, 58, .1, .2, att=.01), 0, .6), (geiger(k, .5, lambda q: 95 * np.exp(-q / .22) + 6), .05, .38))), .42, .62, room=.16, drive=1.4)
def strazh(k):                                                          # tia phong xa dot lien tuc (y tu Shadray Torch Tank): bat lua nhanh, u dien rung, hoi phut deu, do phong xa lach tach. Moi phat goi mot lan, Limit chan bot nen thanh tieng noi dai
    T = 1.15; t = t_(T); e = np.minimum(1, t / .035) * np.clip((T - t) / .34, 0, 1)**1.3; f = k.j(118, .02) * (1 + .5 * np.exp(-t / .05)); p = 2 * np.pi * np.cumsum(f) / SR
    h = (saw(p) * .6 + saw(p * 1.507) * .35 + np.sin(p * .5) * .5) * (1 + .32 * np.sin(2 * np.pi * k.j(27) * t)); z = k.sweep(T, lambda q, f: np.exp(-.5 * (np.log2(np.maximum(f, 20) / (1500 + 1500 * np.exp(-q / .06))) / .75)**2)); z = z / np.abs(z).max() * (1 + .25 * np.sin(2 * np.pi * k.j(27) * t + 1))
    return weigh(k, np.tanh(1.3 * add((h * e, 0, .55), (z * e, 0, .55), (geiger(k, 1., lambda q: 46), .05, .30))), .45, .5, room=.12, drive=1.2)
def liqfield(k):                                                        # cam may xuong dat: tieng thep, u dien leo len, do phong xa dap don dap
    T = 1.5; t = t_(T); e = np.minimum(1, t / .5) * np.exp(-np.maximum(0, t - .7) / .28); p = 2 * np.pi * np.cumsum(62 + 96 * np.minimum(1, t / .7)**1.6) / SR; h = (saw(p) + .5 * np.sin(p * 2.01)) * e * (1 + .3 * np.sin(2 * np.pi * 13 * t))
    z = k.sweep(T, lambda q, f: np.sin(np.pi * min(1, q / 1.3))**1.5 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (500 + 1300 * min(1, q / .7))) / .8)**2))
    return k.reverb(add((metal(k, (260, 470, 820, 1390), .06, .3), 0, .55), (tone(.2, 120, 60, .03, .06), 0, .8), (h, .04, .62), (z / np.abs(z).max(), .04, .4), (geiger(k, 1.3, lambda q: 14 + 150 * min(1, q / .6)**2 * np.exp(-max(0, q - .8) / .2)), .08, .42)), .5, .16, 3000)
def refract(k):                                                          # man khuc xa mo ra: chum am pha le trai len, khong co tieng no
    o = [(tone(1.1, k.j(f, .004), k.j(f, .004), .3, .42, att=.02), .055 * i, .5) for i, f in enumerate((523, 784, 1046, 1568))]; s = k.sweep(1., lambda q, f: np.sin(np.pi * min(1, q / .9))**2 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (500 + 2600 * q)) / .45)**2))
    return k.reverb(add(*o, (s / np.abs(s).max(), 0, .5), (tone(.5, 150, 70, .08, .16, att=.01), 0, .5)), .5, .2, 4200)
def hurt(k):                                                                             # xe trung dan nang: no duc, vo thep rung, manh vo roi
    x = add((np.tanh(2 * k.burst(.5, 70, 6000, lambda f: 1 / (1 + (np.log2(f / 260) / 1.6)**2), lambda f: .05 * (200 / f)**.5)), 0, 1), (metal(k, (180, 310, 545, 890, 1490), .09, .5), .01, .8), *[(metal(k, (900, 1700, 2900), .02), q, k.r.uniform(.08, .22)) for q in np.sort(k.r.uniform(.15, .7, 6))])
    return weigh(k, x, .42, .5)
def hurtsv(k):                                                                           # xe Xo Viet trung dan nang: thep day, no tram hon, rung lau hon, it manh vun
    x = add((np.tanh(2.3 * k.burst(.6, 55, 4200, lambda f: 1 / (1 + (np.log2(f / 190) / 1.5)**2), lambda f: .06 * (170 / f)**.5)), 0, 1), (metal(k, (120, 205, 365, 610, 1040), .15, .7), .012, .85), *[(metal(k, (640, 1210, 2050), .03), q, k.r.uniform(.07, .18)) for q in np.sort(k.r.uniform(.18, .8, 4))])
    return weigh(k, x, .46, .55)

LOOP = 'Control=loop\nPriority=low'
MOVE = 'Control=random predelay\nDelay=0 400\nPriority=low'
#        ten trong INI           ham       file   so bien the, am luong INI, so tieng cung luc, lech cao do %, dong INI them
def spetsrifle(k):                                                     # Spetsnaz: sung truong tran giam nay nong, khuc va day, khoa nong thep gat theo sau
    return add((shot(k, 390, .42, .2, 2.4, .16), 0, 1), (metal(k, (740, 1310, 2150), .016, .07), .035, .14))
def spetsthrow(k):                                                     # rut chot (keng nho) roi vung tay: vai sot, gio luot
    w = k.sweep(.34, lambda t, f: np.sin(np.pi * min(1, t / .3))**2 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (700 + 1500 * t)) / .8)**2)); return add((metal(k, (2300, 3650, 5200), .02, .12), 0, .55), (w / np.abs(w).max(), .1, .8), (metal(k, (1500, 2600), .015, .08), .06, .25))
def spetsblast(k):                                                     # luu dan manh: no danh, ngan, manh thep rao rao
    c = add(*[(k.burst(.03, 1800, 8000, lambda f: 1, lambda f: .004), .08 + .045 * i + k.r.uniform(0, .03), k.r.uniform(.04, .12)) for i in range(8)]); return add((weigh(k, add((cannon(k, .85, .6, 2.8), 0, 1), (crack(.0013), 0, .8)), .44, .55, size=1., room=.18), 0, 1), (c, 0, 1))
def breacher(k):                                                       # Rad Breacher: tieng shotgun mang them luong phong xa rit xuong, do phong xa lach tach roi len dan
    g = k.sweep(.4, lambda t, f: min(1, t / .008) * np.exp(-t / .1) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (500 + 1700 * np.exp(-t / .07))) / .8)**2)); return add((shotgun(k), 0, 1), (g / np.abs(g).max(), .004, .34), (tone(.3, 520, 150, .06, .09, saw, .004), 0, .12), (geiger(k, .4, lambda q: 70 * np.exp(-q / .16) + 5), .06, .22))
def sasmp5(k):                                                         # MP5 giam thanh: hoi phut am, khoa nong lach cach ro hon tieng no
    p = k.burst(.13, 240, 5200, lambda f: (700 / f)**.45, lambda f: .016 * (600 / f)**.4 + .004); return add((np.tanh(1.3 * add((p, 0, 1), (tone(.1, 250, 120, .012, .02), 0, .5), (tone(.16, 150, 84, .03, .05), 0, 1.15))), 0, 1), (metal(k, (1150, 1980, 3240), .010, .06), .012, .30), (metal(k, (890, 1620), .010, .05), .042, .2))
def sasplant(k):                                                       # C4: hai tieng bip ngan roi khoi no dam, thep va be tong vo
    b = tone(.05, 1960, 1960, .1, .06, att=.002); c = add(*[(k.burst(.05, 400, 3600, lambda f: 1, lambda f: .008), .3 + .06 * i + k.r.uniform(0, .04), k.r.uniform(.04, .11)) for i in range(9)])
    return add((b, 0, .22), (b, .09, .22), (weigh(k, add((cannon(k, 1.35, 1.1, 3.1), 0, 1), (crack(.002), 0, .7)), .56, .95, (.0,), size=1.4, room=.28, drive=1.8), .19, 1), (c, 0, 1))
def samurai(k):                                                        # sung truong dien tu Nhat: khuc danh, cao hon cua Spetsnaz, duoi rung nhe
    return add((shot(k, 520, .46, .17, 2.2, .13), 0, 1), (tone(.12, 1500, 620, .018, .03, saw), .001, .16), (tone(.2, 170, 78, .04, .06), 0, .8))
def katana(k):                                                         # kiem nang luong: vut gio, ngot u dien, roi thep cat thep
    w = k.sweep(.3, lambda t, f: np.sin(np.pi * min(1, t / .26))**1.5 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (900 + 4200 * t)) / .6)**2)); h = tone(.34, 210, 330, .1, .14, saw, .02)
    return add((w / np.abs(w).max(), 0, .8), (h, .01, .22), (metal(k, (2750, 4120, 5980, 7300), .07, .3), .13, .5), (k.burst(.08, 1800, 9000, lambda f: 1, lambda f: .012), .13, .3))
def atomlaunch(k):                                                     # Atomgrad: ong nang bat lua, tram va dai hon V3, thep gian rung
    return weigh(k, add((rocket(k, 1.5, 620, 1.7, 1.2), 0, 1), (tone(.7, 120, 52, .08, .2), 0, .5), (metal(k, (165, 280, 455), .10, .6), .01, .14)), .6, 1.2, size=1.4, room=.24, drive=1.6)
def atomhit(k):                                                        # dau dan hat nhan: dam tram roi gio cuon, giua Svarog va Warhead Carrier; do phong xa lach tach ve cuoi
    z = k.sweep(1.9, lambda t, f: min(1, t / .3) * np.exp(-max(0, t - .3) / .55) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (130 + 190 * np.exp(-t / .45))) / 1.2)**2)); return add((weigh(k, add((cannon(k, 1.65, 1.7, 3.1), 0, 1), (z / np.abs(z).max(), .06, .62)), .66, 1.8, size=1.85, room=.36, drive=1.8), 0, 1), (geiger(k, .9, lambda q: 40 * np.exp(-q / .4) + 4), .5, .07))
def atomair(k):                                                        # no tren cao: nut danh, vong ra xa, khong co cu dam mat dat
    z = k.sweep(1., lambda t, f: min(1, t / .03) * np.exp(-t / .3) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (260 + 600 * np.exp(-t / .12))) / 1.1)**2)); return weigh(k, add((crack(.0018), 0, .9), (cannon(k, 1.05, .8, 2.6), 0, .75), (z / np.abs(z).max(), .01, .7)), .42, 1., size=1.1, room=.42, drive=1.6)
def atommode(k):                                                       # gian ten lua dung len / ha xuong: bon kich thuy luc re, bao tin hieu, chot thep dong
    n = t_(.8); p = 2 * np.pi * np.cumsum(95 + 95 * n / .8) / SR; h = saw(p, 9) * np.clip(n / .06, 0, 1) * np.clip((.8 - n) / .08, 0, 1); return weigh(k, add((h, 0, .4), (k.burst(.8, 350, 3800, lambda f: (700 / f)**.5, lambda f: .4), 0, .2), (metal(k, (230, 390, 640, 1050), .09, .4), .79, 1), (metal(k, (180, 330), .07, .3), .9, .55)), .3, .7, (.79,), size=1.2)
def caldera(k):                                                        # Caldera: luu phao nong dai, hoi napalm phut theo, nong giat lui roi truot ve
    r = k.sweep(.5, lambda t, f: np.sin(np.pi * min(1, t / .5)) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (260 + 460 * t)) / .8)**2)); z = k.sweep(.8, lambda t, f: min(1, t / .02) * np.exp(-t / .2) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (420 + 900 * np.exp(-t / .12))) / 1.1)**2))
    return add((weigh(k, add((cannon(k, 1.55, 1.4, 3.), 0, 1), (z / np.abs(z).max(), .02, .4)), .62, 1.2, size=1.6, room=.3, drive=1.8), 0, 1), (r / np.abs(r).max(), .4, .06), (metal(k, (185, 315, 540, 860), .09, .45), .88, .15))
def calderahit(k):                                                     # bon napalm lon: bup tram, gio lua hut len, lach tach chay lau
    z = k.sweep(1.9, lambda t, f: min(1, t / .07) * np.exp(-max(0, t - .12) / .55) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (210 + 800 * np.exp(-t / .2))) / 1.25)**2)); c = add(*[(k.burst(.03, 1400, 7000, lambda f: 1, lambda f: .004), .5 + .08 * i + k.r.uniform(0, .05), k.r.uniform(.04, .14)) for i in range(15)])
    return weigh(k, add((cannon(k, 1.45, 1.2, 2.7), 0, .9), (z / np.abs(z).max(), .02, 1), (c, 0, 1)), .58, 1.5, size=1.6, room=.28, drive=1.7)
def frost(k):                                                          # sung Cryo cam tay: mot nhip nen khi bat ra, hoi lanh rit ngan, vun bang lach cach; ngan va gon hon tia cua Fubuki
    z = k.sweep(.34, lambda t, f: min(1, t / .006) * np.exp(-t / .09) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (1500 + 3200 * np.exp(-t / .05))) / .8)**2)); c = add(*[(metal(k, (k.r.uniform(2300, 3600), k.r.uniform(4000, 6200)), .02, .1), .05 + .16 * k.r.random(), k.r.uniform(.05, .14)) for _ in range(6)])
    return add((shot(k, 420, .40, .14, 2.0, .12), 0, .75), (z / np.abs(z).max(), .002, .62), (tone(.2, 980, 420, .05, .07), 0, .16), (tone(.2, 165, 74, .045, .06), 0, .85), (c, 0, 1))
def valen(k):                                                          # sung chrono: nap rit len rat ngan, tia bat ra tram va chac, duoi ngan nga nhu dong ho rung
    z = k.sweep(.30, lambda t, f: min(1, t / .006) * np.exp(-t / .08) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (700 + 2600 * np.exp(-t / .06))) / .8)**2))
    return add((shot(k, 360, .5, .16, 2.3, .14), 0, .9), (tone(.07, 420, 1500, .03, .04, saw), 0, .16), (tone(.3, 1250, 310, .07, .1), .01, .26), (tone(.26, 150, 62, .06, .08), 0, 1.), (z / np.abs(z).max(), .004, .5), (metal(k, (1480, 2230, 3320), .05, .3), .05, .14))
def timelock(k):                                                       # Time Lock: thoi gian bi hut nguoc lai, dam tay xuong dat, roi ba tieng tich tac cham dan
    r = k.sweep(.42, lambda t, f: (t / .42)**2.2 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (300 + 2600 * (t / .42)**1.6)) / .7)**2)); tk = metal(k, (1850, 2790, 4100), .02, .09)
    return add((r / np.abs(r).max(), 0, .5), (weigh(k, add((cannon(k, 1.15, .7, 2.4), 0, 1), (tone(.8, 96, 48, .2, .3), 0, .8)), .55, .9, (.0,), size=1.3, room=.3, drive=1.5), .40, 1), (tone(.9, 620, 208, .22, .3), .42, .22), (tk, .62, .34), (tk, .86, .28), (tk, 1.16, .22))
def yukino(k):                                                         # Yukino: hai not pha le noi nhau, luong lanh luot qua, manh bang roi
    q = k.r.uniform(.97, 1.03); z = k.sweep(.36, lambda t, f: np.sin(np.pi * min(1, t / .3))**.8 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (900 + 3600 * t)) / .7)**2)); c = add(*[(metal(k, (k.r.uniform(2300, 3600), k.r.uniform(4000, 6200)), .02, .1), .06 + .2 * k.r.random(), k.r.uniform(.04, .1)) for _ in range(5)])
    return add((metal(k, (740 * q, 1482 * q, 2230 * q), .09, .34), 0, .5), (metal(k, (988 * q, 1980 * q, 2960 * q), .08, .3), .06, .42), (z / np.abs(z).max(), 0, .55), (shot(k, 300, .3, .14, 1.8, .1), 0, .5), (tone(.24, 210, 88, .05, .08), 0, .9), (c, 0, 1))
def icenova(k):                                                        # Ice Nova: hit lanh, no tram rong, bang moc rac rac ra xa roi vo vun
    r = k.sweep(.3, lambda t, f: (t / .3)**2 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (800 + 3200 * t / .3)) / .7)**2)); z = k.sweep(1.1, lambda t, f: min(1, t / .02) * np.exp(-t / .32) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (1100 + 2400 * np.exp(-t / .15))) / .9)**2))
    c = add(*[(k.burst(.04, 1500, 8000, lambda f: 1, lambda f: .006), .02 + .05 * i + k.r.uniform(0, .03), .30 * .9**i) for i in range(10)]); v = add(*[(metal(k, (k.r.uniform(1700, 3200), k.r.uniform(3400, 6000)), .04, .2), .55 + .6 * k.r.random(), k.r.uniform(.05, .14)) for _ in range(12)])
    return add((r / np.abs(r).max(), 0, .35), (weigh(k, add((cannon(k, 1.25, .9, 2.6), 0, 1), (z / np.abs(z).max(), 0, .8)), .55, 1.1, size=1.5, room=.3, drive=1.5), .26, 1), (c, .28, 1), (v, .26, 1))
def chuong(k):                                                         # tam cho giong noi cua Yukino: chum ba not pha le nhe, moi bien the mot thu tu
    n = k.r.permutation((784, 988, 1175, 1480))[:3]; return add(*[(metal(k, (f, 2.01 * f, 3.02 * f), .12, .42), .085 * i, .5 - .08 * i) for i, f in enumerate(n)], (tone(.25, 392, 370, .08, .1), 0, .22))

def orlov(k):                                                          # dai lien phong xa cua Orlov: cu nem tram, luong tia gam ngan, do phong xa lach tach tat nhanh; day hon Rad Breacher, ngan hon Liquidator
    T = .42; t = t_(T); b = tone(T, k.j(270), 92, .07, .12, saw, .006) * (1 + .3 * np.sin(2 * np.pi * k.j(38) * t)); z = k.sweep(T, lambda q, f: min(1, q / .008) * np.exp(-q / .11) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (560 + 1700 * np.exp(-q / .07))) / .85)**2))
    return add((shot(k, 300, .5, .16, 2.4, .14), 0, .8), (np.tanh(1.5 * add((b, 0, .8), (z / np.abs(z).max(), 0, .7))), .004, .62), (tone(.3, 140, 54, .06, .09), 0, 1.), (geiger(k, .34, lambda q: 80 * np.exp(-q / .14) + 5), .05, .2))
def surge(k):                                                          # Core Surge: loi phan ung nap rit len, bao sung dam xuong dat, song phong xa cuon ra, do phong xa dap don dap roi thua dan
    r = k.sweep(.42, lambda t, f: (t / .42)**2 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (260 + 1500 * (t / .42)**1.5)) / .6)**2)); z = k.sweep(1.5, lambda t, f: min(1, t / .05) * np.exp(-t / .42) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (190 + 700 * np.exp(-t / .3))) / 1.)**2)); n = t_(1.3); h = saw(2 * np.pi * np.cumsum(58 + 60 * np.exp(-n / .35)) / SR) * np.exp(-n / .38) * (1 + .3 * np.sin(2 * np.pi * 12 * n))
    return add((r / np.abs(r).max(), 0, .42), (metal(k, (210, 385, 690, 1180), .05, .3), .40, .4), (weigh(k, add((cannon(k, 1.45, 1.1, 2.9), 0, 1), (z / np.abs(z).max(), .02, .75), (h, .03, .32)), .6, 1.2, size=1.6, room=.3, drive=1.6), .40, 1), (geiger(k, 1.3, lambda q: 120 * np.exp(-q / .4) + 6), .5, .26))

def boris(k):                                                          # tay phao Tesla cua Boris: cu bop co khi, set xe toac chac nhu dai bac nho, tieng lach tach chuyen sang ke ben canh, u dien tram; day hon Volt Trooper, gon hon Groza
    T = .46; t = t_(T); gate = np.repeat(k.r.random(int(T * 180) + 2) > .4, SR // 180)[:len(t)]; z = k.sweep(T, lambda q, f: min(1, q / .002) * np.exp(-q / .11) * (np.exp(-.5 * (np.log2(np.maximum(f, 20) / (1000 + 3400 * np.exp(-q / .06))) / .8)**2))); n = min(len(z), len(gate)); z = z[:n] / np.abs(z).max() * (.3 + .7 * gate[:n]); hum = tone(T, k.j(172), 88, .06, .13, saw) * (1 + .5 * np.sin(2 * np.pi * 50 * t))
    return add((metal(k, (640, 1210, 2300), .02, .14), 0, .28), (weigh(k, np.tanh(1.7 * add((crack(.0011), 0, 1.1), (z, 0, 1.), (z, .10, .38), (hum, .002, .40), (cannon(k, .82, .34, 2.0), 0, .55))), .42, .60, size=1.15, room=.2, drive=1.7), .012, 1))
def borisbom(k):                                                       # cau dien pha nha: tu nap rit ngan, cu day tram, dien ri theo qua cau bay di
    u = t_(.13); up = np.sin(2 * np.pi * (320 * u + 6200 * u**2)) * (u / .13)**1.5; T = .55; t = t_(T); hum = tone(T, 210, 104, .12, .2, saw) * (1 + .6 * np.sin(2 * np.pi * 50 * t))
    return add((up, 0, .16), (weigh(k, add((cannon(k, 1.12, .62, 2.6), 0, 1), (hum, .004, .36), (crack(.0014), 0, .6)), .5, .78, size=1.3, room=.24, drive=1.8), .12, 1))

def reyes(k):                                                          # sung phong napalm cua Reyes: nen hoi bup trong ong thep, o quay nhich mot nac, duoi lua xi theo qua dan
    z = k.sweep(.55, lambda t, f: min(1, t / .02) * np.exp(-max(0, t - .05) / .13) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (380 + 1100 * np.exp(-t / .08))) / 1.1)**2))
    return add((weigh(k, add((cannon(k, .98, .42, 2.4), 0, 1), (tone(.22, k.j(210), 92, .05, .08), 0, .55), (z / np.abs(z).max(), .008, .62)), .42, .66, size=1.15, room=.18, drive=1.6), 0, 1), (metal(k, (520, 980, 1650), .02, .12), .20, .22))
def firering(k):                                                       # Firestorm Ring: van dau mo rit, bup lua tram, gio lua chay vong ra ngoai roi lach tach tat
    r_ = k.sweep(.34, lambda t, f: (t / .34)**2 * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (900 + 2200 * t / .34)) / .7)**2)); z = k.sweep(1.7, lambda t, f: min(1, t / .06) * np.exp(-max(0, t - .22) / .42) * np.exp(-.5 * (np.log2(np.maximum(f, 20) / (230 + 1000 * np.exp(-t / .24))) / 1.25)**2) * (1 + .3 * np.sin(2 * np.pi * 7 * t)))
    c = add(*[(k.burst(.03, 1400, 7000, lambda f: 1, lambda f: .004), .45 + .085 * i + k.r.uniform(0, .05), k.r.uniform(.05, .16)) for i in range(13)])
    return add((r_ / np.abs(r_).max(), 0, .24), (weigh(k, add((cannon(k, 1.4, 1.1, 2.7), 0, .9), (z / np.abs(z).max(), .02, 1), (c, 0, 1)), .56, 1.35, size=1.5, room=.27, drive=1.65), .30, 1))

def usfieldshot(k, src, num):
    x=SOUNDS[src][0](k)
    freq=[116,218,690,467,158,288,305,126,825,182,262,357,374,790,102,542][num]
    body=tone(.32,k.j(2.1*freq),freq*.62,.018,.069)
    tail=metal(k,[freq*2.4,freq*3.8,freq*6.1],.024)
    amp=max(abs(x))
    return add((x,0,.91),(body,.003,.25*amp),(tail,.045+num*.003,.105*amp))
    
# USA V1
def fieldfx(k, kind):
    j = k.j
    def hiss(T,lo,hi,tau):
        return k.burst(T,lo,hi,lambda f:1,lambda f:tau,12)
    if kind == 11:
        return k.reverb(add((crack(.0016),0,1.5),(tone(.24,j(570),135,.014,.048),0,1),(hiss(.21,250,8100,.029),0,.95),(metal(k,[1600,3200],.017),.064,.23)),.27,.19)
    if kind == 13:
        return add((tone(.48,j(1620),270,.069,.104),0,.65),(tone(.5,250,73,.05,.17),0,.85),(hiss(.46,150,5200,.10),0,.53),(tone(.26,640,360,.02,.055),.066,.22))
    if kind in (5,7,8,14,15):
        T=1.45
        t=t_(T)
        f=j({5:19,7:88,8:157,14:61,15:272}[kind])
        ph=2*np.pi*f*(t+.17*t*t)
        env=np.sin(t*np.pi/T)**1.5
        return env*((.6+.38*np.cos(ph if kind==5 else ph*.07))*hiss(T,53,2600 if kind!=15 else 4900,4)+.26*np.sin(3*ph)+.15*np.sin(6.01*ph)+.08*np.sin(ph*12.3))
    f=j({0:76,1:122,2:890,3:410,4:275,6:595,9:182,10:855,12:1430}[kind])
    if kind in (10,12):
        return add((tone(.27,.62*f,f,.013,.094),0,.48),(tone(.42,f,f*1.52,.029,.126),.094,.34),(hiss(.4,200,4600,.09),0,.15))
    if kind in (0,1,9):
        return add((tone(.45,3*f,.7*f,.026,.125),0,.8),(hiss(.5,73,980,.13),0,1),(metal(k,[f*5,f*8],.046),.06,.42),(hiss(.25,1100,4400,.034),.13,.3))
    return add((hiss(.21,440,7500,.04),0,.55),(metal(k,[f,f*2.33,f*5.6],.021),0,.7),(hiss(.19,210,4300,.027),.105,.85),(tone(.18,f*1.7,f*.55,.009,.043),.11,.7))

SOUNDS = {
    'VXBDGFx': (lambda k: fieldfx(k,0), 'qx00', 2, 36, 3, 6),
    'VXBRDFx': (lambda k: fieldfx(k,1), 'qx01', 2, 36, 3, 6),
    'VXRNGRFx': (lambda k: fieldfx(k,2), 'qx02', 2, 36, 3, 6),
    'VXTHNTFx': (lambda k: fieldfx(k,3), 'qx03', 2, 36, 3, 6),
    'VXMTRFx': (lambda k: fieldfx(k,4), 'qx04', 2, 36, 3, 6),
    'VXAPCHFx': (lambda k: fieldfx(k,5), 'qx05', 2, 36, 3, 6),
    'VXPTROFx': (lambda k: fieldfx(k,6), 'qx06', 2, 36, 3, 6),
    'VXTHBDFx': (lambda k: fieldfx(k,7), 'qx07', 2, 36, 3, 6),
    'VXF22Fx': (lambda k: fieldfx(k,8), 'qx08', 2, 36, 3, 6),
    'VXHMVFx': (lambda k: fieldfx(k,9), 'qx09', 2, 36, 3, 6),
    'VXROBOFx': (lambda k: fieldfx(k,10), 'qx10', 2, 36, 3, 6),
    'VXCMEDFx': (lambda k: fieldfx(k,11), 'qx11', 2, 52, 3, 6),
    'VXAITFx': (lambda k: fieldfx(k,12), 'qx12', 2, 36, 3, 6),
    'VXLCRFx': (lambda k: fieldfx(k,13), 'qx13', 2, 52, 3, 6),
    'VXB52Fx': (lambda k: fieldfx(k,14), 'qx14', 2, 36, 3, 6),
    'VXSKYDFx': (lambda k: fieldfx(k,15), 'qx15', 2, 36, 3, 6),

    'LTReyesAttack':       (reyes,     'lreyf', 4, 68, 4, 7),
    'LTReyesRing':         (firering,  'lreyn', 1, 82, 2, 10),
    'SVBorisAttack':       (boris,     'sbrsf', 4, 66, 4, 7),
    'SVBorisBomb':         (borisbom,  'sbrsb', 3, 72, 3, 8),
    'EBOrlovAttack':       (orlov,     'eborf', 4, 62, 4, 7),
    'EBOrlovSurge':        (surge,     'eborn', 1, 80, 2, 10),
    'EUValenAttack':       (valen,     'euvla', 4, 62, 4, 7),
    'EUValenLock':         (timelock,  'euvlk', 1, 78, 2, 10),
    'PAYukinoAttack':      (yukino,    'payka', 4, 58, 4, 7),
    'PAYukinoNova':        (icenova,   'paykn', 1, 80, 2, 10),
    'PAYukinoVoice':       (chuong,    'paykv', 4, 50, 1, 5),
    'PAFrostAttack':       (frost,     'pafga', 4, 58, 4, 6),
    'SVSpetsAttack':       (spetsrifle, 'svspf', 4, 60, 4, 6),
    'SVSpetsThrow':        (spetsthrow, 'svspt', 2, 50, 3, 6),
    'SVSpetsBlast':        (spetsblast, 'svspb', 3, 74, 4, 8, 'Range=14'),
    'EBBreacherAttack':    (breacher,  'ebrsa', 4, 78, 4, 7),
    'EUSasAttack':         (sasmp5,    'eusaa', 4, 46, 4, 6),
    'EUSasPlant':          (sasplant,  'eusac', 2, 84, 3, 6, 'Range=16'),
    'PASamuraiAttack':     (samurai,   'pasaa', 4, 58, 4, 6),
    'PASamuraiSlash':      (katana,    'pasak', 4, 66, 4, 7),
    'EBAtomLaunch':        (atomlaunch, 'ebatl', 3, 80, 4, 7, 'Range=16'),
    'EBAtomHit':           (atomhit,   'ebath', 3, 88, 3, 6, 'Range=20'),
    'EBAtomAirHit':        (atomair,   'ebata', 3, 74, 3, 7, 'Range=18'),
    'EBAtomMode':          (atommode,  'ebatd', 1, 72, 2, 4),
    'LTCalderaAttack':     (caldera,   'ltcda', 3, 86, 3, 7, 'Range=16'),
    'LTCalderaHit':        (calderahit, 'ltcdh', 3, 84, 3, 7, 'Range=18'),
    # am luong chia bac theo suc manh: sung ca nhan < rocket < phao < phao lon
    'USBulldogAttack':     (bulldog,  'ubdga', 3, 78, 4, 10),
    'USShockAttack':       (shock,    'ushka', 3, 70, 3, 8),
    'USBradleyAttack':     (bradley,  'ubrda', 3, 56, 4, 8),
    'USRangerAttack':      (rifle,    'urnga', 4, 52, 4, 6),
    'USTankHunterAttack':  (hunter,   'uthna', 3, 60, 4, 8),
    'USMortarAttack':      (mortar,   'umtra', 3, 72, 4, 8),
    'USHumveeAttack':      (hmg,      'uhmga', 4, 56, 4, 6),
    'EURadarTruckAttack':  (mg3,      'erdta', 4, 50, 4, 6),
    'USApacheGunAttack':   (apgun,    'uapga', 4, 54, 5, 6),
    'USApacheRocketAttack':(aprocket, 'uapra', 3, 58, 4, 8),
    'USApacheLaserAttack': (lair,     'uapla', 3, 62, 4, 5),
    'USAbramsAttack':      (abrams,   'um1aa', 4, 90, 3, 10, 'Range=15'),
    'EUEstocAttack':       (estoc,       'euesa', 4, 88, 3, 10, 'Range=15'),
    'EUEstocLaser':        (estoclaze,   'euesl', 3, 56, 3, 5),
    'SVRhinoAttack':       (rhino,    'srhna', 4, 80, 4, 10),
    'SVApocalypseAttack':  (apoc,     'sapca', 4, 86, 4, 7),
    'SVApocalypseMissile': (apocrocket, 'sapcr', 4, 66, 5, 8),
    'SVRhinoTeslaAttack':  (rhinotesla, 'srhnt', 3, 82, 4, 6),
    'SVKrechetAttackLand': (krechetgun, 'skrcg', 4, 86, 3, 8, 'Range=15'),
    'SVKrechetAttackAir':  (krechetmsl, 'skrcm', 3, 62, 4, 8),
    'SVFlakTrackMGAttack': (dshk,     'sfltm', 4, 54, 4, 6),
    'SVMedvedAttack':      (kpv,      'smdva', 4, 60, 4, 6),
    'SVV3Launch':          (v3launch, 'sv3la', 3, 78, 3, 7, 'Range=15'),
    'SVV3Impact':          (v3blast,  'sv3im', 3, 90, 3, 9, 'Range=18'),
    'SVDemoBlast':         (demoblast,   'sdmbl', 3, 92, 2, 9, 'Range=20'),
    'SVNukeBlast':         (nukeblast,   'snkbl', 2, 94, 2, 6, 'Range=24'),
    'SVSvarogAttack':      (svarog,      'ebsga', 3, 88, 3, 7, 'Range=15'),
    'SVSvarogImpact':      (svaroghit,   'ebsgh', 3, 86, 3, 8, 'Range=18'),
    'SVSapsanAttack':      (sapsan,      'svspa', 4, 64, 8, 8, 'Range=14'),
    'LTGarraAttack':       (garra,       'ltgra', 4, 84, 4, 8),
    'LTJaguarAttack':      (jaguar,      'ltjga', 4, 76, 5, 9),
    'EULancerAttack':      (lancer,      'eulna', 4, 79, 4, 8),
    'EUHalberdAttack':     (halberd,     'eubsa', 3, 58, 4, 8),
    'PAMizuchiAttack':     (mizuchi,     'pamza', 4, 79, 4, 8),
    'PAHayateAttack':      (hayategun, 'pahya', 4, 48, 4, 6),
    'PATenguAttack':       (tengu,       'patna', 3, 58, 4, 8),
    'PATenguGunAttack':    (tengugun,    'patgu', 3, 58, 4, 8),
    'PAArashiAttack':      (arashi,      'pazpa', 3, 84, 4, 7),
    'PAArashiHit':         (arashihit,   'pazph', 3, 74, 4, 8),
    'PAFubukiAttack':      (fubuki,      'pafba', 4, 50, 3, 5),
    'PAFubukiAirAttack':   (fubukiaa,    'pafbg', 3, 56, 4, 7),
    'PACryoFall':          (cryofall,    'pacrf', 1, 74, 2, 3, 'Range=20'),
    'PACryoLaunch':        (cryolaunch,  'pacrl', 1, 80, 2, 3, 'Range=20'),
    'PACryoHit':           (cryohit,     'pacrh', 2, 90, 3, 5, 'Range=20'),
    'PARocketLaunch':      (rainlaunch,  'parnl', 1, 78, 2, 3, 'Range=20'),
    'PARocketHit':         (rainhit,     'parnh', 4, 72, 5, 10, 'Range=16'),
    'PAIceBreak':          (icebreak,    'paice', 4, 58, 4, 9),
    'PAFortressAttack':    (fortress,    'pabfa', 3, 78, 4, 8),
    'EBBogatyrAttack':     (bogatyr,     'ebbga', 4, 80, 4, 8),
    'EBStrazhAttack':      (strazh,      'ebsta', 4, 50, 2, 5),
    'LTColibriAttack':     (colibri,     'ltcla', 4, 54, 4, 6),
    'LTColibriMove':       (m_colibri,   'ltclm', 1, 38, 3, 4, LOOP),
    'LTVulcanAttack':      (vulcan,      'ltvla', 4, 66, 8, 9, 'Range=14'),
    'LTVulcanImpact':      (vulcanhit,   'ltvlh', 4, 62, 6, 10, 'Range=14'),
    'LTVulcanMode':        (vulcanmode,  'ltvlm', 1, 70, 2, 4),
    'SVNapalmBlast':       (napalmblast, 'snpbl', 3, 84, 3, 9, 'Range=16'),
    'SVMorzhAttack':       (morzhfire, 'smrzf', 4, 62, 4, 6),
    'SVFlameAttack':       (flamejet, 'sflam', 4, 52, 4, 6),
    'SVVoltAttack':        (volt,     'svolt', 4, 66, 4, 6),
    'SVLiquidatorAttack':  (liqbeam,  'sliqa', 4, 66, 4, 6),
    'SVLiquidatorField':   (liqfield, 'sliqf', 2, 72, 3, 5, 'Range=14'),
    'SVBombardierAttack':  (bombard,  'sbmba', 4, 78, 4, 9),
    'SVGridUp':            (gridup,   'sgrup', 1, 74, 1, 1),
    'SVOverload':          (overload, 'sovld', 1, 78, 1, 1),
    'EBArmorUp':           (reinforce, 'eamup', 1, 78, 1, 1),
    'EBEnchantUp':         (enchant,  'eench', 1, 80, 1, 1),
    'EBTrainUp':           (recruit,  'etrup', 1, 72, 1, 1),
    'LTTrainUp': (resist, 'lttrn', 1, 74, 1, 1),
    'LTSurgeUp': (napalmup, 'ltsrg', 1, 76, 1, 1),
    'LTAmbush': (ambushup, 'ltamb', 1, 78, 1, 1),
    'LTSmokePop': (smokepop, 'ltsmk', 3, 58, 4, 9, 'Range=14'),
    'LTWallLaunch': (v3launch, 'ltwll', 2, 78, 2, 3, 'Range=20'),
    'LTWallImpact': (wallhit, 'ltwli', 2, 88, 2, 3, 'Range=24'),
    'EBDroneLaunch':       (dronelaunch, 'edrla', 2, 80, 2, 3, 'Range=20'),
    'EBVenomAttack':       (venom,    'evnma', 4, 58, 4, 6),
    'SVBunkerDrop':        (bunkerdrop, 'sbdrp', 2, 80, 2, 5, 'Range=14'),
    'SVSentryAttack':      (sentry,   'ssnta', 4, 58, 4, 6),
    'USHelionAttack':      (helion,   'uhela', 4, 64, 4, 5),
    'USLaserHit':          (lhit,     'ulhit', 4, 34, 3, 10),
    'USLaserDeath':        (ldeath,   'uldth', 3, 46, 3, 8),
    'EUPrismLanceAttack':  (prismlance, 'epris', 4, 64, 4, 5),
    'EUPrismGunshipAttack': (gunship,  'epgsa', 4, 76, 3, 5),
    'EUPrismGunshipScreen': (refract,  'epgss', 2, 62, 2, 3),
    'EUPrismGunshipMove':  (m_gunship, 'epgsm', 1, 40, 2, 4, LOOP),
    'EUChronoTankAttack':  (chronobeam, 'ectka', 4, 66, 4, 5),
    'EUChronoTankErase':   (chronoerase, 'ectke', 3, 74, 3, 4),
    'EUChronoTankMend':    (chronomend, 'ectkm', 2, 46, 2, 3),
    'USAbramsGunAttack':   (coax,     'um1ga', 4, 48, 4, 6),
    'USAbramsLaserAttack': (lheavy,   'um1la', 3, 68, 4, 5),
    'USAegisLaserAttack':  (laegis,   'uaila', 3, 70, 4, 6),
    'USAegisMissileAttack':(aegismsl, 'uaima', 3, 58, 4, 7),
    'PATachiraAttack':     (tachira,  'patcf', 4, 74, 6, 7, 'Range=13'),
    'PATachiraLock':       (tachiralock, 'patcl', 1, 60, 2, 2),
    'PAHwarangAttack':     (hwarang,  'pagra', 4, 64, 4, 7),
    'PAHwarangHit':        (hwaranghit,'pagrh', 4, 62, 5, 6),
    'ALNavalGunAttack':    (navalgun, 'alnva', 3, 82, 4, 9, 'Range=14'),
    'ALCiwsAttack':        (ciws,     'alcia', 3, 56, 4, 6),
    'ALTransGunAttack':    (transgun, 'altra', 3, 52, 4, 6),
    'USRobotLaserAttack':  (lrobot,   'urbla', 3, 68, 4, 5),
    'USPeaceAttack':       (shotgun,  'uptra', 4, 84, 4, 8),
    'USRaptorAttack':      (raptor,   'uf2ma', 3, 66, 4, 8),
    'USRaptorLaserAttack': (lraptor,  'uf2la', 4, 60, 5, 5),
    'USBombDrop':          (bombdrop, 'utbdr', 3, 62, 3, 7),
    'USOrbitalScan':       (scan,     'uoscn', 1, 78, 1, 1),
    'USMedicHeal':         (heal,     'umedh', 2, 38, 3, 3),
    'SVKrotWeld':          (krotweld, 'skrtw', 3, 36, 3, 3),
    'USTargetMark':        (mark,     'uomrk', 1, 76, 1, 1),
    'EUChronoRewind':      (rewind,   'eurwd', 1, 72, 1, 1),
    'EUShieldUp':          (shieldup, 'eushu', 1, 78, 1, 1),
    'EUShieldFade':        (shieldoff, 'eushf', 1, 70, 1, 1),
    'EUChronoOverdrive':   (overdrive, 'euovd', 1, 74, 1, 1),
    'USLinebackerGun':    (aagun,    'ulbga', 4, 58, 4, 6),
    'USLinebackerRocket': (aarocket, 'ulbma', 3, 56, 4, 8),
    'USLinebackerLaser':  (laa,      'ulbla', 3, 60, 4, 5),
    'USSkyLaunch':         (skylaunch,'uskla', 2, 68, 3, 4),
    'USSkyBombAttack':     (skybomb,  'uskba', 3, 90, 3, 8, 'Range=15'),
    'USVehicleHit':        (hurt,     'uvhit', 4, 42, 3, 12),
    'SVVehicleHit':        (hurtsv,   'svhit', 4, 44, 3, 10),
    # dong co: phat mot lan khi xe bat dau chay, tre ngau nhien de ca doan khong keu cung luc
    'USBulldogMove':       (m_bulldog,   'ubdgm', 2, 46, 2, 8, MOVE),
    'USAegisMove':         (m_aegis,     'uaimm', 2, 48, 2, 8, MOVE),
    'USAbramsMove':        (m_abrams,    'um1am', 2, 48, 2, 8, MOVE),
    'SVGrozaAttack':       (groza,       'sgrza', 4, 82, 4, 6),
    'SVTeslaCannonAttack': (teslacannon, 'stcna', 3, 88, 3, 7, 'Range=18'),
    'SVTeslaCannonImpact': (teslacannonhit, 'stcnh', 3, 82, 3, 8, 'Range=16'),
    'SVGrozaMove':         (m_groza,     'sgrzm', 2, 44, 2, 8, MOVE),
    'SVApocalypseMove':    (m_apoc,      'sapcm', 2, 48, 2, 7, MOVE),
    'SVRhinoMove':         (m_rhino,     'srhnm', 2, 46, 2, 8, MOVE),
    'LTJaguarMove':        (m_jaguar,    'ltjgm', 2, 44, 2, 8, MOVE),
    'EULancerMove':        (m_lancer,    'eulnm', 2, 44, 2, 8, MOVE),
    'EUHalberdMove':       (m_halberd,   'eubsm', 2, 42, 2, 8, MOVE),
    'PAMizuchiMove':       (m_mizuchi,   'pamzm', 2, 44, 2, 8, MOVE),
    'PAHayateMove':        (m_hayate,    'pahym', 2, 40, 2, 8, MOVE),
    'PATenguMove':         (m_tengu,     'patnm', 2, 46, 2, 8, MOVE),
    'PAArashiMove':        (m_arashi,    'pazpm', 2, 46, 2, 8, MOVE),
    'PAFubukiMove':        (m_fubuki,    'pafbm', 2, 44, 2, 8, MOVE),
    'PAKagamiMove':        (m_kagami,    'pakgm', 1, 34, 3, 4, LOOP),
    'PAFortressMove':      (m_fortress,  'pabfm', 2, 48, 2, 8, MOVE),
    'EBBogatyrMove':       (m_bogatyr,   'ebbgm', 2, 46, 2, 8, MOVE),
    'SVMorzhMove':         (m_morzh,     'smrzm', 2, 46, 2, 8, MOVE),
    'SVMedvedMove':        (m_medved,    'smdvm', 2, 44, 2, 8, MOVE),
    'USBradleyMove':       (m_bradley,   'ubrdm', 2, 42, 2, 8, MOVE),
    'EURadarTruckMove':    (m_radartruck, 'erdtm', 2, 40, 2, 8, MOVE),
    'USHumveeMove':        (m_humvee,    'uhmvm', 2, 42, 2, 8, MOVE),
    'USLinebackerMove':    (m_linebacker,'ulbkm', 2, 46, 2, 8, MOVE),
    'ROMinerMove':         (m_miner,     'rminm', 2, 42, 2, 9, MOVE),
    'SVMinerGun':          (twin23,      'smngn', 3, 62, 4, 6),
    'USSkyhammerMove':     (m_skyhammer, 'uskym', 2, 46, 2, 8, MOVE),
}
SOUNDS.update({
    'VShot00': (lambda k: usfieldshot(k,'USBulldogAttack',0), 'zq00', 3, *SOUNDS['USBulldogAttack'][3:]),
    'VShot01': (lambda k: usfieldshot(k,'USShockAttack',0), 'zq01', 3, *SOUNDS['USShockAttack'][3:]),
    'VShot02': (lambda k: usfieldshot(k,'USBradleyAttack',1), 'zq02', 3, *SOUNDS['USBradleyAttack'][3:]),
    'VShot03': (lambda k: usfieldshot(k,'USRangerAttack',2), 'zq03', 3, *SOUNDS['USRangerAttack'][3:]),
    'VShot04': (lambda k: usfieldshot(k,'USTankHunterAttack',3), 'zq04', 3, *SOUNDS['USTankHunterAttack'][3:]),
    'VShot05': (lambda k: usfieldshot(k,'USMortarAttack',4), 'zq05', 3, *SOUNDS['USMortarAttack'][3:]),
    'VShot06': (lambda k: usfieldshot(k,'USApacheGunAttack',5), 'zq06', 3, *SOUNDS['USApacheGunAttack'][3:]),
    'VShot07': (lambda k: usfieldshot(k,'USApacheRocketAttack',5), 'zq07', 3, *SOUNDS['USApacheRocketAttack'][3:]),
    'VShot08': (lambda k: usfieldshot(k,'USApacheLaserAttack',5), 'zq08', 3, *SOUNDS['USApacheLaserAttack'][3:]),
    'VShot09': (lambda k: usfieldshot(k,'USPeaceAttack',6), 'zq09', 3, *SOUNDS['USPeaceAttack'][3:]),
    'VShot10': (lambda k: usfieldshot(k,'USBombDrop',7), 'zq10', 3, *SOUNDS['USBombDrop'][3:]),
    'VShot11': (lambda k: usfieldshot(k,'USRaptorAttack',8), 'zq11', 3, *SOUNDS['USRaptorAttack'][3:]),
    'VShot12': (lambda k: usfieldshot(k,'USRaptorLaserAttack',8), 'zq12', 3, *SOUNDS['USRaptorLaserAttack'][3:]),
    'VShot13': (lambda k: usfieldshot(k,'USHumveeAttack',9), 'zq13', 3, *SOUNDS['USHumveeAttack'][3:]),
    'VShot14': (lambda k: usfieldshot(k,'USBulldogAttack',10), 'zq14', 3, *SOUNDS['USBulldogAttack'][3:]),
    'VShot15': (lambda k: usfieldshot(k,'USRobotLaserAttack',10), 'zq15', 3, *SOUNDS['USRobotLaserAttack'][3:]),
    'VShot16': (lambda k: usfieldshot(k,'USAegisLaserAttack',12), 'zq16', 3, *SOUNDS['USAegisLaserAttack'][3:]),
    'VShot17': (lambda k: usfieldshot(k,'USAegisMissileAttack',12), 'zq17', 3, *SOUNDS['USAegisMissileAttack'][3:]),
    'VShot18': (lambda k: usfieldshot(k,'USBombDrop',14), 'zq18', 3, *SOUNDS['USBombDrop'][3:]),
    'VShot19': (lambda k: usfieldshot(k,'USSkyBombAttack',15), 'zq19', 3, *SOUNDS['USSkyBombAttack'][3:]),
})
names = lambda n: [f'{SOUNDS[n][1]}{i + 1}' for i in range(SOUNDS[n][2])]

def finish(x):
    x = np.concatenate([x, np.zeros(SR // 4)]); N = len(x); X = np.fft.rfft(x); f = np.fft.rfftfreq(N, 1 / SR); X = X * hipass(f, 36) / (1 + (f / 9800)**12); x = np.fft.irfft(X, N)[:N // 2 * 2][::2]
    x = x / np.abs(x).max(); e = np.nonzero(np.convolve(x * x, np.ones(440) / 440, 'same') > db(-50)**2)[0][-1] + 1; x = x[:e].copy(); n = min(len(x), 1500); x[-n:] *= np.linspace(1, 0, n)**1.5
    return x * db(-1)

def seamless(x):
    """tieng lap: loc va giam tan so lay mau tren vong tron, khong lam mo hai dau"""
    N = len(x) // 2 * 2; X = np.fft.rfft(x[:N]); f = np.fft.rfftfreq(N, 1 / SR); x = np.fft.irfft(X * hipass(f, 36) / (1 + (f / 9000)**12), N)[::2]; return x / np.abs(x).max() * db(-1)

def make(name):
    fn, _, n, *_ = SOUNDS[name]; end = seamless if SOUNDS[name][-1] is LOOP else finish; return [end(fn(Kit(zlib.crc32(f'{name}{i}'.encode())))) for i in range(n)]

def write(p, x):
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR // 2); w.writeframes((x * 32767).round().astype('<i2').tobytes())

# Giong noi cua don vi: file co san trong assets/sound (don bang tools/trim_voice.py), khong sinh bang may. Dau $ va Volume=85 theo cach ghi cua game goc va Mental Omega.
_VOICES = {'M1Crew': ('vam1', dict(Select='s6', Move='m6', Cannon='a5', Laser='l5', MG='g3')),
           'CrewLB': ('vlb', dict(Select='s6', Move='m6', Guns='a5', Laser='l5', Missile='r3')),
           'CrewSH': ('vsh', dict(Select='s6', Move='m6', Launch='a8'))}
_VOICES.update({'VXBDG': ('vx00', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXBRD': ('vx01', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXRNGR': ('vx02', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXTHNT': ('vx03', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXMTR': ('vx04', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXAPCH': ('vx05', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXPTRO': ('vx06', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXTHBD': ('vx07', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXF22': ('vx08', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXHMV': ('vx09', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXROBO': ('vx10', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXCMED': ('vx11', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1', 'Heal': 'h2'}), 'VXAIT': ('vx12', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXLCR': ('vx13', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXB52': ('vx14', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'}), 'VXSKYD': ('vx15', {'Select': 's2', 'Move': 'm2', 'Attack': 'a2', 'Alert': 'f1', 'Lost': 'd1'})})
# USA additional voice lines
_VOICES['VXRNGR'][1].update({'Select': 's5', 'Move': 'm5', 'Attack': 'a4', 'Alert': 'f2', 'Lost': 'd3'})
_VOICES['VXTHNT'][1].update({'Select': 's5', 'Move': 'm5', 'Attack': 'a4', 'Alert': 'f2', 'Lost': 'd3'})
_VOICES['VXBDG'][1].update({'Select': 's4', 'Move': 'm4', 'Attack': 'a4'})
_VOICES['VXBRD'][1].update({'Select': 's4', 'Move': 'm4', 'Attack': 'a4'})
_VOICES['VXMTR'][1].update({'Select': 's4', 'Move': 'm4', 'Attack': 'a4'})
_VOICES['VXAPCH'][1].update({'Select': 's4', 'Move': 'm4', 'Attack': 'a4'})
_VOICES['VXPTRO'][1].update({'Select': 's4', 'Move': 'm4', 'Attack': 'a4'})
_VOICES['VXF22'][1].update({'Select': 's4', 'Move': 'm4', 'Attack': 'a4'})
_VOICES['VXHMV'][1].update({'Select': 's4', 'Move': 'm4', 'Attack': 'a4'})
_VOICES['VXROBO'][1].update({'Select': 's4', 'Move': 'm4', 'Attack': 'a4'})
_VOICES['VXCMED'][1].update({'Select': 's4', 'Move': 'm4', 'Attack': 'a4'})
VOICES = {u + n: [f'{p}{c[0]}{i + 1}' for i in range(int(c[1]))] for u, (p, G) in _VOICES.items() for n, c in G.items()}

def ini():
    o = ['; Am thanh vu khi cua mod. Sinh tu tools/make_sounds.py, khong sua tay.', '', '[SoundList]'] + [f'+={n}' for n in (*SOUNDS, *VOICES)]
    for n, (_, _, _, v, lim, sh, *more) in SOUNDS.items():
        more = ''.join(more).split('\n') if more else []; o += ['', f'[{n}]', 'Sounds=' + ' '.join(names(n))] + ([] if any(m.startswith('Control=') for m in more) else ['Control=random']) + [f'Volume={v}', 'VShift=8', f'FShift=-{sh} {sh}', f'Limit={lim}'] + more
    for n, F in VOICES.items(): o += ['', f'[{n}]', 'Sounds=' + ' '.join('$' + f for f in F), 'Control=random', 'Volume=85']
    return '\n'.join(o) + '\n'

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or SOUNDS:
        for f, x in zip(names(n), make(n)): write(f'{out}/{f}.wav', x)
    open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'mod', 'soundmod.ini'), 'w').write(ini())
