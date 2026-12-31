// Recover the original editable masters from a complete checkpoint, offline.
// Run node ThreeJS/extract.cjs [optional output folder] from the ZIP root.
const fs=require('node:fs'),path=require('node:path'),z=require('node:zlib'),{createHash}=require('node:crypto');
const source=path.join(__dirname,"../Hosted/masters"),dst=path.resolve(process.argv[2]||"Masters");
const entries=JSON.parse(fs.readFileSync(path.join(source,"catalogue.json")));
const names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King'];
fs.mkdirSync(dst,{recursive:true});
let api;
for(const [id,e] of entries.entries()){
 if(!e)throw Error("Missing model "+id);
 const blocks=e.blocks.map(([url,len])=>{
   const data=fs.readFileSync(path.join(source,path.basename(url.split('?')[0])));
   if(data.length!==len)throw Error("Incomplete block "+url);
   return data;
 });
 let glb;
 if(e.codec===2){
    api??=require("./decode.cjs").decoder(new WebAssembly.Module(fs.readFileSync(path.join(__dirname,"transport.wasm"))));
    glb=Buffer.from(api.restore(Buffer.concat(blocks),e.bytes));
 }else glb=z.gunzipSync(Buffer.concat(blocks),{maxOutputLength:e.bytes});
 if(e.codec===1)require("./streams.cjs").meshStreams(glb,true);
 if(glb.length!==e.bytes||createHash("sha256").update(glb).digest('hex')!==e.sha256)throw Error("Corrupt model "+id);
 const file=path.join(dst,(names[id]||id)+".glb");
 if(!fs.existsSync(file))fs.writeFileSync(file,glb,{flag:"wx"});
 else if(!fs.readFileSync(file).equals(glb))throw Error("Refusing to overwrite "+file);
 console.log("Verified",file,glb.length);
}
