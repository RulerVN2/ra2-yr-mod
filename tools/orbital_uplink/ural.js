// Ural Secret Center (Nga, 3x3 o, ID SVURAL): can cu dao sau trong nui. Khoi da lon phia sau phu tuyet o dinh, truoc mat la mat tien be tong ham vao vach
// voi cua thep tron nang chong no, ray chay ra san; ben phai la khoi phong thi nghiem ban ngam; tren dinh la dai ra-da va cot ang-ten.
// Vai tro theo nha nghien cuu rieng tung phe cua Mental Omega, dang va chi tiet tu thiet ke.
const K=require('./sovkit'),{U,BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,LIT,E0,E1,E2,PV,PD,T1,T2,AMB,BAR,OL,OD,CR,CD,RL,RK,RD,SN,Q,DG,wall,quad,slab,courses,star,ball,seed,side,rib,plate,slit,hazard,lathe,duct,base,fence,lattice,lamp}=K
const {face,loft,tile,box,cyl,ring,rod,pipe,fan,circ,TAU}=K.kit,{PI,sin:S,cos:C,max,min,abs,hypot:H}=Math
let df=false
function plaza(){base([[62,30],[52,54],[24,62],[-30,62],[-58,56],[-62,20],[-62,-52],[-50,-62],[50,-62],[62,-50]],[[[62,-8],[54,-2],[50,8]],[[-20,62],[-16,54],[-20,48]],[[36,60],[38,50]]])
 fence([[-57,52],[-57,22]]);fence([[20,58],[46,51],[57,28]])
}
// Khoi da: luoi tam giac, nhieu lop nhieu song; doc dung o phia truoc de op mat tien be tong
const PK=[[-26,-30,74,44],[14,-38,52,36],[-46,4,40,28],[44,-34,34,26],[-6,-10,36,34],[-50,-44,40,24]]
function hz(x,y){let h=0;for(let [a,b,t,r] of PK){let d=H((x-a),(y-b))/r;h=max(h,t*(1-d**1.25*.72))}let e=max(abs(x+3)/57,abs(y+13)/47,(abs(x)+abs(y))/104),cut=min(1,max(0,(1.02-e)*5));return max(0,h)*cut}
const N=17,GX=i=>-62+i*120/N,GY=j=>-62+j*97/N
function rock(){
 let P=[];for(let i=0;i<=N;i++){P.push([]);for(let j=0;j<=N;j++){let x=GX(i),y=GY(j),b=i&&j&&i<N&&j<N?1:0,h=hz(x,y),r=(seed(i,j)-.5)*min(8,h*.2)+(seed(i>>1,j>>1)-.5)*min(8,h*.2);P[i].push([x+b*(seed(i,j+50)-.5)*3,y+b*(seed(i+50,j)-.5)*3,max(1.5,h+r)])}}
 for(let i=0;i<N;i++)for(let j=0;j<N;j++){let a=P[i][j],b=P[i+1][j],c=P[i+1][j+1],d=P[i][j+1];if(max(a[2],b[2],c[2],d[2])<4.2)continue
  for(let t of [[a,b,c],[a,c,d]]){let u=t[1].map((v,m)=>v-t[0][m]),w=t[2].map((v,m)=>v-t[0][m]),n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]],nz=abs(n[2])/H(...n),z=(t[0][2]+t[1][2]+t[2][2])/3,s=seed(i*3+t[1][2],j)
   face(z>40+s*12&&nz>.3?SN:z>27&&nz>.62&&s>.6?SN:s>.72?RL:s<.2?RD:RK,...t)}}
}
// Mat tien be tong: tuong nghieng hai bac om lay cua ham, huong ra trai man hinh (+y)
const FX=-14,FY=30,HX=33
function front(){
 loft(tile(FX,FY-9,2.6,HX+3,13,3),tile(FX,FY-9,8,HX+2,12,3),PD,PV);loft(tile(FX,FY-10,8,HX,11.4,3),tile(FX,FY-12,43,HX-5,8.4,3),CR,CD)
 let d=z=>21.4-.143*(z-8),P=side(FX,FY-20,1,d)
 for(let z of [15,22.4,29.8,37.2])quad(CD,P,-31+(z-8)*.13,31-(z-8)*.13,z,z+.5,.12)
 for(let s of [-1,1]){rib(P,s*27.6,3.6,2.6,40,7,2.6,CR,CR);rib(P,s*27.6,4.1,2.6,9,8.4,7.4,PD,PV);quad(T1,P,s*27.6-1.8,s*27.6+1.8,17,33,5.8)}
 let R=(z0,z1,e,c,cap)=>loft(tile(FX,FY-12,z0,HX-5+e,8.4+e,3),tile(FX,FY-12,z1,HX-5+e,8.4+e,3),c,cap);R(41,43.8,1.6,T1,T2);R(43.8,46.4,3,IM,IL);R(46.4,46.8,.6,CD,CD)
 {let q=side(FX,FY-12,1,11.4);for(let i=0;i<7;i++){if(df&&i===4)continue;rib(q,-24+i*8,2.8,46.4,50.4,.2,-.2,CR,CR)}for(let i=0;i<3;i++)rib(side(FX,FY-12,0,30.8),-6+i*6,2,46.4,50.4,.2,-.2,CR,CR)}
 // cua tron nang: vanh thep, chan hinh sao, chot
 let c=[0,22.6],O=19,at=(r,a,o)=>P(c[0]+r*C(a),c[1]+r*S(a),o),n=28,disc=(r0,r1,o0,o1,k,f)=>{for(let i=0;i<n;i++){let a=i*TAU/n,b=a+TAU/n;face(typeof k==='function'?k(i):k,at(r0,a,o0),at(r0,b,o0),at(r1,b,o1),at(r1,a,o1))}}
 rib(P,0,20.4,2.6,24,4.4,4,CR,CR);disc(20.4,20.4,-1,4,CR);disc(20.4,17,4,4,i=>i%4<2?GL:INK);disc(17,17,4,1,ID);disc(17,0,1,1,INK)
 let X=df?5:0,g=(r,a,o)=>{let [x,y,z]=at(r,a,o);return [x+X,y,z-X*.4]},D=(r0,r1,o0,o1,k)=>{for(let i=0;i<n;i++){let a=i*TAU/n,b=a+TAU/n;face(k,g(r0,a,o0),g(r0,b,o0),g(r1,b,o1),g(r1,a,o1))}}
 D(15.8,15.8,1,6,ID);D(15.8,14,6,7,IL);D(14,9.4,7,7,IM);D(9.4,8.6,7,8.4,IL);D(8.6,0,8.4,8.4,ID)
 for(let i=0;i<8;i++){let a=i*PI/4+PI/8;rod(g(8,a,8),g(15,a,8),1.05,IL,6);rod(g(12,a+PI/8,6.6),g(12,a+PI/8,8.2),1.1,BAR,8)}
 star(g(0,0,9.4),[1,0,0],[0,0,1],6.4,df?T2:200,GL)
 for(let z of [15,30]){let q=P(18.4,z,6);box(q[0],q[1],z-2.6,6,5,5.2,IM,.6,0,IL)}                       // ban le
 // may hat, den bao hai ben
 rib(P,0,19,42,45.4,7,5,IM,IL);hazard(P,-18.8,18.8,42.3,44.4,7.2)
 for(let s of [-1,1])slit(P,s*22.6,31,1.7,4.2,!df)
}
function yard(){
 // ray va san truoc cua
 for(let x of [-7,7]){rod([FX+x,33,3.2],[FX+x,61,3.2],.75,BAR,5)}for(let y=36;y<61;y+=4.4)box(FX,y,2.6,19,1.7,.6,BD);
 for(let s of [-1,1])for(let i=0;i<4;i++)lamp(FX+s*14,36+i*7,2.6,df?ID:i%2?AMB:LIT)
 box(-46,42,2.6,9,8,6,OL,.4,0,OD);box(-46,42,8.6,8,7,.8,OD,.3);box(-46.4,51,2.6,7,6,4.6,OD,.4,.1,OL);box(-46,41,9.4,5,5,4,OL,.3,.2,OD);cyl(12.4,53,2.6,2.7,6.6,T1,14,IM);cyl(18,54,2.6,2.7,6.6,ID,14,IL);cyl(15.2,47.6,2.6,2.7,6.6,ID,14,IL)
}
// Khoi thi nghiem ben phai: hop thep be tong nua chim, giam mau phe, thong gio, ong lon chui vao nui
const LX=42,LY=16
function lab(){
 let hx=z=>17-.07*(z-8),hy=z=>24-.07*(z-8);loft(tile(LX,LY,2.6,19.4,26.4,4),tile(LX,LY,8,18.4,25.4,4),PD,PV);loft(tile(LX,LY,8,hx(8),hy(8),3.6),tile(LX,LY,31,hx(31),hy(31),3.6),SM,SD)
 for(let ax of [0,1]){let P=side(LX,LY,ax,ax?hy:hx),L=ax?13:20;courses(P,-L,L,10,29,2.7);let n=ax?2:3,w=2*L/n;for(let i=0;i<=n;i++){rib(P,-L+i*w,1.8,8,29,3.6,1.6,BM,BL);rib(P,-L+i*w,2.2,8,11,4.6,3.8,PD,PV)}
  for(let i=0;i<n;i++){let u=-L+(i+.5)*w;slit(P,u,20.6,3.2,3,!df||i===1);plate(P,u-3.6,u+3.6,10.6,16.4,1.1,ID)}}
 let R=(z0,z1,e,c,cap)=>loft(tile(LX,LY,z0,hx(31)+e,hy(31)+e,4),tile(LX,LY,z1,hx(31)+e,hy(31)+e,4),c,cap);R(28.6,31.4,1.6,T1,T2);R(31.4,34,3,IM,IL);R(34,34.4,.6,SD,PD)
 for(let ax of [0,1]){let P=side(LX,LY,ax,(ax?hy:hx)(31)+2.2),n=ax?3:5,L=ax?15:22;for(let i=0;i<n;i++)rib(P,-L+(i+.5)*2*L/n,2.5,34,37.4,.4,0,BM,BL)}
 fan(LX-3,LY+13,34.4,5.2);fan(LX-3,LY+1,34.4,5.2);box(LX+8,LY+7,34.4,6,18,4.6,IM,.8,0,IL);for(let i=0;i<5;i++)box(LX+8,LY+.6+i*3.2,39,4.6,1.7,1,i%2?T1:ID,.2)
 duct([[LX-5,LY-14,34],[LX-5,LY-14,52],[LX-10,LY-34,56],[LX-26,LY-46,40]],3.2,IM,{band:T1});duct([[LX+5,LY-14,34],[LX+5,LY-14,46],[LX+4,LY-34,48],[LX-8,LY-52,30]],2.5,ID,{band:0})
}
// Dai tren dinh nui: be tong bat giac, cot ang-ten, mam ra-da quay (phan dong)
const TX=-24,TY=-26,TZ=66
function post(){
 loft(circ(TX,TY,44,19,8,PI/8),circ(TX,TY,TZ,14.6,8,PI/8),CR,CD);loft(circ(TX,TY,TZ-3,15.8,8,PI/8),circ(TX,TY,TZ,15.8,8,PI/8),T1,T2);loft(circ(TX,TY,TZ,16.8,8,PI/8),circ(TX,TY,TZ+2.6,16.8,8,PI/8),IM,IL)
 loft(circ(TX,TY,TZ+2.6,11.6,8,PI/8),circ(TX,TY,TZ+13,10.6,8,PI/8),SM,SD);loft(circ(TX,TY,TZ+13,12,8,PI/8),circ(TX,TY,TZ+15.4,12,8,PI/8),IM,IL);loft(circ(TX,TY,TZ+15.4,9,8,PI/8),circ(TX,TY,TZ+15.8,9,8,PI/8),CD,CD)
 for(let i=0;i<8;i++){let a=i*PI/4;if(C(a-DG)<-.1)continue;let P=wall(TX,TY,a,z=>(11.6-.096*(z-TZ-2.6))*C(PI/8));quad(INK,P,-3.6,3.6,TZ+6.6,TZ+10.4,.2);if(!df||i===1)quad(LIT,P,-3.2,3.2,TZ+7,TZ+10,.35);for(let u of [-1.2,1.2])quad(ID,P,u-.2,u+.2,TZ+6.6,TZ+10.4,.5)
  let p=wall(TX,TY,a,z=>(19-.2*(z-44))*C(PI/8));slit(p,0,55,3,2.4,!df&&i!==2)}
 lattice(TX-13,TY+17,46,df?72:104,4.4,1.3,IM);if(!df){rod([TX-13,TY+17,104],[TX-13,TY+17,111],.5,IL,5);for(let z of [84,94])box(TX-13,TY+17,z,6,6,1.2,T1,.3,PI/4)}
 let g=[15,-42];lattice(g[0],g[1],40,df?52:70,3.4,1.1,IM);if(!df)rod([...g,70],[...g,76],.45,IL,5)
}
function dish(k,L){
 let a=(df?3:k)*TAU/L+.5,z=TZ+15.8;cyl(TX,TY,z,3,3,ID,14,IM);let e=[C(a),S(a),.42],u=[-S(a),C(a),0],w=[-.38*C(a),-.38*S(a),.92],o=[TX,TY,z+(df?8:12)],at=(r,b,d)=>o.map((v,m)=>v+r*(C(b)*u[m]*1.22+S(b)*w[m])+d*e[m]);rod([TX,TY,z+3],o,1.3,IM,8)
 let R=[0,3,6,8.4,10.2],D=[-3.2,-2.9,-1.9,-.6,.8];for(let i=1;i<5;i++)for(let j=0;j<20;j++){let b=j*TAU/20,c=b+TAU/20;face(j%5===0?IM:IL,at(R[i-1],b,D[i-1]),at(R[i-1],c,D[i-1]),at(R[i],c,D[i]),at(R[i],b,D[i]))}
 for(let j=0;j<20;j++){let b=j*TAU/20,c=b+TAU/20;face(T1,at(10.2,b,.8),at(10.2,c,.8),at(11.2,c,.9),at(11.2,b,.9))}
 for(let j of [0,1,2])rod(at(8.6,j*TAU/3+.5,-.6),at(0,0,6.5),.38,ID,4);ball(...at(0,0,6.8),1.3,df?ID:T1)
}
function blink(k,L){if(df)return;let P=side(FX,FY-20,1,z=>21.4-.143*(z-8)),on=k%12<6
 for(let s of [-1,1])quad(on===(s<0)?200:T2,P,s*22.6-1.5,s*22.6+1.5,39,41.4,1);ball(TX-13,TY+17,111.6,1.35,on?200:T2);ball(15,-42,76.4,1.1,on?T2:200)
 let i=Math.floor(k/3)%4;for(let s of [-1,1])for(let j=0;j<4;j++)if(3-i===j)box(FX+s*14,36+j*7,5.2,2.3,2.3,.6,E0,.4)      // den dan duong chay vao cua
}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=24
 grp(0);plaza();grp(1);rock();front();grp(2);lab();post();grp(3);yard()
 if(s.phase<1?s.phase>.9:s.step>=0){grp(5);dish(k,L);grp(6);blink(k,L)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);K.scaffold(s.cutZ,59,100)}
})
