// Hinh nguon cho cameo Bunker Drop: ham gach vien thep hai tang, dai mau phe, dung dang Battle Bunker cua game nhung tu dung lai tu dau.
// Chi dung cho cameo; trong tran chieu tha dung Battle Bunker goc (Image=NABNKR).
const U=require('./uplink'),{loft,tile,box,cyl,circ,TAU}=U.kit,{PI,sin:S,cos:C}=Math,V=require('./soviet')
const {wall,quad,slab,courses,BL,BM,BD,IL,IM,ID,INK,T1,T2}=V
const o=(z,r)=>circ(0,0,z,r,8,PI/8),AP=C(PI/8),LO=z=>(27-.42*(z-2))*AP,HI=z=>(19.6-.16*(z-19))*AP
function bricks(P,w,z0,z1,step){courses(P,-w,w,z0,z1,step,BD);let r=0;for(let z=z0;z<z1-.5;z+=step,r++)for(let u=-w+(r%2?1.6:3.2);u<w-1;u+=5.2){quad(BD,P,u,u+.5,z,Math.min(z1,z+step),.14);if((r*3+Math.round(u*2)+99)%4===0)quad(BL,P,u+.9,Math.min(w,u+4.6),z+.6,Math.min(z1,z+step-.2),.16)}}
function post(P,s,w,z0,z1,o){slab(ID,P,s*w-1,s*w+1,z0,z1,o,IM)}
U.scene((s,grp)=>{
 grp(0);loft(o(0,31.5),o(2.4,30.6),ID,IM)
 loft(o(2.4,27),o(14.6,21.8),BM,BM);loft(o(14.6,23.4),o(18.4,22.6),T1,T1);loft(o(18.4,19.4),o(21.6,19.2),INK,INK)          // tang duoi, dai mau phe, khe ban
 loft(o(21.6,20.2),o(22.8,20),ID,IM);loft(o(22.8,19),o(31,17.4),BM,BM);loft(o(31,19.4),o(34.6,18.4),IM,IL);loft(o(34.6,14.2),o(34.9,14),BM,BL)          // tang tren, vanh thep, san thuong lat gach
 for(let i=0;i<8;i++){let a=i*PI/4,P=wall(0,0,a,LO),Q=wall(0,0,a,()=>18.2*AP)
  bricks(P,8.6,3.2,14.2,3.1);bricks(Q,6.4,23.2,30.8,2.7);for(let k of [-1,1]){post(P,k,10.3-.2,2.4,14.6,.5);post(Q,k,7.2,22.8,31,.5)}
  if(i%2===0){slab(T1,P,-3.6,3.6,4,10.6,5.4,T1);quad(INK,P,-2.2,2.2,5.4,9.2,5.6)}                                          // o ban mau phe nhoi ra
 }
 for(let i=0;i<4;i++){let a=PI/4+i*PI/2;cyl(16*C(a),16*S(a),34.6,1.5,2.2,ID,8,IL)}                                                    // tai cau
})
