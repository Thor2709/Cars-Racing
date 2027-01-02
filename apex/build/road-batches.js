// WebGL2 draw reduction for the rigid subassemblies of the road fleet.
// Never merge across an animation pivot. Keep each paint shader, texture,
// transparent lens, switched light, gauge and its original name independent.
import * as T from 'three';

export const casterLayer=2;
const plain=new Set([
 'Steel','Well','Gunmetal','Bead','Gloss','Rubber','Alloy','Bright','Tyre',
 'Disc','Shadow','Satin','Silvered','Suede','Leather','Light','Dash','Heater',
 'Gold','Reflector','Amber','Charcoal','Hide','Ink','Red calliper','Plate yellow',
 'Oxblood','Fog well','Ruby facets','Ruby','Flag','Oak','Wood','Cobalt','Russet',
 'Moulded letters','Anodized','Cognac','Carbon edge','Pinstripe'
]);
const identity=new T.Matrix4();
function rigid(item){
 const o=item.mesh;
 if(!o.isMesh||o.isSkinnedMesh||o.isInstancedMesh||!o.visible||
    o.morphTargetInfluences||o.children.length||Array.isArray(o.material)||
    o.geometry.groups.length||o.geometry.drawRange.count!==Infinity||
    !o.geometry.index||!o.geometry.attributes.position?.isBufferAttribute||
    o.layers.mask!==1||o.material.alphaTest||o.material.displacementMap)return false;
 o.updateMatrix();
 return o.matrix.equals(identity);
}

function plainFinish({mesh:o}){
 const m=o.material,attr=o.geometry.attributes;
 return plain.has(m.name)&&m.isMeshStandardMaterial&&m.side===T.DoubleSide&&
   !m.transparent&&m.opacity===1&&m.depthWrite&&m.depthTest&&!m.flatShading&&
   !m.emissive.getHex()&&!m.transmission&&!m.iridescence&&!m.sheen&&!m.anisotropy&&
   !Object.values(m).some(v=>v?.isTexture)&&
   (m.ior??1.5)===1.5&&(m.specularIntensity??1)===1&&
   attr.position.array instanceof Float32Array&&attr.normal?.array instanceof Float32Array&&
   m.vertexColors&&attr.color?.normalized&&attr.color.itemSize===4&&attr.color.array instanceof Uint8Array;
}

function finish(){
 const material=new T.MeshPhysicalMaterial({side:T.DoubleSide,vertexColors:true,clearcoat:1});
 material.name='Trim and wheel finishes';
 material.customProgramCacheKey=()=>'road-finishes-1';
 material.onBeforeCompile=shader=>{
   // These four coefficients are constant over a triangle. The color
   // varying carries the linear base colour times the baked vertex AO.
   const varying='varying vec4 trimResponse;\n';
   shader.vertexShader='attribute vec4 response;\n'+varying+shader.vertexShader.replace(
     '#include <begin_vertex>','#include <begin_vertex>\ntrimResponse=response;');
   const chunk=T.ShaderChunk.lights_physical_fragment.replace(
     'material.clearcoat = clearcoat;', 'material.clearcoat = trimResponse.z;'
   ).replace('material.clearcoatRoughness = clearcoatRoughness;','material.clearcoatRoughness = trimResponse.w;');
   shader.fragmentShader=varying+shader.fragmentShader
     .replace('#include <roughnessmap_fragment>','float roughnessFactor=trimResponse.x;')
     .replace('#include <metalnessmap_fragment>','float metalnessFactor=trimResponse.y;')
     .replace('#include <lights_physical_fragment>',chunk);
 };
 return material;
}

function join(parts,material){
 const count=parts.reduce((n,p)=>n+p.mesh.geometry.attributes.position.count,0);
 const p=new Float32Array(count*3),n=new Float32Array(count*3),color=new Float32Array(count*3);
 const response=new Uint16Array(count*4);
 const Index=count>65535?Uint32Array:Uint16Array;
 const levels=[0,1,2].map(l=>new Index(parts.reduce((n,p)=>n+p.levels[l].count,0)));
 let start=0;
 const offsets=[0,0,0];
 for(const {mesh,levels:indices} of parts){
   const a=mesh.geometry.attributes,m=mesh.material,ao=a.color.array;
   p.set(a.position.array,3*start);n.set(a.normal.array,3*start);
   const base=m.color,r=base.r/255,g=base.g/255,b=base.b/255;
   const rough=Math.round(65535*m.roughness),metal=Math.round(65535*m.metalness);
   const coat=Math.round(65535*(m.clearcoat||0)),coatRough=Math.round(65535*(m.clearcoatRoughness||0));
   for(let i=0,j=start;i<a.position.count;++i,++j){
     color[3*j]=r*ao[4*i];color[3*j+1]=g*ao[4*i+1];color[3*j+2]=b*ao[4*i+2];
     response[4*j]=rough;response[4*j+1]=metal;response[4*j+2]=coat;response[4*j+3]=coatRough;
   }
   for(let l=0;l<3;++l){
     const ar=indices[l].array,dest=levels[l],at=offsets[l];
     for(let j=0;j<ar.length;++j)dest[at+j]=start+ar[j];
     offsets[l]+=ar.length;
   }
   start+=a.position.count;
 }
 const g=new T.BufferGeometry();
 g.setAttribute('position',new T.BufferAttribute(p,3));
 g.setAttribute('normal',new T.BufferAttribute(n,3));
 g.setAttribute('color',new T.BufferAttribute(color,3));
 g.setAttribute('response',new T.BufferAttribute(response,4,true));
 const choices=levels.map(l=>new T.BufferAttribute(l,1));
 g.setIndex(choices[0]);
 const mesh=new T.Mesh(g,material);
 mesh.castShadow=mesh.receiveShadow=true;
 return {mesh,levels:choices};
}

// Depth never samples the road car trim. Draw one position-only index
// buffer per pivot, reusing vertices within that pivot. Layer 2 is only
// visible to the sun's shadow camera. A 50 m box at 2048 gives a 24 mm texel.
function caster(parts,material){
 const count=parts.reduce((n,p)=>n+p.levels[2].count,0);
 const indices=new Uint32Array(count);
 const positions=new Float32Array(count*3);
 let k=0,h=0;
 for(const {mesh,levels} of parts){
   const a=mesh.geometry.attributes.position,ids=levels[2].array;
   const map=new Uint32Array(a.count);
   for(let j=0;j<ids.length;++j){
     const ix=ids[j];
     if(map[ix]===0){
       positions[3*h]=a.getX(ix);positions[3*h+1]=a.getY(ix);positions[3*h+2]=a.getZ(ix);
       map[ix]=++h;
     }
     indices[k++]=map[ix]-1;
   }
   mesh.castShadow=false;
 }
 const g=new T.BufferGeometry();
 g.setAttribute('position',new T.BufferAttribute(positions.slice(0,h*3),3));
 g.setIndex(new T.BufferAttribute(h<=65535?new Uint16Array(indices):indices,1));
 const mesh=new T.Mesh(g,material);
 mesh.layers.set(casterLayer);
 mesh.name='Vehicle shadow';
 mesh.castShadow=true;
 return mesh;
}

// The loader passes only verified race GLBs here. Local inspection masters
// and any unrecognised geometry continue to take the original path.
export function roadBatches(items){
 const material=finish();
 const depth=new T.MeshBasicMaterial({side:T.DoubleSide});
 depth.name='Vehicle shadow';
 const fixed=new Map(),result=[];
 for(const it of items){
   if(!rigid(it)){result.push(it);continue}
   const node=it.mesh.parent;
   if(!fixed.has(node))fixed.set(node,[]);
   fixed.get(node).push(it);
 }
 for(const [parent,group] of fixed){
   const opaque=group.filter(plainFinish);
   let visible=group;
   if(opaque.length>1){
     const combined=join(opaque,material);
     for(const {mesh} of opaque)parent.remove(mesh);
     parent.add(combined.mesh);
     visible=group.filter(item=>!opaque.includes(item)).concat(combined);
   }
   // In the cockpit the window objects switch visibility. Leave their
   // shadow state coupled to the original glass meshes.
   const solid=visible.filter(({mesh:o})=>o.castShadow&&o.material.side===T.DoubleSide&&
     !o.material.transparent&&o.material.visible&&o.material.shadowSide==null);
   if(solid.length>1||solid.some(p=>p.levels[0].count>p.levels[2].count))
     parent.add(caster(solid,depth));
   result.push(...visible);
 }
 return result;
}
