// Run the Khronos checker directly on the delivered glTF bytes.
const fs=require('node:fs'),path=require('node:path');
const validate=require(require.resolve('gltf-validator',{paths:[path.join(__dirname,'../build')]}));
(async()=>{
 let bad=0;
 for(const stage of (process.argv.length>2?process.argv.slice(2):['models','output'])){
  for(let i=8;i<15;i++){
   const uri=stage+'/'+i+'.glb',data=fs.readFileSync(path.join(__dirname,uri));
   const v=await validate.validateBytes(new Uint8Array(data),{uri,maxIssues:120});
   const {numErrors,numWarnings,messages}=v.issues;
   const d=JSON.parse(data.subarray(20,data.readUInt32LE(12)+20));
   const rec=d.nodes.find(n=>n.name==='Shell').extras?.rig;
   const image=d.bufferViews[d.images[0].bufferView];
   const offset=28+data.readUInt32LE(12)+image.byteOffset;
   const px=data.readUInt32BE(offset+16);
   if(!rec||rec.lamps.length<2||rec.stops.length!==2||px!==(stage==='models'?2048:4096))throw new Error(uri);
   bad+=numErrors;
   console.log(uri,px+'px',numErrors+' errors',numWarnings+' warnings',messages.filter(o=>o.severity<2).slice(0,2));
  }
 }
 if(bad)process.exitCode=1;
})().catch(err=>{console.error(err);process.exitCode=1})
