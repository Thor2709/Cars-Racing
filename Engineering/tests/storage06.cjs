// Compare transfers of exactly the same input file. A smaller file only
// qualifies if the game decoder restores every byte in the supplied GLB.
const fs=require("node:fs"),path=require("node:path"),assert=require('node:assert/strict');
const {performance}=require('node:perf_hooks');
const app=path.resolve(__dirname,'..');
const engine=require('../build/compact.cjs'),codec=require('../build/decode.cjs');
const names=['Boost','DJ','Wingo','Snot Rod','Lightning McQueen','Sally','Doc Hudson','The King'];
const dir=path.join(app,'dev/transport06');
const production=require('../build/production.json');
const count=names.length+production.length;
const [label,mode,...requested]=process.argv.slice(2);
assert(/^[a-zA-Z0-9_\-]+$/.test(label));
const candidate=process.env.APEX_CANDIDATE==='1';
function location(i,master){
 if(!master)return path.join(process.env.APEX_PACKED||path.join(app,'build/packed'),i+'.glb');
 const group=i<8?'cars':'road';
 const name=(names[i]||i)+'.glb';
 const work=path.join(app,group,'revision06',i===14?'14-master.glb':name);
 if(candidate&&fs.existsSync(work))return work;
 return path.join(app,group,'output',name);
}
const decoder=codec.decoder(new WebAssembly.Module(fs.readFileSync(path.join(app,'build/transport.wasm'))));
function one(i,hd){
 const src=location(i,hd),input=fs.readFileSync(src);
 const t=performance.now();
 const wire=engine.encodeCar(input,hd,Number(process.env.APEX_STORAGE_PASS||3));
 const encoded=performance.now();
 const copy=Buffer.from(decoder.restore(wire,input.length));
 const read=performance.now()-encoded;
 assert(copy.equals(input),src);
 const sections=wire.readUInt32LE(12),bytes=wire.readUInt32LE(28);
 const row={i,hd,file:path.relative(app,src),input:engine.digest(input),raw:input.length,bytes:wire.length,
  geometry:bytes,media:wire.length-bytes-16-16*sections,blocks:sections,format:wire.readUInt32LE(8),
  digest:engine.digest(wire),encodeMs:Math.round(encoded-t),decodeMs:Math.round(read),workingSet:decoder.memory()};
 console.log(label,i,hd?'HD':'Race',row.raw,row.bytes,row.geometry,row.media,row.format,row.decodeMs+'ms');
 return row;
}
(async()=>{
 await Promise.all([engine.ready,codec.ready]);
 fs.mkdirSync(dir,{recursive:true});
 let rows=[];
 for(const i of (requested.length?requested.map(Number):Array.from({length:count},(_,i)=>i))){
  assert(i>=0&&i<count);
  for(const hd of (mode==='both'?[false,true]:[mode==='master'])){
   rows.push(one(i,hd));
   fs.writeFileSync(path.join(dir,label+'.json'),JSON.stringify(rows,null,1)+'\n');
  }
 }
})().catch(e=>{console.error(e);process.exitCode=1});
