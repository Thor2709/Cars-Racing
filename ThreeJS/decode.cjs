// Identical in the web worker and in Node. The Rust library has no imports.
// Restore a model or map before giving any of its bytes to Three.js.
const {meshStreams}=require("./streams.cjs");
const {retile}=require("./stems.cjs");
const {rebuild}=require("./attributes.cjs");
const encoder=require("meshoptimizer/meshopt_encoder.js");
function decoder(module){
 const api=new WebAssembly.Instance(module).exports;
 function decodeInto(mode,input,target){
   if(mode===1){if(input.length!==target.length)throw Error("Truncated data");target.set(input);return;}
   if(![2,3,4].includes(mode))throw Error("Unknown codec");
   const read=api.reserve(input.length),write=api.reserve(target.length);
   if(!read||!write){if(read)api.release(read,input.length);if(write)api.release(write,target.length);throw Error("Buffer size");}
   try{
     new Uint8Array(api.memory.buffer,read,input.length).set(input);
     if(!api.decode(mode,read,input.length,write,target.length))throw Error("Invalid data block");
     // Both reserve and decode are allowed to grow WASM memory.
     target.set(new Uint8Array(api.memory.buffer,write,target.length));
   }finally{
     api.release(read,input.length);api.release(write,target.length);
   }
 }
 function restore(input,expected,mode=0){
   if(!Number.isInteger(expected)||expected<1||expected>64*1024*1024)throw Error("Invalid asset size");
   const out=new Uint8Array(expected);
   if(mode!==0){decodeInto(mode,input,out);return out;}
   if(input.length<32)throw Error("Empty model");
   const header=new DataView(input.buffer,input.byteOffset,input.byteLength);
   const read=i=>header.getUint32(i,true);
   if(read(0)!==0x35305241||read(4)!==expected||read(8)>5)throw Error("Invalid model header");
   const count=read(12),fields=[],format=read(8);
   let start=16+count*16;
   if(!count||format===5&&count!==1||count>1024||start>=input.length)throw Error("Invalid section count");
   for(let i=0;i<count;i++){
      const k=16+i*16;
      const opcode=read(k),offset=read(k+4),size=read(k+8),n=read(k+12);
      const planed=i===0&&format>=3;
      if(n===0||size===0||start+n>input.length||!planed&&offset+size>expected||
         !i&&(offset!==0||(planed?size<expected||size>64*1024*1024:size!==expected))||
         i&&fields.some(([a,b])=>a<offset+size&&offset<b))throw Error("Invalid section layout");
      if(i)fields.push([offset,offset+size]);
      const target=planed?new Uint8Array(size):out.subarray(offset,offset+size);
      decodeInto(opcode,input.subarray(start,start+n),target);
      if(format===5)retile(target,out,encoder);
      else if(planed)out.set(rebuild(target,expected,encoder,format===4));
      start+=n;
   }
   if(start!==input.length)throw Error("Unexpected trailing bytes");
   if(read(8)===1)meshStreams(out,true);
   if(format!==2&&format!==5&&new DataView(out.buffer).getUint32(0,true)!==0x46546c67)throw Error("Invalid GLB");
   return out;
 }
 return {restore,memory:()=>api.memory.buffer.byteLength};
}
module.exports={decoder,ready:encoder.ready};
