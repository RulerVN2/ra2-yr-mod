// Bo dung hinh khoi va do bong cho nha phe My; moi nha la mot canh rieng: orbital.js, armory.js, laser.js (danh sach trong build.js).
// Cong cu hinh khoi va do bong dung chung cach voi tools/airforce_hq/hq.js.
const pal=require('../airforce_hq/unitt.json').slice(),real=pal.slice()                                   // real: bang mau goc, dung khi SC.warm (nha Soviet can dai gach hong 96-111)
pal[98]=[214,142,52];pal[99]=[250,200,100];pal[100]=[126,240,255];pal[101]=[52,150,226];pal[102]=[24,70,140];pal[103]=[164,157,116];pal[104]=[84,80,54];pal[105]=[92,87,60]   // den am, xanh ba chieu: quy ve bang mau game luc xuat
const {PI,round:R,ceil,floor:F,min,max,sin:S,cos:C,sqrt,abs,hypot:H}=Math,TAU=PI*2,Q=Math.SQRT1_2
const SC=global.SCENE||{},W=SC.W||176,T=SC.T||200,sz=W*T,ss=SC.ss||3,w=W*ss,h=T*ss,nn=w*h,CX=SC.CX||0,CY=SC.CY||30                   // tam nen 2x2 nam duoi tam anh 30 px; thap hon la game cat mat chan de
let faces=[],df=false,step=0,group=0,cutZ=1e9
const clamp=(x,a=0,b=1)=>min(max(x,a),b)
const sub=(a,b)=>a.map((x,i)=>x-b[i]),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],unit=a=>{let m=H(...a);return a.map(x=>x/(m||1))},cross=([x,y,z],[a,b,c])=>[y*c-z*b,z*a-x*c,x*b-y*a]
const eye=unit([Q,Q,.5]),light=unit([-.29,.91,1.38]),halfway=unit(eye.map((v,i)=>v+light[i]))
function face(col,...pts){
 let n=unit(cross(sub(pts[1],pts[0]),sub(pts[2],pts[0])))
 if(H(...n)<.01)return
 if(dot(n,eye)<0)n=n.map(x=>-x)
 let b=.53+.51*max(0,dot(n,light))+.07*n[2]+.14*max(0,n[1])+.38*max(0,dot(n,halfway))**18
 faces.push([col,b,pts,group])
}
const steel=85,white=81,coal=57,black=61,silver=88,blue=19,ice=193,glow=9,gold=182
function loft(p,q,c,cap=c){
 for(let i=0;i<p.length;i++){let j=(i+1)%p.length;face(c,p[i],p[j],q[j],q[i])}
 if(cap)face(cap,...q)
}
function tile(x,y,z,a,b,r=0,ang=0){
 let p=r?[[a-r,b],[-a+r,b],[-a,b-r],[-a,-b+r],[-a+r,-b],[a-r,-b],[a,-b+r],[a,b-r]]:[[a,b],[-a,b],[-a,-b],[a,-b]]
 return p.map(([u,v])=>[x+u*C(ang)-v*S(ang),y+u*S(ang)+v*C(ang),z])
}
function box(x,y,z,a,b,t,c,r=0,ang=0,cap=c){loft(tile(x,y,z,a/2,b/2,r,ang),tile(x,y,z+t,a/2,b/2,r,ang),c,cap)}
function bevel(x,y,z,a,b,t,c,r=2,ang=0,sh=1.4){
 let p=tile(x,y,z,a/2,b/2,r,ang),q=tile(x,y,z+t-1,a/2,b/2,r,ang),u=tile(x,y,z+t,a/2-sh,b/2-sh,max(.2,r-sh*.4),ang)
 loft(p,q,c,0);loft(q,u,c>=16&&c<32?17:white,c)
}
function circ(x,y,z,r,n=32,o=0){return Array.from({length:n},(_,i)=>[x+r*C(i*TAU/n+o),y+r*S(i*TAU/n+o),z])}
function cyl(x,y,z,r,t,c,n=28,cap=c,r2=r){loft(circ(x,y,z,r,n),circ(x,y,z+t,r2,n),c,cap)}
function ring(x,y,z,r,hole,t,c,cap=c,inner=56,n=44){
 let p=circ(x,y,z,r,n),q=circ(x,y,z+t,r,n),a=circ(x,y,z,hole,n),b=circ(x,y,z+t,hole,n)
 loft(p,q,c,0);loft(q,b,cap,0);loft(b,a,inner,0);loft(a,p,coal,0)
}
function rod(p,q,r,c,n=8){
 let dir=unit(sub(q,p)),u=unit(cross(dir,abs(dir[2])>.9?[1,0,0]:[0,0,1])),v=cross(dir,u)
 function at(x){return Array.from({length:n},(_,i)=>x.map((a,j)=>a+r*(u[j]*C(i*TAU/n)+v[j]*S(i*TAU/n))))}
 loft(at(p),at(q),c)
}
function pipe(a,r,c){for(let i=1;i<a.length;i++)rod(a[i-1],a[i],r,c)}
function slab(x,y,z,a,b,t,c){box(x,y,z,a,b,t,c,0,0,86)}
function fan(x,y,z,r){
 cyl(x,y,z,r+.5,1.3,53,22,60);ring(x,y,z+1,r,r-1.3,1.5,45,40)
 for(let i=0;i<8;i++){let a=i*PI/4;box(x+.46*r*C(a),y+.46*r*S(a),z+1.4,r*.7,r*.24,.7,48,0,a+.45)}
 cyl(x,y,z+1.5,r*.24,1.8,46)
}

// Nen be tong o-liu kieu cong trinh goc: vien lom chom, vet nut, khong vien mau
function concrete(pts,z,cracks){
 const at=h=>pts.map(([x,y])=>[x,y,h])
 loft(at(0),at(z),SC.warm?247:105,SC.warm?239:103)
 for(let l of cracks)for(let i=1;i<l.length;i++)rod([...l[i-1],z-.25],[...l[i],z-.25],.42,104,4)
}
const LIVE=5                                         // nhom tu day tro len la phan chuyen dong
let build=()=>{throw Error('chua chon canh, xem build.js')}
const phong=()=>{let k=SC.scale;if(k)faces.forEach(f=>f[2]=f[2].map(p=>p.map(v=>v*k)))}                                  // phong to ca canh
const B=Buffer.alloc,GLOW=new Set([98,99,100,101,102,200,6,9,193,194,195].concat(SC.glow||[]))
function render(stage=1,broken=false,k=0,part='all'){
 faces=[];df=broken;step=k;cutZ=stage<1?1+(SC.top||94)*clamp((stage-.1)/(SC.grow||.76)):1e9;build(stage);phong()
 let color=new Uint8Array(nn),grp=new Uint8Array(nn),bright=new Float32Array(nn),depth=new Float32Array(nn).fill(-1e4),shad=new Float32Array(nn).fill(-1e4)
 const oy=T/2+CY,proj=([x,y,z])=>[(W/2+CX+(x-y)*Q)*ss,(oy+(x+y)*.5*Q-z)*ss,(x+y)*Q+.5*z],sun=([x,y,z])=>[ss*(W/2+CX+(x-y)*Q+z*.59),ss*(oy+(x+y)*Q*.5-z*.165),z]
 let polygons=[]
 for(let [c,b,p,g] of faces){
  if(stage<1&&(g===0||g===9)){let t=clamp(stage/.12);p=p.map(([x,y,z])=>[x,y,z-(1-t)*3])}
  polygons.push([c,b,p,stage<1&&g>0&&g<6?cutZ:1e9,g])
 }
 for(let sh of [1,0]){
  let D=sh?shad:depth
  for(let [col,br,pts,top,g] of polygons){
   if(sh&&g>5&&g<8)continue
   let lo=min(...pts.map(q=>q[2])),hi=max(...pts.map(q=>q[2]));if(lo>top)continue
   let a=pts.map(sh?sun:proj)
   for(let q=1;q+1<a.length;q++){
    let [x0,y0,d0]=a[0],[x1,y1,d1]=a[q],[x2,y2,d2]=a[q+1],l=max(0,ceil(min(x0,x1,x2))),r=min(w-1,F(max(x0,x1,x2))),t=max(0,ceil(min(y0,y1,y2))),u=min(h-1,F(max(y0,y1,y2))),dx=x1-x0,dy=y1-y0,X=x2-x0,Y=y2-y0,det=dx*Y-X*dy
    if(abs(det)<1e-6)continue
    for(let y=t;y<=u;y++)for(let x=l;x<=r;x++){
     let f=((x-x0)*Y-(y-y0)*X)/det,e=((y-y0)*dx-(x-x0)*dy)/det
     if(f<-1e-5||e<-1e-5||f+e>1.00001)continue
     let d=d0+(d1-d0)*f+(d2-d0)*e,i=y*w+x,zz=pts[0][2]+(pts[q][2]-pts[0][2])*f+(pts[q+1][2]-pts[0][2])*e
     if(zz>top||(sh?d<0:(d*.5-(y/ss-oy))<-.002)||d<D[i]-.0001)continue
     D[i]=d;if(!sh){color[i]=top<1e8&&zz>top-2.2&&hi-lo>1?179:col;grp[i]=g;bright[i]=br*(g>0&&g<5?.8+.2*min(1,max(0,zz-3)/14):1)}
    }
   }
  }
 }
 let out=B(sz),shadow=B(sz)
 for(let v=0;v<T;v++)for(let u=0;u<W;u++){
  let nc=0,bib=0,sm=0,rm=0,rt=0,r=0,g=0,b=0,live=0,idx=v*W+u
  for(let j=0;j<ss;j++)for(let i=0;i<ss;i++){
   let x=u*ss+i,y=v*ss+j,p=y*w+x,c=color[p]
   if(shad[p]>0)sm++
   if(!c)continue
   let z=(depth[p]*.5-(y/ss-oy))*.8,shx=R(x+.59*z*ss),shy=R(y+.835*z*ss),L=bright[p]
   if(shy<h&&shx<w&&shad[shy*w+shx]>z+1.6)L*=.73
   let ao=0;for(let d of [5,-5,w*5,-w*5])if(depth[p+d]-depth[p]>3)ao++
   L*=1-.086*ao
   if(SC.ao){let e=0;for(let [i,j] of [[9,0],[-9,0],[0,9],[0,-9],[6,6],[-6,6],[6,-6],[-6,-6]]){let q=p+R(i*ss/3)+R(j*ss/3)*w;if(depth[q]-depth[p]>2&&depth[q]-depth[p]<26)e++}L*=1-SC.ao*e}
   if(GLOW.has(c))L=c===101||c===102?.8+.3*min(1.1,bright[p]):1
   if(grp[p]>=LIVE&&grp[p]<8)live++
   if(grp[p]===9)bib++
   if(c>=16&&c<=31){rm++;rt+=pal[c][0]*L}else{r+=pal[c][0]*L;g+=pal[c][1]*L;b+=pal[c][2]*L}
   nc++
  }
  if(sm>=ss*ss*.44)shadow[idx]=1
  if(nc<ss*ss*.44)continue
  if(part==='live'?live<nc*.5:part==='still'&&live>=nc*.5)continue
  if(SC.bib&&(part==='bib'?bib<nc*.5:part==='body'&&bib>=nc*.5))continue                  // nen cho xe chay len xuat ra file bib rieng, than nha khong de len xe
  let x=u-W/2,y=v-T/2+22,noise=((x*661+y*10331+x*y*17)&63)/63-.5,team=rm>=nc*.5,mm=max(1,nc-rm),burnt=0;r/=mm;g/=mm;b/=mm
  if(team){r=rt/rm;if(df)g=b=0}
  if(df){
   for(let [X,Y,A,D] of SC.burn||[[-30,-4,8,9],[0,68,12,7],[27,30,9,8],[2,20,11,8],[-24,50,9,7],[36,-6,8,7]]){let a=H((x-X)/A,(y-Y)/D);if(a<1.3)burnt=max(burnt,clamp((1.15-a+noise*.46)*1.3))}
   let m=.78-.67*burnt;r*=m;g*=m;b*=m
   if(burnt>.8&&noise>.32){r=195;g=86;b=16}
  }
  if(SC.livePal&&part==='live'){out[idx]=SC.livePal(r,g,b);continue}
  if(team&&burnt<.35)out[idx]=clamp(R(32-r/16),16,31)
  else{if(team&&!(burnt>.8&&noise>.32))r=g=b=30*(1-burnt);let t=noise*7;out[idx]=match(r+t,g+t,b+t)}
 }
 return [out,shadow]
}
let lut=new Uint8Array(1<<18)
function match(r,g,b){
 let key=(clamp(R(r/4),0,63)<<12)+(clamp(R(g/4),0,63)<<6)+clamp(R(b/4),0,63)
 if(lut[key])return lut[key];r=(key>>12)*4;g=((key>>6)&63)*4;b=(key&63)*4
 let i0=0,d0=1e8
 for(let i=32;i<=203;i++){
  if(!SC.warm&&i>97&&i<112||i>167&&i<176)continue
  let a=(SC.warm?real:pal)[i],d=(a[0]-r)**2*.34+(a[1]-g)**2*.45+(a[2]-b)**2*.21
  if(d<d0){i0=i;d0=d}
 }
 for(let i of [6,9,10,11]){
  let a=pal[i],d=(a[0]-r)**2*.34+(a[1]-g)**2*.45+(a[2]-b)**2*.21
  if(d<d0){i0=i;d0=d}
 }
 return lut[key]=i0
}
// scene(fn): dang ky canh dung
module.exports={dump(stage,bad,k){faces=[];df=bad;step=k;cutZ=stage<1?1+(SC.top||94)*clamp((stage-.1)/(SC.grow||.76)):1e9;build(stage);phong();return {cutZ,faces:faces.map(([c,,p,g])=>[c,g,p.map(q=>q.map(v=>+v.toFixed(3)))])}},render,W,T,pal,sz,scene(f){build=ph=>f({phase:ph,step,df,cutZ},g=>group=g)},kit:{face,loft,tile,box,bevel,circ,cyl,ring,rod,pipe,fan,slab,concrete,clamp,TAU}}
