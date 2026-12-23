"""Ghep nha AFC HQ tu anh Blender: than, san (BibShape), radar, den, nang cap Drop Control, canh xay. Mat na tung lop lay tu SHP dang dung (dang khong doi).
Chay: python3 tools/blender/ghep_hq.py <unit.pal> <thu muc dump> <thu muc anh> assets/allied/ggafhq <thu muc ra>"""
from ghep import *

if __name__ == '__main__':
    A = os.path.dirname(T) + '/'; L = {n: load(A + n + '.shp').copy() for n in ('ggafhq', 'ggafhqbb', 'ggafhq_a', 'ggafhq_b', 'ggafdc', 'ggafhqmk')}; b, bb, a, d, c, mk = L.values(); N = 24
    cu = np.where(a[0] > 0, a[0], np.where(b[0] > 0, b[0], bb[0])); g = khop('a0', sang(cu) * 1.08)        # nhich len mot chut: tinh ca duong bang toi thi trung binh phai tren san 75 cua test
    with Pool(4) as p:
        than = [x[0] for x in p.map(do, [('than', 0, 0, g), ('thanhong', 1, 0, g)])]
        for i, (r, s) in enumerate(('ac', 'bd')):
            F = [x[0] for x in p.map(do, [(f'{r}{k}', i, 0, g) for k in range(N)], 4)]; G = [x[0] for x in p.map(do, [(f'{s}{k}', i, 0, g) for k in range(N)], 4)]
            nen = np.where(F[0] > 0, F[0], than[i])                              # than nhan anh sang hat tu den
            dong = (a[i * N:(i + 1) * N] > 0).any(0) | (d[i * N:(i + 1) * N] > 0).any(0); nen = np.where(dong, than[i], nen)
            for X in (b, bb): m = X[i] > 0; X[i] = np.where(m, np.where(nen > 0, nen, X[i]), 0)
            for k in range(N):
                for X, Y in ((a, F), (d, F), (c, G)): j = i * N + k; m = X[j] > 0; X[j] = np.where(m, np.where(Y[k] > 0, Y[k], X[j]), 0)
        b[2] = b[1]; M = [x[0] for x in p.map(do, [(f'mk{k}', 0, 0, g) for k in range(30)], 4)]
        for k in range(30): mk[k] = M[k]
    for n, X in L.items(): save(f'{O}/{n}.shp', X)
    print('ggafhq xong')
