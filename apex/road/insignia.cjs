// Reusable physical paint and enamel elements, drawn at their native resolution.
// This file contains the artwork, not external font or photographic assets.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp');
process.chdir(__dirname);
sharp.concurrency(1);sharp.cache(false);
const cars=require('./dimensions.json');
const slots={
 front:[20,22,2010,417],back:[2066,22,2010,417],script:[18,510,2400,412],
 hub:[3000,488,900,900],crest:[32,990,1600,1034],mark:[1700,1040,1200,340],
 lettering:[24,2072,4032,292],frontTyre:[30,2410,1996,306],rearTyre:[2062,2410,1996,306],dial:[32,2790,1180,1180],
 rotor:[1290,2830,1180,1140],spec:[2510,2880,1510,442],paint:[2500,3500,1540,520]
};
const serif='DejaVu Serif',sans='DejaVu Sans',compact="Liberation Sans";
const circ=(x,y,r,c,z="",k=1)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'" '+(z?'stroke="'+z+'" stroke-width="'+k+'"':'')+'/>';
const rect=(x,y,w,h,c,r=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+c+'" rx="'+r+'"/>';
const line=(p,c='#07090c',s=3,f='none')=>'<path d="'+p+'" fill="'+f+'" stroke="'+c+'" stroke-width="'+s+'" stroke-linejoin="round"/>';
const title=(x,y,str,size,fill,weight=700,f=sans,space=0,style="normal")=>'<text x="'+x+'" y="'+y+'" font-family="'+f+'" text-anchor="middle" font-size="'+size+'" font-style="'+style+'" letter-spacing="'+space+'" fill="'+fill+'" font-weight="'+weight+'">'+str+'</text>';
const K="#111215",W="#f4f4ee",S="#babfc4",G="#ccb073";
function patch(key,content,w,h){
 const [x,y,a,b]=slots[key];let sc=Math.min(a/w,b/h);
 return '<g transform="translate('+(x+(a-sc*w)/2)+' '+(y+(b-sc*h)/2)+') scale('+sc+')">'+content+'</g>';
}
function plate(key,name,x){
 const early=x===2||x===3,uk=x>=2&&x<=5,black=early;
 const bg=black?K:uk&&key==='back'?'#ffc428':W,fg=black?S:K;
 let s=rect(1,1,518,106,fg,9)+rect(3,3,514,102,bg,8);
 if(x===6){
   s+=rect(4,4,42,100,"#0b4491",5)+title(26,91,"D",28,W);
   for(let j=0;j<12;j++)s+=circ(25+13*Math.sin(j*Math.PI/6),30+13*Math.cos(j*Math.PI/6),1.9,"#ffd902");
 }
 s+=title(x===6?283:260,78,name,[60,67,68,64,65,64,68][x],fg,700,compact,4);
 return patch(key,s,520,108);
}
function shield(){
 let p='M50 41 Q300 -4 550 41 L550 346 Q546 646 300 734 Q53 646 50 346Z';
 let s=line(p,'#271f18',18,G)+line(p,'#f0cc73',8);
 for(let [x,y] of [[302,48],[62,356]]){
  for(let j=0;j<4;j++)s+=line('M'+(x+(y>300?Math.round(11.5*j*j):0))+' '+(y+j*72)+' H'+(x+235)+' v64 H'+(x+(y>300?Math.round(11.5*(j+1)*(j+1)):0))+'Z','#75542a',3,j%2?'#9c1a20':K);
 }
 for(let [x,y] of [[83,132],[327,370]]){
  for(let j=0;j<3;j++){
   let h=y+j*67;
   s+=line('M'+x+' '+h+' q85 -14 136 43 m-105 -46 l17 -27 m22 30 l19 -26 m10 40 l24 -22',K,12);
  }
 }
 s+=rect(73,45,454,64,G)+title(301,96,'PORSCHE',58,K,700,sans,8);
 s+=line('M182 234 H418 V363 Q417 477 300 536 Q182 477 182 363Z',K,9,G);
 s+=title(302,275,'STUTTGART',28,K,700,compact,1);
 s+=line('M255 455 L278 404 Q249 378 258 352 L239 327 L222 357 L236 316 L279 335 Q283 305 315 311 L345 291 L340 312 L372 339 L358 355 L329 338 Q342 389 303 404 L326 450 L309 459 L285 419 L265 463 Z M270 382 Q219 361 230 413 Q241 432 215 450',K,8,K);
 return s;
}
function wings(){
 let s=line('M45 205 L432 158 L582 87 Q600 80 634 102 L756 158 L1155 205 L1122 298 L1055 327 L982 326 L917 383 L738 376 L600 415 L459 376 L283 383 L218 326 L145 327 L78 298 Z','#222c2b',15,W);
 for(let sg of [-1,1]){
  for(let j=0;j<11;j++){
   let dx=sg*(170+j*31);
   s+=line('M'+(600+sg*(22+j*7))+' 264 L'+(600+dx)+' '+(369-j*7)+' L'+(600+sg*(219+j*30))+' '+(182+j*3),'#2d3a35',4);
  }
 }
 s+=rect(351,157,498,119,'#1d3029',10)+rect(357,163,486,107,'#164333',6)+title(602,234,'ASTON MARTIN',56,W,500,serif,1);
 return s;
}
function roundel(){
 let s=circ(256,256,239,K,W,11)+circ(256,256,147,W,W,4);
 for(let i of [0,180])s+='<g transform="rotate('+i+' 256 256)">'+line("M256 256 H109 A147 147 0 0 1 256 109Z","#3278b2",2,"#2079bf")+'</g>';
 for(let i=-1;i<=1;i++)s+='<g transform="rotate('+(i*43)+' 256 256)">'+title(256,90,"BMW"[i+1],72,W,700,sans)+'</g>';
 return s;
}
function stamp(key,i,circle=false){
 let s='';
 if(circle)s+=circ(600,600,562,K,S,13);
 if(i<2)s+='<g transform="translate(201 98) scale(1.33)">'+shield()+'</g>';
 else if(i<6)s+='<g transform="translate(0 356)">'+wings()+'</g>';
 else s+='<g transform="scale(2.344)">'+roundel()+'</g>';
 return patch(key,s,1200,1200);
}
function dial(i,r){
 let s=circ(500,500,486,K,S,7)+circ(500,500,463,"#151820",K,6);
 for(let j=0;j<61;j++){
  let a=-139+j*4.6;let c=j>=[50,51,49,53,55,54,49][i]?"#ea4833":W;
  s+='<g transform="rotate('+a+' 500 500)">'+rect(496,70,j%5?6:10,j%5?24:49,c)+'</g>';
  if(j%5===0)s+=title(500+333*Math.sin(a*Math.PI/180),526-333*Math.cos(a*Math.PI/180),''+(r?Math.round(j*[8,8,7,7,8,8,6][i]/60*10)/10:Math.round(j*[280,300,280,280,320,340,260][i]/60)),52,W,400);
 }
 s+=title(500,243,r?'× 1000':'km/h',46,W,500)+line('M490 507 L179 736 L514 504Z','#ce3019',6,'#d3461d')+circ(500,500,50,K,S,5);
 return patch(r?'rotor':'dial',s,1000,1000);
}
async function one(i){
 let car=cars[i],tyre=car.tyres,px=['944 TURBO S','930 TURBO S','DB 5','V8 1977','V8 2005','VANTAGE','M 730 D'][i],script=['turbo S','turbo S','DB5','V8 Vantage','V8 VANTAGE','V A N T A G E','730d'][i];
 let letters=['P O R S C H E','P O R S C H E','ASTON MARTIN','ASTON MARTIN','ASTON MARTIN','ASTON MARTIN','xDrive'][i];
 let a=plate('front',px,i)+plate('back',px,i)+stamp('hub',i,true)+stamp('crest',i)+dial(i,false)+dial(i,true);
 let font=i===2?serif:sans;
 let size=[227,227,253,202,183,185,246][i],ital=i<4;
 let o=title(1212,311,script,size,K,700,font,2,ital?'italic':'normal')+title(1200,300,script,size,W,700,font,2,ital?'italic':'normal');
 a+=patch('script',o,2400,412);
 a+=patch('mark',title(600,262,i===6?'M':i<2?'S':'V8',238,W,700,sans,4,'italic'),1200,340);
 let clr=i===1?K:W;
 a+=patch('lettering',title(2016,213,letters,220,clr,700,sans,58),4032,292);
 for(const [k,key] of [[0,'frontTyre'],[3,'rearTyre']]){
   const rubber=tyre[k]+' / '+tyre[k+1]+' R '+tyre[k+2];
   a+=patch(key,title(998,228,rubber,196,'#4a4846',700,sans,19),1996,306);
 }
 a+=patch('spec',title(755,197,i===2?'RADIAL  •  TUBE TYPE':'RADIAL  •  TUBELESS',94,'#38393b',500,sans,14)+title(755,361,'RADIAL PLY',89,'#323438',500,sans,21),1510,442);
 let buf=Buffer.from('<svg width="4096" height="4096" xmlns="http://www.w3.org/2000/svg">'+a+'</svg>');
 await sharp(buf).png().toFile('textures/'+car.id+'.png');
}
(async()=>{fs.mkdirSync('textures',{recursive:true});fs.writeFileSync('uv.json',JSON.stringify(slots,null,1)+'\n');for(let i=0;i<7;i++)if(process.argv.length<3||process.argv.slice(2).includes(String(i+8)))await one(i)})().catch(e=>{console.error(e);process.exitCode=1})

