// Commissariat (Soviet, 3x2 o, ID SVCOMM): toa nha chi huy tien tuyen. Khoi gach dai co tru op va cua so, thap giua vuot bac treo hai bang ron mau phe,
// co lon bay tren dinh, cot loa phong thanh, den pha quay; goc phai la mot ham be tong duc san dang cho cau di (chieu Field Bunker).
// Vai tro theo Field Bureau cua Mental Omega, dang va chi tiet tu thiet ke. Vat lieu chung voi Red Star Citadel o soviet.js.
// Dung: node tools/orbital_uplink/build.js <thu muc> commissariat, roi loc bang tools/vanilla_grade.py --warm (tru _a)
const U=require('./uplink'),V=require('./soviet'),{face,loft,tile,box,cyl,ring,rod,pipe,fan,concrete,circ,TAU}=U.kit
const {BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,LIT,E0,E1,E2,E3,PV,PD,T1,T2,AMB,BAR,wall,quad,slab,windows,courses,band,merlons,star,ball}=V
const {PI,sin:S,cos:C,max,min,abs}=Math,Q=Math.SQRT1_2
const OL=248,OD=249;U.pal[BL]=[255,230,212];U.pal[BM]=[232,180,160];U.pal[SM]=[150,122,94];U.pal[PV]=[232,230,204];U.pal[IL]=[196,196,194];U.pal[OL]=[128,126,88];U.pal[OD]=[86,86,58]
let df=false
const side=(x,y,ax,d)=>{let P=wall(x,y,ax*PI/2,d);return ax?(u,z,o)=>P(-u,z,o):P}                            // u tang ve phia goc truoc
const rib=(P,u,w,z0,z1,o0,o1,c,cap=c)=>loft([P(u-w,z0,-1),P(u+w,z0,-1),P(u+w,z0,o0),P(u-w,z0,o0)],[P(u-w,z1,-1),P(u+w,z1,-1),P(u+w,z1,o1),P(u-w,z1,o1)],c,cap)
function plate(P,u0,u1,z0,z1,o,c=IM){slab(c,P,u0,u1,z0,z1,o,IL);let n=max(2,Math.round((u1-u0)/3.4));for(let i=0;i<n;i++)for(let z of [z0+.7,z1-1.3]){let u=u0+.8+(u1-u0-2.1)*i/(n-1);quad(c===ID?IM:BAR,P,u,u+.6,z,z+.6,o+.15)}}
function slit(P,u,z,w,h,on){slab(ID,P,u-w-1.2,u+w+1.2,z-1.4,z+h+1.2,.9,IM);quad(INK,P,u-w,u+w,z,z+h,1.05);if(on)quad(AMB,P,u-w+.4,u+w-.4,z+.3,z+h*.62,1.2);rib(P,u,w+1.6,z+h+.3,z+h+2,2.8,1.4,IM,IL)}
function hazard(P,u0,u1,z0,z1,o){let n=Math.round((u1-u0)/2.4),w=(u1-u0)/n;for(let i=0;i<n;i++)face(i%2?INK:GL,P(u0+i*w,z0,o),P(u0+(i+1)*w,z0,o),P(min(u1,u0+(i+1)*w+.8),z1,o),P(min(u1,u0+i*w+.8),z1,o))}
function plaza(){
 concrete([[61,32],[54,40],[30,41],[8,39],[-18,41],[-46,40],[-61,32],[-62,-26],[-52,-40],[50,-41],[61,-32],[60,-8],[62,16]],2.6,[[[62,-14],[52,-10],[48,-2]],[[-60,10],[-52,20],[-46,24],[-46,40]],[[14,40],[12,34],[18,30]]])
 for(let i=0;i<4;i++){let x=-58+i*11,y=38.4;if(i<3)rod([x+2.6,y,6.4],[x+8.4,y,6.4],.35,ID,4);loft(tile(x,y,2.6,2.4,1.4,.3),tile(x,y,7.6,1.4,.9,.2),PD,PV)}
}
// Khoi chinh: hai tang gach, tru op da, mai co tuong chan
const BX=-14,BY=-12,HX=43,HY=23,ZT=31,dx=z=>HX-.05*(z-8),dy=z=>HY-.05*(z-8)
function block(){
 loft(tile(BX,BY,2.6,HX+3,HY+3,4),tile(BX,BY,8.4,HX+1.8,HY+1.8,3.6),PD,PV);loft(tile(BX,BY,8.4,dx(8),dy(8),3),tile(BX,BY,ZT,dx(ZT),dy(ZT),3),BM,SD)
 for(let ax of [0,1]){let P=side(BX,BY,ax,ax?dy:dx),L=(ax?HX:HY)-3
  courses(P,-L,L,9.6,30,2.6,SD);let n=ax?9:4,w=2*L/n
  for(let i=0;i<n;i++){let u=-L+(i+.5)*w;if(ax&&i>=3&&i<=5)continue;for(let [z,h] of [[11.6,5.6],[21,6.2]]){slab(BL,P,u-2.7,u+2.7,z-1.6,z-.4,1.7,PV);quad(INK,P,u-2.2,u+2.2,z,z+h,.25);let on=!df?((i*5+ax*3+(z>15?2:0))%7)<4:i===1&&z>15
    if(on){quad(LIT,P,u-1.9,u+1.9,z+.4,z+h-.3,.45);quad(INK,P,u-.22,u+.22,z,z+h,.7);quad(INK,P,u-1.9,u+1.9,z+h*.56,z+h*.56+.4,.7)}else quad(ID,P,u-1.8,u+1.8,z+h*.4,z+h-.4,.45)
    slab(BL,P,u-2.7,u+2.7,z+h+.1,z+h+1.1,1.4,PV)}}
  for(let i=0;i<=n;i++){let u=-L+i*w;if(ax&&(i===4||i===5))continue;rib(P,u,1.35,8.4,29,2.6,1.9,BM,BL);rib(P,u,1.6,8.4,10.8,3.4,2.8,PD,PV)}
  slab(SM,P,-L,L,18.1,19.5,1.5,SL)}
 let R=(z0,z1,e,c,cap)=>loft(tile(BX,BY,z0,dx(ZT)+e,dy(ZT)+e,3+e*.5),tile(BX,BY,z1,dx(ZT)+e,dy(ZT)+e,3+e*.5),c,cap)
 R(28.6,30.8,2.2,SM,SL);R(30.8,33,3.4,IM,IL);R(33,33.4,.6,SD,PD)
 for(let ax of [0,1]){let P=side(BX,BY,ax,(ax?dy:dx)(ZT)+2.6),L=(ax?HX:HY)-1,n=ax?11:6;for(let i=0;i<n;i++){let u=-L+(i+.5)*2*L/n;if(ax&&abs(u)<13)continue;rib(P,u,2.5,33,36.4,.5,.1,BM,BL)}}
}
// Thap giua: ba bac, vat dan; bang ron mau phe dai het than thap
const TX=-14,TY=-10,tw=z=>16-.045*(z-30)
function tower(){
 loft(tile(TX,TY,8,17.6,24.6,2),tile(TX,TY,35,17,24,2),SM,SD);loft(tile(TX,TY,35,18,25,2.2),tile(TX,TY,37.4,18,25,2.2),IM,IL);loft(tile(TX,TY,37.4,16.4,23.4,2),tile(TX,TY,37.6,16.4,23.4,2),PD,PD)
 loft(tile(TX,TY,37.4,tw(37),tw(37),3),tile(TX,TY,66,tw(66),tw(66),3),SM,SD);loft(tile(TX,TY,37.4,17.4,17.4,3.4),tile(TX,TY,40.4,16.8,16.8,3.2),PD,PV)
 for(let ax of [0,1]){let P=side(TX,TY,ax,tw);courses(P,-13,13,41,65,2.6);for(let s of [-1,1]){rib(P,s*11.6,2.2,40.4,64,3,1.7,BM,BL);rib(P,s*5.9,1,40.4,64,1.6,1.2,BD,BM);for(let z of [43.4,50,56.6]){quad(INK,P,s*8.6-1.3,s*8.6+1.3,z,z+4.4,.3);if(!df?(z*3+s+ax)%4<2.4:z<44)quad(LIT,P,s*8.6-1,s*8.6+1,z+.3,z+4,.5)}}
  let b=df&&ax?51:41.6;slab(T1,P,-4.6,4.6,b,63.6,2.2,T1);quad(T2,P,-4.6,-3.8,b,63.6,2.3);quad(T2,P,3.8,4.6,b,63.6,2.3);rib(P,0,5.4,63.6,65,3,3,GM,GL)
  let e=ax?[1,0,0]:[0,1,0];if(!(df&&ax))star(P(0,56.4,2.9),e,[0,0,1],3.2,GL,GM)
  for(let i=0;i<2;i++)quad(GL,P,-2.8,2.8,b+1.6+i*2,b+2.3+i*2,2.45)}
 let c=(z0,z1,r,k,cap,q=3)=>loft(tile(TX,TY,z0,r,r,q),tile(TX,TY,z1,r,r,q),k,cap)
 c(64.6,66.4,16,SM,SL);c(66.4,68.8,17.4,IM,IL,3.6);c(68.8,69,15.4,PD,PD)
 for(let ax of [0,1]){let P=side(TX,TY,ax,17);for(let u of [-13,-4.4,4.4,13])rib(P,u,2.6,68.8,72.6,.2,-.2,BM,BL)}
 loft(tile(TX,TY,69,9.6,9.6,2),tile(TX,TY,77,8.6,8.6,2),SM,SD);for(let ax of [0,1]){let P=side(TX,TY,ax,z=>9.6-.125*(z-69));slit(P,0,71.6,4.2,2.6,!df)}
 c(77,79,10,IM,IL,2.2);loft(tile(TX,TY,79,8.4,8.4,2),tile(TX,TY,84.4,2.6,2.6,.8),df?ID:GM,GL);cyl(TX,TY,84.4,2,1.4,IM,12,IL)
}
const FZ=112
function pole(){if(df)rod([TX,TY,85],[TX+1.4,TY-.6,103],.75,ID,6);else{rod([TX,TY,85],[TX,TY,FZ],.75,IL,6);ball(TX,TY,FZ+1,1.5,GM,GL)}}
// Cong chinh giua mat dai: bac tam cap, bon tru, cua thep, sao lon
function portal(){
 let P=side(TX,TY,1,()=>24.6);rib(P,0,15,8,10,13,13,PD,PV);for(let i=0;i<4;i++)rib(P,0,13.6,2.6,8.6-i*1.5,14+i*2.2,14+i*2.2,i%2?PD:SM,PV)
 quad(INK,P,-10.4,10.4,9,27,.4);for(let s of [-1,1]){for(let k=0;k<4;k++){if(df&&s>0&&k>1)continue;let a=s>0?.3:-6.3;slab(k%2?IM:ID,P,a,a+6,9.6+k*3.6,13+k*3.6,1.4,IL)}quad(GL,P,s*1.3-.35,s*1.3+.35,15,18,1.6)}
 if(!df)quad(LIT,P,-6.4,6.4,24.4,26.4,.8)
 for(let u of [-12.4,-8,8,12.4]){let [x,y]=P(u,0,10);cyl(x,y,10,1.8,16.6,BL,12,PV,1.55);cyl(x,y,9.6,2.3,1.4,PD,12,PV);cyl(x,y,26,2.3,1.2,PD,12,PV)}
 rib(P,0,15.2,27.2,31,12.6,12.6,SM,SL);rib(P,0,16,31,32.6,13.6,13.6,IM,IL);quad(T1,P,-13.6,-6.4,28,30.2,12.8);quad(T1,P,6.4,13.6,28,30.2,12.8)
 star(P(0,30.6,13.6),[1,0,0],[0,0,1],5,df?T2:200,GL)
 for(let s of [-1,1]){let [x,y]=P(s*17.4,0,17);box(x,y,2.6,4.4,4.4,5,PD,.5,0,PV);cyl(x,y,7.6,.7,5,ID,8);ball(x,y,14,2,df?ID:LIT,df?ID:LIT)}
}
// Mai: quat, thung may, ong; day chau mai ben hong
function roof(){
 fan(-46,-18,33.4,4);fan(-46,-6.6,33.4,4);box(16,-22,33.4,12,10,5,ID,1,0,IM);for(let i=0;i<4;i++)box(12+i*2.8,-22,38.4,1.4,8,.8,IM,.2);pipe([[4,-22,35],[-2,-26,35],[-2,-32,35]],1,ID)
 box(-34.4,-24,33.4,5,8,7,BM,.4,0,BD);box(-34.4,-24,40.4,6,9,1.2,IM,.4,0,IL);cyl(20,-4,33.4,4.4,1.6,ID,18,IM)
}
// Cot loa phong thanh, goc trai
const LX=-51,LY=27
function speakers(){
 loft(tile(LX,LY,2.6,6,6,1.4),tile(LX,LY,5.4,5,5,1.2),PD,PV);let t=df?34:47
 for(let i=0;i<4;i++){let a=PI/4+i*PI/2,b=a+PI/2,f=(q,z)=>[LX+(4.2-.055*(z-5))*C(q),LY+(4.2-.055*(z-5))*S(q),z];rod(f(a,5),f(a,t),.55,IM,5);for(let z=5;z<t-6;z+=7)rod(f(a,z),f(b,z+7),.32,ID,4)}
 if(df){rod([LX,LY,t],[LX+7,LY+4,t+5],.5,ID,5);return}
 box(LX,LY,t,4,4,2,ID,.4,0,IM);[[1,0,40],[0,1,40],[1,0,31],[0,1,31]].forEach(([x,y,z])=>horn([LX+x*2.6,LY+y*2.6,z],[x,y,-.12]))
 cyl(LX,LY,t+2,1.2,1.6,T1,10,T1)
}
function horn(p,d){let q=(r,s)=>Array.from({length:12},(_,i)=>{let a=i*TAU/12,u=[-d[1],d[0],0];return [0,1,2].map(k=>p[k]+d[k]*s+r*(C(a)*u[k]+(k===2?S(a):0)))});loft(q(.9,0),q(1.3,2.6),ID,ID);loft(q(1.3,2.6),q(4,6.4),IM,0);loft(q(4,6.4),q(1.5,3.6),INK,INK);let a=q(4.3,6.3),b=q(4.3,6.9);loft(a,b,IL,0)}
// Ham be tong duc san tren gia, can cau truc: chi cho thay chieu Field Bunker
const KX=46,KY=17
function bunker(){
 for(let s of [-1,1])box(KX,KY+s*7,2.6,22,2.6,2,ID,.3,0,IM);let o=(z,r)=>circ(KX,KY,z,r,8,PI/8);loft(o(4.6,11.4),o(11.6,10.6),PD,PV);loft(o(11.6,10.6),o(12.6,11.4),PD,PV);loft(o(12.6,11.4),o(15,10.6),PV,PV);loft(o(15,10.2),o(17,6),PV,OL);cyl(KX,KY,17,3.4,1.4,ID,14,IM)
 for(let i=0;i<8;i++){let a=i*PI/4;if(C(a-PI/4)<-.1)continue;let P=wall(KX,KY,a,z=>(11.4-.114*(z-4.6))*C(PI/8));quad(INK,P,-2.8,2.8,8,10.2,.2);slab(IM,P,-3.4,3.4,10.3,11.1,1,IL);if(i%2===0)quad(T1,P,-3,3,5.2,6.6,.25)}
 for(let i=0;i<4;i++){let a=PI/4+i*PI/2,e=[KX+7.6*C(a),KY+7.6*S(a),16.2];rod(e,[KX,KY,27],.3,INK,4);cyl(e[0],e[1],14.6,.9,1.8,GM,8)}
 rod([KX,KY,27],[KX,KY,36],.3,INK,4);box(KX,KY,26.4,2.6,2.6,2.2,GM,.4,0,GL)
 let bx=46,by=-26;loft(tile(bx,by,2.6,7,7,1.4),tile(bx,by,6,6,6,1.2),PD,PV);for(let i=0;i<4;i++){let a=PI/4+i*PI/2,f=(q,z)=>[bx+3.8*C(q),by+3.8*S(q),z];rod(f(a,6),f(a,38),.7,GM,5);for(let z=6;z<34;z+=6)rod(f(a,z),f(a+PI/2,z+6),.4,GD,4)}
 box(bx,by-1,38,9,11,5,GM,.6,0,GL);{let P=side(bx,by-1,1,()=>5.5);quad(df?INK:LIT,P,-3.2,3.2,39.4,42,.2)}
 for(let s of [-1,1]){rod([bx+s*2,by+4,43],[KX+s*1.2,df?KY-14:KY+3,37],.6,GM,5)}for(let i=0;i<7;i++){let y=by+6+i*6;if(df&&y>KY-16)break;let z=42.6-(y-by-4)*.128;rod([bx-1.9+i*.1,y,z],[bx+1.9-i*.1,y+4,z-.5],.35,GD,4)}
 box(bx,by-9.6,39,7,5,6,ID,.5,0,IM)
}
function yard(){
 for(let j=0;j<2;j++)for(let i=0;i<5-j;i++){let x=22+i*4+j*2,y=36.6-j*.3;loft(tile(x,y,2.6+j*2.2,2.1,1.5,.8),tile(x,y,4.8+j*2.2,1.8,1.2,.7),SL,SM)}                         // bao cat
 box(26,26.4,2.6,8,6,5,OL,.4,0,OD);box(26.4,26,7.6,6,5,4,OD,.3,.15,OL);cyl(17,30,2.6,2.6,6.4,T1,14,IM);cyl(-33,31,2.6,2.6,6.4,ID,14,IL);box(-38.6,32,2.6,6,5,4.4,OL,.3,.1,OD)
}
// ---- phan chuyen dong: co bay, den pha quet, den bao cot loa ----
function flag(k,L){
 let t=k*TAU/L,n=9,w=df?13:29,h=df?10:15,z0=df?90:FZ-h-.6,d=[Q,-Q],at=(i,v)=>{let s=i/n,a=1.9*s*S(t-s*7),q=[TX+.9+d[0]*w*s+Q*a,TY-.9+d[1]*w*s+Q*a];return [q[0],q[1],z0+v*h+S(t-s*6+1)*.9*s-s*s*2.2]}
 for(let i=0;i<n;i++){if(df&&i>5)continue;for(let j=0;j<4;j++){if(df&&i===5&&j%2)continue;let b=C(t-(i+.5)/n*7);face(b>.35?T1:b<-.4?23:T2,at(i,j/4),at(i+1,j/4),at(i+1,(j+1)/4),at(i,(j+1)/4))}}
 if(!df){let a=at(2,.66),b=at(3,.66),e=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],m=Math.hypot(...e);star([a[0]+.9,a[1]+.9,a[2]],e.map(v=>v/m),[0,0,1],2.7,GL,GL)}
}
function search(k,L){
 let a=PI/4+(df?.9:.95*S(k*TAU/L)),x=20,y=-4,z=39.4,d=[C(a),S(a),.05],u=[-S(a),C(a),0],q=(r,s)=>Array.from({length:14},(_,i)=>{let b=i*TAU/14;return [0,1,2].map(m=>[x,y,z][m]+d[m]*s+r*(C(b)*u[m]+(m===2?S(b):0)))})
 cyl(x,y,35,2,2,IM,12,IL);for(let s of [-1,1])rod([x+u[0]*4.4*s,y+u[1]*4.4*s,36.6],[x+u[0]*4.4*s,y+u[1]*4.4*s,39.6],.6,IM,5);loft(q(2.6,-3),q(4,2.4),ID,df?INK:E0);if(!df)face(GL,...q(3.2,2.7))
}
function blink(k){if(df)return;cyl(LX,LY,50.4,1.2,1.7,k<8?200:T2,8);let P=side(TX,TY,1,()=>24.6);for(let s of [-1,1])quad(k<8===(s<0)?200:T2,P,s*9.6-.8,s*9.6+.8,24.6,26.2,.9)}
function scaffold(cut){
 let top=min(cut+8,100),P=[[-59,-37],[34,-37],[34,14],[-59,14]]
 for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=i%2?3:5,t=min(top,46);for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n;rod([X,Y,2],[X,Y,t],.65,GD,5);for(let z=13;z<t;z+=12){rod([X,Y,z],[X2,Y2,z],.42,SD,4);if((e+i)%2)rod([X,Y,z-11],[X2,Y2,z],.34,SD,4)}}}
 if(cut>38)for(let i=0;i<4;i++){let f=(j,z)=>[TX+(j%4===0||j%4===3?-1:1)*20,TY+(j%4<2?-1:1)*20,z];rod(f(i,36),f(i,min(top,88)),.65,GD,5);for(let z=46;z<min(top,88);z+=12){rod(f(i,z),f(i+1,z),.42,SD,4);rod(f(i,z-10),f(i+1,z),.34,SD,4)}}
}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=16
 grp(0);plaza();grp(1);block();grp(2);tower();portal();pole();grp(3);roof();speakers();bunker();yard()
 if(s.phase<1?s.phase>.9:s.step>=0){grp(5);flag(k,L);search(k,L);grp(6);blink(k)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
