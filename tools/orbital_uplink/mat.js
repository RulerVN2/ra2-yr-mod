// Vat lieu va chi tiet dung chung cho nha phe My: xam trung tinh, tuong vat, tru chong, cua chong no.
// Mau dat vao cac o ma buoc xuat hinh khong bao gio chon (106-111, 168-175, tu 204 tro len).
const U=require('./uplink'),{face,loft,tile,box,bevel,circ,cyl,ring,rod,TAU}=U.kit,{PI,sin:S,cos:C}=Math
const M={CL:106,CM:107,CD:108,SL:109,SM:110,SD:111,INK:168,AMB:169,CYA:170,CYD:171,HAZ:172,RED:173,BONE:174,OLV:175,CYM:204,HOT:205,LAVA:206,EMB:207,DIM:208,SEA:209,SEB:210,T1:19,T2:21}
const RGB={CL:[196,194,186],CM:[158,156,149],CD:[112,110,104],SL:[176,180,184],SM:[126,130,134],SD:[78,81,85],INK:[26,27,30],AMB:[246,176,70],CYA:[130,236,248],CYD:[46,52,68],HAZ:[226,172,40],RED:[226,24,18],BONE:[224,222,212],OLV:[158,148,100],
 CYM:[112,120,138],HOT:[255,238,232],LAVA:[255,70,44],EMB:[206,18,12],DIM:[124,4,4],SEA:[36,36,88],SEB:[80,84,200]}
for(let k in RGB)U.pal[M[k]]=RGB[k]
M.gray=t=>212+Math.round(Math.min(1,Math.max(0,t))*15)                               // dai xam 16 bac cho mat cong can chuyen sang toi mem
for(let i=0;i<16;i++)U.pal[212+i]=[52+i*12.4,52+i*12.2,54+i*11.4]
const {CL,CM,CD,SM,SD,INK,HAZ,BONE,T1}=M
// Than nha: chan de, tuong nghieng, mai hat sang, mat noc trung xuong. a0/b0 chan, a1/b1 dinh, r goc vat
function hull(x,y,z0,z1,a0,b0,a1,b1,r,c=CM,roof=CD){
 loft(tile(x,y,z0,a0+2.4,b0+2.4,r+1),tile(x,y,z0+3.4,a0+2,b0+2,r+1),CD,CM)
 loft(tile(x,y,z0+3.4,a0-.6,b0-.6,r),tile(x,y,z1-3,a1+.6,b1+.6,r-1),c)
 loft(tile(x,y,z1-4,a1+2.8,b1+2.8,r),tile(x,y,z1-1,a1+2.8,b1+2.8,r),T1,T1);loft(tile(x,y,z1-1,a1+3.1,b1+3.1,r),tile(x,y,z1,a1+2.9,b1+2.9,r),CL,CL)      // diem mai mau phe, vien sang (MO: mau phe chiem 6-12% nha)
 loft(tile(x,y,z1,a1+2.8,b1+2.8,r),tile(x,y,z1+1.2,a1+1.2,b1+1.2,r-.6),BONE,CM)
 loft(tile(x,y,z1+1.2,a1-1.6,b1-1.6,r-1.4),tile(x,y,z1+1.3,a1-1.6,b1-1.6,r-1.4),roof,roof)
}
// Tru chong: axis 'y' cho tuong quay ra trai man hinh, 'x' cho tuong quay ra phai. w0/w1: vi tri tuong o chan va dinh
function buttress(axis,at,w0,w1,z0,z1,d=2.4,out=4.6){
 const P=axis==='y'?(u,v,z)=>[at+u,v,z]:(u,v,z)=>[v,at+u,z],w=z=>w0+(w1-w0)*(z-z0)/(z1-z0)
 const q=(z,o,e)=>[P(e,w(z)+o,z),P(-e,w(z)+o,z),P(-e,w(z)-2,z),P(e,w(z)-2,z)],m=z0+(z1-z0)*.32
 loft(q(z0,out+.8,d+.3),q(m,out,d),CD,CM);loft(q(m,out-.8,d-.3),q(z1,out*.45,d-.6),CL,CL)
 let s=P(0,w(m+2)+out-.8,m+1.6);box(...s,axis==='y'?d:.9,axis==='y'?.9:d,1.3,SD)
}
// O cua lam gio tren tuong
function louver(axis,at,w,z0,z1,wide=8){
 const a=axis==='y',f=z=>w(z)+.45,P=(u,z)=>a?[at+u,f(z),z]:[f(z),at+u,z]
 face(INK,P(-wide/2,z0),P(wide/2,z0),P(wide/2,z1),P(-wide/2,z1))
 for(let z=z0+.6;z<z1-.4;z+=1.9){let p=P(0,z);p[a?1:0]+=.4;box(...p,a?wide-.6:1,a?1:wide-.6,.8,SM)}
}
// Dai cua so sang/toi: n o, lit(i) tra ve mau
function windows(axis,a0,a1,f,z0,z1,n,lit){
 const P=(u,z,o=0)=>axis==='y'?[u,f(z)+o,z]:[f(z)+o,u,z],w=(a1-a0)/n
 face(INK,P(a0-1,z0-.8,.3),P(a1+1,z0-.8,.3),P(a1+1,z1+.8,.3),P(a0-1,z1+.8,.3))
 for(let i=0;i<n;i++)face(lit(i),P(a0+i*w+.5,z0,.7),P(a0+(i+1)*w-.5,z0,.7),P(a0+(i+1)*w-.5,z1,.7),P(a0+i*w+.5,z1,.7))
}
// Cua chong no quay ra trai man hinh: x tam, y0 trong, y1 mat ngoai, hw nua be rong, h chieu cao, ry: chan doc
function portal(x,y0,y1,hw,h,ry,light,z0=2.8){
 for(let s of [-1,1]){let X=x+s*(hw+3.4)
  loft(tile(X,(y0+y1)/2,z0,3.8,(y1-y0)/2+.8,1.2),tile(X,(y0+y1)/2-1,z0+h,2.9,(y1-y0)/2-1,1),CL,CL)
  box(X,y1-.3,z0+2,4.6,1,3.4,SD);face(T1,[X-2,y1+.45,z0+h*.42],[X+2,y1+.45,z0+h*.42],[X+1.8,y1-.6,z0+h*.8],[X-1.8,y1-.6,z0+h*.8])
  for(let k=0;k<4;k++)box(x+s*(hw-.4),y1-1.6,z0+.6+k*3,1,.7,1.5,k%2?INK:HAZ)
 }
 let b=y0+1.4;face(INK,[x-hw,b,z0],[x+hw,b,z0],[x+hw,b,z0+h-2],[x-hw,b,z0+h-2])
 box(x,b+.5,z0,hw*2-3,.8,h-4.6,light);for(let i=-1;i<=1;i++)box(x+i*hw*.62,b+1.1,z0,1,.7,h-4,SD);box(x,b+1,z0+h*.42,hw*2-3,.6,.9,SD)
 loft(tile(x,(y0+y1)/2,z0+h-2.4,hw+7.4,(y1-y0)/2+.6,1),tile(x,(y0+y1)/2-.8,z0+h+2.6,hw+6.2,(y1-y0)/2-.6,1),CM,BONE)
 let n=Math.floor(hw/1.35);for(let i=-n+1;i<n;i++)face(i%2?HAZ:INK,[x+i*2.6-1.3,y1+.3,z0+h-1.8],[x+i*2.6+1.3,y1+.3,z0+h-1.8],[x+i*2.6+2,y1-.2,z0+h+.6],[x+i*2.6-.6,y1-.2,z0+h+.6])
 let m=5,l=(ry-y1)/m;for(let i=0;i<m;i++)box(x,y1+(i+.5)*l,z0-.1,hw*2,l+.05,3.2-i*.62,i%2?CL:SD)
 for(let s of [-1,1]){let X=x+s*(hw+.6);loft([[X+1.3,ry,z0],[X-1.3,ry,z0],[X-1.3,y1,z0],[X+1.3,y1,z0]],[[X+1.3,ry-.2,z0+1.2],[X-1.3,ry-.2,z0+1.2],[X-1.3,y1,z0+4.6],[X+1.3,y1,z0+4.6]],CM,HAZ)}
}
// Hang dinh tan sang chay quanh chan de
function rivets(axis,a0,a1,w,z,step=4.6){for(let u=a0;u<=a1;u+=step)axis==='y'?rod([u,w-.3,z],[u,w+.8,z],.8,BONE,6):rod([w-.3,u,z],[w+.8,u,z],.8,CL,6)}
module.exports={...M,hull,buttress,louver,windows,portal,rivets}
