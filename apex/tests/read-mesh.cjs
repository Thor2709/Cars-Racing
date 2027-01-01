// Losslessly decode a production glTF so the tyre envelope and body test
// consume the same quantised vertices as the browser.
'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict');
const {MeshoptDecoder:d}=require('meshoptimizer');
async function run(){
 await d.ready;
 const raw=fs.readFileSync(process.argv[2]),n=raw.readUInt32LE(12);
 const json=JSON.parse(raw.subarray(20,20+n)),payload=raw.subarray(n+28);
 const chunks=[];let offset=0;
 for(const v of json.bufferViews){
  const m=v.extensions?.EXT_meshopt_compression;
  let part;
  if(m){
   part=Buffer.alloc(m.count*m.byteStride);
   d.decodeGltfBuffer(part,m.count,m.byteStride,payload.subarray(m.byteOffset,m.byteOffset+m.byteLength),m.mode,m.filter||'NONE');
   delete v.extensions;
  }else part=payload.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength);
  assert.equal(part.length,v.byteLength);
  v.buffer=0;v.byteOffset=offset;
  const padding=Buffer.alloc(-part.length&3);
  chunks.push(part,padding);offset+=part.length+padding.length;
 }
 json.buffers=[{byteLength:offset}];
 json.extensionsUsed=json.extensionsUsed.filter(q=>q!=='EXT_meshopt_compression');
 delete json.extensionsRequired;
 let header=Buffer.from(raw.subarray(0,20)),bin=Buffer.from(raw.subarray(n+20,n+28));
 let data=Buffer.from(JSON.stringify(json));data=Buffer.concat([data,Buffer.alloc(-data.length&3,32)]);
 header.writeUInt32LE(data.length,12);header.writeUInt32LE(data.length+28+offset,8);bin.writeUInt32LE(offset,0);
 fs.writeFileSync(process.argv[3],Buffer.concat([header,data,bin,...chunks]));
}
run().catch(e=>{console.error(e);process.exitCode=1});
