// Original PeaceTrooper rig, isometric renderer and TS SHP writer
const fs=require('fs'),path=require('path'),pal=require('./unitt.json')

const {cos:C,sin:S,sqrt,round:R,ceil,floor:F,min,max,abs,PI,hypot:H}=Math,cl=(x,a=0,b=1)=>min(b,max(a,x))
let Q=5,W=72,N=Q*W,depth=new Float32Array(N*N),col=new Uint8Array(N*N),val=new Float32Array(N*N),sh=new Uint8Array(N*N)
let a=0,c=0,s=0,fall=0,fallSide=0,fallHeight=0
function pos(x,y,z){
 if(fall){
  let u=x*C(fall)-z*S(fall),v=z*C(fall)+x*S(fall)
  x=u+9*S(fall);z=max(.4,v+fallHeight);y+=fallSide*(z-4)*.4
 }
 let X=x*c-y*s,Y=x*s+y*c
 return [X,Y,z]
}
// Oriented ellipsoids in model space, a z-buffer for overlapping equipment.
function ball(x,y,z,rx,ry,rz,k){
 let [X,Y,Z]=pos(x,y,z),u=Q*(W/2+X),v=Q*(W/2+.5*Y-.866*Z),d=.866*Y+.5*Z
 let m=max(rx,ry)*Q+.4,n=(max(rx,ry)*.5+.87*rz)*Q+.4
 let A=(s*s/(rx*rx)+c*c/(ry*ry))*.75+.25/(rz*rz)
 for(let j=max(0,ceil(v-n));j<=min(N-1,F(v+n));j++)for(let i=max(0,ceil(u-m));i<=min(N-1,F(u+m));i++){
  let l=(i-u)/Q,t=(j-v)/Q
  let U=c*l+.5*s*t,V=-s*l+.5*c*t,Z0=-.866*t
  let b=U*.866*s/(rx*rx)+V*.866*c/(ry*ry)+Z0*.5/(rz*rz)
  let h=b*b-A*(U*U/(rx*rx)+V*V/(ry*ry)+Z0*Z0/(rz*rz)-1)
  if(h<0)continue
  let e=(sqrt(h)-b)/A,idx=j*N+i
  if(d+e<=depth[idx])continue
  let dx=(U+.866*s*e)/(rx*rx),dy=(V+.866*c*e)/(ry*ry),dz=(Z0+.5*e)/(rz*rz)
  let lam=(-.47*(dx*c-dy*s)+.31*(dx*s+dy*c)+.81*dz)/H(dx,dy,dz)
  depth[idx]=d+e;col[idx]=k;val[idx]=cl(.77+.44*lam+.16*max(0,lam)**10,.36,1.22)
 }
 let su=u+Q*Z*.15,sv=Q*(W/2+.5*Y-.09*Z)
 let rr=Q*max(rx,ry)
 for(let j=max(0,ceil(sv-rr*.58));j<=min(N-1,F(sv+rr*.58));j++)for(let i=max(0,ceil(su-rr));i<=min(N-1,F(su+rr));i++){
  if((i-su)**2+3*(j-sv)**2<=rr*rr)sh[j*N+i]=1
 }
}
function mix(p,q,f){return p.map((x,i)=>x+(q[i]-x)*f)}
function line(p,q,r,k,rr=r){
 let n=max(1,ceil(H(...p.map((v,i)=>v-q[i]))/max(.35,.55*r)))
 for(let j=0;j<=n;j++){let v=mix(p,q,j/n),w=r+(rr-r)*j/n;ball(...v,w,w,w,k)}
}
let lookup=new Map()
function nearest(r,g,b){
 let key=cl(R(r/4),0,63)*4096+cl(R(g/4),0,63)*64+cl(R(b/4),0,63)
 if(lookup.has(key))return lookup.get(key)
 let m=Infinity,p
 for(let i=32;i<=203;i++){
  if(i===64)i=80
  if(i===96)i=176
  let rgb=pal[i],d=.34*(r-rgb[0])**2+.46*(g-rgb[1])**2+.20*(b-rgb[2])**2
  if(d<m)m=d,p=i
 }
 lookup.set(key,p);return p
}
function result(){
 let sprite=Buffer.alloc(W*W),shade=Buffer.alloc(W*W)
 for(let y=0;y<W;y++)for(let x=0;x<W;x++){
  let r=0,g=0,b=0,n=0,t=0,team=0,h=0,gold=0,hot=0
  for(let j=0;j<Q;j++)for(let i=0;i<Q;i++){
   let index=(y*Q+j)*N+x*Q+i,k=col[index];h+=sh[index]
   if(!k)continue
   let L=val[index]
   if(k>=176&&k<188){L=1;gold++}
   if(k==200||k==201){L=1;hot++}
   if(k>=16&&k<=31){team++;t+=L*pal[k][0];continue}
   n++;r+=L*pal[k][0];g+=L*pal[k][1];b+=L*pal[k][2]
  }
  let l=y*W+x
  if(h>=7)shade[l]=1
  if(n+team<9)continue
  if(team>=n*.8)sprite[l]=cl(R(33-t/(16*team)),16,31)
  else if(gold>=7)sprite[l]=gold>=16?cl(R(181-(g/n-175)*.04),176,185):185
  else if(hot>=5)sprite[l]=hot>=11?200:202
  else{let f=cl((n+team)/20,.5,1)/n,q=v=>cl((255*(v*f/255)**1.45-60)*1.22+56,0,255);r=q(r);g=q(g);b=q(b);if(max(r,g,b)-min(r,g,b)<45){let m=max(r,g,b),k=m>104?(104+(m-104)*.42)/m:1;r*=k;g*=k;b*=k}   // ha trang xuong xam sang, khong choi hon linh goc
   sprite[l]=nearest(r,g,b)}   // tong tram, toi sau nhu sprite goc
 }
 for(let i=0;i<W*W;i++){if(shade[i]&&!sprite[i])sprite[i]=12;shade[i]=0}      // bong den ve lien than nhu bo binh goc
 return [sprite,shade]
}
// Dang chay do theo linh goc: 6 khung moi huong, chan tru lui deu nen khong truot tren dat (xem tools/make_infantry.py)
const FOOT=[[6.4,0],[2,0],[-2.4,0],[-6.8,.5],[-9,2.5],[-1.5,2.9]],BOB=[0,-.6,-1.6]
function knee(A,B,l1,l2){                            // khop goi gap ve truoc
 let d=B.map((v,i)=>v-A[i]),L=min(H(...d),l1+l2-.05),x=(l1*l1-l2*l2+L*L)/(2*L),h=sqrt(max(0,l1*l1-x*x)),m=H(d[0],d[2]),u=[d[0]/m,d[2]/m]
 return [A[0]+u[0]*x-u[1]*h,A[1]+d[1]*x/L,A[2]+u[1]*x+u[0]*h]
}
function soldier(action,dir,j){
 depth.fill(-100);col.fill(0);sh.fill(0)
 a=-PI/2-dir*PI/4;c=C(a);s=S(a)
 let walk=action==='walk',fire=action==='fire',cheer=action==='cheer',idle=action==='idle'||action==='scan',blast=action==='blast',down=action==='die'||action==='fall'||blast
 let ph=j*PI/3,beat=S(j*PI/6),stride=walk?S(ph):0
 let r=fire?[0,0,.18,1,.7,.23,.05,0,0,0][j]:0
 let pump=fire?[0,0,0,0,.15,.8,1,.65,.12,0][j]:0
 let f=blast?cl((j+1)/9):down?cl((j-1)/9):0
 fall=down?(action==='die'?1:-1)*min(1,f*f*1.55)*1.54:0
 fallSide=action==='die'?1:-1
 fallHeight=abs(S(fall))*(3.4+1.5*S(f*PI))+(blast?9*S(PI*f)+(j>8&&j<12?1.1*S(PI*(j-8)/4):0):0)
 let bob=(walk?-1+BOB[j%3]:idle?.48*beat:0)-.65*r-(down&&!blast?2.3*S(PI*f):0)
 let lean=(walk?3.6:.5)-1.5*r+(idle?.4*beat:0),hip=12.3+bob,shoulder=20.3+bob
 for(let d of [-1,1]){
  let u=walk?d*stride*5.5:1.6*-d
  let lift=walk?max(0,d*C(ph))*2.9:0
  let A=[0,2*d,hip],K=[u*.57+1.2,2.48*d,6.5+lift*.52+bob*.5],B=[u-.5,2.8*d,1.8+lift]
  if(walk){let q=FOOT[(j+(d>0?0:3))%6];B=[q[0]-.4,2.6*d,1.8+q[1]];K=knee(A,B,6.3,5.7)}
  line(A,K,2.1,95,1.8)
  line(K,B,1.72,95,1.37)
  line(mix(A,K,.30).map((v,i)=>v+[1.15,.35*d,0][i]),mix(A,K,.62).map((v,i)=>v+[1.15,.35*d,0][i]),1.6,90,1.4)   // tam dui
  ball(mix(A,K,.45)[0]-.2,A[1]+1.6*d,mix(A,K,.45)[2],1.7,1.0,2.0,20)                                    // manh hong ngoai
  ball(K[0]+1.2,K[1],K[2]+.1,1.75,1.95,1.75,19)                                                             // goi
  line(mix(K,B,.42).map((v,i)=>v+[.95,.1*d,0][i]),mix(K,B,.80).map((v,i)=>v+[.95,.1*d,0][i]),1.35,90,1.15)     // ong chan
  ball(B[0]+.7,B[1],B[2]-.95,2.95,1.54,.8,61)
  ball(B[0]+.72,B[1],B[2]-.45,2.78,1.55,1.05,57)
  line(B,mix(B,K,.43),1.62,55)
  ball(B[0]+1,B[1],B[2]+1,1.1,1.42,.72,51)
  ball(.1,3.52*d,hip-2.3,1.86,1.18,2.12,54)
  ball(.24,3.92*d,hip-1.45,1.59,.94,.69,47)
 }
 // padded waist, field radio, segmented front plates
 ball(0,0,hip,3.18,4.2,2.86,56)
 line([0,0,hip+1],[lean,0,shoulder-.2],3.3,95,3.9)
 ball(lean-3.3,0,shoulder-1.7,2.1,3.81,4.75,53)
 for(let d of [-1,1])ball(lean-4.3,1.95*d,shoulder-.6,1.5,1.75,2.5,84)
 line([lean-5.0,0,shoulder+1.2],[lean-5.1,0,shoulder-3.2],.85,20)
 ball(lean-4.4,0,shoulder-4.4,1.5,2.7,1.25,57);ball(lean-5.6,1.4,shoulder-4.3,.5,.6,.5,182)
 line([lean-4.6,-2.7,shoulder+1],[lean-4.9,-2.8,shoulder+5],.37,57)
 for(let k=0;k<2;k++)ball(lean*.6+2.1,0,hip+2.2+k*1.7,1.6,3.5,.95,k?61:58)                     // bung: khop toi
 for(let d of [-1,1]){
  ball(lean+2.8,1.8*d,shoulder-2,2.2,2.35,2.7,82)                                              // hai manh yem nguc
  ball(lean+3.6,1.8*d,shoulder-.5,1.2,1.85,.9,80)                                                  // go sang phia tren
  ball(.9,2.7*d,hip-1.5,1.9,1.45,2.0,89)                                                            // vat che hong
 }
 line([lean+4.8,0,shoulder-4],[lean+4.7,0,shoulder-.2],.55,60)                                     // ranh giua
 line([lean+.4,-2.9,shoulder+1.6],[lean+.4,2.9,shoulder+1.6],1.25,59)                                // co giap
 for(let i=-1;i<=1;i++)ball(2.9,2.1*i,hip+.7,.85,.8,1.0,i?52:48)                                    // that lung, khoa vang
 for(let d of [-1,1]){
  ball(lean+1.26,d*3.51,hip+1.9,1.58,1.4,1.69,53)
 }
 // two-hand shotgun geometry. Pivot against the right shoulder.
 let tilt=down?-fall*.96:fire?.21*r:cheer?.5+.75*S(j*PI/9):walk?-.24+.052*C(ph):action==='scan'?-.25+.22*beat:-.115
 let x0=lean-.3-1.32*r,z0=shoulder-1.9+(fire?.82:0)+(idle?.32*beat:0),y0=2.2
 function G(x,y=0,z=0){return [x0+x*C(tilt)-z*S(tilt),y0+y-.047*x,z0+x*S(tilt)+z*C(tilt)]}
 function gun(a,b,rad,mat,r2){line(G(...a),G(...b),rad,mat,r2)}
 gun([0],[5],1.38,55,.92);gun([3,0,-.1],[6,0,-1.83],.81,59)
 gun([4],[9],1.35,54)
 gun([8,0,.69],[19,0,.69],.79,59)
 gun([8,0,1.26],[18.68,0,1.26],.49,42)
 gun([8,0,-.65],[17.38,0,-.65],.69,53)
 gun([18.5,0,.65],[19.6,0,.65],.93,52)
 ball(...G(19.98,0,.66),.54,.73,.71,62)
 gun([18,0,1.32],[18,0,1.84],.5,184)
 gun([10-pump*2.5,0,-.45],[14-pump*2.5,0,-.45],1.16,56)
 for(let t=10;t<14.5;t+=1.24)gun([t-pump*2.5,0,-.46],[t+.18-pump*2.5,0,-.46],1.19,48)
 for(let i=0;i<3;i++){
  let x=4.63+i*1.91
  gun([x,1.26,-.56],[x,1.26,.6],.5,200)
  ball(...G(x,1.26,1.03),.55,.49,.48,183)
 }
 if(fire&&j>=5&&j<=8){
  let t=j-5
  gun([7+t*.65,5+2.32*t,2+4*t-t*t*1.23],[7.9+t*.65,5.58+2.32*t,2.6+4*t-t*t*1.23],.78,200)
 }
 for(let d of [-1,1]){
  let A=[lean,d*4.4,shoulder],B=d==1?G(5,.31,-1.4):G(11.6-2.5*pump,-.33,-1.78)
  let E=d==1?[lean+1.3,d*5.79,shoulder-5.27]:[lean+6.1,d*3.62,shoulder-5.45+2*tilt]
  line(A,E,1.95,94,1.66);line(E,B,1.71,55,1.25)
  ball(...E,1.59,1.74,1.8,90)
  line(mix(E,B,.32),mix(E,B,.71),1.66,87,1.53)
  ball(...B,1.56,1.76,1.67,51);if(d<0)ball(B[0]+.28,B[1]+1.13,B[2],1.23,.75,1.24,43)
  ball(A[0],d*4.85,A[2]-1.15,2.85,2.5,1.7,60)
  ball(A[0],d*4.73,A[2]+.1,2.77,2.46,2.3,23)
  ball(A[0],d*4.73,A[2]+.85,2.7,2.4,2.16,18)
  for(let h of [0,1.36])for(let v of [-1,1]){
   line([A[0],d*7.04,A[2]+h-.58],[A[0]+1.59*v,d*6.68,A[2]+h+.09],.46,38)
  }
 }
 // visor, air filters and ballistic shell
 let hx=lean+1.36+(fire?.48:0),hy=fire?.46:0,hz=shoulder+5.68+(walk?.31*C(ph):0)
 let yaw=action==='scan'?.57*beat:0
 function head(x,y,z,r,t,h,k){ball(hx+x*C(yaw)-y*S(yaw),hy+y*C(yaw)+x*S(yaw),hz+z,r,t,h,k)}
 head(-.61,0,-1.05,3.48,3.64,3.48,55)
 head(-.38,0,.85,3.95,3.9,3.75,85)
 head(-.32,0,1.56,3.8,3.82,3.15,41)
 for(let i=-3;i<=3;i+=.54)head(i,0,1.33+sqrt(max(0,12-i*i)),.62,1.1,.51,19)
 head(1.53,0,.48,2.88,3.96,2.12,60)
 head(2.02,0,.34,2.51,3.63,1.57,186)
 head(2.22,0,.65,2.48,3.6,1.32,182)
 head(3.97,-.9,.85,.92,1.41,.67,176)
 head(1.04,0,2.09,3.0,3.82,.6,43)
 head(3.5,0,2.1,.88,1.06,.57,19)
 head(2.9,0,-1.93,1.82,2.18,1.79,58)
 head(4.31,0,-1.97,.73,1.37,1.21,54)
 for(let d of [-1,1]){
  head(-.82,3.91*d,-.26,1.68,.95,1.77,45)
  head(-.58,4.53*d,-.21,1.16,.56,1.19,54)
  head(2.52,d*2.14,-1.84,1.15,1,1.26,49)
  head(3.09,d*2.64,-1.95,.88,.64,.85,58)
 }
 if(blast&&j<12){                                   // cau lua duoi chan roi khoi xam, cung kieu cac linh My khac
  let keep=fall;fall=0
  for(let i=0;i<9;i++){
   let an=i*2.4,q=(i%3+1)/3*(1.6+.75*j),hot=j<6,w=hot?2.9-.12*j:3.1-.42*(j-5)
   if(w>.4)ball(-3+C(an)*q,S(an)*q,1.8+j*.8+(i%4)*.7,w,w,w,hot?(j+i%3<3?184:j+i%3<6?188:190):i%2?52:55)
  }
  fall=keep
 }
 return result()
}
module.exports={soldier,W,pal}
