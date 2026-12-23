// Field Bunker, 2x2 o: ham be tong duc san do cau tha xuong. Cung khuon voi module trong san Commissariat.
// Bon trang thai cua cong trinh co linh vao: trong, hong, co linh, co linh va hong. s.step >= 0 nghia la co linh.
const U=require('./uplink'),{face,loft,tile,box,cyl,rod,circ,TAU}=U.kit,{PI,sin:S,cos:C}=Math,V=require('./soviet')
const {wall,quad,slab,star,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,PV,PD,LIT,T1,T2}=V,OL=248,OD=249
U.pal[OL]=[142,142,102];U.pal[OD]=[74,78,52]
let df=false,occ=false
const o=(z,r)=>circ(0,0,z,r,8,PI/8),AP=C(PI/8),RW=z=>(26-.26*(z-3))*AP
function base(){
 loft(tile(0,0,0,29,29,9),tile(0,0,1.4,28.4,28.4,8.6),SD,SD)
 for(let i=0;i<8;i++){let a=i*PI/4,P=wall(0,0,a,()=>26*AP);if(i%2===0)slab(PD,P,-6,6,1.4,3.2,3.2,PV)}              // tam de chong lun
}
function body(){
 loft(o(1.4,26.6),o(3,26.6),ID,IM);loft(o(3,26),o(13,23.4),PD,PV);loft(o(13,23.4),o(17.4,22.2),INK,INK)            // than, khe ban chay quanh
 loft(o(17.4,24.6),o(20.6,24),PD,PV);loft(o(20.6,23.2),o(25.6,14),OL,OL);loft(o(25.6,14),o(27,12.4),ID,IM)           // vanh mai, mai vat, nap thep
 for(let i=0;i<8;i++){let a=i*PI/4,P=wall(0,0,a,RW),R=wall(0,0,a,()=>24.6*AP)
  for(let s of [-1,1])slab(PD,P,s*8.6-1.5,s*8.6+1.5,3,17.4,.9,PV);slab(PV,P,-8,8,11.6,13,1.4,PV)                                   // tru, be ty sung
  quad(INK,P,-7,7,13,17.2,.1);if(occ&&!(df&&i%3===0))quad(LIT,P,-6,6,14.2,16.2,.3)
  if(i%2===0)quad(T1,R,-8,8,17.8,20.4,.35);else for(let k=-2;k<=2;k++)quad(k%2?GD:INK,R,k*2.6-1.3,k*2.6+1.3,18.4,19.8,.3)
  if(occ){let q=(u,z,t)=>P(u,z,t);rod(q(-1.2,14.6,-1),q(-1.2,14.6,5.8),.72,ID,6);rod(q(-1.2,14.6,5.8),q(-1.2,14.6,7),1,INK,6);let h=q(1.9,15.2,-.4);cyl(h[0],h[1],14,1.9,1.9,OL,8,OD)}      // nong sung va mu linh
 }
 for(let [i,u0,u1,t0,t1] of [[0,-7,-1,.05,.5],[1,-2,6,.35,.95],[2,1,7,.05,.45],[1,-8,-4,.05,.4],[7,-2,5,.2,.7],[3,-5,2,.3,.8]]){let c=23.2*AP,d=14*AP,P=wall(0,0,i*PI/4,z=>c+(d-c)*(z-20.6)/5);quad(OD,P,u0,u1*.9,20.6+5*t0,20.6+5*t1,.15)}      // mang ngoi trang tren mai vat
 let P=wall(0,0,0,RW);slab(ID,P,-4.6,4.6,3,11.2,1.2,IM);quad(IM,P,-3.8,3.8,3.6,10.6,1.35);quad(ID,P,-.3,.3,3.6,10.6,1.5);quad(GM,P,1.4,2.8,6.6,7.6,1.6)     // cua thep
 star([0,0,27.2],[C(-.3),S(-.3),0],[-S(-.3),C(-.3),0],6.2,T1,GL)
 for(let i=0;i<4;i++){let a=PI/4+i*PI/2,x=17.6*C(a),y=17.6*S(a);cyl(x,y,22.6,2,1.4,ID,10,IM);rod([x-1.3,y,24],[x,y,26],.45,GM,5);rod([x+1.3,y,24],[x,y,26],.45,GM,5)}                        // bon tai cau
 if(!df){rod([-9,-9,25],[-9,-9,46],.5,IM,5);rod([-9,-9,46],[-9.4,-8.6,50],.35,T1,5)}else rod([-9,-9,25],[-3,-12,33],.5,ID,5)                                         // ang-ten
 cyl(8,-9,24.4,2.4,4.2,IM,12,ID);box(9.6,-7.4,28.6,2,4,2,ID,.3,0,IM)                                                                           // kinh ngam
}
function bags(){
 let bag=(x,y,z,l)=>loft(tile(x,y,z,l?3:1.9,l?1.9:3,1),tile(x,y,z+2.4,l?2.5:1.4,l?1.4:2.5,.8),SL,SM)
 for(let j=0;j<2;j++)for(let i=0;i<4-j;i++){if(df&&(i+j)%3===2)continue;bag(8+i*5.6+j*2.8,27.6-j*.4,1.4+j*2.3,true);bag(27.6-j*.4,10+i*5.6+j*2.8,1.4+j*2.3,false)}
 box(-20,26.6,1.4,8,4.6,4.4,OL,.4,0,OD);cyl(-27,25.6,1.4,2.2,5.6,OD,12,OL);box(27,-19,1.4,4.4,8,3.6,OL,.4,0,OD)
}
U.scene((s,grp)=>{df=s.df;occ=s.step>=0&&s.phase>=1;grp(0);base();grp(1);body();grp(3);bags()})
