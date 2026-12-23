// Vat lieu va chi tiet dung chung cho nha Soviet: gach nau hong, da vang nau, sat den, dong vang, do mau phe.
// Can SC.warm trong build.js de buoc xuat hinh duoc dung dai gach hong cua bang mau, va vanilla_grade.py --warm.
const U=require('./uplink'),{face,loft,tile,box,cyl,rod,circ,TAU}=U.kit,{PI,sin:S,cos:C,abs,min,max}=Math
const M={BAR:225,BL:226,BM:227,BD:228,SL:229,SM:230,SD:231,IL:232,IM:233,ID:234,INK:235,GL:236,GM:237,GD:238,PV:239,LIT:240,E0:241,E1:242,E2:243,E3:244,AMB:245,HOT:246,PD:247,T1:17,T2:21}
const RGB={BAR:[196,196,196],BL:[246,208,188],BM:[198,152,132],BD:[156,110,92],SL:[210,186,152],SM:[168,142,112],SD:[112,96,68],IL:[158,158,158],IM:[118,118,118],ID:[72,72,72],INK:[26,24,22],GL:[255,220,120],GM:[222,164,62],GD:[140,96,36],PV:[206,204,178],PD:[156,154,130],
 LIT:[255,196,92],E0:[255,255,255],E1:[204,206,255],E2:[140,146,232],E3:[92,96,176],AMB:[250,150,40],HOT:[255,236,180]}
for(let k in RGB)U.pal[M[k]]=RGB[k]
const {BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,LIT,T1,T2}=M
// Mat tuong: goc nhin ra `ang`, cach tam d(z). P(u,z,o): u chay ngang, o nhoi ra ngoai
const wall=(cx,cy,ang,d)=>(u,z,o=0)=>{let q=(typeof d==='function'?d(z):d)+o,c=C(ang),s=S(ang);return [cx+q*c-u*s,cy+q*s+u*c,z]}
const quad=(c,P,u0,u1,z0,z1,o)=>face(c,P(u0,z0,o),P(u1,z0,o),P(u1,z1,o),P(u0,z1,o))
// Khoi nhoi tren mat tuong
function slab(c,P,u0,u1,z0,z1,o,cap=c){
 let a=[P(u0,z0,-.5),P(u1,z0,-.5),P(u1,z0,o),P(u0,z0,o)],b=[P(u0,z1,-.5),P(u1,z1,-.5),P(u1,z1,o),P(u0,z1,o)];loft(a,b,c,cap)
}
// Day cua so co khung da, tru gach o giua; lit(i) quyet dinh den
function windows(P,u0,u1,z0,z1,n,lit,{arch=0,pil=BM,frame=BL}={}){
 let w=(u1-u0)/n
 for(let i=0;i<=n;i++)slab(pil,P,u0+i*w-.75,u0+i*w+.75,z0-2,z1+2,.95)
 for(let i=0;i<n;i++){let a=u0+i*w+1.5,b=u0+(i+1)*w-1.5,m=(a+b)/2,L=lit(i)
  slab(frame,P,a-.3,b+.3,z0-1.2,z0-.2,1.2);quad(INK,P,a,b,z0,z1,.2)
  if(arch)face(INK,P(a,z1,.2),P(b,z1,.2),P(m+(b-a)*.28,z1+arch*.75,.2),P(m,z1+arch,.2),P(m-(b-a)*.28,z1+arch*.75,.2))
  if(L){quad(LIT,P,a+.35,b-.35,z0+.4,z1-.2,.4);quad(INK,P,m-.25,m+.25,z0,z1,.6)}else quad(ID,P,a+.4,b-.4,z0+(z1-z0)*.45,z1-.4,.4)
  if(!arch)slab(frame,P,a-.3,b+.3,z1+.1,z1+.9,1)}
}
// Hang gach ngang (mach vua) cho tuong tron
function courses(P,u0,u1,z0,z1,step,c=SD){for(let z=z0;z<z1;z+=step)quad(c,P,u0,u1,z,z+.42,.12)}
// Dai go phao quanh khoi chu nhat vat goc
function band(x,y,z,a,b,r,h,c,cap=c){loft(tile(x,y,z,a,b,r),tile(x,y,z+h,a,b,r),c,cap)}
// Rang tuong thanh Kremlin (duoi en)
function merlons(P,u0,u1,z,n,h=4){let w=(u1-u0)/n
 for(let i=0;i<n;i++){let a=u0+i*w+.5,b=u0+(i+1)*w-.7,m=(a+b)/2,f=(o)=>[P(a,z,o),P(b,z,o),P(b,z+h,o),P(m,z+h*.55,o),P(a,z+h,o)];let p=f(-1.2),q=f(.3)
  for(let k=0;k<5;k++){let j=(k+1)%5;face(k===2||k===3?BL:BM,p[k],p[j],q[j],q[k])}face(BM,q[0],q[1],q[3]);face(BM,q[1],q[2],q[3]);face(BM,q[0],q[3],q[4]);face(BD,p[0],p[1],p[3]);face(BD,p[1],p[2],p[3]);face(BD,p[0],p[3],p[4])}
}
// Sao nam canh, noi khoi, tren mat phang do e1,e2 tao thanh
function star(c,e1,e2,r,col,rim=GL){
 let n=[e1[1]*e2[2]-e1[2]*e2[1],e1[2]*e2[0]-e1[0]*e2[2],e1[0]*e2[1]-e1[1]*e2[0]],at=(q,a,o)=>c.map((v,i)=>v+q*(C(a)*e1[i]+S(a)*e2[i])+o*n[i])
 for(let s of [1.25,1]){let k=s>1?rim:col,o=s>1?0:.5;for(let g of [1,-1])for(let i=0;i<10;i++){let q=j=>at(j%2?r*s*.42:r*s,PI/2+j*PI/5,g*o);face(k,q(i),q(i+1),at(0,0,g*(o+r*.18)))}}
}
// Cuon Tesla: tru su, vong sat, cau dien
function coil(x,y,z,k=1,dead=false){
 cyl(x,y,z,4.6*k,2.4*k,ID,16,IM);cyl(x,y,z+2.4*k,2.1*k,16*k,IM,12,IM,1.5*k)
 for(let i=0;i<4;i++){let r=(4.7-i*.62)*k,h=z+(4.2+i*3.5)*k;cyl(x,y,h,r,1.1*k,i%2?IL:GM,18,i%2?IL:GL);cyl(x,y,h+1.1*k,r*.7,.7*k,INK,14)}
 ball(x,y,z+(20.5*k),3.5*k,dead?ID:IL,dead?INK:M.E1)
}
function ball(x,y,z,r,c,hi=c){let N=14,K=7;for(let j=0;j<N;j++)for(let i=0;i<K;i++){let a=j*TAU/N,b=a+TAU/N,v=-PI/2+i*PI/K,w=v+PI/K,at=(a,q)=>[x+r*C(a)*C(q),y+r*S(a)*C(q),z+r*S(q)];face(v>.3&&a>.3&&a<2?hi:c,at(a,v),at(b,v),at(b,w),at(a,w))}}
module.exports={...M,wall,quad,slab,windows,courses,band,merlons,star,coil,ball}
