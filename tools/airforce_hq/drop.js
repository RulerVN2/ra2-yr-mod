// Drop Control: khoi nang cap gan tren noc nha phu ben trai cua Air Force Command HQ.
module.exports=q=>{
 const {bevel,box,cyl,ring,rod,pipe,face,circ,loft,PI,S,C,TAU,home}=q
 return (k,df)=>{
  let x=home-3,y=28,z=20.4
  bevel(x,y,z,34,24,3.4,205,3);box(x,y,z+3.4,31,21,.9,206,2)
  // cot dieu phoi: hai dai mau phe, buong kinh, vom bac
  let a=x-7,b=y+1;z+=4
  cyl(a,b,z,9,3,86,24,83,8.2);cyl(a,b,z+3,7.4,6,88,24);cyl(a,b,z+4.6,8.1,2.6,19,24,17)
  cyl(a,b,z+9,8.2,1.6,54,24,85,9.4)
  let n=20,p=circ(a,b,z+10.6,8.4,n),r=circ(a,b,z+16.4,9.6,n)
  for(let i=0;i<n;i++){let j=(i+1)%n,m=(u,v)=>u.map((c,h)=>c+(v[h]-c)*.55),dead=df&&i%5===0;face(dead?59:196,p[i],p[j],m(p[j],r[j]),m(p[i],r[i]));face(dead?59:193,m(p[i],r[i]),m(p[j],r[j]),r[j],r[i]);if(i%2===0)rod(p[i],r[i],.5,56,5)}
  cyl(a,b,z+16.4,10.6,2.4,204,28,212);cyl(a,b,z+18.8,9.6,1.4,85,28,83)
  for(let [h,c,d] of [[0,8.6,7.6],[2.2,7.6,5.6],[4,5.6,2.6]])cyl(a,b,z+20.2+h,c,h===4?1.2:2.2-(h?.4:0),h?82:84,24,81,d)
  cyl(a,b,z+25,2,1.6,54,12)
  if(df)rod([a,b,z+26],[a+5,b+2,z+33],.7,42);else{rod([a,b,z+26],[a,b,z+42],.7,38);for(let h of [31,35])box(a,b,z+h,5.4,.8,.8,36,0,PI/4);if(k%12<6)cyl(a,b,z+42,1.3,2,200,8)}
  // ang ten luoi cong quet qua lai, dan duong cho may bay tha hang
  let c=x+10,d=y+1,t=PI/4+(df?.9:.75*S(TAU*k/24)),U=(f,g,h)=>[c+f*C(t)-g*S(t),d+f*S(t)+g*C(t),z+h]
  cyl(c,d,z,5.6,3,55,18,85,4.8);cyl(c,d,z+3,3.4,2,87,14);cyl(c,d,z+5,4,1.4,20,16)
  rod(U(0,0,6),U(-1,0,11),1.6,56);rod(U(-1,0,8),U(8,0,8),.8,46);box(...U(8,0,6.8),2.6,2.6,2.8,20,0,t)
  let M=8,N=4,at=(i,j,o)=>{let g=(i/M-.5)*20,h=j/N*11;return U(-3+g*g*.04+(h-5.5)**2*.03+o,g,6.5+h)}
  for(let i=0;i<M;i++)for(let j=0;j<N;j++){if(df&&i>5&&j>1)continue;face((i+j)%2?33:37,at(i,j,0),at(i+1,j,0),at(i+1,j+1,0),at(i,j+1,0));face(56,at(i,j,-.9),at(i+1,j,-.9),at(i+1,j+1,-.9),at(i,j+1,-.9))}
  for(let i=0;i<M;i++)for(let j of [0,N]){if(df&&i>5&&j)continue;rod(at(i,j,0),at(i+1,j,0),.7,19,5)}
  for(let j=0;j<N;j++)for(let i of [0,M]){if(df&&i&&j>1)continue;rod(at(i,j,0),at(i,j+1,0),.7,19,5)}
  if(!df)for(let i=0;i<4;i++){let on=((k>>2)+i)%4===0;box(x-12+i*8,y+11.6,z-2.4,2.6,1,1.4,on?9:57)}
 }
}
