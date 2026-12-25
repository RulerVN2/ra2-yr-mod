"""Tach than va thap cho make_wrecks.py: xe co truc thap lech tam (Halberd, Arashi), xe mot khoi (Battle Fortress: be ten lua tren noc bat ra) va nguoi may nhieu khop (Tengu: than tren bat khoi doi chan).
Chay: python3 tools/make_wreck_parts.py <normals.json> <thu_muc_ra>      roi  python3 tools/make_wrecks.py <normals.json> <thu_muc_ra> assets/die eubst pazep pabfr patng
"""
import json, os, struct, sys
import numpy as np
from polish_abrams import load, save
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')

def cloud(p, off=(0, 0, 0), frame=0):
    """moi voxel cua moi khop, o vi tri khung hinh `frame` cua .hva: toa do, mau, phap tuyen"""
    head, L = load(p); b = open(p[:-4] + '.hva', 'rb').read(); nf, ns = struct.unpack('<2I', b[16:24]); M = np.array(struct.unpack_from('<%df' % (12 * nf * ns), b, 24 + 16 * ns)).reshape(nf, ns, 3, 4)[frame]; o = []
    for (t, V), m in zip(L, M):
        det = struct.unpack('<f', t[12:16])[0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); d = np.array(list(t[88:91])); q = mn + (np.array(list(V)) + .5) * (mx - mn) / d; v = np.array([w[:2] for w in V.values()]); o.append((q @ m[:, :3].T + m[:, 3] * det + off, v[:, 0], v[:, 1], m[:, :3]))
    return o

def emit(out, name, parts, nn):
    """gop thanh mot khoi, o vuong canh 1"""
    head, L = load(f'{A}/latin/ltjag.vxl'); t = L[0][0]; P = np.concatenate([p for p, *_ in parts]); lo = np.floor(P.min(0)); d = (np.floor(P.max(0) - lo) + 1).astype(int); V = {}
    for p, c, n, R in parts:
        N = nn[np.minimum(n, 243)] @ R.T; k = np.floor(p - lo).astype(int); i = (N @ nn[:244].T).argmax(1)
        for a, b, e in zip(map(tuple, k), c, i): V[tuple(int(x) for x in a)] = [int(b), int(e)]
    save(f'{out}/{name}.vxl', head, [(t[:64] + struct.pack('<6f', *lo, *(lo + d)) + bytes(int(x) for x in d) + t[91:], V)])

if __name__ == '__main__':
    nn = np.array(json.load(open(sys.argv[1]))['nn']); o = sys.argv[2]; os.makedirs(o, exist_ok=True)
    for f, n, dx in (('allied', 'eubst', -7.4), ('pacific', 'pazep', -6), ('allied', 'eulnc', 0), ('pacific', 'pamiz', 0), ('pacific', 'patng', 0), ('ebloc', 'ebatg', 0), ('latin', 'ltcld', 0), ('allied', 'eublw', 10.4)): emit(o, n, cloud(f'{A}/{f}/{n}.vxl'), nn); emit(o, n + 'tur', cloud(f'{A}/{f}/{n}tur.vxl', (dx, 0, 0)), nn)
    (p, c, n, R), = cloud(f'{A}/pacific/pabfr.vxl'); q = (p[:, 2] > 30.5) & (abs(p[:, 1]) < 10) & (p[:, 0] > -24) & (p[:, 0] < 0); emit(o, 'pabfr', [(p[~q], c[~q], n[~q], R)], nn); emit(o, 'pabfrtur', [(p[q], c[q], n[q], R)], nn); print(q.sum(), 'voxel be ten lua')
