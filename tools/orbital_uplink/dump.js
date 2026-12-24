// node dump.js <thu_muc_ra> <canh>: ghi danh sach mat cua tung khung hinh de tools/blender/nha.py dung bang Blender
const src=require('fs').readFileSync(__dirname+'/build.js','utf8'),SCENES=eval(src.slice(src.indexOf('const G=['),src.indexOf('const scene=')).replace('const SCENES=','globalThis.SC_=')+';globalThis.SC_')
const scene=process.argv[3]||'orbital',SC=global.SCENE=SCENES[scene],NAME=SC.name,LOOP=SC.loop||24
require(require('fs').existsSync(__dirname+'/'+scene+'_blender.js')?'./'+scene+'_blender':'./'+scene)

const U=require('./uplink'),fs=require('fs'),out=process.argv[2]
const st=[['than',1,false,-1],['thanhong',1,true,-1]];for(let k=0;k<LOOP;k++)st.push(['a'+k,1,false,k],['b'+k,1,true,k]);if(SC.turret){st.length=2;for(let k=0;k<32;k++)st.push(['a'+k,1,false,k]);for(let i=0;i<25;i++)st.push(['mk'+i,Math.min(.999,(i+1)/25),false,-1])}else for(let i=0;i<30;i++)st.push(['mk'+i,(i+1)/30,false,0])
for(let [n,...a] of st)fs.writeFileSync(out+'/'+n+'.json',JSON.stringify(U.dump(...a)))
fs.writeFileSync(out+'/info.json',JSON.stringify({W:U.W,T:U.T,CX:SC.CX||0,CY:SC.CY,pal:U.pal,glow:SC.glow,burn:SC.burn,dich:SC.dich||1,warm:!!SC.warm,green:!!SC.green,ice:!!SC.ice,loop:LOOP,name:SC.name,turret:SC.turret||'',bib:!!SC.bib}))
