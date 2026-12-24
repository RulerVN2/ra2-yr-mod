// Missile Command cua Pacific Coalition (3x2 o, ID PAMISC): nha chi huy boc giap ben trai voi mang radar phang quay, bon hop phong xien tren mam ben phai,
// hai binh lam lanh dung phia sau cap cryo cho dau dan. Dang va chi tiet tu thiet ke, khong dung hinh cua game goc hay cua mod nao.
const U=require('./uplink'),{face,loft,tile,box,circ,cyl,ring,rod,pipe,fan,concrete,TAU}=U.kit,m=require('./mat')
const {CL,CM,CD,SL,SM,SD,INK,AMB,CYA,CYD,HAZ,BONE,RED,T1,T2}=m,{PI,sin:S,cos:C,max,min,abs}=Math
const G0=228,G1=229,G2=230,G3=231,G4=232,G5=233                                                     // xanh bang phat sang
;[[244,252,255],[190,240,255],[116,212,250],[60,160,226],[34,100,170],[16,46,84]].forEach((c,i)=>U.pal[G0+i]=c)
let df=false
function base(){
 concrete([[61,33],[54,40],[26,41],[22,38],[4,41],[-20,41],[-26,38],[-46,40],[-61,32],[-62,-26],[-52,-40],[50,-41],[61,-32],[60,-8],[62,-2],[62,16],[59,20]],2.6,
  [[[62,8],[54,10],[50,20]],[[-60,10],[-54,22]],[[22,38],[18,33],[20,28]]])
 for(let i=0;i<7;i++)box(59,-24+i*6,2.7,1.4,3.4,.2,i%2?INK:HAZ)
 for(let i=0;i<8;i++)box(8+i*5.6,38.6,2.7,3.2,1.4,.2,i%2?INK:HAZ)
}
// Nha chi huy
const BX=-36,BY=3
function bunker(){
 m.hull(BX,BY,2.6,23,22,32,18,28,7,CM,SD)
 const wy=z=>BY+32.6-4*(z-2.6)/20.4,wx=z=>BX+22.6-4*(z-2.6)/20.4
 for(let x of [BX-17,BX+17])m.buttress('y',x,wy(2.6),wy(23),2.6,20,2.4,4.2)
 m.portal(BX,BY+29.6,BY+33,8.4,14,41,df?INK:AMB)
 for(let y of [BY-22,BY-6,BY+10,BY+25])m.buttress('x',y,wx(2.6),wx(23),2.6,20,2.2,3.2)
 m.louver('x',BY+2,wx,8,17,10);m.windows('x',BY+13,BY+22,wx,10,16,3,i=>df?INK:i===1?CYA:CYD)
 // dai chi huy boc kinh, vat ra ngoai nhu dai chi huy tau chien
 let z=24.4,y0=BY+9;loft(tile(BX,y0,z,14,15,4),tile(BX,y0,z+3,13.4,14.4,4),SD,SD)
 loft(tile(BX,y0,z+3,13,14,4),tile(BX,y0,z+10,15.4,16.4,4.6),INK,INK)
 for(let i=0;i<5;i++){let u=-9.6+i*4,o=v=>2.4*(v-z-3)/7,P=(q,v)=>[BX+q,y0+14.4+o(v),v];face(df&&i%2?INK:i===2||i===3?CYA:CYD,P(u,z+4),P(u+3.2,z+4),P(u+3.2,z+9),P(u,z+9))}
 for(let i=0;i<5;i++){let u=-10.4+i*4.3,o=v=>2.4*(v-z-3)/7,P=(q,v)=>[BX+13.4+o(v),y0+q,v];face(df&&i%2?INK:i===1?CYA:CYD,P(u,z+4),P(u+3.4,z+4),P(u+3.4,z+9),P(u,z+9))}
 loft(tile(BX,y0,z+10,17.4,18.4,5),tile(BX,y0,z+12.6,17.4,18.4,5),T1,T1);loft(tile(BX,y0,z+12.6,17.2,18.2,5),tile(BX,y0,z+14,15.4,16.4,4.4),BONE,CM)
 cyl(BX,y0,z+14,9,2,SD,28,CM);cyl(BX,y0,z+16,6.6,3,SM,24,CL,5.6)
 box(BX+10,y0+10,z+14,6,5,2.4,SM,1,0,SL);box(BX-10,y0+11,z+14,5,6,3,SD,1,0,CM)
 // noc sau: hop bien tan, quat, cot an-ten
 fan(BX-6,BY-17,24.4,7.4);box(BX+9,BY-18,24.4,8,14,5,SM,1,0,SL);for(let k=0;k<5;k++)box(BX+9,BY-23+k*2.6,29.4,6.4,1,.6,SD)
 rod([BX+12,BY-25,29],[BX+12,BY-25,df?40:62],.8,SD,6);if(!df)for(let i=0;i<3;i++)rod([BX+12-3.4+i*.6,BY-25+3.4-i*.6,46+i*5],[BX+12+3.4-i*.6,BY-25-3.4+i*.6,46+i*5],.5,SL,4)
}
// Mang radar phang hai mat, quay cham
function radar(k,L){
 let a=(df?.5:k*TAU/L)+.3,x=BX,y=BY+9,z=43.4,ux=C(a),uy=S(a),vx=-uy,vy=ux,P=(d,s,h)=>[x+ux*d+vx*s,y+uy*d+vy*s,z+h]
 cyl(x,y,z-.4,3.4,3,SD,16,CM);rod(P(0,0,0),P(0,0,7),1.8,SM,8);let h=df?11:17
 loft([P(2.6,-12,3),P(2.6,12,3),P(-2.6,12,3),P(-2.6,-12,3)],[P(1.6,-10.6,3+h),P(1.6,10.6,3+h),P(-1.6,10.6,3+h),P(-1.6,-10.6,3+h)],SM,CL)
 for(let e of [-1,1]){let f=h_=>e*(2.75-1*h_/h);for(let i=0;i<4;i++)for(let j=0;j<3;j++){let s=-10.4+i*5.3,b=1.2+j*5.2;if(b+4.6>h)continue;face(e>0?(i+j)%3?CYD:G5:SD,P(f(b),s,3+b),P(f(b),s+4.6,3+b),P(f(b+4.4),s+4.6,3+b+4.4),P(f(b+4.4),s,3+b+4.4))}}
 if(!df)rod(P(0,-10,3+h+.6),P(0,10,3+h+.6),.9,T1,6)
}
// Mam va gia phong: hai hang ba hop, nghieng 42 do, mieng quay ra phia phai duoi man hinh
const LX=24,LY=6,TH=.74,LEN=48
function at(u,s,h){return [LX+u*C(TH)-h*S(TH),LY+s,24+u*S(TH)+h*C(TH)]}                          // u doc hop, s ngang, h cao vuong goc
const bx=(u0,u1,s0,s1,h0,h1,c,cap=c)=>loft([at(u0,s0,h0),at(u0,s1,h0),at(u0,s1,h1),at(u0,s0,h1)],[at(u1,s0,h0),at(u1,s1,h0),at(u1,s1,h1),at(u1,s0,h1)],c,cap)
function launcher(){
 let n=8,o=(z,r)=>circ(LX,LY,z,r,n,PI/8);loft(o(2.6,35),o(6,34),CD,CM);loft(o(6,32),o(11,29.6),CM,CM);loft(o(11,31.4),o(13,31.4),T1,T1);loft(o(13,31.4),o(14.2,30),BONE,SD)
 for(let i=0;i<28;i++){let a=i*TAU/28;box(LX+26*C(a),LY+26*S(a),14.2,1.7,4,.4,i%2?INK:HAZ,0,a)}
 cyl(LX,LY,14.2,22,2.4,SM,36,SD);ring(LX,LY,16.6,20,16,1.2,CL,BONE,INK,36)
 for(let i=0;i<8;i++){let b=i*PI/4,c=[C(b),S(b)];if(c[0]+c[1]<.2)continue;let q=(z,o_,u)=>[LX+c[0]*((32-2.4*(z-6)/5)*C(PI/8)+o_)-u*c[1],LY+c[1]*((32-2.4*(z-6)/5)*C(PI/8)+o_)+u*c[0],z];face(INK,q(7,.3,-7),q(7,.3,7),q(10.4,.3,6.6),q(10.4,.3,-6.6));for(let j=-2;j<3;j++)face(df?SD:i%2?G2:SM,q(7.5,.6,j*2.6-.9),q(7.5,.6,j*2.6+.9),q(9.9,.6,j*2.6+.9),q(9.9,.6,j*2.6-.9))}
 // hai ma do va hai xy lanh nang
 for(let s of [-1,1]){let y=LY+s*17.6;loft([[LX-15,y-2,16.6],[LX+9,y-2,16.6],[LX+9,y+2,16.6],[LX-15,y+2,16.6]],[[LX-8,y-1.8,33],[LX+1,y-1.8,33],[LX+1,y+1.8,33],[LX-8,y+1.8,33]],SM,CL);cyl(LX-3.4,y+s*.4,27.6,2.6,.6,BONE,12);rod([LX-3.4,y-3,27.8],[LX-3.4,y+3,27.8],2.4,SD,10)
  rod([LX+15,LY+s*9,18],at(9,s*9,-3),2,SD,8);rod([LX+11,LY+s*9,21.6],at(9,s*9,-3),1.3,BONE,8)}
 // khung va hop phong
 bx(-22,LEN-23,-15,15,-3,-1,SD);let lost=df?[4,5]:[]
 for(let r=0;r<2;r++)for(let c=0;c<3;c++){let i=r*3+c;if(lost.includes(i))continue;let s=-14.4+c*9.8,h=-.6+r*10,u0=-21,u1=LEN-21-(i===2&&df?9:0)
  bx(u0,u1,s,s+9.2,h,h+9.2,c===1?CM:CL,SD);for(let u of [-14,-2,10,22])if(u+2<u1)bx(u,u+1.8,s-.3,s+9.5,h-.3,h+9.5,u===22?T1:SM);bx(u1-1.4,u1+.1,s-.4,s+9.6,h-.4,h+9.6,SD,INK)
  if(r){for(let u of [-8,4,16])face(SD,at(u,s+2,h+9.6),at(u+4,s+2,h+9.6),at(u+4,s+7,h+9.6),at(u,s+7,h+9.6))}
  let cr=c===2;let p=at(u1+.2,s+4.6,h+4.6),q=at(u1+5.2,s+4.6,h+4.6),e=at(u1+7.8,s+4.6,h+4.6);rod(p,q,3.4,cr?(df?SD:G2):BONE,12);rod(q,e,2.1,cr?(df?INK:G1):RED,10)}      // mui ten lua: do la thuong, xanh bang la cryo
 bx(-23,-20.6,-15.4,15.4,-2,20.4,SD);for(let c=0;c<3;c++)bx(-25,-23,-12.6+c*9.8,-7.6+c*9.8,2,16,SM)
}
// Hai binh lam lanh phia sau
const SI=[[8,-31,51],[33,-31,44]]
function tanks(){SI.forEach(([x,y,h],i)=>{let r=10.4;if(df&&i)h=30
 cyl(x,y,2.6,r+2,3,CD,28,CM);cyl(x,y,5.6,r,h-9,SL,32,SL);for(let z of [12,h-14])if(z<h-4)ring(x,y,z,r+.7,r-1,2.4,SD,CL,INK,32);if(!(df&&i)){ring(x,y,h-8,r+.6,r-1,4,T1,T1,INK,32)
  for(let k=0;k<5;k++){let a=k*PI/10,b=(k+1)*PI/10;loft(circ(x,y,h-3.4+7*S(a),r*C(a)+.01,28),circ(x,y,h-3.4+7*S(b),r*C(b)+.01,28),k<2?BONE:CL)}cyl(x,y,h+3.4,2.6,3,SD,12,SM)}else for(let a of [0,1.4,3,4.4])rod([x+9*C(a),y+9*S(a),h-4],[x+10*C(a),y+10*S(a),h+4+a],.8,INK,4)
 for(let a of [.35,1.2]){let X=x+(r+.4)*C(a),Y=y+(r+.4)*S(a);face(df?SD:G2,[X-1*S(a),Y+1*C(a),16],[X+1*S(a),Y-1*C(a),16],[X+1*S(a),Y-1*C(a),h-17],[X-1*S(a),Y+1*C(a),h-17])}})
 pipe([[8,-21,12],[8,-16,12],[14,-12,10]],2,SL);pipe([[33,-21,10],[33,-18,9]],2,SL);pipe([[8,-31,52],[20,-31,56],[33,-31,46]].slice(0,df?2:3),1.5,SM);pipe([[-2,-31,20],[-12,-26,20],[-16,-22,20]],1.8,SM)
 box(52,-30,2.6,12,16,4,CD,1.6,0,CM);box(52,-30,6.6,9,12,9,SM,1,0,SL);for(let k=0;k<4;k++)box(56.7,-34.4+k*2.9,8,1,1.6,6,SD);for(let k=0;k<2;k++)cyl(50,-33+k*6,15.6,1.8,3,BONE,10)}
function mist(k,L){                                                                                  // hoi lanh nho o van binh va den bao
 SI.forEach(([x,y,h],i)=>{if(df&&i)return;let on=(k+i*12)%L<8;cyl(x,y,h+6.4,1.5,2,on&&!df?RED:SD,8)})
 if(df)return;for(let i=0;i<3;i++){let t=((k/L+i/3)%1),x=14+i*1.5+6*t,y=-17+4*t,z=12+13*t,r=1.4+2.6*S(t*PI);cyl(x,y,z,r,r,t<.4?G0:t<.7?G1:G2,8,t<.4?G0:G1,r*.5)}
 for(let i=0;i<8;i++){let a=i*PI/4+PI/8,on=((k/L*2-i/8)%1+1)%1<.25;cyl(LX+30*C(a),LY+30*S(a),14.2,1.2,1.6,on?G0:G4,8)}
}
function scaffold(cut){let top=min(cut+8,60),P=[[-57,-37],[57,-37],[57,37],[-57,37]];for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=4;for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n,t=min(top,40);rod([X,Y,2],[X,Y,t],.8,182,5);for(let z=13;z<t;z+=12){rod([X,Y,z],[X2,Y2,z],.6,183,4);if((e+i)%2)rod([X,Y,z-11],[X2,Y2,z],.45,184,4)}}}}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=24
 grp(0);base();grp(1);bunker();grp(2);tanks();grp(3);launcher()
 if(s.phase<1?s.phase>.88:s.step>=0){grp(5);radar(k,L);mist(k,L)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
