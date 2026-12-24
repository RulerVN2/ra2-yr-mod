// Cryo Nexus Spire cua Pacific Coalition (3x3 o, ID PACRYO), cong trinh cap 4 doi xung voi Laser Tech Center va Chrono Warshop.
// Theo mau cua chu mod: thap ba tang mai cong kieu Nhat o phia sau, cot cryo phat sang quan ong xoan o truoc, ba binh cau, hai chao tren dinh.
// Rut gon cho kich co trong game: hai canh thap om lay cot, mai it lop nhung day, chao to hon, bo cac ong va cot an-ten nho.
const U=require('./uplink'),{face,loft,tile,box,circ,cyl,ring,rod,pipe,fan,concrete,TAU}=U.kit,m=require('./mat')
const {CL,CM,CD,SL,SM,SD,INK,AMB,CYA,CYD,HAZ,BONE,RED,T1}=m,{PI,sin:S,cos:C,max,min,abs}=Math
const G0=228,G1=229,G2=230,G3=231,G4=232,G5=233,SLA=235,SLB=236,SLC=237                              // xanh bang phat sang, ba bac ngoi da xanh xam (234 la mau rieng cua nha.py)
;[[244,252,255],[190,240,255],[116,212,250],[60,160,226],[34,100,170],[16,46,84],[0,0,0],[104,118,136],[74,86,103],[50,58,72]].forEach((c,i)=>U.pal[G0+i]=c)
let df=false
const K=5                                                                                             // tam cot cryo (x=y=K)
function base(){
 concrete([[62,30],[60,52],[52,60],[30,62],[-14,61],[-44,60],[-60,46],[-62,16],[-60,-14],[-60,-44],[-44,-60],[-14,-61],[18,-60],[46,-60],[61,-44],[60,-12],[62,4]],2.6,
  [[[62,4],[56,8],[53,14]],[[-14,61],[-18,56]],[[-60,-14],[-54,-18]]])
 for(let i=0;i<8;i++){box(6+i*4.4,58,2.7,3.4,1.6,.2,i%2?INK:HAZ);box(58,6+i*4.4,2.7,1.6,3.4,.2,i%2?INK:HAZ)}
}
// mai cong: vien hat, goc hat len; a,b nua be rong o hat, lui: do thu vao o dinh
function eave(x,y,z,a,b,h,lui,up=2.6){
 const P=(a,b,z,u)=>[[a,b,z+u],[0,b,z],[-a,b,z+u],[-a,0,z],[-a,-b,z+u],[0,-b,z],[a,-b,z+u],[a,0,z]].map(p=>[x+p[0],y+p[1],p[2]])
 loft(P(a,b,z-1.6,up),P(a,b,z,up),SD,SD);loft(P(a+.3,b+.3,z,up),P(a,b,z+1.9,up),T1,T1)               // vien mai mau phe
 loft(P(a-.8,b-.8,z+1.9,up),P(a-lui*.62,b-lui*.62,z+1.9+h*.52,up*.35),SLB,SLB);loft(P(a-lui*.62,b-lui*.62,z+1.9+h*.52,up*.35),P(a-lui,b-lui,z+1.9+h,0),SLA,SLA)
 for(let [i,j] of [[1,1],[-1,1],[1,-1]])rod([x+i*(a-.6),y+j*(b-.6),z+2.6+up],[x+i*(a-lui),y+j*(b-lui),z+2.4+h],.9,BONE,5)    // song mai
}
const wall=(at,s)=>z=>at
function podium(){
 m.hull(-7,-7,2.6,19,43,43,38,38,15,CM,SD)
 // hai canh truoc: cua chong no o canh trai man hinh, nha may lanh o canh phai
 m.hull(-13,39,2.6,20,18,13,15.6,11,5,CL,SM);m.portal(-13,50.4,54.6,8.6,13.6,60.6,df?INK:AMB)
 for(let s of [-1,1])m.buttress('y',-13+s*15.6,53,51,2.6,18,1.7,2.4)
 box(-19,37,21.2,8,12,2.4,SM,1,0,SD);box(-7,37,21.2,8,12,2.4,SM,1,0,SD);for(let i=0;i<4;i++){box(-19,33+i*2.8,23.6,6.4,1.1,.5,INK);box(-7,33+i*2.8,23.6,6.4,1.1,.5,INK)}
 m.hull(39,-13,2.6,20,13,18,11,15.6,5,CL,SM);const wx=z=>39+13.6-2*(z-2.6)/17.4
 m.windows('x',-28,2,wx,12,16.4,5,i=>df&&i%2?INK:i===1||i===3?CYA:CYD);m.louver('x',-22,wx,4.6,10,8);m.louver('x',-4,wx,4.6,10,8);for(let s of [-1,0,1])m.buttress('x',-13+s*15.6,53,51,2.6,18,1.7,2.2)
 fan(38,-13,21,8.6)
 // mai vat tam giac tren be, om chan thap
 const o=(z,r)=>tile(-3,-3,z,r,r,14);loft(o(19.6,37),o(21,37),T1,T1);loft(o(21,36.6),o(27.6,29),SLB,SLA)
 for(let i=0;i<4;i++){let u=-14+i*9.4,f=(d,z)=>[u,-3+36.6-7.6*(z-21)/6.6+.3,z];rod(f(0,21.4),f(0,27.4),.5,SLC,4);let g=z=>[-3+36.6-7.6*(z-21)/6.6+.3,u,z];rod(g(21.4),g(27.4),.5,SLC,4)}
}
// Thap: khoi goc sau va hai canh om lay cot. Ba tang, tang tren nho dan
const TW=[[27,15,0],[48,14,1.8],[68,14,3.6]]
function pagoda(){
 for(let i=0;i<(df?3:3);i++){let [z,h,t]=TW[i]
  for(let [x,y,a,b] of [[-28+t*.6,-9,13-t*.5,30-t],[-9,-28+t*.6,30-t,13-t*.5]]){
   box(x,y,z,2*a,2*b,h,i%2?CM:CL,3)
   box(x,y,z,2*a+1.2,2*b+1.2,2,SD,3)
  }
  // cua so xanh o dau hai canh va mat ngoai
  let y1=-9+30-t,x0=-28+t*.6,a=13-t*.5
  for(let q of [0,1]){let P=(u,o,v)=>q?[y1+o,x0+u,v]:[x0+u,y1+o,v];face(INK,P(-a+3.4,.7,z+4),P(a-3.4,.7,z+4),P(a-3.4,.7,z+h-2),P(-a+3.4,.7,z+h-2))
   for(let k=0;k<3;k++){let w=(2*a-8)/3,u=-a+4+k*w;face(df&&k===1?INK:k===i%3?CYA:G4,P(u+.5,1,z+4.8),P(u+w-.5,1,z+4.8),P(u+w-.5,1,z+h-2.8),P(u+.5,1,z+h-2.8))}}
  if(df&&i===2)continue
  eave(-28+t*.6,-9,z+h,18.6-t*.5,35.6-t,6.4,7);eave(-9,-28+t*.6,z+h,35.6-t,18.6-t*.5,6.4,7)
 }
 if(!df){box(-21,-21,88,20,20,5,SM,3,0,SD);for(let [x,y,h] of [[-34,12,17],[12,-34,17]]){rod([x,y,88],[x,y,88+h],.8,SD,6);rod([x-2.4,y+2.4,96],[x+2.4,y-2.4,96],.6,SL,4);rod([x-1.8,y+1.8,100],[x+1.8,y-1.8,100],.6,SL,4)}}
 else for(let i=0;i<5;i++)rod([-30+i*9,-18-i*2,80],[-28+i*9,-20-i*2,88+i%2*5],.9,INK,4)
}
// Cot cryo
const Z0=36,Z1=82,R=11.4
function column(){
 cyl(K,K,26,21,4,SD,36,CM);ring(K,K,30,20.6,12,3,CL,BONE,INK,36);cyl(K,K,30,15,6,SM,32,SD,13.6)
 cyl(K,K,Z1,13.6,3,SD,32,SM,17.4);cyl(K,K,Z1+3,17.6,3.4,T1,36,T1);cyl(K,K,Z1+6.4,17.6,6,CL,36,BONE,16.8);cyl(K,K,Z1+12.4,16.4,4.4,CM,32,SD,10.6)
 for(let i=0;i<12;i++){let a=i*TAU/12+.13;box(K+17.4*C(a),K+17.4*S(a),Z1+7.4,1,4.6,3.4,df&&i%2?INK:CYD,0,a)}
 for(let i=0;i<4;i++){let a=i*PI/2+PI/4+(i%2?0:0);if(abs(a-PI/4)<.1)continue;rod([K+14.6*C(a),K+14.6*S(a),34],[K+14.6*C(a),K+14.6*S(a),Z1+1],1.6,SL,8)}     // ba tru do, chua mat truoc trong
}
function coil(){                                                                                     // ong lanh quan xoan 1,75 vong
 let n=54,pt=t=>{let a=PI*.95-t*TAU*1.75;return [K+18.4*C(a),K+18.4*S(a),39+38*t]}
 for(let i=0;i<n;i++){let t=i/n;if(df&&t>.52&&t<.66)continue;rod(pt(t),pt((i+1.15)/n),i%9===4?3.9:3.1,i%9===4?T1:i%9===3||i%9===5?SD:BONE,10)}
 let a=pt(0),b=pt(1);rod([a[0]*1.02,a[1]*1.02,27],a,3,SL,10);rod(b,[K+13*C(PI*.95-TAU*1.75),K+13*S(PI*.95-TAU*1.75),83],3,SL,10)
}
function glow(k,L){                                                                                   // cot sang: van sang chay len, cung mau nam ngang
 let n=40,m_=34;for(let j=0;j<m_;j++){let z=Z0+(Z1-Z0)*j/m_,z2=Z0+(Z1-Z0)*(j+1)/m_;for(let i=0;i<n;i++){let a=i*TAU/n,b=(i+1)*TAU/n,P=(q,v)=>[K+R*C(q),K+R*S(q),v]
  let mid=(a+b)/2,front=C(mid-PI/4),w=S(TAU*(j/m_*1.5-k/L)+2*mid),v=front*1.5+.75*w+.3*S(TAU*(j/m_*3-2*k/L)-mid);face(df?(v>1.5?G3:v>.4?G4:G5):v>1.75?G0:v>1.05?G1:v>.2?G2:G3,P(a,z),P(b,z),P(b,z2),P(a,z2))}}
}
function dish(x,y,z,ang,el,r,o){                                                                      // chao long bang phat sang
 let d=[C(ang)*C(el),S(ang)*C(el),S(el)],u=[-S(ang),C(ang),0],v=[-C(ang)*S(el),-S(ang)*S(el),C(el)],P=(q,a,h)=>[0,1,2].map(i=>[x,y,z][i]+d[i]*h+u[i]*q*C(a)+v[i]*q*S(a)),n=20
 const cap=q=>q*q/r*.42
 for(let i=0;i<n;i++){let a=i*TAU/n,b=(i+1)*TAU/n,q=[0,.34,.72,1].map(t=>t*r)
  for(let j=0;j<3;j++){face(o?SD:j===0?G2:j===1?(i%4?G3:G4):(i%4?CL:SM),P(q[j],a,cap(q[j])),P(q[j],b,cap(q[j])),P(q[j+1],b,cap(q[j+1])),P(q[j+1],a,cap(q[j+1])));face(j===2?CL:SM,P(q[j],a,cap(q[j])-1.4),P(q[j],b,cap(q[j])-1.4),P(q[j+1],b,cap(q[j+1])-1.4),P(q[j+1],a,cap(q[j+1])-1.4))}
  face(BONE,P(r,a,cap(r)-1.4),P(r,b,cap(r)-1.4),P(r+.9,b,cap(r)+.3),P(r+.9,a,cap(r)+.3))}
 rod(P(0,0,0),P(0,0,r*.95),.8,SL,6);let e=P(0,0,r*.95),f=P(0,0,r*1.15);rod(e,f,1.3,o?SD:G1,8);rod(P(0,0,-1),P(0,0,-6),2.6,SM,8)
}
function top(k,L){
 let q=.32*S(k/L*TAU),z=Z1+16.4;cyl(K,K,z,7.4,3,SD,20,SM);cyl(K,K,z+3,4.6,6,SM,16,SD);rod([K-7,K+7,z+9],[K+7,K-7,z+9],2.2,SD,8)
 dish(K+11,K-10,z+12,-PI*.02+q,.62,12,false);if(!df)dish(K-9,K+10,z+17,PI*.72-q,.42,8.6,false);else rod([K-6,K+6,z+9],[K-12,K+13,z+15],1.4,INK,6)
 for(let i=0;i<6;i++){let a=i*PI/3+.4,on=((k/L*2-i/6)%1+1)%1<.3;cyl(K+13.6*C(a),K+13.6*S(a),Z1+15,1.2,1.4,df?SD:on?RED:SD,8)}
}
// Ba binh cau tren chan
const SP=[[44,44,12.4],[-46,37,10.6],[37,-46,10.6]]
function spheres(){SP.forEach(([x,y,r],i)=>{let zc=6.4+r+2.6,bad=df&&i===1
 for(let j=0;j<6;j++){let a=j*PI/3+.26,p=[x+(r+.6)*C(a),y+(r+.6)*S(a)];rod([...p,2.6],[...p,zc],1.3,SM,6);cyl(...p,2.6,2.2,1.4,SD,8)}
 let n=9,top=bad?6:n;for(let j=0;j<top;j++){let a=-PI/2+j*PI/n,b=a+PI/n,mid=(a+b)/2;loft(circ(x,y,zc+r*S(a),r*C(a)+.02,28),circ(x,y,zc+r*S(b),r*C(b)+.02,28),j===4?T1:mid>.9?BONE:j>4?CL:CM,j===top-1?(bad?INK:BONE):0)}
 ring(x,y,zc-r*.24,r+.5,r-1,1.3,SD,SD,INK,28);ring(x,y,zc+r*.24,r+.5,r-1,1.3,SD,SD,INK,28)
 if(bad)return;cyl(x,y,zc+r-.8,3.4,2.4,SD,14,SM)})
 let q=(x,y,r)=>6.4+2*r+4.4
 pipe([[44,44,q(0,0,12.4)-1],[44,44,q(0,0,12.4)+2.4],[38,38,q(0,0,12.4)+2.4],[30,30,26],[26,26,24]],2.4,SL)
 if(!df)pipe([[-46,37,31],[-46,37,33.4],[-38,30,33.4],[-32,24,30]],2.1,SL);pipe([[37,-46,31],[37,-46,33.4],[30,-38,33.4],[24,-32,30]],2.1,SL)
 for(let [x,y] of [[24,54],[54,24]]){pipe([[x,y,3],[x,y,9],[x===24?20:46,y===24?20:46,10]],2,SL);cyl(x,y,2.6,3,1.6,SD,12)}
}
function lamps(k,L){
 for(let i=0;i<5;i++){let t=(i+.5)/5,on=((k/L*2-i/5)%1+1)%1<.35;for(let [x,y,a] of [[60.6-8*t,52.6+8*t,PI*.75]])box(x,y,.9,2,.9,1.4,df?G5:on?G0:G3,0,a)}
 if(df)return;for(let i=0;i<4;i++){let t=((k/L+i/4)%1),s=i%2?1:-1,x=K+s*(15+5*t),y=K-s*(15+5*t)+4,z=30+13*t,r=1.2+2.2*S(t*PI);cyl(x,y,z,r,r,t<.4?G0:t<.7?G1:G2,8,t<.4?G0:G1,r*.5)}
}
function scaffold(cut){let tp=min(cut+8,58),P=[[-57,-57],[57,-57],[57,57],[-57,57]];for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=4;for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n,t=min(tp,42);rod([X,Y,2],[X,Y,t],.8,182,5);for(let z=13;z<t;z+=12){rod([X,Y,z],[X2,Y2,z],.6,183,4);if(z<24)rod([X,Y,z],[X2,Y2,min(z+12,t)],.45,183,4)}}}}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=24
 grp(0);base();grp(1);podium();spheres();grp(2);pagoda();grp(3);column();coil()
 if(s.phase<1?s.phase>.88:s.step>=0){grp(5);glow(k,L);top(k,L);lamps(k,L)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
