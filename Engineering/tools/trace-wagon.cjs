// Convert hand-marked photo coordinates to aligned side and end guides.
// Run from apex/ using node tools/trace-wagon.cjs. No photos are published.
const fs=require('fs'),path=require('path'),sharp=require('sharp'),assert=require('assert/strict');
const source=JSON.parse(fs.readFileSync("road/p2-photos.json")),imgs=source.profiles.concat(source.ends);
const lib=JSON.parse(fs.readFileSync('docs/ReferenceLibrary.json')).photos;
const P='dev/road05/reference05/', publicDir='media/road/06/',temp='dev/film06/p2/';
fs.mkdirSync(temp,{recursive:true});fs.mkdirSync(publicDir,{recursive:true});
function poly(v){return v.split(' ').map(t=>t.split(',').map(Number))}
const measure=q=>{
 let [[u,v],[x,y]]=[q.front,q.rear],l=Math.hypot(x-u,y-v);
 const normalize=([a,b])=>[((a-u)*(x-u)+(b-v)*(y-v))/l**2,((v-b)*Math.abs(x-u)+(a-u)*(y-v)*Math.sign(x-u))/l**2];
 const mapped=Object.fromEntries(Object.entries(q.features).map(([k,z])=>[k,normalize(z)]));
 const outer=poly(q.outline).map(normalize),z=outer.map(p=>p[0]);
 return{photo:q.photo,wheelbasePixels:l,mapped,outline:outer,visibleLengthToWheelbase:Math.max(...z)-Math.min(...z),roofAboveHubsToWheelbase:Math.max(...outer.map(p=>p[1])),sideGlass:q.glass.map(p=>poly(p).map(normalize))};
};
const both=source.profiles.map(measure);
let delta={};
for(let [k,[u,v]] of Object.entries(both[0].mapped)){
 const [x,y]=both[1].mapped[k];
 delta[k]={dx:x-u,dy:y-v,distance:Math.hypot(x-u,y-v)}
}
const studies={vehicle:'Volvo V70 R P2 · 2004 right-hand-drive automatic exterior',url:source.archive,coordinates:'Along the axle line from front to rear and vertically up from the hubs. Units are visible axle spacing in each photograph. These are unrectified projective measurements, with no claim of orthographic or real-world scale.',sides:both,oppositeViewDifferences:delta};
const rows=imgs.map((im,i)=>{
 const q=lib.find(k=>k.photo===im.photo);
 assert(q&&q.subject==='V70 R P2');assert.equal(q.width,1733);assert.equal(q.height,1153);
 const coords=poly(im.outline),x=coords.map(p=>p[0]),y=coords.map(p=>p[1]);
 const W=Math.max(...x)-Math.min(...x),H=Math.max(...y)-Math.min(...y);
 const cropW=Math.max(W*1.123,H*1.667*1.21);
 const mx=(Math.max(...x)+Math.min(...x))*.5,my=(Math.max(...y)+Math.min(...y))*.5+(i<2?6:3);
 const box=[mx-cropW*.5,my-.3*cropW,cropW,.6*cropW];
 let children=[];
 const line=(d,color,size=1,dash='')=>'<path d="M'+d+'" fill="none" stroke="'+color+'" stroke-width="'+size+'" stroke-linejoin="round" stroke-linecap="round"'+(dash?' stroke-dasharray="'+dash+'"':'')+'/>';
 const ring=([x,y,r],color,t=1)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="none" stroke="'+color+'" stroke-width="'+t+'"/>';
 for(let [name,shade,width]of [['outline','#8afae2',1.85],['glass','#78bdff',1.18],['seams','#f7f9fd',.97],['mirrors','#d4e7f9',1],['lamps','#ffb264',1.45],['cutouts','#9af2f8',1.16]]){
  let subs=im[name]||[];
  for(let v of typeof subs==='string'?[subs]:subs)children.push(line(v+(name==='seams'?'':' Z'),shade,width));
 }
 for(let v of im.round||[])children.push(ring(v,'#ffce76',1.2));
 if(i<2){
  children.push(line(im.front.join(',')+' '+im.rear.join(','),'#f6be68',.9,'7 5'));
  for(let [j,[a,b]]of [im.front,im.rear].entries()){
   children.push(ring([a,b,im.radii[j]],'#f6be68',1.5),ring([a,b,3.5],'#f6be68',1.5),line((a-8)+','+b+' '+(a+8)+','+b,'#f6be68',1),line(a+','+(b-8)+' '+a+','+(b+8),'#f6be68',1));
  }
 }
 const g=children.join('');
 return{q,im,g,box,draw:(w,h,content)=>'<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="'+box.join(' ')+'">'+content+'</svg>'};
});
function trim(w,h,box){
 let [a,b,c,d]=box.map(v=>v*w/777);
 a=Math.round(a);b=Math.round(b);c=Math.round(c);d=Math.round(d);
 return{a,b,c,d,px:Math.max(0,-a),py:Math.max(0,-b),mx:Math.max(0,a+c-w),my:Math.max(0,b+d-h)};
}
(async()=>{
 const W=1956,H=1174;
 let plates=[];
 for(let [i,r] of rows.entries()){
  let {q,im,box,g,draw}=r;
  let svg=draw(W,H,g);
  const title='<g font-family="sans-serif"><text fill="#fefefe" font-weight="700" font-size="29" x="53" y="57">'+im.orientation+'</text><text fill="#82eed7" font-size="22" text-anchor="end" x="1125" y="57">'+(i<2?both[i].wheelbasePixels.toFixed(1)+' px between hubs':'Image plane')+'</text></g>';
  const board='<svg x="0" y="0" width="1170" height="702" viewBox="'+box.join(' ')+'">'+g+'</svg>';
  plates.push('<g transform="translate('+(30+1190*(i%2))+','+(135+732*Math.floor(i/2))+')"><rect width="1170" height="702" fill="#111f2c"/>'+board+title+'</g>');
  if(process.env.OWNER_REVIEW==='1'){
   let img=sharp(P+q.photo),m=await img.metadata();
   let {a,b,c,d,px,py,mx,my}=trim(m.width,m.height,box);
   let large=await img.extend({left:px,right:mx,top:py,bottom:my,background:'#0a121c'}).toBuffer();
   let crop=await sharp(large).extract({left:px+a,top:py+b,width:c,height:d}).resize(W,H,{fit:'fill'}).png().toBuffer();
   await sharp(crop).jpeg({quality:94}).toFile(temp+i+'-original.jpg');
   const guide=Buffer.from(draw(W,H,'<rect x="-500" y="-500" width="2000" height="2000" fill="#000e18" opacity=".44"/>'+g));
   await sharp(crop).composite([{input:guide}]).jpeg({quality:96}).toFile(temp+i+'-study.jpg');
  }
 }
 let board='<svg xmlns="http://www.w3.org/2000/svg" width="2420" height="1718" font-family="sans-serif"><rect width="2420" height="1718" fill="#09131e"/><text x="42" y="74" font-size="48" font-weight="700" fill="white">Volvo V70 R   /   2004</text><text x="2385" y="72" font-size="32" fill="#9bdddd" text-anchor="end">Four photographic traces   ·   777 × 517 working frame</text><text x="42" y="111" font-size="23" fill="#bacee0">Body outline in mint, glazing in blue, hubs and lamps in amber. Each camera has its own scale.</text>'+plates.join('')+'<text x="43" y="1668" font-size="28" fill="#c5d4df">Independent perspective views. Hub spacing is the scale reference for the two profiles. Confirm physical dimensions before lofting panels.</text></svg>';
 fs.writeFileSync(publicDir+'p2-guides.svg',board);
 await sharp(Buffer.from(board)).jpeg({quality:97}).toFile(publicDir+'p2-guides.jpg');
 fs.writeFileSync('docs/P2Projections.json',JSON.stringify(studies,(k,n)=>typeof n==='number'?+n.toFixed(6):n,1)+'\n');
 console.log(both.map(x=>[x.wheelbasePixels,x.visibleLengthToWheelbase,x.roofAboveHubsToWheelbase]));
 console.log(Object.fromEntries(Object.entries(delta).map(([k,v])=>[k,(100*v.distance).toFixed(2)])));
})().catch(e=>{console.error(e);process.exit(1)});

