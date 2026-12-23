// Chrono Warshop cua Chau Au (3x3 o): xuong mai vom, thap dieu khien, be luc giac do con quay thoi khong.
// Giu bo cuc mau goc (goi Chrono Warshop V3); vat lieu, nen va anh sang chung voi bon cong trinh My.
const U=require('./uplink'),{face,loft,tile,box,bevel,circ,cyl,ring,rod,pipe,fan,concrete,TAU}=U.kit,m=require('./mat')
const {CL,CM,CD,SL,SM,SD,INK,AMB,CYA,CYD,HAZ,BONE,RED,T1,T2}=m,{PI,sin:S,cos:C,max,min,abs}=Math,Q=Math.SQRT1_2
// Mau phat sang cua con quay: chi phan chuyen dong dung, xuat sang bang mau rieng eucwsp.pal
const G0=228,G1=229,G2=230,G3=231,G4=232,G5=233
;[[242,255,255],[176,248,255],[96,224,250],[36,164,226],[18,96,168],[10,44,88]].forEach((c,i)=>U.pal[G0+i]=c)
let df=false
const KX=23,KY=-19,KZ=62,RO=41                                                                   // tam con quay va ban kinh vong ngoai
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
const W0=[Q,Q,0],SIDE=[Q,-Q,0],UP=[0,0,1]
// Vong tiet dien chu nhat: u,v la hai truc trong mat phang vong; col(i) tra [mat truoc/sau, vien ngoai, long trong]
function hoop(u,v,R,r,hw,col,N=48,skip=()=>0,o=0){
 const n=cross(u,v),P=(a,q,s)=>[0,1,2].map(j=>[KX,KY,KZ][j]+q*(C(a)*u[j]+S(a)*v[j])+s*hw*n[j])
 for(let i=0;i<N;i++){
  if(skip(i))continue
  let a=o+i*TAU/N,b=a+TAU/N,[f,e,g]=col(i)
  face(f,P(a,R,1),P(b,R,1),P(b,r,1),P(a,r,1));face(f,P(a,R,-1),P(b,R,-1),P(b,r,-1),P(a,r,-1))
  face(e,P(a,R,1),P(b,R,1),P(b,R,-1),P(a,R,-1));face(g,P(a,r,1),P(b,r,1),P(b,r,-1),P(a,r,-1))
 }
 return P
}
const broken=i=>df&&(i>=7&&i<=11||i===13||i===29||i===30)
function base(){
 concrete([[62,50],[56,59],[44,62],[12,61],[6,58],[-14,58],[-18,62],[-48,62],[-60,52],[-62,24],[-59,16],[-60,-12],[-62,-22],[-59,-46],[-46,-60],[18,-61],[26,-58],[46,-60],[60,-46],[61,-8],[58,-2],[59,14],[62,22]],2.6,
  [[[62,28],[56,32],[52,30]],[[12,61],[12,55]],[[-60,-12],[-55,-8]]])
 for(let [x,y,a,b] of [[26,59.4,34,1.6],[60.4,36,1.6,24]]){let n=9;for(let i=0;i<n;i++){let t=(i+.5)/n-.5;box(x+(a>b?t*a:0),y+(b>a?t*b:0),2.6,a>b?a/n:a,b>a?b/n:b,.3,i%2?INK:HAZ)}}
}
// Xuong che tao: mai vom gay khuc chay doc truc y, cua quay ra trai man hinh
const HX=-27,H0=0,H1=53,HZ=2.6
const prof=(g=0)=>[[22.5+g,0],[22+g,16+g*.4],[17+g*.8,25+g*.8],[7,30+g],[-7,30+g],[-17-g*.8,25+g*.8],[-22-g,16+g*.4],[-22.5-g,0]]
const slice=(y,g)=>prof(g).map(([x,z])=>[HX+x,y,HZ+z])
function shell(y0,y1,g,cs,end){let a=slice(y0,g),b=slice(y1,g);for(let i=0;i<7;i++)face(cs[i],a[i],a[i+1],b[i+1],b[i]);if(end)face(end,...b);face(CD,...a)}
function hangar(){
 loft(tile(HX,(H0+H1)/2,HZ,25.4,(H1-H0)/2+1.6,1.5),tile(HX,(H0+H1)/2,HZ+3.4,24.6,(H1-H0)/2+1,1.5),CD,CM)
 shell(H0,H1,0,[SM,SD,SM,SD,SM,SD,SM],SM)
 for(let y of [H0+1.5,17,31,45])shell(y,y+3.6,1.5,[CL,CL,BONE,BONE,BONE,CL,CL],BONE)                     // suon thep
 for(let [a,b] of [[6,15],[21.5,29.5],[35.5,43.5]]){                                              // tam mai: gan tan nhiet, vach mau phe, cua so
  let A=slice(a,.35),B=slice(b,.35);let mid=(p,q,t)=>p.map((v,i)=>v+(q[i]-v)*t)
  let s=(i,t0,t1,c)=>face(c,mid(A[i],A[i+1],t0),mid(A[i],A[i+1],t1),mid(B[i],B[i+1],t1),mid(B[i],B[i+1],t0))
  s(1,.12,.88,T1);for(let k=0;k<3;k++)s(2,.1+k*.3,.26+k*.3,k%2?SD:CD)
  let w=HX+22.7;for(let k=0;k<3;k++){let y0=a+.6+k*(b-a)/3;face(INK,[w,y0-.3,9.4],[w,y0+2.6,9.4],[w,y0+2.6,15.6],[w,y0-.3,15.6]);face(df&&k%2?INK:(k+a)%2<1?CYA:CYD,[w+.3,y0,10],[w+.3,y0+2.2,10],[w+.3,y0+2.2,15],[w+.3,y0,15])}
  box(w+.6,(a+b)/2,17,2.2,b-a+.6,.9,SL)
 }
 // cua chinh
 let y=H1+.4,h=13;face(INK,[HX-h-1.6,y,HZ+3],[HX+h+1.6,y,HZ+3],[HX+h+1.6,y,HZ+19.6],[HX-h-1.6,y,HZ+19.6])
 for(let i=0;i<5;i++)box(HX,y+.5,HZ+3.2+i*3.1,2*h,.8,2.7,i%2?T1:T2);for(let i=-2;i<=2;i++)box(HX+i*5,y+1.1,HZ+10.2,2.6,.4,1.7,df?INK:AMB)
 for(let s of [-1,1]){loft(tile(HX+s*(h+3.4),y+1.6,HZ,2.6,3,.8),tile(HX+s*(h+3),y+.8,HZ+21,2,2,.6),CL,BONE);for(let k=0;k<4;k++)box(HX+s*(h+3.4),y+4.2,HZ+1+k*2.4,3.6,.5,1.2,k%2?INK:HAZ)}
 box(HX,y+2,HZ+20.4,2*h+11,4.6,2.8,CL,.8,0,BONE);box(HX,y+1.2,HZ+24.4,12,1,2.6,INK);for(let i=0;i<3;i++)box(HX-3.6+i*3.6,y+1.9,HZ+24.9,2.4,.5,1.5,df?INK:CYA)
 let n=4,l=(61.6-H1)/n;for(let i=0;i<n;i++)box(HX,H1+(i+.5)*l+.6,2.5,2*h,l+.05,2.9-i*.75,i%2?CL:SD)
 // noc: hai quat thong gio va ong gom
 for(let y of [11,38]){box(HX,y,HZ+30,11,10,2.6,SD,1,0,CM);fan(HX,y,HZ+32.4,3.8)}
 box(HX,24.5,HZ+30,7,9,3.6,SM,1,0,SL);pipe([[HX+3,24.5,HZ+32],[HX+12,24.5,HZ+31.5],[HX+20,24.5,HZ+25]],1.3,SL)
}
// Thap dieu khien o goc sau ben trai
const TX=-43,TY=-24
function tower(){
 m.hull(TX+1,TY,2.6,19,17,17,15,15,5,SM,SD)
 for(let y of [TY-9,TY+9])m.buttress('x',y,TX+18,TX+16,2.6,16,2,3.4)
 m.louver('y',TX+5,z=>TY+17-2*(z-2.6)/16.4,7,14,10)
 loft(tile(TX,TY,20,11,11,3),tile(TX,TY,58,8,8,2.4),CM,CM)                                         // than thap
 for(let [ax,s] of [['y',1],['x',1]]){let w=z=>11-3*(z-20)/38,P=(u,z,o)=>ax==='y'?[TX+u,TY+w(z)+o,z]:[TX+w(z)+o,TY+u,z]
  face(T1,P(-7.4,41,.35),P(7.4,41,.35),P(6.6,49,.35),P(-6.6,49,.35));face(INK,P(-2.2,24,.35),P(2.2,24,.35),P(2,38,.35),P(-2,38,.35))
  for(let k=0;k<4;k++)face(df&&k%2?INK:CYA,P(-1.4,25+k*3.3,.7),P(1.4,25+k*3.3,.7),P(1.4,27.2+k*3.3,.7),P(-1.4,27.2+k*3.3,.7))}
 for(let a of [PI/4,3*PI/4,-PI/4,5*PI/4])rod([TX+10*C(a)*1.2,TY+10*S(a)*1.2,20],[TX+8*C(a)*1.2,TY+8*S(a)*1.2,57],1.2,CL,6)
 loft(tile(TX,TY,56,8.6,8.6,2.6),tile(TX,TY,62,15.4,15.4,5),SD,SD)                                 // cabin loe
 loft(tile(TX,TY,62,16,16,5),tile(TX,TY,64.4,16,16,5),BONE,CL)
 loft(tile(TX,TY,64.4,14,14,4.6),tile(TX,TY,72,15.4,15.4,5),INK,INK)
 for(let ax of ['x','y'])for(let i=0;i<4;i++){let u0=-9.4+i*4.8,u1=u0+3.9,P=(u,z)=>{let o=14.35+1.4*(z-64.4)/7.6;return ax==='y'?[TX+u,TY+o,z]:[TX+o,TY+u,z]};face(df&&(i+(ax==='x'))%2?INK:ax==='y'?CYA:i%2?CYD:CYA,P(u0,65.4),P(u1,65.4),P(u1,71),P(u0,71))}
 {let P=z=>TX+9.7+(z-64.4)*.16;face(CYD,[P(65),TY+13.3-1.3,65.4],[TX+12.6,TY+9.9,65.4],[TX+13.6,TY+10.9,71],[TX+10.6,TY+13.8,71])}
 loft(tile(TX,TY,72,17,17,5.4),tile(TX,TY,74.6,17,17,5.4),BONE,CL);loft(tile(TX,TY,74.6,16,16,5),tile(TX,TY,75.8,14.6,14.6,4.6),BONE,CM)
 box(TX-2,TY-2,75.8,15,15,4.4,SM,2,0,SL);for(let u of [-3.6,3.6])box(TX+6,TY-2+u,76.6,.9,4,2.4,SD)
 let N=16,r=5.6;for(let j=0;j<N;j++)for(let k=0;k<4;k++){let a=j*TAU/N,b=a+TAU/N,v=k*PI/8,V=v+PI/8,at=(a,q)=>[TX-3+r*C(a)*C(q),TY-3+r*S(a)*C(q),80+r*S(q)];face(k%2?BONE:CL,at(a,v),at(b,v),at(b,V),at(a,V))}
 rod([TX+5,TY+4,75.8],[TX+5,TY+4,df?88:98],.75,SD,5);if(!df){rod([TX+2.4,TY+6.6,91],[TX+7.6,TY+1.4,91],.5,SL,4);cyl(TX+5,TY+4,97.6,1.4,2.4,RED,8)}
 // hanh lang noi sang xuong
 box(TX+6,-2.6,14,10,9,7,CM,1,0,CL)
}
// Ba bon lam lanh phia sau
function tanks(){for(let [x,y] of [[-20,-50],[-3,-54],[-21,-32]]){cyl(x,y,2.6,8.4,3,SD,20,CM);cyl(x,y,5.6,7.4,11,SM,22);cyl(x,y,11,7.9,2.6,T1,22,CL);cyl(x,y,16.6,7.4,3,CM,22,CL,5);cyl(x,y,19.6,2.2,2,SD,10,SL)}
 pipe([[-20,-50,19],[-11,-46,17],[-2,-40,14]],1.3,SL)}
// Be luc giac hai tang va tru do vong
const HEX=PI/12,hex=(z,r)=>circ(KX,KY,z,r,6,HEX)
function podium(){
 loft(hex(2.6,40),hex(5.4,40),CD,CM);loft(hex(5.4,38),hex(15,34),SM,SM);loft(hex(15,35.6),hex(17,35.6),BONE,CL);loft(hex(17,35),hex(17.8,33.6),BONE,SD)
 for(let i=0;i<6;i++){                                                                           // chong o goc, khe thong gio va tam mau phe o mat
  let a=HEX+i*PI/3;loft(tile(KX+40*C(a),KY+40*S(a),2.6,5,3.4,1,a),tile(KX+35*C(a),KY+35*S(a),16.4,3.4,2.8,.8,a),CL,BONE)
  let b=a+PI/6,c=C(PI/6),n=[C(b),S(b)],t=[-S(b),C(b)],P=(u,z,o)=>{let q=(38-4*(z-5.4)/9.6)*c+o;return [KX+q*n[0]+u*t[0],KY+q*n[1]+u*t[1],z]}
  face(INK,P(-10,7,.3),P(10,7,.3),P(9.4,13.6,.3),P(-9.4,13.6,.3));for(let k=0;k<5;k++)if(k!==2)box(...P(-7.6+k*3.8,7.4,.6),1,2.2,5.6,SM,0,b);face(T1,P(-3.4,7.2,.8),P(3.4,7.2,.8),P(3.2,13.4,.8),P(-3.2,13.4,.8))
 }
 let n=30;for(let i=0;i<n;i++){let a=i*TAU/n;box(KX+27.4*C(a),KY+27.4*S(a),17.6,2.2,5.6,.5,i%2?INK:HAZ,0,a)}
 cyl(KX,KY,17.8,24,2.4,SD,36,CD);ring(KX,KY,20.2,22,14.6,1.4,CL,CL,INK,40);cyl(KX,KY,20.2,14.2,.6,INK,30)
 for(let s of [-1,1]){                                                                            // hai chan do vong ngoai
  let at=(d,z,a,b)=>tile(KX+s*d*SIDE[0],KY+s*d*SIDE[1],z,a,b,1.2,-PI/4)
  loft(at(24,17.8,8,9),at(28,32,5.6,6.6),CL,BONE);loft(at(28,32,5.6,6.6),at(34.5,48,3.6,5),CL,BONE)
  let p=at(26,25,0,0)[0];box(...p.slice(0,2),24.4,10.8,12.6,2.4,T1,1.2,-PI/4)
 }
 pipe([[-3,24,6],[6,16,6.4],[10,10,8]],1.7,SD);pipe([[-3,29,5.4],[10,22,5.6],[16,14,7]],1.4,INK)
}
function clampArc(a,half,R,r,hw,c){                                                                // mot doan cung day hon vong
 const n=cross(SIDE,UP),P=(t,q,s)=>[0,1,2].map(j=>[KX,KY,KZ][j]+q*(C(t)*SIDE[j]+S(t)*UP[j])+s*hw*n[j]),k=3
 for(let i=0;i<k;i++){let t=a-half+i*2*half/k,u=t+2*half/k;for(let s of [1,-1])face(c[0],P(t,R,s),P(u,R,s),P(u,r,s),P(t,r,s));face(c[1],P(t,R,1),P(u,R,1),P(u,R,-1),P(t,R,-1));face(c[2],P(t,r,1),P(u,r,1),P(u,r,-1),P(t,r,-1))}
 for(let t of [a-half,a+half])face(c[2],P(t,R,1),P(t,r,1),P(t,r,-1),P(t,R,-1))
}
function outer(){
 hoop(SIDE,UP,RO,RO-6.4,3.1,i=>[i%6<1?INK:SM,i%2?SM:CM,INK],48,broken)
 hoop(SIDE,UP,RO+.8,RO-1.2,2,()=>[BONE,CL,SM],48,broken)
 for(let i=0;i<8;i++){if(df&&i===1)continue;clampArc(i*PI/4,i%2?.13:.17,RO+2,RO-7.4,4.4,i%2?[T1,T2,SD]:[BONE,BONE,SD])}
 cyl(KX,KY,20.8,7,4,CM,20,CL,5);cyl(KX,KY,24.8,3.4,1.6,SD,14,INK)                                  // dau phat duoi
 if(!df)cyl(KX,KY,KZ+RO-12,3,4.4,SD,14,CL,5.4)
}
// Cum tu dien o goc truoc
function coils(){
 box(34,40,2.6,42,20,5,SM,2,0,CM);box(34,40,7.6,38,16,1,SD,2,0,CD);for(let i=0;i<5;i++)box(18+i*8,50.2,3.4,4.6,.6,3.2,i===2?T1:INK)
 for(let i=0;i<3;i++){let x=21+i*13;cyl(x,40,8.6,5.4,2,CD,18,CL);for(let k=0;k<4;k++){cyl(x,40,10.6+k*3.1,4.8,2.1,k%2?148:146,18);cyl(x,40,12.7+k*3.1,3.6,1,INK,14)};cyl(x,40,23,5,1.8,BONE,18,BONE)}
 pipe([[21,40,26],[21,33,27],[21,20,20],[22,12,18]],.8,SD);pipe([[47,40,26],[47,32,27],[44,18,20],[40,8,18]],.8,SD)
}
// Phan chuyen dong: hai vong con quay, tinh the, cot sang
function gyro(k,L){
 let p=k*PI/L,a=df?.7:p,b=df?1.1:PI/3-p
 let u=[C(a)*Q+S(a)*Q,-C(a)*Q+S(a)*Q,0],R1=30.6,R2=22                                           // vong giua quay quanh truc dung
 let col=(n,q)=>i=>[i%n<2?G2:CM,i%n<2?G2:CL,i%q<q-2?SD:G3]
 hoop(u,UP,R1,R1-4,2.2,df?()=>[SM,CM,SD]:col(8,4),40)
 let v=[S(b)*Q,S(b)*Q,C(b)]                                                                       // vong trong lat quanh truc ngang
 if(!df)hoop(SIDE,v,R2,R2-3.6,1.9,col(9,6),36)
}
function core(k,L){
 let t=k*TAU/L,p=.5+.5*S(2*t),o=t/8*2,z=KZ-1
 let a=circ(KX,KY,z,7,6,o),top=[KX,KY,z+14.5],bot=[KX,KY,z-14.5]
 for(let i=0;i<6;i++){let j=(i+1)%6,l=C(o+(i+.5)*TAU/6-PI*.62);face(df?(l>0?G4:G5):l>.4?G0:l>-.3?G1:G2,a[i],a[j],top);face(df?G5:l>.4?G1:l>-.3?G2:G3,a[i],a[j],bot)}
 if(df){if(k%7<2)cyl(KX,KY,26,.7,20,G3,6);return}
 cyl(KX,KY,26,2.2+p*.7,z-13-26,G1,10,G1,.9);cyl(KX,KY,z+13,.9,KZ+RO-12-z-13,G1,10,G1,2.2+p*.7)
 cyl(KX,KY,20.9,12.6,.4,G4,28);cyl(KX,KY,21.3,8.6+2*p,.3,G2,24)
}
function sparks(k){                                                                               // tia dien nho nhay tu loi ra vong
 let r=q=>{let x=S((k*12.9898+q*78.233))*43758.5453;return x-Math.floor(x)}
 if(df?k%5>1:0)return
 for(let i=0;i<(df?1:2);i++){let a=(r(i)*2-1)*2.6,P=(d,e)=>{let q=a+e;return [KX+d*C(q)*SIDE[0]+6*Q,KY+d*C(q)*SIDE[1]+6*Q,KZ+d*S(q)]},p=P(6,0)
  for(let j=1;j<5;j++){let n=P(6+j*5.6,(r(i*9+j)-.5)*.5);rod(p,n,.42,j>2?G2:G0,4);p=n}}
}
function lamps(k,L){                                                                              // den tren vong ngoai, chay duoi nhau
 let n=cross(SIDE,UP)
 for(let i=0;i<8;i++)for(let j=0;j<3;j++){                                                         // ranh sang giua hai tam ga
  let a=i*PI/4+.24+j*.105,b=a+.085;if(broken(Math.floor(a*48/TAU))||broken(Math.floor(b*48/TAU)))continue
  let q=((i*3+j)/24-k/L*2+4)%1,P=(t,r)=>[0,1,2].map(w=>[KX,KY,KZ][w]+r*(C(t)*SIDE[w]+S(t)*UP[w])+3.35*n[w]*(dot(n,W0)>0?1:-1))
  face(df?G5:q<.12?G0:q<.25?G1:q<.45?G2:G3,P(a,RO-1.8),P(b,RO-1.8),P(b,RO-4.6),P(a,RO-4.6))
 }
 for(let i=0;i<3;i++){let on=!df&&((k*3/L*2-i)%3+3)%3<1;cyl(21+i*13,40,24.8,2.4,2,df?G5:on?G0:G3,10)}
}
function scaffold(cut){
 let top=min(cut+8,98),P=[[-58,-58],[58,-58],[58,58],[-58,58]]
 for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=4,t=min(top,44)
  for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n;rod([X,Y,2],[X,Y,t],.8,182,5);for(let z=13;z<t;z+=12){rod([X,Y,z],[X2,Y2,z],.6,183,4);if((e+i)%2)rod([X,Y,z-11],[X2,Y2,z],.45,184,4)}}}
 if(cut>36)for(let s of [-1,1])for(let e of [-1,1]){let f=z=>[KX+s*44*SIDE[0]+e*7*Q,KY+s*44*SIDE[1]+e*7*Q,z];rod(f(4),f(top),.8,182,5);for(let z=30;z<top;z+=12)rod(f(z),[KX+s*44*SIDE[0]-e*7*Q,KY+s*44*SIDE[1]-e*7*Q,z+9],.5,183,4)}
}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=24
 grp(0);base();grp(1);hangar();grp(2);tower();grp(3);tanks();podium();coils();grp(4);outer()
 if(s.phase<1?s.phase>.88:s.step>=0){grp(5);gyro(k,L);core(k,L);lamps(k,L);grp(6);sparks(k)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
