// Latin War Lab (Latin Union, 3x3 o, ID LTWLAB): xuong thu vu khi trong phao dai gach. Tuong nghieng co choi canh tron o goc (kieu phao dai ven bien),
// tren la nha xuong mai rang cua lop ngoi dat nung, kinh sang den; hai ong khoi, thap dot khi thua phut lua, be thu dong co ngoai san.
// Doi trong cua Red Star Citadel. Vai tro theo nha nghien cuu rieng tung phe cua Mental Omega, dang va chi tiet tu thiet ke.
const K=require('./sovkit'),{U,BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,LIT,E0,PV,PD,T1,T2,AMB,BAR,OL,OD,CR,CD,TR,TD,OR,F0,F1,F2,F3,ZN,Q,DG,wall,quad,slab,courses,star,ball,seed,side,rib,plate,slit,hazard,lathe,duct,base,fence,lattice,lamp,flameSign,flame}=K
const {face,loft,tile,box,cyl,ring,rod,pipe,fan,circ,TAU}=K.kit,{PI,sin:S,cos:C,max,min,abs}=Math
U.pal[SL]=[232,206,160];U.pal[SM]=[204,174,128];U.pal[SD]=[132,108,76]                                    // da vang cat, sang hon gach nga
let df=false
function plaza(){base([[62,34],[54,56],[34,62],[-34,62],[-60,56],[-62,30],[-62,-52],[-52,-62],[52,-62],[62,-50]],[[[-62,4],[-56,10],[-54,20]],[[8,62],[12,56]],[[62,6],[56,2]]])}
// Phao dai: khoi vuong tuong nghieng, chan be tong, gio phao va lo chau mai
const BX=-4,BY=-6,A=z=>52-.2*(z-6),B=z=>50-.2*(z-6),ZT=25
function fort(){
 loft(tile(BX,BY,2.6,54.6,52.6,6),tile(BX,BY,7,53,51,5),PD,PV);loft(tile(BX,BY,7,A(7),B(7),4),tile(BX,BY,ZT,A(ZT),B(ZT),4),SM,CD)
 for(let ax of [0,1]){let P=side(BX,BY,ax,ax?B:A),L=(ax?A:B)(14)-3;courses(P,-L,L,9,24,2.7);[...Array(5)].forEach((_,i)=>{let u=-L+(i+.5)*2*L/5;if(ax===1&&i===2||ax===0&&i>0&&i<4)return;slit(P,u,15,3.4,2.6,!df||(i+ax)%3===0)});for(let i=0;i<=5;i++){let u=-L+i*2*L/5;if(ax===0&&i>1&&i<4)continue;rib(P,u,1.8,7,22,5,2,SL,SL)}
  slab(CR,P,-L-2,L+2,22,24,2.6,CR)}
 let R=(z0,z1,e,c,cap)=>loft(tile(BX,BY,z0,A(ZT)+e,B(ZT)+e,5),tile(BX,BY,z1,A(ZT)+e,B(ZT)+e,5),c,cap);R(24,26.6,2.4,T1,T2);R(26.6,28.6,3.4,CR,CR);R(28.6,28.9,.4,CD,CD)
 for(let ax of [0,1]){let P=side(BX,BY,ax,(ax?B:A)(ZT)+2.6),L=(ax?A:B)(ZT)-6;for(let i=0;i<8;i++){let u=-L+(i+.5)*2*L/8;if(df&&(i*3+ax)%7===2)continue;if(ax===0&&i>1&&i<6)continue;rib(P,u,3.2,28.6,32.6,.5,0,SL,CR)}}
}
// Choi canh tron co non ngoi o goc tuong
function garita(x,y,h=1){
 lathe(x,y,[[2,15],[8.2,22],[8.6,26.6]],SL,20);lathe(x,y,[[8.9,24.4],[9.6,25],[9.6,26.6],[8.9,27.2]],CR,20);cyl(x,y,26.6,7.6,13*h,SM,20,ID);for(let i=0;i<8;i++){let a=i*PI/4+PI/8,P=wall(x,y,a,7.5);quad(INK,P,-1.5,1.5,31,36.4,.25);if(!df||i%3===0)quad(LIT,P,-1.1,1.1,31.4,34.4,.4)}
 lathe(x,y,[[7.6,38.6],[9.6,39.4],[9.4,40.8]],CR,20);if(df&&h===1&&x>0){lathe(x,y,[[9.4,40.8],[6.6,44]],(k,i)=>i%2?TR:TD,20);return}lathe(x,y,[[9.4,40.8],[6.6,44.8],[3.2,48],[.8,49.8]],(k,i)=>(i+k)%2?TR:TD,20);ball(x,y,51,1.7,GM,GL);rod([x,y,52],[x,y,56],.4,GM,5)
}
// Nha xuong mai rang cua: 4 nhip, mat doc la kinh, mat thoai la ngoi
const HX0=-50,HX1=14,HY0=-49,HY1=30,HZ=49
function hall(){
 let cx=(HX0+HX1)/2,cy=(HY0+HY1)/2,hx=(HX1-HX0)/2,hy=(HY1-HY0)/2;loft(tile(cx,cy,28.6,hx,hy,1),tile(cx,cy,HZ,hx,hy,1),BM,BD);loft(tile(cx,cy,28.6,hx+1.6,hy+1.6,1.4),tile(cx,cy,31.4,hx+1,hy+1,1.2),CD,CR)
 for(let ax of [0,1]){let P=side(cx,cy,ax,ax?hy:hx),L=ax?hx:hy,n=ax?4:4,w=2*L/n;courses(P,-L,L,32,HZ-1,2.4);for(let i=0;i<=n;i++)rib(P,max(-L+1.6,min(L-1.6,-L+i*w)),1.7,31,HZ,2.2,2,SL,SL)
  for(let i=0;i<n;i++){let u=-L+(i+.5)*w,lit=!df?(i*3+ax)%4<2:i===2;slab(SL,P,u-6,u+6,33.4,34.6,1.4,CR);quad(INK,P,u-5.4,u+5.4,34.6,43.6,.25);if(lit)quad(LIT,P,u-5,u+5,35,43.2,.4);else quad(ID,P,u-5,u+5,38,43.2,.4);for(let m of [-2.6,0,2.6])quad(ID,P,u+m-.3,u+m+.3,34.6,43.6,.6);quad(ID,P,u-5.4,u+5.4,39.2,39.8,.6)}
  slab(T1,P,-L,L,45.2,HZ-.6,1.5,T1)}
 let n=4,w=(HY1-HY0)/n,z0=HZ,h=13;for(let i=0;i<n;i++){let y0=HY0+i*w,y1=y0+w,x0=HX0-1.4,x1=HX1+1.4,yy=y1-1.4                                // dinh o gan mat truoc: mat kinh dung quay ra trai man hinh
  face(CD,[x0,y0,z0],[x1,y0,z0],[x1,yy,z0+h],[x0,yy,z0+h]);let m=16;for(let j=0;j<m;j++){let a=x0+(x1-x0)*j/m,b=x0+(x1-x0)*(j+1)/m,brk=df&&i===2&&j>8&&j<13;if(brk)continue;for(let q=0;q<3;q++){let f=t=>[y0+(yy-y0)*t,z0+h*t],[ya,za]=f(q/3),[yb,zb]=f((q+1)/3);loft([[a+.2,ya,za+.9],[b-.2,ya,za+.9],[b-.2,yb,zb+.1],[a+.2,yb,zb+.1]],[[a+.6,ya,za+1.7],[b-.6,ya,za+1.7],[b-.6,yb,zb+.9],[a+.6,yb,zb+.9]],(j+q)%3?TR:TD,(j*5+q+i)%4?TR:TD)}}
  if(df&&i===2)for(let j of [9,10.5,12])rod([x0+(x1-x0)*j/m,y0,z0+.6],[x0+(x1-x0)*j/m,yy,z0+h],.6,ID,4)
  for(let x of [x0,x1])face(BM,[x,y0,z0],[x,y1,z0],[x,y1,z0+1],[x,yy,z0+h]);face(CR,[x1+.2,y0,z0+.4],[x1+.2,y0,z0+2.2],[x1+.2,yy,z0+h+1.6],[x1+.2,yy,z0+h-.2]);{let r=[x1+.15,(y0+y1)/2+3.4,z0+5];face(INK,...Array.from({length:12},(_,q)=>[r[0],r[1]+2.6*C(q*TAU/12),r[2]+2.6*S(q*TAU/12)]));if(!df)face(LIT,...Array.from({length:12},(_,q)=>[r[0]+.15,r[1]+2.1*C(q*TAU/12),r[2]+2.1*S(q*TAU/12)]))}
  let Y=yy+.2;face(INK,[x0,Y,z0],[x1,Y,z0],[x1,Y,z0+h-.4],[x0,Y,z0+h-.4]);for(let j=0;j<8;j++){let a=x0+(x1-x0)*j/8+.6,b=x0+(x1-x0)*(j+1)/8-.6;if(df?(j+i)%4===0:(j*3+i*5)%7<3)face(LIT,[a,Y+.2,z0+1.4],[b,Y+.2,z0+1.4],[b,Y+.2,z0+h-2],[a,Y+.2,z0+h-2]);else face(ID,[a,Y+.2,z0+5],[b,Y+.2,z0+5],[b,Y+.2,z0+h-2],[a,Y+.2,z0+h-2])}
  box((x0+x1)/2,yy,z0+h-.6,x1-x0+1.4,2.4,2.2,IM,.3,0,IL);box((x0+x1)/2,Y+.5,z0+5.8,x1-x0,.5,.7,IM)}
}
// Hai ong khoi gach thep, vanh mau phe
function stacks(){for(let [x,y,h] of [[-38,-52,98],[-20,-54,90]]){let t=df&&x>-30?70:h;loft(tile(x,y,28,8.4,7,1),tile(x,y,56,7.4,6.4,1),BM,BL);lathe(x,y,[[6.4,56],[5,t-6],[5,t-4]],(k,i)=>BD,18);for(let z=60;z<t-10;z+=6)lathe(x,y,[[6.5-.034*(z-56),z],[6.5-.034*(z-56),z+.9]],SD,18);lathe(x,y,[[5.8,t-16],[5.7,t-8]],T1,18);lathe(x,y,[[6.4,t-4.6],[6.6,t-1.4],[5.4,t],[4,t],[4,t-6]],k=>k>2?INK:IL,18);lathe(x,y,[[4,t-3],[0,t-3]],INK,18)}}
// Khoi cua chinh mat phai: cong vom da, cua cuon, doc cho xe thu
const GX=44,GY=-2
function gate(){
 let P=side(GX-1,GY,0,()=>8);loft(tile(GX-4,GY,2.6,13,25,2),tile(GX-4,GY,36,11.6,23.6,2),SL,CD);courses(side(GX-4,GY,0,z=>13-.042*(z-2.6)),-22,22,8,34,2.7);courses(side(GX-4,GY,1,z=>25-.042*(z-2.6)),-10,10,8,34,2.7)
 let q=side(GX-4,GY,0,z=>13-.042*(z-2.6)),arc=(r,z,o)=>Array.from({length:13},(_,i)=>q(r*C(PI-i*PI/12),z+r*.8*S(i*PI/12),o));for(let s of [-1,1]){rib(q,s*20,3.4,2.6,34,4,2.4,CR,CR);rib(q,s*20,4,2.6,8,5.6,4.8,PD,PV)}
 let a=arc(16,17,1.6),b=arc(13,17,1.6),c=arc(13,17,.3);for(let i=0;i<12;i++){face(i%2?CR:SL,a[i],a[i+1],b[i+1],b[i]);face(SD,b[i],b[i+1],c[i+1],c[i])}for(let s of [-1,1])slab(CR,q,s<0?-16:13,s<0?-13:16,2.6,17,1.6,CR);face(INK,...arc(13,17,.25));quad(INK,q,-13,13,2.6,17,.25)
 let up=df?9:7;for(let i=0;i<9;i++){let z=up+i*2.4,w=z<17?12.4:12.4*Math.sqrt(max(0,1-((z-17)/10.4)**2));if(w>2)slab(i%2?IM:ID,q,-w,w,z,z+2,.8,IL)}if(!df)quad(LIT,q,-12.4,12.4,2.8,up,.4);hazard(q,-12.4,12.4,up-.4,up+1.8,1.1)
 loft(tile(GX-4,GY,34.6,13.6,25.6,2.4),tile(GX-4,GY,37.4,13.6,25.6,2.4),T1,T2);loft(tile(GX-4,GY,37.4,14.6,26.6,2.6),tile(GX-4,GY,39.6,14.6,26.6,2.6),CR,CR);loft(tile(GX-4,GY,39.6,11.4,23.4,2),tile(GX-4,GY,39.9,11.4,23.4,2),CD,CD);for(let i=0;i<6;i++)if(!(df&&i===4))rib(side(GX-4,GY,0,()=>13.4),-20+i*8,2.8,39.6,43.4,.3,0,SL,CR);for(let s of [-6,6])rib(side(GX-4,GY,1,()=>25.4),s,2.8,39.6,43.4,.3,0,SL,CR)
 flameSign(q,0,31.6,4,2.2);let w=12;loft([[GX+7,GY-w,2.6],[GX+7,GY+w,2.6],[61,GY+w,2.6],[61,GY-w,2.6]],[[GX+7,GY-w,4.2],[GX+7,GY+w,4.2],[61,GY+w,2.8],[61,GY-w,2.8]],PD,PV);for(let s of [-1,1])for(let i=0;i<3;i++)lamp(GX+10+i*3.4,GY+s*(w+2),2.6,df?ID:i%2?LIT:AMB)
}
// Thap dot khi thua (ngon lua la phan dong) va bon nhien lieu o goc phai sau; be thu dong co goc truoc
const FX=40,FY=-46
function flare(){let t=df?58:84;loft(tile(FX,FY,2.6,11,10,2),tile(FX,FY,30,10,9,2),SM,CD);loft(tile(FX,FY,27.6,11.4,10.4,2.4),tile(FX,FY,30.4,11.4,10.4,2.4),CR,CR);lattice(FX,FY,30,t-8,7,2.6,IM,8);cyl(FX,FY,30,2.1,t-32,IL,12);for(let z=40;z<t-10;z+=13)cyl(FX,FY,z,2.6,1.6,T1,12);lathe(FX,FY,[[2.1,t-6],[4.4,t-2],[4.4,t],[3.2,t],[2,t-4]],k=>k>2?INK:IM,16)
 duct([[FX,FY+2,34],[FX-8,FY+8,34],[FX-22,FY+8,34]],2.4,IM,{band:OR});lathe(FX+13,FY+10,[[6.4,2.6],[6.4,20],[4.4,23],[0,24]],k=>k===0?ZN:IL,20);lathe(FX+13,FY+10,[[6.6,12],[6.6,16]],OR,20);cyl(FX+13,FY+10,23.6,1.2,2,IM,10)}
function yard(){
 let x=-28,y=53;box(x,y,2.6,24,11,2.2,ID,.6,0,IM);for(let s of [-1,1])box(x+s*7,y,4.8,2.4,8,5.4,OR,.4,0,GL);rod([x-9,y,12.6],[x+7,y,12.6],3.6,IL,14);for(let i=0;i<4;i++)rod([x-7+i*4,y,12.6],[x-6+i*4,y,12.6],4.1,i%2?IM:ID,14);lathe2(x+7,y,12.6);box(x-13,y,2.6,4,8,8,ID,.4,0,IM)
 box(8,54,2.6,9,7,6,OL,.4,0,OD);box(8,54,8.6,8,6,.8,OD,.3);box(17.6,54.6,2.6,7,6,4.6,OD,.4,.1,OL);for(let i=0;i<3;i++)cyl(29+i*6,54-i*1.4,2.6,2.7,6.6,i===1?T1:OR,14,IM);cyl(32,48.8,2.6,2.7,6.6,ID,14,IL)
}
function lathe2(x,y,z){let R=[3.6,2.6,4.4],X=[0,3,8];for(let i=1;i<3;i++){let a=circ(0,0,0,R[i-1],14).map(([u,v])=>[x+X[i-1],y+u,z+v]),b=circ(0,0,0,R[i],14).map(([u,v])=>[x+X[i],y+u,z+v]);loft(a,b,i===1?IM:ID,0)}face(INK,...circ(0,0,0,4.2,14).map(([u,v])=>[x+7.6,y+u,z+v]))}
// ---- phan dong: lua thap dot, lua dong co thu, den bao ----
function live(k,L){
 if(df){flame(FX,FY,57,3.2,9,k,L,1);return}flame(FX,FY,83.4,4.6,21,k,L,0,[.05,-.05])
 let j=k*TAU/L,p=[-12.4,53,12.6];[[F3,4,13],[F2,3.3,10],[F1,2.5,7],[F0,1.5,4]].forEach(([c,r,l],m)=>{let n=10,q=l*(1+.12*S(3*j+m)),e=m*.7,f=(s,R)=>circ(0,0,0,R,n).map(([u,v])=>[p[0]+s+e,p[1]+u+e,p[2]+v]);loft(f(0,r*.8),f(q*.35,r),c,0);loft(f(q*.35,r),f(q,.1),c,0)})
}
function blink(k){if(df)return;let P=side(GX-4,GY,0,()=>13),on=k<8;for(let s of [-1,1])quad(on===(s<0)?200:T2,P,s*15.6-1.3,s*15.6+1.3,30,32.6,1.4);ball(-38,-52,99.4,1.2,on?200:T2)}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=16
 grp(0);plaza();grp(1);fort();garita(BX-A(26)+3,BY+B(26)-3);garita(BX+A(26)-4,BY+B(26)-4);grp(2);hall();stacks();grp(3);gate();flare();yard()
 if(s.phase<1?s.phase>.9:s.step>=0){grp(5);live(k,L);grp(6);blink(k)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);K.scaffold(s.cutZ,59,84)}
})
