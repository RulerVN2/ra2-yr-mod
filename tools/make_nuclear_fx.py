"""Hieu ung cua Nuclear Converter (Eastern Bastion):
ebnbx  vu no hat nhan nho cua Bombardier: cung ho voi vu no cua Svarog nhung bang nua co, mau svwfx.pal
eblqa  vong phong xa cua Liquidator: tia ngan ban toa ra, giua rong. Dang chuyen dong hoc tu Eradicator cua Mental Omega (vong tron no ra, lap lien tuc), net ve rieng, det theo mat dat, mau svlqfx.pal
Chay: python3 tools/make_nuclear_fx.py assets/ebloc
"""
import sys
import numpy as np
from make_chrono_tank_fx import Ink
from make_orbital_fx import ease, shp
from make_svarog_fx import burst

def aura(N=20):
    """vong tia ngan ban toa ra tu chan, giua rong; hai dot moi vong lap, noi lien khong giat. Chua trong cho dung cua nguoi linh"""
    g = np.random.default_rng(17); TAU = 6.2832; o = []; D = 14; n = 58
    T = [[(i * TAU / n + g.uniform(-.05, .05), g.uniform(.9, 1.1), g.uniform(2.5, 8.5) * (1.5 if g.random() < .14 else 1), g.uniform(.55, 1.1), g.uniform(-1.2, 1.2)) for i in range(n)] for _ in range(2)]
    for t in range(N):
        k = Ink(130, 84); C = 2
        for d, tia in enumerate(T):
            u = ((t - d * N // 2) % N) / D
            if u >= 1: continue
            R = 7 + 45 * u**.8; w = np.sin(np.pi * min(1, .12 + u * .9))**.6                                       # no nhanh, nhat dan khi ra xa
            for a, r, l, v, b in tia:
                if (a * 97) % 1 < (u - .55) * 1.5: continue                                                          # tia tat dan tung cai o cuoi dot
                c, q = np.cos(a), np.sin(a); f = lambda x: (c * x, C + q * x * .56 - 2.5 * u + b); h = l * min(1, u * 3); k.line(f(R * r), f(R * r + h), 1.5, .95 * v * w, .32 * v * w); k.blob(f(R * r), 1.5, 1.1 * v * w)
        nguoi = (abs(k.x) < 7) & (k.y > C - 28) & (k.y < C + 1); k.a[nguoi] = 0; o.append(k.out(.16))
    return o

if __name__ == '__main__':
    for n, F in (('ebnbx', burst(N=18, seed=44, Z=.5)), ('eblqa', aura())): shp(f'{sys.argv[1]}/{n}.shp', F); print(n, len(F), F[0].shape)
