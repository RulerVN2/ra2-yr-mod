// node tools/airforce_hq/dump.js <thu_muc_ra>: luoi tung khung cua nha AFC HQ cho tools/blender/nha.py, roi ghep bang tools/blender/ghep_hq.py
const H=require('./hq'),fs=require('fs'),out=process.argv[2],st=[['than',1,false,-1],['thanhong',1,true,-1]]
for(let k=0;k<24;k++)st.push(['a'+k,1,false,k],['b'+k,1,true,k],['c'+k,1,false,k,1],['d'+k,1,true,k,1])
for(let i=1;i<=30;i++)st.push(['mk'+(i-1),i/30,false,0])
for(let [n,...a] of st)fs.writeFileSync(out+'/'+n+'.json',JSON.stringify(H.dump(...a)))
fs.writeFileSync(out+'/info.json',JSON.stringify({W:H.W,T:H.T,CX:0,CY:60,pal:H.src,glow:[200,201,202,203,6,9,98,99,193,210,213],burn:null,warm:false,loop:24,name:'ggafhq',turret:'',bib:false}))
