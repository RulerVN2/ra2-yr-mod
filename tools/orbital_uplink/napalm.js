// Napalm Storage (Latin Union, 2x2 o, ID LTNAPS): kho napalm. Bon cau tren chan thep o sau, hai bon dung co vach cam, de be tong chan tran bao quanh,
// gian ong van, can cau nap va gia bom napalm cua Colibri o truoc; dau dot khi thua chay lien tuc. Dang va chi tiet tu thiet ke.
const K=require('./sovkit'),{U,BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,LIT,E0,PV,PD,T1,T2,AMB,BAR,OL,OD,CR,CD,TR,TD,OR,ZN,F0,F1,F2,F3,Q,DG,wall,quad,slab,courses,star,ball,seed,side,rib,plate,slit,hazard,lathe,duct,base,fence,lattice,lamp,flameSign,flame}=K
const {face,loft,tile,box,cyl,ring,rod,pipe,fan,circ,TAU}=K.kit,{PI,sin:S,cos:C,max,min,abs}=Math
U.pal[SL]=[232,206,160];U.pal[SM]=[204,174,128];U.pal[SD]=[132,108,76]
let df=false
function plaza(){base([[41,26],[36,37],[24,41],[-26,41],[-38,37],[-41,24],[-41,-32],[-34,-41],[34,-41],[41,-34]],[[[41,-4],[36,0],[34,7]],[[-10,41],[-7,36]]])}
// De chan tran: tuong gach thap, go be tong, vach canh bao
function bund(){
 for(let [x,y,a,b,ax] of [[-14,27,24,2.4,1],[13,-9,2.4,27,0],[-37,-6,2.4,31,0],[-12,-36,27,2.4,1]]){loft(tile(x,y,2.6,a+1,b+1,.6),tile(x,y,5,a+.6,b+.6,.6),PD,PV);loft(tile(x,y,5,a,b,.4),tile(x,y,12.6,a-.3,b-.3,.4),SM,SD);loft(tile(x,y,12.6,a+.9,b+.9,.6),tile(x,y,14.6,a+.9,b+.9,.6),CR,CR)}
 let P=side(-14,27,1,()=>2.4),R=side(13,-9,0,()=>2.4);for(let i=0;i<5;i++)rib(P,-21+i*10.5,1.5,2.6,12.6,2.6,1,SL,SL);for(let i=0;i<5;i++)rib(R,-23+i*11.5,1.5,2.6,12.6,2.6,1,SL,SL);hazard(P,-19,-12.4,6,11,1.2);hazard(P,12.4,19,6,11,1.2);quad(T1,R,-10,-2.6,6,11.4,1)
}
// Bon cau: chan thep cheo, dai kinh tuyen, lan can, thang
const X=-18,Y=-17,ZC=39,R0=19
function sphere(){
 for(let i=0;i<8;i++){let a=i*PI/4+PI/8,b=a+PI/4,p=[X+17.4*C(a),Y+17.4*S(a)],q=[X+17.4*C(b),Y+17.4*S(b)];rod([...p,2.6],[...p,ZC-2],1.5,IM,8);cyl(...p,2.6,2.6,2,PD,10,PV);rod([...p,8],[...q,26],.5,ID,4);rod([...q,8],[...p,26],.5,ID,4)}
 let N=32,M=16,at=(a,v,r=R0)=>[X+r*C(a)*C(v),Y+r*S(a)*C(v),ZC+r*S(v)];for(let i=0;i<N;i++)for(let j=0;j<M;j++){let a=i*TAU/N,b=a+TAU/N,v=-PI/2+j*PI/M,w=v+PI/M;if(df&&(i===4||i===5)&&j>8&&j<12){continue}face(j===8?T1:j===7?T2:j===9||j===6?IL:ZN,at(a,v),at(b,v),at(b,w),at(a,w))}
 if(df)ball(X,Y,ZC,R0-1.6,INK,INK)
 for(let i=0;i<8;i++){let a=i*PI/4;for(let j=0;j<12;j++){let v=-PI/2+j*PI/12;rod(at(a,v,R0+.05),at(a,v+PI/12,R0+.05),.36,IM,4)}}
 let P=(u,z,o)=>{let a=DG-u/R0,v=(z-ZC)/R0;return at(a,v,R0+.3+o)};flameSign(P,0,ZC+8.4,5.4,.2)
 cyl(X,Y,ZC+R0-1,6,2,IM,18,IL);for(let i=0;i<10;i++){let a=i*TAU/10,b=a+TAU/10,p=[X+6*C(a),Y+6*S(a)],q=[X+6*C(b),Y+6*S(b)];rod([...p,ZC+R0+1],[...p,ZC+R0+4.4],.3,GL,4);rod([...p,ZC+R0+4.4],[...q,ZC+R0+4.4],.32,GL,4)}
 cyl(X,Y,ZC+R0+1,2.2,3.4,T1,12,IM);duct([[X,Y,ZC+R0+3],[X+2,Y,ZC+R0+9],[X+18,Y-8,ZC+R0+8],[X+27,Y-8,ZC-4],[X+27,Y-8,14]],1.7,IM,{band:OR})
}
// Hai bon dung
function tank(x,y,r,h,c){lathe(x,y,[[r+1.2,2.6],[r+1.2,5]],PD,24);lathe(x,y,[[r,5],[r,h],[r-1.6,h+2.4],[r*.4,h+4.6],[0,h+5]],k=>k===0?ZN:IL,24);for(let z of [13,h-7])lathe(x,y,[[r+.35,z],[r+.35,z+4]],c,24);lathe(x,y,[[r+.5,h-.6],[r+.5,h+.4]],IM,24);for(let z=8;z<h-2;z+=7)lathe(x,y,[[r+.2,z],[r+.2,z+.5]],IM,24)
 let a=.35;for(let s of [-1,1])rod([x+(r+1.4)*C(a+s*.09),y+(r+1.4)*S(a+s*.09),5],[x+(r+1.4)*C(a+s*.09),y+(r+1.4)*S(a+s*.09),h+3],.3,ID,4);for(let z=7;z<h+2;z+=2.4)rod([x+(r+1.4)*C(a-.09),y+(r+1.4)*S(a-.09),z],[x+(r+1.4)*C(a+.09),y+(r+1.4)*S(a+.09),z],.25,ID,4);cyl(x,y,h+4.6,1.5,2.2,GM,10,GL)}
function tanks(){tank(-24.6,14.8,8.6,29,OR);tank(-5,15.6,8.6,df?22:35,OR);duct([[-24.6,14.8,34],[-24.6,14.8,41],[-14.8,15,41]],1.3,IM);if(!df)duct([[-14.8,15,41],[-5,15.4,43],[-5,15.4,38]],1.3,IM)
 duct([[4,17,10],[12,17,10],[12,4,10],[4,-2,10]],1.7,IM,{band:OR});for(let i=0;i<3;i++){let x=5.4,y=-20+i*8;cyl(x,y,2.6,1.4,10,IM,10);ring2(x,y,13.6);}duct([[5.4,-24,9],[5.4,-12,9],[5.4,0,9]],1.5,ID,{band:T1})}
function ring2(x,y,z){for(let i=0;i<10;i++){let a=i*TAU/10,b=a+TAU/10;rod([x+2.2*C(a),y+2.2*S(a),z],[x+2.2*C(b),y+2.2*S(b),z],.5,200,5)}rod([x,y,z-2],[x,y,z+.4],.5,IL,5)}
// San nap: gia bom napalm, can cau, nha bom
function bombs(x,y,z,l=9,r=2.1){let f=(s,R)=>Array.from({length:10},(_,i)=>[x+s,y+R*C(i*TAU/10),z+R*S(i*TAU/10)]);loft(f(-l/2,r*.55),f(-l/2+2,r),OR,OR);loft(f(-l/2+2,r),f(l/2-2.2,r),OR,0);loft(f(l/2-2.2,r),f(l/2,r*.25),IL,IL);let g=(s,k)=>f(s,r+k);loft(g(-.8,.15),g(.6,.15),GL,0);for(let [a,b] of [[1,0],[0,1]])for(let s of [-1,1])face(ID,[x-l/2,y,z],[x-l/2+2.4,y,z],[x-l/2+.6,y+s*a*r*1.5,z+s*b*r*1.5],[x-l/2-1,y+s*a*r*1.5,z+s*b*r*1.5])}
const CX=27,CY=22
function pad(){
 loft(tile(24,30,2.6,14,8.6,1.6),tile(24,30,4.2,13.4,8,1.4),PD,PV);for(let s of [-1,1])for(let x of [17,31])box(x,30+s*3.4,4.2,1.8,1.6,8,ID,.2,0,IM);
 for(let j=0;j<3;j++)for(let i=0;i<2;i++){if(df&&j===2)continue;bombs(24,27.4+i*5.2-(j===2?-2.6*(i?-1:1)*0:0),6.4+j*4.5,j===2?9:10)}
 box(27,-24,2.6,16,18,15,BM,1,0,BD);let P=side(27,-24,0,()=>8),R=side(27,-24,1,()=>9);courses(P,-9,9,5,17,2.6);courses(R,-8,8,5,17,2.6);slit(P,-3.6,9.6,2.6,2.6,!df);quad(INK,P,2,7,2.6,11.6,.3);plate(P,2.4,6.6,2.8,11,.5,ID);slit(R,0,9.6,3.4,2.6,!df);loft(tile(27,-24,17.6,9,10,1),tile(27,-24,19.6,9.6,10.6,1),T1,T2);for(let i=0;i<5;i++)face(i%2?TR:TD,[17,-34.6+i*4.3,19.6],[17,-30.4+i*4.3,19.6],[27,-30.4+i*4.3,25],[27,-34.6+i*4.3,25]);for(let i=0;i<5;i++)face(i%2?TD:TR,[37,-34.6+i*4.3,19.6],[37,-30.4+i*4.3,19.6],[27,-30.4+i*4.3,25],[27,-34.6+i*4.3,25]);for(let y of [-34.6,-13.1])face(BL,[17.4,y,19.6],[36.6,y,19.6],[27,y,24.8]);cyl(33,-31,20,1.6,12,IM,12,ID)
 box(35,-4,2.6,6,6,5,OL,.4,0,OD);box(35,3,2.6,6,5,4,OD,.3,.1,OL);for(let i=0;i<3;i++)cyl(22.6+(i%2)*5.6,4+i*3.4,2.6,2.4,6,i===1?T1:OR,14,IM)
}
const FX=33,FY=-33,FT=62
function flare(){let t=df?40:FT;lattice(38-4,-37,20,t-6,3,1.4,IM,7)}
// ---- phan dong: lua dot khi, moc cau dua bom len xuong, den ----
function crane(k,L){let b=df?.35:.5-.5*C(k*TAU/L),x=9,y=33;cyl(x,y,2.6,3,3,PD,14,PV);lattice(x,y,5,30,2.4,1.8,GM,6);box(x,y,30,4.6,4.6,2.6,GM,.4,0,GL);let e=[24,31.6,36];rod([x,y,33],e,.8,GM,5);rod([x,y,38],e,.4,IM,4);rod([x,y,32],[x,y,38],.6,GM,5);rod([x,y,34],[x-7,y+1,35],.8,GM,5);box(x-7,y+1,32,3.6,3.6,4,ID,.3,0,IM);let z=23+b*6;rod(e,[e[0],e[1],z+3],.28,INK,4);if(!df)bombs(24,31.6,z,9)}
function live(k,L){crane(k,L);flame(34,-37,df?39:FT-3,df?2.4:3.6,df?9:16,k,L,2,[.05,-.05])}
function blink(k){if(df)return;let on=k<8;for(let [x,y,s] of [[-37,24.6,1],[13,18.6,0],[-37,-36,1]])lamp(x,y,14.6,on===!!s?200:T2)}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=16
 grp(0);plaza();grp(1);bund();grp(2);sphere();tanks();grp(3);pad();flare()
 if(s.phase<1?s.phase>.9:s.step>=0){grp(5);live(k,L);grp(6);blink(k)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);K.scaffold(s.cutZ,39,60)}
})
