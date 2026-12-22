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
        c = f0 * (.38 + .62 * np.exp(-t / (.3 * size))); a = min(1, t / .03) * np.exp(-max(0, t - .07) / (.27 * size))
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

def bulldog(k): return cannon(k, .88, .75)
def abrams(k): return add((cannon(k, 1.32, 1.15, 2.7), 0, 1), (metal(k, (410, 655, 1130, 1720), .05, .3), .30, .10))      # khoa nong lui ve
def shock(k):                                                           # dan chan dong: no tram + vong xung ngan
    t = t_(.8); ring = tone(.8, 520, 150, .09, .2) * (1 + .6 * np.sin(2 * np.pi * 27 * t)) / 1.6
    return add((cannon(k, 1.0, .7, 1.8), 0, .8), (ring, .012, .42), (tone(.8, 170, 62, .09, .17), .01, .45))
def rifle(k): return add(*[(shot(k, 820, .5, .16, 2.1, .13), i * k.j(.082, .03), 1 - .08 * i) for i in range(3)])          # moi lan ban la mot loat 3 vien
def hmg(k): return add(*[(shot(k, 520, .5, .2, 2.5, .16), i * k.j(.098, .03), 1 - .06 * i) for i in range(3)], (metal(k, (1900, 3100), .012), .32, .07))   # .50: cham va day hon sung truong
def apgun(k): return shot(k, 430, .4, .2, 2.6, .14)
def aagun(k): return add(*[(shot(k, 560, .42, .15, 2.3, .11), i * k.j(.052, .04), 1 - .07 * i) for i in range(4)], (metal(k, (1700, 2900), .012), .24, .06))       # bon nong lien thanh, mot tieng moi loat
def aarocket(k): return rocket(k, .75, 2600, .9, .95)
def laa(k): return add(*[(laser(k, 3600 - 150 * i, 400, .3, .035, .07, .35, .3), i * .05, 1 - .1 * i) for i in range(4)])
def coax(k): return add((shot(k, 640, .55, .13, 2.2, .1), 0, 1), (shot(k, 700, .5, .13, 2.2, .1), .045, .75))               # hai nong lech nhau
def shotgun(k):
    """shotgun 12: tieng no day va day hoi (khong phai tieng "bup" nghen), cu dam tram 60-110 Hz, roi moi len dan"""
    T = .5; boom = k.burst(T, 60, 9500, lambda f: 1 / (1 + (np.log2(f / 420) / 1.75)**2) + .10 * (f > 2200), lambda f: .05 * (220 / f)**.55 + .008)
    kick = tone(T, k.j(215), k.j(68), .022, .10); air = k.burst(.3, 1400, 9000, lambda f: 1, lambda f: .035)
    b = add((np.tanh(3.2 * add((crack(.0016), 0, 1.6), (boom, .0004, 2.6), (kick, .0008, .55), (air, .001, .5))), 0, 1), (tone(T, 125, 62, .04, .09), 0, .12))
    b = k.reverb(b, .62, .24, 2100); c = k.burst(.05, 700, 9000, lambda f: 1, lambda f: .009)
    return add((b, 0, 1), (c, .33, .13), (metal(k, (1250, 2130, 3400), .016), .33, .16), (c * .9, .435, .15), (metal(k, (930, 1710, 2900), .02), .435, .2))
def mortar(k):                                                          # "thump" rong cua ong coi
    hollow = sum(tone(.5, f * 1.25, f, .03, .11 / i**.7) / i / (1.8 if i == 1 else 1) for i, f in ((1, k.j(128)), (2, k.j(265)), (3, k.j(430))))
    return k.reverb(np.tanh(1.8 * add((hollow, 0, 1), (k.burst(.4, 90, 5000, lambda f: (180 / f)**.6, lambda f: .06 * (180 / f)**.5), 0, .5), (crack(.0018), 0, .5))), .6, .2, 1500)
def hunter(k): return rocket(k, .85, 1500, 1.05, 1.25)
def bradley(k): return rocket(k, .6, 2300, .75, .8)
def aprocket(k): return rocket(k, .7, 1900, .85, .9)
def raptor(k):                                                          # tha khoi khoang bung, 0.05 giay sau moi no may
    return add((metal(k, (520, 870, 1490), .03, .15), 0, .16), (k.burst(.08, 150, 3000, lambda f: (300 / f)**.4, lambda f: .012), 0, .3), (rocket(k, 1.0, 2700, 1.25, .9), .05, 1))
def lheavy(k): return laser(k, 2100, 210, .5, .05, .13, .65, .35)
def lair(k): return laser(k, 2900, 330, .4, .042, .095, .4, .35)
def lrobot(k): return laser(k, 1700, 260, .5, .06, .12, .55, .3)
def lraptor(k): return laser(k, 4200, 520, .28, .03, .055, .3, .3)

def supply(k):                                                           # tieng du bung gio, thung cham dat, chot kim loai bat mo
    gust = k.sweep(.85, lambda t, f: np.exp(-.5 * (np.log(np.maximum(f, 1) / (520 - 220 * min(1, t / .8))) / .55)**2) * (.35 + .65 * abs(np.sin(9 * t))) * min(1, t / .12) * max(0, 1 - t / .85)); gust /= np.abs(gust).max()
    drop = lambda: add((tone(.3, k.j(150), k.j(58), .03, .075), 0, 1.), (k.burst(.16, 180, 2600, lambda f: (300 / f)**.5, lambda f: .03), 0, .28), (metal(k, (1850, 2700, 4100), .03), .012, .22))
    latch = add((metal(k, (2300, 3400, 5200), .05, .2), 0, .5), (metal(k, (2900, 4300), .045, .2), .085, .42))
    return k.reverb(add((gust, 0, .5), (drop(), .62, .95), (latch, .84, .8)), .5, .16)

def scan(k):                                                             # nap nang luong tu quy dao roi xung "ping" quet ra
    t = t_(1.5); up = np.sin(2 * np.pi * (180 * t + 420 * t**2)) * np.clip(t / .35, 0, 1) * np.exp(-np.maximum(0, t - .35) / .03) * .5
    ping = add(*[(tone(1.1, f, f * .985, .3, .28, np.sin, .002), 0, g) for f, g in ((1180, 1), (1774, .4), (2362, .22))])
    blip = add(*[(tone(.05, k.j(f), f, .1, .02), i * .07, .35) for i, f in enumerate((2100, 2650, 2100, 3150, 2650))])
    return k.reverb(np.tanh(1.3 * add((up, 0, .8), (ping, .37, .8), (tone(.5, 260, 90, .06, .12), .37, .6), (blip, .55, .5))), .9, .35, 4000)
def mark(k):                                                             # ba tieng khoa muc tieu, roi tia chieu xuong
    beep = lambda f, T: tone(T, f, f, .1, T * .7, saw, .001) * np.minimum(1, (T - t_(T)) / .006)
    lock = add((beep(1050, .055), 0, .6), (beep(1050, .055), .11, .6), (beep(1400, .055), .22, .6), (beep(2100, .22), .33, .7))
    return k.reverb(np.tanh(1.3 * add((lock, 0, 1), (laser(k, 3200, 260, .5, .06, .12, .7, .5), .36, .7))), .6, .2, 3500)
def skylaunch(k):                                                       # ray dien tu nap roi phong, dong co drone vut di
    t = t_(.42); hum = np.sin(2 * np.pi * (90 * t + 620 * t**2)) * np.clip(t / .3, 0, 1) * np.clip((.42 - t) / .02, 0, 1)
    return k.reverb(np.tanh(1.3 * add((hum, 0, .5), (metal(k, (410, 690, 1230), .05, .2), .40, .35), (tone(.3, 240, 60, .05, .1), .40, .8), (rocket(k, 1.0, 3000, 1.2, .8), .41, .9))), .6, .18, 3800)
def skybomb(k):                                                         # tia tu nap roi no tram
    return k.reverb(np.tanh(1.3 * add((laser(k, 2600, 180, .5, .07, .14, .7, .5), 0, .8), (tone(.7, 120, 34, .08, .22), .10, 1), (k.burst(.6, 60, 1500, lambda f: (300 / f)**.5, lambda f: .16), .10, .8))), .7, .2, 3200)

#        ten trong INI           ham       file   so bien the, am luong INI, so tieng cung luc, lech cao do %
SOUNDS = {
    'USBulldogAttack':     (bulldog,  'ubdga', 3, 72, 4, 6),
    'USShockAttack':       (shock,    'ushka', 3, 70, 3, 5),
    'USBradleyAttack':     (bradley,  'ubrda', 3, 55, 4, 8),
    'USRangerAttack':      (rifle,    'urnga', 4, 60, 4, 6),
    'USTankHunterAttack':  (hunter,   'uthna', 3, 62, 4, 7),
    'USMortarAttack':      (mortar,   'umtra', 3, 72, 4, 7),
    'USHumveeAttack':      (hmg,      'uhmga', 4, 60, 4, 6),
    'USApacheGunAttack':   (apgun,    'uapga', 4, 58, 5, 6),
    'USApacheRocketAttack':(aprocket, 'uapra', 3, 58, 4, 8),
    'USApacheLaserAttack': (lair,     'uapla', 3, 72, 4, 5),
    'USAbramsAttack':      (abrams,   'um1aa', 4, 80, 3, 5),
    'USAbramsGunAttack':   (coax,     'um1ga', 4, 54, 4, 6),
    'USAbramsLaserAttack': (lheavy,   'um1la', 3, 74, 4, 4),
    'USRobotLaserAttack':  (lrobot,   'urbla', 3, 70, 4, 5),
    'USPeaceAttack':       (shotgun,  'uptra', 4, 90, 4, 5),
    'USRaptorAttack':      (raptor,   'uf2ma', 3, 66, 4, 6),
    'USRaptorLaserAttack': (lraptor,  'uf2la', 4, 72, 5, 5),
    'USOrbitalScan':       (scan,     'uoscn', 1, 78, 1, 1),
    'USTargetMark':        (mark,     'uomrk', 1, 76, 1, 1),
    'USResupply':          (supply,   'uarsd', 2, 74, 1, 2),
    'USLinebackerGun':    (aagun,    'ulbga', 4, 60, 4, 6),
    'USLinebackerRocket': (aarocket, 'ulbma', 3, 52, 4, 8),
    'USLinebackerLaser':  (laa,      'ulbla', 3, 70, 4, 5),
    'USSkyLaunch':         (skylaunch,'uskla', 2, 68, 3, 4),
    'USSkyBombAttack':     (skybomb,  'uskba', 3, 72, 3, 5),
}
names = lambda n: [f'{SOUNDS[n][1]}{i + 1}' for i in range(SOUNDS[n][2])]

def finish(x):
    x = np.concatenate([x, np.zeros(SR // 4)]); N = len(x); X = np.fft.rfft(x); f = np.fft.rfftfreq(N, 1 / SR); X = X * hipass(f, 62) / (1 + (f / 9800)**12); x = np.fft.irfft(X, N)[:N // 2 * 2][::2]
    x = x / np.abs(x).max(); e = np.nonzero(np.convolve(x * x, np.ones(440) / 440, 'same') > db(-50)**2)[0][-1] + 1; x = x[:e].copy(); n = min(len(x), 1500); x[-n:] *= np.linspace(1, 0, n)**1.5
    return x * db(-1)

def make(name):
    fn, _, n, *_ = SOUNDS[name]; return [finish(fn(Kit(zlib.crc32(f'{name}{i}'.encode())))) for i in range(n)]

def write(p, x):
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR // 2); w.writeframes((x * 32767).round().astype('<i2').tobytes())

def ini():
    o = ['; Am thanh vu khi cua mod. Sinh tu tools/make_sounds.py, khong sua tay.', '', '[SoundList]'] + [f'+={n}' for n in SOUNDS]
    for n, (_, _, _, v, lim, sh) in SOUNDS.items(): o += ['', f'[{n}]', 'Sounds=' + ' '.join(names(n)), 'Control=random', f'Volume={v}', 'VShift=8', f'FShift=-{sh} {sh}', f'Limit={lim}']
    return '\n'.join(o) + '\n'

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in sys.argv[2:] or SOUNDS:
        for f, x in zip(names(n), make(n)): write(f'{out}/{f}.wav', x)
    open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'mod', 'soundmod.ini'), 'w').write(ini())
