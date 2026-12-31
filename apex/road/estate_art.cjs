// Native 4096-square material artwork. Author in local sizes, lay out
// with the same slot definitions as the coupe and saloon materials.
const fs=require('node:fs'), sharp=require('sharp')
process.chdir(__dirname)
const slots=require('./uv.json')
const dark='#171921',light='#faf9f5',steel='#d8d7d5',blue='#13378b'
const box=(x,y,w,h,c,r=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+c+'"/>'
const disk=(r,c)=>'<circle cx="450" cy="450" r="'+r+'" fill="'+c+'"/>'
const text=(x,y,label,size,c,family='Liberation Sans',spacing=0,style='normal')=>'<text text-anchor="middle" x="'+x+'" y="'+y+'" font-size="'+size+'" letter-spacing="'+spacing+'" font-weight="bold" font-family="'+family+'" font-style="'+style+'" fill="'+c+'">'+label+'</text>'
const line=(d,c,w)=>'<path d="'+d+'" stroke="'+c+'" stroke-width="'+w+'" fill="none"/>'
const put=(key,s,w=0,h=0)=>{
 const [x,y,a,b]=slots[key]
 return '<g transform="translate('+x+' '+y+') scale('+a/(w||a)+' '+b/(h||b)+')">'+s+'</g>'
}
function uk(back){
 let s=box(0,0,520,109,dark,6)+box(3,3,514,103,back?'#ffc52f':light,5)
 s+=box(4,3,39,103,blue,3)+text(24,98,'GB',19,light)
 for(let n=0;n<12;n++)s+='<circle r="1.7" cx="'+(24+12*Math.sin(n*Math.PI/6))+'" cy="'+(27+12*Math.cos(n*Math.PI/6))+'" fill="#fdcd20"/>'
 // A fictitious display mark in place of the actual owner's registration.
 return put(back?'back':'front',s+text(280,88,'V70 AWD',94,dark,'Liberation Sans',4),520,109)
}
function gauge(tach){
 let s=disk(443,'#858d92')+disk(432,'#323742')+disk(425,'#30426a')+disk(391,'#1a294b')+disk(290,'#364669')
 const max=tach?8:180,step=tach?1:20,n=tach?40:36
 for(let j=0;j<=n;j++){
  let a=-135+j*270/n,k=j*max/n,major=k%step===0,c=tach&&k>=6.5?'#fd5534':light
  s+='<g transform="rotate('+a+' 450 450)">'+box(major?445:448,54,major?10:4,major?49:24,c)+'</g>'
  if(major)s+=text(450+308*Math.sin(a*Math.PI/180),468-308*Math.cos(a*Math.PI/180),k,53,c)
 }
 s+=text(450,625,tach?'x 1000':'MPH',35,light)
 s+=box(304,682,292,69,dark,5)+text(450,734,tach?'P   8°C':'000000',40,'#a2cdc7','DejaVu Sans Mono')
 return put(tach?'rotor':'dial',s,900,900)
}
function rolling(size){
 let a=''
 for(const k of ['frontTyre','rearTyre'])a+=put(k,text(998,230,size,193,'#505050','DejaVu Sans',13))
 a+=put('stamp',text(575,133,'OUTSIDE',122,'#565556','DejaVu Sans',17))
 return a+put('spec',text(754,190,'RADIAL • TUBELESS',116,'#4a4948','DejaVu Sans',10)+text(754,341,'RADIAL PLY',96,'#434448','Liberation Sans',31))
}
function p2(){
 const word=(x,y,sz)=>text(x,y,'VOLVO',sz,light,'DejaVu Serif',.051*sz)
 const emblem=disk(443,'#8c9397')+disk(418,dark)+disk(349,'#cecfcf')+disk(293,'#21242b')+box(62,341,776,218,blue,11)+word(451,503,151)
 const r='<path fill="#efefef" d="M28 331 L96 26 H654 Q722 26 710 111 L697 159 Q685 205 558 205 H345 L662 329 H487 L193 205 L205 159 H559 Q609 159 616 132 L622 104 Q623 83 578 83 H175 L119 331 Z"/>'
 let a=uk(false)+uk(true)+put('hub',emblem)+put('crest',emblem,900,900)
 a+=put('lettering',word(2016,252,310))
 a+=put('mark',text(593,264,'AWD',265,steel,'Liberation Sans',39,'italic'))
 a+=put('script',text(1194,365,'V70',452,light,'Liberation Sans',70,'italic'))
 a+=put('mBadge',r)+put('calliper',r,801,350)
 a+=put('hand',text(744,300,'P  R  N  D',266,steel))
 return a+rolling('235 / 40 R 18')+gauge(false)+gauge(true)
}
async function write(id,s){
 const buf=Buffer.from('<svg width="4096" height="4096" xmlns="http://www.w3.org/2000/svg">'+s+'</svg>')
 const f='textures/'+id+'.png'
 await sharp(buf).png().toFile(f+'.partial')
 fs.renameSync(f+'.partial',f)
}
async function main(){
 sharp.cache(false);sharp.concurrency(1)
 await write(15,p2())
}
main().catch(e=>{console.error(e);process.exitCode=1})
