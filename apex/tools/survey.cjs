// Small contact sheets used locally for visual source selection.
const sharp=require('sharp'),fs=require('fs'),path=require('path');
sharp.cache(false);sharp.concurrency(1);
const base=process.env.PHOTO_REVIEW,root=path.resolve(__dirname,'..'),tile=196,h=143,cols=5;
async function sheet(n,rows,sub){
 for(let start=0;start<rows.length;start+=30){
  const entries=rows.slice(start,start+30),layers=[];
  for(const [i,r] of entries.entries()){
    const left=(i%cols)*tile,top=Math.floor(i/cols)*h;
    const pic=sharp(path.join(base,'photos',r.photo),{limitInputPixels:210000000,failOn:"error"});
    try{
     const crop=await pic.rotate().resize(tile-3,h-22,{fit:'contain',background:'#1c2328',fastShrinkOnLoad:true}).jpeg({quality:89}).toBuffer();
     const label='<svg xmlns="http://www.w3.org/2000/svg" width="'+tile+'" height="19"><text x="4" y="14" fill="white" font-size="11" font-family="sans-serif">'+r.photo.split('.')[0].replace("alternate","a")+' · '+r.width+'×'+r.height+'</text></svg>';
     layers.push({input:crop,top,left},{input:Buffer.from(label),top:top+h-20,left});
    }catch(e){console.warn(r.photo,e.message.slice(0,90))}
  }
  const file=path.join(root,'refs/parsed',n+'-'+sub+'-'+start+'.jpg');
  await sharp({create:{width:cols*tile,height:h*Math.ceil(entries.length/cols),channels:3,background:'#111720'}}).composite(layers).jpeg({quality:93}).toFile(file);
  console.log(file);
 }
}
(async()=>{
 for(let n of process.argv.slice(2)){
  const rows=JSON.parse(fs.readFileSync(path.join(root,'refs/parsed','photo'+n+'.json')));
  const categories=new Map();
  for(let q of rows){
    const key=q.photo.startsWith('alternate')?'commons':q.photo.split('-')[0];
    if(!categories.has(key))categories.set(key,[]);
    categories.get(key).push(q);
  }
  for(const [k,v]of categories)await sheet(n,v,k);
 }
})().catch(e=>{console.error(e);process.exitCode=1});
