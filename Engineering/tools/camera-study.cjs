// Read-only source photographs and unmodified game captures in labelled contact sheets.
const fs=require('node:fs'),path=require('path'),sharp=require('sharp');
const after=process.argv[2]||'dev/match03b';
const dest='media/track/03';
sharp.concurrency(1);sharp.cache(false);
fs.mkdirSync(dest,{recursive:true});
const get=(base,prefix)=>{
 const candidates=fs.readdirSync(base).filter(f=>f.startsWith(prefix)&&f.endsWith('.jpg'));
 if(candidates.length!==1)throw Error(prefix+' '+candidates.length);
 return path.join(base,candidates[0]);
}
const cases=[
 {key:'area559.',ref:'c3.jpg',out:'01-Tarzan',name:'Turn 1   /   Tarzanbocht',who:'Circuit Zandvoort   ·   Chris Schotanus',fov:'14.66°',
  note:['Look back along the straight. The club’s near corner, three decks and the pit wall give the strongest cues.',
  'A temporary bridge crosses the approach. The top gallery falls well below the height seen in the photo.',
  'The clock and starting bridge line up more closely. The wheel follows the 2026 plan, behind another stand.']},
 {key:'area448.',ref:'gp-gpnews-10.jpg',out:'02-Gerlach',name:'Turn 2   /   Gerlachbocht',who:'Dutch Grand Prix   ·   Paddock aerial',fov:'51.38°',
  note:['The empty grandstands and delivery vehicles show the layout during event preparations.',
  'The pit roof extends toward the blue timing tower. The rear office and control-line tents are missing.',
  'The roof starts farther along the garages. Look for the new office, rooftop equipment, paired tents and flags.']}
];
const labels=[
 ['track221_','04-Doc-approach'],
 ['track64_','05-Lightning-straight'],
 ['track88_','06-Pit-lane'],
 ['track269_','07-Sally-Tarzan'],
 ['track-55_','08-DJ-dawn'],
 ['track286_','09-Boost-sunset'],
 ['track124_','10-Wingo-night']
];
function txt(x,y,s,f=29,color='#f4f6f4',w=400,anchor='start',spacing=0){
 const label=s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
 return '<text x="'+x+'" y="'+y+'" xml:space="preserve" font-family="DejaVu Sans, sans-serif" text-anchor="'+anchor+'" fill="'+color+'" font-size="'+f+'" font-weight="'+w+'" letter-spacing="'+spacing+'">'+label+'</text>';
}
const ink='#111714',green='#ccf761',white='#f9fbfa',grey='#aeb9b5';
function safeLines(lines,x,y,limit,sz=28){
 let t='',line='';
 for(let u of lines.split(' ')){
   if(line.length+u.length>limit){t+=txt(x,y,line,sz,grey);line='';y+=sz*1.34;}
   line+=u+' ';
 }
 return t+txt(x,y,line,sz,grey);
}
async function make(q,id){
 const ref='refs/zandvoort/'+q.ref,before=get('dev/match02',q.key),now=get(after,q.key);
 const w=1448,h=968,margin=44,gap=24,W=w*3+margin*2+gap*2,H=h+457;
 let layers=[];
 let layout=txt(46,72,'APEX RUN    /    ZANDVOORT      •      CAMERA STUDY     0'+(id+1),34,green,700,'start',4)+txt(39,187,q.name,94,white,700);
 layout+=txt(W-44,87,'CHECKPOINT   03',36,green,700,'end',3)+txt(W-44,178,'Vertical field of view    '+q.fov,38,white,400,'end');
 for(let i=0;i<3;i++){
   let x=margin+i*(w+gap),p=[ref,before,now][i];
   let img=sharp(p),m=await img.metadata();
   if(i&&(m.width!==w||m.height!==h))throw Error('Unmatched resolutions');
   let src=i===0?await img.resize(w,h,{fit:'contain',background:ink}).toBuffer():p;
   layers.push({input:src,top:302,left:x});
   layout+=txt(x,270,['PHOTOGRAPH','BEFORE     /     02','AFTER     /     03'][i],32,i===2?green:white,700,'start',3);
   if(!i)layout+=txt(x+w,269,q.who,29,grey,400,'end');
   else layout+=txt(x+w,269,'Game capture    ·    Day',29,grey,400,'end');
   layout+=safeLines(q.note[i],x,h+363,91,30);
 }
 layers.push({input:Buffer.from('<svg width="'+W+'" height="'+H+'">'+layout+'</svg>')});
 const file=dest+'/'+q.out+'-comparison.jpg';
 await sharp({create:{width:W,height:H,channels:3,background:ink}}).composite(layers)
 .jpeg({quality:95,chromaSubsampling:'4:4:4'}).toFile(file);
 for(let [source,stage] of [[before,'02'],[now,'03']])fs.copyFileSync(source,dest+'/'+q.out+'-build-'+stage+'.jpg');
 console.log('Camera study',file);
}
async function main(){
 for(let i=0;i<cases.length;i++)await make(cases[i],i);
 for(const [key,slug] of labels)fs.copyFileSync(get(after,key),dest+'/'+slug+'.jpg');
 for(const [key,slug]of labels.slice(0,2))fs.copyFileSync(get('dev/match02',key),dest+'/'+slug+'-before.jpg');
}
main().catch(e=>{console.error(e);process.exitCode=1});
