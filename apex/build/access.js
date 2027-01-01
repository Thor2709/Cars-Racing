// Static daylight on the pit complex, terraces, crowd and event fixtures.
// A packed four-byte attribute per sample. No texture fetch during a frame.
import * as T from "three";
export function channels(blocks,fans){
 return [...blocks.pieces.map(({mesh})=>mesh),...fans.rows];
}
export function descriptor(mesh){
 const g=mesh.geometry;
 return [mesh.name,g.isInstancedBufferGeometry?g.instanceCount:g.attributes.position.count];
}
export async function attachExposure(data,blocks,fans){
 const all=channels(blocks,fans);
 const buffer=await new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
 const raw=new Uint8Array(buffer);
 const size=new DataView(buffer).getUint32(0,true);
 const expected=JSON.parse(new TextDecoder().decode(raw.subarray(4,size+4)));
 if(JSON.stringify(expected)!==JSON.stringify(all.map(descriptor)))throw Error("Sky access needs rebuilding for these structures");
 let pos=size+4;
 for(const mesh of all){
   const g=mesh.geometry,count=descriptor(mesh)[1];
   const Attribute=g.isInstancedBufferGeometry?T.InstancedBufferAttribute:T.BufferAttribute;
   g.setAttribute("skyReach",new Attribute(raw.subarray(pos,pos+4*count),4,true));
   pos+=4*count;
 }
 if(pos!==raw.length)throw Error("Incomplete sky access");
}
