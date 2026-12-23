// Shield Command cua Chau Au (3x3 o): boong-ke chi huy co radar hai canh, hai thap tu dien, ham loi khien bat giac duoi bon vom tru.
// Giu bo cuc mau goc cua tac gia mod (goi Shield Command V2); vat lieu, nen va anh sang chung voi cac nha Dong Minh khac.
const U=require('./uplink'),{face,loft,tile,box,bevel,circ,cyl,ring,rod,pipe,fan,concrete,TAU}=U.kit,m=require('./mat')
const {CL,CM,CD,SL,SM,SD,INK,AMB,CYA,CYD,HAZ,BONE,RED,T1,T2}=m,{PI,sin:S,cos:C,max,min,abs}=Math,Q=Math.SQRT1_2
const G0=228,G1=229,G2=230,G3=231,G4=232,G5=233                                                     // mau phat sang rieng, xuat bang eushld.pal
;[[244,252,255],[178,226,255],[96,180,255],[40,124,240],[20,74,170],[12,36,88]].forEach((c,i)=>U.pal[G0+i]=c)
U.pal[234]=[170,220,255];let df=false
const KX=20,KY=17,KZ=37                                                                             // tam loi khien
function base(){
 concrete([[62,48],[56,58],[46,62],[16,62],[10,59],[-12,59],[-18,62],[-47,62],[-60,51],[-62,26],[-59,18],[-59,-14],[-62,-22],[-60,-46],[-47,-61],[14,-61],[22,-58],[46,-61],[60,-48],[62,-14],[58,-8],[58,14],[62,20]],2.6,
  [[[62,-14],[56,-18],[54,-26]],[[-18,62],[-20,56]],[[-59,-14],[-54,-10]]])
 for(let [x,y,a,b] of [[-34,59.6,30,1.6],[60.2,-30,1.6,26]]){let n=9;for(let i=0;i<n;i++){let t=(i+.5)/n-.5;box(x+(a>b?t*a:0),y+(b>a?t*b:0),2.6,a>b?a/n:a,b>a?b/n:b,.3,i%2?INK:HAZ)}}
}
// Boong-ke chi huy ben trai
const BX=-35,BY=27
function bunker(){
 m.hull(BX,BY,2.6,22,24,27,20,23,7,CM,SD)
 const wy=z=>BY+27.6-4*(z-2.6)/19.4,wx=z=>BX+24.6-4*(z-2.6)/19.4
 for(let x of [BX-19,BX+19])m.buttress('y',x,wy(2.6),wy(22),2.6,19,2.6,4.8)
 m.portal(BX,BY+24.6,BY+29.6,9.6,15,62.4,df?INK:AMB)
 for(let y of [BY-19,BY+18])m.buttress('x',y,wx(2.6),wx(22),2.6,19,2.4,3.4)
 m.louver('x',BY-6,wx,8,17,11)
 // tang chi huy co dai kinh boc giap
 let z=23.4;loft(tile(BX-1,BY-1,z,17,19,5),tile(BX-1,BY-1,z+3,16.4,18.4,5),SD,SD)
 loft(tile(BX-1,BY-1,z+3,16,18,5),tile(BX-1,BY-1,z+9.6,14.4,16.4,4.6),INK,INK)
 for(let i=0;i<5;i++){let u=-11.2+i*4.6,o=v=>1.6*(v-z-3)/6.6,P=(q,v)=>[BX-1+q,BY-1+18.35-o(v),v];face(df&&i%2?INK:i===1||i===3?CYA:CYD,P(u,z+4),P(u+3.6,z+4),P(u+3.6,z+8.6),P(u,z+8.6))}
 for(let i=0;i<5;i++){let u=-12.6+i*5.2,o=v=>1.6*(v-z-3)/6.6,P=(q,v)=>[BX-1+16.35-o(v),BY-1+q,v];face(df&&i%2?INK:i===2?CYA:CYD,P(u,z+4),P(u+4,z+4),P(u+4,z+8.6),P(u,z+8.6))}
 loft(tile(BX-1,BY-1,z+9.6,18.4,20.4,6),tile(BX-1,BY-1,z+12,18.4,20.4,6),CL,CL);loft(tile(BX-1,BY-1,z+12,18,20,6),tile(BX-1,BY-1,z+13.4,16,18,5),BONE,CM)
 for(let s of [-1,1])face(T1,[BX-1+s*9-5,BY+19.7,z+9.9],[BX-1+s*9+5,BY+19.7,z+9.9],[BX-1+s*9+5,BY+19.7,z+11.8],[BX-1+s*9-5,BY+19.7,z+11.8])
 face(T1,[BX+17.7,BY-9,z+9.9],[BX+17.7,BY+7,z+9.9],[BX+17.7,BY+7,z+11.8],[BX+17.7,BY-9,z+11.8])
 cyl(BX-2,BY-3,z+13.4,9.4,2,SD,28,CM);cyl(BX-2,BY-3,z+15.4,7.4,3,SM,24,CL,6)                        // be xoay radar
 box(BX+10,BY+11,z+13.4,6,6,2.4,SM,1,0,SL);box(BX-13,BY+11,z+13.4,5,8,3.2,SD,1,0,CM)
 rod([BX+11,BY-14,z+13],[BX+11,BY-14,df?z+18:z+34],.7,SD,5);if(!df)for(let i=0;i<2;i++)rod([BX+8.6,BY-11.6,z+24+i*4],[BX+13.4,BY-16.4,z+24+i*4],.45,SL,4)
}
function radar(k,L){                                                                                // hai canh luoi doi lung, quay trong mot vong lap
 let a=df?.9:k*TAU/L,x=BX-2,y=BY-3,z=41.8,ux=C(a),uy=S(a),vx=-S(a),vy=C(a),P=(d,s,h)=>[x+ux*d+vx*s,y+uy*d+vy*s,z+h]
 cyl(x,y,z-.6,3.4,3,SD,16,CM);loft(tile(x,y,z+2,3.4,11.4,1,a),tile(x,y,z+11.6,2.8,10.6,1,a),SM,CL);box(x,y,z+11.6,4,8,1.4,SD,.6,a,CM);rod(P(0,0,0),P(0,0,8),1.7,SM,8);rod(P(0,-9,7),P(0,9,7),1.1,SD,6)
 for(let e of [-1,1]){if(df&&e>0)continue
  for(let i=0;i<4;i++){let s0=-13+i*6.5,s1=s0+6.1,cv=s=>4+(s*s)*.007;for(let j=0;j<2;j++){let h0=1.6+j*6.6,h1=h0+6.1,t=h=>(h-1)*.05;face(j===1&&(i===1||i===2)?G5:e>0?SL:CM,P(e*(cv(s0)+t(h0)),s0,h0),P(e*(cv(s1)+t(h0)),s1,h0),P(e*(cv(s1)+t(h1)),s1,h1),P(e*(cv(s0)+t(h1)),s0,h1))}
  }
  for(let s of [-13.2,0,13.2])rod(P(e*(4+s*s*.007),s,1),P(e*(4.8+s*s*.007),s,15),.8,s?BONE:SD,5)
  rod(P(e*4,0,7),P(e*8.4,0,8.6),.6,SD,5);cyl(...P(e*8.4,0,7.8),1.2,1.7,G2,8)
 }
}
// Hai thap tu dien phia sau, om dai cuon va hai khoen mau phe
const SI=[[-37,-34],[2,-41]]
function silos(){
 for(let i=0;i<2;i++){let [x,y]=SI[i],h=i?58:64
  cyl(x,y,2.6,19.4,3.4,CD,40,CM);cyl(x,y,6,17.6,2.4,SD,40,SD);cyl(x,y,8.4,15.6,h-17,SM,40,SM)
  for(let j=0;j<10;j++){let a=j*TAU/10+.16,P=(z,r)=>[x+r*C(a),y+r*S(a),z];rod(P(8,16),P(h-9,16),1.15,j%2?CL:CM,6)}
  for(let z of [14,h-22]){ring(x,y,z,17.4,14,5.4,SL,CL,INK,40);ring(x,y,z+1.2,18,15,3,T1,T1,INK,40)}
  for(let k=0;k<4;k++)ring(x,y,z0(h)+k*3.4,16.9,14,1.9,k%2?SD:INK,SD,INK,36)
  cyl(x,y,h-9,17.4,3,CL,40,CL);cyl(x,y,h-6,17.4,1.2,BONE,40,CM,16.4);cyl(x,y,h-4.8,14.6,5,SM,36,SM,10.4);cyl(x,y,h+.2,10.4,1.4,CL,30,CM,9.6);cyl(x,y,h+1.6,5.2,3,SD,20,SL,4.4)
  for(let j=0;j<6;j++){let a=j*PI/3+.3;rod([x+14*C(a),y+14*S(a),h-4.4],[x+10.6*C(a),y+10.6*S(a),h+.4],.9,CL,5)}
  if(!(df&&i))rod([x,y,h+4],[x,y,h+13],.8,SD,6)
 }
 box(-17,-37,30,12,7,5,SD,1,0,CM);box(-17,-37,44,12,5,3.4,T1,1,0,CL)                               // cau noi hai thap
 pipe([[2,-24,14],[8,-20,14],[13,-13,11]],2.6,SD);pipe([[2,-24,14],[8,-20,14],[13,-13,11]].map(([a,b,c])=>[a+4,b,c-4]),1.7,SL);pipe([[-24,-22,13],[-14,-8,11],[-8,2,9]],2.6,SD);pipe([[-28,-18,9],[-18,-4,8],[-12,4,7]],1.7,SL)
 for(let [x,y,z] of [[8,-20,14],[-14,-8,11]])cyl(x,y,z-4,4,7.4,CM,14,CL)
 // hop bien the o goc phai
 box(42,-36,2.6,24,28,4,CD,2,0,CM);for(let i=0;i<3;i++){let y=-45+i*9;box(42,y,6.6,17,6.6,10,i===1?SM:CM,1,0,CL);for(let k=0;k<4;k++)box(51,y-2.1+k*1.5,8,1,.8,7,SD);cyl(38,y,16.6,2,3.4,BONE,10);cyl(38,y,18,2.6,.8,SD,10);cyl(45,y,16.6,2,3.4,BONE,10)}
 pipe([[45,-45,20],[45,-36,20.6],[45,-27,20]],.6,SD);pipe([[42,-24,8],[38,-16,8],[34,-10,8]],1.7,SD)
}
const z0=h=>(14+5.4+h-22)/2-5.4
// Ham loi: than bat giac vat, vanh phat khien
const OC=PI/8,oct=(z,r)=>circ(KX,KY,z,r,8,OC)
function vault(){
 loft(oct(2.6,41),oct(5.6,41),CD,CM);loft(oct(5.6,39),oct(18,33.6),CM,CM);loft(oct(18,35.6),oct(20.4,35.6),CL,CL);loft(oct(20.4,35.2),oct(21.4,33.6),BONE,SD)
 for(let i=0;i<8;i++){let b=OC+(i+.5)*PI/4,n=[C(b),S(b)],t=[-S(b),C(b)],c=C(PI/8),P=(u,z,o)=>{let q=(39-5.4*(z-5.6)/12.4)*c+o;return [KX+q*n[0]+u*t[0],KY+q*n[1]+u*t[1],z]}
  if(i%2){face(INK,P(-9,7.4,.3),P(9,7.4,.3),P(8,16.6,.3),P(-8,16.6,.3));for(let k=0;k<4;k++){let z=8.2+k*2.1;face(k%2?SD:SM,P(-8,z,.7),P(8,z,.7),P(7.8,z+1.5,.7),P(-7.8,z+1.5,.7))}}   // mat cheo: cua lam gio
  else{face(T1,P(-6.4,8,.4),P(6.4,8,.4),P(5.8,15.8,.4),P(-5.8,15.8,.4));face(INK,P(-3.2,9,.7),P(3.2,9,.7),P(2.9,14.8,.7),P(-2.9,14.8,.7));for(let k of [-1,0,1])face(df?INK:CYA,P(k*1.9-.6,9.8,1),P(k*1.9+.6,9.8,1),P(k*1.9+.6,14,1),P(k*1.9-.6,14,1))}
  let a=OC+i*PI/4;loft(tile(KX+40*C(a),KY+40*S(a),2.6,3.4,3,1,a),tile(KX+34.6*C(a),KY+34.6*S(a),19.6,2.4,2.2,.6,a),SL,BONE)
 }
 let n=36;for(let i=0;i<n;i++){let a=i*TAU/n;box(KX+29.4*C(a),KY+29.4*S(a),21.4,1.9,4.8,.5,i%2?INK:HAZ,0,a)}
 cyl(KX,KY,21.4,26,2.6,SM,40,CD);ring(KX,KY,24,23.6,17.6,1.8,CL,BONE,INK,40);cyl(KX,KY,24,17.2,.5,INK,32);cyl(KX,KY,24.5,9,3.2,SD,24,CM,7)
}
const ARC=[PI/2+.12,-.12,PI-.05,-PI/2+.05]                                                             // hai vom truoc ep sang hai ben de lo loi khien, hai vom sau
function arch(a,cut,g=0){                                                                           // vom tru cong day: chan rong, dinh om vong tu
 const N=9,pt=t=>{let r=33*(1-t)+0,q=t*PI/2;return [30.4*C(q)**.86+5.2*(1-C(q)**.86),22+44*S(q)**.92]},w=t=>5-2.2*t,at=(t,e=0)=>{let [r,z]=pt(t),h=w(t)+e,d=4.6-1.7*t+e,q=t*PI/2,nr=C(q),nz=S(q);
  return [[d,h],[d,-h],[-d,-h],[-d,h]].map(([o,s])=>[KX+(r+o*nr)*C(a)-s*S(a),KY+(r+o*nr)*S(a)+s*C(a),z+o*nz])}
 for(let i=0;i<cut;i++){let t=i/N,u=(i+1)/N;loft(at(t),at(u),i%3===2?SD:i<2?CM:CL,CL)}
 for(let [i,c] of [[2,T1],[5,T1]])if(i<cut)loft(at(i/N+.015,.7),at((i+1)/N-.02,.7),c,c)
 let [bx,by]=[KX+33*C(a),KY+33*S(a)];loft(tile(bx,by,20.4,8,8,2,a),tile(bx,by,26,6.4,6.6,1.6,a),SM,CL);for(let s of [-1,1])cyl(bx-s*5.4*S(a)+3*C(a),by+s*5.4*C(a)+3*S(a),25,1.2,1.8,BONE,8)
 return at(cut/N)
}
function arches(){ARC.forEach((a,i)=>{let end=arch(a,df&&i===1?4:df&&i===3?7:9);if(df&&(i===1||i===3)){let c=end.reduce((p,q)=>p.map((v,j)=>v+q[j]/4),[0,0,0]);for(let j of [0,1,2])rod(c,[c[0]+(j-1)*2,c[1]+(1-j)*2,c[2]+3+j],.6,INK,4)}})
 if(!df){ring(KX,KY,63,9.4,5,5.4,SM,CL,INK,28);ring(KX,KY,64.4,10.2,6,2.4,T1,T1,INK,28);cyl(KX,KY,59.6,3.6,3.6,SD,16,SD,5);cyl(KX,KY,68.4,5,2.2,CM,20,CL,3.6);rod([KX,KY,70],[KX,KY,78],.8,SD,6)}}
// ---- phan chuyen dong
const ball=(r,z,c,n=18,q=9)=>{for(let j=0;j<n;j++)for(let k=-q;k<q;k++){let a=j*TAU/n,b=a+TAU/n,v=k*PI/2/q,V=v+PI/2/q,P=(t,e)=>[KX+r*C(t)*C(e),KY+r*S(t)*C(e),z+r*S(e)*.87],l=S(v+.1)*.62+C(v)*C(a+TAU/n/2-PI*.62)*.62;face(c(l,j,k),P(a,v),P(b,v),P(b,V),P(a,V))}}
function core(k,L){
 let p=.5+.5*S(k*TAU/L*2)
 if(df){ball(5.6,KZ-5,l=>l>.4?G3:l>-.2?G4:G5,14,6);if(k%9<2)cyl(KX,KY,38,.6,9,G2,5);return}
 ball(10.4+p*.7,KZ+2,l=>234,28,10)
 cyl(KX,KY,27.6,2+p*.5,6,G1,10,G1,1.2);cyl(KX,KY,KZ+11,1,13,G1,8,G1,2.4)
 for(let [r,c] of [[15.6,G4],[13.4,G3]])cyl(KX,KY,24.6+(16-r)*.1,r,.3,c,32)
 let q=(k/L*3)%1;ring(KX,KY,25,4+11.4*q+1.2,4+11.4*q,.35,q<.6?G1:G2,q<.6?G1:G2,G2,32)              // song loang tren san phat
}
const hexes=[];{const n=[[.22,20],[.50,18],[.78,14],[1.06,9]];n.forEach(([e,c],i)=>{for(let j=0;j<c;j++)hexes.push([e,(j+(i%2)*.5)*TAU/c,i])})}
function dome(k,L){                                                                                  // manh khien luc giac: chi hien o dai quet, vien manh
 if(df)return
 hexes.forEach(([e,a,row],n)=>{let d=((a/TAU-k/L*1+row*.07)%1+1)%1,on=d<.34;if(!on)return
  let R=42,ce=C(e),c=[ce*C(a),ce*S(a),S(e)],u=[-S(a),C(a),0],v=[-S(e)*C(a),-S(e)*S(a),ce],g=d<.08?G1:d<.18?G2:d<.26?G3:G4,r=.15,p=i=>{let t=i*PI/3,x=[0,1,2].map(q=>c[q]+r*(C(t)*u[q]+S(t)*v[q])),m=Math.hypot(...x);return [KX+R*x[0]/m,KY+R*x[1]/m,21+R*1.2*x[2]/m]}
  if(c[0]+c[1]<.1)return;{let sx=Math.abs(c[0]-c[1])*R*Q,sy=(c[0]+c[1])*.5*Q*R-R*1.2*c[2]-21+KZ+2;if(sx<17&&sy<14)return}
  for(let i=0;i<6;i++)rod(p(i),p(i+1),.36,g,4)})
}
function arcs(k){let r=q=>{let x=S(k*12.9898+q*78.233)*43758.5453;return x-Math.floor(x)}
 if(df)return;for(let i=0;i<2;i++){let a=ARC[(k+i*2+(k>>2))%4],P=t=>{let R=9+15*t,q=(1-abs(2*t-1));return [KX+R*C(a)+(r(i*7+t*9)-.5)*6*q,KY+R*S(a)+(r(i*5+t*4)-.5)*6*q,KZ+2+t*17+(r(i+t*6)-.5)*5*q]},p=P(0);for(let j=1;j<6;j++){let n=P(j/5);rod(p,n,.5,j>3?G2:G0,4);p=n}}}
function lamps(k,L){
 SI.forEach(([x,y],i)=>{let h=i?58:64;if(!df&&(k+i*12)%24<6)cyl(x,y,h+13,1.4,2.2,RED,8)
  for(let j=0;j<5;j++){let a=.0+j*PI/8,q=((k/L*2-j*.16+i*.4)%1+1)%1,P=(z,o,d)=>[x+(16.95+d)*C(a+o),y+(16.95+d)*S(a+o),z],b=z0(h);if(df&&j%2)continue
   face(df?G5:q<.25?G0:q<.5?G2:G4,P(b+.2,-.05,.5),P(b+.2,.05,.5),P(b+11.6,.05,.5),P(b+11.6,-.05,.5))}})
}
function scaffold(cut){
 let top=min(cut+8,84),P=[[-58,-58],[58,-58],[58,58],[-58,58]]
 for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=4,t=min(top,44)
  for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n;rod([X,Y,2],[X,Y,t],.8,182,5);for(let z=13;z<t;z+=12){rod([X,Y,z],[X2,Y2,z],.6,183,4);if((e+i)%2)rod([X,Y,z-11],[X2,Y2,z],.45,184,4)}}}
 if(cut>28)for(let [x,y] of SI){let f=(i,z)=>[x+21*C(i*PI/2+PI/4),y+21*S(i*PI/2+PI/4),z];for(let i=0;i<4;i++){rod(f(i,4),f(i,min(top,74)),.7,182,5);for(let z=26;z<min(top,74);z+=12)rod(f(i,z),f(i+1,z),.5,183,4)}}
}

// ---- chi tiet them cho ban Blender
function fence(pts,z,h=5,c=BONE,gap=5.2){for(let i=1;i<pts.length;i++){let [x,y]=pts[i-1],[a,b]=pts[i],n=max(1,Math.round(Math.hypot(a-x,b-y)/gap));for(let j=0;j<=n;j++){let t=j/n;rod([x+(a-x)*t,y+(b-y)*t,z],[x+(a-x)*t,y+(b-y)*t,z+h],.42,c,5)}for(let k of [1,.55])rod([x,y,z+h*k],[a,b,z+h*k],.36,k===1?c:SD,5)}}
function extra(){
 // san: khe tam be tong, vach vang, nap cong, vung bao duong
 for(let v of [-40,-18,6,30,50]){rod([-59,v,2.45],[60,v,2.45],.42,104,4);rod([v,-60,2.45],[v,60,2.45],.42,104,4)}
 for(let [x,y,r] of [[-6,53,3.4],[52,40,3],[50,8,2.6]]){cyl(x,y,2.6,r,.5,SD,16,SM);cyl(x,y,3.1,r*.55,.3,CM,12)}
 for(let [x,y,c] of [[-27,-52,CM],[-20,-54,SM]]){box(x,y,2.6,5.4,5,4.6,c,.6,.2,SL);box(x,y,4.6,5.8,5.4,.8,SD,.6,.2)}
 fence([[56,-56],[60,-46],[60.6,-15],[56.6,-9]],2.6,6);fence([[-59,16],[-61,-20],[-58,-46],[-46,-59],[12,-59],[21,-56.6],[45,-59]],2.6,6)
 for(let [x,y] of [[-50,60],[18,60],[58,24]]){cyl(x,y,2.6,1.6,1.4,SD,10);rod([x,y,3],[x,y,12],.7,SM,6);box(x,y,12,3,3,1.6,SD,.5);cyl(x,y,11.4,1.1,.7,AMB,8)}
 // boong-ke: khe tam giap, lan can mai, thung thong gio, anten chao
 let wy=z=>BY+27.6-4*(z-2.6)/19.4,wx=z=>BX+24.6-4*(z-2.6)/19.4
 for(let x of [BX-11,BX+11])rod([x,wy(7)+.3,7],[x,wy(19)+.3,19],.35,SD,4);for(let y of [BY-13,BY+4,BY+12])rod([wx(7)+.3,y,7],[wx(19)+.3,y,19],.35,SD,4)
 fence([[BX+20,BY-20],[BX+20,BY+17],[BX+14,BY+23],[BX-15,BY+23],[BX-20,BY+17]],22,4.4,BONE,6)
 box(BX+13,BY-15,36.8,5,6,2.8,SM,.8,0,SL);cyl(BX-13,BY-13,36.8,2.6,3,SD,14,SM);cyl(BX-13,BY-13,39.8,3.3,1,CL,14,CM)
 // thap: khe tam doc, thang leo, den, van
 SI.forEach(([x,y],i)=>{let h=i?58:64;for(let j=0;j<18;j++){let a=j*TAU/18,P=(z,r)=>[x+r*C(a),y+r*S(a),z];rod(P(h-9.4,17.6),P(h-6.2,17.6),.3,SD,4);box(...P(h-4.9,16.2),1.5,1.5,1,j%2?SD:BONE,.3,a)}
  let a=i?.75:1.15,P=(o,z,r)=>[x+r*C(a)-o*S(a),y+r*S(a)+o*C(a),z];for(let o of [-1.7,1.7])rod(P(o,8,17.4),P(o,h-3,18.6),.42,BONE,5);for(let z=10;z<h-4;z+=2.6)rod(P(-1.7,z,17.5+(z-8)/(h-8)),P(1.7,z,17.5+(z-8)/(h-8)),.36,CL,4)
  for(let j=0;j<8;j++){let b=j*PI/4+.2;cyl(x+18.6*C(b),y+18.6*S(b),6,1.1,2,BONE,8)}
  cyl(x,y,h+3,6.4,.7,T1,20,T1);for(let j=0;j<5;j++){let b=j*TAU/5+.5;cyl(x+7.6*C(b),y+7.6*S(b),h+1.6,1,1.4,j%2?AMB:BONE,8)}})
 // ham loi: bu-long vanh, ong dan nang luong quanh chan, den xanh giua cac tru
 for(let i=0;i<24;i++){let a=(i+.5)*TAU/24;cyl(KX+33*C(a),KY+33*S(a),21.4,.8,1.1,BONE,6)}
 for(let i=0;i<8;i++){let a=OC+(i+.5)*PI/4;for(let u of [-11.4,11.4]){let n=[C(a),S(a)],t=[-S(a),C(a)],P=(z,q)=>[KX+q*n[0]+u*t[0],KY+q*n[1]+u*t[1],z];rod(P(6.4,36.6),P(18,31.9),.34,SD,4)}}
 for(let i=0;i<12;i++){let a=i*TAU/12+.13;box(KX+20.6*C(a),KY+20.6*S(a),25.8,2.4,1.1,.5,G2,0,a)}
}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=24
 grp(0);base();grp(1);bunker();grp(2);silos();grp(3);vault();grp(4);arches();extra()
 if(s.phase<1?s.phase>.88:s.step>=0){grp(5);radar(k,L);core(k,L);lamps(k,L);grp(6);dome(k,L);arcs(k)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
