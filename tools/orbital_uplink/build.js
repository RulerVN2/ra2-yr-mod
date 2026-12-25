// node build.js <thu_muc_ra> <shield|purifier|orbital|armory|laser|chrono|sovlab|commissariat|airbase|ural|warlab|napalm|heart|converter|flak|sentry|flametower|patriot|missile|nexus|teslacannon>
const G=[169,170,201,202,203,205,206,207,209,210]                                                       // mau tu phat sang, xem mat.js
const K=[212,213,240,241,242,243,244,245,246,250,251,252,253,254,255]                                        // nhu tren, cho cac nha dung sovkit.js
const SCENES={
 orbital:{name:'ggorbt',W:200,T:200,CY:30,top:70,ss:4,ao:.05,glow:G,burn:[[-26,8,10,9],[22,2,10,9],[2,36,10,7],[34,28,8,7],[-34,-14,6,8]]},
 armory:{name:'ggarmy',W:240,T:220,CX:15,CY:37.5,top:64,ss:4,ao:.05,glow:[169,170],burn:[[-26,2,11,9],[24,14,10,9],[-2,44,11,8],[46,40,8,7],[-48,32,9,7]]},      // 3x2 o
 laser:{name:'gglrtc',loop:12,W:268,T:292,CY:45,top:118,ss:3,ao:.05,glow:G,burn:[[-40,40,14,11],[38,34,12,10],[0,72,13,9],[-34,2,9,12],[30,-8,9,10],[62,58,9,8]]},      // 3x3 o
 chrono:{name:'ggcwsp',loop:24,W:268,T:284,CY:45,top:112,ss:4,ao:.05,glow:G.concat([228,229,230,231,232,233]),burn:[[-52,21,12,10],[-24,7,10,9],[-2,55,12,9],[36,37,12,8],[-26,-39,8,10],[62,1,8,9]],own:'eucwsp'},      // 3x3 o, phan chuyen dong dung bang mau rieng
 shield:{name:'ggshld',loop:24,W:268,T:270,CY:45,top:80,ss:4,ao:.05,glow:G.concat([228,229,230,231,232,233]),burn:[[-52,24,12,10],[-24,42,10,8],[8,56,13,9],[34,34,11,8],[-6,-44,9,11],[52,12,10,8]],own:'eushld'},      // 3x3 o
 missile:{name:'ggmisc',loop:24,W:240,T:236,CX:15,CY:37.5,top:80,ss:4,ao:.05,glow:G.concat([228,229,230,231,232,233]),burn:[[-42,-2,11,10],[-18,18,10,9],[8,40,11,8],[34,20,11,8],[-6,-30,9,10],[56,30,8,7]]},      // 3x2 o
 nexus:{name:'ggcrnx',dich:.92,ice:true,loop:24,W:268,T:310,CY:45,top:122,ss:4,ao:.05,glow:G.concat([228,229,230,231,232,233]),burn:[[-46,30,12,10],[36,34,12,9],[0,-4,10,11],[-22,-16,9,10],[58,6,9,8],[4,56,11,8]]},      // 3x3 o
 purifier:{name:'ggpurf',loop:24,W:300,T:290,CX:15,CY:52.5,top:90,ss:4,ao:.05,glow:G.concat([98,99,228,229]),bib:true,burn:[[-22,6,12,10],[-46,46,12,9],[-8,30,10,9],[18,40,11,8],[-14,-58,8,10],[22,4,9,8]],own:'gapurf'},      // 4x3 o, hang o ngoai cung la nen xe chay (bib)
 sovlab:{name:'ngslab',loop:16,W:268,T:270,CY:45,top:130,ss:4,ao:.05,warm:true,glow:[240,241,242,243,244,245,246],burn:[[-46,30,13,11],[30,40,12,10],[-4,2,10,12],[-20,-46,9,11],[58,10,10,9],[2,66,12,8]]},      // 3x3 o
 commissariat:{name:'ngscom',loop:16,W:240,T:250,CX:15,CY:37.5,top:118,ss:4,ao:.05,warm:true,glow:[240,241,242,243,244,245,246],burn:[[-40,-4,11,10],[-8,14,10,9],[26,26,10,8],[-2,-34,9,11],[52,34,9,7]]},      // 3x2 o
 airbase:{name:'ngsapb',dich:.88,loop:24,W:316,T:276,CX:-30,CY:60,top:100,ss:4,ao:.05,warm:true,bib:true,glow:[240,241,242,243,244,245,246],burn:[[-86,34,14,11],[-28,-26,10,12],[-44,14,12,9],[20,28,12,8],[-10,58,13,8],[8,-22,9,8]]},      // 3x5 o, duong bang la nen (bib)
 ural:{name:'ngural',dich:.83,loop:24,W:268,T:270,CY:45,top:112,ss:4,ao:.05,warm:true,glow:K,burn:[[-44,34,13,11],[34,44,12,10],[6,-10,11,12],[-14,14,10,9],[56,14,10,9],[0,68,12,8]]},      // 3x3 o
 warlab:{name:'nglwar',dich:.86,loop:16,W:268,T:270,CY:45,top:92,ss:4,ao:.05,warm:true,glow:K,burn:[[-48,24,13,11],[30,40,12,10],[-4,8,11,10],[-24,-14,10,9],[56,14,10,9],[2,64,12,8]]},      // 3x3 o
 napalm:{name:'ngnaps',dich:.78,loop:16,W:200,T:210,CY:30,top:64,ss:4,ao:.05,warm:true,glow:K,burn:[[-26,8,10,9],[24,6,10,9],[2,38,10,7],[34,28,8,7],[-6,-12,9,9]]},      // 2x2 o
 heart:{name:'ngnhrt',dich:.82,loop:24,W:268,T:270,CY:45,top:92,ss:4,ao:.05,warm:true,green:true,glow:K,burn:[[-46,30,13,11],[36,38,12,10],[-26,-14,10,11],[56,8,10,9],[2,66,12,8]]},      // 3x3 o
 converter:{name:'ngncnv',dich:.85,loop:16,W:200,T:220,CY:30,top:80,ss:4,ao:.05,warm:true,green:true,glow:K,burn:[[-28,12,10,9],[24,10,10,9],[2,38,10,7],[34,28,8,7],[-4,-22,9,10]]},      // 2x2 o
 teslacannon:{name:'ngstcn',dich:.9,ice:true,scale:1.12,W:260,T:230,CY:30,top:80,ss:4,ao:.05,warm:true,turret:'ngstct',glow:K.concat([100,101]),burn:[[-34,44,13,10],[25,54,13,9],[-7,68,12,8],[46,38,9,9],[4,34,13,9]]},      // 2x2 o, thap phao xoay la file rieng
 flak:{name:'ngsflk',W:130,T:130,CY:15,top:17,ss:5,ao:.05,warm:true,grow:.5,turret:'ngsflt',burn:[[-14,18,9,7],[12,10,8,7],[2,30,8,6]]},      // 1x1 o, thap phao xoay la file rieng
 sentry:{name:'ngssnt',W:130,T:130,CY:15,top:15,ss:5,ao:.05,warm:true,grow:.5,turret:'ngssnl',burn:[[-14,16,9,7],[12,10,8,7],[2,28,8,6]]},      // 1x1 o, thap sung xoay la file rieng
 flametower:{name:'nglftw',dich:.8,W:130,T:150,CY:15,top:28,ss:5,ao:.05,warm:true,grow:.5,glow:K,turret:'nglftt',burn:[[-14,14,9,7],[12,10,8,7],[2,26,8,6]]},      // 1x1 o, thap phun lua xoay la file rieng
 patriot:{name:'ggptrt',W:130,T:140,CY:15,top:16,ss:5,ao:.05,turret:'ggptrl',grow:.5,burn:[[-14,18,9,6],[13,10,8,6],[2,29,8,5]]}}
const scene=process.argv[3]||'orbital',SC=global.SCENE=SCENES[scene],NAME=SC.name,LOOP=SC.loop||24
require('./'+scene)
const {W,T,render,sz}=require('./uplink'),fs=require('fs'),assert=require('assert')
function frame(data){
 let x0=W,x1=0,y0=T,y1=0
 for(let i=0;i<sz;i++)if(data[i]){let x=i%W,y=Math.floor(i/W);x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}
 if(x0===W)return [0,0,0,0,Buffer.alloc(0)]
 assert(x0>0&&x1<W-1&&y0>0&&y1<T-1)
 let a=[]
 for(let y=y0;y<=y1;y++){
  let off=a.length;a.push(0,0)
  for(let x=x0;x<=x1;){
   let p=data[y*W+x++];a.push(p)
   if(!p){let j=1;while(x<=x1&&!data[y*W+x]&&j<255){x++;j++}a.push(j)}
  }
  a[off]=(a.length-off)&255;a[off+1]=(a.length-off)>>8
 }
 return [x0,y0,x1-x0+1,y1-y0+1,Buffer.from(a)]
}
function encode(name,arr){
 let n=arr.length,b=Buffer.alloc(8+24*n),chunks=[b],pos=b.length
 ;[0,W,T,n].forEach((j,i)=>b.writeUInt16LE(j,2*i))
 arr.forEach((frm,i)=>{
  let at=8+i*24,[x,y,w,h,d]=frame(frm)
  if(!d.length)return
  ;[x,y,w,h].forEach((z,j)=>b.writeUInt16LE(z,at+2*j))
  b.writeUInt32LE(3,at+8);b.writeUInt32LE(pos,at+20);chunks.push(d);pos+=d.length
 })
 fs.writeFileSync(require('path').join(process.argv[2]||__dirname,name+'.shp'),Buffer.concat(chunks))
 console.log(name,n,pos)
}
function save(n,pairs){encode(n,pairs.map(x=>x[0]).concat(pairs.map(x=>x[1])))}
// Kim loai tram xuong nhu vanilla_grade.py lam voi than nha; mau phat sang giu nguyen
function tone(r,g,b){let gray=Math.max(r,g,b)-Math.min(r,g,b)<30&&Math.max(r,g,b)<236;return [r,g,b].map(v=>Math.min(63,Math.max(0,Math.round((gray?255*(Math.max(0,v)/255)**1.2*.95:v)/4))))}
// Bang mau rieng cho phan chuyen dong (bang mau cong trinh cua game khong co xanh ngoc): gom cum mau that thanh 1..250
function ownPalette(name){
 const hist=new Map()
 SC.livePal=(r,g,b)=>{let q=tone(r,g,b),k=q[0]<<12|q[1]<<6|q[2];hist.set(k,(hist.get(k)||0)+1);return 1}
 for(let bad of [false,true])for(let k=0;k<LOOP;k+=3)render(1,bad,k,'live')
 let pts=[...hist].map(([k,n])=>[k>>12,k>>6&63,k&63,Math.sqrt(n)]).sort((a,b)=>b[3]-a[3]),K=Math.min(250,pts.length),cen=[pts[0].slice(0,3)]
 let D=pts.map(()=>1e9);while(cen.length<K){let c=cen[cen.length-1],bi=0,bv=-1;pts.forEach((p,i)=>{D[i]=Math.min(D[i],(p[0]-c[0])**2+(p[1]-c[1])**2+(p[2]-c[2])**2);let v=D[i]*p[3];if(v>bv){bv=v;bi=i}});if(bv<=0)break;cen.push(pts[bi].slice(0,3))}
 const near=(r,g,b)=>{let bi=0,bv=1e9;cen.forEach((c,i)=>{let d=(c[0]-r)**2+(c[1]-g)**2+(c[2]-b)**2;if(d<bv){bv=d;bi=i}});return bi}
 for(let it=0;it<4;it++){let s=cen.map(()=>[0,0,0,0]);for(let p of pts){let t=s[near(...p)];for(let j=0;j<3;j++)t[j]+=p[j]*p[3];t[3]+=p[3]};cen=cen.map((c,i)=>s[i][3]?s[i].slice(0,3).map(v=>v/s[i][3]):c)}
 cen=cen.map(c=>c.map(Math.round));let b=Buffer.alloc(768);b[2]=63;cen.forEach((c,i)=>c.forEach((v,j)=>b[3+i*3+j]=v))
 fs.writeFileSync(require('path').join(process.argv[2]||__dirname,name+'.pal'),b)
 let memo=new Map();SC.livePal=(r,g,b)=>{let q=tone(r,g,b),k=q[0]<<12|q[1]<<6|q[2];if(!memo.has(k))memo.set(k,1+near(...q));return memo.get(k)}
}
if(SC.own)ownPalette(SC.own)
if(SC.turret){                                                                                       // cong trinh co thap phao: than 3 trang thai, thap 32 huong (0 = len tren man hinh, nguoc chieu kim), xay dung: canh tu ve thap troi len
 const pair=(b,k,p)=>render(1,b,k,p),q=[false,true].map(b=>pair(b,-1))
 save(NAME,[q[0],q[1],q[1]]);save(SC.turret,Array.from({length:32},(_,k)=>pair(false,k,'live')))
 save(NAME+'mk',Array.from({length:25},(_,i)=>render(Math.min(.999,(i+1)/25),false,-1)));process.exit(0)
}
if(SC.garrison){                                                                                     // khung 0 trong, 1 hong, 2 co linh, 3 co linh va hong
 save(NAME,[[false,-1],[true,-1],[false,0],[true,0]].map(([b,k])=>render(1,b,k)));save(NAME+'mk',Array.from({length:25},(_,i)=>render(Math.min(.999,(i+1)/25),false,-1)));process.exit(0)
}
const empty=Buffer.alloc(sz),still=[],live=[],bibs=[]
for(let bad of [false,true]){
 let [,shade]=render(1,bad,0)
 let cover=render(1,bad,-1,SC.bib?'body':'all')[0];still.push([cover,shade]);if(SC.bib)bibs.push([render(1,bad,-1,'bib')[0],empty])                       // than khong co phan dong, bong do gom ca chao
 for(let k=0;k<LOOP;k++)live.push([render(1,bad,k,'live')[0],empty])
}
save(NAME,[...still,still[1]])
save(NAME+'_a',live);if(SC.bib)save(NAME+'bb',bibs)
save(NAME+'mk',Array.from({length:30},(_,i)=>render((i+1)/30,false,0)))
