// Small index of every surviving historical exterior camera. Display
// original observations without treating a box as a full component edge.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp')
const [root,archive,out,...filter]=process.argv.slice(2)
const frames=JSON.parse(fs.readFileSync(path.join(root,'index.json')))
const rows=JSON.parse(fs.readFileSync(archive))
const text=t=>String(t).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const lookup=new Map(rows.map(r=>[r.photo,r]))
const names=['944 Turbo S','911 Turbo S','DB5','V8 Vantage 1977','V8 Vantage 2005','Vantage 2026','BMW 730d','V70 R P2','Holden VF II']
function svg(w,h,code){
 return Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+code+'</svg>')
}
function caption(x,y,str,sz,col){
 return '<text font-family="DejaVu Sans" font-size="'+sz+'" x="'+x+'" y="'+y+'" fill="'+col+'">'+text(str)+'</text>'
}
async function run(){
 fs.mkdirSync(out,{recursive:true})
 const cw=434,ch=291,col=4,sw=col*cw
 for(let slot=8;slot<=16;slot++){
  if(filter.length&&!filter.includes(String(slot)))continue
  const list=frames.filter(q=>q.slot===slot)
  const groups=Array.from(new Set(list.map(q=>q.model)))
  const h=86+ch*Math.ceil(groups.length/col)
  const parts=[]
  let code=caption(15,36,names[slot-8]+'    /    '+groups.length+' historical camera poses',26,'#ebf3f9')
  code+=caption(15,64,'Current game car with archived observations. Amber body and trim, cyan glass, green lamp areas and coral landmarks. Original pixels unavailable.',16,'#a2c4d5')
  for(const [j,m]of groups.entries()){
   const set=list.filter(q=>q.model===m),q=set[0]
   const r=lookup.get(q.photo)
   const x=(j%col)*cw+8,y=83+Math.floor(j/col)*ch
   const [w,h]=q.grid,s=Math.min((cw-16)/w,(ch-50)/h)
   const W=Math.round(w*s),H=Math.round(h*s)
   const left=x+Math.round((cw-16-W)/2),top=y+Math.round((ch-50-H)/2)
   parts.push({input:await sharp(path.join(root,m)).resize(W,H,{fit:'fill'}).png().toBuffer(),left,top})
   code+='<svg x="'+left+'" y="'+top+'" width="'+W+'" height="'+H+'" viewBox="0 0 '+w+' '+h+'" fill="none">'
   for(const p of set){
    const v=r.views.find(a=>a.study===p.study)
    for(const [n,a] of v.lines){
     const colour=/glass|screen|front|right|left|rear|glazing/.test(n)?'#64ebf5':/lamp|tail|head|stop|lens/.test(n)?'#8ef7ab':'#ffcd57'
     code+='<polyline points="'+a.map(pt=>pt.join(',')).join(' ')+'" stroke="'+colour+'" stroke-width="'+(1.08/s)+'" opacity=".85" '+(n.includes(' bounds')?'stroke-dasharray="5 4"':'')+'/>'
    }
    for(const [,u,b] of v.points)code+='<circle cx="'+u+'" cy="'+b+'" r="'+(2/s)+'" fill="#fd815a" stroke="#161f29" stroke-width="'+(.42/s)+'"/>'
    for(const [,u,b,a,t,rot]of v.ellipses)code+='<ellipse cx="'+u+'" cy="'+b+'" rx="'+a+'" ry="'+t+'" transform="rotate('+rot+' '+u+' '+b+')" stroke="#8af1b8" stroke-width="'+(1.2/s)+'"/>'
   }
   code+='</svg>'
   code+=caption(x+4,y+259,q.photo+' · '+q.status,15,'#e8f2f6')
   code+=caption(x+4,y+278,q.study+'    '+Math.round(q.camera[0])+'°   '+q.camera[3].toFixed(1)+' m · '+Math.round(q.camera[3]*q.camera[4])+' px',13,'#91aec1')
  }
  parts.push({input:svg(sw,h,code),left:0,top:0})
  await sharp({create:{width:sw,height:h,channels:3,background:'#0c131c'}}).composite(parts).png().toFile(path.join(out,'poses-'+slot+'.png'))
  console.log(slot,groups.length)
 }
}
run().catch(e=>{console.error(e);process.exitCode=1})
