// Allied Air Force Command HQ — native 3D scene to indexed RA2 building sprites
const fs=require('fs'),pal=require('./unitt.json').slice()
pal[98]=[214,142,52];pal[99]=[250,200,100];pal[103]=[164,157,116];pal[104]=[84,80,54];pal[105]=[92,87,60]                    // den trong nha chua: chi dung khi dung, luc xuat quy ve bang mau game
// src: mau dung de to bong; pal: bang mau game de quy ve luc xuat. Xam tim cua bang mau doi sang xam trung tinh, kinh sang xanh thep toi.
const src=pal.slice()
for(let i=32;i<98;i++){let [r,g,b]=pal[i],l=.3*r+.59*g+.11*b;if(Math.max(r,g,b)-Math.min(r,g,b)<34){l=l>150?l*1.04:l*.94;src[i]=[l*1.012,l,l*.965]}}
Object.assign(src,{192:[190,240,250],193:[130,236,248],194:[64,72,92],195:[46,52,68],196:[34,40,54],197:[30,34,46],198:[26,30,40],199:[24,27,34]})
const [CL,CM,CD,SM,SD,INK,AMB,HAZ,BONE,CYA,CYD]=[204,205,206,207,208,209,210,211,212,213,214]
;[[196,194,186],[158,156,149],[112,110,104],[126,130,134],[78,81,85],[26,27,30],[246,176,70],[226,172,40],[224,222,212],[130,236,248],[46,52,68]].forEach((c,i)=>src[204+i]=c)
const {PI,round:R,ceil,floor:F,min,max,sin:S,cos:C,sqrt,abs,hypot:H}=Math,TAU=PI*2,Q=Math.SQRT1_2
const W=290,T=262,sz=W*T,ss=3,w=W*ss,h=T*ss,nn=w*h
let shift=[0,0],faces=[],df=false,step=0,group=0,stage=1,rot=0,damage=0
const clamp=(x,a=0,b=1)=>min(max(x,a),b)
const sub=(a,b)=>a.map((x,i)=>x-b[i]),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],unit=a=>{let m=H(...a);return a.map(x=>x/(m||1))},cross=([x,y,z],[a,b,c])=>[y*c-z*b,z*a-x*c,x*b-y*a]
const eye=unit([Q,Q,.5]),light=unit([-.29,.91,1.38]),halfway=unit(eye.map((v,i)=>v+light[i]))
function face(col,...pts){
 if(shift[0]||shift[1])pts=pts.map(([x,y,z])=>[x+shift[0],y+shift[1],z])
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
// Bon x bon o, X duong ve SE, Y to the SW. 256 leptons = 30sqrt(2).
const cell=30*Math.SQRT2,home=-cell
const deckZ=2.2
// Nen be tong o-liu kieu cong trinh goc: vien lom chom, vet nut, khong vien mau
function concrete(pts,z,cracks){
 const at=h=>pts.map(([x,y])=>[x,y,h])
 loft(at(0),at(z),105,103)
 for(let l of cracks)for(let i=1;i<l.length;i++)rod([...l[i-1],z-.25],[...l[i],z-.25],.42,104,4)
}
// San 4 x 4 o: cot sau la thap va nha chua, ba cot truoc la hai duong bang chay ve phia NE (huong mui may bay dau).
const LANE=[-.25*cell,1.25*cell],HALF=22.5,DOCK=45                    // tam lan, nua be rong, diem dau: trung DockingOffset trong artmod.ini
function apron(){
 group=0
 let z=deckZ,m=z+.12
 concrete([[82.5,70],[82.5,30],[80.5,24],[80.5,-8],[82.5,-14],[82.5,-74],[74,-82.5],[30,-82.5],[22,-80],[-6,-80],[-14,-82.5],[-70,-82.5],[-82.5,-72],[-82.5,-20],[-80,-14],[-80,12],[-82.5,20],[-82.5,72],[-74,82.5],[-30,82.5],[-22,80],[4,80],[12,82.5],[72,82.5]],z,
  [[[-42,82],[-38,60],[-43,40],[-39,18],[-43,-4],[-39,-30]],[[21,80],[24,58],[18,36],[23,12],[19,-14],[24,-40],[20,-79]],[[-39,18],[-60,2],[-80,6]],[[24,58],[29,50]],[[18,36],[13,30]],[[82,-30],[77,-34]],[[82,40],[77,46]]])
 LANE.forEach((x,l)=>{
  box(x,0,z-.3,HALF*2,157,.34,52)
  for(let y=-65;y<79;y+=26)box(x,y,z+.05,HALF*2,.6,.05,56)                                        // moi noi mat duong
  for(let d of [-1,1]){
   box(x+d*(HALF-2.2),0,m,1.3,150,.12,40)                                                        // vach mep
   for(let i=-3;i<=3;i++)if(i)box(x+i*5.1,d*70,m,2.7,12,.12,39)                                    // phim dan dau duong bang
   let y=d*DOCK
   box(x,y,m,1.7,38,.12,181);box(x,y-21,m,17,2,.12,181)                                           // vach dan va vach dung cua cho dau
   for(let e of [-1,1])for(let f of [-1,1])box(x+e*14,y+f*13,m,1.4,7,.12,181)
  }
  for(let i=0;i<3;i++)box(x,-9+i*9,m,1.8,5,.12,40)
  const digit=['010110010010111','111001111100111'][l]
  for(let i=0;i<15;i++)if(digit[i]==1)box(x+9+(i%3-1)*2.5,(F(i/3)-2)*3,m,2.6,3.1,.12,39)
  for(let y=-72;y<=72;y+=12)for(let d of [-1,1])box(x+d*(HALF+.9),y,z,1.9,1.9,.8,58)               // chan den
 })
 for(let [y,c] of [[-52,38],[31,38]]){                                                         // xe cho ten lua giua hai duong bang
  let x=20.8
  for(let e of [-3,3])for(let f of [-4,4])box(x+e,y+f,z,1.4,2.4,1.6,61)
  box(x,y,z+1.2,7,13,1.3,182,1)
  for(let e of [-2,2]){rod([x+e,y+6,z+3.5],[x+e,y-7,z+3.5],1.15,c,8);rod([x+e,y-7,z+3.5],[x+e,y-9,z+3.5],1.1,200,8)}
 }
}
function hangar(){                                     // nha chua vom, cua mo ra duong bang
 group=1
 const X0=-81,X1=-46,Y=42,A=37,N=18,at=(x,t,k=1,q=0)=>[x+q,Y+A*k*C(t),9+27*k*S(t)]
 loft(tile((X0+X1)/2,Y,deckZ,(X1-X0)/2+1.4,A+2,2),tile((X0+X1)/2,Y,9.4,(X1-X0)/2,A+.6,2),CD,CM)
 for(let y of [Y-A,Y+A])for(let i=0;i<4;i++)box(X0+5+i*8.4,y+(y>Y?.4:-.4),deckZ+1.4,4.6,1,3.6,i%2?48:58)
 const ribs=[[X0,3,SD],[X0+3,8,83],[X0+11,2.6,SD],[X0+13.6,8,83],[X0+21.6,2.6,SD],[X0+24.2,6.4,84],[X0+30.6,2.2,20],[X0+32.8,2.2,BONE]]
 for(let [x,w,c] of ribs){let k=c===83||c===84?.955:1
  for(let i=0;i<N;i++){let a=i*PI/N,b=(i+1)*PI/N,cc=k<1?(c===83&&(i===12||i===13)?20:i%3===2?SM:CM):c;face(cc,at(x,a,k),at(x+w,a,k),at(x+w,b,k),at(x,b,k))
   if(k===1){face(56,at(x+w,a,1),at(x+w,b,1),at(x+w,b,.95),at(x+w,a,.95));}}
 }
 let arc=(x,k)=>Array.from({length:N+1},(_,i)=>at(x,i*PI/N,k))
 face(86,...arc(X1-.6,.97));for(let e of [-1,1])box(X1-.4,Y+e*(A-3.6),deckZ,1.6,7,8,86)
 // long cua sang den, hai canh cua truot, mui che
 box(X1,Y,deckZ,.8,45,21,df?60:57);if(!df)for(let i=-2;i<=2;i++)box(X1+.5,Y+i*9,deckZ+1,.4,5.6,18,i%2?98:99)
 for(let e of [-1,1]){box(X1+.8,Y+e*23,deckZ,1.6,14,21,84);for(let i=0;i<4;i++)box(X1+1.8,Y+e*23,deckZ+3+i*5,.5,12.4,1,57);box(X1+1.9,Y+e*17,deckZ,.5,2,21,182)}
 box(X1+2.6,Y,deckZ+21,6,64,2.6,54);box(X1+2.6,Y,deckZ+23.6,5.4,62,.9,83)
 box(X1+5.4,Y,deckZ+21.4,.6,26,1.9,19)
 for(let e of [-1,1])box(X1+5.4,Y+e*24,deckZ+21.4,.6,4,1.6,df?57:179)
 for(let i=0;i<3;i++){let x=X0+7+i*11;cyl(x,Y,33+(i==1?1:-1),2.6,4,55,12,85);cyl(x,Y,37+(i==1?1:-1),3.3,1.2,86,12)}     // chup thong gio tren noc
}
// Than nha chinh: mot khoi be tong tuong vat chay suot cot sau, mai hat lien, thap moc len tu giua.
// Noc phai giu o do cao 21: Drop Control (drop.js) gan len nua trai.
const BX=home+1,BA=19.5,BB=41.5,bw=z=>BX+BA-3.4*(z-3)/15
function service(d){
 if(d>0){
  loft(tile(BX,0,2.4,BA+2.4,BB+1.6,3),tile(BX,0,6,BA+2,BB+1.4,3),CD,CM)
  loft(tile(BX,0,6,BA-.6,BB-.6,3),tile(BX,0,17.6,BA-3.2,BB-2,3),CM)
  loft(tile(BX,0,17.6,BA-1,BB+.2,3.4),tile(BX,0,20,BA-1,BB+.2,3.4),CL,CL)
  loft(tile(BX,0,20,BA-1,BB+.2,3.4),tile(BX,0,21,BA-2.6,BB-1.2,3),BONE,CD)
  for(let y of [-38,-25,25,38])buttress(y)
  for(let y of [-31.5,31.5]){                              // cum lam gio va cua so giua hai tru
   let P=(o,z,q)=>[bw(z)+q,y+o,z];face(INK,P(-4.6,7,.4),P(4.6,7,.4),P(4.6,16.4,.4),P(-4.6,16.4,.4))
   for(let z=7.6;z<12;z+=1.7)box(bw(z)+.8,y,z,1,8.6,.8,SM)
   for(let i=0;i<3;i++)face(df?CYD:i===1?AMB:CYD,P(-4+i*2.8,13,.8),P(-1.6+i*2.8,13,.8),P(-1.6+i*2.8,15.8,.8),P(-4+i*2.8,15.8,.8))
   box(BX+BA-.9,y,18.1,.6,9,1.6,20)
  }
  for(let i=0;i<8;i++){let y=-40+i*2.6;if(y<-20)rod([BX+BA+1.8,y,4.3],[BX+BA+3,y,4.3],.8,BONE,6);rod([BX+BA+1.8,-y,4.3],[BX+BA+3,-y,4.3],.8,BONE,6)}
  for(let x of [-13,-3,7]){let y=BB-.8;box(BX+x,y+.3,8,6,1.2,7.4,INK);for(let z=8.6;z<15;z+=1.8)box(BX+x,y+.9,z,5.6,.9,.8,SM)}      // mat hoi quay ra trai
  fan(home+5,29,21,6.6);fan(home-9,29,21,5.2)
 }else{                                                      // nua phai: bon nhien lieu ngan nam trong hoc, ong noi vao thap
  for(let i of [-10,2]){let x=home+i,y=-30;cyl(x,y,21,6,6.4,CM,22);cyl(x,y,23,6.25,1.8,21,22);cyl(x,y,27.4,6,1.8,CL,22,BONE,3.6)}
  pipe([[home+11,-34,21],[home+11,-34,24.6],[home+11,-22,24.6],[home+6,-18,24.6]],1.3,SM);box(home+11,-37,21,5,4,4,SD,.6)
 }
}
function buttress(y){
 let q=(z,o,e)=>[[bw(z)+o,y+e,z],[bw(z)+o,y-e,z],[bw(z)-2,y-e,z],[bw(z)-2,y+e,z]]
 loft(q(2.8,5.2,2.6),q(8,4.4,2.3),CD,CM);loft(q(8,3.6,2),q(17.6,2,1.7),CL,CL);box(bw(10)+3.7,y,9.6,.9,2.2,1.3,SD)
}
const local=(u,v,z)=>[home+Q*(u+v),Q*(v-u),z],angle=-PI/4
function wing(d){                                      // canh duoi may bay om hai ben thap: day o goc, nhon o dau
 let last
 for(let [x,y,z,a,b,c] of [[11,1,25,9,17,CM],[18,-1,38,9.6,15,CL],[24,-2,45,10.6,13,CL],[31,-3,51,10,10.4,CL],[35,-4,56,6.6,8,18],[40,-5,64,1.2,3,18]]){
  let p=tile(...local(d*x,y,z),a/2,b/2,.42,angle);if(last)loft(last,p,c,c);last=p
 }
 rod(local(14*d,9,34),local(25*d,4.4,47),.8,SD);rod(local(25*d,4.4,47),local(40*d,-3,63),.64,SD)
}
function shaft(){
 let x=home
 // cua chinh duoi chan thap: long cua sang den, mai che soc canh bao
 for(let d of [-1,1]){loft(tile(x+20,13.4*d,2.4,4.6,3.4,1),tile(x+18.4,13.4*d,19,3.4,2.8,1),CL,CL);box(x+24.4,13.4*d,4.4,.8,4.4,3.4,SD);face(20,[x+24.2,13.4*d-1.8,10],[x+24.2,13.4*d+1.8,10],[x+23,13.4*d+1.7,16],[x+23,13.4*d-1.7,16])}
 box(x+18.4,0,2.4,3,22,16,INK);if(!df)box(x+20,0,2.6,.6,18,12.4,AMB)
 for(let y of [-6,0,6])box(x+20.6,y,2.6,.8,1.1,13,SD);box(x+20.7,0,8,.6,19,1,SD)
 loft(tile(x+20,0,17,5.4,18,1.2),tile(x+19,0,22.4,4.2,17,1.2),CM,BONE)
 for(let i=-5;i<=5;i++)face(i%2?HAZ:INK,[x+25.6,i*2.7-1.35,17.6],[x+25.6,i*2.7+1.35,17.6],[x+25,i*2.7+2,20],[x+25,i*2.7-.7,20])
 // than thap: moc tu be vat canh, thot lai roi loe ra do buong kinh
 let prev
 for(let [z,a,b,r,col] of [[21,22,20,6,CM],[27,18.4,16.6,5,CM],[29,17,15.4,4.6,CL],[31,14.4,13,4,SD],[46,11,10.4,3.4,CL],[51,12,11.4,3.6,CL],[56,18,15.4,5,CD],[60,20,16.6,5,CM]]){
  let p=tile(...local(0,0,z),a,b,r,angle);if(prev)loft(prev,p,col,CM);prev=p
 }
 for(let d of [-1,1]){
  let q=(z,o,e)=>tile(...local(o*d,0,z),e,7.4-(z-27)*.05,1,angle)                      // go doc hai ben than
  loft(q(27,17,2.6),q(44,11.6,2),BONE,BONE);loft(q(44,11.6,2),q(56,16,2.4),BONE,BONE)
  pipe([local(9*d,14,28),local(8.4*d,11.8,44),local(9.6*d,13,54)],1.1,SD)
  wing(d)
 }
 // phu hieu bac tren nen mau phe
 const mark=['WW.......WW.......WW','SWWWW...WWW....WWWWS','.SSWWWWW.WWS.WWWWSS.','.WSSSSWWaWWaWWSSSSW.','..aWWSSSWaWSSSWWa...','....aaS..WW..Saa....','.......S.WW.S.......','.......W.WW.W.......','........S..S........','........aWWa........','.........WW.........']
 box(...local(0,14.6,33.4),24,3,16.6,CL,1.4,angle)
 box(...local(0,16.2,34.8),21.6,.5,13.8,20,0,angle)
 mark.forEach((row,j)=>[...row].forEach((k,i)=>{if(k!='.')box(...local((i-9.5)*1.02,16.6,47-j*1.02),1.04,.5,1.07,k==='W'?BONE:k==='S'?CL:SD,0,angle)}))
}
function cab(){
 function ledge(z,w,d,t,color,curve=5){box(...local(0,0,z),w,d,t,color,curve,angle)}
 ledge(55,41,31,3,52)
 ledge(58,45,33,2.2,81)
 ledge(60,44,32,1.7,54)
 // angled wraparound glazing
 let A=tile(...local(0,0,61.7),20.8,14,5,angle),B=tile(...local(0,0,73.7),25,17.7,6,angle)
 let mix=(p,q,t)=>p.map((x,i)=>x+(q[i]-x)*t)
 for(let i=0;i<8;i++){
  let j=(i+1)%8,n=ceil(H(...sub(A[i],A[j]))/6)
  for(let u=0;u<n;u++){
   let p=mix(A[i],A[j],u/n),q=mix(A[i],A[j],(u+1)/n),r=mix(B[i],B[j],u/n),s=mix(B[i],B[j],(u+1)/n)
   let damaged=df&&i===0&&(u==1||u==2||u==3)
   for(let [a,b,c] of [[0,.16,95],[.16,.62,u%3?196:195],[.62,.84,df?195:u%3===1?AMB:194],[.84,1,199]]){
    face(damaged?59:c,mix(p,r,a),mix(q,s,a),mix(q,s,b),mix(p,r,b))
   }
   rod(p,r,.81,55);rod(mix(p,r,.12),mix(p,r,.92),.43,43)
   if(u%3===1&&!damaged)rod(mix(p,r,.35),mix(mix(p,q,.76),mix(r,s,.76),.66),.71,9)
  }
 }
 ledge(73.7,52,37,1.5,55)
 ledge(75.2,54,39,2.6,17)
 bevel(...local(0,0,77.8),55,40,3.1,83,6,angle)
 ledge(81,48,34,1,88)
 for(let d of [-1,1]){
  for(let i=-2;i<=2;i++)box(...local(d*17,i*2.5,82),5,1.42,.78,54,0,angle)
  box(...local(d*20,13,79),3,4,2.5,49,0,angle)
  cyl(...local(d*20,13,81.5),1.15,1.5,200,8)
 }
 cyl(home,0,82,11,1.6,53)
 cyl(home,0,83.6,8,2.2,white)
 cyl(home,0,85.8,6,2.1,20)
 cyl(home,0,87.9,4,4.2,54)
}
function aerials(){
 for(let d of [-1,1]){
  let p=(u,v,z)=>local(d*u,v,z)
  let h=d>0?103:(df?89:96)
  box(...p(21,-6,81),4.5,4.5,4,47,1,angle)
  rod(p(21,-6,84),p(21,-6,h),.76,54)
  for(let v=85;v<h-1;v+=4)rod(p(21,-6,v),p(21,-6,v+1.5),.92,39)
  cyl(...p(21,-6,h),1.21,2,200,8)
 }
}
function radar(k){
 let a=angle+TAU*k/24
 function at(x,y,z){return [home+x*C(a)-y*S(a),x*S(a)+y*C(a),z]}
 function rect(x,y,z,X,Y,Z,col){box(...at(x,y,z),X,Y,Z,col,0,a)}
 cyl(home,0,91.8,4.6,2.4,42)
 rect(0,0,94,25,4,3,54)
 rect(0,0,96,33,5.8,12,85)
 rect(0,0,108,32,5.4,1.15,36)
 for(let d of [-1,1]){
  rect(0,3*d,97,29,.68,9,95)
  for(let x=-13;x<=13;x+=3)rect(x,d*3.5,97,.68,.48,9,48)
  for(let z of [99,102,105])rect(0,d*3.68,z,28,.45,.5,91)
  rect(15.8*d,0,96.7,3,7,11,19)
  rect(15.8*d,0,107.7,3.2,7.2,1.55,41)
  rect(d*15.8,0,109.3,2.4,2.4,1.8,(k%6<3&&!df)?200:203)
 }
}
function deckLights(k){                               // den chay doc duong bang theo huong cat canh
 LANE.forEach((x,l)=>{for(let i=0;i<13;i++){
  let y=72-i*12,q=(i-F(k/2)+24)%6
  if(df&&(i*5+l)%3)continue
  if(q<2)for(let d of [-1,1])box(x+d*(HALF+.9),y,deckZ+.8,1.7,1.7,.7,i===12?200:q?181:177)
 }})
}
function lights(k){
 for(let d of [-1,1]){
  if(k%8<4&&!df)cyl(...local(d*20,13,83.1),1.29,1.27,6,8)
  if(k%12<5&&!df)cyl(...local(42*d,-5,63.5),1.3,1.4,200,8)
  if(k%6<3&&!df)cyl(...local(21*d,-6,d>0?105:98),1.33,.9,6,8)
 }
}
function extras(){
 // cum may lanh va ong gio tren noc
 box(...local(-14,-9,82),9,6,3.6,86,1,angle);box(...local(-14,-9,85.6),6.5,4,.5,57,0,angle)
}
function tug(x,y){                                  // xe keo may bay truoc cua nha chua
 let z=deckZ+.2
 for(let i of [-3.4,3.4])for(let j of [-3,3])box(x+i,y+j,z,3,1.6,2.6,61)
 box(x,y,z+1.4,12,6.4,2.4,182,1);box(x+3,y,z+3.8,5,5.4,.5,181)
 box(x-2.8,y,z+3.8,4.6,5.6,2.6,58,.5);box(x-2.8,y,z+6.4,5,6,.9,34)
}
function scaffold(cut){                             // gian giao vang va can cau, chi co luc xay
 let top=min(cut+9,92),P=[[29,22],[-29,22],[-29,-22],[29,-22]]
 for(let i=0;i<4;i++){
  let [u,v]=P[i],[a,b]=P[(i+1)%4];rod(local(u,v,3),local(u,v,top),.85,182,6)
  for(let z=16;z<top;z+=13){rod(local(u,v,z),local(a,b,z),.65,183,4);if(z-13>=3)rod(local(u,v,z-13),local(a,b,z),.45,184,4)}
 }
 let m=[home+4,-46,0],h=min(cut+22,104)
 for(let d of [-1.6,1.6])rod([m[0]+d,m[1],2],[m[0]+d,m[1],h],.7,182,4)
 for(let z=6;z<h-3;z+=6)rod([m[0]-1.6,m[1],z],[m[0]+1.6,m[1],z+5],.45,184,4)
 let sw=cut*.035,tip=[m[0]+44*S(sw)*.35,m[1]+46*C(sw),h+3];rod([m[0],m[1],h],tip,1.05,181,5);rod([m[0],m[1],h+7],tip,.4,57,4);rod([m[0],m[1],h],[m[0],m[1],h+7],.7,182,4)
 rod(tip,[tip[0],tip[1],cut+6],.62,57,4);box(tip[0],tip[1],cut+3,6,4,3,85)
}
let cutZ=1e9
const dropControl=require('./drop')({bevel,box,cyl,ring,rod,pipe,face,circ,loft,PI,S,C,TAU,home})
let withDrop=false
function build(phase){
 const back=[-.5*cell,-cell]                                                          // thap cu dung o cot sau, nua tren
 shift=back;if(withDrop){group=9;dropControl(step,df)}
 shift=[0,0];apron();tug(-30,30);hangar()
 shift=back
 group=1;service(1)
 group=2;service(-1)
 group=3;shaft()
 group=4;cab()
 extras()
 group=5;aerials()
 if(phase<1&&phase>.1&&phase<.93){group=8;scaffold(cutZ)}
 if(step>=0){group=6;radar(step);group=7;lights(step);shift=[0,0];deckLights(step)}
 shift=[0,0]
}
const B=Buffer.alloc
function render(stage=1,broken=false,k=0,part="all"){
 withDrop=part==='drop'                               // nang cap: dung ca toa nha de che khuat dung, chi xuat phan nang cap
 faces=[];df=broken;step=k;let grow=clamp((stage-.12)/.74);cutZ=stage<1?1+94*grow:1e9;build(stage)
 let color=new Uint8Array(nn),grp=new Uint8Array(nn),bright=new Float32Array(nn),depth=new Float32Array(nn).fill(-1e4),shad=new Float32Array(nn).fill(-1e4)
 const proj=([x,y,z])=>[(W/2+(x-y)*Q)*ss,(T/2+60+(x+y)*.5*Q-z)*ss,(x+y)*Q+.5*z]
 const sun=([x,y,z])=>[ss*(W/2+(x-y)*Q+z*.59),ss*(T/2+60+(x+y)*Q*.5-z*.165),z]
 let polygons=[]
 for(let [c,b,p,g] of faces){
  if(part==='deck'&&g!==0||part==='main'&&(g===0||g>5)||part==='scope'&&g!==6||part==='lights'&&g!==7)continue
  if(stage<1){
   let time=clamp((stage-[0,0,0,0,0,.86,.9,.95,0][g])/[.12,1,1,1,1,.12,.1,.05,1][g])
   if(!time)continue
   if(g===0||g===5||g===6)p=p.map(([x,y,z])=>[x,y,z-(1-time)*[2.45,0,0,0,0,24,22][g]])
  }
  polygons.push([c,b,p,stage<1&&g>0&&g<5?cutZ:1e9,g])
 }
 function scan(sh){
  let D=sh?shad:depth
  for(let [col,br,pts,top,g] of polygons){
   if(pts.every(q=>q[2]>top))continue
   let zs=pts.map(q=>q[2]),steep=max(...zs)-min(...zs)>1
   let a=pts.map(sh?sun:proj)
   for(let q=1;q+1<a.length;q++){
    let [x0,y0,d0]=a[0],[x1,y1,d1]=a[q],[x2,y2,d2]=a[q+1]
    let l=max(0,ceil(min(x0,x1,x2))),r=min(w-1,F(max(x0,x1,x2))),t=max(0,ceil(min(y0,y1,y2))),u=min(h-1,F(max(y0,y1,y2)))
    let dx=x1-x0,dy=y1-y0,X=x2-x0,Y=y2-y0,det=dx*Y-X*dy
    if(abs(det)<1e-6)continue
    for(let y=t;y<=u;y++)for(let x=l;x<=r;x++){
     let f=((x-x0)*Y-(y-y0)*X)/det,g2=((y-y0)*dx-(x-x0)*dy)/det
     if(f<-.00001||g2<-.00001||f+g2>1.00001)continue
     let d=d0+(d1-d0)*f+(d2-d0)*g2,i=y*w+x,zz=pts[0][2]+(pts[q][2]-pts[0][2])*f+(pts[q+1][2]-pts[0][2])*g2
     if(zz>top)continue
     if(sh?d<0:(d*.5-(y/ss-T/2-60))<-.002)continue
     if(d>=D[i]-.0001){D[i]=d;if(!sh){let fresh=top<1e8&&zz>top-2.2&&steep;color[i]=fresh?179:col;grp[i]=g;bright[i]=br*(g>0&&g<5?.80+.20*min(1,max(0,zz-2)/15):1)}}
    }
   }
  }
 }
 scan(true);scan(false)
 let out=B(sz),shadow=B(sz),T0=T/2+60
 for(let v=0;v<T;v++)for(let u=0;u<W;u++){
  let nc=0,sm=0,rm=0,rt=0,r=0,g=0,b=0,idx=v*W+u,hot=0,mine=0
  for(let j=0;j<ss;j++)for(let i=0;i<ss;i++){
   let x=u*ss+i,y=v*ss+j,p=y*w+x,c=color[p]
   if(shad[p]>0)sm++
   if(!c)continue
   if(grp[p]===9)mine++
   let z=(depth[p]*.5-(y/ss-T0))*.8,shx=R(x+.59*z*ss),shy=R(y+.835*z*ss)
   let L=bright[p],shade=shad[shy*w+shx]>z+1.6
   if(c>=193&&c<=197)L=1.04;else if(shade)L*=.73
   let ao=0
   for(let d of [5,-5,w*5,-w*5])if(depth[p+d]-depth[p]>3)ao++
   L*=1-.086*ao
   if(grp[p]){let e=0;for(let [i,j] of [[9,0],[-9,0],[0,9],[0,-9],[6,6],[-6,6],[6,-6],[-6,-6]]){let q=p+i+j*w;if(depth[q]-depth[p]>2&&depth[q]-depth[p]<26)e++}L*=1-.05*e}
   if(c==98||c==99||c===AMB||c===CYA)L=1
   if(c==200||c==6||c==9||c==179||c==201||c==193)L=1
   if(c>=200&&c<=203||c==6)hot++
   if(c>=16&&c<=31){rm++;rt+=pal[c][0]*L}
   else {r+=src[c][0]*L;g+=src[c][1]*L;b+=src[c][2]*L}
   nc++
  }
  if(sm>=4)shadow[idx]=1
  if(nc<4||part==='drop'&&mine<nc*.5)continue
  let x=u-W/2,y=v-T/2,noise=((x*661+y*10331+x*y*17)&63)/63-.5
  // mau phe tinh rieng, khong tron do goc vao pixel ben canh
  let isTeam=rm>=nc*.5,mm=max(1,nc-rm);r/=mm;g/=mm;b/=mm;if(isTeam){r=rt/rm;if(df)g=b=0}
  let burnt=0
  if(df){
   for(let [X,Y,A,D] of [[-41,10,11,9],[38,52,12,7],[-6,88,11,6],[-66,42,10,10],[-28,-37,9,12],[-8,-76,8,6],[3,-5,10,9],[-23,21,5,7]]){
    let a=H((x-X)/A,(y-Y)/D)
    if(a<1.3)burnt=max(burnt,clamp((1.15-a+noise*.46)*1.3))
   }
   let m=(.78-.67*burnt);r*=m;g*=m;b*=m
   if(burnt>.8&&noise>.32){r=195;g=86;b=16}
  }
  if(isTeam&&burnt<.35)out[idx]=clamp(R(32-r/16),16,31)
  else{
   if(isTeam&&!(burnt>.8&&noise>.32))r=g=b=30*(1-burnt)
   let t=noise*8
   out[idx]=match(r+t,g+t,b+t)
  }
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
// Luoi tung khung cho tools/blender: gop san cac nhom roi (san, ang ten, may dien tu) theo tien do xay nhu trong render()
function dump(stage,bad,k,drop){
 withDrop=!!drop;faces=[];df=bad;step=k;cutZ=stage<1?1+94*clamp((stage-.12)/.74):1e9;build(stage);withDrop=false
 let out=[]
 for(let [c,,p,g] of faces){
  if(stage<1){let t=clamp((stage-[0,0,0,0,0,.86,.9,.95,0][g])/[.12,1,1,1,1,.12,.1,.05,1][g]);if(!t)continue;if(g===0||g===5||g===6)p=p.map(([x,y,z])=>[x,y,z-(1-t)*[2.45,0,0,0,0,24,22][g]])}
  out.push([c,g===5?6:g,p.map(q=>q.map(v=>+v.toFixed(3)))])
 }
 return {cutZ,faces:out}
}
module.exports={render,W,T,pal,sz,dump,src}
