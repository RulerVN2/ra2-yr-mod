// Orbital Uplink: canh 3D dung bang code, xuat thanh sprite cong trinh RA2 (2x2 o).
// Cong cu hinh khoi va do bong dung chung cach voi tools/airforce_hq/hq.js.
const pal=require('../airforce_hq/unitt.json').slice()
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
 loft(at(0),at(z),105,103)
 for(let l of cracks)for(let i=1;i<l.length;i++)rod([...l[i-1],z-.25],[...l[i],z-.25],.42,104,4)
}
const LIVE=5                                         // nhom tu day tro len la phan chuyen dong
function base(){
 group=0
 concrete([[41,33],[34,41],[14,41],[9,38],[-6,38],[-12,41],[-31,41],[-40,33],[-41,-28],[-30,-40],[28,-41],[39,-33],[39,-12],[41,-6],[41,14],[38,19]],2.6,
  [[[41,8],[33,10],[30,2],[20,0],[8,3],[0,-2]],[[6,38],[4,30],[8,24],[2,14],[3,4]],[[33,10],[36,20],[31,30]],[[4,30],[-6,29],[-9,38]],[[20,0],[22,-6],[30,-10],[40,-9]],[[8,24],[20,33],[22,41]]])
 for(let [x,y] of [[36,0],[0,36],[36,22],[22,36]]){box(x,y,2.8,3,3,1,58,.8);box(x,y,3.8,1.8,1.8,.3,df?55:182)}
 for(let i=-1;i<=1;i++)for(let [x,y,a,b] of [[37.6,i*9-14,1.5,6],[i*9-14,37.6,6,1.5]])box(x,y,2.9,a,b,.2,182)
}
function hall(){                                     // nha may phia sau, noi hai cum
 group=1
 bevel(-20,-20,2.8,38,38,5,54,4);bevel(-20,-20,7.8,35,35,11,88,4);box(-20,-20,17,35.4,35.4,2.4,54,4);for(let i of [-1,1]){box(-20+i*9,-2.6,16.6,7,1.4,3,19);box(-2.6,-20+i*9,16.6,1.4,7,3,19)};bevel(-20,-20,19.4,35,35,3,83,4)
 for(let i=-1;i<=1;i++){box(-20+i*9,-2.2,9,6.4,1,6,58);box(-2.2,-20+i*9,9,1,6.4,6,58);for(let z=10;z<15;z+=1.7){box(-20+i*9,-1.6,z,6,.8,.7,48);box(-1.6,-20+i*9,z,.8,6,.7,48)}}
 fan(-28,-28,22.4,6);box(-12,-30,22.4,9,7,4,86,1);box(-30,-12,22.4,7,9,4,86,1)
 for(let i=0;i<4;i++){box(-15+i*2.4,-30,26.4,1.3,6,.5,57)}
}
const TX=-22,TY=21                                   // cot phat len quy dao, ben trai man hinh
function tower(){
 group=2
 cyl(TX,TY,2.8,17,4,54,8,86);cyl(TX,TY,6.8,14.5,9,88,8,82,12.5);cyl(TX,TY,15.2,13,2.2,19,8)
 for(let i=0;i<8;i++){                               // tu dien bao quanh chan cot
  let a=i*PI/4+PI/8,x=TX+13.4*C(a),y=TY+13.4*S(a);cyl(x,y,6.8,2.3,13,i%2?20:84,10,36);cyl(x,y,19.8,1.5,1.4,df?57:100,8)
 }
 cyl(TX,TY,17.4,8.6,8,86,12,83,6);cyl(TX,TY,25.4,5.2,47,55,12,55,3.2)
 for(let z of [30,42,54,66])ring(TX,TY,z,7.6-(z-30)*.05,3,2.2,87,83,57,20)
 for(let i=0;i<3;i++){let a=i*TAU/3+.5;pipe([[TX+9*C(a),TY+9*S(a),24],[TX+6*C(a),TY+6*S(a),50],[TX+4*C(a),TY+4*S(a),72]],.75,40)}
 cyl(TX,TY,72.4,7.4,2.6,54,16,83);cyl(TX,TY,75,6.8,3.4,19,16,17);cyl(TX,TY,78.4,5,2,84,16,36,3.5)
 if(!df)rod([TX,TY,80],[TX,TY,97],.75,38);else rod([TX,TY,80],[TX+4,TY-2,88],.75,42)
 ring(TX,TY,df?82:86,4.6,3.4,1.1,41,36,57,18);ring(TX,TY,df?84:91,3.2,2.1,1,41,36,57,18)
}
const GX=21,GY=21
function bunker(){                                   // phong dieu khien, dia chieu qua dia cau
 group=3
 bevel(GX,GY,2.8,31,31,4,54,6);bevel(GX,GY,6.8,28,28,7.5,87,6);box(GX,GY,13.6,28.3,28.3,1.9,54,6);bevel(GX,GY,15.5,27,27,2.4,83,6)
 for(let i=-1;i<=1;i++){box(GX+14,GY+i*6.4,8.6,.8,4.6,3.4,df?60:(i?195:194));box(GX+i*6.4,GY+14,8.6,4.6,.8,3.4,df?60:(i?195:194))}
 cyl(GX,GY,17.9,9.6,1.6,57,24,50);ring(GX,GY,19.5,9,6.4,1,df?55:100,df?55:100,57,28);cyl(GX,GY,19.4,5,.7,df?59:101,20)
 for(let i=0;i<4;i++){let a=i*PI/2;let x=GX+10.8*C(a),y=GY+10.8*S(a);rod([x,y,18],[x-1.4*C(a),y-1.4*S(a),23],.9,84);}
}
const DX=21,DY=-22
function mount(){                                    // be xoay chao
 group=4
 cyl(DX,DY,2.8,18,4,54,10,86);cyl(DX,DY,6.8,15.6,6,88,10,83,14);cyl(DX,DY,12.8,13,2,19,24,17);cyl(DX,DY,14.8,10,5,54,20,85,8)
 for(let a of [.2,1.77])box(DX+14*C(a),DY+14*S(a),7,5,5,3.4,84,1,a)
}
function dish(k){
 group=5
 let az=PI/4+(df?.5:.5*S(TAU*k/24)),el=df?.32:.74+.05*C(TAU*k/24),c=[DX,DY,43],ax=[C(az)*C(el),S(az)*C(el),S(el)],u=[-S(az),C(az),0],v=cross(ax,u),r0=25.5
 let P=(r,t,o=0)=>{let q=.0125*r*r+o;return c.map((a,i)=>a+r*(C(t)*u[i]+S(t)*v[i])+ax[i]*(q-5))}
 for(let s of [-1,1]){let f=[DX+u[0]*9*s,DY+u[1]*9*s,19.5],g=c.map((a,i)=>a+u[i]*9*s-ax[i]*6);rod(f,g,2.1,s>0?84:87,8)}
 rod([DX,DY,19],c.map((a,i)=>a-ax[i]*7),3.4,56,10)
 let N=32,rr=[.5,6.5,13,19,23.2,r0]
 for(let i=0;i<5;i++)for(let j=0;j<N;j++){
  let a=j*TAU/N,b=(j+1)*TAU/N,seam=j%4===0
  face(i===4?(j%8<4?19:83):i===1&&seam?89:[86,84,85,84][i],P(rr[i],a),P(rr[i],b),P(rr[i+1],b),P(rr[i+1],a))
  face(j%4?55:58,P(rr[i],a,-1.6),P(rr[i],b,-1.6),P(rr[i+1],b,-1.6),P(rr[i+1],a,-1.6))
  if(i===4)face(36,P(r0,a),P(r0,b),P(r0,b,-1.6),P(r0,a,-1.6))
 }
 for(let j=0;j<8;j++)for(let i=1;i<5;i++)rod(P(rr[i],j*TAU/8,.2),P(rr[i+1],j*TAU/8,.2),.32,87,4)
 let tip=c.map((a,i)=>a+ax[i]*19)
 for(let j=0;j<3;j++)rod(P(22,j*TAU/3+PI/2),tip,.8,56,6)
 rod(tip,tip.map((a,i)=>a-ax[i]*4),2.7,20,10);if(!df)rod(tip.map((a,i)=>a-ax[i]*4),tip.map((a,i)=>a-ax[i]*5.6),1.9,100,8)
}
function globe(k){                                   // dia cau ba chieu va ve tinh bay quanh: dau an cua cong trinh
 if(df)return
 group=6
 let c=[GX,GY,35],r=10.6,ph=TAU*k/24,n=28,m=16
 let at=(la,lo,q=r)=>[c[0]+q*C(la)*C(lo),c[1]+q*C(la)*S(lo),c[2]+q*S(la)]
 let land=(la,lo)=>S(2*lo+.6)*C(la*1.7)+.7*S(lo*3-la*2.6+1)+.5*C(la*4+lo)>.42
 for(let i=0;i<m;i++)for(let j=0;j<n;j++){let a=-PI/2+i*PI/m,b=a+PI/m,x=j*TAU/n,y=x+TAU/n;face(land((a+b)/2,(x+y)/2)?100:(i%4===0||j%7===0)?101:102,at(a,x+ph),at(a,y+ph),at(b,y+ph),at(b,x+ph))}
 let o=t=>{let x=16*C(t),y=16*S(t);return [c[0]+x*.92,c[1]+y,c[2]+x*.38]}
 for(let i=0;i<36;i++)if(i%3)rod(o(i*TAU/36),o((i+1)*TAU/36),.42,101,4)
 for(let q=0;q<2;q++){let s=o(-ph+q*PI);box(s[0],s[1],s[2]-1,2.6,2.6,2.4,36);box(s[0],s[1],s[2]-.4,8,1.8,.7,100,0,PI/4)}
}
function pulse(k){                                   // vong nang luong chay len cot
 if(df)return
 group=7
 for(let i=0;i<3;i++){let t=(k/24+i/3)%1;ring(TX,TY,26+t*46,8.4-2*t,6-1.4*t,1.5,100,100,101,22)}
 if(k%12<6)cyl(TX,TY,97,1.5,2.2,200,8);cyl(TX,TY,86.8,2.2,5,k%4<2?100:101,8)
}
function scaffold(cut){
 let top=min(cut+8,84),P=[[-39,-39],[39,-39],[39,39],[-39,39]]
 group=8
 for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=3
  for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n,tt=min(top,46);rod([X,Y,2],[X,Y,tt],.7,182,5);for(let z=14;z<tt;z+=13){rod([X,Y,z],[X2,Y2,z],.55,183,4);if((e+i)%2)rod([X,Y,z-12],[X2,Y2,z],.4,184,4)}}}
 for(let a=0;a<4;a++){let x=TX+11*C(a*PI/2),y=TY+11*S(a*PI/2),X=TX+11*C(a*PI/2+PI/2),Y=TY+11*S(a*PI/2+PI/2);rod([x,y,18],[x,y,top],.6,182,5);for(let z=26;z<top;z+=11){rod([x,y,z],[X,Y,z],.5,183,4)}}
}
function build(phase){
 base();hall();tower();bunker();mount()
 if(step>=0||phase<1){dish(max(0,step));if(phase>=.9||phase===1){globe(max(0,step));if(step>=0)pulse(step)}}
 if(phase<1&&phase>.1&&phase<.9)scaffold(cutZ)
}
const B=Buffer.alloc,GLOW=new Set([98,99,100,101,102,200,6,9,193,194,195].concat(SC.glow||[]))
function render(stage=1,broken=false,k=0,part='all'){
 faces=[];df=broken;step=k;cutZ=stage<1?1+(SC.top||94)*clamp((stage-.1)/.76):1e9;build(stage)
 let color=new Uint8Array(nn),grp=new Uint8Array(nn),bright=new Float32Array(nn),depth=new Float32Array(nn).fill(-1e4),shad=new Float32Array(nn).fill(-1e4)
 const oy=T/2+CY,proj=([x,y,z])=>[(W/2+CX+(x-y)*Q)*ss,(oy+(x+y)*.5*Q-z)*ss,(x+y)*Q+.5*z],sun=([x,y,z])=>[ss*(W/2+CX+(x-y)*Q+z*.59),ss*(oy+(x+y)*Q*.5-z*.165),z]
 let polygons=[]
 for(let [c,b,p,g] of faces){
  if(stage<1&&g===0){let t=clamp(stage/.12);p=p.map(([x,y,z])=>[x,y,z-(1-t)*3])}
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
  let nc=0,sm=0,rm=0,rt=0,r=0,g=0,b=0,live=0,idx=v*W+u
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
   if(c>=16&&c<=31){rm++;rt+=pal[c][0]*L}else{r+=pal[c][0]*L;g+=pal[c][1]*L;b+=pal[c][2]*L}
   nc++
  }
  if(sm>=ss*ss*.44)shadow[idx]=1
  if(nc<ss*ss*.44)continue
  if(part==='live'?live<nc*.5:part==='still'&&live>=nc*.5)continue
  let x=u-W/2,y=v-T/2+22,noise=((x*661+y*10331+x*y*17)&63)/63-.5,team=rm>=nc*.5,mm=max(1,nc-rm),burnt=0;r/=mm;g/=mm;b/=mm
  if(team){r=rt/rm;if(df)g=b=0}
  if(df){
   for(let [X,Y,A,D] of SC.burn||[[-30,-4,8,9],[0,68,12,7],[27,30,9,8],[2,20,11,8],[-24,50,9,7],[36,-6,8,7]]){let a=H((x-X)/A,(y-Y)/D);if(a<1.3)burnt=max(burnt,clamp((1.15-a+noise*.46)*1.3))}
   let m=.78-.67*burnt;r*=m;g*=m;b*=m
   if(burnt>.8&&noise>.32){r=195;g=86;b=16}
  }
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
  if(i>97&&i<112||i>167&&i<176)continue
  let a=pal[i],d=(a[0]-r)**2*.34+(a[1]-g)**2*.45+(a[2]-b)**2*.21
  if(d<d0){i0=i;d0=d}
 }
 for(let i of [6,9,10,11]){
  let a=pal[i],d=(a[0]-r)**2*.34+(a[1]-g)**2*.45+(a[2]-b)**2*.21
  if(d<d0){i0=i;d0=d}
 }
 return lut[key]=i0
}
// scene(fn): thay canh dung bang canh khac (xem armory.js), dung lai bo hinh khoi va do bong
module.exports={render,W,T,pal,sz,scene(f){build=ph=>f({phase:ph,step,df,cutZ},g=>group=g)},kit:{face,loft,tile,box,bevel,circ,cyl,ring,rod,pipe,fan,slab,concrete,clamp,TAU}}
