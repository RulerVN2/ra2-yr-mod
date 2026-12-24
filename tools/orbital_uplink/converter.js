// Nuclear Converter (Eastern Bastion, 2x2 o, ID EBNCNV): xuong nap hat nhan cho dan. Mam xoay sau vo dan quanh cot sang xanh, may ep tren gian thep len xuong,
// mot thap giai nhiet o sau, buong dieu khien boc chi o truoc, day thung chat thai. Dang va chi tiet tu thiet ke.
const K=require('./sovkit'),{U,BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,LIT,E0,PV,PD,T1,T2,AMB,BAR,OL,OD,CR,CD,ZN,N0,N1,N2,N3,Q,DG,wall,quad,slab,courses,star,ball,seed,side,rib,plate,slit,hazard,lathe,duct,base,fence,lattice,lamp,trefoil}=K
const {face,loft,tile,box,cyl,ring,rod,pipe,fan,circ,TAU}=K.kit,{PI,sin:S,cos:C,max,min,abs}=Math
let df=false
function plaza(){base([[41,26],[36,37],[24,41],[-24,41],[-37,37],[-41,24],[-41,-32],[-33,-41],[33,-41],[41,-33]],[[[-41,2],[-36,6],[-35,13]],[[16,41],[18,36]]])}
// Thap giai nhiet
const TX=-19,TY=-20
function tower(){let h=74,cut=df?52:h,pr=[...Array(12)].map((_,k)=>{let t=k/11;return [19.6-11*t+5.4*t**3,2.6+(h-2.6)*t]}).filter(p=>p[1]<=cut);lathe(TX,TY,pr,(k,i)=>seed(i,k*3)<.2?SL:SM,28);let [r,z]=pr[pr.length-1];lathe(TX,TY,[[r+.8,z-8],[r+.9,z-3.4]],T1,28);lathe(TX,TY,[[r+.9,z-1.4],[r+1.2,z+1.2],[r-1.2,z+1.2],[r-2,z-9]],k=>k===2?INK:CR,28);lathe(TX,TY,[[r-1.6,z-6],[0,z-6]],df?INK:N3,24);for(let i=0;i<14;i++){let a=i*TAU/14;rod([TX+21.4*C(a),TY+21.4*S(a),2.6],[TX+18*C(a),TY+18*S(a),12],1,PD,6)}
 for(let a of [.2,1.37]){let f=z=>{let t=(z-2.6)/(h-2.6);return 19.6-11*t+5.4*t**3+.5};for(let z=10;z<cut-10;z+=5)rod([TX+f(z)*C(a),TY+f(z)*S(a),z],[TX+f(z+5)*C(a),TY+f(z+5)*S(a),z+5],.7,IM,5)}}
// Be nap: chau tron bat giac, vach canh bao, mam xoay la phan dong
const MX=12,MY=10,MZ=17
function pit(){let O=(z,r)=>circ(MX,MY,z,r,8,PI/8),AP=C(PI/8);loft(O(2.6,26.6),O(6,25.6),PD,PV);loft(O(6,24.6),O(14,23.6),SM,SD);loft(O(12.6,24.8),O(15,24.8),T1,T2);loft(O(15,25.8),O(17,25.8),IM,IL);lathe(MX,MY,[[24,17.05],[21,17.1]],(k,i)=>i%2?GL:INK,32);cyl(MX,MY,16.9,21,.3,ID,32,ID)
 for(let i=0;i<8;i++){let a=i*PI/4;if(C(a-DG)<-.4)continue;let P=wall(MX,MY,a,z=>(24.6-.125*(z-6))*AP);if(i!==1){plate(P,-6,6,6.6,11.6,.8,ID);quad(df?ID:N2,P,-4.4,4.4,8.4,10,1.3)}let e=a+PI/8;for(let g of [a-PI/8,e])loft(tile(MX+25*C(g),MY+25*S(g),2.6,3,2.2,.5,g),tile(MX+23.6*C(g),MY+23.6*S(g),17.6,2.2,1.9,.4,g),BM,BL)}}
// Gian ep: hai tru, xa ngang, dong co
function gantry(){for(let s of [-1,1]){let x=MX+s*19*Q,y=MY-s*19*Q;loft(tile(x,y,14,4,4,.8,DG),tile(x,y,24,3.2,3.2,.6,DG),IM,IL);lattice(x,y,24,df&&s>0?40:58,3.4,2.8,IM,6);if(!(df&&s>0)){box(x,y,36,6.4,6.4,2.4,T1,.4,DG,IL);box(x,y,57,8,8,4,ID,.6,DG,IM)}}
 if(df){rod([MX-19*Q,MY+19*Q,60],[MX+8,MY-8,38],2,ID,6);return}box(MX,MY,59,44,6.6,6,IM,.6,-DG,IL);let q=wall(MX,MY,DG,3.3);hazard(q,-20,20,60,62.6,.2);quad(T1,q,-4.6,4.6,59.4,64.6,.5);trefoil(q,0,62,2.6,.8);cyl(MX,MY,65,5.4,4.4,ID,18,IM);lathe(MX,MY,[[5.8,67],[5.8,68.2]],T1,18);cyl(MX,MY,69.4,3,1.6,IM,14,IL);cyl(MX,MY,50,3.4,9.4,ID,16,IM)
 duct([[MX-3,MY-3,67],[MX-10,MY-10,72],[TX+14,TY+14,66],[TX+10,TY+10,50]],2.2,IM,{band:T1,step:7})}
// Buong dieu khien boc chi goc trai va day thung
function cabin(){let x=-27,y=24;loft(tile(x,y,2.6,12.6,13.6,2.4),tile(x,y,6,12,13,2.2),PD,PV);loft(tile(x,y,6,11,12,2),tile(x,y,20,10,11,2),SM,SD);for(let ax of [0,1]){let P=side(x,y,ax,z=>(ax?12:11)-.07*(z-6)),L=ax?9:10;courses(P,-L,L,8,19,2.6);for(let s of [-1,1])rib(P,s*(L-1.6),1.6,6,18,2.4,1,BM,BL);slit(P,0,12.4,4.8,3,!df,N2)}loft(tile(x,y,18.6,11.2,12.2,2.2),tile(x,y,20.8,11.2,12.2,2.2),T1,T2);loft(tile(x,y,20.8,12.4,13.4,2.4),tile(x,y,22.8,12.4,13.4,2.4),IM,IL);loft(tile(x,y,22.8,10,11,2),tile(x,y,23,10,11,2),CD,CD);fan(x-3,y+3,23,3.6);box(x+4,y-4,23,6,7,3.6,ID,.5,0,IM);rod([x-7,y-8,23],[x-7,y-8,df?28:40],.4,IL,5)
 duct([[x+6,y-13,12],[x+8,y-20,12],[x+18,y-22,12]],2.2,IM,{band:0});for(let [a,b,c] of [[-6,37,1],[0,37.4,1],[-3,32,1],[33,-14,1],[33,-20,1],[27.6,-17,1]]){cyl(a,b,2.6,2.5,6.4,GL,14,IM);lathe(a,b,[[2.65,5],[2.65,6.6]],INK,14)}box(31,-30,2.6,11,10,7,OL,.4,0,OD);box(31,-30,9.6,10,9,.8,OD,.3);let P=side(31,-30,0,()=>5.5);trefoil(P,0,6,2.6,.2);for(let i=0;i<3;i++)shell(34,30+0*i,2.6,1.7)}
// Vo dan phao dung thang
function shell(x,y,z,r,glow){lathe(x,y,[[r,z],[r,z+r*3]],GM,12);lathe(x,y,[[r+.15,z+r*3],[r+.15,z+r*3.5]],glow||T1,12);lathe(x,y,[[r,z+r*3.5],[r*.9,z+r*4.4],[r*.5,z+r*5.4],[0,z+r*5.9]],glow?IL:OL,12)}
// ---- phan dong ----
function live(k,L){
 let t=k/L,mv=t<.5?0:(1-C((t-.5)*TAU))/2,a0=(df?0:mv)*PI/3,dn=df?0:t<.5?S(t*TAU)**2*.999:0,hot=!df&&t>.12&&t<.4;cyl(MX,MY,17.2,18.6,2.4,IM,30,IL);lathe(MX,MY,[[18.9,17.6],[18.9,19]],T1,30);lathe(MX,MY,[[18.4,19.65],[17.4,19.7]],BAR,30)
 for(let i=0;i<6;i++){let a=a0+i*PI/3+DG;if(df&&i===2)continue;let x=MX+12.6*C(a),y=MY+12.6*S(a);cyl(x,y,19.6,3.7,1.2,ID,14,IM);shell(x,y,20.8,2.5,df?0:N2)}
 cyl(MX,MY,19.6,5.4,3,ID,18,IM);if(!df){lathe(MX,MY,[[3.4,22.6],[3.4,50-dn*10]],hot?N0:N1,14);lathe(MX,MY,[[4.3,26+dn*4],[4.3,27.4+dn*4]],N2,14);lathe(MX,MY,[[4.3,36+dn*3],[4.3,37.4+dn*3]],N2,14)}
 let z=48-dn*13;if(!df){cyl(MX,MY,z+3,3,56-z,IL,14);lathe(MX,MY,[[7,z],[7,z+3.4],[4,z+5]],k=>k?IL:T1,20);for(let i=0;i<6;i++){let a=i*PI/3+DG;rod([MX+5*C(a),MY+5*S(a),z+1.6],[MX+12.6*C(a),MY+12.6*S(a),z+1.6],.9,IM,6);cyl(MX+12.6*C(a),MY+12.6*S(a),z-1,2.7,3.4,IM,12,IL)}}
}
function blink(k,L){if(df)return;let on=k<8;for(let s of [-1,1])lamp(MX+s*19*Q,MY-s*19*Q,61,on===(s<0)?200:T2)}
U.scene((s,grp)=>{
 df=s.df;let k=max(0,s.step),L=16
 grp(0);plaza();grp(1);tower();grp(2);pit();gantry();grp(3);cabin()
 if(s.phase<1?s.phase>.9:s.step>=0){grp(5);live(k,L);grp(6);blink(k,L)}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);K.scaffold(s.cutZ,39,66)}
})
