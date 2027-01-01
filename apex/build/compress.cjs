// Meshoptimizer tile stream. Preserve shared borders across independent culling tiles.
const fs=require('node:fs');
const {MeshoptEncoder:encode,MeshoptDecoder:decode}=require('meshoptimizer');
function tiles(name,stride=12) {
 const input=fs.readFileSync('../track/cache/'+name+'.bin'),parts=[];
 let o=0,total=0,indexCount=0;
 while (o<input.length) {
   const header=input.subarray(o,o+16);
   const nv=header.readUInt32LE(8),ni=header.readUInt32LE(12);
   o+=16;
   const v=input.subarray(o,o+nv*stride);o+=nv*stride;
   const i=input.subarray(o,o+2*ni);o+=2*ni;
   const indices=Uint32Array.from(new Uint16Array(i.buffer,i.byteOffset,ni));
   const [table,count]=encode.reorderMesh(indices,true,true);
   if(count!==nv)throw new Error("unreferenced vertices: "+nv+" "+count);
   const data=Buffer.alloc(v.length);
   for(let j=0;j<count;j++)v.copy(data,table[j]*stride,j*stride,j*stride+stride);
   const av=encode.encodeGltfBuffer(data,nv,stride,"ATTRIBUTES");
   const ai=encode.encodeGltfBuffer(new Uint8Array(Uint16Array.from(indices).buffer),ni,2,"TRIANGLES");
   let verify=Buffer.alloc(data.length);
   decode.decodeGltfBuffer(verify,nv,stride,av,'ATTRIBUTES');
   if (!verify.equals(data))throw Error("vertex decode failed");
   const idx=new Uint16Array(ni);
   decode.decodeGltfBuffer(new Uint8Array(idx.buffer),ni,2,ai,'TRIANGLES');
   for(let j=0;j<ni;j+=3){
     const rot=[0,1,2].find(k=>indices[j+k]===idx[j]&&indices[j+(k+1)%3]===idx[j+1]&&indices[j+(k+2)%3]===idx[j+2]);
     if(rot===undefined)throw new Error("index decode failed")
   }
   const len=Buffer.alloc(8);
   len.writeUInt32LE(av.byteLength);len.writeUInt32LE(ai.byteLength,4);
   parts.push(header,len,av,ai);
   indexCount+=ni;
   total+=nv;
 }
 const res=Buffer.concat(parts);
 const target='env/'+name+'.bin';
 fs.writeFileSync(target+'.next',res);
 fs.renameSync(target+'.next',target);
 console.log(name,total,'vertices',indexCount/3,'triangles',input.length,'→',res.length,'bytes');
}
Promise.all([encode.ready,decode.ready]).then(()=>{
 const names=process.argv.slice(2);
 for(const spec of names.length?names:['land']){let [name,stride]=spec.split(':');tiles(name,Number(stride)||(name==='land'?16:12))}
});
