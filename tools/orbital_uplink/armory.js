// Armory (3x2 o): boongke vu khi tien phuong cua My. Mot khoi lien: tuong vat bang be tong, cua chong no co doc,
// mam ten lua xoay tren noc, vom boc thep, khoi quan y o dau hoi phai.
// Dung: node tools/orbital_uplink/build.js <thu muc> armory, roi loc bang tools/vanilla_grade.py
const U=require('./uplink'),{face,loft,tile,box,bevel,circ,cyl,ring,rod,pipe,fan,concrete,TAU}=U.kit
const {PI,sin:S,cos:C,max,min,abs}=Math
// Mau trung tinh (khong nga tim), dat vao cac o bang mau ma buoc xuat hinh khong dung toi
const [CL,CM,CD,SL,SM,SD,INK,AMB,CYA,CYD,HAZ,RED,BONE,OLV]=[106,107,108,109,110,111,168,169,170,171,172,173,174,175]
const paint={[CL]:[196,194,186],[CM]:[158,156,149],[CD]:[112,110,104],[SL]:[176,180,184],[SM]:[126,130,134],[SD]:[78,81,85],[INK]:[26,27,30],[AMB]:[246,176,70],[CYA]:[130,236,248],[CYD]:[40,96,120],[HAZ]:[226,172,40],[RED]:[226,24,18],[BONE]:[224,222,212],[OLV]:[158,148,100]}
for(let k in paint)U.pal[k]=paint[k]
const T1=19,T2=21                                                                          // mau phe, chi dung o diem nhan
let df=false
const quad=(c,...p)=>face(c,...p)
function base(){
 concrete([[61,33],[54,40],[30,41],[24,38],[6,41],[-18,41],[-24,38],[-46,40],[-61,32],[-62,-26],[-52,-40],[50,-41],[61,-32],[60,-8],[62,-2],[62,16],[59,20]],2.6,
  [[[62,8],[52,10],[46,24],[50,32],[48,40]],[[-60,10],[-50,24],[-44,28],[-46,40]],[[24,38],[22,30],[28,26]],[[-24,38],[-28,32],[-38,30]]])
 for(let i=0;i<7;i++)box(58.6,-26+i*5,2.7,1.4,3,.2,HAZ)
}
// Than boongke: tuong nghieng vao trong
const HX=-9,HY=-9,A0=48,B0=30,A1=43,B1=25,Z0=2.8,Z1=20
const wy=z=>HY+B0-(B0-B1)*(z-Z0)/(Z1-Z0),wx=z=>HX+A0-(A0-A1)*(z-Z0)/(Z1-Z0)
function hull(){
 loft(tile(HX,HY,Z0,A0+2.5,B0+2.5,11),tile(HX,HY,6.4,A0+2,B0+2,11),CD,CM)                    // chan de
 loft(tile(HX,HY,6.4,A0-1,B0-1,10),tile(HX,HY,Z1-3,A1+.8,B1+.8,9),CM)
 loft(tile(HX,HY,Z1-4,A1+3,B1+3,10),tile(HX,HY,Z1-1,A1+3,B1+3,10),T1,T1);loft(tile(HX,HY,Z1-1,A1+3.3,B1+3.3,10),tile(HX,HY,Z1,A1+3.1,B1+3.1,10),CL,CL)                       // mai hat
 loft(tile(HX,HY,Z1,A1+3,B1+3,10),tile(HX,HY,Z1+1.2,A1+1.4,B1+1.4,9),BONE,CM)
 loft(tile(HX,HY,Z1+1.2,A1-1.5,B1-1.5,8),tile(HX,HY,Z1+1.3,A1-1.5,B1-1.5,8),CD,CD)            // mat noc trung xuong
 for(let [a,b] of [[-40,-22],[13,28]]){let y=HY+B1+3.05;quad(T1,[a,y,17.4],[b,y,17.4],[b,y,19.6],[a,y,19.6])}
 for(let i=0;i<8;i++)box(HX-36+i*10.2,HY,Z1+1.3,.7,2*B1-6,.25,SD)                             // khe tam noc
 // dinh tan chan de
 for(let i=0;i<18;i++){let x=HX-39+i*4.6;if(x<-24||x>14)rod([x,HY+B0+2,4.7],[x,HY+B0+3.1,4.7],.85,BONE,6)}
 for(let i=0;i<10;i++){let y=HY-21+i*4.6;rod([HX+A0+2,y,4.7],[HX+A0+3.1,y,4.7],.85,CL,6)}
 // tru chong tuong va o cua gio
 for(let x of [-50,-39,-28,18,29])buttress(x)
 for(let x of [-44.5,-33.5,23.5]){
  let y=wy(12)+.3;quad(INK,[x-4,wy(8)+.5,8],[x+4,wy(8)+.5,8],[x+4,wy(16)+.5,16],[x-4,wy(16)+.5,16])
  for(let z=8.6;z<16;z+=1.9)box(x,wy(z)+.9,z,7.6,1,.8,SM)
 }
}
function buttress(x){
 let p=(y,z,d)=>[[x+d,y,z],[x-d,y,z],[x-d,wy(z)-2,z],[x+d,wy(z)-2,z]]
 loft(p(wy(3)+5.4,2.8,2.6),p(wy(8)+4.6,8,2.4),CD,CM);loft(p(wy(8)+3.8,8,2),p(wy(17)+2.2,17.2,1.8),CL,CL)
 box(x,wy(10)+3.9,9.6,2.6,.8,1.4,SD)
}
// Cua chong no mat truoc, quay ra trai man hinh
const PX=-5
function portal(){
 let y0=wy(4)-2,y1=33
 for(let s of [-1,1]){let x=PX+s*15.5
  loft(tile(x,(y0+y1)/2,2.8,5,(y1-y0)/2+1,1.4),tile(x,(y0+y1)/2-1.6,24,3.8,(y1-y0)/2-2,1.2),CL,CL)
  box(x,y1-.6,5,6,1,4,SD);for(let z=5.4;z<9;z+=1.4)box(x,y1+.1,z,5,.5,.6,SL)
  quad(T1,[x-2.6,y1-.5,11.5],[x+2.6,y1-.5,11.5],[x+2.4,y1-1.6,18],[x-2.4,y1-1.6,18])
  for(let z of [11,18.4])box(x,y1-.8-(z-11)*.13,z,6.4,1.6,.8,BONE)
 }
 // long cua: toi, den ho phach, gia ten lua
 quad(INK,[PX-12,24.5,3],[PX+12,24.5,3],[PX+12,24.5,22],[PX-12,24.5,22])
 if(!df)box(PX,25,18.4,22,.8,1.8,AMB)
 for(let i=-1;i<=1;i++)missile(PX+i*6.2,26.6,6,10,1.7,df&&i>0)
 for(let s of [-1,1]){let x=PX+s*10.4;box(x,29,3,3.8,1.8,18,SM);for(let z=4;z<20;z+=3.4)box(x,30.1,z,3.8,.5,.9,SD)
  for(let k=0;k<5;k++)box(PX+s*8.9,30.2,3.4+k*3.6,1.1,.7,1.8,k%2?INK:HAZ)}
 loft(tile(PX,27.6,20,19.5,5.4,1.2),tile(PX,27,25.2,18,4.4,1),CM,CL)                          // dam cua
 loft(tile(PX,27,25.2,18,4.4,1),tile(PX,26.8,26.2,17,3.6,1),BONE,CL)
 for(let i=-4;i<=4;i++)quad(i%2?HAZ:INK,[PX+i*2.6-1.3,33.05,20.8],[PX+i*2.6+1.3,33.05,20.8],[PX+i*2.6+2.1,32.7,23.2],[PX+i*2.6-.5,32.7,23.2])
 // doc
 let n=7;for(let i=0;i<n;i++){let y=31+i*1.45,z=6-i*.45;box(PX,y,2.7,22,1.5,z-2.7,i%2?CL:SD)}
 for(let s of [-1,1])loft([[PX+s*11.4+1.6,41,2.7],[PX+s*11.4-1.6,41,2.7],[PX+s*11.4-1.6,31,2.7],[PX+s*11.4+1.6,31,2.7]],[[PX+s*11.4+1.6,40.8,4],[PX+s*11.4-1.6,40.8,4],[PX+s*11.4-1.6,31,8],[PX+s*11.4+1.6,31,8]],CM,HAZ)
}
function missile(x,y,z,len,r,burnt){
 cyl(x,y,z,r,len,burnt?SD:BONE,12);cyl(x,y,z+len*.3,r+.12,len*.18,burnt?INK:T1,12);cyl(x,y,z+len,r,len*.36,burnt?INK:RED,12,0,.3)
 for(let i=0;i<4;i++)box(x+(r+.6)*C(i*PI/2),y+(r+.6)*S(i*PI/2),z,i%2?.5:1.6,i%2?1.6:.5,2.4,SD)
}
// Vom boc thep chay doc noc, dau hoi co kinh sang
const VX0=-8,VX1=31,VY=-15,VR=15.5,VZ=21
const arc=(x,t,r=VR)=>[x,VY+r*C(t),VZ+3+r*.98*S(t)]
function vault(){
 loft(tile((VX0+VX1)/2,VY,VZ,(VX1-VX0)/2+2.4,VR+2.6,2),tile((VX0+VX1)/2,VY,VZ+3,(VX1-VX0)/2+1.2,VR+1.6,2),CL,CL)
 const N=18,seg=[[VX0,-5,SD,1.8],[-5,4,SM,0],[4,7,SD,1.5],[7,16,SM,0],[16,19,SD,1.5],[19,26,SM,0],[26,28.6,T1,2.2],[28.6,VX1,BONE,2.6]]
 for(let [a,b,c,e] of seg)for(let i=0;i<N;i++){let t=i*PI/N,u=(i+1)*PI/N,r=VR+e,k=e?c:(i%3===2?SL:SM)
  quad(k,arc(a,t,r),arc(b,t,r),arc(b,u,r),arc(a,u,r));if(e){quad(c,arc(b,t,r),arc(b,u,r),arc(b,u),arc(b,t));quad(c,arc(a,t,r),arc(a,u,r),arc(a,u),arc(a,t))}}
 for(let x of [-3.4,5.5,17.5])for(let i=2;i<N-1;i+=2){let t=i*PI/N,p=arc(x,t,VR+1.7),q=arc(x,t,VR+2.5);if(x!==-3.4)rod(p,q,.6,BONE,5)}
 // dai mau phe mong hai ben song vom, cua so troi
 for(let [a,b] of [[-4.6,3.8],[7.4,15.6],[19.4,25.8]])for(let i=0;i<3;i++){let t=.3+i*.12,u=t+.12;quad(T1,arc(a,t,VR+.4),arc(b,t,VR+.4),arc(b,u,VR+.4),arc(a,u,VR+.4))}
 for(let [a,b] of [[-3.4,2.6],[8.6,14.6]]){quad(INK,arc(a,1.12,VR+.5),arc(b,1.12,VR+.5),arc(b,1.48,VR+.5),arc(a,1.48,VR+.5));for(let k=0;k<3;k++){let w=(b-a)/3,x=a+k*w+.5;quad(df?CYD:k===1?CYA:CYD,arc(x,1.17,VR+.8),arc(x+w-1,1.17,VR+.8),arc(x+w-1,1.43,VR+.8),arc(x,1.43,VR+.8))}}
 // tuong dau hoi: thep toi, cua kinh hinh quat
 let g=[],k=[];for(let i=0;i<=N;i++){g.push(arc(VX1-.6,i*PI/N,VR+.4));k.push(arc(VX1+.1,i*PI/N,VR-4.4))}
 quad(SM,...g);quad(INK,...k)
 for(let i=0;i<5;i++){let a=.18+i*(PI-.36)/5+.05,b=a+(PI-.36)/5-.1,f=(t,r)=>arc(VX1+.6,t,r);quad(df?CYD:i===1||i===2?CYA:CYD,f(a,5),f(a,10),f(b,10),f(b,5))}
 cyl(VX1-.2,VY,VZ+3.4,0,.1,SD);box(VX1+.6,VY,VZ+3,1.4,9,4.4,SL);box(VX1+1.4,VY,VZ+4,.6,7,2.4,T1)
 // cum thong gio va ong tren song vom
 box(11.5,VY,VZ+17.6,8,6,3.2,SD,1);fan(11.5,VY,VZ+20.6,2.9);box(23,VY-2,VZ+17.6,4,6,3,CD,.6);box(23,VY-2,VZ+20.6,4.6,6.6,.8,CL,.6)
}
// Mam ten lua: be tron ngoi tren noc boongke
const DX=-32,DY=-8,DZ=21.2
function drum(){
 cyl(DX,DY,DZ,18.4,2,CD,32,CM);cyl(DX,DY,DZ+2,17,5.4,CM,32,CL,16.2)
 for(let i=0;i<16;i++){let a=i*PI/8+.1,x=DX+17*C(a),y=DY+17*S(a);box(x,y,DZ+2.4,2.4,1.6,4,i%2?T1:SD,0,a+PI/2)}
 ring(DX,DY,DZ+7.4,17,13.2,1.6,CL,BONE,INK,40);cyl(DX,DY,DZ+5.6,13.2,.3,INK,32)
 // o dieu khien nho dinh vao be
 bevel(DX+16,DY-13,DZ,9,9,12,SM,1.6);box(DX+20.6,DY-13,DZ+7,.6,6,2.6,df?CYD:CYA);box(DX+16,DY-8.4,DZ+7,6,.6,2.6,df?CYD:CYA);bevel(DX+16,DY-13,DZ+12,10,10,1.6,CL,1.6)
}
function mast(){
 let x=DX+16,y=DY-13,z=DZ+13.6
 for(let [a,b,h] of [[-2.4,-2,17],[2,-2.4,12],[0,2.4,8]]){let k=df?h*.45:h;rod([x+a,y+b,z],[x+a+(df?2:0),y+b,z+k],.55,INK,5);rod([x+a,y+b,z],[x+a,y+b,z+3],1.1,SD,6)}
 for(let q of [7,10,13])if(!df)rod([x-2.4-2.6,y-2,z+q],[x-2.4+2.6,y-2,z+q],.35,SM,4)
}
// Khoi quan y: thung bo goc mau sang, chu thap do
function medbay(){
 let x=49,y=2
 loft(tile(x,y,2.8,12.6,18,5),tile(x,y,5.4,12.2,17.6,5),CD,CM);loft(tile(x,y,5.4,11.2,16.6,4.6),tile(x,y,17,10.2,15.6,4.4),BONE,CL)
 loft(tile(x,y,17,11.4,16.8,4.6),tile(x,y,19.4,11.4,16.8,4.6),CL,CL);loft(tile(x,y,19.4,11.4,16.8,4.6),tile(x,y,20.8,9.6,15,4),BONE,BONE)
 cyl(x,y,20.8,9,.3,CL,28,BONE);for(let [a,b] of [[3.6,14],[14,3.6]])box(x,y,21.1,a,b,.6,RED)
 box(x+11.2,y+4,5.4,1,6.6,8.6,SD);box(x+11.8,y+4,5.6,.5,4.8,7.4,df?INK:AMB);box(x+12.4,y+4,14.2,2.6,7.6,.9,CL)
 for(let [a,b,z] of [[2.2,7,10.4],[7,2.2,10.4]])box(x+11.3,y-6.5,z+(b>3?2.4:0),.8,b>3?7:2.2,b>3?2.2:7,RED)
 box(x+14,y+4,2.7,3.4,7,1.4,CL);box(x-2,y+16.6,7,8,.6,4,SD);for(let i=0;i<3;i++)box(x-4.6+i*2.6,y+17,7.6,1.8,.4,2.8,df?CYD:CYA)
 box(x-2,y-11.6,20.8,8,3,1.6,SD,.5);pipe([[x-11,y-6,21],[x-11,y-6,24],[x-22,y-6,24],[x-22,y-9,24]],1.1,SL)
}
function crate(x,y,z,a,b,t,ang=0){box(x,y,z,a,b,t,OLV,.3,ang);box(x,y,z+t*.4,a+.4,b+.4,t*.18,INK,.3,ang);box(x,y,z+t,a*.7,.9,.3,SD,0,ang);box(x+a*.5*C(ang),y+a*.5*S(ang),z+1.4,.5,b*.4,1.6,HAZ,0,ang)}
function yard(){
 crate(29,34,2.8,9,6,5.4);crate(29.4,33.8,8.2,7.6,5.4,4.6,.12);crate(39,33,2.8,6.4,6.4,5.4,-.1)
 for(let i=0;i<3;i++){let y=26+i*3.1;for(let j=0;j<(i<2?1:1);j++)rod([46,y+3,4.3],[55,y+3,4.3],1.5,i===1?SL:SM,10);rod([55,y+3,4.3],[58,y+3,4.3],1.1,df?INK:RED,8)}
 rod([46,30.6,6.9],[55,30.6,6.9],1.5,SL,10);rod([55,30.6,6.9],[58,30.6,6.9],1.1,df?INK:RED,8);box(48,32,2.7,1.2,10,1.2,SD);box(53,32,2.7,1.2,10,1.2,SD)
 for(let [x,y] of [[-22,39],[12,39]]){box(x,y,2.7,3.4,3.4,1.2,CD,.6);cyl(x,y,3.9,1.1,5.2,HAZ,8);cyl(x,y,6,1.2,1.2,INK,8)}
 pipe([[-58,8,4.6],[-58,24,4.6],[-52,30,4.6],[-52,30,9]],1.2,SM);box(-56,2,2.8,6,9,7,SD,.8);box(-56,2,9.8,6.6,9.6,1,CL,.8);box(-52.8,2,5,.4,5,3,T2)
}
function carousel(k){                                                                      // 6 ten lua xoay cham, truc giua co den
 let n=6,a0=TAU*k/24/n
 cyl(DX,DY,DZ+6,12.2,.9,SD,28,SM);cyl(DX,DY,DZ+6.9,3.4,8,SM,14,SL,2.6);cyl(DX,DY,DZ+14.9,3.9,1.4,T1,14,T1);cyl(DX,DY,DZ+16.3,1.7,1.8,df?SD:AMB,10)
 for(let i=0;i<n;i++){let a=a0+i*TAU/n,x=DX+8.4*C(a),y=DY+8.4*S(a),d=df&&i%3===0;rod([DX+3*C(a),DY+3*S(a),DZ+12],[x,y,DZ+12],.7,SD,5);if(!d)missile(x,y,DZ+7,11.5,1.9,df)}
}
function beacon(k){if(df)return;let on=k%12<6;cyl(PX-15.5,26,24,1.6,1.2,SD,8);cyl(PX-15.5,26,25.2,1.2,1.8,on?200:AMB,8);cyl(PX+15.5,26,24,1.6,1.2,SD,8);cyl(PX+15.5,26,25.2,1.2,1.8,on?AMB:200,8)}
function scaffold(cut){
 let top=min(cut+7,50),P=[[-59,-38],[59,-38],[59,39],[-59,39]]
 for(let i=0;i<4;i++){let [x,y]=P[i],[a,b]=P[(i+1)%4],n=i%2?3:4;for(let e=0;e<n;e++){let X=x+(a-x)*e/n,Y=y+(b-y)*e/n,X2=x+(a-x)*(e+1)/n,Y2=y+(b-y)*(e+1)/n;rod([X,Y,2],[X,Y,top],.7,182,5);for(let z=12;z<top;z+=11){rod([X,Y,z],[X2,Y2,z],.55,183,4);if((e+i)%2)rod([X,Y,z-10],[X2,Y2,z],.4,184,4)}}}
}
U.scene((s,grp)=>{
 df=s.df
 grp(0);base();grp(1);hull();vault();grp(2);portal();drum();mast();grp(3);medbay();yard()
 if(s.phase<1?s.phase>.86:s.step>=0){grp(5);carousel(max(0,s.step));grp(6);beacon(max(0,s.step))}
 if(s.phase<1&&s.phase>.1&&s.phase<.9){grp(8);scaffold(s.cutZ)}
})
