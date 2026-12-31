// Photographic measurements and original diagrams for the development log.
// Run node tools/estate-study.cjs. Private overlays need separately supplied photos.
// Shared plates have no photographs, vehicle registrations or third party IDs.
const fs=require('node:fs'),sharp=require('sharp'),assert=require('node:assert/strict');
process.chdir(require('node:path').resolve(__dirname,'..'));
const read=p=>JSON.parse(fs.readFileSync(p));
const p2=read('docs/P2Bundle.json'),vf=read('road/vf-photos.json'),library=read('docs/ReferenceLibrary.json');
const dst='media/road/06',prv='dev/film06/estates',src='dev/road05/reference05';
for(const dir of [dst,prv])fs.mkdirSync(dir,{recursive:true});
const mint='#7bf1db',gold='#ffbf72',ice='#8ac1fd',white='#eaf8ff',bg='#09131f',slate='#132535';
const svg=(w,h,obj,view=[0,0,w,h])=>'<svg xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans, sans-serif" width="'+w+'" height="'+h+'" viewBox="'+view.join(' ')+'">'+obj+'</svg>';
function txt(x,y,str,size=22,color=white,weight=400){return '<text x="'+x+'" y="'+y+'" font-weight="'+weight+'" font-size="'+size+'" fill="'+color+'">'+str.replaceAll('&','&amp;').replaceAll('<','&lt;')+'</text>'}
const marks=(xy,r,color,wt=1,fill='none')=>'<circle cx="'+xy[0]+'" cy="'+xy[1]+'" r="'+r+'" fill="'+fill+'" stroke="'+color+'" stroke-width="'+wt+'"/>';
const path=(route,color,width=1,alpha=1)=>'<path d="M'+route+'" fill="none" stroke="'+color+'" stroke-width="'+width+'" opacity="'+alpha+'" stroke-linejoin="round" stroke-linecap="round"/>';
const pad=(x,y,w,h,fill)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+fill+'"/>';
function background(){
 let out=pad(0,0,800,540,slate);
 for(let x=0;x<801;x+=40)out+=path(x+',0 v540','#305063',.35,.66);
 for(let y=0;y<540;y+=40)out+=path('0,'+y+' h800','#305063',.35,.66);
 return out;
}
function vfink(v){
 let g='';
 for(const [key,c,w]of [['shape',mint,2],['glazing',ice,1.66],['panels','#d9eaf8',1.25],['trim',gold,1.4]]){
  for (const line of v[key])g+=path(line,c,w);
 }
 for(const [x,y,a,b,r]of v.hubs||[]){
  g+='<ellipse cx="'+x+'" cy="'+y+'" rx="'+a+'" ry="'+b+'" transform="rotate('+r+' '+x+' '+y+')" stroke="'+ice+'" fill="none" stroke-width="1.2"/>';
  g+=path((x-10)+','+y+' h20 m-10,-10 v20',gold,1.6)+marks([x,y],5,gold,1.2);
 }
 for(const p of Object.values(v.features))g+=marks(p,4.2,bg,1.4,gold)+marks(p,1.5,white,.7,bg);
 return g;
}
function p2ink(v,mode){
 let out='',shade=mode==='after'?mint:gold;
 for(const p of v.features){
  let ref=p.actual,pred=p.projected;
  if(p.aimOnly){
   out+=path((ref[0]-3)+','+ref[1]+'h6 m-3,-3v6',ice,1.3);
   continue;
  }
  out+=path(ref.join(',')+' '+pred.join(','),shade,1.45);
  out+=marks(ref,1.87,bg,.8,white)+marks(pred,4.65,bg,2.25)+marks(pred,4.65,shade,1.5);
 }
 return out;
}
function envelope(v,what){
 const pts=Object.fromEntries(v.features.map(a=>[a.name,a[what]]));
 let out='';
 for(let chain of ['fh rh','fTrim rTrim','frontB backA backB frontC','windLow windHigh backA','backB backC lastC frontC frontB windLow','fHandle rHandle','lastC rearPillar backLamp lampFoot','headOut headIn frontBadge *headIn *headOut','headOut fog frontLip *fog *headOut','mirror windLow *windLow *mirror','windHigh *windHigh','rearPillar *rearPillar *backLamp *lampFoot lampFoot','lampFoot rearLip *lampFoot']){
  const a=chain.split(' ').map(id=>pts[id]);
  for(let i=1;i<a.length;i++)if(a[i]&&a[i-1])out+=path(a[i-1].join(',')+' '+a[i].join(','),'#84bdcc',1,.72);
 }
 if(pts.fh)for(let pt of [pts.fh,pts.rh])out+=marks(pt,7,ice,1);
 return out;
}
async function privateOverlay(file,w,h,g,code,focus,darken){
 if(!fs.existsSync(src+'/'+file))return;
 const [x,y,bw,bh]=focus||[0,0,w,h],tw=1510,th=Math.round(tw*bh/bw);
 const raw=await sharp(src+'/'+file).resize(Math.round(w*tw/bw),Math.round(h*th/bh),{fit:'fill'}).extract({left:Math.round(x*tw/bw),top:Math.round(y*th/bh),width:tw,height:th}).png().toBuffer();
 const ink=svg(tw,th,'<rect width="'+w+'" height="'+h+'" fill="#03121e" opacity="'+darken+'"/>'+g,[x,y,bw,bh]);
 await sharp(raw).composite([{input:Buffer.from(ink)}]).jpeg({quality:94}).toFile(prv+'/'+code+'.jpg');
}
async function plate(name,title,note,panels,foot){
 const w=2460,h=1880;
 let q=pad(0,0,w,h,bg)+txt(56,82,title,54,white,700)+txt(58,138,note,28,'#c0d9e8');
 for(let i=0;i<4;i++){
  const {g,cap,sub,box}=panels[i];
  const left=55+(i%2)*1190,top=181+Math.floor(i/2)*786;
  q+=pad(left,top,1156,746,slate)+txt(left+26,top+54,cap,31,mint,700);
  q+='<svg x="'+(left+21)+'" y="'+(top+83)+'" width="1114" height="582" viewBox="'+box.join(' ')+'" preserveAspectRatio="xMidYMid meet">'+background()+g+'</svg>';
  q+=txt(left+26,top+715,sub,23,white);
 }
 q+=txt(59,1795,foot[0],26,'#c0d9e8')+txt(59,1843,foot[1],26,'#a2bece');
 const plate=svg(w,h,q);
 fs.writeFileSync(dst+'/'+name+'.svg',plate);
 await sharp(Buffer.from(plate)).jpeg({quality:97}).toFile(dst+'/'+name+'.jpg');
}
(async()=>{
 let p=[];
 for(const [i,v]of vf.views.entries()){
  const r=library.photos.find(x=>x.photo===v.photo);
  assert(r&&r.subject===vf.subject.replace('2016 ','').replace(' VF II ',' VF ').replace('Holden ',''));
  assert(Math.abs(Math.round(800*r.height/r.width)-v.height)<=1);
  const g=vfink(v);
  await privateOverlay(v.photo,800,v.height,g,'vf-'+i+'-after',null,.48);
  await privateOverlay(v.photo,800,v.height,'','vf-'+i+'-before',null,0);
  p.push({g,cap:v.role,sub:['Twin openings, lamp line, handles and both hubs','Rear light, fuel flap, roof pillars and lower valance','LS3 sedan. Each dot locates one visible component.','Sedan hinge and gas spring in the raised position'][i],box:[0,0,800,v.height]});
 }
 await plate('vf-guides','Holden Commodore VF II   /   SS V Redline','The top row follows the Sportwagon. The lower row follows shared details on two Redline sedans.',p,
  ['Mint follows the outline. Blue marks glass, wheels and intake or hinge paths. Amber highlights lamps and details.',
   'One camera per panel. Do not use perspective lengths as dimensions. The open bonnet does not define its full motion.']);
 p=[];
 const poses={1:[91,257,376,216],3:[202,175,480,277],4:[50,80,680,405],5:[41,94,691,398],7:[140,113,486,318],8:[66,73,654,396],9:[71,94,670,402],10:[43,63,699,406],13:[66,85,640,417]};
 for(const id in poses){
  const box=poses[id];
  for(const stage of ['before','after']){
   let v=p2[stage].views[id],name='p2vc-'+String(id).padStart(3,'0')+'.jpg';
   await privateOverlay(name,777,517,p2ink(v,stage),'p2-'+id+'-'+stage,box,.34);
  }
 }
 for(const [id,desc]of [[4,'Profile   /   Left side'],[9,'Profile   /   Right side'],[1,'Check A   /   Front quarter'],[8,'Check B   /   Rear quarter']]){
  const v=p2.after.views[id];
  const g=envelope(v,'projected')+p2ink(p2.before.views[id],'before')+p2ink(v,'after');
  const sub=v.stats.n+' scored points     /     Median error '+p2.before.views[id].stats.medianPx.toFixed(2)+' to '+v.stats.medianPx.toFixed(2)+' px';
  p.push({g,cap:desc,sub,box:poses[id]});
 }
 await plate('p2-fit','Volvo V70 R   /   A shared set of 3D points','White dots are observations. Rings show initial predictions in amber and revised predictions in mint.',p,
 ['The blue crosses in the lower row set the camera only. The 37 other marks in these two views test the fit.',
 'Values are pixels at 777 × 517 before cropping. Lines join measured features. These are guides for modelling.']);
 console.log('Wrote both photo-free plates. Local overlays require selected reference images.');
})().catch(e=>{console.error(e);process.exitCode=1});

