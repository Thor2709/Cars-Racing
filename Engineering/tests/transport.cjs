// Measure validation and peak WASM memory of each car on one decoder.
const fs=require("node:fs"),p=require("node:path"),assert=require("node:assert/strict");
const {decoder}=require("../build/decode.cjs");
const {digest,cacheUnit}=require("../build/compact.cjs");
process.chdir(p.join(__dirname,".."));
const native=new WebAssembly.Module(fs.readFileSync("build/transport.wasm"));
assert.deepEqual(WebAssembly.Module.imports(native),[]);
const api=decoder(native);
const rows=JSON.parse(fs.readFileSync(process.argv[2]||"dev/size2/result2.json"));
const tag=process.env.PASS||2,summary=[];
(async()=>{
await require("../build/decode.cjs").ready;
for(let [i,x]of rows.entries()){
 if(process.argv[3]&&i!==+process.argv[3])continue;
 const key=x.input+"-"+(x.hi?"hd":"std")+"-"+(x.hi?2:tag)+".ar";
 const wire=fs.readFileSync(cacheUnit(key));
 assert.equal(digest(wire),x.sha256);
 const t=Date.now();
 const got=api.restore(wire,x.raw);
 const elapsed=Date.now()-t;
 assert.equal(digest(got),x.input);
 assert(Buffer.from(got).equals(fs.readFileSync(x.n)));
 console.log(x.n,"decoded",x.encoded,"->",x.raw,elapsed,"ms",api.memory()/1048576,"MiB");
 assert.throws(()=>api.restore(wire,x.raw-1));
 assert.throws(()=>api.restore(wire.subarray(0,32),x.raw));
 summary.push({...x,elapsed,memory:api.memory()});
}
if(process.env.METRICS)fs.writeFileSync(process.env.METRICS,JSON.stringify(summary,null,1)+"\n");
})().catch(e=>{console.error(e);process.exitCode=1});
