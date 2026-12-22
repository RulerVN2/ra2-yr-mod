const {W,soldier}=require('./peace'),T=W,sz=W*T,fs=require('fs'),assert=require('assert')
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

const B4=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5]
function fade(pair,cut){                            // 4 khung cuoi tan dan bang luoi cham
 if(cut)for(const d of pair)for(let i=0;i<sz;i++)if(B4[(Math.floor(i/W)%4)*4+i%W%4]<cut)d[i]=0
 return pair
}
let all=[]
for(let [action,n,dirs] of [['ready',1,8],['walk',6,8],['fire',10,8],['idle',12,1],['scan',12,1],['die',20,1],['blast',20,1],['cheer',10,1]]){
 for(let d=0;d<dirs;d++)for(let j=0;j<n;j++)all.push(fade(soldier(action,dirs===8?d:action==='die'?5:action==='blast'?3:4,j),action==='die'||action==='blast'?Math.max(0,j-15)*4:0))
 console.log(action,all.length)
}
{let j=[Buffer.from(all[4][0]),all[4][1]];for(let i=0;i<sz;i++)if(j[0][i]===12)j[0][i]=0;all.push(j)}   // khung cuoi: dang nhay du, khong bong
encode('usptro',all.map(a=>a[0]).concat(all.map(a=>a[1])))
