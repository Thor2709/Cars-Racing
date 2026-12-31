// Lossless byte-stream split and integer prediction. The GLB header and
// embedded images do not change. Decode in place in the browser, or in Node.
const {floatResiduals}=require('./normals.cjs');
function meshStreams(bytes,decode=false,predict=false){
 const head=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength);
 if(head.getUint32(0,true)!==0x46546c67)throw Error("Expected GLB");
 const length=head.getUint32(12,true);
 const json=JSON.parse(new TextDecoder().decode(bytes.subarray(20,20+length)));
 const start=28+length;
 const normals=new Set();
 if(predict)for(const mesh of json.meshes)for(const p of mesh.primitives){
  const i=p.attributes.NORMAL;
  if(i!=null)normals.add(json.accessors[i].bufferView);
 }
 const done=new Set();
 const counts={SCALAR:1,VEC2:2,VEC3:3,VEC4:4};
 for(const a of json.accessors){
   const index=a.bufferView;
   if(index==null||done.has(index)||a.byteOffset||!counts[a.type])continue;
   const m=counts[a.type],v=json.bufferViews[index];
   const size=({5121:1,5123:2,5125:4,5126:4})[a.componentType];
   const n=a.count,len=v.byteLength;
   if(!size||n*m*size!==len||len<64||v.byteStride)continue;
   done.add(index);
   const base=start+v.byteOffset;
   const array=bytes.subarray(base,base+len);
   const plane=normals.has(index)&&m===3&&a.componentType===5126;
   if(plane&&!decode)floatResiduals(array,false);
   const data=Uint8Array.from(array);
   // Process one attribute component at a time to keep the differences in
   // the low bits and runs of zeroes in the high bits adjacent in the file.
   for(let c=0;c<m;c++){
     let last=0;
     for(let i=0,p=c*size,k=c*n*size;i<n;i++,p+=m*size,k++){
        if(size===1){if(decode)array[p]=data[k];else array[k]=data[p];continue;}
        if(decode){
          let code=data[k]|(data[k+n]<<8);
          if(size===4)code|=(data[k+2*n]<<16)|(data[k+3*n]<<24);
          const x=(last+((code>>>1)^-(code&1)))|0;
          array[p]=x;array[p+1]=x>>>8;
          if(size===4){array[p+2]=x>>>16;array[p+3]=x>>>24;}
          last=x;
        }else{
          let x=data[p]|(data[p+1]<<8);
          if(size===4)x|=(data[p+2]<<16)|(data[p+3]<<24);
          let d=(x-last)|0;
          if(size===2)d=(d<<16)>>16;
          const code=(d<<1)^(d>>31);
          array[k]=code;array[k+n]=code>>>8;
          if(size===4){array[k+2*n]=code>>>16;array[k+3*n]=code>>>24;}
          last=x;
        }
     }
   }
   if(plane&&decode)floatResiduals(array,true);
 }
 return bytes;
}
module.exports={meshStreams};
