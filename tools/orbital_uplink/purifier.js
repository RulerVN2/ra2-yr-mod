// Ore Purifier dung chung cho moi phe Dong Minh (4x3 o): nha luyen bac thang, hai ong khoi vuong, hai bon ap suat, mieng tiep quang boc giap.
// Giu bo cuc mau goc cua tac gia mod (goi Ore Purifier V2); them mot hang o phia phai (x > 42) lam ham cho xe dao lui vao do quang.
// O do xe: tam x=64, y=0, xe dai 72 don vi, duoi xe toi x=27. Moi thu trong x>27, |y|<22 phai phang.
const U=require('./uplink'),{face,loft,tile,box,bevel,circ,cyl,ring,rod,pipe,fan,concrete,TAU}=U.kit,m=require('./mat')
const {CL,CM,CD,SL,SM,SD,INK,AMB,CYA,CYD,HAZ,BONE,RED,T1,T2}=m,{PI,sin:S,cos:C,max,min,abs}=Math
const O0=228,O1=229,O2=230,O3=231                                                                    // quang: sang toi toi
;[[255,226,112],[238,176,50],[196,126,28],[122,74,18]].forEach((c,i)=>U.pal[O0+i]=c)
let df=false
const rnd=q=>{let x=S(q*12.9898+4.1)*43758.5453;return x-Math.floor(x)}
const heap=(x,y,z,a,b,h,n,seed)=>{for(let i=0;i<n;i++){let u=rnd(seed+i)*2-1,v=rnd(seed+i*1.7+9)*2-1;if(u*u+v*v>1)continue;let q=1.4+rnd(seed+i*3)*2,t=h*(1-(u*u+v*v)*.8);loft(tile(x+u*a,y+v*b,z,q*1.3,q*1.3,.4,rnd(i+seed)*6),tile(x+u*a,y+v*b,z+t+q*.6,q*.5,q*.5,.1,rnd(i+seed)*6),[O1,O2,O2,O3][i%4],[O0,O1,O0,O1][i%4])}}
function base(){
 concrete([[42.4,62],[20,62],[14,59],[-6,59],[-12,62],[-66,62],[-81,52],[-84,28],[-80,20],[-80,-10],[-84,-18],[-82,-48],[-68,-61],[-10,-61],[-4,-58],[16,-58],[22,-61],[42.4,-61]],2.6,
  [[[-84,28],[-78,32],[-76,40]],[[-12,62],[-14,56]],[[-80,-10],[-74,-6]]])
 for(let i=0;i<10;i++)box(-66+i*4.6,59.8,2.6,4.6,1.6,.3,i%2?INK:HAZ)
}
function apron(){                                                                                    // hang o xe chay duoc: nen, ray dan huong, vach dung
 concrete([[42.4,62],[42.4,-61],[66,-61],[79,-52],[83,-34],[80,-26],[80,24],[84,30],[82,50],[70,62]],2.6,[[[83,-34],[76,-38]],[[84,30],[78,34],[76,42]],[[60,62],[58,54]]])
 for(let s of [-1,1]){box(62,s*24.6,2.6,39,2.6,2.2,SM,0,0,CL);for(let i=0;i<8;i++)box(45+i*4.9,s*24.6,4.8,4.9,2.7,.3,i%2?INK:HAZ);box(62,s*14,2.6,40,7.4,.5,SD,0,0,CD);for(let i=0;i<13;i++)box(43.6+i*3.1,s*14,3.1,1.1,7,.4,SM)}
 for(let i=0;i<9;i++)box(80,-20+i*5,2.6,1.7,5,.3,i%2?INK:HAZ)
 for(let s of [-1,1])for(let i=0;i<3;i++)box(58,s*(36+i*6),2.6,24-i*4,1.4,.25,BONE)                   // vach cho xe
 for(let s of [-1,1])cyl(80,s*24.6,2.6,1.9,3.4,INK,10,HAZ)
 for(let i=0;i<34;i++){let x=44+rnd(i*3+1)**2*34,y=(rnd(i+7)*2-1)*20,q=.7+rnd(i)*.8;box(x,y,2.7,q*1.6,q*1.4,.6,[O1,O2,O3][i%3],0,i)}      // quang vai
}
// Nha luyen: hai tang mai vat, sau truoc theo truc y
const HX=-39,HY=-17
function hall(){
 m.hull(HX,HY,2.6,27,37,38,33,34,6,CM,SD)
 const wy=z=>HY+38.6-4*(z-2.6)/24.4,wx=z=>HX+37.6-4*(z-2.6)/24.4
 for(let x of [HX-30,HX-10,HX+10,HX+30])m.buttress('y',x,wy(2.6),wy(27),2.6,23.6,2.7,4.8)
 for(let i=0;i<3;i++){let x=HX-20+i*20;                                                              // cua lo: khe nong do cam (phan sang o live)
  let P=(u,z,o)=>[x+u,wy(z)+o,z];face(INK,P(-6,7,.35),P(6,7,.35),P(5.6,20,.35),P(-5.6,20,.35));for(let k=0;k<4;k++)box(x-4.4+k*3,wy(13)+1.2,7.6,.9,1.2,11.6,SD)}
 for(let y of [HY-31])m.buttress('x',y,wx(2.6),wx(27),2.6,23.6,2.6,4)
 m.louver('x',HY-20,wx,9,20,12)
 // tang hai mai doc co suon
 const A=z=>tile(HX,HY,z,...[31,32]),lo=28.2,hi=45,s=(x,y,z,a,b,r)=>tile(x,y,z,a,b,r)
 loft(s(HX,HY,lo,30,31,4),s(HX,HY,lo+4,29.4,30.4,4),SD,SD);loft(s(HX,HY,lo+4,31,32,4),s(HX,HY,hi,18,21,3),SM,SM);loft(s(HX,HY,hi,20,23,3),s(HX,HY,hi+2.4,20,23,3),CL,CL);loft(s(HX,HY,hi+2.4,19.6,22.6,3),s(HX,HY,hi+3.4,18,21,3),BONE,CD)
 const f=(ax,u,t,o)=>{let z=lo+4+t*(hi-lo-4);return ax==='y'?[HX+u*(31-13*t)/31,HY+32-11*t+o,z+o*.8]:[HX+31-13*t+o,HY+u*(32-11*t)/32,z+o*.8]}
 for(let ax of ['y','x'])for(let i=0;i<6;i++){let u=-27+i*10.8,w=1.5;rod(f(ax,u,0,.3),f(ax,u,1,.3),1.35,i%2?CL:BONE,6)
  if(i<5){let a=u+w+1,b=u+10.8-w-1,g=(t0,t1,c,o)=>face(c,f(ax,a,t0,o),f(ax,b,t0,o),f(ax,b,t1,o),f(ax,a,t1,o));if(i%2===(ax==='y'?0:1))g(.12,.55,T1,.35);else{g(.14,.8,INK,.3);for(let k=0;k<4;k++)g(.18+k*.16,.27+k*.16,SD,.6)}}}
 // hai ong khoi vuong bac thang
 for(let [i,[x,y,h]] of [[HX-6,HY-11,88],[HX+7,HY+12,78]].entries()){let q=(z,r)=>tile(x,y,z,r,r,2)
  loft(q(48,11.6),q(54,10.6),CM,CL);let t=df&&i?66:h;loft(q(54,9),q(t-8,7.6),SM,SM);loft(q(58,9.8),q(62,9.6),T1,CL);if(!(df&&i)){loft(q(t-8,9.6),q(t-5,9.6),CL,CL);loft(q(t-5,9),q(t,8.4),SD,INK);loft(q(t,6.6),q(t+.2,6.6),INK,INK);for(let e of [-1,1])for(let ax of [0,1])for(let k of [-1,1])box(x+(ax?8.6*e:k*4),y+(ax?k*4:8.6*e),t-4.6,ax?1:2.6,ax?2.6:1,3.6,INK)}
  else for(let k=0;k<5;k++)rod([x-6+k*3,y+(k%2?6:-5),t-8],[x-7+k*3.4,y+(k%2?7:-6),t-3-k%3],.8,INK,4)
  for(let e of [-3.4,3.4]){box(x+e,y+8.7,64,1,1,t-74>2?t-74:2,CL);box(x+8.7,y+e,64,1,1,t-74>2?t-74:2,CL)}}
 fan(HX+9,HY-13,48.4,5.4)
}
// Bon ap suat ngang phia truoc ben trai
function tanks(){
 box(-46,42,2.6,62,28,2.4,CD,2,0,CM)
 for(let [y,r,z] of [[34,9.4,16],[50,9.4,16]]){const at=(x,q)=>Array.from({length:22},(_,i)=>[x,y+q*C(i*TAU/22),z+q*S(i*TAU/22)]);let X=[[-74,3],[-72.6,6.4],[-69.6,8.8],[-66,r],[-26,r],[-22.4,8.8],[-19.4,6.4],[-18,3]]
  for(let i=1;i<X.length;i++)loft(at(...X[i-1]),at(...X[i]),i===4?BONE:CL,i===X.length-1?CL:0)
  for(let x of [-62,-46,-30]){loft(at(x-2,r+.9),at(x+2,r+.9),x===-46?T1:SM,SM);for(let s of [-1,1])box(x,y+s*6.4,5,5,3.4,6,SD)}
  cyl(-54,y,z+r-.6,3,2.6,SD,14,CL);cyl(-38,y,z+r-.6,2.2,4.6,SM,12,RED)}
 pipe([[-54,34,27.6],[-54,28,30],[-54,20,30]],1.6,SD);pipe([[-38,50,29],[-38,42,31],[-38,34,29]],1.2,SL);pipe([[-16,34,16],[-10,34,16],[-10,24,16]],2,SL);pipe([[-16,50,16],[-6,50,16],[-6,34,10],[-6,24,10]],2,SL)
 for(let [x,y,h] of [[2,50,9],[9,46,9],[4,42,9]]){cyl(x,y,2.6,3.6,h,x===9?T1:SM,14,CL);cyl(x,y,5,3.9,1,SD,14,SD);cyl(x,y,8,3.9,1,SD,14,SD)}
 box(22,50,2.6,16,13,8.6,SM,1,0,CL);heap(22,50,10,6.4,5,3,34,5);box(22,57,5,16.4,.8,3,T1)               // thung quang mau
}
// Mieng tiep quang: hai tuong ham, pheu co truc nghien, day bang tai boc giap dan len nha luyen
function bay(){
 for(let s of [-1,1]){loft(tile(16,s*27.6,2.6,26,4.6,1),tile(14,s*27.6,19,22,3.6,1),CM,CL);loft(tile(14,s*27.6,19,23,4.6,1.2),tile(14,s*27.6,21,23,4.6,1.2),BONE,CL)
  for(let i=0;i<4;i++){let x=0+i*10;box(x,s*27.6+5,3,2.4,1.6,15,CL)}
  if(s>0)for(let i=0;i<3;i++)face(i===1?T1:INK,[2+i*10,32.5,7],[8+i*10,32.5,7],[8+i*10,31.9,15],[2+i*10,31.9,15])
  for(let i=0;i<5;i++)face(i%2?INK:HAZ,[40.4-i*.9,s*27.6-4.2+i*1.7,5+0],[40.4-i*.9,s*27.6-2.5+i*1.7,5],[38.4-i*.4,s*27.6-2.7+i*1.5,14],[38.4-i*.4,s*27.6-4+i*1.5,14])}
 box(32,0,2.6,20,45,.5,SD,0,0,CD)
 loft([[27,23,2.6],[-2,23,2.6],[-2,-23,2.6],[27,-23,2.6]],[[25.6,23,8],[-2,23,8],[-2,-23,8],[25.6,-23,8]],SM,INK);for(let i=0;i<9;i++)box(26.6,-20+i*5,2.8,1.6,5,4.8,i%2?INK:HAZ)
 heap(13,0,7.4,10.4,17,5.4,110,40)
 for(let i=0;i<4;i++)box(13,-16.5+i*11,9,25,1.3,2.2,SM,0,0,SL)                                       // luoi chan
 // khung truc bac ngang phia sau duoi xe
 for(let s of [-1,1]){rod([4,s*27,20],[4,s*27,45],2,CL,8);rod([14,s*27,20],[4,s*27,38],1.4,SM,6)}
 box(4,0,44,6.4,62,4.4,CL,0,0,BONE);for(let i=0;i<6;i++)face(i%2?INK:HAZ,[7.3,-27+i*9,44.6],[7.3,-22+i*9,44.6],[7.3,-19+i*9,47.8],[7.3,-24+i*9,47.8]);box(4,-7,40.6,8,8,3.6,T1,1,0,CL)
 // mang boc bang tai doc len nha luyen
 {let P=(x,z)=>[[x,9,z],[x,-9,z]],q=(x,z,h)=>[[x,10,z],[x,-10,z],[x,-10,z+h],[x,10,z+h]];loft(q(4,8,3),q(-12,26,3),SD,SD);for(let s of [-1,1])loft([[6,s*10.6+1.2,8],[6,s*10.6-1.2,8],[6,s*10.6-1.2,15],[6,s*10.6+1.2,15]],[[-12,s*10.6+1.2,27],[-12,s*10.6-1.2,27],[-12,s*10.6-1.2,34],[-12,s*10.6+1.2,34]],CL,CL);box(-12,0,26,8,26,12,CM,1.4,0,CL);face(INK,[-7.8,-8,27],[-7.8,8,27],[-7.8,8,35.6],[-7.8,-8,35.6])}
 // nha dieu khien nho o goc phai sau
 m.hull(22,-47,2.6,17,14,10.6,12,9,3,CM,SD);{let P=(u,z)=>[34.8,-47+u,z];face(INK,P(-7,8.4),P(7,8.4),P(7,13.6),P(-7,13.6));for(let i=0;i<3;i++)face(df&&i===1?INK:i?CYD:AMB,[35.1,-53+i*4.3,9],[35.1,-49.6+i*4.3,9],[35.1,-49.6+i*4.3,13],[35.1,-53+i*4.3,13])}
 box(20,-47,18.2,9,8,3,SM,1,0,SL);rod([27,-52,18],[27,-52,df?24:36],.7,SD,5);cyl(27,-52,df?24:35,1.2,2,RED,8)
}
// ---- phan chuyen dong
function furnace(k,L){for(let i=0;i<3;i++){let x=HX-20+i*20,q=.5+.5*S(k*TAU/L*2+i*2),wy=z=>HY+38.6-4*(z-2.6)/24.4+.9
 for(let j=0;j<3;j++){let a=x-3.6+j*3;face(df?(i===1?203:INK):q+j*.2>.75?O0:q+j*.2>.35?99:98,[a,wy(8.4),8.4],[a+1.8,wy(8.4),8.4],[a+1.8,wy(18.4),18.4],[a,wy(18.4),18.4])}}
 for(let i=0;i<5;i++){let y=HY-19+i*9.4,x=HX+31.2;if(df&&i%2)continue;face((i+(k>>2))%5<2?99:98,[x-.9,y,29],[x-.9,y+5.4,29],[x-1.2,y+5.4,31.8],[x-1.2,y,31.8])}}
function belt(k,L){                                                                                  // thanh gat va quang chay len
 let P=(t,y,h)=>[5-16*t,y,11.4+18*t+h];for(let i=0;i<8;i++){let t=((i+(df?0:k/L*4))/8)%1;loft([P(t,8.6,0),P(t,-8.6,0),P(min(1,t+.05),-8.6,0),P(min(1,t+.05),8.6,0)],[P(t,8.6,1.8),P(t,-8.6,1.8),P(min(1,t+.05),-8.6,1.8),P(min(1,t+.05),8.6,1.8)],SD,SM)
  if(df&&i%2)continue;for(let j=0;j<5;j++){let y=-6.4+j*3.2+rnd(i*5+j)*1.4,[a,b,c]=P(min(.98,t+.07),y,.4);loft(tile(a,b,c,1.6,1.6,.4,j),tile(a-.4,b,c+2.6,.7,.7,.2,j),[O1,O2,O0][(i+j)%3],[O0,O1][j%2])}}}
function rollers(k,L){for(let s of [-1,1]){let x=20.4,z=11.6,a=df?.3:k*TAU/L*s,r=3.1,at=y=>Array.from({length:8},(_,i)=>[x+s*0+r*C(a+i*PI/4)*(i%2?1:.62),y,z+r*S(a+i*PI/4)*(i%2?1:.62)]);for(let j=0;j<5;j++)loft(at(s*2+s*j*4),at(s*2+s*(j*4+3.4)),j%2?SM:SL,CL)}}
function lamps(k){if(df)return;[[40,27.6],[40,-27.6]].forEach(([x,y],i)=>{let on=(k+i*6)%12<5;cyl(x-5,y,21,2.2,.8,SD,10);cyl(x-5,y,21.8,1.6,2.6,on?AMB:SD,10)})
 for(let e=0;e<2;e++){let [x,y,h]=e?[HX+7,HY+12,78]:[HX-6,HY-11,88];if((k+e*6)%12<3)cyl(x+7,y+7,h-.6,1.1,1.8,RED,8)}}
function scaffold(cut){
 let top=min(cut+8,92),P=[[-78,-57],[36,-57],[36,58],[-78,58]]
 for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=4,t=min(top,40)
  for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n;rod([X,Y,2],[X,Y,t],.8,182,5);for(let z=13;z<t;z+=12){rod([X,Y,z],[X2,Y2,z],.6,183,4);if((e+i)%2)rod([X,Y,z-11],[X2,Y2,z],.45,184,4)}}}
 if(cut>40){let f=(i,z)=>[HX+22*C(i*PI/2+PI/4),HY+24*S(i*PI/2+PI/4),z];for(let i=0;i<4;i++){rod(f(i,46),f(i,top),.7,182,5);for(let z=56;z<top;z+=11)rod(f(i,z),f(i+1,z),.5,183,4)}}
}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=24
 grp(0);base();grp(9);apron();grp(1);hall();grp(2);tanks();grp(3);bay()
 if(s.phase<1?s.phase>.88:s.step>=0){grp(5);furnace(k,L);belt(k,L);rollers(k,L);grp(6);lamps(k)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
