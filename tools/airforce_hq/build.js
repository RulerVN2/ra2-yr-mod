const {W,T,render,sz}=require('./hq'),fs=require('fs'),assert=require('assert')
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
const body=[],bib=[],rot=[],lamp=[],empty=Buffer.alloc(sz)
for(let j=0;j<2;j++){
 let damaged=!!j
 let [base,shade]=render(1,damaged,-1,'main')
 let [deck,bibshade]=render(1,damaged,-1,'deck')
 let [both,cast]=render(1,damaged,-1)
 for(let p=0;p<sz;p++){
  if(base[p])base[p]=both[p]||base[p]
  if(deck[p]&&!base[p])deck[p]=both[p]||deck[p]
  if(deck[p]||base[p]){shade[p]=0;bibshade[p]=0}
  if(shade[p])bibshade[p]=0
 }
 body.push([base,shade])
 bib.push([deck,bibshade])
 for(let k=0;k<24;k++){
  rot.push([render(1,damaged,k,'scope')[0],empty])
  lamp.push([render(1,damaged,k,'lights')[0],empty])
 }
}
save('ggafhq',[...body,body[1]])
save('ggafhqbb',bib)
save('ggafhq_a',rot)
save('ggafhq_b',lamp)
let frames=[]
for(let i=1;i<=30;i++)frames.push(render(i/30,false,0))
save('ggafhqmk',frames)
// nang cap Drop Control: 24 khung thuong, 24 khung hu hai
save('ggafdc',[false,true].flatMap(d=>Array.from({length:24},(_,k)=>[render(1,d,k,'drop')[0],empty])))
