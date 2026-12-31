// Build contact sheets from the unchanged matching-camera renders.
const fs=require('node:fs'),sharp=require("sharp"),notes=require("../show/notes.cjs");
sharp.concurrency(1);sharp.cache(false);
const args=process.argv.slice(2);
const dest='media/film';
fs.mkdirSync(dest,{recursive:true});
function text(x,y,word,size=38,color="#f7f6f3",align="start",w="bold",sp=0){
 return '<text font-family="DejaVu Sans, sans-serif" x="'+x+'" y="'+y+'" font-weight="'+w+'" font-size="'+size+'" text-anchor="'+align+'" letter-spacing="'+sp+'" fill="'+color+'">'+word.replace(/&/g,"&amp;")+'</text>';
}
const name=i=>(i+1).toString().padStart(2,'0')+' '+notes[i][0];
const accent='#fc632f';
async function overview(i,folder,detail=0){
 const [label,tag]=notes[i],w=3840,gap=24,W=1864,H=1118;
 const views=detail?['Detail-000','Detail-180']:['Orbit-030','Orbit-210'];
 let head=text(49,78,"APEX RUN    /    MODEL REVIEW",34,accent,"start","bold",6)+text(43,195,label,113);
 head+=text(3791,92,(i+1).toString().padStart(2,'0')+'   /   08',47,'#b1b7c3','end','bold',3);
 head+=text(3791,190,tag,49,'#eaebee','end','normal');
 const layers=[];let j=0;
 for(let version of ['Original','Current']){
   const x=44+j*(W+gap);
   head+=text(x,290,j?'AFTER     /    REVISED MODEL':'BEFORE    /    SUPPLIED MODEL',38,j?'#f8dcbe':'#cad0dc','start','bold',3);
   for(let k=0;k<views.length;k++){
     const path=folder+'/'+version+'/'+views[k]+'.jpg';
     let f=await sharp(path).resize(W,H,{fit:'fill'}).png({compressionLevel:1}).toBuffer();
     layers.push({input:f,left:x,top:328+k*(H+gap)});
   }
   j++;
 }
 const h=328+2*H+gap+112;
 head+=text(46,h-43,detail?'Front and rear details':'Front and rear three-quarter views',37,'#d2d7e0','start','normal')+text(w-46,h-43,'Same lens, lighting and framing   /   Studio renders',37,'#d2d7e0','end','normal');
 layers.unshift({input:Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+head+'</svg>'),top:0,left:0});
 const out=dest+'/'+name(i)+(detail?' - Front and rear details':' - Before and after')+'.jpg';
 await sharp({create:{width:w,height:h,channels:3,background:'#10151f'}}).composite(layers).jpeg({quality:94,chromaSubsampling:"4:4:4"}).toFile(out);
 console.log(out);
}
(async()=>{
 for(let char of args[0]||"01234567"){
  let i=+char,detail=args[1]==="detail";
  let folder=['show/full/'+i,'media/basis/'+i].find(folder=>fs.existsSync(folder+'/Current/'+(detail?'Detail-180':'Orbit-210')+'.jpg'));
  if(folder)await overview(i,folder,detail);
  else console.log('Pending',i);
 }
})().catch(e=>{console.error(e);process.exitCode=1});
