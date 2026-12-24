"""Ghep anh Blender (tools/blender/nha.py) thanh .shp theo bang mau don vi cua game goc; bong lay tu tep .shp hien co.
Chay: python3 tools/blender/ghep.py <unit.pal> <thu muc dump> <thu muc anh> <assets/.../ten nha, khong duoi> <thu muc ra>
"""
import json,os; from multiprocessing import Pool
import sys, numpy as np; from PIL import Image
UP=np.frombuffer(open(sys.argv[1],'rb').read(),np.uint8).reshape(256,3).astype(float)*255/63
OK=np.array([i for i in range(32,200) if not 96<=i<112 and not 144<=i<162 and not 168<=i<176 and not 192<=i]); OKG=np.array([9,10,*range(32,204)]); OKW=np.array([i for i in range(32,192) if not 168<=i<176 and not 80<=i<96]); OKI=OK[(OK<84)|(OK>=96)]; LW=np.array([.3,.59,.11]); OKX=np.union1d(OKW,np.arange(168,176)); OKGX=np.union1d(OKG,[3,4,5])   # nha Soviet duoc dung gach hong va dong vang; hai bang sau cho nha hat nhan: co xanh la
def near(c,ok):
    if not len(c): return np.zeros(0,int)
    k=np.clip(np.round(c/3),0,85).astype(int); u,inv=np.unique(k,axis=0,return_inverse=True); q=u*3.; d=q[:,None]-UP[ok][None]; m=d.mean(2,keepdims=True); return ok[(((d-m)**2@np.array([.34,.45,.21]))*1.2+(d**2)@np.array([.34,.45,.21])).argmin(1)][inv.ravel()]
DO=np.array([6,*range(200,204),111,*range(33,63)])
XANH=np.array([175,174,173,172,171,170,169,168,245,4,176,33]); BAY=(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])+.5)/16-.5
def sang_xanh(C,q):
    """anh sang xanh la: bang mau game chi co vai mau xanh, nen tron hat theo luoi co dinh (khong nhap nhay giua cac khung) cho loi co khoi thay vi mot mang bet"""
    def lam(a,n):
        for _ in range(n): a=(a+np.roll(a,1,0)+np.roll(a,-1,0)+np.roll(a,1,1)+np.roll(a,-1,1))/5
        return a
    m=q.astype(float); N=lam(m,14); c=np.stack([lam(C[...,i]*m,14) for i in range(3)],-1)/np.maximum(N,.05)[...,None]; c=(.35*C+.65*c)*np.clip(.42+.80*N,.5,1.08)[...,None]      # xoa mieng da giac, toi dan ra mep
    y,x=np.nonzero(q); b=BAY[y%4,x%4][:,None]; c=c[q]+b*np.array([84,44,60.]); d=c[:,None]-UP[XANH][None]; return XANH[((d**2)@np.array([.30,.45,.25])).argmin(1)]
def box(a,ss): h,w=a.shape[:2]; return a.reshape(h//ss,ss,w//ss,ss,-1).mean((1,3))
def sang_lam(c,m):
    """anh xanh bang (nha co 'ice'): bang mau game chi co mot mau xanh ngoc (9) va dai tim nhat, nen tron 9 voi trang o cho sang, voi xanh tim o cho toi theo luoi co dinh"""
    y,x=np.nonzero(m); l=(c[m]@LW)/255; b=np.array([[.125,.625],[.875,.375]])[y%2,x%2]; o=np.full(len(l),198)
    for a,z,d,t in ((.20,.36,197,196),(.36,.62,196,9),(.62,.80,195,9),(.80,.90,9,9),(.90,.99,9,34),(.99,1.01,34,33)): q=(l>=a)&(l<z); o[q]=np.where((l[q]-a)/(z-a)*.9+.05>b[q],t,d)
    return o
def frame(c,m,ss,gain=.95,gam=1.22,net=1.0,anim=False,team=.86,burn=None,warm=False,green=False,ice=False):
    c=np.array(Image.open(c),float); m=np.array(Image.open(m),float); al=c[...,3:]/255; C=box(c[...,:3]*al,ss); A=box(al,ss)[...,0]; M=box(m[...,:3]*(m[...,3:]/255),ss)/255; s=A>.44; C=C/np.maximum(A,.01)[...,None]; M=M/np.maximum(A,.01)[...,None]
    tm=s&(M[...,0]>.43); gl=s&(M[...,2]>.4)&~tm; bd=s&~tm&~gl; L=C@LW
    bl=lambda a:sum(np.roll(a,(i,j),(0,1)) for i in(-1,0,1) for j in(-1,0,1)); N=s.astype(float); loc=L-bl(L*N)/np.maximum(bl(N),1); B=255*np.clip(C/255*gain,0,1)**gam; B=B*np.clip(1+net*loc/np.maximum(L,26),.5,1.5)[...,None]
    P=np.pad(s,1); ed=s&~(P[1:-1,:-2]&P[1:-1,2:]&P[2:,1:-1]&P[:-2,1:-1]); 
    if not anim: B[ed]*=.55
    g=B@LW; B=g[...,None]+(B-g[...,None])*np.where(B[...,2:]>B[...,:1],.5,.95 if warm else np.where(np.ptp(B,axis=2,keepdims=True)<.24*B.max(2,keepdims=True),.3,.85))      # anh lanh hat len thep: bot xanh, vi bang mau game chi co xam nga tim
    B=B+np.random.default_rng(3).uniform(-3,3,s.shape)[...,None]*np.array([1,1,1]); 
    if burn is not None:
        h,w=s.shape; y,x=np.mgrid[0:h,0:w]; x=x-w/2; y=y-h/2+22; n=np.random.default_rng(7); no=n.uniform(-.5,.5,s.shape); no=(no+bl(no)/9*2)/1.6; bt=np.zeros(s.shape)
        for X,Y,A_,D in burn: a=np.hypot((x-X)/A_,(y-Y)/D); bt=np.maximum(bt,np.clip((1.15-a+no*.5)*1.3,0,1))
        B=B*(.80-.66*bt)[...,None]+np.array([9,7,5.])*bt[...,None]; lua=(bt>.8)&(no>.36)&bd; B[lua]=(210,96,20); sm=tm&(bt>.4); tm=tm&~sm; bd=bd|sm; B[sm]=(24,22,20); L=L*(1-.4*bt)
    f=np.zeros(s.shape,np.uint8); f[bd]=near(B[bd],OKX if green else OKW if warm else OKI if ice else OK); f[gl]=near(C[gl],OKGX if green else OKG); xa=gl&(C[...,1]>=C[...,0])&(C[...,1]>1.12*C[...,2]) if green else gl&False; f[xa]=sang_xanh(C,xa)
    if ice: xl=gl&(C[...,2]>1.12*C[...,0]+6); f[xl]=sang_lam(C,xl)
    if not warm:                                                             # do hat tu loi laser: chi dung do that va xam, bang mau khong co hong nen de quy ra cam nau
        for q,X in ((bd,B),(gl,C)): q=q&(X[...,0]>1.3*X[...,1])&(abs(X[...,1]-X[...,2])<.16*X[...,0]); f[q]=near(X[q],DO)
    lt=np.clip(L*team*np.clip(1+net*loc/np.maximum(L,26),.6,1.4),0,255); f[tm]=np.clip(np.round(31.5-lt[tm]/14.2+3*(ed[tm]&(not anim))),16,31); return f,s&(M[...,1]>.5)
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); from vanilla_grade import load,save
_,_,D,R,T,O=sys.argv; os.makedirs(O,exist_ok=True); inf=json.load(open(D+'/info.json')); ss=3; TEN=os.path.basename(T)
def do(a):
    n,bad,anim,gain=a; f,l=frame(f'{R}/{n}_c.png',f'{R}/{n}_m.png',ss,gain=gain,anim=anim,burn=inf['burn'] if bad else None,warm=inf['warm'],green=inf.get('green',False),ice=inf.get('ice',False))
    b=box(np.array(Image.open(q).convert('RGBA'),float),ss) if os.path.exists(q:=f'{R}/{n}_s.png') else None
    return f,l,(b[...,1]*b[...,3]/255>127) if b is not None else None
sang=lambda f:(UP[f]@LW)[(f>=32)].mean()
def khop(ten,dich):
    """chon do phoi sang de do sang trung binh bang hinh dang dung (da do voi nha cua MO)"""
    lo,hi=.4,2.
    for _ in range(7):
        g=(lo*hi)**.5; lo,hi=(g,hi) if sang(do((ten,0,0,g))[0])<dich else (lo,g)
    print('phoi sang',round(g,2)); return g
if __name__=='__main__':
    b=load(T+'.shp'); m=load(T+'mk.shp'); h=len(b)//2; nb=b.copy(); nm=m.copy()
    with Pool(4) as p:
        if inf['turret']:                                                       # thap phao: than 3 khung, thap 32 huong
            q=os.path.join(os.path.dirname(T),inf['turret']+'.shp'); t=load(q); g=khop('than',sang(b[0])*inf.get('dich',1)); gt=khop('a8',sang(t[8])*inf.get('dich',1)); nb[0]=do(('than',0,0,g))[0]; nb[1]=nb[2]=do(('thanhong',1,0,g))[0]
            t=t.copy(); t[:32]=np.stack([x[0] for x in p.map(do,[(f'a{k}',0,0,gt) for k in range(32)])]); save(O+'/'+os.path.basename(q),t); nm[:25]=np.stack([x[0] for x in p.map(do,[(f'mk{k}',0,0,g) for k in range(25)])])
        else:
            a=load(T+'_a.shp'); N=inf['loop']; na=a.copy(); assert len(a)==4*N; cu=np.where(a[0]>0,a[0],b[0]); bib=load(T+'bb.shp') if inf['bib'] else None
            if bib is not None: cu=np.where(cu>0,cu,bib[0])
            g=khop('a0',sang(cu)*inf.get('dich',1)); body=p.map(do,[('than',0,0,g),('thanhong',1,0,g)]); L=[p.map(do,[(f'{c}{k}',i,0,g) for k in range(N)],4) for i,c in enumerate('ab')]; nm[:30]=np.stack([x[0] for x in p.map(do,[(f'mk{k}',0,0,g) for k in range(30)],4)])
            for i in (0,1):
                f0,l0,s0=L[i][0]; t=body[i][0].copy(); q=(t>0)&(f0>0)&~l0; t[q]=f0[q]                    # than lay anh sang hat tu phan phat sang
                lv=np.stack([np.where(x[1],x[0],0) for x in L[i]])
                if bib is not None: sm=body[i][2]&(t>0); sm&=~(lv>0).any(0); bib[i]=np.where(sm,t,0); t[sm]=0
                U=(lv>0).any(0); na[i*N:(i+1)*N]=np.where(U&(lv==0),t,lv); t[U]=0; nb[i]=t
            if h>2: nb[2]=nb[1]
            if bib is not None:                                                 # hang qua thap va bong tren san: xem fix_building_anims.py
                sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); from fix_building_anims import ha_san,bo_bong
                ha_san(nb,bib,nb.shape[1]//2+58); bo_bong(nb,bib); save(O+'/'+TEN+'bb.shp',bib)
            save(O+'/'+TEN+'_a.shp',na)
    save(O+'/'+TEN+'.shp',nb); save(O+'/'+TEN+'mk.shp',nm); print(TEN,'xong')
