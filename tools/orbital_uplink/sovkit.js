// Chi tiet dung chung cho nam nha nghien cuu cua phe Xo Viet (ural, warlab, napalm, heart, converter); vat lieu lay tu soviet.js.
const U=require('./uplink'),V=require('./soviet'),{face,loft,tile,box,cyl,ring,rod,pipe,fan,concrete,circ,TAU}=U.kit
const {BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,LIT,PV,PD,T1,T2,AMB,BAR,wall,quad,slab}=V,{PI,sin:S,cos:C,max,min,abs,hypot:H}=Math,Q=Math.SQRT1_2,DG=PI/4
// Mau them: OL/OD o-liu, N0..N3 loi phong xa (tu phat sang), F0..F3 lua, CR/CD be tong, TR/TD ngoi dat nung, RK/RL/RD da nui, SN tuyet
const X={OL:248,OD:249,N0:250,N1:251,N2:252,N3:253,F0:254,F1:255,F2:212,F3:213,CR:214,CD:215,TR:216,TD:217,RL:218,RK:219,RD:220,SN:221,ZN:222,OR:223}
const RGB={OL:[128,126,88],OD:[86,86,58],N0:[246,255,190],N1:[150,255,90],N2:[70,214,44],N3:[34,110,18],F0:[255,250,190],F1:[255,206,84],F2:[246,132,24],F3:[176,52,10],CR:[206,200,186],CD:[142,136,122],TR:[196,104,58],TD:[136,66,36],RL:[172,164,150],RK:[122,114,102],RD:[76,70,62],SN:[236,240,246],ZN:[186,190,194],OR:[226,116,30]}
for(let k in RGB)U.pal[X[k]]=RGB[k]
U.pal[BL]=[255,230,212];U.pal[BM]=[232,180,160];U.pal[SM]=[150,122,94];U.pal[PV]=[232,230,204];U.pal[IL]=[196,196,194]
const seed=(i,j=0)=>{let x=S(i*12.99+j*78.23)*43758.5;return x-Math.floor(x)}
const side=(x,y,ax,d)=>{let P=wall(x,y,ax*PI/2,d);return ax?(u,z,o)=>P(-u,z,o):P}                       // 0: mat quay phai, 1: mat quay trai; u tang ve goc truoc
const rib=(P,u,w,z0,z1,o0,o1,c,cap=c)=>loft([P(u-w,z0,-1),P(u+w,z0,-1),P(u+w,z0,o0),P(u-w,z0,o0)],[P(u-w,z1,-1),P(u+w,z1,-1),P(u+w,z1,o1),P(u-w,z1,o1)],c,cap)
function plate(P,u0,u1,z0,z1,o,c=IM){slab(c,P,u0,u1,z0,z1,o,IL);let n=max(2,Math.round((u1-u0)/3.4));for(let i=0;i<n;i++)for(let z of [z0+.7,z1-1.3]){let u=u0+.8+(u1-u0-2.1)*i/(n-1);quad(c===ID?IM:BAR,P,u,u+.6,z,z+.6,o+.15)}}
function slit(P,u,z,w,h,on,lit=AMB){slab(ID,P,u-w-1.2,u+w+1.2,z-1.4,z+h+1.2,.9,IM);quad(INK,P,u-w,u+w,z,z+h,1.05);if(on)quad(lit,P,u-w+.4,u+w-.4,z+.3,z+h*.62,1.2);rib(P,u,w+1.6,z+h+.3,z+h+2,2.8,1.4,IM,IL)}
function hazard(P,u0,u1,z0,z1,o){let n=max(2,Math.round((u1-u0)/2.4)),w=(u1-u0)/n;for(let i=0;i<n;i++)face(i%2?INK:GL,P(u0+i*w,z0,o),P(u0+(i+1)*w,z0,o),P(min(u1,u0+(i+1)*w+.8),z1,o),P(min(u1,u0+i*w+.8),z1,o))}
// Khoi tron xoay: prof [[ban kinh, cao], ...], c la mau hoac ham (hang, mui)
function lathe(x,y,prof,c,n=24,o=0){for(let k=1;k<prof.length;k++){let a=circ(x,y,prof[k-1][1],max(.05,prof[k-1][0]),n,o),b=circ(x,y,prof[k][1],max(.05,prof[k][0]),n,o);for(let i=0;i<n;i++){let j=(i+1)%n;face(typeof c==='function'?c(k-1,i):c,a[i],a[j],b[j],b[i])}}}
// Ong uon cong co mat bich; pts la cac diem goc, bo tron bang Bezier
function duct(pts,r,c=IM,{fl=IL,step=9,band=0}={}){
 let q=[];for(let i=0;i<pts.length-2;i++){let a=i?pts[i].map((v,m)=>(v+pts[i+1][m])/2):pts[0],b=pts[i+1],d=i<pts.length-3?b.map((v,m)=>(v+pts[i+2][m])/2):pts[i+2];for(let k=0;k<=5;k++){let t=k/5;if(i&&!k)continue;q.push(a.map((v,m)=>(1-t)**2*v+2*t*(1-t)*b[m]+t*t*d[m]))}}
 let L=0;for(let i=1;i<q.length;i++){rod(q[i-1],q[i],r,c,10);let d=H(...q[i].map((v,m)=>v-q[i-1][m]));L+=d;if(L>step&&i<q.length-1){L=0;let e=q[i].map((v,m)=>v+(q[i+1][m]-v)/H(...q[i+1].map((w,n)=>w-q[i][n]))*1.4);rod(q[i],e,r+.75,band&&i%2?band:fl,10)}}return q
}
// Mat phang cat chu nhat vat goc, day cho den moi buoc
function base(pts,cracks=[]){concrete(pts,2.6,cracks)}
function fence(pts){for(let j=1;j<pts.length;j++){let [a,b]=[pts[j-1],pts[j]],l=H(b[0]-a[0],b[1]-a[1]),n=max(1,Math.round(l/11));for(let i=0;i<=n;i++){let x=a[0]+(b[0]-a[0])*i/n,y=a[1]+(b[1]-a[1])*i/n;loft(tile(x,y,2.6,1.9,1.9,.5),tile(x,y,7.8,1.3,1.3,.3),PD,PV);if(i<n){let X=a[0]+(b[0]-a[0])*(i+1)/n,Y=a[1]+(b[1]-a[1])*(i+1)/n;for(let z of [5,7])rod([x,y,z],[X,Y,z],.35,ID,4)}}}}
function lattice(x,y,z0,z1,r0,r1,c=IM,step=7){let n=max(1,Math.round((z1-z0)/step)),f=(i,k)=>{let r=r0+(r1-r0)*k/n,a=PI/4+i*PI/2;return [x+r*C(a),y+r*S(a),z0+(z1-z0)*k/n]};for(let i=0;i<4;i++)for(let k=0;k<n;k++){rod(f(i,k),f(i,k+1),.55,c,5);rod(f(i,k+1),f(i+1,k+1),.36,ID,4);rod(f(k%2?i:i+1,k),f(k%2?i+1:i,k+1),.32,ID,4)}}
function lamp(x,y,z,on){box(x,y,z,2.6,2.6,1,ID,.4,0,IM);cyl(x,y,z+1,.95,1.6,on,8,on)}
// Bien canh bao phong xa ba canh
function trefoil(P,u,z,r,o,bg=GL){let at=(q,a,e)=>P(u+q*C(a),z+q*S(a),o+e);face(INK,...Array.from({length:18},(_,i)=>at(r*1.16,i*TAU/18,-.08)));face(bg,...Array.from({length:18},(_,i)=>at(r,i*TAU/18,0)));for(let i=0;i<3;i++){let a=PI/2+i*TAU/3+PI/3*0+PI;for(let k=0;k<4;k++){let p=a-PI/6+k*PI/12,q=p+PI/12;face(INK,at(r*.3,p,.12),at(r*.3,q,.12),at(r*.86,q,.12),at(r*.86,p,.12))}}face(INK,...Array.from({length:10},(_,i)=>at(r*.17,i*TAU/10,.12)))}
// Bien canh bao lua
function flameSign(P,u,z,r,o){let d=[[0,1.15],[.24,.6],[.56,.3],[.62,-.2],[.42,-.62],[0,-.8],[-.42,-.62],[-.62,-.2],[-.5,.36],[-.2,.1]],g=(k,e,dz,c)=>d.forEach(([a,b],i)=>{let [p,q]=d[(i+1)%d.length];face(c,P(u+a*r*k,z+b*r*k+dz,o+e),P(u+p*r*k,z+q*r*k+dz,o+e),P(u,z-r*.2+dz,o+e))});g(1.3,0,0,INK);g(1,.15,0,X.OR);g(.55,.3,-r*.28,GL)}
// Lua chay o mieng ong: n lop non xoan, lap kin vong L
function flame(x,y,z,r,h,k,L,sd=0,lean=[0,0]){
 let t=k*TAU/L,ws=[[X.F3,1,1],[X.F2,.86,.86],[X.F1,.62,.66],[X.F0,.36,.42]];ws.forEach(([c,wr,hr],l)=>{let n=9,m=7,hh=h*hr*(1+.1*S(2*t+l+sd)+.07*S(3*t+l*2+sd));for(let i=0;i<m;i++){let q=j=>{let s=j/m,e=r*wr*(.72+1.25*s-1.9*s*s+.02)*(j===m?0:1)+(j===m?.05:0),ox=(S(t*2-s*5+sd)*1.15*s*r*.55+lean[0]*s*h),oy=(C(t*1-s*4+sd*2)*1.0*s*r*.45+lean[1]*s*h);return Array.from({length:n},(_,a)=>[x+ox+e*C(a*TAU/n)*(1+.18*S(t*3+a*2+l)),y+oy+e*S(a*TAU/n)*(1+.18*C(t*2+a*3)),z+s*hh+l*.02])};let A=q(i),B=q(i+1),off=r*(1-wr)*.8+l*.12;for(let a=0;a<n;a++){let b=(a+1)%n;face(c,...[A[a],A[b],B[b],B[a]].map(([u,v,w])=>[u+off,v+off,w]))}}})
}
function scaffold(cut,a,top,h=50){let t0=min(cut+8,top),P=[[-a,-a],[a,-a],[a,a],[-a,a]];for(let i=0;i<4;i++){let [x,y]=P[i],[p,q]=P[(i+1)%4],n=Math.round(a/15),t=min(t0,h);for(let e=0;e<n;e++){let X0=x+(p-x)*e/n,Y0=y+(q-y)*e/n,X2=x+(p-x)*(e+1)/n,Y2=y+(q-y)*(e+1)/n;rod([X0,Y0,2],[X0,Y0,t],.65,GD,5);for(let z=13;z<t;z+=12){rod([X0,Y0,z],[X2,Y2,z],.42,SD,4);if((e+i)%2)rod([X0,Y0,z-11],[X2,Y2,z],.34,SD,4)}}}}
module.exports={...V,...X,U,Q,DG,seed,side,rib,plate,slit,hazard,lathe,duct,base,fence,lattice,lamp,trefoil,flameSign,flame,scaffold,kit:U.kit}
