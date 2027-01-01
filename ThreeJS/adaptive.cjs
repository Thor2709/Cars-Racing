// An additional reversible pass over the existing delta- and byte-split
// geometry. A short descriptor for each sufficiently large component picks
// column, temporal or grid prediction. Derive the layout from the embedded
// GLB, never from an untrusted byte count in a descriptor.
const {layout}=require('./attributes.cjs');
function sections(body,length,hd){
 const out=[];
 if(hd){
   const n=new DataView(body.buffer,body.byteOffset).getUint32(12,true);
   const json=JSON.parse(new TextDecoder().decode(body.subarray(20,20+n)));
   const seen=new Set(),modes={SCALAR:1,VEC2:2,VEC3:3,VEC4:4};
   for(const a of json.accessors){
     const m=modes[a.type],id=a.bufferView,v=json.bufferViews[id];
     if(!v||seen.has(id)||a.byteOffset||!m||v.byteStride)continue;
     const step=({5121:1,5123:2,5125:4,5126:4})[a.componentType],count=a.count;
     if(!step||m*count*step!==v.byteLength||v.byteLength<64)continue;
     seen.add(id);
     if(count<480||step===1)continue;
     for(let c=0;c<m;c++)out.push([28+n+(v.byteOffset||0)+c*count*step,count,step]);
   }
 }else{
   for(const v of layout(body,false)){
     const m=v.stride/v.step;
     if(v.count>=480)for(let c=0;c<m;c++)out.push([length+c*v.count*v.step,v.count,v.step]);
     length+=v.count*v.stride;
   }
 }
 if(length>body.length)throw Error('Invalid component table');
 for(const [offset,count,step] of out)if(offset<0||offset+count*step>length)throw Error('Invalid geometry range');
 return {length,out};
}
function predict(src,j,mode,lag){
 const a=j?src[j-1]:0;
 if(mode===0||mode===3)return a;
 if(mode===1||mode===6)return 0;
 if(mode===2)return (a+a-(j>1?src[j-2]:0))|0;
 if(j<lag)return a;
 if(mode===4||mode===7)return src[j-lag];
 if(mode===5)return (a+src[j-lag]-(j>lag?src[j-lag-1]:0))|0;
 throw Error('Invalid stride code');
}
function unpack(bytes,n,step,mode=0,lag=1){
 const values=step===4?new Int32Array(n):new Int16Array(n);
 for(let j=0;j<n;j++){
   let code=bytes[j]|bytes[j+n]<<8;
   if(step===4)code|=bytes[j+2*n]<<16|bytes[j+3*n]<<24;
   const prev=predict(values,j,mode,lag);
   values[j]=mode===3||mode===7?prev^code:mode===1?code:prev+((code>>>1)^-(code&1));
 }
 return values;
}
function pack(values,bytes,n,step,mode=0,lag=1){
 for(let j=0;j<n;j++){
   const x=values[j],prev=predict(values,j,mode,lag);
   const d=step===4?(x-prev)|0:((x-prev)<<16)>>16;
   const code=mode===3||mode===7?x^prev:mode===1?x:(d<<1)^(d>>31);
   bytes[j]=code;bytes[j+n]=code>>8;
   if(step===4){bytes[j+2*n]=code>>16;bytes[j+3*n]=code>>24;}
 }
}
function revert(body,size,hd){
 const {length,out}=sections(body,size,hd);
 if(length+out.length*2!==body.length)throw Error("Unexpected predictor count");
 let p=length;
 for(const [start,n,step]of out){
   const mode=body[p++],lag=body[p++];
   if(mode>7||!lag)throw Error('Invalid column predictor');
   if(mode===0)continue;
   const bytes=body.subarray(start,start+n*step);
   pack(unpack(bytes,n,step,mode,lag),bytes,n,step);
 }
 return body.subarray(0,length);
}
module.exports={sections,pack,unpack,revert};
