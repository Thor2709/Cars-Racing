// Repack the sourced scientific textures with resolution limits for the web runtime.
const sharp=require('sharp'),fs=require('fs'),crypto=require('crypto')
const input='../refs/real/sky-',out='../build/env/'
sharp.concurrency(1)
async function prepare(){
 const info={}
 for(let [name,f,w,q] of [['lroc','lroc4.tif',4096,94],['lola','height.jpg',2880,94],['m31','m31uv.jpg',2048,93],['m42','m42.webp',1536,92],['m1','m1.webp',1536,90],['m33','m33.webp',1536,90]]){
  if(process.env.ONE&&process.env.ONE!==name){info[name]=JSON.parse(fs.readFileSync(out+'observation.json'))[name];continue;}
  let file=input+f,b=fs.readFileSync(file),im=sharp(b)
  const p=await im.metadata()
  const v=await im.toColourspace('srgb').removeAlpha().resize(w,undefined,{withoutEnlargement:true}).webp({quality:q,smartSubsample:true,effort:5}).toFile(out+name+'.webp')
  console.log(f,p.width,p.height,p.depth,'to',v.width,v.height,v.size)
  info[name]={source:f,sha256:crypto.createHash('sha256').update(b).digest('hex'),width:v.width,height:v.height}
 }
 fs.writeFileSync(out+'observation.json',JSON.stringify(info,null,2))
}
prepare().catch(e=>{console.error(e);process.exit(1)})

