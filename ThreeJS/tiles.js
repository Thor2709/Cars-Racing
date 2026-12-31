import * as T from "three";
import { MeshoptDecoder } from "meshoptimizer";
const loader=new T.TextureLoader();
export async function texture(url,repeat=true,anisotropy=4,srgb=false,flip=false){
 const t=await loader.loadAsync(url);
 t.flipY=flip;
 if(repeat)t.wrapS=t.wrapT=T.RepeatWrapping;
 t.anisotropy=anisotropy;
 if(srgb)t.colorSpace=T.SRGBColorSpace;
 return t;
}
export function add(scene,g,m,cast=false,receive=true,name=""){
 const mesh=new T.Mesh(g,m);
 mesh.name=name;
 mesh.castShadow=cast;
 mesh.receiveShadow=receive;
 mesh.matrixAutoUpdate=false;
 g.computeBoundingSphere();
 scene.add(mesh);
 return mesh;
}
export async function tiles(buffer,stride,process){
 await MeshoptDecoder.ready;
 const view=new DataView(buffer.buffer,buffer.byteOffset,buffer.byteLength);
 let offset=0,id=0;
 while(offset<buffer.length){
   const get=()=>{const x=view.getInt32(offset,true);offset+=4;return x;};
   const sx=get(),sz=get(),n=get(),k=get(),nv=get(),ni=get();
   const vertices=new Uint8Array(n*stride),indices=new Uint16Array(k);
   MeshoptDecoder.decodeGltfBuffer(vertices,n,stride,buffer.subarray(offset,offset+nv),"ATTRIBUTES");
   offset+=nv;
   MeshoptDecoder.decodeGltfBuffer(new Uint8Array(indices.buffer),k,2,buffer.subarray(offset,offset+ni),"TRIANGLES");
   offset+=ni;
   const ints=new Uint16Array(vertices.buffer),norms=new Int8Array(vertices.buffer);
   const g=new T.BufferGeometry(),xyz=new Float32Array(n*3),normal=new Int8Array(n*3);
   for(let j=0;j<n;j++){
     let v=j*stride,u=v>>1;
     xyz[j*3]=ints[u]*.004+sx;
     xyz[j*3+1]=ints[u+1]*.0005;
     xyz[j*3+2]=ints[u+2]*.004+sz;
     normal[j*3]=norms[v+6];normal[j*3+1]=norms[v+7];normal[j*3+2]=norms[v+8];
   }
   g.setAttribute('position',new T.BufferAttribute(xyz,3));
   g.setAttribute('normal',new T.BufferAttribute(normal,3,true));
   g.setIndex(new T.BufferAttribute(indices,1));
   process(g,n,vertices,id++,sx,sz);
 }
}

