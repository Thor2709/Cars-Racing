// Capture the actual three shell index lists, independent of the material
// batches in the renderer. Use the matching uncompressed GLB directory.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {MeshoptDecoder:decoder,MeshoptSimplifier:reduce}=require('../../build/node_modules/meshoptimizer');
const {car}=require('../../build/levels.cjs');
const [dir,out,...cars]=process.argv.slice(2);
async function capture(id){
 const glb=fs.readFileSync(path.join(dir,id+'.glb')),n=glb.readUInt32LE(12);
 const doc=JSON.parse(glb.subarray(20,20+n));
 const shell=doc.nodes.find(o=>o.name==='Shell');
 assert(shell&&!shell.translation?.some(v=>v!==0));
 const list=doc.meshes[shell.mesh].primitives;
 const primitive=list.findIndex(p=>doc.materials[p.material].name==='Pearl base and lacquer');
 assert(primitive>=0);
 function data(k,dim){
  const a=doc.accessors[k],v=doc.bufferViews[a.bufferView],T=({5123:Uint16Array,5125:Uint32Array,5126:Float32Array})[a.componentType];
  assert(!v.byteStride);
  return new T(glb.buffer,glb.byteOffset+28+n+v.byteOffset+(a.byteOffset||0),a.count*dim);
 }
 const s=list[primitive],p=data(s.attributes.POSITION,3),normal=data(s.attributes.NORMAL,3),uv=data(s.attributes.TEXCOORD_0,2);
 const full=Uint32Array.from(data(s.indices,1));
 const w=(key,a)=>fs.writeFileSync(path.join(out,id+'-'+key+'.bin'),a);
 w('pos',p);w('norm',normal);w('uv',uv);w('full',full);
 const counts=[full.length/3],index=[full];
 const packet=car(id,dir);
 for(let start=0;start<packet.length;){
  const [slot,m,j,l,num,length,source,nv]=Array.from({length:8},(_,i)=>packet.readUInt32LE(start+4*i));
  start+=32;
  if(m===shell.mesh&&j===primitive){
    assert.equal(slot,id);assert.equal(nv,p.length/3);assert.equal(source,full.length);
    const a=new Uint32Array(num);
    decoder.decodeIndexBuffer(new Uint8Array(a.buffer),num,4,packet.subarray(start,start+length));
    index[l+1]=a;
  }
  start+=length;
 }
 for(let i=1;i<=2;++i){
  index[i]??=index[i-1];
  w('old'+i,index[i]);counts.push(index[i].length/3);
 }
 // Attribute-preserving alternatives. Keep the relative cost of the
 // normals visible in the experiment independently of UV seam protection.
 const attr=new Float32Array(p.length/3*5);
 for(let j=0;j<p.length/3;++j){
  attr.set([normal[j*3],normal[j*3+1],normal[j*3+2],uv[j*2],uv[j*2+1]],j*5);
 }
 let sizes={};
 for(const [tag,wn,wt] of [['form',.012,.006],['shine',.048,.012],['uv',.037,.121]]){
   sizes[tag]=[];
   for(let i=1;i<=2;i++){
    const [a,e]=reduce.simplifyWithAttributes(full,p,3,attr,5,[wn,wn,wn,wt,wt],null,index[i].length,.12,['Prune']);
    w(tag+i,a);sizes[tag].push([a.length/3,e]);
   }
 }
 const log={id,mesh:shell.mesh,primitive,counts,vertices:p.length/3,sizes};
 fs.writeFileSync(path.join(out,id+'.json'),JSON.stringify(log,null,1)+'\n');
 console.log(log);
}
(async()=>{
 await Promise.all([require('../../build/levels.cjs').ready,decoder.ready,reduce.ready]);
 fs.mkdirSync(out,{recursive:true});
 for(const id of cars.map(Number))await capture(id);
})().catch(e=>{console.error(e);process.exitCode=1});
