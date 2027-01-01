// Restructure the already-packed race model without changing the GLB. Each
// fixed-point component uses its exact, previously published unit. A sentinel
// preserves the sign of negative floating-point zero. No extra quantisation.
const {gridResiduals}=require('./normals.cjs');
function layout(src,all){
 const header=new DataView(src.buffer,src.byteOffset,src.byteLength);
 const n=header.getUint32(12,true);
 const gltf=JSON.parse(new TextDecoder().decode(src.subarray(20,n+20)));
 const seen=new Set(),views=[];
 for(const mesh of gltf.meshes)for(const prim of mesh.primitives){
   for(const [sem,i] of Object.entries({...prim.attributes,index:prim.indices})){
     if(i==null)continue;
     const a=gltf.accessors[i],view=a.bufferView;
     if(view===undefined||seen.has(view))continue;
     const v=gltf.bufferViews[view],e=v.extensions?.EXT_meshopt_compression;
     if(!e||!e.byteLength||e.filter&&e.filter!=="NONE")continue;
     seen.add(view);
     let factor=0;
     if(a.componentType===5126){
       factor=sem==="NORMAL"?16384:sem==="POSITION"?32768:131072;
     }else if(!all||a.componentType!==5121&&a.componentType!==5123&&a.componentType!==5125)continue;
     const step=({5121:1,5123:2,5125:4,5126:4})[a.componentType];
     if(e.count*e.byteStride!==v.byteLength||e.byteStride%step)throw Error("Unexpected stride");
     views.push({factor,step,source:n+28+e.byteOffset,bytes:e.byteLength,count:e.count,stride:e.byteStride,mode:e.mode,sem});
   }
 }
 return views.sort((a,b)=>a.sem<b.sem?-1:a.sem>b.sem?1:0);
}
function components(plain,delta,v,reverse=false,predict=false){
 const {count,step,stride,factor}=v;
 let arrays=step===4?(factor?Float32Array:Uint32Array):step===2?Uint16Array:Uint8Array;
 const elements=new arrays(plain.buffer,plain.byteOffset,plain.byteLength/step),m=stride/step;
 const plane=predict&&v.sem==="NORMAL"&&factor&&m===3;
 if(plane&&!reverse)gridResiduals(elements,factor,m,false);
 if(step===1){
   for(let c=0;c<m;c++){
     for(let i=0;i<count;i++){
       if(reverse)elements[i*m+c]=delta[c*count+i];else delta[c*count+i]=elements[i*m+c];
     }
   }
   return;
 }
 for(let c=0;c<m;c++){
   let acc=0;
   for(let index=c,p=c*count*step,i=0;i<count;i++,index+=m,p++){
     if(!reverse){
       const f=elements[index];
       const x=Object.is(f,-0)?-2147483648:factor?f*factor:f;
       if(factor&&(!Number.isInteger(x)||x!==(x|0)))throw Error("Non-grid attribute");
       const d=step===4?(x-acc)|0:((x-acc)<<16)>>16;
       const code=(d<<1)^(d>>31);
       delta[p]=code;delta[p+count]=code>>>8;
       if(step===4){delta[p+2*count]=code>>>16;delta[p+3*count]=code>>>24}
       acc=x;
     }else{
       let code=delta[p]|(delta[p+count]<<8);
       if(step===4)code|=(delta[p+2*count]<<16)|(delta[p+3*count]<<24);
       acc=(acc+((code>>>1)^-(code&1)))|0;
       elements[index]=factor?acc===-2147483648?-0:acc/factor:acc;
     }
   }
 }
 if(plane&&reverse)gridResiduals(elements,factor,m,true);
}
function expose(input,decoder,all,predict=false){
 const views=layout(input,all);
 const total=input.length+views.reduce((s,v)=>s+v.count*v.stride,0);
 const output=new Uint8Array(total);output.set(input);
 let offset=input.length;
 for(const v of views){
   const part=input.subarray(v.source,v.source+v.bytes);
   const length=v.count*v.stride,temp=new Uint8Array(length);
   decoder.decodeGltfBuffer(temp,v.count,v.stride,part,v.mode);
   components(temp,output.subarray(offset,offset+length),v,false,predict);
   output.fill(0,v.source,v.source+v.bytes);
   offset+=length;
 }
 return output;
}
function rebuild(data,original,encoder,all,predict=false){
 const out=data.subarray(0,original);
 const views=layout(out,all);
 let offset=original;
 for(const v of views){
   const length=v.count*v.stride;
   if(offset+length>data.length||v.source+v.bytes>out.length)throw Error("Attribute overlap");
   const raw=new Uint8Array(length);
   components(raw,data.subarray(offset,offset+length),v,true,predict);
   const coded=encoder.encodeGltfBuffer(raw,v.count,v.stride,v.mode);
   if(coded.length!==v.bytes)throw Error("Buffer packing changed");
   out.set(coded,v.source);
   offset+=length;
 }
 if(offset!==data.length)throw Error("Packing length");
 return out;
}
module.exports={expose,rebuild,layout};
