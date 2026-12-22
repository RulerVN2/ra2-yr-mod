// node build.js <thu_muc_ra> [armory]
const scene=process.argv[3],NAME=scene==='armory'?'ggarmy':'ggorbt',LOOP=24
if(scene==='armory')global.SCENE={W:240,T:220,CX:15,CY:37.5,top:64,ss:4,ao:.05,glow:[169,170],burn:[[-26,2,11,9],[24,14,10,9],[-2,44,11,8],[46,40,8,7],[-48,32,9,7]]}   // 3x2 o
if(scene)require('./'+scene)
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
const empty=Buffer.alloc(sz),still=[],live=[]
for(let bad of [false,true]){
 let [,shade]=render(1,bad,0)
 let cover=render(1,bad,-1)[0];still.push([cover,shade])                       // than khong co phan dong, bong do gom ca chao
 for(let k=0;k<LOOP;k++)live.push([render(1,bad,k,'live')[0],empty])
}
save(NAME,[...still,still[1]])
save(NAME+'_a',live)
save(NAME+'mk',Array.from({length:30},(_,i)=>render((i+1)/30,false,0)))
