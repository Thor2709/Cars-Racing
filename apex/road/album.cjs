// Reuse the comparison interface with two exports, plus an independently
// aligned photographic reference. Keep the 4K renders out of the thumbnail rail.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp');
const {dim,registered}=require('./pair.cjs');
process.chdir(path.resolve(__dirname,'..'));
sharp.concurrency(1);sharp.cache(false);
const urls=new Map(fs.readdirSync('refs').filter(n=>/^motor\d+$/.test(n)).flatMap(f=>fs.readFileSync('refs/'+f,'utf8').split('\n')).map(l=>l.trim().split(/\s+/)));
const clues=[
  'Check the pop-up lamp housings and lower cooling slots. The source shows a silver car from the same Turbo series.',
  'Check the wing, rear flares and front valance. The reference is a period 3.3 Turbo. The model uses the European power kit.',
  'Compare the oval grille, the scoop and the wheel openings, then the chrome bumper returns.',
  'Look at the blocked grille, round lamps, bumper line and deep air dam of the early car.',
  'Compare the upper glass line, front wheel and door opening. The 4.3-litre car uses the optional 19-inch wheel.',
  'Check the full-width rear lighting, roof arc and quad exhaust outlets on the standard Vantage.',
  'The reference is a G11 740d with M Sport trim. The model is the 730d xDrive. Check the glass, sill and bumper.'
];
function put(file,data){fs.mkdirSync(path.dirname(file),{recursive:true});fs.writeFileSync(file,data);}
const load=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const jpg=b=>'data:image/jpeg;base64,'+b.toString('base64');
async function page(i,external,width){
 const root='show/real/'+i,src=dim[i-8],p=load('media/road/Review/'+String(i).padStart(2,'0')+'.json');
 const {alignment:m,contours}=p;
 const note=clues[i-8];
 const [s,dx,dy]=m.photo;
 const shape=(key,n)=>({iou:n,paths:['M'+contours[key].map(([x,y])=>(s*x+dx).toFixed(2)+','+(s*y+dy).toFixed(2)).join('L')+'Z']});
 const lens=load(root+'/lens.json');
 const shots=Object.keys(lens);
 if(shots.length!==48||!shots.includes('Photo'))throw Error("Incomplete cameras for "+i);
 const [l,w,h,b]=src.dimensions;
 const credit=m.credit+' · Cropped and scaled for comparison.'+(i===14?' Photograph by Vauxford under CC BY-SA 4.0, including the adapted crop. https://creativecommons.org/licenses/by-sa/4.0/':' Photographic rights remain with the source.');
 const page={i,road:true,lens,shots,sub:src.paint+'   /   '+b.toLocaleString('en-US')+' mm wheelbase',name:src.name,
   scene:src.title,sourceNote:credit,photoURL:urls.get('real/'+m.ref),check:note,notes:l+' × '+w+' × '+h+' mm. Width excludes mirrors. The tyre contact line and axle positions share a metric coordinate system.',
   refs:{},thumbs:{},files:{Original:{},Current:{}},report:{film:{reference:shape('photo',1),Original:shape('Original',m.original.overlap),Current:shape('Current',m.current.overlap)}}};
 if(!page.photoURL?.startsWith('https://'))throw Error('Missing photo URL');
 const pic=await registered(m,external?Math.min(3200,Math.max(1100,Math.round(m.image[0]/(s*800)*100)*5)):width);
 const photo=await sharp(pic).jpeg({quality:96,chromaSubsampling:"4:4:4"}).toBuffer();
 if(external){
   put(root+'/Reference/Photo.jpg',photo);page.refs.Photo='Reference/Photo.jpg';
   put(root+'/Readme.txt',src.title+'\n\n'+note+'\n\n'+credit+'\n'+page.photoURL+'\n\nBoth versions were built for Apex Run. The photograph is a separate reference. The first body loft and revised model are rendered with the same 48 cameras. The render file width is 3840 pixels. The source photograph may have a different, lower resolution. The fitted silhouette is only a check of the outline at one angle. Paint, trim, lighting, dimensions and hidden surfaces are independent.\n\nBarlow by Jeremy Tribby, SIL Open Font License.\n');
   fs.copyFileSync('build/Barlow-LICENSE',root+'/Barlow-LICENSE.txt');
   fs.copyFileSync('media/road/Review/'+String(i).padStart(2,'0')+'.json',root+'/Silhouettes.json');
 }else page.refs.Photo=jpg(photo);
 for(const rev of Object.keys(page.files)){
  for(const k of shots){
   const relative=rev+'/'+k+'.jpg',f=root+'/'+relative;
   if(!fs.existsSync(f))throw Error('Missing image '+f);
   if(rev==='Current'&&/^(Orbit|Detail)/.test(k))page.thumbs[k]=jpg(await sharp(f).resize(140).jpeg({quality:79}).toBuffer());
   if(external)page.files[rev][k]=relative;
   else{
     const small='show/proxy/real-'+width+'/'+i+'/'+relative;
     if(!fs.existsSync(small)||fs.statSync(f).mtimeMs>fs.statSync(small).mtimeMs)
       put(small,await sharp(f).resize(width).jpeg({quality:88}).toBuffer());
     page.files[rev][k]=jpg(fs.readFileSync(small));
   }
  }
 }
 return page;
}
function write(file,pages,external){
 let html=fs.readFileSync('show/lens.in','utf8')
    .replaceAll('__FONT__',fs.readFileSync('build/body.woff2').toString('base64'))
    .replaceAll('__TITLE__',fs.readFileSync('build/title.woff2').toString('base64'))
    .replace('/*PAGES*/',()=>JSON.stringify({pages,external}).replaceAll('</','<\\/'));
 put(file,html);
 console.log(file,Buffer.byteLength(html));
}
(async()=>{
 const ids=process.argv.slice(2).map(Number);
 const small=+process.env.REVIEW_WIDTH||840;
 if(process.env.PREVIEW){
   const pages=[];
   for(const i of ids)pages.push(await page(i,false,small));
   write('release/Road-cars.html',pages,false);
 }else for(const i of ids)write('show/real/'+i+'/Compare.html',[await page(i,true)],true);
})().catch(e=>{console.error(e);process.exitCode=1});
