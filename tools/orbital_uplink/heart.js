// Nuclear Heart (Eastern Bastion, 3x3 o, ID EBNHRT): nha nghien cuu hat nhan. Loi lo tron phat sang xanh nam trong long thep sau mui, dap hai nhip nhu tim;
// bon "dong mach" ong lon noi loi voi cac tram bom o goc, chop sang chay doc ong theo nhip; phia sau la hai thap giai nhiet lun.
// Doi trong cua Red Star Citadel. Dang va chi tiet tu thiet ke.
const K=require('./sovkit'),{U,BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,LIT,E0,PV,PD,T1,T2,AMB,BAR,OL,OD,CR,CD,ZN,N0,N1,N2,N3,Q,DG,wall,quad,slab,courses,star,ball,seed,side,rib,plate,slit,hazard,lathe,duct,base,fence,lattice,lamp,trefoil}=K
const {face,loft,tile,box,cyl,ring,rod,pipe,fan,circ,TAU}=K.kit,{PI,sin:S,cos:C,max,min,abs,hypot:H}=Math
let df=false
function plaza(){base([[62,34],[56,54],[34,62],[-34,62],[-56,56],[-62,34],[-62,-50],[-50,-62],[50,-62],[62,-50]],[[[-62,8],[-56,14],[-54,24]],[[18,62],[20,56],[28,52]],[[62,-22],[56,-20]]])
 for(let i=0;i<3;i++)for(let s of [0,1]){let a=-6+i*9,b=57.4;s?fence([[a-34,b],[a-28,b]]):fence([[b,a-34],[b,a-28]])}}
// Be lo: bat giac hai tang, tru chong vat, dai mau phe
const O=(z,r)=>circ(0,0,z,r,8,PI/8),AP=C(PI/8)
function base8(){
 loft(O(2.6,50),O(8,48.6),PD,PV);loft(O(8,46.6),O(25,43),SM,SD);loft(O(23.6,45),O(26.4,45),T1,T2);loft(O(26.4,46.6),O(29.2,46.6),IM,IL);loft(O(29.2,43.6),O(29.5,43.6),CD,CD)
 for(let i=0;i<8;i++){let a=i*PI/4;if(C(a-DG)<-.1)continue;let P=wall(0,0,a,z=>(46.6-.212*(z-8))*AP),e=a+PI/8;courses(P,-17,17,10,23,2.7);if(i!==1){for(let u of [-9,9])slit(P,u,15,3.4,2.8,!df||i===0,df?AMB:N2);plate(P,-3.4,3.4,9.6,20.6,1.3,ID);quad(T1,P,-1.7,1.7,11.4,18.8,1.7)}
  for(let g of [a-PI/8,a+PI/8]){let c=[C(g),S(g)];loft(tile(47.6*c[0],47.6*c[1],2.6,5.2,3.6,.8,g),tile(43*c[0],43*c[1],31.6,3.2,2.8,.6,g),BM,BL);loft(tile(48.6*c[0],48.6*c[1],2.6,5.6,4.2,.8,g),tile(47.4*c[0],47.4*c[1],9,5,3.9,.8,g),PD,PV)}
  let q=wall(0,0,a,45.4*AP);for(let u of [-11,0,11])if(!(df&&u>0&&i===2))rib(q,u,3,29.2,33,.4,0,BM,BL)}
 // cong truoc: khung be tong, cua chi hai canh, bien phong xa
 let P=wall(0,0,DG,z=>(46.6-.212*(z-8))*AP);for(let s of [-1,1]){rib(P,s*13.4,3.8,2.6,30,9,3.4,BM,BL);rib(P,s*13.4,4.3,2.6,8.6,10.6,9.4,PD,PV);let q=P(s*13.4,31,4);box(q[0],q[1],30,5,5,2.4,ID,.6,DG,IM);cyl(q[0],q[1],32.4,1.8,2.2,df?ID:N1,10,IL)}
 slab(ID,P,-9.6,9.6,2.6,25,1.6,IM);quad(INK,P,-8.4,8.4,3,22.6,1.9);for(let s of [-1,1])for(let k=0;k<4;k++){if(df&&s<0&&k>1)continue;let a=s>0?.4:-8,b=a+7.6;slab(k%2?IM:ID,P,a,b,3.2+k*4.8,7.6+k*4.8,2.6,IL)}hazard(P,-8,8,3.4,6,2.9);rib(P,0,11.4,22.6,27,7.4,5,IM,IL);hazard(P,-11.2,11.2,23,25,7.5)
 rib(P,0,8.6,27,39,4.4,2,CD,CR);trefoil(P,0,33,5.4,4);loft([P(-9,2.6,2),P(9,2.6,2),P(11,2.6,15),P(-11,2.6,15)],[P(-9,3.8,2),P(9,3.8,2),P(10.8,2.9,15),P(-10.8,2.9,15)],PD,PV)
}
// Vanh lo va long thep
const ZC=57,R0=15
function vessel(){
 cyl(0,0,29.4,33,4.4,ID,40,IM);lathe(0,0,[[31,33.8],[31,37],[29,38.4],[24,38.4]],k=>k===0?T1:k===1?IL:IM,40);for(let i=0;i<20;i++){let a=i*TAU/20;cyl(28*C(a),28*S(a),38.2,1.2,1.4,BAR,8)}
 lathe(0,0,[[24,38.4],[21,33],[8,31]],k=>k?N3:ID,36);cyl(0,0,31,8,8,ID,20,IM);lathe(0,0,[[8.6,39],[10.4,42],[10.4,44.6],[8,45]],k=>k===1?T1:IM,24)
 // sau mui thep om loi, vanh day o eo va ngon
 let f=(a,t)=>{let v=-.62+t*2.02,r=21.4;return [r*C(v)*C(a),r*C(v)*S(a),ZC+r*S(v)*1.06]},n=6,m=10;for(let i=0;i<n;i++){let a=i*TAU/n+PI/12;if(df&&i===1)continue;let g=C(a-DG)>-.3;for(let j=0;j<m;j++){let p=f(a-.105,j/m),q=f(a+.105,j/m),r=f(a+.085,(j+1)/m),s=f(a-.085,(j+1)/m),o=v=>[v[0]*1.1,v[1]*1.1,ZC+(v[2]-ZC)*1.1];face(IL,o(p),o(q),o(r),o(s));face(IM,p,q,o(q),o(p));face(IM,q,r,o(r),o(q));face(IM,s,p,o(p),o(s));face(ID,p,q,r,s);if(j===4||j===7)face(T1,...[p,q,r,s].map(v=>[v[0]*1.112,v[1]*1.112,ZC+(v[2]-ZC)*1.112]))}
  let c=[C(a),S(a)];loft(tile(25*c[0],25*c[1],37.6,3.6,3,.6,a),tile(21*c[0],21*c[1],46,2.6,2.4,.5,a),IM,IL)}
 let z=ZC+21.4*S(1.4)*1.06+1;lathe(0,0,[[5.4,z-1.4],[6.6,z],[6.6,z+2.6],[4.6,z+4],[3,z+4]],k=>k===1?T1:IL,20);cyl(0,0,z+4,2.4,df?2:5,IM,12,IL);if(!df){cyl(0,0,z+9,3.2,1.4,IM,12,IL);rod([0,0,z+10],[0,0,z+17],.5,IL,5)}
}
// Dong mach: tu vanh lo xuong tram bom o goc trai, goc phai va hai ben cong
const PUMP=[[-43,43],[43,-43]],ART=PUMP.map(([x,y])=>{let s=Math.sign(x);return [[s*13,-s*13,44],[s*25,-s*25,60],[s*43,-s*43,60],[s*43,-s*43,30]]}),VEN=[[[25,7,42],[36,10,50],[46,20,44],[47,20,24]],[[7,25,42],[10,36,50],[20,46,44],[20,47,24]]]
function pumps(){
 PUMP.forEach(([x,y],i)=>{lathe(x,y,[[13,2.6],[13,7],[11.4,8]],k=>k?PV:PD,28);lathe(x,y,[[10.6,8],[10.6,20],[9.4,22.6],[6,24]],k=>k===0?ZN:IL,28);lathe(x,y,[[11,11],[11,15]],T1,28);lathe(x,y,[[11.2,18.4],[11.2,19.8]],IM,28);lathe(x,y,[[6,24],[6,30],[5,31]],k=>k?IL:T1,20);for(let j=0;j<8;j++){let a=j*PI/4+.2;rod([x+10.6*C(a),y+10.6*S(a),8],[x+10.6*C(a),y+10.6*S(a),20],.7,IM,5)}
  if(df&&i===0){duct([ART[i][0],[-20,20,56],[-30,30,58]],4,IM,{band:T1});return}duct(ART[i],4,IM,{band:T1,step:8})});VEN.forEach(v=>{duct(v,2.8,ID,{fl:IM,step:7,band:0});let e=v[3];cyl(e[0],e[1],22,4,3,IM,14,IL)})
}
// Hai thap giai nhiet lun phia sau
function towers(){for(let [x,y,h] of [[-36,-38,62],[-8,-49,50]]){let H0=df&&x>-20?34:h,pr=[...Array(9)].map((_,k)=>{let t=k/8;return [14.4-7.4*t+4.6*t**3.2,2.6+(h-2.6)*t]}).filter(p=>p[1]<=H0);lathe(x,y,pr,(k,i)=>seed(i,k*3)<.2?SL:SM,24);let [r,z]=pr[pr.length-1];lathe(x,y,[[r+.9,z-4.4],[r+.9,z-1.6]],T1,24);lathe(x,y,[[r+.8,z-1],[r+1,z+1],[r-1,z+1],[r-1.6,z-7]],k=>k===2?INK:CR,24);lathe(x,y,[[r-1.4,z-5],[0,z-5]],df?INK:N3,24);for(let i=0;i<12;i++){let a=i*TAU/12;rod([x+16*C(a),y+16*S(a),2.6],[x+13.6*C(a),y+13.6*S(a),9],.9,PD,5)}}}
function yard(){box(-50,18,2.6,7,9,5.4,OL,.4,0,OD);box(-50,18,8,6,8,.8,OD,.3);for(let i=0;i<3;i++)cyl(49-i*.6,20-7+i*0-12*0+ -1,2.6,.1,.1,ID,6);for(let i=0;i<3;i++){let x=-20+i*6.4;cyl(x,56,2.6,2.7,6.8,GL,14,IM);lathe(x,56,[[2.9,5.4],[2.9,7]],INK,14)}cyl(-16.6,50.6,2.6,2.7,6.8,GL,14,IM);box(54,-14,2.6,7,8,5,OL,.4,0,OD);box(54,-14,7.6,6,7,.8,OD,.3)}
// ---- phan dong: loi dap hai nhip, chop sang chay theo ong ----
const beat=t=>{let g=(c,w)=>Math.exp(-((((t-c+1.5)%1-.5)/w)**2));return g(.12,.055)+.62*g(.34,.06)}
const bez=(p,t)=>{let a=p[0],b=p[1],c=p[1].map((v,m)=>(v+p[2][m])/2),d=p[2],e=p[3],q=t<.5?[a,b,c,t*2]:[c,d,e,t*2-1];return [0,1,2].map(m=>(1-q[3])**2*q[0][m]+2*q[3]*(1-q[3])*q[1][m]+q[3]**2*q[2][m])}
function core(k,L){
 if(df){ball2(11.5,k%7<2?.1:-.5,k,L,-4,[N2,N3,ID]);return}
 let b=beat(k/L),r=R0+b*2.2;ball2(r,b,k,L);lathe(0,0,[[10+b*5,38.7],[0,39]],b>.45?N1:N2,24)
}
function ball2(r,b,k,L,dz=0,[c0,c1,c2]=[N0,N1,N2]){let N=26,M=13,e=[Q*.894,Q*.894,.447];for(let i=0;i<N;i++)for(let j=0;j<M;j++){let at=(a,v)=>[r*C(a)*C(v),r*S(a)*C(v),r*S(v)],A=i*TAU/N,B=A+TAU/N,v=-PI/2+j*PI/M,w=v+PI/M,m=at((A+B)/2,(v+w)/2).map(q=>q/r),d=m[0]*e[0]+m[1]*e[1]+m[2]*e[2];if(d<-.15)continue;let s=S(m[0]*7+k*TAU/L)+S(m[1]*8-k*TAU/L+1)+S(m[2]*9+2*k*TAU/L),q=d*.95+s*.12+b*.2;face(q>1.04?c0:q>.66?c1:c2,...[at(A,v),at(B,v),at(B,w),at(A,w)].map(p=>[p[0],p[1],p[2]+ZC+dz]))}}
function pulse(k,L){if(df)return;for(let [p,i] of [[ART[0],0],[ART[1],1],...VEN.map((v,i)=>[v,i+2])])for(let c of [.12,.34]){let t=((k/L-c+1)%1)/.5;if(t>1)continue;let a=bez(p,min(.94,t)),b=bez(p,min(1,t+.09)),r=i<2?4.35:3.15;rod(a,b,r,c<.2?N1:N2,12)}
 for(let i=0;i<8;i++){let a=i*PI/4+PI/8;if(C(a-DG)<-.4)continue;lamp(43*C(a),43*S(a),31.6,beat(k/L)>.4?N1:N3)}}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=24
 grp(0);plaza();grp(1);towers();base8();grp(2);vessel();grp(3);pumps();yard()
 if(s.phase<1?s.phase>.9:s.step>=0){grp(5);core(k,L);grp(6);pulse(k,L)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);K.scaffold(s.cutZ,59,80)}
})
