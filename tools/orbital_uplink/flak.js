// Soviet Flak Cannon (1x1 o): be chu thap bon chan gach thep om mot bon dan bat giac; thap phao rieng, khau bon nong, 32 huong.
// Hoc tu Mental Omega: thap phao la anh ve san (khong phai voxel) nen net va sang dong bo voi be. Dang va chi tiet tu thiet ke.
// Dung: node tools/orbital_uplink/build.js <thu muc> flak, roi loc ca ba file bang tools/vanilla_grade.py --warm
const U=require('./uplink'),V=require('./soviet'),{face,loft,tile,box,cyl,ring,rod,pipe,circ,TAU}=U.kit
const {BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,PV,PD,T1,T2,LIT,BAR,wall,quad,slab,courses,star,ball}=V
const {PI,sin:S,cos:C,max,min}=Math,Q=Math.SQRT1_2
let df=false
U.pal[IM]=[150,150,148];U.pal[ID]=[98,98,96];U.pal[BM]=[212,166,146]                               // cong trinh nho: kim loai sang hon de con doc duoc
const HX=11.5                                                                               // cao do truc quay thap phao tren be
function base(){
 // tam nen bat giac nho, mep vat
 loft(circ(0,0,0,19,8,PI/8),circ(0,0,1.6,18.4,8,PI/8),PD,PV)
 for(let i=0;i<4;i++){                                                                       // bon chan doc theo truc o, dau chan co bao cat thep
  let a=i*PI/2,c=C(a),s=S(a),L=(d,w,z,h)=>[[c*d-s*w,s*d+c*w,z],[c*d+s*w,s*d-c*w,z],[c*h+s*w,s*h-c*w,z],[c*h-s*w,s*h+c*w,z]]
  loft(L(9,5,1,25),L(9,4.6,4.6,24),SD,BM);loft(L(9,4.1,4.6,23),L(9,2.9,9,14),BM,BL);loft(L(20.4,3.4,4.6,23),L(19.6,2.6,6.8,21.4),SM,BL)
  loft(L(14.6,4.7,4.5,18.4),L(14.4,3.6,8.2,17.4),df&&i===0?ID:T1,df&&i===0?ID:T2);loft(L(18.4,4.9,4.5,19.6),L(17.4,3.8,7.9,18.6),IM,IL)
  box(c*26.4,s*26.4,0,i%2?9:4.6,i%2?4.6:9,4.4,IM,1,0,IL);cyl(c*26.4,s*26.4,4.4,1.5,1.4,ID,8,IM)
 }
 // than bat giac
 let oct=(z,r)=>circ(0,0,z,r,8,PI/8);loft(oct(1.4,14),oct(3.6,13.4),SD,SM);loft(oct(3.6,12.8),oct(9,11.4),BM,ID);loft(oct(9,12.4),oct(10.2,12.4),BL,BL)
 for(let i=0;i<8;i++){let P=wall(0,0,i*PI/4,z=>(12.8-1.4*(z-3.6)/5.4)*C(PI/8));if(i%2){quad(INK,P,-3,3,4.4,8.2,.3);for(let k=0;k<3;k++)quad(IM,P,-2.7,2.7,4.8+k*1.2,5.3+k*1.2,.6)}
  let e=(i+.5)*PI/4;rod([13*C(e),13*S(e),3.4],[12*C(e),12*S(e),9.4],.8,BL,5)}
 cyl(0,0,10.2,10.4,1.3,ID,24,IM);ring(0,0,11.2,9.6,6.6,.6,IL,IM,INK,24)
 // hom dan va day dien
 box(12,-14,1.4,6,4,4,ID,.4,.5,IM);box(12.4,-14.2,5.4,4.6,2.8,.6,T1,.2,.5);box(-13,13,1.4,5,5,3.4,SL,.4,.2,SM);for(let i=0;i<3;i++)rod([-15+i*1.7,14.6,4.8],[-15+i*1.7,11.4,4.8],.62,GM,6)
 pipe([[14,13,1.6],[12,15,3],[8,12,5]],.8,INK)
}
// Thap phao: truc nong theo +f, ngang r. h = goc quay (0 = len tren man hinh)
function turret(h,dz=0){
 let f=[C(h),S(h)],r=[-S(h),C(h)],K=1.2,P=(x,y,z)=>[K*(x*f[0]+y*r[0]),K*(x*f[1]+y*r[1]),HX+dz+K*z],B=(x,y,z,a,b,t,c,cap=c,sh=0)=>{let q=(z,e)=>[[x-a/2+e,y-b/2+e*.6],[x+a/2-e,y-b/2+e*.6],[x+a/2-e,y+b/2-e*.6],[x-a/2+e,y+b/2-e*.6]].map(([u,v])=>P(u,v,z));loft(q(z,0),q(z+t,sh),c,cap)}
 cyl(0,0,HX+dz,8.6,1.8,IM,20,IL,8);cyl(0,0,HX+dz+1.8,6.6,1,ID,16,INK)
 B(-1.4,0,1.8,11.6,8.8,5.8,BM,BL,1);B(-1.8,0,7.4,7,5.4,1.6,T1,T2,.7);B(-6.8,0,2.4,3,7.4,3.8,ID,IM,.4)                             // hop may giua, nap mau phe, doi trong sau
 let el=.75,ce=C(el),se=S(el),G=(d,y,v)=>P(-1+d*ce-v*se,y,7.6+d*se+v*ce)                                          // d doc theo nong, v vuong goc nong
 for(let s of [-1,1]){let y=s*7.6
  B(-.6,s*5.2,1.8,7.6,1.8,9.4,IM,IL,1.6)                                                                             // tai mang phao
  let bx=(d0,d1,w,v0,v1,c,cap)=>loft([G(d0,y-w,v0),G(d1,y-w,v0),G(d1,y+w,v0),G(d0,y+w,v0)],[G(d0,y-w,v1),G(d1,y-w,v1),G(d1,y+w,v1),G(d0,y+w,v1)],c,cap)
  let en=(d,w,v0,v1,c)=>face(c,G(d,y-w,v0),G(d,y+w,v0),G(d,y+w,v1),G(d,y-w,v1))
  bx(-5.6,6,2.3,-2.6,2.6,ID,IL);en(-5.6,2.3,-2.6,2.6,ID);bx(-3.8,-.4,2.5,2.4,3.4,T1,T1);bx(.6,4.6,1.4,2.4,4.2,IM,IL);en(6,2.3,-2.6,2.6,INK)     // khoa nong va tam mau phe
  rod(P(-1,s*4.2,7.6),P(-1,s*10.6,7.6),1.5,GM,8);cyl(...P(-3.4,s*11.2,5.4),2.6,4.4,BM,12,BL)                     // truc nang va trong dan
  for(let v of [-1.9,1.9]){
   rod(G(5,y,v),G(12.6,y,v),1.6,IM,7);rod(G(12.6,y,v),G(23.5,y,v),1.12,BAR,6);rod(G(23.5,y,v),G(27,y,v),1.7,IM,7)     // ao tan nhiet, nong, loa che lua
   for(let k=0;k<3;k++)rod(G(6.6+k*1.9,y,v),G(7.3+k*1.9,y,v),1.95,k%2?INK:IL,7)}
 }
 rod(G(9,-7.6,0),G(9,7.6,0),.7,IM,5)
 // kinh ngam tron o giua
 rod(P(1.6,0,7.6),P(1.6,0,12.6),.6,ID,5);{let c=P(2,0,14.4),e1=[r[0],r[1],0],e2=[-f[0]*S(.3),-f[1]*S(.3),C(.3)],at=(q,a)=>c.map((v,i)=>v+q*(C(a)*e1[i]+S(a)*e2[i]));for(let i=0;i<14;i++){let a=i*TAU/14,b=a+TAU/14;face(IL,at(3,a),at(3,b),at(2.2,b),at(2.2,a))}face(V.E2,...Array.from({length:12},(_,i)=>at(2.2,i*TAU/12)));for(let i=0;i<2;i++)rod(at(2.4,i*PI/2),at(2.4,i*PI/2+PI),.28,INK,4)}
}
// step < 0: be; step = k: thap phao huong k (quay nguoc chieu kim tren man hinh)
U.scene((s,grp)=>{df=s.df;if(s.step<0||s.phase<1||global.FLAK_ALL){grp(1);base()}if(s.phase===1&&s.step>=0){grp(5);turret(-3*PI/4-s.step*TAU/32)}
 else if(s.phase<1&&s.phase>.5){let t=min(1,(s.phase-.5)/.42);grp(8);turret(-3*PI/4-28*TAU/32,-46*(1-t*t*(3-2*t)))}})          // dang xay: thap troi len, huong 28 la huong bac cua game
