"""Ban laser cua Apache: thay sung may duoi mui bang nong laser soc do nhu Abrams. Dau nong giu dung cho cu.
Chay: python3 tools/make_apache_laser.py <normals.json> <assets/usa_t2>
"""
import json, shutil, sys
import numpy as np
from polish_abrams import load, save

nj, d = sys.argv[1:3]; nn = np.array(json.load(open(nj))['nn']); h, L = load(f'{d}/usapch.vxl'); V = L[0][1]
for k in [k for k in V if k[0] >= 121 and k[2] <= 3]: del V[k]
Y, Z = 32, 2
for x in range(118, 136):
    r = 2.7 if x < 131 else 2.2 if x < 134 else 1.5
    c = 200 if x in (122, 123, 126, 127, 131) else 94 if x < 131 else 57 if x < 134 else 200
    for y in range(-3, 4):
        for z in range(-3, 4):
            q = y * y + z * z
            if q <= r * r and (x, Y + y, Z + z) not in V:
                n = np.array([1. if x == 135 else 0, y + .01, z + .01]); V[x, Y + y, Z + z] = [38 if x == 135 and q < 1 else c, int(np.argmax(nn @ (n / np.linalg.norm(n))))]
for s in (-1, 1):                                    # day dan nang luong do doc bung truoc
    for x in range(104, 118):
        q = [k for k in V if k[0] == x and k[2] == 4 and (k[1] - Y) * s > 0]
        if q: V[max(q, key=lambda k: k[1] * s)][0] = 200
save(f'{d}/usapchl.vxl', h, L); shutil.copy(f'{d}/usapch.hva', f'{d}/usapchl.hva'); print(len(V))
