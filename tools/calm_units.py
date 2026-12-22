"""Lam diu cac xe tu them theo huong cua M1 Abrams: gop diem lom dom, deu huong sang, ha tong, giu mau phe.
Chi doi mau va normal, khong them bot voxel.
Chay MOT LAN tren file goc: python3 tools/calm_units.py <thu_muc_goc> <normals.json> <thu_muc_ra>
(file goc nam o commit 561e79f; chay lai tren file da lam se toi them)
"""
import json, os, sys
import numpy as np
from polish_abrams import load, save, SLATE

# slate/gray: cong them bao nhieu bac toi; hi: xam sang hon bac nay thi keo xuong; keep: phan duoi (banh, xich) khong gop mau
# edge: do sang cua mep giap (0 cho than cong, tranh van bac thang); thr: diem sang hon xung quanh bao nhieu thi gop
CFG = {
    'usbdg': dict(slate=2, gray=2, hi=50, keep=.45, edge=2, thr=14), 'usbdgtur': dict(slate=1, gray=2, hi=50, keep=0, edge=1, thr=14),
    'usbrd': dict(slate=1, gray=2, hi=50, keep=.45, edge=0, thr=14), 'usbrdtur': dict(slate=2, gray=1, hi=50, keep=0, edge=1, thr=20),
    'usapch': dict(slate=2, gray=1, hi=0, keep=0, edge=1, thr=20, white=True),
    'svapx': dict(slate=0, gray=0, hi=51, keep=.4, edge=0, thr=45), 'svapxtur': dict(slate=0, gray=0, hi=48, keep=0, edge=0, thr=45),
    'yustry': dict(slate=2, gray=1, hi=52, keep=.35, edge=0, thr=14), 'yustrytur': dict(slate=2, gray=1, hi=52, keep=0, edge=0, thr=14),
}
NEAR = [(a, b, c) for a in range(-2, 3) for b in range(-2, 3) for c in range(-2, 3) if 0 < a * a + b * b + c * c <= 5]

def calm(V, nn, pal, o):
    lum = pal @ [.3, .59, .11]; plain = lambda c: c in SLATE or 40 <= c <= 62; Z = max(k[2] for k in V)
    if o.get('white'):                                   # Apache: son trang -> xam xanh, nen dai bang -> mau phe
        for (x, y, z), v in V.items():
            if 38 <= v[0] <= 47: v[0] = 88 + (v[0] - 38) // 4
            elif v[0] in (198, 199) and x < 78: v[0] = 21 if v[0] == 198 else 23
    for _ in range(2):
        W = {}
        for (x, y, z), (c, n) in V.items():
            if not plain(c) or z < o['keep'] * Z: continue
            q = [V[k][0] for d in NEAR if (k := (x + d[0], y + d[1], z + d[2])) in V and plain(V[k][0]) and nn[min(V[k][1], 243)] @ nn[min(n, 243)] > .6]
            if len(q) < 5: continue
            s = sorted(q + [c], key=lambda i: lum[i]); mid = s[len(s) // 2]
            if lum[c] - lum[mid] > o['thr']: W[x, y, z] = mid
        for k, c in W.items(): V[k][0] = c
    N = {}
    for (x, y, z), (c, n) in V.items():
        b = nn[min(n, 243)]; a = b * 2
        for d in NEAR:
            k = (x + d[0], y + d[1], z + d[2])
            if k in V and (e := nn[min(V[k][1], 243)]) @ b > .55: a = a + e
        N[x, y, z] = int(np.argmax(nn @ a))
    for k, n in N.items():
        x, y, z = k; c = V[k][0]; f = lambda *d: (x + d[0], y + d[1], z + d[2]) not in V
        edge = f(0, 0, 1) and (f(0, 1, 0) or f(0, -1, 0) or f(1, 0, 0)) and not any((x + a, y + b, z + 1) in V for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        if c in SLATE: c = int(np.clip(c + o['slate'] - o['edge'] * edge, 86, 95))
        elif 40 <= c <= 60: c = min(60, (max(c, o['hi']) if c < o['hi'] else c) + o['gray'])
        V[k] = [c, n]

if __name__ == '__main__':
    src, nj, out = sys.argv[1:4]; J = json.load(open(nj)); nn = np.array(J['nn']); pal = np.array(J['pal'], float)
    for f, o in CFG.items():
        h, L = load(f'{src}/{f}.vxl')
        for i, (t, V) in enumerate(L):
            if i == 0: calm(V, nn, pal, o)
            for v in V.values(): v[1] = min(v[1], 243)
        save(f'{out}/{f}.vxl', h, L); print(f, [len(V) for _, V in L])
