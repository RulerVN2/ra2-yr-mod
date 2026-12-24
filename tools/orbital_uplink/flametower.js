// Flame Turret (Latin Union, 1x1 o, ID LTFTUR): thap phun lua tha bang chieu ho tro. Be vuong vat goc bang gach dat nung, hai binh napalm dung o sau,
// cot thep giua, dau quay la hop giap co voi phun to va ngan, vo dan nhiet duc lo, ngon lua moi o mieng. Dang khac han Sentry Gun (be tron, vom, hai nong) va Flak Cannon.
// Dung nhu cac nha co thap: build.js, dump.js, tools/blender/nha.py, tools/blender/ghep.py
const K=require('./sovkit'),{U,BL,BM,BD,SL,SM,SD,IL,IM,ID,INK,GL,GM,GD,LIT,PV,PD,T1,T2,BAR,CR,CD,TR,TD,OR,ZN,F0,F1,F2,F3,wall,quad,star,side,rib,hazard,lathe,duct,flameSign}=K
const {face,loft,tile,box,cyl,ring,rod,pipe,circ,TAU}=K.kit,{PI,sin:S,cos:C,min}=Math
U.pal[SL]=[206,180,136];U.pal[SM]=[178,150,108];U.pal[SD]=[118,96,68];U.pal[CR]=[158,150,134];U.pal[ZN]=[146,146,142];U.pal[IL]=[158,158,154];U.pal[IM]=[112,112,110];U.pal[ID]=[74,74,74];U.pal[BM]=[196,146,118];U.pal[BL]=[210,164,138]
let df=false
const HX=20.6
function base(){
 let o=(z,r,c)=>[[r,-r+c],[r,r-c],[r-c,r],[-r+c,r],[-r,r-c],[-r,-r+c],[-r+c,-r],[r-c,-r]].map(([x,y])=>[x,y,z])
 loft(o(0,18.6,5),o(1.6,18.2,5),PD,PV);loft(o(1.6,16.6,5),o(3.4,16.2,5),SD,SM);loft(o(3.4,15.6,5),o(8.4,12.6,4.4),BM,BL);loft(o(8.4,13.6,4.6),o(10.2,13.4,4.6),CR,CR)
 for(let ax of [0,1]){let P=side(0,0,ax,z=>15.6-(z-3.4)*.6);for(let s of [-1,1])rib(P,s*8,1.5,1.6,8.8,3,1.2,SL,SL)
  quad(IM,P,-5,5,3.8,8.2,.6);quad(ax&&df?ID:T1,P,-4.4,4.4,4.2,7.8,.9);quad(T2,P,-4.4,4.4,7,7.8,1)}
 // cot giua: than tru, dai kep, cap
 lathe(0,0,[[8.6,10.2],[8.6,12],[6.4,13],[5.6,18.4],[7.6,19.6],[7.6,HX]],k=>[IM,IL,ID,IM,IL][k],20)
 for(let i=0;i<8;i++){let a=i*TAU/8+.2;rod([6.9*C(a),6.9*S(a),12.6],[6.3*C(a),6.3*S(a),19],.55,IL,5)}
 // hai binh napalm dung phia sau, dai cam, van dong, ong dan
 for(let [x,y] of [[-12.4,5.4],[5.4,-12.4]]){let r=4.6,h=df&&x<0?17:22;lathe(x,y,[[r+.7,3],[r+.7,5],[r,5.4],[r,h],[r*.72,h+2],[r*.2,h+2.8]],k=>k<2?ID:k===2?ZN:IL,18);for(let z of [8,h-5])lathe(x,y,[[r+.3,z],[r+.3,z+2.8]],OR,18);cyl(x,y,h+2.2,1.1,1.6,GM,8,GL);lathe(x,y,[[r+.35,(h+5)/2],[r+.35,(h+5)/2+.7]],IM,18)
  if(!(df&&x<0))duct([[x,y,h+3],[x*.86,y*.86,h+5],[x*.45,y*.45,17],[x*.3,y*.3,14]],1,IM,{band:OR})}
 // thung napalm du tru va bao cat o goc truoc
 for(let [x,y,c] of [[13.6,-6.6,T1],[14.4,-11,OR]]){cyl(x,y,1.6,2.1,5.2,c,12,IM);ring(x,y,3.6,2.3,2,.5,IM,IM,IM,12)}
}
function turret(h,dz=0){
 let f=[C(h),S(h)],r=[-S(h),C(h)],k=1.25,P=(x,y,z)=>[k*(x*f[0]+y*r[0]),k*(x*f[1]+y*r[1]),HX+dz+k*z]
 let B=(x,y,z,a,b,t,c,cap=c,sh=0,fr=0)=>{let q=(z,e,g)=>[[x-a/2+e,y-b/2+e*.6],[x+a/2-g,y-b/2+e*.6],[x+a/2-g,y+b/2-e*.6],[x-a/2+e,y+b/2-e*.6]].map(([u,v])=>P(u,v,z));loft(q(z,0,0),q(z+t,sh,fr||sh),c,cap)}
 let R=(a,b,y,z,q,c,n=12)=>rod(P(a,y,z),P(b,y,z),q*k,c,n)
 cyl(0,0,HX+dz,8.6,1.5,IM,22,IL,8.2)
 // hop giap, mai vat, ma giap mau phe
 B(-1,0,1.2,14,10,5.4,BM,BM,.3,1);B(-1.4,0,6.6,12.6,9.4,2.2,IM,IL,1.4,3);for(let i of [-1,1]){B(-1,i*5.4,1.8,10,1.2,4.4,T1,T2,.4);B(-1,i*6,2.6,3,.6,2.6,IM,IL,.1)}
 B(-9,0,1.8,3.4,7,5,ID,IM,.5);for(let i of [-1,1])R(-9.6,-11,i*2.2,4.4,1.5,GM,10)                 // van chinh ap sau
 cyl(...P(-3.6,0,8.7),2.7*k,1,IM,14,IL);star(P(-3.6,0,9.6),[f[0],f[1],0],[r[0],r[1],0],1.9,GL,GM)
 // voi phun: goi nong day, ong ngan to, vo dan nhiet duc lo, mieng loe
 B(6.6,0,1.6,3,7.2,5.4,IM,IL,.2,.8);R(7.6,10,0,4.4,2.9,ID);R(9.8,18.4,0,4.4,2.05,IM);for(let j=0;j<4;j++)R(10.8+j*2,11.8+j*2,0,4.4,2.45,j%2?ID:IL);R(18.2,19.4,0,4.4,2.5,ID);R(19.2,21,0,4.4,2.9,IL);R(20.9,21.2,0,4.4,2.1,INK)
 for(let i of [-1,1])pipe([P(1,i*5.2,6.6),P(5,i*4.8,8.4),P(9.4,i*2.6,6.4)],.75,i>0?OR:GM)
 // ngon lua moi
 rod(P(17,0,7.2),P(20.6,0,7.2),.7,GM,6);rod(P(20.4,0,7.2),P(22.6,0,7.8),.95,F2,7);rod(P(20.8,0,7.3),P(22,0,7.6),.6,F0,6)
}
U.scene((s,grp)=>{df=s.df;if(s.step<0||s.phase<1||global.FLAK_ALL){grp(1);base()}if(s.phase===1&&s.step>=0){grp(5);turret(-3*PI/4-s.step*TAU/32)}
 else if(s.phase<1&&s.phase>.5){let t=min(1,(s.phase-.5)/.42);grp(8);turret(-3*PI/4-28*TAU/32,-46*(1-t*t*(3-2*t)))}})
