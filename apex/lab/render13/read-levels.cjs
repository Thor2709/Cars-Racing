// Decode the game distance stream for exact comparisons against the same
// GLB at close range. Each output is the triangle list of one primitive.
const fs=require('node:fs'), path=require('node:path'), assert=require('node:assert/strict');
const {MeshoptDecoder: decoder}=require('../../build/node_modules/meshoptimizer');
const [dir,out,...selection]=process.argv.slice(2);
const root=path.resolve(dir);
const data=fs.readFileSync(path.join(root,'packed','distance.bin'));
async function inspect(){
 await decoder.ready;
 const records=[], docs=new Map();
 for(let offset=0;offset<data.length;){
  assert(offset+32<=data.length);
  const [id,m,p,k,n,bytes,full,vertices]=Array.from({length:8},(_,i)=>data.readUInt32LE(offset+i*4));
  offset+=32;
  const src=data.subarray(offset,offset+bytes);
  assert.equal(src.length,bytes);
  offset+=bytes;
  if(selection.length&&!selection.includes(String(id)))continue;
  if(!docs.has(id)){
   const glb=fs.readFileSync(path.join(root,'models',id+'.glb'));
   docs.set(id,JSON.parse(glb.subarray(20,20+glb.readUInt32LE(12))));
  }
  const doc=docs.get(id),part=doc.meshes[m].primitives[p];
  assert.equal(doc.accessors[part.indices].count,full);
  assert.equal(doc.accessors[part.attributes.POSITION].count,vertices);
  const faces=new Uint32Array(n);
  decoder.decodeIndexBuffer(new Uint8Array(faces.buffer),n,4,src);
  assert(n>0&&n%3===0&&faces.every(v=>v<vertices));
  const material=doc.materials[part.material].name;
  const folder=path.join(out,String(id));
  fs.mkdirSync(folder,{recursive:true});
  fs.writeFileSync(path.join(folder,[m,p,k+1].join('-')+'.bin'),Buffer.from(faces.buffer));
  records.push({id,m,p,material,level:k+1,count:n});
 }
 fs.writeFileSync(path.join(out,'list.json'),JSON.stringify(records));
 console.log(records.length,'verified distance buffers');
}
inspect().catch(e=>{console.error(e);process.exitCode=1;});
