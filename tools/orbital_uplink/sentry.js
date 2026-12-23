// Soviet Sentry Gun (1x1 o): o sung thap, tron: vanh gach nghieng om sau tru chong thep, mai tam giap mau phe; thap vom thep dai lien doi cap 14,5 mm nam ngang, 32 huong.
// Khac han Flak Cannon (be chu thap, nong chong len troi): be tron, thap lun, nong nam ngang nen nhin la biet ban mat dat.
// Dung: node tools/orbital_uplink/build.js <thu muc> sentry, roi loc ca ba file bang tools/vanilla_grade.py --warm
const U=require('./uplink'),V=require('./soviet'),{face,loft,box,cyl,ring,rod,pipe,circ,TAU}=U.kit
const {BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,PV,PD,T1,T2,LIT,BAR,wall,quad,star,ball}=V
const {PI,sin:S,cos:C,min}=Math
let df=false
U.pal[IM]=[150,150,148];U.pal[ID]=[98,98,96];U.pal[BM]=[212,166,146]
const HX=10.6
function base(){
 let N=12,r12=(z,r)=>circ(0,0,z,r,N,PI/N)
 loft(r12(0,24.5),r12(1.4,23.8),PD,PV)                                                       // tam nen
 loft(r12(1.4,20.6),r12(3.4,20.2),SD,SM);loft(r12(3.4,19.4),r12(8.2,14.6),BM,BL)             // vanh gach nghieng
 for(let i=0;i<3;i++){let z=4.5+i*1.25,q=19.4-(z-3.4)+.12;ring(0,0,z,q+.1,q-.5,.34,SD,SD,SD,24)}
 loft(r12(8.2,15.4),r12(9.6,15.2),SL,SM);cyl(0,0,9.6,12.6,1,ID,24,IM);ring(0,0,10.3,11.6,9,.6,IL,IM,INK,24)
 for(let i=0;i<6;i++){                                                                       // sau tru chong, giua la tam giap mau phe hoac khe thong hoi
  let a=i*PI/3+PI/6,c=C(a),s=S(a),L=(d,w,z,h)=>[[c*d-s*w,s*d+c*w,z],[c*d+s*w,s*d-c*w,z],[c*h+s*w,s*h-c*w,z],[c*h-s*w,s*h+c*w,z]]
  loft(L(12,2.7,1.4,24.4),L(12,2.5,3.6,24),IM,IL);loft(L(12,2.1,3.6,23.2),L(11,1.7,10.4,15.6),ID,IL);loft(L(19.4,2.6,3.6,22.6),L(18.8,2.2,5.4,21.6),IM,IL);cyl(c*21.2,s*21.2,5.2,.9,.9,GM,8,GL)
  let b=i*PI/3,P=wall(0,0,b,z=>19.4-(z-3.4)*.96)
  if(i%2){quad(INK,P,-4,4,4,7.4,.7);for(let k=0;k<3;k++)quad(IL,P,-3.6,3.6,4.3+k*1.1,4.9+k*1.1,1)}
  else{let t=(u0,u1,z0,z1,o,col)=>quad(col,P,u0,u1,z0,z1,o);t(-5,5,3.7,7.8,.8,IM);t(-4.4,4.4,4.1,7.4,1.1,df&&i===2?ID:T1);t(-4.4,4.4,6.7,7.4,1.2,df&&i===2?IM:T2)}
 }
 // hom dan mo nap, day dan vat len vanh, bao cat
 box(15,-15,1.4,7,4.6,4,ID,.4,.5,IM);box(15,-15,5.4,5.6,3.2,.5,INK,.2);for(let i=0;i<4;i++)rod([12.4+i*1.7,-16.2,5.8],[12.4+i*1.7,-13.6,5.8],.62,GM,6)
 pipe([[12,-13,5.6],[9,-11,7.6],[6,-9.4,10.6]],.7,GM)
 for(let [x,y,z,a] of [[-16.6,14.4,1.4,.7],[-13.6,17.4,1.4,.2],[-15.2,16,3.7,.45]])rod([x-2.4*C(a),y-2.4*S(a)*-1,z+1.2],[x+2.4*C(a),y+2.4*S(a)*-1,z+1.2],1.45,SM,7)
}
// Thap: truc nong theo +f, ngang r. h = goc quay (0 = len tren man hinh)
function turret(h,dz=0){
 let f=[C(h),S(h)],r=[-S(h),C(h)],K=1.3,P=(x,y,z)=>[K*(x*f[0]+y*r[0]),K*(x*f[1]+y*r[1]),HX+dz+K*z]
 let B=(x,y,z,a,b,t,c,cap=c,sh=0,fr=0)=>{let q=(z,e,g)=>[[x-a/2+e,y-b/2+e*.6],[x+a/2-g,y-b/2+e*.6],[x+a/2-g,y+b/2-e*.6],[x-a/2+e,y+b/2-e*.6]].map(([u,v])=>P(u,v,z));loft(q(z,0,0),q(z+t,sh,fr||sh),c,cap)}
 cyl(0,0,HX+dz,9.8,1.6,IM,22,IL,9.4)
 // vom duc sau mat cat, det o hai ben, mui truoc vat
 let sec=(z,k)=>Array.from({length:20},(_,i)=>{let a=i*TAU/20,x=C(a)*8.6*k,y=S(a)*8*k;return P(x>5.4*k?5.4*k+(x-5.4*k)*.4:x,y,z)})
 for(let [z0,k0,z1,k1,c] of [[1.4,1,4,.99,ID],[4,.99,6.6,.86,BM],[6.6,.86,8.4,.62,BM],[8.4,.62,9.3,.34,BM]])loft(sec(z0,k0),sec(z1,k1),c,IM)
 for(let i of [-1,1])B(-1,i*7.7,2,9.6,1.6,5,IM,IL,.8),B(-1,i*8.4,2.7,7.4,1.2,3.6,T1,T2,.5)       // tam giap ma mau phe
 B(-8.4,0,2,5,8.6,5,ID,IM,.6);B(-8.6,0,7,3.6,6.4,.9,T1,T2,.4);for(let i of [-1,1])rod(P(-11,i*2.6,3.4),P(-11.3,i*2.6,3.4),1.1,INK,8)   // doi trong sau
 // cua nap co ngoi sao vang, kinh ngam
 cyl(...P(-1.6,0,8.9),3.6*K,1.1,IM,14,IL);star(P(-1.6,0,10.3),[f[0],f[1],0],[r[0],r[1],0],2.3,GL,GM)
 B(3.6,-4.2,7.2,3.4,2.8,3,IM,IL,.4);{let p=(y,z)=>P(5.4,y,z);face(V.E2,p(-5.2,7.8),p(-3.2,7.8),p(-3.2,9.6),p(-5.2,9.6))}
 // den roi trai
 cyl(...P(3,5,7),.7,2.4,ID,6);rod(P(1.8,5,10.4),P(4.6,5,10.4),1.9,IM,10);rod(P(4.6,5,10.4),P(5,5,10.4),1.45,LIT,10)
 // la chan nong, hai dai lien nong day co ao tan nhiet, loa che lua; bang dan vong tu thung ben suon
 B(8.2,0,2.4,3.4,9.6,5,IM,IL,.3,1.4)
 for(let i of [-1,1]){let y=i*3,z=4.9,R=(a,b,q,c,n=8)=>rod(P(a,y,z),P(b,y,z),q*K,c,n)
  R(9,11.6,2.1,ID,9);R(11.4,18.4,1.55,IM);for(let k=0;k<4;k++)R(12.2+k*1.7,12.9+k*1.7,1.75,k%2?INK:IL);R(18.4,24.4,1.05,BAR,7);R(24.2,27,1.6,IM);R(26.6,27.3,1.75,IL);R(27.2,27.5,.9,INK,6)
  cyl(...P(4.2,i*8.6,1.6),2.5,4,ID,12,IL);cyl(...P(4.2,i*8.6,5),1.6,.8,GM,8,GL);pipe([P(4.6,i*8.4,5.6),P(7.6,i*6.6,6.8),P(9.4,i*3.8,6.4)],.75,GM)}
}
// step < 0: be; step = k: thap huong k (quay nguoc chieu kim tren man hinh)
U.scene((s,grp)=>{df=s.df;if(s.step<0||s.phase<1||global.FLAK_ALL){grp(1);base()}if(s.phase===1&&s.step>=0){grp(5);turret(-3*PI/4-s.step*TAU/32)}
 else if(s.phase<1&&s.phase>.5){let t=min(1,(s.phase-.5)/.42);grp(8);turret(-3*PI/4-28*TAU/32,-46*(1-t*t*(3-2*t)))}})
