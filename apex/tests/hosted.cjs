// Check every transported byte against the development build. Never fetch
// external URLs. Catch partial gzip streams, stale blocks and missing assets.
const path=require("node:path"),fs=require("node:fs"),z=require("node:zlib");
const crypto=require("node:crypto"),assert=require("node:assert/strict");
const root=path.resolve(__dirname,'..'),site=path.resolve(process.argv[2]);
const hash=data=>crypto.createHash('sha256').update(data).digest('hex');
const load=file=>fs.readFileSync(path.join(site,file));
const {meshStreams}=require("../build/streams.cjs");
const std=new Set(),used=new Set(),walk=dir=>fs.readdirSync(dir,{withFileTypes:true}).flatMap(x=>x.isDirectory()?walk(path.join(dir,x.name)):[path.join(dir,x.name)]);
const names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King'];
const index=load("index.html").toString(),script=load("launch.js").toString(),app=load("game.js").toString();
const source=index+script+app;
assert(!script.includes("await codec.ready"),"Build code escaped into browser startup");
const transport=fs.existsSync(path.join(site,"transport.wasm.gz.bin"))?require("../build/decode.cjs").decoder(new WebAssembly.Module(z.gunzipSync(load("transport.wasm.gz.bin")))):null;
(async()=>{
await require("../build/decode.cjs").ready;
let total=0,full=0,base=0,original=0;
const map=JSON.parse(load("masters/catalogue.json"));
const roster=8+require('../build/production.json').length;
assert.equal(map.length,roster);
for(let [id,q] of map.entries()){
 const blocks=q.blocks.map(([ref,len])=>{
   const p=ref.split('?')[0],f=load(p);
   assert.equal(len,f.length);
   assert.equal(ref,p+'?v='+hash(f).slice(0,14));
   assert(source.includes(ref));used.add(path.join(site,p));full+=len;
   return f;
 });
 const bytes=q.codec===2?Buffer.from(transport.restore(Buffer.concat(blocks),q.bytes)):z.gunzipSync(Buffer.concat(blocks),{maxOutputLength:q.bytes});
 if(q.codec===1)meshStreams(bytes,true);
 const src=path.resolve(root,id<8?'cars':'road','output',(names[id]||id)+'.glb');
 assert.equal(bytes.length,q.bytes);assert.equal(hash(bytes),q.sha256);
 assert(bytes.equals(fs.readFileSync(src)),src);original+=q.bytes;
}
for(let f of walk(site)){
 const rel=path.relative(site,f);
 const size=fs.statSync(f).size;total+=size;
 assert(size<=24900000,rel);
 if(rel.startsWith('masters/')){
    assert(used.has(f)||rel==='masters/catalogue.json','Unused '+rel);
 }else if(rel.startsWith('assets/')){
    const work=rel.slice(7).replace(/(?:\.gz\.bin|\.ar)$/,'');
    const b=fs.readFileSync(path.join(process.env.APEX_BUILD||path.join(root,"build"),work));
    const d=load(rel),decoded=rel.endsWith('.ar')?Buffer.from(transport.restore(d,b.length)):rel.endsWith('.gz.bin')?z.gunzipSync(d):d;
    assert(decoded.equals(b),'Mismatch for '+rel);
    assert(source.includes('./'+rel+'?v='+hash(d).slice(0,14)),'Unreferenced '+rel);
    if(work.endsWith('.glb'))std.add(work);
    base+=size;
 }
}
assert.equal(std.size,roster);
assert(total<255*1024**2);
console.log("HOSTED_OK",JSON.stringify({bytes:total,standards:std.size,masters:map.length,assetBytes:base,masterTransferBytes:full,masterUncompressedBytes:original}));
})().catch(e=>{console.error(e);process.exitCode=1});
