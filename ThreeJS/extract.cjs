// Recover the original editable masters from a complete checkpoint, offline.
// Run node ThreeJS/extract.cjs [optional output folder] from the ZIP root.
const fs=require('node:fs'),path=require('node:path'),z=require('node:zlib'),{createHash}=require('node:crypto');
const source=path.join(__dirname,"../Hosted/masters"),dst=path.resolve(process.argv[2]||"Masters");
const entries=JSON.parse(fs.readFileSync(path.join(source,"catalogue.json")));
const names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King'];
for(const car of require("./production.json")){
 if(!Number.isInteger(car.id)||car.id!==names.length)throw Error("Invalid road-car catalogue");
 const title=(car.make+" "+car.name).replace(/ ’(\d\d)$/,(_,v)=>" "+(Number(v)<50?"20":"19")+v);
 if(!/^[A-Za-z0-9][A-Za-z0-9. _-]{1,95}$/.test(title)||title.endsWith(".")||names.includes(title))throw Error("Invalid model filename");
 names.push(title);
}
if(entries.length!==names.length)throw Error("Incomplete model catalogue");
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
 const file=path.join(dst,names[id]+".glb");
 if(!fs.existsSync(file))fs.writeFileSync(file,glb,{flag:"wx"});
 else if(!fs.readFileSync(file).equals(glb))throw Error("Refusing to overwrite "+file);
 console.log("Verified",file,glb.length);
}
