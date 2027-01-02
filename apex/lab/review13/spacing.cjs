// Electronic drawings on the comparison grid. No fitting occurs here.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp')
const [before,after,out,key]=process.argv.slice(2)
if(!['view14','car15'].includes(key)) throw Error('spacing.cjs before after out view14|car15')
const vf=key==='view14'
const [a,b]=[before,after].map(dir=>JSON.parse(fs.readFileSync(path.join(dir,key+'.json'))))
if(JSON.stringify([a.size,a.cam,a.photoHash])!==JSON.stringify([b.size,b.cam,b.photoHash]))throw Error('camera or photo changed')
const [w,h]=a.size
const y='#ffdb54',c='#62edfa',white='#f4f7fc',pale='#bfcedc',ink='#101923'
let H=vf?1332:886
let svg='<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1712" height="'+H+'"><rect width="100%" height="100%" fill="#0f1722"/>'
function text(x,t,str,size=28,colour=white,bold=400){
 svg+='<text x="'+x+'" y="'+t+'" font-family="DejaVu Sans,sans-serif" font-size="'+size+'" fill="'+colour+'" font-weight="'+bold+'">'+str+'</text>'
}
function row(x,t,caption,tag,source,rect,draw){
 const [left,top,width,height]=rect,s=796/width
 text(x,t,caption,26,white,700)
 text(x+524,t,tag,21,'#a1c9d3')
 t+=21
 const url='data:image/png;base64,'+fs.readFileSync(source).toString('base64')
 svg+='<svg x="'+x+'" y="'+t+'" width="796" height="'+(height*s)+'" viewBox="0 0 796 '+(height*s)+'" overflow="hidden">'
 svg+='<image x="'+(-left*s)+'" y="'+(-top*s)+'" width="'+(w*s)+'" height="'+(h*s)+'" xlink:href="'+url+'" preserveAspectRatio="none"/>'
 function plot(pts,col,r,closed=false,valid=[],weight=3.7){
  const points=pts.map(([x,y])=>[(x-left)*s,(y-top)*s])
  const coords=points.map(p=>p.join(' ')).join(' L')+(closed?' Z':'')
  for(const [color,l]of [['#02121fbd',weight+3.0],[col,weight]]){
   svg+='<path d="M'+coords+'" fill="none" stroke="'+color+'" stroke-linejoin="round" stroke-linecap="round" stroke-width="'+l+'"/>'
  }
  if(r)points.forEach(([u,v],i)=>{
   const fill=valid[i]===false?ink:col,edge=valid[i]===false?col:ink
   svg+='<circle cx="'+u+'" cy="'+v+'" r="'+r+'" fill="'+fill+'" stroke="'+edge+'" stroke-width="2"/>'
  })
 }
 draw(plot)
 svg+='<rect x="1" y="1" width="794" height="'+(height*s-2)+'" fill="none" stroke="#526379" stroke-width="2"/></svg>'
}
function image(root,kind='model'){return path.join(root,key+'-'+kind+'.png')}
function badge(x,label,col){
 svg+='<line x1="'+x+'" x2="'+(x+44)+'" y1="115" y2="115" stroke="'+col+'" stroke-width="5"/>'
 text(x+60,123,label,23,pale)
}
text(46,66,vf?'Holden SS V Redline   /   Bonnet vent':'Volvo V70 R   /   Windscreen pillar',43,white,700)
badge(48,vf?'Reference':'Hand-marked target',y)
badge(399,'Game geometry',c)
text(824,123,vf?'Same photo, camera and crop throughout':'Same P2 front camera and crop throughout',23,pale)
const xx=[48,868]
if(vf){
 const find=d=>d.parts.find(p=>p.name==='Vent')
 const source=find(b)
 const sparse=b.old[7].slice(0,-1)
 const box=[116,126,80,44.75]
 row(48,183,'Before  /  Reference','4 corner points',image(after,'source'),box,line=>line(sparse,y,7,true))
 row(868,183,'After  /  Reference',source.source.length+' points',image(after,'source'),box,line=>line(source.source,y,4.6,true,source.measured))
 const gap=[]
 for(const [i,d]of [a,b].entries()){
  const q=find(d)
  if(JSON.stringify(q.source)!==JSON.stringify(source.source))throw Error('target changed')
  row(xx[i],716,i?'After  /  Revised model':'Before  /  Earlier model',i?'Vanes turned':'Original vanes',image([before,after][i]),box,line=>{
   line(q.game,c,0,true,[],4.5);line(source.source,y,0,true)
  })
  const ds=[]
  for(const p of d.parts.filter(p=>p.name.toLowerCase().endsWith('vent'))){
   const other=[b,a][i].parts.find(t=>t.name===p.name)
   p.normal.forEach((v,j)=>{if(p.eligible[j]&&other.eligible[j])ds.push(Math.abs(v))})
  }
  ds.sort((x,y)=>x-y)
  gap.push(((ds[(ds.length-1)>>1]+ds[ds.length>>1])/2).toFixed(2))
 }
 text(48,1246,'Median gap across both vents     '+gap.join('  →  ')+' px',30,white,700)
 text(48,1297,'Solid dots have image support. Open dots bridge weak edges. Both game views use the new target.',24,pale)
}else{
 for(const [i,d] of [a,b].entries()){
  const box=[31,22,185,137.5]
  row(xx[i],188,i?'After  /  Revised model':'Before  /  Earlier model',i?'12 outer • 11 inner':'2 outer • 2 inner',image([before,after][i]),box,line=>{
   for(const p of d.parts.slice(0,2))if(!p.reason)line(p.game,c,0,true,[],3.7)
   for(let j=0;j<2;j++){
    const q=i?d.parts[j].source:d.old[j]
    if(i){
     line(q.slice(0,j===0?14:15),y,0)
     line(q.slice(0,j===0?12:11),y,5.55)
    }else{
     line(q.slice(0,3),y,0)
     line(q.slice(0,2),y,7.5)
    }
   }
  })
 }
 text(48,852,'The yellow traces are marked by eye from the P2 comparison. The line on the right follows the bend.',24,pale)
}
svg+='</svg>'
fs.mkdirSync(out,{recursive:true})
sharp(Buffer.from(svg)).png().toFile(path.join(out,key+'-spacing.png')).catch(e=>{console.error(e);process.exitCode=1})
