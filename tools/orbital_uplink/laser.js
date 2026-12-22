// Laser Tech Center ban 2 (3x3 o): phao dai hai tang, ba cang thep om vong tu, tinh the laser do o giua.
// Giu dau an cua mau goc (goi Laser Tech Center): tinh the giua hai vong tu, vom kinh, phu hieu dai bang.
const U=require('./uplink'),{face,loft,tile,box,bevel,circ,cyl,ring,rod,pipe,fan,concrete,TAU}=U.kit,m=require('./mat')
const {CL,CM,CD,SL,SM,SD,INK,AMB,CYA,CYD,CYM,HAZ,BONE,T1,HOT,LAVA,EMB,DIM}=m,{PI,sin:S,cos:C,max,min,abs}=Math,Q=Math.SQRT1_2
let df=false
const X0=-1,A0=53,A1=47,Z0=2.8,Z1=22,wall=z=>X0+A0-(A0-A1)*(z-Z0)/(Z1-Z0),K=-9                       // K: tam loi laser (x=y=K)
function base(){
 concrete([[62,48],[56,58],[46,62],[20,62],[14,60],[-10,60],[-16,62],[-46,62],[-60,50],[-62,20],[-60,12],[-60,-14],[-62,-20],[-60,-46],[-46,-61],[20,-61],[28,-59],[46,-61],[60,-48],[61,-10],[59,-4],[59,12],[62,18]],2.6,
  [[[62,26],[57,30],[58,40]],[[14,60],[12,56]],[[-46,62],[-50,56],[-59,50]],[[59,-4],[56,-10]]])
}
function hull(){
 m.hull(X0,X0,Z0,Z1,A0,A0,A1,A1,20)
 m.rivets('y',-31,-27,wall(4)+2.2,4.4);m.rivets('x',-32,8,wall(4)+2.2,4.4)
 for(let x of [-32,14])m.buttress('y',x,wall(Z0),wall(Z1),Z0,19,2.9,5.4)
 for(let y of [-34,-17,0])m.buttress('x',y,wall(Z0),wall(Z1),Z0,19,2.9,5.4)
 for(let y of [-25.5,-8.5]){                                                                     // giay tan nhiet nong do
  let P=(o,z,q)=>[wall(z)+q,y+o,z];face(INK,P(-5.2,7,.4),P(5.2,7,.4),P(5.2,17.6,.4),P(-5.2,17.6,.4))
  for(let i=0;i<4;i++){let a=-4.4+i*2.4;face(df?DIM:i%3?LAVA:EMB,P(a,8,.7),P(a+1.4,8,.7),P(a+1.4,16.6,.7),P(a,16.6,.7))}
  for(let z of [9.6,12.4,15.2])box(wall(z)+.9,y,z,1,10.2,.8,SD)
 }
 for(let [a,b] of [[-31,-21],[-14,-4]])face(T1,[X0+A1+2.95,a,19.6],[X0+A1+2.95,b,19.6],[X0+A1+2.95,b,21.5],[X0+A1+2.95,a,21.5])
 m.portal(-9,50.6,56,9.4,17,61.6,df?INK:AMB);eagle(-9,54.4,27.6)
 // noc: hai quat lon hai ben, tu dien, ong dan ve loi
 for(let [x,y] of [[-36,34],[34,-36]]){cyl(x,y,23.3,10.6,2.6,SD,28,CM);fan(x,y,25,8.4)}
 box(-16,41,23.3,0,0,0,SD)
 for(let i=0;i<3;i++)box(41,-16+i*6,23.3,5,4,3.6,i%2?SM:SD,.6)
 pipe([[36,-26,25],[36,-16,25],[24,-8,25]],1.5,SL);pipe([[-28,36,25],[-20,36,25],[-10,26,25]],1.5,SL)
}
function eagle(x,y,z){
 const rows=['WW.......WW.......WW','SWWWW...WWW....WWWWS','.SSWWWWW.WWS.WWWWSS.','.WSSSSWWaWWaWWSSSSW.','..aWWSSSWaWSSSWWa...','....aaS..WW..Saa....','.......S.WW.S.......','.......W.WW.W.......','........S..S........','........aWWa........','.........WW.........']
 loft(tile(x,y-2,z-7.6,17,3,1.6),tile(x,y-2.6,z+6.6,16,2.6,1.6),CL,BONE);box(x,y+.9,z-6.2,28,.6,11.4,T1)
 rows.forEach((row,j)=>[...row].forEach((t,i)=>{if(t!='.')box(x+(i-9.5)*1.32,y+1.4,z+4.2-j*.97,1.33,.3,1,t=='W'?BONE:t=='S'?SL:SD)}))
}
function tier(){                                                                                 // tang hai va loi
 m.hull(K,K,23.3,36,36,36,31,31,15,SM,SD)
 let w=z=>K+36-5*(z-23.3)/12.7
 for(let ax of ['y','x'])for(let a of [K-14,K,K+14]){                                            // ranh nang luong do chay tu loi xuong
  let P=(o,z,q)=>ax==='y'?[a+o,w(z)+q,z]:[w(z)+q,a+o,z]
  face(INK,P(-2.6,27.4,.3),P(2.6,27.4,.3),P(2.6,32.6,.3),P(-2.6,32.6,.3));face(df?DIM:a===K?LAVA:EMB,P(-1.5,28,.6),P(1.5,28,.6),P(1.5,32,.6),P(-1.5,32,.6))
 }
 for(let [z,r,h,c,b] of [[37.2,28,4,CM,26],[41.2,26,1.4,CL,26],[42.6,22,5,SD,20]])cyl(K,K,z,r,h,c,44,CM,b)
 for(let i=0;i<28;i++){let a=i*TAU/28;box(K+21.4*C(a),K+21.4*S(a),42.6,2.6,1.7,5,i%2?SM:INK,0,a)}
 magnet(47.6,23)
}
function magnet(z,r){
 ring(K,K,z,r,r-7,1.8,SM,CL,INK);ring(K,K,z+1.8,r-1,r-7,3.6,T1,T1,df?DIM:EMB);ring(K,K,z+5.4,r,r-7,1.8,CL,BONE,df?DIM:LAVA)
 for(let i=0;i<8;i++){let a=(i+.5)*PI/4;box(K+(r-2.6)*C(a),K+(r-2.6)*S(a),z-.6,7,5,8.6,CL,1,a,BONE);box(K+(r+1)*C(a),K+(r+1)*S(a),z+1.6,.9,2.8,4,SD,0,a)}
}
const claws=[-PI/4,3*PI/4,5*PI/4]                                                                // trai, phai va sau man hinh: khong che tinh the
function claw(a){
 const L=[[36,23.4,8.5,7.5],[37,33,8,7],[36.5,46,6.8,6],[35,62,5.6,5.2],[32,78,4.8,4.6],[27.4,92,4.2,4.2],[22,101,4,4]]
 const at=([r,z,w,d],g=0)=>tile(K+r*C(a),K+r*S(a),z,d+g,w+g,1.6,a)
 for(let i=1;i<L.length;i++)loft(at(L[i-1]),at(L[i]),i===3?SM:i===1?CM:CL,CL)
 for(let [i,c] of [[2,SD],[4,SD]]){let [r,z,w,d]=L[i];loft(tile(K+r*C(a),K+r*S(a),z-1.4,d+1,w+1,1.8,a),tile(K+r*C(a),K+r*S(a),z+1.8,d+1,w+1,1.8,a),c,c)}
 { let [r,z,w,d]=[34.2,67,5.3,5];loft(tile(K+r*C(a),K+r*S(a),z,d+.8,w+.8,1.7,a),tile(K+(r-.8)*C(a),K+(r-.8)*S(a),z+4.6,d+.7,w+.7,1.7,a),T1,T1) }
 for(let q of [-1,1])for(let i=2;i<5;i++){let f=j=>{let [r,z,w,d]=L[j];return [K+(r+(d-1)*1)*C(a)-q*(w+.2)*S(a),K+(r+(d-1))*S(a)+q*(w+.2)*C(a),z]};rod(f(i),f(i+1),.8,SD,6)}
}
function crown(){for(let a of claws)claw(a);magnet(96,22)
 for(let i=0;i<3;i++){let a=claws[i],p=[K+22*C(a),K+22*S(a)];cyl(...p,104.4,3,1.6,SD,12);if(!(df&&i))rod([...p,105],[...p,113-i*2],.7,INK,5)}}
function pod(){                                                                                  // vom kinh quan sat o goc truoc
 let x=34,y=34;cyl(x,y,2.8,23.4,3.6,CD,40,CM,23);cyl(x,y,6.4,21.4,12,CM,40,CL,19.6)
 for(let i=0;i<9;i++){let a=-.66+i*.36;box(x+21.4*C(a),y+21.4*S(a),6,2,2.4,11.6,CL,0,a)}
 for(let i=0;i<8;i++){let a=-.66+(i+.5)*.36,f=(t,z,r)=>[x+(r-(z-6)*.14)*C(t),y+(r-(z-6)*.14)*S(t),z];face(INK,f(a-.14,8.4,21.5),f(a+.14,8.4,21.5),f(a+.14,16,21.5),f(a-.14,16,21.5));for(let z of [9.4,12.8])face(df?(i%3?INK:CYD):(i+z*5)%3<1?AMB:CYD,f(a-.1,z,21.8),f(a+.1,z,21.8),f(a+.1,z+2.4,21.8),f(a-.1,z+2.4,21.8))}
 cyl(x,y,18.4,22.4,3,CL,40,CL);cyl(x,y,21.4,22.4,1.2,BONE,40,CM,21);for(let i=0;i<7;i+=2){let a=-.5+i*.43,f=(t,z)=>[x+22.55*C(t),y+22.55*S(t),z];face(T1,f(a-.16,18.9),f(a+.16,18.9),f(a+.16,21),f(a-.16,21))}
 cyl(x,y,22.6,17.4,2.4,SD,36,SM)
 let r=16.4,z=25,N=32,at=(a,q,g=0)=>[x+(r+g)*C(a)*C(q),y+(r+g)*S(a)*C(q),z+(r+g)*.78*S(q)]
 for(let j=0;j<N;j++)for(let k=0;k<8;k++){let a=j*TAU/N,b=a+TAU/N,v=k*PI/16,V=v+PI/16,rib=j%4===0,hole=df&&(j*3+k*5)%9<2
  face(hole?INK:k===7?SL:rib?SL:k===4?SM:(j>25||j<4)&&k>1&&k<4?CYA:[CYD,CYD,CYD,0,CYD,CYM,SM][k],at(a,v),at(b,v),at(b,V),at(a,V));if(rib)rod(at(a+TAU/N/2,v,.2),at(a+TAU/N/2,V,.2),1,BONE,5)}
 cyl(x,y,z+12.2,4,1.6,SL,16,BONE)
}
function gem(k){                                                                                 // tinh the xoay va tia laser
 let o=k*TAU/12/8,a=circ(K,K,75,13,8,o),b=circ(K,K,79,13,8,o),t=circ(K,K,88,7,8,o),top=[K,K,95],bot=[K,K,53],p=.5+.5*S(k*TAU/12)
 for(let i=0;i<8;i++){                                                                           // sac do tinh theo huong mat, ben trai don nang
  let j=(i+1)%8,g=o+(i+.5)*TAU/8,l=C(g-PI*.62),c=q=>df?(l+q>.75?201:l+q>-.05?202:203):l+q>.95?HOT:l+q>.45?LAVA:l+q>-.1?200:l+q>-.55?201:202,mid=a[i].map((v,n)=>(v+a[j][n])/2)
  face(c(-.35),a[i],mid,bot);face(c(-.75),mid,a[j],bot);face(c(.15),a[i],a[j],b[j],b[i]);face(c(0),b[i],b[j],t[j]);face(c(.35),b[i],t[j],t[i]);face(c(.2),t[i],t[j],top)
  if(!df){rod(a[i],bot,.28,l>0?LAVA:202,4);rod(b[i],t[i],.32,HOT,4)}
 }
 cyl(K,K,47,df?.9:1.5+p*.5,54,df?EMB:HOT,8);cyl(K,K,47.4,15,.5,df?DIM:EMB,28);cyl(K,K,47.9,8+2*p,.4,df?DIM:LAVA,24)
}
function lights(k){if(df)return;claws.forEach((a,i)=>{if((k+i*4)%12<5)cyl(K+22*C(a),K+22*S(a),113-i*2,1.4,2,200,8)})}
function scaffold(cut){
 let top=min(cut+8,96),P=[[-58,-58],[58,-58],[58,58],[-58,58]]
 for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=4,t=min(top,44)
  for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n;rod([X,Y,2],[X,Y,t],.8,182,5);for(let z=13;z<t;z+=12){rod([X,Y,z],[X2,Y2,z],.6,183,4);if((e+i)%2)rod([X,Y,z-11],[X2,Y2,z],.45,184,4)}}}
 if(cut>40)for(let i=0;i<4;i++){let f=(j,z)=>[K+44*C(j*PI/2),K+44*S(j*PI/2),z];rod(f(i,24),f(i,top),.7,182,5);for(let z=36;z<top;z+=13)rod(f(i,z),f(i+1,z),.55,183,4)}
}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step)
 grp(0);base();grp(1);hull();grp(2);tier();grp(3);pod();grp(4);crown()
 if(s.phase<1?s.phase>.88:s.step>=0){grp(5);gem(k);grp(6);lights(k)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
