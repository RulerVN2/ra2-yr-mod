// Allied Patriot Missile (1x1 o): vanh thep tron co 8 ngoam, vom giap bac chia khe, gieng ham o giua; thap xoay rieng gom hai cum 4 ong phong
// va radar nho tren dinh. Dang theo mau "Patriot Mk.II" cua nguoi dung, dung lai theo vat lieu chung cua nha Dong Minh (mat.js).
// Dung: node tools/orbital_uplink/build.js <thu muc> patriot, roi loc ca ba file bang tools/vanilla_grade.py
const U=require('./uplink'),A=require('./mat'),{face,loft,cyl,ring,rod,box,tile,circ,TAU}=U.kit
const {CL,CM,CD,SM,SD,INK,BONE,CYA,CYD,HAZ,RED,T1,T2}=A,{PI,sin:S,cos:C}=Math
const LT=225,MD=226;U.pal[LT]=[178,181,184];U.pal[MD]=[150,154,158];const PB=227,PF=228;U.pal[PB]=[204,207,206];U.pal[PF]=[112,116,120]
let df=false
const HX=12.6                                                                               // cao do san xoay
function base(){
 cyl(0,0,0,25.6,2.2,SD,40,CD,25);cyl(0,0,2.2,23.8,1.2,INK,40,SD)
 cyl(0,0,3.2,22.4,2.4,T1,40,SD,21.8)                                                          // vanh mau phe
 for(let i=0;i<8;i++){let a=(i+.5)*PI/4,t=(d,b,h)=>tile(d*C(a),d*S(a),h,b,3.1,.7,a);if(df&&i===1)continue
  loft(t(22.6,3.6,1.4),t(21.6,2.9,6.6),CM,CL);loft(t(25,1.6,.4),t(24.6,1.3,3.4),SD,CM);let p=[24.8*C(a),24.8*S(a)];rod([...p,3.2],[...p,4.2],.7,BONE,6)}    // ngoam giu
 let R=[[5.2,20.4],[8,19.4],[10.6,17],[12.2,14]];for(let k=1;k<R.length;k++)for(let i=0;i<16;i++){                  // vom giap 16 tam
  let a=i*TAU/16,b=a+TAU/16,[z0,r0]=R[k-1],[z1,r1]=R[k],P=(r,t,z)=>[r*C(t),r*S(t),z],c=k===1?(i%2?MD:LT):k===2?LT:CL
  if(df&&(i===2||i===3)&&k<3)c=SD;face(c,P(r0,a,z0),P(r0,b,z0),P(r1,b,z1),P(r1,a,z1));if(k===1&&i%2)face(INK,P(r0+.1,a+.1,z0+.7),P(r0+.1,b-.1,z0+.7),P(r1+.25,b-.1,z1-.5),P(r1+.25,a+.1,z1-.5))}
 for(let i=0;i<8;i++){let a=i*PI/4,q=[[5.2,20.7],[8,19.7],[10.6,17.3],[12.4,14.2]].map(([z,r])=>[r*C(a),r*S(a),z]);for(let k=1;k<4;k++)rod(q[k-1],q[k],.55,SD,4)}
 ring(0,0,11.6,14.4,10.8,.9,BONE,CL,INK,36);cyl(0,0,11.4,10.8,.4,INK,30,SD);for(let i=0;i<12;i++){let a=i*TAU/12;box(12.6*C(a),12.6*S(a),12.3,1.3,1.5,.4,i%2?CL:INK,0,a)}
}
const TK=1.2                                                                               // cum phong to hon 20%, dang thap xuong de nhin ro tu moi huong
// Thap xoay: truc phong theo +f, ngang r; h huong quay, dz do ha xuong gieng khi dang xay
function turret(h,dz=0){
 let f=[C(h),S(h)],r=[-S(h),C(h)],P=(x,y,z)=>[TK*(x*f[0]+y*r[0]),TK*(x*f[1]+y*r[1]),HX+TK*z+dz]
 let B=(x,y,z,a,b,t,c,cap=c,sh=0)=>{let q=(z,e)=>[[x-a/2+e,y-b/2+e*.5],[x+a/2-e,y-b/2+e*.5],[x+a/2-e,y+b/2-e*.5],[x-a/2+e,y+b/2-e*.5]].map(([u,v])=>P(u,v,z));loft(q(z,0),q(z+t,sh),c,cap)}
 cyl(0,0,HX+dz,11.4,1.8,SD,24,CL,10.8);B(-1,0,1.4,10,6.4,8.6,CM,CL,1);for(let s of [-1,1])B(-1,s*4,1.4,8,1.8,10,CM,CL,1.8)
 let el=.36,ce=C(el),se=S(el),G=(d,y,v)=>P(-1+d*ce-v*se,y,10.6+d*se+v*ce)
 let bx=(d0,d1,y,w,v0,v1,c,cap=c,e=0)=>loft([G(d0,y-w,v0),G(d1,y-w,v0),G(d1,y+w,v0),G(d0,y+w,v0)],[G(d0,y-w+e,v1),G(d1,y-w+e,v1),G(d1,y+w-e,v1),G(d0,y+w-e,v1)],c,cap)
 let sq=(d,y,v,w,c)=>face(c,G(d,y-w,v-w),G(d,y+w,v-w),G(d,y+w,v+w),G(d,y-w,v+w)),L=11.6,W=5.7
 rod(P(-1,-6,10.6),P(-1,6,10.6),1.8,SD,8)
 for(let s of [-1,1]){let y=s*9
  bx(-L,L,y,W,-W,W,PB,BONE,.5);for(let d of [-5.6,8.6])for(let a of [-1,1])bx(d,d+2.6,y+a*2.8,1.5,W,W+.4,CD,CM,.2)                                                                    // than cum ong
  for(let d of [-8.2,5.6])bx(d,d+2.3,y,W+.4,-W-.4,W+.4,T1,T1,.5)                                     // hai dai mau phe
  bx(-2.8,2.2,y,W+.35,-W-.35,W+.35,CM,CM,.4);bx(-L+.6,L-.6,y,.35,W,W+.55,INK)                         // dai giua va khe chia ong
  bx(L,L+1.4,y,W+.5,-W-.5,W+.5,PF,CL,.2);for(let [d,k] of [[L+1.45,1],[-L-.05,-1]])for(let a of [-1,1])for(let b of [-1,1]){let u=y+a*2.8,v=b*2.8
   if(k>0){sq(d,u,v,2.4,INK);if(!(df&&s>0&&a>0))sq(d+.1,u,v,1.75,BONE);sq(d+.2,u,v,1.05,RED)}else{sq(d,u,v,2.5,CL);sq(d-.1,u,v,1.9,INK);sq(d-.2,u,v,1,HAZ)}}}
 // mat ngam giua va radar tren dinh
 bx(2,8.4,0,2.6,-2.4,2.6,SM,CL,.4);sq(8.5,0,.2,1.9,INK);sq(8.6,0,.2,1.4,CYA)
 rod(P(-3,0,9.6),P(-3,0,20.4),1.1,SM,6);{let q=(u,v,o)=>P(-2.4+o-v*.3,u,22.6+v),pl=(w,h,o,c)=>face(c,q(-w,-h,o),q(w,-h,o),q(w,h,o),q(-w,h,o))
  loft([q(-6.6,-3.9,-.9),q(6.6,-3.9,-.9),q(6.6,3.9,-.9),q(-6.6,3.9,-.9)],[q(-6.6,-3.9,.6),q(6.6,-3.9,.6),q(6.6,3.9,.6),q(-6.6,3.9,.6)],SM,CL);pl(5.8,3.1,.7,CYD);for(let i=-2;i<3;i++)for(let j of [-1,1])face(MD,q(i*2.2-.7,j*1.5-.8,.85),q(i*2.2+.7,j*1.5-.8,.85),q(i*2.2+.7,j*1.5+.8,.85),q(i*2.2-.7,j*1.5+.8,.85));for(let i=-1;i<2;i++)rod(q(i*4,-3,-1.1),q(i*4,3,-1.1),.4,SD,4)}
}
const at=k=>-3*PI/4-k*TAU/32
// step < 0: be; step = k: thap xoay huong k. Dang xay: be truoc, thap troi len tu gieng, huong 28 la huong bac cua game
U.scene((s,grp)=>{df=s.df;if(s.step<0||s.phase<1||global.FLAK_ALL){grp(1);base()}
 if(s.phase===1&&s.step>=0){grp(5);turret(at(s.step))}else if(s.phase<1&&s.phase>.5){let t=Math.min(1,(s.phase-.5)/.42);grp(8);turret(at(28),-34*(1-t*t*(3-2*t)))}})
