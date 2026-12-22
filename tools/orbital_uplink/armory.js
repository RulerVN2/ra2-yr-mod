// Armory: kho vu khi tien phuong cua My, 2x2 o. Vom Quonset, san xep dan, cau truc cap hang, container quan y.
// Dung: node tools/orbital_uplink/build.js <thu muc> armory, roi loc bang tools/vanilla_grade.py
const U=require('./uplink'),{face,loft,box,bevel,cyl,ring,rod,pipe,fan,concrete,clamp,TAU}=U.kit
const {PI,sin:S,cos:C}=Math
const coal=57,black=61,steel=85,white=81,blue=19,warm=98,lamp=99,gold=182
let df=false
function base(){
 concrete([[41,34],[35,41],[12,41],[7,38],[-9,38],[-15,41],[-33,41],[-41,34],[-41,-30],[-32,-41],[29,-41],[40,-34],[40,-10],[41,-4],[41,16],[38,21]],2.6,
  [[[41,8],[34,9],[30,16],[31,30]],[[6,38],[4,30],[-4,26],[-6,14]],[[-20,40],[-22,31],[-30,27],[-41,26]],[[30,16],[20,12],[12,14]]])
 for(let i=0;i<9;i++)box(30.5,-34+i*4.4,2.7,1.5,2.4,.2,i%2?182:58)                         // vach vang truoc cua kho
 for(let i=0;i<12;i++)box(-36+i*6,8.4,2.7,3.4,1.2,.2,182)
}
const HY=-17,HR=20,X0=-38,X1=24,HZ=9                                                       // vom: truc doc theo x, mieng quay ra phai
const arc=(x,t,r=HR)=>[x,HY+r*C(t),HZ+r*.96*S(t)]
function hangar(){
 bevel((X0+X1)/2,HY,2.8,X1-X0+3,HR*2+4,3.4,54,3);box((X0+X1)/2,HY,6.2,X1-X0,HR*2,HZ-6,88)
 const N=14,seg=[[X0,-33.5,19],[-33.5,-31.5,58],[-31.5,-22,86],[-22,-20,57],[-20,-1,84],[-1,1,57],[1,11,86],[11,13,58],[13,20,19],[20,X1,17]]
 for(let [a,b,c] of seg){let r=c===57||c===58?HR+.9:HR
  for(let i=0;i<N;i++){let t=i*PI/N,u=(i+1)*PI/N;face(c===86||c===84?(i%2?c:c+1):c,arc(a,t,r),arc(b,t,r),arc(b,u,r),arc(a,u,r))
   if(r>HR)face(c,arc(b,t,r),arc(b,u,r),arc(b,u),arc(b,t))}}
 let g=[];for(let i=0;i<=N;i++)g.push(arc(X1,i*PI/N));face(87,...g)                        // tuong dau hoi
 for(let i=0;i<N;i++){let t=i*PI/N,u=(i+1)*PI/N;face(54,arc(X1+1.6,t,HR+1),arc(X1+1.6,u,HR+1),arc(X1+1.6,u,HR-2.4),arc(X1+1.6,t,HR-2.4));face(83,arc(X1-1.5,t,HR+1),arc(X1-1.5,u,HR+1),arc(X1+1.6,u,HR+1),arc(X1+1.6,t,HR+1))}
 // cua lua mo: trong kho toi, den am phia tren, bon ten lua dung tren gia
 box(X1+.5,HY,3,1.4,29,19,60);box(X1+1,HY-1.5,3.4,.8,22,17.6,61);if(!df)box(X1+1.4,HY-1.5,18.4,.6,20,2,98)
 for(let q=0;q<4;q++){let y=HY-9.3+q*5.2;box(X1+2.6,y,3,3.4,4,1.4,56);cyl(X1+2.8,y,4.4,1.75,8.6,36,10);cyl(X1+2.8,y,8.2,1.85,1.5,19,10);cyl(X1+2.8,y,13,1.75,3.6,df?58:182,10,0,.3)}
 for(let [y,w] of [[HY-14.6,4.4],[HY+13,8]]){box(X1+2.4,y,3,1.4,w,18.8,86);for(let z=6;z<21;z+=3.6)box(X1+3.2,y,z,.4,w,.7,88)}
 box(X1+3.3,HY+13,9.6,.6,8,3,19);box(X1+2.6,HY,21.8,2.4,32,2.6,19);box(X1+3.9,HY,22.6,.4,13,1.2,36)
 // ngoi sao trang tren vom
 let cx=-10.5,sk=.62,star=[];for(let i=0;i<10;i++){let a=i*PI/5+PI/2,r=i%2?4.1:10.8;star.push([cx+r*(C(a)-sk*S(a)*.75),r*S(a)*.98])}
 let put=([x,v],e=.7)=>{let t=PI/2-.48+v/HR;return arc(x,t,HR+e)},o=put([cx,0]);for(let i=0;i<24;i++){let a=i*TAU/24,b=(i+1)*TAU/24;face(blue,o,put([cx+12*C(a),12*S(a)],.45),put([cx+12*C(b),12*S(b)],.45))}
 for(let i=0;i<10;i++)face(36,put([cx,0],1.2),put(star[i],1.2),put(star[(i+1)%10],1.2))
 for(let x of [-27,6]){cyl(x,HY,HZ+HR*.96-1.4,3.6,3.2,54,12,86);cyl(x,HY,HZ+HR*.96+1.8,4.6,1.4,87,12,83,3)}
}
function office(){                                                                         // chong canh va ang ten sau san
 bevel(-31,16,2.8,16,14,4,54,3);bevel(-31,16,6.8,14,12,16,87,3);box(-31,16,20,14.6,12.6,2.2,19);bevel(-31,16,22.2,13,11,7.4,86,2.4)
 for(let i=-1;i<=1;i++){box(-24.2,16+i*3.5,24.2,.7,2.7,3,df?60:(i?195:194));box(-31+i*3.9,21.8,24.2,3,.7,3,df?60:(i?195:194))}
 bevel(-31,16,29.6,15,13,2,83,3);cyl(-34,13,31.6,2.6,2,54,10);if(!df)rod([-34,13,33],[-34,13,52],.7,38,6);else rod([-34,13,33],[-30,15,42],.7,42,6)
 for(let z of [38,43,47])if(!df)rod([-34-(50-z)*.3,13,z],[-34+(50-z)*.3,13,z],.4,40,4)
 box(-24,16,3,1.2,5,9,58);box(-23.4,16,12.6,2.4,6,.8,19)
}
function crate(x,y,z,a,b,t,c,ang=0,band=57){box(x,y,z,a,b,t,c,.4,ang,c);box(x,y,z+t*.38,a+.5,b+.5,t*.2,band,.4,ang);box(x,y,z+t,a*.2,b+.3,.3,band,0,ang)}
function yard(){
 for(let [x,y,z] of [[-12,31,2.8],[-3,31,2.8],[-12,31,9.2],[-12,22,2.8]])crate(x,y,z,8,8,6.2,114,0,120)                 // thung dan o-liu
 crate(-3,31,9.2,7,7,5.4,113,.3,120);crate(-3,22,2.8,7.4,7.4,5.8,115,-.15,120)
 for(let i=0;i<4;i++)for(let j=0;j<2;j++){let x=6.5+i*3.7,y=34+j*3.7;cyl(x,y,2.8,1.45,7.5,df&&i>1?58:(j?84:86),9);cyl(x,y,10.3,1.45,3.2,df?58:182,9,0,.25)}             // dan phao dung thanh hang
 box(12,35.8,2.7,16,8.6,1.4,56)
 // container quan y: trang, thap do
 bevel(31,31,2.8,13,17,2,54,1);bevel(31,31,4.8,12,16,9.4,35,1.2);box(31,31,8,12.4,16.4,1.4,200)
 box(31,31,14.2,2.8,9.4,.6,200);box(31,31,14.2,9.4,2.8,.6,200);box(37.2,31,5,.5,6,8,86);box(37.5,31,8.6,.4,1.2,3.6,200);box(37.5,31,9.8,.4,3.6,1.2,200)
}
const G=[[6,13],[6,27.5]]
function gantry(){                                                                         // khung cau truc, phan tinh
 for(let x of [-17,29])for(let y of [12,27]){box(x,y,2.8,4,4,2.6,54,.6);rod([x,y,5],[x+(x<0?1.5:-1.5),y+(y<20?1.2:-1.2),30],1.35,x<0?183:182,6)}
 for(let x of [-15.5,27.5]){rod([x,12.8,30],[x,26,30],1.6,182,6);rod([x,13,17],[x,26,30],.7,184,4)}
 for(let y of [14.4,24.6]){rod([-19,y,31.4],[31,y,31.4],1.5,182,6);for(let i=0;i<6;i++)box(-14+i*8,y,32.8,3.4,2.2,.4,58)}
}
function trolley(k){                                                                       // xe cau chay qua lai, ha moc xuong
 let u=k/24,p=.5-.5*C(TAU*u),x=-9+27*p,drop=df?0:9*Math.max(0,1-Math.abs(((u*2)%1)-.0)*5)+9*Math.max(0,1-Math.abs(1-((u*2)%1))*5)
 if(df)x=20
 bevel(x,19.5,32.6,10,13,3.6,19,1);box(x,19.5,36.2,6,8,2,86,.6);cyl(x,19.5,38.2,1.5,2.2,df?57:(k%8<4?200:98),8)
 let z=22-drop;for(let d of [-2.4,2.4])rod([x,19.5+d,32.6],[x,19.5+d*.6,z+1.5],.45,58,4)
 box(x,19.5,z,5,5,1.8,58,.6);if(!df)crate(x,19.5,z-6,7.6,7.6,5.6,u<.5?114:86,0,u<.5?120:19)
}
function beacon(k){if(df)return;cyl(-28,13,31.6,1.3,1.6,58,8);cyl(-28,13,33.2,1.3,2,k%12<6?200:98,8)
 for(let i=0;i<4;i++)box(-24+i*0,0,0,.01,.01,.01,58)}
function scaffold(cut){
 let top=Math.min(cut+7,46),P=[[-39,-39],[39,-39],[39,39],[-39,39]]
 for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=3;for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n;rod([X,Y,2],[X,Y,top],.7,182,5);for(let z=12;z<top;z+=11){rod([X,Y,z],[X2,Y2,z],.55,183,4);if((e+i)%2)rod([X,Y,z-10],[X2,Y2,z],.4,184,4)}}}
}
U.scene((s,grp)=>{
 df=s.df
 grp(0);base();grp(1);hangar();grp(2);office();grp(3);yard();grp(4);gantry()
 if(s.phase<1?s.phase>.86:s.step>=0){grp(5);trolley(Math.max(0,s.step));grp(6);beacon(Math.max(0,s.step))}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
