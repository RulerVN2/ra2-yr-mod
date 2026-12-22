// Orbital Uplink ban 2 (2x2 o): mot phao dai be tong, chao lon moc tren be xoay la dang chinh,
// thap phat vat canh lien than, buong dieu khien tron o goc truoc chieu dia cau.
const U=require('./uplink'),{face,loft,tile,box,bevel,circ,cyl,ring,rod,pipe,fan,concrete,TAU}=U.kit,m=require('./mat')
const {CL,CM,CD,SL,SM,SD,INK,AMB,CYA,CYD,SEA,SEB,HAZ,BONE,T1,T2}=m,{PI,sin:S,cos:C,max,min}=Math
let df=false
const HX=-3,HY=-3,A0=34,A1=29.5,Z0=2.8,Z1=17,wall=z=>HY+A0-(A0-A1)*(z-Z0)/(Z1-Z0)
function base(){
 concrete([[41,33],[34,41],[14,41],[9,39],[-6,39],[-12,41],[-31,41],[-40,33],[-41,-28],[-30,-40],[28,-41],[39,-33],[39,-12],[41,-6],[41,14],[39,19]],2.6,
  [[[41,8],[36,10],[37,20]],[[6,39],[4,34]],[[-30,41],[-34,34],[-40,30]]])
}
function hull(){
 m.hull(HX,HY,Z0,Z1,A0,A0,A1,A1,12)
 m.rivets('y',-24,-20,wall(4)+2.2,4.4);m.rivets('x',-24,6,wall(4)+2.2,4.4)
 for(let x of [-29,6.5])m.buttress('y',x,wall(Z0),wall(Z1),Z0,14.6)
 for(let y of [-24,-10,4])m.buttress('x',y,wall(Z0),wall(Z1),Z0,14.6)
 for(let y of [-17,-3])m.louver('x',y,wall,7.6,13.6,7.6)
 for(let [a,b] of [[-21,-13],[-7,1]])face(T1,[HX+A1+2.95,a,14.5],[HX+A1+2.95,b,14.5],[HX+A1+2.95,b,16.4],[HX+A1+2.95,a,16.4])
 m.portal(-11,30.4,35,6.6,13,40.4,df?INK:AMB)
 // may lam mat va ong tren noc sau
 box(-22,-24,18.2,11,9,5,SD,1);box(-22,-24,23.2,12,10,1,CL,1);fan(-22,-24,24,3.4)
 for(let i=0;i<3;i++)box(-29+0*i,-10+i*4,18.2,4,2.6,3.4,i%2?SM:SD,.4)
 pipe([[-22,-14,19.5],[-22,-6,19.5],[-16,-2,19.5]],1.2,SL)
}
const TX=-23,TY=17                                    // thap phat: tru vat bon canh moc tu goc trai than nha
function tower(){
 const L=[[17,11.5,4],[24,10,3.4],[27,8.6,3],[52,5.4,1.8],[56,5.4,1.8]]
 for(let i=1;i<L.length;i++)loft(tile(TX,TY,L[i-1][0],L[i-1][1],L[i-1][1],L[i-1][2]),tile(TX,TY,L[i][0],L[i][1],L[i][1],L[i][2]),i===1?CL:i===3?CM:CL,CL)
 box(TX,TY,24.5,18.6,18.6,1.8,SD,3)
 for(let [u,v,ax] of [[0,1,0],[1,0,1]]){              // ranh sang doc hai mat nhin thay
  let P=(o,z,k)=>{let r=8.6-(z-27)*.128+k;return ax?[TX+r,TY+o,z]:[TX+o,TY+r,z]}
  face(INK,P(-2.6,29,.25),P(2.6,29,.25),P(1.9,50,.25),P(-1.9,50,.25))
  for(let z=30;z<49;z+=4)face(df?(z%3?INK:CYD):SEB,P(-1.5,z,.6),P(1.5,z,.6),P(1.4,z+2,.6),P(-1.4,z+2,.6))
 }
 for(let [a,b] of [[1,1],[1,-1],[-1,1]])rod([TX+a*8.6,TY+b*8.6,26],[TX+a*4.8,TY+b*4.8,53],1.1,BONE,6)
 cyl(TX,TY,56,8.6,1.6,SD,20,CM);cyl(TX,TY,57.6,8.6,3.4,CL,20,BONE);cyl(TX,TY,58.4,8.9,1.7,T1,20,T1);cyl(TX,TY,61,6.6,2.4,SM,16,CL,4.4)
 if(df)rod([TX,TY,63],[TX+4,TY-2,71],.8,SD);else rod([TX,TY,63],[TX,TY,80],.8,SL)
 for(let [z,r] of df?[[65,3.4]]:[[67,3.8],[72,2.8]])ring(TX,TY,z,r,r-1.2,1,BONE,BONE,SD,16)
 rod([TX+5,TY-3,61],[TX+5,TY-3,df?64:70],.5,INK,5)
}
const GX=20,GY=20                                     // buong dieu khien tron, goc truoc
function pod(){
 cyl(GX,GY,2.8,17.4,3.4,CD,36,CM,17);cyl(GX,GY,6.2,15.6,8.6,CM,36,CL,14.4)
 for(let i=0;i<9;i++){let a=-.62+i*.355,x=GX+15.8*C(a),y=GY+15.8*S(a);box(x,y,6,1.6,2,8.8,CL,0,a)}
 for(let i=0;i<8;i++){let a=-.62+(i+.5)*.355,f=(t,z,r=15.7)=>[GX+(r-(z-6)*.13)*C(t),GY+(r-(z-6)*.13)*S(t),z]
  face(INK,f(a-.13,8),f(a+.13,8),f(a+.13,13.4),f(a-.13,13.4));face(df?(i%3?INK:CYD):i%3===1?CYA:CYD,f(a-.1,9,15.95),f(a+.1,9,15.95),f(a+.1,12.6,15.95),f(a-.1,12.6,15.95))}
 cyl(GX,GY,14.8,17,2.6,CL,36,CL);cyl(GX,GY,17.4,17,1.2,BONE,36,CM,15.6)
 for(let i=0;i<5;i++){let a=-.3+i*.54,f=(t,z)=>[GX+17.15*C(t),GY+17.15*S(t),z];if(i%2===0)face(T1,f(a-.15,15.2),f(a+.15,15.2),f(a+.15,17),f(a-.15,17))}
 ring(GX,GY,18.6,12.4,9.4,1.5,SM,SL,INK,32);cyl(GX,GY,18.6,9.4,.3,INK,28);ring(GX,GY,18.8,8,6,.8,df?SD:CYA,df?SD:CYA,INK,24);cyl(GX,GY,18.8,3.4,1.2,df?SD:SEB,16)
 for(let i=0;i<4;i++){let a=i*PI/2+.3;rod([GX+11*C(a),GY+11*S(a),19.8],[GX+9.4*C(a),GY+9.4*S(a),24],1.1,SL,6)}
}
const DX=5,DY=-9                                      // be chao
function mount(){
 cyl(DX,DY,18,20.6,2.4,CD,40,CM);cyl(DX,DY,20.4,19,7.4,CM,40,CL,16.6)
 for(let i=0;i<20;i++){let a=i*TAU/20;box(DX+18.2*C(a),DY+18.2*S(a),20.8,2.4,1.7,5.6,i%3===1?T1:SD,0,a)}
 cyl(DX,DY,27.8,17.6,1.6,CL,40,BONE,16.8);cyl(DX,DY,29.4,14.6,.4,INK,36);cyl(DX,DY,29.6,12.6,3,SM,30,SL,11)
}
function dish(k){
 let az=PI/4+(df?.42:.42*S(TAU*k/24)),el=df?.5:.98,c=[DX,DY,54],ax=[C(az)*C(el),S(az)*C(el),S(el)],u=[-S(az),C(az),0],v=[ax[1]*u[2]-ax[2]*u[1],ax[2]*u[0]-ax[0]*u[2],ax[0]*u[1]-ax[1]*u[0]],r0=28
 let P=(r,t,o=0)=>c.map((a,i)=>a+r*(C(t)*u[i]+S(t)*v[i])+ax[i]*(.0165*r*r+o-7)),A=(s,t,q)=>[DX+u[0]*s+C(az)*q,DY+u[1]*s+S(az)*q,t]
 // hai cang do day, ban le lon
 for(let s of [-1,1]){
  let q=(z,w,d,o)=>[A(s*o+w,z,d),A(s*o-w,z,d),A(s*o-w,z,-d),A(s*o+w,z,-d)]
  loft(q(32,2.6,7,11),q(42,2.4,5.4,12.6),SL,SL);loft(q(42,2.4,5.4,12.6),q(53,2,3.4,13),CL,CL)
  rod(A(s*10,50.4,0),A(s*16,50.4,0),4,SD,14);rod(A(s*16,50.4,0),A(s*16.6,50.4,0),2.4,T1,12)
 }
 rod(A(0,31,0),c.map((a,i)=>a-ax[i]*7),5,SD,12)
 let N=48,rr=[.5,4,8,12,16,20,25.4,r0]
 const lit=(i,a)=>{let r=(rr[i]+rr[i+1])/2,g=.033*r,n=[0,1,2].map(q=>ax[q]-g*(C(a)*u[q]+S(a)*v[q])),h=1/Math.hypot(...n);return .6+.72*((n[0]*-.34+n[1]*.55+n[2]*.76)*h-.62)}   // long chao: sang o mep don nang, toi o mep khuat
 for(let i=0;i<7;i++)for(let j=0;j<N;j++){
  let a=j*TAU/N,b=(j+1)*TAU/N,hole=df&&(j*7+i*5)%31<2&&i>1
  face(hole?INK:i===6?(j%16<8?T1:BONE):i===0?SD:m.gray(lit(i,(a+b)/2)-(j%8===0&&i>1?.13:0)-(i===4?.05:0)),P(rr[i],a),P(rr[i],b),P(rr[i+1],b),P(rr[i+1],a))
  face(j%3?SD:SM,P(rr[i],a,-2.2),P(rr[i],b,-2.2),P(rr[i+1],b,-2.2),P(rr[i+1],a,-2.2))
  if(i===6)face(CL,P(r0,a),P(r0,b),P(r0,b,-2.2),P(r0,a,-2.2))
 }
 let tip=c.map((a,i)=>a+ax[i]*17)
 for(let j=0;j<3;j++)rod(P(23,j*TAU/3+PI/2),tip,.85,BONE,6)
 rod(tip.map((a,i)=>a+ax[i]*2),tip.map((a,i)=>a-ax[i]*3.4),3.4,CL,12);rod(tip.map((a,i)=>a-ax[i]*3.4),tip.map((a,i)=>a-ax[i]*6.4),2.6,df?SD:CYA,10)
}
function globe(k){                                    // dia cau ba chieu: dau an cua cong trinh
 if(df)return
 let c=[GX,GY,32],r=8.8,ph=TAU*k/24,n=26,q=14,at=(la,lo)=>[c[0]+r*C(la)*C(lo),c[1]+r*C(la)*S(lo),c[2]+r*S(la)]
 let land=(la,lo)=>S(2*lo+.6)*C(la*1.7)+.7*S(lo*3-la*2.6+1)+.5*C(la*4+lo)>.72
 for(let i=0;i<q;i++)for(let j=0;j<n;j++){let a=-PI/2+i*PI/q,b=a+PI/q,x=j*TAU/n,y=x+TAU/n;face(land((a+b)/2,(x+y)/2)?CYA:(i===7||j%13===0)?SEB:SEA,at(a,x+ph),at(a,y+ph),at(b,y+ph),at(b,x+ph))}
 let o=t=>[c[0]+13*C(t),c[1]+13*S(t),c[2]+5*C(t)]
 for(let i=0;i<30;i++)if(i%3)rod(o(i*TAU/30),o((i+1)*TAU/30),.4,SEB,4)
 let s=o(-ph);box(s[0],s[1],s[2]-1,2.6,2.6,2.4,BONE)
}
function pulse(k){
 if(df)return
 let z=30+(k%12)/12*18,P=(o,z,ax)=>{let r=9.4-(z-27)*.128;return ax?[TX+r,TY+o,z]:[TX+o,TY+r,z]}
 for(let ax of [0,1])face(CYA,P(-1.7,z,ax),P(1.7,z,ax),P(1.6,z+3.4,ax),P(-1.6,z+3.4,ax))
 if(k%12<6)cyl(TX,TY,80,1.5,2.2,200,8)
}
function scaffold(cut){
 let top=min(cut+8,58),P=[[-39,-39],[39,-39],[39,39],[-39,39]]
 for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=3
  for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n;rod([X,Y,2],[X,Y,top],.7,182,5);for(let z=12;z<top;z+=11){rod([X,Y,z],[X2,Y2,z],.55,183,4);if((e+i)%2)rod([X,Y,z-10],[X2,Y2,z],.4,184,4)}}}
}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),live=s.phase<1||s.step>=0
 grp(0);base();grp(1);hull();grp(2);tower();grp(3);pod();grp(4);mount()
 if(live){grp(5);dish(k);if(s.phase>=.9){grp(6);globe(k);if(s.step>=0){grp(7);pulse(k)}}}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
