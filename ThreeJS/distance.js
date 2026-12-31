
// Keep the exact same texture, UVs, normal vectors, expressions and wheel pivots
// when drawing cars further down the track. Only the element list changes.
import * as T from "three";
import {MeshoptDecoder} from "meshoptimizer";
import buffers from "./packed/distance.bin";
import production from './production.json';
const batches=Array.from({length:8+production.length},()=>new Map());
let pending;
export function prepareLevels(){
 if(!pending)pending=MeshoptDecoder.ready.then(()=>{
   const d=new DataView(buffers.buffer,buffers.byteOffset,buffers.byteLength);
   let k=0;
   const word=()=>{const v=d.getUint32(k,true);k+=4;return v;};
   while(k<buffers.length){
     const list=batches[word()],mesh=word(),primitive=word(),level=word();
     const count=word(),n=word(),full=word(),vertices=word();
     let code=mesh*256+primitive,entry=list.get(code);
     if(!entry){entry={full,vertices};list.set(code,entry);}
     const t=vertices<=65535?new Uint16Array(count):new Uint32Array(count);
     MeshoptDecoder.decodeIndexBuffer(new Uint8Array(t.buffer),count,t.BYTES_PER_ELEMENT,buffers.subarray(k,k+n));
     k+=n;
     entry[level+1]=new T.BufferAttribute(t,1);
   }
 });
 return pending;
}
export function reducedFleet(root,id,parser){
 const list=batches[id],all=[];
 root.traverse(o=>{
   if(!o.isMesh)return;
   const item=parser.associations.get(o);
   if(!item)return;
   const row=list.get(item.meshes*256+item.primitives);
   const g=o.geometry;
   if(!row||g.index?.count!==row.full||g.getAttribute('position').count!==row.vertices)return;
   all.push([g,g.index,row[1]||g.index,row[2]||row[1]||g.index]);
 });
 let last=0;
 function switchTo(j){
   if(j===last)return;
   for(const entry of all)entry[0].setIndex(entry[j+1]);
   last=j;
 }
 return switchTo;
}

