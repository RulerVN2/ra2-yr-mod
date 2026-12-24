// Airbase (Soviet, 3x5 o, ID SVAIRB): mot duong bang be tong ghep tam doc theo truc y, bon cho dau so le; cot sau (x < -16) la hai ham tru may bay kep thap dieu khien.
// Vai tro, so o va cach dau theo Soviet Airbase cua Mental Omega; dang va chi tiet tu thiet ke. Vat lieu chung voi Red Star Citadel o soviet.js.
// DockingOffset trong artmod.ini = DOCK * 256 / 42,43. Den chay doc duong bang la lop rieng: tools/make_airbase_lamps.py doc LAMP.
// Dung: node tools/orbital_uplink/dump.js <thu muc> airbase, roi nha.py va ghep.py (WORKFLOW.md)
const U=require('./uplink'),V=require('./soviet'),{face,loft,tile,box,cyl,ring,rod,pipe,fan,concrete,circ,TAU}=U.kit
const {BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,LIT,E0,PV,PD,T1,T2,AMB,BAR,wall,quad,slab,courses,star,ball}=V
const {PI,sin:S,cos:C,max,min,abs,sqrt}=Math
const OL=248,OD=249,RA=250,RB=251,RC=252,RJ=253;U.pal[BL]=[255,230,212];U.pal[BM]=[232,180,160];U.pal[SM]=[150,122,94];U.pal[PV]=[232,230,204];U.pal[IL]=[196,196,194];U.pal[OL]=[128,126,88];U.pal[OD]=[86,86,58]
U.pal[RA]=[108,105,95];U.pal[RB]=[98,95,86];U.pal[RC]=[84,82,74];U.pal[RJ]=[44,42,38]
let df=false
const side=(x,y,ax,d)=>{let P=wall(x,y,ax*PI/2,d);return ax?(u,z,o)=>P(-u,z,o):P}                            // u tang ve phia goc truoc
const rib=(P,u,w,z0,z1,o0,o1,c,cap=c)=>loft([P(u-w,z0,-1),P(u+w,z0,-1),P(u+w,z0,o0),P(u-w,z0,o0)],[P(u-w,z1,-1),P(u+w,z1,-1),P(u+w,z1,o1),P(u-w,z1,o1)],c,cap)
const rnd=q=>{let x=S(q*12.9898+4.1)*43758.5453;return x-Math.floor(x)}
const Z=2.6,R0=-11.5,R1=61.5,RX=(R0+R1)/2                                                                     // mep duong bang
const DOCK=[[7,-66],[7,25],[43,-25],[43,66]],LAMP=[];for(let y=-98;y<=98;y+=14)for(let x of [R0-1.4,R1+1.2])LAMP.push([x,y,Z+1.2])
function runway(){
 concrete([[63.4,100],[60,105],[20,105.6],[8,103],[-12,105.6],[-16,105],[-16,-105],[-8,-105.6],[14,-103],[30,-105.6],[58,-105],[63.4,-99],[62.4,-40],[63.8,-30],[63.8,30],[62.4,44]],Z,[])
 let nx=5,w=(R1-R0)/nx,ny=14,h=205/ny
 for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){let x=R0+(i+.5)*w,y=-102.5+(j+.5)*h,q=rnd(i*7+j*3);box(x,y,Z,w-.7,h-.7,.3,RJ,0,0,q<.42?RA:q<.8?RB:RC)}                         // tam be tong ghep, mach ho
 let m=Z+.34
 for(let s of [-1,1])box(RX+s*(R1-R0-2.6)/2,0,m,1.5,204,.1,T1)                                             // mep son mau phe
 for(let s of [-1,1])for(let i=0;i<6;i++){let x=R0+8+i*(R1-R0-16)/5;box(x,s*94,m,5.4,12,.1,PV)}                // vach dau duong bang
 for(let y=-78;y<=78;y+=13)if(abs(y)>16)box(RX,y,m,1.5,6.5,.1,PV)
 for(let [x,y] of DOCK){box(x,y,m,1.3,30,.12,GL);box(x,y-16,m,12,1.5,.12,GL);for(let e of [-1,1])for(let f of [-1,1])box(x+e*12.4,y+f*15,m,1.2,5,.12,GL)}
 star([RX,0,m+.1],[.7071,-.7071,0],[-.7071,-.7071,0],10.5,T1,GL)
 for(let i=0;i<9;i++){let x=R0+8+rnd(i+3)*(R1-R0-20),y=(rnd(i*5)*2-1)*70;box(x,y,m,1.1,18+rnd(i)*26,.08,RC)}               // vet lop
 if(df)for(let [x,y,r] of [[20,46,8],[48,-52,7],[30,-12,5]]){cyl(x,y,m,r,.25,INK,9);cyl(x+.6,y+.4,m+.1,r*.62,.25,RJ,8)}
 for(let y=-98;y<=98;y+=14)for(let x of [R0-1.4,R1+1.2])box(x,y,Z,1.9,1.9,1,ID)
}
function yard(){
 concrete([[-16,105],[-46,105.6],[-58,104],[-63.6,96],[-62.4,40],[-64,28],[-64,-26],[-62.4,-44],[-63.6,-98],[-56,-105],[-30,-105.6],[-16,-105]],Z,[[[-62,40],[-56,36],[-50,38]],[[-16,24],[-22,28]]])
}
// Ham tru may bay: vom be tong co suon, ta lung phu dat va luoi nguy trang, cua thep hai canh mo he ra duong bang
function shelter(Y,A,hole){
 const X0=-62,X1=-20,H=27,N=16,at=(x,t,k=1)=>[x,Y+A*k*C(t),Z+H*k*S(t)],W=[[0,3.6,1],[3.6,7,0],[10.6,3.2,1],[13.8,7.2,0],[21,3.2,1],[24.2,7.4,0],[31.6,3.2,1]]
 for(let [a,w,r] of W)for(let i=0;i<N;i++){let k=r?1:.945,x=X0+a,t=i*PI/N,u=(i+1)*PI/N;if(hole&&!r&&a>12&&a<20&&i>2&&i<7){face(INK,at(x,t,.8),at(x+w,t,.8),at(x+w,u,.8),at(x,u,.8));continue}
  face(r?(i%5===2?PD:PV):[OL,OD,OL,BD][(i*3+(a*7|0))%4],at(x,t,k),at(x+w,t,k),at(x+w,u,k),at(x,u,k))
  if(r)for(let e of [x,x+w])face(PD,at(e,t,1),at(e,u,1),at(e,u,.93),at(e,t,.93))}
 // vong cua day
 const F0=X0+34.8,k1=1.06,k0=.8;for(let i=0;i<N;i++){let t=i*PI/N,u=(i+1)*PI/N;face(i%4===1?PD:PV,at(F0,t,k1),at(X1,t,k1),at(X1,u,k1),at(F0,u,k1));face(PV,at(X1,t,k1),at(X1,u,k1),at(X1,u,k0),at(X1,t,k0));face(PD,at(F0,t,k1),at(F0,u,k1),at(F0,u,.9),at(F0,t,.9))
  if(i>1&&i<N-2)face(T1,at(X1+.25,t,.99),at(X1+.25,u,.99),at(X1+.25,u,.9),at(X1+.25,t,.9))}
 for(let s of [-1,1])for(let k=0;k<4;k++)box(X1+.4,Y+s*A*.93,Z+k*2.4,1,A*.2,2.4,k%2?INK:GL)
 const n=14,r=A*k0,zt=u=>H*k0*sqrt(max(0,1-(u/r)**2)),q=(c,a,b,z0,z1,o)=>{let za=min(z1,zt(a)),zb=min(z1,zt(b));if(max(za,zb)<=z0)return;face(c,[X1-1.6+o,Y+a,Z+z0],[X1-1.6+o,Y+b,Z+z0],[X1-1.6+o,Y+b,Z+max(z0,zb)],[X1-1.6+o,Y+a,Z+max(z0,za)])}
 for(let i=0;i<n;i++){let a=-r+i*2*r/n,b=a+2*r/n,mo=i>=5&&i<9
  if(mo){q(INK,a,b,0,99,0);if(!hole){q(LIT,a+.4,b-.4,.4,H*.42,.2);q(AMB,a+.4,b-.4,H*.42,H*.62,.2)}}
  else{q(i%2?IM:ID,a,b,0,99,1.2);q(T1,a,b,H*.24,H*.42,1.4);q(IL,a,b,H*.42,H*.46,1.5);q(IL,a,b,H*.2,H*.24,1.5)}}
 if(!hole){let x=X1-.9;loft([[x-2,Y-2.6,Z+4],[x-2,Y+2.6,Z+4],[x-2,Y+2,Z+7.4],[x-2,Y-2,Z+7.4]],[[x+3.4,Y-.7,Z+4.6],[x+3.4,Y+.7,Z+4.6],[x+3.4,Y+.5,Z+5.8],[x+3.4,Y-.5,Z+5.8]],OL,OD);box(x+1,Y,Z,1,1.2,4,INK)}               // mui may bay trong ham
 for(let i=0;i<3;i++)box(X1+3+i*2.1,Y,Z,2.1,r*1.3,.35-.08*i,i%2?RC:RA)
 let v=Y;cyl(X0+17.4,v,Z+H-1,3.2,3.6,ID,14,IM);cyl(X0+17.4,v,Z+H+2.6,4,1.1,IM,14,IL)
}
// Nha chi huy: khoi gach hai tang om chan thap
const TX=-42,TY=-6,HX=20,HY=25,ZT=27,dx=z=>HX-.05*(z-6),dy=z=>HY-.05*(z-6)
function base(){
 loft(tile(TX,TY,Z,HX+2.6,HY+2,3),tile(TX,TY,7.4,HX+1.6,HY+1.4,2.8),PD,PV);loft(tile(TX,TY,7.4,dx(7),dy(7),2.4),tile(TX,TY,ZT,dx(ZT),dy(ZT),2.4),BM,SD)
 for(let ax of [0,1]){let P=side(TX,TY,ax,ax?dy:dx),L=(ax?HX:HY)-2.4,n=ax?4:6;courses(P,-L,L,8.6,26,2.6,SD)
  for(let i=0;i<n;i++){let u=-L+(i+.5)*2*L/n;if(!ax&&(i===2||i===3))continue;let w=L/n-1.9;for(let [z,h] of [[10.4,5],[18.6,5.6]]){slab(BL,P,u-w-.4,u+w+.4,z-1.4,z-.3,1.5,PV);quad(INK,P,u-w,u+w,z,z+h,.25);if(!df?(i*3+ax+(z>15?1:0))%4<2:i===0&&z>15)quad(LIT,P,u-w+.4,u+w-.4,z+.4,z+h-.4,.45);else quad(ID,P,u-w+.4,u+w-.4,z+h*.45,z+h-.4,.45);slab(BL,P,u-w-.4,u+w+.4,z+h+.1,z+h+1,1.3,PV)}}
  for(let i=0;i<=n;i++){let u=-L+i*2*L/n;if(!ax&&i===3)continue;rib(P,u,1.25,7.4,25.4,2.4,1.7,BM,BL);rib(P,u,1.5,7.4,9.6,3.2,2.6,PD,PV)}}
 let q=(z0,z1,e,c,cap)=>loft(tile(TX,TY,z0,dx(ZT)+e,dy(ZT)+e,2.6),tile(TX,TY,z1,dx(ZT)+e,dy(ZT)+e,2.6),c,cap)
 q(25,27,2,SM,SL);q(27,29,3,IM,IL);q(29,29.4,.6,SD,PD)
 // cua chinh ra duong bang: mai hat, sao, hai cot
 let P=side(TX,TY,0,dx);quad(INK,P,-6.4,6.4,6,17,1);for(let s of [-1,1]){quad(IM,P,s*3-2.6,s*3+2.6,6,15.4,1.3);quad(df?INK:LIT,P,s*3-1.9,s*3+1.9,9.4,14.4,1.5);let [x,y]=P(s*7.6,0,5);cyl(x,y,Z,1.5,15,BL,12,PV,1.3)}
 rib(P,0,9.6,17,19.4,6.6,6.6,T1,T1);rib(P,0,10.2,19.4,20.6,7.2,7.2,IM,IL);star(P(0,21.6,5.4),[0,1,0],[0,0,1],3.8,df?T2:200,GL)
}
// Thap: than gach vat, bang ron mau phe, buong kinh loe, mai co lan can va be radar
const tw=z=>12.6-.05*(z-29)
function tower(){
 loft(tile(TX,TY,29.4,15,15,2.6),tile(TX,TY,32.4,14.4,14.4,2.6),PD,PV);loft(tile(TX,TY,32.4,tw(32),tw(32),2.4),tile(TX,TY,60,tw(60),tw(60),2.4),SM,SD)
 for(let ax of [0,1]){let P=side(TX,TY,ax,tw);courses(P,-10,10,34,59,2.6);for(let s of [-1,1]){rib(P,s*9,1.8,32.4,58.6,2.6,1.5,BM,BL);for(let z of [36,43.4,50.8]){quad(INK,P,s*6-1.1,s*6+1.1,z,z+4.4,.3);if(!df?(z*3+s+ax)%4<2.4:z<37)quad(LIT,P,s*6-.8,s*6+.8,z+.3,z+4,.5)}}
  let b=df&&!ax?46:35.4;slab(T1,P,-3.6,3.6,b,57.4,1.9,T1);quad(T2,P,-3.6,-3,b,57.4,2);quad(T2,P,3,3.6,b,57.4,2);rib(P,0,4.4,57.4,58.8,2.8,2.8,GM,GL);if(!(df&&!ax))star(P(0,51.4,2.5),ax?[1,0,0]:[0,1,0],[0,0,1],2.7,GL,GM)}
 let c=(z0,z1,a,b,k,cap,q=3)=>loft(tile(TX,TY,z0,a,a,q),tile(TX,TY,z1,b,b,q),k,cap)
 c(58.6,60.4,12.4,12.4,SM,SL);c(60.4,64,13,17,IM,IM);c(64,65.6,18.4,18.4,IM,IL,3.6)
 c(65.6,76,15.4,18.6,INK,INK,4)
 for(let ax of [0,1]){let P=side(TX,TY,ax,z=>15.5+.308*(z-65.6)),n=5,L=11.6;for(let i=0;i<n;i++){let u=-L+(i+.5)*2*L/n,w=L/n-.55,on=!df&&(i+ax)%3===0;quad(on?LIT:ID,P,u-w,u+w,67,74.6,.25);quad(on?AMB:INK,P,u-w,u+w,67,69.6,.35);if(!on&&!df)quad(E0,P,u-w+.4,u-w+1.2,71.4,74,.4)}
  for(let i=0;i<=n;i++){let u=-L+i*2*L/n;rod(P(u,65.8,.3),P(u,75.8,.3),.5,IM,5)}}
 c(76,77.6,19.6,19.6,T1,T1,4);c(77.6,80,20.6,19.6,IM,IL,4);c(80,80.4,17.6,17.6,PD,PD,3.4)
 for(let i=0;i<8;i++){let p=tile(TX,TY,80.4,18,18,3.4),a=p[i],b=p[(i+1)%8];rod([a[0],a[1],80],[a[0],a[1],84.4],.35,ID,4);if(!(df&&i<2))rod([a[0],a[1],84.2],[b[0],b[1],84.2],.35,IL,4)}
 cyl(TX,TY,80.4,6.6,3.4,ID,18,IM);cyl(TX,TY,83.8,3.6,3.6,IM,14,IL)
 box(TX-11,TY+9,80.4,7,6,4,ID,.8,0,IM);box(TX+11,TY-10,80.4,6,7,3,BM,.5,0,BD)
}
function roof(){
 box(TX+13,TY+18,29.4,8,9,4.6,ID,.8,0,IM);for(let i=0;i<4;i++)box(TX+10+i*2,TY+18,34,1,7,.7,IL);fan(TX-9,TY+19,29.4,4);fan(TX+12.6,TY-19,29.4,4.2)
 for(let [x,y,h] of [[TX-15,TY-20,66],[TX-15,TY+21,58]]){let t=df?h-20:h;rod([x,y,29],[x,y,t],.55,ID,5);for(let z=38;z<t;z+=7)rod([x-2.4,y,z],[x+2.4,y,z],.3,IM,4);rod([x,y,t-9],[x+6,y,29.6],.22,ID,3)}
}
// Bon xang va bao cat o hai dau cot sau
function depot(){
 box(-40,95.6,Z,40,15,1.8,PD,2,0,PV);const at=(x,q)=>Array.from({length:18},(_,i)=>[x,95.4+q*C(i*TAU/18),11.8+q*S(i*TAU/18)]),X=[[-60,2.4],[-58.4,5.4],[-55.6,6.9],[-26,6.9],[-23.2,5.4],[-21.6,2.4]]
 for(let i=1;i<X.length;i++)loft(at(...X[i-1]),at(...X[i]),i===3?(df?OD:OL):IM,i===X.length-1?IL:0);for(let x of [-51,-41,-31])loft(at(x-1.3,7.6),at(x+1.3,7.6),x===-41?T1:ID,ID)
 for(let x of [-51,-31])for(let s of [-1,1])box(x,95.4+s*4.6,4,3.4,2.6,5,ID);cyl(-41,95.4,18.4,2.2,2,ID,12,IL);pipe([[-22,95.4,9],[-18.4,95.4,9],[-18.4,95.4,3]],1,GM)
 box(-40,-96.6,Z,34,12,1.4,PD,1.6,0,PV);box(-50,-97,4,10,8,8,BM,.4,0,BD);box(-50,-97,12,11,9,1.4,IM,.4,0,IL);{let P=side(-50,-97,1,()=>4);quad(df?INK:LIT,P,-3,3,6.6,10,.3)}
 for(let i=0;i<4;i++)cyl(-38+i*5,-97+(i%2)*3,4,2.1,5.4,i===2?T1:OL,12,i===2?T1:OD)
 for(let j=0;j<2;j++)for(let i=0;i<5-j;i++){let y=74+i*3.6+j*1.8;loft(tile(-15.4,y,Z+j*2,1.4,1.9,.6),tile(-15.4,y,Z+2+j*2,1.1,1.6,.5),SL,SM)}
}
// ---- phan chuyen dong: ang ten radar luoi cong quay deu, ong gio, den bao
function radar(k,L){
 let a=(df?.7:k*TAU/L)+PI/4,c=C(a),s=S(a),at=(f,u,z)=>[TX+f*c-u*s,TY+f*s+u*c,z],n=8,w=17,h0=90,h1=103,dep=(u,z)=>-3.6+5.4*(u/w)**2+2.2*((z-96)/7)**2
 rod([TX,TY,87],[TX,TY,91.4],1.9,IM,8);rod(at(0,-3,90),at(0,3,90),1.6,ID,6)
 for(let i=0;i<n;i++)for(let j=0;j<4;j++){if(df&&i>5&&j>1)continue;let u0=-w+i*2*w/n,u1=u0+2*w/n,z0=h0+j*(h1-h0)/4,z1=z0+(h1-h0)/4,g=(u,z)=>at(dep(u,z),u,z);face((i+j)%2?IL:IM,g(u0,z0),g(u1,z0),g(u1,z1),g(u0,z1))}
 for(let z of [h0,h1])for(let i=0;i<n;i++){if(df&&i>5&&z>99)continue;let u0=-w+i*2*w/n,u1=u0+2*w/n;rod(at(dep(u0,z),u0,z),at(dep(u1,z),u1,z),.8,T1,5)}
 for(let u of [-w,w])if(!(df&&u>0))rod(at(dep(u,h0),u,h0),at(dep(u,h1),u,h1),.8,T1,5)
 for(let u of [-8,8])rod(at(-1,u*.3,90),at(dep(u,97)-.6,u,97),.6,ID,5);rod(at(-3,0,91),at(8.4,0,93.4),.6,ID,5);box(...at(9,0,92.4),2.4,4.4,3,GM,.3,a,GL)
}
function sock(k,L){let x=-50,y=-103,z=df?16:26,b=k*TAU/L;rod([x,y,Z],[x,y,z],.5,IL,5);if(df)return;let q=(t,r)=>{let e=[x+t*.74,y-t*.3+S(b+t*.5)*.7,z-1.4-t*.12+C(b*2+t*.6)*.4];return Array.from({length:8},(_,i)=>[e[0],e[1]+r*C(i*TAU/8),e[2]+r*S(i*TAU/8)])};for(let i=0;i<5;i++)loft(q(i*2.6,2-i*.2),q((i+1)*2.6,1.8-i*.2),i%2?PV:T1,0)}
function blink(k,L){if(df)return;let on=k%12<6;cyl(TX-15,TY-20,66,1.1,1.6,on?200:T2,8);cyl(TX-15,TY+21,58,1.1,1.6,on?T2:200,8);for(let s of [-1,1])cyl(TX+17,TY+s*17,80.6,1.2,1.7,(k+6)%12<6?200:T2,8)}
function scaffold(cut){
 let top=min(cut+8,90),P=[[TX-23,TY-28],[TX+23,TY-28],[TX+23,TY+28],[TX-23,TY+28]]
 for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=i%2?4:3,t=min(top,40);for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n;rod([X,Y,2],[X,Y,t],.65,GD,5);for(let z=13;z<t;z+=12){rod([X,Y,z],[X2,Y2,z],.42,SD,4);if((e+i)%2)rod([X,Y,z-11],[X2,Y2,z],.34,SD,4)}}}
 if(cut>32)for(let i=0;i<4;i++){let f=(j,z)=>[TX+(j%4===0||j%4===3?-1:1)*17,TY+(j%4<2?-1:1)*17,z];rod(f(i,30),f(i,min(top,82)),.65,GD,5);for(let z=40;z<min(top,82);z+=12){rod(f(i,z),f(i+1,z),.42,SD,4);rod(f(i,z-10),f(i+1,z),.34,SD,4)}}
}
if(U.scene)U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=24
 grp(9);runway();grp(0);yard();grp(1);shelter(-62,29,false);shelter(53,29,df);grp(2);base();tower();grp(3);roof();depot()
 if(s.phase<1?s.phase>.9:s.step>=0){grp(5);radar(k,L);sock(k,L);grp(6);blink(k,L)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
module.exports={DOCK,LAMP}
