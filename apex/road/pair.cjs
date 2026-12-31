// Arrange the photo and the raw OpenGL renders with one common framing.
// The attribution and entire source photo are also retained on proof boards.
const fs=require('node:fs'),sharp=require('sharp');
process.chdir(__dirname+'/..');
sharp.cache(false);sharp.concurrency(1);
const dim=require('./dimensions.json');
const metadata=id=>JSON.parse(fs.readFileSync('road/matches/'+id+'.json'));
async function registered(meta,w){
 let src='refs/real/'+meta.ref, h=w*.6,f=w/500;
 const [s,x,y]=meta.photo;
 const sw=Math.round(800*f*s),sh=Math.round(sw*meta.image[1]/meta.image[0]);
 let v=await sharp(src).resize(sw,sh,{fit:'fill'}).png().toBuffer();
 let left=Math.round(x*f),top=Math.round(y*f);
 let ax=Math.max(0,-left),ay=Math.max(0,-top);
 let width=Math.min(sw-ax,w-Math.max(0,left)),height=Math.min(sh-ay,h-Math.max(0,top));
 let input=await sharp(v).extract({left:ax,top:ay,width,height}).png().toBuffer();
 return sharp({create:{width:w,height:h,channels:3,background:'#1a1c1c'}})
  .composite([{input,left:Math.max(0,left),top:Math.max(0,top)}]).png().toBuffer();
}
async function preview(ids,w,initial=0){
 let h=w*.6,cols=initial?3:2;
 let layers=[];
 for(let j=0;j<ids.length;j++){
  let id=ids[j],data=metadata(id),q='dev/coach/'+id+'/';
  let files=[await registered(data,w)];
  if(initial)files.push(q+'Original/Photo.jpg');
  files.push(q+'Current/Photo.jpg');
  for(let [k,p] of files.entries())layers.push({left:k*(w+3),top:j*(h+3),input:await sharp(p).resize(w,h).toBuffer()});
 }
 await sharp({create:{width:cols*(w+3)-3,height:ids.length*(h+3)-3,channels:3,background:'#0d0d0d'}})
  .composite(layers).jpeg({quality:94,chromaSubsampling:'4:4:4'}).toFile('/tmp/side-check.jpg');
}
if(require.main===module)preview(process.argv.slice(4),+process.argv[2],+process.argv[3]);
module.exports={registered,dim,metadata};
