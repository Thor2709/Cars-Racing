'use strict';
const fs=require('fs'),path=require('path'),C=require('./notes.cjs'),sharp=require('sharp');
sharp.concurrency(1);
sharp.cache({files:8,memory:64,items:8});
process.chdir(__dirname);
const versions=['Original','Workshop','Current'];
const scenes=['Freeway at night','Freeway at night','Freeway at night','Freeway at night','Piston Cup finale','Radiator Springs','Hudson Hornet on dirt','Piston Cup finale'];
const frames=[2403,2382,2384,2327,11835,12700,9168,12023];
const names='boost dj wingo snot-rod flash-mcqueen-lightning-mcqueen sally doc-hudson strip-weathers-aka-the-king-43-dinoco'.split(' ');
const sources=JSON.parse(fs.readFileSync('../../grid8/models/credits.json','utf8'));
const out='../release';
const slugs=C.map(([name],i)=>'0'+(i+1)+'-'+name.replaceAll(' ','-'));
function dir(s){fs.mkdirSync(s,{recursive:true});return s;}
function get(file){return JSON.parse(fs.readFileSync(file,'utf8'))}
function image(p){
 let type=p.endsWith('.webp')?'webp':p.endsWith('.png')?'png':'jpeg';
 return 'data:image/'+type+';base64,'+fs.readFileSync(p).toString('base64');
}
function index(i) {
 const lens=get('full/'+i+'/lens.json');
 const shots=Object.keys(lens);
 if(shots.length!==48)throw Error('Missing angles for '+i);
 return {lens,shots};
}
async function proof(i,width=760){
 const {shots}=index(i);
 const folder=dir('proxy/'+width+'/'+i);
 for(const ver of versions) {
  dir(folder+'/'+ver);
  for(const key of shots) {
   const from='full/'+i+'/'+ver+'/'+key+'.jpg',to=folder+'/'+ver+'/'+key+'.jpg';
   if(!fs.existsSync(from))continue;
   if(fs.existsSync(to)&&fs.statSync(to).mtimeMs>fs.statSync(from).mtimeMs)continue;
   const s=sharp(from);
   const meta=await s.metadata();
   if(meta.width!==3840||meta.height!==2304)throw Error('Resolution error in '+from);
   await s.resize(width,Math.round(width*.6),{fastShrinkOnLoad:true}).jpeg({quality:84,mozjpeg:false,chromaSubsampling:'4:2:0'}).toFile(to+'.tmp');
   fs.renameSync(to+'.tmp',to);
  }
 }
 console.log('Contact proofs available for',i,width);
}
function data(i,external=false,width=760,posed=true){
 const {lens,shots}=index(i);
 const report=get('report/'+i+'.json');
 const page={i,name:C[i][0],sub:C[i][1],notes:C[i][2],check:C[i][3],scene:scenes[i],code:frames[i],source:sources[i],report,shots,lens,files:{},refs:{},portrait:{},artURL:'https://bdd.worldofcars-forum.fr/histoire/cars/personnage/'+names[i],filmURL:'https://i0.wp.com/imgs.screencaps.us/200/6-cars/full/cars-disneyscreencaps.com-'+frames[i]+'.jpg?ssl=1'};
 for(let ver of versions){
  const map=page.files[ver]={};
  for(let key of shots){
   const dst=ver+'/'+key+'.jpg';
   map[key]=external?dst:image('proxy/'+width+'/'+i+'/'+dst);
  }
 }
 for(let tag of ['Film','Print']){
   const k=tag=='Film'?'film':'art';
   const art=k=='art';
   let p='../cars/tmp/'+i+'-'+k+'-portrait.jpg';
   if(!fs.existsSync(p)&&process.env.DEV){
      p=fs.existsSync('../cars/tmp/'+i+'-'+k+'-artist.jpg')?'../cars/tmp/'+i+'-'+k+'-artist.jpg':'full/'+i+'/Current/'+tag+'.jpg';
   }
   const src=art?'../cars/fit/art'+i+'.png':'../../screen/'+i+'/Reference.jpg';
   page.refs[tag]=external?'Reference/'+tag+(art?'.png':'.jpg'):image(src);
   if(posed)page.portrait[tag]=external?'Portrait/'+tag+'.jpg':image(p);
 }
 return page;
}
function write(file,pages,external=false){
 const html=fs.readFileSync('lens.in','utf8').replaceAll('__FONT__',fs.readFileSync('../build/body.woff2').toString('base64')).replaceAll('__TITLE__',fs.readFileSync('../build/title.woff2').toString('base64')).replace('/*PAGES*/',()=>JSON.stringify({pages,external}).replaceAll('</','<\\/'));
 fs.writeFileSync(file,html);
 console.log('Saved',file,(html.length/1048576).toFixed(1),'MiB');
}
function credit(i) {
 const c=sources[i];
 return [
  C[i][0]+'    /    APEX RUN',
  'Original model: '+c.title+'\n'+c.author+'\n'+c.source+'\n'+c.license,
  'The model shown here is a modified version of the supplied GLB. Changes include body shaping, the face rig, optical units, UV maps and materials, wheels, attachments and paint. Original means the input in a common metric coordinate frame. Workshop means the earlier remodel. Current means this revision. Neutral views share one camera per angle and use a studio shader. The two path-traced portraits add posture, expressions and lighting and may use a separately adjusted lens.',
  C[i][2]+' '+C[i][3],
  'Film still for visual comparison: Disney/Pixar, Cars (2006), JPEG '+frames[i]+'. 5:3 crop of https://i0.wp.com/imgs.screencaps.us/200/6-cars/full/cars-disneyscreencaps.com-'+frames[i]+'.jpg?ssl=1',
  'Illustration for comparison: Disney/Pixar via https://bdd.worldofcars-forum.fr/histoire/cars/personnage/'+names[i],
  'Film and character rights remain with the respective owners. Reference images, logos and character designs have separate rights from the model license. These comparison images are intended for review.',
  'Display fonts: Barlow by Jeremy Tribby, SIL Open Font License. See Barlow-LICENSE.txt.'
 ].join('\n\n')+'\n';
}
async function main(){
 const [op,ids='01234567',size='760']=process.argv.slice(2);
 const indexList=ids.split('').map(Number),width=+size;
 dir(out);dir(out+'/Cars');
 switch(op) {
  case 'proxy':for(let i of indexList)await proof(i,width);break;
  case 'geometry':write(out+'/Geometry.html',indexList.map(i=>data(i,false,width,false)));break;
  case 'review':write(process.env.DEV?'test.html':out+'/Compare.html',indexList.map(i=>data(i,false,width)));break;
  case 'native':
   for(let i of indexList){
    let folder=dir('full/'+i);
    dir(folder+'/Reference');dir(folder+'/Portrait');
    fs.copyFileSync('../cars/fit/art'+i+'.png',folder+'/Reference/Print.png');
    fs.copyFileSync('../../screen/'+i+'/Reference.jpg',folder+'/Reference/Film.jpg');
    for(let mode of ['film','art'])fs.copyFileSync('../cars/tmp/'+i+'-'+mode+'-portrait.jpg',folder+'/Portrait/'+(mode==='film'?'Film':'Print')+'.jpg');
    fs.copyFileSync('report/'+i+'.json',folder+'/Silhouettes.json');
    fs.writeFileSync(folder+'/Readme.txt',credit(i));
    fs.copyFileSync('../build/Barlow-LICENSE',folder+'/Barlow-LICENSE.txt');
    const page=data(i,true,width);
    // Keep the review strip light. The two full-size views still load at native resolution.
    page.thumbs={};
    for(const name of page.shots){
      if(!/^(Orbit|Detail)-/.test(name))continue;
      const proof=await sharp(folder+'/Current/'+name+'.jpg')
           .resize(156,94,{fastShrinkOnLoad:true}).jpeg({quality:81,chromaSubsampling:'4:2:0'}).toBuffer();
      page.thumbs[name]='data:image/jpeg;base64,'+proof.toString('base64');
    }
    write(folder+'/Compare.html',[page],true);
   }
   break;
  default:throw Error('Expected proxy, review or native');
 }
}
module.exports={C,versions,out,slugs,index,dir,get,credit,image,sources,scenes,frames};
if(require.main===module)main().catch(e=>{console.error(e);process.exitCode=1;});
