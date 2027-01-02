// Offline authoring stage. This extends the owner's earlier local polygon
// study. The buffers from the master and the result always stay separate.
// node lab/render13/fleet.mjs build/models /tmp/race/models
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import { performance } from 'node:perf_hooks';
import {MeshoptSimplifier as reducer} from 'meshoptimizer';
import { fileURLToPath } from 'node:url';
import {strict as assert} from 'node:assert';
const limit=Number(process.env.GOAL||.44);
const [input,output,...selected]=process.argv.slice(2);
const sizes={SCALAR:1,VEC2:2,VEC3:3,VEC4:4};
const types={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array};
function fingerprint(b){return createHash('sha256').update(b).digest('hex')}
export function load(file){
 const b=fs.readFileSync(file),jsonLen=b.readUInt32LE(12),d=JSON.parse(b.subarray(20,20+jsonLen));
 const body=b.subarray(28+jsonLen);
 const raw=idx=>{const v=d.bufferViews[idx];if(v.buffer!==0||v.byteStride)throw Error('Unsupported format');return body.subarray(v.byteOffset??0,(v.byteOffset??0)+v.byteLength)};
 const attr=idx=>{
   const a=d.accessors[idx],t=types[a.componentType],stride=sizes[a.type];
   if(!t||!stride||a.sparse||a.byteOffset)throw Error('Unsupported accessor');
   if(a.bufferView===undefined)return new t(a.count*stride);
   const v=raw(a.bufferView);
   return new t(v.buffer,v.byteOffset,a.count*stride);
 };
 return {b,d,attr,raw};
}
function writeGLB(dst,doc,chunks,n){
 const text=Buffer.from(JSON.stringify(doc));
 const j=Buffer.concat([text,Buffer.alloc((-text.length)&3,32)]);
 const h=Buffer.alloc(20);h.write('glTF');h.writeUInt32LE(2,4);
 h.writeUInt32LE(28+j.length+n,8);h.writeUInt32LE(j.length,12);h.write('JSON',16);
 const bin=Buffer.alloc(8);bin.writeUInt32LE(n);bin.write('BIN\x00',4);
 fs.writeFileSync(dst,Buffer.concat([h,j,bin,...chunks]));
}
function extent(a,step){
 const min=Array(step).fill(Infinity),max=Array(step).fill(-Infinity),extrema=new Set();
 for(let k=0;k<step;k++){
  let low=k,high=k;
  for(let i=k;i<a.length;i+=step){if(a[i]<a[low])low=i;if(a[i]>a[high])high=i;}
  min[k]=a[low];max[k]=a[high];extrema.add(Math.floor(low/step));extrema.add(Math.floor(high/step));
 }
 return {min,max,extrema};
}
function reduce(file,dst,id){
 const t0=performance.now();
 const {b,d,attr,raw}=load(file);
 if(d.asset.extras?.inspectionOnly)throw Error('A baked export is required');
 const o=structuredClone(d);
 delete o.buffers; o.bufferViews=[];o.accessors=[];
 for(const key of ['windowJoints','roofRailJoin','panelJoints','quarterPatches','openings','wingVents']){
  if(o.asset.extras)delete o.asset.extras[key]; // Authoring-vertex offsets describe the source only.
 }
 const pieces=[];let n=0;
 function addView(meta,b){
  const pad=Buffer.alloc((-b.length)&3);
  const dest=o.bufferViews.push({...meta,buffer:0,byteOffset:n,byteLength:b.length})-1;
  pieces.push(b,pad);n+=b.length+pad.length;
  return dest;
 }
 function addAccessor(old,a,step){
  const {name,type,normalized,min,max}=old,size=a.BYTES_PER_ELEMENT;
  const bound=min||max?extent(a,step):{};
  return o.accessors.push({name,type,normalized,componentType:Number(Object.keys(types).find(k=>types[k]===a.constructor)),count:a.length/step,
   min:min?bound.min:undefined,max:max?bound.max:undefined,bufferView:addView({},Buffer.from(a.buffer,a.byteOffset,a.byteLength))})-1;
 }
 for(const image of o.images||[]){
  if(image.bufferView===undefined)continue;
  image.bufferView=addView({},raw(image.bufferView));
 }
 let before=0,after=0,protectedTriangles=0,maxError=0;
 const parts=[];
 for (const [m,mesh] of d.meshes.entries()){
  const label=d.nodes.find(n=>n.mesh===m)?.name||'unattached';
  for(const [k,p] of mesh.primitives.entries()){
   const q=o.meshes[m].primitives[k],material=d.materials[p.material];
   if(p.mode!==undefined&&p.mode!==4)throw Error('Unexpected non-triangle primitive');
   const original=Uint32Array.from(attr(p.indices));
   const pos=attr(p.attributes.POSITION),norm=attr(p.attributes.NORMAL),uv=attr(p.attributes.TEXCOORD_0);
   const color=p.attributes.COLOR_0!==undefined?attr(p.attributes.COLOR_0):null;
   const cs=color?color.length/(pos.length/3):0;
   const colorScale=color instanceof Uint8Array?1/255:color instanceof Uint16Array?1/65535:1;
   const inlays=(o.asset?.extras?.inlays||[]).filter(x=>x.part===label && x.material===material.name);
   for(const {first,count} of inlays)assert(first>=0&&count>0&&first+count<=pos.length/3,'Invalid inlay');
   let ix=original;
   let error=0;
   // Keep the complete footprint of every switched cell and animated surface.
   const moves=(id>=8&&material.emissiveFactor!=null)||p.targets?.length||/^Pod|^SpeedHand$|^TachHand$|^Steering$/.test(label);
   const optics=/glass|visor|privacy|lens|clear|headlamp|daylight|amber|reverse|filament|art|gauges/i.test(material.name||'');
   // DB5 plate and its glossy backing sit less than a millimetre apart.
   // Decimating them independently lets the backing pierce the plate.
   const layered=id===10&&['Gloss','Art'].includes(material.name);
   const micro=original.length<180;
   if(!moves&&!micro&&!layered){
    const locks=new Uint8Array(pos.length/3);
    for(const v of extent(pos,3).extrema)locks[v]=1;
    for(const {first,count} of inlays)locks.fill(1,first,first+count);
    const attrs=new Float32Array(locks.length*(5+cs));
    for(let v=0;v<locks.length;v++){
     const a=v*(5+cs);
     attrs[a]=norm[v*3];attrs[a+1]=norm[v*3+1];attrs[a+2]=norm[v*3+2];
     attrs[a+3]=uv[v*2];attrs[a+4]=uv[v*2+1];
     for(let j=0;j<cs;j++)attrs[a+5+j]=color[v*cs+j]*colorScale;
    }
    const target=Math.max(6,Math.floor(original.length/3*(optics?Math.max(limit,.62):limit))*3);
    const errorMax=optics?.0025:.006;
    const flags=['PreserveFolds'];
    [ix,error]=reducer.simplifyWithAttributes(original,pos,3,attrs,5+cs,[.36,.36,.36,.32,.32,...Array(cs).fill(.06)],locks,target,errorMax,flags);
    if(!ix.length||ix.length>original.length*.985){ix=original;error=0;}
   }else protectedTriangles+=original.length/3;
   before+=original.length/3;after+=ix.length/3;maxError=Math.max(error,maxError);
   const remap=new Int32Array(pos.length/3).fill(-1);
   const inv=[];
   const compact=ix.length!==original.length;
   let mapped=ix;
   if(compact){
    if(inlays.length||process.env.ORDER!=='first'){
     for(const v of ix)remap[v]=0;
     for(const {first,count} of inlays)remap.fill(0,first,first+count);
     for(let v=0;v<remap.length;v++)if(remap[v]===0){remap[v]=inv.length;inv.push(v);}
     for(const token of inlays){
      const a=token.first;
      token.first=remap[a];
      assert.equal(remap[a+token.count-1]-token.first+1,token.count);
     }
     mapped=Uint32Array.from(ix,v=>remap[v]);
    }else{
     mapped=Uint32Array.from(ix,v=>{
      if(remap[v]===-1){remap[v]=inv.length;inv.push(v);}
      return remap[v];
     });
    }
   }
   const Index=(compact?inv.length:pos.length/3)<65536?Uint16Array:Uint32Array;
   q.indices=addAccessor(d.accessors[p.indices],Index.from(mapped),1);
   function copyAttribute(j){
    const a=d.accessors[j],stride=sizes[a.type];
    if(a.sparse){
     if(compact)throw Error('Unexpected sparse compacted attribute');
     const clone=structuredClone(a);
     for(const sub of [clone,clone.sparse.indices,clone.sparse.values]){
      if(sub.bufferView!==undefined)sub.bufferView=addView({},raw(sub.bufferView));
     }
     return o.accessors.push(clone)-1;
    }
    const v=attr(j);
    if(a.bufferView===undefined)return o.accessors.push({...a,count:compact?inv.length:a.count})-1;
    if(!compact)return addAccessor(a,v,stride);
    const out=new v.constructor(inv.length*stride);
    for(let row=0;row<inv.length;row++){
     const start=inv[row]*stride;
     for(let s=0;s<stride;s++)out[row*stride+s]=v[start+s];
    }
    return addAccessor(a,out,stride);
   }
   q.attributes=Object.fromEntries(Object.entries(p.attributes).map(([tag,i])=>[tag,copyAttribute(i)]));
   if(p.targets)q.targets=p.targets.map(t=>Object.fromEntries(Object.entries(t).map(([tag,i])=>[tag,copyAttribute(i)])));
   parts.push({node:label,material:material.name,before:original.length/3,after:ix.length/3,error});
  }
 }
 if(d.animations?.length||d.skins?.length||d.extensionsRequired?.includes('EXT_meshopt_compression'))throw Error('Unexpected asset data requiring special handling');
 o.buffers=[{byteLength:n}];
 writeGLB(dst,o,pieces,n);
 const a=load(dst);
 if(JSON.stringify(a.d.nodes)!==JSON.stringify(d.nodes)||JSON.stringify(a.d.materials)!==JSON.stringify(d.materials))throw Error('Transforms or materials changed');
 for(const [i,img] of (d.images||[]).entries())
  if(img.bufferView!==undefined&&!raw(img.bufferView).equals(a.raw(a.d.images[i].bufferView)))throw Error('Texture data changed');
 for (const [m,mesh] of d.meshes.entries())for (const [k,p] of mesh.primitives.entries()){
  const q=a.d.meshes[m].primitives[k];
  const s=d.accessors[p.attributes.POSITION],v=a.d.accessors[q.attributes.POSITION];
  assert.deepEqual(s.min,v.min,'Changed minimum bounds');
  assert.deepEqual(s.max,v.max,'Changed maximum bounds');
  const face=a.attr(q.indices);
  assert(face.length>0&&face.length%3===0);
  for(const index of face)assert(index<v.count,'Index out of bounds');
  if(p.targets?.length||(id>=8&&d.materials[p.material].emissiveFactor)){
    assert.deepEqual(Uint32Array.from(face),Uint32Array.from(attr(p.indices)));
    for(const tag of Object.keys(p.attributes))assert.deepEqual(attr(p.attributes[tag]),a.attr(q.attributes[tag]));
  }
  for (const [i,target] of (p.targets||[]).entries())for(const key of Object.keys(target)){
   const v=d.accessors[target[key]],z=a.d.accessors[q.targets[i][key]];
   const read=(x,get)=>[x.bufferView,x.sparse?.indices.bufferView,x.sparse?.values.bufferView].map(i=>i===undefined?null:fingerprint(get(i)));
   if(v.count!==z.count||JSON.stringify(read(v,raw))!==JSON.stringify(read(z,a.raw)))throw Error('Morph stream changed');
  }
 }
 return {id,name:d.scenes[0].name,before,after,protectedTriangles,maxError,rawBefore:b.length,rawAfter:a.b.length,ms:Math.round(performance.now()-t0),source:fingerprint(b),result:fingerprint(a.b),parts};
}
if(process.argv[1]&&fileURLToPath(import.meta.url)===path.resolve(process.argv[1])){
 if(!input||!output||!(limit>0&&limit<1))throw Error('Expected input folder and separate output folder');
 fs.mkdirSync(output,{recursive:true});
 if(fs.realpathSync(input)===fs.realpathSync(output))throw Error('Never overwrite the masters');
 await reducer.ready;
 const ids=selected.length?selected.map(Number):Array.from({length:17},(_,id)=>id);
 const report=ids.map(id=>{
  assert(Number.isInteger(id)&&id>=0&&id<=16);
  const result=reduce(path.join(input,id+'.glb'),path.join(output,id+'.glb'),id);
  console.log(id,result.name,result.before,result.after,result.ms+' ms');
  return result;
 });
 fs.writeFileSync(path.join(output,'statistics.json'),JSON.stringify(report,null,1));
}
