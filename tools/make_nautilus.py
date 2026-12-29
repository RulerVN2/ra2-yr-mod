"""Nautilus PsiCorp Submarine (ban 171): tau ngam vo xoay oc cua Yuri va qua min tu cua no.
Chay: python3 tools/make_nautilus.py <thu_muc_ra> <data.json>    (data.json: {'nn': phap tuyen, 'pal': unittem.pal 0..255})
Thiet ke (vo oc, con mat, ba gia min, vay ca duoi, mo moc) la cua chu mod. Than tau dung lai bang hinh hoc rieng (cac lat cat doc than),
khong lay tu bsub.vxl cua game nhu ban goc trong goi, nen dua duoc vao repo."""
import json, os, struct, sys
import numpy as np
from scipy.ndimage import binary_erosion, binary_fill_holes, gaussian_filter
from make_bradley import seg
from polish_abrams import load, save

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
NN = None
TOI = .72     # keo do sang ve muc xe cua Mental Omega (ban 171)

def toi(V, pal, f):
    """lam toi mot bo voxel: mau thuong doi sang mau gan nhat voi (mau cu x f); mau phe ha hai bac; mau phat sang (tu 192) giu nguyen"""
    ok = np.arange(32, 192); to = {}
    for c in range(32, 192): to[c] = int(ok[(((pal[ok] - pal[c] * f)**2) @ [.3, .59, .11]).argmin()])
    for v in V.values(): v[0] = min(31, v[0] + 2) if 16 <= v[0] < 32 else to.get(v[0], v[0])
#        x    nua rong  day  dinh
LAT = [(1, 3.0, 6, 11), (4, 8.0, 3, 14), (12, 10.5, 1, 15), (22, 12.0, 0, 14.5), (40, 12.5, 0, 14), (50, 13.0, 0, 19), (58, 12.0, .5, 20), (66, 9.5, 1.5, 16.5), (74, 5.5, 3, 11.5), (80, 1.2, 5, 8)]

def begin(lo, d):
    global C, x, y, z, a, p, origin
    origin = np.array(lo, float); C = np.zeros(d, np.uint8)
    x, y, z = p = np.meshgrid(*(o + np.arange(n) * .5 for o, n in zip(lo, d)), indexing='ij'); a = abs(y)

def paint(m, c): C[m] = c
def tube(A, B, r, c, R=None): paint(seg(p, None, A, B, r, R), c)
def egg(X, Y, H, L, W, T, c): paint(((x - X) / L)**2 + ((y - Y) / W)**2 + ((z - H) / T)**2 < 1, c)

def hull():
    X, W, B, T = (np.array(v, float) for v in zip(*LAT)); w, b, t = np.interp(x, X, W), np.interp(x, X, B), np.interp(x, X, T)
    m, h = (b + t) / 2, (t - b) / 2
    return (x >= X[0]) & (x <= X[-1]) & ((a / w)**2.6 + np.abs((z - m) / h)**2.4 <= 1), w

def write(out, n, scale, anchor):
    solid = binary_fill_holes(C > 0); skin = solid & ~binary_erosion(solid); K = np.array(np.where(skin)).T
    g = gaussian_filter(solid.astype(float), 1.12, mode='constant')
    m = -np.array([u[skin] for u in np.gradient(g)]).T
    m /= np.maximum(np.linalg.norm(m, axis=1, keepdims=True), 1e-5)
    V = {tuple(map(int, k)): [int(c), int(v)] for k, c, v in zip(K, C[skin], (m @ NN.T).argmax(1))}
    toi(V, PAL, TOI)
    mn = (origin - np.array(anchor) - .25) * scale; mx = mn + np.array(C.shape) * .5 * scale
    head, L = load(f'{ROOT}/assets/usa_t3/uslbktur.vxl'); t0 = L[0][0]
    save(f'{out}/{n}.vxl', head, [(t0[:64] + struct.pack('<6f', *mn, *mx) + bytes(C.shape) + t0[91:], V)])
    open(f'{out}/{n}.hva', 'wb').write(open(f'{ROOT}/assets/usa_t3/uslbktur.hva', 'rb').read())
    print(n, len(V))

def nautilus(out):
    begin((-5, -23, -1), (180, 93, 76))
    S, w = hull()
    C[S] = 91
    paint(S & (z < 5), 55); paint(S & (z < 2.5), 57)
    paint(S & (z >= 12) & (a > 5), 89)
    paint(S & (a > 5) & (abs(z - 5) < .6), 131)
    # mang mau phe doc man va tren boong (thay cac mang tim cua than goc)
    paint(S & (a > w - 2.2) & (x > 17) & (x < 47) & (abs(z - 9.5) < 1.9), 21)
    paint(S & (z > 12) & (x > 4) & (x < 13) & (a < 6), 21)
    # o luoi tan nhiet duoi boong sau
    paint(S & (z > 12) & (x > 6) & (x < 18) & (a > 6) & (x % 2.5 < .9), 57)
    # seam lines around pressure hull
    for k in [14,24,32,40,48]:
     paint(S&(a>5)&(abs(x-k)<.4)&(z>5),55)
    for s in [-1,1]:
     # swept diving planes and side vents
     tube((60,10*s,7),(52,21*s,6),2.6,20,1)
     tube((63,10*s,6.7),(53,21*s,6),1,130,.55)
     for k in range(5):
      tube((27+2*k,11*s,8),(26+2*k,10*s,11.8),.74,56)
     # forward cheek fairings with paired torpedo shutters
     tube((54,11*s,11),(68,8*s,8),4,90,3.1)
     tube((53,11*s,14),(67,8*s,10),1.7,21,1)
     tube((56,13*s,13),(67,9*s,10),.88,130,.68)
     tube((67,8*s,8),(69,8*s,8),3.25,131)
     tube((69,8*s,8),(70,8*s,8),2.5,56)
     tube((70,8*s,8),(70.5,8*s,8),1.65,62)
     egg(68,8*s,11,1,1.2,.66,192)
     # rear hydroplanes, brass shrouds
     tube((9,3*s,6),(4,10*s,6),2.1,90,.8)
     tube((8,3*s,6),(5,10*s,6),1.4,20,.58)
     tube((10,4*s,8),(1,4*s,8),2.45,55,2.8)
     tube((2,4*s,8),(0,4*s,8),3,131)
     egg(-.25,4*s,8,1,2.3,2.3,57)
     egg(-1,4*s,8,1,1,1,129)
    # raised bow spine, chevrons
    tube((57,0,21),(77,0,8),4.3,90,1.6)
    for s in [-1,1]:
     tube((59,2*s,23),(78,1*s,8),1.2,20,.68)
     tube((57,4*s,21),(73,3*s,10),.68,131,.45)
    # bridge with dark visor and staggered masts
    egg(54,0,21,8,6,5,90)
    egg(55,0,24,6,4.7,4.7,20)
    egg(55,0,27,5.6,4.8,1.6,56)
    egg(56,0,27.2,5.3,4.3,.75,193)
    egg(54,0,28.5,5.35,4.6,1.45,89)
    for s in [-1,1]:
     tube((51,s*2,27),(51,s*2,31+s),.74,55)
     tube((51,s*2,31+s),(53,s*2,31+s),.83,130)
    # three exposed magnetic buoys on transverse cradles
    paint((x>=16)&(x<=48)&(a<=5.6)&(z>=11)&(z<=14),55)
    for s in [-1,1]:
     tube((15,5*s,14),(48,5*s,14),1.2,130)
     tube((15,6*s,13),(48,6*s,13),1,21)
    for k in [22,32,42]:
     d=np.hypot(x-k,y)
     paint((d<=4.6)&(z>13)&(z<=15),57)
     paint((d<=4.25)&(z>15)&(z<16),131)
     egg(k,0,15,3.95,3.95,3.85,21)
     paint((d<3.55)&(abs(z-17)<.45),193)
     egg(k,0,18.45,1.7,1.7,.88,129)
     for j in [-1,1]:
      tube((k,4*j,15),(k,3*j,18),.69,55)
    # fin and rear dispenser
    paint((x>3)&(x<15-.66*(z-14))&(a<1.5)&(z>=12)&(z<=23),91)
    paint((x>3)&(x<15-.66*(z-14))&(a<1.56)&(z>=19)&(z<22),20)
    tube((12,0,12),(21,0,14),2.2,90)
    # Nautilus shell bridge, bilateral brass spiral and iris
    paint((z>=22)&(x>=47)&(x<62),0)
    paint((C==91)|(C==90),94)
    paint(C==89,91)
    R=np.hypot(x-53,(z-22)*1.18)
    theta=np.arctan2(z-22,x-53)
    paint((R<=10.6)&(a<=5.2),94)
    paint((R<=9.65)&(a<=5.65),22)
    paint((R<=8.95)&(a<=6),94)
    spiral=(R-3.0+theta*1.09)%6.85
    paint((R<=9.9)&(R>=3.0)&(spiral<1.55)&(a<=6.65),128)
    paint((R<=3.45)&(a<=6.6),18)
    paint((R<=2.25)&(a<=7),192)
    paint((abs(x-53)<.65)&(abs(z-22)<1.95)&(a<=7.5),62)
    paint((R>9.5)&(R<10.8)&(a<3.6),20)
    paint((R>9.9)&(R<10.95)&(a<1.1),130)
    for s in (-1,1):
     # swept manta fins tipped with brass
     u=(a-9)/13
     v=x-(58-17*u*u)
     fin=(u>=0)&(u<=1)&(abs(v)<(10-7*u))&(y*s>0)
     h=z-(8+4*u*u)
     paint(fin&(abs(h)<=2.1-1.25*u),93)
     paint(fin&(abs(h)<=2.3-1.3*u)&(v>3-5*u),20)
     paint(fin&(abs(h)<=2.4-1.3*u)&(v>8-7*u),128)
     # three folded armor plates on each mine rail
     for k in (22,32,42):
      t=x-k+.55*(a-7)
      sh=(y*s>0)&(a>5)&(a<12)&(abs(t)<4.6)&(z>=8)&(z<16-.72*(a-5))
      paint(sh,92)
      paint(sh&(t>1),21)
      paint(sh&(t>3.4),130)
     # long hooked bow guards
     tube((59,12*s,13),(72,10*s,11),2.4,94,2.0)
     tube((72,10*s,11),(82,4*s,7),2,94,.5)
     tube((59,12*s,15),(72,10*s,12.6),1.2,18,1.1)
     tube((72,10*s,12.6),(82,4*s,7),1.1,128,.55)
     tube((63,3*s,20),(75,2*s,11),1.1,130,.65)
     tube((61,2*s,21),(67,1*s,17),1.3,192,.85)
     # twin tail blades
     tube((14,4*s,10),(3,10*s,17),2.3,93,.85)
     tube((14,4*s,12),(3,10*s,18),1,18,.6)
    for s in (-1,1):
     tube((43,s*4,19),(36,s*7,13),2,94,1)
     tube((44,s*5,21),(38,s*7,15),1,20,.6)
     tube((60,s*5,20),(74,s*3,10),2.2,93,1)
     tube((61,s*6,20),(74,s*3,10.8),.95,130,.58)
     for j in range(3):
      tube((55+j*2,s*13,14),(52+j*2,s*14,11),.65,58)
     for j in (22,32,42):
      tube((j-3,s*6,15.5),(j-6,s*11,12),.7,55,.65)
    write(out, 'ynaut', 1.18, (37, 0, 0))

def mine(out):
    begin((-10,-10,-1),(41,41,34))
    r=np.hypot(x,y)
    egg(0,0,5,7.2,7.2,5.45,91)
    paint((r<=7.55)&(abs(z-5)<1.45),55)
    paint((r<=7.86)&(abs(z-5)<.7),130)
    egg(0,0,8,5.4,5.4,4.8,20)
    paint((r<5.2)&(abs(z-10)<.66),193)
    egg(0,0,12,2.5,2.5,1.66,129)
    for j in range(6):
     u,v=np.cos(j*np.pi/3),np.sin(j*np.pi/3)
     tube((4*u,4*v,7),(8*u,8*v,11),1.1,55,.78)
     egg(8*u,8*v,11,1.12,1.12,1.12,192)
    write(out,'ynmag',1,(0,0,0))


if __name__ == '__main__':
    J = json.load(open(sys.argv[2])); NN, PAL = np.array(J['nn']), np.array(J['pal'], float); nautilus(sys.argv[1]); mine(sys.argv[1])
