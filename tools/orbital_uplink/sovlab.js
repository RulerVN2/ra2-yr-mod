// Red Star Citadel (Soviet Battle Lab, ID NATECH, 3x3 o): giu dang quen thuoc cua nha goc (than gach chia tang, vom cu hanh vang)
// nhung la phao dai quan su: tuong vat, tru chong, lo chau mai, cong thep chong no. Trong vom la loi plasma phong tia sang hai thap cuon day.
// Hoc tu Mental Omega: tong gach nau hong, chia tang, dai mau phe, chi tiet cong nghiep. Dang va chi tiet tu thiet ke.
// Dung: node tools/orbital_uplink/build.js <thu muc> sovlab, roi loc bang tools/vanilla_grade.py --warm
const U=require('./uplink'),V=require('./soviet'),{face,loft,tile,box,cyl,ring,rod,pipe,fan,concrete,circ,TAU}=U.kit
const {BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,LIT,E0,E1,E2,E3,PV,PD,T1,T2,AMB,BAR,wall,quad,slab,courses,band,star,coil,ball}=V
const {PI,sin:S,cos:C,max,min,abs,hypot:H}=Math,Q=Math.SQRT1_2
const OL=248,OD=249;U.pal[BL]=[255,230,212];U.pal[BM]=[232,180,160];U.pal[SM]=[142,118,90];U.pal[PV]=[232,230,204];U.pal[IL]=[196,196,194];U.pal[OL]=[128,126,88];U.pal[OD]=[86,86,58]                                     // o-liu quan su cho thung va ten lua
let df=false
const FX=[0,PI/2],DG=PI/4,side=(x,y,ax,d)=>{let P=wall(x,y,ax,d);return ax?(u,z,o)=>P(-u,z,o):P}    // u tang ve phia goc truoc
const seed=(i,j)=>{let x=S(i*12.99+j*78.23)*43758.5;return x-Math.floor(x)}
const rib=(P,u,w,z0,z1,o0,o1,c,cap=c)=>loft([P(u-w,z0,-1),P(u+w,z0,-1),P(u+w,z0,o0),P(u-w,z0,o0)],[P(u-w,z1,-1),P(u+w,z1,-1),P(u+w,z1,o1),P(u-w,z1,o1)],c,cap)
// Tam thep dinh tan
function plate(P,u0,u1,z0,z1,o,c=IM){slab(c,P,u0,u1,z0,z1,o,IL);let n=max(2,Math.round((u1-u0)/3.4));for(let i=0;i<n;i++)for(let z of [z0+.7,z1-1.3]){let u=u0+.8+(u1-u0-2.1)*i/(n-1);quad(c===ID?IM:BAR,P,u,u+.6,z,z+.6,o+.15)}}
// Lo chau mai: khung thep nhoi, mai hat, khe toi co anh den
function slit(P,u,z,w,h,on){slab(ID,P,u-w-1.2,u+w+1.2,z-1.4,z+h+1.2,.9,IM);quad(INK,P,u-w,u+w,z,z+h,1.05);if(on)quad(AMB,P,u-w+.4,u+w-.4,z+.3,z+h*.62,1.2);rib(P,u,w+1.6,z+h+.3,z+h+2,2.8,1.4,IM,IL)}
function hazard(P,u0,u1,z0,z1,o){let n=Math.round((u1-u0)/2.4),w=(u1-u0)/n,k=.8;for(let i=0;i<n;i++)face(i%2?INK:GL,P(u0+i*w,z0,o),P(u0+(i+1)*w,z0,o),P(min(u1,u0+(i+1)*w+k),z1,o),P(min(u1,u0+i*w+k),z1,o))}
function plaza(){
 concrete([[60,42],[54,54],[42,60],[10,59],[-14,61],[-40,58],[-60,56],[-61,20],[-59,-10],[-60,-56],[-20,-60],[30,-58],[56,-60],[61,-30],[59,0],[61,18]],2.6,[[[61,-20],[50,-14],[47,-2]],[[-30,58],[-26,50],[-14,48]]])
 for(let ax of [0,1])for(let i=0;i<6;i++){let u=-54+i*11.6,o=56.6,x=ax?u:o,y=ax?o:u;                 // rao be tong chong tang, canh truoc
  loft(ax?tile(x,y,2.6,4.6,2.6,.4):tile(x,y,2.6,2.6,4.6,.4),ax?tile(x,y,7,3.9,1.1,.3):tile(x,y,7,1.1,3.9,.3),PD,PV);if(i<5)for(let z of [5,7.6])rod(ax?[x+3,y,z]:[x,y+3,z],ax?[x+9,y,z]:[x,y+9,z],.3,ID,4)}
}
const BX=-6,BY=-6,CH=26,ZT=35,W0=z=>45-.13*(z-5),DD=z=>(2*W0(z)-CH)*Q
function bunker(){
 loft(tile(BX,BY,2.6,48.6,48.6,CH+1.4),tile(BX,BY,8,47.2,47.2,CH+.8),PD,PV)                         // chan be tong
 loft(tile(BX,BY,8,W0(8),W0(8),CH),tile(BX,BY,ZT,W0(ZT),W0(ZT),CH),SM,SD)
 for(let ax of FX){let P=side(BX,BY,ax,W0),t=ax?1:0
  courses(P,-46,20,10,33,2.9);quad(BM,P,-44,18,20.4,21.8,.3)
  plate(P,-26.6,14.4,8.6,13.2,1.1);[-20.4,-6.6,7.2].forEach((u,i)=>{slit(P,u,24.4,4.2,2.6,!df||i===t);slit(P,u,15.6,2.6,2,!df&&(i+t)%2===0)})
  for(let u of [-27.2,-13.5,.3,14.2]){rib(P,u,2.5,8,31.5,6.2,1.7,BM,BL);rib(P,u,2.9,8,12,7.4,6.2,PD,PV);quad(BD,P,u-2.5,u+2.5,31,31.4,1.9)}}            // tru chong vat
 {let P=wall(BX,BY,DG,DD);courses(P,-17,17,10,33,2.9)}
 // co thep va dai mau phe, mep tuong day
 let R=(z0,z1,e,c,cap,k=0)=>loft(tile(BX,BY,z0,W0(ZT)+e,W0(ZT)+e,CH+e*.6),tile(BX,BY,z1,W0(ZT)+e-k,W0(ZT)+e-k,CH+(e-k)*.6),c,cap)
 R(29.4,34,1.6,T1,T2);R(34,36.6,3.2,IM,IL);R(36.6,37.4,.2,SD,PD)
 for(let ax of FX){let P=side(BX,BY,ax,W0(ZT)+2.4);for(let i=0;i<5;i++){let u=-24.6+i*9.4;rib(P,u,3.3,36.6,41.4,.4,-.4,BM,BL);quad(INK,P,u-1.3,u+1.3,38.2,39,.35)}}                 // u chan tren mep
 {let P=wall(BX,BY,DG,(2*(W0(ZT)+2.4)-CH-1.4)*Q);for(let s of [-1,1])rib(P,s*13,3.4,36.6,41.4,.4,-.4,BM,BL)}
}
function gate(){                                                                                      // cong thep chong no
 let P=wall(BX,BY,DG,DD(8));
 for(let s of [-1,1]){let f=(u,z,o)=>P(u,z,o);rib(f,s*16,4.6,2.6,33,10,3,BM,BL);rib(f,s*16,5.1,2.6,8.6,11.6,10,PD,PV);slab(IM,f,s*16-4.9,s*16+4.9,30.4,33.4,4.6,IL)
  plate(f,s*16-3,s*16+3,12,20,8.6,ID);quad(T1,f,s*16-1.9,s*16+1.9,13.6,18.4,9);let q=f(s*16,33.4,1.2);box(q[0],q[1],33.4,5,5,2.6,ID,.8,DG,IM);cyl(q[0],q[1],36,2.2,2.4,df?ID:LIT,10,IL)}
 slab(ID,P,-11.6,11.6,2.6,27,1.4,IM);quad(INK,P,-10,10,3,24.6,1.6)
 for(let s of [-1,1])for(let k=0;k<4;k++){let a=s>0?.4:-9.6,b=a+9.2;if(df&&s>0&&k>1)continue;slab(k%2?IM:ID,P,a,b,3.2+k*5.2,8+k*5.2,2.5,IL);quad(BAR,P,a+.6,a+1.3,5+k*5.2,6+k*5.2,2.7);quad(BAR,P,b-1.3,b-.6,5+k*5.2,6+k*5.2,2.7)}
 quad(INK,P,-.4,.4,3,24.6,2.8);hazard(P,-9.6,9.6,3.4,6.2,2.8);if(!df){quad(LIT,P,-9.4,9.4,23.4,24.3,2.8)}
 rib(P,0,12.8,25.2,29,7,5,IM,IL);hazard(P,-12.6,12.6,25.4,27.4,7.1)                                       // mai hat
 rib(P,0,10.6,29,39.6,3.6,1.4,BM,BL);rib(P,0,7.4,29,41.6,2.8,1.2,ID,IM);star(P(0,35.2,4),[-Q,Q,0],[0,0,1],4.3,df?T2:200,IL)
 loft([P(-10.6,2.6,1),P(10.6,2.6,1),P(12.4,2.6,17),P(-12.4,2.6,17)],[P(-10.6,4,1),P(10.6,4,1),P(12.2,2.9,17),P(-12.2,2.9,17)],PD,PV);for(let s of [-1,1])for(let i=0;i<5;i++)face(i%2?INK:GL,P(s*9.9,4.1-i*.2,2+i*2.9),P(s*11.4,4.1-i*.2,2+i*2.9),P(s*11.7,3.9-i*.2,4.9+i*2.9),P(s*10.2,3.9-i*.2,4.9+i*2.9))
}
// Thap giua: hai tang thep vat, tren la be lo phan ung
const TX=-14,TY=-14
function keep(){
 let d=z=>27-.24*(z-37),c=10;loft(tile(TX,TY,37,d(37),d(37),c),tile(TX,TY,53,d(53),d(53),c),SM,SD);loft(tile(TX,TY,37,28.4,28.4,c+.6),tile(TX,TY,40,27.6,27.6,c+.4),T1,PV)
 for(let ax of FX){let P=side(TX,TY,ax,d);courses(P,-d(45)+c,d(45)-c,41,52,2.9);for(let u of [-15.4,-5.1,5.1,15.4])rib(P,u,1.9,40,51,3.4,1.2,BM,BL);[-10.2,0,10.2].forEach((u,i)=>slit(P,u,44.6,2.5,2.4,df?i===1&&ax:i!==(ax?0:2)))}
 {let P=wall(TX,TY,DG,z=>(2*d(z)-c)*Q);plate(P,-5.6,5.6,40.4,50.4,1.2,ID);quad(T1,P,-3.6,3.6,42,49,1.6);for(let i=0;i<2;i++)quad(ID,P,-3.6,3.6,44+i*2.6,44.7+i*2.6,1.8)}
 band(TX,TY,51,d(53)+1.2,d(53)+1.2,c,2.2,T1,T2);band(TX,TY,53.2,d(53)+2.4,d(53)+2.4,c+.8,1.8,IM,IL);band(TX,TY,55,d(53)-.4,d(53)-.4,c-.4,.3,PD,PD)
 let oct=(z,r)=>circ(TX,TY,z,r,8,PI/8),z1=55,z2=77,rr=z=>20.4-2.6*(z-58)/19;loft(oct(z1,22.4),oct(58,21.8),T1,PV);loft(oct(58,rr(58)),oct(z2,rr(z2)),SM,SD)
 for(let i=0;i<8;i++){let a=i*PI/4,P=wall(TX,TY,a,z=>rr(z)*C(PI/8)),e=a+PI/8;if(C(e-DG)>-.4)loft(tile(TX+21.4*C(e),TY+21.4*S(e),58,3.4,2.6,.6,e),tile(TX+18.4*C(e),TY+18.4*S(e),z2,2.4,2,.5,e),BM,BL);if(C(a-DG)<-.2)continue
  courses(P,-6,6,59.5,76,2.9);plate(P,-5.4,5.4,59,63,.9,ID);slit(P,0,66.4,3,5,!df||i===2);quad(BM,P,-.35,.35,66.4,71.4,1.4);for(let u of [-5.4,3.4])quad(T1,P,u,u+2,64.4,75,.9)}
 loft(oct(z2-.8,19.4),oct(z2+2.6,20.2),T1,T2);loft(oct(z2+2.6,21.6),oct(z2+5,21.6),IM,IL)
 cyl(TX,TY,z2+5,16.6,2.6,ID,28,IM,15.6);for(let i=0;i<14;i++){let a=i*TAU/14;box(TX+18.2*C(a),TY+18.2*S(a),z2+5,2,2.6,2.8,i%2?BM:IM,.3,a,i%2?BL:IL)}
 // chen thep dinh tan om nua duoi vom
 loft(circ(TX,TY,z2+7.6,13.6,24),circ(TX,TY,z2+11,16.8,24),IM,ID);for(let i=0;i<12;i++){let a=i*TAU/12+.13;rod([TX+14*C(a),TY+14*S(a),z2+7.6],[TX+17.4*C(a),TY+17.4*S(a),z2+11.4],.9,BAR,5)}
 cage(z2+8.4)
}
// Vom cu hanh: nan vang day, om loi plasma
const prof=[[0,11.6],[.06,14.2],[.16,16.4],[.28,16.9],[.40,15.6],[.52,12.6],[.63,9],[.73,5.8],[.83,3.3],[.92,1.7],[1,.9]],CHH=35
function cage(z){
 let N=12,f=(p,a)=>[TX+p[1]*C(a),TY+p[1]*S(a),z+p[0]*CHH]
 for(let i=0;i<N;i++){let a=i*TAU/N+.13;if(df&&(i===2||i===3))continue;for(let k=1;k<prof.length;k++){let g=C(a-DG)>-.1;rod(f(prof[k-1],a),f(prof[k],a),k>7?.85:1.2,g?(i%2?GM:GL):GD,5)}}
 for(let k of [0,3,6]){let m=36;for(let i=0;i<m;i++){let a=i*TAU/m,b=a+TAU/m;if(df&&a>1&&a<1.7)continue;rod(f(prof[k],a),f(prof[k],b),k===3?1.05:.9,C(a-DG)>-.1?GL:GD,5)}}
 for(let i=0;i<N;i++){let a=i*TAU/N+.13,b=a+TAU/N;if(df&&i===2)continue;for(let k=8;k<prof.length;k++)face(i%2?GM:GL,f(prof[k-1],a),f(prof[k-1],b),f(prof[k],b),f(prof[k],a))}      // chop dac o ngon
 let t=z+CHH;if(df){rod([TX,TY,t],[TX+3,TY-1,t+7],.7,GD,6);return}
 cyl(TX,TY,t-1,2,1.6,GL,12);ball(TX,TY,t+2.4,1.9,GM,GL);rod([TX,TY,t+3],[TX,TY,t+10],.7,GL,6);star([TX,TY,t+11.6],[-Q,Q,0],[0,0,1],3.4,200)
}
const CZ=77+8.4+CHH*.3,PY=[[33,-41],[-41,33]]                                                          // tam loi plasma; hai thap cuon day
function pylons(){
 for(let [x,y] of PY){let d=z=>12.4-.075*(z-5);loft(tile(x,y,2.6,14.4,14.4,4.4),tile(x,y,8,13.4,13.4,4.2),PD,PV);loft(tile(x,y,8,d(8),d(8),4),tile(x,y,44,d(44),d(44),3.6),SM)
  for(let ax of FX){let P=side(x,y,ax,d);courses(P,-9,9,10,42,2.9);for(let s of [-1,1])rib(P,s*7.4,1.7,8,40,2.6,.9,BM,BL);plate(P,-5.4,5.4,9,14.6,1.1,ID);slit(P,0,29.6,3.2,2.6,!df);slit(P,0,18.6,2.4,2,!df&&x>0)}
  band(x,y,37.4,d(40)+.8,d(40)+.8,3.8,2.8,T1,T2);band(x,y,40.2,d(40)+2.6,d(40)+2.6,4.4,2.8,IM,IL);band(x,y,43,d(40)-.6,d(40)-.6,3.6,.4,SD,PD)
  for(let ax of FX){let P=side(x,y,ax,d(40)+1.8);for(let u of [-6,6])rib(P,u,2.4,43,46.8,.4,-.2,BM,BL)}
  cyl(x,y,43.4,7,2.4,ID,16,IM);for(let i=0;i<4;i++){let a=PI/4+i*PI/2;loft(tile(x+6.6*C(a),y+6.6*S(a),43.4,1.4,1.4,.3),tile(x+3.4*C(a),y+3.4*S(a),54,.9,.9,.2),IM,IL)}
  coil(x,y,45.4,1.2,df)}
}
const CTOP=45.4+20.5*1.2
function roof(){
 box(20,-16,37.4,10,16,5.4,ID,1,0,IM);fan(20,-20.4,42.8,3.3);fan(20,-11.8,42.8,3.3);box(-16,21,37.4,16,10,4.6,IM,1,0,IL);for(let i=0;i<3;i++)box(-21+i*5,21,42,2.4,7,1.6,i===1?T1:ID,.3)
 pipe([[14,14,38.8],[2,20,38.8],[-6,21,39]],1.1,ID);pipe([[14,14,38.8],[19,2,38.8],[20,-7,39]],1.1,ID)
 for(let [x,y] of PY)pipe([[x+(TX-x)*.24,y+(TY-y)*.24,41],[x+(TX-x)*.42,y+(TY-y)*.42,41],[x+(TX-x)*.6,y+(TY-y)*.6,45]],1.5,ID)
}
function yard(){                                                                              // ten lua tren gia, thung dan, bon nhien lieu
 for(let x of [-40,-24])box(x,50.4,2.6,2.2,6.4,4.4,ID,.3,0,IM);rod([-47,50.4,8.6],[-23,50.4,8.6],2.5,OL,10);rod([-23,50.4,8.6],[-15,50.4,8.6],2.5,T1,10);loft(Array.from({length:10},(_,i)=>[-15,50.4+2.5*C(i*TAU/10),8.6+2.5*S(i*TAU/10)]),Array.from({length:10},(_,i)=>[-9.6,50.4+.4*C(i*TAU/10),8.6+.4*S(i*TAU/10)]),BAR)
 for(let [a,b] of [[0,4.4],[4,0]])loft([[-47,50.4+a*.5,8.6+b*.5],[-42,50.4+a*.5,8.6+b*.5],[-46,50.4+a*1.25,8.6+b*1.25]],[[-47,50.8+a*.5,8.6+b*.5],[-42,50.8+a*.5,8.6+b*.5],[-46,50.8+a*1.25,8.6+b*1.25]],IM)
 box(50.4,-40,2.6,7,9,5.4,OL,.4,0,OD);box(50.4,-40,8,6,8,.8,OD,.3);box(50.6,-29.6,2.6,6.4,7,4.6,OD,.4,0,OL);box(50.2,-36,8.8,5,5.4,4,OL,.3,.2,OD);for(let i=0;i<2;i++)cyl(50.6,-20.6+i*6.4,2.6,2.8,6.6,i?T1:IM,14,IL)
}
// ---- phan chuyen dong ----
function plasma(k,L){
 let t=k*TAU/L,p=.5+.5*S(2*t)
 if(df){if(k%5<2)ball(TX,TY,CZ-1,4,E3,E2);return}
 let r=7.6+p*1.2;ball(TX,TY,CZ,r,E2,E1);for(let i=0;i<7;i++){let a=t*1+i*2.4,b=S(i*3.1+2*t)*1.1,q=[C(a)*C(b),S(a)*C(b),S(b)],s=r+.35;ball(TX+q[0]*s*.72,TY+q[1]*s*.72,CZ+q[2]*s*.72,2.7+(i+k)%3*.5,E0,E0)}
 cyl(TX,TY,77+8.4,2.2,CZ-r-77-8.4+2,E1,8,E0,1.2);cyl(TX,TY,CZ+r-1,1.2,14,E1,8,E0,.5)
 for(let i=0;i<3;i++){let a=i*TAU/3+S(k*5.1+i)*1.4,d=[C(a),S(a)],b=S(k*2.7+i*4)*.8;zig([TX+d[0]*6,TY+d[1]*6,CZ+b*5],[TX+d[0]*16.4,TY+d[1]*16.4,CZ+b*11],4,k*9+i,.5,1.6)}
}
function zig(p,q,n,sd,w,amp){let a=p;for(let i=1;i<=n;i++){let f=i/n,j=i<n?amp:0,b=p.map((v,m)=>v+(q[m]-v)*f+(seed(sd+i*3.3,m+7)-.5)*2*j);rod(a,b,w*1.0,i%3?E0:E1,4);a=b}}
function arcs(k,L){                                                                            // tia noi loi voi hai cuon day, luan phien
 PY.forEach(([x,y],i)=>{let z=CTOP;if(df){if((k+i*5)%8===0)zig([x,y,z],[x+3,y+3,z-9],3,k,.5,1.4);return}
  let on=(k+i*8)%16;if(on<6){let e=[TX+(x-TX)*.30,TY+(y-TY)*.30,CZ+2];zig(e,[x,y,z],7,k*7+i*31,on<4?1.05:.75,3);if(on<4)zig(e,[x,y,z],6,k*5+i*17,.6,4.4)}
  ball(x,y,z,on<6?4.8:4.3,on<6?E1:E2,E0)})
}
function blink(k,L){if(df)return;let on=k<8;let P=wall(BX,BY,DG,DD(8));for(let u of [-10.4,8.8])quad(on===(u<0)?200:T2,P,u,u+1.6,31.6,33.2,4.4)}     // den dinh cot ang-ten va den bao cong
function scaffold(cut){
 let top=min(cut+8,120),P=[[-58,-58],[58,-58],[58,58],[-58,58]]
 for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=4,t=min(top,50)
  for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n;rod([X,Y,2],[X,Y,t],.65,GD,5);for(let z=13;z<t;z+=12){rod([X,Y,z],[X2,Y2,z],.42,SD,4);if((e+i)%2)rod([X,Y,z-11],[X2,Y2,z],.34,SD,4)}}}
 if(cut>42)for(let i=0;i<4;i++){let f=(j,z)=>[TX+(j%4===0||j%4===3?-1:1)*30,TY+(j%4<2?-1:1)*27,z];rod(f(i,40),f(i,top),.65,GD,5);for(let z=50;z<top;z+=12){rod(f(i,z),f(i+1,z),.42,SD,4);rod(f(i,z-10),f(i+1,z),.34,SD,4)}}
}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=16
 grp(0);plaza();grp(1);bunker();gate();grp(2);keep();grp(3);pylons();roof();yard()
 if(s.phase<1?s.phase>.9:s.step>=0){grp(5);plasma(k,L);blink(k,L);grp(6);arcs(k,L)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
