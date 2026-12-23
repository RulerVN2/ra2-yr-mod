// Soviet Battle Lab (3x3 o): cung dien khoa hoc kieu Kremlin. Cong chinh vat goc nhin thang ra man hinh, thap trung tam chia tang,
// dinh la vom cu hanh bang nan vang de ho, ben trong la loi plasma Tesla phong tia sang hai thap cuon day o hai goc.
// Hoc tu Mental Omega: gach nau hong, nhieu tang cua so, dai do mau phe, dong vang. Dang va chi tiet tu thiet ke.
// Dung: node tools/orbital_uplink/build.js <thu muc> sovlab, roi loc bang tools/vanilla_grade.py --warm
const U=require('./uplink'),V=require('./soviet'),{face,loft,tile,box,cyl,ring,rod,pipe,fan,concrete,circ,TAU}=U.kit
const {BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,LIT,E0,E1,E2,E3,PV,PD,T1,T2,AMB,wall,quad,slab,windows,courses,band,merlons,star,coil,ball}=V
const {PI,sin:S,cos:C,max,min,abs,hypot:H}=Math,Q=Math.SQRT1_2
let df=false
const FX=[0,PI/2],DG=PI/4,side=(x,y,ax,d)=>{let P=wall(x,y,ax,d);return ax?(u,z,o)=>P(-u,z,o):P}                                                                  // hai mat nhin thay va mat vat truoc
const seed=(i,j)=>{let x=S(i*12.99+j*78.23)*43758.5;return x-Math.floor(x)}
const lamp=(t,p)=>i=>!df?seed(i,t)<p:seed(i,t)<.12
function plaza(){
 concrete([[60,40],[52,54],[40,60],[10,59],[-14,61],[-40,58],[-60,56],[-61,20],[-59,-10],[-60,-56],[-20,-60],[30,-58],[56,-60],[61,-30],[59,0],[61,18]],2.6,[[[61,-20],[50,-14],[47,-2]],[[-30,58],[-26,50],[-14,48]],[[46,56],[40,50],[42,44]]])
 for(let i=0;i<3;i++)band(-3,-3,2.6+i*1.1,55-i*1.6,55-i*1.6,27,1.1,i%2?PD:PV,PV)            // bac them quanh nha
 // rao sat hai canh truoc
 for(let ax of [0,1]){let P=(u,o,z)=>ax?[u,59-o,z]:[59-o,u,z];for(let u=-52;u<=16;u+=9.7){let p=P(u,1,2.6);box(p[0],p[1],2.6,2.4,2.4,6,BM,0,0,BL);box(p[0],p[1],8.6,3,3,.9,BL)
   if(u<8){for(let z of [4,7])rod(P(u,1,z),P(u+9.7,1,z),.42,ID,4);for(let k=1;k<6;k++)rod(P(u+k*1.62,1,2.6),P(u+k*1.62,1,8.2),.3,ID,4)}}}
}
const BX=-6,BY=-6,A=46,CH=25,W0=z=>A-(z-6)*.03                                              // khoi chinh: nua canh A, vat goc CH
const DD=(2*A-CH)*Q                                                                          // khoang cach toi mat vat
function palace(){
 loft(tile(BX,BY,5.8,A+2.4,A+2.4,CH+1),tile(BX,BY,11,A+1,A+1,CH+.6),SD,SM)                      // chan tuong da
 loft(tile(BX,BY,11,A,A,CH),tile(BX,BY,38,A-1,A-1,CH),SM)
 band(BX,BY,10.6,A+1.6,A+1.6,CH+.6,1.2,BL,SD);band(BX,BY,23.4,A+1.3,A+1.3,CH+.5,1.5,BM,SD)
 band(BX,BY,35.4,A+1.6,A+1.6,CH+.6,1.8,T1,T2);band(BX,BY,37.2,A+3,A+3,CH+1.2,1.6,BL,BL);band(BX,BY,38.8,A-1.6,A-1.6,CH-1,.4,PD,PD)
 for(let ax of FX){let P=side(BX,BY,ax,z=>A-.03*(z-11)),t=ax?1:0
  courses(P,-A+4,A-CH,12,35,2.3);windows(P,-A+3,A-CH-1,14,20.6,8,lamp(1+t,.42));windows(P,-A+3,A-CH-1,27,32,8,lamp(3+t,.5),{arch:2})
  for(let u of [-26.8,-10.9]){slab(T1,P,u-2.6,u+2.6,13.4,34.6,1.7,T2);quad(GM,P,u-2.6,u+2.6,14,15,1.9);face(T2,P(u-2.6,13.4,1.7),P(u+2.6,13.4,1.7),P(u,10.6,1.7));quad(GL,P,u-1.1,u+1.1,27,29.2,1.9);quad(GL,P,u-.45,u+.45,24,31,1.9)}       // co phuon
  merlons(P,-A-1,A-CH,38.8,14);for(let u=-A+8;u<A-CH;u+=11.3)cyl(...P(u,38.8,-3),.9,2.6,ID,8)}
 let P=wall(BX,BY,DG,DD-.2);merlons(P,-16.5,16.5,38.8,7)
}
function gate(){                                                                            // cong chinh o mat vat, thang ra phia nguoi choi
 let P=wall(BX,BY,DG,DD),z=6
 courses(P,-16,16,12,35,2.3)
 for(let s of [-1,1]){slab(BM,P,s*15.4-3,s*15.4+3,5,40,2.4,BL);slab(BL,P,s*15.4-3.6,s*15.4+3.6,38,40.6,3);slab(BL,P,s*15.4-3.6,s*15.4+3.6,5,9,3.2);for(let k=0;k<5;k++)quad(BD,P,s*15.4-3,s*15.4+3,12+k*5,12.6+k*5,2.6)
  let q=P(s*15.4,40.6,.2);loft(circ(q[0],q[1],40.6,3.6,8),circ(q[0],q[1],44,3,8),ID,IM);loft(circ(q[0],q[1],44,3.4,8),circ(q[0],q[1],51,.4,8),GM,GL);rod([q[0],q[1],50],[q[0],q[1],54],.4,GL,5)}
 slab(BL,P,-11.6,11.6,5,29,3.6,BL);let N=12,arch=(r,o,c)=>{let a=[];a.push(P(-r,5,o),P(r,5,o));for(let i=0;i<=N;i++)a.push(P(r*C(i*PI/N),16.5+r*S(i*PI/N),o));face(c,...a)}
 arch(9.6,3.8,BD);arch(8.6,4,INK)
 if(!df){for(let i=-2;i<=2;i++)quad(LIT,P,i*3-1.1,i*3+1.1,6,14+(2-abs(i))*1.2,4.2);quad(AMB,P,-7,7,16.4,17.2,4.3);for(let i=0;i<5;i++){let a=PI*(i+.5)/5;face(LIT,P(2.2*C(a),17.6+2.2*S(a),4.2),P(7.4*C(a-.24),17.6+6.8*S(a-.24),4.2),P(7.4*C(a+.24),17.6+6.8*S(a+.24),4.2))}}
 for(let i=-3;i<=3;i++)quad(ID,P,i*2.9-.3,i*2.9+.3,5,16.6,4.4)
 slab(T1,P,-13,13,29,33.4,4.4,T2);slab(BL,P,-14,14,33.4,35,5,BL)
 let a=P(-10,35,3),b=P(10,35,3),t=P(0,47.5,2.4),a2=P(-10,35,-2),b2=P(10,35,-2),t2=P(0,47.5,-2);face(BM,a,b,t);face(BL,a,t,t2,a2);face(BL,b,t,t2,b2)
 star(P(0,39.6,4.2),[-Q,Q,0],[0,0,1],3.6,df?T2:200)
 for(let i=0;i<5;i++)slab(i%2?PD:PV,P,-12.5+i*.2,12.5-i*.2,2.6,8.2-i*1.15,6.4+i*2.1)                       // thang
 for(let s of [-1,1]){slab(BM,P,s*14.6-1.8,s*14.6+1.8,2.6,7.4,14.4,BL);let q=P(s*14.6,9,12.8);cyl(q[0],q[1],7.4,1,4.4,ID,8);ball(q[0],q[1],13,1.6,df?ID:LIT)}
}
// Thap trung tam
const TX=-15,TY=-15
function tower(){
 let a0=27,z0=39
 loft(tile(TX,TY,z0,a0,a0,8),tile(TX,TY,53,a0-1,a0-1,8),SM);band(TX,TY,z0,a0+1,a0+1,8.4,1.4,BL,SD)
 for(let ax of FX){let P=side(TX,TY,ax,z=>a0-.07*(z-z0));courses(P,-a0+8,a0-8,41,52,2.3);windows(P,-a0+8,a0-8,42.6,48.4,7,lamp(6+ax,.55),{arch:1.6})}
 {let P=wall(TX,TY,DG,(2*a0-8)*Q-.3);windows(P,-4.4,4.4,42.6,48.4,2,lamp(9,.7),{arch:1.6})}
 band(TX,TY,51.6,a0+.6,a0+.6,8.4,1.8,T1,T2);band(TX,TY,53.4,a0+2,a0+2,9,1.6,BL,BL);band(TX,TY,55,a0-1.4,a0-1.4,8,.3,PD,PD)
 for(let ax of FX)merlons(side(TX,TY,ax,a0+.2),-a0+7,a0-7,55,9,3.2)
 for(let [i,j] of [[1,-1],[-1,1],[1,1]]){let x=TX+i*(a0-5),y=TY+j*(a0-5);if(i+j===2)continue;box(x,y,55,6,6,6,BM,1,0,BL);loft(circ(x,y,61,3,8),circ(x,y,70,.4,8),GM,GL);rod([x,y,69],[x,y,74],.4,GL,5)}
 // than thap bat giac, cua so cao co den
 let R=20,z1=55,z2=80,oct=(z,r)=>circ(TX,TY,z,r,8,PI/8);loft(oct(z1,R+1.6),oct(z1+3,R+1),SD,SD);loft(oct(z1+3,R),oct(z2,R-2.6),SM)
 for(let i=0;i<8;i++){let an=i*PI/4,ap=(z)=>(R-2.6*(z-z1-3)/(z2-z1-3))*C(PI/8),P=wall(TX,TY,an,ap);if(C(an-DG)<-.2)continue
  courses(P,-6.6,6.6,60,79,2.3);slab(BL,P,-3.6,3.6,60.4,61.6,1.4);quad(INK,P,-3,3,61.6,73,.3);face(INK,P(-3,73,.3),P(3,73,.3),P(1.8,75.6,.3),P(0,76.6,.3),P(-1.8,75.6,.3));for(let k=0;k<3;k++)if(!df||seed(k,i)<.2)quad(k===1?LIT:AMB,P,-2.5,2.5,62.2+k*3.8,65.2+k*3.8,.5);quad(BM,P,-.3,.3,61.6,76,.8)
  let e=an+PI/8,r=z=>R-2.6*(z-z1-3)/(z2-z1-3);if(C(e-DG)>-.35)rod([TX+(r(58)+.4)*C(e),TY+(r(58)+.4)*S(e),58],[TX+(r(80)+.4)*C(e),TY+(r(80)+.4)*S(e),80],1.35,BM,6)}
 loft(oct(z2,R-1.4),oct(z2+2.4,R-.4),T1,T2);loft(oct(z2+2.4,R+1),oct(z2+4,R+1),BL,PD)
 for(let i=0;i<16;i++){let a=i*TAU/16;rod([TX+R*C(a),TY+R*S(a),z2+4],[TX+R*C(a),TY+R*S(a),z2+7.4],.45,ID,4);let b=a+TAU/16;rod([TX+R*C(a),TY+R*S(a),z2+7.2],[TX+R*C(b),TY+R*S(b),z2+7.2],.45,IM,4)}
 // de lo phan ung
 cyl(TX,TY,z2+4,15,3.4,IM,28,ID,13.6);cyl(TX,TY,z2+7.4,13.2,2,GM,28,GD);for(let i=0;i<14;i++){let a=i*TAU/14;box(TX+14.4*C(a),TY+14.4*S(a),z2+4.2,1.6,2.2,3,i%2?ID:T1,0,a)}
 cage(z2+9.4)
}
// Vom cu hanh: nan vang de ho
const prof=[[0,11.6],[.06,14.2],[.16,16.4],[.28,16.9],[.40,15.6],[.52,12.6],[.63,9],[.73,5.8],[.83,3.3],[.92,1.7],[1,.9]],CHH=35
function cage(z){
 let N=12,f=(p,a)=>[TX+p[1]*C(a),TY+p[1]*S(a),z+p[0]*CHH]
 for(let i=0;i<N;i++){let a=i*TAU/N+.13;if(df&&(i===2||i===3))continue;for(let k=1;k<prof.length;k++){let g=C(a-DG)>-.1;rod(f(prof[k-1],a),f(prof[k],a),k>7?.85:1.2,g?(i%2?GM:GL):GD,5)}}
 for(let k of [0,3,6]){let m=36;for(let i=0;i<m;i++){let a=i*TAU/m,b=a+TAU/m;if(df&&a>1&&a<1.7)continue;rod(f(prof[k],a),f(prof[k],b),k===3?1.05:.9,C(a-DG)>-.1?GL:GD,5)}}
 for(let i=0;i<N;i++){let a=i*TAU/N+.13,b=a+TAU/N;if(df&&i===2)continue;for(let k=8;k<prof.length;k++)face(i%2?GM:GL,f(prof[k-1],a),f(prof[k-1],b),f(prof[k],b),f(prof[k],a))}      // chop dac o ngon
 let t=z+CHH;if(df){rod([TX,TY,t],[TX+3,TY-1,t+7],.7,GD,6);return}
 cyl(TX,TY,t-1,2,1.6,GL,12);ball(TX,TY,t+2.4,1.9,GM,GL);rod([TX,TY,t+3],[TX,TY,t+10],.7,GL,6);star([TX,TY,t+11.6],[-Q,Q,0],[0,0,1],3.4,200)
}
const CZ=80+9.4+CHH*.27,PY=[[33,-41],[-41,33]]                                                // tam loi plasma; hai thap cuon day
function pylons(){
 for(let [x,y] of PY){
  loft(tile(x,y,5.8,12.4,12.4,4),tile(x,y,11,11.4,11.4,4),SD,BL);loft(tile(x,y,11,10.6,10.6,3.6),tile(x,y,45,9.4,9.4,3.4),SM)
  for(let ax of FX){let P=side(x,y,ax,z=>10.6-(z-11)*.035);courses(P,-7,7,13,44,2.3);for(let s of [-1,1])slab(BM,P,s*6.6-1.1,s*6.6+1.1,11,44,1);windows(P,-5,5,15,20.6,2,lamp(20+x+ax,.5));windows(P,-5,5,28,34,2,lamp(22+x+ax,.5),{arch:1.8});quad(T1,P,-5,5,23,26,.8);slab(BL,P,-7.6,7.6,24+13.6,39,1.6)}
  band(x,y,41,10.6,10.6,3.8,2.6,T1,T2);band(x,y,43.6,12,12,4.4,1.8,BL,BL);for(let ax of FX)merlons(side(x,y,ax,11.4),-8.6,8.6,45.4,5,3.2)
  cyl(x,y,45.4,7,2,ID,16,IM);for(let i=0;i<4;i++){let a=PI/4+i*PI/2;rod([x+7.6*C(a),y+7.6*S(a),45.4],[x+3*C(a),y+3*S(a),57],.7,ID,5)}
  coil(x,y,47,1.12,df)}
 // cap dien tu thap xuong noc
 for(let [x,y] of PY)pipe([[x+(TX-x)*.22,y+(TY-y)*.22,47],[x+(TX-x)*.4,y+(TY-y)*.4,41],[x+(TX-x)*.62,y+(TY-y)*.62,41]],1,ID)
}
function roof(){                                                                              // may moc tren noc
 box(22,-14,39,9,14,5,IM,1,0,IL);fan(22,-17.5,44,3);fan(22,-10.5,44,3);box(-14,22,39,14,9,4.4,ID,1,0,IM);for(let i=0;i<3;i++)cyl(-18.4+i*4.4,22,43.4,1.6,4.6-i*.6,i===1?T1:BM,10,INK)
 for(let [x,y] of [[-30,30],[30,-30]])cyl(x,y,39,2.2,3,ID,12,IM)
}
function yard(){
 for(let i=0;i<3;i++){let y=-46+i*8;cyl(54.6,y,3,3,7,i===1?T1:IM,14,IL);cyl(54.6,y,10,2,1.2,ID,10)}pipe([[54.6,-46,11.4],[54.6,-30,11.4]],.8,ID)
 box(-44,54.4,3,12,6,6,ID,1,0,IM);for(let i=0;i<4;i++)box(-48.4+i*3,57.6,4,1.8,.5,3.6,i===2?(df?INK:LIT):IM);box(-30,54.6,3,7,5,4.6,SL,.3,0,SM);box(-30,54.6,7.6,5,4,3.4,SM,.3,.2,SL)
}
// ---- phan chuyen dong ----
function plasma(k,L){
 let t=k*TAU/L,p=.5+.5*S(2*t)
 if(df){if(k%5<2)ball(TX,TY,CZ-1,4,E3,E2);return}
 let r=7.6+p*1.2;ball(TX,TY,CZ,r,E2,E1);for(let i=0;i<7;i++){let a=t*1+i*2.4,b=S(i*3.1+2*t)*1.1,q=[C(a)*C(b),S(a)*C(b),S(b)],s=r+.35;ball(TX+q[0]*s*.72,TY+q[1]*s*.72,CZ+q[2]*s*.72,2.7+(i+k)%3*.5,E0,E0)}
 cyl(TX,TY,80+9.4,2.2,CZ-r-80-9.4+2,E1,8,E0,1.2);cyl(TX,TY,CZ+r-1,1.2,14,E1,8,E0,.5)
 for(let i=0;i<3;i++){let a=i*TAU/3+S(k*5.1+i)*1.4,d=[C(a),S(a)],b=S(k*2.7+i*4)*.8;zig([TX+d[0]*6,TY+d[1]*6,CZ+b*5],[TX+d[0]*16.4,TY+d[1]*16.4,CZ+b*11],4,k*9+i,.5,1.6)}
}
function zig(p,q,n,sd,w,amp){let a=p;for(let i=1;i<=n;i++){let f=i/n,j=i<n?amp:0,b=p.map((v,m)=>v+(q[m]-v)*f+(seed(sd+i*3.3,m+7)-.5)*2*j);rod(a,b,w*1.0,i%3?E0:E1,4);a=b}}
function arcs(k,L){                                                                            // tia noi loi voi hai cuon day, luan phien
 PY.forEach(([x,y],i)=>{let z=47+20.5*1.12;if(df){if((k+i*5)%8===0)zig([x,y,z],[x+3,y+3,z-9],3,k,.5,1.4);return}
  let on=(k+i*8)%16;if(on<6){let e=[TX+(x-TX)*.30,TY+(y-TY)*.30,CZ+2];zig(e,[x,y,z],8,k*7+i*31,on<4?1.05:.75,3.4);if(on<4)zig(e,[x,y,z],7,k*5+i*17,.6,5)}
  ball(x,y,z,on<6?4.5:3.95,on<6?E1:E2,E0)})
}
function blink(k,L){if(df)return;let P=wall(BX,BY,DG,DD);for(let s of [-1,1]){let q=P(s*15.4,54.6,.2);ball(q[0],q[1],54.8,1.1,(k<8)===(s>0)?200:GD)}}
function scaffold(cut){
 let top=min(cut+8,120),P=[[-58,-58],[58,-58],[58,58],[-58,58]]
 for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=4,t=min(top,50)
  for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n;rod([X,Y,2],[X,Y,t],.65,GD,5);for(let z=13;z<t;z+=12){rod([X,Y,z],[X2,Y2,z],.42,SD,4);if((e+i)%2)rod([X,Y,z-11],[X2,Y2,z],.34,SD,4)}}}
 if(cut>42)for(let i=0;i<4;i++){let f=(j,z)=>[TX+(j%4===0||j%4===3?-1:1)*30,TY+(j%4<2?-1:1)*30,z];rod(f(i,40),f(i,top),.65,GD,5);for(let z=50;z<top;z+=12){rod(f(i,z),f(i+1,z),.42,SD,4);rod(f(i,z-10),f(i+1,z),.34,SD,4)}}
}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=16
 grp(0);plaza();grp(1);palace();gate();grp(2);tower();grp(3);pylons();roof();yard()
 if(s.phase<1?s.phase>.9:s.step>=0){grp(5);plasma(k,L);blink(k,L);grp(6);arcs(k,L)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
