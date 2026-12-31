// Compress the original master without resampling textures or re-quantizing
// vertices. The limit applies per static object. Only a selected car is fetched.
const fs=require('node:fs'),path=require('node:path'),z=require("node:zlib");
const {createHash}=require("node:crypto");
const {meshStreams}=require('./streams.cjs');
const names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King',...require("./production.json").map(c=>c.id)];
const hash=data=>createHash("sha256").update(data).digest("hex");
function masters(put,dist){
 const folder=path.resolve(__dirname,"../Hosted/masters");
 const prior=path.join(folder,"catalogue.json");
 const manifest=fs.existsSync(prior)?JSON.parse(fs.readFileSync(prior)):[];
 const result=names.map((n,i)=>{
   const filename=path.join(__dirname,"..",i<8?"cars":"road","output",n+".glb");
   if(!fs.existsSync(filename)){
     if(!manifest[i])return null;
     const copy=manifest[i];
     for(const [url,len] of copy.blocks){
       const file=path.basename(url.split("?")[0]);
       const data=fs.readFileSync(path.join(folder,file));
       if(data.length!==len||put("masters/"+file,data)!==url)throw Error("Damaged master block "+file);
     }
     return copy;
   }
   const glb=fs.readFileSync(filename);
   const digest=hash(glb),blocks=[];
   const cache=path.join(dist,"masters",i+"-s0-"+digest.slice(0,10)+".bin");
   const piece=16*1024*1024;
   let wire;
   if(fs.existsSync(cache)){
     const parts=[];
     for(let j=0;j<8;j++){
       const f=cache.replace(i+"-s0-",i+"-s"+j+"-");
       if(!fs.existsSync(f))break;
       parts.push(fs.readFileSync(f));
     }
     try{const bytes=Buffer.concat(parts);if(hash(meshStreams(z.gunzipSync(bytes),true))===digest)wire=bytes;}catch{}
   }
   if(!wire)wire=z.gzipSync(meshStreams(Buffer.from(glb)),{level:5});
   if(!meshStreams(z.gunzipSync(wire),true).equals(glb))throw Error("Corrupt compressed GLB "+i);
   for(let k=0;k<wire.length;k+=piece){
      const block=wire.subarray(k,k+piece);
      blocks.push([put('masters/'+i+'-s'+(k/piece)+'-'+digest.slice(0,10)+'.bin',block),block.length]);
   }
   console.log("4K",n,glb.length,"->",wire.length);
   return {sha256:digest,bytes:glb.length,codec:1,blocks};
 });
 put('masters/catalogue.json',Buffer.from(JSON.stringify(result,null,1)+'\n'));
 return result;
}
module.exports=masters;
