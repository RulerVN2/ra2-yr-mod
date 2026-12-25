// Tesla Cannon (2x2 o), phao phong thu cap 3 chung cho ca khoi Xo Viet. Dang theo tranh cua tac gia mod: lo cot be tong vat tam canh, banh rang xoay, thap thep o-liu tan dinh,
// nong quan cuon dong lo loi dien, hai tru Tesla dau dong sau thap. Co do theo Hammer Defense cua Mental Omega (ngang 126, cao 111 px). Thap phao la file rieng, 32 huong.
const K=require('./sovkit'),{U,Q,DG,rib,plate,hazard,lathe,duct,CR,CD,OL,OD}=K,{face,loft,tile,box,cyl,rod,circ,TAU}=U.kit
const {BM,BD,SM,SD,IL,IM,ID,INK,GL,GM,GD,T1,T2,BAR,wall,quad,slab,ball}=K,{PI,sin:S,cos:C,max,min}=Math
const CU=205,CL=206,CK=207,E1=100,E2=101;U.pal[CU]=[178,98,52];U.pal[CL]=[214,140,84];U.pal[CK]=[108,56,28];U.pal[E1]=[150,240,255];U.pal[E2]=[58,170,236]                 // dong, dong sang, dong toi, dien
U.pal[CR]=[156,148,130];U.pal[CD]=[116,110,96]                                                            // be tong sam, tranh mang trang
U.pal[OL]=[150,150,108];U.pal[OD]=[104,104,72]
let df=false
const AP=C(PI/8),HX=22,oct=(z,r)=>circ(0,0,z,r,8,PI/8)
function base(){
 loft(oct(0,43),oct(2.2,42),CD,CR);loft(oct(2.2,39.4),oct(3.6,38.8),SD,CD)
 // lo cot vat: chan be tong, dai mau phe, mu thep
 let r=z=>38-(z-3.6)*.72;loft(oct(3.6,r(3.6)),oct(17.4,r(17.4)),CR,CD)
 loft(oct(17.4,29.6),oct(19.6,28.6),IM,IL)
 for(let i=0;i<8;i++){let P=wall(0,0,i*PI/4,z=>r(z)*AP),w=z=>r(z)*S(PI/8),e=(i+.5)*PI/4
  quad(df&&i===1?ID:T1,P,-w(10)+1.5,w(10)-1.5,9.4,13,.35)                                                                      // dai mau phe chay vong
  if(i%2){slab(OD,P,-5.4,5.4,4.4,15.2,1.1,OL);quad(INK,P,-3.6,3.6,5.4,8.4,1.35);for(let k=0;k<2;k++)quad(IM,P,-3.4,3.4,5.8+k*1.4,6.4+k*1.4,1.6);for(let s of [-1,1])for(let z of [9.4,13.6])quad(BAR,P,s*4.4-.4,s*4.4+.4,z,z+.8,1.3);quad(df&&i===1?ID:T1,P,-5.4,5.4,9.6,12.8,1.25)}
  else{slab(IM,P,-4.6,4.6,4,8.2,1.2,IL);hazard(P,-10,10,4.2,6.8,.5);slab(ID,P,-3.4,3.4,3.8,14.4,1.4,IM);quad(OL,P,-2.6,2.6,4.4,13.6,1.7);quad(INK,P,.9,1.8,8.2,9.8,2)}
  // go thep om canh, dinh tan
  rod([r(4)*C(e),r(4)*S(e),4],[r(17)*C(e),r(17)*S(e),17.2],1.15,i%2?IM:SM,6)}
 // bon chan chong o bon goc nen
 for(let i=0;i<4;i++){let a=DG+i*PI/2,c=C(a),s=S(a),L=(d,w,z,h)=>[[c*d-s*w,s*d+c*w,z],[c*d+s*w,s*d-c*w,z],[c*h+s*w,s*h-c*w,z],[c*h-s*w,s*h+c*w,z]]
  loft(L(28,8.6,2.2,49),L(28,8,5.6,47.6),ID,IM);loft(L(24,6.6,5.6,44.6),L(24,5,17.6,31.5),OD,OL);loft(L(39,7.2,5.6,46.6),L(39.4,5.6,8.4,45),IM,IL)
  for(let k of [-1,1])cyl(c*44-s*k*6.2,s*44+c*k*6.2,5.6,1.3,1.4,BAR,8,IL)}
 // banh rang xoay
 cyl(0,0,19.6,25,2.6,ID,32,IM);for(let i=0;i<26;i++){let a=i*TAU/26;box(26*C(a),26*S(a),19.8,3,3.2,2.2,IL,0,a,IL)}
 if(df){box(14,20,17,9,7,3,ID,.6,.4,INK);rod([22,4,19],[33,10,14],1.2,ID,5)}
 // cap dien tu bien ap vao be xoay
 duct([[-34,12,5],[-31,14,16],[-24,10,20]],1.7,CU,{fl:CK,step:4});duct([[12,-34,5],[14,-31,16],[10,-24,20]],1.7,CU,{fl:CK,step:4})
}
// Thap phao: nong theo +x cua thap. h: goc quay
function turret(h){
 let f=[C(h),S(h)],r=[-S(h),C(h)],P=(x,y,z)=>[x*f[0]+y*r[0],x*f[1]+y*r[1],HX+z]
 let B=(x0,x1,y0,y1,z0,z1,c,cap=c,sh=0)=>{let q=(z,e)=>[[x0+e,y0+e],[x1-e,y0+e],[x1-e,y1-e],[x0+e,y1-e]].map(([u,v])=>P(u,v,z));loft(q(z0,0),q(z1,sh),c,cap)}
 let side=(s,pts,y0,y1,c,cap=c)=>loft(pts.map(([x,z])=>P(x,s*y0,z)),pts.map(([x,z])=>P(x,s*y1,z)),c,cap)                      // tam dung cat theo hinh nhin ngang
 let on=(s,pts,y,c)=>face(c,...pts.map(([x,z])=>P(x,s*y,z)))
 cyl(0,0,HX,22.5,2,ID,32,IM);cyl(0,0,HX+2,20.5,1.4,IL,32,IM)
 // than giua va dau thap
 B(-23,3,-12,12,3,18.4,OD,OL,1.4);B(-19,-3,-7.6,7.6,18.4,20,ID,IM,.6)
 // hai ma thap vat goc om hai ben nong
 for(let s of [-1,1]){
  let hull=[[-19,3],[17,3],[20,7],[11,16.4],[4,20.4],[-14,20.4],[-19,15]];side(s,hull,9,18.6,OD,OL)
  let top=[[-19,3],[17,3],[20,7],[11,16.4],[4,20.4],[-14,20.4],[-19,15]].map(([x,z])=>[x*.86-.4,3.4+(z-3)*.8]);side(s,top,18.6,20.6,OL,OL)
  on(s,[[1.4,16],[6.4,14.6],[11,5],[6.4,5]],20.8,T1);on(s,[[-15.4,6],[-15.4,9.4],[1,9.4],[2.6,6]],20.8,T1)                            // vach mau phe gay khuc nhu tranh
  on(s,[[-13,11.2],[-13,15.4],[-6.4,15.4],[-6.4,11.2]],20.8,ID);on(s,[[-12.2,12],[-12.2,14.7],[-7.2,14.7],[-7.2,12]],21,OL)
  for(let [x,z] of [[-15,4.4],[-6,4.4],[3,4.4],[12,4.6],[-15,16],[-3,16],[15.6,7.4]])rod(P(x,s*20.4,z),P(x,s*21.3,z),.55,BAR,5)
  loft([P(6,s*10,20.2),P(-12,s*10,20.6),P(-12,s*17.4,20.6),P(4,s*17.4,20.6)],[P(4.6,s*11,21.8),P(-10.8,s*11,21.8),P(-10.8,s*16.4,21.8),P(3,s*16.4,21.8)],T1,T2)
 }
 // khoi doi trong va hai tru Tesla
 B(-34,-18,-16.6,16.6,3.4,15.6,OD,OL,1.4);B(-34.7,-32,-14.4,14.4,6.6,10,T1,T1);for(let y of [-9.4,0,9.4])B(-35.2,-33,y-1.1,y+1.1,4,14.4,IM,IL)
 for(let s of [-1,1]){let [x,y]=P(-26,s*9.6,0),z=HX+15.4;cyl(x,y,z,6,3,ID,16,IM,5);lathe(x,y,[[2.9,z+3],[2.6,z+20]],k=>E2,12)
  for(let i=0;i<4;i++){let q=5.6-i*.5,h=z+4+i*4.3;cyl(x,y,h,q,1.9,i%2?CU:CU,16,CL,q-.5)}
  cyl(x,y,z+20,3,2.4,IM,12,IL);ball(x,y,z+25.2,3.7,CU,CL)
  rod(P(-26,s*15,16),P(-22,s*16.5,19),1,CK,5)}
 // nong: d doc truc, v len, y ngang; nang 13 do
 let el=.23,ce=C(el),se=S(el),G=(d,y=0,v=0)=>P(d*ce-v*se,y,12.6+d*se+v*ce),bar=(d0,d1,q0,c,n=16,cap=c,q1=q0)=>{let at=(d,q)=>Array.from({length:n},(_,i)=>G(d,q*C(i*TAU/n),q*S(i*TAU/n)));loft(at(d0,q0),at(d1,q1),c,cap)}
 rod(P(4,-10,12.6),P(4,10,12.6),5,ID,14)                                                                                            // truc nang
 bar(-4,14,7.6,IM,18,IM);bar(8,11,8.6,T1,18,T1);bar(14,17,8.4,IL,18,ID)
 bar(17,43,4.7,E2,14);bar(17.6,42.4,5.1,E1,14)                                                                                       // loi dien nam giua cuon dong
 for(let i=0;i<7;i++){let d=18.4+i*3.7;bar(d,d+1.7,7.3-i*.12,i%3===2?IM:CU,18,i%3===2?ID:CK)}
 for(let i=0;i<4;i++){let a=PI/4+i*PI/2,y=8.4*C(a),v=8.4*S(a);rod(G(14,y,v),G(45,y*.9,v*.9),1,CU,6);for(let d of [19,30.5,42])rod(G(d-1.2,y*.95,v*.95),G(d+1.2,y*.95,v*.95),1.8,ID,7)}
 bar(43,46,6.6,IL,18,IM);bar(46,51,5.6,ID,18,ID);bar(51,58,7.2,IM,18,ID,7);bar(52.6,54.4,7.7,CU,18,CU)
 {let n=16,at=(d,q)=>Array.from({length:n},(_,i)=>G(d,q*C(i*TAU/n),q*S(i*TAU/n)));face(IL,...at(58.1,7));face(INK,...at(58.3,5.3));face(E2,...at(58.45,2.4))}
 for(let i=0;i<4;i++){let a=i*PI/2+PI/4,c=C(a),s=S(a),q=(d,u,w)=>G(d,c*u-s*w,s*u+c*w),bx=(d,u0,u1,w)=>[q(d,u0,-w),q(d,u0,w),q(d,u1,w),q(d,u1,-w)];loft(bx(53,6.4,9.2,1.7),bx(60,6.2,8.8,1.6),CU,CL);loft(bx(60,6.2,8.8,1.6),bx(65,4.8,6.6,1.2),CU,CL)}   // bon ngam phong dien
}
// step < 0: be; step = k: thap huong k (0 = len tren man hinh, nguoc chieu kim). Dang xay: ca be va thap (huong bac cua game, 28) moc dan len
U.scene((s,grp)=>{df=s.df;if(s.step<0||s.phase<1||global.FLAK_ALL){grp(0);loft(tile(0,0,0,1,1),tile(0,0,.1,1,1),CD,CD);grp(1);base()}
 if(s.phase===1&&s.step>=0){grp(5);turret(-3*PI/4-s.step*TAU/32)}else if(s.phase<1){grp(2);turret(-3*PI/4-28*TAU/32);if(s.phase>.08&&s.phase<.86){grp(8);K.scaffold(s.cutZ,37,58)}}})
