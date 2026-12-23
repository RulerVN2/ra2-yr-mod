"""Ghep anh Blender (tools/blender/nha.py) thanh .shp theo bang mau don vi cua game goc; bong lay tu tep .shp hien co.
Chay: python3 tools/blender/ghep.py <unit.pal> <thu muc dump> <thu muc anh> <assets/.../ten nha, khong duoi> <thu muc ra>
"""
import json,os; from multiprocessing import Pool
import sys, numpy as np; from PIL import Image
UP=np.frombuffer(open(sys.argv[1],'rb').read(),np.uint8).reshape(256,3).astype(float)*255/63
OK=np.array([i for i in range(32,200) if not 96<=i<112 and not 144<=i<162 and not 168<=i<176 and not 192<=i]); OKG=np.array([9,10,*range(32,204)]); LW=np.array([.3,.59,.11])
def near(c,ok):
    if not len(c): return np.zeros(0,int)
    k=np.clip(np.round(c/3),0,85).astype(int); u,inv=np.unique(k,axis=0,return_inverse=True); q=u*3.; d=q[:,None]-UP[ok][None]; m=d.mean(2,keepdims=True); return ok[(((d-m)**2@np.array([.34,.45,.21]))*1.2+(d**2)@np.array([.34,.45,.21])).argmin(1)][inv.ravel()]
def box(a,ss): h,w=a.shape[:2]; return a.reshape(h//ss,ss,w//ss,ss,-1).mean((1,3))
def frame(c,m,ss,gain=.95,gam=1.22,net=1.0,anim=False,team=1.,burn=None):
    c=np.array(Image.open(c),float); m=np.array(Image.open(m),float); al=c[...,3:]/255; C=box(c[...,:3]*al,ss); A=box(al,ss)[...,0]; M=box(m[...,:3]*(m[...,3:]/255),ss)/255; s=A>.44; C=C/np.maximum(A,.01)[...,None]; M=M/np.maximum(A,.01)[...,None]
    tm=s&(M[...,0]>.5); gl=s&(M[...,2]>.4)&~tm; bd=s&~tm&~gl; L=C@LW
    bl=lambda a:sum(np.roll(a,(i,j),(0,1)) for i in(-1,0,1) for j in(-1,0,1)); N=s.astype(float); loc=L-bl(L*N)/np.maximum(bl(N),1); B=255*np.clip(C/255*gain,0,1)**gam; B=B*np.clip(1+net*loc/np.maximum(L,26),.5,1.5)[...,None]
    P=np.pad(s,1); ed=s&~(P[1:-1,:-2]&P[1:-1,2:]&P[2:,1:-1]&P[:-2,1:-1]); 
    if not anim: B[ed]*=.55
    g=B@LW; B=g[...,None]+(B-g[...,None])*np.where(B[...,2:]>B[...,:1],.5,.85)      # anh lanh hat len thep: bot xanh, vi bang mau game chi co xam nga tim
    B=B+np.random.default_rng(3).uniform(-3,3,s.shape)[...,None]*np.array([1,1,1]); 
    if burn is not None:
        h,w=s.shape; y,x=np.mgrid[0:h,0:w]; x=x-w/2; y=y-h/2+22; n=np.random.default_rng(7); no=n.uniform(-.5,.5,s.shape); no=(no+bl(no)/9*2)/1.6; bt=np.zeros(s.shape)
        for X,Y,A_,D in burn: a=np.hypot((x-X)/A_,(y-Y)/D); bt=np.maximum(bt,np.clip((1.15-a+no*.5)*1.3,0,1))
        B=B*(.80-.66*bt)[...,None]+np.array([9,7,5.])*bt[...,None]; lua=(bt>.8)&(no>.36)&bd; B[lua]=(210,96,20); sm=tm&(bt>.4); tm=tm&~sm; bd=bd|sm; B[sm]=(24,22,20); L=L*(1-.4*bt)
    f=np.zeros(s.shape,np.uint8); f[bd]=near(B[bd],OK); f[gl]=near(C[gl],OKG); lt=np.clip(L*team*np.clip(1+net*loc/np.maximum(L,26),.6,1.4),0,255); f[tm]=np.clip(np.round(31.5-lt[tm]/14.2+3*(ed[tm]&(not anim))),16,31); return f,s&(M[...,1]>.5)
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); from vanilla_grade import load,save
_,_,D,R,T,O=sys.argv; os.makedirs(O,exist_ok=True); inf=json.load(open(D+'/info.json')); ss=3; TEN=os.path.basename(T)
def do(a): n,bad,anim=a; return frame(f'{R}/{n}_c.png',f'{R}/{n}_m.png',ss,anim=anim,burn=inf['burn'] if bad else None)
if __name__=='__main__':
    b,a,m=load(T+'.shp'),load(T+'_a.shp'),load(T+'mk.shp'); print(b.shape,a.shape,m.shape); N=24
    with Pool(4) as p:
        body=p.map(do,[('than',0,0),('thanhong',1,0)]); L=[p.map(do,[(f'{c}{k}',i,0) for k in range(N)]) for i,c in enumerate('ab')]; mk=p.map(do,[(f'mk{k}',0,0) for k in range(30)])
    nb=b.copy(); na=a.copy(); h=len(b)//2
    for i in (0,1):
        g=np.stack([np.where(l,0,f) for f,l in L[i]]); t=body[i][0].copy(); m0=(g>0); f0=g[0]; t=np.where((t>0)&(f0>0),f0,t)                 # than lay anh sang cua loi khien
        lv=np.stack([np.where(l,f,0) for f,l in L[i]]); U=(lv>0).any(0); na[i*N:(i+1)*N]=np.where(U&(lv==0),t,lv); t[U]=0; nb[i]=t; nb[i+0 if i==0 else 1]=t
    if h>2: nb[2]=nb[1]
    nm=m.copy(); nm[:30]=np.stack([f for f,_ in mk]); nb[h:]=b[h:]
    save(O+'/'+TEN+'.shp',nb); save(O+'/'+TEN+'_a.shp',na); save(O+'/'+TEN+'mk.shp',nm); print('xong')
