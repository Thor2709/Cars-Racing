// Measure the impact of the lamp exception in build/levels.cjs. Read the
// actual distance file back and reject any changed electrical primitive.
// Run from apex with node tests/light-distance.cjs models dev/road05/finish5.
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const {ready,car,switched}=require("../build/levels.cjs");
const {MeshoptDecoder}=require("../build/node_modules/meshoptimizer");
const src=path.resolve(__dirname,"../road",process.argv[2]||"models");
const dst=path.resolve(process.argv[3]||"dev/road05/midfield");
fs.mkdirSync(dst,{recursive:true});
function inspect(data,id,strict,items){
 const signatures=new Map(items.map(o=>[o.mesh+"."+o.primitive,o]));
 const indices={};
 let count=0,removed=0,bytes=0;
 for(let p=0;p<data.length;){
  const head=Array.from({length:8},(_,i)=>data.readUInt32LE(p+i*4));p+=32;
  const [slot,m,n,l,len,size,full,vertices]=head;
  assert.equal(slot,id);assert(l===0||l===1);assert(p+size<=data.length);
  const key=m+"."+n;
  if(signatures.has(key)){
   assert(!strict,"An edited lamp got a reduced index at level "+(l+1)+" on car "+id);
   const array=new Uint32Array(len);
   MeshoptDecoder.decodeIndexBuffer(new Uint8Array(array.buffer),len,4,data.subarray(p,p+size));
   for(const k of array)assert(k<vertices);
   assert.equal(full,signatures.get(key).triangles[0]*3);
   assert.equal(len,signatures.get(key).triangles[l+1]*3);
   count++;removed+=(full-len)/3;bytes+=size+32;
   if(!indices[key])indices[key]={};
   indices[key][l+1]=Array.from(array);
  }
  p+=size;
 }
 if(!strict)fs.writeFileSync(dst+'/'+id+'/prior-indices.json',JSON.stringify(indices));
 return {changed:count,reducedTriangles:removed,bytes};
}
ready.then(()=>{
 const result=[];
 for(let id=8;id<=14;++id){
  const out=dst+'/'+id;
  fs.mkdirSync(out,{recursive:true});
  const raw=fs.readFileSync(path.join(src,id+".glb"));
  const doc=JSON.parse(raw.subarray(20,20+raw.readUInt32LE(12)));
  const expected=doc.meshes.flatMap(m=>m.primitives).filter(p=>switched(id,doc.materials[p.material]));
  assert(expected.length>0);
  const earlier=[],current=[];
  const before=car(id,src,false,earlier),after=car(id,src,true,current);
  assert.equal(earlier.length,expected.length);assert.equal(current.length,expected.length);
  const original=inspect(before,id,false,earlier),revised=inspect(after,id,true,current);
  assert.equal(before.length-after.length,original.bytes);
  assert(current.every(item=>new Set(item.triangles).size===1));
  const row={id,primitives:current.length,oldBytes:before.length,newBytes:after.length,saved:original.bytes,
    original,revised,before:earlier,after:current};
  result.push(row);
  fs.writeFileSync(out+'/distance.json',JSON.stringify(row,null,1)+'\n');
 }
 const sum=k=>result.reduce((n,r)=>n+r[k],0);
 const stats={primitives:sum("primitives"),before:sum("oldBytes"),after:sum("newBytes"),saved:sum("saved"),
    removedOverrides:result.reduce((n,r)=>n+r.original.changed,0)};
 fs.writeFileSync(dst+'/lamp-distance.json',JSON.stringify({stats,result},null,1)+'\n');
 console.log(stats);
}).catch(e=>{console.error(e);process.exitCode=1;});
