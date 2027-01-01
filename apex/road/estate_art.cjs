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
function gauge(tach,metric=false){
 let s=disk(443,'#858d92')+disk(432,'#323742')+disk(425,'#30426a')+disk(391,'#1a294b')+disk(290,'#364669')
 if(metric)s=disk(443,steel)+disk(421,dark)+disk(273,"#951419")+disk(257,dark)
 const max=tach?8:metric?260:180,step=tach?1:20,n=tach?40:metric?52:36
 for(let j=0;j<=n;j++){
  let a=-135+j*270/n,k=j*max/n,major=k%step===0,c=tach&&k>=6.5?'#fd5534':light
  s+='<g transform="rotate('+a+' 450 450)">'+box(major?445:448,54,major?10:4,major?49:24,c)+'</g>'
  if(major)s+=text(450+308*Math.sin(a*Math.PI/180),468-308*Math.cos(a*Math.PI/180),k,53,c)
 }
 s+=text(450,625,tach?'x 1000':metric?'km/h':'MPH',35,light)
 s+=box(304,682,292,69,dark,5)+text(450,734,tach?'P   8°C':'000000',40,'#a2cdc7','DejaVu Sans Mono')
 return put(tach?'rotor':'dial',s,900,900)
}
function rolling(size,rear=size){
 let a=''
 for(const k of ['frontTyre','rearTyre'])a+=put(k,text(998,230,k==="rearTyre"?rear:size,193,'#505050','DejaVu Sans',13))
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
function vf(){
 const hot='#d71d14',vic='#12305a'
 const lion='<g transform="translate(-660 -390) scale(4)"><circle cx="277.5" cy="210" r="101" fill="#1e1e21" stroke="#f0eee9" stroke-width="7"/><path fill="#dcdedc" d="M256 147 Q267 135 286 135 L310 130 L309 139 L322 149 L311 149 L332 163 L319 160 Q337 170 343 190 Q349 215 357 218 Q330 218 322 204 Q308 182 301 181 Q311 193 318 206 Q322 216 334 221 Q300 229 287 200 L280 196 L290 217 L300 227 L282 223 L277 213 L272 219 Q285 235 306 228 L325 225 L335 221 L352 231 L374 237 L362 268 Q351 253 329 256 L314 247 L321 254 L342 258 L355 271 L345 281 Q346 268 330 267 L308 265 L300 247 L274 309 L246 304 L233 297 Q237 283 255 290 L266 293 L285 252 L297 237 L273 232 L266 219 L261 208 L260 222 L248 214 L257 231 Q232 219 209 224 L191 215 L198 207 L215 202 L245 206 L268 191 L277 175 Q285 164 300 157 L293 143 L295 154 L277 168 L268 185 L252 196 L250 183 Q270 193 263 175 L251 164 L246 163 L244 176 L229 164 Q242 153 256 150 Z M206 226 Q243 224 259 253 Q264 266 257 282 Q230 275 225 292 Q207 279 192 240 Z"/><path d="M261 149 L272 143 L267 149 Z M205 219 Q282 222 259 287 L273 269 Q278 222 205 219Z" fill="#737373"/></g>'
 // Fictitious Victorian display plate. The real car carries a different number.
 const plate=box(0,0,372,126,vic,6)+box(4,4,364,118,light,5)+text(186,89,'SSV • 016',74,vic,'Liberation Sans',1.8)+text(186,115,'VIC – STAY ALERT STAY ALIVE',17,vic)
 let a=put('back',plate,372,126)+put('front',plate,372,126)+put('hub',lion)+put('crest',lion,900,900)
 let s='<path fill="#f7f6f7" d="M16 302 L49 234 L276 234 L293 199 L82 199 Q52 193 72 154 L115 67 Q128 41 166 41 L439 41 L409 106 H189 L172 138 L374 138 Q424 138 401 177 L350 275 Q336 303 306 303 Z"/>'
 a+=put('script',s+'<g transform="translate(381 0)">'+s+'</g>',824,342)
 a+=put('mBadge','<path d="M14 55 H163 L196 195 L330 55 H781 L692 145 H715 L594 285 H122 L64 253Z" fill="'+steel+'"/><path d="M38 73 H139 L171 222 H198 L336 73 H738 L682 127 H358 L260 256 H142 L87 236Z" fill="#424548"/><path fill="'+hot+'" d="M387 143 H693 L594 251 H289Z"/><path d="M385 163 H653 L595 220 H348Z" fill="'+light+'"/>')
 a+=put('paint','<path fill="'+steel+'" d="M39 375 L118 339 H1481 L1422 467 H26Z"/>'+text(785,326,'LS3',395,light,'Liberation Sans',87,'italic')+text(733,441,'6.2 LITRE V8',117,dark,'Liberation Sans',38,'italic'))
 a+=put('mark',text(613,287,'LS3',296,light,'Liberation Sans',39,'italic'))
 a+=put('calliper',text(564,146,'brembo',177,light,'Liberation Sans',9))
 a+=put('hand',text(744,300,'P  R  N  D',266,steel))
 return a+rolling('245 / 40 R 19','275 / 35 R 19')+gauge(false,true)+gauge(true,true)
}
async function write(id,s){
 const buf=Buffer.from('<svg width="4096" height="4096" xmlns="http://www.w3.org/2000/svg">'+s+'</svg>')
 const f='textures/'+id+'.png'
 await sharp(buf).png().toFile(f+'.partial')
 fs.renameSync(f+'.partial',f)
}
async function main(){
 sharp.cache(false);sharp.concurrency(1)
 if(!process.argv[2]||process.argv[2]==="15")await write(15,p2())
 if(!process.argv[2]||process.argv[2]==="16")await write(16,vf())
}
main().catch(e=>{console.error(e);process.exitCode=1})
